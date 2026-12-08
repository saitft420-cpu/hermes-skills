---
name: explainer-reel-script-craft
description: "Use when writing a short vertical explainer reel script."
version: 1.0.0
author: Sai + Oikawa
license: MIT
metadata:
  hermes:
    tags: [script, reels, shorts, retention, hook, checker]
    related_skills: [faceless-viral-reels, writing-video-scripts, fact-checked-video-script-styles, ai-filter]
---

# Explainer reel script craft

How to write the spoken script, the on-screen title and the first frame of a short vertical English explainer reel (What Happens If, Body Extremes and future pages like them), and how to prove it with the checker before Sai sees it. Built from the Yum Yum Videos teardown, frame-and-script teardowns of Zack D. Films, Kurzgesagt Shorts and What If, and published retention research (wayfinder map `sai-pms/.scratch/script-craft/map.md`, decisions of 25 Nov 2026). Series rules (look, accuracy, build order) stay in each page's skill, e.g. `faceless-viral-reels`.

Out of scope: long-form and Filipino scripts (Tigdukiduki), titles/cover text, captions/hashtags for the post, human voice.

## When to Use

- Writing or rewriting the script of a short vertical English explainer reel (What Happens If, Body Extremes, a new faceless page like them).
- Checking an existing reel script before voice, storyboard or animation.
- Not for long-form, Filipino, or B2B explainer scripts (those use `writing-video-scripts`).

## The structure (every page)

