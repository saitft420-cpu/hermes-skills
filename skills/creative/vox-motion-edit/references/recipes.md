# Recipes: Vox / documentary techniques → HyperFrames

Each recipe: **physical cause → his After Effects recipe (values) → our build.** Numbers marked (SEEN) were read off his screen, (SAID) were spoken, (≈) are our translation. The source video number points into `corpus-index.md` and its notes file, which holds the full detail. Kit names: `V.*` = `vox-fx.js`, `.vox-*` = `vox.css`, `#vox-*` = `vox-defs.html`.

---

## 1. Paper ground (033, 028, 046, 063)
Cause: real paper picks up the room's light temperature and is never #fff.
- AE: shift the solid ~4% toward saturation, warm hue (SAID). Paper layer opacity 95–97% so it bleeds through. Curves pulls highlights down ~10%. Noise HLS ~8% grain. Map White To `#FBFBF6`.
- Stacked sheets: top sheet at ~90% opacity so the page beneath bleeds through (044, "91%" SEEN). Tint each stacked sheet slightly differently (063).
- Build: `.vox-paper` (`#F4EEDF` + `paper-cream.jpg`). Grid paper: add `.vox-grid` (roughened lines). Dark variant: `.vox-dark` `#141414` with paper on **screen** (044 text callout).

## 2. Texture layering (006, 020, 058, 059, 033)
Cause: every real surface has fibre, print dots and light falloff.
- Blend by the texture's background (058): white-backed → Multiply; black-backed → Screen/Add; for Overlay/Soft Light, first desaturate and use Levels to move the grey point under the histogram peak (meter 28% → 50% SEEN).
- Set strength with Curves or Levels **on the texture**, not opacity (006, 058).
- One texture per band (020): highs = noise/grain, mids = halftone, lows = light refraction or leak. Never two in one band.
- Magazine scan → High Pass → Overlay keeps only its detail (059).
- Build: `.vox-tex.halftone` (overlay), `.vox-tex.paper` (overlay), `.vox-tex.leak` (screen, opacity ~.6), `.vox-tex.dust` (screen). Strength: `filter: contrast(…)` on the texture layer. Better textures: texturelabs.org (free, commercial OK). Drop them into `assets/` and swap the url.

## 3. Roughen + boil (033, 034, 044, 051)
Cause: hand-drawn and printed lines are never vector-perfect, and stop-motion redraws them each frame.
- AE: Roughen Edges, border 2 → **0.3** for grid lines (SAID). Pen 5 px: **border 3.5, sharpness 1, complexity 2, scale 100** (SEEN 044). Line boil: Turbulent Displace amount 80 / size 2, plus a second displace at 25 / 52, with random seed `time*4` (051). Line art: Turbulent Displace 50/2/2, then Roughen Edges "Photocopy" border 10 (034).
- Build: `filter:url(#vox-roughen)` for grids and thin lines; `#vox-pen` for markups; `V.boil(tl, "#vox-pen-noise", t, dur, 4)`. Boil one feTurbulence and every element using that filter boils with it.

## 4. Posterize time (033, 016, 023, 056, 047)
Cause: hand animation was drawn on twos, and tweening made motion sterile.
- 12 fps = on twos, the default "on every comp" (SAID 033). 8 fps = "super collagey". 4 fps = macro paper slides (047).
- Build: `ease: V.stepped("power2.inOut", dur, 12)` per tween. For a whole motion-graphics render: `ffmpeg -i out.mp4 -vf "fps=12,fps=24" out-twos.mp4` (not over talking heads).

## 5. Chromatic aberration (003, 005, 033, 059, 047)
Cause: cheap lenses and CRTs split the colour channels.
- Amounts (Quick Chromatic Aberration, free plugin): 0.5 "sauce" layer, 0.8 graphics, 1.2 screens, 2 archival. 1.5 on graphics = "amateur". Quick CA 4 / position 7.5 seen in 059.
- Build: text and graphics use `.vox-ca` (±1 px red/cyan text-shadow). Footage: `media-treatment` `chromaticAberration` ~0.1–0.2. Rendered-frame pass: `ffmpeg -vf rgbashift=rh=-1:bh=1`.

