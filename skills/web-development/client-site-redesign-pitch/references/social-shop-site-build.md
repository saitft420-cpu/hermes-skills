# Building a first site for a social-only shop

For a shop that sells by DM and has no website. The brand research is in
`website-brand-research/references/social-only-business.md`; this file is the build.

## Decide these from the feed, not from taste

- **The one action is the one they already use.** A DM shop gets "DM to order" on every
  button. Messenger pre-fills (`https://m.me/<page id>?text=<encoded>`); Instagram cannot
  (`https://ig.me/m/<handle>` only opens the chat), so that button copies the message first
  and says so.
- **State only what their posts state, unless Sai calls it a presentation.** For the live build:
  no prices, waits, stock, sizes, payment methods or ratings unless published; where two posts
  disagree, the page asks the customer to ask. List allowed and banned facts in BRIEF.md.
- **Presentation mode (to win the owner): fill the gaps with labelled samples.** Sai wants a
  finished-looking shop, not empty DM-only sections. Recipe:
  - Prices: web_search each model's Philippine retail (brand PH store first, then PH
    retailers); set a sample price as a fixed fraction of retail anchored to any price the
    shop ever posted, rounded to end in 90. Show it with the retail struck through and
    "Sample price" under it. Keep all of it in one data file (`models.js`: price, retail,
    source, sport/style tags, one-line pitch) so the owner's real figures are one edit.
  - Write the method and table to `research/pricing.md`, and say plainly the fraction is a guess.
  - Invented policies (payment, delivery, returns) go in an FAQ tagged "Sample"; facts from
    their posts stay untagged.
  - Mark every sample element `data-preview`, add a visible "Preview, prices are samples"
    note, and support `?clean` to hide them for screenshots.
  - Features that impress in a pitch and need no data: price on every tile plus sort, a
    3-question finder (sport, movement, budget) that can wear its pick, a size chart, a share
    link (`#pair-<id>`) that opens the page wearing that product.
- **A reseller's disclaimer is copy the page must carry**, on the range count and in the footer.
- **Check every scene claim at full size before it reaches copy.** A contact-sheet thumbnail
  read as "a pickleball court at night" was a table tennis table in sunlight.

## Product cut-outs from their own graphics

- `rembg` with `isnet-general-use` isolates a shoe from a flat promo graphic, text and logo
  removed. Run it with `uv run --with "rembg[cpu]" --with pillow`; about 4 s per image on CPU.
- Keep the largest connected component of the alpha mask, then dilate 3 px to keep the soft
  edge. A floor reflection that touches the sole survives that: erode the solid mask 4 to 7 px,
  keep the largest component, dilate back.
- Sources are 1080 px, so a cut-out is about 660 px wide. Upscaling 1.6x with Lanczos and a
  light unsharp holds for a half-screen product shot; do it for the featured few only.
- Dedupe on maker + model + colourway before counting; the same pair is often posted twice.

## Colours read from a product (page-wide recolour)

- Median-cut picks the dominant grey of the upper and calls a mostly white shoe "slate". Take
  the hue histogram of pixels with saturation > 0.30 and value > 0.28, weighted by s*v, and
  the median of the cleaner half of the winning hue.
- A neutral pair (under about 1.2% coloured pixels) has no accent. Give light ones bone and
  dark ones slate, deliberately.
- Derive every pairing by walking lightness until the ratio holds: accent as ground with its
  ink (4.7), accent as text on the dark ground (5.4), accent as text on the light ground (4.7),
  a deep ground in the hue for cream text (11.5). Store all five per product.
- A product whose upper is the accent vanishes on an accent ground. Detect it (RGB distance
  between accent and base under about 95) and stand it on the deep ground instead.
- Register the colours with `@property`, set them on `:root` instantly, and transition them
  only on the small fixed surfaces in view (bar, dock). Never transition inherited custom
  properties on `:root`: every frame of the fade restyles the whole document, and a throttled
  phone dropped about a quarter of its scroll frames.

## Cutlist grammar on the engine

- All acts are `data-sc-act="flow"`; `--sc-p` on a flow act runs from the section's top
  entering the bottom of the viewport to its bottom leaving the top. Drive transforms from it
  in CSS.
