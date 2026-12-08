---
name: learning-course-design
description: "Use when the user wants to learn a skill from zero."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [Learning, Course, Curriculum, Career, Research, Teaching]
    related_skills: [grounded-citations, resume-and-job-applications, blocked-page-recovery]
---

# Learning Course Design

For requests like "teach me X", "I want to learn X, treat me as a beginner", "make me ready for X job". The deliverable is a researched, scheduled, hands-on **course the user can follow day by day until they are job-ready**, with practice data and an answer key. It is not an overview article.

## Always-on rules (this user)

- **"Teach me" means "make me fully ready".** An overview or 12-step explainer is NOT the deliverable. The user will reject it and ask for a full course. Build the full course on the first pass. A short overview can exist as Week-1 reading, but it's secondary.
- **Ask for or respect the time budget.** The user gives it as hours per day and days per week (e.g. 1–2 h/day, 4 days/week). Structure the course as Week N / Day N sessions that fit that budget. Flag the heavy weeks (for example, weeks that include an external certification).
- **Every session has the same shape:** Learn (20–40 min, with linked or cited material) → Do (a hands-on exercise) → Check (questions answered from memory). Every week ends with a "✅ Ready when" gate.
- **Tie it to the user's background.** Sai does outreach/lead-gen, inbox management, and content writing (see `knowledge/biography/career-record.md` in sai-pms). Point out which modules reuse those skills and start with the module where the user already has an edge.
- **Target real job requirements.** Pull actual job posts in the user's market (for Sai: OnlineJobs.ph, Upwork) and make sure the course covers every listed duty and the screening questions employers ask. Include realistic PH pay ranges and a scam-safety section for PH remote work.
- **Proof over certificates.** Each module produces a 📁 portfolio artifact (sheet, doc, Loom). Prefer free, vendor-issued certifications and warn against paid "certifications".
- **Plain language, no AI tells.** Define every jargon term on first use. Run the repo linter (below) and fix the tier1/tier2 hits.

## Procedure

1. **Load `grounded-citations`, then run `sources.py reset`.** Every factual claim (fees, limits, policies, pay) gets a `[n]` from the ledger.
2. **Research in parallel batches.** Use `execute_code` loops over `web_search` (15–20 queries per batch) that cover: what the job is, business fundamentals, official platform rules and help pages, tools, metrics and formulas, real job posts, pay, free training and certifications, and scams. Search descriptions of official help pages often contain the rule text itself. Cite the page URL.
3. **Read the key pages.** Use `web_extract`. For JS-rendered official help centers, see `references/fetching-js-help-pages.md`. Register URLs with `sources.py add` as you go.
4. **Design the course map.** Weeks → modules → portfolio output table. The sequence is fundamentals → core daily tasks → specialist tasks → operations and reporting → soft skills and client work → capstone (a simulated client week using all practice data) → getting hired (resume via `resume-and-job-applications`, profiles, applications, interview questions, scam safety).
5. **Generate practice data with code, not by hand.** Write realistic CSVs (reports and exports the real job uses) with `execute_code`, and **compute the answer-key numbers from the same data in the same script**. Hand-typed data drifts from the answers. Design the data with deliberate traps (a gated item, an irrelevant search term, a stranded SKU, an ODR just over the limit, stacked discounts that erase profit) so the exercises teach judgment calls.
6. **Write the files** (layout below). The answer key gives each decision plus a one-line *why*.
7. **Verify.** Run `sources.py render --replace-in COURSE.md`, then `sources.py verify COURSE.md`. Then run `python3 scripts/ai_slop_lint.py <file>` from the sai-pms root on COURSE.md and ANSWER-KEY.md, fix tier1/tier2 phrases, and ignore the structural hints on checklist and bullet lines.
8. **Report briefly.** Give the week table, what's in the folder, the first session to start with, and an offer to review each week's work like a client would.

## File layout (sai-pms)

```
04-resources/<topic>-course/
  README.md          # file map, which practice file is used which week, progress log
  COURSE.md          # the course, with a Sources block rendered from the ledger
  ANSWER-KEY.md      # computed answers + reasoning
  practice-data/*.csv
research/<date>-<topic>-learning-guide.md   # optional short overview (Week 1 reading)
```

## Pitfalls

- **Fee and policy numbers age fast.** Cite the year, and add a line in the course telling the learner to re-check the official fee or policy page before quoting numbers to a client.
- **Don't let a practice number contradict its own scenario** (e.g. a "zero-sales" product with units ordered). Regenerate the data and recompute; don't patch one cell.
- **Referral-style minimums** (e.g. a $0.30 minimum fee) belong in formulas as `MAX(...)`. Quiz them, because learners miss them.
- **Break-even and profitability checks** should appear in every money exercise (ads, discounts, sourcing), so the learner builds the habit of checking margin before recommending anything.
