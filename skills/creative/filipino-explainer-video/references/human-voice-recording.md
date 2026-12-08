# Human narration: analysis, cleanup, timeline

You cannot listen to audio. Base every quality claim on measurements, ASR and extracted frames, and say so in the report.

## 1. Analyse first (decide the processing from the numbers)
- **Format:** `ffprobe` for the codec, rate and channels. For stereo phone recordings, check whether L and R are identical or one side is bad before you downmix.
- **Level:** integrated LUFS plus the peak (ebur128 / loudnorm print). Count runs of clipped samples. If it peaks at 0 dBFS the gain was too hot, so declip before anything else.
- **Noise floor between words:** if it's already about -66 dBFS or lower, or there's digital silence, the recording app is gating or suppressing noise. Do NOT denoise then, because it only adds artifacts. Denoise gently (afftdn/arnndn) only when there's real hiss or fan noise.
- **Bandwidth:** a steep cutoff around 11 kHz means a Bluetooth mic or lossy source. You can't fix that, so mention it in the tips.
- **Also check:** mains hum, plosive thumps (low-frequency bursts on "p"), sibilance energy at 4.5–10 kHz, and room-echo decay after phrases.

## 2. Transcribe and align
- Use faster-whisper `large-v3`, int8 on CPU (`uv run --with faster-whisper --with numpy`), with `word_timestamps=True` and `condition_on_previous_text=False`. Run both `language="tl"` and `"en"`.
- Whisper has no Cebuano. `small` mangles Bisaya, and large-v3 is good enough to map lines and catch English-word swaps.
- Map the ASR text to script lines. Find retakes and false starts (keep the last clean take), non-script chatter, and word deviations.
- Flag only deviations that change meaning or a fact, and confirm them with a second pass. Make the subtitles match what was actually said.
- Measure the pace two ways, overall and within lines. Rushed short lines (275 wpm on a 5-word question) are the usual problem.

## 3. Edit
- Trim the head and tail. Cut only in silent gaps, with 12 ms fades.
- Normalise pauses to the pipeline gaps: about 0.42 s between lines, about 2.2 s between scenes. Keep comma pauses inside a line.
- Never time-stretch the voice to fix pace. The pause normalisation usually lands it near 150 wpm.

## 4. Voice chain (gentle; it must still sound like the narrator)
Declip (if clipped) → 80 Hz highpass → about -2 dB at 300 Hz (boxiness) → about +1.5 dB at 3 kHz (presence) → de-ess → light 2:1 compression → gain plus a fast limiter → loudnorm -14 LUFS / -1 dBTP.
- ffmpeg's `deesser` made no measurable difference. Use a numpy split-band de-esser on 4.5–10 kHz instead.
- A presence boost can cancel out the de-esser. Report sibilance as unverified until the user listens.
- Save `voice/*_raw_trimmed.wav` (same edit, no processing) next to `*_processed.wav` for A/B.

## 5. Timeline and render
- Build `timeline.json` (line starts and ends, word times, subtitle chunk times) from the ASR word times in the format `render.py` expects. Where ASR words are unreliable, place words between anchors weighted by syllables (expect ±0.1–0.2 s).
- For a partial clip, render only the covered range and fade out about 1 s after the last line.
- Verify the result:
  - Run ASR on the final mix and compare it with the raw take.
  - Measure the final LUFS.
  - Extract frames at key words (numbers, names) to confirm the subtitle and the visual beat land on the spoken word.

## Recording tips to give the narrator
- **Gain:** set it so normal speech peaks around -12 dBFS, never in the red.
- **App processing:** turn off noise suppression, auto-gain and any gate.
- **Mic:** use a wired mic, not Bluetooth. Record at 48 kHz / 24-bit. Keep it 10–15 cm from the mouth, slightly off-axis or with a pop filter.
- **Room:** a soft room, such as a closet or near a bed.
- **Pace:** about 150 wpm. Don't rush the short lines.
- **Retakes:** after a flub, pause 2 s and re-read the whole line.
