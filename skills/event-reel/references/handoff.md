---
job: tell
---
# Handoff templates

Two files in the project folder, split so a restart keeps DIRECTION.md and drops STATE.md.
On 6 Oct 2026 Christian pasted two generic handoffs and then had to retype
the whole direction by hand. Copy the blocks below and fill every slot. A slot with no
answer yet says "open" and names who decides it.

## DIRECTION.md (survives a restart)

```markdown
---
job: tell
status: draft | approved by Christian on <date>
---
# <Event> reel: direction

## The story
<One paragraph. Who, when, what was at stake, how it ends. Name the people and the numbers.>
<Which clips make this possible, and which stories the footage cannot carry, with counts.>

## Who it is for
<The viewer, and Christian's own words about what would lose them.>

## Ingredients (3 at most)
1. <Ingredient>: <what it does on screen, and why this event>
2. ...
Kept from earlier work: <layout, safe zones, fonts, palette, with values>
Dropped: <what earlier versions had and this one does not>

## How a featured moment plays
<The structure each featured point or moment follows, with on-screen and sound columns.>

## Standing rules
- <Every rule Christian stated, in his words where possible, with the date he said it>

## Running order
| Time | Part | Source |

## Side pieces
<Shorter reels that reuse the look.>

## Open for Christian
- <Question, with the options and what each one changes>
```

## STATE.md (a restart discards it)

```markdown
---
job: tell
---
# <Event> reel: state, <date and time>

| | |
|---|---|
| Step | <1–6 from the event-reel skill> |
| Latest render | <path, length, loudness> or none |
| CC issue | <CC-nn> |

## Done
- <What is true now, with numbers and paths>

## Superseded
<Files from earlier takes in this folder, renamed `take<N>-…`. Never read them for direction.>

## Open
- <Item>: <who decides or what blocks it>

## Next action
<One sentence a fresh session can start on.>
```

## Rules for both

- Write what is true now, and put each decision in with its date and who made it.
- Never paste chat transcript. If a fact only lives in chat, it goes in one of these two
  files or it is lost.
- When the session ends, STATE.md gets rewritten and DIRECTION.md gets touched only if
  Christian changed the direction.
