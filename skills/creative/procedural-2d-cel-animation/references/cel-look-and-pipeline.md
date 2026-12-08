# Cel look and pipeline numbers

## What the reference shows (Sanmao-era TV cel)
- Characters: flat base colour, one hard shadow shape, no skin highlights, dark-brown outline (about 0.5% of frame height). Kids ~3.5-4 heads tall, adults ~6; big round heads, small noses, dot or almond eyes, expressive brows, thin 4-finger hands.
- Skin base #F4BE8A, shadow #DC9A66; clothes in mustard, maroon, olive, khaki, faded blue; night scenes teal/grey-blue with neon accents.
- Backgrounds: painted brush gradients, grime streaks, hard-edged lit/shaded blocks, low vanishing point.
- Motion: drawn on twos (12 drawings/s) at 25 fps, long holds on dialogue, few smears, slow pans/push-ins, parallax only in chases.

## Implementation numbers that worked
- Local character space 1000x1600, feet y~1500, centre x=500; scene 1920x1080.
- Shadow = mask of the shape offset by (-dx,-dy) clipped to the shape; outline = stroke of the same path plus a slightly offset copy for line weight variation.
- Painted edges: SVG feTurbulence + feDisplacementMap (baseFrequency 0.012 x 0.036, scale 26). Grain: feTurbulence overlay blend at ~0.55 opacity.
- Walk cycle: 8 phases, leg swing 27 deg, arm swing 24 deg, knee bend from phase offset; run 48/62/85. Re-ground by shifting the figure so the lowest ankle sits on the ground line each frame.
- 3/4 head turn: scale features x by (1-0.3|turn|), shift by turn*0.95*rx, hide the far ear, clip to the head outline; hair shifts less (0.3).
- Visemes: vM vA vE vU o vF vL grin; text->viseme by vowels and b/m/p, f/v, l consonants, one mouth per drawing on twos.
- Render: 8 parallel chromium screenshots (about 0.4 s/frame at 1080p), ffmpeg `-framerate 12 -i d%04d.png -vf fps=24,gblur=sigma=0.5,noise=alls=4:allf=t -crf 20`.
- Sound mux: `-af loudnorm=I=-16:TP=-1.5`; the synthesized bed measured -18.8 LUFS, so raise the mix gain before loudnorm if a hotter result is wanted.
