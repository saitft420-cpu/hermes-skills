# Cartoon cast and background props (code-built, original art)

Use when a page's posts need recurring characters and scene nuances (family, neighbours, local props) and the user asks for "models" or "sample characters". Reference build: `balik-tanaw/brand/build_characters.py`.

## Build
1. One script, one `character(params)` function in local coordinates (feet at y=0, up is negative), so every character shares the same body and a fix propagates. Params: skin, hair style, top/bottom type and colour, footwear, sleeve, head size, face options (glasses, mustache, mood), `back` (drawn behind the body, e.g. backpack) and `extra` (drawn on top, e.g. towel, ladle). Scale each character by height (adult 1.0, elder ~0.87, teen 0.8, child 0.74, toddler 0.48 with a bigger head).
2. Write the cast as a list of dicts: id, name, one-line note of its cultural markers, params, scale. Cover the family (father, mother, grandfather, grandmother, sister, brother, toddler) plus 2-3 neighbours with a job (tindera, tambay with guitar, street vendor). Give each an era/culture marker in clothing or a held object (sando + towel, daster + ladle, rosary + fan, uniform + backpack, holen).
3. Props are separate functions in the same coordinate style: pole with tangled wires, roof TV antenna, sari-sari store with candy jars, jeepney, laundry line, basketball ring, Santo Nino altar, monoblock chair + electric fan, mango tree, window with parol, tricycle.
4. Outputs: one transparent SVG + PNG per character (`rsvg-convert -w 840`), `_cast-sheet.png`, `_props-sheet.png`, and one `_sample-scene.png` composing cast + props, so the user sees them working together.
5. Palette: reuse the page's brand kit colours; keep all art original (no copyrighted characters).

## Era prop library and branded props
When the user asks for "more props" across an era (e.g. every Filipino household 1990 to 2010), build them as data, not one-offs:
- Split into dict files by group (home, games/gadgets, street/food, seasonal); each entry is `name -> (era tag, svg)` with the origin at bottom-centre. One `build_props.py` writes a per-item SVG + PNG and a titled sheet per group (era tag under each label), and a viewBox of about `-220 -330 440 400` fits every item.
- Era tags are the builder's judgment; tell the user and offer to change them.
- Branded props ("copy the brands in cartoon way", only brands well known in that era) live in their own file and folder (`props-brands/`), separate from the generic gadgets so the user can pick either. Draw simplified shapes in the brand's colours with the name as plain lettering, never an exact logo; keep the lettering to what the shape can hold (pack, tin, can, bottle label, strip). Say once that monetization or ads mean swapping names for generic labels, and add that to the brand kit's open decisions.
- Compose one branded sample scene (store with sign, hanging sachets, bottles on the ground) so the user sees them in use.

## Pitfalls
- Do not rotate text 90 degrees to run down a bottle or tube: the transform lands the text off the shape and leaves a stray ghost label elsewhere in the scene. Put a horizontal label band on the object instead.
- Brand text must fit its shape at the sheet's scale; overlapping fanned items (three load cards) clip each other's names, so space them out or shrink each with `scale()` before rotating.
- A sheet cell that nests the per-character `<svg>` and string-replaces its header breaks silently when the height changes (all labels pile into one cell). Build a `char_group()` returning only the `<g>` and reuse it for both the standalone SVG and the sheet.
- Duplicate attributes on one SVG element (two `stroke-width`) make `rsvg-convert` exit 1 while Chromium still renders; run the rsvg export, not just the HTML shot.
- Cream-on-cream props vanish on a cream sheet (white monoblock chair); give props a colour that contrasts with the background.
- Thin shapes read as the wrong object (a towel as a single stripe, a tricycle as a toy car). Look at every character and prop at full size and redraw the ones that need a caption to be understood.
- Keep sample-scene labels and signs clear of characters; a tall character in front of a store sign hides the shop name.
- Static front-facing poses suit cards and carousels only; reels need poses and expressions, so offer them next.
