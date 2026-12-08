---
name: human-voice-to-pipeline-video
description: Use when a human voice replaces TTS in the Ep 1 video.
---

# Human voice recording -> Ep 1 pipeline video

Reference build: `outputs/content/why-nations-fail/ep01-tagalog-video/` (README.md has the rebuild order; scripts build_align / find_bounds / asr_lines / build_voice / build_timeline / retarget_needles / mux.sh).

## Rules learned

- Check L-R first (phone files are often dual-mono). A mono file measures 3 dB lower LUFS than the same audio as dual-mono stereo; say which one you quote.
- Apparent "noise" on a phone memo is mostly sub-80 Hz handling rumble: high-pass first, then measure the real floor (quietest 50 ms frames) before deciding on a denoiser. afftdn did nothing measurable here; do not apply it by default.
- Do not trust Whisper segment/word times near pauses: first words after a long pause start 0.1-0.7 s early and sometimes sit inside the pause. Cut boundaries from a 150-4000 Hz envelope (quiet run < -42 dB), re-run Whisper per line clip (language tl), then move any word that starts inside an internal pause to the pause end (build_timeline.fix_pauses). Verify needles with needle_energy.py.
- Whisper `en` mode translates Tagalog lines into English: never use it as a timing pass.
- Full-band meters see handling thumps as loud speech; use the speech band for onset/offset detection.
- A dynamic cut on 70-170 Hz hits normal male F0; measure 90-150 Hz vs 200-1000 Hz after the high-pass before keeping any plosive guard.
- Pad quiet room tone from the recording's own lead-in when a scene gap is longer than the natural pause; crossfade every cut 15 ms.
- Keep line gaps at min(natural, 0.42 s) and scene gaps at 2.2 s; the visuals expect these.
- Re-key beats with a (scene, line, old needle) -> new needle table, regex-rewrite the copy, then run needles.py (0 missing) and needle_report.py to eyeball each target word.
- Compare the md script to narration.py programmatically (check_narration.py): a hand-typed copy silently dropped a word ("lang").
- Never `pkill -f` a pattern that appears in your own command line.