| # | Beat (`type`) | Rule |
|---|---|---|
| 1 | `premise` | One sentence, the title's idea, spoken from 0.0 s, done by 3.0 s. Names one concrete subject you can picture. Any opening type (scenario, "you", question, claim): the type barely predicts results. At the AI voice's pace this is about 8 words. |
| 2 | `answer` | The first real answer starts by 5.0 s and answers the opening's promise (`answers_hook: true`). |
| 3 | `turn` | Starts with "But", by 7.0 s, and opens the question that carries the middle. |
| 4 | `step` x2-3 | Labelled steps (`label`, shown on the tracker). Each line is a consequence, not a fact dump ("So what?"). A longer cut Sai approves may run more steps: set `"steps_range": [2, 6]` in the spec. |
| 5 | `proof` | Exactly one physical comparison or proof point. |
| 6 | `takeaway` | The page's beat. What Happens If: one sourced "if it ever happens" / safety line. Other pages swap only this beat. |
| 7 | `loop` (default) or `payoff` lines + `tease` | **Loop:** the last line ends open (comma, "because", "so") and runs into line 1 on replay, and the video ends at most 0.5 s after it. **Tease ending** (`"ending": "tease"` in the spec; What Happens If's standard, see below): sourced `payoff` lines after the proof, then one spoken sentence starting "Next:" naming the next episode, with a title card, and the video ends at most 1.5 s after it. There's no loop then. Neither ending has a spoken ask (comment/follow). |

### An ending that doesn't die (tease ending)

Sai heard the short loop ending (escape as a summary, then the fly gag, then a fact-card tag) as "dull and dead": the energy dropped right after the climax. What fixed it, in order:
1. **The escape as a moment, not a summary.** Use sensory beats from the sources ("it erupts at the surface… You're thrown into the air, feet first, flippers and all. Daylight. You gasp."). An approved felt detail like "You gasp" may stand without a fact row, the way "squeezing" does. Ask before adding one.
2. **The proof gag right after the escape,** so it's never the last emotional note.
3. **The chill and the hand-off:** "Experts call this extremely rare. But it happened. To a lobster diver named <name>." Narration switches from "you" to "he" here. Say the name only; never draw a likeness.
4. **The aftermath:** who pulled him out and what happened next, in short sentences from the sources.
5. **The cost to the body:** fragments ("Bruised. A dislocated knee. No broken bones.").
6. **The tease:** "Next: what happens if <next topic>?"
Sound carries it too: silence under the climax line, an impact and gasp on the escape, music back under the payoffs, then a swell into the tease (note it in `notes` for the sound worker).
Before grilling Sai on an ending, grep `sources/*.txt` for aftermath facts (rescue, injuries, quotes, rarity) and offer those as the choices, so every option is already sourced.

Before writing, fill the goal sentence: "After watching, the viewer understands that ___." Cut any second topic after the answer.

## Narration: "you", live, tense (What Happens If default; Sai 25 Nov 2026: "for now yes")

Sai rejected a third-person recap of the facts. He wants the viewer living through it, and the video answering the series question by narrating what happens to them.

- **Person and tense:** second person, present tense, events narrated as they unfold. For example: "A humpback whale just scooped you up."
- **Order inside the beats:**
  1. the scene
  2. your situation: where you are, what is around you, what it does to your body, the risk
  3. your thoughts and feelings
  4. what happens next
  5. why it happened
- **Thoughts and feelings come from the record, not invention.** Take the real person's quoted thoughts ("OK, this is it", "until my air runs out") from the saved sources, add them as fact rows, and hand them to "you".
  - Use the specific version the source gives ("your kids and your wife", not "your family"); a category word reads as stock.
  - Keep them in the order they happened: shark first, then you feel no teeth, then "this is it". Out of order, a listener hears a contradiction.
- **Every question in the voice gets answered later in the script.** "But for how long?" about the tank air, never paid off, reads as manufactured suspense. Either cut it or make that thread the next beat's danger.
- **Dark scenes are felt, not seen.** In "pitch black", say what you feel ("no teeth, just muscle, squeezing"), so voice and picture don't contradict.
- **Name the real person once and state it plainly:** in the loop line ("This happened to a real lobster diver. About forty-five feet down,", which runs into line 1) or, with a tease ending, at the chill ("But it happened. To a lobster diver named Michael Packard."). A spoken "says he lived this" makes listeners doubt the story. The single-account caveat sits in the chip ("BASED ON A REAL DIVER") instead.
- **Flash-forward hook, then the lead-up.** When Sai wants the story told from how it started, keep the 3-second hook as a flash-forward ("A humpback whale is about to scoop you up."), then the answer and the turn ("But you won't know that."), then rewind: when it was ("It's June 2021. A little before eight on a Friday morning. Your second dive of the day."), then his thoughts before it happens.
  - Build those thoughts from sourced facts about the person and the routine (a veteran, the crewman following his bubbles, the strong currents, the time he was dragged out to sea). Only one short framing thought ("Today is just work.") may be a felt detail, and only with Sai's OK. No source records what someone thought before an accident; a whole invented inner monologue breaks the accuracy rule.
  - Grep the sources for the morning's facts before asking (time, which dive of the day, boat, place, conditions, past close calls). Offer them as the choices and list any darker fact you left out, so he decides on it.
- **The turn can be dramatic irony.** "But you don't know that yet." works after the answer: the viewer knows you're safe from swallowing, you don't. The answer line must say the consequence outright ("It can't swallow you"), or "that" has nothing to point at.
- **The takeaway is the real danger to your body, explained in plain words.**
  - Keep it in POV and say why it hurts and what to do. Jargon ("embolism") or a leaflet-style conditional reads as a lecture and is where viewers swipe.
  - The mechanism must be in the voice ("As you rise, the air in your lungs expands"); naming a danger without saying why it hurts failed all three blind readers. When the case sources name the danger but not the mechanism, fetch an authoritative source that does (CDC Yellow Book, DAN, ANZCOR guideline PDFs via `pdftotext`). Save it as `sources/<slug>.txt` with `URL:`/`FETCHED:` and quote it in a fact row. context.dev `/v1/web/scrape` gets pages that refuse curl.
  - Every plain-word paraphrase in the line ("tears them") needs a source that uses that word or its sense; if none does, find one before showing Sai.
- **Tone: intense, breath-held.** Use short sentences and fragments ("Your first thought: shark. Then: this is it.") and no jokes in the voice. The proof gag can stay as a picture.

Worked examples:
- `what-happens-if/ep02-whale/SCRIPT-CRAFT-v5.json`: the loop ending, after three blind-read rounds. The readers' rounds are in `ep02-whale/blind-read/` (read*, merged*, fixes*).
- `SCRIPT-CRAFT-v6.json`: a longer middle, the payoff ending and the tease, with its Brian take in `voice-v5/build-v6/`.
- `SCRIPT-CRAFT-v7.json`: v6 with the flash-forward hook and the morning lead-up. The take is `voice-v5/build-v7/` (`--sent=0.4 --line=0.6`, 119.6 s, under the 2-minute cap).

## Title, chip, first frame

- **Title:** at the top from frame 0, 8 words or fewer, sharing a key word with the spoken opening (it may reword it).
- **Chip:** at most one small fact chip ("PROVINCETOWN · JUNE 2021 · TRUE STORY"). It doesn't count toward the title and stays clear of it.
- **First frame:** the subject is already on screen and moving at 0.0 s. No title card, logo or calm "before" shot.
- **Captions:** word-synced chunks of 1-5 words, at most 2 lines, in the series caption band.

## Lines

- The longest sentence is 25 words or fewer.
- One number per sentence at most. A range ("thirty to forty") counts as one; "one expert" is not a number.
- Pauses inside the speech stay at 0.7 s or less unless marked.
- Pace is 2.5-3.4 words per second of speech. The AI voice (edge-tts Andrew -8%) gives 2.7-3.0.
- There is no runtime rule. The short loop example runs 33 s. What Happens If may run up to 2 min (Sai's call); the payoff-ending example runs 107 s.
- Accuracy rules are fixed and never loosened: every fact has a fact row with a verbatim quote, no gore, no menace. Hedges stay, but a whole-story single-account caveat may live in the on-screen chip instead of a spoken "says" (Sai's call).

## Procedure

1. Write the script as JSON in the format in [references/script-format.md](references/script-format.md) (template: `assets/template.json`).
2. Run the checker pre-voice: `python3 scripts/check_script.py <script.json>`. Every rule must pass (rule 15 is n/a before captions exist). Fix and re-run, never argue with a FAIL.
3. Read the judgement notes below against the script yourself.
4. **Blind-read it** (skill `blind-read`, "Video scripts" section) before any take. Sai uses blind readers to refine scripts, so run the readers rather than polishing lines by your own taste. The fixer must keep the checker passing.
5. **Voice audition:** a tense POV script needs a deeper, darker narrator than a friendly explainer, in the tone of a true-crime documentary. Do this before the real take, because the rate changes the timing.
   - **Sai judges by the whole script, not an excerpt.** Record every candidate reading the full final script, and deliver each as its own `MEDIA:` player in chat, labelled with the voice name, one-line character and length. An excerpt page with embedded players was not enough; he asked to hear all of it.
   - Candidates that worked: free edge-tts Andrew (current), Christopher, Guy, Eric, en-GB Thomas (rate -10%, pitch -6Hz); ElevenLabs premades Brian (deep documentary), George, Bill, Callum (gravelly, most true-crime), Daniel, on `eleven_multilingual_v2` with stability 0.35, style 0.35, speed 0.92, `previous_text`/`next_text` per line.
   - Tooling: `what-happens-if/ep02-whale/voice-samples-v5/gen_voice_samples.py` (`--full` for whole-script takes): per-line cache keyed on voice+settings+text so re-runs bill nothing, a per-task ElevenLabs character budget, edge silence trimmed, 0.35 s gaps, all normalised to -16 LUFS. A full 9-line take is about 600 ElevenLabs characters; state the cost and the quota left in the report.
   - ASR-check every sample (faster-whisper `small.en`, word diff against the lines) before sending, and say they are rough joins (fixed gaps, loop not tuned).
  - When he picks a voice with a tweak ("Brian but a little slower"), ask nothing more. Make the full take, then confirm what the tweak meant by playing it, since "slower" turned out to mean pauses (step 6).
6. Make the AI voice take, then build the captions and run the checker on the real take.
   - **edge-tts:** copy the page's `voice/` tooling; `narration.py` LINES = the beats' `voice`, `END_CARD` = 0.3.
   - **ElevenLabs:** use `what-happens-if/ep02-whale/voice-v5/gen_brian.py --script=<SCRIPT>.json`. Output goes to `build/` for v5 and to `build-<version>/` for other versions. It sends one `/with-timestamps` request per line with `previous_text`/`next_text`, which wrap around the loop when the spec's ending is `loop` (line 9 gets line 1 as next, and line 1 gets line 9 as previous), so the replay join sounds continuous. A tease ending gets no wrap and a 1.0 s tail. It turns the character alignment into word timings and writes the same `timeline.json` schema the checker and caption builder read.
   - **"Slower" from Sai means pace through pauses, not a slower voice.** Keep the narrator's speed he heard in the sample (Brian 0.92). Set the silence between sentences (word end to next word start, ~0.6 s) and between lines (~0.7 s), keeping lines 1-3 tight (0.35 s) so the turn still lands by 7.0 s. Do it by inserting or cutting silence at the word timings, and keep every gap inside a line at or under rule 14's 0.7 s. The script caches each line, so re-pacing (`--sent=` / `--line=`) bills nothing; offer that instead of a re-record.
   - **Cost estimate for an edit:** each line is requested with its neighbours as `previous_text`/`next_text`, and those are part of the cache key. So a changed or inserted line also re-bills the line before and the line after it. Quote Sai the characters of the changed lines plus both neighbours. The cache is looked up by content hash, never by line number: keyed by number, inserting lines re-billed lines that were already saved.
   - **Length cap:** when the paced take runs over Sai's cap, re-pace before cutting a line. Going from 0.6/0.7 s to `--sent=0.4 --line=0.6` saved about 6 s on a 2-minute take, and it's free.
   - Checker command: `--timeline voice/build/timeline.json --captions kit/captions/captions.json`. Both runs must pass before Sai sees the script.
7. Show Sai the voice lines, the title, the checker result and a loop listen (the take concatenated twice with ffmpeg), next to the previous version if there is one.

## Judgement notes (not checked)

- **Subject:** concrete and picturable (a whale and a diver, not "marine safety").
- **First frame:** the subject is already doing something.
- **Loop:** it reads naturally aloud: "This happened to a real lobster diver. About forty-five feet down, a humpback whale just scooped you up."
- **Premise:** big enough to stop a scroll.
- **Steps:** every one passes "So what?".

## Pitfalls

- **Heard once, "it" binds to the last subject:** "It races for the surface. … Breathe out, or it tears them" was heard as the whale tearing your lungs. Repeat the noun ("that air") when a pronoun follows a line about the creature.
- **Rule 2 at the AI voice's pace:** 12 words would take about 4.4 s, so rule 2 effectively means about 8 words.
- **Short punchy lines read fast.** The tense POV script ran 3.49 w/s at edge-tts -8%, failing rule 18. Rule 18 counts words per second of speech, so pauses alone don't fix it: drop the rate a little (edge-tts -14% reached 3.2 w/s; ElevenLabs Brian at 0.92 gave 3.22 w/s). Never add words. For a slower feel, lengthen the pauses between sentences (step 6), which Sai prefers to a dragged voice.
- **Estimate vs the real take:** the pre-voice estimate uses 2.71 w/s and 0.32 s gaps. With the edge-tts takes it erred late (short lines read at 2.99 w/s). The paced Brian take (0.6-0.7 s pauses) runs **longer** than the estimate: 99 s estimated against 107 s real for a 257-word script. When Sai gives a target length, add about 8% to the estimate for a paced take. Tell him the real length, and offer tightening the pauses (`--sent=0.4`, which costs nothing) before cutting lines.
- **Opening rules in the estimate with a faster voice:** the estimate's 2.71 w/s is the edge-tts pace. ElevenLabs Brian reads about 3.2 w/s, so a 9-word hook can FAIL rules 2 and 6 in the estimate (3.3 s, 7.65 s) and pass on the real take (1.8 s, 6.1 s). When only those timing rules fail, and by less than about 20%, record the take and gate on the real-take run before rewriting the opening.
- **Fact rows:** a new opening often needs a new fact row (the whale premise came from the NPR headline). Add it as `extra_fact_rows` with a verbatim quote and re-run.
- **ASR homophones on the real take:** Whisper writes "its throat's" as "it's throats" and "in there" as "in their". The sounds are identical, so an `EDGE_FIX` respelling can't change them: fold them in `asr_check.py` (`HOMOPHONE`) and say so in the report. Whisper also writes spoken numbers as digits ("forty-five" → "45"); normalise digits before diffing so it isn't reported as a miss. Check a whole-file-only miss ("advise") with `medium.en` before respelling.
- **Caption chunks and ranges:** the chunker splits long phrases evenly, which cut "thirty / to forty seconds". Break before the range (`BREAK_BEFORE` in `make_captions.py`) so a spoken range stays in one 1-5 word chunk.
- **Longer scripts don't win:** the expert hits are 30-60 s. Cutting to the structure dropped the whale script from 117 words and 49 s to 87 words and 33 s, and every cut line was a second idea.

## Evidence

See [references/evidence.md](references/evidence.md) for why each rule exists and where the numbers come from.
