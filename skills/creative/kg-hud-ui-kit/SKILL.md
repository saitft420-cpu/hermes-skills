---
name: kg-hud-ui-kit
description: "Use when building What Happens If HUD, UI or captions."
version: 1.0.0
metadata:
  hermes:
    tags: [svg, hud, captions, gsap, kurzgesagt, what-happens-if, fredoka]
---

# HUD / UI / caption kit for What Happens If (hud_*.py, ui_*.py)

Python emits one SVG group per asset with GSAP hooks, headless chromium renders, own vision critiques at full size and at phone size. Sibling of `kg-layered-set-backgrounds`.

Project root: `sai-pms/outputs/content/what-happens-if/`. Library: `style/lib/hud_base.py` (G, T, tw, fit, warm, card, soft), `hud_export.py` (export, audit, manifest), `hud_sheet.py` (3-swatch contact sheet, phone copy), generators in `hud_*.py` / `ui_*.py`, registry `hud.KIT` + `hud.kit(id, x, y, pre)`. Exports and build scripts: `ep01-quicksand/kit/hud`, `kit/ui` (README there).

## Contract
- Generator `fn(x=0, y=0, pre="", **kw)` returns `<g id="{pre}{asset-id-lowercase}">`.
- Moving part = child group from `hud_base.G(id, body, pivot=(x, y))`: it writes `data-pivot`, `data-svg-origin` and CSS `transform-origin`, no rest transform. A fixed tilt goes on an inner `-art` group as a transform attribute; never both on one element.
- State variant = sibling group with `hidden=True` (`display:none`, class `state`).
- Fills translate inside a static clip wrapper (`data-level`, `data-travel`); never scale a fill, its rounded end distorts. Arcs and drawn strokes: `pathLength="100"` + `stroke-dashoffset`.
- Opacity-0 hooks: put `opacity="0"` on the group, not on the shape inside it, or the animator's group tween shows nothing.

## Procedure
1. Read STYLE-GUIDE (Type, Safe zones, HUD), the ASSET-LIST entries, STORYBOARD `on-screen text:` and `staging` lines. Copy wording exactly; keep hedges (`about`, `lab estimate`, `~`).
2. Draft each generator against a scratch proof script, then export through a build script with an ENTRIES list (id, fn, size, anchor, shots, `pose` CSS for the posed sheet pages).
3. Review loop, 3 rounds minimum: sheet at full size in crops, `sheet_phone.png` (360 px per page), then in-context proofs on a 1080x1920 frame with the unsafe zones tinted. The proofs find what sheets cannot: collisions between pills, chips and panels.
4. GSAP still test: inline the exported files in one page, one paused timeline, seek to 0 / 0.5 / 1, screenshot. It proves pivots and id uniqueness across files.
5. Glyph audit over every exported `<text>`, id audit per file, then README + `python3 scripts/ai_slop_lint.py` from the repo root.

## Pitfalls
- Fredoka lacks `≈ ≠ → ← ↑ ↓ ✓ ✕ ★ ♥ ⚠`. Spell `ABOUT`, draw arrows and hearts as paths. `hud_base.tw()` asserts on a missing glyph; the font does have `· … ‘ ’ × ~`.
- Character-count width estimates are wrong by 10 % or more. Summed advance widths are still up to 5 % too wide (kerning). `tw()` uses real chromium widths cached in `hud_textw.json`; call `hud_base.warm()` after a build and build again when it returns non-zero.
- Phone legibility: text a viewer must read needs 30 px or more on the 1080 frame. 34 px pills and 28 px chips failed at 360 px; 40 px pills and 38 px chips passed.
- GSAP: a paused timeline does not apply a `tl.set` placed at t = 0 on `seek(0)`. Set the base state with `gsap.set` and pass `immediateRender: true` for steps at or before the playhead. Verify with an out-of-order seek and `magick compare -metric AE`.
- `kg.lit()` puts shared ids in `<defs>`; prefix them per file (`hud_export.scope_ids`) or two inlined kit files clash.
- Never pipe a build script through `head`: the closed pipe raises BrokenPipeError in the print loop and looks like a failed build. Redirect to a log and check the exit code.
- A foreground terminal timeout above 600 s turns the command into a background job; split long chains instead.
- Other workers patch STYLE-GUIDE.md at the same time: use targeted patches, never a full rewrite, and re-check the headings after.
- State positions and gaps in a README only after computing them; a guessed overlap figure was wrong by 8 px.
- Nothing is watched in motion here: describe hooks as hooks and still seeks as still seeks.
- A later episode that reuses an asset id with new art (UI-marker-pill, UI-chip-source) gets its own registry (`hud.KIT_EP2`, `hud.kit_ep2`), never an update of `hud.KIT`: overwriting changes what earlier episodes' callers get.
- Prove an earlier episode's kit is unchanged by replaying its build's export loop in a fresh process and hashing against the files on disk. `kg.uid` counters depend on call order, so exporting one asset alone, or after other exports in the same process, gives different def ids and a false diff.
- `hud_export.parts_of` parses `data-start`, `data-end`, `data-level`, `data-travel`, `data-pitch` on pivot groups as floats; a point pair there (`data-start="90,600"`) crashes the export. Use another name (`data-lane-start`).
- Draw a dashed outline as separate dash elements (class `dash`, `data-i`) and stagger their opacity; a `stroke-dasharray` pattern cannot also be drawn on with `stroke-dashoffset`.
- A shadow drawn outside a draw-on group shows before the stroke does: put it inside the group with the same `pathLength` so it draws with it.
- Text placed with `T()` alone (fixed slots, digits) is never measured; call `tw()` on it (and assert it fits its slot) so the glyph and fit audit covers it.
