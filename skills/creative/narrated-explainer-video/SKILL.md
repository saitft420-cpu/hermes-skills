---
name: narrated-explainer-video
description: "Use when making a narrated animated explainer video."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [video, animation, tts, filipino, explainer, facebook, captions, fact-check]
    related_skills: [manim-video, youtube-content, grounded-citations]
---

# Narrated explainer video (script → voice → animation → MP4)

## When to Use
Use when the user wants a narrated, animated short video (Kurzgesagt-style explainer, history/politics episode, Reels/Shorts), a re-voice or restyle of one, or a script turned into a finished MP4. For pure math visuals, prefer manim-video.

Fact-checked script → Filipino TTS voice → code-rendered flat-vector scenes → captioned, mixed MP4. Built for Sai's Facebook series "Bakit Hindi Umaasenso?" (PH political history through *Why Nations Fail*); applies to any similar narrated explainer. Project to copy from: the newest episode dir under `~/Projects/sai-pms/outputs/content/why-nations-fail/` (currently `ep01v3-video/`, built on `ep02-video/`'s production-loop pipeline: `base.py`, `beats.py`, `gen_audio.py` + `gen_audio_el.py`, `render.py` with scan/preview/video/srt/events, `mix_audio.py`, `sheet.py`, STYLE-GUIDE/STORYBOARD/VERIFY, README with the rebuild commands). Copy into a NEW dir for a rebuild; never edit a shipped episode dir in place. Series style guide: `../narration-style-guide.md`.

**Model:** Sai's rule is that video work runs on Opus 5.5 (`claude-opus-5-5`) unless he names another model for the task. From another model, write a self-contained brief file and run `hermes chat -Q --provider anthropic -m claude-opus-5-5 --yolo --max-turns 250 -s narrated-explainer-video,filipino-explainer-video,history-explainer-videos --query-file <brief> > <scratch>/out.txt 2>&1` as a background job with notify (a full build takes 1 to 2 hours). Put a known stop condition in the brief (for example, voice quota too low: stop and report), and tell the child to put its summary LAST, because late background-job notices can overwrite its final reply. If the reply is only job chatter, read the project's VERIFY.md instead.

**A channel's look (Vox, Kurzgesagt, ...) without HyperFrames Pro:** style templates and reverse-any-video are Pro-only. Use the free route in `references/channel-style-from-reference.md`: download one real episode, measure its grammar, then build to it with Commons photos, rembg cutouts, Kokoro and synthesised music. When Pro comes up, offer this route instead of stopping.

**Brand or agency explainers** (English, a service pitch, built in HyperFrames rather than pycairo): see `references/brand-explainer-and-hyperframes-handoff.md`. It covers the surface-versus-buyer check, grilling Sai on a direction (clarify-tool rounds), story shapes for a service menu, script linting and word budgets, the storyboard generator and panel board, ElevenLabs word timings, censored stock assets and the Claude Code Sonnet handoff.

## Standing preferences (apply every time)
- **Facts first.** Every claim in the narration must have a source in a fact-check table before anything is produced. Prefer primary/peer-reviewed sources (World Bank API, nobelprize.org, journal papers) and pull numbers yourself rather than trusting secondary summaries. Cut any claim you can't source.
- **Wording guardrails:**
  - GDP per capita is an "average", never "karaniwang Pilipino".
  - Say "marami", not "lahat", unless it's literally all.
  - Don't attribute a comparison to a book that doesn't make it.
  - When a ratio depends on the measure (current US$ vs price-adjusted), say so and label it on screen.
- **Living people / recent cases:** court rulings, COA/Ombudsman findings or Senate records only. Say "inakusahan" until there's a final conviction.
- **Visuals:** no faces or likenesses of real people (text labels or generic silhouettes only), no weapons even in rebellion/war beats, accurate flags, and only the sourced numbers on screen.
- **Language and voice:** mostly-Filipino narration with a female Filipino voice, delivered in the Moobly TV documentary register: formal Filipino connectors, English terms glossed with "o …", a rhetorical-question hook, a reflective close. See `references/voice-and-style.md`.
- **Format:**
  - vertical 9:16, 1080×1920, 30fps
  - burned-in word-highlight captions above the bottom 400px (Facebook UI); nothing important in the top 250px
  - about 2 minutes long; loudness −14 LUFS
