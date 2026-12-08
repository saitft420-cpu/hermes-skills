---
name: website-brand-research
description: "Use when studying a site's brand, offer or service model."
version: 1.0.0
author: hermes-curator
license: MIT
metadata:
  hermes:
    tags: [branding, research, website, positioning, brief]
    related_skills: [blocked-page-recovery, grounded-citations, logo-design, ai-provider-accounts]
---

# Website brand research

For a URL the user wants understood before building a website: the themes, the promise, the logo and branding,
the services, who the company is trying to reach, and what makes the service better. The work reads every page from
source, looks at screenshots, and ends in a brief the build can follow.

## When to Use
- The user gives a company URL and asks to investigate, understand or write up its brand, offer or audience.
- A reference site has to be studied before a site, landing page or pitch is built from it.
- The user is applying to the company and wants a portfolio or spec piece aimed at a job post: also follow
  [references/job-application-research.md](references/job-application-research.md).

## Procedure
0. **Check what we already know.** Grep the user's project dirs for the domain and company name before fetching
   (`search_files` on `~/Projects` for `<brand>|<domain>`). The company is often a client's sister brand with a
   shared-context file, a brief or a voice note that says why the research is wanted and where the result belongs.
1. **Map the site first.** Fetch the homepage and list every nav and footer link. Read all of them: product and
   feature pages, pricing, about, partners, news or blog, demo. The homepage carries the promise; the founder story,
   dates, credibility numbers, billing rules and partner list sit on the subpages.
   - On WordPress, read `/sitemap_index.xml` (Yoast) or `/wp-sitemap.xml` and print each `<loc>` with its
     `<lastmod>`. This finds pages the nav no longer links to (old services, partner programs, courses). The lastmod
     dates show which pages were rewritten recently and which are left over from an older version of the business.
   - Pair each nav label with its real `href` (regex over `<a ...href>label<`). Labels that point to the wrong page,
     to `#`, or off-site ("Client Login" going to Facebook) are findings for the brief.
2. **Get the text.** `web_extract` in batches of five. If a batch errors, fetch the same URLs with curl and a browser
   User-Agent into the scratch dir before trying anything heavier: an extractor-side refusal says nothing about the
   site itself.
   ```bash
   UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
   for p in "" about pricing features; do n=${p:-home}; curl -sL -A "$UA" -o "$n.html" -w "$n %{http_code} %{size_download}\n" "https://<host>/$p"; done
   ```
   Turn the HTML into readable text in Python: drop `<script>`, `<style>`, `<svg>`, cut everything before `</nav>`,
   turn block tags into newlines, strip the rest, unescape, and drop repeated lines. For 20+ pages, write one
   script that loops over a URL list and saves `txt/<slug>.txt` with the meta description and og:title on line 2.
   Then print only the text between the last nav item and the first line of the shared footer. Without that cut,
   the repeated header, footer and newsletter blocks fill most of the output. Find the cut lines once on the
   homepage text (`nl home.txt`), then reuse them: `awk 'NR>N' f.txt | sed '/^<first footer line>$/,$d'`. Agency
   sites often repeat a whole pre-footer (case-study teasers, podcast, newsletter) on every page, so cut at the first
   line of that block (e.g. a "Call Now" button label), not at the copyright.
   - Animated counters (Elementor and similar) render as `0` in extracted text. Read the real figures from the
     HTML: `grep -oE 'data-(to-value|end)="[^"]*"' home.html`. Compare each figure with the label beside it;
     the same number reused under two meanings is a finding.
   - **Look off the site too.** Run `web_search` on `"<company>" <founder> <city>` to find the founder's LinkedIn
     (their other companies, the founding year, earlier names of the business), the company page (follower and
     staff counts) and the Google listing (address, hours, reviews). Compare these with the footer and terms page.
   - In regulated sectors (disability/NDIS, health, childcare, trades), search the regulator's register and the
     provider directories too. They confirm the legal name, the registration and ABN numbers, and the registered
     service categories (often wider than the site shows). They also show whether the listing is claimed and has
     reviews, and how many competitors sit in the same postcode. That count belongs in the brief.
   - Search-result snippets of the domain sometimes show the previous version of the site. That copy holds old
     taglines, an old ABN, dropped values and risky claims ("guarantee", "100%"). Report what changed.
