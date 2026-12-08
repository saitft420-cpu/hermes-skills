# Reach and packaging (hook, cover, caption, distribution, insights)

Use when Sai asks how to get more viewers, for a thumbnail/cover, a hook rewrite, or to read Facebook insights for an episode.

## Baseline: Ep 1 insights (posted Reel, 5:48, ~26 days)

Full table: `outputs/content/why-nations-fail/ep03-lupa/growth/ep01-stats/STATS.md`.

- 913 views / 527 viewers; 3-second views 305 (33%); 1-minute views 44 (4.8%); avg watch 17 s (5%).
- Biggest drop 0:09 = the line that delivers the hook's payoff ("halos nine times"); 0:00 to 0:08.5 was a near-static frame; the caption's first line also gave the 9x away.
- 79.4% non-followers; traffic Reels 46.6% / Page 27.5% / Feed 22%; 59% aged 25-34, mostly men.
- 10 shares, 0% hide rate, 9 follows: the content holds people who stay; the first 10 s is the bottleneck.

## Ep 2 insights (posted Reel, 5:49, ~9 days)

Full table with the Ep 1 comparison: `outputs/content/why-nations-fail/ep03-lupa/growth/ep02-stats/STATS.md`.

- 473 views / 389 viewers; 3-second views 137 (29%); 1-minute views 19 (4.0%); avg watch 15 s (4%).
- Biggest drop again 0:09, this time inside an 11 s recap ("Sa Ep 1, nakita natin ..."); the first hook number came at 0:16. Caption line 1 again gave the hook away.
- 88.2% non-followers, 81.8% from the Reels tab; like rate 1.32% (Ep 1 5.64%), 1 share, 0 follows.
- Two episodes, same 0:09 drop for two different causes (payoff too early, hook too late): the first 10-15 s decides the episode; the retention curve is flat after ~1:00, so length is not the problem.

Compare every new episode on: 3-s views / views, the drop-off timestamp Facebook names, 1-minute views / views. Ep 3 targets set from the two baselines: 3-s views ≥ 40% of views, biggest drop later than 0:15, 1-minute views > 5%.

## Reading insights from a screen recording

