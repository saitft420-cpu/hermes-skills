---
name: event-reel
description: Use when making a recap, highlight or story reel from footage of an event Christian ran or played in (a tournament, a Pickle Blinders night), or when continuing or restarting one from a handoff, a DIRECTION.md or a tags.csv
---

# Event reel

Christian tags what happened in each clip; the machine works out when. The story comes
from his tags, never from filenames. The 4 Oct Pasingot recap v2 was built from 190
filenames alone and he called it "a bit of everything" that "didn't do each one well".

## The project folder

`content-studio/video-projects/<slug>/` holds two handoff files, both from
`references/handoff.md`:

- `DIRECTION.md`: story, audience, at most 3 visual ingredients, Christian's standing rules,
  kept through a restart.
- `STATE.md`: version, renders, open items, discarded on a restart.

Read both first when continuing. When restarting, read DIRECTION.md, `tags.csv` and
`content-studio/LEARNINGS.md`, and none of the files STATE.md lists as superseded. Files
from an earlier take keep a `take<N>-` prefix so a new BEATS.md never overwrites an old one.

## Steps and gates

| # | Step | Output | Gate |
|---|---|---|---|
| 1 | Direction | DIRECTION.md, using `references/lenses.md` | Christian picks the story; tagging can start then. He approves the ingredients before step 3 |
| 2 | Tags | `tags.vocab.json`, then he tags in the review page | `qa/coverage.md` lists a point at difficulty 3+ with camera clean for each row of DIRECTION.md's running order |
| 3 | Script | BEATS.md from the coverage report, then `animatic.sh` | he watches the animatic |
| 4 | Build | HyperFrames composition, `PROGRESS.md` | snapshots match BEATS.md |
| 5 | Review | full render, `renders/INDEX.md` line | he watches it on his phone with sound |
| 6 | Close | LEARNINGS.md entry, CC issue comment, STATE.md | none |

Step 2 runs in this order: knockout or final matches at full depth, then everything else
with one key each (montage or skip).

## Tools

Run from `content-studio/`, with `P=video-projects/<slug>`:

```bash
bash tools/clip-review/proxies.sh "<source folder>" $P      # 1080p copies, rerun fills gaps
python3 tools/clip-review/manifest.py "<source folder>" $P  # manifest.csv from filenames
python3 tools/clip-review/hits.py $P                        # paddle hits, whole matches too
python3 tools/clip-review/server.py $P 4580                 # http://localhost:4580
python3 tools/clip-review/coverage.py $P                    # qa/coverage.md
```

Check `lsof -i :4580` before starting the server; it may already be running.

The project also needs `matches.json` (id, stage, a, b, score, entered_at), written by a
small project script from that event's score records. Field meanings: `references/tag-schema.md`.

## Visibility while building

Run Studio where Christian can see and touch it: `npx hyperframes preview --port 4570`
from the project folder, in its own terminal pane, with
`content-studio/.claude/launch.json` pointing at the project. Append one line to
`PROGRESS.md` per action. Use `npx hyperframes snapshot --at` for checks and keep full
renders for gate 5. Re-read any file before editing it, because he edits while the agent works.

## Iterate or restart

Sort each of his notes against DIRECTION.md:

- The note asks for a change inside a DIRECTION.md line (timing, a clip swap, a label): iterate.
- The note contradicts a DIRECTION.md line (the story, an ingredient, the hook, the audience):
  update DIRECTION.md with him, write STATE.md, and start a fresh session from the restart
  reading list above.

## Building blocks to load

Load `content-studio:short-form-edit` for the arc, `content-studio:hyperframes` and
`content-studio:hyperframes-cli` for the build. Read `content-studio/LEARNINGS.md` before
step 3.

## Common mistakes

| Mistake | Fix |
|---|---|
| Story read off filenames | Tags first; filenames only seed guesses |
| Every hit pinned to a beat | Only the finishing shot sits on a beat; setup plays at real speed |
| Effects past 3 ingredients | Cut to the 3 in DIRECTION.md |
| Calling it done after frame checks | Gate 5 is his phone watch with sound |
| Studio run headless where he cannot see it | Fixed port, his pane |
| A handoff that restates the chat | Fill the two templates; nothing else carries over |
