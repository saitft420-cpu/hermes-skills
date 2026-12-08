---
name: client-site-redesign-pitch
description: "Use when rebuilding a client's live site as a pitch demo."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [web-development, landing-page, outreach, branding, pitch]
    related_skills: [scrollcraft]
---

# Client site redesign pitch

## When to Use

The user gives a business's URL and wants a brand/positioning brief, a
better-looking demo of the site in that brand to pitch the owner, or both.

The deliverable is a demo site in the client's own branding that keeps their
person, promise, audience and CTA, but is clearly more premium, and converts.
Sai sends it to the owner to ask whether they want it built. Two stages: a
brand and positioning brief, then the demo build.

## Stage 1: brand and positioning brief

1. Fetch every page, not just the homepage. web_extract may 403; curl with a
   browser User-Agent works. `scripts/harvest_site.py <base-url> <out-dir>
   / /features /pricing ...` does it in one pass: saves HTML and readable
   text per page, counts colours/fonts/radii from inline CSS, saves the
   inline SVG logo, and lists every image/video URL.
2. Visuals from source, not guesses: hex colours and fonts from the inline
   `<style>` (count with a regex Counter), logo from inline SVG paths/fills,
   favicon SVG. Screenshots with headless chromium at 1440 and 390 widths
   (`chromium --headless=new --hide-scrollbars --window-size=1440,1000
   --virtual-time-budget=6000 --screenshot=out.png URL`), viewed with
   vision_analyze.
3. Write the brief: summary first, then who they are (credibility), the
   promise in their words and plainly, themes, services as the site groups
   them, audience and named pain points, differentiators, logo/colour/type/
   voice with quoted lines, build notes, and gaps. Mark inferences as such;
   flag contradictions on the site (e.g. fee claims that disagree) as items to
   confirm with the client, and never state either version in the demo.

## Stage 2: the demo build

Use the scrollcraft skill for the page itself (interview, grammar, score,
engine, verification). This skill adds the pitch-specific workflow; depth in
[references/asset-harvest-and-theming.md](references/asset-harvest-and-theming.md)
and engine gotchas in
[references/scrollcraft-build-notes.md](references/scrollcraft-build-notes.md).

1. Interview with ONE clarify call, up to 5 questions, options built from the
   brief (recommended first). Don't re-ask what the request already said
   (real assets, premium, subtle motion); record those as given in BRIEF.md.
   When Sai hands over the decisions ("you're the expert, go wild"), skip the
   interview and self-author BRIEF.md, marked as such.
   Brand first: when the redesign comes with a brand kit, finish and review
   the kit before building pages, and keep the client's existing identity
   (logo, logo colours, display font) per the `brand-building` rule. The site
   imports the kit's `brand.css` tokens, icons and motifs instead of
   inventing its own. Sai's bar for these sites: a page per service, one
   primary CTA label everywhere, enquiry/referral flow, CRO layers, depth
   and layering, and scrolling that stays smooth on a throttled phone.
   For a full multi-page service site (or several sibling brands built in
   parallel), hand builders the contract in
   [references/service-site-build-contract.md](references/service-site-build-contract.md):
   perf targets, per-service page anatomy, CRO checklist, verification.
   Web type: Sai rejected Fraunces + Work Sans as "too obviously Claude
   coded". Pick a pair with a reason tied to the service (CorePath, an NDIS
   provider, got Lexend + Atkinson Hyperlegible Next); an existing logo keeps
   its own wordmark font inside the logo only.
   Never call `scrollIntoView` from a scroll or IntersectionObserver handler
   (e.g. keeping the active link visible in a sideways-scrolling section nav):
   it scrolls the page too and drags the reader back mid-scroll. Scroll the
   nav element only (`nav.scrollTo({ left })` from the two bounding rects).
   When Sai rejects a direction (e.g. a new identity), move the work to
   `<parent>/archive/<label>/` and copy reusable research forward; never
   delete it.
2. Work outside any git repo and outside scratch (scratch is pruned):
   `~/Projects/<client>-demo/` with a `.scrollcraft.json` pointing at it.
