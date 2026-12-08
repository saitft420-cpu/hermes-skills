---
name: site-revisions
description: "Use when changing an already-published static site."
version: 1.0.0
metadata:
  hermes:
    tags: [web-development, static-site, video, performance, publishing]
    related_skills: [scrollcraft, here-now]
---

# Revising a shipped static site

For follow-up requests on a site that already exists and is live ("move the videos to the top",
"optimize it", swap a section). The original build skill (e.g. scrollcraft) governed the design;
its brief still holds, but its interview and gates do not rerun.

## Procedure

1. **Locate the build and publish state.** Find the project folder (search for the site name),
   read its README (run/test/publish notes) and BRIEF.md. `dist/.herenow/state.json` names the
   live here.now slug. Note which lab/test scripts exist.
2. **Back up before editing** (Sai's standing rule: never lose prior work):
   `rsync -a --exclude lab --exclude node_modules --exclude '*.zip' <build>/ <build>-vN-backup-HHMM/`.
3. **Edit source files, never `dist/`.** dist is generated output.
4. **Moving media between sections:** give the vacated slots a still from the same unused photo
   set so the same clip never plays twice on one page, and reread nearby copy that described the
   moved media. New sections reuse the page's existing type/colour classes; pick a background
   that separates them from the adjacent section.
5. **Verify the source** on a local server: the build's own lab scripts (features, flows, axe,
   perf) plus a targeted Playwright script for the changed part (section order of
   `main > section`, which media are requested at load, each video `paused:false`,
   `readyState 4`). Screenshot 1440x900 and 390x844 and look at them with vision.
6. **Build dist, test dist, publish, re-test live.** Details below.
7. **Report** measured numbers only (sum real file sizes), the live URL, and what is still
   unverified (a real phone). Comment outcomes on the tracking Linear issue.

## Video reels (autoplay loops, not scroll-scrub)

Scrub encodes need a dense GOP; playback reels do not. Re-encode from the originals, not the
previous web copy:

```bash
ffmpeg -i in.mp4 -vf scale=540:960:flags=lanczos -c:v libx264 -preset slow -crf 30 \
  -profile:v high -level 4.0 -pix_fmt yuv420p -g 60 -movflags +faststart -an out.mp4
```

- High-motion clips still over ~1 MB: 432x768 at crf 32. Compare one frame old vs new with
  vision before accepting.
- Markup: `muted loop playsinline preload="none"`, a webp poster (~quality 60-70), and
  `width`/`height` attributes.
- JS: a play/pause IntersectionObserver (threshold ~0.35) plus a warm-up observer
  (`rootMargin: '100% 60%'`) that sets `preload='auto'` and calls `load()` once, so reels are
  already moving when they land and off-screen items in a phone's sideways row stay unloaded.
- Layout: size a desktop reel row by viewport height (`repeat(4, minmax(0, 33svh))`) so the head
  and all reels fit one screen; on phone use a scroll-snap row (`grid-auto-columns: 62vw`).
- A sideways-scrolling row needs `tabindex="0"` only where it overflows (axe:
  `scrollable-region-focusable`); toggle it in JS on resize instead of hardcoding it.

## dist build and publish

Keep a `build.sh` in the build folder and document it in the README:

- clear `dist/` except `.herenow`;
- copy index.html; minify JS and CSS with esbuild (`--minify --target=es2017`; minifying the
  shipped copy of a vendored engine is fine, the source stays untouched);
- copy fonts/brand/catalogue assets whole; copy photo/video files only if `grep` finds them
  named in the html/js/css. Match the exact filename after a `/` (`grep -E "/${n}( |\"|,)"`) so a
  name that is the tail of another (`cut.webp` inside `rooftop-cut.webp`) doesn't ship unused files;
- zip dist for hand-off.

Run the full test set against dist, then:

```bash
bash <here-now skill>/scripts/publish.sh dist --slug <slug> --client hermes
```

Re-run the targeted media check against the live URL.

## "It feels laggy" / "put the nav at the top" revisions

