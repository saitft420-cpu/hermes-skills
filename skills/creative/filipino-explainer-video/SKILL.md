---
name: filipino-explainer-video
description: "Use when making a Filipino-narrated animated explainer."
---

# Filipino animated explainer video (code pipeline)

Reference builds, each with a README listing the exact commands:
- `~/Projects/sai-pms/outputs/content/why-nations-fail/ep01v3-video/`: Filipino voice, word-highlight captions, production loops.
- `ep01-bisaya-video/` next to it: ElevenLabs voice with Tagalog subtitles under a Bisaya voice. It has `el_common.py`, `check_narration.py`, `needles.py`, `audit.sh` and `SUBTITLES.md`.

Copy the newest build that matches the language setup into a NEW folder. Never edit a shipped episode's folder. Then edit `narration.py` and the scene modules.

## Pipeline
1. `narration.py`: list of scenes, each a list of (caption text, TTS text). Facts must already be in a fact-check table.
2. `gen_audio.py`: edge-tts `fil-PH-BlessicaNeural` line by line with WordBoundary timings → `build/voice.wav` + `build/timeline.json`.
3. `render.py`: pycairo frames, 1080x1920@30. Animation beats are keyed to word times through `Wd(scene, line, "needle")`, so a script rewrite re-syncs automatically. Render in parallel with `render.py video 11` (~1 min for 2.5 min of video on 12 cores).
4. `render.py events` → `mix_audio.py` (synthesized pad + plucks + SFX, music ducked under the voice) → mux with `loudnorm=I=-14`.
5. QA:
   - Render stills (`render.py preview t1 t2 …`), build a contact sheet with `sheet.py`, and inspect it with vision.
   - After the final mux, pull frames from the mp4 itself around every scene cut (cut −0.5 s, +0.5 s and +1.5 s) and on each number reveal.
   - Transcribe `voice.wav` with faster-whisper (`small`, `language=tl` and `en`) to catch mispronunciations. Whisper has no Cebuano, so for a Bisaya voice judge only the English terms and numbers.
   - When the brief is delegated, check the deliverable mp4 yourself before reporting. A mid-animation frame can look like a wrong number (e.g. 49% while the subtitle says 7%), so sample a few frames across the beat before calling it a bug.

## Pacing (Sai's preference)
Viewers need time to scan each new picture, so default to calm transitions:
- `SCENE_GAP` of about 2.2 s between the last word and the next scene's first word.
- A bridge morph of `BRW` about 0.9 s, holding for about 0.5 s.
- `LINE_GAP` of about 0.4 s.
- Entrance animations of at least 0.45 s.
- Every new scene fully drawn and still for about 1.3 s before the voice resumes.
- During gaps inside a scene, hold the last subtitle on screen instead of blanking it.

These values apply to short promos and page intros too, not just episodes; a fast-cut "hook" read is still too fast for Sai. When you copy a build, open its `gen_audio*.py` and check `LINE_GAP`/`SCENE_GAP` before rendering, because a copied build keeps whatever gaps it had (one intro shipped with 0.10/0.45 s and read as rushed).

When Sai says a section feels too fast, slow THAT section only, through gaps: per-scene line gap ~1.45 s, the script's `[pause n]` ×2, keep up to ~1.8 s of his own internal pauses, and ~3 s scene gaps into and out of it (Ep 2: tributo/polo went 38→45 s and 49→58 s; a first pass adding only ~5 s per scene was too subtle). Leave every other scene's timing untouched.

Never slow the voice to buy time. Re-run beats → events → mix after any timing change, so the music follows the new timeline. A retime regenerates the timeline from the cached voice lines and bills nothing; run `--dry` first and confirm it reports 0 characters.

