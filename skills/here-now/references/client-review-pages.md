# Client review / approval pages on here.now (Site Data)

Use when a client must approve or comment on many items (social posts, page changes, designs) and the answers
should reach the team without the client typing codes into WhatsApp or email.

## Shape that works
- **Static page + one append-only Site Data collection.** Publish `.herenow/data.json` with a single `decisions`
  collection: `code` (item id, required), `decision` (`approve` | `change` | `clear` for undo | option values such
  as `opt:<answer>`), `note`, `who`. Access `read: public, insert: public, update/delete: owner`, and a generous
  rate limit (`600/hour/ip`) so "approve the whole day" bursts don't 429.
- **Fold on load:** GET `./.herenow/data/decisions?limit=100`, follow `nextCursor`, sort by `createdAt` ascending,
  and let the last record per `code` win (`clear` deletes). Every device then shows the same state; no PATCH
  permissions are needed.
- **Optimistic writes with a queue:** apply the decision to local state at once, push it onto a `localStorage`
  queue, then POST in small parallel batches (≈6) with an `Idempotency-Key`; on failure keep the queue and retry
  every few seconds, and show "saved on this device". Re-fetch every ~60 s when idle so co-reviewers see updates.
- **Ask who's reviewing on first visit** (named buttons + free text, kept in `localStorage`) so each decision is
  attributed.
- Data embedded as JSON from the existing pipeline's data files (single source of truth); media as WebP
  (≈900 px statics, cover JPG→WebP for videos); videos load only on tap (`<video>` swapped in on click).

## UX that made it fast on a phone
- Per item: big **Approve** / **Ask for a change** buttons; the change sheet offers quick-reason chips plus a
  textarea. Approved → mint border; change → apricot border showing the note and who asked.
- Sticky bar: progress track (approved + changes), a horizontal day strip with one status dot per item and the
  current day outlined (compute "today" in the client's time zone, e.g. `toLocaleDateString('en-CA',{timeZone:'Australia/Sydney'})`),
  and filter chips (to review / approved / changes / videos). Keep it one line of chips on mobile (horizontal
  scroll) or it eats half the screen.
- "Approve this day" per section and a fixed bottom dock with "Approve the rest" (confirm sheet; changes stay
  changes) and "Send summary" (prebuilt text, Copy + `https://wa.me/?text=` link).
- Decision blocks that aren't posts (a cadence choice, page-setting changes, yes/no questions) use the same
  collection with their own codes, so one summary covers everything.

## CSS/JS pitfalls
- `overflow-x: hidden` on `html`/`body` turns them into scroll containers and **silently kills `position: sticky`**;
  use `overflow-x: clip`.
- Don't `scrollIntoView()` an item inside a sticky bar (e.g. to centre the active day pill): it scrolls the
  window back to the bar's in-flow position. Set the strip's `scrollLeft` / `scrollTo({left})` instead.
- Grid columns of `1fr` with unbreakable strings (emails, URLs) overflow the phone width; give cells
  `min-width:0; overflow-wrap:anywhere`. Find culprits with
  `[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>innerWidth)`.

## Verify, then clean up
- Site Data only works on the published site, so publish, then drive the live URL with `browser_exec` at a
  phone viewport (`Emulation.setDeviceMetricsOverride` 390×844, mobile) and at 1440: pick a reviewer, approve one
  item, ask a change, reload and confirm both persisted, check `scrollWidth == innerWidth`.
- Delete the test records with the owner API before sending the link, so the client starts clean:
  `GET https://here.now/api/v1/publishes/<slug>/data/decisions?limit=100` with `Authorization: Bearer <key>`, then
  `DELETE .../decisions/<recordId>` for each.
- Tell the team how to read answers: the public `https://<slug>.here.now/.herenow/data/decisions?limit=100`
  (latest record per code wins) or the page's summary view.
