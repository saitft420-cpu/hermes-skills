---
name: linux-app-troubleshooting
description: Use when an installed Linux app errors or misbehaves.
---

# Troubleshooting a misbehaving desktop app (Arch / Omarchy)

For an app that is installed and starts but a feature fails (playback, export, sync, "it just errors"). The job: find the real error behind the generic UI message, fix it at user level, relaunch, verify. A process that dumped core goes to `diagnose-crash`; installs, kernels and privileged changes go to `linux-system-changes`.

## Procedure

1. **Identify what is actually installed and running.** `pacman -Qs <name>`, `flatpak list | grep -i <name>`, `pgrep -af -i <name>`. The user's name for the app is often a fork or wrapper (different package, different config dir), and the process list shows helper processes (local servers, forked scripts) with their paths, which is where the failure usually lives.
2. **Find the log.** Look in `~/.config/<app>/`, `~/.local/share/<app>/`, `~/.<app>*/` and `journalctl --user --since "3 hours ago" | grep -i <app>`. Sort by mtime (`ls -lat`) to find what the app touched during the failed attempt. Strip polling noise before reading: `grep -v <poll-endpoint> | awk '!seen[$0]++'`.
3. **Reproduce outside the UI.** If the app talks to a local server (`ss -ltnp` and match the pid), replay the failing request from the log with `curl`. The response body carries the specific error that the UI flattens into a generic message, and it gives a repeatable pass/fail test for the fix.
4. **Get the stderr of the tool the app shells out to.** Apps that spawn ffmpeg, yt-dlp, etc. often discard stderr. Grep the app's script or bundle for debug switches (`grep -n -E 'process\.env\.[A-Z_]*DEBUG'`) and run a SECOND instance of the helper in the scratch dir, on a different port and data dir, with those set. Leave the user's live instance alone until the fix is proven.
   - Electron-forked node scripts run standalone with `ELECTRON_RUN_AS_NODE=1 /usr/lib/electron<NN>/electron <script.js>`.
   - To read how a packaged Electron app spawns helpers and which env or paths it passes: `npx --yes @electron/asar extract /usr/lib/<app>/app.asar <scratch>/asar-x`.
   - Wrap the debug instance in `timeout <secs>` so it cannot outlive the session.
