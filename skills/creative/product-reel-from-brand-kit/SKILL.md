---
name: product-reel-from-brand-kit
description: Use when building a product video from a brand kit.
---

# Product reel from a brand kit

Class of task: "make a video for brand X using the brand kit" where assets are flat photos,
logo SVGs and a kit HTML, with no 3D model and no paid generators. Runs on the HyperFrames
studio at `~/Projects/sai-pms/pickle-blinders-kit/content-studio` (`npm run new-video -- <slug>`);
load `hyperframes`, `hyperframes-cli`, `motion-showreel` and `gsap` for composition rules (those
project skills live in `sai-pms/.claude/skills`, not this profile, so lessons live here).
Video work runs on Sonnet 5.5. When the user delegates fully ("give me your best"), decide,
build, verify and report; do not run the make-a-video interview gates.

## Procedure

1. **Find the kit.** `find ~ -iname '*brand*kit*'` (the folder may be spelled differently from
   the brand name the user typed). Read `src/*.template.html`: the CSS `:root` palette, font
   stack, voice lines, "don'ts", template layouts. Use the kit's exact copy lines, colours, logo
   SVGs (`assets/logo/*-{ink,white,pink}.svg`) and devices (slant tags, halftone, 30-degree
   slash). On-screen brand spelling follows the kit; tell the user if it differs from how they
   typed it.
2. **Inventory photos** with a labelled contact sheet (PIL via `uv run --with pillow`; ffmpeg
   `tile` fails on mixed sizes). Pick a hero with BOTH front and back views.
3. **Fonts:** fetch Google Fonts CSS with a Chrome user agent to get TTF URLs, download into
   `assets/fonts/`, write a local `fonts.css`.
4. **Build the plate** per [references/3d-product-plate.md](references/3d-product-plate.md)
   (rembg cutouts, mirrored back, height-field mesh, procedural fabric shader, offline
   Three.js render to MP4 + `camera.json`).
5. **Soundtrack** when no music source exists: synthesize in numpy/scipy at 128 BPM (drums,
   bass, pads, plucks, whooshes shaped by the plate's angular velocity, droplet blips) on a
   global beat grid with phase 0, so visual cues and audio share one `B = 60/128`.
6. **Compose** in one `index.html` (template `src/index.tmpl` + `tools/build.py` that bakes the
   camera JSON): plate `<video>`, clip layers per scene, HUD driven by a per-frame driver.
   Wipes are brand-angle slabs translated along the 30-degree normal.
7. **QA loop:** `npx hyperframes lint`; `npx hyperframes snapshot --at ... --no-end --describe
   false` for layout; draft render; 2fps contact sheet of the whole MP4 plus full-res frames at
   every hero moment and transition; fix; standard render; remux audio; `ebur128=peak=true`.
   Deliver to `~/Documents/<name>.mp4` and show it with MEDIA:.

## Pitfalls

- Give every readable phrase >= 3 beats (one big word + shirt card: floor 1.5 beats); a clean
  beat grid does not make a 0.9s two-line card legible. Check dwell on the contact sheet.
- Keep a product off a ground of its own colour (pink shirt on a pink panel vanishes); swap in
  another colourway.
- Big condensed words wider than the frame clip silently; ~236px max for a 9-letter word at
  1080 width, or split to two lines. A product layered over a background word should cover
  only its lower third.
- `loudnorm` then HyperFrames' AAC re-encode lands near -16.5 LUFS. Remux the master with
  `-af "volume=2.2dB,alimiter=limit=0.84:level=false,afade=..."` to reach -14 LUFS, peak
  under -0.5 dBFS.
- Wipe slabs must be rotated to the brand angle and sized to cover the rotated frame (offset
  ~3100px for 1080x1920) or bare corners show.
- A background job can notify late about a superseded attempt; check which output file
  exists before reacting.
- Report what is approximated (mirrored back view, synthesized audio, side views are shaded
  geometry) and what was not watched in real time.
