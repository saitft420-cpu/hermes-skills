# Console games on Linux (emulators, PC ports, disc images)

## Pick the route
| Route | Use when | Notes |
|---|---|---|
| Native emulator (Dolphin in `extra`, RPCS3 as AppImage, see recipe below) | Game exists on Wii/GC/PS3 | RPCS3 needs the PS3 firmware from Sony's site; a Ryzen 5 2600-class CPU is low-end for it |
| Static-recomp PC port (e.g. re-* projects on GitHub) | A port exists for the exact platform's files | Usually Windows-only + DX12: run the .exe as a Steam "Non-Steam Game" with Proton (vkd3d-proton handles DX12); no Wine install needed if Steam is present |
| Native clones (Clone Hero, YARG) | User has no copy of the game | Zero legal friction, runs natively. Clone Hero: official Linux build is `Linux.x86_64-Standalone.tar` (~1.2 GB) from the `clonehero-game/releases` GitHub release (not in the AUR); untar into `~/Games/CloneHero/`. Ships with no songs (charts from enchor.us go in its songs folder) |

Recompiled ports only accept assets from the platform they were recompiled from (an Xbox 360 port cannot use a PS3 image), so identify the image before downloading the port or tooling.

## Step 1: identify the image before any setup
1. If it's an archive, `unzip -l` it and read any README inside (`unzip -p x.zip README.TXT`); it often states the platform, whether it's decrypted, and its source.
2. Check the image's magic in Python (seek + read, or `mmap.find`), or `file img.iso` for plain ISO9660 volume names:
   - PS3: ISO9660 at 0x8000 with volume id `PS3VOLUME`; `bsdtar -tf img.iso` lists `PS3_GAME/` if decrypted.
   - Xbox/360 XDVDFS: `MICROSOFT*XBOX*MEDIA` at partition offset + 0x10000, offsets 0 (plain), 0x18300000 (XGD1), 0xFD90000 (XGD2), 0x2080000 (XGD3).
   - Windows PC disc: ISO9660 volume `WIN32`, listing shows `setup.exe`/`.msi`/`.cab`. Also check for a crack folder (scene group name) here, since it decides the legality line below.
3. Only then pick the emulator/port. A platform mismatch shows up as e.g. extract-xiso "does not appear to be a valid xbox iso image".

## Downloads and long jobs
- Large downloads (GB-scale) and extractions exceed the 600 s foreground cap: run `curl -sL -C - -o <file> <url> && <unpack>` with `background=true, notify=true`. `-C -` resumes a partial file if an earlier foreground attempt was killed.
- For status checks, sample `stat -c%s` twice ~10 s apart and report MB done / total, %, MB/s and ETA in one line.
- Unzipping a 7 GB image takes ~3 min; `bsdtar -xf` of a 7 GB PS3 image ~5 min.

## Tooling without root
- extract-xiso: grab `extract-xiso_Linux.zip` from the XboxDev/extract-xiso GitHub release and `install -m755` it to `~/.local/bin`; avoids the AUR/sudo step.

