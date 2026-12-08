# Exporting a Python-built SVG character as an animation rig

For rigs that GSAP / HyperFrames will animate (first used: `what-happens-if/style/lib/char_*.py`, `style/pip/RIG-README.md`).

## Rules
- Export the rig file in a NEUTRAL rest state where every rig group has an identity transform. A rest pose that carries rotations or translations (arms out 8 deg, half-closed lids) makes parts jump when an animation tool takes the element over.
- Give every rig group `data-pivot="x,y"`, the same CSS `transform-origin`, and `data-svg-origin="x y"`. GSAP ignores a CSS px transform-origin on SVG groups and rotates about the bbox instead; `data-svg-origin` makes plain `gsap.to(el, {rotation})` turn about the joint.
- Never put a transform attribute on a rig group. Fixed distortions (a foreshortened far eye) go on an anonymous inner wrapper, so the rig group stays identity.
- Put every variant in the one file as hidden siblings with a class (`mouth-v`, `brow-v`, `hand-v`) and toggle `display`. Describe an expression as a recipe (brow variant, mouth variant, lid fractions, pupil offset), not as a second drawing of the eyes.
- Draw eyelids OPEN, just outside the eye, and store the closing distance as `data-travel`. A blink needs the upper and the lower lid; an upper lid alone leaves a sliver. Paint lids with the head's own gradient (user-space gradient shifted by the travel) and clip them 1 px wider than the eye white, or a shut eye shows a ghost oval.
- Clip pupils to the eye white so a look offset can never leave it.
- Prefix every id with the character name, including gradients and clips in `<defs>`, so two characters can share a page. Cache gradients by their stops so each is emitted once.
- Build each hand kind as ONE path (palm + thumb + finger nubs joined, all wound the same way) so there are no seams; offer a mirrored state for raised arms.
- Shade limbs across their width and put the rim light only on the long edge. A rim crescent on the round caps shows as a white seam at every elbow and knee. Emit both edge strips in the rig and let a small relight script show the one that faces the light after a rotation.
- Keep poses as data (joint angles + hand kinds) and export the same numbers in the manifest; add a forward-kinematics helper that returns wrist and grip points so props meet hands.

## Verification
- Build a stress sheet from the EXPORTED svg (not from the builder): set group transforms and toggle display only, at extreme angles, plus a blink frame and a head-hidden frame to see the shoulders. View it at 2x crops.
- Measure in headless chromium with GSAP loaded: bbox change after `gsap.set(el, {rotation: 0})` (must be 0) and pivot drift after a 30 degree turn (must be 0), for every `[data-pivot]` group.
- Check programmatically: well-formed XML, no duplicate ids across characters, no dangling `url(#id)`, no element with both a transform attribute and a CSS transform, exactly one visible variant per slot.

## Pitfalls
- A CSS `transform-origin` also re-centres a transform ATTRIBUTE on the same element. A scene placement group (`translate scale` attribute) must not carry a transform-origin.
- When rounding coordinates in an exported SVG, skip gradient elements: their x1/y1/x2/y2 are fractions and rounding changes the shading.
- `hash()`-based ids for clip paths repeat across characters; use a counter.
