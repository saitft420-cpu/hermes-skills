# Installing desktop apps on Omarchy (replacing web apps, vendor downloads, defaults)

## Vendor package in ~/Downloads
- Users often download a `.rpm` (Fedora/RHEL) or `.deb` (Debian) from the vendor site. Neither installs on Arch. Check the AUR for the matching package (`yay -Si <name>-desktop`). The PKGBUILD usually repackages the same vendor `.deb` from the vendor CDN with checksums, so compare the version to the one in Downloads and tell the user it matches. Once it's installed, say the download can be deleted.

## "Download this app" from a vendor page
- A request to download is not a request to install. Save the Linux build to `~/Downloads`, verify it, `chmod +x` an AppImage, then offer the AUR install as the follow-up (launcher entry, updates through yay, one password prompt). Install only once the user says so.
- Probe first, in one batch: `uname -m`, `pacman -Q <name>`, `yay -Ss <name>`. AUR names vary (`<name>-appimage`, `<name>-bin`, `<name>-desktop`); pick the one whose version matches the vendor's current release, since a stale sibling package can be many versions behind.
- Download pages are often JS apps, so `curl` of the HTML shows no file links. Pull the script bundles the page references (`grep -oE '/_nuxt/[A-Za-z0-9_.-]+\.js'`, or whatever bundle path the page uses) and grep them for `appimage|\.dmg|latest-linux` to get the CDN base URL and the filename template.
- Electron apps built with electron-builder publish `<cdn-base>/latest-linux.yml`: current version, exact filenames for AppImage/deb/rpm, sizes, and a base64 SHA-512 per file. Fetch that instead of guessing a version. Verify the download with `openssl dgst -sha512 -binary <file> | base64 -w0` and compare to the manifest; `sha512sum` prints hex and will not match.
- `./<App>.AppImage --appimage-version` confirms the AppImage runtime executes on this machine without opening a window. It does not prove the app launches, so say which of the two was checked.

## Build as user, install as root
- `yay -S` needs sudo, and the agent can't answer the sudo prompt. Instead: `cd <scratch> && yay -G <pkg> && cd <pkg>`, read the PKGBUILD, build with makepkg, then `pkexec pacman -U --noconfirm /ABSOLUTE/path/<pkg>.pkg.tar.zst`.
- Read the PKGBUILD before building: confirm `source` points at the vendor's own CDN and the version is the one you expect. Note its `depends` and compare against `pacman -Q`.
- Choosing the makepkg flags: `makepkg -s --noconfirm` only works when every dependency is already installed, because `-s` installs missing ones through sudo. When a runtime dependency is missing (common: `fuse2` for `-appimage` packages), build with `makepkg -d --noconfirm` and let `pacman -U` in the pkexec step pull the missing repo packages in the same transaction. `-d` only skips the check, so missing *makedepends* still break the build: install those first in a pkexec step.
- Run makepkg with `env PATH=/usr/bin:/usr/sbin:/bin` for the same reason the root script sets PATH.
- If the vendor file is already in `~/Downloads`, copy it into the build dir under the exact local name from the PKGBUILD `source` line (the part before `::`). makepkg then prints "Found" and validates it against the PKGBUILD checksum instead of downloading it a second time, which also proves the file in Downloads is the one the AUR package ships.
- Always pass pkexec an absolute path. pkexec changes the working directory, so a relative path fails with "could not find or read package".
- End the root script with checks that show the app is wired up: `pacman -Q <pkg> <new deps>`, `ls -l /usr/bin/<name>` and `grep -E '^(Exec|Icon|Name)=' /usr/share/applications/<name>.desktop`.
- Launch check for a GUI app: start it detached with the `Exec` line from its .desktop file, `(setsid <exec line> > <scratch>/<name>-run.log 2>&1 &)`, wait about 10s, then filter `hyprctl clients -j` for its class. The window opens on whatever workspace is focused, which can be a special/scratchpad one, so tell the user it is open and where. Chromium GPU warnings in the run log are noise if the window exists.
- Because it's installed as a normal AUR package, `yay -Sua` / `omarchy update` will keep it updated.
- In the final report list: how to open it, how it updates, any extra package that came in as a dependency, and that the copy in `~/Downloads` can be deleted.

## File conflicts with an unrelated package
- A same-named repo package can own the binary path. Example: `slack` (a kernel timer-slack CLI) owns `/usr/bin/slack`, which blocks `slack-desktop`. Run `pacman -Qi <pkg>` and check Description, Required By and Install Reason. If it's unrelated, nothing requires it, and it was explicitly installed (probably by mistake), remove it together with its `-debug` companion and do the install in the same pkexec call: `pkexec sh -c 'pacman -Rns --noconfirm A A-debug && pacman -U --noconfirm /abs/pkg'`. Tell the user what it was.

## Omarchy web app launchers
- Web apps are `~/.local/share/applications/<Name>.desktop` files with `Exec=omarchy-launch-webapp ...`. Remove one with `omarchy webapp remove <Name>` (no root needed), then check the .desktop file is gone. Leave any packaged icon alone.

## Default browser
- Use `omarchy default browser <chromium|chrome|brave|edge|firefox|zen>`, not raw xdg-settings. It sets xdg-settings plus the http/https/text/html handlers. Verify with `xdg-settings get default-web-browser` and `xdg-mime query default x-scheme-handler/https`. Apps that are already running may keep the old browser until they restart.