## ElevenLabs voice (`gen_audio_el.py`)
- Same output contract as edge-tts (`build/voice.wav` + `build/timeline.json` from the `/with-timestamps` endpoint). Cache each line, keyed by voice, model, settings and spoken text, so a retake bills only the changed lines. A `--dry` flag prints the characters a take would bill, and a budget cap stops overspending.
- Read the key from the env file Sai names (an `ELEVEN_ENV_FILE` variable). Never print it, log it or copy it into the repo. Check the quota first with `GET /v1/user/subscription` (`character_count`/`character_limit`). A full 3.5-minute episode is about 2,900 characters.
- Christian's key is in `~/.hermes/.env`. `/v1/user` can say Starter with characters left while TTS still fails with 401 `payment_issue`. Check that `GET /v1/user/subscription` reports `status` `active` before you promise clips. Library previews (`preview_url` from `/v1/shared-voices`) are free, so the shortlist can still be made while TTS is blocked.
- On this machine, faster-whisper's `transcribe(path)` crashes with `av ... metadata_errors`. Decode with ffmpeg to 16 kHz f32 and pass the numpy array instead.
- Before the full take, test 2 lines on 4–6 voices, including Filipino-accented library voices from `GET /v1/shared-voices`. Save the clips in `build/voice_tests/` so Sai can listen.
  - Kuya Archer (`wxTTgJmdvl6jSH8nXEI8`, documentary narrator) on `eleven_multilingual_v2` at speed 1.1 read Bisaya-English most naturally.
  - `eleven_v3` garbled the hook, and the premade Sarah was flat and fast.
  - Delete the trial voices added to the account afterwards.
- Respell in the TTS text only, never in the approved script. For example, "Why Nations Fail" becomes "Wai Neyshons Feyl", and a comma breaks a glued phrase ("Ngano kaha, gi-usab"). Fixing Filipino names in any voice (free voices first, respellings from IPA, numbered variant clips for Sai to pick from) follows `references/tts-pronunciation.md`.

## Subtitles in a different language from the voice
When the voice is Bisaya and the captions are Tagalog:
- `narration.py` pairs are (Tagalog subtitle, Bisaya TTS), with ` | ` markers at clause boundaries.
- Time each subtitle chunk to its part of the line using the ElevenLabs word timestamps, with at most 40–42 characters per row and 2 rows.
- Swap the word-highlight caption code for line-level chunks, since the words no longer match.
- Export the `.tl.srt` and keep the review table in `SUBTITLES.md`.
- Check with code that the TTS text still equals the script's voice lines, because Sai hand-edits the script.

## Pitfalls (each one cost a render)
- Free English Edge voices (en-US-AndrewNeural) say Filipino names with an American stress. Respell from IPA, test numbered variants by Sai's ear, and to fix an already-synced film, re-voice only the name lines and warp them onto the old clock, rebuilding only the audio: all in `references/tts-pronunciation.md`.
- The fil-PH voice reads digit years and numbers in formal Tagalog ("isang libo siyam na raan…"). In the TTS text, spell years and percents in English words ("nineteen sixty", "seventy percent"). Keep digits in the caption text.
- "GDP" or "G-D-P" comes out garbled. Write it as "ji-di-pi".
- Fredoka variable font axis order is [weight, width]; Nunito is [weight]. Getting the order wrong makes text render far too thin.
- Neither Nunito nor Fredoka has the → or ⅔ glyphs; use plain words or "2/3" instead.
- In background terminal jobs, `uv` and `ffmpeg` aren't on PATH. Export `~/.hermes/bin` and the ffmpeg tools dir first.
- When a scene's Wd needle word changes in a rewrite, check every needle still appears in the spoken text, or that beat silently falls back to the line start.
- In any numpy add-at-offset (music/SFX), clamp to the buffer length; a longer narration overflows the score loop.
- Scenes that share one world (the barangay cells) have no camera move to carry the old labels away: end the outgoing scene's sky/labels at the next scene's `scene_on` (+~0.1 s) and start the incoming headline ~0.3 s later, or the two sets of text overlap at the cut. Check every cut at +0.0/+0.4/+0.9 s after any retime.
- scipy's `wavfile.write` can only write 32-bit int; the house mixer reads the voice as 24-bit PCM and misreads 32-bit (mix came out near-constant loud, −5 LUFS before norm, LRA 0.2). Convert any rewritten `build/voice.wav` with `ffmpeg -c:a pcm_s24le`, and treat an LRA under 1 LU in the mux log as a broken mix.
- No likeness of real people, no weapons; label real people (Rizal, Magsaysay, Marcos…) by text on a generic figure only. Keep text out of the top 250 px and the bottom 400 px (Facebook UI).

