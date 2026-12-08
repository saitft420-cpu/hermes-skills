---
name: linux-game-emulation
description: Use when setting up console games or emulators on Linux.
version: 1.0.0
author: Hermes
license: MIT
metadata:
  hermes:
    tags: [gaming, emulation, rpcs3, linux, proton]
    related_skills: [arch-system-admin, omarchy]
---

# Console games & emulators on Linux (Omarchy/Arch)

## When to Use
- The user wants to play a console game (PS3, Wii, Xbox 360, etc.) or a PC-only Windows port on this machine.
- Setting up an emulator's firmware, game list, controls, microphone or audio.

User-local installs, no sudo needed. Configure through the emulator's config files so the user doesn't have to click through GUIs, then verify from the emulator log before reporting.

## Procedure

1. **Identify the file before choosing a tool.** Don't trust the file name or the user's description of the platform.
   - Run `file <iso>` and read the ISO9660 PVD at offset `0x8000`. A volume id of `PS3VOLUME` means PS3. `WIN32` or an `.msi`/`setup.exe` in `bsdtar -tf` means a PC installer.
   - An Xbox 360/XDVDFS image has `MICROSOFT*XBOX*MEDIA` at partition offset + `0x10000`. The partition offset is 0, `0xFD90000` (XGD2), `0x2080000` (XGD3) or `0x18300000`.
   - Check this before extracting with a platform-specific tool, because those tools fail with a vague "not a valid image" error.
   - Check `unzip -l` and any README inside the archive to learn the image's origin.
2. **Check the hardware and route.** Run `lscpu`, `free -h`, `lspci | grep -i vga` and `df -h ~`.
   - PS3 (RPCS3) is CPU-bound. A Ryzen 5 2600 is playable with some stutter.
   - Windows-only native ports or recomps (DX12) go through Steam → Add Non-Steam Game → Proton.
3. **Install the emulator user-local.** Use the AppImage in `~/Applications`; it runs with fuse3 here. See `references/rpcs3.md` for the RPCS3 firmware, game registration and config recipes.
4. **Add launcher entries.** Write `~/.local/share/applications/<name>.desktop` with `Exec=<AppImage> <EBOOT path>`. For the icon, copy the game's `ICON0.PNG` to `~/.local/share/icons/`. The launcher is Super+Space.
5. **Verify with a timed headless boot.** Run `timeout 60 <AppImage> --no-gui <EBOOT>` and grep the log for title/serial, renderer, pad config and `·E`/`·F` lines. The first boot spends minutes compiling the PPU cache, so a run killed mid-compile is normal and not a failure.
6. **Launch for the user** with `terminal(background=true, persist_on_release=true)`. Shell wrappers like `setsid` or `nohup` are rejected.
7. **Quit a running game** with `pgrep -f '[A]ppRun.wrapped'` and then kill that PID. Bracket the first character in the pattern: a plain `pkill -f rpcs3.AppImage` also matches and kills your own shell command.

## Rules
- **Piracy boundary:** setting up a legal emulator, firmware or open-source port is fine. Do not apply cracks or DRM bypasses (scene-group crack folders such as ViTALiTY, warez PC installers), and do not source ROMs or ISOs. Decline once, briefly, without lecturing. Offer the legit alternative: an emulator for a dump the user already has, or Clone Hero/YARG for rhythm games. Hold that position if asked again.
- **Don't silently delete downloads or leftover images.** List them with their sizes and ask first.
- **Back up an emulator config before editing it** (e.g. `cp config.yml config.yml.bak`). Don't edit it while the emulator is running, because the running emulator overwrites it on exit.
- **Telling the user where settings live:** give the GUI path (Config → Pads / Audio) and the in-game Options for per-track volume. Say they must stop the game first, because many options are greyed out while it runs.

## References
- `references/rpcs3.md`: firmware URL lookup, game registration, mic config, the keyboard-as-guitar pad YAML, and log checks.
