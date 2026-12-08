---
name: career-portfolio
description: Use when building or updating a job-search portfolio site.
version: 1.0.0
author: Hermes
license: MIT
metadata:
  hermes:
    tags: [career, portfolio, job-search, case-study, here-now]
    related_skills: [resume-builder, ai-filter, here-now, claude-design]
---

# Career portfolio (proof site that backs the resume)

The resume wins attention and the portfolio backs up its claims. Remote outreach clients hire on proof: numbers, screenshots, and a short Loom. This skill builds a one-page case-study site from Sai's verified career record, keeps it in sync with the resumes, and publishes it.

Paths (repo `~/Projects/sai-pms`): source of truth `knowledge/biography/career-record.md` (🟢/🟡/🔴). Resumes are `outputs/resume-*.md`, rendered to `outputs/pdf/` by `uv run --with pypandoc_binary python scripts/resume_pdf.py <md>`. Site files go in `outputs/portfolio/` (`index.html`, `index.draft.html`, `assets/`) and the publish copy in `outputs/portfolio-publish/`. Load `resume-builder` for resume craft and `ai-filter` for the copy check.

## When to Use

Use it when Sai asks for a portfolio, a case-study page, or a proof site for job applications. Also use it after any change to the career record or resumes that the live site must reflect.

## Procedure

1. **Gather first.** Read the career record, the master resume, the job-search research, and Sai's own portfolio notes (`04-resources/reference/update-portfolio-site.md`). His thesis: one case study per experience, with screenshots and a walkthrough video, linked from the PDF. Open with a short summary of what is on file, then ask.
2. **Ask everything in one clarify call:** the target lane (it sets the headline and case-study order), the format, which proof he still has, and the gap facts (LinkedIn, work hours, end dates, meeting counts). Write every answer into `career-record.md` before building anything.
3. **Reconcile dates.** If roles overlap, ask whether they were concurrent work for one owner. If they were, group them under one employer heading with the overall span and list the sub-roles with their own dates, on the resumes and the site. Separate overlapping jobs read as a red flag.
4. **State hours in the client's time zone**, e.g. "9–10 am ET start (10–11 pm PHT)". Convert with `TZ=America/New_York date -d '<date> 22:00 +0800'`; the ET time shifts an hour with US daylight saving.
5. **Build the page.** It is a Decide/Learn surface: left-aligned editorial layout with no indigo, Inter, or feature-tile grid.
   - A hero headline built on the single strongest number, then a one-line offer to "you" and two buttons: Email me, Download resume (PDF).
   - A small ledger strip of 3–4 real figures with labels.
   - 2–4 case studies laid out as Problem / What I changed / Result. Tools go inline, and any visual (such as before/after bars) uses only real data.
   - An experience list, a toolkit, and a footer with email, LinkedIn, and hours.
   - Leave the phone number off the public page.
6. **Draft slots.** Dashed `.proof` boxes name each missing screenshot or Loom, and show only while `<body class="draft">` is set. Keep `index.draft.html` with the slots; the published `index.html` has none, because a live page must have no dead links or empty placeholders.
7. **Provenance pass.** Persuasive copy slips in causes the record doesn't support ("so they came in already interested", "from the same lead list"); delete any such clause. If someone else closed the sale, write "meetings that led to N clients". AI-built side projects need honest framing (what he directed, wrote, or picked) or should be left out.
8. **Lint.** Put `<meta name="job" content="persuade">` in the page, then run `python3 scripts/ai_slop_lint.py outputs/portfolio/index.html`. Three hints are acceptable on this page: `persuade/pronouns` (first-person case studies can't reach a 2:1 you-to-I ratio), `persuade/first-line` (it fires on the `<title>`), and `persuade/words` on an experience row. Fix anything else. Re-lint and re-render the resumes after any change; each must stay one page (`pdfinfo ... | grep Pages`).
9. **Visual check.** Run `chromium --headless=new --disable-gpu --hide-scrollbars --window-size=1440,5200 --screenshot=$TMPDIR/pf.png file://<abs>/index.html` and again at 390 px wide, then inspect with vision and crop to sections. A serif shown in its fallback font in a headless shot is load timing, not a bug.
10. **Sync.** After any resume change, copy the new PDF into `portfolio/assets/` and `portfolio-publish/assets/` and republish, so the site and the PDF never disagree. Back up a resume to `scratchpads/` before restructuring it.

## Publishing on here.now

- **First publish:** copy `index.html` and `assets/` into `outputs/portfolio-publish/`, then run `bash .claude/skills/here-now/scripts/publish.sh . --client hermes` there. The site is anonymous: live for 24 hours, with a one-time claim URL. Give Sai the claim URL and the expiry in PHT. He claims it by signing in himself, so no sign-in code goes through chat.
- **Verify it's live:** `curl -s -o /dev/null -w '%{http_code}' <url>` returns 200, the PDF serves as `application/pdf`, and a grep for one new string finds it.
- **Updates after the claim:** once claimed, anonymous `--slug` updates return `Unauthorized`. Sai creates an API key in the here.now dashboard and saves it himself with `mkdir -p ~/.herenow && read -rs -p "here.now API key: " k && echo "$k" > ~/.herenow/credentials && chmod 600 ~/.herenow/credentials`. Then run `publish.sh . --slug <slug>`.
