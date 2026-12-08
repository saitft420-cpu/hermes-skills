---
name: website-redesign-pitch
description: "Use when rebuilding a business's site as a pitch demo."
version: 1.0.0
metadata:
  hermes:
    tags: [web-development, landing-page, branding, outreach, positioning]
    category: web-development
    related_skills: [scrollcraft, here-now, linear-board, ai-filter]
---

# Website redesign pitch

Sai's outreach play: take a company's live site, understand it, rebuild it as a
much more premium demo in their own branding, put it online, and pitch the owner
to build it for real. Four stages, in order. Each produces an artifact.

## When to Use

"Investigate this URL and write a brand/positioning brief", "build them a demo
site in their branding", "make their website way more premium", "put it online so
the owner can review it", "draft a pitch to the owner". Any stage alone also
qualifies: run the stages before it only if their artifacts don't exist yet.

## Sai's standing preferences for this work

- Same business, elevated. Keep their promise, audience, offer, features and CTA
  label. Change the presentation, never the positioning.
- Real images from their current site (screenshots, photos, logos, videos), not
  generated stock. Crop real photography out of product screenshots when the site
  has none on its own.
- Premium, calm, precise. Subtle professional scroll motion with layers and depth
  (parallax planes, overlap, soft tinted shadows), not flashy effects.
- Conversion first: one primary CTA label everywhere, linked to their real sign-up
  URL; secondary = their real demo/booking link; their trust assets (founder record,
  partners, real stats) pulled up the page.
- Work outside Sai's git repos (e.g. `~/Projects/<client>-demo/`); scratch research in
  the Hermes scratch dir.
- Messages to owners: casual, simple, short.

## Stage 1: Read the whole site, write the brief

Follow [references/brand-brief.md](references/brand-brief.md): fetch every page
with curl and a browser UA, screenshot desktop and 390px with headless Chromium,
read colours/fonts/logo from source, then write the brief (summary first, then who,
promise, themes, services, audience, differentiators, brand, build notes). Quote
only what the site says; mark inference; record contradictions on their own site
and never state either side in the demo.

## Stage 2: Build the demo with scrollcraft

Load `scrollcraft` and run its interview (one `clarify` call; pre-fill what Sai
already said and ask only the rest: vibe, the one memorable moment, scenes vs one
world, the CTA, light vs dark canvas). Then:

1. Harvest assets: grep every image/video path out of the downloaded HTML, download
   all, build a labelled contact sheet (`magick montage -label '%f' ...`), inspect it,
   convert picks to webp at display size.
2. Lift the logo SVG from their HTML; set the wordmark fill to `currentColor`.
3. Accent = the logo's colour if their UI never uses it (it makes the redesign feel
   more like them). Pillar colours can tint section grounds via drift; keep buttons
   one colour.
4. Peak = the product's own before/after built in real markup (e.g. scattered texts,
   spreadsheets, tabs flying into the product screen on `--sc-p`).
5. Copy any pricing calculator's formula from their page JS; count-ups only for
   figures the site publishes.
6. Verify with the scrollcraft harness at desktop, 390px and reduced motion, and
   read the sheets. Known fixes for product-screenshot pages:
   [references/build-notes.md](references/build-notes.md).

## Stage 3: Publish and share

- Build a `dist/` (index.html, engine, used assets only), add
  `<meta name="robots" content="noindex, nofollow">` and a footer line marking it a
  concept redesign by Sai, not the live site. Publish with `here-now` (permanent
  when `~/.herenow/credentials` exists). Re-run the harness on the live URL and curl
  a few asset paths.
- For Christian or the board: upload settled stills plus the zip to the Linear issue
  (recipe in [references/build-notes.md](references/build-notes.md), Sharing stills).

## Stage 4: The pitch message

Two drafts: a short email (one specific compliment, what was made, link on its own
line, the one moment to look at, "just a concept, no pressure", offer to build it,
ask for thoughts) and a two-line DM version. Leave price and timeline for the reply.
Tell Sai to swap in how he describes himself.

## Pitfalls

- Fetchers without a browser User-Agent get 403 on many marketing sites; curl with
  a Chrome UA works.
- Never ship a stat, fee or claim the site states two different ways; flag it for
  the owner instead.
