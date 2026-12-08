# Motion frame sequences from the 3D-projected kit (shots + b-roll)

Worked example: `sai-pms/crypto-penguin/src/{anim,seq_core,seq_room,seq_travel,seq_run}.py` (29 shots, 262 frames).

Use when the user wants every scene "in motion" as frames (no video yet), plus b-roll.

## Structure
- A shot = `@shot(name, nframes)` function `fn(i, n) -> svg string`; t = i/(n-1); time ts = i/12 s. Every parameter is a pure function of t, so any frame renders independently and in parallel (`multiprocessing.Pool`, 10 chromium workers, ~3.5 min for 262 frames).
- Draw at 12 fps, show on twos. Easing helpers (ease, ease_out, seg) plus `lerp_pose` over the character pose dict (arms, feet, tilt, turn, shades_dy, eyes).
- Shot list per beat: establishing, insert (chart), reaction medium, reaction close-up, b-roll cutaway. Each failed trade gets its own insert + reaction with escalating pose (frown -> hands on head -> slump/tears); the win gets insert + wide jump + front cam + face b-roll.
- Chart insert: monitor art takes `k` (0..1 reveals candles up to k, price and PnL), `pop`/`pop_t` (popup scale/opacity), plus cursor path, click ring, screen shake, flash.
- Motion recipes: waddle (feet swing + lift + tilt), jump (base lift sin arc), typing (alternate arm specs + keyboard key highlight), car (wheel `spin` param rotates the wheel decals, scrolling dashes on the road decal, props wrapped in z modulo a span, mirror-tiled parallax layers), champagne pop (cork ballistic arc + foam particles), passport stamp (scale-down ease_out + ring).
- Eyes under accessories: add an `eyes` pose key, draw only when the shades are slipped/lifted (shades_dy); enlarge 1.3x or they read as dots.
- Face close-up = crop the character SVG viewBox (x,y,w,h), keep the chin: crop from y~160.

## The perfection loop (build it before you iterate)
- Write `qa.py` (numpy+pillow) that scans every frame: expected count vs the shot registry (a chromium flake silently drops frames), size, black bands on all four edges, too dark/blown, frozen pairs, motion spikes, luminance flicker, a colour-keyed locator for the character (the yellow flower crown) to prove he is present and not cropped. Allow-list intentional flash/pop shots. Emit report.md/json plus a review board per shot (8 frames + motion-diff bars).
- `loop.py` = re-render chosen shots (`--force`) + QA, exit 1 on any FAIL. Cycle: run -> read report -> view boards with vision -> fix the top defects -> rerun only the touched shots; finish with a full re-render + QA, because shared code (monitor art, props) changes frames in other shots.
- Story continuity belongs in generators, not shots: one candle series per trade (shared prefix across idle -> lose/win) instead of independent charts per shot.
- Retry chromium renders (5x with backoff) and verify the PNG exists and is non-trivial; a skipped existing frame must not be counted as a failure.
- Automated checks do not see composition; always view boards. Layer a mosaic (middle frame of every shot) to judge cross-shot consistency.

## Pitfalls
- After patching a generator with string replace, grep that every statement you meant to keep (e.g. `s += c`) survived; a dropped line renders silently empty charts.
- Headless chromium `--window-size=1920,1080` sometimes yields a 56px black band at the bottom (intermittent). Render at 1920x1160 and crop with ffmpeg `crop=1920:1080:0:0`.
- A shell line ending in `&` is rejected by the terminal tool and the whole command (including patches before it) never runs; use `background=true`.
- Scan all frames for size and a bottom black band before reporting done; inspect filmstrips (tile a shot's frames) rather than single stills to judge motion.
- Do not export an MP4 animatic when the user said no video yet.
