# Character body construction (stylised flat or cel people)

The failure: the torso is a capsule, the limbs are uniform tubes, the legs are short, there's no neck, the pose is symmetric. The result reads as sausages ("hotdog") however good the face and the colours are.

## Proportions (adult)
- Head about 1/5.5 to 1/6 of the height for an adult. Bigger heads look chibi and squat.
- Legs about half the total height. Arms long enough that the hands reach mid-thigh.
- Kids: head about 1/4, with shorter limbs. Still taper the shapes, or they read as squat blobs next to adults.

## Shapes
- **Torso:** a custom path per outfit, not a rounded rect. Sloped shoulders wider than the waist, a waist that narrows, then the hips. Shirts flare slightly at the hem.
- **Neck:** short and visible inside the collar opening.
- **Sleeves:** a separate shape, with a visible cuff or short-sleeve edge.
- **Limbs:** taper them, thicker at the shoulder and thigh and thinner at the wrist and ankle, and give them mass (a calf swell and a forearm swell). Too-thin tapered limbs swap the hotdog problem for noodle sticks, which is the next complaint; rolled trousers that show a bare shin are the worst spot. Bend the elbows 10–20° in quiet poses. Arms hang angled slightly outward, never glued to the body.
- **Hands:** small mittens with a thumb shape, not balls.
- **Feet:** small shoes or slippers pointing slightly outward.
- **Clothes:** 2–3 shade stripes for folds on skirts and robes. Pants get hems, a slight flare and a crease. Add one fold shade at the elbow and the waist (with an outline-free style, folds are shade shapes).

## Gesture
- `stand` is never symmetric. Use contrapposto: weight on one leg, the hip shifted, one shoulder lower, the head tilted 2–3°.
- Vary body types in the cast: slim, round (a belly that drapes, not a ball), broad-shouldered, and women with a waist and skirt volume.
- Crowd tiles and group assets need the same body rules at their small scale: shoulders, arm shapes and some raised hands or held items. Simplified crowd figures fall back to capsules and bring the "hotdog" complaint straight back. List them by name in any body-rebuild brief, because a rebuild of the main cast skips them.

## Rig compatibility
- Keep the part names and pivot JSON stable when you reshape, so poses and downstream builds still work.
- Tapered limbs must still join at the pivots. Check every pose in both views for gaps or kinks at the shoulders, elbows, hips and knees, and run the rig test over all poses, not only `stand`.
- Export a hand anchor per pose from the same data that draws the hand, and place held items from it. A fixed hand point leaves items floating off the palm.
- Check walk cycles in motion, not from two stills. Spline the 4 key phases (contact, down, pass, up, then mirrored) into a ~30-frame cycle, export a GIF and an mp4, and measure the largest per-part jump between consecutive frames from the pivots (keep it under ~25 px at 2x). Raw 8-keyframe cycles jump ~100 px at the knee and wrists and look like pops.
- A 3/4 view that only slides the face reads as the front view. It must compress the features toward the far side, put the nose bump on the near edge, narrow and drop the far shoulder, two-tone the torso (front plane plus side plane), and overlap the near leg over the far one. Prove it with a front vs 3/4 montage.

## Maps and silhouettes
Country maps drawn by hand drop islands (the Philippines lost Batanes and Sulu). Build them from real simplified geometry (Natural Earth), then flatten them into the kit style.
