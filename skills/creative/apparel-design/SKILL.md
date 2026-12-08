---
name: apparel-design
description: "Use when designing t-shirts, jerseys or club uniforms."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [apparel, t-shirt, jersey, merch, uniform, mockup, svg, print]
    related_skills: [logo-design, grill-me, social-page-branding]
---

# Apparel design (shirts, jerseys, club uniforms)

For Sai's clubs/brands (Pickle Blinders Club, pickleball). Output = real
rendered front/back mockups he can compare, not a description.

## When to Use

- "design a shirt / jersey / uniform / merch", club or event apparel
- Redesigning or simplifying an existing shirt mockup
- For the logo itself in depth, also load `logo-design`.

## Procedure

1. **Critique the existing design first** if he sends one: count the elements
   on each side and name what breaks the brief (e.g. "minimalist" vs a crest
   with 7 elements). Offer a style menu (flat mark / typographic / club stamp
   / line-art mascot / athletic / monogram) as a short table.
2. **Grill with clickable choices.** Every round goes through the `clarify`
   tool, never chat text or markdown `- [ ]` boxes (not clickable in the
   Hermes desktop app; Sai explicitly asked for clickable boxes). Max 5
   questions/call, 4 choices each, recommended first, multi_select for
   tick-all. Final go/no-go also via clarify. Free-text answers often
   replace an assumed option (e.g. drop the mascot): re-plan the next round.
   Frontier order that works:
   - R1: who it's for (uniform/event/merch), mascot fate, fabric+print,
     colours, which text stays.
   - R2: art detail (crop, prop, placement front/back), second colourway,
     quantity + deadline.
   - R3: back layout options, drawing style (outline/solid), trims
     (piping), typeface family.
3. **Find brand facts yourself.** Pickle Blinders brand lives in
   `sai-pms/pickle-blinders-kit/design-artifacts/pickleblinders/`
   (`brand/marks/*.svg`, `brand-system/`). Palette: soot `#0B0A08`, cream
   `#FBF4D6`/`#FEF6C2`, charcoal `#34322D`. Kit fonts: Archivo Narrow, Alfa
   Slab One, Playfair Display, Cinzel.
4. **Draw the mark as stroke-only SVG in Python** (`mark.py`: dict of named
   paths + `mark_svg(color, sw)` + a reduced `cap_icon_svg` for tiny
   placements). Render with `rsvg-convert -w 600 -b white` and look at it
   after every change; expect 3 iterations.
5. **Build mockups** (`build.py`): plain crew-neck tee path in a 400x460
   viewBox, nest the mark as an inner `<svg>` with its own viewBox, one
   row per colourway (front | back), web font via Google Fonts link, then
   `chromium --headless=new --virtual-time-budget=8000 --window-size=940,1780
   --screenshot=...`. Stack rows in one column (no flex-wrap) or the third
   colourway gets cut off. Deliver via `MEDIA:` path.
6. Work dir: `pickle-blinders-kit/design-artifacts/pickleblinders/shirts/`
   (mark.py, build.py, renders/).

## Tee Studio (editing + print export)

`shirts/studio/tee-studio.html` is the editor Sai uses: 9 print areas
(chest L/R, front centre, sleeves, nape, back name, back centre, hem),
layers of text / art / seal / razor blade / uploaded image, all sized in mm
on an adult-M garment, with a close-up of the selected area. It autosaves to
IndexedDB with versions, and loading a version or importing first backs up
the current design. Source is `studio.js` + `studio.src.html`. Rebuild with
`python3 shirts/studio/build_studio.py`, which inlines fonts, opentype.js and
the marks into one offline file. Rebuilding never touches saved designs.
- Add new art to `stencil.py` / `mark.py` and register it in `ART` in
  studio.js. Use kind `mask` for solid art with knockouts (`__INK__`,
  `__UID__` placeholders) and kind `stroke` for line art (`currentColor`,
  `__SW__`).
