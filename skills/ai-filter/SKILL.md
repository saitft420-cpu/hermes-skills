---
name: ai-filter
description: >
  Scrub prose of AI writing tells so nothing reads like an LLM wrote it. Use when the user says
  "ai filter", "/ai-filter", "scrub this", "de-AI this", "make this sound human", "does this
  pass", or before sending any prose a reader will see: a resume, cover letter, OnlineJobs.ph
  or Upwork profile, application message, cold email to a hiring manager, or Loom script. Two modes: check (flag) and scrub (rewrite). Preserves the writer's voice and
  specifics; does not flatten.
---

<!-- ai-slop-lint: ignore-file — quotes the patterns in order to name them -->

# AI Writing Filter

**Ported from Christian's personal-meta-system (2026-09-26) for Sai's job search.** Client names in the examples in `references/` have been swapped for placeholders. The rules apply the same way here. Which job each of Sai's texts does:
- **Resume, career record, research notes:** Tell (the markdown default). Carrier: a person, a time or a number.
- **Cover letters, application messages, cold emails to hiring managers, OnlineJobs.ph/Upwork profile summaries, Loom scripts:** Persuade. Put `job: persuade` in the front matter. Carrier: an outcome the client can picture, with "you" in it.

Make prose read like a specific person wrote it. Three layers, in this order, because
each one catches what the layer above it structurally cannot.

- Why the first layer is a script: `references/why-a-script-runs-first.md`
- Layer 2, judgment, the pass that decides the hints: `references/layer-2-judgment.md`
- Layer 3, voice: `references/layer-3-voice.md`
- Calibration, a paragraph that fails beside one that passes: `references/calibration.md`
- The forty rhetorical devices, their frequencies and plain versions: `references/rhetoric-inventory.md`

## Layer 1 — the linter

```bash
python3 scripts/ai_slop_lint.py <path>            # a file or a directory
printf '%s' "$TEXT" | python3 scripts/ai_slop_lint.py
```

Exit 2 if any file holds a banned phrase, else 3 if a file or the phrase file could not be
read (`--format json` names each), else 1 for caps or hints, else 0. What it reports:

| Kind | Job | Label | Catches |
|---|---|---|---|
| TIER1 | all | the phrase | banned outright; rewrite the line |
| TIER2 | all | the word | capped by density, both caps in `config/ai-slop-phrases.json`; over cap means thin them out |
| STRUCT | by list | `shared/<list>:<word>` | a word from a shared list, on any row of a job the list names: `sell` in Show and Persuade, `academic` in Prove, `forms` and `pep_talk` in all four. `sell` is inflected; a quoted mention and a capitalised name inside a prose sentence are skipped |
| STRUCT | all | `reframe`, `significance-tag`, `not-just-x-its-y`, `heres-what`, `thats-when`, `self-question`, `sitting-with-questions` | regex hints for the sentence shapes in Layer 2 (`references/layer-2-judgment.md`); judge each one |
| STRUCT | all | `apophasis` | says it while claiming not to: "needless to say", "not to mention" |
| STRUCT | all | `aposiopesis` | a line that trails off in an ellipsis |
| STRUCT | all | `litotes` | affirms by denying the opposite, from a listed set: "not uncommon", "not a small", "not trivial" |
| STRUCT | all | `tricolon` | three verbless comma items, there for rhythm |
| STRUCT | all | `attribution-flourish` | "as Dana put it", "in Dana's words": the source dressed up and never plainly named |
| STRUCT | all | `full-stop` | "The list is dead. Full stop.": the word closing a sentence for emphasis. "No full stop after the dot" is typography and passes |
| STRUCT | all | `antithesis` | `X, not Y` in a sentence with no name, time, number or quote |
| STRUCT | all | `fragment-list` | two or more verbless comma pieces with no carrier |
| STRUCT | all | `isocolon-pair` | two sentences in a row, under nine words each, opening on the same word or frame |
| STRUCT | all | `coined-name` | a Title Case name ending in System, Framework, Method, Protocol or the like, that is neither a note title in this repo nor a product |
| STRUCT | all | `pitch-heading` | a heading holding a word from the `sell` list (advantage, leverage, unlock, seamless…), inflected, in any job; a heading draws no `shared/` hit |
| STRUCT | all but Persuade | `closing-beat` | a paragraph's last sentence, under eight words, with no carrier; a line ending in a colon, mask residue and a status line opening on No, Nothing or Not are skipped |
| STRUCT | all but Show | `certainty` | proves, reliably, clearly and their kin in a sentence with nothing backing them |
| STRUCT | Tell | `thin-sentence` | ten or more words with no person, time, number or quote |
| STRUCT | Show | `show/title-case` | a button or heading in Title Case |
| STRUCT | Show | `show/narrated-value` | a number and a past-tense verb in one row, a report where a cell belongs; a `Label: value` row is exempt |
| STRUCT | Show | `show/cap` | a row over its kind's word cap in `jobs.show.caps`; a `Label: value` row is exempt |
| STRUCT | Show | `show/exclamation` | any `!` |
| STRUCT | Show | `show/vague-button` | a button of three words or fewer from `vague_buttons`, such as "Submit" or "Learn more" |
| STRUCT | Show | `show/pronoun-in-label` | "your" or "my" in a label |
| STRUCT | Prove | `prove/claim-without-citation` | "studies show" in one clause with no citation in its sentence (Sung et al. (2016) and (Sung et al., 2016) both count) and no reference back to studies already cited, which may open on a connective ("However, the studies agree") |
| STRUCT | Persuade | `persuade/words` | a prose unit over `max_words` |
| STRUCT | Persuade | `persuade/pronouns` | fewer "you" per "we" than `you_per_we`, counted over the whole piece |
| STRUCT | Persuade | `persuade/first-line` | an opening line with no number and no "you" |
| STRUCT | Persuade | `persuade/no-number` | no number anywhere in the piece |
| STRUCT | Tell | `tell/no-am-pm` | a clock time with no am or pm: `22:05` or `9:05` where he reads `10:05 pm`. The thread between sentences has no regex; judge it |

