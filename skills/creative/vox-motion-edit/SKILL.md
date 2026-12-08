---
name: vox-motion-edit
description: "Use when editing a video in Vox/documentary motion style."
version: 1.0.0
author: Oikawa (Hermes) for Sai, from Chris Moran's @craftedbycm channel
license: MIT
metadata:
  hermes:
    tags: [video, motion-graphics, vox, documentary, hyperframes, gsap, texture, shorts]
    related_skills: [hyperframes, seek-safe-gsap-fx-kit, media-use, narrated-explainer-video, history-explainer-videos, short-form-edit]
    source: "Chris Moran (@craftedbycm): 65 Shorts + 4 long breakdowns, reverse-engineered 2026-11-27"
---

# Vox / documentary motion edit

The Vox look, as taught across Chris Moran's whole channel, comes down to one idea: **clean digital graphics are the mistake, and each fix is a small physical flaw copied from the real world.** Paper is never pure white, ink bleeds, lines boil, motion runs on twos, screens flicker, footage shares one grain, and every move gets a whoosh. This skill turns his 69 videos into a HyperFrames workflow, plus a tested kit (`assets/vox-kit/`) that applies the look to our own videos.

This skill covers the edit's **grammar**. Use `/hyperframes` for the render contract and `/media-use` for music and SFX files. Rebuilding one specific Vox video frame for frame is `/reverse-any-video`.

## When to use
- Sai wants an explainer, history, money or story video (Short or long) to "look like Vox", Johnny Harris, Netflix docs, or editorial/collage.
- Adding a documentary finish (paper, grain, markups, callouts) to an existing HyperFrames project.
- Editing his own Shorts in Chris Moran's format: hook, before/after, steps, payoff, red caption pills.

## The rules (from the corpus; numbers are his)
1. **Material first.** "Screens feel like screens, paper feels like paper." Give every element a material before you animate it.
2. **Never pure white or pure black.** Use warm paper `#F4EEDF` (about 4% saturation, paper opacity 95–97%, highlights about 10% down) and charcoal `#1E1E1E`. Map photo blacks and whites to tinted greys or a duotone.
3. **Texture blend by its background.** Grey-centred texture → overlay or soft-light. White-backed → multiply. Black-backed (light leaks, dust) → screen. Set strength with contrast on the texture, **not opacity** ("opacity muddies your colours"). Use one texture per frequency band: noise (high), halftone (mid), leak or refraction (low).
4. **Posterize time.** 12 fps (on twos) by default, 8 for a collage feel, 4 for macro-paper slides. Render at 24 fps.
5. **Roughen every vector edge and boil it** with a new noise seed 4 times a second (`time*4`). Grid lines get a tiny roughen (border 0.3); a 5 px pen stroke gets border 3.5.
6. **Chromatic aberration stays subtle.** About 0.5 on the "sauce" layer, 0.8 on graphics, 1.2 on screens, 2 on archival footage. He calls 1.5 on graphics "amateur".
7. **Nothing static.** Stills, screenshots and maps always drift slowly, with exposure flicker (2 Hz for graphics, 24 Hz for screens) and moving grain.
8. **Cut the curve.** Use heavy expo eases and place the hard cut, callout or scene swap at the **peak velocity** of the move. Callouts switch on with a hard cut, not a fade.
9. **Glue the footage.** Push every clip through one shared stack (grain, edge blur, CA, flicker): "consistency beats which effect".
10. **Direct the eye.** Use a contrast wash outside the target, focal blur, a vignette, pen markups and highlighter. One idea at a time.
11. **Sound like you design.** Every move gets a whoosh, layered with a paper or cloth texture. Sound only the hero element. Mix VO at −6 dB, music at −20 dB (with a 2 kHz pocket), and SFX at −10 to −20 dB.

## Workflow

### 1. Plan the beats (before any code)
- Long-form or explainer: write the script, then list visual beats with `/hyperframes` `references/story.md`. Each beat names its **material** (paper, screen, photo, map, archival), its **attention tool** (pen, highlight, contrast, focal blur, rings) and its **cut** (peak cut, hard cut, flash).
- A Short in his format: follow `references/shorts-format.md` (hook formula, beat structure, captions, pacing of 1–1.6 s per shot and about 35 cuts/min).
- **Document, map and history reels for Sai are slower than Moran's Shorts pace.** At a median hold of about 1.9 s, he found the reel too fast to read on a phone. Plan for these:
  - a 3.0 s minimum hold per shot (about 2.2 s in the hook)
  - every text item held fully revealed and nearly still (3% or less scale change) for 1.5 s + 0.3 s per word
  - 4.5 s or more on documents, maps, timelines, split frames and quote cards
  - at most one new element every 1.2 s
  - 4–8% camera moves, with peak cuts and whips only at scene changes and one or two turning lines
  
  Slower means fewer changes and longer holds; keep the 12 fps stepping and the boil.
