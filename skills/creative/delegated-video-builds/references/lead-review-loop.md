# Lead review loop for multi-lane builds

Use this when several lanes (build + fresh critic each) run unattended and the lead accepts or returns each piece.

## Wake-ups
- Run a marker watcher as a notify background process. It is a bash loop that greps each `PROGRESS.md` for `DONE` / `CRITIC DONE` / `LEAD FIX DONE` (plus any pass-specific marker such as `RENAME DONE`) and exits on a marker it hasn't seen before, tracked in a seen-file. Re-arm it after every wake.
- When you change the watcher, kill the old copies by PID, not with `pkill -f <script>`: that pattern also matches your own shell and gets flagged as self-termination.

## Reviewing a lane
- At each `DONE`, review v2 yourself from the files:
  - contact sheets at 1 fps or one frame per 2 s (`ffmpeg -vf "fps=1/2,scale=320:-1,tile=6x6"`);
  - a few full-size stills, plus crops of small text;
  - `ebur128=peak=true` loudness;
  - faster-whisper on the final mix. A masked word shows up as a wrong word. Transcribe the dry and processed VO stems too: if they read correctly, the mix is at fault, not the take.
- Black tiles at the end of a tiled contact sheet are padding past the video's duration, not frames.
- Write the result as a line in the root `LEAD-REVIEW.md`: what's good, what's weak, `<PIECE> ACCEPTED` and its final versions.

## Getting fixes in
- Append `LEAD NOTE` lines to the piece's `PROGRESS.md` **before its critic starts**. A critic already running doesn't reliably pick up notes appended mid-run. It also reports "fixed" for its own list while the lead's notes are still visible on the frames.
- When the critic misses lead notes, launch a narrow LEAD-FIX session with `systemd-run hermes chat -Q`. Give it the exact issues, a v(N+1) output, `*.bak-lead` backups and a `LEAD FIX DONE` marker, and add that marker to the watcher.
- Do tiny fixes (a missing label, a leftover guide outline) by hand in the builder's source with its own build script. Then re-shoot every downstream asset that embeds the fixed one: boards, and cached images such as `work/deck/*.jpg`, which a deck rebuild won't refresh on its own. Tell the integrator which files changed.
- Lanes can't write outside their piece folder, so copy root files such as `DELIVERY.md` yourself after the integrator and again after its critic.

## Global change after acceptance (a renamed credit, a new contact line, a changed disclaimer)
- Write one root `BRIEF-<change>.md` with an old → new table and the checks. Update the root DECISIONS and BRIEF files first, so no lane reads contradicting rules.
- Run a per-lane pass script: three lanes in parallel, the integrator last, three attempts each, a pass marker. Each pass:
  - fixes the source;
  - re-renders only the current finals under the same filenames, so links still work, moving the old copies to `renders/_superseded/pre-<change>/`;
  - checks every layout that changed, since longer strings overflow;
  - confirms loudness and duration are unchanged.

## Runner hygiene
- `hermes chat` sessions launched in the same second can die at start-up. Stagger launches by 20–60 s and keep the 3-attempt retry, and check the batch log for an attempt-2 start.
- An attempt that exits with "Gateway disconnected; turn outcome is unknown" may still be working server-side. A blind retry then puts two sessions in one piece folder, editing the same sources and renders. Before relaunching, wait a few minutes and check whether the piece's `PROGRESS.md` or `renders/` mtimes keep moving; retry only once they've stopped. Tell each session to re-check renders against source (pixel/pdftotext) before it logs its marker, so a duplicate's output is caught.
