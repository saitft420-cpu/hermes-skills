---
name: client-marketing-plan
description: Use when planning a client's ads, SEO, social or funnel.
version: 1.0.0
author: hermes
license: MIT
metadata:
  hermes:
    tags: [marketing, google-ads, local-seo, social, gohighlevel, orchestration]
    related_skills: [google-ads-keyword-research, website-brand-research, ai-filter, here-now, grounded-citations]
---

# Client digital marketing plan (multi-channel, orchestrated)

Sai hands over a channel plan for a client (Google Ads, local SEO, social posts + ads, booking form, CRM drop-off
follow-up) and says "orchestrate". The deliverable is one researched, cited plan file per channel in the client's
project folder, plus one combined page he can read and share.

## When to Use
- Sai pastes a multi-channel marketing plan for a client (paid search, local SEO, social, lead magnet, CRM
  follow-up) and asks to orchestrate, research or build it out.
- Any single channel of that plan, done to the same standard (then run only that workstream).
- A client (often via a forwarded WhatsApp voice note; transcribe it with skill `voice-note-transcription`) asks
  for a lead-gen strategy across several brands, plus networking, podcasts and personal branding. Split for that
  case: [references/workstreams.md](references/workstreams.md) section 6.
- "Take it from there" on a client brief means: identify the ask, research, and dispatch the workstreams; don't
  stop at a summary.

## Procedure
1. **Find the client's existing work first.** Search `~/Projects/*<client>*` (and sai-pms) for BRIEF.md, a brand
   brief, README and site data files (rate tables, booking config). Every child gets these paths; they hold the
   NAP, claims, offer and known site bugs, so children don't re-research them.
   **Inventory what's already delivered per brand** before planning: sibling project folders
   (`~/Projects/<brand>-demo`, their README/PITCH for live here.now URLs), brand kits, voice/tone docs. Ask Sai
   which brands got which work if it isn't clear (e.g. "websites for two, brand kit + voice only for two").
   Then locate each claimed artifact (this laptop, Christian's Mac, `session_search`) before writing it into the
   owner's doc as done; if one can't be found, ask Sai first, because the plan otherwise tells the owner work
   exists that was never made. Write
   it into SHARED-CONTEXT.md as a "delivered so far" block, because children research the client's *live* sites
   and will otherwise prescribe "fix the website" for a site Sai already rebuilt.
2. **Fan out one subagent per workstream** (`delegate_task`, background). Typical split, one file each in
   `<project>/marketing/`: `01-google-ads-keywords.md` + `.csv`, `02-local-seo.md`, `03-form-and-<crm>-dropoffs.md`,
   `04-social-platform-choice.md`, `05-content-ads-email.md`. Brief templates and what each must contain:
   [references/workstreams.md](references/workstreams.md). Keyword method: skill `google-ads-keyword-research`.
   **Pin down every brand before dispatching.** Owner requests name brands loosely and transcripts mishear them.
   Resolve each one by web search: the owner's LinkedIn experience list, ABN Lookup (abr.business.gov.au), sector
   registers (e.g. NDIS Commission provider register), and the contact email on the site (`<owner>@brand.com.au`
   proves ownership). Map a misheard name to the real brand, flag it, and flag look-alike entities you can't tie
   to the owner instead of assuming.
3. **Write the shared block once to `<project>/marketing/<plan>/SHARED-CONTEXT.md`** and have each child read it
   first, instead of pasting it into every context. It holds: the request (transcript/paraphrase), who the client
   is, each brand with verified facts and URLs, existing-file paths, and these rules:
   - Every number gets a source URL or is labelled `estimate` with the method; never invent CPC, volume, reach.
   - Logged-out / blocked pages: say what couldn't be seen; don't guess.
   - Spec-only children must not edit the site code.
   - Client-facing copy in the client's English (e.g. Australian), no AI-writing tells (Sai's ai-filter bar).
   - Sign client-facing docs with the name Sai works under for that client (check memory), never assume "Sai".
   - Regulated sectors (NDIS, health, finance): cite the advertising, inducement, testimonial and privacy rules.
   - Practical: who does what, how often, which tools, cost in time and local currency, for the client's real team.
   - Final answer = file path + a short summary + anything that changes Sai's plan + what the owner must confirm.
4. **Verify before reporting** (child summaries are self-reports): files exist and sizes are sane, CSV row count and
   status split match the claim, count source links per file, recompute one or two budget figures, run
   `python3 ~/Projects/sai-pms/scripts/ai_slop_lint.py <project>/marketing/*.md`.
5. **Report** in this order: findings that change the plan (platform limits, budget reality, audience mismatch),
   then the owner-must-confirm list (NAP/ABN conflicts, claim figures, legal employer), then file paths. Keep it
   to the decisions; the files hold the depth.
6. **Make it easy to read.** Sai asks how to view it: build one HTML page (sidebar nav per plan, filterable CSV
   table, prints clean) with [scripts/build_viewer.py](scripts/build_viewer.py):
   copy it to `<project>/marketing/src/`, run `uv run --with markdown python src/build_viewer.py` from
   `<project>/marketing`, `xdg-open marketing-plan.html` (background), and deliver it with `MEDIA:`. Mention the
   rebuild command, and offer a here.now link for sharing with the client.
7. **Owner-facing summary (`00-master-plan.md`) is short and scannable**: Sai isn't a marketing specialist and the
   owner reads it, so a long plan overwhelms both. Target ~1,300 words: "In 30 seconds" bullets, a "What's already
   done" table (brand | done so far | still to do, with links to built sites), one plan-on-a-page table (brand |
   who sends leads | 3 moves | target), then short sections (personal brand, fix-first list, owner's week in
   minutes, 90 days, budget, max 5 questions this week). Plain language, no case names or sector shorthand; keep
   the long version in `archive/` and the detail files linked at the bottom. Rebuild both outputs after any edit:
   `src/build_summary.py` (plan-for-<owner>.html/.docx) and `src/build.py` (full combined plan), then check the
   change appears in both.

## Pitfalls
- Brand names from a voice note or transcript are guesses until checked: look up the owner's ABN (abr.business.gov.au)
  business-name list before briefing children. "True Core Supports" turned out to be "TrueCourse Support" on the same
  ABN, not the similar-sounding brand assumed, and one child had to be re-run.
- pypandoc docx builds: use `format="markdown-tex_math_dollars+..."`, or two `A$` amounts on one line render as TeX math.
- Write helper scripts with `write_file`, not a bash heredoc chained with `&`: the terminal rejects foreground `&`
  and the heredoc never runs.
- Contradictory public details (several addresses/phones, an ABN registered to a different entity) block local SEO
  and ads alike; surface them at the top of the report, not buried in one file.
- Two brands of one owner selling the same service in the same area compete for the same referrals; make the
  split (by service, region, or merge) an explicit owner decision in the plan.
- When Sai corrects what was delivered for a brand, fix every place it echoes: the 30-second bullets, the brand's
  "3 moves" row, the fix-first list, the 90-day row, and SHARED-CONTEXT.md, not just the one sentence.
- Ads plan landing pages: map each ad campaign to one page and keep that table current when role pages are
  built (skill `client-site-redesign-pitch`, its ad-landing-pages reference); one page per campaign, not per role.
