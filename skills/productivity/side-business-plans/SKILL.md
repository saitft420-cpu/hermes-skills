---
name: side-business-plans
description: "Use when turning a money video into a business plan."
---

# Side-business plans from a source method

Sai shares a "make money with X" video or article and asks for a business plan: mapping, a
business model, step by step, clear and well organized. Later he usually asks for a scannable
interactive page, then pivots the target market. The deliverable is a plan adapted to him, not a
summary of the source.

## Sai's context to adapt to (check memory for current values)

- Day job with fixed weekly pay (in memory). Convert it to a monthly figure (weekly × 52 ÷ 12)
  and use it as the yardstick: when does recurring revenue pass the day job?
- Pickleball Mon/Wed/Fri afternoons. The weekly schedule must leave those free, with roughly
  10–12 side-business hours a week.
- Background: outreach/lead gen, inbox management, content writing. Pick niches and step-4
  automations where lead follow-up and inbox work are the pain, because that's his edge.
- Existing board work (Linear CC) can serve as portfolio practice. Link it rather than inventing
  new practice tasks.

## Procedure

1. **Get the full source.** For YouTube, fetch the transcript with the `youtube-content` helper
   (`uv run --with youtube-transcript-api python <skill_dir>/scripts/fetch_transcript.py URL
   --text-only --timestamps`). The attached page context is only the first ~800 tokens, so don't
   plan from it.
2. **Extract the framework**: the creator's steps, their numbers (close rates, prices, times),
   and the concrete tactics (tools, scripts, offers). Attribute these numbers to the creator in
   the plan. They are claims, not data.
3. **Settle the market before pricing.** Geography decides currency, outreach channel, time zones,
   payment rails and which regulations apply. If the user names a niche without a geography, ask
   once with `clarify` (local PH / overseas / both). Don't guess, because every price and script
   changes with it.
4. **Niche scorecard**: 4–5 candidates scored 1–5 on the source's filters plus one
   Sai-specific column (his access, or how weak the niche's current solution is). Pick one primary
   and, if asked, one secondary. A secondary that's busy in a different season than the primary
   (e.g. CPA firms in tax season) evens out the year.
5. **Ground the market facts with a quick search**: what the niche already pays (agency price
   bands), where public lists of them exist (directories), and the rules for that niche
   (advertising rules, data rules, cold-email law). Name the source for price bands. Skip this and
   the pricing is invented.
6. **Business model**: a canvas table, a price ladder (free case-study rung → entry offer →
   recurring care → add-on → retainer), and a pain → build → one-number automation menu per niche.
7. **Roadmap**: Week-1 setup → first batch of demos/outreach → first paid work → recurring
   revenue. Give each phase a measurable target, and end on a decision point tied to the day-job
   yardstick. Add a 7-day rhythm table.
8. **Numbers, computed in code**: run the funnel and a 6-month conservative/base projection in
   `execute_code`, split into one-time and recurring, then paste the results. Say plainly when the
   base case needs more hours than he has.
9. **Rules/risks table**: one rule per risk (regulation, unsolicited demos, free work, scope creep,
   data handling, burnout).
10. **Write it**: `sai-pms/04-resources/<business-slug>/business-plan.md`. Lint it with
    `uv run python scripts/ai_slop_lint.py <file>`.
11. **Board**: open or continue a CC issue under the "Making money" project (see `linear-board`).
    On a pivot, rewrite the body/title and add an outcome comment with the new scores and numbers.

## Interactive page (when asked for an "artifact")

One standalone HTML file next to the markdown, structured for scanning:
- A sticky numbered section nav (horizontal scroll strip on phones), a header with 4 key facts,
  and the steps across one row.
- A click-to-expand vertical business map with paid stages highlighted, the scorecard as pips,
  and the price ladder as rising steps.
- Tabbed scripts with Copy buttons, a demos-per-month slider driving the funnel, a
  conservative/base stacked bar chart with a dashed day-job line, and a localStorage checklist.
- Visual language: warm paper background, ink text, one sea/teal accent plus coral for money;
  Fraunces headings, IBM Plex Sans body, Plex Mono for numbers; subtle reveal-on-scroll with
  `prefers-reduced-motion`.
- Verify at desktop and phone width with the Playwright recipe in `single-file-html-tools`
  before reporting.

## Pitfalls

- Label prices, reply rates and exchange rates as assumptions to test. Present the creator's
  stats as theirs. Invented precision reads as a promise.
- Cold email to overseas professionals converts far below walk-ins. Lower the reply/close rates
  and raise demo volume, which makes a fast (skill-based) demo build a week-1 task.
- Regulated niches (law, tax, medical) need a rules section before any client work: the client
  approves all copy, no invented testimonials or results in demos, automations never give
  professional advice, and client data stays in the client's own tools.
- On a pivot, keep the previous plan as `business-plan-<old-niche>-v1.md` and the page as
  `... (<old-niche> v1).html`. Copy them first and confirm with `cmp` before overwriting. Never
  delete the earlier version.
- Report briefly: the niche choice with its scores, the price ladder, the month-6
  total/recurring, what was verified, which numbers are assumptions, and the board issue.
