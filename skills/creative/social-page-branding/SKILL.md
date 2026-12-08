---
name: social-page-branding
description: "Use when branding a social page: avatar, cover, posts."
version: 1.0.0
author: hermes-curator
license: MIT
metadata:
  hermes:
    tags: [branding, facebook, social-media, templates, brand-kit]
    related_skills: [logo-design, filipino-explainer-video]
---

# Social page branding (Facebook/IG page kits)

For a new page's look: brand directions, logo masters, profile picture, cover photo, post/carousel/reel templates,
brand guide. For the logo craft itself (concepts, SVG construction, testing) also follow `logo-design`.

## When to Use
- The user is starting or rebranding a Facebook/IG/TikTok page and wants a brand kit, ideas or samples.
- They need a profile picture, cover photo, or reusable post/carousel/reel templates on an existing kit.
- They ask for "many options to choose from" for avatars or covers.

## Procedure
1. **Directions board first** for a new brand: 3-4 directions in ONE inline HTML preview (`::preview{file=...}`),
   each with name, tagline, palette swatches, font pair, voice line, a feed-size sample post, and a
   `data-hermes-send="I pick direction X ..."` button. Fill samples with real, sourced content from the user's own
   material (fact-check tables), never lorem ipsum. If the user already makes videos/content, include one direction
   that reuses that palette and fonts and say so. Screenshot the preview yourself and fix overlaps before sending.
1b. **Video style options** (when the page posts videos and the user wants to see options): 3 directions, all on ONE
   sample story from an existing sourced script, so they compare fairly. Make one a house kit grown from the page's
   existing film, one faster to build (archival photos, documents and maps do the work), and one contrasting
   (flat kinetic type). Each gets three 1920x1080 frames (title, map/document, number) and one 1080x1920 Reel hook,
   plus a motion note and a cost note in builder days for a 7-min video, set against the posting cadence. A comparison
   table and a recommendation go in `STYLES.md`. A direction that blows the cadence (e.g. 7–9 days per film on a
   2-week rhythm) must say so; offering a long-form + Reel style split is often the best answer.
2. **Logo masters as code** (`src/build_logo.py`): outline text with fontTools + uharfbuzz from the local variable
   font so SVGs have no live text. Recipe and pitfalls in `references/build-recipes.md`.
3. **Templates**: a shared `brand.css` (colour vars, fonts, backdrop grid, pills, footer lockup) plus one editable
   HTML file per template carrying `<meta name="size" content="WxH">`, and a `render.py` that screenshots each with
   headless Chrome into `exports/social/`. The user edits text in the HTML and re-runs `render.py [prefix]`.
4. **Look at every render** (contact sheet → vision), fix overlaps/clipping, re-render the changed ones only.
5. **Guide**: `BRAND-GUIDE.md` (copy-paste page setup: name, username, category, ≤101-char bio, About; logo file
   table; colours with meaning; type; voice do/don't; template table with sizes; posting rhythm; caption and
   pinned-sources templates; hashtags) plus a one-page `brand-guide.png` and `.pdf`.
6. **Video pieces** when the page posts videos: a 3–4 s intro built from the brand mark's own motion (e.g. the cover's
   footprint trail stepping in on twos, the wordmark landing), end cards in 16:9 and 9:16, a corner logo bug, and the
   lower-third / source-tag / chapter overlays with transparency (ProRes 4444 or WebM alpha plus PNG frames). Match
   them to the video style the user picked, and check start/middle/end stills of every render.

