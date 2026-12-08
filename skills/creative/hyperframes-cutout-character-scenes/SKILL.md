---
name: hyperframes-cutout-character-scenes
description: Use when animating SVG cartoon characters in HyperFrames.
---

# Cutout-character scenes in HyperFrames (Balik Tanaw style)

For 9:16 scenes where characters talk only through message bubbles, built from the project's own SVG cast (`balik-tanaw/characters/`, `brand/build_characters.py`). Load `hyperframes` (+ `hyperframes-cli`) first; this adds the character-animation layer. Video work runs on Sonnet 5.5.

## Workflow
1. Script first as a beat table (time, shot, action, bubble). Grill the user BEFORE drafting (emotion, setting, who is present, what goes wrong, ending); mark every line that is not the user's memory as "mine, cut freely". `clarify` allows max 5 questions per call.
2. Storyboard PNG (SVG panels from the cast art, screenshot with `chromium --headless --screenshot`), user approves, then build the animation.
3. Scaffold `npx hyperframes init <name> --non-interactive --example blank`. Keep generators OUT of the project root (put `build.py`, `template.html`, `audio.py` in `src/`): lint errors on a second root HTML file with `data-composition-id`.
4. Verify with `npx hyperframes snapshot . --at t1,t2,... -o /tmp/dir` (writes contact-sheet.jpg) and look at frames; then `npx hyperframes check`; then `render --quality draft` (about 1 min for 60 s); extract frames from the MP4 with ffmpeg to confirm the render matches the snapshots.
5. Standing preference: leave the studio running (`npx hyperframes preview --background`, http://localhost:3002/#project/<name>) and copy the draft MP4 to ~/Documents.

## Rig design
- Generate the HTML from Python: each body part is an absolutely positioned 0x0 `div.p` at its pivot, holding an `<svg width=1 height=1 overflow:visible>` whose inner `<g>` is translated by minus the pivot. GSAP `rotation` then pivots exactly (SVG `svgOrigin` fights nested transforms). Hierarchy: kid > scale > legs, torso > (arms > can, head).
- Face = separate groups (eyes open/closed, mouths smile/grin/whistle/frown/shock) toggled with `tl.set` opacity. Whistle = eyes closed + pink pursed ring + floating note svgs + head tilt back.
- Walk cycle = leg `fromTo` yoyo with `immediateRender:false` + torso bob + `tl.set` reset after. Without `immediateRender:false` the "from" pose is applied at time 0 and corrupts earlier frames.
- Front-facing sprites walk sideways; for depth tween y and scale together. Emerge a character from a house by fading in at the door base and walking toward camera.
- Camera = tween `x` on parallax layers (far .1, mid .25, trees .5, ground 1, foreground 1.2). Zoom = tween `scale/x/y` on one wrapper with a fixed transform-origin; x/y = target - origin - z*(focus - origin).
- Speech bubbles live inside the character wrapper (they follow it), 48-60px text for phones, popped with `back.out`, kept inside the 1080 frame; stagger overlapping bubbles in time rather than space.

## Things tied to a moving rig (strings, kites)
- Compute them from the DOM each frame in world coordinates: `getBoundingClientRect` of a hidden marker circle (can top, hand), divided by the ground layer's scale ratio. Kite paths are keyframe tables (t, x, y, rot, sag, wobble) with Catmull-Rom plus a blend window from the previous segment, so carried and flying states never jump.
- Do NOT drive this from a tween `onUpdate`: HyperFrames seeks with events suppressed, so snapshots show stale state. Add one tiny tween per 1/30 s slot at the END of the timeline using `modifiers: { v: val => { draw(start + val*dt); return val; } }`; modifiers run on every seek, after the earlier pose tweens.
- Zero-size SVG roots are not rendered (`width:0;height:0` hides the svg even with overflow visible): give markers like knots/bursts `width:1px;height:1px`.
- `z-index` only applies to `position:absolute` children, and a container with its own z-index traps its children below the characters' stacking contexts.
- Never animate `top`/`left` (StaticGuard rejects it); use `x`/`y`.

## Sound and probes
- Synthesize sound with numpy (`uv run --with numpy python src/audio.py`): FFT-filtered noise for wind, sine glides with vibrato for whistles, decaying harmonics for plucks, bubble pops at cue times dumped from the page (a `?dbg=T` hook that writes bubble and walk times to a `<pre>`). Attach with `<audio data-start data-duration data-track-index>`.
- `browser_exec local=true` fails while the user's Chrome is open; probe page state with headless `chromium --dump-dom file://...?dbg=T` instead.
