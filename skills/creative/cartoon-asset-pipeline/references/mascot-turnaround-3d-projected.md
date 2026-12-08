# Turnaround of a supplied mascot/character image (parametric 3D-projected SVG)

Use when the user uploads one character image and wants a 360 / multi-angle asset plus story props, and generative image tools are unavailable or would drift between angles. Worked example: `sai-pms/crypto-penguin/src/penguin.py` + `props.py`.

## Why this approach
An AI image model redraws the character per angle and drifts; one 3D model projected to 2D keeps the design identical at every yaw. No Blender needed: python3 + chromium (+ `uv run --with pillow` only for sampling reference colours).

## Method
1. Sample palette hexes from the reference (bg, body, belly, clothing, accents) with Pillow `getpixel`.
2. Body = ellipsoid (radii A,B,C). Silhouette at yaw th is an ellipse with rx = sqrt((A cos th)^2 + (C sin th)^2), ry = B.
3. `surf(th, lam_deg, y, scale)` maps (lateral angle, height) to screen x,y plus depth z'. Every feature (face patch, clothing, glasses, chain, crown) is a *band* in (lam, y) space: sample lam, project top and bottom edges, keep runs where z' > 0, emit one polygon per run. Add a small pitch (y += 0.11 z') so horizontal bands curve like a camera looking slightly down.
4. Full-wrap bands (pants, straps): sample lam over (-yaw-100, -yaw+100) so the visible half is always covered and the seam never splits a run.
5. Painter order: ground shadow, feet, back-half crown/accessories (z' < 0), back flipper, body + clipped features (clipPath = silhouette), cel crescent shadow (mask: dark ellipse offset toward the light), outline again, front flipper, front-half crown.
6. Flippers/limbs: model each as a tube (quadratic 3D curve shoulder-elbow-tip, projected, then offset by a screen-space width profile, e.g. 15+10*sin(pi*t)-4*t^3 plus a round tip cap). Draw outline pass (stroke ~9) for all shapes first, then a fill-only pass, so the union has one clean outline. A flat 3D outline with z-offset layers goes edge-on and spiky at side views; tubes read from every yaw and take any pose from (elbow, tip) points. Poses and scene work: `references/3d-projected-scene-and-poses.md`.
7. Props in the same flat cel style (dark outline, hard shadow): one SVG per prop, state variants for story beats (e.g. monitor idle/lose/win driven by a seeded candle generator). Export transparent PNGs via chromium at 2-3x (`--default-background-color=00000000 --force-device-scale-factor=3`).

## Pitfalls
- A fill region that crosses the hidden side (white belly, pants) must clamp its hidden boundary to the silhouette edge on the side the region's centre faces (sign of sin th), NOT the side its own boundary point projects to; otherwise back views flood white.
- Fill-below-a-curve regions (pants) should be closed down to the canvas bottom and clipped by the silhouette; a band with a fixed bottom y leaves background-coloured gaps at the lower sides.
- Never sample a surface band at y beyond the ellipsoid (k = 0 collapses all points to the centre).
- Reference accessories are usually undersized after porting; enlarge the signature items (shades, crown flowers) until the front view matches the reference's proportions.
- Per-view SVGs inlined in one HTML sheet need unique clipPath/mask/gradient ids (suffix with the view id).
- Beats that need new poses (seated, typing, sad/happy) are not covered by a pure turnaround; list them as the next asset batch instead of claiming the character is production-ready.