## 6. Exposure flicker + film wobble (009, 019, 031, 057, 033)
Cause: film exposure and projector gate weave vary frame to frame.
- AE: Exposure with `wiggle(2,.04)` or ±0.03 at 2 Hz on graphics (009, 019); `wiggle(24,.05)` on footage and screens (033). Position `wiggle(6,1)` gate weave (009); 057 uses `wiggle(12,2)`.
- Build: `V.flicker(tl, "#flick", 0, D, {hz:2, amp:.05})` (graphics) or `{hz:24, amp:.04}` (screens); gate weave = `V.jitter(tl, cam, 0, D, {hz:6, amp:1, rot:0})`.

## 7. Screen recordings / websites (005, 019, 032, 055, 033)
Cause: a filmed monitor has scan lines, refresh flicker and lens falloff, and Vox never shows a static screenshot.
- AE: scan lines on Color Dodge/Overlay at **46%** (SEEN 005), or Venetian Blinds 5% / 90° / width 8 / feather 1 over a black Solid Composite (033). Then CA 1.2, vignette, exposure `wiggle(24,.08)`, and a smooth camera move across the page. CRT: a 50%-grey recording of a real screen on Overlay; template sliders Downsample 69%, Smudges 50%, Flicker 20 (032). Phosphor tint: Colorize hue 19°, sat 25 (055).
- Build: screenshot `<img>` with `media-treatment` `scanlines` (0.35 / count 0.17) + `chromaticAberration`, or `.vox-scanlines` over a graphic screen. Add `.vox-vignette` and `V.flicker({hz:24})`, then `V.drift` across the region the VO names.

## 8. Footage homogenization (012, 033, 050, 062)
Cause: archival from many sources looks like one film once it shares a lens and a stock.
- AE stack on all clips: Fast Box Blur 6 at the edges via an inverted, feathered radial mask; CA 2; exposure `wiggle(24,.05)`; Add Grain size 1.4 (033). Documentary photo (050): Compound Blur edge max 15, film dust ("Grunge 353"), vignette, slow zoom.
- Build: the same `media-treatment` patch on every `<video>`/`<img>` (grain, vignette, chromaticAberration, filmArtifacts), and one shared `.vox-grain` + `.vox-tex.dust` above everything. Post-render alternative: `ffmpeg -vf "split[a][b];[b]gblur=sigma=6[bb];[a][bb][mask]maskedmerge,rgbashift=rh=-2:bh=2,noise=alls=12:allf=t"` with a radial mask PNG.

## 9. Photos: duotone, newsprint, halftone, hiding low-res (025, 049, 069, 018, 045, 036)
Cause: printed photos are tinted, dotted and never pure B/W.
- Tint: blacks → petrol `#1F4F6A`, whites → cream (025). Backgrounds: blacks → dark grey, whites only slightly brighter, plus dust (049). Aged green photo filter `#71AF6C` (069). Halftone hides low-res images (025, 069). A high-res halftone on Overlay plus a slow move makes still images shimmer with moiré (018, 045).
- Build (graphic layers): `filter:url(#vox-duotone)` / `url(#vox-newsprint)`. Real photos: `media-treatment` preset `editorial-halftone` / `two-ink-print` / effect `halftone` (0.94 / size 0.36), then `V.drift`.

## 10. Collage (025, 026, 063, 015, 028)
Cause: it's physically cut paper, stacked and photographed.
- Three hacks (063): paper never pure white (tint each sheet differently); photos are **cut, not placed** (split into irregular overlapping fragments, each at a different opacity, with type in the gaps); a different texture per layer.
- Motion: pieces hard-pop one every 0.1–0.2 s (063 strip), with no slides; stop-motion jitter at 2 steps/s, ±6 px instead of a smooth wiggle (026); Posterize 8.
- Depth: lower contrast in the background, more in the foreground (015). Fake paper: Bevel/drop shadow + paper texture + uneven light (028).
- Build: `.vox-cutout` (torn edge `#vox-edge` + drop shadow), `.vox-card`, `V.popIn(tl, pieces, t, .12)`, `V.jitter(...)`.

