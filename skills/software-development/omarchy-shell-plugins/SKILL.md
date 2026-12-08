---
name: omarchy-shell-plugins
description: Use when building or changing an Omarchy shell plugin.
version: 1.0.0
author: Oikawa
license: MIT
metadata:
  hermes:
    tags: [omarchy, quickshell, qml, plugin, launcher]
    related_skills: [omarchy, omarchy-app]
---

# Omarchy shell plugin development

## When to Use

Use this skill when you add a feature to, fix, or restyle a plugin in
`~/.config/omarchy/plugins/`. That includes command bars and launchers, bar
widgets, overlays and panels. It also covers porting a feature from
another app, such as Raycast, into one of these plugins.

This skill covers writing, changing, testing and checking on screen a
Quickshell plugin under `~/.config/omarchy/plugins/<id>/`: overlays, bar
widgets, launchers and command bars. Load `omarchy` too, for the config
locations and safety rules (`plugins.md`: PlainText sinks, motion, i18n).
Standalone C++/Qt apps are a different skill, `omarchy-app`.

## Procedure

1. **Read the plugin first.** Read `manifest.json` (look for `keepLoaded`
   and `entryPoints`), the README, the main QML, the `lib/` and `providers/`
   JS, and `tests/`. Use `git log` to check whether it is the user's own
   repo.
2. **Back up before editing.** Run
   `cp -a <plugin> ~/.config/omarchy/plugins-backup/<name>.$(date +%s)`.
   Do not commit or push unless the user asks.
3. **Keep logic in `.pragma library` JS and test it in node.**
   - Use a vm loader that strips `.pragma` lines and resolves
     `.import "x.js" as Name` into the sandbox. Run the plugin's runner
     (`node tests/run.js`) after every change, and add a test case for each
     new behaviour.
   - The editor's JS lint reports `.pragma library` as a SyntaxError.
     Ignore it; the node run is the real check.
   - Keep the exported signature of any module other modules import (for
     example a calculator `evaluate()` that a currency provider calls).
     Test that caller too.
   - Before adding short tokens (unit aliases like `m`, `g`, `in`, `k`,
     `pm`, or keywords), run every other provider's existing queries
     through the engine. Short tokens steal queries such as `g foo`,
     `3pm to tokyo` or `kill`. Match longest-first, require a word
     boundary, and treat a bare token with no operation as trivial, so it
     returns nothing.
4. **Reload.** The shell hot-reloads QML on save. It does not reload
   `.pragma library` JS: the running JS engine keeps the cached module, and
   toggling the plugin or `rescanPlugins` does not refresh it, especially
   for `keepLoaded` overlays. After a JS change, run `omarchy restart shell`
   (the bar blinks once). Avoid `setPluginEnabled` off/on as a reload trick:
   it doesn't reload the JS, and it reorders the `plugins` list in
   `shell.json`. If you did toggle, restore `shell.json` from a backup.
5. **Check on screen.** Every new UI state needs to be looked at, not just
   tested in node. See `references/live-verification.md` for the env, the
   IPC, grim and wtype commands, and how to protect the clipboard.
6. **Clean up the side effects of testing.** Restore the user's clipboard,
   delete cache entries your test keypresses wrote, and restore
   `shell.json` if you touched it.
7. **Report to the user.** Say what was checked live and what was only
   tested in node. Say that the shell was restarted. Say whether the repo
   is uncommitted.

## QML pitfalls

- In `Text.StyledText`, an `<i>` next to `<font color>` spans can make the
  whole string italic. Use colour spans only for syntax highlighting, and
  HTML-escape every span.
- A QML `color` concatenated into markup becomes `#rrggbb`, or `#aarrggbb`
  when it has alpha. `<font color>` accepts both, so
  `Util.alpha(Color.menu.text, 0.6)` works for dimmed spans.
- For variable-height ListView rows, use one `rowHeightFor(row)` function
  for both the delegate height and the list-height sum; otherwise tall
  rows get clipped.
- For long result text, use `fontSizeMode: Text.HorizontalFit` with
  `minimumPixelSize` rather than elide.
- Theme tokens come from `qs.Commons`: `Color.accent`, `Color.muted`,
  `Color.menu.*`, `Style.font.{caption,body,heading,display,displayLarge}`
  and `Style.spacing.{xs,sm,md,lg}`. Check
  `/usr/share/omarchy/shell/Commons/Style.qml` before using a token.

## References

- `references/live-verification.md`: driving and screenshotting a plugin
  from an agent terminal, and reading the logs.
- `references/launcher-calculator.md`: the design of a Raycast-style
  calculator for a launcher or command bar (grammar, unit rules, phrases,
  the answer card).
