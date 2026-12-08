---
name: side-business-planning
description: "Use when turning a money-making idea into a business plan."
---

# Side-business planning (idea or video → tailored business plan)

Sai sends a "make money with X" video/post/idea and asks for a business plan "from mapping, business modeling, step by step, clear and well organized". The deliverable is a plan HE can execute, not a summary of the source.

## Procedure

1. **Get the full source.** The attached URL context is truncated (~800 tokens). For YouTube, pull the whole transcript:
   `cd ~/.hermes/cache/scratch && uv run --with youtube-transcript-api python ~/.hermes/skills/media/youtube-content/scripts/fetch_transcript.py "<url>" --text-only --timestamps > tx.txt`
   (No Hermes source checkout needed; `uv run --with` gives the dependency ad hoc.) Read the whole thing; the frameworks and numbers usually sit in the second half.
2. **Extract the method**: the steps, the named frameworks, every stat/number the creator cites (attribute them to the creator), the pricing, the tools. Drop the creator's community/course plugs.
3. **Adapt to the user before choosing anything.** Read memory for their location, currency, day-job pay (convert to monthly and use it as the "replace the job" benchmark), weekly schedule, and work background. Check their task board for existing work that can double as a first portfolio piece or practice run and link it.
4. **Pick the niche with a scorecard**: the source's own filters + a "Sai's access" column (can he walk in, does his skill set fit the upsell). Score 3–5 candidates, pick one, and say why in 3–4 bullets. Put warm-network niches (pickleball, friends' brands) down as practice, not revenue, unless they score highest.
5. **Compute the numbers in code** (execute_code), never by hand: funnel (demos → replies → closes) and a month-by-month projection in two scenarios (conservative/base), with recurring revenue called out and compared to the day-job benchmark. State every rate and price as an assumption to replace with real data.
6. **Write the plan** to `sai-pms/04-resources/<business-slug>/business-plan.md` using the section order below.
7. **Draw the map** as a small HTML widget in the same folder and show it inline with `::preview{file=...}`, using theme vars (`var(--card)`, `var(--border)`, `var(--accent)`, `var(--muted-foreground)`), with no own background or fonts. A flow of stages (find → qualify → build → pitch → offer 1 → offer 2 → retainer → flywheel) with prices on the money stages.
8. **Lint**: `uv run python scripts/ai_slop_lint.py <file>` in sai-pms; fix tier1/tier2 hits.
9. **Board**: open a new issue under the "Making money" project (state Todo) with Why, "Done when" (first concrete milestones: portfolio piece live, N outreach sent, first client, first recurring offer), and open questions. Lint the body first. Use the linear-board skill.
10. **Reply**: link the .md via MEDIA:, show the map preview, then summarize the source method in 4–5 lines and the key decisions made for Sai (niche, price ladder, projection headline). Flag that rates and prices are assumptions.
11. **Scannable artifact (common follow-up: "a smooth artifact, easy to understand, easy to scan").** Build ONE standalone page `<folder>/<Business Name> Plan.html` from the same plan: same sections, same numbers, no new claims. Layout, interactions and the headless check are in `references/plan-artifact.md`; run `scripts/check_artifact.py` (desktop + 390px phone screenshots, console errors, horizontal-overflow list) and look at the screenshots before replying. Reply with MEDIA: only (a full page is too tall for an inline preview), a short list of what each section does, and what was verified.

## Plan section order

1. Source in one page: a table of steps / what the creator says / why it works, plus practical details from any demo
2. Business map (ASCII flow in the md; the HTML widget is the visual version)
3. Niche scorecard + pick
4. Business model canvas as a table (customer, problem, value prop, channels, revenue, activities, resources, costs, advantage) + price ladder in ₱ + upsell menu (pain → offer → one number to track)
5. Step-by-step roadmap in phases (Week 1 setup, weeks 2–4, weeks 5–8, months 3–6) with a target per phase and a weekly rhythm table that fits around the job and pickleball
6. Ready-to-send scripts (cold message, walk-in line, follow-ups, upsell pitch)
7. Numbers: funnel, two projection tables, weekly KPIs
8. Risks and rules table
9. This week's checklist

## Pitfalls

- **Don't carry US stats into PH unchecked.** Creators cite US numbers (e.g. % of small businesses without websites). Many PH local businesses run on Facebook pages and don't value a website, so prefer niches whose customers search Google from abroad (tourism, dive, resorts) or say why the stat still holds.
- **Check hosting terms for client work.** Vercel Hobby is non-commercial. Put live client sites on Cloudflare Pages (free, commercial OK) or Vercel Pro, and bill domains to the client.
- **Unsolicited demos using a real brand need guardrails.** Label them "concept, not affiliated", block search indexing, take them down on request. Claude artifacts refuse real brand names/logos, so demos need a real host (or the here-now skill).
- **Free work needs a written trade**: limit it to the first 1–2 clients, in exchange for a case study, testimonial and referrals, or it never converts.
- **Size the time budget to a person with a day job** (~10–12 h/week) and say what to cut if it overruns.
