---
name: body-extremes-video-scripts
description: "Use when scripting Body Under Extremes page videos."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [Content, Video, Script, Health, Fact-checking, Faceless]
    related_skills: [writing-video-scripts, ai-filter, grounded-citations, history-explainer-videos]
---

# Body-extremes video scripts

Sai's monetization page is a faceless English page called "Your Body Under Extremes", made for a global audience. Videos are 9:16 with burned-in captions. The look is flat vector in the Kurzgesagt mould: navy/purple starry backgrounds, neon organs, cute generic characters, a HUD/dashboard (meters, heart line), and camera zooms INSIDE the body to the organ each line is about. Work lives in `~/Projects/sai-pms/outputs/content/body-extremes/<epNN-slug>/` or `<series-slug>/`.

## When to Use

Use this skill whenever Sai asks for an idea list, a script, a series plan, a script style, or research for the body-extremes page, whether the subject is a body-under-X topic (no water, no sleep) or a real survival event (the Tham Luang cave rescue, for example). For his Filipino history page, use `history-explainer-videos` instead.

## Standing preferences (always apply)

- **Story first, then the body.** Open on a real place, real date and real event, told concretely, with tension and sensory detail. Then move into what happens inside the body. In a real-event series the true story is the spine, in strict chronological order. Each body explanation is a short insert that reacts to the story moment it follows (the food insert while they sleep, the water insert where they find water). It is never a parallel lecture. When Sai asks for "no food and water", cover both. If the people had water, frame the water physiology as what *would* happen if it ran out, and never imply they were dehydrated or starving. Sai rejected abstract formats outright: a generic "you" with no setting, %-stage ladders, "Level 1-5" damage reports, and organs-as-characters control rooms. Don't offer them again unless he asks.
- **Day-by-day framing** (DAY 1, DAY 2...) is his preferred spine. Physiology sources stage by % lost, not by clock, so derive day labels from a sourced model (see `references/day-by-day-model.md`) and state the assumption once in the voice. Don't hedge every line.
- **Real events become day-by-day thriller series.** The series asks how they survived, what happened inside, and how the rescue was planned and carried out, not "what does your body do". Cross-cut INSIDE and OUTSIDE under an on-screen DAY counter, with visible ticking clocks (rain, water level, oxygen, forecast, hours gone), dramatic irony (outside doesn't know they're alive) and a cliffhanger on every episode. The body appears only where it raises a stake (water vs food, low oxygen, cold-water dive, sedation), in one or two pictured sentences. Start a few hours to a day BEFORE the event. Episodes run 2:15-3:00 (~360-420 words at ~161 wpm). Each must stand alone for a cold viewer: hook first, then at most one context line, never a recap opener. Build a day ledger before the plan, and split episodes so no two consecutive days share a shape. Arrangement rules: `references/real-event-thriller.md`.
- **Depth vs. length.** A 2:00 story episode leaves only ~90 words for the body, which is too few for a Kurzgesagt-style zoom from person to organ to cell to molecule. When Sai wants more Kurzgesagt depth, offer a 2:30-3:00 cut (~450 words; Reels and Shorts allow 3 min). Keep the 2:00 version frozen as a fallback, and let him choose.
- **Narration copies the Kurzgesagt voice.** Use the measured style guide at `outputs/content/body-extremes/thai-cave-series/style/KURZGESAGT-STYLE-GUIDE.md` with its `style/analysis/score_script.py`. It is calm and curious, puts a short landing after a mid-length sentence, rounds big numbers but keeps exact figures for people and dates, and allows at most 1-2 wry asides, aimed at biology and never at people. Capture their techniques; never copy their sentences.
- **If the event never reached the extreme, frame the escalation as "Now imagine..."** and add a WHAT IF chip. Never imply a real place hit zero water, zero food, and so on.
- **Model rule:** script writing and research run on Sonnet 5.5 through `delegate_task` unless Sai names another model. Put "You ARE the writer, on Sonnet 5.5 by Sai's choice; do not delegate" at the top of every brief.

## Procedure

1. **Research before writing, run in parallel** with one child per stream:
   - (a) the event timeline as a master table: date | time | event | body angle | fact IDs | confidence, plus the disputed details and a list of vivid sourced "scene details";
   - (b) the voice/style guide, if none exists for the format yet;
   - (c) the physiology sources for the body angle.

   Every source is saved full-text as `sources/<slug>.txt` with `URL:`/`FETCHED:` header lines. Fetch recipes: `references/source-fetching.md`.
