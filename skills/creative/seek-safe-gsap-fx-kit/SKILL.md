---
name: seek-safe-gsap-fx-kit
description: Use when building seekable GSAP effects for video.
---

# Seek-safe GSAP effect kits

For reusable motion effects (puffs, rings, arrows, grain, page flips) that a HyperFrames composition seeks in any order: recipe rules plus a headless seek-order proof. Load `hyperframes-keyframes` for the general runtime rules; this skill covers what bites when you build and prove a kit.

## Recipe rules

- Return `gsap.timeline({ paused: true })` built only from `fromTo` and `set`. Explicit start values make a frame depend on the playhead alone.
- Give every later segment on a property that already has a segment `immediateRender: false`. Otherwise its start value overwrites the first segment's start state at build time.
- A custom ease function must return 0 at progress 0. GSAP restores the plain `from` value when a tween is rewound to its start, so an ease with `ease(0) != 0` shows a different picture after a backward seek. For stepped tables and path-following eases, set `from` to the true first value, `to` to `from + 1`, and have the ease return the value relative to the first one.
- Pad a timeline to its documented duration with `tl.set({}, {}, duration)`. Tweens that end early make `tl.duration()` shorter than the manifest says and break loop and repeat maths.
- Make static choices (tone, count, hidden layers) with `setAttribute` once at build time, never with tweens.
- Loops: every cycle length must divide the loop length. A trip that crosses the seam is two linear segments (seam to end, start to seam).
- Baked grain: seeded tiles drawn at export, frame index = `floor(t * fps) mod n` through a stepped ease. Nothing random at play time.
- Hook variants that share one body (A/B hook tests): key every procedural value (grain offset, drift, noise) to the shared segment's local time, `floor((t - bodyAt) * fps + 0.001)`, not root time. Keyed to the root, each variant's body gets different grain and is no longer frame-identical. Prove identity on source snapshots at matched body times (AE 0); two separate MP4 encodes of grainy frames differ at about 45 dB PSNR even when the source is identical.
- Lock parts that must move together (clip and curl of a page peel) by rotating them about one shared pivot in one tween.
- Pass `smoothOrigin: false` with every `svgOrigin`. GSAP's default shifts x/y to hide an origin change on an already-transformed element, so tiles that fly in and "lock" at x 0 end hundreds of px off target.
- Stepped-table eases need a tolerance of about 1 % of a slot (`floor(p * n + 0.01)`): a time rounded to 4 decimals (0.2333 for 7/30) otherwise lands in the previous frame's slot.

## Transitions between shots (fromEl, toEl)

Signature `fn(timeline, fromEl, toEl, startTime, duration, opts)`, adding into the caller's timeline. Worked kit: `what-happens-if/ep02-whale/kit/fx` (ringIris, whipSlide, colorBarWipe, pushIn, desatToColor, splitScreen, logoAssemble, endCard).
- The transition owns each shot's OUTER wrapper (transform, opacity, clip-path, mask, filter); grade and camera go on inner groups, or a whip's blur filter overwrites the grey grade.
- Keep a WeakMap of (element, property) pairs that already have a segment: the first renders its start state at build (the incoming shot is hidden before its transition), later ones get `immediateRender: false`. Build in time order.
- Visibility switches and filter on/off are 1 ms fromTo segments (`attr: {filter: 'none' -> 'url(#id)'}` works), placed so no frame-aligned time lands inside them. Avoid zero-duration tweens at frame times: their rendered side depends on seek direction.
- Grey-to-colour flood: restructure toEl once at build into `[g[filter] > use(#content), g[mask] > g#content]`. A `<use>` copies the referenced element's own mask/filter attributes, so neither may sit on the referenced group.
- A push between two shots scales only the element that stays frame-size or larger; an incoming shot scaled up from 1/scale shows its edges.
- Test with real scene frames, and add clean-start / clean-end checks: before the transition the page equals the outgoing shot alone, after it the incoming shot alone.

## SVG rules

- Root group id = asset id lowercased; every child and `<defs>` id carries the same prefix so a second instance can coexist.
- Animatable parts: `data-pivot="x,y"`, `data-svg-origin="x y"` and CSS `transform-origin` in px. Never a transform attribute on an element GSAP transforms; put static placement on an un-named wrapper.
- `mix-blend-mode` grade layers only work inlined in the same `<svg>` as the scene, with no opacity, filter or mask on them or a parent. Ship a filter fallback.

## Proof (headless chromium over CDP)

1. Seek 9 frame-aligned times forward, then reversed, shuffled, after far jumps, and from a cold page load parked at t. Compare both the screenshot bytes and the DOM state (CTM, opacity, dash offset of every element).
2. Force a full repaint before each screenshot (toggle the stage's `display`). Chromium's partial repaints leave one-level antialias noise that fails a byte comparison although the state is identical. Capture the compared frames at 1:1: CDP captures with `clip.scale` 0.5 gave 2-60 px of noise between seek orders with identical DOM state. A fresh browser per row also removes cross-row cache effects.
3. Repeat the check with the recipe nested later on a master timeline, each instance clipped to its own cell. Effects that overflow their canvas otherwise bleed into the neighbour and re-create the repaint noise.
4. Add a negative control: a page whose picture depends on seek history must fail. Without it a passing check proves nothing.
5. Check the loop seam on an opaque background, start and end emptiness on a transparent one, and that a built-but-not-started instance paints nothing.
6. Pop detector: read each layer's opacity, position and size at every frame; flag a layer that goes from invisible to mostly opaque at near full size in one frame.
7. Look at a one-third-scale sheet. Marks that read at 1080 px often vanish at phone size.

## Pitfalls

- `--default-background-color` with `--remote-debugging-pipe` kills page targets; use `Emulation.setDefaultBackgroundColorOverride` for transparent shots.
- ImageMagick `compare -metric AE` output is not a plain pixel count in v7; count with `-compose difference -composite -threshold 0 -format "%[fx:round(mean*w*h)]"`.
- Identical elements that swap slots at a loop seam (droplets) trip a position-jump detector; confirm with frame-to-frame pixel diffs across the seam instead.
- `immediateRender` leaks in both directions, and stills taken at settled moments pass both. (1) An overlay's first fromTo with a *visible* from-state (a flash `{opacity: 0.22}` → 0) applies that state at build time, so it veils everything before its start. Give it `immediateRender: false`. (2) A later fromTo with `immediateRender: false` whose from-state *hides* (`clipPath inset 100%`, opacity 0) leaves the element visible until the tween starts, so a pre-rolled incoming shot flashes full-frame for 1–2 frames before its wipe. Hide it in CSS. Catch both by code: group the generated `tl.fromTo/to` calls by selector in time order and flag hiding from-states whose prior state (previous tween, CSS or an immediate from) is visible (template `Videos/rocket-clicks-portfolio/round2/pieces/reel3/tools/leak_audit.py`). Then confirm on the MP4 with per-frame 64 px luma means around each cut.