3. Harvest real assets only (product screenshots, phone renders, headshots,
   partner logos, photos cropped out of screenshots). No generated imagery
   unless asked.
4. Keep the client's promise as the hero headline, their primary CTA label
   everywhere, linked to their real signup URL; secondary actions (product
   tour video in a dialog, real booking link) as ghost/text buttons.
5. Conversion layers: reassurance ticks under the hero CTA, the founder/proof
   section pulled up the page, an interactive pricing calculator using their
   exact published formula, real numbers only (counters only for figures the
   site states). No published pricing: take the comparison side from a public
   source (SEEK "typical salary in Australia" pages render the figure via JS;
   read them with browser_exec) and keep the client's own rates in one
   clearly labelled sample config the owner replaces.
   Before wiring the booking step, open the client's calendar/booking link in
   a browser and read the page: a HubSpot meetings URL can return 200 and
   still render "page not found". If it is dead, collect preferred day and
   time natively (that is what most GHL/LeadConnector forms ask anyway),
   keep the embed URL as a config switch, and lead the pitch with the broken
   link: it is the most persuasive finding.
   Verify the whole funnel with a Playwright script (calculator values,
   step validation, prefill, stored lead, dataLayer events, thank-you
   handoff) at 1440 and 390, on localhost and again on the live URL.
   Pre-render the booking card's first step into the HTML at build time
   (same markup the JS renders for a fresh visitor). A JS-only card starts
   empty at a guessed min-height, then resizes and shifts everything beside
   and below it (CLS 0.01-0.03 on the ad page). Save cut-outs with
   `alpha_quality=100` and snap alpha >= 250 to 255, and check edge pixels
   numerically for colour spill from the old background (a red cushion left a
   reddish notch on a sleeve); pull the spill channel down in that box only.
   Script pitfalls: click the option `label` itself, not `label:has(input) span`
   (custom-styled options often have no span, so the click times out); sort
   carried checkbox values before comparing (DOM order, not click order);
   scope table selectors to `tbody td` (the first `td` may sit in a header
   row); to read dataLayer pushes across a redirect, wrap `dataLayer.push` and
   mirror events into sessionStorage. When adapting test scripts copied from a
   sister project, re-point selectors, storage keys and field names first.
6. Footer label: "Concept redesign by <credited name>. Not the live site." The
   credited name depends on the client: work for any of Tony Ghalbouni's companies
   (Outsource Hero, Strategic Pathway, CorePath Supports, TrueCourse Supports) is credited and signed as **Christian
   Cabaluna**, never Sai (footer, brand-kit "Prepared by",
   the kit README inside the zip, and the pitch sign-off). For other clients,
   ask once whose name goes on it if it isn't already known. Keep "Not the live
   site" even if the name is dropped, so the concept isn't mistaken for theirs.
7. Verify desktop, 390px and reduced motion; then package `dist/`
   (index.html, engine files, assets) as a zip and give the path plus 1-2
   preview screenshots. Offer hosting so the owner gets a link, not a zip.
8. When Sai is away from his computer (he says he is on his phone, or asks to
   review it "in this chat"), a localhost URL or a zip is useless to him. In
   the same turn: publish `dist/` with the here-now skill
   (`publish.sh . --client hermes` from inside `dist/`), re-run the feature
   checks against the live URL at phone size, and reply with the link on its
   own line plus three phone-size montages (4 frames each, top to bottom) as
   MEDIA. Say the link is public and offer a password or takedown, and warn
   that the contact buttons (DM, signup, booking) reach the client's real
   accounts, so he should not press send while testing. Later fixes go to the
   same link: `publish.sh . --slug <slug> --client hermes` from `dist/`.
