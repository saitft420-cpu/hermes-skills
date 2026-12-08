---
name: job-search-portfolio
description: Use when building a job portfolio or spec samples.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [career, portfolio, job-search, case-study, landing-page]
    related_skills: [resume-builder, ai-filter, claude-design, here-now]
---

# Job-search proof portfolio

The resume wins attention. The portfolio backs up its claims before the interview: 2–3 case studies with real numbers, screenshots and short Looms, linked from the PDF resume. Companion to the `resume-builder` skill, which owns the career record and the resume itself. Builds a proof site from the verified career record, with draft proof slots and an honesty gate.

## When to Use

- The user asks for a portfolio, a portfolio site, case-study pages, or a personal landing page for a job search.
- The user wants proof (screenshots, Looms, numbers) to link from a resume or an application.

## Always-on rules

- **The source of truth is the career record** (in sai-pms: `knowledge/biography/career-record.md`, tagged 🟢/🟡/🔴). Never put a 🔴 claim on the page.
- **New fact? Record it first, then cascade it.** Write it to the career record with the date it was confirmed. Then regenerate `outputs/resume-master.md`, lint it, re-render the PDF, and rebuild the site, so the site and the downloadable resume never disagree.
- **No invented causes or color in case studies.** Persuasive copy tempts lines like "so they came to the call already interested", "from the same list" or "every point was a lost meeting". Each one is an unverified claim. Keep only what the record states and its arithmetic consequences.
- **Credit a result only to the practice the record ties it to.** Practices that ran alongside it (e.g. deliverability checks next to multi-address sending) are described as part of the setup, not as the cause.
- **Write shared or team-closed outcomes as "led to" or "helped"**, never as the user's own close.
- **AI-assisted side projects are optional and framed honestly:** what the user directed, wrote, voiced or selected. The user has to be able to walk through every claim in an interview.
- **Ask before publishing.** A public URL exposes contact details. Leave the phone number off public pages by default; email plus the resume PDF is enough.

## Procedure

1. **Gather everything at once.** In sai-pms, read: the career record, `outputs/resume-master.md` and its variants, `outputs/about-you.md`, `research/2026-09-26-remote-outreach-job-search.md` (§5), and Sai's own plan in `04-resources/reference/update-portfolio-site.md`: one case-study page per job, with screenshots and a walkthrough video, hyperlinked from the PDF. Also read `04-resources/research/research-resume-portfolio-strategy-2026.md`, but it was written for Christian's founder positioning. Take only its general findings from it: 2–4 case studies, Problem → Approach → Result with a hard number, 2–3 minute Loom, no dead links, text hyperlinks rather than a QR code.
2. **Show a short summary of what you have, then ask ONE clarify call:**
   - the lane (outreach/appointment setting, EA/VA, content/AI creative, mixed), which drives the headline and the case-study order;
   - the format (hosted single page, Notion, both);
   - which proof assets still exist (screenshots, article links, account access);
   - the open gaps the career record lists.
3. **Record the answers** (rule above). If a newly confirmed date overlaps other roles, ask whether they belonged to the same owner or ran part-time, because recruiters read unexplained overlaps as a red flag. Concurrent roles for one owner go under ONE employer heading with the overall span, each role a sub-line with its own dates. Sai's Novum, joingenius and AI content studio roles all belong to Burkhard Berger, Jun 2022 – Mar 2026. Apply it in both resumes, the site's timeline and the career record. When the most recent end date changes, re-order Experience by end date. Back up a resume before restructuring it (`scratchpads/*.bak-*.md`) and re-check `pdfinfo … | grep Pages` is 1.
4. **Build** `outputs/portfolio/index.html` and copy the PDF to `outputs/portfolio/assets/`.
   - Follow the `claude-design` process. This is a Decide/Learn surface, so a hero is correct.
   - Sections, in order: hero with the strongest verified number, a small strip of real figures, 2–3 case studies (problem / what I changed / result), compact experience timeline, toolkit (confirmed tools only), contact (mailto plus a resume download).
   - The existing `outputs/portfolio/index.html` is the reference build: editorial paper/ink palette, green accent, Instrument Serif + IBM Plex, a left rail of section numbers, responsive at 820px. Extend it rather than starting over.
