---
name: resume-builder
description: >
  Build a resume from scratch or revamp an existing one with the lowest possible cognitive load.
  Walks through target-locking, raw-material capture, section-by-section construction, keyword
  tailoring, and a quality pass — using opinionated defaults synthesized from four resume thought
  leaders (Jeff Su, Madeline Mann, Andrew LaCivita, Austin Belcak) plus recruiter-survey research.
  Triggers: "build my resume", "create a resume", "update my resume", "revamp my resume",
  "help with my resume", "tailor my resume to this job".
argument-hint: '<target role or job-description link/text; optionally "scratch" or "revamp">'
---

# Resume Builder

Turn a person's raw career material into a resume that gets the interview, one section at a time, without making them carry the whole methodology in their head.

## Context

**Ported from Christian's personal-meta-system (2026-09-26) for Sai's workspace.** Sai-specific wiring:
- **Source of truth:** `knowledge/biography/career-record.md`, where every claim is tagged 🟢/🟡/🔴. Read it first. Never put a 🔴 claim on a resume.
- **Master:** `outputs/resume-master.md` → variants `outputs/resume-{profile}.md`.
- **Render:** `uv run --with pypandoc_binary python scripts/resume_pdf.py outputs/resume-master.md`, which writes to `outputs/pdf/`.
- **Market research for Sai's target roles** (remote cold email / lead gen from PH): `research/2026-09-26-remote-outreach-job-search.md`. It covers: no photo, add US-hours availability, proof portfolio + Loom, emailing hiring managers directly.
- When Sai supplies a new fact, add it to `career-record.md` first, then regenerate the resumes.
- **Portfolio site:** edit `outputs/portfolio/index.html` (public) and `index.draft.html` (with the screenshot/Loom slots), copy the fresh `outputs/pdf/resume-master.pdf` to `outputs/portfolio/assets/Saifollah-Matuan-Resume.pdf`, copy `index.html` + `assets/` into `outputs/portfolio-publish/`, then from that folder run `bash .claude/skills/here-now/scripts/publish.sh . --slug deep-chant-j25z --client hermes`. The site lives at https://deep-chant-j25z.here.now/, is claimed, and is permanent; the API key is in `~/.herenow/credentials`. Any resume change also goes on the site so the two never disagree.
- **Sign-in codes:** never use one Sai pastes into chat. Request the code through the API and have him type it into a terminal prompt script instead.
- **Voice check (QA dimension 5):** `python3 scripts/ai_slop_lint.py outputs/resume-master.md` must be CLEAN. The rules are in the `ai-filter` skill.

This skill is the output of a four-leader corpus synthesis. The full provenance lives in `synthesis/resume-writing/pass-2-reconciliation.md` (where the four experts converge, where they fight, and who said what) and `research/2026-05-27-resume-writing.md` (community sentiment + recruiter-survey data). The deep frameworks and worked examples live in `references/frameworks.md`. This file is the operating manual.

Two modes:
- **Scratch** — the person has no current resume, or wants to start over. The skill interviews them for raw material.
- **Revamp** — the person has a resume (often stale). The skill reads it, diagnoses it against the methodology, and rebuilds the weak parts.

One design rule above all: **lowest cognitive load.** The person makes the decisions only a human can make (what they actually did, which role they want). The skill makes every craft decision for them using the house defaults below. It surfaces an expert disagreement only when it would change something real on their page.

## Operating beliefs (the backbone all four leaders share)

These are non-negotiable. Every section the skill builds has to satisfy them.

1. A resume sells, it doesn't summarize. It's a marketing document, not a work history.
2. It's about the employer's needs, not the candidate's wants.
3. Lead with results and business impact, not activities.
4. Quantify wherever you honestly can. Estimate when you must; never fabricate.
5. Never keyword-stuff.
6. Differentiate by demonstrated value, not claimed traits ("detail-oriented" proves nothing).
7. The strongest, most relevant material goes at the top.
8. Cut buzzwords and cliches.

## House defaults (the resolved disagreements)

The four leaders disagree on real things. The skill takes one position on each so the person doesn't have to adjudicate. The reasoning is in the reconciliation doc; here are the rulings.

