---
name: notebooklm-extraction
description: >
  Extract structured knowledge from a NotebookLM notebook via targeted questions. Generates domain-specific
  questions based on subject recon, runs them against the notebook via MCP tools, and saves answers as
  individual corpus files with YAML frontmatter. Triggers: "notebooklm extraction", "extract from notebook",
  "run notebook questions", "youtube extraction".
---

# NotebookLM Extraction

Extract structured knowledge from a NotebookLM notebook via targeted questions.

## Context

NotebookLM notebooks contain YouTube transcripts, documents, and other sources that have been uploaded for a subject. This skill queries those notebooks programmatically using the `notebook_query` MCP tool to extract structured knowledge. The question set is the core intellectual work — it determines what knowledge gets captured and what gets missed.

This skill replaces the manual process of drafting 40 questions and running them one by one. The skill is subject-agnostic.

## Prerequisites

1. **NotebookLM access** — the MCP tools (`notebook_query`, `notebook_list`, `notebook_get`) or the `nlm` CLI; full extraction runs use the CLI (see Step 3)
2. **Notebook ID** — either the raw ID or a NotebookLM URL (extract the ID from the URL path)
3. **Subject brief** — who the subject is, what domains they cover, what knowledge we want to extract
4. **Corpus directory exists** — `knowledge/corpus/{subject}/` (create if needed)

## Architecture

```
Input: Subject name + notebook ID + subject brief
         │
    Step 1 ── Recon (2-3 broad queries to understand content shape)
         │
    Step 2 ── Question generation (~40 questions, organized by domain)
         │
    ◆ REVIEW GATE ◆
         │
    Step 3 ── Extraction (run questions via notebook_query, save answers)
         │
    Step 4 ── Save question set alongside corpus
         │
    Step 5 ── Validate (count files, total words, flag empty responses)
         │
    Step 6 ── Write the manifest (run-report format)
         │
    Output: knowledge/corpus/{subject}/notebooklm/ + extraction-questions.md + manifest.json
```

## Workflow

### Step 1 — Recon

Query the notebook with 2-3 broad, open-ended questions to understand what content is actually in there. The goal is content shape, not extraction.

**Recon questions should probe:**
- What topics and domains does this notebook cover?
- Who are the key people mentioned and what are their areas of expertise?
- What are the most detailed/actionable sections vs. surface-level content?

Use `notebook_query` for each recon question. Read the responses to understand:
- How many sources the notebook has (calibrates question count)
- Which domains have deep coverage vs. shallow
- Whether the content is methodology-heavy, story-heavy, or mixed
- Any collaborative content (interviews, joint sessions)

**Output:** Internal notes — do not save recon results as corpus files. Use them to inform question generation.

### Step 2 — Question Generation

Based on recon results + the subject brief, generate ~40 targeted extraction questions.

**Question design principles** (see `references/question-design.md`):
- Organize questions into domain lanes (5-8 questions per lane)
- Each question should target a specific framework, process, or decision set
- Ask for ALL instances, not just one example ("What are ALL of {subject}'s sequence structures?")
- Ask for specific elements: numbers, tools, steps, rules, examples
- Include a "sweep" question at the end to catch anything the domain questions missed
- Calibrate question count to notebook size: ~40 for 50-250 sources, fewer for smaller notebooks

**Question format:**
```
## Lane N: {Domain Name} (Q{start}–Q{end})

Q{N}. {Specific extraction question targeting one framework or process}
```

**Present questions to user for review.** Wait for approval, additions, or cuts before proceeding.

### Step 3 — Extraction

Run each approved question against the notebook via `notebook_query`.

For each question:
1. Call `notebook_query` with the question text and notebook ID
2. Save the response to `knowledge/corpus/{subject}/notebooklm/q{NN}-{slug}.md`
3. Log word count for the response

**File naming:**
- `q{NN}` — zero-padded two-digit question number (q01, q02, ... q40)
- `{slug}` — kebab-case summary of the question topic (e.g., `complete-campaign-process`)

**Frontmatter format:**
```yaml
---
source: notebooklm
notebook: {subject-slug}
question_number: {N}
extracted: {YYYY-MM-DD}
---
```

**File content structure:**
```markdown
---
{frontmatter}
---

# Q{N}: {Question Title}

**Question:** {The full question text}

---

{NotebookLM response}
```

**Runner:** For a full ~40-question run, drive the `nlm` CLI (`nlm notebook query`) from a quota-aware bash runner instead of 40 interactive MCP calls: probe first, save each answer as it lands, and resume from the last saved file after any failure. MCP `notebook_query` is fine for recon and small sets. Some accounts wrap CLI JSON as `{"value": {...}}` — handle both shapes.

**Quota:** Do not pace preemptively — there is no fixed daily query cap. The real failure mode is account-level `RESOURCE_EXHAUSTED` under heavy load (hit mid-run 2026-07-22). It is a quota error, not auth: relogin does not clear it, and API sharing from the exhausted account is blocked too. When it fires, stop, report progress, and resume later or under another profile (`nlm login switch <profile>`). A notebook lives on one account — moving to a new profile means recreating the notebook and re-adding sources.

### Step 4 — Save Extraction Questions

Write the full question set to `knowledge/corpus/{subject}/extraction-questions.md`.

**Format:**
```markdown
# {Subject Name} — NotebookLM Extraction Questions
**Notebook:** {Subject Name} ({source count} sources, {notebook ID})
**Approach:** {Brief description of approach}
**Target:** ~{N} questions across {N} categories

## Lane 1: {Domain Name} (Q1–Q{N})

Q1. {Question text}

Q2. {Question text}

...
```

### Step 5 — Validate

After extraction completes:
1. Count files in `knowledge/corpus/{subject}/notebooklm/` — should match question count
2. Calculate total words across all response files
3. Flag any responses under 100 words (likely truncated or empty)
4. Flag any responses that seem to be error messages rather than content
5. Report: file count, total word count, word count range (min/max), any flagged responses

### Step 6 — Write the Manifest

Write `knowledge/corpus/{subject}/manifest.json` in the run-report format
(`.claude/skills/corpus-ingestion/references/manifest-format.md`). This skill owns the manifest
because it holds all the run data at exactly this moment: counts, word ranges, quota
events, runner, account. Fill `subject`, `creator`, `brief`, `notebook`, `extraction`,
`lanes`, and `files`.

If a manifest already exists (a re-extraction, or a corpus with scraped platforms),
extend it — refresh the `extraction` block and `lanes`, never discard existing blocks.
Record what went wrong as well as what worked: a quota stall, an account switch, a
truncated answer set. The manifest is the corpus's run history, and the next run reads
it before doing anything.

## File Conventions

| Type | Pattern | Example |
|------|---------|---------|
| Answer files | `knowledge/corpus/{subject}/notebooklm/q{NN}-{slug}.md` | `knowledge/corpus/jane-doe/notebooklm/q01-complete-campaign-process.md` |
| Question set | `knowledge/corpus/{subject}/extraction-questions.md` | `knowledge/corpus/jane-doe/extraction-questions.md` |
| Manifest | `knowledge/corpus/{subject}/manifest.json` | run-report format, see `.claude/skills/corpus-ingestion/references/manifest-format.md` |

## References

- **`references/question-design.md`**: Principles for generating effective extraction questions
- **`references/examples/eric-nowoslawski.md`**: 40-question extraction from a 242-source notebook (calibration reference for craft-heavy domains)
- **`references/examples/nick-abraham.md`**: 40-question extraction from a 51-source notebook (calibration reference for operations-heavy domains)
