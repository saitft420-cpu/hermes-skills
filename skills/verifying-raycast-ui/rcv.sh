#!/usr/bin/env bash
# rcv.sh — drive and screenshot Raycast UI from the shell, no computer-use needed.
#
# Works because the three pieces need no app index: raycast:// deeplinks, System
# Events UI scripting (the terminal's Accessibility grant), and screencapture.
# Computer-use could not find Raycast on this Mac (Spotlight indexing is off).
#
#   rcv.sh run <author>/<extension>/<command>   launch or refresh a command
#   rcv.sh items                                list Raycast's menu-bar items: index · title
#   rcv.sh open <index>                         open that item's menu
#   rcv.sh names <index> [prefix ...]           item names at a submenu path
#   rcv.sh hover <index> <prefix> [prefix ...]  open nested submenus, first match per prefix
#   rcv.sh shot <name> [x y w h]                full-screen capture, optional crop, then 1600px max
#   rcv.sh close                                press Escape
#
# A prefix matches the start of an item name; prefix it with '~' to match anywhere.
set -euo pipefail
OUT="${RCV_OUT:-${TMPDIR:-/tmp}/rcv}"
mkdir -p "$OUT"

ae() { osascript -e "$1"; }
q() { printf '%s' "$1" | sed 's/\\/\\\\/g; s/"/\\"/g'; }

# AppleScript that walks to the menu at a submenu path, one `whose` per prefix.
path_script() {
  local idx="$1"; shift
  local s="set m to menu 1 of menu bar item $idx of menu bar 2"$'\n'
  for p in "$@"; do
    local cond="name starts with \"$(q "$p")\""
    [[ "${p:0:1}" == "~" ]] && cond="name contains \"$(q "${p:1}")\""
    s+="set cur to (first menu item of m whose $cond)"$'\n'"click cur"$'\n'"delay 0.7"$'\n'"set m to menu 1 of cur"$'\n'
  done
  printf '%s' "$s"
}

case "${1:-}" in
  run)
    open "raycast://extensions/$2"; sleep 3 ;;
  items)
    ae 'tell application "System Events" to tell process "Raycast"
          set out to ""
          repeat with i from 1 to count of menu bar items of menu bar 2
            set out to out & i & " · " & (title of menu bar item i of menu bar 2) & linefeed
          end repeat
          return out
        end tell' ;;
  open)
    # click blocks while the menu is open, so it runs in the background
    (ae "tell application \"System Events\" to tell process \"Raycast\" to click menu bar item $2 of menu bar 2" >/dev/null 2>&1 &)
    sleep 1.5 ;;
  names)
    idx="$2"; shift 2
    ae "tell application \"System Events\" to tell process \"Raycast\"
          $(path_script "$idx" "$@")
          set AppleScript's text item delimiters to linefeed
          return (name of every menu item of m) as text
        end tell" | sed 's/^missing value$/───/' ;;  # one name per line; separators read as "missing value"
  hover)
    idx="$2"; shift 2
    ae "tell application \"System Events\" to tell process \"Raycast\"
          $(path_script "$idx" "$@")
        end tell" >/dev/null ;;
  shot)
    f="$OUT/$2.png"
    screencapture -x "$f"
    if [ $# -ge 6 ]; then sips -c "$6" "$5" --cropOffset "$4" "$3" "$f" >/dev/null; fi
    sips -Z 1600 "$f" >/dev/null
    echo "$f" ;;
  close)
    ae 'tell application "System Events" to key code 53' >/dev/null ;;
  *)
    sed -n '2,17p' "$0"; exit 2 ;;
esac
