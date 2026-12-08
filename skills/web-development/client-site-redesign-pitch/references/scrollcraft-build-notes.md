# scrollcraft engine gotchas (found in real builds)

- Set the workspace before bootstrapping: write `{ "workspace": "<dir>" }`
  to `<dir>/.scrollcraft.json` and run `workspace.mjs --ensure` from there;
  otherwise it resolves from cwd and can land in the skill dir or a repo.
- A `flow` hero at the document top starts at `p ~ 0.5`, so cue windows and
  kinetic splits misbehave; animate the hero with a CSS load stagger and keep
  cues/kinetic for pinned acts.
- Bespoke choreography: read `parseFloat(act.style.getPropertyValue('--sc-p'))`
  in a rAF loop and write transform/opacity yourself; skip work when the
  stage rect is off screen.
- A screenshot in a pinned stage must be sized by viewport height
  (`width: min(1040px, 86vw, calc((100svh - <copy height>) * aspect))`) and
  anchored below the headline (`translate(-50%, 0)`), or it overlaps the copy
  and fails contrast on short screens.
- `max-height: 100%` on an img inside an absolutely-positioned grid cell does
  not constrain; give explicit `svh` max-heights, with a separate mobile value.
- Scope label selectors (`.figures > div > span`, not `.figures span`): the
  count device renders its number in a span and inherits the label size.
- Pinned step sequences on mobile: put the media first (`order: -1`) at ~42svh
  and show only the active step's text so the stage fits one screen.
- Fragments placed with depth: keep them out of the headline's box (compute
  from copy width vs `x * w * 0.44`), and recheck under reduced motion where
  they stay at their start positions.
- Re-run every `shoot.mjs` pass you will inspect after each patch; an older
  sheet hides fixes and invents bugs. The 40-frame sheet is too small to read:
  montage 4-8 chosen frames (`magick montage 08.png 22.png -geometry
  960x600+6+6 -tile 2x d.png`) and inspect those.
- Insert the FINGERPRINTS row directly under the table's `|---|` line; a
  plain append lands after the trailing paragraph, outside the table.
- Phones: if pinned acts are restyled to stack on mobile, switch them to
  `data-sc-act="flow"` in JS before `ScrollCraft.mount` (when
  `matchMedia('(min-width: 960px)')` fails). Overriding the stage to
  `position: relative` instead makes the engine warn "will not pin" per act.
- The harness samples each act at about p = 0, .2, .4, .6, .8, 1. A cue whose
  plateau misses all of those is reported as "never peaks" even though a
  reader sees it. For stepped crossfades give 4-value cues with small ramps
  (`"0.16 0.42 0.1 0.1"`) so each plateau covers one sample point.
- Split-stage builds (two columns held all page): keep the divider as a
  fixed line driven by a px var (`--dx`) written from one rAF; put the line in
  its own fixed element at a low z-index so full-width sections (quotes, a
  quiet line) with `position: relative; z-index` above it cover it, while the
  CTA capsules stay in the high-z chrome. Never animate grid columns: move a
  scaled ground layer (`transform: scaleX(var(--div))`) and translate the
  content blocks instead.
- Plus Jakarta Sans 800 (Google Fonts) renders a visible gap before commas
  and full stops at display sizes ("hire ," "70% ."). Manrope 800 is the
  clean geometric swap that still sits next to a Montserrat wordmark.
- Converting a `width` transition to `scale` (transform/opacity-only rule):
  give the element a fixed base width (100px), have JS write a UNITLESS ratio
  (`--s = rect.width / 100`), and use `scale: var(--s, 1) 1`. Writing `--w` in
  px and computing `scale: calc(var(--w) / 100)` yields a length, which is
  invalid for `scale`, so it silently falls back to 1 and every item gets the
  same 100px pill. Keep corners round with
  `border-radius: calc(10px / var(--s, 1)) / 10px`.
- Multi-page pitch sites can use pretty URLs (`/services/<slug>/index.html`, absolute `/css/...` paths):
  here.now serves directory indexes, 308-redirects the no-slash form and serves the root `404.html` for unknown
  paths. Mirror that in a 20-line local node server so tests match the live host.
- Scroll-driven pinned "fan-out" moves: split the SVG mark into stacked full-size `<svg>` layers (one per part)
  so each moves as an HTML element on the compositor; animating `<g>` children inside one SVG repaints on the
  main thread. Give each panel its own `animation-range` on one shared keyframe, add
  `:focus-within { opacity: 1 !important; animation: none !important }` so keyboard users never land on an
  invisible link, and let the no-JS / reduced-motion state be the final frame, not the first.
- A "needle points at the section you're reading" TOC only reads well if the dial sits beside the list (items
  spread over ~100 degrees); a dial above the list leaves every item near 180 degrees and the needle barely moves.
  Measure item angles on change, never in a scroll handler.
- Never run `sed` replacements on HTML containing `&nbsp;` or `&amp;`: `&` in
  the replacement inserts the whole match. Edit with Python or the patch tool.