## Human narrator (Sai or a friend) instead of TTS
1. **Read-aloud copy.** Find the newest script version with `ls -lt` in the episode folder. There are many `-v1/-v2/-sai-edit` copies, and the newest-modified unsuffixed file is current. Write a separate `epNN-narration-sai-read.md` with only the voice lines, grouped by scene. Put the reading notes on top (numbers spoken in English, name pronunciations, one take per scene) and leave out captions, fact tables and stress-test logs. Never edit the master script for this.
2. **The voice line wins over its caption.** Sai hand-edits voice lines without re-syncing the `*Caption:*` under them. Copy the voice text, diff each voice line against its caption, and list the mismatches in a short table so he can pick which wording the subtitles use.
3. **Recordings** (mic tests, takes, friends' phone recordings) land in `~/Downloads`, either on this laptop or on Christian's MacBook (`ssh mac`, also reachable while he sleeps). Search both before saying a recording is missing. End the remote command with `; echo SEARCHED`, because an empty result looks the same as a connection that never opened, and report the Mac as unchecked when the marker is absent.
   - Single-file takes have names with spaces or bare timestamps (e.g. `Sai - Mic test.wav`, `11-10-2026 22.06.m4a`), so don't search by name. List audio by mtime: `find ~/Downloads -maxdepth 3 -type f \( -iname '*.wav' -o -iname '*.m4a' -o -iname '*.mp3' \) -newermt '<session start>'`, then ffprobe the duration (41 s is a mic test, about 4 min is the full episode).
   - The phone recorder web app (`personal-meta-system/scratchpads/why-nations-fail-fork/recorder/`) keeps takes in the phone's IndexedDB until he taps Send/Save, which drops a zip `epN_takes_YYYYMMDD-HHMM.zip` (or `WNF Ep N takes … .zip` in the Mac's `~/Documents/Areas/Content/WNF/`) with one WAV per line, `epN_<scene#><letter>_take1.wav`. On the Mac: `find ~ -iname '*takes*.zip' -not -path '*/Library/Caches/*'`.
   - Match a zip to its script by counting takes per scene against the script's spoken lines per scene, then transcribe 2–3 takes. The newest episode script may exist only on the Mac (`personal-meta-system/content-studio/video-projects/wnf/epNN-long/SCRIPT.md`, with `sources/README.md` and `data/docs.json`); scp copies into the episode's `script/` folder.
   - Work on copies only; scp from the Mac and leave the original in place.
4. **Test cut or full cut.** Use a NEW folder (`epNN-sai-voice-test/`, `epNN-<lang>-video/`). Never touch the shipped `build/voice.wav` or `timeline.json`. Transcribe and align his take to the script, then build `timeline.json` from the ASR word times, because his actual words and pauses replace the TTS timestamps. Render only the scenes the clip covers. Deliver the processed wav and a trimmed raw wav side by side so he can compare them. Measure before processing anything; the analysis, voice chain and recording tips are in `references/human-voice-recording.md`. When the voice language changes (for example a Tagalog read), re-key every `Wd()` needle to a word in the new language and re-run `needles.py`.
5. **Model.** Sai's default is that video work runs on Opus 5.5 (`claude-opus-5-5`), unless he names another model for that task. Don't trust `delegate_task` to honour the `delegation.model` pin: a child has come back reporting a different model. Check the model line in the child's result, and if it isn't the one Sai wants, say so in the report. To guarantee a model (Opus 5.5 or any other), write the brief to a file and run `hermes chat -Q --provider anthropic -m <model> --yolo --max-turns 400 -s <skill> … --query-file <brief.md> > <scratch>/out.txt 2>&1` in a background terminal with notify. Give the brief the full context: paths, the no-overwrite rule and what to return. When he also names a reasoning level, add `--reasoning <level>` (none to max, or `ultra`, which is what he means by "ultra" mode). If the run dies early (exit 130, "Interrupted" in the log, usually killing its own subagents), resume it instead of starting over: `setsid hermes chat ... --resume <session_id from the log tail> -q "<what's already done; continue; work yourself, don't delegate>" < /dev/null > out.txt 2>&1`. Check the backup and output mtimes first so the resume doesn't redo or overwrite finished work. Launch long runs with `setsid … < /dev/null` from the start. Never run two builds on the same kit or episode folder at once, because they share `build.py`, the catalog and the outputs. Queue the second one behind the first with `while kill -0 <pid>; do sleep 30; done; setsid hermes chat … --query-file <brief2.md>` in a background terminal with notify (wait on the PID, never on a `pgrep -f` pattern that the waiting command itself contains). Its brief must say to back up to `versions/<prev batch>/` first.
6. **Per-line takes (one WAV per script line).** Assemble in script order instead of cutting one long read. Measure each take first: takes recorded in different sessions can differ by about 10 dB and in tone, and phone takes often clip. Fix with adeclip on the clipped takes, a session-match EQ toward the joint spectrum, and a per-take level match on active speech, before compression. Per-line Whisper (`tl`, CPU) gives the word times. Captions keep the script wording unless his different word changes the meaning; list the differences in VERIFY.md as optional retakes.

