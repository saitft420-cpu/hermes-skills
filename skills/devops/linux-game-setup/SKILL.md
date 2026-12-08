---
name: linux-game-setup
description: Use when installing games or emulators on Linux.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [gaming, emulation, rpcs3, clone-hero, proton, linux]
    related_skills: [arch-system-admin, omarchy]
---

# Linux game & emulator setup

## When to Use
User asks whether a game can run on this PC, wants an emulator/native port/rhythm game installed, or needs controls, mic, or volume configured in one. Approach: identify the build, install user-space, configure by file, verify by log.

Hardware: Ryzen 5 2600 (weak for PS3/360 emulation), RTX 2070 Super (Vulkan fine), ~50 GB free on /home. Downloads are slow (~0.35 MB/s) and drop mid-transfer.

## Procedure

1. **Identify what the file really is before following any port's instructions.** Filenames lie. Check:
   - `file x.iso`; read the ISO9660 volume ID at offset `0x8000` (`PS3VOLUME` = PS3 disc, `WIN32`/game name + setup.exe = PC installer).
   - `bsdtar -tf x.iso | head` lists PS3/PC ISO contents (`PS3_GAME/` = PS3).
   - Xbox 360/XDVDFS: look for `MICROSOFT*XBOX*MEDIA` at partition offset + 0x10000 (offsets 0, 0x18300000, 0xFD90000, 0x2080000). extract-xiso failing with "not a valid xbox iso" usually means wrong platform, not a bad tool.
   - Read bundled README.TXT inside zips (`unzip -p`): it reveals source and whether the dump is decrypted.
2. **Pick the runtime by platform**: PS3 → RPCS3; Wii/GC → Dolphin (`pacman -S dolphin-emu`); Windows-only native ports/recomps (DX12) → Steam "Add a Non-Steam Game" + Proton; rhythm games without a disc → Clone Hero / YARG (native Linux).
3. **Install user-space, no sudo**: AppImages into `~/Applications/`, games into `~/Games/`, CLI tools into `~/.local/bin/`. Get URLs from the GitHub releases API (`api.github.com/repos/<owner>/<repo>/releases/latest`), save JSON to a file and parse with python (piping curl into python trips the security scanner).
4. **Large downloads**: run as a tracked background job with resume + retry loop, never a foreground call (foreground times out ~7 min and kills curl):
   `for i in $(seq 1 20); do curl -sL -C - --retry 5 --retry-all-errors -o F URL && break; sleep 3; done; [ "$(stat -c%s F)" = <expected_bytes> ] && <unpack>`
   curl exit 18 = partial transfer → resume with `-C -`. Report status as MB done / total, %, MB/s, ETA from two `stat` samples 10 s apart.
5. **Configure by editing config files** when the schema is known (fetch the emulator's source header from GitHub to confirm key names) instead of sending the user through GUIs. Back up the config first (`cp config.yml config.yml.bak`). See `references/rpcs3.md`, `references/clone-hero.md`.
6. **Verify with a timed headless boot and the log**: `timeout 40-120 <app> --no-gui <game>`, then grep the log for title/serial, renderer, input/pad lines and `^·[EF] ` errors. First RPCS3 boot spends minutes compiling PPU modules; that is not a hang.
7. **Launch for the user** with `terminal(background=true, persist_on_release=true)` (shell `setsid/nohup` wrappers are rejected). Quit a running game with a bracketed pattern like `pkill -f '[A]ppRun.wrapped'` — a plain `pkill -f rpcs3.AppImage` matches and kills your own shell.
8. **Launcher entries**: write `~/.local/share/applications/<name>.desktop` (absolute Exec, quote paths with spaces, set `Path=` for Unity games); use the game's own icon (`PS3_GAME/ICON0.PNG`, Unity `*_Data/Resources/UnityPlayer.png`) copied to `~/.local/share/icons/`. Validate with `desktop-file-validate`. Launch via Super+Space.
9. **Clean up** your own artifacts (tars, firmware PUPs) after unpacking; ask before deleting files the user downloaded (zips/ISOs in ~/Downloads).

## Answer style
- Lead with the verdict (works / doesn't / what the file actually is), then a short controls table and where settings live. Offer cleanup with sizes.

## Boundaries
- Installing emulators, official firmware (Sony's update server), native ports and free games is fine. Do not find/download game ROMs/ISOs, and do not install scene-cracked PC games or apply cracks (e.g. ViTALiTY folders) — decline once, briefly, and offer legal alternatives (Clone Hero/YARG with fan charts, or the emulator setup already working). Hold the line if asked again, without lecturing.