9. Parallelise the finishing work. Sai wants multiple agents on these builds:
   once pages and the funnel pass, spawn background subagents with
   `delegate_task` in one call, each with disjoint file ownership stated in
   its goal: (a) the measurement QA suite (faces, cut-out halo, perf at 4x
   throttle, vitals/CLS, overflow at 360/768/1024, reduced motion, existing
   test suites); edits `lab/` only, returns numbers + fix suggestions;
   (b) PITCH.md + README.md, root files only, with `{{LIVE_URL}}` /
   `{{MEASURED}}` placeholders filled after publish; (c) the design review
   below, report only. Pass every fact the child needs (paths, port, server
   command, credited name, banned phrases); children see nothing of the
   chat. Keep `site/` and `src/` edits in the parent so changes never
   collide, and back up the project (rsync, excluding lab/node_modules/zips)
   before applying their fixes. Do non-dependent work (build.sh, dist) while
   they run, then end the turn with a one-line status.
10. Before calling the build finished, run the `interface-details` skill in
   review mode over the page (findings by rule ID, nothing changed), then fix
   what Sai approves and re-run the whole suite. The findings that recur on
   these builds are listed under "Detail pass" in
   [references/social-shop-site-build.md](references/social-shop-site-build.md);
   check those first. Nav hover highlight: Sai wants it to fit each word
   exactly (equal padding, never too wide or short) and not visibly resize.
   Don't use a shared pill that glides and rescales between links (it shows
   the previous word's width mid-move, and `scale: calc(var(--w)/100)` with
   a px value is invalid, so it silently stays a fixed size). Give each
   `.nav__list > li` its own `::before` (inset 2px 0, z-index -1, isolation
   on the li) fading opacity on `:hover`/`:focus-within`; the li covers a
   dropdown caret too, and pad the caret so its right gap matches the text.
   After any fix that touches a hover/focus effect, check it with Playwright:
   hover each item and measure text-to-highlight gap on both sides (a Range
   over the link text vs the li rect). Static screenshots and the flow suite
   never show hover, so a broken nav highlight ships unnoticed until Sai
   sees it.

Brand kit requested too: see
[references/brand-kit-build.md](references/brand-kit-build.md).

Per-service / per-role ad landing pages requested: see
[references/ad-landing-pages.md](references/ad-landing-pages.md) (how many, one data-driven
template, role preselected in the booking flow, what the owner confirms).

## Stage 3: share for review

When Sai wants someone (usually Christian) to see the work before it goes to
the client:

1. Shoot one clean JPEG per scene (~1440w, q82) plus a 5-frame 390px montage.
   Pick from the harness frames, but check each with vision: harness frames
   catch counters and fades mid-animation, which shows wrong figures in a
   pitch. Re-shoot those with Playwright (wheel to the target, wait ~2.5s).
2. Upload the frames and the dist zip as Linear assets so they render inline
   in the comment; local paths mean nothing to the reviewer. Recipe:
   [references/linear-share.md](references/linear-share.md).
3. Post ONE outcome comment on the pitch's CC issue via `board.mjs comment`:
   short summary, captioned frames, zip link, open questions for the reviewer
   and for the client. Lint it with ai-filter first.
4. Tell Sai the reviewer is not notified unless subscribed or mentioned, and
   offer to add them.

## When the client has no site

A shop that sells by DM on Instagram or Facebook has nothing to redesign. Scrape and brief it
with `website-brand-research` (its reference on social-only businesses), then build with
[references/social-shop-site-build.md](references/social-shop-site-build.md): what the page may
claim, product cut-outs from their own graphics, colours read from a product, the cutlist
grammar on the engine, and the contrast and accessibility checks the harness does not run.
When Sai says the owner has agreed, there is no concept footer. When Sai calls it a
presentation to win the owner, fill the missing data (prices, policies) with clearly
labelled samples per that reference, and verify phone smoothness under CPU throttling, not
just layout at 390 px.

## Report

Lead with the path and previews, the scene list in one line each, how it
converts, what was verified, and the open items to confirm with the client.
Before saying "nothing is running" in a status, list background processes
(`process_manage list`): the local preview server started early in the build
is easy to forget. Stop it when Sai asks, and if you restart it to verify a
fix, stop it again afterwards.
