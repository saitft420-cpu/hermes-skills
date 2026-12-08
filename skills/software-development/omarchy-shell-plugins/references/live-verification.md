# Live verification of a shell plugin

## Env

Agent terminals usually lack the Wayland and Hyprland variables, so
`hyprctl` and `grim` fail. Take them from the running shell:

```bash
PID=$(pgrep -f 'quickshell -n -p /usr/share/omarchy/shell')
export $(tr '\0' '\n' < /proc/$PID/environ | grep -E '^(WAYLAND_DISPLAY|HYPRLAND_INSTANCE_SIGNATURE|XDG_RUNTIME_DIR)=' | xargs)
```

The shell PID changes after `omarchy restart shell`, so re-read it.
`omarchy restart shell` relaunches through `omarchy-launch-shell` in the
desktop session, so the new shell does not depend on the agent terminal.

## Open, capture, close

```bash
MON=$(hyprctl monitors -j | python3 -c "import json,sys;print([m['name'] for m in json.load(sys.stdin) if m['focused']][0])")
shot() { omarchy-shell shell hide <id> >/dev/null 2>&1; sleep 0.4
         omarchy-shell shell toggle <id> "{\"query\": \"$1\"}"; sleep 1.3
         grim -o $MON "$2"; }
shot "5 feet + 1m in cm" a.png
omarchy-shell shell hide <id>
```

- `toggle <id> '<payload json>'` passes the payload to the plugin's
  `open()`. Command-bar-style plugins take `{"query": "..."}`.
- Look at the image with vision, cropped to the overlay region. Check the
  layout, whether the highlighting is right, and whether anything clips.
- Write screenshots to the scratch dir. If that dir has been pruned,
  recreate it first (`mkdir -p`).

## Keys

The overlay has exclusive keyboard focus, so `wtype -k Return`
(`wtype -M ctrl -k Return -m ctrl` for a chord) goes to it.

- Save the clipboard before any copy action
  (`B=$(wl-paste | head -c 2000)`) and restore it afterwards
  (`printf %s "$B" | wl-copy`).
- Then check the effect: run `wl-paste`, and read the plugin's cache
  files. Remove entries your test wrote.

## Logs

`quickshell log -p /usr/share/omarchy/shell` prints the instance log; `-f`
follows it. Grep for the plugin id, `warn` and `TypeError`. Most lines are
noise from other plugins (lock surface warnings, dbus). Errors that a
provider catches show up as `console.warn` lines in the plugin's own
prefix.

Symptom: the old UI still renders after an edit. That means a stale JS
module, not a failed hot reload of QML. Run `omarchy restart shell`.
