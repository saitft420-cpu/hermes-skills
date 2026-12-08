# Recipe 05: Iterate a Visible List

When you need to do the same thing to each item in a list the user can see on screen. Tag each email, categorize each file, rename each note, close each tab. This is where computer use starts feeling like automation rather than assisted clicking.

## When to reach for it

- The task is "for each visible row/item/card, do X."
- The app exposes no batch API and no palette shortcut for the action.
- The list fits on screen (or can be scrolled predictably).

## Pattern

```
1. request_access([app], reason)
2. open_application(app)
3. screenshot()                                     ← capture the list
4. From the image, extract a list of target coordinates (one per item).
5. For each coordinate:
     computer_batch([
       {action: "left_click", coordinate: [x, y]},
       ... app-specific action sequence ...
     ])
     screenshot()                                    ← verify before moving on
6. If the list was longer than one viewport:
     scroll(coordinate=[list_x, list_y], direction="down", amount=5)
     screenshot()
     repeat.
```

## Worked example: delete every "Downloaded" file in a list

High-level logic (not every app needs exactly this, but the shape is):

```
screenshot()
→ identify rows with "Downloaded" tag at coordinates [(x1, y1), (x2, y2), ...]
for (x, y) in rows:
  computer_batch([
    {action: "left_click", coordinate: [x, y]},
    {action: "key", text: "cmd+backspace"}           ← or whatever the delete shortcut is
  ])
  screenshot()                                        ← verify row is gone AND layout reflowed
```

The screenshot after each deletion is non-negotiable. The list reflows every time you delete a row, so the coordinates of the *next* row have changed.

## Variants

**Re-screenshot per item (slow but safe).** Instead of extracting all coordinates at the start, screenshot before each item, click the first matching row, repeat until no matches remain. Slower but handles reflow automatically.

**Keyboard navigation over coordinates.** Many lists support arrow-key navigation. `down` to next row + action + `down` + action is more reliable than tracking coordinates, if the app supports it.

**Work from the bottom up.** When deleting items in a list, work from the last match to the first. The items above a deleted row don't move; the items below do. Top-down iteration will always have stale coordinates; bottom-up won't.

## Pitfalls

- **Reflow invalidates coordinates.** Stated three times now because it's the single biggest gotcha with list iteration.
- **Scroll position drift.** If the list auto-scrolls to keep the selection visible, the coordinates you captured before scrolling are useless. Re-screenshot after any auto-scroll.
- **Items loading lazily.** Some apps (Notion, long email threads) load more items as you scroll. Your "list of targets" may grow as you go. Plan for this; don't assume the first screenshot is the full universe.
- **Irreversible + batched = dangerous.** If the action is destructive (delete, send, unsubscribe), don't wrap it in a long batch. Verify after each one.
