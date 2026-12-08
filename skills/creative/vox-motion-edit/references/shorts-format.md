# Chris Moran's Short format (for editing our own Shorts)

Data: 65 Shorts, 720×1280 at ~24 fps (23.976). Median length 38 s (15–81). Median shot 1.6 s, median 35 cuts/min; range 12 cuts/min (2021 split-screen) to 110 (045, 0.54 s shots). The top performers are punchy and texture-led: 006 (1.24 M views, 35 cuts/min), 062 (977 K), 010 (923 K, 20 s), 052 (560 K), 036 (383 K, 67 cuts/min).

## Hook (0–2 s): show the payoff, then take it away
- Open on the **finished effect**, with no face. A short spoken command or question:
  - "Look at this X. See it? Not [the obvious subject]. The [subtle detail]. Take it away and it feels sterile/lifeless." (the 2026 formula: 036, 041, 046, 051, 055, 059, 067)
  - "How does Vox make…?" / "Why do movie titles look better than yours?" (early)
  - "Don't make this … mistake" (036, 060: 383 K / 523 K)
- On screen: a small condensed-sans or handwritten "Look at this", a big accent word in italic serif or red, a hand-drawn arrow or circle writing on at the detail, then a fast (~0.3 s) push-in to a macro of it.
- Within 2–9 s, show the flat version labelled LIFELESS / LOOKS AWFUL / TOO WHITE / FLAT.

## Beat structure
1. Hook on the payoff.
2. The "without it" version.
3. A named-concept title card (heavy condensed caps + italic-serif aside, e.g. "it's called a *Halftone*").
4. A face-cam insert of 1–2 s every 4–8 s (5–15% of runtime; several Shorts have none).
5. 2–5 numbered steps. Each is a punched-in AE panel (big cursor, zoomed crop; early ones were phone-filmed off the monitor), then the result.
6. The payoff again, often as a before/after.
7. End: "free preset / project file in my bio", a loop back to the hook, an aphorism, or a "SCREENSHOT THIS" cheat-sheet card. Sponsored Shorts end on a face-cam CTA with the app icon.

Pacing: alternate face, macro of the result, and panel every 1–2 s. History or "why" beats run as rapid B&W archival montage (~0.4 s shots, 048).

Every technique is justified by a **real-world cause** ("real paper leaks light", "Risograph presses misalign", "1991 paper spreads ink"). Say the cause before the recipe; this is what makes his explanations land.

## Captions
- 1–3 words, ALL CAPS, heavy condensed sans (League Gothic / Oswald), white, **hard-swapped per word group with no pop animation**.
- **2025 → Jan 2026:** fully rounded pill, red `#C8161D` (also `#C40F1E`, `#D3141C`). Sometimes colour-matched to the video: blue `#180CA8` (021), pink `#E43C78` (025), teal (028), yellow-green `#E4EE3A` (006), black (020). Sits at ~65–75% of frame height.
- **2026 on (041+):** small dark chip `rgba(38,38,38,.86)`, same type, ~80% down (smaller, less dominant).
- Story/personal video (029): plain white sentence case with a drop shadow.
- Kit: `.vox-caps > .vox-cap.pill|.chip`; generate them with `scripts/vox_captions.py words.json --style pill`.

## Graphics language
- Titles: heavy condensed sans caps (League Gothic) mixed with an italic display serif (Playfair Display italic) for asides like "it's called a", "Smooth", "Look here first".
- A Vox-style yellow box `#F5F00A`/`#F1F01E`/`#FFE600` behind a word, or a blue circle wordmark.
- Hand-drawn markup: red or white arrows and circles, blue ballpoint ellipses, yellow/orange script labels, red numbered circles, emoji stickers.
- Effect labels: black "FX" tabs in a handwritten font; hex callouts on dotted leader lines; "*copy these*" code cards.
- Grounds: cream paper `#F6F4E8`–`#FAF7EE`, grid paper `#EDEDEA`/`#EFEDE6`, newsprint `#E8E3D6`, charcoal grid `#1E1E1E`/`#262626`, near-black `#0E0E0E`–`#141414`, crumpled grey paper, dark layered newspaper scans.
- Accents: one bold colour per video on top of paper or charcoal. Cyan `#2EC4E0`, crimson `#C2344E`, highlighter `#E6F21E`, ink blue `#3B2BE8`, petrol `#1F4F6A`.

## Sound in the Shorts
Tactile foley tied to visual hits: paper, marker, shutter, mechanical click, circuit breaker (013, 039). The music bed is marimba or pizzicato (007). See `sound.md`.

## Applying it to Sai's content
- Faceless explainers (money, history, body-extremes): replace the face-cam beat with a document, map or archival insert and keep everything else.
- Talking-head footage: leave the face un-posterized and un-grained (`media-treatment` grain only, light), put Vox graphics in cutaways or overlays, and use captions in the chip style so they don't fight the graphics.
