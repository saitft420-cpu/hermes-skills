# Recipe 01: Screenshot and Observe

The simplest computer-use action. No clicks, no typing, just look. Use this to answer "what's currently on screen" or "is X open" before deciding whether to do anything else.

## When to reach for it

- The user asks about the state of an app ("is the build done?", "did the upload finish?", "what tab am I on?").
- You're about to recommend something and want to verify the user's actual setup before assuming.
- You need to check whether a long-running operation (export, sync, install) has completed.

## Pattern

```
1. request_access([app names or bundle IDs], reason)
2. screenshot()
3. Reason about what's there.
```

Three actions, one of which is just thinking.

## Worked example

User: "What's open in Obsidian right now?"

```
request_access(apps=["md.obsidian"], reason="Check current Obsidian state.")
→ granted: Obsidian (full)
screenshot()
→ image of Obsidian with two tabs open: "system-refactor-proposal" and "Release Notes 1.12.7"
```

Report back what you saw. Done.

## Variants

**Multi-app observation.** Grant several apps in one `request_access` call to take a screenshot that shows them together. Useful for cross-app state ("are Slack and Notion both showing the latest state of project X?").

**Zoom for detail.** If labels are too small to read in the screenshot, call `zoom` with the rectangle you care about. Don't re-screenshot just to read text.

**Multi-monitor.** Read the monitor name from the screenshot's response note. If the app you want is on a different monitor, call `switch_display` with that monitor's name and screenshot again.

## Pitfalls

- **Empty allowlist → screenshot errors.** You must grant at least one app first.
- **Apps not granted are filtered out of the screenshot.** If you expect to see Slack and don't, check whether Slack was in the grant list.
- **"App is hidden" hint.** The screenshot response sometimes lists bundle IDs that own visible windows but weren't in the requested grants. Sometimes these are real apps to add, sometimes they're worker processes spawned by an app you already granted.
