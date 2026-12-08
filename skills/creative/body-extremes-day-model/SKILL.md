---
name: body-extremes-day-model
description: Use when scripting day-by-day body-extremes videos.
---

# Body-extremes day-by-day script with a sourced model

Worked example: `outputs/content/body-extremes/ep01-no-water/` (`model.py`, `MODEL-RESULTS.md`, `SCRIPT-DAY-BY-DAY.md`, `check_quotes_dayx.py`).

## Order

1. Find the real, current event first (news search with the month in the query). Save pages to `sources/<slug>.txt` with `URL:` and `FETCHED:` lines. Keep the event honest: if it did not reach the extreme, voice "Now imagine" and put a WHAT IF chip on screen.
2. Build the model in stdlib Python with every parameter tagged to a saved source; label judgement calls as such. Report low / mid / high plus a reference run at comfortable conditions to check against the survival numbers in the sources.
3. Track the units the sources use separately (% body weight vs % body water). Convert with the body-water fraction and flag where one source's ladder overlaps another's.
4. Write the script so the checker can parse it: beat table with a time column, one voice line per row; fact table `| # | Claim | quote | source file | URL |`; a line-to-fact mapping table. The checker re-computes timing, quote matches and every number the voice or fine print states.
5. Lint with `scripts/ai_slop_lint.py` until CLEAN. Video timestamps like `0:08` trip the am/pm hint: write `8 s` in prose.

## Fetching pitfalls (this machine)

- `web_extract` can fail keyless (403) or drop the middle of a page as `...`; retry with `char_limit=9000`, and check the saved file contains the sentence you plan to quote.
- PIA, Inquirer, NCBI and FNRI block `curl`; `web_extract` usually works for the first two and for FNRI PDFs. Government PDFs that curl does fetch: `pdftotext -layout`.
- The browser tool may be unavailable (real-profile toggle); do not plan on it.
- NAP.edu chapter pages come through plain curl with a browser UA and hold full IOM tables.

## Modelling lessons

- Metabolic water lowers the water deficit but not the scale loss (fuel mass leaves as CO2 and water).
- Heat load is the weakest input: use a heat-balance identity (energy x share lost by evaporation / 2.43 kJ per g) and show a sensitivity table instead of claiming precision.
- The model ran 1-3 days faster than Adolph's 1947 shade table; say so in the results file.
- Adding sources to the shared `sources/` folder makes older checkers fail on "saved source not cited". Warn the user; do not edit the older files.
