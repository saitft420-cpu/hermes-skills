# Android-only apps on Linux (BlueStacks requests)

BlueStacks is Windows/macOS only. Order of options to present:

1. **Web version or phone** — check if the service has a web app first (search `<app> web version`). Zero system changes.
2. **Waydroid** — Android in an LXC container. Heavy: needs kernel binder and ~3 GB.
3. Windows VM + BlueStacks — slow (nested virt), poor on NVIDIA; last resort.

## Waydroid prerequisite checks

- `pacman -Q waydroid` (may already be installed).
- Binder in the running kernel: `zgrep ANDROID_BINDER /proc/config.gz`. `linux-omarchy` has none. `linux-zen` provides only `CONFIG_ANDROID_BINDER_IPC_RUST` (Rust binder) — Waydroid on it has oopsed in `rust_binder_open` (NULL deref), killing Android's servicemanager. Treat a Rust-only binder kernel as high-risk and say so before the user commits to a kernel install/reboot; prefer a kernel with the C `CONFIG_ANDROID_BINDER_IPC=y`.
- GPU: NVIDIA has no Waydroid HW acceleration — add `ro.hardware.gralloc=default` and `ro.hardware.egl=swiftshader` to `/var/lib/waydroid/waydroid_base.prop` after init.
- `waydroid init` itself needs binder loaded, so it can't run until booted into the binder-capable kernel.

## Diagnosing a failed start

`waydroid status` showing `Session: RUNNING / Container: STOPPED` plus `[gbinder] ERROR: Can't open /dev/anbox-binder: No such process` means Android never came up — check `journalctl -k -b | grep -E 'BUG|Oops|binder'` for a kernel crash before touching config.

## Cleanup (full removal)

`waydroid session stop`; `systemctl disable --now waydroid-container`; `rm -rf /var/lib/waydroid ~/.local/share/waydroid` (confirm nothing under `/var/lib/waydroid` is mounted first). Remove the waydroid package only if the task installed it.
