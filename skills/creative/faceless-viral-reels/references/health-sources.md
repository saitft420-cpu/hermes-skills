# Health sources: fetching and known maps

## Fetch recipes

- NCBI Bookshelf StatPearls: `web_extract` with `char_limit` >= 50000 returns the full text; a default-size call may return a stub or 403.
- NCBI table pages and some PMC full text block curl (captcha); for closed-access PMC items save the abstract and add a `NOTE:` header line saying it is abstract-only.
- Old NASA NTRS documents: `https://archive.org/stream/<id>/<id>_djvu.txt` gives clean OCR; NTRS PDFs via pdftotext come out letter-spaced and break verbatim quote checks.
- Lint caveat: `ai_slop_lint.py` skips table cells, so also lint the voice lines alone (one paragraph per line) in a scratch file.
- Checker: re-derive word counts, times, hook gates and F-number references from the markdown; tamper-test it on a copy.

## Dehydration (ep01-no-water) source map

- Tipton & Montgomery 2026, Exp Physiol (PMC13140192): ~5% body weight headache/light-headedness; 8-10% weak, faint, thready pulse; death at 15-20% body water; ~3 days in hot climates (citing Wolf 1958); blood volume protected first (so blood-volume visuals start at 8-10%).
- Second sources: NASA NTRS 1974 review (Adolph/Marriott grades; 15% weight or 20% water; 7-10 days temperate, <48 h marching in hot desert), FAO water balance (15-25% body weight), StatPearls Adult Dehydration (ADH/vasopressin, tachycardia, brain-cell shrinkage; mild/moderate/severe grades).
- Not supported for humans: "blood gets thicker" (only a livestock report). Brain volume evidence mixed (small MRI study vs "may swell") -> show cells, not whole brain.
- Folder: `sai-pms/outputs/content/body-extremes/ep01-no-water/` (SCRIPT.md v1, SCRIPT-STYLES.md, sources/, check_quotes*.py).
