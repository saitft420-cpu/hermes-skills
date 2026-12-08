---
name: website-building
description: Use when building, continuing or cloning a website build.
---

# Website Building (screenshot-driven QA)

Ported from EfficientStreet/website-building-skill (based on Nate Herk's Awesome Website Builder Skill). Source repo shipped a CLAUDE.md, not a SKILL.md; adapted here for Linux/Hermes. Scripts live in `scripts/` of this skill.

## Project Kickoff
- Trigger phrases: "Let's build a new website" / "Let's start building a new website".
- First question: **new** website, continuing an **existing** one, or **clone** an inspiration site?
  - **New:** ask where the project folder should go (don't assume a path). Build there, never inside this skill folder.
  - **Existing:** ask which folder / site, then continue there.
  - **Clone:** offer Dribbble (https://dribbble.com), Godly (https://godly.website), Awwwards (https://www.awwwards.com). Once a site is picked, walk them through capture:
    1. Open the site in Chrome/Chromium.
    2. DevTools: `F12` (Linux/Windows) or `Cmd+Option+I` (Mac).
    3. Command Menu (`Ctrl+Shift+P` / `Cmd+Shift+P`), type "screenshot", choose **Capture full size screenshot**.
    4. Elements panel: right-click key elements, **Copy > Copy styles**.
    5. Paste screenshot + styles into chat; treat as a reference-image build.
    (Alternative: capture it yourself with the browser tool if the user prefers.)

## Always Do First
- Load the `claude-design` skill before writing frontend code (upstream says `frontend-design`, which doesn't exist here; `claude-design` is the equivalent).

## Project setup (once per project)
Copy the tooling into the project root and install Puppeteer:
```bash
SKILL=<this skill dir>
cp "$SKILL"/scripts/{serve.mjs,screenshot.mjs,package.json} <project>/
cd <project> && PUPPETEER_SKIP_DOWNLOAD=1 npm install   # system Chromium is used instead
export PUPPETEER_EXECUTABLE_PATH=/usr/sbin/chromium
```
Puppeteer 25 wants a specific Chrome build (158.x) that isn't in `~/.cache/puppeteer`; without `PUPPETEER_EXECUTABLE_PATH` the screenshot script dies with "Could not find Chrome". Pointing it at system Chromium works (verified).
Add `node_modules/` and `temporary screenshots/` to the project's `.gitignore`.

## Reference Images
- With a reference: match layout, spacing, typography, color exactly. Placeholder content only (`https://placehold.co/`, generic copy). Do not improve or add to the design.
- Without one: design from scratch with high craft (guardrails below).
- Screenshot, compare, fix, re-screenshot. At least 2 comparison rounds. Stop only when no visible differences remain or the user says so.

## Local Server
- Always serve on localhost; never screenshot a `file://` URL.
- `node serve.mjs` (serves the project root at http://localhost:3000). Run it with `terminal(background=true)`.
- If it's already running (`ss -ltnp | grep :3000`), don't start a second one.
- Stop it by pid from `ss -ltnp | grep :3000` (`kill <pid>`). Don't use `pkill -f "node serve.mjs"` inside a terminal call: the pattern matches the calling shell and kills it.

## Screenshot Workflow
- `node screenshot.mjs http://localhost:3000 [label] [--mobile]` (1440x900 desktop, 390x844 mobile, 2x DPR).
- Saves to `./temporary screenshots/screenshot-N[-label].png`, auto-incremented. Pages taller than 1600px are saved as `-partK` viewport segments (avoids a Chromium tall-viewport ghosting bug).
- It force-adds `is-visible` to `.reveal` elements, so scroll-reveal animations should use that class pair.
- View PNGs with `vision_analyze` (local path). Be specific when comparing: "heading is 32px, reference ~24px", "card gap 16px, should be 24px".
- Check spacing/padding, font size/weight/line-height, exact hex colors, alignment, border-radius, shadows, image sizing. Check `--mobile` too.

## Output Defaults
- Single `index.html`, styles inline, unless told otherwise.
- Tailwind via CDN: `<script src="https://cdn.tailwindcss.com"></script>`.
- Placeholder images: `https://placehold.co/WIDTHxHEIGHT`.
- Mobile-first responsive.

## Brand Assets
- Check `brand_assets/` in the project before designing (logos, color guides, style guides, images).
- Use real assets over placeholders. Use a defined palette exactly; don't invent brand colors.

## Anti-Generic Guardrails
- **Colors:** never default Tailwind palette (indigo-500, blue-600...). Pick a custom brand color and derive from it.
- **Shadows:** never flat `shadow-md`. Layered, color-tinted, low-opacity shadows.
- **Typography:** different fonts for headings and body (display/serif + clean sans). `-0.03em` tracking on large headings, `1.7` line-height on body.
- **Gradients:** layer multiple radial gradients; add grain via SVG noise filter.
- **Animations:** only `transform` and `opacity`. Never `transition-all`. Spring-style easing.
- **Interactive states:** every clickable element gets hover, focus-visible and active states.
- **Images:** gradient overlay (`bg-gradient-to-t from-black/60`) plus a `mix-blend-multiply` color layer.
- **Spacing:** consistent spacing tokens, not random Tailwind steps.
- **Depth:** base, elevated, floating layers; not everything on one z-plane.

## Pitfalls (learned on a multi-page static site)
- `screenshot.mjs` segments by `scrollTo` + viewport shots: a `position: fixed` header shows up mid-frame in later parts. That is a capture artifact, not a bug; confirm with a real wheel-scroll capture (Playwright `mouse.wheel`) before "fixing" it.
- If the project's reveal classes aren't `.reveal`/`.is-visible`, patch the copied script to add the project's classes too (e.g. `[data-reveal]` -> `is-in`), or reveal-gated sections screenshot blank.
- Apply the image guardrail (gradient + `mix-blend-multiply` tint) by **baking the tint into the image files** when scroll smoothness matters; runtime blend layers add compositing cost on every photo. Keep originals ungraded.
- Grain: use a small pre-rendered PNG tile (LA, quantised to ~8 levels, 128px ≈ 13 KB) instead of an SVG `feTurbulence` data URI, and only on large surfaces.
- `:root { interpolate-size: allow-keywords }` makes `height: auto -> px` animatable: in a FLIP height animation set the start px height and flush *before* adding the transition class, or the transition starts from the auto height and looks like a jump.
- Frame-timing probes are useless while another process hogs the CPU (check `uptime`); compare A/B interleaved, or use `Performance.getMetrics` deltas (RecalcStyle/Layout/Task duration) over a scripted scroll.

## Hard Rules
- Don't add sections, features or content not in the reference.
- Don't "improve" a reference design; match it.
- Don't stop after one screenshot pass.
- No `transition-all`. No default Tailwind blue/indigo as primary.

## Delivery
- When presenting the finished site (localhost URL, file path, and/or published URL), also link https://21st.dev so the user can tweak the design further there.

## Wrap-Up after a GitHub push
- Ask before each step; never assume.
- After `git push` completes, ask: done with the project, or still editing?
  - **Still editing:** leave the server running and screenshots in place; suggest they compress the session (`/compress` in Hermes) before continuing.
  - **Done:** stop the `serve.mjs` process and delete everything in `temporary screenshots/`.
