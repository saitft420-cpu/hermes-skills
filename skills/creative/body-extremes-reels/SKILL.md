---
name: body-extremes-reels
description: "Use when scripting Sai's body-under-extremes Reels."
---

# Body-under-extremes Reels (Sai's faceless money page)

This page exists to make money, so reach and retention come first. It is an English page for a global audience: 9:16 Reels/Shorts/TikTok, narrated by a voice with no face. The look is flat-vector, close to Kurzgesagt: navy and purple starry backgrounds, neon pink, orange and yellow organs, a cute flat character, and HUD panels (water meter, heart-rate line, counters). The camera zooms INSIDE the body to the organ each line is about.

Episode folders live at `~/Projects/sai-pms/outputs/content/body-extremes/epNN-<slug>/`. Worked examples:
- `ep01-no-water/`: `SCRIPT-DAY-BY-DAY.md` is the accepted format. `model.py` and `MODEL-RESULTS.md` are there too. `SCRIPT.md` and `SCRIPT-STYLES.md` are the rejected abstract drafts.
- `ep02-thai-cave/`: `SCRIPTS.md` holds 7 approaches.

## What Sai wants (standing preferences)

- **Use a real event and real place as the cold open.** State the place and date, then move slowly into what happens to the body, told DAY BY DAY. Each DAY card shows the outside view, then a zoom inside the body. Sai called the abstract drafts "so bad": a generic "you", %-stage ladders, Level 1-5 counters and organ control-room skits. Do not lead with them.
- **Put day labels on screen.** If sources only give % thresholds, build a sourced model that converts % lost into days (see `references/day-model.md`). Do not refuse day labels.
- **If the real event never reached the extreme, escalate honestly.** Use "Now imagine the last tap runs dry" plus a WHAT IF chip on screen.
- **Length is 60-75 s, about 150-185 words.** Hook payoff at 9-13 s, then a new open loop before 16 s. Never open on an intro or a recap.
- **Close with a comment question, then a tease for the next episode.** Check the tease against the previous episode's tease and the series order, because separate writers drifted ("no sleep" in one, "Everest" in the other).
- **When Sai asks to "see all your approaches",** give 6-7 complete scripts in a comparison table with a top pick and a runner-up. The day-by-day version should be the default pick. A cold open on the most shocking moment followed by a rewind is the usual runner-up.
- **Model rule:** script writing is video work, so it runs on Sonnet 5.5. From an Opus session, delegate with `delegate_task` and put this first in the child brief: "You ARE the writer, on Sonnet 5.5 by Sai's choice; do not delegate or relaunch."

## Procedure

1. **Brief the child completely.** Include:
   - Sai's preferences above and the previous episode files to read (read-only);
   - the output folder and file names;
   - the reference images (pass them through `images`);
   - the hook timing gates;
   - the skills to load: writing-video-scripts, ai-filter, grounded-citations;
   - an order to touch nothing else.
2. **Research before writing.**
   - Search for current news, with the month in the query.
   - Save every source as `sources/<slug>.txt` with `URL:` and `FETCHED:` header lines, as full text.
   - Put every conflict between sources (dates, distances, temperatures, name spellings, "no food" against reported snacks) in a Disputed table with both quotes, and keep it out of the voice.
   - Fetch tips are in `references/sourcing.md`.
3. **Treat every visual as a claim.** Each organ zoom needs a fact row, plus an Avoid note for what the source does not support. Physiology limits are in `references/physiology-notes.md`.
4. **Generate the markdown from data** (beats, voice, zoom, HUD, facts) so word counts and times are computed, never typed. Time = words × 0.4 s + 0.3 s between lines.
   - Beat table columns: time | on-screen marker | voice | outside visual | ZOOM inside | HUD | fact ids.
   - Also include: the fact table `| # | claim | verbatim quote | source file | URL |`, Lines avoided, Disputed, caption with hashtags, and 3 cover texts.
5. **Write `check_quotes.py`** in the episode folder. It must check:
   - source headers;
   - every quote verbatim, after normalising dashes, quote marks and whitespace;
   - that every fact id cited in the beats exists;
   - that each beat's voice matches its voice block;
   - the timing gates;
   - every number the voice states, against the model if there is one.
   
   Tamper-test it on a copy.
6. **Lint** with `scripts/ai_slop_lint.py`. It skips tables, so lint the voice lines alone in a temp file as well. Write `11 s`, not `0:11`, in prose (the linter reads clock strings as missing am/pm). Split thin sentences, and break tricolons and isocolon pairs.
7. **Verify before reporting:** run the checker and the model yourself. Then show Sai the full voice script of the pick plus one line per alternative, and the file via `MEDIA:`. Ask for one decision at a time: the script, then the voice, then assets.
8. **Asset design comes only after Sai picks a script.** It follows his reference images.

## Guardrails (advertisers and accuracy)

- **Health claims:** use reputable sources only (StatPearls/PMC, peer-reviewed papers, NHS, Mayo, Cleveland Clinic, NASA, IOM). Hedge once ("based on how fast a resting body loses water in this heat"), not on every line. Add an "Educational, not medical advice" chip.
- **Real people, minors and deaths:**
  - draw generic faceless figures, never a real likeness;
  - invent no dialogue and no inner thoughts; quote a real person only if a saved source gives the words verbatim;
  - give a death one plain, respectful beat with a name card, and dramatize nothing;
  - put drug names on screen only.
- **No gore,** no game-over or flatline gags, and no jokes after the severe stage.
- **Saving sources to a shared `sources/` folder makes older checkers fail** with "saved source not cited". Give each episode its own `sources/` folder, and copy any reused file into it.

## References

- `references/day-model.md`: converting % body-water loss into a day timeline (inputs, sensitivity, validation).
- `references/sourcing.md`: which sites need curl, `web_extract`, efetch or archive.org, and PDF handling.
- `references/physiology-notes.md`: what dehydration, starvation, hypoxia and cold sources do and do not support visually.
