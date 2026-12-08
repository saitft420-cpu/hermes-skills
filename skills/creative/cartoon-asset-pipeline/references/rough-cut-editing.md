# Rough cut from frame sequences (timing, transitions, weight)

Worked example: `sai-pms/crypto-penguin/src/{edit,ovl,seq_walk}.py`.

## Ask before cutting (grill the user)
Batch these in ONE clarify call: runtime ceiling; how loss/win/flex beats are weighted and paced; how the hardest scene change should land; how big the payoff number is and how it hits; where the signature text goes and what 'intense' means. Answers decide edit structure; guessing produced an 'abrupt, too short, payoff too small' review.

## Edit structure
- Edit list = table of clips (shot, transition-in, text, punch zoom, sfx tags, overlays). Durations come from frame counts / 12; total = sum - sum(transition overlaps), so a 'about 40 s' target needs ~44 s of raw clips.
- Soft cuts: ffmpeg `xfade` chain (dissolve, circleopen, wipeleft, zoomin, fadeblack, fadewhite, slideleft). Match transition to meaning: dip to white for payoffs, black for time/mood breaks, circleopen for click -> screen, wipes for cutaways.
- Weight = screen time + sound + stillness. Equal slow loss beats, a freeze/silence beat before the win, the longest build on the win, quick flex montage.
- Payoff number: roll the counter with an ease-in cubic on a continuous chart, escalate shake/zoom/green tint, flash on the climax frame, then coin burst + big popup. Make the earlier losses sum to <1/1000 of it.
- Repeating-text motif: transparent PNG sequences at 24 fps (slam in 3.2x -> 1x with overshoot, RGB split, glitch slices, impact ring, shake, hold with jitter, fade). Escalate per beat (one more word each loss), then screen-filling on the win. Overlay with `format=rgba,setpts=PTS-STARTPTS+t/TB` + `overlay=eof_action=pass`.
- Continuous scene change (room -> airport): two plates + a moving light-doorway clip; the character stays screen-fixed and waddles; plates pan at the same px/s; match ground line and add a carried prop after crossing.
- Audio: music bed + separate SFX bus; duck the bed ~55-70% at each hit, full silence ~0.45 s before the release; hits layered (sub sweep + crack + noise body + metal + short verb).

## Keep the character in front of the giant text
Render the shot as two sequences: background without him and a transparent RGBA layer with only him (chromium `--default-background-color=00000000`, html body transparent, ffmpeg crop + `format=rgba`). Composite order: picture -> text overlay -> character layer (`format=rgba,fade=t=in:...:alpha=1,fade=t=out:...:alpha=1`). QA must skip dark/black-band checks on transparent shots (flatten onto a mid colour).

## Real music
Free option that worked: Kevin MacLeod / incompetech direct mp3 URLs (CC BY 4.0, attribution required: put a credit line on the end card and in audio/CREDITS.md). Pick by measurement since you cannot listen: BPM by onset autocorrelation, loudness per 2 s, biggest jump. Choose a steady tense track for the losses and a track with a quiet intro + big drop for the win; locate the drop (first 50 ms window above -24 dB), start the track at climax - drop_time, and duck/silence the bed right before it. Normalise each cue's RMS to the same target. Verify alignment in the final wav (level jump at the climax).

## Upgrading frame rate / pace / detail on an existing cut (v4 round)
- Frame rate: make shot length a function of seconds, not frames. `@shot(name, n_legacy)` -> N = n_legacy * PACE * FPS / 12; new shots pass `legacy=False` with real counts. Every motion param must be a function of `ts = i/FPS`; grep for `i % 2`, `i == int(n*x)`, `i in (..)` and replace with `A.osc(ts, hz)` (smooth alternation) / time-window pulses, or flashes become 1-frame blips at 30 fps.
- QA thresholds scale with fps: frozen-pair diff threshold drops (0.15 -> 0.06 at 30 fps); allow-list app-UI zoom/wash shots as flash shots; allow a foreground palm to hide the character for a few frames.
- Overlay sequences timed in the old pace: multiply their clip offsets by PACE.
- Render cost: ~2.5k frames at 1080p ≈ 19 min with 10 chromium workers; run it in the background and poll by counting new PNGs (`find -newer`), never one long foreground sleep (tool timeout 420 s).
- Close-up b-roll looks cheap on flat colour: use a blurred still of the scene (`plate()` <image> with CSS blur) as the background, plus a textured surface (wood/marble decal) under the prop. Refresh plates after the source shot re-renders.
- A 3D ground decal climbs over a painted 2D sky: clip it in screen space to below the horizon line.
- `xfade=zoomin` magnifies the outgoing clip's centre; if the centre is a flat colour (character's visor) it reads as a blank frame. Check every zoomin with a 14-frame tile around the cut.
- Booking/app b-roll: build a fake app UI in SVG (chrome, cards, cursor path with press scale + click ring, success state, toast), give each step a beat (browse -> pick -> pay -> confirmation), and end on a physical confirmation (boarding pass, phone notifications).

## Dwell, physics and cohesion (v5 round, after "frames too abrupt / physics doesn't make sense")
- Minimum dwell: compute clean screen time = clip - transition in - transition out from the EDL. Anything < 1.0 s is unreadable. Keep durations in a seconds table (`DUR`), derive frame counts from it, and make the editor `sys.exit` on violations. Cut cutaways that can't earn 1 s rather than flashing them.
- Weight by story beat: losses get equal heavy beats, the win gets the longest single shot, the flex montage stays quick. Write the plan as a table (TIMING.md) with each act's share of screen time.
- Physics audit: tile 6 frames per shot over time and ask vision for collisions, floating, sliding and clipping only. Usual offenders: limbs drawn inside props, props that pop into existence, "static" set pieces animated by accident, characters placed in traffic lanes, objects with no floor under them, ease-out slide-ins that jump on frame 1 (use ease in-out).
- Cohesion device: a persistent ffmpeg drawtext HUD tied to the story's number ("TODAY P&L"), hidden where the screen already shows money UI, plus one colour grade per act (eq/colorbalance with enable=).
- Overlay timing must be a fraction of its clip, or re-timing shots desyncs the slams.

## Pitfalls
- write_file refuses to overwrite a file you only patched; rm it (backup first) and write again.
- Do not draw the flash rectangle after the character in a shot; it washes the character out and breaks the crown-based QA.
- Re-render only touched shots with `loop.py <shots>`; reduce frame counts => delete leftover frames (QA flags extras).
