---
name: hyperframes-kit-animatic
description: Use when staging a HyperFrames animatic from an SVG kit.
---

# HyperFrames animatic from a layered SVG kit + locked audio

Build step, per-shot files, seek-safe runtime and the verify loop. Reference build: `~/Projects/sai-pms/outputs/content/what-happens-if/ep01-quicksand/video/` (read its `SHOT-GUIDE.md` first; copy `tools/` and `shared/` for a new episode).

## Structure that works

- One sub-composition per shot (`compositions/sNN.html`, templated, `#sNN-root`), thin `index.html` with hosts on track 1 (`data-track-kind="graphics"`), one captions sub-composition on track 2, `<audio id>` on track 3. Root `data-duration` = frames / fps to 6 decimals, or the frame count drifts.
- Generate, never hand-write, the compositions: source per shot is `shots/sNN/stage.py` (markup) + `shots/sNN/anim.js` (timeline). A Python `assemble.py` inlines SVG and writes everything.
- Id prefix per instance = `sNN-` + original id, applied to `id=`, `url(#…)`, `href="#…"`. Prepending (not renaming) keeps kit JS that derives child ids from a root id working. Audit duplicates and dangling refs per file AND across all files: the page is assembled into one document.
- Shared JS loads once from `index.html` `<head>` (sub-comp scripts see the globals). Compile JSON (timeline, captions, rig manifests) into `shared/data/*.js`: no fetch at render time.
- World content goes in an inner `#sNN-cam` wrapper (camera + parallax); HUD in `#sNN-hud`. Never transform the timed host.

## Pitfalls hit (each cost a round)

- Kit SVG with `data-start` / `data-end` attributes: HyperFrames treats them as timed clips (lint `deprecated_data_end`). Rename on inline.
- A second named font family in SVG text (`Fredoka, 'Nunito'`) makes the compiler fetch it from Google Fonts. Strip it; bundle one font with `@font-face` in `index.html`.
- An FX asset that is staged but whose recipe is never built shows its peak frame (ghost element). Build it or hide it.
- Decide who owns each state. Static markup offset + GSAP `y` on the same thing double-applies (figure sunk twice). Keep statics at rest; the timeline owns depth.
- A `//` comment spliced into the middle of a JS call kills the shot silently (unregistered timeline, 45 s stall). Run `node --check` on every `anim.js` in the build.
- Paths hidden by `stroke-dashoffset` still paint round-cap dots: hold opacity 0 until the draw-on, or use a longer dash gap.
- `fromTo` chains: track the last value per element and set `immediateRender` only on the first tween of a property; call helpers in time order.
- Two props for one object (carried vs on the ground): swap on ONE frame, or both show.
- Zoomed shots: check HUD vs world overlap at the END zoom, not the rest zoom.

## Shared runtime before parallel shot polish

Give several animators everything shared first, so nobody touches `shared/`, `tools/` or the kit during their wave.

- Ambient loops: one `fromTo` over the whole clip with a FUNCTION ease returning `wave(T) - wave(T_start)`, `T` = film seconds. Seek-safe (ease(0) = 0), no `repeat`, and the loop does not restart at a cut between shots of one set.
- Put ambient, secondary motion and camera drift on WRAPPER groups (a `<g>` inserted round a rig part with its pivot, an extra div outside the camera). Never share a property with a pose or camera tween: overlap on one property is the one thing that breaks seeking.
- Out-of-order additions (idle blinks scheduled after the build): explicit `fromTo` with `immediateRender: false` that returns to the value in force at that time. Keep a log of expression / look / blink times on the rig so the scheduler can keep clear.
- Cross-shot transitions without moving cuts or audio: one table of windows (`pre` = next shot's picture starts early, `post` = previous lingers). Host `data-start` / `data-duration` grow by the window, the shot registers an OUTER timeline with its own timeline nested at `pre`, so cues stay shot-local. Hosts on two lanes, `z-index` descending so the earlier shot paints on top. Move the shot background off the composition root to an inner wrapper, or it hides the incoming shot.
- CSS `clip-path: url(#id)` on an HTML wrapper, with GSAP rotating the path inside the `<clipPath>`, works for a page peel. `clip-path: circle()` tweens as a string for an iris.
- Parallel-safe tools: build only the named shot, write atomically (tmp + `os.replace`), skip the write when content is unchanged, lock only the shared outputs. Snapshot from a MINI PROJECT (index with only the needed hosts, symlinks to shared / compositions / assets): about 1 s per frame instead of 4, and its own `.hyperframes` folder.
- Build-time checks that need the DOM: a flat page (shared scripts + each composition's template content in a hidden host) in `chromium --headless=new --dump-dom --virtual-time-budget`, seek each timeline per frame with gsap, write JSON into a `<pre>`. 20 shots in 3 s. Skip elements parked off screen when checking safe zones.
- Tile a contact sheet at 216 px or wider per frame and view it yourself; add a `--crop` option for close-ups of one character.

## Verify loop

1. `hyperframes lint` (wrap it: output is huge; group by rule), then `hyperframes check --json` and summarise findings.
2. `hyperframes snapshot --at t1,t2 --no-end -o dir` for stills in 15 to 40 s; look at them before any render.
3. Render detached in the background (`HYPERFRAMES_RENDER_DETACHED=1 … < /dev/null > log 2>&1`), about 8 min for 1500 frames of inline SVG at 1080x1920 (beginframe, 1 worker). Never `pkill -f hyperframes` while one runs: it cancels the render (`render_cancelled_by_sigterm`). Confirm the mp4 with `ffprobe -count_frames`.
4. Frames by index with ffmpeg `select=eq(n\,N)`, tile with `magick montage` (no PIL on this box; pass a real .ttf to `-font`). Midpoint + 3 frames after each cue per shot.
5. Seek-safety: one `snapshot --at` per frame in shuffled order vs the same frame of the mp4, PSNR >= 30 dB (H.264 4:2:0 gives about 36 dB when correct).