| Decision | Default | Note to surface only if relevant |
|---|---|---|
| **ATS** | Treat the ATS as a search-and-rank database, not an auto-rejecter. Mirror the job description's *real* terms so you're findable; then write for the human who actually decides. | Recruiter-survey data: ~92% of ATS don't auto-reject; the "75% rejected by bots" stat traces to a defunct 2012 sales pitch. So no bot-fear, but findability is real. |
| **Length** | ~475–600 words, one page, for most people. | 2 pages / 800–1,000+ words only for senior/executive, federal, or academic CVs. |
| **Top-of-resume summary** | 3–5 short impact bullets ("highlights"), employer-aligned, most relevant first. | A 1–2 line paragraph "career profile" is the alternative for senior/executive narrative heft. |
| **Scan speed** | Assume a fast first scan. Front-load everything. | Don't argue 6 vs 30 seconds; just respect that the top third decides whether the rest gets read. |
| **Skills section** | Keep a dedicated skills section *and* weave the same skills into experience bullets. | The standalone section helps findability; the woven version proves the skill in context. |
| **Interests** | Optional. Include only a short, specific line that's a genuine conversation hook. | Skip it entirely if it would be filler. |
| **Portfolio / proof artifact** | Include a linked artifact when the role rewards it (a project, case study, repo, or published work). | Especially worth it for technical and creative roles. |
| **Cover letter** | Short and hook-driven. Treat it as secondary to networking, not a requirement. | Offer to draft one only after the resume is done. |
| **AI for keywords** | Use AI or a word-cloud to pull the *real* recurring terms from the job description. | Guardrail: don't let it inject generic fluff ("collaborative", "synergy"). Keep only terms the person honestly owns. |
| **No tricks** | No hidden/white text, no keyword-stuffing, no skill bar-graphs, no photo (in most markets), no creative section headers. | These either backfire on parsing or read as padding. |

## Architecture

```
Input: target role / job description (+ scratch or revamp)
        |
   Step 0 — Mode & inputs
        |
   Step 1 — Target lock          (role + JD → real keywords)
        |
   Step 2 — Raw material         (scratch: interview;  revamp: read + diagnose)
        |
   Step 3 — Build section by section
        |   contact → highlights → experience → skills → education → optional
        v
   * REVIEW GATE *                (person confirms the draft shape)
        |
   Step 4 — Tailoring pass        (match real keywords; reorder for this role)
        |
   Step 5 — Quality pass          (metrics, length, fluff, errors, findability)
        |
   Step 6 — Output & close        (export note; offer cover letter / LinkedIn)
```

## Workflow

### Step 0 — Mode & inputs

Figure out scratch vs revamp (ask if unclear). Get the **target**: a specific role, ideally a job-description link or paste. If the person has no target yet, ask for the closest role title and proceed; tailoring sharpens once a real JD exists.

For revamp: get the existing resume (file, paste, or Google Doc text). If it's a Google Doc and there's no read access, ask them to paste or export it.

### Step 1 — Target lock

Pull the **real keywords** from the job description: the hard skills, tools, certifications, and named methodologies that repeat or appear early. Use AI or a word-cloud on the JD text. Keep only terms the person genuinely has. This list drives Steps 3 and 4. (Method detail in `references/frameworks.md` → Keyword extraction.)

No JD yet? Use the role title to assemble a provisional keyword set and flag that it's provisional.

### Step 2 — Raw material capture

**Scratch:** interview the person one chunk at a time so they never face a blank page. For each role they've held, ask plainly: what did you do, what changed because you did it, and can you put a number on that change? Capture messy first; shape later. Pull from their existing material in the system where it exists (notes, journals, project docs) rather than making them recall cold.

**Revamp:** read the existing resume and diagnose it against the backbone and defaults. Name the specific weak points (activity-based bullets, no metrics, buzzwords, wrong length, generic summary, missing keywords). Keep what already works.

### Step 3 — Build section by section

Build in this order, applying the defaults. Do one section, show it, move on, so the person reviews small pieces instead of a wall of text.

1. **Contact** — name, target-role-aligned title, city, email, phone, LinkedIn URL. In the body, never in the header/footer (parsers drop those).
2. **Highlights** — 3–5 impact bullets, most relevant to this role first. This is the hook; it earns the rest of the read.
3. **Experience** — reverse-chronological. Company, one-line context, title, then achievement bullets built with the XYZ formula (`Accomplished X as measured by Y by doing Z`). Lead with the result. Cap bullets at 1–2 lines. (Construction craft below and in references.)
4. **Skills** — a clean section of relevant hard/soft skills (no bar-graphs), and make sure the same terms appear inside experience bullets.
5. **Education** — degree, school, year. Above experience only for current students / very recent grads.
6. **Optional** — a short specific interests line and/or a linked proof artifact, per the defaults.

