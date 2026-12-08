# Recipe 07: Teach Mode

Not every computer-use session should be Claude doing the work. Sometimes the user wants to *learn* how to do it themselves. Teach mode is the guided-tour variant: Claude drives a fullscreen tooltip overlay, the user clicks Next between steps, and Claude can execute a bounded action on their behalf after each click.

## When to reach for it

- The user says "teach me," "walk me through," "show me how," "I want to learn."
- The task is infrequent enough that automating it doesn't pay off, but confusing enough that the user would benefit from being shown.
- The user wants to see the app themselves (not just hear a description).

Ask before starting, if you're unsure. Give them the choice between (a) interactive walkthrough and (b) plain-text explanation.

## Pattern

```
1. request_teach_access([apps], reason)
   → approval dialog, then main Claude window hides, tooltip overlay appears.

2. screenshot()                             ← anchor the first tooltip

3. teach_step({
     explanation: "...what the user is looking at and why...",
     next_preview: "Next: I'll click the X button.",
     anchor: [x, y],                        ← where the arrow points; omit for centered
     actions: [                             ← run when user clicks Next
       {action: "left_click", coordinate: [x, y]}
     ]
   })
   → returns a fresh screenshot after the actions run.

4. Use that screenshot to anchor the next teach_step. Repeat.

5. Stop calling teach_step when the tour's done, or if a call returns {exited: true}.
```

## The critical rule

**The user only sees what's in the tooltip's `explanation` field.** Text you emit outside `teach_step` calls is invisible until teach mode ends. If you have narration, it goes in the `explanation`. Don't split the narration across your response text and the tooltip.

Corollary: pack each step with as many actions as makes pedagogical sense. The user is waiting through one round trip per Next click. One step that fills a whole form is much better than five steps that each fill one field.

## Variants

**`teach_batch` for one predictable segment.** Batches multiple steps into one API call, same way `computer_batch` does for actions. Each step still shows a tooltip and waits for Next, but *you* don't wait for a round trip between them. Good pattern: one `teach_batch` per "page" of the tour.

**Pure-explanation steps.** `actions: []` is valid. Use these when the step is just narration and doesn't need to change anything on screen.

**Exit handling.** If `teach_step` returns `{exited: true}`, the user clicked Exit. Don't call teach again; wrap up with a brief summary of what was covered (that text will be visible once the overlay closes).

## Pitfalls

- **Anchoring after actions.** After `actions` run, the layout has changed; that's why the response includes a fresh screenshot. Always anchor the *next* step against the returned screenshot, not the previous one.
- **Stale anchors inside a `teach_batch`.** Within a batch, all anchors refer to the pre-batch screenshot. If step 2 in a batch relies on an element that step 1 just revealed, you'll miss. Either put it in a fresh batch after the first returned, or center the tooltip (omit anchor) on explanatory steps.
- **Narration outside tooltips.** Worth repeating: the user cannot see anything you say outside `explanation`. Don't rely on your normal response text to communicate during teach mode.
- **Too many tiny steps.** One tooltip per click gets tedious. Group related actions: "Next: I'll enter your name, email, and click Submit" is one step, not three.
