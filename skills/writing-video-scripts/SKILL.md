---
name: writing-video-scripts
description: "Use when writing a VSL, explainer or book-summary script."
---

# Writing video scripts

A script is built in a fixed order. Words come last. Each step below has its own block file; read the block before doing the step.

## The order

| Step | Do | Block |
|---|---|---|
| 1 | Name the viewer, the surface, and the one feeling at the end | `blocks/universal/01-insight.md` |
| 2 | Find the insight about that viewer, then the one idea | `blocks/universal/01-insight.md` |
| 3 | Lay out the segments with a time budget each | `blocks/universal/02-structure.md` |
| 4 | Plan the visuals per segment and list the assets | `blocks/universal/03-visuals.md` |
| 5 | Write the voice lines | `blocks/universal/04-copy.md` |
| 6 | Check every claim against a public source | `blocks/universal/05-claims.md` |
| 7 | Stress-test with lenses and a cold read | `blocks/universal/06-stress-test.md` |

For a book summary or any explainer modelled on a reference video (no product to sell), also read `references/book-summary-explainers.md`: it adds a reference-video breakdown step before step 1, replaces block 02's sales arc, holds the two-part format for Sai's book channel, says how to measure the voice's pace before setting a word budget, and covers auditioning voices to match a reference narrator and rendering full reads safely. `scripts/wordcount.py <file> [rates] [--retime]` counts spoken words per beat and re-times the beat headings.

For a named product, also load its folder in `blocks/<product>/` before step 1 (facts, brand, value, open questions). They override nothing in the universal blocks. No product folder yet? Copy `blocks/_product-template.md` into `blocks/<product>/` and fill it from the product's live site and brand kit before writing a line.

Ported from Christian's personal-meta-system (origin/main `dac979e2`, 9 Oct 2026). Client product blocks and example scripts were left out (company-private).

## Output

One markdown file per script, in the project's video folder, with:

1. Frontmatter: `job: persuade`, title, surface, viewer, voice, length, date.
2. The first voice line, alone, as the first line after the frontmatter. The linter reads it as the opener.
3. The block 01 table: viewer, surface, feeling, insight, idea.
4. The segment table from step 3.
5. The visual plan and asset list from step 4.
6. A `## Script` heading, then one `## m:ss · beat` section per beat, each with **Voice.** and **Screen.** (`wordcount.py` splits on `## Script` and crashes without it.)
7. Claims: the block 05 record and the "left out on purpose" list.
8. Still open: every fact or decision only a named person can give. When no person is named, ask who owns it.

Then run `python3 scripts/ai_slop_lint.py <file>`. The file is finished at CLEAN: 0 tier1, 0 tier2 over cap, 0 structural. A structural hit in a script is a failure to fix, never a hint to judge.

## Gates

- Show the person the segment table and the first line before writing the rest. For a long-form YouTube video, also settle the hook (traffic source, title promise, first 5 seconds) with the person first; see the hook section of `references/book-summary-explainers.md`.
- Offer changes as a before and after table, one row per line, and apply only what they pick.
- Never lift a writing ban because the copy is marketing. See `blocks/universal/04-copy.md`.

## Revising one line the viewer finds confusing

Sai's loop when a line "is confusing for viewers who don't know the background":

1. **Name the missing step.** Say which inference the line leaves to the viewer ("a reward that doubles" means the price rise is the seller's income, and that income pulls in new sellers). Each option must say that step out loud.
2. **Brainstorm 5 options** with different approaches (follow one person, put the viewer in the seat, a cause-and-effect chain, short and punchy, a before/after pair). Give word count and seconds at the voice's pace, and say which options set up the lines that depend on this one (a later callback, the next scene's idea). Pick one and say why. What blind readers rewarded on such lines: no repeat of the number the previous sentence just said (it is also on screen), the stat turned into a consequence the next scene needs ("arrest one seller, and the money is still there for whoever takes his place"), one familiar image for the lay viewer, and no stretch past the source (a reported price that doubled is not the seller's pay doubling).
3. **Hybrid round** when he combines two approaches: 5 hybrids, same format.
4. **ai-filter scrub** (skill `ai-filter`). Punchy spoken options trip the same tells every time: a carrier-less closing punch ("It gave him a raise."), "It didn't X. It Y." reframes, verbless pairs ("Same five grams, twice the money."). Fix by tying the punch to the number already in the line; never add a fact to get past the linter. Report the new lengths: the scrub usually makes options longer.
5. **Blind-read ranking** (skill `blind-read`, "Ranking line variants") with the script read from the top up to the slot.
6. Splice the chosen line into the locked voice, never re-voice the rest (vox-motion-edit, "Inserting or replacing lines in a locked VO").

Address the viewer as "you"; never "we/us/our" in narration.

## Common mistakes

| Mistake | Seen as | Fix |
|---|---|---|
| Writing words first | a feature tour: sellers, buyers, file, proof | Steps 1 to 3 before any line |
| Plain report voice | lines a person would not say aloud to a buyer | The insight scene in step 2 sets the voice |
| Lifting the bans for "marketing" | tricolons, "Picture...", a closing beat | The bans hold; see block 04 |
| Naming the product first | the viewer leaves before the problem lands | Product named at about 45% of the run time |
| An unsourced claim | "every firm", "weeks of work" | Block 05: cut it or source it |
| Writing the requester's framing as fact on a contested topic | the ask says "killing quotas" and the line says it, but the sources show testimony about a quota of homes to visit plus rewards per kill | Say only what the strongest source says, in the speaker's own terms. Attribute testimony to a named person with a source tag. Mark a court's pre-trial finding as "substantial grounds", not a verdict. Give the accused's denial the same weight on screen. List the unproven framing under "left out on purpose", and tell the person plainly why |
| Inventing a story frame when the person gave a reference video | a running scene and nine anecdotes, rejected twice before the person asked for the reference's way | Copy the reference's method in our own words (step 0 of `references/book-summary-explainers.md`); ask before departing from it |
