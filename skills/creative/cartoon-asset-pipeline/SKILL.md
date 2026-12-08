---
name: cartoon-asset-pipeline
description: "Use when building cartoon assets from a style reference."
version: 1.0.0
metadata:
  hermes:
    tags: [cartoon, characters, props, backgrounds, svg, blender, cel, batang-90s]
---

# Cartoon asset pipeline (reference style in, consistent cast + props + backgrounds out)

First used for Batang 90s (`sai-pms/batang-90s/`): 1-minute serial episodes with b-roll, so assets must be reusable across shots, not one-off drawings. Video work runs on Sonnet 5.5 (Sai's standing rule).

## Standing preferences (Sai)
- Do NOT default to a soft clay/toy 3D look. A procedural-Blender clay cast was rejected outright; the target is the 90s hand-drawn TV cel look from the reference he supplies. When he gives a reference video, the reference defines the style: analyze it, do not ask.
- He wants a loop: build, render, look, critique, fix, repeat, until it is as good as it can get. Do not stop at a first pass, and do not report "done" with known flaws unstated.
- Quality must exceed the (usually low-res) reference: build as vector, render large, then add grain/softness back in a finishing pass.
- Original designs only. Never copy the reference's characters, logos or backgrounds.
- End with: what exists, what is still wrong (from actual renders), what is not built, and 1-2 decisions for him.
- The place a scene is set in has to make sense for the situation: use a real location where it happens (taken from the script's sources), and default to daylight unless the story needs night. A stylish backdrop borrowed from the reference art (a night star-field for a beach hazard) gets sent back, and a change of setting means redoing backgrounds, character lighting, props and the storyboard, so settle it before the style frame. Recipe for changing it afterwards: `references/multi-agent-optimization-pass.md` (re-setting pass).

## Procedure
1. **Get the reference**: `yt-dlp --no-playlist -f 134 -o src.mp4 <url>` (480p is the largest cheap format; a pasted transcript is dialogue only, not visuals). Store under the project's `reference/` for local study only.
2. **Analyze visually**: contact sheets (`ffmpeg -ss T -t 360 -i src.mp4 -vf "fps=1/6,scale=240:-1,tile=6x10" -frames:v 1 s.png`), 10-15 hero frames montaged 2x2, and 40 consecutive frames at 25 fps to read holds/twos. View them with vision. Write STYLE-BIBLE.md: line treatment, shading steps, palette hexes, proportions, background paint style, motion rate.
3. **Pick the medium from the style**, not from what is easy: flat cel look => 2D vector (SVG) rendered via headless chromium (`references/2d-cel-svg.md`); real 3D look => Blender (`references/blender-procedural.md`).
4. **One construction system, many people**: a spec dict (skin, head, build, hair, top, bottom, feet, extras) feeds one builder so the cast reads as one show. Keep expression (eyes, brow tilt, mouth) and pose separate from identity; b-roll close-ups are crops of the same vectors.
5. **Render-look-critique loop** after every change: render, view the PNG with vision, ask for harsh specific defects (anatomy, joints, clipping, floating parts, exposure), fix the top 1-3 per round. Contact-sheet the whole cast to check cohesion.
6. **Prove it in a scene** early (a storyboarded beat with characters, props, background, finishing pass). Scale, ground shadows and strings-not-meeting-hands only show at scene level.
7. Write a README in the asset folder: run commands, done / not done / known flaws.

## Variant: single supplied mascot image + story props
When Sai uploads one character image and says assets first, no video yet: build a 360 turnaround plus story props (state variants per story beat), contact-sheet them, critique, fix, then ask the pose/camera question. Recipe and pitfalls: `references/mascot-turnaround-3d-projected.md`. When he then gives a camera/story (seated scene, celebration, travel montage), build poses, a single-camera 3D room and flex assets per `references/3d-projected-scene-and-poses.md`; explain the face-vs-screen camera tradeoff and ask the camera/car decisions at the end. Tell him up front if a tool path is unavailable (e.g. Higgsfield CLI needs sudo install + interactive login) and propose the in-code route rather than silently switching.

When he asks for a cut/video or reviews timing and transitions: `references/rough-cut-editing.md`.
When he asks for every scene in motion / b-roll frames: `references/motion-frame-sequences.md` (includes the QA perfection loop: scripted frame checks + board review until zero fails; he said "do a loop so perfection is possible" and "don't stop till you perfected it").
When he asks for a sample/rough video of the current state: `references/rough-cut-edit.md`.
When he asks for "every angle of every prop", build the 3D prop kit and 9-view turnarounds: `references/3d-prop-turnarounds.md`.
When an SVG character must be animated (GSAP, HyperFrames), export it as a rig per `references/svg-rig-for-animation.md` (identity rest pose, pivots GSAP can read, hidden variant siblings, lids with travel, stress sheet from the exported file).
When he asks for a "full pass" / "ultracode" / "optimize all the assets" on an existing kit, run the parallel-workers, motion-test, fix-wave pattern in `references/multi-agent-optimization-pass.md`. The same file covers moving an episode to a new setting (re-setting pass) and building the rest of a storyboard's assets after look approval (kit build wave: six workers, one shared kit convention).

## Pitfalls
- Background jobs report completion with stale logs; when a notification arrives, reconcile it against files on disk instead of re-reporting, and state plainly when it is a superseded run.
- A script exiting 0 proves nothing; many Blender/SVG bugs render silently wrong. Look at every render.
- After a rejection keep the shared helpers (scene, pose, render) and swap only the look layer.
- Show a character sunk or half-hidden (sand, water, mud) with an opaque foreground lip over the body, plus a contact ripple and shadow at the line. Ghosted or transparent lower limbs read as the character standing on top of the surface. Show the hidden part only in an explicit cross-section shot.
- Any line, bar or guide crossing the character at the surface level reads as a fence or railing. Put level markers on a side gauge instead.
- Build the sink lip as three pieces: a back half (dimple, throat), the character inside a clipPath that hides everything below the surface line except inside the lip ellipse, and a front half drawn over the body. Sinking is then just translating the character down; lip and clip stay put. Match the lip's inner width to the body width at the surface, because a wider lip shows a dark gap and reads as a hole in the ground. Draw ripples as filled tapered crescents with a shadow step; hairline stroke rings read as UI. Draw the cast shadow above the ripples (under them it breaks into stripes) but below the lip front, with a cut-out around the lip, or it stains the lip highlight.
- Build a cast shadow from a second copy of the character (own id prefix), flattened with feColorMatrix and sheared onto the ground, not from a capsule: a capsule reads as a bowling pin, the copy keeps hat and arms and shortens by itself as the figure sinks. Set `color-interpolation-filters="sRGB"` on that filter; the linear-RGB default turns a warm shadow purple-grey.
- Shadows on golden or warm ground use a warm dark (plum-brown at ~50 % alpha), never violet: violet over gold lands as grey mauve. Keep the contact band thin and weak at shallow depths or boots and socks go grey.
- Ground built from stacked wave bands reads as stripes. Give each band its own tilt and long wavelength so neighbours pinch into wedges, a crest-to-trough gradient anchored under the key light, and a blurred slip-face shadow behind each crest.
- A lying, floating or top-down pose made by rotating the standing rig reads as a toppled figure with its face to the camera. It works small with a dent and contact shadow; a hero close-up needs its own drawn art, so list it as a separate asset in the storyboard.
- Check every hero frame at 360 px wide and check the layer export by flattening the PNGs and diffing against the frame.
- Judge a style frame by whether it shows the shot's point at a glance (e.g. "sunk halfway"). The builder's own critique rounds tend to polish details and still pass a frame that fails its premise.
- Run long renders with `timeout` or in the background; a 900k-hair grass field blew a 7-minute foreground call.

## Related
`3d-product-video`, `video-storytelling`, `hyperframes`, `style-library`.
