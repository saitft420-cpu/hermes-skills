---
name: 3d-product-video
description: "Use when building 3D product/VSL videos from brand photos."
version: 1.0.0
author: Oikawa (built with Sai, Oct 2026)
license: MIT
metadata:
  hermes:
    tags: [video, 3d, hyperframes, three-js, vsl, brand, product]
    generated_by: skill-factory
---

# 3D Product & VSL Video (photos in, finished MP4 out)

Turns a brand kit plus a few product photos into vertical video, built and checked locally with no Blender, paid generator or stock music. Three formats: (1) a **360° + fabric-macro reel**, (2) a **narrated VSL** with word-synced captions, (3) a **cinematic 3D spot** (floating product, hard-cut macros, light leaks). First built for the Nalja brand kit (Oct 2026): `content-studio/video-projects/nalja-fly | nalja-vsl | nalja-spot`, finals in `~/Documents/Nalja-*.mp4`.

All video work runs on Sonnet 5.5 (Sai's standing rule). Load `hyperframes`, `hyperframes-cli`, `gsap` and `make-a-video` first. This skill adds the 3D, voiceover and QA layers they lack.

## When to Use
- A brand with a kit (palette, fonts, logo SVGs, voice rules) and product photos needs a video.
- Requests: 360° spin, zoom into fabric detail, VSL, product spot, "like this reference video".
- User says "go wild / best output": skip the interview, decide, state assumptions in the final message.

## Workflow

### Phase 0: Intake
1. Find the kit: `find ~ -iname '*brand*kit*'`. Keep the kit's spelling of the brand even if the user's differs (Nalja kit says NALJA), and tell them.
2. Read the kit template HTML for palette hex, fonts, voice rules, exact taglines, spec vocabulary and don'ts. Every on-screen word comes from there. Never invent claims, rankings or prices.
3. Fonts local: fetch the Google CSS with a Chrome user agent, download the `.ttf` URLs into `assets/fonts/`, write `fonts.css`.
4. `npm run new-video -- <slug>` in `content-studio`, then `rm` the starter `index.html`/`DESIGN.md` (write_file refuses to overwrite files it hasn't read).
5. Reference video attached: `ffprobe`; contact sheet (`fps=4,scale=216:-1,tile=10x6`); cut times (`select='gt(scene,0.25)',showinfo`); spectrogram (`showspectrumpic`). Take its grammar (shot rhythm, environment, leaks, held end). Never its content or logos.

### Phase 1: Cutouts
- Coloured product on plain bg: `rembg` (`isnet-general-use`) via `uv run --with rembg --with onnxruntime --with pillow --with numpy --with scipy`. Upscale 2x and unsharp first; keep the largest component; fill holes; extend colour outward with distance-transform indices to kill halos.
- White product on white bg: rembg fails. Use `cv2.grabCut` seeded from a coloured tee's silhouette (PR_BGD dilated 22, PR_FGD dilated 8, FGD eroded 14).
- Back view: mirror and fit to the front bbox; rebuild an occluded sleeve tip by mirroring across the body axis.
- Look at every cutout on a dark background before building on it.

### Phase 2: 3D plate
See `references/pipeline.md` (mesh, fabric shader, camera, floor, post) and `references/render.mjs` (frame renderer).
1. Height map from the mask (distance transform, blur, circular profile) saved as `height.f32` + `height.json`. Two-sided mesh from front and back textures.
2. **GPU flags are mandatory** for headless Chromium: `--use-angle=gl --use-gl=angle --ignore-gpu-blocklist`. The default is SwiftShader and far slower.
3. Page exposes `window.renderFrame(t, K, shutter, fps)` (K sub-frames averaged = motion blur) and `window.__ready`/`__meta`. Pipe PNGs to ffmpeg. Write per-frame camera JSON so HUD readouts and sound follow the real camera.
4. Render stills first (`--stills "1.2,5.5" --ss 1`), inspect, fix, only then run the full plate in the background (`terminal background=true notify=true`). 450-720 frames at K=4 takes 5-10 min.

### Phase 3: Composition (HyperFrames)
- The plate is one muted `<video data-start data-duration>`; text, tags, slabs and HUD sit on top as `.clip` layers with one paused GSAP timeline registered under the composition id.
- Brand motion: the 30° diagonal pink slab wipe (rotate -30, translate along the normal), slant tags (skewX -14 with counter-skewed span), halftone dots, dot grid, Fly Pink as the only accent, series colours only next to their product.
- Drive HUD text (timecode, rotation °, magnification ×, captions) from one per-frame driver tween, pure function of time.
- No `<br>`, no `Math.random`, no async timeline build. Split headline text into per-word `.wd` spans and reveal each at its spoken word time.
- Lint with `npx hyperframes lint` (duplicate-media and file-size warnings are fine).

### Phase 4: Sound
- Music is synthesized in numpy/scipy (kick, clap, hat, bass, pads, plucks, bells, risers, whooshes) on a fixed BPM grid. Put cuts on beats. Spin whoosh follows angular velocity; dive tone follows log zoom from the camera JSON.
- VSL: duck the music 0.6 and sfx 0.28 under the VO envelope (RMS 60 ms, attack 40 ms, release 280 ms), normalise buses separately, then sum.
- Loudness target -14 LUFS. HyperFrames re-encodes quieter by a different amount each project, so after the render remux `master.wav`: `ffmpeg -i render.mp4 -i master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -af "volume=<dB>,alimiter=limit=0.84:level=false"`. Measure with `ebur128=peak=true`, adjust `<dB>` (needed +2.2, 0, -0.1, -0.2 on four builds). Never trust a guess.

### Phase 5 (VSL only): Script, voice, captions
1. Script structure: hook (2-3 short lines) → pain (3-4 struck-through lines) → turn ("But you do care.") → product reveal → proof (fabric, finish) → use cases → range → offer → CTA → sign-off. Beats of 2-5 words, one exclamation max.
2. TTS: `hyperframes tts` needs `HYPERFRAMES_PYTHON` pointing at a venv with kokoro-onnx and soundfile (`uv venv ~/.hermes/cache/kokoro/.venv`). Models already cached at `~/.cache/hyperframes/tts/`. Use `am_michael`. Respell brand names phonetically ("Nahl-jah"). Generate one wav per line, trim edges, assemble with designed pauses, write `vo.json` (line start/end).
3. Word timings: `references/words.py` (faster-whisper on raw numpy audio; do not pass file paths, the PyAV path breaks). If counts differ from the display text, merge split words by hand, else fall back to proportional by character count.
4. Captions: per-line, current word highlighted, ink-on-light/paper-on-dark switched by scene.

### Phase 6: QA (non-negotiable)
1. `npx hyperframes snapshot --at t1,t2,...` for layout (about 15 s). Build contact sheets (`tools/sheet.py`) and look at them with the vision tool.
2. Full draft render, then ffmpeg-extract frames at every scene hero and transition and view them. Check: overflow, clipping, text over busy areas, white text on white, empty frames, strike timing.
3. Exposure: bright emissive + bloom blows wide shots out. Keep slab emissive ≤ ~1.1, bloom threshold 1.0, strength ≤ 0.2; check before the long render.
4. Standard render, remux audio, measure LUFS and peak, copy to `~/Documents/`.
5. Be honest in the report: what was not watched at speed, synthetic voice, approximations (mirrored back view, flat cutouts for non-hero colours).

## Launch-VSL recipe (music-driven, beam reveal -> 360 -> macro dive -> ability scenes)
Built as `nalja-launch` (60 s, 128 BPM). Reuse `video-projects/nalja-launch/` (tools/cues.py, src/plate.*.js, tools/synth_launch.py, tools/build_overlay.py) instead of starting over.
- Single timeline source: `cues.py` writes `src/cues.json` (bar/beat times). The three.js plate, the numpy score and the HTML overlay all read it; every cut and kick sits on the grid. Verify with a luma-jump vs low-passed-audio onset check (ffmpeg `signalstats` + scipy); target within one frame.
- `window.renderInfo(t)` returns camera/rotation/part screen positions without drawing. Dump it per frame to `plates/info.json` and drive HUD numbers and leader-line callouts from it.
- Beat-synced visuals: kick envelope `pl = exp(-phase*4.5)` drives fov punch, beam width, hole backlight, logo scale, floor rings.
- Per-ability visual idea that worked: breathable = holes backlit on every kick + 30-degree airflow streaks; quick dry = lens-shaded droplets born on half-beats, evaporate into mist; lightweight = floating shirt, weight drops out of the mix for one bar; premium finish = stitched hem macro with needle ticks on 16ths.
- Score: sidechain pads/bass off the kick list, snare/kick rolls into each drop, a `suck` reverse swell + one-bar gap before impacts, tone pitch tracking log camera distance during the dive.
- Never call a shirt cutout good until viewed on a dark ground; white-on-white cutouts often lose a sleeve.

## Problem-to-product reel recipe (drained world -> brush wipe -> brand world)
Built as `nalja-fabric-reel` (18 s, 120 BPM, script in its SCRIPT.md). Reuse its `src/plate.*.js` + `tools/synth_fabric.py`.
- Problem half: same shirt mesh with a `uGreyOn` state (plain grey cotton, no print, holes off), a wet patch from collar down (`uWetY`, `uWetSide` underarms, tide line), and vertex `uSag` (hem stretches, sleeves droop). The tee sinks one step per beat with an overshoot `spring()`.
- The turn: one screen-space 30° dry-brush wipe (`wipeEdge(gl_FragCoord)` in a shared GLSL snippet) used by EVERY material, so paper world and ink world swap along the same ragged edge; the Fly Pink bristle band is drawn in the final pass on that edge. Paper studio is computed in screen space too (`paperCyc`), so wall and floor never show a seam.
- Sound: the groove plays on a `muffle` bus low-passed at 520 Hz closing to 260 Hz as the shirt gets heavier, about 10 dB under the drop, hard cut to silence 1 s before the wipe. The opening of the spectrum IS the reveal.
- Labels are Ink slant tags over the problem (readable on grey and paper), Ink/Pink tags after. Keep labels at y >= 1520 in wide shots (hem sits about 1490).

## Whole collection on one mesh + licensed music (nalja-fabric-reel v2)
- Every colourway on the hero's 1:1 mesh: `tools/make_textures.py` warps each cutout onto the hero front texture with a thin-plate spline from arc-length-matched silhouettes (start at the collar, same winding) plus a 3x3 interior grid. Silhouette overlap came out 0.96 to 0.99.
- Back textures: for two-tone printed series, project the hero back onto its body-to-brush colour axis (t = 0..1), then repaint with the colourway's body and brush medians, keeping the hero's shading ratio. A 3D colour LUT turned Black/Lime into mud. Plain series: body colour times the blurred hero-back shading.
- Poster cutouts where a second shirt overlaps a sleeve: blend in the mirrored opposite sleeve over that region (x < 0.28, 0.08 < y < 0.56).
- Share geometry: build the extra shirts with `buildFace(sign, 2)` (half-res grid). Eight shirts render at about 0.4 s a frame with K=6.
- Portrait framing: a side-by-side pair of tees does not fit 9:16 at a readable size. Stack the pair vertically with a small diagonal offset; a 2x2 grid fits at camera distance about 9.6 (fov 24).
- Whip pans between groups: keep `shutterMul` at 1.2 or below and arrival spins at a half turn or less. With K sub-frames, fast spins strobe into ghost shirts.
- Leak and flash amps of 0.4 on dark collection shots bloom into a pink-white smear. Keep them at 0.2 or below there.
- Music: Mixkit (mixkit.co) works when Pixabay is stuck behind Cloudflare. Preview URLs are the full tracks (`assets.mixkit.co/music/<id>/<id>.mp3`). Its free licence allows social posts and online ads and lets you edit the track, but not remix it into a music-only release. Save the licence text next to the file.
- Pick tracks by measurement: per-2 s RMS curves and a log spectrogram show the intros, drops and stops. Fit a beat grid (librosa beats, a least-squares line, then phase-check against low-band onsets). Map video beat k to track beat k-offset so the track's own drop and stop land on the story beats. Splice the tail to a later beat at the same phrase position with a 20 ms equal-power crossfade. Checked: downbeats within 6 ms of the cut times.
- Low-pass the intro (2.4 kHz closing to 380 Hz) for the "heard through a wet towel" problem section; the drop arrives full-band.
- Per-frame screen positions (`renderInfo` dumped to `plates/info.json`) get inlined into the overlay by `tools/build_overlay.py`, so colour-name tags ride each shirt's hem. Centre them with `translateX(-50%)`; HyperFrames lint flags `offsetWidth` inside the timeline callback.

## Blender 1:1 garment mesh (real 3D, exports .blend/.glb/.fbx)
Pipeline lives in `content-studio/video-projects/nalja-mockup-3d/tools/` (`run.sh <poster> <name> cfg.json`). Blender 5.2 LTS is installed without root at `~/.local/opt/blender-*` and linked to `~/.local/bin/blender`. Steps: rembg cutouts → `geom.py` (sub-pixel contour + `triangle`; Poisson inflation `h = sqrt(u)` gives circular sections; local-thickness k flattens the torso, round sleeves; hem/cuffs are open Neumann edges) → `build_blend.py` → `compare.py` (ortho unlit vs source: IoU ~0.99, mean error ~3/255).
- Front UVs are the photo's pixel coords, which is why it is 1:1. Inset UVs ~5 px at the silhouette or the photo's anti-aliased edge smears into a dark side-seam streak.
- Taper open-edge heights to 0 over ~12 px next to closed seams. Never use Solidify `use_even_offset` on the thin corners: it shoots huge spikes.
- The photo has shading baked in: drop the lights (key ~60 W) and calibrate `exposure` so the lit front matches the photo mean (+0.2). Use the Standard view transform for exact brand colours.
- **Render speed:** GPU prefs are not saved in the .blend, so set OptiX in every script. Apply Subsurf/Solidify once before rendering animation: live Subsurf re-evaluates on one CPU thread every frame (31 s/frame, GPU idle). Use the OptiX denoiser (CPU OIDN added 10 s). Result: 42 s → 0.7 s/frame. Profile by timing 1 spp against 48 spp: if they are equal, sampling isn't the bottleneck.
- Don't `pkill -f <script>` in the same shell line that names the script; it kills its own command.

## Pitfalls
- A `--name` without `.mp4` makes ffmpeg fail with an EPIPE crash at frame 0.
- `url()` in CSS resolves from the CSS file's folder; check fonts load in a plain browser too.
- `write_file` refuses to overwrite unread files: `rm` the starter or read it first.
- White shirt cutouts: rembg returns tiny fragments; use grabCut.
- Reflector floors show through low macro angles: `floor.visible = wide`.
- Small body text vanishes over white macros: put it on an ink or paper plate.
- Ink display text over a dark floor is unreadable: use paper/blush with a soft shadow.
- Background-process completion notices arrive after the work is done; don't redo anything.
- `ShaderPass` and `Reflector` CLONE their uniforms: a shared `{ value }` object (e.g. a wipe position) does not reach them. Set `finalPass.uniforms.X.value` and `floor.material.uniforms.X.value` every frame. Plain `ShaderMaterial`s do share.
- Flash and light leak on the same frame as a light-to-dark world change blow out the frame. Start the leak after the wipe finishes and keep the flash at 0.3 or below.
- Additive mist point sprites under bloom read as hot white blobs on a macro. Keep alpha about 0.06 and the sprites large.
- Any logo that animates in during a wipe gets half-hidden on the light side. Start it after the wipe ends.
- Skill saves can truncate if the body is cut mid-write; re-read after create.

## Related
- `hyperframes`, `hyperframes-cli`, `gsap`, `make-a-video`, `motion-showreel`, `video-storytelling`
- `references/pipeline.md`, `references/render.mjs`, `references/words.py`
