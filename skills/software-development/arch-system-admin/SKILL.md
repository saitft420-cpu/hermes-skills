---
name: arch-system-admin
description: "Use when doing Arch root work, disks, or freeing space."
---

# Arch/Omarchy system administration from an agent

This covers system-level changes: pacman/AUR packages, extra kernels, DKMS modules, services,
disks (locked/encrypted drives, wiping, formatting, mounting, moving data between disks), and running non-native apps (Android/Windows). For ~/.config desktop customization use the
`omarchy` skill instead.

## Procedure

1. **Probe before proposing anything.** Batch the read-only checks: `uname -r`, `pacman -Q <pkgs>`,
   `lspci | grep -iE 'vga|3d'` (NVIDIA changes a lot), `/proc/cmdline`, which bootloader
   (`pacman -Q limine grub`), and the kernel config for any feature you need. Base the options
   you give the user on what you actually found, and state the real blocker.
2. **Give options ranked easiest-first.** Always include the zero-install path (web app, phone)
   when there is one. Only act once the user picks an option.
3. **Run root steps as one pkexec script** (the agent has no TTY and `sudo -n` fails):
   - Write `<scratch>/<job>.sh` with `set -e`, `exec > <scratch>/<job>.log 2>&1`, and
     `export PATH=/usr/bin:/usr/sbin:/bin`. The agent's PATH puts a bundled Python first,
     which breaks system tools with Python deps (e.g. waydroid can't import dbus).
   - Use `--noconfirm` for pacman, and add verification commands at the end of the script (ls modules, grep configs).
   - Tell the user a password dialog is about to appear, then run `pkexec /abs/path.sh; echo EXIT=$?`
     with timeout 600.
   - `read_file` the log. pkexec output usually doesn't come back to the agent's terminal.
   - Put every root step into one script so the user only authenticates once.
   - When the user is at a terminal anyway (recovery after a disk dropout, a long fsck), writing
     `~/<job>.sh` and asking them to run `sudo bash ~/<job>.sh` works as well as pkexec: end the script
     with a check (`findmnt`, `grep` of the changed config) and "Tell Oikawa: <word>", then verify the
     state yourself when they report back. If the state hasn't changed, they likely haven't run it yet
     or it is still running (`pgrep -af <job>`); check before writing a second script.
   - A read-only root diagnostic (metadata dumps, SMART) is fine to run during "check what's wrong";
     say it changes nothing before the dialog appears.
   - For a destructive script, put guards in the script itself and run the same guard commands
     unprivileged first, plus `bash -n`. A guard that trips on a typo wastes a password prompt.
   - Name exactly what will be erased or changed before the dialog appears; approving it is the
     user's consent to that specific change.
   - A script that may run later than today (it waits on a build, a reboot, the user) lives next to
     the data it acts on, not in scratch, which is pruned after a day.
   - A script that takes minutes (large syncs, checksums) gets a timeout above the foreground cap so it
     runs as a tracked background job; a foreground kill halfway through leaves the system half-changed.
4. **Verify from real output**, not from the exit code alone.
5. **Reboot boundaries:** if the next step needs the new kernel or module to be running,
   stop. Give the user the exact reboot and boot-menu steps, and pre-write the follow-up script so
   "continue" can pick up from there. Don't attempt steps that need the unbooted kernel; they fail.
6. **Keep the old default** (kernel, boot entry) until the user confirms the new one works. The same
   holds for data: rename the original to a dated backup instead of deleting it, and free the space
   only after the user has checked the new setup and says to delete.
7. **When a change breaks something nearby** (a moved folder that git can no longer find, a hidden
   mount), fix it in the same session and list the extra config you touched in the report.

## References
- `references/disks-and-encryption.md`: a drive that won't open or "is encrypted" (BitLocker/LUKS
  identification, `cryptsetup bitlkDump` protector table, recovery Key ID, unlock options), the safe
  wipe-and-reformat script (by-id targeting, guards), and the fstab entry that makes an internal data
  disk usable without a password prompt each time.
- `references/relocating-data-to-another-disk.md`: moving a project or its heavy folder to another disk
  (whole move vs heavy-folder split, copy now and switch later when a session is working inside, bind
  mount instead of symlink, the guarded switch script, git across the mount boundary, waiting on a
  running build, post-switch checks). It also covers moves between two data disks: confirming scope, resuming
  a stopped copy, and repointing existing bind mounts. A disk that dropped out mid-write points to
  `linux-system-changes` → `references/disk-io-freezes.md` §4 for the evacuation recipe.
- `references/disk-space-cleanup.md`: "low disk space" triage: finding the consumer, btrfs
  compression/hardlinks making `du` and cleaner numbers misleading, safe cache cleaners (uv, mise, npm),
  what needs Sai's OK (HyperFrames Studio history, video mirrors), root-only items (paccache dry run,
  reading `snapper list`), duplicate/older-version requests (inode-aware hashing, render READMEs
  marking the current deliverable, superseded/rejected folders), and the `rm -rf` rule.
- `references/desktop-apps.md`: downloading an app from a vendor page (finding the real file link
  behind a JS download page, the `latest-linux.yml` manifest, SHA-512 check), installing native
  desktop apps (vendor .rpm/.deb/AppImage in Downloads → AUR, `makepkg -s` vs `-d`, reusing the
  downloaded file, `pkexec pacman -U` with absolute path, GUI launch check, same-name package
  conflicts), removing Omarchy web app launchers, and setting the default browser.
- `references/console-games.md`: playing console games (emulator vs Windows-only PC port via
  Steam Proton vs native clone like Clone Hero), identifying a disc image's platform before setup, long
  background downloads with resume/ETA, the no-root RPCS3 recipe (AppImage, Sony firmware, game folder,
  launchers, headless boot check), RPCS3 mic + keyboard-as-guitar config files, and the cracked-release line.
- `references/kernels-and-android.md`: adding a kernel on Omarchy/Limine, checking kernel
  features (binder), and running Android apps via Waydroid on NVIDIA.
