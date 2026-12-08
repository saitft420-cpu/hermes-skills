# Every-angle props from a tiny 3D kit (SVG output)

Worked example: `sai-pms/crypto-penguin/src/{kit3d,models3d,export3d,sheets}.py` (36 props x 9 views).

Use when the user asks for "every angle of every prop": flat 2D prop SVGs cannot be rotated, so rebuild each prop as geometry and render fixed views.

## Kit
- Model frame: x right, h UP, +z = front. Camera = yaw about the vertical axis, then pitch (14 deg for turnarounds, 88 deg for top). Orthographic, one `Cam.p()` for points and `Cam.n()` for normals (normals must be rotated WITHOUT subtracting the camera centre, or every face looks back-facing and the render is empty).
- Primitives: `box` (per-face colours), `lathe` (profile revolve about y/x/z: mugs, cans, wheels, bottles, coins), `ellipsoid`, `loft` (superellipse sections along an axis: car bodies, suitcase), `prism` (extruded polygon: wings, fins, stairs rails), `tube` (round-capped polyline: handles, cables, rails), `poly` (double-sided leaf/fin), `decal_face` (flat SVG painted on an axis face via a matrix transform; flip with `translate(w,0) scale(-1,1)` on the opposite face so text reads correctly from both sides).
- Draw: parts sorted by projected mean depth (+ per-part `bias`), back-face culling, faces inside a part sorted by depth when `sortf`; cel shading = 4 steps from a fixed light; smooth parts get an outline pass then a fill pass so the union has one clean line.
- Per-view scale from the max projected extent over all views, so views in a sheet match; use a separate (smaller) scale for the top view of tall props.

## Composing scenes from the kit (scene3d.py / travel3d.py)
- Put the penguin (2D SVG renderer) in the 3D scene as a `rawpart` (callable drawn at a projected anchor, scaled by camera scale x a cm-per-unit factor); sort it with a bias. Seated: anchor at the seat; clip it with a screen-space half-plane through the near door's top edge when it sits in a car.
- `xforms(parts, pos, yaw, scale)` copies prop models into the world; keep one `Cam` for everything.
- A big 3D ground slab swallows a screen-space backdrop at any pitch; draw the ground as a screen-space band below the horizon and shift the backdrop layers so their horizon matches (airport -190, coast -150, city -230, beach -150).
- Wall textures: build the wall as a slab + a decal; for a reverse/reaction camera flip the back wall to the opposite side and use the `+z` face.
- Per-shot asset analysis (shot -> needed assets -> built/missing) belongs in ASSETS.md before building; it exposed missing chart inserts, FX and a reaction cam.

## Wheels (and any side-mounted part) leaking through a body
Symptom: a far-side tyre shows through/over the car body at some yaw (often "upper-left"). Cause: whole-part depth sort uses each part's mean depth; the body's mean is not at the anchor (long body, pitch shifts it), so end wheels sort after it. Fix: tag side parts with `attach_side(parts, side_normal, anchor, ordv)`; in `_depth_key` use `cam.n(side)[2] > 0.15` -> key = anchor_z + 40 + ordv (near, after the body) else anchor_z - 40 + ordv*0.1 (far, before). Keep ordv ordering inside the group (arch cut-out < tyre < outer spokes; body side decals below the tyre). `xform` must rotate `side` and translate `anchor`. Margins smaller than ~20 failed the proof; 40 worked.
Prove it, do not eyeball it: `src/test_wheels.py` renders N (all parts) and F (far wheels removed) per yaw x pitch and fails when any pixel that differs lies inside the eroded body-only silhouette; identify wheels geometrically so the test can fail on the OLD code first (a test that cannot fail is worthless). `WT_MODE=near` asserts near wheels stay visible.

## Pitfalls
- `write_file` without `path` silently does nothing; the next shell step then fails with file-not-found. Re-send with the path.
- Background shells may not have `uv` on PATH; run the pillow step in a separate foreground call.
- Whole-part depth sort fails for big interleaved shapes: give cut-outs (wheel arches) a large negative `bias`, wheel hubs a positive one, and put a second hub decal on the inner face so the wheel is not a black disc from the far side.
- Decals on the far face of a thin slab (cards, posters) vanish at grazing angles; give slabs a visible back decal or colour so the back view is not a blank rectangle.
- Cables/long thin tubes dominate the bounding box and shrink the prop in every view; keep them short.
- Mirrored yaw: "left side" at yaw 90 shows the -x face; check text on both faces.
- Chromium exports of 9 views x 36 props take ~6 min: run in a background terminal with notify, then run the sheet/crop step as a separate command after the export finishes (a chained `a; b` in one backgrounded line can race the file timestamps you check).
- A patch script chained after a command rejected by the shell (e.g. trailing `&`) never ran; re-check files before assuming a fix landed.
