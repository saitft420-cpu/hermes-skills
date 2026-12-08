# Production loops

Five loops that separate a one-shot render from a finished edit. Source: notes on
Peverelli, Herk and Margerie (Oct 2026) in
`sai-pms/04-resources/ai-video-editing/ANALYSIS.md`. They apply to `edit-video`,
`short-form-edit` and `motion-showreel`; each skill says where they slot in.

The prompt is a small part of the result. These loops are the harness.

## 1. Reference → style guide (grammar, never content)

Use when the user supplies a video they like, or names one to imitate.

1. Get the file locally (user-provided, or download only what the user has the
   right to study). Keep it in `video-projects/<slug>/reference/`.
2. Extract a frame every 0.5 s and build contact sheets:
   ```sh
   ffmpeg -i reference.mp4 -vf "fps=2,scale=480:-1,tile=6x5" -fps_mode passthrough qa/reference/sheet-%02d.png
   ```
   For showreels, `motion-showreel/scripts/analyze-reference.mjs` also gives cuts,
   luminance rhythm and beat offsets. Use it.
3. Write `STYLE-GUIDE.md` in the project with these headings, each filled from
   observed frames with timestamps:
   - **Palette**: hex values with roles (ink, paper, accent, held-back color)
   - **Type**: faces (or closest free substitute), weights, sizes, tracking, case
   - **Shot lengths**: shortest, longest, median; where the pace accelerates
   - **Transition types**: cut, morph, wipe, whip, match; which is most common
   - **Camera moves**: push, pull, pan, parallax, none
   - **Texture**: grain, blur, bloom, vignette, chromatic fringe
   - **Text in/out**: how type enters, holds and exits
   - **Sound grammar**: what gets a cue, density, music tempo (only claim what was heard)
4. Rule: **take the grammar of the reference, never its content, logos, characters
   or copy.** The user's brand fills the grammar.
5. Then write a shot list for the user's video in that style, using real assets
   (screenshots, footage, logos) before any generated imagery.

## 2. Beat-grid gate (approve before code)

Before writing any composition HTML, show the plan as a table and get a yes or a
correction. This is where length, intro/outro and pacing get decided cheaply.

| # | Time (s) | Beat / anchor phrase | On screen (state) | Transition in | SFX | Notes |
|---|---|---|---|---|---|---|

- Times come from the transcript (talking head) or the beat grid (music-led).
- For UI/product films, describe each row as a state of one persistent element
  (size, radius, fill, content) rather than a new scene.
- If the user already approved a plan or authorized autonomous iteration, record
  the table in `STORYBOARD.md` / the beat sheet and proceed without asking again.

## 3. Beat sync (`beats.json`)

Lock picture, music and SFX to one timeline.

1. Music source, in order: the user's licensed track → a track synthesized in code
   (WebAudio/Node, deterministic, free) → a paid generator only with explicit
   approval (this kit's default is no paid generation).
2. Measure the bed and write `assets/audio/beats.json`:
   ```json
   { "bpm": 120, "period": 0.5, "phase": 0.0,
     "beats": [0.0, 0.5, 1.0], "downbeats": [0.0, 2.0], "hits": [8.0] }
   ```
   `motion-showreel/scripts/music-grid.mjs` and `beatgrid.mjs` produce these numbers;
   use the kick-band phase.
3. Map visual events to cues in `events.json`: a click on each cursor press, a whoosh
   on each container morph, a thump on the logo landing, pops on text arrivals.
   Align the audible onset, not the file start. Let some events pass silently.
4. Drive all animation times from the grid (`const B = n => n * PERIOD`). When the
   music changes, re-measure and retime from the JSON, never by hand.
5. Mix with `motion-showreel/scripts/mix.mjs`; voice stays dominant on talking-head edits.

**Voice-led variant (narrated explainers, talking heads).** When the voice sets the
timing, fit the music to the voice instead of the other way round:
- Give each scene its own tempo near a target (e.g. 96 BPM): bars = round(scene
  length / target bar), period = length / (bars × 4). Every scene then starts on a
  downbeat, and the drift between scenes stays within about ±5 BPM.
- Snap each slam to the nearest eighth note within 0.18 s of its anchor word. If
  none is that close, keep the word time.
- Whips and scene cuts land on the scene downbeat.
- Verify from the data: every scene start is on a downbeat; for accent cues, report
  the median and max offset from the eighth-note grid.

Reference build: `sai-pms/outputs/content/why-nations-fail/ep02-video/beats.py`
(median 0 ms, max 35 ms).

## 4. Critique loop (score, fix, repeat)

After each draft render, before showing the user:

1. Inspect the encoded render: hero frames, 10-frame strips across every
   transition, and the audio around every cut.
2. Score 1-10 on each axis, with one sentence of evidence (timestamp) per score:

   | Axis | Question |
   |---|---|
   | Hook | Do the first 3 s earn the next 3? |
   | Clarity | Is every frame readable in one glance at phone size? |
   | Brand | With the HUD/captions covered, does it read as the brand? |
   | Rhythm | Do cuts and hits land on beats or anchor words? |
   | Depth | Is there layering, parallax, texture, not flat cards? |
   | Sound | Are cues purposeful, voice dominant, mix measured? |
   | Polish | No black frames, jumps, ghost layers, clipped text, A/V drift? |

3. Fix the lowest scores first, re-render, and re-score. Stop when every axis is
   **≥ 8** or after **3 rounds**, then report remaining weak axes honestly.
4. Log each round in `VERIFY.md` (scores, what changed, evidence). Scores are an
   internal review aid, not audience data. Never present them as retention metrics.

## 5. Learn-back (make feedback compound)

When the user gives notes on a render, especially timestamped ones:

1. Apply the notes and re-render.
2. At the end of the session, extract the **general** rule behind each note
   ("logos 20% larger when introduced", "no SFX on every cut", "suspense bed under
   hooks, quiet lo-fi after").
3. Write project-agnostic rules into the relevant skill (or the project's
   `DESIGN.md` for brand-specific ones) and session lessons into `LEARNINGS.md`.
   One rule per line, imperative, with the reason.
4. Tell the user which rules were saved and where. Ask before changing a skill's
   core grammar; small rule additions don't need approval.

If the user says the same correction twice, it belongs in a skill.