5. **Correlate with updates.** `grep -E 'upgraded (<pkg>|<dep>) ' /var/log/pacman.log | tail`. An `Unrecognized option` / `Option not found` from a CLI dependency after a major-version upgrade means the app passes a flag upstream removed. The fix is the replacement flag, not a downgrade.
6. **Fix at the smallest scope, user-level first.** Copy the file to scratch, apply the change there, and prove it in the debug instance with the same curl test. Then back up the live file (`cp -n f f.bak-<reason>`) and apply the identical change. Check whether the app's own updater replaces the patched file; if it does, tell the user which prompt would undo the fix.
7. **Restart through the session manager.** `kill <main pid>`, wait for the helpers to exit, then `uwsm app -t service -- <app>.desktop`. It returns at once and runs the app with the desktop session's environment. A foreground launch from the agent shell dies when the tool call times out, and it inherits the agent's PATH, so an app that resolves tools with `which` picks up Hermes's bundled binaries instead of the system ones.
8. **Verify on the live instance.** Replay the same failing request against the real port, and confirm what the live process resolved: `tr '\0' '\n' < /proc/<pid>/environ | grep <VAR>`. To see what the app window shows, screenshot only that window: take `at` and `size` from `hyprctl clients -j`, run `grim -g "x,y WxH" <scratch>/shot.png`, and view the image. `grim -g` captures whatever is on screen at those coordinates, not the window itself: when the window's `workspace` differs from `hyprctl activeworkspace -j`, or another window is on top, the shot shows the wrong app. Compare workspaces first and, when they differ, rely on process/server checks and say the window was not seen, rather than switching the user's workspace. Take a second shot a few seconds later when the first shows no change, because the UI may still be loading or the user may be clicking in it. In the report, separate what was verified server-side from what was not exercised in the UI.
   - **Prove the fix on the user's real path, more than once.** An isolated proxy test (a hand-built MSE buffer, a curl replay) can pass while the app's own code path still fails. Drive the real flow (the actual player route, the button the user presses), capture the app's own error object, and repeat it 2-3 times across an app restart before saying "fixed". Intermittent client-side races pass once by luck. When the user reports success after a single try, treat it as one data point and re-run the real-path test after any later change (update, restart).
   - **Fix the feature the user actually uses; don't swap it out.** Moving them to another component (an external player instead of the built-in one, another renderer) is a workaround. Offer it and let the user choose, and don't apply it as the fix: Sai wants the app's own path working. When the broken code is remote or vendor code (a web UI loaded from the internet, a bundled library), get its own debug logs first, then patch it from inside the page:
     - Turn on the library's debug logging by rewriting the remote bundle in flight: CDP `Fetch.enable` with `requestStage:'Response'` on the bundle URL, plus `Network.setBypassServiceWorker`. Rewrite the `debug:!1` config literal, `Fetch.fulfillRequest`, and reload. The library's own state-machine logs name the root cause; guessing from symptoms does not.
     - Ship the fix through the app's own injection mechanism (an Electron mod's plugin folder, a userscript), so it survives app updates and the user can toggle it. Patch a browser API narrowly (wrap a constructor and match only the library's own call) rather than editing the vendor's minified code.
     - Try each candidate fix in the live page through CDP before writing it to disk. Then confirm it holds on 3-5 runs of the real flow.
   - **Test inside an Electron app's renderer** when the UI error may be client-side (decode, playback, rendering): relaunch with `uwsm app -t service -- <app> --remote-debugging-port=9333` (the `/usr/bin/<app>` wrapper passes extra args through), read the page's `webSocketDebuggerUrl` from `curl -s localhost:9333/json`, and send `Runtime.evaluate` (`awaitPromise:true, returnByValue:true`) from a short Node script (Node 26 has a global `WebSocket`). This runs a real in-app test without touching the user's UI, and if the user reproduces the error while the port is open you can read the exact error object from the page.
9. **Clean up** the scratch debug dir and any extracted bundle. Put every probe file in a dedicated subdir (`$TMPDIR/<app>-dbg/`) from the start and remove that dir; never glob-delete (`rm *.mp4`) in the shared scratch root, because other sessions keep files there.

## App closed mid-use and now will not relaunch (Electron/Chromium)

Check this before any log dig: a launch that "does nothing" usually means an old instance is still alive and holds the single-instance lock, so each new launch forwards to it and exits.

1. `pgrep -af '^/usr/lib/electron<NN>/electron'` (or the app binary) and look at the `--type=` children. A main process plus gpu/utility/server children but **no `--type=renderer` and no `--type=zygote`** means the renderer died and the main process is a windowless (or dead-window) shell. `ls -la ~/.config/<app>/Singleton*`: `SingletonLock -> <host>-<pid>` names the stuck PID. `journalctl --user` shows the relaunch as a new `app-<name>-<pid>.scope` that ends at once.
2. Look for a cause quickly, without expecting one: `coredumpctl list --since -3h`, `journalctl -k | grep -iE 'oom|segfault'`, `~/.config/<app>/Crashpad/`, `df -h /`, `free -h`, and the tail of the app's own log. A renderer crash often leaves no trace. Report "cause unknown" rather than guessing, and ask the user to say so before reopening if it recurs, so the stuck state can be examined live.
3. `kill <main pid>` (anchored PID, not `pkill`), confirm the `Singleton*` files are gone, relaunch with `uwsm app -t service -- <app>.desktop`, then verify a `--type=renderer` child exists and any local server answers.
4. Give the user the self-service fallback in one line (`pkill -f <app>/app.asar` from their own terminal is fine; the pkill pitfall below applies only to the agent's shell).

## Omarchy hotkey or shell feature stopped working (launcher, menu, bar)

Check for a recent Omarchy update before you dig into configs. The quickshell-based Omarchy shell keeps running the code it started with. After an update it can be missing plugins that the new default bindings call, so a hotkey fails with no error shown.

1. See what the key really does now: `hyprctl binds -j` filtered on the key, then read `description` + `modmask` (64=SUPER, 8=ALT, 4=CTRL, 1=SHIFT). Defaults are in `/usr/share/omarchy/default/hypr/bindings/*.lua`, and user overrides are in `~/.config/hypr/bindings.lua`. Updates move default keys around (for example, SUPER+SPACE became the Omarchy menu and app search moved to SUPER+ALT+SPACE).
2. Run the bound command yourself: `omarchy-shell <target> <method>`. `Target not found` means that plugin isn't loaded. Compare with `omarchy-shell shell listPlugins`, then check that `/usr/share/omarchy/shell/plugins/<name>/` exists.
3. Compare the shell's start time (`ps -o lstart= -p $(pgrep -f '^quickshell -n -p /usr/share/omarchy/shell')`) with the last upgrade (`tail /var/log/pacman.log`). If the shell started before the upgrade, it is stale. The shell log is at `/run/user/$UID/quickshell/by-id/<newest>/log.log`.
4. Fix: `omarchy-restart-shell` (run it in the background, then `sleep` about 5s). Run the command from step 2 again and expect rc=0. Check what is on screen with `grim` and view the image.
5. Report any default keys that moved, and offer to restore the old key in `~/.config/hypr/bindings.lua` (`hl.unbind(...)` then `o.bind(...)`) instead of changing it unasked. If pacman also installed a new kernel (`uname -r` differs from the version in the log), tell the user a reboot is pending.

## When the failure is on another device (TV, phone, console)

The app on this machine may only be the server side of the problem, or no part of it.

1. **Ask how the user reaches the app on that device** (native app, browser, cast from PC or phone) and whether every item fails or only some. Each path fails for a different reason, and the device is out of sight.
2. **Prove from this side whether the device ever connected** before changing anything: requests in the local server's log, the listening address (`ss -ltnp`, `*:port` or `127.0.0.1:port`), and the firewall rules (see `linux-system-changes`, Firewall). A log holding only this machine's own traffic means the fault sits before the server, and no server-side patch will help.
3. **Verify every link you can test from here before handing over manual steps:** the endpoint answers on the LAN address, the certificate validates, the hostname resolves through the router's DNS.
4. **Give the shortest reachability test first**, a bare `ip:port` typed into the device's browser, before any long URL or setting. When the fix fails, that result separates network from configuration. Ask for a phone photo of the device's settings screen as well, which settles typos without another round of questions.
5. **Report the fix as unfinished until the device itself confirms it.** Say which parts were verified from this machine and which step is waiting on the user.

## Ardia browser (Chromium fork, `ardia` CLI)

- Search upstream first: `gh search issues --repo ardia-browser/ardia "<symptom>"`. Linux bugs are often already filed with root cause.
- Esc not leaving YouTube full screen = issue #3376: tabs in a non-default space run in a "companion" Browser whose fullscreen calls are dropped; `document.exitFullscreen()` then never resolves. Installed fix (Sai's machine): `~/.local/share/ardia-fs-fix/` = userscript `youtube-fullscreen-fix.user.js` (installed with `ardia scripts install`; emulates the Fullscreen API with CSS so the browser never enters fullscreen, Esc/f/button exit; marks the URL `#ardia-fs` via replaceState) + `ardia-fs-helper.py` (systemd user unit `ardia-fs-helper.service`; reads `ardia events --full-urls --json`, on the mark sets Hyprland fullscreen + `windows.setLayout tabsShown:=false`, restores maximized/tabs after). Tabs opened before a script install need a reload to get it.
- Ardia's Hyprland window title does NOT follow the active tab (stays e.g. "New Tab - Ardia"), so don't signal through titles; same-document URL changes do arrive as `tab.navigated` (sameDocument) in `ardia events`. Plugins don't load on Linux.
- Test page-level behaviour through CDP (`ardia browse ... press/click`) on a tab you opened (`ardia apply` `open` with `urls`, `profile`, `window`, `activate`). Never inject real keys (wtype / send_key_state) while Sai is at the machine: a held Super turned an injected Escape into Super+Esc and opened the System menu with Shutdown highlighted. Close a stray Omarchy menu with `omarchy-shell shell hide omarchy.menu`.
- Driving it: `ardia browse --session X tab active` + `eval`; `ardia call tabs.reload -p tab=<id>` reloads a borrowed tab. Calling `document.exitFullscreen()` on a stuck tab wedges it until reload. `windows.create` opens the test window wherever focus is (Hermes lives in `special:scratchpad`), so don't use it for visual tests.

## Pitfalls

- **Never `pkill -f <text>` where the text also appears in your own command.** The agent's wrapper shell carries the whole command string in its argv, so the pattern matches it and the call dies with SIGTERM before doing anything else. Get PIDs with an anchored match (`pgrep -f '^/usr/lib/electron44/electron /path/script.js'`) and `kill <pid>`.
- `pgrep -f <text> | head -1` returns your own shell for the same reason. Anchor with `^` before reading `/proc/<pid>/...`.
- **Redact tokens before printing a log or app storage.** Local servers log full request lines, and query strings carry account keys (`authKey=`, `token=`, `apikey=`); once printed, the secret sits in the session transcript. Pipe through `sed -E 's/(authKey|token|api_?key)=[^& ]+/\1=REDACTED/g'`. For app storage (leveldb, sqlite) print only a narrow match (`grep -a -o -E '<regex>'`), never the surrounding bytes.
- An action that needs the user's account key (issuing a certificate, changing account data) is the user's click in the UI. Do not lift the key from logs or storage to call the endpoint yourself.
- Test with a stream, file or session the user already has open. Starting new downloads or jobs to reproduce adds side effects the user did not ask for.
- A second failing subsystem in the log (hardware-acceleration self-tests, optional codecs) is usually independent of the reported failure. Confirm the default path works, report the other as a separate item, and do not chase it unasked.

## References

- `references/stremio-streaming-server.md` — Stremio (stremio-enhanced) local streaming server: paths, endpoints, renderer crash with no relaunch, debug instance recipe, "error occurred when decoding" triage (server vs torrent data vs renderer MSE test vs the real player's hls.js error), the hls.js worker-fallback audio-buffer race and its plugin fix (HlsInlineTransmux), getting hls.js debug logs, the slow first play after launch, updating stremio-enhanced-git via makepkg + pkexec, the ffmpeg flag patch for failed HEVC playback, serving a TV browser's web Stremio from this PC (remote HTTPS endpoint and its checks), reading and installing addons.