**Quote every hit with its line.** Do not summarise them and do not argue with them. If a
flagged phrase genuinely belongs, say which line and why, in one sentence. Adding a phrase
or a word is a data edit to the JSON, never a change to the script or this file.

## Screens and the four jobs

Since 9/18 every text outside chat does one of four jobs. The job sets the carrier, the
caps, the shared lists that read it (each list's `jobs` field) and the hints its `off` list
drops. Design: `docs/superpowers/specs/2026-09-18-artifact-copy-gate-design.md`.

| Job | Surfaces | Carrier (a sentence without it is the slop) | Cap |
|---|---|---|---|
| **Show** | dashboards, forms, Pencil, Artifact pages, push notifications, chart labels | a value beside a label. A sentence holding a live value is a narrator. | button 3 words, label 4, heading 8, subtext 14 |
| **Prove** | papers, research notes, audits | a citation (name, year) or a reference back to studies already cited | every claim cites |
| **Persuade** | cold email, decks, pricing, landing pages, job descriptions | a tangible outcome the reader can picture, with "you" in it | 50 words per unit, first line carries a number or "you", two "you" per "we" |
| **Tell** | chat, briefs, tickets, commits, emails, notes, README steps | a person, a time or a number, and a link to the previous sentence | one idea per sentence, 12-hour time |

Two rules sit above every job (from Christian's 9/18 read of six rewrites, in the system this was ported from):

- **Minimum edit.** A scrub removes the hits and keeps the structure. Changing the
  structure needs a reason a reader would give, never one the linter gives.
- **No invented carriers.** A number or a name goes in only if it is a real fact already
  in hand. If it is not, the sentence stays general.

Markdown declares its job with a `job:` front-matter key, html with `<meta name="job"
content="tell">`; undeclared, md is tell, html/svg show, docx prove, pptx persuade. A value
that is no job reads as that default plus a `bad-job` hit. `--job` overrides either on a
hand run. In Show, a `Label: value` row is exempt from the caps and the narrated-value rule.

**Readers.** `.html` drops script, style, code, pre, blockquote and q; a link joins its
paragraph unless dressed as a button, and a `{{slot}}` reads as one value. `.svg` returns
only `text` and `title`, as headings. A `.docx` is read by paragraph and a `.pptx` by slide,
the title placeholder as its heading; `.md` is read as it always was.

**The gate.** `.claude/hooks/ai-slop-gate.sh` runs before every Pencil execute, Claude
Docs, DesignSync and Artifact publish call. Pencil, DesignSync and Artifact strings are
linted under Show, a Claude Doc whole as one markdown note under Tell, and a tier-1 hit
denies the call. An Artifact publish also lints its html, md or svg page file.

## Modes

Default to **scrub**. Both modes read `references/layer-2-judgment.md` and
`references/layer-3-voice.md` before judging any STRUCT hint: the linter only marks them.

- **check** — verdict first, then the findings, each span quoted with its pattern named.
  No rewriting.
- **scrub** — the cleaned prose first, ready to paste, then a short `Changed:` list of
  2 to 5 bullets naming each tell and its fix. Run the linter on the result before you
  hand it over. A scrub you haven't re-linted is not finished.

## Input

Whatever the user points at: text in the invocation, a file path (scope to a named
section if they name one), or "what we just wrote", meaning the most recent prose in this
thread. Ask once if it is genuinely unclear, then proceed.

## Guardrails

- **Keep voice and specifics.** Names, attributions, numbers, and the writer's rhythm all
  stay. Cutting a real detail to dodge a pattern is a worse result than the pattern.
- **Don't trade one tell for another.** No swapping em dashes for a pile of colons.
- **Don't flatten.** Human is the target, not terse and not generic.
- **Never filter somebody else's words.** Corpus files, quoted messages, and transcripts
  are other people speaking. The linter skips `knowledge/corpus/`, `archive/`, `memory/`,
  plain markdown blockquotes, html `blockquote` and `q`, and quotes in a gated call.
- If the prose is already clean, say so in one line and stop.

## Wiring (this repo)

| Piece | Where | Does |
|---|---|---|
| Post-write hook | `.claude/hooks/ai-slop-postwrite.sh`, registered in `.claude/settings.json` | fires on Write and Edit in Claude Code; lints the md, html, svg, docx or pptx file written and reports hits; warn only |

Not ported: the gate hook (Pencil/Claude Docs/Artifact tools), the Stop hook, and the `s0mebody` output style. They depend on Christian's tools and chat setup.

A file a script writes (every PDF, docx and pptx) never meets the hook, so run `python3 scripts/ai_slop_lint.py <file>` by hand. Always lint `outputs/resume-*.md` before rendering it. When the hook reports hits, fix them in the same turn. Runs are logged to `memory/state/ai-slop-lint.log` (gitignored).
