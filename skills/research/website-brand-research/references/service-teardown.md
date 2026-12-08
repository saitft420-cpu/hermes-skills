# Service teardown: study an agency or studio so we can run the same service ourselves

Use when the user says "analyze their service, how it works, and copy it" or "reverse engineer them, learn
everything" about an agency (video studio, design shop, content service). The deliverable is not a site rebuild: it
is how they produce, how they sell, how they get attention, what the output looks like, and the same pipeline mapped
onto our own tools.

Two depths:
- **Quick brief** ("analyze and copy it"): pages below + 3-4 portfolio samples -> one `brief.md`.
- **Full reverse-engineer** ("get all the context", "learn everything"): collect everything first, then four
  analysis lanes, then one synthesis playbook. Work in `sai-pms/04-resources/<slug>/` from the start (scratch is
  pruned).

## 1. Collect (full mode)
All context.dev calls sequential; recipes in [context-dev.md](context-dev.md).
- Site: map -> crawl to `context-dev/pages/*.md` -> sitemap diff -> scrape the gaps, including terms of service.
- Brand, styleguide, competitors JSON.
- Off-site, via web search for `"<Brand>" -site:<host>`, `"<Brand>" founder OR CEO`, `"<Brand>" review`: scrape
  Clutch, The Manifest, Trustpilot, DesignRush/GoodFirms, competitor "<Brand> alternatives" and "X vs <Brand>" pages,
  the founder's LinkedIn, old press releases. Review sites carry the facts the site hides (min project size, team
  size, legal entity and formation date, tools clients name); competitor pages list the weak spots.
- Search the founder's name + brand for guest-post author pages: usually the backlink and "Featured on" engine.
- YouTube channel, free: `yt-dlp --flat-playlist -J "https://www.youtube.com/@<handle>/videos" > channel.json`
  -> `videos.tsv` (id, duration, views, title). Pull transcripts (`--skip-download --write-auto-subs`) of their own
  educational/process videos, not just client work: those state the process in their words.

## 2. Pages to read first (both modes)
- process / how-we-work (stage names, approval gates, portal);
- FAQ (price range, timeline, revisions, payment split, rights, delivery format, rush rules);
- cost calculator or pricing (calculators often ship every price tier in the page text before you click);
- style or service pages (the product menu);
- case studies (what they claim and whether it's causation or "coincided with");
- portfolio (lengths and links to the actual work).

## 3. Study the actual output, not just the copy
```bash
for id in <ytid1> <ytid2>; do
  yt-dlp -q -f "bv*[height<=480]+ba/b[height<=480]" --write-auto-subs --sub-langs en --sub-format vtt -o "$id.%(ext)s" "https://www.youtube.com/watch?v=$id"
done
# 16-frame contact sheet per video -> load with vision_analyze
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $id.webm)
ffmpeg -loglevel error -y -i $id.webm -vf "fps=16/$d,scale=320:-1,tile=4x4" -frames:v 1 sheet_$id.jpg
# hard cuts (use metadata=print; grepping showinfo for pts_time returns 0)
ffmpeg -hide_banner -i $id.webm -vf "select='gt(scene,0.3)',metadata=print" -an -f null - 2>&1 | grep -c lavfi.scene_score
```
- yt-dlp n-challenge/impersonation warnings still leave usable low-res files; check `ls` before retrying.
- Pick samples across styles, plus any "storyboard vs animation" or process video: it shows their storyboard format.
- Words per minute: measure over the speech span (first to last caption word) as well as full runtime. End cards
  hold silent for 5-15 s, so full-runtime wpm reads 15-25 lower than the narrator's real pace.
- Report cuts at two thresholds (0.3 and ~0.08): explainers move by pushes, wipes and morphs, so 0.3 finds almost
  nothing and makes the video look like one shot.
- Map the script to beats with vtt timestamps and give each beat a % of runtime; that becomes our template.
- Compute channel stats (views by class: educational / client / promo / reel; medians, share of views) with Python
  from `videos.tsv`. Eyeballing the top of the list misjudges the median.

## 4. Analysis lanes (full mode)
One markdown file each in `analysis/`, every claim quoted with its source filename, inference marked:
1. `01-production-craft.md`: stages, deliverables, gates, revisions, script rules + word counts, storyboard format,
   style decision table, VO/music, AI policy, per-video checklist.
2. `02-sales-and-signals.md`: funnel and CTA wording, calculator questions, pricing and anchoring (all conflicting
   figures with sources), case-study template, trust signals and which ones third parties dispute, contract terms,
   claims vs reality, weak spots, what to copy and how to position against them.
3. `03-content-engine.md`: every blog post by type and intent, post template, self-ranking listicles, YouTube stats,
   guest posting, a solo-pace replication plan.
4. `04-video-teardown.md`: per-video metrics table, beat template with timings, motion grammar, storyboard format, a
   house spec for HyperFrames (palette rules, timing rules, transition library, asset kit).

The lanes are independent, so run them in parallel, each given the data paths and the same rules. The workers must
run on the model the user chose: check `ai-provider-accounts` before dispatching.

## 5. Deliverable
`00-playbook.md`: file index, what they really are, process to copy, script formula, look and motion spec, how they
sell, how they get attention, weak spots, what we do with it (own content vs selling), open decisions. Reconcile
lanes that disagree (e.g. stated vs measured pace) instead of repeating both. Run `scripts/ai_slop_lint.py`.

Quick-brief shape: what they are; the offer as a table; their process with their stage names; house style; our copy
(a table mapping each stage to our skill/tool: writing-video-scripts + ai-filter, hyperframes-video-beats, cel/vector
asset skills, narrated-explainer-video, hyperframes + gsap, media-use/hyperframes-audio, hyperframes-cli, with their
approval gates as the user's sign-off points); open questions.

End either mode by asking which first video to build and whether to log it on the board; don't start a build before
those answers.

## 6. Applying it to our content
Test the copied script formula on one existing episode before building any house kit (transitions, asset kit):
- Score the current script against their rules (one main goal, one ask at the end, goal sentence, colour and
  expression arc) and say what it already does right.
- Write the formula version as its own generated file beside v1 (a builder script that computes words and timings,
  reuses v1's checked fact rows by number, and re-runs the quote checker), never an edit of v1.
- Show a side-by-side HTML of the spoken lines only (`::preview`), with words and length per version, and recommend
  one. Once picked, the formula goes into that series' script skill as the standard, and the episode moves through
  their gated stages: voice take -> storyboard -> three style frames -> kit, each approved before the next.
