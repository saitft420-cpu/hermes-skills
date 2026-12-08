# Clone Hero (native Linux)

- Release: `clonehero-game/releases` → `Linux.x86_64-Standalone.tar` (~1.17 GB; not in AUR). Unpack to `~/Games/CloneHero/` → `Linux - Standalone/clonehero` (chmod +x).
- First run creates `~/.clonehero/settings.ini` (renderer OpenGLCore; logs in `~/.clonehero/Logs/`). A 25 s `timeout` run with no errors in the Session log = working.
- Songs: set `path0` under `[directories]` only. `settings.ini` also has `[custom_content_directories]` with its own `path0` — a blanket `sed s/^path0/` hits both; edit by line number. Folder used: `~/Games/CloneHero/Songs`.
- Launch via wrapper `~/.local/bin/clonehero` (desktop entry Exec points to it). Instant crash with `X Error ... X_GLXCreateContext` in `~/.config/unity3d/srylain Inc_/Clone Hero/Player.log` = NVIDIA kernel module older than userspace after a pacman update (`/proc/driver/nvidia/version` vs `pacman -Q nvidia-utils`; nvidia-smi says "Driver/library version mismatch"). Real fix is a reboot; the wrapper auto-falls back to Mesa software GL (`__GLX_VENDOR_LIBRARY_NAME=mesa LIBGL_ALWAYS_SOFTWARE=1`) until then. `-force-vulkan` doesn't help.
- Songs come from Chorus Encore (enchor.us); unzip each into its own folder, then Settings → General → Scan Songs. Keyboard: press a key on the join screen, bind frets/strum in Controls.