**A launch kit is not a brand kit.** A profile picture, cover and setup copy are enough to open the page, but when
the user asks "do we have the brand kit?", list what exists against steps 2–6 (logo masters, templates, guide, video
pieces) and say plainly what's missing. Build the rest as one delegated Opus run (`hermes chat ... --query-file
BRIEF-kit.md`, skills `social-page-branding,logo-design,hyperframes`). The brief must say that the picked finals
are frozen and that the kit has to reuse their exact helpers (move them into a shared `src/brand.py`), then prove
it by re-rendering the picked options and `cmp`-ing them against `final/`. After the run, do that `cmp` yourself and
look at the kit sheet, the guide PNG and the intro stills before reporting. A sample correction card has to carry a
visible "SAMPLE" tag, because the page has published no correction yet.

## Sizes and safe zones (Facebook)
| Asset | Size | Keep important content |
|---|---|---|
| Profile picture | 1080x1080 | Inside a centred ~800 px circle (displayed round) |
| Cover photo | 1640x624 | Inside x 265-1375: phones keep only the centre ~16:9 of the height. Also keep the bottom-left corner clear, where the profile circle overlaps |
| Feed post | 1080x1350 or 1080x1080 | Source line small at the bottom |
| Reel/story cover | 1080x1920 | Between y 250 and y 1520 (platform UI covers the rest) |

## When the user asks for many options
Sai wants to choose from MANY options, not 3. For avatars/covers give 8-10 each, all on the kit's palette and type,
spread across idea types:
- avatars: kit symbol, symbol variant (e.g. symbol + magnifier), mascot built from their video characters, monogram,
  name-only, inverted/cream version, alternate-accent background, eye/lens or object metaphor;
- covers: centred lockup + tagline, timeline, question cloud, notebook/dictionary, chart, mascot crowd, big symbol,
  three-verb trio, document/archive, civic object (ballot).
Generate all from ONE `build_options.py` with shared SVG helpers (bubble, magnifier, mascot) so a fix propagates.
Deliver two contact sheets via `MEDIA:` built with Pillow:
- avatars cropped to **circles** with a 48 px thumbnail beside each (how it reads next to a comment);
- covers with **dashed lines marking the mobile crop**.
Label P01…/C01…, recommend 1-2 per sheet, suggest pairings, and invite mix-and-match.

**Pairings board (when the user says "mix and match" or wants sets to choose from):** give 5+ (about 7) lettered
sets, each rendered as a Facebook page-header mockup with one `mockups.py` (Pillow): the cover full width, the
profile circle (white ring) overlapping the cover's bottom-left edge, the page name and category beside it, and a
40 px avatar next to a sample comment. Add a one-line "feel" for each in a table, recommend one, and name a runner-up.
Check every mockup by eye: the profile circle covers the cover's bottom-left corner (roughly x < 500, bottom third
of a 1640-wide cover), so timeline labels, fingerprints or wordmarks placed there get hidden. Move the cover
content right in `build_options.py` and re-render both scripts, rather than shrinking the avatar.

## Content rules for civic/education pages
- Every fact on a template or sample is sourced and the source is printed small on the image; keep the source's hedges.
- Non-partisan: name institutions and mechanisms; never endorse or attack a politician. Say this in the guide.
- Ship a correction/clarification template; visible corrections build trust.
- State plainly that handle/name availability and trademark were not checked; flag non-Tagalog wording (e.g. Bisaya)
  for the user to verify.
- If the page name changes after a kit exists, keep palette/type/symbol, render new options with the new name, and
  offer to rename the logo files; the old name can live on as a series title.

## Educational photo posts ("Alam nyo ba?" fact cards, infographics)
When the user wants photo posts that teach on their own (reference build: `sai-pms/outputs/content/why-nations-fail/alam-nyo-ba/build.py`):
1. **Pull facts only from already-verified sources** (the series fact tables / `history-explainer-videos`
   references); re-grep the primary text (e.g. Barrows on Gutenberg, the You 2014 PDF) for any quote or number before printing it.
2. **Write for a viewer who knows nothing.** Every post is one fixed stack, in this visual-hierarchy order:
   - kicker pill (small) → **headline** (biggest; says what happened in plain words, not a bare stat like "3 ha vs 300")
   - → **visual** (most space)
   - → **"Bakit mahalaga?" takeaway** (large Fredoka line with a yellow left bar, directly under the visual)
   - → **"Ano 'yan?" glossary** (quiet dark box, small soft text) defining EVERY term on the card: encomienda, tributo, tenant, land reform, hectare ("mga 24 na basketball court"), GDP per capita ("average, hindi sahod ng karaniwang Pilipino"), and who a named person was and their year
   - → source (smallest, dim).
   Fact-only cards with undefined terms get rejected as hard to understand, and a loud cream glossary box steals focus from the headline.
3. **When posts depend on a concept (e.g. encomienda), make a standalone explainer post** (big "Ano ang X?" headline + labelled diagram) and post it first.
4. **Spread across formats, not 3 variants of one card**: big number, timeline, scale comparison (1 square vs 100),
   myth vs fact + word origin, 3-panel mascot komiks, quiz with the answer in the comments, second-person
   "Kung taga-… ka noong …" scenario, waffle, before/after and then-vs-now bars, quote card, 1,000-dot field,
   paper-vs-reality, receipt, prop illustration, pin list. Format notes, copy rules and the "give me more"
   procedure: `references/fact-photo-posts.md`.
5. **One `build.py`** holds every post's text + shared SVG helpers (pill mascot with moods/hats, magnifier, arrow)
   and renders 1080x1350 PNGs via headless Chrome; `src/*.html` is regenerated, so edits go in build.py. Layout is a
   flex column (`.col` absolute, `.vis{flex:1}`, SVG visuals with viewBox) so copy length changes don't break it,
   plus a `--dump-dom` title check that flags overflow. Footer is a key (`"bnb"`/`"tdk"`), so a brand swap is one word.
6. **Footer brand:** Sai's "Alam nyo ba?" posts carry the **Tigdukiduki** footer: the real profile logo cropped to
   its circle (`alam-nyo-ba/tigdukiduki-icon.png`, cut from `outputs/brand/tigdukiduki/final/tigdukiduki-profile-photo.png`)
   plus the "Tigdukiduki." wordmark. Use the actual logo file rather than a CSS rebuild of the mark. If unsure which
   page a post is for, render one sample with each footer side by side and let him pick.
7. **Before a big rewrite, freeze the old build and exports in `v1/`.** Then do a contact sheet → vision pass, and view
   any dense post at full size (diagrams, komiks panels and side-by-side comparisons are where SVG labels collide
   with art). Ship a `SOURCES.md` (post → claim → quote → source) plus the answer comment for quizzes.
8. **Organize exports by episode, in posting order.** Sai picks what to post by episode, so a flat folder is hard to
   navigate. Keep an `EPISODES` table in build.py (episode dir → ordered post names, asserted to cover every post)
   and write `exports/<epNN-slug>/<NN>-<sNN-name>.png`. Keep the `sNN` id in the filename so it maps to SOURCES.md.
   The concept explainer is #01 of its episode. Add a `_contact-sheet.png` per episode folder plus a `POSTING-ORDER.md`
   (episode → # → file → one-line teaches).
9. **Where it lives:** history / Why Nations Fail content (photo posts included) goes under
   `outputs/content/why-nations-fail/`, and only the brand kit stays in `outputs/brand/`. So build.py references kit
   assets through absolute `file://` URIs built from `KIT = HERE.parents[2] / "brand" / "bakit-nga-ba"`, not `../../`
   paths, which break when the folder moves.

## References
- `references/new-page-launch-planning.md`: step order for planning a brand-new page (roadmap, clarify round, brand kit, topic bank, calendar script + .ics, scripts, lint, page setup, growth, options, finals + post templates).
- `references/build-recipes.md`: wordmark outlining, Chrome render/PDF flags, font and icon-export pitfalls.
- `references/fact-photo-posts.md`: educational photo-post formats, copy rules, layout pitfalls.
- `references/character-cast.md`: code-built cartoon family/neighbour cast, background props and sample scene.

## Scene scripts from the user's memory archive (Balik Tanaw / Batang 90s)
The user logs memories as entries in `sai-pms/batang-90s/batang90s.db` (tables `entries`, `memories`, `assets`; app `app.py` on :8090) and wants scenes made from them.
1. **Read the DB with `sqlite3` first**, not the running app or old chat. Entries hold the scene in `description`; `memories` may be empty. Never edit or delete the DB (standing rule: back up first, no `rm`).
2. **Scenes are silent: no narrator, no voice-over, no spoken dialogue.** Every interaction is a short message bubble (1-6 words, Taglish, large text) over the speaker; sound is ambient only. Do not write "Voice" blocks for these.
3. **Stay inside the entry.** Mark anything you add (extra characters, endings, jokes) as an addition in a "Things to confirm" list; use only cast from `balik-tanaw/characters/` and list which props exist in the `assets` table and which are missing.
4. **Do one scene at a time** when the user names it, as a timed beat table (time, shot, action, bubble), ~35 s 9:16; script only until the user says to build (the page plan said no video first).
5. **Recover lost context** with `session_search` when the user says "our plan" and the repo does not say.
6. **When asked to "grill" on a scene, ask via one `clarify` call of at most 5 questions** (the tool rejects more); put the highest-leverage ones first: emotional point, kind of props/materials, who is present, what goes wrong, how it ends. Leave setting, regional sounds and what kids actually shouted for the next round. Then rewrite the scene file in place (version bump in the title) and list any unanswered questions plus every line you invented.
7. **Folk customs and rituals (e.g. whistling for wind before flying a kite) come only from the user.** Place them as their own beat before the action they affect, show sounds as a bubble with notes plus a soft SFX, and ask for the local name instead of inventing one.
Reference output: `balik-tanaw/09-sarangola-scene.md`.

## Page-refresh pack for an existing client page
When the user wants to "pull out" a client's kit to update their pages, gather the finals into one
`page-update-pack/` (profile, covers per platform, IG highlights, pinned post, alternates) plus `PAGE-SETUP.md`
with copy-paste fields per platform and checked character counts (FB intro 101, IG bio 150, TikTok 80, LinkedIn
tagline 120, GBP 750). Reuse copy from the client approval doc, flag anything not yet approved, and render a
`_PREVIEW.png` with the profile circle/square over each cover. Check the logo source size first: a ~100 px raster
mark looks stair-stepped on every 1080 profile. Stop-gap: pad, upscale 8x, Gaussian-blur the alpha (sigma ~1 source
px) and re-threshold, blur premultiplied colour, Lanczos down (reference: `always-first-disability/page-update-pack/_build/smooth_mark.py`); still recommend a vector redraw.

## Standing rule: finals follow the pick
When the user picks an avatar/cover option, the final is that option unchanged. Do not redesign it; flag concerns in one line and offer a separate variant.
