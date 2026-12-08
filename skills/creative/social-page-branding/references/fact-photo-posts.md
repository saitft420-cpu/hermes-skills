# Educational photo posts ("Alam nyo ba?" and infographic formats)

Feed size 1080x1350. Layout grid used in the Bakit Nga Ba? kit: coral "ALAM NYO BA?" pill at (72,72),
headline from y 170, art/body y 400-1100, source line y ~1172 (one line, <=95 chars), footer lockup bottom 56.

## Formats (each teaches with no caption needed)
| Format | Works for | Build note |
|---|---|---|
| Big number | One striking count or duration | Number 200-300 px Fredoka yellow; a dot field or mascot row fills the empty quadrant |
| Timeline infographic | A rule that changed over centuries | Vertical dashed spine, 4 stops max, step ~185 px; colour stops by meaning (yellow PH, coral extraction, teal fix) |
| Scale comparison | Two thresholds (3 ha vs 300 ha) | 1 square vs a 10x10 grid + "1 kahon = X" legend; never let the grid push body text into the legend line |
| Myth vs fact + word origin | A common misunderstanding of a term | Coral struck-through "Akala ng marami" box, teal "Ang totoo" box, etymology in the headline |
| 3-panel komiks | A single sourced anecdote | Pill mascots with moods (smile/sad/shock/think); art in the top 2/3 of each panel, caption in the bottom band only |
| Quiz | Driving comments | 3 options A/B/C, answer + source posted as first comment; keep distractors plainly wrong-sized |
| "Kung taga-... ka noong ..." | Daily life under a system | 3 colour-barred bullets, one sad mascot; name the primary witness (e.g. Salazar's 1583 report) |
| Waffle chart pair | Concentration ("2.7% own 2/3") | Two 10x10 grids side by side (the resource vs the people), legend under each |
| Before/after bars | A share that changed (49% to 7%) | Two vertical bars on one baseline, value on top, plain-ratio line under ("1 sa 2, naging 1 sa 14") |
| Then-vs-now bars | Two countries, two years | One horizontal-bar block per year, each scaled within its block; print the unit + "hindi naka-adjust sa inflation" for nominal money |
| Quote card | A memorable phrase by a historical figure | Giant coral open-quote, the phrase at ~120 px, then who said it about what, plus who commissioned/opposed |
| 1,000-dot field | A tiny share (<0.4%) | 40x25 dots, lit dots + dashed ring at the SAME row/col (index = row*cols + col), "1 tuldok = 0.1%" legend |
| On paper vs in reality | Rule vs witness account | Teal "Sa papel" box and coral "Sa totoo" box with the witness quote |
| Dot ratio | Limit vs actual (300 vs 1,200) | Rows of dots, "1 tuldok = 10 tao" |
| Receipt | Stacked charges | Cream receipt card rotated ~-1.5deg, line items + coral total; note "nadagdag sa paglipas ng panahon" when items weren't simultaneous |
| Prop illustration | A punishment/object (cepo, timbangan) | Draw the object so it reads without the caption (stocks = frame posts + board with a neck notch over the mascot); check at full size |
| Pin list | Several places/events | Coral map pins, yellow place + year, one-line event each |

## Copy rules (on top of the civic-page content rules)
- Hook word is the user's phrasing ("Alam nyo ba?"), Taglish, one highlighted phrase per post (yellow marker).
- Say what the source counts, not more: a population derived from tribute counts is "nasa ilalim ng", not "nakalista".
- Two sourced facts on one card sit side by side ("Sakop ng batas: 2%"), never joined with "kaya/resulta" unless the
  source links them.
- Undated anecdotes get the century ("Noong 1500s"), never a guessed year.
- No schedule promises in CTAs ("Nasa comments ang sagot", not "Sasagutin namin bukas").
- Fredoka lacks ₱ ≈ ≠ →; set those in Nunito or write them out.
- Source lines carry only what you verified: author, year, title. Never print a guessed page number or a cited
  work's year you haven't checked, because a wrong citation detail is the easiest thing for commenters to attack.
- A rule from another context (Spain's limit for the Americas) is shown as a contrast, never as a law that was
  broken here, unless the source says it applied.

## When the user asks for more samples
Deliver ~10 NEW formats, not variants of earlier ones, all on the same `build.py` (append a batch section). Re-verify
every number against the primary text (grep the PDF/Gutenberg text) even when it's already in a fact table; then
add a batch table to `SOURCES.md` and a separate contact sheet for the batch. Close by suggesting 3-post mini-series
that group the samples by topic (e.g. land reform, tribute), which turns samples into a posting plan.