Sai records the Facebook "Post insights" page scrolling (screen recordings land in `~/Videos/screenrecording-*.mp4`, see `locating-user-recordings`). Copy it into the episode's `growth/epNN-stats/`, pull frames at fractional times (`ffmpeg -ss 1.5 -i rec.mp4 -frames:v 1 t_1.5.png` for 1.5, 2.5 ... ), and read them with `vision_analyze` using a `region` crop on the stats column; 1 fps frames miss panels because the scroll goes down and back up. Then map the named drop-off second to the line playing at that moment via the episode's `timing.json` (Christian's `wnf-ep01-long/timing.json` has per-line start/end) and pull frames from the render at 0-16 s to see what was on screen. Write the numbers plus derived ratios to `STATS.md`.

## Hook rules (from the data)

- **Cold open is the default (decided from the stats).** 80-88% of viewers never saw the previous episode, so line 1 is the hook story itself, never a recap. The previous episode's closing question still appears word for word, as the central question right after the hook; any recap shrinks to one "Kung napanood mo ang Ep N: ..." bridge line after it.
- **Timing gates, checked with code before handing the script over:** hook line 1 starts ≤ 0.5 s; the payoff lands 0:09-0:13 (never before 0:08); a new open loop starts before 0:16; the central question is asked before 0:25; no `[pause]` over 0.4 s in the first 16 s (slow pacing starts after the central question). Estimate clip start times from Sai's real pace, measured from the previous human-voice episode's `.fil_PH.srt` (spoken words per second inside caption spans plus the typical gap), plus the script's `[pause n]` values and 0.3 s between clips; put the table in the stress-test log and re-run it after every edit.
- **Raise the next question in the same breath as the payoff.** The drop comes right after an answer lands with nothing pulling forward.
- **Visible structure keeps people watching:** a multi-part body gets an on-screen countdown ("1 sa 3 · PAPEL" ...), every scene ends on a turn, and a mid-video re-hook (around 2:30-3:00) points at the late famous-name payoff.
- **Spoken attribution costs retention.** Keep the spoken hedge on interpretive claims; for documentary facts (a decree, statute, ruling, sale) drop the spoken "ayon sa ..." and put an author-year chip on screen. Never upgrade the hedge itself.
- A retention rewrite brief that encodes all of the above (decisions, gates, outputs): `outputs/content/why-nations-fail/ep03-lupa/growth/BRIEF-v3-retention-rewrite.md`; copy and adapt it for the next episode.
- **Motion in the first second** (a highlight sweeping a real page, a line drawing); no static title card.
- Best hook material is usually buried mid-script: a concrete wrong done to a named place, admitted by an authority (e.g. Ep 3's 1751 decree: survey fraud gave the friars more than half of Silang's land, "sabi ng hari"), or a famous name in an unknown role (Rizal's family banished over land, Escalante). Check each hook against the source line in `sources-README.md` before offering it.
- **Sai's preference: lead with the famous name when a source supports one** (he picked the Rizal open over the stronger-documented Silang open because everyone in the PH knows Rizal). Offer the famous-name hook first. Shape that passed the gates: famous name + event at 0:00 ("Nung 1891, ipinatapon ang pamilya ni Jose Rizal.") → hedged context ("Sa gitna ng away sa lupa.") → the twist of an unknown role at ~0:10 in his "na nga … pa" contrast ("Isa na nga sila sa pinakamayaman sa Calamba, umuupa pa ng lupa sa mga prayle.") → the second-best story as a one-line tease (the new open loop) → the central question.
- A famous-name hook whose scene comes late needs an open-loop line ("Babalikan natin si Rizal") and a mid-video "Balik tayo sa …" re-hook, and the late scene must add new facts and end on the hook's event rather than retell it.
- **Switching the hook story moves the displaced story back into the body** (told once, opening with a callback like "Ang baryong dinaya? Ang Silang."); freeze the current files as `-vN.md` first and re-run every timing gate, since the re-hook position shifts.

## Offering hook samples for Sai to pick

When he asks for a better hook, or for hook options, he does the picking. Send samples and change no script until he chooses.

1. **Pool.** Start from what exists: his own current hook and the other writer's tested openings. Christian's hook tests sit on his Mac under `scratchpads/why-nations-fail-fork/epNN-reimagined/` (`openings-v*.md` round logs, `opening-rubric.md` with the list of claims the body pays, `panel/roundN-spec.json` with the exact tested wording) and `epNN-fresh/openings.md`; copy them per `christians-mac-remote-access`. Take the wording from the spec JSON, because the round logs describe later fixes without the final text. Add one or two new ones from the saved sources: search them for a famous person's own sentence on the episode's question (Rizal's 1890 essay ties friar-held land to towns that "do not progress", which is the series' own wording).
2. **Facts.** Find every claim of every sample in the saved source text before offering it, and keep the quote. Search with a small Python script over whitespace-collapsed text; `grep -o` with a wide `.{0,N}` context on a one-line file runs into the tool timeout.
3. **Timing.** Time each sample with the episode's `tools/timing.py` model (Sai's pace of 2.22 words a second, 0.3 s between clips, first clip at 0.3 s) against the gates above. Count the words in code: a hand count of one long line was off by two, which moved a gate from pass to fail. Trim a sample that misses a gate, and say the trim is untested.
4. **Read panel scores for what they are.** Christian's panel is six simulated viewers. By his own notes, gaps under about 2 points mean nothing and the level shifts about 10 points between rounds, so only same-round gaps count. The panel's openings were written as 12-second reads, about twice Sai's measured pace: a tested 48-word opening runs 23 s for him, past every gate. Say both things whenever a score is quoted.
5. **What the body must pay.** For each sample, list the changes the chosen script needs: a fact the hook states that the body never tells, a late scene whose payoff the hook gives away (it then needs new facts), a "Balik tayo sa …" re-hook, a callback where a teased story is told. A hook that needs no body change is worth more than one that scores a point higher.
6. **Risks to name.** A ballot or a surname on a ballot in the first frame reads as politics, which Meta holds back. A first answer before 0:09 repeats Ep 1's drop. Two sourced facts placed in sequence (a man's essay, then what happened to his family a year later) read as cause and effect; keep them apart unless a source links them.
7. **Deliver.** Four or five samples, the famous-name ones first. Each is its spoken lines in a quote block, then two or three bullets: the gate result, the evidence, and what the body needs or the risk. Write the full version, with source quotes and timing tables, to `HOOK-SAMPLES.md` beside the script. Recommend one, name the safe pick (the hook the already-built open scene uses), say that new or trimmed Tagalog is a draft for him to fix, and ask which he wants.

## Cover / first frame

- On Facebook the first frame autoplays in the feed, so cover and first 2 s must show the same promise.
- 2-4 words of big type plus one image; no timelines or small sentences (unreadable at feed size). Keep the headline inside the central 4:5 band; logo small at the bottom, not mid-frame.
- A real highlighted source page on the cover is the page's edge (proof, not opinion).
- No villain caricatures of friars/the Church: it trades trust and the empathy line for comment-war reach.
- Mock concepts as an HTML preview widget (three 9:16 cards with a note each, recommend one) before building the real cover with `thumbs.py`.

## Caption

Only the first line shows before "See more": put the hook there (without its answer) and the series tag ("Bakit Hindi Umaasenso? · Ep N") at the end.

## Comment asks

Keep the open personal-story ask. Never "comment X o Y" / "comment YES if": Meta's engagement-bait policy demotes vote-style prompts.

## Distribution per episode

| When | Post |
|---|---|
| Day -1 | "Alam nyo ba" photo post of the hook's source page, highlighted, without the answer |
| Day 0 | Full episode; reply to every comment in the first hour with a follow-up question |
| Day +1, +2 | 45-60 s clip Reels of the two strongest stories, each ending "Buong kuwento: Ep N" |
| Day +4 | Carousel of viewers' story comments (with permission) |

Cross-post the clips to TikTok and YouTube Shorts.
