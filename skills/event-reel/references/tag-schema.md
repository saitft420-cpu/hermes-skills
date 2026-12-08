---
job: tell
---
# tags.csv fields

Each row is one point. A short clip is one point, keyed `<file>#0.00`, and a whole-match clip
holds 20 or more, each keyed by its in-time. Only what Christian decided is stored; match guesses,
rally candidates and tiers are worked out on each load by `prefill.py`.
A blank `match`, `outcome` or `placement` means Christian never checked the guess: on
Enter the page names unchecked guesses and saves them only on a second Enter, and the
one-key `m` and `j` save them blank.

| Field | Holds | Used for |
|---|---|---|
| `key` | `<file>#<in_s>` | upsert: saving twice leaves one row |
| `file`, `in_s`, `out_s` | the clip and the point's span in seconds | cutting the point |
| `match` | match id from `matches.json` | the stakes line, the bracket |
| `score` | the score when the point started, e.g. `13–14` | the stakes line |
| `shots` | `<t>:<shot>` pairs, space-separated, in time order; a name can hold spaces (`13.77:twoey drive`), so read a pair up to the next `<number>:` | the build strip; each label appears at its hit |
| `turn` | the time of the shot that changed the point | the slow-down, the ember label |
| `outcome` | winner, fault net, fault out, fault other | Christian's rule: in a fault, the last labelled shot is the winning shot |
| `placement` | where the finishing shot went | the shot word |
| `won_by` | the pair, as named in `matches.json` | player cards, points won |
| `build` | build patterns, `|`-separated | coverage, anatomy reels |
| `difficulty` | 1 routine to 5 "a 4.0 player rewinds it" | picking featured points |
| `camera` | clean, partial, missed | dropping points the camera lost |
| `crowd` | quiet, some, loud | sound and the montage |
| `roles` | hook, featured, montage, anatomy, player card, celebration, crowd, face, skip | the cut list |
| `note` | free text | anything the fields miss |

The finishing shot is the last entry in `shots`, so it has no field of its own. Shot names,
outcomes, placements, builds, roles and name aliases live in `tags.vocab.json` and change
without code.