## RPCS3 setup recipe (no root, verified end to end)
1. **Emulator:** fetch the latest AppImage URL from `api.github.com/repos/RPCS3/rpcs3-binaries-linux/releases/latest` into `~/Applications/rpcs3.AppImage`, `chmod +x`. It runs without fuse2; smoke-test with `--version`. Avoids the pkexec step an AUR package needs.
2. **Firmware:** read the official PUP URL from `http://fus01.ps3.update.playstation.net/update/ps3/list/us/ps3-updatelist.txt` (the `PS3UPDAT.PUP` CDN line; the folder hash changes per release, so never hardcode it). Install with `rpcs3.AppImage --installfw <abs path>`. It installs but does not exit cleanly, so run it backgrounded or with `timeout` and verify via `~/.config/rpcs3/dev_flash/vsh/etc/version.txt`, not the exit status.
3. **Game:** `bsdtar -xf img.iso` into `~/.config/rpcs3/games/<Name>/` (a decrypted image gives `PS3_DISC.SFB`, `PS3_GAME/`, `PS3_UPDATE/`; background it). Check `~/.config/rpcs3/games.yml` has `<SERIAL>: <dir>/`; append if missing. Serial and title are in `strings PS3_GAME/PARAM.SFO`.
4. **Launchers:** write `~/.local/share/applications/rpcs3.desktop` and a per-game entry with `Exec=<AppImage> <dir>/PS3_GAME/USRDIR/EBOOT.BIN` and `Icon=` an absolute path to the copied `PS3_GAME/ICON0.PNG`; it then shows in the Omarchy launcher.
5. **Pre-configure mic and controls** (see below) before handing over, so the user doesn't hit a "no microphone" block or an unusable DualShock keyboard layout.
6. **Verify boot:** `timeout 120 rpcs3.AppImage --no-gui <EBOOT.BIN>`, then grep `~/.cache/rpcs3/RPCS3.log` for `SYS: Title:`/`Serial:`, `Renderer initialized`, `Input: Pad 0:` (handler, VID/PID, class_type), `cellMicInit`, and count `^·E `/`^·F ` lines. The first boot spends minutes on `PPU: LLVM: Compiling module` lines; that's the one-time cache build, not a hang. `VM: Failed to lock sudo memory` errors come from the RLIMIT_MEMLOCK limit; usually harmless, fixable only with a root limits change, so mention it, don't act. Tell the user before the test, since a game window opens on their screen.
7. **Launch for the user** with terminal `background=true, persist_on_release=true` (shell `setsid`/`nohup` wrappers are refused).

## RPCS3 config files (edit only while RPCS3 is closed; it rewrites them on exit)
- Back up `~/.config/rpcs3/config.yml` before editing.
- **Microphone** (games like Guitar Hero refuse to start without one): set `Microphone Type: Standard` and `Microphone Devices: "<OpenAL capture name>@@@@@@@@@@@@"` (4 slots, each followed by `@@@`). Get exact capture names by enumerating OpenAL via ctypes: `libopenal.so.1`, `alcGetString(None, 0x310)` (ALC_CAPTURE_DEVICE_SPECIFIER, NUL-separated list); 0x311 gives the default.
- **Controls:** `~/.config/rpcs3/input_configs/global/Default.yml`, structure `Player 1 Input:` → `Handler: Keyboard`, `Device: Keyboard`, `Config:` (button keys + `Device Class Type`, `Vendor ID`, `Product ID`), `Buddy Device: ""`. Keys not listed keep the handler defaults (keyboard: WASD left stick, Z/X/C/V face buttons, arrows d-pad, Q/E/R/T/F/G shoulders, Return start, Space select, Backspace PS), so choose new bindings that don't collide with those, and quote digit keys (`Cross: "1"`).
- **Guitar Hero guitar emulation:** `Device Class Type: 1`, `Vendor ID: 4794` (0x12BA), `Product ID: 256` (0x0100). GH mapping: Cross=Green, Circle=Red, Square=Yellow, Triangle=Blue, L1=Orange, Up/Down=strum, Right Stick Right=whammy, Select=Star Power. A keyboard layout that works: frets `1`–`5`, strum ↑/↓, Space star power, Shift whammy, Return start. (Rock Band guitar swaps Yellow/Blue and uses product 0x0200.)
- Point the user to the GUI equivalents for later changes: Config → Pads (Evdev + class Guitar for a real guitar), Config → Audio (mic, master volume); per-track volume and lag calibration are in the game's own options.

## Stopping a running emulator
`pkill -f rpcs3.AppImage` also matches the agent's own shell command line and kills it. Use the bracket trick: `pkill -f '[A]ppRun.wrapped'` / `pgrep -af '[r]pcs3'`, then re-check.

## Legality line
Help install emulators/ports/clones and set up files the user has; don't help find or download game images. If the archive's README shows a ROM-site source, say so once, plainly, and let the user decide; don't lecture. Don't install a cracked PC release (scene crack folder, DRM bypass): say so in two sentences, offer the legal routes (emulated copy already set up, Clone Hero/YARG with fan charts), and if the user asks again, hold the line briefly without re-explaining.

## Cleanup
List what was created (archive, unzipped image, unused port folders, tools in ~/.local/bin, firmware PUP) with sizes and ask before deleting anything; never delete the user's original download unprompted.
