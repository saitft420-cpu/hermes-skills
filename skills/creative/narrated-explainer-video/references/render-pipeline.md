# Code-rendered flat-vector animation (pycairo)

Run with `uv run --with pycairo --with pillow --with numpy python render.py …`. It renders about 70 frames/s per core, so a full 2.5-minute video takes about 1 minute on 11 workers.

## Architecture (see ep01-video/render.py)
- **`frame(t)`** draws, in order:
  1. the background: navy gradient, drifting stars, vignette;
  2. each scene function inside a `Layer` group, with a crossfade and a slight zoom at scene boundaries;
  3. the series tag;
  4. captions;
  5. the end fade.
- **Timing:** scene functions are pure functions of absolute time `t`, using these helpers:
  - `L(scene,line)`: start of a line;
  - `Wd(scene,line,needle)`: start of the first spoken word containing the needle;
  - `P(t,t0,dur,ease)`: eased 0..1 progress.

  Fade elements out explicitly so phases don't pile up.
- **Text:** Pillow renders each string once (cached) into a premultiplied BGRA cairo surface. Fonts are Nunito (variable `wght`) for UI and captions and Fredoka for titles; the OFL font files live in `~/.local/share/fonts/explainer/`.
- **Reusable drawables:**
  - `character()`: pill body, blinking eyes, moods (happy/surprised/tired/none), hats (salakot/straw/milcap), arms (point/fist/hoe/backpack), flag patch
  - `landlord`; accurate `ph_flag`, `kr_flag`, `us_flag`
  - props: coins and gold columns, book, medal, `rules_card` (with flip), hacienda, shield, government building, stamp, schoolhouse, palm
  - `document`, with strike-through and a paper-ball crumple
  - galleon with Cross of Burgundy sails
  - isometric `board()`
  - Korea and PH maps from lon/lat polygons; pie slice; X-mark
- **Captions:**
  - Caption tokens are aligned to TTS word timings with difflib; replace-blocks spread their time evenly.
  - They're chunked into at most 2 rows of at most 24 characters.
  - The current word is yellow, past words white, upcoming words at 55% opacity.

## Layout budget (1080×1920)
- Content: y about 330–1340. Captions: box bottom at y=1515. Facebook UI covers the top 250px and the bottom 400px.
- Keep big labels off the paths of growing objects, and check the end state of every growth animation in preview.

## Robustness
- Guard `Layer` against scale values near zero or non-finite: draw nothing when `|sc| < 1e-3`. A `back()` ease or a scale-from-0 pop gives a near-singular matrix on one exact frame. cairo then raises `NO_MEMORY` at `paint_with_alpha`, which kills the multiprocessing pool with a pickling error that hides the real frame.
- Before every full render after re-timing (a new voice or a script edit), scan the frames in parallel: a `Pool(11)` maps `frame(f/FPS)` over every 2nd frame, catches exceptions and reports `(t, error, last traceback lines)`. It takes about 30 s and finds the bad frame directly.

## Review loop
1. Run `render.py preview 4 13.9 37 …`.
2. Run `sheet.py out.png <pngs>` to build a 4-column contact sheet.
3. Inspect it with vision for overlaps, clipped text, tofu glyphs and off-screen maps.
4. Patch and re-preview.

Repeat the check on frames pulled from the final MP4.

## Animation quality checklist (Sai wants the best possible animation)

Check each item on frames pulled from the encoded MP4, before scoring any critique round.

- **Fill the frame.** Give each beat one dominant hero element that takes 40 to 60% of the safe area (y about 250 to 1520). A small graphic band above a navy void reads as empty.
- **Depth.** Use 3 parallax layers (far texture and particles, mid set dressing, foreground hero), contact shadows, a vignette, and a slow camera drift with eased push-ins on key words. A semi-transparent backdrop slab reads as muddy, not deep.
- **No text on text.** Never let a stamp, pill or label land on a title or another label: put a date stamp in an empty corner of the page, and make a word stamp (INSTITUSYON) clear the book title. Art text must never repeat the caption.
- **Margins and size.** Keep text at least 60 px from the left and right edges, and make every label at least 44 px tall at 1080 wide with full contrast (no grey-on-navy pills).
- **One focus at a time.** When gauges, pills, crowds and documents share a side, stage them in sequence or fade the old focus out before the next arrives. A data grid gets its own clear area, with its number beside it and not on it.
- **Captions.** Chunk by phrase (break at commas and clause boundaries, 4 to 7 words, up to 2 rows), never mid-phrase or on a function word, and keep the spoken line at full opacity.
- **Living characters.** Use idle bob, blinks, anticipation and overshoot on entrances, staggered group reveals (2 to 4 frames), and height and hue jitter in crowds. Identical static clones read as clip art.
- **One continuous world.** Match-cut or morph between scenes and carry one object across the cuts. Recur the series metaphor prop (the "patakaran ng laro" board) instead of opening each scene on a fresh layout.
- **End card.** Hold it for at least 1.5 s, and keep it clear of the caption.

## Video encode
Each worker pipes raw BGRA into its own `ffmpeg -f rawvideo … -c:v libx264 -crf 17 -pix_fmt yuv420p seg_k.mp4`; the segments are joined with the concat demuxer (`-c copy`).

## Ep 2 "go wild" layer (see ep02-video/render.py)
- **Shared code:** put Ep 1's primitives in `base.py` and keep the episode's scenes in `render.py` (`from base import *`). Never name a helper `H`, `W` or `FPS`. The star import brings in `H`=1920, and shadowing it silently breaks every `H` used as height (gradients, grain, vignette).
- **Whip-pan on the downbeat:** render the scene into a group (`push_group`/`pop_group`). Paint it at `dx` plus 3 trailing copies 46 px apart (alpha .35/.25/.18). The outgoing scene uses `ease_in` over 0.22 s and the incoming one `ease_out`. Crossfade only into and out of calm scenes such as the book.
- **Depth for free:** a scene-wide contact shadow, `ctx.translate(dx+3, 9); set_source_rgba(0,0,0.05,0.22); ctx.mask(pat)`. Larger offsets (6, 16) ghost the text. A faint ruled "ledger page" backdrop that stays still under whips makes the episode read as one continuous world.
- **Film grain:** use 24 seeded 270×480 noise tiles, scaled up with `FILTER_NEAREST` and painted with `OPERATOR_OVERLAY` at alpha ≤ 0.07. Grain inflates bitrate: at 0.10 and crf 17 a 3:20 episode was 250 MB (10 Mbps). For the final encode, re-encode the silent master at `-preset slow -crf 23`.
- **Render time:** whips plus the shadow mask take about 4 min per 3:20 on 11 workers. A full render plus mux can exceed the 10-minute foreground cap, so run it in the background with an absolute `uv` path (`~/.hermes/bin/uv`).
- **Review evidence:** besides the contact sheets, pull 0.7 s frame strips (`fps=15,tile=10x1`) across every whip from the encoded MP4. That's where stuck layers and black flashes show up.
