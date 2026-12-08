---
name: body-extremes-real-event-scripts
description: Use when scripting a real event for body-extremes videos.
---

# Real-event body-extremes scripts (workflow from Ep 2, Tham Luang)

1. **Read Ep 1 format first** (`outputs/content/body-extremes/ep01-no-water/SCRIPT-DAY-BY-DAY.md`, `reach-and-packaging.md`). Real place and date as the cold open, then DAY N cards: outside view plus a zoom inside the body.
2. **Fetch sources into `sources/<slug>.txt`** with `URL:` and `FETCHED:` header lines.
   - Plain curl with a browser UA plus a stdlib HTMLParser text strip works for BBC, CNN, Guardian, Straits Times, LA Times, Medscape, Live Science, Wikipedia.
   - NEJM and Reuters return 403 to curl: use `web_extract` and say so in the file header.
   - NCBI/PMC pages block curl: use NCBI efetch (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=<PMCID>&retmode=xml`) and strip tags. Bookshelf/StatPearls pages only come through `web_extract`.
   - PDFs: `pdftotext` WITHOUT `-layout` for tables (layout interleaves columns).
   - Re-use Ep 1's Tipton and Montgomery 2026 file (`ep01-no-water/sources/exphysiol-survival-fluid-food.txt`) for starvation and metabolic-rate claims.
3. **Keep facts, scripts and builder as data** (Python dicts), generate `SCRIPTS.md` from them, so timings, fact refs and voice blocks never drift. Each script: `voice` fenced block plus beat table (time, marker, voice, outside, zoom, HUD, fact ids).
4. **`check_quotes.py`** in the episode folder: source headers, every fact and disputed quote verbatim (normalise dashes, quotes, whitespace), fact ids cited in beats exist, beat voice equals voice block, timing gates (150 wpm + 0.3 s gaps; 60-75 s; 150-185 words; payoff ends 9-13 s; loop starts under 16 s; question under 25 s). Run a negative test (alter one quote) to prove it fails.
5. **Lint**: `python3 scripts/ai_slop_lint.py SCRIPTS.md` (tables, fences and blockquotes are skipped), then lint the voice lines separately as a plain `job: tell` file. Spelled numbers and 'Day two' count as carriers for thin-sentence; 'Thin, hungry, alive' trips tricolon; two sentences opening 'A diver... A voice...' trip isocolon-pair; clock times need am/pm, so write '9 s' not '0:09' in prose.
6. **Accuracy traps seen**: sources disagree on distance, date of the oxygen reading, hypothermia temperature, spelling and age of the diver who died; 'no food' versus birthday snacks; no source reports cold before the dive-out. Put each conflict in a disputed table with both quotes and keep it out of the voice.
7. **Sensitivity**: minors and deaths. Generic faceless figures, no real photos, no invented dialogue or thoughts, one plain memorial beat with name and date, drug names on screen only, memorial text on the end card.
