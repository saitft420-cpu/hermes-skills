# Researching a company to win a job there

Use when Sai gives a company URL plus a job post and wants a portfolio or spec piece that gets him hired. The
brief is the usual brand research (SKILL.md) plus four extra parts: the job decoded, their content performance,
Sai's fit, and the spec-piece plan. Position Sai as the expert for the role, but every claim about him has to be
true.

## Extra steps
1. **Read the full job post from source.** Rippling, Lever, Greenhouse and similar pages fetch fine with curl +
   browser UA through the same text script. The attached summary is often trimmed (`...`). Pull pay range,
   schedule and timezone, reporting line, required vs preferred tools, and the company values block, which often
   appears only there.
2. **Decode the post by the proof it demands.** Rank the responsibilities by how much evidence they ask for
   ("examples of work you changed based on results", "ideally with performance results") over plain duty lists. The
   top-ranked asks decide what the spec piece must show. Convert the schedule to PH time (US Central 8–5 ≈ 9PM–6AM
   PH) and state it; it is a real decision point for Sai.
3. **Find mission, vision and values everywhere.** Careers page, case-study footers, LinkedIn/Instagram bio, job
   post. They are often worded differently in each place; quote each with its source and say plainly when no
   vision statement exists, rather than writing one for them.
4. **Measure their current content, because that is the gap the hire fills.** For YouTube channels found in the
   footer or via search:
   ```bash
   yt-dlp --flat-playlist --playlist-end 15 --print "%(title)s | %(view_count)s | %(duration)s" "https://www.youtube.com/@<handle>/videos"
   yt-dlp --flat-playlist --playlist-end 8 --print "%(title)s | %(view_count)s" "https://www.youtube.com/@<handle>/shorts"
   ```
   Pull follower counts for Instagram/Facebook/LinkedIn from search snippets. Grab 3–5 thumbnails
   (`https://i.ytimg.com/vi/<id>/hqdefault.jpg`), stitch them side by side with PIL, and look at them once with
   vision to describe their current visual style. Make lots of content with low views and you have the pitch angle.
5. **Check Sai's real evidence** in `knowledge/biography/career-record.md` (provenance markers) before proposing
   anything. Map each top job ask to a real item; name gaps (required tools, years) honestly in the brief with how
   to handle them, and lead with the item that matches the strongest proof ask.

## Spec-piece plan (end of the brief)
- Strongest move: do the job on their own public material (their framework, case-study data, a podcast episode)
  in their palette and type, so they see the output before hiring.
- Label every piece "spec / unsolicited sample, not affiliated with <company>". For client-style ad work, invent a
  fictional client so it never reads as claimed work for a real firm, unless Sai asks for a real competitor of the
  company's client; then follow `job-search-portfolio` step 3 (let the company's own podcast/blog name the rival).
- Match pieces to the ranked asks: one process/explainer motion piece, one data-viz piece from a case study, one
  repurposing set with hook variants plus a one-page test plan (hypothesis, metric, what to make next per
  outcome), optional ad set across aspect ratios.
- Fact-check and cite any regulated-topic content (legal, health); the post usually asks for accuracy review of
  AI output, so show it.

## Building the pieces (when Sai says go)
- Credit every piece with his full name ("Spec sample by Saifollah Matuan"), and take contact lines for the reel's
  end card from `outputs/resume-master.md`, so nothing ships with a placeholder.
- Web-search the fictional client's name ("<Name> Family Law") before using it; common names (Larkspur,
  Lakeshore, Northpoint) belong to real firms.
- Legal facts for ad copy and carousels: when the state legislature site blocks curl/extract, cite a county court
  or state court self-help page that states the rule, plus the statute number. Narrow absolutes the statute
  qualifies ("50/50 split… most gifts and inheritances are the exception").
  - When `docs.legis.wisconsin.gov`-style pages time out under curl, `web_search` with the statute's exact quoted
    wording returns the subsection text in the snippet (e.g. `"767.41(2)(am)" "presume that joint legal custody"`);
    that is enough to quote and cite. Cross-check against the client's own page that cites the same section.
- Agency sites built on Elementor: the designer's palette is in the custom-id globals (`--e-global-color-<hex id>`)
  and the type in `--e-global-typography-*-font-family`; a licensed display face (Futura PT) gets a free stand-in
  (Jost) named as such on the assets, while a font the site serves itself can be downloaded for spec stills.
- Repurposing their podcast: download with `yt-dlp`, transcribe with word timings, and pick the hook and body
  spans from the transcript. Episodes carry burned-in panels and captions, so brief the builder to crop only faces
  and redraw their graphics natively for 9:16; keep confidential names (anonymised firms, bleeped staff) out of
  captions. Keep the body identical across hook variants so the test measures only the hook.
- Build mechanics (one builder per piece, then a showreel + one-page site integrator): `delegated-video-builds`.

## Keep out of the pitch
- Employee-review scores (Glassdoor) and site bugs go in the brief as internal context, marked "don't lead with".
  They help Sai prepare interview questions; opening with them reads as criticism.
- End the chat summary by asking which pieces to build; don't start production in the research turn.
