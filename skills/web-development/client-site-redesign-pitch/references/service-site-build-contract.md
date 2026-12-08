# Multi-page service site: the build contract

Use when Sai wants a full converting website (not a one-page pitch) for a service business, often several
sibling brands at once. Write this contract once as `SITE-BRIEF.md` next to the brands' kits and hand it to
one builder agent per brand. Each agent gets its own project dir and port. Without the contract, builders
settle for a single scroll page and skip the per-service pages and the measurements.

## Order
1. Finish each brand kit (`brand-building`) and review it yourself: render each `brand.html` and the
   before/after logo image, and check the logo is faithful. Builders that start before the kit exists invent
   their own tokens.
2. Brief each builder with three things to read: `SHARED-BRIEF.md` (facts, compliance, credit name),
   `SITE-BRIEF.md` (this contract) and the brand's `BRAND-SPEC.md` / `VOICE-AND-TONE.md` / `kit/brand.css`.
   Then add the brand-specific parts: page list, service slugs (the kit's icon slugs), the primary CTA label
   from the voice guide, a signature-move idea drawn from the logo, and the port.
3. Point builders at the newest sibling project as the tooling reference: `src/build.mjs` page composer,
   partials, `build.sh` → `dist/`, and the `lab/` Playwright tests. Tell them not to copy its colours or copy.

## Contract checklist
- **Kit is law:** import `kit/brand.css`; use the kit's logos, icons and motifs; take copy from the voice guide.
- **Smoothness (ship-blocker):**
  - Use native scroll only, with no smooth-scroll libraries.
  - Animate transform, opacity and clip-path only.
  - Never use `background-attachment: fixed`, and keep `backdrop-filter` off large scrolling layers.
  - Drive scroll effects with CSS `animation-timeline: view()/scroll()`, plus an IntersectionObserver + rAF
    fallback that writes one CSS variable per frame.
  - Animate reveals on the parent grid, not on each card.
  - Images: WebP at display size, with `srcset` and width/height set. Fonts: local woff2 subsets, with the
    above-the-fold faces preloaded.
  - Targets: frame p95 < 20 ms at 1440; < 33 ms at 390 with 4x CPU throttle; no long tasks > 50 ms; CLS 0.
    Measure them with Playwright + CDP over a scripted wheel scroll.
  - Check `uptime` first. On a busy machine, interleave the runs and report the load alongside the numbers.
- **Every service has a page,** generated at build time from one data file through one template, so the
  content is in the HTML before any JS runs. Each service page carries:
  - a hero with the icon and a plain promise
  - who the service is for, and examples of what it includes
  - the steps to get started
  - honest funding or price notes
  - an FAQ with FAQPage JSON-LD
  - related services and prev/next links
  - the CTA with the phone number, and a sticky mobile call bar
  - service CTAs that prefill the form with `?service=`.
- **CRO:**
  - One primary CTA label everywhere, with the phone number visible on every screen, including the first
    mobile screen.
  - Reassurance microcopy under CTAs.
  - An audience router near the top (myself / a family member / professional).
  - The main form:
    - multi-step with progress shown, plain-word errors and sessionStorage autosave
    - captures UTM, gclid and the landing page, and pushes `dataLayer` events
    - stores leads in localStorage behind a config switch for a future CRM webhook
  - A thank-you page that says what happens next.
  - A no-nav ad landing page.
  - Audience pages: families, referrers/professionals, partners.
  - No invented testimonials: use a "promises" block instead, with "To confirm" chips on unconfirmed claims.
  - No links to social profiles that don't exist.
- **Depth:** layered illustration planes from the kit's motifs, tinted layered shadows, a PNG grain tile, and
  one bespoke signature move built from the logo, safe under reduced motion. Size the nav hover highlight per
  item.
- **Accessibility and SEO:**
  - WCAG 2.2 AA, using the kit's computed contrast pairs.
  - Skip link, one h1 per page, and labelled fields.
  - 44 px tap targets and a reduced-motion path. Care brands for older readers: body text ≥ 18 px and a
    text-size toggle.
  - A unique title and description per page, LocalBusiness/Service JSON-LD with no false claims, a sitemap,
    and `noindex` while it is a concept.
- **Brand guide inside the site:** `/brand.html`, `kit/` and the zip, linked from the footer.

## Verify
- Run the flow test on localhost and again on the live URL. Run the pages test (errors, overflow, a single h1,
  concept line, phone links, alt text, labels, tap targets, banned-claims scan) at 360/390/768/1024/1440 plus
  reduced motion. After a late fix, re-run the full pages suite, not just the page you fixed.
- A static headless full-page screenshot shows pinned or scroll-driven sections as large blank areas, because
  nothing has scrolled them into state. Before calling it a defect, check the section in a real 1440x900
  viewport by scrolling step by step (`browser_exec` + `cdp('Emulation.setDeviceMetricsOverride', ...)`).
- When rebuilding a published `dist/` in a fresh folder, copy the old folder's `.herenow/` state across
  first, then publish with `--slug <old-slug>`. That keeps the links already sent to the client (and written
  into plan documents) working.

## Report
Lead with the live URLs. Then give pages per brand, the signature move, the CRO features, the measured perf
numbers (with the machine load), the test pass counts, and the merged owner-confirm list (hours, response
times, services actually delivered, prices, staff languages, contacts, CRM endpoint). Afterwards, update any
client plan document that lists what each brand has, and rebuild its HTML/docx.
