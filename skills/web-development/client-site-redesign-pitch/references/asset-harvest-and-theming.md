# Asset harvest and brand-locked theming

## Harvest in one pass

```bash
grep -ohE '(src|href|data-src|poster)="/static/img/[^"]+\.(png|jpe?g|webp|svg|PNG)"' html/*.html \
  | sed -E 's/^[a-z-]+="//;s/"$//' | sort -u | while read p; do
    curl -sL -A "$UA" -o "$(echo $p | sed 's#/static/img/##; s#/#__#g')" "https://site$p"; done
magick montage -label '%f' -geometry 300x300+6+6 -tile 8x *.png *.PNG *.jpg sheet.png
ffmpeg -v error -i clip.mp4 -vf "fps=1/5,scale=480:-1,tile=4x3" -frames:v 1 tile.png
```

- Grep video URLs (CDN mp4s) separately; montage rejects mixed mp4 inputs.
- One vision pass over the contact sheet classifies everything: framed phone
  renders (use bare) vs raw screenshots (wrap in a CSS phone/browser frame),
  screenshots with grey modal overlays (avoid), headshots.
- Uppercase extensions (`.PNG`) are easy to miss in globs.

## Photography hiding in screenshots

Booking sites, galleries and listing screens contain the brand's real
photos. Locate the box on a 50% downscale with vision, double it, crop the
original: `magick in.png -crop 1136x840+120+182 +repage -quality 84 out.webp`.
These give a software page its warm, premium layer (hero backdrop, collage).

## Screens vs markup

- The memorable moment (chat translating, chaos collapsing) reads better as
  real markup using the brand's own demo text than as an annotated screenshot.
- Screen recordings with baked captions scrub badly; link them in a
  `<dialog>` video instead (point at the client's CDN URL, preload none).
- Encode stills to webp: phones ~640-700w, desktop shots 1500-2000w; crop
  dead UI off screenshot bottoms before use.

## Theming a light, brand-locked page

- Button accent = darkest logo hue (white text passes 4.5:1); the bright
  logo hue is decoration (underline, ticks, progress bar, slider fill).
- Per-product colours become pale drift grounds or a small eyebrow dot,
  never extra button colours.
- Tint shadows to the brand hue and soften elevations; default engine
  shadows are tuned for dark grounds and look dirty on light ones.
- Wordmark SVG: swap its `fill="white"` path to `currentColor` so it works on
  a light bar; inject via a tiny build step rather than pasting twice.
- Logos on white backgrounds: `magick logo.png -fuzz 10% -trim +repage`;
  plain `-trim` leaves near-white padding and the logo renders tiny.
- Display font: match the wordmark's character (e.g. a rounded geometric sans
  like Outfit) with a neutral text face; two families max.
