# Bisaya-English (Cebuano-English) narration register

Use this when Sai asks for an episode "in Cebuano", "Bisaya" or "Cebuano-English". He wants the way people in Dumaguete and Cebu actually talk, not a translation of the Filipino script. Facts, the fact-check table and the accuracy pitfalls in SKILL.md stay the same. Only the language changes.

## The failure mode: "translated Cebuano"

A line-by-line Cebuano translation of the Filipino script comes out as formal, written Cebuano with almost no English. It reads like Google Translate or a church bulletin, and a local viewer hears that right away. Words to treat as warning signs:

- *Suno sa / sumala sa* used on every source line. In speech, use *ingon sa libro* or *matud pa ni ...*.
- *Niadtong* opening every date. In speech, use *Sa 1960, ...*; keep *kaniadto* for "back then".
- Deep or bookish vocabulary where locals just use the English word: *tigdukiduki* (researcher), *kabanikanhan* (rural areas), *taho* (report), *representante*, *gipanukala* (proposed), *nahibal-an*.
- Every English term translated, including *landlord*, *tenant*, *report*, *Congress*, *rebellion* and *land reform*.

## What the real register sounds like

- **English goes where people put it:** numbers, years, percents, technical and institutional terms (land reform, landlord, tenant, Congress, report, rebellion, institutions, inclusive, extractive, vicious circle), and spoken connectors (*pero*, *so*, *basically*, *then*, plus Cebuano *kay* and *mao nga*).
- **English verbs take Cebuano affixes:** *gi-block*, *gi-limit*, *gi-water down*, *na-pass*, *gi-propose*, *gi-reject*, *mo-improve*.
- **Particles go where they carry meaning, not sprinkled on for flavor:** *gyud/jud*, *diay* (surprise), *bitaw*, *ba*, *man*, *ra/lang*, *pud/sad*, *na/pa*, *kaha*.
- **Spoken verb forms:** everyday Negros and Cebu speech often uses *ni-* for the past and *ga-* for the ongoing, where writing uses *mi-* and *nag-* (*nitaas*, *nihinay*, *nigawas*, *ga-abang*). Hand-edits in Sai's voice have used these forms. Offer them in the language notes, and keep any he already wrote.
- **Use *ta/nato* (inclusive "we")** so it's our story: "mas dato pa ta sa Korea."
- **Keep sentences short**, at one idea per sentence. It should sound like a calm, smart friend explaining history over coffee. Keep the documentary pace from the style guide but drop its "formal Filipino" register rule.
- **No Tagalog leakage** (*kasi*, *talaga*, *ngayon*, *naman*) unless it's genuinely local usage. Tagalog grammar also slips into delegated drafts: the *-in-* infix (*sinulat* → *gisulat*) and Tagalog reduplication for the progressive (*nagsusulat* → *nagsulat*). Read every verb before you hand the script over.
- **No forced slang:** no *bai/dong* every line and no comedy-vlogger hype on a serious topic.
- **Plain beats "correct".** Sai rejects lines that are "too deep" or "almost pure Cebuano", even when the grammar is right, because most viewers won't follow them. Treat these as deep and use the plain swap:

  | Deep | Plain |
  |---|---|
  | *nanggubat batok sa gobyerno* | *nag-rebelde sa gobyerno*, then *Armado sila* |
  | *sa daghang higayon* | *daghang beses* |
  | *nakadawat og tributo, usa ka buhis* | *gibayran og tax* |

  The test is whether a Dumaguete teen gets the line on the first hearing.
- **Copy Sai's own hand edits as the style model:** contractions (*silag*, *nimo*), the *na gani … pa* frame ("Nag-abang na gani silag yuta sa landlord, muhatag pa silag share sa ani"), and everyday English or loan words (*open*, *share*, *chansa*). When a brief delegates the writing, quote his edited lines in it as the target voice.
- **Keep the accuracy hedges, in plain words:**
  - "Often" is *daghang beses*. Don't use *kanunay*, which means "always", or *kasagaran*, which means "usually". *Usahay* means "sometimes" and undersells the source.
  - "About" is *mga*, as in *mga one thousand*.
  - A suppressed rebellion is *napugngan*. *Napildi* means "defeated", which is a stronger claim.
  - Use *kasagaran* only where the source says "typically" or "most".

## Voice references in the repo

- `knowledge/corpus/facebook/nopd-negros-oriental-pickleball/raw-posts-2026-03-22.json` has 864 real posts and comments from Negros Oriental, Bisaya-first with English mixed in. Filter the `text` fields with a Cebuano-marker regex (`nga|ang|og|ug|naa|wala|kaayo|lang|gyud|jud|man|pud|ra|diay|unta|karon|asa|unsa|kay`) and drop the Tagalog ad copy. Use the posts for rhythm only and never quote anyone.
- The existing formal translation, `outputs/content/why-nations-fail/ep01-recording-script-cebuano.md`, is the "before". Its translator notes record accuracy choices to keep.

## Output shape

1. Save as a new file next to the original (`epNN-recording-script-bisaya-english.md`). Never overwrite the formal version.
2. In the recording script, follow every voice line with a `*Caption:*` line in the same Bisaya-English, so captions match the voice. For the video, the on-screen captions are **Tagalog subtitles**, because Sai's audience includes Tagalog speakers.
   - Use everyday Taglish, not deep Tagalog, and keep the English terms.
   - Carry the same hedges and mechanism verbs as the voice line (*madalas*, *halos*, *mga*, *karamihan*, *binayaran*, *napigilan*).
   - Show them line by line in timed chunks of at most about 42 characters per row and 2 rows, with no per-word highlighting, since the spoken words differ.
   - Keep the full Bisaya → Tagalog table in the video folder's `SUBTITLES.md` so Sai can review it.
3. Add a before/after table (old line → new line → reason).
4. Carry the fact-check table over from the episode file.
5. Add language notes that flag any word where Dumaguete usage may differ from Cebu City usage, so Sai can confirm it.
6. edge-tts's fil-PH voice would read the Bisaya with a Tagalog accent. Before building, ask Sai which voice to use: he records it himself, or ElevenLabs with whatever key he supplies. Check the key's remaining quota through `GET /v1/user/subscription` without printing the key, then test 2 lines on a few voices before voicing the full script.
