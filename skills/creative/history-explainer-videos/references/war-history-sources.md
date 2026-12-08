# War / battle history: sources, fetch routes, myth-check

## Source ladder (Korean War / PEFTOK; same shape for WWII)
1. **US Army Center of Military History official histories** (built on unit journals, give hour-by-hour times and unit names): e.g. Mossman, *Ebb and Flow* (CMH 20-4, Nov 1950–Jul 1951); Villahermosa, *Honor and Fidelity: The 65th Infantry in Korea* (2009, covers the Filipino 10th BCT attached to it); Appleman, *South to the Naktong*. Index pages list the allied units, so grep the PDF text for `filipino|philippine|<unit>`.
2. **Award citations, verbatim:** US DSC/Silver Star at `valor.militarytimes.com`; PH Medal of Valor texts (archived dbc.org.ph `heroism.html`, AFP pages). Quote them; they disagree with each other on details.
3. **Statutes:** lawphil `ra1950/ra_573_1950.html` (PEFTOK act).
4. **South Korea's official reading:** Ministry of Patriots and Veterans Affairs English pages (`mpva.go.kr/english/contents.do?key=1319` background, `key=1414` key battles per country). Two pages of the same ministry can frame one battle differently; quote both.
5. **The other side's record**, usually reached through a secondary: Wikipedia's raw wikitext (`index.php?title=<X>&action=raw`) lists the Chinese/Korean-language books and page numbers; Chinese-language myth-check articles cite division histories. Attribute by outlet and stance.
6. **Veteran memoirs and correspondent sites** (e.g. the Villasanta PEFTOK site, Maximo Young's memoir via PNA): color, quotes, the home-side timeline. Secondary and pro-unit.
7. **PH news, columns, blogs, LGU/tourism pages:** only for what the popular memory says.

## Fetch routes
- `history.army.mil` PDFs return a small HTML stub to curl. Get the same book from govinfo (`govinfo.gov/content/pkg/GOVPUB-D114-PURL-gpo*/pdf/...`, find it with web_search) or Wayback raw: `curl "http://archive.org/wayback/available?url=<url>"`, then fetch `http://web.archive.org/web/<timestamp>id_/<url>` (the `id_` suffix returns the original bytes, not the replay page).
- Dead geocities/reocities pages: `http://web.archive.org/web/2002id_/http://www.geocities.com/<path>`.
- Official Gazette speeches block curl, the browser and Wayback alike; note them under "Not saved" and don't quote them through someone else's paraphrase.
- Always check `file *.pdf` and the byte size after curl; a 450-byte "PDF" is an HTML error page.
- Save excerpts (page ranges) into `sources/<KEY>.txt` with URL/CITATION/FETCHED on top and keep the full text in `raw/` so later rows can be added.

## Myth-check method
- Build one claims row per competing number (enemy strength, casualties, enemy dead) with whose count it is; the Disputed section names the likely origin of the inflated one (e.g. a 40,000 that matches one Chinese army's full strength, while the US record names two divisions' vanguards against the whole regiment and the Chinese record a few hundred men).
- Check a famous quote's date against the speaker's career (Truman Library's relief order for MacArthur: 11 Apr 1951).
- An official-history footnote ("Later investigation of the withdrawal order came to no clear conclusion") is attached to a specific paragraph. Read the 20–30 lines above the footnote number before voicing what the investigation was about, because several withdrawals happen on the same page.
- The strongest neutral line is usually the official history's own sentence on outcome ("made no further gains … counterattack recovered the ground"); build the reframe on it.

## check_quotes.py pitfall
A quote containing `|` (wiki templates, coordinates) splits the table row and silently drops out of the check. Escape it as `\|` or quote a pipe-free fragment.