- Garment is Sai's photo mockup (`studio/photo/ref.png`, black tee with
  cream side piping), not a drawn tee. `prep_photo.py` (opencv) removes the
  old art and writes scene/alpha/pipe/shade/light maps + calib.json. The
  studio recolours fabric and piping (multiply shade, screen light) and
  shades prints with an feImage filter. Zone positions in photo pixels live
  in `PHOTO_POS`. A new reference photo means re-running prep_photo.py and
  updating ART_BOXES + PHOTO_POS. Pitfall: a `<g mask>` isolates its
  children, so mix-blend-mode inside it blends against transparency.
  Put blend layers in the same group as their backdrop.
- Club mascot = `shirts/mascot.py` (shapely, `uv run --with shapely --with
  numpy`). It draws a pickleball in a flat cap, shades and cigar, with smoke.
  Output is ONE evenodd compound path with true knockouts: no masks, no
  strokes, so it is safe for any printer. Sai rated the stencil/seal chest
  logo 4/10 and picked this mascot, one ink cream, with "PBC" in Alfa Slab
  One underneath. Default chest size is 78 mm.
  Lessons from 8 iterations:
  - Space the holes as a hex grid projected onto the sphere, squashed
    toward the rim. A random scatter reads as a cookie or golf ball.
  - Drop any hole that touches a feature; never clip it.
  - Draw smoke with Catmull-Rom splines and widths tapering from 8 to 2
    units, kept clear of the ball. Bezier wiggles self-loop.
  - Clip the shades frame to the ball.
  - Knockout gaps of about 3 units (about 1.2 mm at 78 mm) separate the
    cap, cigar and ball.
- Test with Playwright against /usr/bin/chromium. `window.__studio`
  exposes checks/areaSvg/mockPng/specMd.

## Print-quality rules (built into the studio's Print check)

- Text goes out as outlines (opentype paths), and SVGs are sized in mm at
  100%. PNGs carry a pHYs chunk at 300/600 dpi.
- Minimums: sublimation uses 0.3 mm lines and 2 mm caps, DTF 0.5/2.5, screen
  0.5/3. High-contrast serifs (Oranienbaum, Playfair, Cinzel) have hairlines
  of about 5-7% of cap height, so small sizes fail DTF and screen.
- **Sublimation can't print light ink on a dark shirt.** Black or charcoal
  needs full-panel sublimation on white polyester, or DTF.
- Raster uploads need 300 dpi at print size (under 150 dpi is bad). Prefer
  PNG or SVG over JPG.
- Solid stencils (a cap with cut panel seams, a face in shadow) print far
  more robustly than the thin outline mark. Sai liked Peaky stencil tees,
  seals with "BY ORDER OF THE ..." ring text, and the razor-blade badge.
  Clip seal centre art to the inner circle, or it covers the bottom text.

## Defaults Sai chose (reuse as recommendations)

- Dri-fit + sublimation (playing in PH heat, 1-5pm outdoor courts).
- One ink; black/cream primary, plus cream and charcoal shirts to compare.
- Keep: player name, PBC, "Marey Courts". Drop lore taglines nobody gets.
- Back: tiny icon at nape, name across shoulders, venue small at hem.
- Condensed serif like Peaky title cards (Oranienbaum works as a stand-in).

## Pitfalls

- **Pop-culture characters: draw the attitude, not the actor.** Flat cap,
  brim over the eyes, turned-up collar = Peaky without a likeness of a real
  person on a uniform.
- **Front-view flat caps read as beret/police cap** unless the crown is low
  and wide, the brim is a crescent over the eyes, and the cap tilts ~5deg.
- **Paddle = rounded-square head + short handle**; an oval head reads as a
  tennis racket or hand mirror.
- **Nape icons under ~3 cm turn into blobs** (a cap outline reads as a halo):
  draw a heavier small-size cut or use letters instead.
- **Thin outlines look sketchy in dark ink on light shirts**; cream ink on
  black/charcoal reads stronger. Say which colourway you'd pick.
- Before sending to a printer: convert live text to outlines and export
  print-size SVG/PDF; ask the printer's sublimation lead time (~2 weeks).
