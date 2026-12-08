# Business-plan artifact: a scannable standalone page

The page is a standalone document, not a Hermes preview widget, so it sets its own background and fonts.

## Composition

It's a Learn surface with an Operate tail (the checklist). Use a sticky left nav and one column of sections, not a hero followed by card grids.

- **Left nav**: numbered section links, highlighted with an IntersectionObserver (`rootMargin:'-30% 0px -60% 0px'`). Below 960px it becomes a sticky, horizontally scrolling chip row.
- **Header**: eyebrow, a two-line headline with the key phrase in the accent color, one lede sentence, and a 4-cell facts strip (niche · first offer · recurring · month-6 goal).
- **Sections, in plan order. Give each one a single visual form**:
  - The source's steps as a 4-column stepper with a "why it works" line under each step.
  - Business map as a vertical list of stages that expand on click (animate `grid-template-rows: 0fr→1fr`). Money stages get a ₱ dot and the price on the right. A dashed labelled connector carries the upsell framework (Spot · Build · Prove).
  - Niche scorecard as a table with 5-pip ratings. The pick row is tinted and tagged.
  - Price ladder as rising columns (`min-height` steps up), with the top rung outlined.
  - Upsell menu as a 3-column table: what you'll hear → what you build → the number to track.
  - Roadmap as 4 phase cards, each ending in a goal line, plus a 7-day strip. Work days are filled. Pickleball days use a hatched fill.
  - Scripts as pill tabs with a Copy button (`navigator.clipboard`).
  - Numbers:
    - A demos/month slider that drives the funnel bars, with ranges shown.
    - A Conservative/Base toggle for 6 stacked monthly bars, split one-time vs recurring.
    - A dashed coral line at the day-job benchmark.
    - 3 KPI cards: scenario, month-6 total, month-6 recurring.
  - Risks as a 2-column rule grid.
  - The week-1 checklist, persisted under one versioned `localStorage` key, with an n/N counter.
- **Palette and type**: paper `#F5F2EC`, ink `#11202B`, one cool accent (sea teal `#0E6E72`) for structure, and one warm accent (coral `#D9603B`) only for money. Use Fraunces for headings, IBM Plex Sans for body text and IBM Plex Mono for numbers. Avoid Inter, gradients and emoji.
- **Motion**: sections reveal on scroll (opacity plus 14px rise), chart bars animate their height, and everything is turned off under `prefers-reduced-motion`.
- **Data**: hard-code the projection arrays from the `execute_code` run that produced the md tables, as `[one_time, recurring]` per month. Check that each sum matches the md totals.

## Layout pitfalls (each cost a fix round)

- **Collapsed grid on mobile**: use `grid-template-columns: minmax(0,1fr)` and give the nav `min-width:0`. A plain `1fr` column grows to the min-content width of the nowrap chip row, and the whole page then overflows to about 1000px on a phone.
- **Connectors**: a connector class with `width:1px` also squeezes its labelled variant into a vertical stack of words. Set `width:auto` on the labelled variant.
- **Rating tables on phones**: a 6-column pip table overflows at 390px. Below 960px, swap the pips for the plain number (`.pips{display:none}.pn{display:inline}`) and tighten the cell padding.
- **Benchmark line in a bar chart**: give it `z-index:2` and `pointer-events:none`, and pin its label to the left, over the empty month-1 column. Otherwise the bars cover both the line and the label.
- **Reveal-on-scroll and full-page screenshots**: force `.rv` elements to `.in` before capturing, or every section below the fold renders blank.
