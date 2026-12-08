# PH local-history sources: where to look, how to fetch

## Source ladder (most to least trustworthy)
1. **Primary documents:** Blair & Robertson, *The Philippine Islands 1493–1898* (55 vols) via Internet Archive full text `https://archive.org/download/philippineislandNNblai/philippineislandNNblai_djvu.txt` (NN = zero-padded volume). Grep the place name; spellings drift (Dumaguet/Dumaguit), so grep a stem.
2. **Statutes and proclamations:** Supreme Court E-Library (`elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/<id>` for RAs, `/7/<id>` for proclamations) fetches cleanly with curl + browser UA. City charters: the RA gives the approval date; a separate proclamation often fixes the *effectivity* date, which is the date the city celebrates (Charter Day). Quote both.
3. **Footnoted local historians** (university faculty writing in local journals): usually built on Fr. Angel Martínez Cuesta's *History of Negros* (1980) style monographs; they cite the archive, so their footnotes lead to the primary text. Attribute their inferences to them by name.
4. **Peer-reviewed regional journals** (e.g. Philippine Social Science Journal): good for confirming founding dates.
5. **Institutional pages** (university history page, NHCP marker text at `memory.nhcp.gov.ph`): fine for the institution's own dates.
6. **National Museum statements via PNA/Inquirer:** for heritage-structure descriptors (ICP status, "oldest surviving").
7. **LGU and tourism sites:** use only to state what the popular version says; they repeat folk etymologies and copy Wikipedia.

## Fetch notes
- officialgazette.gov.ph refuses curl and the extractor; get the same text from the SC E-Library or lawphil.
- Some LGU/province sites refuse curl (empty file); `web_extract` usually gets them. Check every saved file's size; a 27-byte "text" file is a JS shell, so re-fetch another way before quoting it.
- Strip HTML to text before saving so `check_quotes.py` matches; keep URL and FETCHED on the first lines.

## Dumaguete / Negros Oriental (verified set)
A full verified set (45 claims, 0 quote misses) lives in `outputs/content/why-nations-fail/dumaguete-history/sources/findings-history.md`; reuse it before re-fetching. Core sources: T. Valentino Sitoy Jr., "Dumaguete in Historical Perspective" (Buglas Writers Journal, 2023); Loarca 1582 in B&R vol. 5; RA 327 (July 15, 1948) and Proclamation 93 (effective Nov 24, 1948); Silliman history page + NHCP marker; Ian Rosales Casocot's MetroPost columns (secondary, draws on Aldecoa-Rodriguez 1983 and Sitoy). The belfry build year is disputed across sources (1760s / 1811 / early 1800s + 1867 tiers): do not voice one.