3. **Read the brand from the source, not by eye.**
   - `<meta>` description, `og:title`, `og:image` and `<link rel=icon>` give the one-line positioning and the icon files.
   - The logo is usually an inline `<svg>` inside the nav home link, or an `<img>`. Its `fill` values are the brand
     colours. Download the favicon and app icon and look at them with `vision_analyze`.
   - An `.svg` logo whose only fill is `url(#pattern…)` is a wrapper around an embedded raster. Pull it out with
     `re.findall(r'data:image/(png|jpeg);base64,([A-Za-z0-9+/=]+)', svg)` and base64-decode it, then sample colours
     with Pillow. Report "no vector master" as a finding, because any kit or print work needs a redraw.
   - Collect CSS from inline `<style>` blocks and linked stylesheets, then count hex values and read `font-family`,
     and the nav, hero, heading, button and call-to-action rules for sizes, weights and radii.
   - Shortcut when the `context-dev` CLI and key are set up: `brand retrieve` and `web extract-styleguide` return
     title, description, logo hexes and type in two calls; still verify against the source. See
     [references/context-dev.md](references/context-dev.md) (calls, credit rules, setup).
   - On Elementor sites, `--e-global-color-*` and `--e-global-typography-*` are often the untouched theme defaults
     (#6EC1E4, #61CE70, #54595F, Roboto). Do not report them as the brand. Custom-ID globals
     (`--e-global-color-ccf0b7d`) with non-default values are real, set by the designer. Child-theme `color.css`
     files often carry the template's own palette (named classes like "Halloween Orange") and are leftover, not brand. Fetch the
     `wp-content/uploads/elementor/css/post-*.css` files linked from the page and count hex values there; the
     colours used most there (after white) are the real palette.
   - Report the logo palette and the interface palette separately. They often differ (a teal mark on a navy and
     grey interface), and a site built from only one of them looks wrong.
4. **Look at it.** Screenshot desktop and mobile widths with headless Chromium and load the PNGs with `vision_analyze`.
   The capture is the window only, so raise the height to see further down the page.
   ```bash
   chromium --headless=new --disable-gpu --hide-scrollbars --window-size=1440,1000 --virtual-time-budget=6000 --screenshot=home.png https://<host>/
   chromium --headless=new --disable-gpu --hide-scrollbars --window-size=390,844 --virtual-time-budget=6000 --screenshot=home-mobile.png https://<host>/
   ```
   If a headless Chromium call hangs past the timeout, take the screenshot with `browser_exec` instead
   (`new_tab(url)`, `wait_for_load()`, a short sleep, `capture_screenshot()`, `js("window.scrollTo(0,1400)")` for
   lower sections). Look for contrast and rendering bugs (dark text on a dark hero); they are weak-spot findings.
   Also download the hero and product images the pages reference; app screenshots show the product's own colours.
   Collect every `wp-content/uploads/...(png|jpg|svg|webp)` URL. Strip the `-WxH` size suffix and dedupe. Download
   in parallel (`xargs -P 10 -n 1` with `curl -m 40`), because a serial loop over 60+ images hits the terminal
   timeout. Build a labelled Pillow contact sheet with `ImageFile.LOAD_TRUNCATED_IMAGES = True`, since one
   truncated file otherwise aborts the sheet. Read the sheet for photo style, mask shapes and decorative motifs.
5. **Write the brief.** Lead with a short summary, then:
   - who they are (company, legal name, founder, backstory, credibility numbers);
   - the promise, in their words and in plain terms;
   - recurring themes;
   - services and features, grouped the way the site groups them, with integrations, apps, pricing and add-ons;
   - who they are trying to reach and the problems the copy speaks to;
   - what makes the service better than what the customer would otherwise use;
   - logo and branding: mark, wordmark, hex colours, type, buttons and layout, imagery, tone of voice with quoted lines;
   - notes for the build: page structure, section order, calls to action, gaps and weak spots.
   - **Check for weak spots on every page.** Common ones: lorem ipsum, internal design notes left in the copy,
     "Resource One"-style placeholders, stock testimonials (generic names like "John Smith, CEO" with no company),
     "Watch The Case Study" buttons with no case study behind them, and duplicate posts. Also look for slugs that
     still carry an old brand name, and phone numbers or addresses that differ between the header, footer, terms
     page and Google. Mark "looks like a placeholder" as inference. These findings are what a pitch or lead-gen
     plan uses. More placeholder tells:
     - team names from Figma/UI kits (Kathryn Murphy, Marvin McKinney, Theresa Webb, Guy Hawkins, Jane Cooper,
       Esther Howard, Cameron Williamson) on stock headshots;
     - testimonials that repeat the same sentence;
     - another company's name left in form consent text (the agency reused a template);
     - service pages cloned from each other that kept a sibling's heading or og:description;
     - FAQ counts ("eight services") that no longer match the list.
   - Audit alt text (`grep -oE 'alt="[^"]*"' page.html | sort | uniq -c`). Empty or generic alts ("gallery slider
     image 1") are a finding, and a serious one for accessibility, disability or health businesses.
   - When the company is one of a client's several brands, end with how it connects to the others (who refers work
     to whom, which brand sits at the top of the funnel). Mark this as inference.

## Next step: a brand kit from this research
When the user wants a deeper brand kit, mockups or a content calendar built on the researched identity, continue
with the `brand-building` skill, file `brand-kit-from-existing-site` in its references folder.

## No website, only social pages
When the business lives on Instagram and Facebook, follow
[references/social-only-business.md](references/social-only-business.md): which Apify tools work
through Composio, how to get the profile picture and bio, and how to read a catalogue, palette
and logo out of the downloaded images.

## Studying a service to copy it
When the ask is to analyze an agency's or studio's service and run it ourselves (not rebuild their site), follow
[references/service-teardown.md](references/service-teardown.md). It has two depths: a quick brief (key pages + 3-4
portfolio samples), and a full reverse-engineer (whole-site crawl, off-site reviews and competitor pages, YouTube
channel stats, four analysis lanes, one synthesis playbook). It also covers how to measure their videos (contact
sheets, cuts, words per minute, beat timings).

## Rules for the content
- Every claim comes from a page you read or a screenshot you looked at. Quote copy exactly; mark your own inference
  as inference. No invented numbers, quotes or features.
- When two pages give different figures for the same thing (review counts, fees, dates), report both with the page
  each came from. Picking one hides a detail the build may need to settle.
- Legal and disclaimer text says what the company is not (software only, not affiliated with a platform). Put that
  in the positioning, because site copy has to stay inside it.
- Keep the site's own names for products and plans; the build will reuse them.

## Delivery
- Post a short version in the chat (what they are, the promise, how they work, services, audience, weak spots) and
  link the full brief as a `MEDIA:` file. Save the brief as markdown in the related project's `research/` folder
  (for a client's sister brand, the client's project). Save it even when the ask is only "learn everything", because
  later tasks build on it. The scratch dir is pruned after 24 h idle.
- When the user names a model for the work, run it on that model: see `ai-provider-accounts`, section
  "Running a task on a model the user names".