## 11. Pen / marker markups (014, 044)
Cause: a journalist circling the evidence by hand.
- Draw the path **rough**: points nudged up and down, never end to end. 5 px blue (`#2B4FB8`) or red (`#C8161D`), Multiply. Trim End 0→100 over ~1 s with a slight ease, then erase with Trim Start. Roughen 3.5, boil `time*4`, posterize 12. Reuse the same effects on arrows. Chalky variant: a second Roughen pass at lower scale (014).
- Build: `<svg class="vox-markup"><path class="pen|red" pathLength="1" d="…"/>`, `V.drawOn(tl, path, t, .9)`, `V.drawOff(tl, path, t2, .5)`. White markups on dark: `svg.vox-markup.white`.

## 12. Highlighter (044)
Cause: a real highlighter has a small tip.
- Use it on body text only; the stroke width equals the line height (≈25 in his comp). Oversized highlighters over headlines are "the common mistake". Multiply. **Near-linear** ease at reading pace ("don't speed up mid-sentence"). Two displacements: small and sharp, then large and low (hand wobble). Stagger multiple lines.
- Build: `path.hl` with `stroke-width` = line-height px, `V.drawOn(tl, hl, t, chars*0.04, "none")`.

## 13. Contrast callout (044, 039)
Cause: an editor dims everything except what matters.
- Map/image: Curves raises the black point (a milky wash) everywhere except a feathered, inverted mask on the target. **Hard cut on.** A parent controller punches in with its **peak velocity on the cut**; a circuit-breaker SFX lands on the cut. Label: white serif in a dark box ("Look here") + a red ✕.
- Text: body opacity 100→20 while the group scales 100→110%, then the key words wipe in at full strength (feather 55, 270°), starting slightly **after** the zoom.
- Build: wash = a duplicate layer at `opacity:0` with `filter:contrast(.55) brightness(1.25) saturate(.6)` and an SVG mask cut-out; `V.cutOn(wash, t)` + `V.pushAtPeak(ctrl, t)`. Text: `V.contrastCallout(tl, body, ctrl, keyEl, t)` with `.vox-wipe` on the key-word duplicate. Guide the eye with contrast (039): the target keeps full contrast and saturation.

## 14. Focal blur / macro depth of field (004, 044, 047, 011, 064)
Cause: a lens focuses on one plane.
- AE: Compound Blur driven by a hidden radial-gradient map (inverted, gradient compressed); move the focus point with long, extreme eases (044). Macro text: Camera Lens Blur radius 8→13, black→white→black linear blur map, inverted, so the centre band stays sharp; plus CC Vignette (047). Focus "hunting" during a zoom: blur 0→4→6→0 px (011).
- Build: two copies of the layer; the top copy blurred with a mask such as `radial-gradient(circle at var(--fx) var(--fy), transparent 0 18%, #000 30%)`. Tween `--fx/--fy` with `power3.inOut` over 2–3 s. For macro, use `linear-gradient(180deg,#000,transparent 38%,transparent 62%,#000)`.

## 15. Maps (001, 004, 054, 061, 044)
Cause: Vox maps are printed matter with hand annotation.
- Base: Google Earth Studio render, B&W or desaturated; coloured regions on Overlay; radial gradient on Multiply plus compound blur as a spotlight (004). Johnny Harris maps: CC Burn Film reveal 100→0 (061). Built-in Vox elements (054): cursor, monospace counter (`font-variant-numeric: tabular-nums`), radio rings.
- Rings: white, width 8 → 0–1, Sawtooth In, tilted flat in 3D, with the same blur map + CA 0.8 (044). Build: `V.rings(tl, circles, t, dur)` inside a wrapper with `transform: perspective(1200px) rotateX(60deg)` set via GSAP `set`, not CSS.
- Real places: use baked imagery (`/hyperframes` `film.md` "Maps and real places"), never drawn geography.

