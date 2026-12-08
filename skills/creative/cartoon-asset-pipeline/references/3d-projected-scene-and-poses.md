# Poses, room scene and travel assets on the 3D-projected mascot rig

Continuation of `mascot-turnaround-3d-projected.md`. Worked example: `sai-pms/crypto-penguin/src/{penguin,scene,poses,travel,props}.py`.

## Pose system (one rig, many beats)
- Pose dict: `turn` (head twist deg), `tilt` (2D body rotate about the base), `mouth` (smile/open/frown), `sweat`, `shades_dy` (accessory slip), `arms {sd: (elbow, tip)}` in model coords (mirror x per side), `feet` list, `shadow`. Alternate typing frames = swap the two arm specs.
- Head twist = yaw that depends on height: `th_eff = th + turn * smoothstep(y)` inside `surf()`, 1 above the neck, 0 at the chest. Lets the face turn toward camera while the body faces the screen; keep the silhouette on the body yaw.
- Seated: feet forward and under the seat edge, arms reach the keyboard plane; hide the lower body behind chair/desk by draw order rather than drawing legs.
- Emotion with hidden eyes (shades): beak (smile/open/frown), arm pose, tilt, sweat drops, shades slipping, screen colour.

## Camera choice for "see his face AND the screen"
The screen faces the character, so a camera that sees his face sees the monitor's back. Use a rear three-quarter yaw (about 120-130 deg), turn the head ~45-60 deg toward camera, and angle the wing monitors inward (about 25 deg) so at least one screen faces the lens. Say this tradeoff to the user when they ask for the angle.

## One camera for the whole room
- Put room, furniture and character in the character's model frame and project everything with the same `rot(th, x, y, z)`; then any yaw re-renders a consistent scene.
- Orthographic projection maps planes affinely, so any flat SVG (wall art, floor planks, rug, monitor screen, keyboard top) is placed with one `matrix(a,b,c,d,e,f)` from three projected corners (origin, +U, +V). If the determinant is negative flip U so content is not mirrored.
- Boxes (desk, chair parts): draw only faces whose rotated normal faces the camera (top always), shade by facing, sort boxes by projected centre depth. Walls: only the two far ones show; build wall/floor textures larger than the frame (and add a solid base rect) or black wedges appear at the edges when the camera moves.
- Small items (mug, can, coin) as billboard sprites anchored at a projected base point.
- Finish: coloured radial glow (mix-blend-mode: screen) from the monitor per trade state, plus vignette.

## Travel/flex batch (side-scroller)
- Cars: one body path per style + shared wheel group (separate objects so video can spin them) + arch cut-outs drawn over the body; original designs only. Driver composite: render the character at yaw 90 with head turned, clip it above the door line, redraw the door region over it, add steering wheel and windshield last; raise the arm points so the hands land above the door, not hidden behind it.
- Backdrops: ship both a flattened PNG and per-layer SVGs (sky, far, mid, palms, road, guardrail) for parallax; seeded random for skylines/clouds/palms.
- Story props that sell the win: giant cheque, suitcase, passport, cash stack, trophy, champagne.

## Pitfalls
- When patching a long generated file with Python string replace, assert each `old` exists and grep for the exact line first; a failed `write_file` (missing path) silently leaves earlier shell steps applied.
- Inline sheets that force `width/height` on SVGs with viewBox distort previews; render each asset separately at its own size to judge it.
- `uv run --with pillow --with numpy` may need user approval; ask once, up front, and fall back to pure-python only if declined.
