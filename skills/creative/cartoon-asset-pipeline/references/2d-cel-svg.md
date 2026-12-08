# 2D cel look in SVG (Python generates SVG, headless chromium renders)

Kit used: `batang-90s/2d/lib/` (toon.py primitives, face.py, cast.py, bg.py, render.py). Needs only python3 + `chromium`.

## Look recipe (flat cel, Sanmao-era)
- Fill + ONE hard crescent shadow (same shape offset, masked) + outline in a dark shade of the fill (#3B2316), 4-5 px at 1000 px figure height. No gradients on characters.
- Shadow tone = fill x0.8 mixed 14% toward warm brown. Hair shadow darker (x0.55) plus one pale highlight stroke.
- Big round heads (kids ~4 heads tall), small nose, dot eyes with white highlight and heavy upper lid, tilted tapered eyebrows for expression, mouths with tooth block and flat tongue.
- Backgrounds are painted: sky gradient + layered flat cloud shapes (warm underside, cool top) through an feTurbulence+feDisplacementMap "paint" filter, hills, brush-streak grass, tuft triangles; finish with vignette + feTurbulence grain (overlay blend).

## Render
`chromium --headless=new --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=S --window-size=W,H --screenshot=out.png file.html` with the SVG inlined in an HTML page (filters, masks, blend modes work; transparent needs `--default-background-color=00000000`).

## Pitfalls
- Define each Part's path once in `<defs>` and `<use>` it for fill, clip and mask; re-emitting the path duplicates edges.
- Tube/limb outlines from offset points: flat-cut ends (sleeves, trouser hems) need a round cap at the start only; round caps on both ends make sleeves look like sausages. Split the point list at len(path) and close the flat end with a straight `L`.
- Hair cap: derive it from the head outline scaled ~1.045 (sorted by angle, left temple to right temple), not an ellipse, or skin peeks out.
- Hand scale: palm ~35 px wide at 1000 px figure height; larger reads as mittens, thinner as spidery. Still the weak spot: thicker shorter fingers and hand-varied line weight are the next improvement.
- Raised-arm angle sign flips per side; an arm raised toward the head hides behind it, so test both sides.
- Scene frames: add an elliptical ground shadow per character and anchor kite strings to hands, otherwise figures float.
- Torso bells out if waist > shoulder width; keep kid waist ~0.75-0.85x of shoulder span.
