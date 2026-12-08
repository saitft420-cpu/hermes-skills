---
name: blind-read
description: >
  Check that a document lands with the people it's for: scrub it to caps, then loop fresh agents
  that read it blind as its target readers until every section passes. Use after an ai-filter scrub
  on anything someone else will read (a submission, proposal, case study, brief, email), or when
  Christian says "blind read", "run the readers", "does this land", "read it as <person>". Portfolio
  pages go through portfolio-polish, which uses this method.
---

# Blind read

Christian settled this method in the portfolio passes of 12 to 19 Nov 2026 (personal-portfolio
`docs/conventions.md`, the copy-pass `METHOD.md` in `scratchpads/portfolio-polish/copy-pass/`)
and asked on 25 Nov to make it general. Its first run outside the portfolio was the LSM screening
submission: three readers took it from "no" to "yes" in three rounds
(`research/2026-11-23-lsm-assessment/read*.md`).

ai-filter asks whether a text sounds human. This skill asks whether the reader gets it. Run
ai-filter first, so the readers aren't distracted by tells.

## 1. Set up the run

- **The doc and what it must answer.** Name the file. If the doc answers a brief, a job ad or a
  request, name that file too, because readers judge each section against it.
- **Three readers, derived from the doc.** Ask who it's for, or read it off the brief. Build:
  - **the decision maker**, who says yes or no
  - **the person who acts on it**, who has to carry out what it says
  - **a skeptical expert** in the field, who checks whether it holds up
  
  Give each a name or role, a sentence of background, and what they want from the doc. On the LSM
  run: Trisha (the hiring lead, ex-NVIDIA), an account manager, and a senior link builder.
- **The reader brief.** Copy `references/reader-brief.md` next to the doc and fill in the doc's
  context and the three readers. Done when a stranger could read the brief and know who to be.

## 2. Scrub to the caps

One fresh agent, never this session, so it doesn't inherit your reading. Write to a new file
beside the original; never overwrite it.

- **About 30 words per unit.** A unit is a bullet, a paragraph, a table cell, or one email
  paragraph. Table "why" cells can go to 40. A doc type with its own caps keeps them (portfolio
  case pages, emails under 120 words).
- **Over the cap, cut words.** Don't move them into another place.
- **A limit is never cut.** A line that limits a claim or says what a number leaves out stays. If
  it can't fit, cut the claim it limits.
- **Minimum edit.** Keep headings, order, every number, name, URL and email. Change wording only.
- **His voice:** first person with contractions, plain words, numbers only from the records.
  Resourcefulness shows through what was done and is never claimed. The style rules are in
  ai-filter's `references/layer-3-voice.md`.
- **Notes to Christian** in [square brackets] stay untouched.
- Lint with `python3 scripts/ai_slop_lint.py <file>` and fix every TIER1 and TIER2 hit.

## 3. Read blind

One fresh agent per reader, all three in parallel, Opus. Each gets only the reader brief, the doc
and the brief it answers. Prompt: "Read <reader-brief> and follow it exactly. You are <reader>.
Write your answer to read<round>-<reader>.md." For each section, every reader writes:

1. **The point**, in one sentence of their own.
2. **Missing context**: anything they had to guess (who, what, when, an undefined word, a number
   with no "of what"), or "none".
3. **Noise**: words they'd rather skip on a first pass (repeated, obvious, PR or AI filler),
   quoted, or "none".
4. **Doubt**: what they don't believe or think won't work. It's logged, never a fail.

Each reader ends with one line: yes or no, and the one thing that decided it.

**Pass rule:** a section passes when all three readers' points match what it says, and missing
context and noise are both "none".

## 4. Fix, then re-read

- Merge the three reads into one list. Problems two or more readers share go first.
- **Doubts that need his call** go to Christian as a grilling round (AskUserQuestion, your pick
  first). A doubt is about substance: a weak prospect, a risky plan, a claim he'd defend
  differently. Record each answer where the project keeps its decisions.
- **Missing context and noise** go to one fresh fixer agent with the merged list. Every added word
  comes from a record. A fact you don't have stays out, and the gap goes in your report.
