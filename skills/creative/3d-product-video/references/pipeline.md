# 3D plate recipes (three.js, no Blender)

Working code: `content-studio/video-projects/nalja-fly/tools/plate.html` (turntable + fabric dive), `nalja-spot/src/spot.head.js + fabric_block.js + spot.tail.js` (cinematic spot; `tools/build_spot.py` concatenates them into `tools/spot.html`).

## Mesh
- `ASPECT = maskW/maskH`, shirt height = 1 world unit. Grid = height map at half-res (498x585). Vertex z = `sign * THICK * h`; two faces (front +, back -), UVs from the grid. Indices flipped per side. `THICK` 0.135.
- Texture mask used as `discard` in the fragment shader (alpha-test silhouette, no geometry trimming).
- Planar projection streaks on steep side walls: blend to a mip-blurred texture by `wall = smoothstep(0.72, 0.18, abs(N.z))`.

## Fabric shader (ShaderMaterial, derivatives)
- Eyelet lattice: hex grid in texture px (`uPitch` about 4.2), per-cell jitter, rim function for the knit, hole mask; yarn ply ribs (diagonal sin), wale lines, fibre noise faded in only when a cell is more than ~60 px on screen (else it aliases).
- LOD: `scr = pxPerCell/SS`; `fade = smoothstep(3.5, 11, scr)` so far shots show the photo and macros show the knit.
- Bump: height from knit, normal perturbed via screen-space derivatives (`dFdx/dFdy` of height and world position).
- Lighting: 4 world lights (key, fill, back, pink rim), wrapped diffuse, sheen fresnel, ambient hemisphere, AO from knit height.
- Holes: dark when front-lit, **glow on the beat** when `uBack` is raised (breathable).
- Droplets: up to 8 `vec4(x,y,r,wet)` uniforms; lens-like shading (refracted albedo, specular hits, rim), wet darkening around them; grow with overshoot, evaporate by shrinking.
- Hem: fold crease, double-fabric band that closes the eyelets (`hemClose`), two stitch rows as dashed beads + grooves; stitch row height `uHemY` from the lowest mask row.
- Cloth sway (spot only): vertex displacement of `p.z` from layered sines weighted by hem/sleeve masks, normal rebuilt from finite differences; `uFace` flips sign on the back face.

## Cameras
- Wide: lerp camera position, look-at fixed, small handheld drift (`sin` sums).
- Macro: pick a feature in texture (u,v), place camera at `az/el/d` from its world position (via `shirt.localToWorld`), `fov 24`, tiny roll. Features used: falcon (0.65,0.272), brush (0.30,0.20), hip text (0.74,0.77), hem (0.42,0.955), collar (0.50,0.07); back brush (0.40,0.20).
- Dive: log-interp distance (`exp(lerp(log d0, log d1, e))`) with `eInOutCubic`; look point eases to the target.
- Hard cuts: `renderFrame` clamps sub-frame times to the current shot so motion blur never crosses a cut.

## Environment (spot)
- Dark void wall shader with pink/blue glow, emissive portal slab (c * 1.12), additive haze sheets (fbm), seeded dust motes + bokeh points, wet rock floor via three `Reflector` with ripple distortion and puddle mask, exp fog.
- Post: `EffectComposer` → `UnrealBloomPass(0.16, 0.42, 1.0)` → custom pass (chromatic aberration, brand-colour light leaks pink/blush/blue/lime scheduled per cut, flash on cut, shoulder tone curve, vignette, grain, pink fade, ink fade-in).

## Render loop
See `render.mjs`. `--ss 1.5` supersample, `--K 4` sub-frames, `--shutter 0.5`. Stills with `--ss 1` are about 2 s each.
