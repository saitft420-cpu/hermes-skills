# Real-event thriller episodes (day by day, inside / outside)

Use for a real survival or rescue event told as a multi-episode, day-by-day thriller (the Tham Luang cave series is the worked example in `body-extremes/thai-cave-series/`: DAY-LEDGER.md, SERIES-PLAN-THRILLER.md, ep01-thriller/, ep02-thriller/).

## Order of work

1. **Day ledger first** (`DAY-LEDGER.md`): one row per day from the day before the event to the end, with columns date | OUTSIDE (dated events, numbers, decisions) | INSIDE | clock/stakes | fact IDs | confidence. Mark inside events "undated, told later" unless a source dates them. Survivors' accounts are usually given afterwards and carry no day numbers.
2. **Series plan from the ledger**: per episode, the day range, the question, the inside/outside map, the ticking clock, the cliffhanger line and the fact IDs.
3. **Episode pipeline**: copy the previous episode's `content.py` -> `build` -> `check` -> `critic/run_round.py` and change only the gates, key points and judge intro. The checker rejects a day number on an UNDATED card and a DAY counter that goes backwards.
4. **Drafting several episodes at once**: split them across two parallel children with disjoint folders. For example, one child does the fixes to earlier episodes plus Ep 4-5, and the other does Ep 6-7. Tell each child which folders the other owns and forbid touching them. Name the exact frozen filename per folder (`SCRIPT-v6.md`, …) so the two never collide. Give each child the previous episode's last line, so its cold open and cliffhangers connect.
5. **Recovering an interrupted delegation** (the result reads "owner exited… outcome unknown"): before relaunching, check `find <series> -newer <last SCRIPT.md>`, the frozen `SCRIPT-v*.md` list and `check_quotes.py`. If only checker outputs changed, re-dispatch the same briefs with a first line saying the previous attempt was interrupted before changing anything, so start fresh. If files did change, list them in the brief as done but to be re-verified.

## Arrangement rules

- **Date only what the sources date.** Undated inside beats get an "UNDATED · TOLD LATER" card, or the source's own relative phrase ("some days in"), never a day number. Invented dates are the first thing hostile commenters check.
- **Give each day a different shape**: an object travels, a stopwatch, the floor drops, a message, relief with a cost, a day that goes right. Judges read three days of "rain rises, rescuers held back" as repetition, and no rewording fixes it; re-split the episodes instead (move a day into the next episode's cold open).
- **Stakes in line 1, the question right after the payoff.** Cold viewers who missed the previous episode need who and how many in the first sentence.
- **Group one night's inside beats together.** Bouncing inside, outside, inside, outside within a single night reads as tangled; split a long outside run into short beats with different cards.
- **Irony needs both halves sourced**: a hope in someone's own words ("in the morning officials would look for us") followed by the dated outcome ("the morning they waited for comes, and nobody reaches them").
- **Pair every official quote with a person's line** (survivor, parent, rescuer) in the next sentence. Unpaired official statements and statistics are the swipe line every time.
- **Never stack three attributed quotes in one beat.** The human quote needs space and a hold. Cut long quotes to their strongest two verbatim sentences; a quote with no referent ("something positive") stalls, and so does a four-sentence one.
- **Make it clear whose post or statement it is** ("The Navy posts:"). Gloss a unit or acronym on the on-screen card, not in the voice, because a spoken gloss reads as a stacked aside.
- **Skip side rescues that resolve within a day.** They cost a whole day's retell for no payoff.
- **Cards must not repeat or pre-empt the voice.** A card that states the next beat's event spoils it.
- **Ending**: a forward-pointing line about tomorrow ("Tomorrow, the rain gets worse.") or an interval the viewer can compute ("It is Sunday night, and the two divers have been gone for nine hours."). Never end on a death, and never reveal the next episode's turn.
- **Body lines stay out of the lecture register.** "Weeks without food, days without water" as a general statement gets named as the lost line; carry it as a quote or an official's line, or hold it for the episode where it raises a stake.

## Testing

Use the retell test from `script-test-loops.md` plus two thriller judges, each scoring hook, tension, clarity, momentum (would you watch the next episode?) and emotional weight, with FIXABLE / FACT-CONSTRAINED reasons. Fix only what both judges name. Retell scores swing 2-3 points on identical text, so keep each round's content in `snapshots/` and report both scores when the retell and the judges pull apart.
