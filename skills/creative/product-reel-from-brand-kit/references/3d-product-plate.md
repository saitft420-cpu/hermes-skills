# 3D product plate: turntable + macro dive from flat photos

Build a pre-rendered video plate with Three.js in headless Chromium, then drop it into the
HyperFrames composition as a muted `<video>` with HUD and type layered on top. Worked example:
`content-studio/video-projects/nalja-fly/` (`tools/plate.html`, `render.mjs`, `prep.py`,
`cut.py`).

## Steps

1. **Cutouts.** `uv run --with rembg --with onnxruntime --with pillow --with numpy --with scipy`
   with `new_session('isnet-general-use')` (model downloads once, ~180MB). Keep the largest
   connected component, `binary_fill_holes`, `binary_opening(iterations=2)`, then bleed edge
   colour outward with `distance_transform_edt(return_indices=True)` to kill halos. Upscale 2x
   LANCZOS + unsharp. Crop a collage poster into per-view boxes before cutting.
2. **Repair overlaps.** A neighbouring item overlapping a view leaves a missing sleeve or
   fragment: subtract the overlap (dilated 3px), re-label, then rebuild the missing part by
   mirroring about the body axis measured from a body row below the sleeves. Mirror the back
   view horizontally and fit it into the front's silhouette bbox so both faces share one mask
   and one height field.
3. **Mesh.** Height = circular profile of the smoothed distance transform
   (`sqrt(1-(1-t)^2)`, t normalised by the 97th percentile), exported as a float32 grid. Two
   displaced grids (+z / -z) with opposite index winding. Camera fixed; rotate the mesh.
4. **Fabric shader** (`ShaderMaterial`, DoubleSide). Hex eyelet lattice computed per pixel from
   texture-space coords so detail exists at any zoom; bump from `dFdx/dFdy` of the height;
   fade the procedural detail by output pixels per cell (`fwidth`) to stop aliasing at the far
   shot. Add: backlight through holes (eased with the beat envelope), lens-style droplets (SDF
   circles with specular + dark rim), hem fold + two lockstitch rows keyed to model-space y
   with the eyelets closed under the fold.
5. **Offline render.** Page exposes `renderFrame(t, K, shutter, fps)`; a Node driver
   (Playwright + tiny static server) pipes PNGs to `ffmpeg libx264 -crf 14`. 4 sub-frames
   averaged per frame for motion blur, wider shutter on the spin and whips. Emit
   `<name>.mp4.camera.json` (angle, distance per frame) so HUD readouts (rotation degrees,
   magnification) use identical numbers. Cost: ~450 frames at 2x supersample ~6 min; single
   stills ~3 s.
6. **Compose.** `<video muted playsinline data-start data-duration>` in an untimed wrapper;
   overlays are timed `.clip` layers above it.

## Pitfalls

- Headless Chromium defaults to SwiftShader. Launch with `--use-angle=gl --use-gl=angle
  --ignore-gpu-blocklist` to reach the GPU; confirm with `WEBGL_debug_renderer_info`.
- Planar projection streaks on steep side walls: blend toward a blurred mip sample
  (`texture2D(map, uv, 7.0)`) as `abs(normal.z)` falls.
- Fine fibre noise at macro scale reads as scratches. Lower the noise frequency and gate it by
  pixels-per-cell; hole pitch, hole radius jitter and ply ribs carry the realism.
- Debug a shader feature by painting its region in flat colours before tuning it.
- When replacing a GLSL function by string slicing, anchor on unique start/end markers and
  assert the occurrence count afterwards; a bad slice duplicated a `const` and killed the page.
- The driver's `--name` must include `.mp4`; otherwise ffmpeg cannot choose a muxer and the
  pipe dies with EPIPE after frame 0.
- Keep a debug camera override (`window.__dbg = {look, dist, tilt}`) to frame a close-up as a
  still in seconds instead of re-rendering the timeline.
- Dive camera: interpolate distance in log space, ease look-at separately, and change the
  tilt during the dive so it reads as a camera move.
