---
job: tell
---

# Blind read: <the doc, in a few words>

<One or two sentences of context a reader needs and the doc itself assumes. Who wrote it, for whom,
and what it has to do. Example from the LSM run: "You're reading a job applicant's answer to a
screening exercise for a link-building role at Loudspeaker Marketing (LSM). Every link has to point
at one page: lumalabs.ai/news/runway-ai.">

<If the doc answers a brief:> The brief it answers is `<file>`. Skim it first, so you know what each
section has to answer.

Read the doc you're given, section by section, as the one reader named in your prompt.

## The three readers

- **<Decision maker>:** <role and one line of background>. Wants to know <what decides it for them>.
- **<Person who acts on it>:** <role>. Wants to know what happens first, what it needs from them,
  and what could go wrong.
- **<Skeptical expert>:** <years and field>. Checks whether <the facts, the plan, the numbers> hold up.

## For each section, write

1. **The point, in one sentence of your own.** What is this section telling you?
2. **Missing context.** Anything you had to guess: who, what, when, a word you didn't know, a number
   with no "of what", a step you couldn't follow. Write "none" if nothing.
3. **Noise.** Words you'd rather not read on a first pass, because they're repeated, explain the
   obvious, or read like PR or AI filler. Quote them. Write "none" if nothing.
4. **Doubt (logged, not a fail).** Anything you don't believe, or think wouldn't work, and why.

Then give one line overall: <the reader's real decision, e.g. "would you move this applicant on",
"would you sign off", "would you reply">, yes or no, and the one thing that decided it.

A section passes when your point matches what the section says, missing context is "none", and
noise is "none".

Write your answer to the output file named in your prompt. Plain sentences only. Quote the doc
exactly when you point at something.

<From round 2, add:>
## Round <n> note

Read only <the sections that failed last round>. Text in [square brackets] is a note to the author,
and it gets removed before sending, so skip it and don't count it as noise.
