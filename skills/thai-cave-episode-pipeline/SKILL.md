---
name: thai-cave-episode-pipeline
description: Use when writing a Tham Luang thriller episode (ep0N).
---

# Tham Luang thriller episode pipeline

Folder: `outputs/content/body-extremes/thai-cave-series/ep0N-thriller/`.

1. Freeze `SCRIPT.md` as `SCRIPT-vK.md` before any edit.
2. Research: save full text to `sources/<slug>.txt` with `URL:` and `FETCHED:` headers (`ep01-thriller/tools/fetch_src.py slug url`). Every new source must be linked from a `FACT-ROWS-EP0N.md` row, or `check_quotes.py` fails on it.
3. Rows: copy `ep04-thriller/tools/build_fact_rows_ep04.py`. Quotes must be verbatim substrings of the listed sources (curly quotes, dashes and asterisks are normalised; a quote ending where the source continues with a comma or closing quote must omit the final punctuation). Use unique ID letters and a D-number range per episode (EP4 Q/D60-65, EP5 W/D70-75) so parallel work cannot collide.
4. Content: `content.py` (one dict per beat: d, s, side, n, v, f, t, para_end). Every sentence needs a trace row keyed by its first words; a quote that contains a full stop needs a second trace row for the part after it.
5. Build and gates: `python3 build_ep0N.py && python3 check_ep0N.py && python3 build_ep0N.py` (the second build writes the gates into SCRIPT.md). Gates are code, not judgment; tier-1 lint hits are the only lint failure.
6. T2: `python3 critic/run_round.py R --t2only` (run with the terminal tool, background=true, notify_on_complete). Bar: question in 3 of 3 and at least 6 of 7 key points in each. Fix and re-run once only if all 3 readers name the same line. Update `KEY_POINTS` in `run_round.py` whenever a tested line changes.
7. Lessons from EP1-EP5: readers flag standalone context or recap lines, outside scene-setting between a hook and the action, stacks of clock times and titles, undated book-extract tangents placed at an ending, and farmer or official side beats. Fold context into the question sentence, fold weather into the action sentence, cut numbers, end on a dated clock.
8. Fact-stat beats (cave length, widths, depths) read as a data pause to 3 of 3 T2 readers and drop out of retells even with two numbers; the tester sees no animation. Give a stat beat one number plus an image, keep widths and depths on the picture, and expect the added key point to fail a text-only T2. Cave distances split into two source groups (about 2.4 km vs 4-4.7 km to the boys): never voice them (see ep01-thriller/CAVE-STRUCTURE.md, D110-D116). `tools/build_series_html.py` regenerates SERIES-SCRIPT.html and ep01-thriller/EP01-SCRIPT.html from the VOICE blocks.
