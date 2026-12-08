# Build recipes and pitfalls

## Outlined wordmark from a variable font
```python
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import io, uharfbuzz as hb
inst = instantiateVariableFont(TTFont(path), {"wght": 700, "wdth": 100}); buf = io.BytesIO(); inst.save(buf)
# shape with hb.Font(hb.Face(buf.getvalue())) for kerning; draw each glyph through
# TransformPen(SVGPathPen(gs), (s, 0, 0, -s, x + x_offset*s, baseline - y_offset*s))
```
Run with `uv run --with fonttools --with uharfbuzz python build_logo.py`.
- To colour one part of a glyph (the dot of `?`), split the RecordingPen per contour and choose by **font-unit
  bounds from BoundsPen**. Do not parse the SVG path string: SVGPathPen emits H/V commands that break naive parsing.
- Check the font's axes first (`TTFont(f)['fvar'].axes`); the filename order of axes is not the instancer order.

## Headless Chrome render
```bash
google-chrome-stable --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files \
  --force-device-scale-factor=1 --window-size=W,H --virtual-time-budget=4000 --screenshot=out.png file:///abs/t.html
```
- One-page PDF: add `@page{size:Wpx Hpx;margin:0}` and `print-color-adjust:exact` to the page, then
  `--print-to-pdf=out.pdf --no-pdf-header-footer`.
- `@font-face` to a local file named with `%5B` must encode the percent sign: `Fredoka%255Bwdth,wght%255D.ttf`.
- Chromium on Arch is `chromium` (no `google-chrome-stable`). Font files with brackets in the name need the double-encoded `%255B` in `@font-face` URLs; with single `%5B` the font silently falls back to a serif (seen on handwriting text).
- Hand-drawn SVG icons need a vision check at full size, because simple shapes read as something else. A plain ellipse with a strap read as a bean or a cassette, so a flip-flop needs a footbed outline with a V strap. A bare footprint needs a wide ball under the toes, a straight outer edge, a deep arch cut on the big-toe side and a round heel. Don't punch a hole in the sole: it reads as an eye.
- Before placing a PNG cut from a video kit (maps, props), crop it to its alpha bbox (`im.crop(im.getbbox())`). Those exports often sit inside a 3840x2160 transparent canvas, so CSS positioning pushes the visible part outside the cover's phone-safe zone.
- When a new page's videos already have a look, build the brand options from that video kit's own fonts, textures and palette, loaded from the kit by absolute `file://` paths. The first upload and the page then match without a separate brand pass.
- `@import` must be the first statement in the CSS or Chrome silently ignores it.
- Fredoka and Nunito lack `→` and `⅔` (Fredoka also lacks `₱ ≈ ≠`); write words ("hanggang", "I-swipe") or set
  those glyphs in a font that has them.

- Outline script text from a variable font (e.g. Caveat Bold for a handwritten "199X") by instancing it (`instantiateVariableFont(font, {"wght": 700})`), saving to a BytesIO and shaping with its own `hb.Font`; keep one `text_path(text, size, script=False)` helper that picks the font, so the SVG master carries no live text.
- Importing a module that renders on import re-renders everything; keep build scripts' work under `if __name__ == "__main__"` so `build_final.py` can `import build_options` for its helpers.

## Logo PNGs and icons
- `logo-design`'s `render_png.py --size` pads wide lockups into a square; for lockups use `rsvg-convert -w 2000`.
- `export_variants.py --web-icons/app-icon` repaints the whole mark in one colour, so a multi-colour mark or a
  knockout glyph becomes a blank silhouette. Check `icon-512.png`; if detail is gone, hand-write `app-icon.svg`
  (mark in a `<g transform>` on a rounded navy `<rect>`) and `maskable.svg` (full-bleed bg, mark at ~60%), then
  `rsvg-convert -w 512/192/180`.

## Brand kit after the picks (logo masters, templates, video pieces)
- Move the option helpers (`foot()`, `trail()`, CSS, palette) into `src/brand.py`, make `build_options.py` import it, then re-render the picked options to a scratch dir (env override for the output dir) and diff against `final/` with `ImageChops.difference(...).getbbox() is None`. Kit copies of fonts/textures must be byte-identical so the diff stays at 0.
- To animate a trail per step, add a list-returning `trail_steps()` and make `trail()` join it; a function that returns a joined string still "passes" the diff (joining a string's characters gives the same string), so check the return type.
- Templates stay editable with a `brand.js` that draws footprints and unit grids from data attributes (`data-count`, `data-split`); have `render.py` assert its path constants equal brand.py's.
- Alpha overlays: render HyperFrames `--format png-sequence`, then ffmpeg to ProRes 4444 (`prores_ks -profile:v 4444 -pix_fmt yuva444p10le`) and VP9 WebM (`yuva420p`); one render gives frames, both files and the stills.
- Caveat (and other script fonts) overhang their box: give pen-note divs `padding-right` or the last letter is clipped by a clip-path reveal.
- A one-page guide PDF that prints as 2 pages means the body content is taller than `@page`; raise the page height rather than shrinking type.

## Contact sheets (Pillow)
Resize each PNG, paste avatars through an ellipse mask, draw dashed vertical lines at the mobile crop
(width = height x 16/9, centred) on covers, label with the brand font via
`ImageFont.truetype(...).set_variation_by_axes([900])`. Run with `uv run --with pillow python sheets.py`.