## 16. Ink text: Netflix-doc paper (047, 021, 006)
Cause: typed or printed ink soaks into porous paper.
- Paper: crinkled texture, tinted from the reference's shadows/highlights (oxidized grey-khaki ≈ `#B9B6A2`), contrast restored.
- Ink: Fractal Noise blotch + Roughen Edges, text on Multiply; Gaussian 2.5 (SEEN); three distance-0 shadows at 50/30/15% opacity with rising softness. Ink flecks: a duplicate behind with a 13 px stroke, Turbulent Displace, and Roughen with a high border so only specks remain. Type on texture: displacement map from the paper (006: "TEXTURE 3" layer); Turbulent Displace 40/2/1 + displacement from paper (red channel) + Noise HLS 23% grain 4 + Fast Box Blur 1, colour `#373030` on `#FAF5E9` (021).
- Move the paper **with** the text (Netflix's static paper looks uncanny), posterized at 4 fps.
- Build: `.vox-ink` (`#vox-ink` + multiply) + `text-shadow: 0 0 3px rgba(0,0,0,.5), 0 0 8px rgba(0,0,0,.3), 0 0 16px rgba(0,0,0,.15)`. "Sauce" finish = §14 macro blur + CA 0.5 + vignette.

## 17. Text animation (008, 011, 051, 067, 068)
- One text animation at a time: a yellow pop fading to charcoal, random letter order, or an odometer roll (008). Titles type in word by word, synced to the VO (011, 051).
- Film titles (068): Glow (threshold 60%, radius 24, intensity 1), Gaussian 4, Add Grain (Eastman Color Negative, intensity 1.9, size 0.6), inner/outer glow for halation. Expensive title sequences (067): see notes.
- Build: one `fromTo` per word (`V.cutOn` for hard type-on), or text-shadow glow + `.vox-grain` for film titles.

## 18. Ink bleed / ink reveal (016, 041, 001)
- Simple Choker 100→0 + Roughen Edges (border 1.6, sharpness 9.9, scale 10, complexity 2) + Posterize 12 (016). Ink footage as an inverted luma matte (041). Smoke-matte map reveal (001).
- Build: an SVG mask whose shape grows (`feMorphology` radius tweened, or a mask path) under `#vox-edge`, stepped at 12 fps. Or a real ink clip used as a luma mask via `mask-image` on a pre-rendered sequence.

## 19. Risograph (042)
- Two ink comps on Multiply, each with a halftone layer on Hard Mix at ~50%, slightly mis-registered.
- Build: two copies of the art in two inks (`#F5E61A` and `#2B4FB8`-style), `mix-blend-mode:multiply`, offset 2–4 px, each with `.vox-tex.halftone`. Or `media-treatment` `two-ink-print` on images.

## 20. Depth from flat images (027, 052, 064)
- Split into foreground, midground and background; 3D layers 1000 apart, 50 mm camera, slow linear dolly (052, 027). Easy depth for flat photos (064): a cutout subject over a blurred, lower-contrast background.
- Build: a wrapper with `perspective`; layers at different `z` set via GSAP; a `ease:"none"` dolly on the wrapper; background layer with `media-treatment` blur.

## 21. Transitions (010, 024, 053, 022, 012, 047)
- **Cut the curve** (053, 010, 024): parent both images to one strongly eased scale move (expo in/out) and hard-cut at peak velocity, continuing in the same direction. Build: `V.peakCut(tl, outEl, inEl, t, {duration:.7, scale:1.7})`.
- **Cut on action** (022): punch in or out between 1× and 2× while something is moving, never on stillness.
- **Footage blend** (012): one shared texture stack across the cut.
- **Light-streak flash** (047): a slow-shutter phone clip of light streaks, screened over the cut for 8–14 frames, with a shutter or whoosh SFX.

## 22. Nostalgia / analog (048, 031, 035, 038)
- Stranger Things imperfections (031): gate weave + exposure flicker. Analog "crunch" (035): Gaussian 3 + Unsharp Mask (radius ~5.3, amount 3.9, threshold 0), i.e. `ffmpeg gblur=sigma=1,unsharp=11:11:1.5`. Nostalgia edit (048): rapid archival montage at ~0.4 s per shot, film texture.

## 23. Music and emotion (007, 066)
- The documentary underscore is marimba or pizzicato: it stays out of the narrator's frequencies and is emotionally neutral (007; search terms in the notes). Music shapes the emotion of the same edit (066). See `sound.md`.
