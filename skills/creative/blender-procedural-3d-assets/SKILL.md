---
name: blender-procedural-3d-assets
description: "Use when scripting rigged 3D characters/props in Blender."
version: 1.0.0
metadata:
  hermes:
    tags: [blender, 3d, characters, props, animation, headless]
---

# Procedural Blender assets (characters, props, scenes) from Python

For series work (e.g. Batang 90s: continuing ~1-minute 3D episodes with B-roll) where a cast and prop library must stay consistent. Blender 5.2 headless (`blender -b -P script.py -- args`), Cycles on the RTX GPU. Project example: `sai-pms/batang-90s/3d/` (lib/b90.py materials+lights, lib/charlib.py rig builder, chars/, props/, scenes/). Related: `3d-product-video` (Blender garment mesh, render speed), `video-storytelling`. All video work runs on Sonnet 5.5.

## Loop (the user asks for "perfect the assets first")
1. Read the project's concept/storyboard docs and look at the existing assets before choosing a style; state the style bible (proportions, palette, materials) in the README.
2. Build a shared lib first (materials, studio lights, camera, geometry helpers), then ONE hero character end to end, then clone the builder via a spec dict per character.
3. Render -> look with the vision tool -> list defects -> fix -> re-render. Repeat per asset: turnaround (front/3-4/side/back/face) on a transparent shadow-catcher floor, then close-ups of hands, feet, waist, face, then an in-scene look test. Do not call anything done from the code alone.
4. Prop wave: each prop is a function returning an Empty root with children, real-world metres, z=0 floor, front -Y.
5. Only after the look test passes, expand the cast/props. Report honestly what is done vs. not (flaws list in the README).

## Rendering pitfalls
- Set GPU every script (`prefs.compute_device_type` OPTIX, `cycles.device='GPU'`, denoiser OPTIX); ignore the HIPEW warning.
- Foreground tool timeouts kill long renders: wrap with `timeout 280` and write the log to a file; hair particles over a large plane are the usual cause.
- ImageMagick `montage`/`magick` composite transparent PNGs onto a flat background (`-background <hex> -alpha remove`) BEFORE viewing; transparent renders look black/wrong in the vision tool.
- Use `Khronos PBR Neutral` view transform with exposure about -0.7 for stylized brand colours; AgX washes skin and clothes.
- Camera-ray-only backdrop colour (LightPath Is Camera Ray mix) keeps lighting from the gradient but a clean studio background; pass `backdrop=None` for outdoor sky.
- World-gradient sunset sky: ColorRamp on Generated Z, warm horizon stops to blue top.

## Character-building pitfalls
- Procedural textures on posed/deformed meshes swim with Object coords: use Generated coords (scale noise by ~0.3 since generated space is 0..1).
- Ray-cast face features onto the head only after `view_layer.update()`; otherwise the BVH uses stale matrices and features float.
- Eyes: iris from a radial ramp on Generated coords re-centred to -1..1; sphere mesh scale = radius. Eye whites + lids + brows bound to their own bones.
- Shape keys default to value 1 on creation: set each to 0 or every mouth shape fires at once.
- Mouth lip tube torus + cavity fan; lips need roughly 0.03*head-height radius or the mouth reads as a line.
- Tubes: pass `up_hint` for horizontal limbs; rounded caps need explicit end rings. Cloth shell offsets must exceed the body surface by ~2x the solidify thickness or the body pokes through (visible as notches at hems).
- A hip-height clothing seam gap shows as a chevron notch when torso hip radii are narrower than the shorts: size the torso hip wider than the pelvis garment, and add a crotch ellipsoid.
- Elbow/knee joint spheres should be slightly SMALLER than the limb section, else they read as bumps.
- Particle grass: `hair_length` is in object units only before the first depsgraph eval; verify with an evaluated `hair_keys` max z, and keep count about 500k for a 24 m plane. Disabling physics or adding 900k hairs makes renders time out.
- Hair as a thin shell + layered tapered locks reads far better than a displaced cap; voronoi displacement on the cap looks like plastic.
- Armature modifier must precede Subsurf/Solidify in the stack (move it up after adding).

## Series continuity rules
- One spec dict per character (height, skin, hair, outfit, extras); never hand-edit a character in a scene file, so episode 2 matches episode 1.
- Keep props and sets in importable modules so B-roll close-ups reuse the same assets at higher subsurf/sample settings.
- Brand palette: Balik Tanaw hexes (#D7263D red, #F6B93B yellow, #1F8A8A teal, #FFF4E0 cream, #2B1D16 brown, #E8742A orange); original art only, no real logos.
