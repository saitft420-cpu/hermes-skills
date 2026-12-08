# RPCS3 recipes (verified on v0.0.43 AppImage)

## Install
- Get the AppImage URL from `https://api.github.com/repos/RPCS3/rpcs3-binaries-linux/releases/latest` and save it to `~/Applications/rpcs3.AppImage` with `chmod +x`.
- Config lives in `~/.config/rpcs3/`. The log is `~/.cache/rpcs3/RPCS3.log`.

## Firmware (official Sony server)
- Read `http://fus01.ps3.update.playstation.net/update/ps3/list/us/ps3-updatelist.txt`. The `CDN=` line ending in `PS3UPDAT.PUP` is the full firmware (~200 MB).
- Install it with `rpcs3.AppImage --installfw <PUP>`. It may not exit on its own, so run it in the background or with a timeout.
- Verify by reading `~/.config/rpcs3/dev_flash/vsh/etc/version.txt`.

## Disc game from a decrypted ISO
- Extract it with `bsdtar -xf <iso>` into `~/.config/rpcs3/games/<Name>/`. That gives `PS3_DISC.SFB`, `PS3_GAME/` and `PS3_UPDATE`. A 7 GB disc takes about 5 minutes, so run it in the background.
- The serial is in `strings PS3_GAME/PARAM.SFO`. Make sure `games.yml` has `SERIAL: /path/to/<Name>/`.
- Boot target: `PS3_GAME/USRDIR/EBOOT.BIN`.

## Microphone (games that refuse to start without a mic: Guitar Hero, Rock Band, SingStar)
- The default is `Microphone Type: "Null"`. In the `config.yml` Audio section, set:
  ```
  Microphone Type: Standard
  Microphone Devices: "<OpenAL capture name>@@@@@@@@@@@@"
  ```
- Get the exact OpenAL capture names with ctypes on `libopenal.so.1`: call `alcGetString(None, 0x310)` (a NUL-separated list); `0x311` gives the default device. Use the `... Mono`/`Analog Stereo` source name, not a `Monitor of` entry.
- Verify with the log line `cellMic: cellMicInit()` and the `"Microphone Input"` thread.

## Keyboard as a Guitar Hero guitar (no input_configs existed yet)
Write this to `~/.config/rpcs3/input_configs/global/Default.yml`. Keys you leave out keep the keyboard defaults, so pick fret keys that don't collide with those defaults. WASD, QERTFG, ZXCV, the arrows, Return, Space and Backspace are already taken; number keys are free.
```yaml
Player 1 Input:
  Handler: Keyboard
  Device: Keyboard
  Config:
    Start: Return
    Select: Space          # star power
    PS Button: Backspace
    Cross: "1"             # green
    Circle: "2"            # red
    Square: "3"            # yellow (GH; Rock Band swaps yellow/blue)
    Triangle: "4"          # blue
    L1: "5"                # orange
    Up: Up                 # strum up
    Down: Down             # strum down
    Left: Left
    Right: Right
    Right Stick Right: Shift   # whammy
    Device Class Type: 1   # CELL_PAD_PCLASS_TYPE_GUITAR
    Vendor ID: 4794        # 0x12BA
    Product ID: 256        # 0x0100 RedOctane GH guitar (Rock Band guitar = 512)
  Buddy Device: ""
```
- Verify with the log line `Pad 0: device='Keyboard', handler=Keyboard, VID=0x12ba, PID=0x100, class_type=0x1`.
- For a real guitar, use `Handler: Evdev` with the device name and keep the class/VID/PID.
- The schema source is `rpcs3/Emu/Io/pad_config.h`; the per-product button labels are in `rpcs3qt/pad_settings_dialog.cpp`.

## Log noise vs real problems
- `Failed to lock sudo memory ... increase your system limits` / `RLIMIT_MEMLOCK` are usually harmless. If stutter or crashes show up, the fix is raising memlock in `/etc/security/limits.d/`. That needs root, so ask the user first.
- `bootflag.dat CELL_ENOENT` and `cellMic TODO` lines are benign.
