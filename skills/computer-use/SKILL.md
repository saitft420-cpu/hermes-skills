---
name: computer-use
description: |
  Drive the user's desktop through the computer-use MCP: screenshots, clicks, typing, keyboard shortcuts, cross-app workflows.

  Use when the task involves a native macOS app (Notes, Obsidian, Finder, System Settings, third-party apps with no MCP), a cross-app handoff where at least one side has no MCP/API/CLI, or visual verification of on-screen state. Also use for guided walkthroughs where the user wants to be taught how to do something (teach mode).

  Do NOT use when a dedicated MCP or CLI exists for the target app; prefer those. Do NOT use for web-app control; prefer the Chrome MCP. Do NOT use for terminal work; use the Bash tool.

  Triggers: "automate [app]", "click for me", "teach me how to", "walk me through", "show me on screen", "take a screenshot of", "open [native app] and", "across [app A] and [app B]".
---

# Computer Use Skill

## Philosophy

Computer use is Claude as screen-sharer. The model sees pixels, reasons about them, and moves a mouse. That's it. Unlike an MCP or API, there is no structured data layer between Claude and the app. Every action is a visual interpretation, every click is a coordinate read off a screenshot.

That property is both the power and the tax. The power: any app becomes automatable. The tax: flows are brittle against UI change, slower than APIs, and coordinates are ephemeral. A computer-use skill that stays useful understands this tradeoff and reaches for the right tool at the right time, preferring structured integration when it exists and falling back to pixel work when nothing else covers the job.

This skill is the operational layer on top of the `knowledge/kb/computer-use-primer.md` reference. The primer is the mental model; this is the protocol for what to do in a session.

## When to invoke

Invoke proactively when:
1. The user describes a task on a native desktop app (Notes, Finder, Obsidian, System Settings, etc.)
2. The task requires visual verification ("is X showing on screen right now?")
3. The user asks to be taught or walked through something on their machine
4. A workflow bridges multiple apps and at least one has no MCP/API
5. The user invokes `/computer-use` or asks about driving their desktop

Invoke skeptically (prefer alternatives) when:
- A dedicated MCP exists for the target app → use that MCP
- The target is a web app → use the Chrome MCP
- The target is terminal/CLI work → use Bash
- The task is time-sensitive and the user could do it faster themselves

## Protocol

### Phase 1: Route

Before any computer-use call, answer these in order:

1. **What apps does the task touch?** List them.
2. **For each app, what's the best integration path?** MCP > CLI > Chrome MCP > computer use.
3. **What's left over after routing structured work?** That's the computer-use scope.

If every leg of the task has a non-computer-use path, don't invoke this skill. Close and route the task through the better tool.

### Phase 2: Grant

Call `request_access` once, for the full workflow:
- All apps you'll need, as bundle IDs when possible (`com.apple.Notes`, `md.obsidian`). Display names are a fallback.
- `clipboardRead` / `clipboardWrite` if clipboard work is in scope (multi-line typing, handoff, selection transforms).
- `systemKeyCombos` only if the flow needs Cmd+Q, Cmd+Tab, Cmd+Space. Most flows don't.
- `reason` explains the *task*, not the mechanism.

If any name doesn't resolve, the whole request is dropped. Retry with corrected names, including all other apps and flags.

### Phase 3: Execute

Pick the right recipe for the task:

| Situation | Recipe |
|---|---|
| Just observing state | `recipes/01-screenshot-and-observe.md` |
| App has a palette or hotkey | `recipes/02-keyboard-driven-control.md` |
| Clicking a specific visible element | `recipes/03-click-with-verification.md` |
| Moving text in/out of an app | `recipes/04-clipboard-handoff.md` |
| Same action across many visible items | `recipes/05-iterate-a-list.md` |
| Bridging two apps | `recipes/06-cross-app-workflow.md` |
| User wants to be taught | `recipes/07-teach-mode.md` |

Compose recipes when needed. A typical real workflow is "grant + screenshot + keyboard-driven open + clipboard handoff + verify."

### Phase 4: Verify

After any state-changing action, screenshot. Don't trust that a click landed or a type arrived. The screenshot is free insurance that the next step targets the right state.

Destructive or irreversible actions (send, delete, publish, post) get stricter verification:
- Show the user what you're about to do.
- Get explicit approval in chat.
- Execute the final step on its own, not inside a long batch.
- Screenshot and confirm after.

### Phase 5: Handoff

If the work produces artifacts (files, notes, documents), surface them via `computer://` links under `mnt/personal-meta-system/`. Don't describe what's on screen when you can point the user to the file.

If the work produces knowledge (a pattern that worked, a gotcha that didn't, a keyboard shortcut that's load-bearing), append to recipes or the primer rather than leaving it in conversation context. Next session shouldn't have to rediscover it.

## Core invariants

Three rules that apply to every computer-use flow:

1. **Screenshot is the reference frame.** Every coordinate you pass is read off the latest screenshot. When the screen changes, coordinates are stale. Re-screenshot after state changes.

2. **Keyboard beats pixels.** When an app has a palette, hotkey, or menu path, use it. Every pixel-level interaction is a reliability liability against future UI change.

3. **Verification comes after mutation.** Observation can be lazy; action cannot. After every action that changes state, screenshot before continuing.

## Defaults and heuristics

- **Default grants.** Target app(s) + `clipboardWrite`. Add `clipboardRead` if you'll capture from the app; `systemKeyCombos` only if the flow needs system-level combos.
- **Default wait.** 0.3–0.5s after opening menus, palettes, or dialogs. Longer (1–2s) after network-bound actions (sync, fetch, load).
- **Default verification cadence.** One screenshot per state-changing batch. Skip between batches that only read.
- **Default batch size.** Keep batches to one predictable segment. Never span a state change you can't predict.
- **Default fallback.** If a flow fails twice in a row, stop and ask the user. Retrying blindly wastes both runtime and screen real estate.

## Relationship to other skills

- **`execute`**: computer use is one of the tools `execute` may reach for when a task requires touching the desktop.
- **`research`**: when researching "should we automate X", the answer often ends at "yes, via computer use" and this skill is the operational landing pad.
- **`chronos`**: if a computer-use session produced a new pattern worth carrying forward, write a session entry and reference this skill.
- **`inbox-funnel`, `meeting-breakdown`**: these ingest text the user already has. If the text is trapped in a native app with no MCP (Voice Memos transcripts, Stickies, Notes), computer use plus clipboard handoff is the bridge.

## Reference

- **Mental model and tool inventory:** `knowledge/kb/computer-use-primer.md`
- **Recipes:** `skills/computer-use/recipes/`
- **When to *not* use this skill:** Top of this doc, "Invoke skeptically" section.

## Living document

The recipes here are the current-best patterns. They'll evolve. When a pattern fails in the field, the fix belongs in the recipe, not in the next session's conversation. When a new pattern emerges (a new palette-driven app, a new cross-app trick), add a recipe. Keep the primer for concepts, the recipes for patterns, this SKILL.md for protocol.