5. **Add proof slots.** Wherever a screenshot or Loom belongs, put a `.proof` box that is visible only while `<body class="draft">`, labelled with exactly what goes there and what to blur. Keep two files: `index.draft.html` (class on, slots visible) and `index.html` (class removed, the live page). Apply every content edit to both. Recopy `outputs/pdf/resume-master.pdf` into `assets/` after every resume re-render.
   - Contact block: email, LinkedIn (`rel="me"`), and the hours line. Sai's hours: starts 10–11 pm PHT = 9–10 am ET during EST, 10–11 am during EDT. Phrase it as "US Eastern hours, 9–10 am ET start".
6. **Lint** with `python3 scripts/ai_slop_lint.py outputs/portfolio/index.html`, with `<meta name="job" content="persuade">` in the head. Two hints are acceptable on a first-person case-study page; state why when leaving them:
   - `persuade/pronouns`, because the 2:1 you/I ratio can't be reached without padding;
   - `persuade/first-line`, which fires on the `<title>` label.
7. **Verify visually** with headless Chromium at desktop (1440 wide) and phone (390 wide) sizes, then inspect crops of the hero and lower sections:
   `chromium --headless=new --disable-gpu --hide-scrollbars --window-size=1440,4200 --screenshot=$TMPDIR/pf-desktop.png file://$PWD/index.html`
   A Georgia fallback on headings means the screenshot fired before Google Fonts loaded. It isn't a bug.
8. **Publish only after the user says yes** (here.now skill). Copy only `index.html` + `assets/` into `outputs/portfolio-publish/` (never the draft) and publish from there. Then `curl -w '%{http_code}'` the page and the PDF, and grep the live HTML for the changed text.

## here.now: claim, key, updates

- An anonymous publish expires in 24h. Give the claim URL byte-for-byte and the expiry converted to PHT.
- Once claimed, anonymous `--slug` updates return `Unauthorized`, because ownership moved to the account. A correct claim link showing "invalid or already used" means the same thing: it's already claimed, so have the user check the dashboard before republishing under a new slug.
- Updating a claimed site needs the account API key in `~/.herenow/credentials`; check it with `test -s` before trying. Get it without a verification code passing through chat: call `POST https://here.now/api/auth/agent/request-code` with `{"email":…}`, then have the user run `scripts/herenow-login.sh`, which reads the code at a terminal prompt, POSTs `verify-code`, and writes `.apiKey` (chmod 600) without printing it. If the user pastes the code into chat anyway, don't use it. Point them back to the script. The code expires in about 15 minutes, so give the deadline in PHT.

## Spec-work samples for one company's job post

When Sai applies to a specific company ("make samples that impress them for this role"), the portfolio is spec work built on that company's own material. Procedure:

