# Recipe 06: Cross-App Workflow

The situations where computer use earns its keep. Moving information between apps that don't integrate. Capturing something from app A, transforming it, landing it in app B.

## When to reach for it

- The handoff is between two native apps (no MCP for either).
- The handoff is between a native app and a web app (grant the native app, use the Chrome MCP for the web side).
- The handoff is "visual": screenshot an app's state, interpret it, act on another app.

## Pattern

```
1. request_access([all apps involved], reason, clipboardWrite=true, clipboardRead=true)
   → one dialog, user approves the whole set.

2. For each source app:
     open_application(source)
     screenshot() or select+copy to grab content
     (read_clipboard() if using copy route)

3. In Claude: reason over the captured content. Transform if needed.

4. For each target app:
     open_application(target)
     write_clipboard(transformed content) or type directly
     key commands to save/submit/post
     screenshot() to verify.
```

## Worked example: transcribe a handwritten note from Photos → the vault

Abbreviated:

```
request_access(apps=["com.apple.Photos"], reason="Transcribe a note image.")
open_application("com.apple.Photos")
screenshot()
→ Claude reads the handwriting from the image directly (multimodal)
→ produces the transcribed text

# Now hand off to the filesystem — the transcription is the only part that
# needed computer use. Write the text straight to the vault inbox as a
# fleeting note; no more computer use once the text is in hand.
Write('01-inbox/<slug>-<stamp>.md', frontmatter + transcribed_text)
```

The deep point: **even "cross-app" workflows should split into (computer use for the part nothing else covers) + (a direct API/file write for the part something does)**. Don't drive an app through its web UI when a file write or MCP does the job.

## Variants

**Chrome MCP for the web side.** When one side of the handoff is a web app, grant the native app at full tier and the browser at read tier (they're automatically read tier). Use Chrome MCP tools for all navigation and form-fill on the web side. You can still `screenshot` the browser to see what's on screen, just can't click through computer use.

**Visual-to-semantic.** The most interesting workflow type: take a screenshot of a dashboard, a graph, a schedule, a signup sheet. Claude reads it as an image. The "input" is pixels; the "output" can be structured data into a tool or text into a note.

## Pitfalls

- **Switching apps breaks focus.** After `open_application(B)` the previous app's tools are irrelevant. If you had a batch mid-flight in app A, don't assume it continues.
- **Request access for the whole chain up front.** Asking for a second grant mid-flow interrupts the user. Batch your `request_access` call to cover the full workflow.
- **Personal data leakage.** Granting an app means Claude sees everything in it. If the source is Messages, every message is visible. Grant narrowly and for the duration you need.
- **Irreversibility across apps.** "Post this to Slack" is not undoable. Verify the content before the final send key, and pause for user confirmation on actions that can't be taken back.
