---
name: svg-rig-motion-testing
description: Use when testing an SVG character rig under GSAP.
---

# SVG rig motion testing (GSAP, headless chromium)

Seeks a paused GSAP timeline in headless chromium, checks pivots, seek safety and visibility, and builds contact sheets.

Reference harness: `sai-pms/outputs/content/what-happens-if/style/rigtest/` (`python3 run_rigtest.py`). Copy its layout instead of starting over.

## Rules

- Drive one long-lived chromium over `--remote-debugging-pipe` with a stdlib CDP client. Launching chromium per frame costs seconds per frame; one session costs milliseconds.
- Never pass `--default-background-color` or `--allow-file-access-from-files` together with `--remote-debugging-pipe`. Chromium 155 then closes every page target about 0.4 s after start and the session hangs.
- Open the page with `Target.createTarget(url=file://...)`. A target created as `about:blank` is destroyed on its first `file://` navigation.
- Give every rig group `data-svg-origin="x y"` and no rest transform. GSAP reads a CSS px `transform-origin` on SVG as a bbox-corner offset, so joints drift.
- Never pass `transformOrigin` in a tween on a rig group, for the same reason.
- Make each timeline step a pose extreme and sample exactly there. Return to rest after each motion so motions stay independent.
- Prove seek safety by hashing rig state (computed display, opacity, transform matrix with a 0.05 tolerance) at every sample time in 3 seek orders. Exact string compare gives false failures from float rounding.
- Measure occlusion with `document.elementFromPoint` over a grid on the part. Bounding boxes cannot see a brow hidden behind a hair fringe or a hand behind the head.
- Measure pupil and lid cover by sampling points against the eye-white path with `isPointInFill`.
- Squash, stretch and jump need a group pivoted on the floor point. A figure pivoted on the hip lifts the feet in a squash. Synthesize a wrapper when the export lacks one.
- Sink behind a surface with a clip-path on an untransformed wrapper, so the cut line stays put while the figure moves.
- Two copies of one rig in a document need every id and `url(#...)` renamed with a new prefix. Test the copy at another display size.
- Review boards must be 1500 px or less on each side and never upscaled. Vision downscales larger images and joint gaps vanish.
- Add 4x close-up tiles per joint. Overview frames hide 2 to 4 px seams.
- Try a proposed layer-order fix in the page DOM (`appendChild` / `insertBefore`), rerun the checks and diff the rest-pose screenshot before asking for a generator change.
- Rebuild evidence crops from a JSON list on every run, so the report images always show the newest rig.
- Draw every limb that can reach the head after the head group (front: both arms; 3/4 and profile: the near arm). A limb drawn before the head vanishes behind hair and hat when raised.
- Emit brows as their own group after the hair fringe and before the hat. Brows inside the face group hide behind the fringe in high expressions.
- Give poses per-view overrides and export them as full replacement recipes. Front-view arm angles put hands behind the body or over the face in profile.
- Check hand visibility per manifest pose over the hand's painted area, and skip the far arm of a turned view unless it is raised. Bounding boxes and resting far hands give false results.
- Store `opacity` in the measured rest state. A group that rests at opacity 0 otherwise returns to 1 after a motion and fails the rest-return check.
- Build a contact shadow that follows a posed figure as `<use href="#figure">` with a colour-matrix, blur and offset filter. A separate ellipse stays behind when the figure rolls or lies down.
- Treat character-specific parts (hat, helmet, hair) as optional in the expected-id check and list them as info. A cast member without a hat is not a defect.
- Raise the page-ready timeout for sheet pages when several harness runs share the machine. A joints page with hundreds of 4x tiles misses a 20 s limit.
- Write montage boards with `-depth 8`. ImageMagick defaults to 16-bit PNGs that are 4x larger.
- Ship light or palette variants (night, day) as separate files of the same rig and make the exporter refuse a variant whose group tree differs. One manifest and one timeline then drive every variant; give the harness a `--light` flag and its own out dir per variant.
- A rig that must rest in a pose (a lying figure) bakes that pose on anonymous inner wrappers, so every rig group is still identity at rest. Export its pose recipes as offsets from the baked pose.
- When a swappable variant becomes a group of several paths (stroke plus a rim copy), aim visibility checks at the path that carries the meaning. `querySelector('path')` picks the decoration.
- Never re-export rig files while a harness run is in progress. The run read the files at its start and reports on stale rigs.
- Compare several exported rig files in one board with `<image href>` per file. Inlining them into one SVG collides their ids and the later copies render broken.
- Build a soft halo from a live `<use>` copy with blur plus an alpha gain. `feMorphology` dilate on a whole figure made every harness frame slow enough to time the run out.
- Stop stray runs with `pkill -f '[r]un_rigtest'`. A plain pattern also matches the shell that runs pkill and kills it.
- Check motion at playback speed too: render each motion at 30 fps into an mp4, then pull frames back out with `ffmpeg -vf fps=10,scale=W:H,tile=CxR` into boards of 1500 px or less. Pose extremes hide faults that only exist mid-tween.
- Cut, never tween, a hand flip (`scaleX` 1 to -1) and a prop's show / hide opacity. Tweened, the hand collapses to a sliver at 0 and the prop ghosts through the frame with the arm.
- When a pose helper turns a property into a cut, still record it in the "touched" map. Otherwise the next pose cannot undo it and the prop or flip stays.
- An element at opacity 0 still answers `elementFromPoint`. Occlusion checks must walk `elementsFromPoint` and skip hidden groups (a prop resting hidden in its mount).
- Derive walk travel per cycle from the leg geometry (ankle swing under the hip plus the heel-to-toe roll) and ship it in the manifest. Twice the boot spread at contact is too long and the planted foot slides.
- Measure foot slide on the planted ankle while its sole is flat (keys down to pass). The centre of a boot's bounding box moves when the boot rotates and gives false slide.
- Marks that must follow a limb (wet-sand arcs, splashes) go in a rig group inside that limb. A blurred live `<use>` copy of the figure then needs an alpha threshold (`feFuncA` discrete) so faint marks do not thicken it.
- When a check gets a clamp from the manifest, probe once with the clamp removed and report both numbers. A check that cannot fail proves nothing.
- A part whose outline changes (a jaw opening, a throat swelling) can't be a rotation. Export its paths with the same point count per pose as `data-d-<key>` and tween `attr: {d}`; add a mid key so a swinging chin follows an arc, not the straight chord. Reveal fixed-length detail (baleen) through a clip on the opening instead of growing it.
- Baking a pose on anonymous wrappers writes the pose string into an SVG `transform` attribute. A CSS-syntax string there (`translate(0px,-87px)`) is silently ignored, so the part stays at rest: pass SVG syntax and let the CSS path convert it, then diff a baked export against the still.
- Seek-order checks by screenshot hash give false mismatches; hash the computed rig state instead, and probe once that the state hash does change between two times.
- A crop asset (a head close-up) needs its clip inside the asset group. The file's viewBox only crops the file; an inlined copy shows the whole body.
- `onUpdate` on a paused timeline does not fire on `tl.seek(t)`; it fires on `tl.seek(t, false)`, `tl.time(t)` and `tl.progress(p)`. Do not hang rig logic on it.
