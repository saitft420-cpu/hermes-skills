---
job: tell
---
# Book summaries and explainers modelled on a reference video

Use with the universal blocks when the video teaches a book or idea and there is no product. Block 02's arc (problem, turn, product named at 45%) does not apply; the rest does.

## Sai's self-development book channel (standing choices)

Channel **Betterversion**, English, each book split into **2 parts of about 8 minutes**, Part 2 published 2 to 3 days after Part 1. Voice: Edge TTS **`en-US-AndrewNeural` at `--rate=-10%`** (picked by Sai from an audition to match the reference narrator: warm, confident male teacher). Andrew reads about 12% faster than Aria, so the -10% rate keeps a 1,330-word part near 8 minutes; re-time after the first full read and nudge the rate, not the script. Keep the book's own units (Fahrenheit stays). Queue so far: Atomic Habits, then Think Again by Adam Grant.

- **House style is the reference creator's teaching method** (see "Structure"), not a story-driven narrative. Sai rejected two story-heavy drafts built on a running scene and approved the version that copied Escaping Ordinary's method.
- No personal "how I use this book" section (an AI voice can't claim it) and no worked-example walkthrough: each part ends on the laws, tied together in one pass.

- Art direction for Atomic Habits (Sai's pick): the Tigdukiduki kit-v2 look as used in Why Nations Fail Ep 3 (indigo night stage, yellow and coral accents, flat no-outline vector, mood-graded stages), redrawn for landscape 1920x1080. The asset kit lives in `atomic-habits/kit/` and imports `why-nations-fail/kit-v2/lib` read-only; reuse it for later books unless Sai names another look. Sai wants many props, enough for a picture change every 3 to 6 seconds (about 110 shots per 8-minute part), and keeps sending back props that don't read at a glance; the kit and storyboard workflow is in skill `delegated-video-builds` ("Asset-kit-only runs", "Storyboard review rounds").
- Part 1's close names the gap ("Part 2 is out in three days") and its end screen carries a "Part 2 in N days" card, swapped for a link once Part 2 is live.
- Part 2's close and end screen name the next book in the queue.
- Sai answers open choices briefly or says "whatever suits us": pick the option that is cheapest and already measured, say which you picked and why in one line, and move on.

## Step 0: break down the reference video first

1. Get the transcript (skill `youtube-content`; if YouTube blocks the fetch, its error-handling section has the fallback) and the thumbnail plus hq1/hq2/hq3 frames for the visual style.
2. Save both in the project's `research/` folder. Put `<!-- ai-slop-lint: ignore-file -->` at the top of the transcript, since it is someone else's words.
3. Measure the narrator's pace: word index of each chapter heading in the transcript divided by that chapter's timestamp. Record words per minute and each section's share of the run time in a table.
4. Write `research/reference-breakdown.md`: run time by section, what it does well, where it is weak, and a keep/change table.
5. Write `research/reference-style-guide.md` from the full transcript: average sentence length, counts of "you" vs "I", book quotes, "for example", and named stories or studies; the order of the opening; and the moves the narrator repeats for each idea. Count the stories: a creator who teaches with almost none is telling you the audience wants explanation, not anecdotes.
6. **Copy the reference's method by default, in our own words.** The user picked that video because they like how it reads. Change only what's factually wrong, too long, or impossible for us (a first-person section with an AI voice), and ask before swapping its structure for an invented frame. Never lift its sentences.
7. **Localizing a reference for Sai's Filipino audience** (same topic, local facts): keep the reference's argument in the same order and section shares, and replace each section's evidence with a Philippine equivalent of the same kind (a US price example becomes a PH police-reported price; a foreign case of the mechanism becomes the PH case). Fact-check the reference's own numbers before reusing any of them; most old explainers carry a few loose figures, and those go on the left-out list with one line on why. Keep the reference's foreign success story if it is the only well-documented one, and bridge it to a local source's own words.
8. **Real victims and trials:** no victim's photo without family consent (say so in the Screen line), name only people and outcomes a court or official record states, and put any date-sensitive status (a trial opening, a pending ruling) in Still open with a check-before-recording note.

## The hook (long-form)

Sai's priority: most viewers leave in the first seconds, so the hook is planned and grilled with him before the body is drafted. Run the `grill-me` rounds on these, recommendation first:

- **Traffic source decides the first line.** A new channel gets mostly search traffic; a searcher leaves if the first 5 seconds don't confirm the book and the payoff. Home-feed viewers need curiosity first. Settle this before writing the title, thumbnail or opening line.
- **The running example must fit nearly every viewer.** An example built on a habit many viewers don't have (reading 20 pages) loses them at second 3; prefer near-universal ones (the phone, New Year's resolutions).
- **No filler in the first 30 seconds of narration.** "This is Part 1 of 2", sales figures and author credentials go in the title or on screen, not in the voice.
- **Each part pays off what the title promised.** Splitting "why" into Part 1 and "the method" into Part 2 leaves a searcher for the method with nothing in Part 1. Raise this before drafting, and consider moving the first principles into Part 1.
- **The voice is part of the hook.** A robotic voice loses viewers before the words do; flag voice quality for the opening even when the budget voice is chosen for the rest.
- **One open loop by 0:30:** promise a specific payoff later in the part, and pay it off.

## Structure

### How each idea is taught (the house style)

The five moves, for every concept and every law:

1. **Say its label out loud** ("Goals versus systems."), shown as a title card.
2. **Define it in one plain sentence.**
3. **Quote the book once,** short.
4. **Give two everyday examples** (water bottle, guitar, TV remote, takeout), not studies.
5. **Say what to do,** with a fill-in formula and a weak example struck through above a good one where the book has one.

Each law closes with its flip for breaking a bad habit, in one or two practical lines. Sentences stay short (about 15 words), the narrator says "you" for instructions and "we" for everyone. Keep at most one story per part, and only when the title depends on it (told in two sentences).

### One book in two parts (the default for Sai's channel)

| Part 1 | Part 2 |
|---|---|
| Opening in the reference's order: a failure every viewer has had, the slide back, two questions, the book as the answer, what's coming | Opening: the title's story in two sentences, what this part covers |
| Foundations, each under a spoken label: the core number, the plateau, goals vs systems, identity, the model/loop | A 40-second recap of Part 1 for viewers arriving from search |
| The first half of the principles (e.g. Laws 1 and 2), each taught with the five moves | The second half of the principles, each with the five moves |
| Close: a short tie-together, then Part 2 with its story as the cliffhanger | Close: every principle in one pass, identity, "the book is worth reading", the next book |

Split the principles across the parts so each part teaches part of the method the searcher came for.

### Visual anchor

A white mind map of the book that fills in one node per idea and is half-filled at the end of Part 1; section labels as title cards; one small drawing per everyday example. Stay off the reference's palette so the two channels don't look alike.

## Length

1. **Measure the voice before setting the budget, then confirm on a full read.** A 100-word sample sets the first budget: voice it with `text_to_speech`, get its length with `ffprobe -v error -show_entries format=duration -of csv=p=0 file.mp3`, and divide. Before calling a part ready, extract every **Voice.** paragraph, voice the whole part into the project's `audio/` folder as a scratch read, and time that. A short sample reads slower than a full part (Edge: about 150 wpm on 100 words, about 167 on a full part), so a sample-based estimate runs long by about 10%. ElevenLabs Eric reads about 204. Budget about 1,250 to 1,300 spoken words per 8-minute part, then fix the gap with the speed setting.
   Hand the scratch read to Sai with the answer to "is it ready"; listening catches lines the linter can't.
2. **Draft at the full budget.** A first pass from an outline comes in 25 to 30% short; fill it from the book (another tool from the same chapter, a second everyday example, the book's ladder or formula), never with filler.
3. Run `python3 .claude/skills/writing-video-scripts/scripts/wordcount.py <file> 167 167 204 --retime` after every length change. It rewrites the `## m:ss · beat` headings; update the segment table's times and shares by hand.
4. If the chosen voice is faster than the budget pace, put the speed setting (e.g. 0.75 for a 204 wpm voice) in Still open, not a rewrite.
5. Before rewriting a part, copy the current file and its scratch read into `drafts/` (`part-1-v3.md`, `part-1-v3-read.mp3`); `write_file` refuses to overwrite a file it hasn't fully read, so `cmp` the backup and remove the original first.

A takeaway recap is allowed only at a part boundary (end of Part 1, start of Part 2). Inside a part, a list said twice is a repeat; cut it.

## Choosing the voice ("match the vibe")

1. Profile the reference narrator from what you have: accent cues in the transcript's wording and spelling, gender, energy, teacher vs storyteller. If you couldn't play the audio, say the profile is inferred.
2. Render the **same** ~100-word opening in 5 to 7 candidates into `audio/voice-tests/<voice>.mp3`, plus the current voice for comparison. Edge candidates by vibe: `en-US-AndrewNeural` (warm, confident), `en-US-BrianNeural` (casual), `en-AU-WilliamMultilingualNeural` (Australian, friendly), `en-GB-RyanNeural` (calm teacher), `en-NZ-MitchellNeural` (slower), `en-US-AvaNeural` (female, expressive). List more with `edge-tts --list-voices | grep -E '^en-'`.
3. Hand them over as a table (voice, why it fits, estimated part length) with one `MEDIA:` line per clip. Estimate each part's length as (candidate sample seconds / current-voice sample seconds) x the current voice's measured full read.
4. After the pick, set `--rate` so the estimate lands back on the target length, record voice and rate in both parts' frontmatter and the standing choices above, then do the full reads.

## Rendering full reads

- **Render paragraph by paragraph, never the whole part in one call.** One long Edge call can stall mid-stream and leave a truncated file (a 7:40 part came out at 5:27), and the endpoint intermittently answers `NoAudioReceived`. The working recipe is the project script `tools/read_part.sh <part> <voice> <rate> <out.mp3>` (in `outputs/content/self-dev-books/atomic-habits/tools/`): split the **Voice.** paragraphs into one text file each, render each with `timeout 90` and up to 6 retries with growing sleeps, skip chunks that already exist (so a rerun resumes), pad each with 0.45 s of silence, then concat with ffmpeg. If a chunk fails all retries, re-render only that chunk in the same work folder and re-concat; don't restart the part.
- Write to a new filename and move older reads to `audio/old/` with a suffix before rendering; a failed render leaves a 0-byte or truncated file, and writing straight onto the old read destroys it. Check every output with `ffprobe` before reporting a length.
- Run it with `terminal(background=true, notify=true)` and the edge-tts binary's absolute path (resolve it once in the foreground); a `$(ls ...)` glob inside the background command resolved to garbage.
- Keep the chunk folder: ffprobe each padded chunk and accumulate durations to write `audio/part-N-<voice>-timings.json` (paragraph number, start, end, exact text). That is the storyboard's clock: shot times come from it, not from the script's planned m:ss, and it costs nothing extra when there are no word-level timings.

## Claims for a book

- Author-site excerpts (e.g. jamesclear.com chapter excerpts) count as "on the live site"; record the URL. Find the excerpt with `web_search "<author> <story keyword> site:<author site>"`.
- `web_extract` elides the middle of long articles with `...`, which drops the exact numbers. To confirm a figure, curl the page with a browser user agent, strip tags, and grep for the number.
- A line in the book but on no public page fetched gets status "book only (chapter N)". It may stay.
- Mark your own examples (the tea, the group chat) as suggestions in the claims section, never as the author's.
- Check the reference video's facts against the book; drifted numbers and disputed quote attributions go on the left-out list, so the comments can't correct you.
- Drop studies from retracted labs even when the author cites them.
- Two people with the same surname in one series (e.g. two Thorndikes): give the second one a job and place on first mention.

## Stress test

When the block 06 review subagents can't run, do both walks in the main session and log them in the file's Stress test section with that note, so a later pass knows the two-agent review is still owed.

## Copy notes

- The persuade pronoun check counts "US" (the country) and "our"/"us" as "we". In a Kurzgesagt-style "we" explainer, say "Philippine waters", "the country" and give instructions with "you" to reach 2:1.
- Don't switch the frontmatter `job:` to dodge one lint rule: `tell` adds thin-sentence, closing-beat and am/pm checks that `persuade` doesn't run, and a teaching explainer trips about 20 of them. Fix the persuade hit (pronoun ratio, 50-word paragraph cap) in the copy instead.
- Persuade caps 50 words per paragraph unit; a long beat needs a blank line between **Voice.** paragraphs, not fewer facts.
- Name the four steps of a loop each in its own clause with a verb; "You pick it up, the response." trips fragment-list.
- "stack" and "lands" are tier-2 words in screen directions too; use "pile" and "reappears". "Habit stacking" as the book's term passes.
- Short mirrored pairs in screen directions ("The pedals slow, the show freezes. The pedals speed up, it plays.") trip isocolon-pair; join them into one sentence.
- Units and currency: keep them neutral (coffee, not pesos) until the audience is decided, and flag Fahrenheit-only examples.
- The teaching style trips three rules most often: "instead of" and "rather than" (tier 2; use "Don't tell yourself X. Tell yourself Y." or reword), "X, not Y" (antithesis; say what the thing is, then what it's a sign of), and two short mirrored sentences ("You don't need every vote. You need most of them."; join into one sentence).
