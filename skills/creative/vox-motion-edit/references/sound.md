# Vox sound system (037, 007, 013, 038, 066)

"If your animation looks right but still feels a little off, the sound is usually what's missing." Vox audio is an intriguing background track that pulls you in, a slight analog ambience, and SFX with an almost ASMR quality.

## Library (six folders, `Prefix_Name NN.wav`)
| Folder | Search terms |
|---|---|
| Tactile | paper movement, paper shuffle, page turn, book slide on desk, notebook handling, pencil/pen writing, marker stroke |
| Mechanical | stopwatch tick, mechanical click, toggle switch, rotary dial, camera shutter (mechanical), gear, lever, light switch, **circuit breaker**, kill switch |
| Whooshes | soft whoosh, **low whoosh**, air movement, fabric whoosh, cloth movement |
| Tech | keyboard/laptop typing, single key press, mouse click, trackpad click, subtle UI click, electrical hum |
| Ambience (analog only) | vinyl crackle, tape hiss, projector hum, film projector, room tone, quiet office |
| Misc | |
Sources: Soundly (free tier indexes your local folder), freesound.org, Musicbed for music. Here, get files through `/media-use`. Physical sounds only: keys and mice, never synthetic UI bleeps. Digital sounds are allowed only "slightly digital, not too much".

## Visual event → sound
| Visual | Sound | Level |
|---|---|---|
| Any move, push-in or element entrance | low whoosh (rate-stretched per use) **stacked with** paper or cloth | −10…−18 dB |
| Paper, article or newspaper enters | paper movement | −10…−20 |
| Panels slide | book sliding on a table | low |
| Pen, marker or line draws on | marker or pencil, or stopwatch ticks for a creative twist; trim to the draw duration | −12…−18 |
| Highlighter | marker copy, rate-stretched, + paper | −10 |
| Flash / frame change | camera shutter, "really minimal" | ≈ −10 |
| Hard-cut contrast callout | **circuit breaker** on the cut | −10…−16 |
| UI windows or cursor clicks | mouse click, alternating with laptop key (vary each hit) | ≈ −10 |
| Something collapses | cloth movement, faded | |
| Fast chart line | whoosh + stopwatch tick (tick well down) | |
| Themed scene | short, very low thematic ambience (projector hum under film) | −30…−35 (≈) |
| Music genre | marimba / pizzicato underscore: emotionally neutral, stays out of the voice's frequencies (007) | |

## Rules
1. Every movement gets a whoosh; stack a tactile layer on top.
2. Sound like you design: in a busy scene, sound **only the hero** element.
3. Never repeat an identical sample back to back. Rate-stretch ±5–15%, use another take, or switch category (click → key).
4. Sync can be a few frames loose; it suits the choppy stop-motion feel.
5. J-cut: start a new scene's SFX 2–6 frames **before** the picture so the brain preps for it.

## Mix
- VO peaks at **−6 dB**. Music **−20 dB**. SFX **−10 to −20 dB** (his graphic shows "Sound fx −15db").
- Music "frequency pocket" (Premiere Mastering → "Make Room For Vocals", SEEN): peaking EQ at **1938.7 Hz, −20.3 dB, Q 0.3** on the music track, plus Tube exciter 20%, widener 100%, loudness maximizer 20%. It's a static EQ dip, not sidechain compression.
- ffmpeg pre-mix of the music bed: `equalizer=f=1939:t=q:w=0.3:g=-20,volume=-20dB`.
- HyperFrames: one `<audio id="sfx-…" class="clip" data-start="…" data-volume="…">` per hit (`data-volume` is linear gain: −10 dB ≈ 0.32, −15 ≈ 0.18, −20 ≈ 0.1). Or pre-mix the SFX bus in ffmpeg with `adelay` + `asetrate` variation + `amix=normalize=0`, and place a single `<audio>`.

## Splicing a new ending onto a finished film's sound

- **Continue from the limited master, not the stem sum.** The stems add up to the master within about -46 dB, but their sum peaks hotter than the master's limiter let through (-1.49 vs -1.9 dBFS on the war-on-drugs tail). Take `master.wav` up to the last voiced moment, then crossfade (40 ms) to the stems you keep.
- **Keep the film's own AAC packets up to the splice.** Cut on an AAC frame boundary (t x 48000 / 1024 a whole number; 432.000 s is), copy the old file's packets before it and a fresh 256k encode of (decoded old audio + new ending) after it, joined with the concat demuxer (`outpoint` / `inpoint`). The film part then decodes bit-identical and the join is one MDCT overlap between two encodes of the same signal (no click, residual at coding-noise level).
- **The concat demuxer drops the AAC encoder priming:** the joined track plays 1024 samples (21.3 ms) late. Remux with `ffmpeg -itsoffset -0.021333333 -i joined.m4a -c copy fixed.m4a`, which writes the edit list back, and check the lag against the old file by cross-correlation (expect 0 samples).

## Changing the music bed on a finished film (audition first)

When Sai asks for a different bed ("a little upbeat with a serious documentary feel"), give him audition clips to choose from before any rebuild; nobody on the agent side can hear them.

1. **Shortlist from the catalogue's own tags.** Kevin MacLeod's full catalogue with BPM, feel and instruments is one JSON: `https://incompetech.com/music/royalty-free/pieces.json` (send a browser User-Agent). Files: `https://incompetech.com/music/royalty-free/mp3-royaltyfree/<URL-quoted title>.mp3`. CC BY 4.0, credited like the existing beds in `assets/audio/CREDITS.md`.
   - "Upbeat but serious" filter: BPM 96–128; feel contains Driving, Grooving, Mysterious, Dark or Suspenseful; feel excludes Humorous, Silly, Bouncy, Bright, Epic, Eerie, Action; synth/percussion/piano/bass instruments; length ≥ 2:30. Read the descriptions of the survivors and drop lounge, jazz, waltz and "podcast theme" pieces. On the war-on-drugs film this gave Rising Tide, Secrets of the Schoolyard, Twisting, Invariance and Industrial Cinematic.
2. **Audition over the film, not raw.** For each candidate cut a 45 s clip of the current captioned render's cold open with the VO and SFX stems and the new music ducked under the voice:
   ```bash
   ffmpeg -t 45 -i <captioned-render> -t 45 -i audio/vo.wav -t 45 -i audio/sfx.wav -t 45 -i "<track>.mp3" -filter_complex \
    "[3:a]aresample=48000,loudnorm=I=-24:TP=-3:LRA=11,afade=t=in:d=1.5,afade=t=out:st=42:d=3,aformat=channel_layouts=stereo[m];\
     [1:a]aformat=channel_layouts=stereo,asplit=2[v][vk];[m][vk]sidechaincompress=threshold=0.03:ratio=4:attack=60:release=500[md];\
     [v][2:a][md]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
    -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest "<n> - <track>.mp4"
   ```
   The film's ducked music stem sat about −27 LUFS; −24 before the duck lands near it. Write the clips outside the project (e.g. `~/Videos/<film>-music-previews/`) and send them with a table: track, BPM, the composer's feel tags, one line on what it is, your pick first. Say the picks came from tags, unheard.
3. **Ask one or two beds.** Offer one bed for the whole film or a two-piece edit (the upbeat bed for most, a darker one under the killings/conflict section), per the arc rule in SKILL.md step 5.
4. Only then brief the rebuild: re-mix the whole film to its new length on the bar grid of the chosen bed, update CREDITS and DESCRIPTION.
