---
name: svg-rig-contact-and-handover
description: Use when two SVG rigs must touch or pass a prop.
---

# SVG rig contact and prop hand-over (GSAP / HyperFrames, seek-safe)

Use when one jointed SVG character must grab another, hold something, or hand a prop over, and the hands have to meet on every frame.

## Rules

1. **Solve contact at build time, never by eye.** Write forward kinematics for the chain (ground offset > body rotation about the hip > shoulder > elbow > hand anchor) in frame px, then two-bone IK for the grabbing arm onto the other rig's hand anchor. Register the result as paired poses, one per character per key. Eyeballed angles miss by 50 px or more.
2. **Read pivots from the rig, per character.** Shoulder, elbow, hip and hand anchors come from `data-pivot` / `data-svg-origin` / `data-anchor` on that rig. Cast rigs do not share the hero's numbers; borrowing them puts the hands 5 to 15 px off while the maths looks right.
3. **Tween both rigs to each paired key with the same start, duration and ease.** Joint angles interpolate, so contact is exact only at keys; add a solved middle key on any arc longer than about 0.1 s.
4. **When the arms are too short, stretch along the arm instead of moving the bodies together.** Big heads collide long before short arms meet. A straight arm with `scaleY` 1.05 to 1.2 on the shoulder group reads as strain; with scaleY only, the tip sits at `(tx, ty * s)`, so solve `s = sqrt(d^2 - tx^2) / ty` and aim with `atan2`. Warn above 1.3.
5. **Hand a prop over as a coinciding cut.** Make the world prop the same display size as the carried one, measure the carried prop's centre and tilt at the hand-over frame in the built page, start the world prop there, and cut one in and the other out on that frame. Different sizes always pop.
6. **Verify with a probe, then with pixels.** Print the frame position of both hand anchors at each key from a headless page (`getScreenCTM`); accept under 2 px. Then read a close-up contact sheet of the built frames.
7. **Check tween overlap yourself.** Walk `timeline.getChildren(true, true, false)`, group by element and property, flag any pair whose time ranges overlap. Ambient loops that match a class (`.leaf`) can silently fight a hand-made tween on the same element: switch that ambient feature off.

## Pitfalls

- A gesture that raises a hand next to a pose already holding the arms out is invisible. Use the arm on the side with empty sky, and lift it well clear of both heads.
- A character's reach is about two arm lengths from the shoulder; measure the gap to the target before posing a reach, and bring the target closer if the arm cannot get there.
- A 10 fps contact sheet hides sub-0.1 s tremble and 2-frame overshoots. Use an every-frame crop for those.
