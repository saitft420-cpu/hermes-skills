<!-- ai-slop-lint: ignore-file — quotes the patterns in order to name them -->

# Layer 2: judgment

*Part of the ai-filter skill, `.claude/skills/ai-filter/SKILL.md`.*

The regex hints in the SKILL.md label table are candidates. This pass decides them and applies the rules no
regex reaches.

**The reframe.** "Not X. Y." where Y introduces no fact. Its whole job is correcting how
the reader was about to read the previous sentence.

> Not worse. Unmentioned, which is a different state and a quieter one.

Nothing enters. Say what happened: *nobody wrote anything about his body for 48 hours.*

**The significance tag.** A trailing clause claiming importance without evidence: "which
is a different state", "and that matters". Cut it, or put the evidence there.

**The sentence rule.** Every sentence carries a person, a time, a number, or something
somebody said. Could you say it across a table without sounding like a report? Person
first, active voice. One idea per sentence. Name the thing, not the category: "Dana",
not "the stakeholder"; "August 4", not "the deadline".

From the writing style guide (`skills/write/references/style-guide.md`), applied to
briefs and replies as well as essays since 9/7:

- **Observed versus inferred.** A brief says what it saw and marks what it inferred. "He
  sent 15 messages in the 4:00 am hour" is observed. "He was avoiding the shift" is
  inferred, and carries its hedge or its evidence. Never write a reading of his day in
  the grammar of a fact about his day.
- **A claim never outlives its evidence.** When a number is cut from a sentence, the
  confidence goes with it. "An offer that already converts" stood on a metric that had
  been removed (the 9/5 JD pass).
- **No coined names, no self-labelling.** Name a pattern when it is validated. Titles
  come from the story; "Systems Midwife" (2025-10-03) is the example of what not to do.
- **Epistemic weights.** "I think", "seems like", "evidence suggests" mean different
  things. Use the one you mean.
- **Certainty needs backing.** The `certainty` hint marks the candidates; the judgment is
  whether the evidence is in the sentence or right beside it.

The rest of the structural catalogue: lists of exactly three as rhetoric; more than two
consecutive paragraphs opening the same way; claim, explanation, example repeated rigidly;
manufactured transitions; rhetorical questions as the main transition; em dashes past
three per 1000 words or used for a dramatic pause.
