# Voice and narration style

## Filipino TTS (edge-tts)
- Voices: `fil-PH-BlessicaNeural` (female, the default for this series) and `fil-PH-AngeloNeural` (male). Free, no key needed. `edge_tts.Communicate(text, voice, rate=, pitch=, boundary="WordBoundary")` streams audio chunks plus word timings.
- **Numbers:** digits get read as formal Tagalog ("isang libo siyam na raan…"). Spell years and percents in English words instead: "nineteen sixty", "seventy percent", "twenty twenty-four", "nineteen eighties".
- **Acronyms:** "GDP" and "G-D-P" both come out garbled. Write "ji-di-pi" for G-D-P, and test any other acronym the same way.
- Proper names are read Filipino-style ("Acemoglu" comes out as "a-si-mog-lu", "Quirino" as "Kirino"). That's acceptable; mention it to the user.
- Settings matched to the reference narrator:
  - rate `-2%`
  - pitch `-14Hz` (lower than about -15Hz starts sounding robotic)
  - 0.22s between lines, 0.65s between scenes
- Whisper with `language='tl'` mis-hears English words inside Filipino speech ("nineteen" comes out as "ninitin"). Re-run the line with `language='en'` before deciding the TTS is wrong.

## English long reads with edge-tts (8+ minute scripts)
Render one paragraph per call and concat; voice auditions by vibe. The recipe and Sai's book-channel voice choice live in `writing-video-scripts` → `references/book-summary-explainers.md` ("Choosing the voice", "Rendering full reads"). The chunked read also yields per-paragraph start/end times (sum the padded chunk durations); save them as `<part>-timings.json` for storyboards and builds to time shots against.

## ElevenLabs (`gen_audio_el.py`)
This backend produces the same output files as `gen_audio.py` (`build/voice.wav` and `build/timeline.json`), so the render and mix steps don't change.
- **API key:** read `ELEVENLABS_API_KEY` from `~/.hermes/.env`. If the user hands over a `.env` file, copy in only that one key, list the file's key names with the values redacted, and check the key works with `GET /v1/user/subscription`. That call also shows `character_count`/`character_limit` and which features the plan allows.
- **Voices:** a free plan can use only ElevenLabs' **premade** voices through the API. Library voices, including the native Filipina narrators (Amihan "Filipina Storyteller", Cielle, Esther, Onessa), return 402 `paid_plan_required` even after they're added to the account. Delete any library voice you added just for testing. Find candidates with `GET /v1/shared-voices?language=fil&gender=female`.
- **Picking a voice:** synthesize the same short hook (about 130 characters) with 2–3 candidates, plus the current voice, and transcribe each with Whisper. On a free plan, `Sarah` (premade, "mature, reassuring") read "1960" and "GDP" cleanly, with a calm documentary pitch. Premade voices are not native speakers, so tell the user they may hear an accent. A paid plan (Starter) unlocks the native narrators.
- **Endpoint and settings:** `POST /v1/text-to-speech/{voice_id}/with-timestamps` with `model_id=eleven_multilingual_v2`. The response contains `audio_base64` plus a per-character `alignment`; split it on whitespace to get word start/end times for `Wd()` and the captions. Pass `previous_text`/`next_text` (the neighbouring lines) so the intonation flows across the per-line requests.
- **Cache every line** under a hash of voice, model, settings, neighbours and text. Re-runs then cost nothing, and only edited lines are billed again. Print the characters billed per run.
- **Gaps:** ElevenLabs leaves natural breaths at line ends, so use about 0.10 s between lines and 0.45 s between scenes, much tighter than edge-tts.
- **Budget:** a 2.5-minute episode is about 2.6k characters; the free plan gives 10k a month. Spelled-out numbers ("nineteen sixty") still work. Never clone or imitate a real creator's voice.

## Matching a reference narrator's style
1. Get the transcript with yt-dlp (`--write-auto-subs --sub-langs "fil.*,tl.*,en.*"`) and dedupe the rolling VTT lines. Download about 3 minutes of audio with `--download-sections "*0-180" -x --audio-format wav`.
2. Measure delivery with faster-whisper word timestamps: overall wpm, articulation wpm (words / summed word durations), and pauses per minute above 0.25s and above 0.6s.
3. Measure pitch with librosa pYIN, keeping only frames with voiced-probability above 0.5. Unfiltered pYIN locks onto background music and can read a female voice as male.
4. Run the same metrics on our TTS track and close the gaps: rate for articulation speed, pitch for register, line gaps and fewer commas for the pause rate.
5. Read the transcript for rhetoric: the opening move, connective vocabulary, how English terms are introduced, and the close. Write the findings into the series style guide.

## Moobly TV documentary register (the current series style)
- **Hook:** a punchy statement, then rhetorical questions ("Ngunit paano nga ba ito nangyari? At bakit…?"), then the bridge "Bago masagot ang tanong na ito, balikan natin…".
- **Connectors:** formal Filipino such as ngunit, samantala, kalaunan, lamang, upang, sapagkat, kung saan, sa kasagsagan ng, pagsapit ng.
- **English:** only for terms and proper nouns, glossed with "o": "inclusive, o bukas sa lahat".
- **Tone:** history told as "tayo/natin", with concrete human detail and no hype.
- **Close:** reflective ("Hindi dito nagtatapos ang kwento…"), then a soft question and a comments prompt.
- **Length:** the formal connectors add about 15–20%. To hit about 2 minutes, trim content, not register.
