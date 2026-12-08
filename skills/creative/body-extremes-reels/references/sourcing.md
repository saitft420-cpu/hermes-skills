# Fetching and saving sources

Save each source as `sources/<slug>.txt` with the first lines `URL:` and `FETCHED:`. Add a `NOTE:` line when the saved text is partial (abstract only, extractor elisions). Before you quote, check that the saved file actually contains the sentence.

| Site | What works |
|---|---|
| BBC, CNN, Guardian, Straits Times, LA Times, Medscape, Live Science, Wikipedia, NAP.edu (IOM tables) | `curl` with a browser User-Agent, then strip tags with stdlib HTMLParser |
| NEJM, Reuters, PIA, Inquirer | `web_extract`; say so in the header |
| NCBI Bookshelf / StatPearls | `web_extract` with `char_limit` ≥ 50000. A plain second call may return a stub. |
| PMC full text | NCBI efetch: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=<PMCID>&retmode=xml`, then strip tags. Closed-access items give metadata only, so save the abstract and add a NOTE. |
| Old NASA NTRS reports | `https://archive.org/stream/<id>/<id>_djvu.txt`. pdftotext on the NTRS PDF letter-spaces the words and breaks verbatim matches. |
| Government PDFs | `pdftotext`. Use `-layout` for prose, and omit it for tables, where layout interleaves the columns. |

`web_extract` can drop the middle of a page as `...`. Retry with a different `char_limit` and re-check the quote.
