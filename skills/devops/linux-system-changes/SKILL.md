---
name: linux-system-changes
description: Use when changing kernels, packages, disks on Arch.
---

# Agent-driven system changes (Arch / Omarchy)

For privileged, system-level work the agent performs itself: kernels, boot entries and kernel cmdline, pacman packages, systemd services, firewall rules, disk/storage performance (freezes, TRIM, SMART), emulators/containers. Desktop/config customization (Hyprland, themes, bar) belongs to the `omarchy` skill instead. An installed app whose feature errors (no install or privilege involved) belongs to `linux-app-troubleshooting`.

## Procedure

1. **Probe before proposing.** Check what's actually installed and supported before recommending a path: `uname -r`, `pacman -Q <pkgs>`, `pacman -Qo /usr/lib/modules/$(uname -r)` (which package owns the running kernel), `zgrep CONFIG_X /proc/config.gz` or `/usr/lib/modules/<ver>/build/.config` for a kernel feature, `/usr/lib/modules/<ver>/modules.builtin` for built-in drivers, `lspci | grep -iE 'vga|3d'` for GPU. Answer "can I run app X" from this evidence, not generic advice.
2. **Check privilege.** `sudo -n true` — if it needs a password (the agent can't type it), use `pkexec` so the user gets a GUI polkit prompt. Tell the user a password prompt is coming *before* the call.
3. **Write each privileged step as a script** in the scratch dir (`~/.hermes/cache/scratch/<task>.sh`) with `set -e` and `exec > <task>.log 2>&1`, ending with verification output and `echo DONE`. Run `pkexec <script>; echo EXIT=$?`, then `read_file` the log. One password prompt per batch; full output survives even if the terminal truncates.
   - Inside pkexec scripts set `export PATH=/usr/bin:/usr/sbin:/bin` — the agent's PATH puts Hermes's bundled python first, which breaks system Python tools (e.g. `waydroid` → `No module named 'dbus'`). Same for unprivileged calls: prefix `PATH=/usr/bin:$PATH`.
   - Put safety guards in the script itself (e.g. abort if booted into the kernel being removed, abort if a path is still mounted).
4. **Verify from real output** (package versions, `ls /usr/lib/modules`, boot entries, `systemctl is-active/is-enabled`, `journalctl -k -b` for kernel errors) before reporting.
5. **Reboot handoffs:** when a step needs a reboot, prepare the post-reboot script ahead of time, tell the user exactly which boot entry to pick, and ask them to reply "continue". On return, confirm with `uname -r` first.

## Kernels on Omarchy (Limine)

- Install alternate kernel: `pacman -S --needed linux-zen linux-zen-headers`. The limine-mkinitcpio hooks build the UKI into `/boot/EFI/Linux/omarchy_<pkg>.efi` and add an entry under the Omarchy menu automatically; `nvidia-open-dkms` rebuilds for the new kernel. Default entry stays `linux-omarchy`. Check `/boot` free space first.
- **Never remove the running kernel** — its modules vanish mid-session. Reboot into the other kernel first, then `pacman -Rns linux-zen-headers linux-zen`; the remove hooks clean the Limine entry.
- Explain to non-technical users: an alternate kernel is not a different OS — same apps, files, desktop; picked per boot in the menu; features that need it only work when booted into it.

## Services

- Don't `systemctl enable --now` a service inside the same script that generates its config — if it starts early it runs with an incomplete config (Waydroid: `KeyError: 'binder'`). Enable after init completes, or restart it afterwards.
- After any kernel-level crash (`BUG:`/`Oops` in `journalctl -k -b`), stop and disable the triggering service immediately and tell the user to reboot — the running kernel is tainted.

## Flatpak apps / games

- Omarchy already ships `flatpak` with the `flathub` remote, so don't tell the user to set it up. Check that an app ID exists with `curl -s -o /dev/null -w '%{http_code}' https://flathub.org/api/v2/appstream/<app-id>` (200 = exists). Don't use `flatpak search`, which can hang well past a 60s timeout.
- Run `flatpak install` in the background from the start: `terminal(background=true, notify=true)` with `flatpak install -y --noninteractive flathub <id> > ~/.hermes/cache/scratch/<app>-install.log 2>&1; echo "EXIT $?" >> <log>`. The first install pulls the Freedesktop Platform runtime, GL and NVIDIA extensions (hundreds of MB), which takes longer than the foreground limit. A killed foreground install leaves `flatpak-system-helper` behind and installs nothing. For "status" questions, `tail -c 400` the log and run `flatpak list --app | grep -i <name>`.
- **Vet the app before installing.** Run `flatpak remote-info --log flathub <id> | head -30` and check the `End-of-life:` line, the last commit date, and the runtime version. If the app is EOL, unmaintained, or on an EOL runtime (e.g. Platform 23.08), say so and present the alternatives first, so the user doesn't wait through a ~200 MB+ download for a dead package. A community-engine Flatpak (e.g. a Psych Engine build of a game) isn't the official game.
- **"Installed" doesn't mean "works".** Before telling the user an app is ready, launch it as a tracked background process (`terminal(background=true)` with `flatpak run <id> > <scratch>/<app>-run.log 2>&1`; the terminal tool rejects `setsid`/`nohup`/`disown` wrappers in foreground commands), then in a separate call `sleep 8; pgrep -af <id>; tail -20 <log>`. For a native app with a .desktop file, `uwsm app -t service -- <app>.desktop` returns at once and uses the session environment. If it dies at once, inspect the wrapper: `D=$(flatpak info --show-location <id>)/files; cat $D/bin/*.sh; ls -la $D/bin`. A launcher that calls a binary missing from `files/bin` means the package is broken upstream, and reinstalling won't fix it.
- **Alternatives on Arch:** query the AUR without a browser using `curl -s 'https://aur.archlinux.org/rpc/v5/search/<name>?by=name-desc'` (it shows version, votes, and OutOfDate). Prefer the package that tracks the current upstream version. Source-built AUR packages (Haxe/C++ games) take a long time to compile and need sudo, so the user runs `yay -S <pkg>` in their own terminal. Check the upstream GitHub `releases/latest` assets too. Some projects (e.g. FunkinCrew/Funkin) ship Linux builds only on itch.io, where the user has to download the file themselves.

## VPN clients (changing the public IP)

- Probe for what's already there before proposing anything: check for `protonvpn`, `mullvad`, `nordvpn`, `warp-cli`, `wg-quick`, `openvpn` and `tailscale` on PATH, plus `nmcli -t -f NAME,TYPE con show | grep -Ei 'vpn|wireguard'`.
- Tailscale changes the IP only through an exit node. `tailscale exit-node list` shows "no exit nodes found" unless some device advertises one, and any exit node on the same home network or ISP won't help.
- Ask which provider the user wants (the clarify tool). Proton VPN Free has no data cap but needs a free account. Cloudflare WARP needs no account but may keep a local-looking IP, so geo/IP bans can stay.
- Proton VPN is in the official repo: `pacman -S --needed --noconfirm proton-vpn-gtk-app`. Install it with the pkexec script pattern above, then launch it with `uwsm app -t service -- proton.vpn.app.gtk.desktop` and check with `pgrep -af protonvpn-app`.
- The user signs in and connects inside the app. Never handle VPN credentials. Once they say they're connected, check that `curl -s https://ipinfo.io/json` shows a new IP/country and retry the target URL.

## Firewall (ufw)

Omarchy runs `ufw` with incoming traffic denied by default, so a local server that listens on `*:port` is still unreachable from other devices on the network until a rule allows it.

- Read the state without a password: `systemctl is-active ufw` and `grep '^-A' /etc/ufw/user.rules` (world-readable). `ufw status` itself needs root.
- See what was dropped: `journalctl -k --since "30 min ago" | grep 'UFW BLOCK'`, then filter on `SRC=<device-ip>` or `DPT=<port>`. Block logging is rate-limited, so a missing line does not prove a packet got through.
- Open a port to the home network only, never to `Anywhere`, and label the rule so a later reader knows why it exists. In the pkexec script: `ufw allow from <lan-cidr> to any port <p1>,<p2> proto tcp comment '<app> (LAN only)'`, followed by `ufw status verbose` as the verification output. Take the CIDR from `ip -4 -o addr show`.
- Tell the user which ports open and to whom before the password prompt appears; the prompt is their approval of that exact change.
- A request from this machine to its own LAN address travels over loopback and skips the firewall, so a local `curl` to `<lan-ip>:<port>` does not prove another device can connect. That proof comes from the other device.

## Background processes

- Don't use a generic watch pattern like `"ERROR"` on chatty daemons (`waydroid session start`, etc.): a retry loop produces thousands of matches and a stream of late alerts after the process is gone. Watch for the success line only, or poll status with a foreground `sleep N; <status cmd>`.
- When stale alerts keep arriving, check with `process_manage list` once, tell the user they're buffered noise, and don't re-investigate each one.

## Rollback / "make sure nothing changed"

Track everything created during the task so it can be undone exactly: packages installed (remove only those; leave packages that predate the task), data dirs created (`/var/lib/<app>`, `~/.local/share/<app>`), services enabled, files in `/etc` (`find /etc -newer <script-created-at-start>`). Remove only task-created artifacts, then verify each is gone.

## References

- `references/android-apps-on-linux.md` — running Android-only apps (BlueStacks alternatives, Waydroid prerequisites and checks).
- `references/disk-io-freezes.md` — freezes when disk I/O is high: PSI and latency measurement, LUKS TRIM via Limine cmdline, btrfs NOCOW for SQLite, SATA link resets, and getting data off a disk that dropped off the bus (read-only `noload` mount, verifying a copy by content).