- Re-read only the sections that failed, with new reader agents. From round 2, the brief tells
  readers to skip [bracketed notes].

**Done** when every section passes for all three readers, or after three rounds. At that point,
list what still fails, and hand Christian anything that needs a fact or a decision only he has.

## Spoken video scripts

Sai uses this method to refine reel scripts (skill `explainer-reel-script-craft`). The steps stay
the same; these parts change.

**The doc**
- Build a reading copy beside the script JSON, never the JSON itself. Put the title, the chip and
  the first-frame description at the top.
- One section per voice line, each with its beat type and time range (pre-voice estimate or the
  real take).
- Say that the video loops, so the last line runs into the first.

**The readers**
- **The viewer who swipes:** age and habits, never heard of the case, knows nothing of the field.
  Decides whether they watch to the end and let it loop.
- **The voice director and animator:** can each line be said cleanly by an AI voice and drawn as
  one picture?
- **A short-form documentary / true-crime narration writer:** checks order, tension and the ending.

Tell them to read as if they hear it once, at speed, on a phone.

**Taglish or translated scripts (Sai's Filipino reels):**
- The viewer is a Filipino persona with a name, e.g. a 21-year-old from Quezon City who is Tagalog-first, scrolls FB Reels and TikTok, and has never been to the place. Swap the animator for a Filipino voice director, and the true-crime writer for a writer of Taglish history explainers (Kuya Kim / Need to Know style).
- Add a fifth point to each section: **Stiff or translated?** The reader quotes the part that sounds translated, written or too deep, and says how a Filipino would actually say it. Count it as a fail like noise.
- Readers run on Fable 5.2 as separate `hermes chat` processes (Sai's model rule), not Opus subagents.
- Expect slow convergence. A Taglish rewrite went 5 → 13 → 15 of 30 lines passing over three rounds. Plan to hand the open points to Sai after round 3 rather than promising a full pass.

**Ranking line variants (choosing one line, not passing a whole script):**
- The reading copy is the script from the top up to the open slot (voice + screen notes), the slot marked `[ THE LINE BEING CHOSEN GOES HERE ]`, then the line that follows it. Readers judge each candidate in place, so they catch repeats of the sentence before it (a number said twice) and a missing setup for what comes next.
- Add the current line as one more candidate, unlabelled, as the baseline. A blind read that cannot beat the current line is an answer too.
- Shuffle the candidate order per reader (seeded) and keep the map in `variant-key.json` beside the reads; readers never open it. Un-shuffle before reporting.
- Per candidate each reader writes the four points plus a 1-10 score, then a full ranking with one line each and the pick. Report a table: candidate × reader rank, the consensus, and the shared complaints.
- For an English script, run the three readers as parallel `delegate_task` subagents (fresh context, told to open nothing else). Taglish keeps the `hermes chat` reader runs below.
- Then hand Sai one revised winner: the top candidate with the shared complaints fixed (on the war-on-drugs run: numbers repeated from the line before, and "his pay doubled" when the source only said the price doubled), linted, plus an offer of a targeted re-read of that one line.
- **Rounds toward a score target** ("until the total is 25 or more"): give the reader brief a scale (10 ship as is, 8 small fix, 6 works with a real problem, 4 confusing or wrong for this spot) so totals compare across rounds. Each round uses fresh readers, a new seed and `r<n>-reading-copy-*.md` / `r<n>-variant-key.json`; carry the round's top two forward and write 4–5 new candidates that each take one reader's favourite part and fix the complaints shared by two or more readers. A round costs under a minute with `delegate_task` readers, so run rounds back to back without asking.
- **Expect a plateau around 22/30.** The three roles want different things: the viewer scores the familiar image highest ("worked like a raise"), the director the shortest line drawable with art the scene already has, the writer the line that adds a consequence without repeating the sentence before it or claiming past the source. A line that wins one reader costs points with another. At the round cap, say the target was not reached and why, then build one line from the part each reader scored highest, lint it, mark it unread, and offer the one-line re-check.
- **What broke the plateau (22 → 26):** a short re-check round with the pooled line, a tighter variant of it, and the previous round's top two as anchors, plus a staging note in the brief telling the director which pictures the beat will use (an extended hold, a red-pen note, a cut-out struck and replaced). Without the note the director marks down any image that needs art not yet planned. Report scores as relative: the anchors dropped 3–5 points against the new lines, so a total compares candidates within a round, not across rounds.
- Generate the reader brief's wording from the candidate list (count, V-range). A brief copied from an earlier round said "six candidates" over four; readers noticed and coped, but it costs trust in the read.
- Every round, readers also report the timing cost (a line longer than the shot's hold needs a second visual beat); pass that on with the pick.

**Running the loop unattended:** use one resumable shell script:
1. a writer, which builds the checker first;
2. then for each round, three reader `hermes chat` runs in parallel (`&` ... `wait`), each told "do not open any other file in this folder";
3. one fixer run that merges the reads, writes `statusN.txt` (`ALL PASS` or the failing ids), fixes only failing lines into vN+1, and logs `fixesN.md` with a "For Sai" list;
4. stop on ALL PASS or after round 3.

Put the parallel launches in a script file and run that in the background. The terminal tool refuses a foreground command that contains `&`. Template: `sai-pms/.scratch/dumaguete-taglish/prototype/run-prototype.sh` (+ `BRIEF-writer.md`, `BRIEF-fixer.md`, `reader-brief.md`).

**Targeted re-read:** when Sai changes one line after the cap, re-read only that line with new readers. Tell them which section changed, to read its neighbours for context, and to write the points for that section only. This is a short extra round, not a fourth full round, and it needs his OK.

**Scrub:** skip it when every line is already under the cap and the AI-writing lint is clean.
Say so in the report.

**The fixer**
- Writes a new numbered version and never overwrites the old one.
- Keeps the script checker passing.
- Takes every new fact from a fact row with a verbatim quote in a saved source.
- When readers ask for a "why" no source gives, fetch an authoritative source first, then send the
  fixer. Don't let the line stay vague or get invented.
- Writes `fixes<n>.md`: one line per fix, the reader point it answers, and what it could not fix.
- Its keep-word-for-word list covers only lines that passed for all three readers. A line any reader failed stays editable. A keep list that froze a failing line left its fixes for the next round.
- When a line has a hard timing budget (the turn by 7.0 s), give the fixer the seconds it has to spare, so it changes later lines instead.

**Staging notes**
- Animator points about what to draw (a cutaway, a dark-scene rule) go into the script's
  `first_frame` / `notes` fields, not the voice lines.
- A line that passes for the viewer and the writer but not the animator is usually a staging
  note.
- The animator reads the notes as a spec, so the fixer re-checks every note against the voice
  lines after each round. A note that contradicts a line ("no hedge" beside "about half a
  minute"), gives two values (two sizes, "card or boat") or leaves a gap in time (what's on
  screen between two cuts) fails the animator even when the voice is fine. Pick one value and
  say why.

**Re-reads:** when failures were spread over most lines, re-read the whole new version with new
readers. Add a round note saying it's a revision, so they judge it fresh.

**After the round cap:** if one problem shared by two or more readers is left after round 3,
fix it yourself (with a source if it needs a fact), re-run the checker and lint, and report it as
unread by blind readers, offering a one-line re-check. Don't start a fourth full round.

**Decisions:** a reader point that collides with a fixed rule (for example "says" sounding
doubtful against the keep-hedges rule) is Sai's call. Put it to him as a `clarify` form with your
pick first, and log the answer in the episode's DECISIONS.md. The same goes for a reader point
against a structure he already decided, like a scene readers would scroll past. Sai has kept every
hedge and his decided scenes over all three readers' votes. Offer the cut with the evidence and
accept his call; don't re-raise it in the next round. The same holds when he picks a lower-scoring
candidate after a read: build it, and state its score and the readers' notes on it once, in one
line.

## 5. Report

Give a table by round, showing each reader's verdict and how many sections passed. Then the fixes
in one line each, the doubts left for him, and the file paths. Commit only the doc, the reader
brief and the read files, and only when he asks.
