# Recipe 04: Clipboard Handoff

The clipboard is a surprisingly powerful bridge between Claude and the desktop. It moves text in and out of apps faster than typing and handles multi-line content cleanly. It's also the cleanest way to get text *from* the user's apps back into Claude's reasoning.

## When to reach for it

- **Claude → app.** You have a block of text (code, note, summary, email draft) and want it in a specific document. Typing it character-by-character is slow and error-prone.
- **App → Claude.** The user has text selected or copied somewhere and you want to work with it.
- **App → app.** Copy from one app, paste into another, without Claude needing to re-type.

## Permissions

Request with `clipboardWrite` and/or `clipboardRead` flags on `request_access`. These are separate checkboxes in the approval dialog; the user sees them.

Note: granting `clipboardWrite` also speeds up the `type` tool for multi-line text (it routes through the clipboard behind the scenes).

## Pattern: Claude → app

```
1. request_access([app], reason, clipboardWrite=true)
2. open_application(app)
3. write_clipboard(text="...long text Claude generated...")
4. computer_batch([
     {action: "key", text: "cmd+n"},     ← new document (or wherever the cursor should be)
     {action: "wait", duration: 0.3},
     {action: "key", text: "cmd+v"},     ← paste
     {action: "key", text: "cmd+s"}      ← save (if applicable)
   ])
5. screenshot()                           ← verify
```

## Pattern: app → Claude

```
1. request_access([app], reason, clipboardRead=true)
2. open_application(app)
3. Navigate/select the text you want (keyboard: cmd+a for all, or triple_click for a line, or click+shift-click for a range)
4. key("cmd+c")
5. text = read_clipboard()
6. Reason with `text` in Claude.
```

## Variants

**Round-trip transform.** Copy text from app A → read clipboard → transform with Claude → write clipboard → paste into app B. Useful for "translate this", "summarize this", "rewrite in a different tone."

**Selection-aware edits.** If the user has text selected in an app, `cmd+c` → read → transform → write → `cmd+v` replaces the selection with the transformed text. This is the primitive behind most "AI inline rewrite" features.

## Pitfalls

- **Clipboard is global state.** Writing to it clobbers whatever the user had there. If preserving the user's clipboard matters, read it first, do your thing, write it back at the end.
- **Non-text content.** `read_clipboard` returns text only. If the user copied an image or file, you won't see it.
- **Timing.** After `cmd+c`, the clipboard doesn't always update instantly. A 0.1–0.2s `wait` before `read_clipboard` avoids races.
- **Multi-line `type` fallback.** If you didn't request `clipboardWrite`, `type` still works for multi-line text but is slower and more keystroke-by-keystroke. Grant clipboardWrite when typing anything longer than a line or two.