- **Deliverables:** the MP4, a `.fil_PH.srt`, and the rebuild kit. When restyling, keep the previous cut (`-v1.mp4`, `narration_v1.py`) so the user can compare.

## Procedure
1. **Research + script.** Write narration lines grouped by scene, with a numbered fact-check table (claim → what the source says → source). If the user wants to feed an external AI video tool, also write a production brief: scene intent, beats, on-screen text, avoid-list, shot prompts.
2. **Narration file.** Put `(caption_text, tts_text)` pairs per line in `narration.py`. Caption text uses digits; TTS text spells numbers the way Filipinos say them (`references/voice-and-style.md`).
3. **Voice.** There are two backends, and both write `build/voice.wav` + `build/timeline.json` (absolute line and word times):
   - `gen_audio.py`: edge-tts, free, uses WordBoundary events;
   - `gen_audio_el.py`: ElevenLabs, more natural, billed per character and cached per line.

   Before spending ElevenLabs characters on a full take, compare voices on a short hook (`references/voice-and-style.md`). Before overwriting the final MP4 with a new voice, keep the previous cut (`-v2-edge.mp4` etc.).

   **Check the ElevenLabs quota first** (`GET /v1/user/subscription`: `character_count` vs `character_limit`; an episode needs about 2.4k to 2.6k characters, and edited lines miss the cache, so count everything as billable). If it's short, ask Sai before building. The subscription endpoint answers normally even when the account has a payment hold, so also voice one word through `/with-timestamps` before writing the full take: a hold returns 401 with `"code":"payment_issue"` on every TTS call. On a hold, build with edge-tts (same words-file format, keep the ElevenLabs script for the re-voice) and tell Sai the invoice is blocking it. When a post date is close, his choice is to build now with edge-tts Blessica and re-voice with Sarah after the reset. That works because everything downstream re-times from `timeline.json`, so keep `gen_audio_el.py` in the project and document the swap in its README.
4. **Verify the voice.** Transcribe with faster-whisper (`small`, `language='tl'`, plus `'en'` for number checks) before rendering. Fix any mispronunciation by respelling the TTS text, never the caption.
5. **Animate.** `render.py` draws every frame with pycairo. Beats key off `Wd(scene, line, needle)` word times, so after any script edit check that every `Wd` needle still appears in the new TTS text.
   - Preview stills with `render.py preview t1 t2 …`, montage them with `sheet.py`, and inspect the sheet visually for overlaps before the full render.
   - Details: `references/render-pipeline.md`.
6. **Mix.** Run `render.py events`, then `mix_audio.py`. It builds a synthesized ambient score ducked under the voice, plus synthesized SFX on the beats. No licensed music means no copyright strikes. From Ep 2 onward, build the score on a per-scene tempo grid (`beats.py` → `build/beats.json`) so scene changes land on downbeats and slams on eighth notes; this is loop 3 in `pickle-blinders-kit/content-studio/.claude/skills/edit-video/references/production-loops.md`. Run the other loops too: style guide, beat-grid table, and a critique round scored on hook/clarity/brand/rhythm/depth/sound/polish, logged in `VERIFY.md`.
7. **Render + mux.**
   - Whenever the timing changed, scan every frame for exceptions first (`references/render-pipeline.md` → Robustness).
   - `render.py video 11`: parallel segments piped to x264, about 1 minute for 2.5 minutes of video.
   - Mux with ffmpeg using `loudnorm=I=-14:TP=-1.5:LRA=11` and `-movflags +faststart`.
   - `render.py srt` writes the caption file.
