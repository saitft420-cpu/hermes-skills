---
name: vector-cel-asset-pipeline
description: "Use when drawing 90s cel-style 2D SVG assets in Python."
version: 1.0.0
metadata:
  hermes:
    tags: [2d, svg, cel, animation, assets, batang-90s, chromium]
---

# Vector cel-style asset pipeline (Python -> SVG -> chromium PNG)

For Sai's Batang 90s / Balik Tanaw project (`sai-pms/batang-90s/2d/`). Original designs only; never copy reference characters or logos.

## Standing user preferences (always apply)
- Look = 1980s-2000s TV cel (Sanmao reference): flat fill + ONE hard shadow crescent, outline in a dark shade of the fill (not black), painted soft-gradient backgrounds, earthy desaturated palette, grain + vignette at the end. NOT clay/toy 3D (user rejected it; Blender attempt abandoned).
- Quality must beat the low-res source: draw vector, render at target size.
- Assets first, perfected, BEFORE storyboards or videos. Do not render video unless asked. Keep iterating on assets until genuinely good; do not declare done early.
- Videos (when asked) run on Sonnet 5.5; stories are ~1 min and continue across episodes, so keep B-roll-friendly assets (props, buildings, close-up-able parts).
- No real brand names/logos on props (use generic names).

## Procedure
1. Study the reference: `yt-dlp --no-playlist -f 134`, ffmpeg contact sheets, view with vision. Write findings into a STYLE-BIBLE.md.
2. Build primitives once (`lib/toon.py`: `Part` with fill+shadow mask+auto-ink outline, `limb` tube outlines, `merge` to union silhouettes, `smooth` Catmull-Rom). Reuse for everything.
3. Characters via one assembler (`cast.build(spec, expr, pose)`), specs as dicts; separate side-view puppet (walk/run via phase) and a `turn` param for 3/4 heads; viseme mouths for lip-sync.
4. Props/buildings/vehicles/furniture as functions returning SVG strings on an 800x600 canvas, ground y=540, collected in a dict per module; `scenes/asset_sheet.py <module> <DICT> <category> <cols>` exports svg+png per asset and a labelled contact sheet.
5. After EVERY batch: view the contact sheet with vision, then zoom on the worst 3-4 assets (montage at full res) and fix named defects; re-render and re-check. Repeat until defects are gone.
6. Update the project README with what exists and what is missing.

## Pitfalls
- Render SVG with headless chromium and a per-process `--user-data-dir`; parallel runs without it hang to timeout.
- `shade()/mix()` crash on 3-digit hex or non-hex fills ("none"): normalise hex and skip shadow/auto-ink when fill is not `#rrggbb`.
- Overlapping limb+hand parts show seams: draw outlines of all sub-parts first (double width), then fills (`merge`), so the group reads as one silhouette.
- Scripted `str.replace` patches fail silently when the text does not match: grep/count the new text after every patch before re-rendering.
- Derive anchors (wrist positions, ground y, camera clamp) from the same data used to draw them (export wrist coords from the builder so kite strings meet hands) instead of guessing coordinates.
- Camera zoom shots must clamp centre to world bounds, else black borders appear; put speech bubbles in screen space after the camera transform.
- Long renders (>5 min): run with terminal background+notify, and verify the mp4 has a duration before inspecting; background shells may lack `uv` on PATH (use `~/.hermes/bin/uv`).
- Vision critique of a downscaled contact sheet misses detail: zoom-crop suspect assets before judging; z-order bugs (props over faces) show only at close crop.
- Judging motion from still frames is not verification: say plainly that nothing was watched or listened to at speed.
- Ribbon shapes (rivers, roads, kelp) built from a centre line: keep ONE normal side for the whole run. Flipping the normal per point to "face the viewer" swaps the edges at every bend and leaves kinks.
- Adding a palette/variant switch to a shared generator: default the new argument to the old look, then prove it by diffing the markup (or the render) of the old and new module with default arguments. A "small" shared tweak (text fit, shadow strength) silently changes every older shot; say so if you keep it.
- A soft shadow drawn under other layers or inside a clip keep-out can vanish completely: render that one layer on a flat colour before tuning its opacity.
- Foam and wakes: splash columns drawn as round-topped rects read as pickets or a skyline; stack shrinking puffs (shade discs first, then white discs) on one shared foam mound. Evenly spaced dash streaks for a wake read as a UI dashed line; use one tapered, lumpy trail.
- A prop that already lives inside a character builder (a bag on a hip, a fringe in a mouth): call that builder and cut its named group out with a balanced <g> match, snapshot/trim the shared DEFS list around the call, and split the inner markup into the kit's layers. Never redraw it.
- Several panels of one scene in a single SVG need unique ids per panel (suffix every id), or clips and gradients from panel 1 are reused by the others.

## Related
- `3d-product-video` (Blender/three.js pipeline), `video-storytelling`, `hyperframes`.
