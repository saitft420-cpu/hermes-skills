---
name: verifying-raycast-ui
description: Use when a Raycast extension's UI needs checking on screen — a menu-bar command, its submenus, layout, truncation, greyed items — or when computer-use cannot find Raycast ("doesn't match any installed or running application"), or the user asks to test, verify, screenshot or click through a Raycast command.
---

# Verifying Raycast UI

## Overview

Raycast UI can be opened, walked and screenshotted from the shell, with no computer-use. `rcv.sh` in this folder wraps the three pieces that need no app index: `raycast://` deeplinks, System Events UI scripting, and `screencapture`. Read every capture with the Read tool; the screenshot is the only evidence the UI looks right.

## When to use

- Checking a menu-bar command after an edit: layout, labels, icons, what nests where
- computer-use `request_access` fails for Raycast (on this Mac Spotlight indexing is off, so it never resolves)
- The user asks to test, verify or click through a Raycast command

Not for logic: unit tests (`npm test` in the extension) cover that.

## Quick reference

`R=~/Desktop/dev/projects/personal-meta-system/skills/verifying-raycast-ui/rcv.sh`

| Step | Command |
|---|---|
| Load the extension | `npm run dev` in its folder, in the background; it rebuilds on save |
| Launch or refresh a command | `$R run <author>/<extension>/<command>` (author and name from `package.json`) |
| Find the menu-bar item | `$R items` → `index · title` |
| Open its menu | `$R open <index>` |
| Read item names | `$R names <index> [prefix ...]` |
| Open nested submenus | `$R hover <index> <prefix> ...` (`~text` matches anywhere) |
| Capture | `$R shot <name> [x y w h]` → prints the png path; Read it |
| Close | `$R close` |

Captures land in `$TMPDIR/rcv/` (override with `RCV_OUT`).

## The loop

1. `run`, then `items`, then `open`.
2. `shot` the top level, Read it. `names` confirms text exactly.
3. `hover` into each submenu that changed, `shot`, Read.
4. Fix the code, wait about 3 seconds for the dev rebuild, `run` again, repeat from 1.
5. `close` when done.

Say what each capture shows before changing code. Fix what the pixels show, not what the code implies.

## What the screenshots catch

| Seen | Cause | Fix |
|---|---|---|
| Lines look disabled (grey) | Raycast greys any `MenuBarExtra.Item` without `onAction`, title+icon included | Give every readout an action |
| Submenu opens over the parent menu | Item sits near the screen's right edge; long lines widen menus | Cap line length; fold a level into a `Section` |
| One long unreadable line | Menu items never wrap | Wrap text by hand into several items, one `Section` per paragraph |
| Wrapped lines misaligned | Rows with icons indent, rows without don't | Blank 1×1 PNG in `assets/` as a spacer; a transparent `tintColor` is ignored |
| Count and detail run together on a stage row | `Submenu` has no `subtitle` prop | Accept it, or put the detail inside |

## Common mistakes

- **Cropping before you know where the menu is.** Take the first `shot` full-screen; a crop can miss the menu and make an open menu look closed.
- **Expecting `run` to open the menu.** A deeplink only runs the command. Use `open`.
- **Raycast not running.** `npm run dev` warns "Raycast is not running"; `open -a Raycast`, then `run`.
- **Clicking with a blocking call.** `click` on a menu-bar item blocks while the menu is open; `open` backgrounds it.
- **Reserved AppleScript words as variables** (`it`, `st`): the script fails to compile. Edit `rcv.sh` with that in mind.
- **System Events errors on every call**: the terminal lacks Accessibility permission (System Settings → Privacy & Security → Accessibility). Ask the user to grant it; it cannot be granted from the shell.
