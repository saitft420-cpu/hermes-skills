<!-- ai-slop-lint: ignore-file — quotes the banned devices in order to describe them -->

# Rhetorical devices in machine prose: inventory, frequency, verdict

*2026-09-18, amended the same night: Christian moved ten devices to banned (attribution as a flourish, prolepsis, concession, callback, litotes, tricolon, the pivot, the significance tag, the reframe, apophasis). Forty devices, classed against the four copy jobs (Show, Prove, Persuade,
Tell). Frequencies measured over 1,425 machine-written markdown files in this repo,
1,313,775 words: feed briefs, daily-execution and thought-analysis reports, session
scratchpads, specs. Chat replies are not in that corpus; where a device lives mostly in
chat, it says so. Companion to `docs/superpowers/specs/2026-09-18-artifact-copy-gate-design.md`.*

Format per entry: what it is · when a writer reaches for it · where it turns up · how
often here · an example in context, then the plain version.

## Banned in every job

**Antithesis.** Two halves of one sentence set against each other, usually `X, not Y`.
Reached for when the writer wants to correct a reading the reader has not made. Seen in
briefs, thought-analysis, spec prose, and nearly every chat reply. Measured: 400 hits,
0.30 per 1000 words, the most common device in the corpus. In context, from a brief:
"The 12:30 chain left a clean open, not a verdict." The "not a verdict" adds nothing the
reader was thinking. Plain: "The 12:30 chain left the ticket open."

**Chiasmus.** Two clauses with the order reversed, ABBA. Reached for at the end of an
argument to make it feel closed. Seen in essay-style specs and chat closings. Measured:
under 5 by hand; the regex cannot see it. In context, mine from tonight: "The rules say
what to remove. The before says what to keep." Plain: "The rules only remove words, so
the structure of the original stays."

**Epigram.** A sentence shaped like a proverb: short, balanced, general. Reached for as
a paragraph's last line. Seen in chat replies far more than files. In context, mine:
"Short was never the goal; being retellable was." Plain: "The goal is that you can retell
it, and short sentences alone do not do that."

**Isocolon.** Consecutive sentences of matched length and grammar, a drumbeat. Reached
for to sound decisive. Seen in chat and in thought-analysis closings. Measured: 0 for the
strict form, but the loose form ("The X does A. The Y does B.") appears in most long
replies. In context: "The linter rejects. The style produces. The lens judges." Plain:
"The linter can only reject text; the output style is what has to produce good text."

**Fragment list.** Comma-separated pieces with no verb. Reached for to sound hard and
compressed. Seen in chat replies and headings. Measured: 1 in files, common in chat. In
context, mine: "One rule, three people, no answer." Plain: "Three people asked and nobody
answered."

**Closing beat.** A paragraph's last sentence, under eight words, carrying no fact.
Reached for by habit; the model has learned paragraphs end on a line. Seen everywhere.
Measured: 21 in files by a strict regex ("That gap is unchanged."), far more in chat.
Plain: end the paragraph on the last fact and do not add a line. Persuade keeps it:
Christian ruled on 9/18 (decision 10) that "You take the meetings." may close a deck's opener.

**Metaphor as argument.** A picture standing in for the claim. Reached for when the
writer has an intuition and no evidence. Seen in specs and thought-analysis. Measured:
155 hits on a short list of tells (engine, muscle, scaffolding, spine, seam, doorknob,
trench coat). In context, mine: "I tore down the house to replace the doorknob." Plain:
"I rewrote the whole README when only four words needed changing."

**Asyndeton.** Commas where "and" belongs, to speed the line up. Seen in bullet-style
prose. Measured: 15 for the three-item form. In context, from a brief: "flagged,
unspecced, unscheduled." Plain: "flagged but not specced or scheduled."

**Zeugma.** One verb serving two objects that do not match, for wit: "he lost the deal
and his temper." Rare here; hand count under 3. Banned because wit is the only reason to
use it.

**Alliteration.** Matched initial sounds: "readers, rules and registers." Reached for in
headings. Hand count under 10. Banned because it chooses words by sound.

**Aposiopesis.** Trailing off with an ellipsis: "and if that fails…". Measured: 2.
Banned because it withholds what the writer knows.

**Apophasis.** Saying a thing while claiming not to: "not to mention the 243 MB of
cache." Measured: 2. Banned; say the thing.

**The reframe.** "Not X. Y." across two sentences, where Y adds no fact. Measured: 7
since the 7/28 ban; it was the sentence that started the linter. Already tier-1 in
spirit, regex hint in the file.

**The significance tag.** A trailing clause claiming weight: "which is a different
state." Already a regex hint since 7/28; 33 hits in the six weeks before 9/7.

