# Procedural Blender characters/props (only when the style needs real 3D)

Kit: `batang-90s/3d/lib/` (b90.py materials/lights, charlib.py rigged builder, clothes.py, extras.py). Blender 5.2 at `~/.local/bin/blender`; run `blender -b -P script.py -- args`. Cycles on the RTX 2070 SUPER via OptiX + OptiX denoiser; 1080p frame at 96 spp ~1 min.

- Set OptiX per script (GPU prefs are not saved in the .blend). View transform "Khronos PBR Neutral" keeps colours; AgX washed the cast out.
- Procedural textures on posed (deformed) meshes: use Generated coordinates, not Object, or noise swims when the rig moves. The eyeball iris shader needs centred Generated coords (subtract 0.5, scale 2).
- Mouth: build lips + cavity once with identical topology and drive with shape keys; set non-basis key values to 0 right after creating them (they default to 1).
- Hair: shell + stacked tapered locks from a crown whorl; voronoi displacement on the shell made a spiky helmet.
- Cloth over tubes: offset the shell ~2x the base offset or it z-fights skin; add a low-frequency Displace for fold wobble; a seat sphere hides the shirt/shorts hem notch.
- Particle hair grass: `hair_length` is world-scale and physics/advanced settings can make blades 1.7 m tall; verify by sampling evaluated hair_keys z-extent; keep count <= 500k to render in under 5 minutes.
- Sky: ramp on Generated Z in the world shader; mix with a Light Path (Is Camera Ray) background when a clean backdrop is wanted.
- This clay/toy look was rejected by the user; do not offer it for Batang 90s unless asked.
