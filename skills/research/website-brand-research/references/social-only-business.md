# When the business has no website, only Instagram and Facebook

The brand lives in the feed: profile picture, post graphics, product photos, captions.
Scrape both pages, download at once, then read the brand from the images.

## Apify through Composio (managed "instant" account)

`composio execute <SLUG> -d '{...}'`. `composio tools info <SLUG>` prints the input schema.
No `composio link apify` is needed; Composio bills each run (`instantCharge` in the result).

Works on the managed account:

| Slug | Use | Notes |
|---|---|---|
| `APIFY_SCRAPE_INSTAGRAM_POSTS` | captions, likes, cover image, video URL | `{"username":["handle"],"resultsLimit":120,"maxTotalChargeUsd":0.4}`. Basic data only: a carousel returns its cover, not its slides. About $0.001 per post. |
| `APIFY_SCRAPE_FACEBOOK_PHOTOS` | every photo on the page at full size | `{"startUrls":[{"url":"<page url>"}],"resultsLimit":500,...}`. This is where carousel slides come from. About $0.0011 per photo. |
| `APIFY_SCRAPE_FACEBOOK_REVIEWS` | reviews | start URL `<page url>&sk=reviews` |

Refused with `not available on the instant account`: the profile and page scrapers, Instagram
reels, every run/dataset/log getter, and the generic `APIFY_RUN_ACTOR*` tools. A run that times
out cannot be recovered, because the dataset getters are refused too.

`APIFY_SCRAPE_FACEBOOK_POSTS` fails Composio's own schema check when a post has collaborators
(`collaborators.0.name Field required`). `--skip-checks` does not help; the check is server-side.
Instagram captions usually carry the same text.

Pitfalls:
- Run each tool on its own first with a small limit. Two tools in one `-p` call with a
  limit of 60 both timed out; the same tools alone with 120 and 500 finished in under a minute.
- A large result is written to a file under the scratch dir (`outputFilePath`). Copy it into the
  project before the scratch dir is pruned.
- CDN links expire and some hosts (`scontent.f<city>.fna.fbcdn.net`) refuse connections from
  here. Swap the host for `scontent-phl2-1.xx.fbcdn.net` and keep the query string; the
  signature still validates.

## What the scrapers cannot give

- Bio, follower counts, highlights: `web_extract` on the Instagram profile URL and on the
  Facebook page URL returns them. Plain curl and the Instagram web API return a login wall.
- Profile picture at full size: fetch the Facebook page with `-A "facebookexternalhit/1.1"`,
  read `og:image`, and change `ctp=s720x720` to the size in `cstp=mx<W>x<H>`.
- The browser tool fails while `browser.use_real_profile` is on and the default browser is
  not Chromium.

## Reading the brand from the files

1. Contact sheets first: `magick montage -label '%f' -geometry 220x275+4+4 -tile 10x <files> sheet.jpg`,
   80 files per sheet, then one vision pass per sheet to sort graphics, product photos, people.
2. Product names and colorways sit in the graphics. `tesseract <img> - --psm 11` on a 2160 px
   grayscale copy reads most; for the misses, crop the text band of each file into one montage
   and read it with vision. Copy the text as printed.
3. Palette: `magick <img> -resize 200x200 -colors 6 -format %c histogram:info:-` on the logo, one
   graphic per template generation, and two photos. Report logo, graphics and photo colours apart.
4. Logo cut-out from a flat-ground profile picture: floodfill alpha from the four corners and
   four edge midpoints with `-fuzz 9%`, then `-trim`. Check it on a dark and a coloured ground.
5. Look for a second mark inside the newest graphics and on merchandise. The profile picture
   is often an early logo, and a reseller's badge may contain another company's trademark.
6. Compute contrast ratios for every text and ground pair before writing them into the kit.

## Deliverables

`~/Projects/<shop>/` with `assets/` (originals plus `organized/` hardlinks under readable names
and `manifest.json`), `brand/` (brief and kit in one markdown file, `tokens.css`, logo files, a
one-page HTML board, a catalogue table), `raw/` (scraper output, captions as markdown).