**The pivot.** "Here's what that tells me", "but here's the thing." Measured: 2, because
it was banned on 7/28 and the count is what remains.

## Situational: allowed for the job named, performing elsewhere

**Tricolon.** Three parallel items as rhythm. Reached for because three sounds complete.
Seen in decks, landing pages, and every listicle. Measured: 15 in the verb-less form.
Persuade only. In a deck: "Domains, lists, copy: we run all three." In a brief the same
line is padding; write the count instead: "three parts, all run by us."

**Anaphora.** The same opening word across consecutive sentences. Reached for in pitches
to hammer "you." Measured: 4. Persuade only, twice at most. In context: "You bring the
list. You take the meetings." In a brief, it reads as a speech.

**Rhetorical question, unanswered.** A question meant as a statement. Measured: 136
lines ending in "?" across the files, most of them in thought-analysis checkpoint
questions where they are honest questions to Christian, and a minority as transitions.
Persuade only, as the CTA of a cold email, where Bonnier's scripts end on one: "Want the
same setup on your list?" In a brief, a question that is not being asked is a transition
in disguise.

**Hypophora.** Ask, then answer in the next sentence. Measured: 118. Allowed in every
job when the answer follows at once, because it teaches: "Which surfaces? All of them."
It becomes performing when the question is bigger than the answer.

**Analogy.** An extended comparison that explains a mechanism. Persuade freely; Prove
and Tell once, labelled as an analogy. In context, good: "A warmed domain works like a
credit score for a mailbox; new ones start at zero and sending too fast drops it."
Bad: the same sentence with the second half missing, which is a metaphor.

**Hyperbole.** Deliberate overstatement. Banned in all four, but listed here because
Persuade writers expect it. Nowoslawski's rule replaces it: round numbers, ranges, or
nothing, because exact or inflated figures read as bot-written.

**Litotes.** Affirming by denying the opposite: "not a small list", "not incidental."
Measured: 40. Persuade only. In a brief it is hedging: say the size.

**Apostrophe.** Addressing the reader as "you." Required in Persuade (the 2:1 rule).
Tell when the text is a message to a person. Show in labels only ("Work email"), never
"Your Full Name." Prove never.

**Inclusive "we".** Speaker and reader as one party. Persuade at half the rate of "you."
Prove as the authors only. Tell when it is literally true (you and I did the thing).
Show never.

**Climax.** Items in rising order: "one domain, then twenty, then a hundred." Persuade
only. Hand count under 5.

**Polysyndeton.** "And" between every item, to slow the line: "domains and lists and
copy and replies." Persuade rarely. Hand count under 5.

**Parenthesis.** An aside in brackets or commas. Allowed in Prove, Persuade and Tell;
a status update can carry one: "(We are currently on a free trial that expires on
Friday)". Not in Show; a label has no room for an aside.

**Ethos appeal.** Citing standing. Prove as a citation, Persuade as a case study ("31
meetings for LegacyPoint"). Never in Tell as "as an expert."

**Callback.** Referring to something said earlier: "the same 7/28 rule." Allowed in
Prove, Persuade, Tell. Show has no earlier.

**Understatement.** Saying less than the fact supports: "31 meetings is not bad."
Persuade only, and Braun's detachment is the reason it works there.

**Metonymy.** The container for the thing: "Linear says", "the vault holds." Persuade
and Tell, because it is how people talk. Prove wants the actual agent named.

## Allowed in every job

**Exemplum.** A concrete case for a general claim. This is the carrier itself: "Draft
4412 went out at 10:10 pm with an empty To field."

**Enumeratio.** A numbered or bulleted list of real items. Order and count are facts.
Becomes a tell only when the count is three for rhythm rather than because there were
three.

**Definition.** Naming a term the reader may not know. Required by the no-jargon rule:
"carrier, the fact a sentence stands on."

**Concession.** Granting the other side before answering: "Bonnier says 50 words, and a
deck slide is not an email." Shows the reasoning.

**Prolepsis.** Answering the objection before it is raised: "docx looks like it needs a
library; zipfile reads it." Saves a round trip.

**Attribution.** Who said it and when. "Dana said at 7:48 am." The sentence rule.

**Correctio, plain.** Fixing an earlier fact outright: "I said three words; the floor is
two." Allowed when it corrects a fact. It becomes the reframe when it corrects a mood.

**Imperative.** A direct instruction: "Run the script." The only voice for steps and
buttons.

**Plain simile.** "Like X" where X is a real comparable: "the docx reads like a zip
because it is one." Sets the picture beside the fact rather than in place of it.
