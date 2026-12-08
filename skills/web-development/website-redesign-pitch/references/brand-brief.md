# Brand and positioning brief

## Collect

```bash
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
for p in index features pricing about ...; do curl -sL -A "$UA" -o html/$p.html -w "$p %{http_code}\n" "https://site/$p"; done
chromium --headless=new --hide-scrollbars --window-size=1440,1000 --virtual-time-budget=6000 --screenshot=shots/p.png URL
chromium --headless=new --hide-scrollbars --window-size=390,2400  --virtual-time-budget=8000 --screenshot=shots/p-mobile.png URL
```

Take the page list from the nav and footer, not only what the user named.
Strip HTML to text with `html.parser` (skip script/style/svg, keep link hrefs) and
read every page in full; the news/changelog page usually holds the backstory and
dated milestones.

Brand from source, not from screenshots:
- Colours: count `#hex` and `rgba()` across inline `<style>` blocks; the top few plus
  the logo SVG `fill`s are the palette. Per-feature accents often live in inline
  `style="--accent:..."`.
- Type: `font-family` declarations and any Google Fonts link. A wordmark drawn as SVG
  paths names no font; say the lookalike is inference.
- Buttons/layout: selectors matching `btn|hero|nav|cta|footer|card` give radius,
  padding, section backgrounds.
- Logo: inline SVG in the header; favicon is usually the mark alone.

## Write (a few pages, readable by someone who never saw the site)

1. Summary (3 to 4 sentences)
2. Who they are: legal entity, founder, backstory timeline, credibility signals, and
   what proof is missing (testimonials, customer counts)
3. The promise: their words, then plain terms
4. Themes: recurring ideas, each with a quoted line
5. Services grouped the way the site groups them, with integrations, apps, pricing
   (verify against the calculator JS), add-ons
6. Audience and the specific pains the copy names
7. Differentiators vs what the customer would otherwise use (their framing)
8. Logo and branding: mark, wordmark, hex table, accents, type, buttons, imagery,
   tone with 4 to 6 quoted lines
9. Build notes: section order, CTAs, patterns to keep, gaps and contradictions

Mark inference as inference. Do the arithmetic for pricing examples and label it as
yours.
