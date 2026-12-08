---
name: procedural-2d-cel-animation
description: "Use when building 90s-style 2D cel cartoon assets in code."
version: 1.0.0
metadata:
  hermes:
    tags: [animation, svg, cel, 2d, video, batang-90s, filipino]
---

# Procedural 2D cel animation (SVG -> chromium -> ffmpeg)

Covers Batang 90s / Balik Tanaw style episodes. Working implementation: `sai-pms/batang-90s/2d/` (lib/toon.py, face.py, cast.py, side.py, bg.py, props.py, lipsync.py; scenes/episode_sarangola.py, sound_sarangola.py). Read its README.md before extending; reuse the libs, do not restart.

All video work runs on Sonnet 5.5 (Sai's standing rule).

## User direction (always on)
- Sai rejected the 3D clay/toy look (Blender, procedural). Target is a 1990s TV cel cartoon/anime look, quality better than the low-res source. Reference: Sanmao ep. 1 on YouTube (original designs only, never copy its characters or backgrounds).
- Planned format: continuing ~1-minute story episodes with b-roll cutaways, so every asset must serve close-ups, 3/4, side, wide and insert shots.
- Keep iterating until it is genuinely best; judge by looking at renders, and say plainly what is still weak.

## Look rules
Flat fill + one hard shadow crescent (never gradients) on characters; outline = a dark shade of the fill, a bit heavier on the shadow side; painted backgrounds (soft gradients, brushy displacement filter, hard lit/shade planes); film grain, vignette and 0.5px blur in the final ffmpeg pass; earthy, desaturated palette plus the Balik Tanaw brand colours. Numbers and details in `references/cel-look-and-pipeline.md`.

## Procedure
1. Study the reference: `yt-dlp --no-playlist -f 134` (360p is enough), contact sheets with ffmpeg `fps=1/6,tile`, plus 40 consecutive frames to read the animation timing (twos, holds).
2. Write the style rules into a STYLE-BIBLE.md before drawing.
3. Build characters as one construction system (head family, ear, eye, hands) parameterised by a spec dict; vary age/build/hair/clothes. Test a 6-character sheet early, since cohesion problems only show side by side.
4. Add views in order of cost: front, profile + walk/run (phase 0..1), 3/4 head turn (slide and compress the features inside a head clip), then lip-sync visemes.
5. Build props and backgrounds per scene need, then a still look-test frame, then an animated shot, then the full episode.
6. Episode: camera keyframes with easing, bubbles in screen space (silent format), draw on twos at 12 fps, ffmpeg `fps=24,gblur,noise`. Synthesize the sound bed with numpy/scipy and mux with loudnorm.
7. Verify every stage by extracting frames and viewing them (contact sheets); never claim playback quality you did not watch.

## Pitfalls
- Parallel chromium screenshots hang unless each process gets its own `--user-data-dir`; a shared profile times out under multiprocessing.Pool.
- Python `str.replace` patches fail silently when the anchor text differs: grep the file for the new text right after every patch, or the old behaviour re-renders for minutes.
- Clamp the camera centre to `[960/z, W-960/z]`; a pan target past the world edge is silently clipped, so action placed there ends up off-frame. Place action inside the pannable area.
- Anchor close-ups and bubbles to the head top (`ground - height*scale`), not a guessed constant, or the face is cropped.
- Merge limb+finger parts into one silhouette (all outlines first, then all fills) so hands show no internal joint lines.
- Draw kites/props behind characters; draw strings from wrist coordinates exported by the character builder, not guessed positions.
- Set background building scale against character height early; a store the same height as a kid reads as a toy.
- Do not probe or contact-sheet an mp4 while the render/encode process is still running (moov atom missing); wait for the process to exit.
- Full-episode renders take ~5 min: run with terminal background=true + notify_on_complete and poll with short sleeps; a single foreground call stalls past ~7 min.
- Effects need a visible host: smear ghosts, snap bursts and landing dust only read if the camera frames that spot at that moment. Check the exact frame.
- Sound is synthesized (wind = filtered noise ramped by the story beat, whistles as glided sines): validate by spectrogram and ebur128 only, and tell the user it was not auditioned.
