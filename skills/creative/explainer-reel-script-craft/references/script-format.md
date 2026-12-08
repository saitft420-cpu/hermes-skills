# Script file format

One JSON file per script. The checker reads it, and the voice and storyboard steps take their lines from it.

```json
{
  "episode": "What Happens If… Ep 2 · whale",
  "goal": "After watching, the viewer understands that ___.",
  "fact_table_from": "/abs/path/to/SCRIPT-*.md with the fact-check table",
  "sources_dir": "/abs/path/to/sources",
  "extra_fact_rows": ["| 32 | claim | “verbatim quote” | Source, date, [slug](sources/slug.txt), URL |"],
  "title": "≤ 8 words, shares a key word with the premise",
  "chip": "one small fact chip or null",
  "first_frame": "what is on screen and moving at 0.0 s",
  "beats": [
    {"type": "premise", "voice": "...", "facts": [1]},
    {"type": "answer", "answers_hook": true, "voice": "...", "facts": [6]},
    {"type": "turn", "voice": "But ...", "facts": [2]},
    {"type": "step", "label": "1 · LUNGE", "voice": "...", "facts": [9]},
    {"type": "proof", "voice": "...", "facts": [17]},
    {"type": "takeaway", "voice": "...", "facts": [23]},
    {"type": "loop", "voice": "..., ", "facts": [1]}
  ]
}
```

**Fields:**
- `fact_table_from` points at a markdown file whose fact table rows look like `| N | claim | “quote” | source with [slug](sources/slug.txt) |`.
- The checker writes `<script>.md` (voice lines + used fact rows) beside the JSON and runs that page's `check_quotes.py` on it, so the page folder needs `check_quotes.py` next to `fact_table_from`.
- `facts` on every beat lists the rows it relies on. A `takeaway` without facts fails.

**Beats:**
- One beat is one voice line. The real-take run matches beats to the timeline's lines in order, so `narration.py` LINES must follow the beats one to one.
- Allowed `type` values: `premise`, `answer`, `turn`, `step`, `proof`, `takeaway`, `payoff`, `loop`, `tease`. A `cta` type exists only to mark an old script's spoken ask; it fails rule 11.

**Optional top-level keys:**
- `"ending": "tease"` makes rule 19 expect a last `tease` beat: one sentence starting "Next", with the video ending at most 1.5 s after it. Unset, it means `"loop"`, and the voice tool wraps `previous_text`/`next_text` around the loop.
- `"steps_range": [lo, hi]` widens rule 7 (default `[2, 3]`) for a longer cut Sai approved. The whale's 2-minute cut uses `[2, 8]`.
- `payoff` beats (rarity and the name, the aftermath, the injuries) sit between `proof` and `tease`, and each one needs fact rows like any other line.

Worked examples: `sai-pms/.scratch/script-craft/prototype/ep02-craft.json` (loop), and `what-happens-if/ep02-whale/SCRIPT-CRAFT-v7.json` (flash-forward lead-up, payoffs, tease).
