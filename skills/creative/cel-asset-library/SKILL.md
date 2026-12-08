---
name: cel-asset-library
description: "Use when building cel-style cartoon asset libraries."
version: 1.0.0
metadata:
  hermes:
    tags: [2d, svg, cel-animation, assets, props, characters, reference-study]
---

# Cel-style asset library (reference footage in, SVG/PNG assets out)

Procedural 2D vector pipeline: Python writes SVG strings, headless chromium rasterises them, ImageMagick builds sheets. No Blender, no paid generators. Built for Sai's Batang 90s project (`sai-pms/batang-90s/2d/`); the layout works for any period cartoon.

## Standing user preferences (apply every time)
- Assets and props come FIRST. Do not render video or build storyboards until the user says the library is done. (Producing a full animated episode when asked only for assets was the wrong sequence.)
- Style target is the project's own references. For Batang 90s that is flat cel (one hard shadow crescent, line in a dark shade of the fill), not soft clay/toy 3D (rejected). Other projects differ (the Tigdukiduki kit is outline-free flat vector, see `filipino-explainer-video`), so when a brief overrides the style, keep only this skill's mechanics.
- For a new project or rebrand, ask the open style decisions in one clarify form before drawing (base palette, faces or faceless, mascot or not), then build a small style-test batch (about 3 characters, 6 props, 1 set, 1 composite frame proving scale) for approval before the full library.
- Original designs only. Reference footage is for study (architecture, props, palette), never traced or copied; no brand logos (use generic names).
- The user wants "perfect" and says keep going. Never claim perfect. Report state, name remaining flaws plainly, and when your own checks only find small defects, stop and ask for a list of off-style props and a yes/no on the style instead of repeating passes or repeating the same status.

## Procedure
1. **Study the reference.** `yt-dlp --no-playlist -f 134 -o src.mp4 <url>` (360p is enough; list formats with `-F`). Contact sheets: `ffmpeg -vf "fps=1/6,scale=240:-1,tile=6x10"`. Pull single frames at chosen times (`-ss <t> -frames:v 1`) and montage them 2x2 before viewing. Note line colour/weight, shading steps, palette, backgrounds, proportions, drawing rate (on twos = 12 fps). Write findings to a STYLE-BIBLE.md. Check the real era of the footage (a "2000s" playlist was mostly 60s-90s films).
2. **Kit first.** One `toon.py` with: `Part` (flat fill + masked shadow crescent + auto-ink line one shade darker), `limb`/tube outlines, `smooth` (Catmull-Rom to bezier), `merge` (union of parts: all outlines, then all fills) for hands and limbs. Then `kit.py` of shared surfaces (planks, hollow blocks, corrugated roof, window, door, palm). `render.py` = chromium `--headless=new --screenshot` with a per-process `--user-data-dir` (parallel runs hang without it).
3. **One module per category** exposing a dict `NAME: fn() -> svg-string` on a fixed 800x600 canvas, ground at y=540. A sheet script writes svg + png + `trim/` + a labelled contact sheet per category.
4. **Inspect at full size, not on the sheet.** Montage 4-6 props at ~560x420 each and look; fix; re-render. Contact sheets hide floating parts, clipped edges and mis-joined limbs. Go per category, worst first; rewrite the whole function when two patches fail.
5. **Variants.** Night: grade (`-modulate 62,70,100 -fill #2A3C7A -colorize 26%`). Lit lights: re-render the prop with window glass / lamp fills replaced by a key colour (`#FF01FE`), mask with `-fuzz 9%` (also its shadow tone), grade the rest, composite warm light plus blurred glow. Rain: grey-blue grade per prop; streaks as one scene-level overlay (per-prop streak compositing failed).
6. **Composite test frames.** For each set, build at least one frame that puts the cast in it, and judge these checks at full size:
   - **Scale:** in a vertical 1080x1920 frame, characters standing on a horizon at mid-height look tiny and leave an empty bottom half. Make them large and stand them low, with the caption band as foreground.
   - **The set shows its story:** a flood set needs water across the street, not only a broken dike.
   - **Held items** (flag, clipboard, placard) sit in the palm in every pose, with no gap; anchor them to the exported wrist point.
   - **Overlaps:** no snout or prop overlaps a hand.
7. **Index.** Generate an `index.html` gallery of all `trim/*.png` so the user can review everything on one page.

## Pitfalls
- Colour helpers must accept 3-digit hex and non-hex fills (`"none"`); normalise before `int(h, 16)` or the whole sheet crashes.
- A patch script that finds a function's end with the next `def` fails on the last function; also end the search at the next top-level assignment, and check its exit status (a failed patch looks like success when piped through `tail`).
- Verify an edit landed (`grep -c` the new string) before a long re-render; a silent no-match costs a full render.
- Ground shadows go at the object's real base, or items float.
- Character bodies must not be capsules. A torso that is one rounded width (shoulders = waist = hips), straight even-width tube arms glued to the sides and short stub legs reads as a "hotdog" and gets rejected. Before drawing any cast, follow `references/character-body-construction.md`, and prove the body on one character against a reference crop before rolling it out to the rest.
- Quadrupeds: build legs with one jointed helper (thigh, knee, shin, hoof), thick and short for stocky animals; separate stick legs read as toys.
- Semi-transparent fills over a key colour leave tinted halos; keep light-cone fills out of the key list.
- 3/4 head turn: clip features to the head shape, shift the far ear out, shift hair less than features so the head stays attached.
- Back view = same builder with no face, a full hair cap and a plain neckline; judge it at full size (a shrunk sheet misleads).
- Each follow-up batch brief starts with "Part A: fix every item on the last report's defect list plus your own review", then the new assets. Name the exact before/after montages it must produce (bodies, 3/4 vs front, composites), because without a named montage the fix isn't proven. Tell it to work in-session without subagents for long batches, since a killed fan-out loses all of its work.
- A delegated library build checks only a sample at full size (often ~10% of pose images). Before reporting, read its defect list, view every contact sheet and composite yourself, and tell the user which parts went unchecked.
- Long renders: run with `terminal background=true`, compare output mtime to the clock before trusting it, and call tools by absolute path (`~/.hermes/bin/uv`) since the background shell's PATH may lack them.