- **Find the jank before redesigning.** Run a scroll probe under `Emulation.setCPUThrottlingRate 4`: wheel the whole page, record rAF gaps (>33 ms = janky) and `longtask` total. On the Outsource Hero v1 (scrollcraft engine + a per-frame `frame()` writing `--div/--dx/...` on `:root`) this was ~115 janky frames and ~10 s of long tasks; the rebuild had 0 ms. Custom properties set on `:root` every frame restyle the whole document: the usual culprit.
- **Smooth replacement stack:** IntersectionObserver adds `.is-in` once (CSS transitions opacity/transform); hero depth via CSS `animation-timeline: scroll()/view()` inside `@supports` (compositor thread, still fallback); cross-page polish via `@view-transition { navigation: auto }` + a `speculationrules` prerender script; header "stuck" state from a sentinel IO, never a scroll handler.
- **Many small backdrop-filter chips over a moving hero cost frames.** Use near-opaque gradient fills instead; keep backdrop-filter for the one fixed header.
- **Trust A/B perf only when interleaved.** Frame-gap probes swing 5-25% with other CPU load (check `uptime`); run old/new alternately, several times, and prefer `Performance.getMetrics` deltas (Task/RecalcStyle/Layout duration) over a scripted wheel scroll as the steadier signal. A single run that "proves" a feature costs frames is usually noise.
- **Bake decorative image treatments into the files** (brand tint, grade) instead of runtime `mix-blend-mode` layers; keep the ungraded originals beside the build.
- **Multi-page with shared chrome:** keep pages in `src/pages/*.html` with a `<!--meta {...}-->` header and compose with partials in a tiny Node build (`src/build.mjs`); render data-driven lists (roles, FAQ, tables) at build time from the same data file the browser uses so anchors (`services.html#finance`) work before JS. Mark the active nav with `aria-current` at build time.
- **Nav that is easy to use:** every page as a top-level link + one mega menu (hover intent on fine pointers, caret button + ArrowDown for keyboard, Escape closes), a `<dialog>` drawer on <1080 px (focus trap free), a bottom Call/Book dock on phones that hides near any booking form, and booking links that carry calculator choices to the contact page via sessionStorage.
- **Depth from the client's own photos:** cut people out with rembg session `birefnet-general` (`only_mask=True`; `isnet-general-use` leaves a grey ring and background bits), one image per process (several 2200px images in one process got OOM-killed, exit -9). Clean the mask (drop small islands, fill pinholes, tighten the fringe a little), then `pymatting.estimate_foreground_ml` so edge pixels carry no background colour. Stack the full photo clipped to a rounded frame (`clip-path: inset(43% 0 0 0 round 32px)`) under the unclipped cut-out at the same box, so heads break out of the frame with perfect alignment. Check every cut-out at 4-6x on both light and dark backgrounds; fix leftovers by hand in a script (keep a FIXES table). After re-cutting, re-trim the bounding box from the alpha and update width attrs + srcset widths.
- **No overlay on a face.** Chips, floating notes and captions must never sit on a face. Check automatically: full-page shots with overlays hidden + OpenCV YuNet face detection, intersected with overlay rects, at 360/390/768/1024/1440. On phones, move floats/captions below the photo and arch chips down to body level.

## "Optimize the mobile version" passes

Shoot every page at 390x844 with real wheel scrolling (viewport chunks, 8 per montage) and fix in
this order:

- **Form first on booking/ad pages.** On phones the booking card follows the headline and lede
  directly; cost bars, ticks, photo and contact details go after it. Do it without moving markup:
  the grid becomes `display:flex; flex-direction:column`, the copy column `display:contents`, and
  `order` places the card. Re-set `align-self:flex-start` on pills/chips that were `justify-items:start`.
- **Wide tables become one card per row** (`thead` hidden, `td::before{content:attr(data-label)}`);
  emit `data-label` at build time. No sideways-scrolling tables.
- **Long lists collapse:** show the first 5 items with a `+N more` button (`aria-expanded`), only
  below the phone breakpoint.
- **Footer:** link columns side by side (`1fr 1fr`), brand and contact spanning both.
- Then rerun the face check (overlays moved by these rules often land on faces at new widths).

## Text or credit changes across the site

A name, phone number or credit line lives in more places than the page: grep the whole build
(`src/`, `site/` incl. hand-written pages like a brand kit, kit READMEs, `PITCH.md`) excluding
`lab/`, `research/`, `dist/`, then rebuild and grep `dist/` and the live HTML to prove zero hits.
Internal notes (briefs, plans) keep the real author. Zipped hand-offs need the file replaced at
its original path inside the archive: `cd kit && zip ../bundle.zip README.md` (running
`zip bundle.zip kit/README.md` from the parent adds a second copy under `kit/`); check with
`unzip -l`.

## Pitfalls

- An accent underline drawn with `::after` on a `white-space: nowrap` span overflows phones; draw it as a background image with `box-decoration-break: clone` so it wraps.
- A white card inside a dark section inherits white text: set `color` on the card.
- `.parent span { font-size }` also hits spans nested inside the big number; scope with `>`.
- `grid-template-columns: 1fr` is `minmax(auto, 1fr)`: a nowrap child forces page overflow. Use `minmax(0, 1fr)`.
- Never reveal-gate above-the-fold copy or the hero photo (`data-reveal` starts at opacity 0, so LCP waits for the observer). Use a CSS load-in that starts at `opacity:.01`.
- Re-trim cut-outs from the alpha in numpy (bbox of `alpha>6` plus a few px, keep the bottom edge); ImageMagick `-channel A -threshold ... -trim` on these files cropped a portrait down one side.
- After replacing an image under the same filename, restart the local static server and confirm `currentSrc`/`naturalWidth` in the page: the dev server kept serving the old file and the QA shots looked broken.
- Reserve the height of JS-rendered widgets (`[data-booking]:empty{min-height:...}`) or they cause layout shift on load.

- Lab scripts often hardcode `localhost:<port>`; to test dist, serve dist on that port rather than
  passing a `--url` flag the script ignores.
- Never `pkill -f '<server command>'` from the terminal tool: the pattern matches the tool's own
  shell and kills the call. Kill by PID from `ss -ltnp`; start servers with the terminal tool's
  `background=true`, not `&` or nohup.
