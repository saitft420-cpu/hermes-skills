# Recipe 03: Click with Verification

When keyboard-driven control isn't available and you have to click a pixel. The key move is: always screenshot after a click that changes state, so you know where you are in the app's state machine.

## When to reach for it

- The app has no palette or hotkey for this action.
- You're clicking a dynamic UI element (notification, inline button, toolbar icon).
- You need to pick one of N visible items.

## Pattern

```
1. request_access([app], reason)
2. open_application(app)
3. screenshot()                        ← read the current layout
4. Identify target element's coordinates from the image.
5. left_click(coordinate=[x, y])
6. screenshot()                        ← verify the action landed where you expected
7. Continue, or recover if state is wrong.
```

## Worked example: click a specific row in a list

Say you want to select the "Personal" folder in the Obsidian sidebar:

```
screenshot()
→ image with sidebar visible; "Personal" row at roughly (84, 446)
left_click(coordinate=[84, 446])
screenshot()
→ verify the Personal folder is now expanded or selected
```

If the second screenshot shows the wrong folder open, the coordinates were off (often because a tooltip or menu shifted the layout between the first screenshot and the click). Re-screenshot and re-target.

## Variants

**Batch the click + verify.** You can put both actions in one `computer_batch`: `[{action: "left_click", coordinate: [x, y]}, {action: "screenshot"}]`. But the coordinates for any subsequent actions in the same batch still refer to the *pre-batch* screenshot. So use this pattern only when the verification screenshot is the end of the batch.

**Zoom before clicking.** If the target is small or crowded, `zoom` into the region first to confirm the target. Remember: click coordinates still refer to the full-screen image, not the zoomed crop.

**Double-click and triple-click.** `double_click` opens things (files in Finder, words selected in editors). `triple_click` selects a line in text editors.

## Pitfalls

- **Stale coordinates.** The single biggest bug. If anything opened a menu, scrolled, or re-rendered between your screenshot and your click, the coordinate is wrong. When in doubt, re-screenshot.
- **Hover-triggered elements.** Some buttons only appear on hover. Use `mouse_move` to trigger the hover state, then screenshot, then click.
- **Focus stealing.** A notification banner or a sync pop-up can shift focus right before your click. Screenshotting after every click catches this; you'll see the unexpected state instead of blindly continuing.
- **Dense UIs / off-by-pixel.** When elements are tightly packed, a one- or two-pixel miss lands on the wrong control. Pick a coordinate near the center of the element, not an edge.