## Revisions and delivery
- Before every re-render of a delivered cut, copy the current deliverables to `../versions/vN-<what>-<date>/` (and changed build inputs like `voice.wav`/`props.py` into `build/`), because Sai compares cuts and often picks an earlier one (he kept the breath-in v2 over a breath-removed v3). Name each version by what changed.
- Breath removal is opt-in, never a default: he asked for it once, then preferred the natural-breath cut. If asked, replace breath hiss outside the aligned words with his own quietest room tone (no time change, so video frames stay valid; only mix → mux re-run) and keep the original voice file to revert.
- A change that leaves the timeline alone (audio-only, or pop-up framing) needs only the affected stage: audio → `mix_audio.py` + `mux.sh`; visuals → `render.py video` + `mux.sh`. Confirm by comparing the new mp4 audio to the chosen version's (residual ≈ −120 dB = identical).
- Facebook post kit: caption + pinned sources comment + a stock reply, in the format of `outputs/content/why-nations-fail/ep02-human-voice/FB-POST.md` (series line, number hook, the video's own comment question, pointer to the pinned comment, next-episode tease, 4 hashtags; no page name, no bullets). Use only facts from the episode's source table and lint with `scripts/ai_slop_lint.py`.

## Background music
- When Sai asks for a known show's music (e.g. a Netflix series theme), don't download, rip or remake it: it is copyrighted, and Facebook's matching mutes or strikes the post. Offer original tracks in the same style instead.
- Generate with the ElevenLabs Music API (same key file as the voice): `POST /v1/music?output_format=mp3_44100_192` with `{"prompt", "music_length_ms": 90000, "force_instrumental": true}`. Check `GET /v1/user/subscription` first: a 90 s track bills about 840 credits, so a 4-track set needs about 3,400.
- Prompts describe the style only (mood, BPM, instruments, "bed under a voiceover, no lead melody fighting the voice, loopable") and never name the show, its composer or a song.
- Deliver 4 mood variants mapped to scene roles: curious open, serious middle, building reveal, warm outro. Run a quick Whisper pass to confirm there are no vocals. Reference: `outputs/content/why-nations-fail/ep02-human-voice/music/gen_music.py`.
- In the build, loop the track at bar-aligned crossfades (pick loop points by minimum spectral difference), sidechain-duck it under the voice (about −26 LUFS short-term inside lines), and open it up in scene gaps.

## Script in another language for a different narrator
When Sai wants a Tagalog (or other) read of an existing episode, build it from the fact-checked subtitle table in `epNN-*-video/SUBTITLES.md`, not as a fresh translation. That table already keeps the hedges (halos, karamihan, lang) and the facts. Smooth only the wording that reads badly aloud.
- **Layout:** the voice line in **bold**, and the subtitle on the next line in italics (e.g. `*English sub:*`). Put reading notes for the narrator on top: numbers said in English, name pronunciations, retake protocol, mic settings.
- **Hedges:** flag any hedge the voice softened compared with the fact table (Kadalasan vs Madalas).
- **Length:** count the bold words (`grep '^\*\*' | wc -w`) and report the length at 150 wpm.
- **File name:** `epNN-recording-script-<lang>.md`.

## Page brand and hooks
The Facebook page is **Tigdukiduki** (icon `outputs/content/why-nations-fail/alam-nyo-ba/tigdukiduki-icon.png`, masters in `outputs/brand/tigdukiduki/final/`; wordmark is Fredoka 700 cream with a coral period). "Bakit nga ba?" is NOT the page name. It is one of the page's hooks (a question the post answers), next to "Alam niyo ba?" (a sourced surprising fact). Older builds, the `outputs/brand/bakit-nga-ba/` kit and its brand guide still treat Bakit Nga Ba as the page, so check which name a footer, lockup or end card uses before you reuse it. An "Alam niyo ba?" line must be followed at once by a sourced fact; prefer one that is already on a posted card in `alam-nyo-ba/SOURCES.md`. The posted cards spell it "ALAM NYO BA?"; flag the spelling so one form is used everywhere.

## Visual look (Tigdukiduki series, from Ep 4 on)
Eps 1–3 used the navy look with faceless pawn figures (`ep02v5-video/STYLE-GUIDE.md`). Sai rebranded the visuals before Ep 4; the reusable kit lives in `outputs/content/why-nations-fail/kit-v2/` (refs in `refs/`, rules in `STYLE-BIBLE.md`, brief in `BRIEF-batch0.md`). Use it for new episodes and don't reuse the old pawns.
- Kurzgesagt-style flat vector with saturated accents and Tigdukiduki yellow + coral as the hero colours. No outlines: flat base + one hard shade side + one highlight edge, rounded shapes.
- Backgrounds follow the mood of each beat, not one base colour. Write a colour script first, use real kit sets where the script names a place and `mood_bg(preset)` stages elsewhere. Indigo is one option, not the default.
- When the voice quotes a document, show the page, then a zoom on the phrase big enough to read on a phone. Keep the label pills on generic figures.
- Every on-screen number, label, costume and vehicle must be supported by the script, its source table and the year being told; reused props and generic figures carry other episodes' figures and eras.
- Order of work: confirm the script, then assets, storyboard, Sai's go, then video. "Confirm the script" means checking the episode's board issue and Christian's Mac for a diverging version before the first brief, because the newest file in the episode folder is only the newest of Sai's line (steps in the reference below). Report what is still weak each round, and treat an ambiguous reply ("continue") as more refinement, not as approval to render.
- Generic people get simple faces (dot eyes, small mouth, blush); real historical figures stay text-labeled generic figures. No mascot/host character.
- Characters are built from named SVG part groups with pivot JSON so they can be rigged in the episode build. Bodies follow `cel-asset-library/references/character-body-construction.md`: tapered torso and limbs, long legs, small head, contrapposto. Sai rejected capsule bodies because they looked like hotdogs.
- Build order: a small style-test batch (3 characters, ~6 props, 1 set, 1 composite frame) for Sai's approval, then the full library, then episodes. The asset pipeline is `cel-asset-library` (mechanics only; its outline style doesn't apply here).
- The library is large: about 40 characters (front, 3/4, 5 expressions, 15+ poses, smooth `walkf_<u>` walk frames, pivots JSON), 200+ props in themed modules per episode topic, about 20 sets, plus an Ep 3 pack. Before drawing anything new for an episode, look up `kit-v2/CATALOG.md`, which lists each asset and the episodes it suits. The newest `BATCHn-REPORT.md` lists the open defects, and each `BRIEF-batchN.md` holds the spec that was used. Browse in `index.html`, rebuild with `uv run python build.py all`, and see `AUTHORING.md` to add an asset. Batch 0 is frozen in `versions/batch0/`; back up the current outputs the same way before any overwriting pass.
- Sai asks for more props aimed at upcoming episodes. Plan new assets per episode topic from the series table in `history-explainer-videos/references/series-why-nations-fail-ph.md`, grouped by module, not as a generic icon set. When he asks "is this all we need?", answer with a per-episode gap table (episode → missing assets) rather than yes/no, then brief those gaps.
- Check every fix pass yourself with a before/after composite montage. Fixes overcorrect: a spacing fix shrank the kalabaw to a distant toy, and another pushed a figure off the frame edge. A body rebuild also skipped the crowd tiles, which stayed capsule "hotdogs". Name the secondary assets (crowds, groups) explicitly in body or style briefs.
- `kit-v2/COVERAGE.md` maps each episode's story beats to the kit assets that cover them and flags uncovered beats. Keep it updated with every batch.
- **Redoing a shipped episode, building and reviewing a storyboard, overnight runs, the handoff to the video build and the review of the delivered cut:** follow `references/kit-v2-storyboard-and-handoff.md`. Always: work in a new folder (`epNN-<slug>-v5/`), back up to `versions/` before each round, look at every scene sheet yourself before showing Sai, chain stages with `;` in one background command, and confirm the next stage started before saying work is running.

## Voice style
Follow `outputs/content/why-nations-fail/narration-style-guide.md` (Moobly TV style). Edge settings: rate -2%, pitch -14Hz (lower sounds robotic). Sai can't pay for voices, so stay on the free Edge voices. When one mispronounces Filipino names, follow `references/tts-pronunciation.md`. For English scripts Sai keeps `en-US-AndrewNeural` and fixes names by IPA respelling. Offer `en-PH-JamesNeural` only when he asks about other voices. edge-tts has no Cebuano voice, so a Bisaya script goes to ElevenLabs (above) or to Sai's own recording; ask him which. Never clone a real creator's voice.
