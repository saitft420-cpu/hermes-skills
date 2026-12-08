---
name: four-sides-council
description: Run a decision through the Four Sides council — four isolated seats (Ego INTP, Subconscious ESFJ, Shadow ENTJ, Superego ISFP) deliberate in parallel, a chairman synthesis renders the verdict. Use when Christian says "run this through the council", "council this", "four sides", or asks to pressure-test a decision he owns. Decisions only — not study questions; the council exists to produce verdicts that get acted on.
---

# Four Sides Council

A decision instrument, not a study surface. Four seats modeled on the four sides of Christian's mind (CSJ/Beebe lineage, grounded in `knowledge/corpus/typology/`) argue a live decision from genuinely different reasoning procedures, in isolated contexts, and a chairman synthesis picks a real answer. Every run lands in the ledger with an acted-on column — that column is the point.

## Rep-1 scope (deliberate)

Parallel opinions → chairman. No anonymized peer review, no debate rounds yet; those are rep-2 features, added only if rep 1 shows the seats sound like four minds rather than one model in four hats. Do not add mechanics mid-run.

## Protocol

### 1. Gate

Confirm the input is a decision Christian owns, with at least two viable options and real stakes. If it is a knowledge question, say so and decline the council format. If the decision is underspecified (no options, no constraint, no deadline), ask for the missing piece before convening — one question, not an interview.

### 2. Frame

Create the session directory: `scratchpads/council/YYYY-MM-DD-<slug>/`.

Write `00-question.md`:
- The decision, restated neutrally — strip the emotional lean and any framing that presupposes an answer
- Options on the table (including "do nothing")
- Hard constraints and the real deadline
- Pointers to at most 3 context files the seats may read (paths only, choose the most load-bearing)

Before dispatching the seats, run `/lens thinking-tools select "<the decision in one sentence>"` and surface the entries it returns inline. A run that matches nothing still answers in prose, naming the closest entry and what the inventory lacks; when it returns no entries, surface none of that and carry on. What you do surface goes to Christian in the conversation and never into `00-question.md`; the seats reason from their own procedures.

### 3. Dispatch — all four seats in ONE message, parallel

Launch four Agent calls in a single message (isolation is the mechanism; sequential dispatch lets earlier seats bleed into the orchestrator's phrasing of later ones):

| subagent_type | writes to |
|---|---|
| four-sides-ego | `<dir>/ego.md` |
| four-sides-subconscious | `<dir>/subconscious.md` |
| four-sides-shadow | `<dir>/shadow.md` |
| four-sides-superego | `<dir>/superego.md` |

Each prompt is identical apart from the output path: the path to `00-question.md`, the output path, and nothing else — no summaries of the question, no hints of your own view. The seat definitions carry their own procedure.

**Fallback (required knowledge):** the Agent tool's type registry is snapshotted at session start, so seats added or edited mid-session won't resolve as `subagent_type`. If a seat type errors as not found, dispatch `general-purpose` agents instead, each with the prompt: "Read `skills/four-sides-council/agents/<seat>.md` and adopt it in full as your role instructions. Then follow its Procedure with question file `<dir>/00-question.md` and output path `<dir>/<seat>.md`." Isolation and structure are preserved; only the registration route differs.

### 4. Chairman synthesis — in the main loop, never a subagent

When all four opinion files exist, read them and write `<dir>/verdict.md`:

```
# Council Verdict — <decision>
## Stance tally
(four STANCE lines, verbatim)
## Where the sides agree
## Where they clash
(label each clash: VALUE TENSION — both sides valid, priorities differ — or ERROR CATCH — one seat found a flaw)
## Verdict
(a real answer, not "it depends"; the chairman may side with a minority if its reasoning is strongest, and must say so when it does)
## What you lose
(the strongest dissent, preserved in its own terms — the cost of following this verdict)
## First move
(one concrete action inside 48 hours)
```

Chairman rules: pure judge — weigh and pick, add no new arguments. Never average four positions into a vague middle. If the seats split 2-2 with no error-catch to break it, present the tally and the tension to Christian instead of forcing consensus.

### 5. Ledger

Append one row to `scratchpads/council/LEDGER.md` (create with header on first run):

```
| date | decision | verdict (one line) | tally | acted-on |
```

Leave `acted-on` blank at run time. On every later council run, check prior blank rows and ask Christian to fill them — an unfilled column after two runs is the F4 pattern (framework as analgesic) showing up in the council itself, and should be said out loud.

### 6. Deliver

Inline: the stance tally, the verdict, what you lose, and the first move. Point to the session directory for the full opinions. Do not paste all four opinions into the conversation.

## Seat integrity

- Seats never see each other's output, the conversation history, or the orchestrator's opinion.
- Do not soften a seat's mandate because its expected answer is inconvenient.
- If a seat returns without its STANCE line, re-dispatch it once with the same inputs; do not write its stance for it.

## Grounding

Seat definitions live in `agents/` beside this file (registered via `.claude/agents/` symlinks). Their derivations trace to `knowledge/corpus/typology/wiki/` (intp-ardent.md, csj-four-sides-of-the-mind.md, functions/) and `sources/csj-intp/analysis/core-knowledge.md`. When the wiki's four-sides articles deepen, update the seats from the wiki — never the other way around.
