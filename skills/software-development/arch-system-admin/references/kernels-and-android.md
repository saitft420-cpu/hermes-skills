# Kernels and Android apps on Omarchy

## Adding a second kernel (e.g. linux-zen)
- Omarchy ships `linux-omarchy`, Limine, and `limine-mkinitcpio-hook` (UKIs; kernel cmdline in
  `/etc/default/limine`). Running `pacman -S --needed --noconfirm linux-zen linux-zen-headers` is all it takes.
  The hooks automatically rebuild DKMS modules (`nvidia-open-dkms`), build
  `/boot/EFI/Linux/omarchy_linux-zen.efi`, and add a `//linux-zen` entry under `/+Omarchy` in
  `/boot/limine.conf`. No manual bootloader edits are needed.
- `/boot` is root-only, so do these checks inside the pkexec script.
- Verify: `ls /usr/lib/modules/` lists the new version, and `/usr/lib/modules/<ver>/updates/dkms/`
  contains the nvidia modules.
- The default stays `linux-omarchy`. The user picks Omarchy → linux-zen in the Limine menu at boot.

## Checking a kernel feature
- Running kernel: `zgrep CONFIG_X /proc/config.gz`.
- Installed but not booted: `grep CONFIG_X /usr/lib/modules/<ver>/build/.config` and
  `grep <name> /usr/lib/modules/<ver>/modules.builtin`.
- Binder: check both `CONFIG_ANDROID_BINDER_IPC` and `CONFIG_ANDROID_BINDER_IPC_RUST`. linux-zen
  only enables the Rust one (built-in `rust_binder`). linux-omarchy has neither.

## Android apps (BlueStacks is Windows/macOS only)
- On Linux, use Waydroid. It needs binder in the *running* kernel, and `waydroid init` itself fails
  without it. Initialize only after rebooting into a kernel that has binder.
- There is no NVIDIA GPU acceleration. Append `ro.hardware.gralloc=default` and
  `ro.hardware.egl=swiftshader` to `/var/lib/waydroid/waydroid_base.prop` after init.
- Setup order: `waydroid init -s GAPPS -f`, set the props, `systemctl enable --now waydroid-container`,
  then start the session as the user: `waydroid session start & waydroid show-full-ui`.
- Play Store: get the Android ID via `sudo waydroid shell`, then register it at
  google.com/android/uncertified.
