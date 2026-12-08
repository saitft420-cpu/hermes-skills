---
name: fact-checked-video-script-styles
description: Use when writing multi-style health shorts, sourced.
---

# Fact-checked multi-style video scripts (body-extremes pattern)

Worked example: `outputs/content/body-extremes/ep01-no-water/` in sai-pms (SCRIPT.md v1, SCRIPT-STYLES.md, check_quotes_styles.py).

## Steps

1. Read the v1 script, its sources/ folder and its checker first. Keep v1 untouched; copy its fact rows verbatim (same numbers) into the new file so the new checker covers every claim.
2. Treat every visual as a claim. For each organ zoom, add a fact row (what the source supports) and an Avoid note for what it does not (no whole-brain shrink or swell, no thick blood, no blood-volume drop before the stage a source allows).
3. Save sources as `sources/<slug>.txt` with `URL:` and `FETCHED:` first lines; the checker rejects files without them and files no row cites.
4. Generate the markdown from a data file (beats, voice, zoom, HUD, facts) so word counts, times and gates are computed, never typed. Time = words x 0.4 s (150 wpm) + 0.3 s between lines.
5. The checker re-derives words, times, gate values and F-number references from the markdown itself, and also runs the old checker. Tamper-test it on a copy.
6. Lint with `scripts/ai_slop_lint.py`; the linter skips table cells, so also lint the voice lines alone (one paragraph per line) in a temp file. Fixes that worked: split thin sentences, avoid `0:00` clock strings in prose (write "first line" or "about 11 s"), break isocolon pairs with a name.

## Fetch pitfalls (this machine)

- `web_extract` with `char_limit` >= 50000 returned full NCBI Bookshelf StatPearls text (capped at 50,000 chars); a plain second call often returns a stub or a 403.
- NCBI table pages and PMC full text block curl (captcha); eutils efetch gives metadata only for closed-access PMC items. Save the abstract and say so in a NOTE: header.
- Old NASA NTRS documents: use `https://archive.org/stream/<id>/<id>_djvu.txt` (clean OCR spacing). The NTRS PDF through pdftotext is letter-spaced and breaks verbatim quotes.
- The browser tool may be unavailable (needs a Chromium default); do not plan on it.

## Domain notes (dehydration)

- Sources stage by % lost, not clock hours. Units mix body weight and body water.
- Tipton and Montgomery 2026 says circulating blood volume is protected first, so blood-volume visuals belong at the 8-10% stage or later.
- Second sources found: NASA NTRS 1974 review (Adolph/Marriott grades, 15% weight or 20% water), FAO water balance (15-25% body weight), StatPearls Adult Dehydration (ADH, tachycardia, brain-cell shrinkage).