#### * REVIEW GATE *

Show the assembled draft. The person confirms the shape, fixes any facts, and flags anything that feels off before tailoring. This is the one place their judgment is required on the whole document.

### Step 4 — Tailoring pass

Match the Step 1 keywords into the resume where they're honest: summary, skills, and at least one experience bullet each. Reorder highlights and bullets so the most role-relevant content sits highest. This is the per-application step; the base resume stays, the tailored version is a copy.

### Step 5 — Quality pass

Run the checklist:
- Every bullet leads with impact, not "responsible for."
- Metrics present wherever honest (aim for several across the resume).
- Length within the default for their level.
- Zero buzzwords, cliches, or first-person "I".
- Zero typos and consistent date formats (this is the cheapest disqualifier).
- Real JD terms present and readable (findable, not stuffed).
- Parses clean: single column, standard headings, standard font, contact in the body.

### Step 6 — Output & close

State the recommended export (text-based PDF for most cases; DOCX if the application demands it). Offer the natural next steps as separate, optional follow-ons: a short cover letter, or a LinkedIn headline/About aligned to the same target. Don't bundle them in unasked.

## Bullet construction (the core craft)

This is where most resumes are won or lost, so the skill spends its care here.

- **Default formula:** `Accomplished [X] as measured by [Y], by doing [Z].` Result first, then the metric, then how. Example: "Cut new-hire onboarding from 3 weeks to 5 days by building a self-serve checklist used by 40+ managers."
- **The "so what?" ladder** for weak-looking work: keep asking "so what?" until you hit a number or an outcome. "Tutored the SAT" → "raised students' scores ~280 points on average" → "7 of 8 seniors got into their first-choice college."
- **When there's no obvious metric**, reach for scope, frequency, scale, time saved, comparison to a baseline, or a rolled-up lifetime total. Estimate honestly; recruiters care more about the effort to quantify than the exact figure.
- **Kill on sight:** "responsible for", "duties included", "tasked with", and any bullet a peer with the same title could copy verbatim.

Deeper material (the four named frameworks, the full quantification levers, action verbs, worked before/after rewrites, the keyword process) is in `references/frameworks.md`. Pull it when a step needs the depth.

## What this skill does NOT do

- It doesn't invent experience or fabricate metrics. It helps surface and quantify real work.
- It doesn't design graphics. Output is clean and parseable by default.
- It doesn't make the strategic career call (which role to target). The person decides; the skill executes.
- It doesn't auto-apply or submit anything.

## Positioning & QA (advanced layer)

Two capabilities sit on top of the base workflow (full spec in `references/positioning-and-qa.md`):

- **Positioning layer** — keep ONE master resume (`outputs/resume-master.md`) holding all verified content; generate angled variants (`outreach`, `lead-gen`, `customer-support`, `content`, or JD-tailored) by selecting/reordering/re-emphasizing the master + swapping the summary. Never invent content per position — only choose and frame what's in the master.
- **QA loop** — score a draft 0–100 across six weighted dimensions (impact, provenance, findability, concision, clarity, ATS-structure), revise the weakest, re-score, and repeat until confidence ≥90 with **provenance = 100** (a hard gate: zero unverified claims). Output the final resume plus the scorecard so the human sees what passed. The loop revises wording/selection, never facts — a claim that isn't in the confirmed record is an escalation, not an edit.

## References

- `references/frameworks.md` — named frameworks, quantification levers, keyword extraction, action verbs, worked examples.
- `references/positioning-and-qa.md` — the positioning profiles + the QA scoring rubric and ralph-loop protocol.
- `synthesis/resume-writing/pass-2-reconciliation.md` — full four-leader synthesis with attribution and the contested points.
- `research/2026-05-27-resume-writing.md` — community sentiment + recruiter-survey evidence behind the ATS and formatting defaults.
- `research/2026-09-26-remote-outreach-job-search.md` — Sai's target market: real OnlineJobs.ph postings, gap analysis, application playbook.
- `knowledge/corpus/{jeff-su,madeline-mann,andrew-lacivita,austin-belcak}/notebooklm/q01..q40.md` — raw expert answers to 40 identical questions.
