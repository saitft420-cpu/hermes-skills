# Filipino names and terms in a free TTS voice

Sai's videos run on free voices only (Edge TTS via `edge-tts`). When a voice mangles Filipino words, island and province names, fix it in this order.

## 1. Free voice options (offer these first)
`edge-tts --list-voices | grep -E 'en-PH|fil-PH'`:
- `en-PH-JamesNeural` (male) / `en-PH-RosaNeural`: Philippine English. They should say local names the local way while the rest stays English. For an English script with Filipino names, this is the first voice to test. It is a drop-in voice swap (`make_vo.py <voice> <rate>`).
- `fil-PH-AngeloNeural` (male) / `fil-PH-BlessicaNeural`: Tagalog voices.
- Splicing a fil-PH voice into an en-US line for the names alone gets the names right but changes the timbre mid-sentence. Offer it last.
- The user's own recording, either of the whole narration or of the names only (spliced in), is free too. See `human-voice-recording.md`.

Edge TTS accepts plain text only, with no SSML phoneme tags, so respelling is the only lever inside one voice. Sai has chosen to keep `en-US-AndrewNeural` with respellings as the English narrator, so for English scripts go straight to section 2 unless he asks about voices.

## 2. Respelling for an en-US voice (e.g. `en-US-AndrewNeural`)
1. **List every capitalised non-English word in the voice lines** with code (regex over the `**Voice.**` lines), then diff against the `SAY` map. Names missing from the map (people, operation names, province halves like "Sur") are the usual gap.
2. **Source the real pronunciation; don't guess the stress.** Use `web_extract` on the Wikipedia page (the IPA sits in the lead sentence) and Wiktionary (`en.wiktionary.org/wiki/<word>`, "Standard Tagalog" IPA). Prefer the Tagalog/Filipino IPA over the English one, and note it when Cebuano and Tagalog stress differ (tokhang is [tokˈhaŋ] in Tagalog, [ˈtok.haŋ] in Cebuano).
3. **Write the respelling from the IPA:**
   - Unstressed Tagalog *a* [ɐ] can be written "uh". English readers reduce "uh" syllables, which pushes the stress onto the syllable the IPA marks (`Buh-tahng-gus` for [bɐˈtaŋɡas]). It over-reduces short words: for shabu, Sai picked `shah-boo` over `shuh-boo`. Always put a full-vowel candidate in the variants clip next to the "uh" one.
   - Stressed syllables use full vowels: "ah", "ee", "oh", "oo", "eh".
   - Split a word into two words to put a break or glottal stop where the IPA has one ([bɐtɐˈʔan] becomes `Buh-tuh Ahn`).
   - Don't put whole syllables in capitals. Caps can be read as letters.
   - Put the IPA in a comment beside each `SAY` entry so the next edit can check it, and note Sai's ear picks there too.
4. **Match the keys to how the script writes the word.** Matching is case-sensitive, so a sentence-initial capital ("Shabu") needs its own key. Put multi-word keys ("Ilocos Sur") before their single-word prefix ("Ilocos"), because the replacements run in dict order. Other synth scripts may extend `SAY` (e.g. `insert_vo.py` adds names with `M.SAY.update`); merge those in when re-voicing.
5. **Respell in the TTS text only.** Captions keep the script spelling: `make_vo.py` maps the respelling back for `vo-words.json`, and its merge step joins respellings that contain spaces into one caption word.
6. Change `make_vo.py` in both the project folder and any render mirror, so every later take uses the same spelling.

## 3. Let Sai's ear decide
Whisper can't judge stress on Filipino names, and the agent can't hear the clips. So:
- Put the test clips in `vo/voice_tests/` and leave the locked `vo.mp3` alone. Make one before/after sentence that carries every fixed name.
- Also make one clip per word that reads 3–4 candidate spellings, numbered ("One. X. Two. Y. …", rate about −12%). Sai replies with picks like "Bataan 2, Tokhang 3", and the picks go into `SAY`.
- Back up the synth script (`make_vo.py.pre-pron`) before editing `SAY`.
- He may approve the batch first and swap single words after hearing the film. Keep the variant clips around until he has signed off on the finished video.

## 4. Putting the fix into an already-built, synced film (no re-timing)
A full re-voice shifts every word, which breaks the picture pins, captions, music edits and burned subtitles. Re-voice only the lines that hold a changed name, and fit each new take onto the old clock:
1. **New VO folder** (`vo/vN+1/`, old one untouched). Copy the old `vo-lines.json`/`vo-words.json` unchanged: the clock stays identical, so words.js, captions and pins stay valid.
2. **Pick the lines** whose text contains a key whose `SAY` value differs from the old `vo-meta.json` `say`. A line that holds only names whose spelling went back to the old value keeps its old audio. Check that with a residual against the old mp3: about −51 dB is just mp3 re-encode noise.
3. **Synthesise each line** with the same voice and rate rule as the original (quote lines may use a slower rate), trimmed exactly as `make_vo.py` trims (cut at the first word boundary − 40 ms, strip trailing silence). For a spliced line (head kept + new tail), re-voice only the part that holds the name, ending where the old splice cut.
4. **Time map:** match the old and new tokens (`difflib` on normalised token text) and anchor each shared word's START to its old time, plus the last word's end and both line edges. Don't anchor word ends: the end-to-next-start gap is often a few ms of joined speech, and pinning both edges squeezed single syllables 2×.
5. **Pauses absorb the change first.** Where a stretch needs more than about 0.86–1.16× and the new take pauses inside it (gap ≥ 0.10 s), keep the speech near natural speed and squeeze or grow the pause. Keep at least about 55% of a sentence pause, or the sentences run together. Only then drop anchors greedily until no speech stretch exceeds about 0.74–1.16×. Report the drift on pinned words; under about 0.1 s (2–3 frames) is fine.
6. **Warp** with `rubberband -q --fine -D <old line length> -M <map file> in.wav out.wav` (the map holds `source_frame target_frame` lines). Pad or trim to the exact sample length, add 8 ms edge fades, and write the result over that line's span in the decoded old voice. Encode the voice like the original (mp3 192k), then check that the total duration equals the old one.
7. **Rebuild the audio only.** Point the build's voice path at the new folder (backup `.pre-vN`), back up the stems (`cp -n *.wav *.wav.pre-vN`), and re-run the mix. Mux onto the existing picture: `finish.py mux` on the clean picture gives a new AAC master, then `ffmpeg -c copy` puts that audio onto the captioned and upload videos. No re-render and no re-encode of the video.
8. **QA:** compare the residual of each stem against the old stems outside the changed spans (only a master-gain difference, about −48 dB). Run Whisper word timestamps on old vs new for each changed line, noting that it is ±0.1 s noisy. Make a listen file of every changed line cut from the final master (`atrim` + `concat`) for Sai. Write a new versioned section in the build's CONTINUE/README and add a sha256 file for the renders.

Reference implementation: `outputs/content/war-on-drugs-ph/vo/repron_vo_v5.py` (`VO_OUT=<folder>` sets the output folder).
