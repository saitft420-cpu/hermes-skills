# Script test loops ("make it perfect")

Use when Sai asks to keep revising a script until it is "perfect". For him, perfect means the writing, the arrangement and whether the message lands. It does not mean a score.

## Setup (every loop)

- Freeze the current file as `SCRIPT-vN.md` before each version. Generate the script from a content file (`vN_content.py` -> `build_vN.py` -> SCRIPT.md) so word counts, timings and the sentence-to-fact trace are computed, never typed. Edit the content file with python string replace: write_file refuses stale overwrites.
- Run the code gates every round: the episode checker (fact IDs exist, quotes verbatim), the series `check_quotes.py`, the style `score_script.py` numeric rows, and `scripts/ai_slop_lint.py` on the voice text with quotes stripped.
- Run every judge as a fresh process so it cannot see the writer's reasoning: `hermes chat -Q --provider anthropic -m claude-sonnet-5-5 --yolo --max-turns 20 --query-file <brief> > <out> 2>&1`. A round takes about 2 min. The harness lives at `thai-cave-series/ep01-last-normal-day/critic/run_round*.py`.
- Log every round in `## Revision log (vN)`: test results, changes, and rejected points with the reason. Facts beat the judges.

## Tests that work

1. **Cold-viewer retell, run 3 times.** The reader "heard it once", retells it from memory, gives the one idea and what they'd tell a friend, and names a lost/bored line and a swipe line. A separate fresh grader scores the retell, the one-idea answer and the friend answer together against 5-7 key points (the retell alone misses facts viewers remember). Bar: 3/3 get the one idea and all but one key point. Write "YES needs" clauses in the grader rubric, because graders are stricter than the rubric.
2. **The style guide's 20-item checklist, one judge.** A fail must cite a line and a rule; ask again once if it is vague. Adapt items that assume a body-first arrangement when the script is story-first, and log the adaptation.
3. **Story-craft judges, 2 runs, for story-first scripts.** Score tension, clarity, emotional weight and how naturally the inserts arise, 1-10 each, with a "WHY NOT 9+" column marked FIXABLE or FACT-CONSTRAINED. Emotional weight stalls at 6-7 when the sources hold only a few quotes about the people, so a FACT-CONSTRAINED label passes.

Stop when every bar passes in two consecutive rounds. Cap at 4-6 rounds and resolve conflicting feedback by majority across runs, never by one judge.

## Tests that mislead

- **An open 1-10 "how Kurzgesagt is this" rating** plateaus at 7-8 and contradicts itself between rounds (a sentence is too long, then a long sentence is missing; an aside is requested, then called stock). Do not use it as the bar.
- **A blind line-up against real Kurzgesagt excerpts** cannot pass for a dated, real-event, story-first script. The judges spot the genre (the dated opener, the story braided with the mechanism, a sustained metaphor), not the writing quality. Drop it once Sai chooses story-first.
- **The forced "which line makes you swipe" question always names some line,** usually the first explainer sentence of an insert. Count it as a fail only when 2+ retell runs name the same line AND a story judge flags it too.

## When a loop plateaus

Do not run more identical rounds. Read the round outputs yourself, turn the lines the judges agree on into a numbered editorial fix list (move, cut, simplify or reframe each line), and hand that list to the writer for the next version. If two of Sai's own instructions conflict (story-first versus true Kurzgesagt arrangement), ask him which one wins, with a recommendation.

## Retell lessons

- A four-line staccato hook is retold better than one long sentence.
- A countable detail ("twelve pairs of sandals") survives one listen. A bare mechanism sentence does not.
- A cell-level zoom of 3+ sentences, or a metaphor like "molecules like scissors", gets named as the lost line. Keep the cell zoom to one sentence.
- A stated metaphor frame up front ("your body is a city that lives on deliveries") gets named as the swipe line. Let the insert open as a continuation of the story sentence instead.
- The "You would think X. It does not." wrong-foot gets named as the swipe line in story-first scripts. Waive that checklist item for them.
- A vague bridge can carry a key point. Removing one without a clear replacement dropped the water point from 3/3 retells to 1/3, so replace it with a plain statement of the stakes rather than just deleting it.
- Borrowed Kurzgesagt formulas ("Think of yourself as...", "Yes, your liver", "Ok, so...", "We are simplifying") read as pastiche to every judge. Ban them in the checker.
- The scorer's floors (mean sentence length >= 13, connective openers >= 8%, "you" >= 25 per 1000 words) cap a ~445-word script at about 33 sentences. Every new short sentence needs a merge somewhere else.
