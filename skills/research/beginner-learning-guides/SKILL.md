---
name: beginner-learning-guides
description: "Use when Sai wants to learn a skill/career from zero."
version: 1.0.0
metadata:
  hermes:
    tags: [Research, Learning, Curriculum, Career, Freelance]
    related_skills: [grounded-citations, ai-filter, blocked-page-recovery]
---

# Beginner Learning Guides

For requests like "I want to learn X, do deep research, teach me step by step, treat me like I know nothing" (e.g. Amazon VA, a freelance niche, a tool). Research the domain, then write a cited step-by-step curriculum as a durable markdown course in the sai-pms repo, plus a short chat summary.

## Procedure

1. **Load `grounded-citations`** and `reset` the ledger. Every outside fact gets `[n]`.
2. **Fan out searches in one `execute_code` batch** (~15–25 queries): what the role is, business fundamentals, core tools, key metrics/formulas, official docs, real job posts (OnlineJobs.ph, Upwork) for tasks + pay, PH pay benchmarks, free training, interview questions, scams. Print url|title|snippet only.
3. **Extract the 15–20 best pages**, preferring primary sources (official vendor help/docs) for rules and numbers, real job posts for tasks/pay/tools, and one or two practitioner guides for structure. See `references/fetching-sources.md` for fallbacks when extraction returns nothing.
4. **Register sources with `sources.py add` before drafting.**
5. **Write the guide** to `~/Projects/sai-pms/research/YYYY-MM-DD-<topic>-learning-guide.md` using the structure below.
6. **Gate it:** `sources.py render --replace-in <file>`, `sources.py verify <file>`, then `uv run python scripts/ai_slop_lint.py <file>` from the repo root. Fix every TIER1/TIER2 hit; structural warnings are acceptable in a teaching doc.
7. **Chat reply:** a MEDIA: link, then ~5 key takeaways, then an offer to run one step as a hands-on practice session. Don't commit.

## Guide structure (what Sai wants)

- Numbered steps (Step 0 = "what this actually is and isn't"). Each step has **Learn** / **Do** (hands-on exercise) / **You're ready when** (self-check).
- Exercises double as **portfolio pieces**, numbered, and assembled in a "get hired" step.
- A vocabulary table early on. Assume zero jargon.
- Tie the steps to Sai's background (outreach, lead-gen, inbox management, content writing; see career-record.md) and name the step that's his best entry point.
- Pay: a table of real figures from cited job posts plus a PH benchmark, converted against his current weekly pay (in USER memory). Label figures as ranges, not promises.
- **Always include a PH scam-safety step:** never pay to be hired, no GCash pass-through (money muling), no sharing the owner's password or OTPs, plus the reporting hotlines.
- End with a week-by-week schedule table and a list of free resources.
- State rule-of-thumb numbers from a single practitioner source as "one guide's criteria", not as law.

## Pitfalls

- Verify vendor rules (fees, limits, prohibited content, thresholds) on the vendor's own help page, not a blog. Blogs lag policy changes.
- Read job posts in full. They carry the real tool list, application questions, and hidden attention-check phrases, and all of that is worth teaching.
