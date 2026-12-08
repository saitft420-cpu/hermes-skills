# Brand kit alongside a redesign pitch

When Sai asks for "a brand kit and assets" with the site, ship it inside the
same published folder (`brand.html` + `kit/` + a zip) so the owner gets one link.

## Logo from the live site's SVGs

When the site serves SVG logos, flatten those (resolve transforms/`<use>`,
inline fills) into a clean family rather than tracing anything: full colour,
reverse, one-colour navy and white, mark (same four), wordmark. In the reverse
variant, lift any dark brand colour in the mark (e.g. a deep blue leaf) to a
lighter tint so it still reads on the navy ground, and say so on the kit page.
Export PNGs at 2x with Playwright `omitBackground: true`, plus a
180 px apple-touch-icon (mark on navy) and favicon.ico from the mark PNG
(`magick ... -define icon:auto-resize=64,48,32,16`).

## Logo from a soft PNG

Sites often hold only a 512 px PNG. potrace (potracer via `uv run --with
potracer`) on it wobbles even after blurring. When the mark is built from
simple shapes, fit them instead: render each shape as a signed-distance field
of circles (e.g. crescent = disk minus disk, plus a head disk), maximise IoU
against the colour mask with scipy Nelder-Mead from a few seeds, then rotate
the fit for the repeated figures and emit SVG arcs. Compare side by side with
the original in one image and correct by eye (a fit on a soft mask runs a
touch heavy). For straight-edged marks (star/kite petals), skip the SDF fit:
`cv2.approxPolyDP` on each colour mask gives the vertices; read them as
radii/angles from the centre, average across the repeated petals, then emit
one exact shape rotated by code (shapely for booleans, e.g. a knockout ring
around a centre dot in mono versions). Abutting fills seam in the renderer:
buffer each petal ~0.6 units and paint in a fixed order. Save an aligned
"after" PNG on the original's canvas so the guide can show a true
before/after slider.

Matching a raster wordmark to an OFL face: crop the text by colour
projection (alpha toward the ink colour > 0.5), render candidates with
Pillow at the same cap height and score IoU over a grid of variable axes.
Pillow's `set_variation_by_axes` takes values in the font's fvar order
(Roboto Serif is wdth, opsz, wght, GRAD), not wght first; a wrong order
silently ranks garbage. For ink bounds of outlined text use fontTools
`BoundsPen`, not a regex over `SVGPathPen` output (it emits H/V commands).
Tracked caps lines: solve the tracking so the ink width matches the
original's measured width. Wordmark: identify the face with vision, download the TTF, and
outline the text with fontTools (`SVGPathPen` + `TransformPen`, tracking in
em units) so files never depend on installed fonts.

## Logo from an Illustrator SVG on the live site

WordPress sites often serve the real logo as an Illustrator export: every
shape is a `<rect>` filled by a `.stN` class and clipped by a `<clipPath>` that
`<use>`s the true `<path>` (or `<polygon>`), sometimes through a second clip
wrapped around a bounding rect. Don't trace a PNG. Flatten it: map class ->
fill and clip-path, follow clip -> use -> clip chains until you hit a path or
polygon (convert polygon points to `M..L..Z`), and emit one `<path fill d>` per
shape. Count shapes per colour against a render: a missed polygon shows up as
a missing letter (the `w` in "Pathway" was one). One script then writes the
whole family by recolouring (reverse, mono navy/white, mark, wordmark with a
cropped viewBox). Strategic Pathway's `brand/src/flatten_logo.py` is the
working version.

## Artboards, not image generation

One `templates/artboards.html` with a `.ab` element per asset at its platform
size (OG 1200x630, FB cover 1640x624, LinkedIn 1584x396, IG post 1080x1350,
story 1080x1920, video background 1920x1080, business card 1050x600, email
signature), then Playwright `locator.screenshot()` per id. Real type, no text
baked by a model, editable by the client. Include a quote post (owner's own
line, on pink-ink) and business card front/back. Copy the template into the
kit with its paths rewritten to the kit layout: a `make_kit.sh` that copies
fonts/logos/photos into `site/kit/`, rewrites `../../site/assets/...` paths
with sed, adds a README (contents, colour table, rules, credited name), and
zips it to the site root; grep the kit copy for leftover `../../site` (must
be 0). Render first, then assemble the kit, then link the zip from brand.html.

## Kit page contents

Logo variants with downloads, clear space and minimum size, don'ts (rendered
live with CSS filters), palette with hex/RGB and measured WCAG ratios (logo
brights usually fail with white text: say so and give them ink text),
type specimens, live components from the site CSS, voice table rewriting the
site's own lines, imagery direction, template gallery, zip. Check `clamp()`
inside inline styles has spaces around `+`; without them the declaration is
dropped silently.

## Kit page pitfalls

- Never call `scrollIntoView` on a section-nav link from an IntersectionObserver to keep the active link visible. It scrolls the page as well as the nav, and its smooth scroll pulls the reader back mid-scroll. Scroll only the nav: `nav.scrollTo({ left: nav.scrollLeft + (a.left - n.left) - (n.width - a.width) / 2 })`. Test with real wheel events and check that `scrollY` never goes backwards.
- Display faces without an italic (Lexend, most geometric sans) get a fake oblique from `<em>`. Set `font-style: normal` on emphasis in headings and use colour or weight instead.
- When the build script holds CSS in a Python string, check that new `@font-face` rules landed in the CSS output and not in the docstring (`grep font-family kit/brand.css`). The render step's `document.fonts.check` will report false if they didn't.

## Image tools on this machine

No generator key is set by default: Meshy MCP needs `MESHY_API_KEY`, the
Higgsfield CLI needs an interactive `higgsfield auth login` approved by Sai in
his browser, and keyless pollinations output is watermarked and low quality.
Ask once with a clarify that offers the fallback (client's own photos).
