# Source fetching, quote checking, lint quirks

## Fetch recipes

| Site | What works |
|---|---|
| BBC, CNN, Guardian, Straits Times, LA Times, Medscape, Live Science, Wikipedia | Plain curl with a browser UA, then a stdlib HTMLParser text strip. |
| NAP.edu (IOM tables) | Plain curl with a browser UA. |
| NEJM, Reuters | `web_extract`. For Reuters, a Wayback copy or the Reuters text carried by Euronews or Straits Times also works. Say which in the file header. |
| PIA, Inquirer, FNRI | `web_extract`. |
| NCBI Bookshelf / StatPearls | `web_extract` with `char_limit` >= 50000. A short second call may return a stub. |
| PMC full text | NCBI efetch (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=<PMCID>&retmode=xml`), then strip tags. For closed access, save the abstract and add a NOTE: header. |
| Old NASA NTRS documents | `https://archive.org/stream/<id>/<id>_djvu.txt`, because the PDF through pdftotext is letter-spaced and breaks quotes. |
| PDFs | `pdftotext` without `-layout` for tables (layout interleaves the columns). Use `-layout` for prose. |
| Kurzgesagt or other YouTube transcripts | `yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs en --sub-format vtt`, then strip the VTT to plain text. |

- Check that the saved file actually contains the sentence you plan to quote, because `web_extract` can elide the middle as `...`.
- Each series folder keeps its own `sources/`. Adding files to a shared `sources/` makes older checkers fail on "saved source not cited", so copy the files instead of sharing the folder.

## Checker spec (`check_quotes.py` per episode or series)

- Source headers are present.
- Every fact and disputed quote is verbatim (normalise dashes, quotes and whitespace).
- Every fact ID cited in the beats exists, and every saved source is cited.
- The beat voice equals the voice block.
- Timing is computed: words at the target wpm plus 0.3 s gaps, against the length band, the payoff and open-loop gates, and the question time.
- Tamper-test it on a copy: alter one quote and confirm it fails.
- Generate the markdown from data (Python dicts), so word counts, times and fact refs never drift.

## Lint (`scripts/ai_slop_lint.py`)

- It skips tables, fences and blockquotes, so lint the voice lines separately as a plain file.
- Write `9 s`, not `0:09`, in prose, because clock strings trip the am/pm hint.
- Split thin sentences. A three-adjective run trips tricolon, and two parallel openers trip isocolon-pair.
