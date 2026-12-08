# End sequence on a finished film (recipe)

Use when a finished, captioned film gets a new or replaced end card (a platform CTA, a brand sign-off) without re-rendering the film. Sai's bar: the ending must look as crafted as the film. A crossfade into a flat card with popped-on icons was rejected as "too plain"; build a motivated physical move and textured props.

## 1. Find the cut and the plate
- Look at the film's last ~8 s at 1 fps, then frame by frame at the old end screen's arrival. Note the last clean frame (the old end card's first frame must never be used) and when the last spoken word ends.
- Start the ending ~2 s before the last word ends so the transition overlaps the live film. The cut time should be a frame boundary AND an AAC frame boundary (t x 48000 / 1024 whole; e.g. 432.000).
- Extract the plate as a video (no stills): `select='between(n,F0,F1)',setpts=N/24/TB,tpad=stop_mode=clone:stop_duration=…` at CRF ~6. Check frame 0 and the last frame against the source (mean |diff| < 0.5).
- Bake the defocused copy with ffmpeg (`gblur=sigma=4`, saturation 0.25, ~20% darker) as a second video and crossfade to it; HyperFrames forbids CSS filters on footage. Desaturate hard: a blurred red prop in the desk strip reads as a stray accent for the whole hold.

## 2. One timeline, two builders
- `timeline.py` holds every beat time; `build_html.py` (picture) and `build_audio.py` (sound) both import it, so a re-timed beat moves its sound too.
- Bake props in Pillow with seeded noise: paper = base colour x the film's paper texture + grey tooth + low-frequency mottling + fibres; torn edges = an edge profile (three noise octaves) with a light fibrous band and hairs; shadows as separate RGBA PNGs (lifted: blur ~26, opacity ~0.6; resting: blur ~12 + a 2.5 px contact line).
- Ink on paper: multiply blend + a CSS mask from the halftone-grunge texture (paper tooth, voids); rubber stamps: a coarser wear mask, double border, 3-7 deg, the block's blurred shadow 2 frames before the hit, 1.12 overshoot for 2 frames, a 2-frame shake, a radial dent shadow pulsing off.
- Use the brand kit's own shapes (outlined wordmark split per letter with clipPaths, the kit footprint function); never redraw them.

## 3. The transition that worked (3 planes, one move)
- A trail of footprints walks off the film's hero prop while the last line plays (2-frame presses, a paper thud on each).
- On the last word's end a cream sheet slides up from below on twos (power2.inOut, ~1.1 s, 2.4 deg tilt flattening, 10 px overshoot); the desk behind pushes 6%, crossfades to the soft copy and dims 30%; a blurred fore prop rides in at 1.25x the sheet's travel; the film's finishing stack (halftone, vignette, grain, dust, leak) fades up during the move so frame 0 is the film's own frame.
- Then one prop every 0.2-0.6 s, each with an entrance and a sound; the last element ends >= 4 s before the end; the hold has only a 2-3% drift, grain and boil.
- **A full-frame sheet sliding up hides its own drop shadow** (key light top-left: the shadow falls under the leading edge). Keep the sheet ~50 px narrower than the frame on each side so its edges show the lifted shadow on the desk; while it travels add a faint blurred halo above the leading edge and a lifted-edge shade on the sheet (start the shade below the torn edge and mask its sides, or it shows as straight lines); swap to the tight contact shadow on landing.
- **A front-loaded ease on a big entering sheet reads as a jump, then dead paper.** power3.out covered 75% of the frame in 0.4 s and left 0.6 s of blank creep; power2.inOut over ~1.1 s shows the travel. Put the first element on it within 3 frames of the landing.
- Page flips: `rotationY` about the spine with `transformPerspective`, two faces with `backface-visibility:hidden`, a shade div on each face darkening toward edge-on, and the page shadow swapped from one half to the other at the midpoint.

## 4. Sound
- Film part: the limited master until the voice ends, then the music stem (drop the sfx stem where the old end screen's sounds begin). Room tone ~-60 dBFS under the card.
- Each SFX normalised to a target peak (-24 to -14 dBFS under the music tail) and placed by its envelope peak; verify with a script that reads the SFX bus and reports peak-vs-picture offsets (expect 0 ms). Typewriter ticks under -21 dBFS peak vanish under a music hit.
- Write a CREDITS file from the sound library's manifest (licence + source per file used).

## 5. Assemble and prove
- Video: one H.264 encode of (old film frames 0..cut-1 + the ending), trim by `end_frame`.
- Audio: splice the old AAC packets with a fresh encode (`sound.md`, "Splicing a new ending"); fix the dropped priming with `-itsoffset -0.021333333`.
- Prove the join: 1 fps 80x45 block means over the film part (calibrate: the same film one frame later scores ~3; a clean re-encode ~0.3) and the decoded audio residual with lag search (spliced packets give bit-identical, lag 0).
- QA on the delivered file: a 10 fps strip across the transition, 4 fps across the ending, full-size frames mid-transition / mid-build / hold, the hold at 640 px, a distance check of every ending frame against the old end screen's first frame, ebur128 Summary. Then 2-pass the small copy to a size budget.
