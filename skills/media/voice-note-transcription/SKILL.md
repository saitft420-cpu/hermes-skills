---
name: voice-note-transcription
description: Use when transcribing a voice note or audio file to text.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [audio, transcription, whisper, voice-note, whatsapp]
    related_skills: [client-marketing-plan, edit-video]
---

# Voice note / audio transcription (local Whisper)

Sai drops a WhatsApp voice note (.opus) or other audio and says "transcribe, make a text version, analyze, take
it from there". Deliverable: a clean transcript saved as markdown next to the related project, a short analysis of
who/what/ask, then actually starting the work the message asks for.

## When to Use
- An attached or local audio file (WhatsApp .opus, .m4a, .mp3, .wav) needs a text version.
- A client/boss voice note carries instructions to act on.

## Procedure
1. Probe: `ffprobe -hide_banner "<file>"` for duration; check cached models in
   `~/.cache/huggingface/hub` (faster-whisper base/small/medium/large-v3 are cached here).
2. Convert to 16 kHz mono WAV and feed faster-whisper a numpy array, not the path:
   ```bash
   ffmpeg -y -loglevel error -i "<file>" -ar 16000 -ac 1 wa.wav
   uv run --with faster-whisper python -c "
   from faster_whisper import WhisperModel; import wave, numpy as np
   w=wave.open('wa.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
   m=WhisperModel('large-v3',device='cpu',compute_type='int8')
   segs,info=m.transcribe(a,beam_size=5,vad_filter=True)
   print(info.language,info.language_probability)
   for s in segs: print(f'[{s.start:.1f}-{s.end:.1f}] {s.text}')"
   ```
   Passing the file path makes faster-whisper decode via PyAV, whose version pulled by `uv --with` can reject its
   `metadata_errors` kwarg; the WAV array route skips PyAV. Run in the scratch dir. large-v3 int8 on CPU handles a
   1-minute note in about a minute; set terminal timeout 600.
3. Clean the output: drop segments past the real duration or repeated filler lines at the end (Whisper hallucinates
   "I'm going to go ahead and get started"-type loops on trailing silence), and say you removed them.
4. Proper nouns are the weak spot: treat brand/person names as "as heard" and resolve them by web search (owner's
   LinkedIn, company register, site contact email) before building on them. State the mapping and confidence.
5. Save `<project>/brief-<date>-voice-note.md`: source line (sender, length, model), the transcript as a quote,
   names-to-confirm note, and the ask broken into numbered items.
6. Reply with the transcript, a tight analysis (who, the ask, the catch), then proceed with the work; for client
   marketing asks follow skill `client-marketing-plan`.