8. **Final check.** Pull frames from the final MP4 at each scene, montage and inspect them, and confirm loudness with ebur128. Tell the user plainly what automated checks can't judge, such as how natural the delivery sounds to a native ear.
   - **Review the frames yourself; don't trust the build's own critique scores.** A builder that scored every axis 9 had stamps covering titles and years touching the frame edge. Look at single frames at about 540 px wide or larger, or zoom into crops, because a downscaled contact sheet hides text-on-text overlaps. Send any issues back as a targeted polish pass with frame times, then check the re-render the same way. The quality bar is `references/render-pipeline.md` → Animation quality checklist.

## Pitfalls
- **Self-scored critique rounds run generous.** Ep 1 v3 scored itself 9 on every visual axis while stamps covered titles ("WHY INSTITUSYON FAIL", "REF?RM") and years touched the frame edge. Always do an independent pass: pull frames from the FINAL mp4 and inspect them at full resolution or in crops, because downscaled contact sheets hide overlaps. Then run the layout audit (`ep01v3-video/qa_audit.py` via `./audit.sh`), which checks text overlaps, 60 px edge margins, contrast and safe zones for text drawn through the pill/text helpers. Icons, flags and figures still need eye checks.
- Stamps and badges must land on empty space, never across a title. Keep labels at least 60 px from the left/right edges, and keep the caption box opaque between back-to-back chunks so it never looks dimmed mid-line.
- When ElevenLabs quota is out, build with edge-tts Blessica and keep `gen_audio_el.py` in the project for a later re-voice; the animation re-times from `timeline.json`.
- Check glyph coverage (fontTools cmap) for every symbol you put on screen: Nunito and Fredoka lack `→` and `⅔`, which render as tofu boxes. Use words or "2/3" instead.
- With Pillow variable fonts, read `get_variation_axes()` for the axis order: Fredoka is `[weight, width]`, and passing the axes reversed silently renders the Light weight.
- Background shells may not inherit PATH. Give `uv`/`ffmpeg` absolute paths, or export PATH in background commands.
- Clamp both slice lengths when adding a sample into a numpy buffer near its end (an `add_at` helper). `out[st:st+len(x)] += x[:len(out)-st]` breaks once `st` is past the end.
- Never animate counters through in-between values, because those aren't sourced data. Show only the real data points: cross-fade the labels and hide them during growth.
- Duck the bed by the voice LINE times (a mask that bridges pauses under ~0.45 s), not by the voice level. TTS takes drop 10 to 15 dB on the last words of a phrase, so a level-driven duck lets the bed up exactly on the quietest words.
- When the voice may not be edited, check voice against bed in the 300-3400 Hz band per shot and per 0.4 s window, and trim any SFX that falls on a soft word until the voice is a few dB above it. Skip windows where the voice itself has no in-band energy (a bare 's').
- A mono voice copied to both channels reads about 3 dB louder in BS.1770 than the mono file. Set gains from a measurement of the stereo mix, and confirm the written file with ffmpeg `ebur128=peak=true`.
- When locking a storyboard to a recorded voice: put each cut on the frame at or just before the shot's first word, give the pause after a line to the outgoing shot, mark word-synced cues in the data (for example `(on 'word')`), and make the build fail when a cut or pinned cue drifts from the word times.
- A foreground terminal call with a timeout above 600 s is moved to the background. Keep audio builds under that, or poll the process.
- `ffmpeg -vf fps=1/1.5,tile` contact sheets don't take the frame at each label time. They can take one up to half an interval later, so a "37.5 s" tile may show the next glide in flight. Use exact `-ss` grabs (a frames.sh grid stamped with the time) before calling a moment broken.
- Chromium print-to-PDF for storyboards and AV scripts:
  - A `position:fixed` footer with a negative `bottom` prints in the wrong place, at the top of pages or not at all. Put the credit inside each page block instead.
  - Table rows with `break-inside: avoid` leave a half-empty first page. Use CSS-grid block rows.
  - Timeless sets section numbers like 767.41 tight enough to read as 76741. Open the periods (hair space or margin) in chips on screen and in docs.
