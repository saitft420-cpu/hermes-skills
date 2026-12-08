---
name: printable-award-cards
description: Use when designing gift, award or prize cards for an event.
---

# Printable award / gift cards (event prizes)

For cards handed out at an event (e.g. Sai's club pickleball tournament prizes: "first to hit a Pickle / Erne / ATP / Bodybag"). Output: one self-contained HTML with several design sets, plus one high-res PNG per card for printing.

## Sai's preferences (always apply)
- **Photos = real action shots** (athlete mid-shot, during play). Never headshots or portraits. If Sai names pro players, ask for action photos (or use the ones he supplies), because official portrait photos read wrong.
- **No "featuring" block, names, rankings or stats** unless asked. The pros are imagery only. The card is a surprise prize for whoever does the feat first, so the copy is: a "Congratulations" line (Sai asked for one; keep it in a `CONGRATS` const), award title, a one-line rule, a short claim addressed to the winner ("You pulled it off first. This card is yours."), the event line, and handwritten blanks `Awarded to ___` / `Worth ₱ ___`. Give wrapped claim lines a fixed width plus `text-wrap: balance` so a lone word doesn't end up on the last line.
- Make at least 4 genuinely different directions (layout/concept, not just a recolour). Recommend one.
- The direction he picked after iterating: **intense and serious, athletes in black and white, one red accent**. Start there for sports prizes unless he asks for something festive. Keep any holiday cue small (a star mark, the event line).
- No event name/date on the cards: Sai had the "OPC Christmas Party Tournament 2026" line removed. Leave it off unless he asks for it.

## Procedure
1. **Photos → cutouts.** Copy the supplied images into `players/action/`. Remove the background (runs on CPU and takes a few minutes, so start it in the background first):
   `uv run --python 3.12 --with "rembg[cpu]" --with pillow python -c "...new_session('birefnet-general')..."`. Downscale inputs to ≤2400px tall first. Use `birefnet-portrait` only for head-and-shoulders shots.
   Then trim to the alpha bbox, and crop off limbs that the photo frame cuts mid-air (keep a fraction of the height). Place the cut edge on a card edge.
2. **Who's who.** If the player identities aren't labelled, compare faces with reference photos (a contact sheet) and state the mapping to the user as an assumption to confirm.
3. **Build** a single HTML: one `T[setId](award)` template per design, a data array of awards (`id, no, title, sub, desc, img, pos:[height,right,bottom]`), and an `EVENT` const. `?set=x` shows one set and `?set=x&card=x-award` shows one bare card (no border radius) for export. Black and white is done with CSS `filter: grayscale(1) contrast(1.4)`. On dark backgrounds add a rim light (`drop-shadow(0 0 1px rgba(255,255,255,.75)) drop-shadow(0 0 22px rgba(255,255,255,.16))`) so dark kit doesn't merge into black.
4. **Render:** `chromium --headless=new --hide-scrollbars --virtual-time-budget=8000 --window-size=1852,1340 --screenshot=preview/x.png "file://$PWD/cards.html?set=x"`. For print PNGs use the 856×540 window with `--force-device-scale-factor=3`.
5. **QA loop.** (a) Run a DOM measurement script in the browser: get the bounding rects of the text elements and the `.pl` image per card, and flag overlaps or off-card text. This works even when screenshots get dropped from context. (b) Send a subagent the preview PNGs with a strict "design-competition judge, list defects per card, score per set" brief. Fix, re-render, repeat until there are no compositional defects.

## Pitfalls
- Fit big display words with JS after `document.fonts.ready` (shrink until width ≤ column, `white-space: nowrap`). Fixed font sizes overflow on long words like BODYBAG.
- For a "word behind the player" effect, size the word to the player's measured left edge (+~10px). A fixed overlap hides letters (BODYBAG reads BODYBAC).
- Fraunces italic at heavy weight renders swash h/b/k/l that look like "fi" (Pickfe, Jofins). Use upright Fraunces or another face.
- A skewed bottom plate (`skewY` with origin left bottom) lifts on the far side and exposes the player's legs under it. Make it tall and push it well below the card.
- For a photo-in-frame breakout (stamp style), clip the cutout with `clip-path: inset(-400px 0 0 0)` so only the head and paddle rise above the frame. Unclipped sides leak feet and stray matte fragments onto the card.
- Halos and spotlights centred on a head or athlete must be positioned from the rendered image rect in JS, per card. Fixed positions land on paddles or empty space.
- A full-width solid footer bar amputates the athletes. Use a transparent-to-dark gradient instead.
- Keep to one accent colour. Two red elements (seam plus subhead, period plus footer) break the "one accent" look reviewers flag.
- Photos Sai supplies may have the paddle cut by the photo frame on the side facing the text (e.g. paddle tip off the left edge). Check the trimmed cutout's edge columns for alpha (`a[:,0].any()`), and tell him: the fix is a wider photo or a horizontal flip.
- Sai reshuffles photos between awards. Keep the `img`/`pos` pair together per photo and move the pair, so each photo keeps its tuned placement.
- Mesh-gradient/riso/sweater filters on the photos lost face detail and read as wrong. Keep the athlete photographic and put the style in the card around it.
