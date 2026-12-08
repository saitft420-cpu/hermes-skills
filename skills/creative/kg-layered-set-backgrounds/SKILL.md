---
name: kg-layered-set-backgrounds
description: "Use when building What Happens If SVG set backgrounds."
version: 1.0.0
metadata:
  hermes:
    tags: [svg, kurzgesagt, backgrounds, parallax, chromium, what-happens-if]
---

# Layered set backgrounds for the What Happens If kit (kg.py)

Python emits named parallax layers as SVG, headless chromium renders, own vision critiques.

Project root: `sai-pms/outputs/content/what-happens-if/`. Kit: `style/lib/kg.py` (palette, `lit`, `grad`, `render`), `env.py` (night + forwards to `env_day*.py` / `env_tidal.py`), `hud.py`, `char_body.build`. Sets live in `style/lib/env_sets.py` + `env_sets_*.py`; proofs in `ep01-quicksand/bg-tests/`.

## Contract
- A background is a function returning `[(name, markup, parallax)]`, back to front; each layer is `<g id=name data-parallax>`; movable things inside get stable ids or classes. Call `kg.begin()` first.
- A clipped moving layer needs a static wrapper `<g clip-path>` around the `<g id>`: animators move the inner group, never the wrapper.
- Sinking: lip back, character inside `clip-path=lip clip`, lip front; translate the character, never the lip.
- State changes (for example grain lattice / flow / packed): store every state's x,y as `data-*` on each element and let the `state` argument only pick which still is drawn, so one SVG animates through all states.

## Procedure
1. Read `STYLE-GUIDE.md`, the storyboard rows for the shots, and one existing proof script (`style-frame/s05_parts.py`) before drawing.
2. Keep files under ~8 KB: one module per sub-system, a thin `env_sets.py` that only assembles layers.
3. Proof harness (`bg-tests/bgt.py`): `shoot(L, name)` writes PNG + SVG, `crop()` writes zoom crops to `$TMPDIR`. Always put Pip, a caption band and the HUD pieces of that shot in the proof so scale and safe zones are judged, not guessed.
4. Loop render -> full frame -> zoom crops -> name the worst defects -> fix. Three rounds minimum per set.
5. After the last round run an id audit on each SVG: no duplicate ids, every `url(#..)` / `href` resolves.
6. README with function names, layer ids, what animates, known flaws; run `python3 scripts/ai_slop_lint.py <file>` from the repo root until CLEAN.

## Pitfalls
- Other workers edit the kit at the same time. Read shared palettes defensively (`getattr(env, 'DAY', None)` inside try/except) and map their keys onto local fallbacks; re-render everything after their palette lands, because sky and sand tones shift.
- `vision_analyze` refuses the same file path after 3 loads. Write each review image to a new filename (round number in the name) and prefer side-by-side montages (`magick a.png b.png +append -resize 50%`).
- System python has no PIL: use ImageMagick (`magick`, `montage`) for crops and contact sheets.
- Bright rims on dark foreground leaves read as outlines; use a rim only one or two tones above the base.
- Grains or other packed elements: place with a signed-distance function to the prop (rounded boxes) plus a relax pass. Pulling only the near ring leaves an empty moat; give every element a travel budget that fades with distance instead.
- Water films drawn as a halo per grain look like bubbles. Use separate pore drops in the lattice gaps and one opaque water body for the flowing state.
- A wash or vignette layer over a film-style inset also dulls the character inside it. Keep the wash under 10 % and say so in the README.
- The lint flags sentences of ten or more words that carry no number, name, time or quote, plus words such as 'shape' and 'stack' above a cap. Put a measured value in the sentence or cut it short.
- Nothing is watched in motion in this workflow: describe animation hooks as hooks, not as tested animation.

## Kit export (props and sets)
- Props: `style/lib/props.py` (`part()` = pivot group, `state()` = hidden sibling, `dlit()` = day rim + shade edge) + `props_*.py`; export with `ep01-quicksand/kit/props/build_kit.py`, audit with `check_kit.py --poses` (inlines the kit SVGs, moves parts with `gsap.set`, rest beside posed).
- Sets: `kit/sets/build_sets.py` writes per-layer PNGs, `layers.json` and a flatten RMSE per variant. All 4 sets take about 9 minutes (one chromium render per layer): run it in the background and poll.
- Tight viewBox without PIL: render on canvas + margin with every hidden state shown, then `magick f.png -format %@ info:`.
- Prefix every id in an exported file (retag anonymous `kg.uid` ids to `<prefix>-dN`), or two props in one DOM share gradients and clips.
- A set that embeds a kit prop must call the prop generator, never a look-alike: packing volumes, anchors and ids then come from one place.
- A layer name must not equal an id inside that layer (`jg-pit-fore` twice = DUP in the audit).
- A part that needs a baked offset gets a static wrapper `<g transform>` around the pivot group; a pivot group itself never carries a transform attribute.
- Ground texture drawn as long wavy runs reads as wood grain. Draw short tapered ridges instead: a pale crest plus a two-step shadow trough on the side away from the light, en echelon, smaller and denser toward the horizon, and keep them off raised bars (pass the bars in `avoid`).
- A white rim on both edges of a river reads as an outline. Give banks height: `water_ribbon(lift=4..9)` puts the water in a cut with a shaded far face and a lit near lip; taper the drop to 0 at both ends or a wall crosses the river mouth.
- A cast shadow built by rotating a figure silhouette reads as a splat. Project it with a matrix (width stays level, height runs along the shadow) and wind every sub-path the same way (`capsule_cw`), or overlaps punch holes.
- Kit export (`ep01-quicksand/kit/scene/kitio.py`): tag generated `<defs>` ids per asset, round to 1 decimal, add `data-svg-origin` beside `data-pivot`, then compare the export with the raw generator render (RMSE) and prove hooks with CSS-only stills (`anim_check.py`). A rest tilt goes on an anonymous inner wrapper, never on the pivot group.
- A colour state of a whole set (grey-purple) is cheapest as a hidden sibling `<g id="<set>--<state>" display="none"><use href="#<set>" filter="url(#grade)"/></g>`: layers move once and both states follow; a flood mask on the sibling gives desatToColor. Ep 2 sets: `style/lib/env_ep2_*.py`, export `ep02-whale/kit/sets/build_sets.py`.
- `kg.smooth` always closes the outline (its last segment runs back to the first point). For a wavy band edge use an open Catmull-Rom (`env_ep2_common.open_smooth`), or the band fills a diagonal wedge.
- Laying a rig's fringe (whale baleen) along a long edge: copies of the whole drawing scallop at every seam, because each copy's backing curtain is shortest at its ends. Keep the rig's bristles only, overlap the copies about 1.6x, mirror every other one and draw one continuous soft backing that fades out downward.
- `from sf_common import *` (style-frame helpers) brings its own `HERE`: name your script's folder variable differently or the output lands in style-frame/.
- Moving a style frame's set code into the lib: compose the frame in a fresh process before and after and compare the SVG text (`kg.uid` counters make two runs in one process differ). Another worker's character edits change the frame too, so compare frames with no character for the set part.
- A foreground terminal call with timeout above 600 s is started in the background; split long rebuilds (`build_kit.py props`, `bgs`, `proofs`, `sheet`) or poll the process.
