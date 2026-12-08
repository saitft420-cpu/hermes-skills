# Multi-agent optimization pass on an asset kit

Use when Sai asks for a "full pass", "ultracode" or "optimize all the assets" on a kit that already exists (rig, cast, hero frame, shared lib). The pattern is parallel workers, an independent check, a fix wave, then your own verification. Scope is what exists; unbuilt assets wait for his look approval.

## Before dispatch

1. Tar the kit to `<series>/_backup/<step>-<timestamp>.tar.gz`, excluding regenerable output (the harness `out*` folders, `rounds/`, `*.mp4`, `__pycache__`); with frame dumps and round renders included one archive runs to hundreds of MB. Workers also back up the generators they touch.
2. Read the lib's file list and function names so the split follows real import edges.
3. If he named a model for the agents, set it with `hermes config set delegation.model <id>` and confirm it in the delegation's `manifest.json`. Set it back when the pass ends and say so.
4. Before a multi-wave pass, and before Sai leaves you to run unattended, check the pooled accounts' usage (skill `ai-provider-accounts`) and tell him the headroom. Waves of five or six workers running one to two hours each can spend a Max account's limit mid-build, and with him away nobody can switch accounts.
5. Tell every long worker to append one line per finished step to a progress file (what changed, what comes next). After a kill, that file plus file mtimes shows where to resume in one read.

## Wave 1: three workers, strict file ownership

| Worker | Owns | Job |
|---|---|---|
| Character system | character lib modules, character and cast folders | visual defects from your review, rig export for motion (see `svg-rig-for-animation.md`), sheets, stress sheet |
| Scene | new env/HUD lib modules, the hero-frame folder | rebuild the hero frame against the review, export per-layer PNGs + `layers.json`, a states strip (e.g. sink depths) |
| Motion test | a new `rigtest/` folder only | data-driven harness + ranked defect report with evidence crops and a concrete generator fix per defect (skill `svg-rig-motion-testing`) |

Put these in every brief:
- The files the worker owns, the files that are read-only, and what must stay compatible: the builder's signature, existing rig group ids, the shared helper module (additions only).
- That other workers are editing at the same time: re-render at the very end, and on a broken import wait and retry instead of editing the other worker's file.
- Shared docs (style guide, critique log) are patched in place under the worker's own heading, never rewritten whole, or one worker drops another's sections.
- The harness discovers groups and pivots from whatever rig is on disk and reruns with one command, because the rig changes under it.
- A blunt "still weak" list from the worker's last look, and the final summary last.

## Between waves

- View every final PNG yourself, including zoomed crops, and read the motion report. The motion test finds what stills hide: brows behind a fringe, raised arms behind the head, a lid that does not close.
- Show Sai the wave 1 images with a short table of what wave 2 will fix. Don't present them as final.

## Wave 2: fix workers

- **Rig fixer** owns the character lib and the harness. It applies each reported defect in the generators (not in the page DOM), reruns the harness on every character including the cast, steps a preview video into in-between boards, and rewrites the report with fixed/open per defect.
- **Scene polisher** owns the env lib and the frame folder and works the ranked review findings.
- Give the rig fixer the scene's dependencies as fixed values (hip, torso bottom, ankle, torso width, depth table). Sink depths and lip width are computed from them.
- A fixer that owns the harness can reach zero fails by relaxing checks. Require it to list every check it changed and why, and read that list before quoting the pass count.
- Have it add a `.gitignore` for frame dumps and preview videos. Four characters at three views is several hundred MB of regenerable files.

## Variant: re-setting pass (new place or time of day for an episode)

Use when Sai changes where or when an episode happens after the look is locked ("use a place that makes sense, set it to daylight, adjust the rest of the assets"). Everything downstream of the setting moves, so run it as one parallel pass instead of patching the hero frame alone.

1. Pick the setting from the script's own fact rows (where the sources say the situation occurs) and write it once as a shared block: place, time of day, key-light side (keep the old side so rig rim light still fits), what leaves (stars, moon), what stays (HUD cards, caption band, accent colours), a shot-to-background mapping, and the renamed background ids. Paste the same block into every brief.
2. Tar the old version first and keep its generators working (`time='day'` switch or new functions); later episodes may use the old look.
3. Split five ways by file ownership:

| Worker | Owns | Job |
|---|---|---|
| Storyboard | storyboard data + generated board and asset list | remap every shot, rename/add/remove asset ids, recolour thumbnails, name the rig pose presets and moving layers per shot |
| Main environment | env + HUD lib, hero-frame folder | the main background in parallel layers, the hero frame in the new light, states strip, one test per special shot (wide view, tide) |
| Other sets | a NEW lib module + its own test folder | every background the main one does not cover (interior, cutaway, backdrop, "movie version"), each with a test render that has the character in it |
| Characters | character lib, cast, harness | a light-mode option that leaves the old output unchanged, palette checks on swatches of the new sky and ground, drawn art for poses the rotated rig cannot carry, cast wardrobe for the new place |
| Voice | a `voice/` folder | independent of the art, so run it in the same batch (see `faceless-viral-reels`) |

4. Two workers must never share a lib file: give the second background worker its own module that imports the first read-only.
5. In the report, list the calls you made on his behalf (for example, how the "movie version" shot is staged) as things he can overrule.

## Variant: kit build wave (the rest of the storyboard's assets)

Use once Sai has approved the look and the setting. The hero frame, rigs and backgrounds exist; the props, HUD, text, effects and sound do not.

1. Tar first. Paste one KIT CONVENTION block into every brief so six workers produce interchangeable assets:
   - one generator function per asset, returning a group whose id is the asset id lowercased, with an id-prefix argument so two instances can coexist;
   - tweenable parts as named child groups with `data-pivot` + CSS `transform-origin` (the rig contract's convention), state variants as hidden siblings;
   - export `kit/<type>/<ASSET-ID>.svg` + PNG preview, `kit/<type>/manifest.json` (generator, size, anchor, child groups with pivots and ranges, states, shots that use it) and `kit/<type>/sheet.png` on swatches of the episode's sky and ground.
2. Split six ways by file ownership:

| Worker | Owns | Job |
|---|---|---|
| Scene | main env lib modules, hero-frame folder, `kit/scene` | remaining scene props (tide, sun, clouds, foreground set), any ground plane a special camera angle needs (top-down), the open scene defects from your review |
| Object props | NEW `props*.py`, the other-sets lib module, `kit/props`, `kit/sets` | hand props and machines, finish the secondary sets and replace their placeholders |
| HUD + text | `hud.py` (existing functions stay compatible) + new `hud_*`/`ui_*`, `kit/hud`, `kit/ui` | gauges with every needle and fill bar as its own group, chips and stamps with the script's exact wording, word-highlight captions from the voice's word times, logo options when the series has none |
| Effects | NEW `fx*.py`, `kit/fx` | each effect plus a paused, seek-safe GSAP timeline recipe, proven on a contact strip with a forward-vs-reverse seek check |
| Characters | character lib, cast, harness, `kit/char` | drawn art for poses the rotated rig cannot carry, a walk cycle, the lip-sync recipe, a map from each CHAR asset id to rig file + view + pose + expression, and the first check at playback speed (preview video stepped into in-between boards) |
| Timing + sound | storyboard data and its generated files, NEW `sound/` | replace estimated shot times with the real voice times, one `timeline_final.json` as the animator's only timing source, synthesized SFX + music bed + mix with a listening page |

3. Start the timing + sound worker only after Sai has locked the voice take; every shot time comes from that recording.
4. If a verification run of yours is still reading the rig files, tell the character worker not to re-export rigs or run the harness for its first minutes.
5. A prop that already exists inside a character module (a phone or board held in a hand) is drawn by one function only; the props worker reuses it, so the object looks the same held and on its own.
6. When the batch returns, check the kit yourself before the animatic:
   - every `kit/<type>/manifest.json` exists. `kit/sets` and `kit/char` hold manifests and layer folders, not per-asset SVGs, so a zero SVG count there is expected;
   - `timeline_final.json` has the fps, frame count and shot count the report claims, and the mix re-measures at the reported loudness (`ffmpeg -i mix.wav -af ebur128=peak=true -f null -`);
   - view the props sheet, the HUD sheet, the logo options and the proof frame of any special-angle shot (top-down).
   No worker can hear the mix: report the measurements, link the listening page, and list "listen to the sound" among the things waiting for Sai. The six reports also list departures from the asset list (canvas sizes, fewer variants); carry the ones that affect a shot's camera move into the animatic brief.

## Variant: animation waves (after the kit is complete)

Order: one foundation worker, your own check, one shared-runtime worker, then parallel shot animators. Don't fan out earlier: every shot imports the same `shared/*.js` and `tools/*`, so two animators adding a blink helper or a transition at the same time overwrite each other.

1. **Animatic foundation (one worker, about two hours, three render rounds).** Give it: the single timing file and the locked mix, the storyboard, every kit folder with its manifest, the rig contract, the bundled font path. It owns a NEW `video/` folder and nothing else. Ask for each shot in its own source folder, a shared runtime (rig API, effect recipes, caption track, camera, parallax, a cue helper that reads the timing file so no time is typed), hard cuts and cue-level state changes only, a render with the audio, contact sheets at each shot's midpoint and cues, a shuffled-order seek check, and docs for the next workers (shot guide, per-shot status with blunt flaws, decisions log, kit-problems list). State that the HyperFrames contract wins over the brief and conflicts get logged. Kit patches are allowed only with a backup and a log; a good foundation adapts the inlined copy at build time and changes no kit file. Build details: skill `hyperframes-kit-animatic`.
2. **Check it yourself before reporting:** `ffprobe -count_frames` for frame count, duration and an audio stream; view contact sheets from the opening, a cutaway shot, a two-character shot and the closing; tar `video/` without `node_modules`, `.snap` and sheet frame dumps. Send Sai the mp4 as a rough cut and name what is cue-level only (no idle motion, no lip-sync, hard cuts, placeholders).
3. **Shared-runtime worker (one worker) before any shot polish.** Its task list is the foundation's own "still weak" list plus its kit-problems file: idle life phased from absolute video time so loops don't restart at cuts, acting helpers (anticipation, overshoot, settle, secondary motion, look, gestures), camera moves, cross-shot transitions declared in one table at the assemble level with shot times and audio locked, HUD and text motion presets, the missing kit pieces, and tooling that six people can run at once (per-shot build that doesn't race on the generated index, a 10 fps motion sheet per shot, one review script with the Avoid-list checks). Have it prove the helpers on two reference shots and pixel-diff every other shot against the animatic. The failures its review script still reports at the end (text in a margin or the caption zone, text on screen too briefly) go into the shot animators' briefs as their first fixes; a failure that comes from the locked timing (an end card too short to read) is yours to settle before that wave.
4. **A length change after the lock is one worker, before the shot animators** (for example a longer end card). It touches the sound scripts, the timing file, the storyboard data and the video project's generated files, which every shot shares. Brief it to:
   - back up the old-length version with a checksum manifest, so Sai can overrule the change;
   - extend the music tail only, and freeze the approved mix gains in a file, because loudness normalisation over a longer file would otherwise re-gain the approved body;
   - prove the body is sample-identical to the backup up to the change point with a compare script (mix and each stem, residual after the best global gain);
   - regenerate the timing file and diff it: only the last shot, the totals and the tail events may differ;
   - replace any hard-coded frame count in the tools with a check that reads the timing file and the mix length;
   - restage the affected shot, run the all-shots review, render, seek-check, and pixel-compare the untouched shots against the previous render.
5. **Shot animators in parallel**, each owning only its own shot folders, grouped by setting and continuity so both sides of a transition sit with one owner where possible. The shared runtime, tools and kit are frozen for that wave; a worker that needs a shared change writes the proposed patch to its own notes file for you to apply afterwards. Each brief carries that group's flaws by shot (from the per-shot status file, the runtime worker's "still weak" list and your own look at the sheets), the two reference shots to copy from, the per-shot commands only (no bare build, no full render, which race on the generated index), a progress file per shot, at least three look-and-fix rounds on 10 fps motion sheets, and the final sheet of each shot copied to one folder so you can review all of them in one pass. The full render and the review of the whole cut are yours, after the batch.
6. The narrator is not the character. Lip-sync only where the storyboard has the character speak; otherwise the character reacts to the narration.
7. **When the shot animators return, the whole-cut pass is yours and costs no worker.** Tar `video/` first (without `node_modules`, `.snap`, `.work`, `.build`, `renders`). Run the assemble step in the foreground and confirm every shot left a final motion sheet in the shared folder. Then start one background chain with `notify=true`, each step writing to its own log: the all-shot review without a rebuild, the full render, `ffprobe -count_frames` plus an audio-stream check, the seek check on about a dozen frames spread across the cut, and the contact sheets. While it renders, view the animators' motion sheets yourself and give Sai one line per shot on whether the action reads (do the hands meet, does the state change land on its word, is anything behind the captions). A per-shot pass is each animator's own claim; the review of all shots together is the count you quote.
8. **Judge the animators' "still weak" items on the full render, not on the one-shot sheets.** Match cuts, cross-fades and how small a prop reads in a wide view only exist once the neighbouring shots are present. Until the render is done, list those items to Sai as flagged and not yet judged, then say which ones deserve another pass. End the report with what nobody has checked, which is usually playback at full speed with sound.

## After the last wave (do these yourself)

1. Re-render the hero frame, layers and states strip. The scene worker's last render can predate the rig worker's last write.
2. Rerun the harness once and read the counts from your own run. A full-character run (three or four views) outlasts the foreground command limit: start it with `terminal(background=true, notify=true)` writing to a log, or run one or two views per call. Never chain two harness runs in one foreground command, and never hold the next dispatch or the report behind it; say which characters you reran and which counts are the worker's.
3. View the frame, sheets and states strip again.
4. Restore `delegation.model`.
5. Report: what passed by your own run, what is still weak, and what was never checked. Passing pose-extreme checks is different from motion watched at playback speed, so say which one was done.

## Notices that arrive mid-pass

- A "background process completed" notice from a child is one of its own runs. Answer with one status line and wait for the batch. Read its output tail first, though: exit code 0 can sit on top of `command not found` or an empty loop, and the child may never read that result. When the run produced nothing, `delegate_task(action='steer')` the child with the fix (absolute paths for `uv` and `ffmpeg` in background shells) and tell it to confirm fresh output files before using them.
- A traceback in the tail counts the same way. A build chain piped through `| head` can kill a script mid-run with `BrokenPipeError` while the chain still exits 0, leaving half-written outputs; steer the child to rerun that step with its output redirected to a log and to confirm the files are complete.
- A review or check script that exits non-zero has usually done its job: a per-shot review exits 1 whenever one shot fails. Read its log before calling it a crash, then sort the failures. A browser load failure (`Navigation timeout`, `check_runtime_failure`) is the checker failing and clears on a rerun; a safe-zone, margin or text-dwell failure is a real finding. Tell Sai the pass count, which failures are real, and what you plan to do about each.
- A child's test run that was killed (SIGTERM) with failing counts in its tail is not a result. Say the rig is not clean yet, never quote a pass count from a child's notice, and rerun the harness yourself after the batch.
- When notices keep arriving, `delegate_task(action='list')` shows which workers are still alive; a batch reports as one unit only when its slowest worker ends.
- After a timeout or an interrupted call, check for leftover processes and file mtimes before retrying, then tell Sai in one line what was cut off and that the built work is unaffected. A verification step that keeps timing out is your problem to route around (background run), not a reason to delay his results.
- A message from Sai interrupts running children within seconds. Check the delegation logs and whether any file is newer than the backup, then re-dispatch. The interrupted batch's completion notice arrives later; say it is superseded.
- A batch that ends with `Delegation owner exited before recording a terminal result` was killed by a restart of the Hermes app or of the machine, not by its own error. Find out which before retrying: `uptime`, `journalctl --list-boots`, and the previous boot's last minutes for `systemctl reboot` (started from the desktop menu right after keyboard activity means someone at the machine did it; say that instead of blaming the workers). Then inspect: `delegate_task(action='list')`, leftover processes, files newer than the last backup, the transcript tail and the worker's progress file.
- Re-dispatch a killed worker with a restart note in three lists: done (checked by you), uncertain, not done. A file written in the same second as the restart is uncertain even when its size is right; the new worker rebuilds it from the scripts and reruns its proof, and verifies an existing backup instead of overwriting it.
- A batch that fails with HTTP 429 has spent the account's limit, so a re-dispatch fails the same way until the reset time in the error. Read the worker's progress file and any log its background runs left behind (a review can finish after the worker dies), report what is done and what is not, and give Sai the choices: wait for the reset, another pooled account, or finish the small remaining step on the current login. Account checks: skill `ai-provider-accounts`.
- When work resumes after a limit or a restart, read the half-finished step from disk before spending a worker on it: the timing file's totals, `cmp` of the project's audio against the sound build, the saved proof files, one full project build. If what remains is mechanical (full render, `ffprobe -count_frames`, the seek check, a motion sheet, a midpoint pixel-compare of the untouched shots against the previous render), run it yourself as one background chain with `notify=true`. It costs no worker, and you would rerun those checks anyway.
- A one-shot motion sheet shows a black first frame for a shot that fades in under a cross-fade, because the previous shot is absent from that render. Look at the same frames in the full render (a three-frame tile across the cut) before reporting a black frame.
- `delegate_task` can refuse with `Cannot resolve delegation provider … rate-limited for <model>` while the chat itself still answers. Hermes blocks the dispatch on its recorded per-model holds before any request is sent. Don't switch the workers to another model to get around it, because Sai picked that model for the build. Give him the choices in one `clarify` (wait for the reset, his default video model now, another account); he may answer with his own (keep the model, use a named account). Then follow `ai-provider-accounts` (workers refused while the chat still runs).
