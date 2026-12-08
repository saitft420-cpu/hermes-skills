# Rough cut from frame sequences (ffmpeg + synthesized audio, no extra tools)

Worked example: `sai-pms/crypto-penguin/src/edit.py` (29 shots -> 23.5 s MP4). Only when the user asks for a sample/rough video; never before.

## Procedure
1. EDL table in code: one dict per clip (shot, loops, punch zoom, fade-in/out colour, text callouts, SFX tags `name@fraction`). Story order with b-roll as short cutaways (0.3-0.7 s) between main beats; repeat very short b-roll via loops.
2. Per clip: `ffmpeg -stream_loop L -framerate 12 -i f_%04d.png -vf fps=24,<zoom>,<drawtext>,<fade>` (12 fps drawn, shown on twos). Punch-in = `scale=w='trunc(W*(z0+(z1-z0)*t/D)/2)*2':eval=frame,crop=W:H`. drawtext: bold DejaVu font file, boxed, fade-in via `alpha`; escape `:` in text. Flash/whip transitions = `fade=t=in:color=white` of 2-3 frames; black fades only for open/close.
3. Concat with the concat demuxer (`-c copy`), then one final pass: `noise=alls=3:allf=t,vignette=PI/6.5` and AAC audio, `-crf 20 -maxrate 12M`. Heavy grain at low crf balloons the file (160 MB for 23 s); keep grain light.
4. Audio in numpy/scipy (`uv run --with numpy --with scipy`): per-mood bed (tense minor / win / tropical / end) from kick, hat, snare, saw plucks and pads on a bar grid; SFX synthesized (clicks, buzzer, trombone, ching, whoosh, stamp, engine, pop, coins, cheer). Place SFX at clip start + fraction x clip duration. Soft-clip with tanh, scale to ~0.8, fade the last 0.9 s.
5. Verify: ffprobe duration/fps/size, `volumedetect`, and a contact sheet of frames sampled at the overlay moments (title, per-trade labels, location card) viewed with vision; check labels do not cover UI.

## Pitfalls
- Summing audio arrays of different lengths raises a broadcast error; use a pad-and-sum helper for every layered SFX.
- White-flash fades longer than ~0.1 s read as a blank white frame in a sampled check and on screen; keep them 2-3 frames.
- State honestly that audio was measured, not heard, and that a synthesized score sounds generic; offer to swap in a real music bed.
- Report where quality stands (strong vs weak) and the one next-step decision, not just the file path.
