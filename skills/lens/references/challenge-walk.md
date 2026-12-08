# Challenge walk — adversarial pressure-testing through the framework

The challenge mode stress-tests a claim by letting the framework attack it from several principled angles, one per pass, pulling real framework content for each critique. It is *not* generic skepticism turned up louder each round — it is the framework's own internal tensions, aimed at the claim.

Two ways to run it:

- **Quick walk** — one conversation turn, all passes in sequence. Good for a fast gut-check.
- **Deep loop** — driven by the ralph-loop plugin, one pass per iteration, deepening each time. This is the headline mode: it externalizes the challenge into an iterating loop that keeps coming back at the idea. Use this when the user wants the idea genuinely worked over.

Both share the same passes. They differ only in orchestration.

---

## The passes

Ground every critique in retrieved framework content. When a pass needs specifics, read the relevant wiki page or query the index — do not improvise the framework's voice.

### Pass 0 — Claim intake and home detection

Restate the claim in one sentence. Then run the `classify` machinery on the *claim itself*: which stage's worldview does this reasoning come from? Record the home stage N and why. (Example: "optimize the entire system at once" reads as Stage 7–8 — systems-thinking, designing for the whole.)

### Pass 1 — The ±1 critique

The framework's ±1 perception rule says only the immediately adjacent stages can actually "see" a claim. Pull the stage N−1 and stage N+1 pages, plus `dynamics/transitions.md`.

- **From N−1 (the stage below):** what does the claim look like from the stage that hasn't yet reached it? Usually it reads as "crazy" or detached. That reaction is data — it often marks where the claim has left ordinary intuition behind.
- **From N+1 (the stage above):** what does the next stage see as *this* claim's blind spot? The transition trigger N→N+1 is exactly the weakness that makes the claim insufficient. (xandros documents each trigger in the transitions table.)

### Pass 2 — The oscillation-pole critique

Each step flips individualist ↔ collectivist. Pull the opposite-pole stage at similar developmental height and let it object. The framework already names these frictions: Stage 5 (individualist) sees Stage 6 (collectivist) as soft; Stage 6 sees Stage 7 as detached; Stage 7 sees Stage 8 as grandiose. Aim that orientation-conflict at the claim.

### Pass 3 — The pathology critique

Pull stage N's own "Pathologies and shadow" section and `dynamics/pathologies.md`. Every stage has a signature failure mode. Apply it to the claim: if the claim is Stage 5, does it ride the "hospice on a speeding train"? If Stage 7, does it dissolve into relativist detachment that never commits? The claim is most vulnerable to its *own* stage's pathology, not to attacks from outside.

### Pass 4 — The gap check

Query the gap register. If the claim leans on territory the framework's author never addressed (`[A]`), flag it: the framework has no standing to either support or attack the claim here. This keeps the walk honest — it stops the framework from pretending to a position it doesn't hold. For xandros, watch for Stage 10 pathologies, the self-reference paradox, and named historical mappings.

### Pass 5 — Synthesis

Honest tally. Which critiques landed, which the claim survived, and what would have to be true for the claim to hold. Resist a tidy verdict; the useful output is a sharper claim or a named unresolved tension, not a score.

---

## Quick walk

Run Pass 0 → 5 in one turn. Keep each pass to a few sentences. Cite the pages/q-files each critique came from. End with the synthesis.

---

## Deep loop (ralph-loop driven)

The ralph-loop plugin re-feeds the *same prompt* each iteration and relies on files + git history to carry state forward. So the deep loop keeps its state in a session file and advances one pass per iteration.

### Setup

1. Pick a slug for the claim and create a session file at `scratchpads/lens-challenge-<slug>.md` with this skeleton:

   ```markdown
   # Challenge walk: <one-line claim>
   Lens: xandros | Started: <date>

   ## Pass 0 — Home detection
   <!-- TODO -->
   ## Pass 1 — ±1 critique
   <!-- TODO -->
   ## Pass 2 — Oscillation pole
   <!-- TODO -->
   ## Pass 3 — Pathology
   <!-- TODO -->
   ## Pass 4 — Gap check
   <!-- TODO -->
   ## Pass 5 — Synthesis
   <!-- TODO -->
   ```

2. Launch the loop. The prompt instructs each iteration to advance exactly one pass:

   ```
   /ralph-loop "Read .claude/skills/lens/references/challenge-walk.md and the session file scratchpads/lens-challenge-<slug>.md. Load the xandros lens (.claude/skills/lens/lenses/xandros.md) and its core-knowledge. Find the first pass still marked TODO and complete ONLY that pass: replace its TODO with the critique, grounding it in retrieved wiki/corpus content and citing pages/q-files. If a later pass would deepen an earlier one, you may add a dated sub-note to the earlier pass instead. When Pass 5 (Synthesis) is written and every pass is filled, output the completion promise. Honor all hard constraints in .claude/skills/lens/lenses/xandros.md — especially gap discipline and the cricket-bat rule." --max-iterations 6 --completion-promise "CHALLENGE WALK COMPLETE: all passes and synthesis written to the session file"
   ```

   - `--max-iterations 6` covers the six passes; raise it if you want the loop to keep deepening after a first full pass.
   - The completion promise is a hard gate: it may be output ONLY when the session file genuinely has every pass filled and a real synthesis. Never emit it early to escape the loop.

3. When the loop completes, read the session file back and present the synthesis. Offer to keep the file or delete it.

### Why a session file (not pure in-context)

ralph-loop's whole mechanism is "feed the same prompt back and let the model see its prior work on disk." The session file *is* that prior work. Without it, each iteration would start cold and repeat Pass 0. The file also gives the user a reviewable record of how the idea was worked over — which is half the value of running the deep loop instead of the quick walk.