- The harness skips dead-scroll checks on flow acts. Put `data-sc-verify-state` on the fixed
  element that carries the page's state and update it with what paints. The first run then
  reported dead scroll honestly: a typing effect with a 34-character floor did nothing for two
  screens. Type from a short floor across the whole remaining scroll instead.
- `data-sc-count` on a flow act starts counting while the section is still below the fold.
  Use `data-sc-count-at="0.02 0.2"` and start from 1, or the sheet shows "0 models in 0
  colourways". Remove the attribute under reduced motion so the figures stand.
- The peak lives in fixed chrome (bar, docked panel, a full-screen flood), so nothing pins.
- A peak that needs a tap is missed by most visitors. Fire it once by itself when its section
  takes the screen (IntersectionObserver plus a 480 ms timer), without locking the choice.
- The engine stylesheet sets `scroll-behavior: smooth`. A test that calls `scrollTo` passes
  through every section on the way and trips their observers; use `behavior: "instant"`.

## Checks the harness does not do

- **Text contrast outside cues.** Walk every text node, hide the text, screenshot, sample the
  pixels behind each line, and grade the 10th percentile. Three traps: clip each rect to the
  area below the fixed bar, or lines passing under it are graded against the bar; resolve the
  computed colour by painting it to a canvas, because `color-mix` returns `oklab(...)` and a
  regex reads that as near-black; composite translucent ink over the sample. Plant one known
  failure to prove the audit sees it. Run it for the default state and several worn products.
  Skip text inside closed `<details>` (not summaries): it has no painted rect and grades as a
  false failure.
- **A headline beside a slanted photo edge.** Size it with
  `min(clamp(...), calc((100vw - left - photo * 0.97) / <line width in em>))`, measure the em
  ratio once with a Range, and assert the clearance at 9 viewport shapes.
- **Phone smoothness.** Playwright at 390x844, isMobile, CPU throttled 4x via
  `Emulation.setCPUThrottlingRate`, warm the page with one pass first, then scroll in rAF
  steps with `scrollTo({top, behavior: "instant"})` (plain `scrollTo` under smooth scrolling
  never moves and reports perfect frames) and bucket frame times per section. Run it 3 times;
  single runs swing 1% to 15%. Find the cause with a CDP trace (main-thread event totals);
  big `UpdateLayoutTree` means a property change restyling a large subtree. A/B suspects by
  injecting one CSS override per run.
- **A notice added above a mobile hero** pushes the headline onto the photo and can sit on
  the label. Make it a strip under the bar, out of flow, and recheck the hero at 360/390/412.
- **axe-core** (`npm i axe-core`, inject, `axe.run`): it found a horizontally scrolling strip
  with no keyboard access on phones and a fixed panel outside every landmark.
- A wide wall of products is a horizontal scroller inside a normal section, not a `pan` act.
  Give it arrows, drag with a 6 px threshold so a drag is not a tap, and a skip link.

## Detail pass (interface-details findings that recur on these builds)

Assert each in a small Playwright script and run it against the live link too.

- `og:image` and `og:url` must be absolute URLs (the published address); a relative image
  gives no preview card in Messenger, which is exactly where a DM shop's link is shared.
  Update them again when the site moves to a domain.
- `overscroll-behavior-x: none` on every horizontal scroller (wall, phone photo strip, size
  table): `contain` still lets a swipe past the end trigger browser back and lose page state.
- `theme-color` must equal the bar's colour at load, not just after the first recolour.
- Standalone links (footer nav) need 44 px tap height; links inside sentences are exempt.
- Every `target="_blank"` link carries visually hidden text naming where it goes
  ("opens Instagram").
- A filter row is on/off buttons with `aria-pressed` in a `role="group"`; `role="tab"` without
  a tabpanel and arrow keys promises a pattern it does not deliver.
- Guard Send/DM links against a double tap (ignore a second click within ~1.5 s in a capture
  listener) or a second chat opens.
- One noun per concept across headings, buttons, notes and aria-labels; use the shop's own
  word ("pair", "DM").
