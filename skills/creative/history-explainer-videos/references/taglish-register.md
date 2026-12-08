# Natural Taglish narration: measured rules

Why a Taglish script reads as "translated", and the checks that fix it. Built from a timed teardown of 10 Filipino explainer videos:
- 7 natural: Kuya Kim, GMA Need to Know, Xiao Time, Rappler 'Yung Totoo?, Kunyu, The Taglish Explainer, a 60 s short;
- 3 formal place-name videos (Hiztory Guy, Juan Dabe, Historya).

The full data, transcripts and line-by-line table are in `sai-pms/.scratch/dumaguete-taglish/research/natural-taglish/findings.md`.

## The failure mode is under-English, not formality

A line-by-line Tagalog rendering of an English script passed the formal-word grep (0 ngunit / lamang / upang) and had as many spoken particles as Kuya Kim. It still sounded translated, because:

| Measure | Natural videos | Translated script | Formal videos |
|---|---|---|---|
| English share of words | 8.7–19.6% | ~1–3% | 1.4–2.2% |
| Median sentence (words) | 10–17 | 7.5 | 12–23 |
| Linker `na` per 1,000 words | ~45 | 7 | ~49 |
| `natin` / `tayo` / `ating` per 1,000 | 10 | 3.5 | 18 |

Short noun-heavy lines, deep Tagalog nouns where a Filipino would say the English word, and casual particles sprinkled on top: that is the "translated" sound. A formal-word grep cannot catch it.

## Rules

**Hard check (Sai's pick, fail the script on it):** English makes up 8–15% of words, and contrast and cause stay Filipino: *pero*, *kasi*, *dahil*, *kaya*, never *but* or *because* (natural: `pero` 7 vs `but` 0).

**Guidelines (the writer follows them; they aren't pass/fail):**
- **What stays English:**
  - years and full dates (all 23 years in the sample were read in English);
  - number + unit ("seventeen years");
  - modern or technical nouns (document, historian, clue);
  - pacing words (`so`, "actually", "basically").

  English verbs are rare and take a Filipino affix (`na-assign`, `i-convert`).
- **Sentence length:** mostly 10–17 words, with one clause joined by *na*, *kung saan*, *kaya* or *dahil*. Keep very short lines for the question and the twist only.
- **Bring the viewer in:** *natin* / *tayo* about once per 100 words, also for transitions ("Rewind muna tayo.", "Unahin natin…").
- **Introducing people:** name first, then who they are: "si Valentino Sitoy, isang historian".
- **Particles:** mark the folk claim with *daw* / *raw* and the central question with *nga ba*; *naman* moves on to the next item, *pala* marks a discovery. Keep it to one or two particles per sentence.
- **Twist:** a concrete contradiction or a plain verdict ("Hindi totoo ang sabi-sabing ito", "imposibleng…"), not an abstract remark about the evidence. When the sources leave the question open, say the concrete contradiction with its hedge, never a flat "Mali."
- **Openers that appeared:** "Saan / Sino nga ba …?". These never appeared: "Alam mo ba…" as the very first words, and "Pero eto ang twist".
- **Register:** Sai chose casual *nung* / *'to* / *'yan* everywhere (friend over coffee), over the broadcasters' *noong* / *ito*.
- **Background on a place:** fold it into the opening question, not its own headline lines. Kuya Kim and Juan Dabe do this, and in the near-length examples the popular story starts by 3–9 s.
- **Timing:** a twist at 0:19 is in range for a 2-minute piece (near-length examples: 8.6, 23.1, 26.6 s). Timing was not what made the script sound translated.

## Writing for the AI voice (edge-tts fil-PH)

From a Whisper-checked audition of 11 Edge voices on Taglish test lines:
- **Voice choice:** `fil-PH-AngeloNeural` had 23 diff words on 99, Blessica 25, the en-US / other `*Multilingual*` voices 53–68. The multilingual voices spell "mga" as letters and mangle Dumaguete. Blessica drops the final -t on sentence-final dagit / dinagit / dumagit.
- **English words:** the fil-PH voices read them correctly unrespelled.
- **Years:** write them as English words in the tts (`{1599|fifteen ninety-nine}`). Digits are read as long Filipino numbers (+2.4 s on one year).
- **Respell in the tts only:**

  | Script | TTS spelling |
  |---|---|
  | Dumaguete | Dumagete |
  | Dumaguet | Dumaget |
  | Loarca | Lo-arka |
  | I-comment | I-koment |

  No accents or doubled letters (`Dumagèt` → "dumag"). Map: `.scratch/dumaguete-taglish/research/voice-audition/say.json`.
- **Wording to avoid:**
  - "si T. Valentino" is heard as "city valentino"; say "si Valentino Sitoy";
  - a near-identical name at the very end of a question ("Eh sino si Dumaguet?") was unclear in both voices, so move the name mid-sentence or check it by ear.
- **Pace budget:** ~2.9 words/s of speech plus the pipeline's gaps.