- **"Go wild" / "optimize the motion" on a reel he already called too fast:** keep the holds above. Spend the invention on 5 to 8 motivated transitions at scene changes and turning lines, plus easing, parallax and overshoot inside shots. Never add cuts. Transitions that fit paper/map/document material:
  - a continuous map dive (country → island → pin) that match-cuts into the next object
  - a wipe carried by the recurring motif (the hawk's wing)
  - a paper tear or page turn into a document
  - a red pen circle that ink-bleeds into the next plate
  - an ember burn-through into a dark palette on the conflict line, together with the music turn
  - shape match cuts (a dot to a tower silhouette)
  - a film-burn flash into the end card
  
  Each must be seek-safe, show for 8 frames or more, and expose no black. Give each one designed sound.
- **Subtitles: burn them in, with a yellow highlighter, on Sai's Vox videos, long-form 16:9 included.** Leaving them as a side `.srt` (the Vox/Kurzgesagt convention) got a follow-up ask for burned-in highlighter subtitles; plan them in the build from the start and still ship the `.srt`/`.vtt`.
- **Adding them to a finished render** (no HyperFrames re-render, minutes not hours): template `outputs/content/war-on-drugs-ph/video/captions-burn/burn_captions.py`.
  1. Take the lines from the integrator's `captions.srt` (its breaks are already tuned) and the times from `vo-words.json`. Align them by normalised characters, because Edge merges tokens ("June 17, 1971"). Split a merged token's time by its character share.
  2. 16:9 look that read well: one line at a time on a paper strip (`#F4EEDF`, rough edge, soft shadow, 64 px from the bottom) in Noto Sans Bold 46 px charcoal. A yellow highlighter (`#F2E14C` about 85%, slight tilt) sweeps under each word over its spoken span, stepped on twos, and stays.
  3. Draw the overlay band with Pillow and pipe raw RGBA into one ffmpeg pass: `-f rawvideo -pix_fmt rgba -s 1920xH -r 24 -i - -filter_complex overlay=0:Y`, audio copied, written under a new name.
  4. Avoid source tags: detect solid charcoal boxes in the band on the master (6 fps, 8x4 cells, connected components 20–68 px tall, up to about 1200 px wide, fill above 0.6; a 60 px limit missed the film's 64 px tags). Cache the detection under a name tied to the source render: a re-cut film needs fresh detection, and a reused cache places strips against the old frames. Then diff the fresh plan against the last reviewed placements by line text: the 1/6 s sampling falls at another phase and moves a few lines on brief or false hits (map coastline hatching), so keep the reviewed placement unless the picture under the line changed. On a clash, slide the strip sideways first: a raised strip covered chart baselines and figure grids. When the line is too wide to clear, move the strip down or up for that whole shot with a per-line (y, dx) override. When a line's window runs past a cut or into a push that carries a label into the band, end the line on the cut. A tag on a document page merges with the page text in the detector, so look at stills of every moved or clashing line and fix those with a per-line override.
  5. The detector sees only dark boxes. Labels, pen notes, signs, cards and chart labels are invisible to it, so look at the clean picture under every strip: outline each line's strip box on the clean master at mid-window, plus the most different frame when the picture changes inside the window (template `outputs/content/war-on-drugs-ph/video/qa/caption_under.py`). On that film this pass found 8 clashes that v3 had shipped with (the 60 px height limit hid 2 more); stills of the moved lines and a 1-per-8 s band crop had missed them all. Then check stills at the changed lines and the 1-per-8 s band crop. Washed or out-of-focus page text may sit under a strip; a 2–5 frame overlap inside a fast move can stay, but say so in the review.
  6. Cap the upload copy with `-maxrate 7M -bufsize 14M` beside CRF 20: grainy Vox frames balloon at CRF alone (555 MB and climbing for 6:20).
- **Word-highlight captions (Sai's ask for the Tagalog cut):** the full spoken words in 2–5-word chunks (≤ 22 characters a line, 2 lines at most, never across a cut), paper-white text with a thin charcoal stroke, no pill. The word being spoken gets a hand-drawn yellow marker swipe behind it (`#FFD93D` about 85%, skewed, rough SVG edge) and turns charcoal. The swipe draws in 80–120 ms at the word's start and jumps to the next word, stepped at 12 fps. This replaces the 1–3-word red pills for that cut. Check a crop of the caption band at 20 or more word changes, plus the UI-zone test for yellow.
- **Slowing down an already-voiced cut:** don't re-synthesize the voice (TTS reads change and the pronunciation check is lost). Cut the locked `vo.mp3` at the `vo-lines.json` line boundaries and re-stitch with longer gaps: about 0.6 s between plain lines, 0.85 and 1.25 s at written pauses, 1.7 s at scene changes. Then shift each word's time by its line's offset to make the new `vo-words` file. Template: `outputs/content/why-nations-fail/dumaguete-history/vo/v4/retime_vo.py`. On that reel it added about 16%, taking 2:05 to 2:25.
- **Inserting or replacing lines in a locked VO** (a new section, a reworded line): synthesise only the new lines with the same voice, rate and gap rules, splice them into the locked `vo.mp3` at a line boundary, and shift every later word and line by the measured difference. Write the result to a new folder (`vo/v2/`) with an `insert.json` (insert time, shift, new line ids like `S4-02a..f`) and leave v1 untouched; old line ids stay valid, so every pin still resolves. Template: `outputs/content/war-on-drugs-ph/vo/insert_vo.py`. Add phonetic respellings for new names before synthesis, then Whisper the new span: TTS names need listening even when Whisper misspells them. Filipino names, places and terms: write each respelling from the word's IPA, and offer the free `en-PH-JamesNeural` voice as an alternative (`filipino-explainer-video/references/tts-pronunciation.md`).
  - **Rewording part of one line:** keep the locked audio up to the last unchanged word (cut a few ms into the following pause), synthesise only the new sentences, join them with the normal line gap, and shift everything after the old line's end by `new_end - old_end`. Template `outputs/content/war-on-drugs-ph/vo/replace_tail_vo.py` (writes `vo/v3/` + `replace.json`).
  - **Check every new word that has a near-homophone** (raise/race, pace/phase) on the new span alone, cut to ±0.3 s, with two Whisper models (`medium.en` and `large-v3`, cpu int8). A 20 s window around it lets the language model guess from context, so it can call the right word wrong or the wrong word right. If both models hear the wrong word, reword ("pay raise" for "raise") instead of respelling: respellings ("raize", "rayz") came out worse. Test candidate wordings as the whole line, then tell Sai what changed from the approved line and why. Move a rejected take aside (`mv -n vo/v3 vo/v3-rejected-<why>`), never delete it.
- **Adding a section to a finished film:** one builder (not parallel scenes) with a brief that names the slot, the new VO folder, the props list and the honesty rules for that section; it switches the clock to the new VO, checks that scenes before the insert render frame-identical and scenes after it match the old render shifted by the insert, builds props under their own `assets/_build/<letter>/`, re-mixes the whole film, re-renders under a new version name and re-burns the captions with fresh tag detection. Place a new section where it extends the film's running argument (an incentive section beside the scene that set up the price logic), and end it with a match cut back to that scene's prop.
- **End cards and sign-offs get the film's full craft, never a crossfade into a flat card.** Sai rejected a plain card (flat paper, flat ink box, icons popping on) as no effort. Build one motivated physical move out of the live film (3 depth planes, stepped, no black frame) and textured props that each have an entrance, a shadow and a sound; leave a 4 s hold. Adding or replacing one on a finished film without re-rendering it: `references/end-sequence.md`.
- **Depth on paper and photo shots** (when he asks for depth, or a shot reads flat):
  - three planes: a defocused back plate (4–8 px blur, 1.00× the camera), a sharp subject (1.06–1.10×) and a blurred fore element at the frame edge (10–16 px blur, 1.14–1.20×) made from the scene's own material
  - soft contact shadows on paper pieces, lit from one key light everywhere
  - 4–8° perspective tilt on documents
  - one rack focus per scene on its key line
  
  Put the values in shared helpers so every scene matches.

### 2. Scaffold the project and drop in the kit
```bash
npx hyperframes init <dir> --example blank --resolution portrait --non-interactive --skip-skills --skill=hyperframes   # or landscape
mkdir -p <dir>/assets && cp -r ~/Projects/sai-pms/.claude/skills/creative/vox-motion-edit/assets/vox-kit <dir>/assets/
```
- Root `<head>`: GSAP, then `<script src="assets/vox-kit/vox-fx.js">` and `<link rel="stylesheet" href="assets/vox-kit/vox.css">`.
- Paste `assets/vox-kit/vox-defs.html` (the SVG filters) **once** into the page.
- **Font names must be set in an inline `<style>`.** A family named only in the linked `vox.css` falls back to Arial at render. Set `.vox-title,.vox-cap{font-family:"League Gothic"}` and `.vox-aside,.vox-label{font-family:"Playfair Display"}` inline.
- Working template: `templates/demo-short/index.html`, a 10 s vertical piece that uses every helper. It passed `check` and rendered; copy it and swap the content.

### 3. Build the layer stack (bottom → top)
1. Ground: `.vox-paper` (cream) or `.vox-dark`, plus `.vox-grid` if it fits.
2. Content per scene, inside a `.cam` wrapper (the "null controller") that GSAP moves. Paper textures parented to the content move with it ("move the paper with the text").
3. Markups: `svg.vox-markup` paths (`.pen`, `.red`, `.hl`) with `pathLength="1"`.
4. Finishing stack, full-frame, each marked `data-layout-ignore`: `.vox-tex.halftone`, `.vox-tex.leak`, `.vox-vignette`, `.vox-grain-wrap > .vox-grain`, `.vox-flicker`.
5. Captions: `.vox-caps > .clip.vox-cap.pill` (made by `scripts/vox_captions.py` from Whisper words).
- **Real footage and photos:** treat them with `npx hyperframes media-treatment` (HyperFrames rule 11; no CSS filters on footage). Presets and effects that match this look: `editorial-halftone`, `two-ink-print`, `halftone`, `scanlines` (screens), `chromaticAberration` (0.1–0.2), `filmArtifacts`, `vignette`, `grain`. Duotone/newsprint SVG filters in the kit are for drawn or graphic layers.

### 4. Animate with `VoxFX` (all seek-safe, fromTo only, seeded)
| Helper | Does | His source |
|---|---|---|
| `V.stepped(ease, dur, 12)` | posterize-time ease for any tween | 033, 016, 056 |
| `V.boil(tl, "#vox-pen-noise", t, dur, 4)` | steps the feTurbulence seed 4/s | 033, 044, 051 |
| `V.grain(tl, "#grain", 0, D)` | moves the grain tile every frame | 012, 063 |
| `V.flicker(tl, "#flick", 0, D, {hz:2, amp:.05})` | exposure flicker | 009, 019, 033 |
| `V.jitter(tl, el, t, dur, {hz:2, amp:6})` | stop-motion collage jitter (not a smooth wiggle) | 026 |
| `V.drawOn / V.drawOff` | Trim Paths write-on (about 1 s, slight ease) and erase from the tail | 014, 044 |
| `V.drawOn(..., "none")` | highlighter at reading pace | 044 |
| `V.cutOn / V.cutOff` | hard-cut visibility, safe in either seek direction | 044 |
| `V.pushAtPeak(tl, ctrl, tCut, {...})` | expo push whose peak velocity lands on `tCut` | 010, 044, 053 |
| `V.peakCut(tl, outEl, inEl, t)` | scene swap riding one zoom, cut at the peak | 010, 024, 053 |
| `V.contrastCallout(tl, body, ctrl, key, t)` | dim body to 20%, punch to 110%, wipe in the key words | 044 |
| `V.popIn(tl, els, t, .12)` | collage pieces hard-pop every 0.1–0.2 s | 063 |
| `V.drift(tl, el, t, dur)` | slow move on a still or screen | 033, 050 |
| `V.rings(tl, circles, t, dur)` | doppler / radio-wave rings | 044, 054 |
Recipes for each technique (paper, ink text, screens, maps, collage, focal blur, film titles, risograph, CRT, ink-bleed reveal, transitions) are in `references/recipes.md`.

### 5. Sound pass
Follow `references/sound.md`: the event → sound table, its layers and the mix targets. Get files through `/media-use`. Every `<audio>` needs an `id`.
- **Pick the music bed by the story's arc, not by its tags.** Choose the bed whose energy follows the script: curious and light for the mystery, a darker or minor stretch under conflict (raids, loss), a lift for the resolution. A bed that stays bright the whole way puts cheerful music under the dark scene. A two-piece edit on the same tonic works. Cut its crossfades to the real voiceover's line times (dark in on the first conflict line, out on the first resolution line), not to 150-wpm estimates, and snap each crossfade to a bar of the incoming piece.
- **Beds an agent picked from meters alone haven't been heard.** Say so to Sai, and have him play the audition file before the edit locks the music.
- **Swapping the bed on a finished film:** shortlist by catalogue tags and send 45 s audition clips over the film's cold open before rebuilding (`references/sound.md`, "Changing the music bed").
- Video edits run on Opus 5.5 (`claude-opus-5-5`) by default (Sai's rule since late Nov 2026, replacing Fable 5.2; a model he names for a task overrides it), including delegated builds.

### 6. Check, render, look
```bash
npx hyperframes check --json > check.json      # fix errors; weigh warnings
npx hyperframes render --fps 24 -o out.mp4
ffmpeg -v error -i out.mp4 -vf "fps=1,scale=270:-2,tile=8x2" -frames:v 1 sheet.jpg   # then look at it
```
Pull full-res frames at each markup or callout and confirm the markups sit on their text (`ffmpeg -ss T -i out.mp4 -frames:v 1 f.jpg`). For a pure motion-graphics piece (no talking head), a global "on twos" pass is `ffmpeg -i out.mp4 -vf "fps=12,fps=24" out-twos.mp4`.

## Quality checklist
- [ ] No `#FFFFFF` or `#000000` grounds; paper has texture and a tint.
- [ ] Each texture's blend mode matches its background (overlay, multiply or screen); none stacked in the same frequency band.
- [ ] Main motion is stepped (12/8/4); vector edges boil at 4/s.
- [ ] Every still or screen moves; grain moves every frame; flicker is subtle.
- [ ] Cuts land on peak velocity; callouts hard-cut on.
- [ ] Pen strokes ≈ 5–7 px, multiply; the highlighter stroke is the body line height and is used only on body text, never on headlines.
- [ ] CA ≤ ~1 px on graphics.
- [ ] Captions: 1–3 words, ALL CAPS condensed, hard swaps, in the safe band (box bottom above ~1150 px on 1080×1920).
- [ ] Sound: a whoosh on each move, a tactile layer, only the hero sounded, VO −6 / music −20 / SFX −10…−20.

## Pitfalls (found while building the kit)
- **Bundled fonts named only in a linked stylesheet don't load** and the render falls back to Arial. Put `font-family` declarations in an inline `<style>`.
- **SVG filters on thin horizontal strokes get clipped:** an objectBoundingBox filter region around a near-zero-height path cuts the stroke down to a hairline. Markup filters in the kit use `filterUnits="userSpaceOnUse" x=0 y=0 width=100% height=100%`.
- **Full-frame texture overlays trip `text_occluded` errors.** Mark the finishing layers `data-layout-ignore`, and give intentional collage overlap `data-layout-allow-overlap data-layout-allow-occlusion`.
- **Caption position:** he puts captions at about 66% of the height, which `check` flags as under the Shorts/Reels/TikTok UI. The kit default is `top:1040px`; `.vox-caps.orig` restores his placement if Sai accepts the warning.
- **Text reflows when the font changes.** Markup paths are absolute coordinates, so re-measure them from a rendered frame after any font or size change.
- **Any `strokeDashoffset` tween needs `autoRound: false`.** GSAP rounds px values to whole pixels, and with `pathLength="1"` the offset runs 1 → 0, so a rounded tween sits at 1 and jumps to 0 at the halfway point: the stroke pops on instead of writing on. `V.drawOn`/`V.drawOff` set it; add it to your own draw-on tweens. Check a draw-on with three stills across its span, never just the end frame.
- **A `pathLength="1"` path with no `stroke-dasharray` ignores `V.drawOn`.** The kit only gives `.vox-markup path` a dasharray, so a stroke inlined from an asset pack shows in full at once. Add `#root path[pathLength]:not([stroke-dasharray]){stroke-dasharray:1}` to the root CSS. Mask twins and dashed routes carry their own dasharray and are skipped by the selector.
- A round-capped stroke at dash offset 1 still shows a dot at its start. Hard-cut the path on (`autoAlpha`) at the moment the pen starts.
- **The kit's `.vox-markup .pen` is blue ink (`--vox-pen`).** Beside red stamps or pills it reads as a second accent. For a neutral divider or rule, override the stroke to charcoal `#1E1E1E` in the scene CSS.
- **Anything that must touch another element (a bird perched on a pill, an arrow landing on a ring) goes in the same parallax plane as its target.** Two planes pushed at different scales drift apart over a slow push and the contact breaks.
- **A dashed pen trail can't use the `pathLength="1"` dash trick** (the dash pattern is already in use). Draw the dashed path, and reveal it with an SVG `<mask>` holding the same path as a solid white stroke whose `strokeDashoffset` runs 1 → 0.
- **A full-frame wrapper with `overflow:hidden` clips before its parent scales.** An overscanned plate inside it does not cover the edges when the parent camera starts below scale 1 on a peak cut: put a ground of the opening material outside the clipped wrapper.
- **One element, one visibility tween.** Several `V.cutOn`/`V.cutOff` pairs on a layer that is visible at time 0 and comes back later can leave it black for its first span, and a still can look right while the render is wrong. Give a reused layer a single `fromTo` opacity tween whose ease returns 0 or 1 per time window, then check it on a short render, not a still.
- **A map or diagram SVG used as `<img>` loses the page fonts.** Rasterise the base (headless Chromium, 1.5x, with overscan) and draw labels, dots and routes in the page in the plate's own coordinates. Match the ground colour under the plate to the plate's ground, or the seam shows as a band when a zoom exposes the edge.
- **Labels near the frame edge get pushed off frame by camera moves.** A label set beside a map dot fits at scale 1 and runs past the edge once the `.cam` scales or pans toward it. Check the label's box at the move's largest scale and offset, keep it inside the 64 px margin, and put the label on the side of the dot that faces the frame centre (`text-anchor="end"` for dots in the right third).
- **A panel, card or split half enters with its content already on it.** A paper panel that hard-cuts on before its drawing starts shows as an empty block for the gap. Cut the first element on the panel's first frame, or hold the panel until the content arrives.
- **A label on a pushed map leaves the frame at the close views.** For a camera that puts map point cx on screen centre at scale s, keep `cx >= labelRightEdge - (halfFrameWidth - margin) / s` in every view, and count label-coloured pixels in the margin strip on every rendered frame instead of trusting stills.
- **Bar 1 of a music stem is where the bass lands, not the loudest hit.** Picking the strongest full-band onset as the downbeat put a bed one beat late. Fold low-band onsets over the measured beat grid (librosa), and say which evidence disagreed.
- **Per-frame grain defeats CRF size targets** (CRF 20 gave 442 MB for 2 minutes at 1080x1920). For an upload cap, use 2-pass at a bitrate worked out from the cap.
- **Light credit type straight on a photo does not read.** Give it a charcoal backing and check it in a full-size crop, not a contact sheet.
- **A readable piece cannot ride a parallax plane.** A subject plane at 1.08x a 6% push scales about 14% over the shot, which breaks any "hold text within 3%" rule. Put every text-carrying piece (document, chip, stamp, labelled map) on a plane capped under 3%, and let the back plane, the fore plane, shadows and a 2 degree 3D tilt carry the depth round it.
- **Minimum-hold rules cap the shot count.** With 1.5 to 2.5 s voice phrases, a 3 s minimum and 4.5 s for documents, a cut fits only every second or third phrase (about 5 s a shot). Work the count out from the word times before promising one, and move a cut into the pause before a line when an element needs 1.2 s of clearance after it.
- **Pick an out-of-focus foreground piece by contrast with its ground.** A dark silhouette vanishes on dark water and a cream sheet on a bright sky. Check it on a still: a fore piece that cannot be seen adds no depth.
- **Two crossed poles or beams in a foreground read as a cross.** Keep the crossing off frame.
- **A fore piece near a frame edge leaves the frame early in a push.** A fore plane at 1.17x a 5% push grows 23% about the frame centre, so a piece at y 1760 travels about 215 px and is gone a third of the way in. Place it by its centre (bottom pieces about y 1680-1700, top pieces y 100-200 on 1080x1920) and check the LAST frame of the shot, not the first.
- **A hold rule forces documents to be on screen from the cut.** A card that needs 4.5 s cannot arrive mid-shot in a 5 s shot: put it in the cut's first frame and let the element that arrives be the highlighter, the callout or a pen mark.
- **A label spoken late in a shot cannot reach its reading hold there.** Put it on a strip (timeline, source tag) that sits above several shots and does not move at their cuts, so its hold runs across them.
- **Re-run the UI-zone crops whenever a card moves.** Moving a card to another third of the frame, or flipping a shot's drift, puts a highlight back under the action buttons even when an earlier pass had cleared it.
- **Leave clear canvas round a baked-blur PNG.** A shape that runs past the canvas is cut to a straight edge, and the edge shows when the piece sits inside the frame. Only the side that crosses the frame edge may be clipped.
- **Pillow: blur colour and alpha apart.** `GaussianBlur` on an RGBA layer with transparent black gives dark rims; fill the RGB with the piece's colour first. `ImageChops.offset` wraps round, so paste onto a blank image to shift a shadow.
- **A plane that scales about the frame centre pushes edge pieces into the margin.** A chip at x 64 on a plane that grows 2% and drifts 16 px ends near x 40, and a print on a 1.08x plane ends near x 16. Set labels 30 px or more inside the margin, give a small piece's plane a transform-origin at the piece, and count label-coloured pixels in the margin strips on every rendered frame.
- **A label that needs longer than its shot lasts goes in a layer above both shots.** It stays in the same place across the hard cut, so its reading time runs through the cut (date tag over two maps, a name card from a photo into the quote card).
- **...but only when the next picture is about the same thing.** A chip naming the subject of one shot (the donor of a hall) carried over an unrelated picture (a chalk tally) reads as a leftover; Sai flagged it. End it on its own shot's cut and write its text short enough for that shot's hold (1.5 s + 0.3 s a word), or carry it only where the next shot continues the subject.
- **Pack label text that looks big in the SVG reads small in the film.** A 52 px outlined League Gothic map label gave about 20 px lowercase on a 1080 frame; Sai wants 28 px or more (chips 30+). Make pin labels live-text chips (ink box, paper text) with a cap height of 34 px or more, and measure the cap height on a full-size still.
- **A map label just above the caption band still reads as "under the caption".** A label ending 15 px above the band looked covered. Keep 60 px or more between any map label and the band (1040–1204), and work the label boxes out from the plate's own coordinates through the view (screen = q + s·(p_world − p)).
- **Two pieces on one card: give each 300 px or more and its own chip.** A portrait crop of a stamp (150 px) set on a 420 px drawing read as clutter. Use the piece's full shape (the landscape stamp), set the pieces side by side on one paper card on the read plane, and put each chip on its own piece, clear of the piece's printed text.
- **Work out the end card's reading time before the voice is locked.** Text that lands on the last spoken line gets only the tail hold: a 5-word ask needs 3.0 s. Either leave that much after the last word or bring the text on a line earlier.
- **Depth on a map: make it a cut-paper relief.** A blurred map plate loses its coastline, and a flat plate has no back plane. Render the land with the sea left transparent (headless Chromium, `--default-background-color=00000000`; `!important` on the ground fill if the SVG styles it), and put a drawn sea plane under it with a faint grid so the land is seen to move. The standard 26% charcoal shadow cannot be seen on charcoal water: use a deeper one there.
- **A detail plate set inside a wider map plane shows its rectangle during a zoom.** A close-up plate (a strait at 4.2x) covers the frame only near its own view: put it on only while its box covers the frame, solved from the camera path at both the push in and the whip out, and leave the wide plate under it.
- **Names baked into a map plate get cut by the frame edge in close views.** Leave sea and place names out of the plate and draw them in the page, only in the views where they fit whole.
- **A drop shadow on a plate also falls on a piece that extends it.** Put the extension above the plate in the DOM, or the joint shows as a dark line.
- **A 20% overscan plate crops the top of a tall subject** (a tower lost its dome). Fit the plate to the frame and scale the planes about the subject's top (`transform-origin`), never below scale 1.
- **A shot that runs across a composition edge needs a camera that is a function of film time.** Two tweens stepped from different starts hitch at the seam. Sample one stepped curve from both sides, then compare the same film frame drawn by each composition.
- **A card that cannot get its reading hold inside one shot can live above two.** Put it in a layer over both shots and keep it still across the cut; swap it out on the same frame the next element arrives, so the viewer sees one change.
- **Stills taken at a peak cut's first frame show what a zoom-in exposes.** An incoming shot starts at about 0.83 scale: plate ends and windows (clip-paths) shrink with it for two frames.
- **Scan both side margins on every frame, not only the side a label once left by.** A 3D tilt pulls a tag 20-40 px sideways from its CSS position, so a tag set at x 52-60 rests at x 30 and can touch the frame edge by the end of a drift. Place tags on tilted cards about 36 px further in.
- **A caption beat that runs to the next beat hangs over the next picture when the cut sits in a pause.** Let a beat end on the cut (a shot start from the shot list), then re-check its reading time: ending it early can drop it under 1.5 s + 0.3 s a word, and starting it a word earlier fixes that.
- **One whoosh per move means one per cut.** Scene builders list an outgoing and an incoming whoosh for the same scene change. Keep one and put its envelope peak on the cut (start = cut minus the file's peak time).
- **A cue pinned to the keyword `in` (shot start) is read as the spoken word "In" when the line has one.** Give shot-start cues their own token (`@in`) or resolve them from the shot table.
- **A re-timed voice with a dark middle section may need no bed extension.** Work out how much of each stem the edit uses before repeating bars: two light sections that do not overlap in the source need none.
- **Start the upload encode only after the master's mux has exited.** A `+faststart` pass rewrites the file at the end; an encode or loudness check that opens it earlier reads a file with no moov atom and fails or writes a corrupt copy. Chain them with `&&`, and never reuse a killed encode's output name.
- **AAC encoding lifts true peak over the limited master**: usually 0.1-0.2 dB, but a fresh 192k encode of one master overshot 0.95 dB at a single transient (−0.86 dBTP) while the master's own 256k encode stayed at −1.78. Limit the master 0.3 dB under the target, and give upload copies the master's AAC stream (`-c:a copy`) instead of a second encode.
- **`ffmpeg -ss T` returns the first frame at or after T.** A caption crop sampled near the end of a word under 0.13 s shows the next word's highlight and reads as a sync fault. Sample at word start plus half a frame, or read the frame number from the caption data.
- **A label that lands on a late word cannot reach its reading hold before the next cut.** Put both labels of a split frame on from the cut, and let the spoken word trigger a move with no text (a dive, a pen ring).
- **A flare or film burn trips a highlighter-yellow zone test at its peak.** Expect those frames and mask them, or the test reports captions in the UI zones.
- **A recut in another language turns cue order round.** The word a cut sat on may now come first or last in its line, leaving a shot under the minimum hold. Re-plan the cuts from the new word times, put what is spoken within 0.5 s of a cut in the cut's first frame, and move a cut into the pause before a line when a document needs its 4.5 s.
- **A reveal at a scene change reads best when one piece stays put through it** (a name card on both sides of an ink bleed). Give it the same CSS as the outgoing scene, then render both sides and correct by the measured offset: the outgoing plane has drifted, the incoming one is at rest.
- **A match cut that starts the incoming photo under scale 1 needs the plate carried past its edges.** Mirror-pad the soft plate (Pillow, 25% each side) and put it under the plate in the same plane, so it scales with it and no seam shows.
- **A kit label's dark source line cannot be read on a photo.** Hide it and set the source as a tag with its own backing.
- **A silhouette wipe bigger than the frame reads as a black mass.** Size the shape so the whole of it shows (about 1.1x the frame height), put the clip line under its body, and read the wipe frame by frame, not at 10 fps.
- **A reveal with a strong ease-out spends its frames nearly finished.** A page turn on `power2.out` showed for 5 frames; `sine.out` gave 8-9. Count the frames where the old picture is still visible.
- **A cut pinned at time t shows on the first frame at or after t.** Captions snapped to the nearest frame came on one frame ahead of a word-pinned cut: snap a caption that starts or ends on a cut to that same frame.
- **A hard-on tween placed at time 0 is still at its "from" on frame 0.** Set the state directly for anything that must be on in the film's first frame.
- **A frame-difference scan for dead stretches reads low on dark grounds.** Look at the frames before calling a dark shot static.
- **An edge scan for exposed plates flags picture as well as faults.** The vignette on bright paper, soft fore pieces and blurred text at the frame edge all read as flat bands. Group the flags by edge and time, then look at full-size crops before calling one a fault.
- **A push over an empty ground is a dead stretch even while the voice runs.** Give the push a subject that arrives on a word (a blank card sliding onto the desk) and peak-cut into it, so the next shot's content lands on something the viewer saw arrive.
- **Designed transition sounds: store each file's envelope peak** and place by it (peak on the cut, or on the middle of a wipe); a page-turn recording peaks when the page lands, so start it before the cut.
- Table eases must return 0 at progress 0 (seek-safety). The kit's tables start at 0; keep that if you add helpers.
- `peakCut` starts the incoming shot below scale 1, so it needs a ground behind it (paper) or must be oversized.
- **Measure safe margins in the page, not on stills.** Inject an audit into the preview page that boxes every text piece after each seek and paints a verdict pixel the tool reads back from the PNG. A label on a pushed plane ends 15-25 px outside the margin and a 440 px still does not show it. Hang the audit on a tween's ease (an ease runs on every seek, callbacks are suppressed) and measure in a microtask, after the other tweens have drawn.
- **A tag that stays up across several shots sits in a wrapper with no tween.** On a read plane that pushes 1-3% it has left the margin by the end of the shot.
- **A print that carries a chip is whole in frame or out of it.** A camera move that leaves it half in frame cuts the chip or drops it: move the print out for that framing.
- **Scenes built in parallel need their boundary frames fixed in the shot plan.** Name the pose of every piece that crosses the cut, end and open at rest, and leave a cross-scene transition to one builder in a layer above both scenes: two halves built apart do not match.
- **Make the scene table from the voice's line-times file at build time.** A table typed into a brief goes stale when the voice is re-cut, and every cue after it lands seconds late.
- **`hyperframes snapshot` numbers its files with two digits.** Past 99 stills a name sort breaks the order: ask for 60 at a time.
- **After merging scenes built in parallel, match the full render against each scene's reviewed preview** at 1 fps, as the mean difference over 80x45 blocks so the grain cancels. Within about 0.007 the builders' per-scene checks (margins, markups, draw-ons) hold for the film; any higher frame is a change to look at.
- **Place sound from the animation's own times.** Wrap the scene helpers so each call logs its film time, read the log from the assembled page in a headless browser (`--dump-dom`), and build the cue list from it: re-deriving times from the plan drifts wherever a builder moved a cue.
- **Measure stem peaks per channel.** ffmpeg's `-ac 1` downmix to float is 0.707 L + 0.707 R with no normalising, so a centred sound reads 3 dB hot and a mix judged on it looks louder than it is.
- **Hold effects under the voice by measuring in the speech band, against the voice around them.** Use 120 Hz to 7 kHz, and take the voice's 200 ms level as its max over ±250 ms. Measured at the moment, the reference dips between syllables and cut stamps 14 dB. Measured full band, a bass landing was cut 13 dB for sub energy that hides no word. Then apply the same limit to the bus sum (a voice-keyed duck), because cues that each pass can still add up over a word.
- **Two pieces that land on the same frame each fire the same sound.** The same file twice is +6 dB (a hand's front and back, two arrowheads). Keep one sound per family per frame.
- **Measure a 400 ms effects-vs-voice gap only where the voice is active.** On a word onset that window still holds the pause before the word, so a stamp timed to the onset reads about 1 dB under the voice even when it sits 6 dB under the word.
- **Caption breaks: one cost shared by line breaks and cue breaks.** A punctuated function word closes its clause ("two years in,") and is not weak. A number keeps its unit, and an article counts as part of it ("390 / a year" is a split). A per-film `NOBREAK` phrase list ("war on drugs", "crimes against humanity") catches what word classes miss.
- **HyperFrames renders queue on a per-user lock.** Another project's render makes yours wait ("Waiting for another render"). Budget for it, and never kill the other render.
- **A render that dies with EIO is the disk, not the render.** Read `journalctl -k` (ATA bus errors, `EXT4-fs ... Remounting filesystem read-only`) before any retry: a retry hammers a disk that is dropping off its bus. Stop, leave a note outside the dead mount (the project files are unreachable), and say what needs root (remount, fsck, the cable). If the project moves to another disk, resume the build only after the copy is verified by content (`linux-system-changes`, `references/disk-io-freezes.md` §4): a clean rsync exit has hidden thousands of 0-byte files, and a builder resumed on them renders from empty assets. The first HyperFrames render after a move also re-hashes every file under the project for its history store before capture (8.6 GB of qa stills, 4.5 min, deaf to SIGTERM), which set off link resets on a weak disk: check `journalctl -k` on the new disk first, and render from a verified mirror on a healthy disk that holds only the render inputs.
- Grades and grain on real footage go through `media-treatment`, never CSS filters (HyperFrames contract rule 11).
- **A word-highlight swipe that draws in steps must clip the ink word with it.** Clipping only the yellow swipe leaves the charcoal word past the swipe's edge with nothing behind it, and on a dark plate the end of the word vanishes for the draw's first frames. Clip the whole hot layer and keep the paper base word under it until the swipe is whole.
- **Hand-lettered numerals with a flagged «1» read as «7»** once they are rotated along an arrow («1901» read «1907»). Read every year on a phone-size still; swap the 1s for plain stems if needed.
- **A scene that snapshots as an empty ground has a script error,** most often a `const` declared twice in the scene's one IIFE. Check the console before you debug the picture.
- **An end card that prints the spoken line needs no caption repeating it.** Leave that line out of the burnt-in captions and keep it in the .srt.
- **A piece that leaves the frame through the bottom crosses the caption band.** Eight samples per line missed a struck figure pulled out under a strip for 4 frames. Check every frame of the exit against the strip box, and slide the strip clear of the path.
- **A shot table's start is not always the picture's cut.** An end card began moving 2 frames after its shot's start, so a caption ended on the table time left early. Find the cut by frame difference on the master before pinning a caption end to it.
- **Compare a re-timed film with the last version with the exposure flicker fitted out.** The flicker runs on film time, so shifted scenes meet it at another phase and read 3 to 5 times higher in an 80x45 block difference. Fit each old frame's gain and offset to the new one first.
- **A table-ease opacity helper must map the ease straight to opacity.** `fromTo({opacity: s0}, {opacity: 1})` with an ease that returns the wanted value is only right when s0 = 0: an element starting at 1 stayed at 1 whatever the ease said (a page shadow never faded and greyed the card under it). Tween 0 -> 1 and set the start state with `gsap.set`.
- **A transparent overlay (outro, sticker) renders as `--format png-sequence` and is encoded by you** (ProRes 4444 `prores_ks -alpha_bits 16`, VP9 `yuva420p`, both with `scale=out_color_matrix=bt709` and bt709 tags). The sequence switches from RGBA to RGB PNGs once a frame is fully opaque, and an ffmpeg graph that reads it beside another input re-initialises and drops frames. Composite and QA from the encoded MOV, never from the PNGs.
- **Blend modes inside a masked box only see the box's own transparent backdrop** (the mask isolates it): grain/halftone in one sheet-masked box painted the paper grey. On a transparent page, give each blending layer its own mask and its own `mix-blend-mode`.
- **A render script must rebuild the sound from the current timeline.** Re-timing beats and re-rendering the picture left the old WAV in the masters (stamp sound 0.33 s late), which was caught only by a peak-vs-frame check. Run the audio build inside the render step and check every impact peak against its frame.
- **Copying a mirror back over the project folder: keep the folder's own copy first.** The mirror's `.pre-vN` files can predate the copy window and stay behind, so save the folder's version as `.pre-vN` (no-clobber) before overwriting, then check what each backup holds.

## Files
- `references/recipes.md`: technique cookbook (AE recipe → HyperFrames/CSS/ffmpeg), with source video numbers.
- `references/shorts-format.md`: his Short format (hooks, beats, captions, type, colours, pacing stats).
- `references/sound.md`: sound system and mix; splicing a new ending onto a finished film's AAC track.
- `references/end-sequence.md`: adding or replacing a crafted end sequence on a finished film (plate, props, transition, sound, join proof).
- `references/corpus-index.md`: all 69 videos with views, cut rate, technique, and where the notes, transcripts and media live.
- `assets/vox-kit/`: `vox-fx.js`, `vox.css`, `vox-defs.html`, textures, and `make_textures.py` (regenerates them; real texturelabs.org scans look better).
- `scripts/vox_captions.py`: Whisper word JSON → caption clip HTML.
- `templates/demo-short/index.html`: a working 10 s vertical example (copy `assets/vox-kit/` next to it as `assets/vox-kit/`); `demo-render.mp4` is its render.
