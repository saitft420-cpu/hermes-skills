# RPCS3 (PS3) headless setup

- AppImage: `RPCS3/rpcs3-binaries-linux` latest release → `~/Applications/rpcs3.AppImage` (runs with fuse3 only). Config root `~/.config/rpcs3/`, log `~/.cache/rpcs3/RPCS3.log`.
- Firmware (official): read `http://fus01.ps3.update.playstation.net/update/ps3/list/us/ps3-updatelist.txt`, take the `PS3UPDAT.PUP` CDN URL, then `rpcs3.AppImage --installfw PS3UPDAT.PUP`. The command may not exit by itself; run it in background and check `~/.config/rpcs3/dev_flash/vsh/etc/version.txt`.
- Disc games: decrypted PS3 ISO → `bsdtar -xf game.iso` into `~/.config/rpcs3/games/<Name>/` (needs PS3_GAME/ + PS3_DISC.SFB); register `SERIAL: /path/` in `games.yml`. Boot target `PS3_GAME/USRDIR/EBOOT.BIN`. Serial is in `PS3_GAME/PARAM.SFO` (`strings | grep ^BL`).
- Microphone (games that refuse to start without a mic): `config.yml` Audio section defaults to `Microphone Type: "Null"`. Set `Microphone Type: Standard` and `Microphone Devices: "<OpenAL capture name>@@@@@@@@@@@@"`. List OpenAL capture names via ctypes on `libopenal.so.1` with `alcGetString(None, 0x310)` (NUL-separated list, double-NUL end); default device is 0x311. Verify log shows `cellMic: cellMicInit()` and a "Microphone Input" thread.
- Pads: no `input_configs/` exists until saved → RPCS3 adds a default keyboard pad. Write `input_configs/global/Default.yml`:
  ```yaml
  Player 1 Input:
    Handler: Keyboard
    Device: Keyboard
    Config:
      Cross: "1"            # only override keys you change; rest keep keyboard defaults
      Device Class Type: 1  # 0 std, 1 guitar, 2 drum
      Vendor ID: 4794       # 0x12BA
      Product ID: 256       # 0x0100 RedOctane GH guitar; 0x0200 Rock Band guitar
    Buddy Device: ""
  ```
  GH guitar mapping: Cross=Green, Circle=Red, Square=Yellow, Triangle=Blue, L1=Orange, Up/Down=strum, Right Stick Right=whammy, Select=star power. Rock Band swaps Square=Blue/Triangle=Yellow. Keyboard defaults use WASD/QETRGF/ZXCV/arrows/Return/Space/Backspace — put frets on number keys to avoid clashes. Verify log line `Pad 0: ... VID=0x12ba, PID=0x100, class_type=0x1`.
- `VM: Failed to lock sudo memory` / RLIMIT_MEMLOCK errors are benign unless stutter/crash; the fix needs root (raise memlock in limits.conf) — ask first.
- Ryzen 5 2600 is low-end for RPCS3: suggest resolution scale 100% if stutter.
