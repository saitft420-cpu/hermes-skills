# Recipe 02: Keyboard-Driven Control

The most reliable way to drive any mature app. Use the command palette, menu shortcuts, and hotkeys instead of hunting for buttons by pixel.

## When to reach for it

- The target app has a command palette (Obsidian, VS Code, Raycast, Linear, Notion, Figma, Sublime, IntelliJ, almost every modern editor and many SaaS apps).
- You know the menu path for the action (File → New, Edit → Find, etc.).
- The action has a documented hotkey.

If any of those are true, prefer this over pixel clicks.

## Pattern

```
1. request_access([app], reason)
2. open_application(app)              ← bring it forward
3. computer_batch([
     {action: "key", text: "cmd+p"},  ← open palette
     {action: "wait", duration: 0.5},
     {action: "type", text: "fragment of command"},
     {action: "key", text: "return"}
   ])
4. screenshot()                        ← verify the action ran
```

## Worked example: open today's daily note in Obsidian

```
request_access(apps=["md.obsidian"], reason="Open today's daily.")
open_application("md.obsidian")
computer_batch([
  {action: "key", text: "cmd+p"},
  {action: "wait", duration: 0.5},
  {action: "type", text: "open today's daily"},
  {action: "key", text: "return"}
])
screenshot()  ← daily note should now be the focused tab
```

The user's typed fragment doesn't have to be exact. Fuzzy match handles it.

## Variants

**Menu-bar navigation when there's no palette.** macOS apps all have menu-bar shortcuts. `cmd+shift+/` focuses the Help menu's search, which lets you fuzzy-match any menu command in any app. This is a near-universal palette substitute.

**Repeated keys.** `key` accepts a `repeat` parameter, so `{action: "key", text: "down", repeat: 5}` arrows down five times.

**Modifier-held clicks.** Click tools accept a `text` field for modifier keys: `{action: "left_click", coordinate: [x, y], text: "shift"}` is a shift-click. Use this for multi-select in lists.

## Pitfalls

- **Wrong app focused.** `key` and `type` go to whatever has focus. If the target app isn't frontmost, your shortcut goes elsewhere. Always `open_application` first when the chain begins.
- **System shortcuts blocked without `systemKeyCombos`.** Cmd+Q, Cmd+Tab, Cmd+Space all need the system-key grant. Without it, those specific combos return an error. App-internal shortcuts (Cmd+P inside Obsidian) work without it.
- **Wait after opening a palette.** Some palettes need a frame or two to mount. A 0.3–0.5s `wait` between `cmd+p` and `type` is cheap insurance.