2. **Present the series plan + Episode 1 first,** and write the remaining episodes only after Sai approves Ep 1. He has rejected whole drafts before, so batch-writing every episode wastes the run. Exception: under a standing "don't stop till I'm satisfied" goal with no reply, once Ep 1 has passed its retell, draft the rest so he can judge the whole series in one read. Use the cheap mode (one retell round per episode, no judge loops), and freeze every current version before touching it.
3. **Brief the writer with Sai's taste** (the standing preferences above) plus every input path, read-only. Tell the child not to create or edit skills, because findings come back in the reply and the parent updates this skill.
4. **Verify before reporting.** Re-run the checker (every quote in its saved source, every cited fact ID exists, word counts and timing gates computed by code) and `scripts/ai_slop_lint.py`. Then read the script yourself as a viewer:
   - The story order is chronological. Don't describe a flood before they walk in.
   - A body-science block never stalls the story before the event starts. Place the physiology where the body actually starts using it, e.g. the fuel depot after the first night, not before entry.

   Say which fixes you'd make, and why, when you present it.
5. **"Make it perfect" loops.** Sai's "perfect" means the writing, the arrangement and whether the one message lands after one listen. It does not mean an AI score; tell him that plainly.
   - Before writing, write the one-sentence message and 5-7 retell points, and reverse-outline 2-3 of the closest Kurzgesagt transcripts (the function of each sentence).
   - Test each round with a cold-viewer retell (x3), the 20-item checklist, and, for story-first scripts, two story-craft judges, all as fresh `hermes chat` processes. Gate each round with the code checks. Stop when every bar passes twice in a row; cap at 4-6 rounds.
   - Never use an open 1-10 "Kurzgesagt-likeness" rating or a blind line-up against real Kurzgesagt excerpts as the bar. Both plateau or judge the genre, not the writing.
   - When rounds plateau, read the outputs yourself and send the writer a numbered editorial fix list built from the lines the judges agree on. Don't run more identical rounds.
   - AI judges top out around 8/10 on tension and clarity for a fact-bound true story, and later rounds move scores about a point either way. Once the retell passes and the judges stall, stop looping and put the full script in front of Sai: his read is the bar. If the judges keep naming a pattern rather than a line (three days in a row with the same beat), the fix is a structural change to the episode split; propose it.
   - If Sai doesn't answer a decision and the standing goal says to keep going, take the stated recommendation, freeze the current version first so it can be reverted, and say which defaults you assumed.
   - Previews cost no ElevenLabs credits on this page (Sai said no). Use a free local TTS only, and only if he asks to hear it.
   - Test design, bars, pitfalls and retell lessons: `references/script-test-loops.md`. `../check_quotes.py` accepts sources linked from `ep*/FACT-ROWS-*.md`.
6. **Show scripts in chat as a table:** time | voice | on screen (outside → inside the body). Add the hook alternative and 3-4 decisions for Sai. Link the file with `MEDIA:`.
7. **Copy any generator scripts a child left in `~/.hermes/cache/scratch/`** into the project's `tools/`, because scratch is pruned after 24 h.

## Accuracy rules

- **Treat every visual as a claim.** Each organ zoom needs a fact row, plus an Avoid note for what the source doesn't support. Examples: no whole-brain shrinking or swelling; no "thick blood" from a livestock source; no blood-volume drop before the stage a source allows; skin shown with the pinch test.
- **Units:** track % body weight and % body water separately, and name the unit in the voice.
- **Keep disputed details out of the voice,** with both quotes kept in a disputed table (e.g. "no food" vs. reported snacks becomes "almost no food"). Prefer two sources for any key fact.
- **Timing gates:** hook payoff by about 9-13 s, a new open loop before about 16 s, never open on an intro or recap (see `history-explainer-videos/references/reach-and-packaging.md`). Compute word counts and times with code.

## Real people (minors, deaths)

- Use generic faceless figures with no real likeness.
- Never invent dialogue or inner thoughts. Quote only what a saved source has verbatim.
- "You" is only ever a hypothetical body, never a named child.
- A rescuer's death gets one plain line plus a name card. No hook and no cliffhanger is built on a death, and the end card carries the memorial.
- Drug names appear on-screen only (ad policy); the voice says "anesthetized".
- For people who died later, give the year and age and no cause.

## References

- `references/day-by-day-model.md`: turning % loss into day labels with a sourced water/energy model.
- `references/source-fetching.md`: per-site fetch recipes, quote-checker spec, lint quirks.
- `references/kurzgesagt-voice.md`: measured Kurzgesagt numbers, the arrangement (story/body weave, metaphor, zoom depth), and critic-flagged pastiche formulas.
- `references/script-test-loops.md`: the revision-loop tests that work (retell, checklist, story judges), the ones that mislead, and the retell lessons.
- `references/real-event-thriller.md`: day ledger, dating rules for inside events, inside/outside cross-cut, per-day shapes, quote handling and cliffhanger rules for real-event thriller episodes.
- Worked examples: `body-extremes/ep01-no-water/` (model, day-by-day script) and `body-extremes/thai-cave-series/` (RESEARCH-TIMELINE, SERIES-PLAN, style guide, ep01).