1. **Research the company** with `website-brand-research`: sitemap, services, mission/values in their words, case-study numbers, brand colours and font from the live CSS, their content channels and how they perform (`yt-dlp --flat-playlist --print '%(title)s | %(view_count)s'`). Write a brief to `research/<date>-<company>-brief.md`. Note site inconsistencies (conflicting numbers, typos) for the interview, never to lead the pitch with.
2. **Decode the job post** into ranked asks, and map every sample to a responsibility line **in the post's own wording**. Those words become the chapter chips on the reel and the section titles on the site.
3. **Choose sources.** Use the company's own public material (framework, case study, podcast episode) for spec pieces credited "Spec sample by <applicant> · not affiliated with <company>". Client-facing ads and brand work go to a **fictional client** by default: web-search the name in quotes first, and put "Fictional client · portfolio sample" on every asset. Name and contacts come from the applicant's own resume master: Sai's is `sai-pms/outputs/resume-master.md` ("Saifollah Matuan", not "Sai"); Christian Vincent Cabaluna's is in `~/Projects/personal-meta-system` (`archive/outputs/resume-master-v1.md` header, cover letters in `outputs/christian/`). The applicant can change after the set is built, so put the credit name, email and LinkedIn in ONE shared constants file (`shared/applicant.json`) that every lane's generator reads, and tell builders never to type them into compositions. Otherwise a name change means grepping dozens of compositions and re-rendering every piece by hand.
   - **Changing the applicant on a finished set:** write a root `BRIEF-rename.md` (old → new table for the name, email and LinkedIn; no applicant phone; a shorter form such as "Christian V. Cabaluna" only where the full credit line can't stay on its existing lines at the minimum type size, e.g. 320×50 banners or 1080-wide stills with an 80 px margin, each such file listed in VERIFY). Take the new contact lines from the new applicant's own resume files, never pair the new name with the old applicant's email or LinkedIn. Ask whether earlier rounds change too, and don't rewrite the stored user profile on the assumption that the applicant is now the user. First update the root DECISIONS/BRIEF/scripts, backing them up to `_pre-rename/`. Then run one rename session per lane, pitch last because it re-copies media and rebuilds the reel's inspector images. Each session fixes the source, re-renders only the current finals under the same filenames (old copies to `renders/_superseded/pre-rename/`), and checks each credit frame for overflow and minimum type sizes, because the longer name is where layouts break. It confirms loudness and duration are unchanged and checks the PDFs with pdftotext, then ends on `RENAME DONE`. Earlier rounds keep the old name unless the user asks; say so.
   - **When Sai asks for a real competitor of the company's client** ("find a competitor for this client and make content for them"): let the company pick it for you. Search its own podcast/blog transcripts for "competitor" (`web_search '"<podcast>" <client> "closest competitor"'`); an agency that names its flagship client's rivals on air gives you both the target and the pitch hook to quote on the presentation page. Of the named rivals, take the one with the bigger content gap (no own YouTube, tiny social counts: `yt-dlp "ytsearch15:<firm>"`, follower counts from search snippets) and the more distinctive written voice, so the samples visibly fill a hole.
   - Real-firm spec rules: credit line "Spec sample by <applicant> · not affiliated with <firm> or <company>" on every asset, small and never in the hook; use the firm's real logo files (transparent PNGs extracted from their raster) and never retype or alter the letterforms; real reviews only verbatim from the firm's own site (attorney bio pages often have none; look for a "Verified Google Reviews" widget on the process/how-to pages, and save them to `research/reviews-public.md` as a table: name as shown, stars, verbatim text, use?). Drop any review that names staff no longer listed on the site, and leave out the outcome lines in a review ("got more than a fair result"). Review cards carry "Individual experience", and reviews never go in ads; never their attorney headshots; any unsourced or self-contradicting number on their site is banned on screen and goes to the interview notes instead. Ad/legal assets add "Attorney advertising" / "General information, not legal advice".
   - Brand work for a real firm is framed as a **refresh, not a rebrand**. The wordmark, its device and the core colours stay in every direction, and only usage, layout, motifs and imagery change. Show competitors as generic wireframe tiles labelled "Competitor A/B/C", never real names or logos. A free stand-in for a licensed font is labelled as one ("Jost (OFL) shown as a stand-in for Futura PT").
   - Add a short **content audit + first-30-days plan** (`scripts/STRATEGY.md`, rendered as a section of the presentation page). It needs a comparison table (target firm vs the agency's client vs the other named rival: AI-search figures quoted from the agency's own source, own YouTube, social follower counts, offices), what the firm already has, the gap, a week-by-week make/publish/measure table, test read rules, and a "if X wins, next month I'd make" table. That shows the post's "use performance data to decide what to make next" without inventing results.
   - Keep the creative authentic, not meta: inside each asset it must read as a real client deliverable (no portfolio framing beyond the credit line); the "why this firm" story lives only on the presentation page.
4. **Lock scripts with a claims table** (one row per spoken or on-screen claim with its source quote). Legal or regulatory facts are sourced from statutes or court pages and cited on the asset, with a "general information, not legal advice" line.
   - Give each legal row a **short-form column**: the exact words allowed on a chip, label, card list or ruler, with the statute's qualifier kept ("non-emergency health care", not "health care"; "can't be final before day 120" only if the statute has no exception). Designers shorten copy to fit, and the shortened version is where the qualifier drops out. Critics found exactly these overstatements on cards and rulers after the voiced script was already correct. Tell builders to take label text only from that column.
5. **Ask in one clarify round** about voice (ElevenLabs vs free Edge TTS), music (catalog vs synthesized) and whether Sai will record a human voice; he has picked free voices, synthesized music and "edit their real episode audio" before, so offer those as the alternative, not the default recommendation.
6. **Use the teammate bots before locking anything they'd improve.** Before voicing, send the scripts to `@script-expert` (hook strength, spoken rhythm, runtime at ~160 wpm, AI-sounding lines; constraints: no new claims) and stylescape directions to `@brand-manager`; ask for a before/after table and no file edits, then apply the rows yourself. Their runtime counts catch spots that won't fit 30 s before a take is wasted. Replies arrive as a process completion whose output is truncated in the notification: read the full reply with `process_manage log <process_id>`.
7. **Build** through `delegated-video-builds` ("a set of separate deliverables": one lane per job-post line, then a showreel + site integrator). Round-3 template with a real client: `~/Videos/rocket-clicks-portfolio/round3/` (`DECISIONS.md`, `BRIEF-common.md`, `BRIEF-<piece>.md`, `run-round3.sh <pieces…>`, `run-queue.sh`, `scripts/make_vo3.py`).
8. **Review every file yourself** before reporting, and say plainly that nobody has listened at speed. When Sai leaves the run unattended ("continue without me"), review each lane as its marker lands and accept or send it back piece by piece, keeping a root `LEAD-REVIEW.md` with one `<PIECE> ACCEPTED` line naming its final versions. The integrator packages from that list (method: `delegated-video-builds` → `references/lead-review-loop.md`).

**Portfolio showreel (Sai's standing spec):**
- **No name/role title card and no name on the end card.** The reel opens straight on the work, and the end card carries only the contact lines (email, LinkedIn), the skill index and the spec-work disclaimer. Sai had both name treatments removed. Keep cold opens to a few seconds.
- **One chapter per job-post responsibility, same rhythm every time:**
  1. A kinetic skill card in the post's wording.
  2. The finished work full frame, no collages of small cards.
  3. An on-beat zoom (≥ 3× scale) into a consistent "HOW IT'S MADE" inspector layer showing 2–3 real project artifacts (script line highlighted to the VO, storyboard panel, generator code, the EDL waveform, the brief board, the test matrix); never mock-ups.
  4. A pull-out back to the finished piece, then a varied transition into the next chapter.
  
  Sai called the earlier version (an identical outlined-numeral opener six times, plus collages) a mess.
- **Music:** one continuous track (≈ 124 bpm) that never stops, including under the inspector. Sidechain-duck it −10 to −12 dB under any sound-up with the drums still audible, and add a filter sweep down on each zoom-in and back up on the pull-out. Compute every time from a `grid.py` (bars/beats) and put scene changes on bar lines.
- **Brief:** `~/Videos/rocket-clicks-portfolio/round2/BRIEF-reel3.md` (build + fresh critic run serially, `run-reel3.sh`). Round-3 integrator build with a real client (generator, audio, site, PDF, delivery index): `~/Videos/rocket-clicks-portfolio/round3/pieces/pitch/` (`build/*.py`, `work/verify_grid.py`, `work/delivery_index.py`).
- **Verify the grid on the mix, not only the music stem.** Run `librosa.onset.onset_detect` on the final mix and check there is an onset within ~50 ms after every scene-change bar line. A transition whoosh that peaks before the bar line masks the hit, and the detector (and the ear) then put the cut early. The fix is a swell that ends *on* the bar line, a tick + thud on the line, and a ~55 ms −9 dB breath in the music bed just before it.
- **Inspector windows that crop a document** fade into the document's own edge colour (sample the PNG border) on every cut side; a hard edge through words reads as a layout accident. Labels from the work layer must leave before the zoom, or they collide with the inspector HUD.
- **Integrator page/PDF:** generate them from a manifest that picks the newest `-vN` of each final file (skip `_superseded/`, `draft/`, `-v4tc`-style interims), so a late lead fix is picked up by re-running. Pre-process markdown before python-markdown: insert a blank line before a list that follows a paragraph line, or the list renders inline. Don't name a build module `site.py` (it shadows Python's stdlib `site`). For a fixed-page PDF, size each image row in mm (same height, row width ≤ the column) instead of flex rows, which overflow into the text column.
- **Integrator page checks (yours, after its DONE):** screenshot at 1440 and 390 and read a full-res crop of the opening note line by line. Display serifs such as Timeless collapse a straight apostrophe into the I at body size ("I'd" renders "Id"), so write web copy with typographic apostrophes (`&rsquo;`), and in the crop check every contraction after a capital I. `cmp` each media file the page embeds that a late lead fix touched (deck PDF, re-shot stylescape, vN+1 spot) against the lane's final file. The integrator can only write inside `pieces/pitch/`, so copy its `DELIVERY.md` to the round root yourself, and copy it again after the critic edits it.

## Report

What's on the page, what proof slots remain to fill, any flagged fact (date overlaps, omitted contact info), files changed in the career record and resume, and the publish options.
