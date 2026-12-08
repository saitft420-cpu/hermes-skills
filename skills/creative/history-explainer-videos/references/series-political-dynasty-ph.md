# Series: "Iisang Apelyido" (political dynasties, PH)

This is the second series on Sai's page. It runs 10 weekly episodes of 4–5 min (450–560 spoken words) in barkada Taglish, posted Sundays at 6 pm. *Why Nations Fail* is the lens, not the source of PH facts.

The project dir is `outputs/content/why-nations-fail/political-dynasty-series/`:
- `RESEARCH-NOTES.md`: resolved conflicts and guardrails; it overrides the findings files.
- `sources/{law,data,history,book,world}/findings-*.md` + `.txt` sources, plus `sources/check_quotes.py`.
- `BRIEF-series-writer.md`, `SERIES-PLAN.md` and `episodes/epNN-<slug>-outline.md`.
- `make_calendar.py` → `CONTENT-CALENDAR.md` + `content-calendar.ics`.

## Status
- **Ep 1 script:** v1 is `episodes/ep01-39-taon-walang-batas-script.md`, with `ep01-sources-extra.md` for quotes that aren't in a findings row.
  - 559 words, 13 scenes.
  - It passes 14 of 14 checklist moves, and every quote was code-verified.
  - Its "Hanggang September 24, pending pa sa Senate" line needs the day-before re-check.
- **Ep 1 video:** `ep01-video/`, copied from `ep02v5-video/`.
  - Voice: Kuya Archer from `~/Downloads/.env-2`, 3,563 characters billed (cap 4,800).
  - Render: 4:59.
  - Thumbs: `ep01-thumb-{1,2,3}.png`.
  - The briefs are kept next to the series as `BRIEF-ep01-video.md` and `BRIEF-ep01-video-fix.md`. The fix brief targets the empty frames at ~1:05 and ~2:21–2:26, the SWS scene reusing the 1986 cards (~3:30), and the "Hanggang Okt. 20, 2026" stamp, which must become one status constant.
  - Output: `political-dynasty-series/ep01-39-taon-walang-batas.mp4` plus the share copy and `.fil_PH.srt`.
- **Ep 6 title:** "Tatlong term, tapos kamag-anak naman". The study says "female relatives", not wives, so don't use "si misis".
- **Ep 5 → Ep 6 tease:** synced word for word.
- **Outline gaps:** the outlines' `NEEDS SOURCE` lists are closed at script time, not before.

## Episode architecture
| Ep | Slug | Story | WNF lens |
|---|---|---|---|
| 1 | 39-taon-walang-batas | SC ruling hook; 2025 scale; what a dynasty is; plants "Bakit 39 taon, wala pa ring batas?" | rules ng laro / player writes the rules |
| 2 | principalia | Spanish cabeza/gobernadorcillo elite | extractive political institutions |
| 3 | sino-ang-bumoto-1907 | Act 82 (1901), Act 1582 (1907) voter rules | critical juncture, narrow inclusion |
| 4 | guns-goons-gold | postwar private armies; Lacson/Padilla (SC 1961) | de facto vs de jure power |
| 5 | bumalik-ang-mga-dati | martial law → EDSA → 1987 House | elites survive junctures (US South) |
| 6 | tatlong-term | term limits don't stop families (Querubin, Labonne) | power begets power |
| 7 | dynasty-at-kahirapan | poverty evidence, both sides | vicious circle both ways |
| 8 | tayo-lang-ba | other countries; best case FOR dynasties | iron law "not a true law" |
| 9 | bawal-sa-papel | 1986 ConCom; 100+ bills; SK rule; BARMM | player writes the rules |
| 10 | ngayon-na-ba | 2026 SC ruling, House/Senate bills, initiative, polls | will the rules change? |

This overlaps with the WNF series' Eps 6, 10 and 11 (dynasty origins, old families after EDSA, the anti-dynasty clause). Settle pointer-vs-rescope with Sai before scripting either.

## Verified facts most likely reused (re-check status lines before posting)
- **Const. Art. II Sec. 26:** "prohibit political dynasties as may be defined by law". No enabling law exists, and COMELEC can't disqualify anyone on dynasty grounds.
- **SC, *Kapatiran v. Congress*** (G.R. 263934 et al.), decided Aug 26, 2026 and announced Sep 16:
  - **Unanimous** that Congress has a duty to pass the law; 39 years of inaction is grave abuse of discretion.
  - The **mandamus passed by majority** (J. Singh dissented on that part).
  - The 4th-degree, successive and regional points are non-binding "perspectives". Never say the SC ordered a 4th-degree ban.
- **HB 8389** passed 3rd reading Jun 3, 2026, 267–20–7. It covers the 2nd degree and simultaneous holding only. Barangay coverage is disputed, so read the bill text before saying anything about barangays.
- **SB 1901:** committee report Feb 24, 2026. It adds successive holding and party-list. It was pending 2nd reading as of Sep 24, 2026, when the Senate asked for an urgent certification.
- **Scale (always give year, office and whose count):**
  - 2010: 155/229 district reps = 67.7%, broadest definition (Mendoza et al. 2012).
  - 2025: 212/254 district seats = 83.5% and 71/82 governors (PCIJ).
- **1907:** 104,966 registered and 98,251 voted, in a 1903 population of 7,635,426. Say "mga 105,000 sa 7.6 milyon"; don't use the 1.15% figure.
- **1987 House:** about 8 in 10 members came from political families (different readings of one 1992 study: 169/200, 166, 80%).
- **Poverty:** the link is contested. Mendoza finds a correlation outside Luzon; Dulay & Go 2022 give causal evidence of no poverty effect. Never say dynasties cause poverty.
- **Polls disagree:**
  - Pulse Asia, Mar 2026: 64% agree with a law.
  - WR Numero, Mar 2026: 38% support, 44% oppose.
  - SWS, Apr 2025: 40% agree, 33% disagree.
- **The only enacted anti-dynasty rule is the SK ban** (RA 10742 Sec. 10, 2nd degree).

## Legal guardrails specific to this series
- **Maguindanao massacre:** name only those convicted by the Dec 19, 2019 RTC decision and say appeals are pending. Andal Ampatuan Sr. died in 2015, unconvicted.
- **Degamo case (Negros Oriental):** skip it. Charges are pending, and it's local to Sai.
- **Detained senator** chairing the Senate committee (pending plunder case): never link that case to the dynasty issue.
- **Today's law:** never say relatives running together is illegal today.

## Episode status
- **Ep 1 (2026-10-20):**
  - **Script:** v1, 559 words, in `episodes/ep01-39-taon-walang-batas-script.md`.
  - **Video:** built in `ep01-video/` (a copy of the ep02v5 pipeline), output `ep01-39-taon-walang-batas.mp4` (4:59) plus `-share.mp4` and `.fil_PH`/`.en.srt` subtitles.
  - **Voice:** Kuya Archer placeholder, 3,563 ElevenLabs characters.
  - **Audio:** -14.0 LUFS, -1.8 dBTP.
  - **QA:** 4 loops logged in `VERIFY.md`.
  - **Thumbnails:** `ep01-thumb-{1,2,3}.png`.
  - **Day-before re-check:** on-screen status strings live in `ep01-video/texts.py` (`STATUS_*`). The spoken "Hanggang September 24" needs a voice retake if the Senate status changes.
- **Build pitfall:** a delegated `hermes chat` video build can die on an Anthropic 429 at the final mux. Resume it with a short fix brief that reuses `build/` and the voice cache (0 ElevenLabs characters) instead of re-running the full brief.
