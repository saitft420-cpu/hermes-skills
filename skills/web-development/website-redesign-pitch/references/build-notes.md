# Build notes for product-screenshot demo sites

## Light canvas on scrollcraft

- Override the shadow hue for a light ground (`--sc-shadow-color` to the brand's dark
  teal/navy at low alpha) and the edge token to a white highlight; the default
  tokens are tuned for dark pages.
- Fake depth with real layers: a photo plane, two phone screenshots and small status
  chips on different `data-sc-parallax` rates (roughly -1.1, 0.7, 1.5, 2.0).
- Wrap desktop screenshots in a minimal window frame (title bar + hairline) and phone
  screenshots in a CSS bezel when the source images are raw.
- Scrollcraft workspace: drop a `.scrollcraft.json` with an explicit workspace in the
  demo folder before `workspace.mjs --ensure`, or it resolves inside the current repo.

## Layout fixes that came up

| Symptom | Fix |
|---|---|
| Product screenshot rising under a pinned headline overlaps it | Anchor the image's top below the copy; width from remaining height: `min(1040px, 86vw, calc((100svh - <copy bottom> - 90px) * <aspect>))`. Crop the screenshot to its useful region first |
| Tall phone screenshot overflows a pinned act on short viewports | `max-height: min(72svh, 640px)`, smaller cap under the phone breakpoint |
| Partner logos look mismatched at one CSS height | `magick in.png -fuzz 10% -trim +repage out.png`, then fix the `height` attribute |
| Chaos fragments too small to read | 15px base, blur only the far layer (z > 0.55), hide extras below 700px |
| Pinned step list cramped on phones | Show only the active step on mobile, put the visual above the copy |

## Sharing stills

Harness frames sample fixed positions, so many land mid-transition or with count-ups
mid-count (824 instead of 835). For anything a client or Christian will see:

- Scroll with Playwright `mouse.wheel` to a settled position per section, wait 2 to 3
  s, screenshot JPEG at 1440 wide; check every number on the frame.
- Linear: `gql` from `~/.claude/skills/linear-board/scripts/api.mjs`;
  `fileUpload(contentType, filename, size)` gives `uploadUrl`, `assetUrl`, `headers`;
  PUT the bytes with those headers plus `Content-Type`; then comment via `board.mjs`
  with `![caption](assetUrl)` per still and `[site.zip](assetUrl)`. Run the comment
  through the ai-filter linter first.

## Handing the skills to someone else

Copy skill folders with `cp -rL` (some are symlinks), drop node_modules, state and
workspace dirs, grep for personal paths and keys, add an `install.sh` that copies
into `${HERMES_HOME:-~/.hermes}/skills/<category>/` with backups, and test it by
installing into a throwaway `HERMES_HOME`.
