# Freeing disk space ("low disk space" warnings)

## Procedure

1. **Find the real consumer, in one batch:** `df -h /`, `du -xh --max-depth=1 / | sort -rh | head`,
   `du -xh --max-depth=1 ~ | sort -rh | head -20`, then drill into the top 3-5 dirs (`~/.cache`,
   `~/Videos`, `~/.hermes`, `~/.local/share`, `~/.config`). On this machine `~` is almost all of it.
2. **Check the filesystem before promising numbers:** `findmnt -no FSTYPE,OPTIONS /` and
   `findmnt -t btrfs`. Root is btrfs with `compress=zstd` and snapper on `/@` only (`/home` has none).
   - `du` reports logical (uncompressed) size, and uv/pnpm caches are hardlinked into venvs, so a
     cleaner that says "removed 34 GiB" may free ~3 GB. Report the `df` delta (after a `sleep 15`;
     `discard=async` frees lazily), never the tool's claimed number.
   - Check `findmnt -T <dir>` on any big project dir: `sai-pms/outputs/content` is a bind mount from the
     HDD (`/dev/sdb1`), so it doesn't count against the SSD even though `du ~` lists it.
3. **Clear regenerable caches without asking** (report sizes after):
   - `uv cache prune` (heavy `uv run --with` use grows `~/.cache/uv` to tens of GB).
   - `mise prune --dry-run` then `mise prune -y`: removes old cursor-agent/codex/copilot/node versions
     not pinned by `/etc/mise/conf.d/omarchy-tools.toml`.
   - `npm cache clean --force`.
4. **Ask before touching anything that holds work** (Sai's rule: never delete his data unasked):
   - `~/.cache/hyperframes/history/<uuid>/` = HyperFrames Studio version history (blobs + log.jsonl);
     `project.json` `dir` names the project. It reaches 5-8 GB per video project. Deleting it loses
     Studio restore points, not the project. Map size→project with a loop over `project.json` and flag
     entries whose `dir` no longer exists (safe orphans).
   - `~/Videos/*` render mirrors and portfolio work: offer "delete if the original exists on the HDD"
     or "move to `/mnt/data`" (HDD has lots of free space; it's unsafe only for heavy render writes).
   - Hugging Face / rembg / TTS model caches: keep unless asked (re-download is slow).
5. **Root-only items go to the user as commands:** `paccache -rk1` and `snapper list`, run by Sai
   with root (pacman cache is often ~9 GB). Or batch them in one pkexec script per SKILL.md.
   - Size the pacman win first without root: `paccache -dk1` (dry run) prints candidates and GiB saved.
   - Leftover `download-*` dirs in the pacman cache are interrupted downloads; Sai can clear them
     when no pacman is running.
   - Reading `snapper list`: snapshots exist only for `/@` (root is ~26 GB), so they pin a few GB at
     most and are never the main problem. Suggest removing the oldest ones (`snapper delete <range>`)
     and keeping the newest two as boot rollback points; snapper's `number` cleanup caps them later.
   - When Sai pastes a root command back or types its name, he wants it run: say in one line that it
     needs his password in his own terminal (Super+Enter) and ask for the output. When he replies
     "done" without output, verify what you can unprivileged (`df -h /`, `ls /var/cache/pacman/pkg | wc -l`)
     and only ask for output that can't be read without root (`snapper list`).
6. **Report** as a table: item, size, done/needs-OK/needs-root, and the before→after free space.

## Duplicates and "older versions" requests

A blanket "delete all duplicates / older versions" still needs care, because on this machine some
old versions exist in only one place:

- Hash duplicates by content (size → head/tail hash → full sha256, files ≥1 MB) and skip repeats of the
  same `(st_dev, st_ino)`: bind mounts (`outputs/content` and `/mnt/data/sai-pms/outputs/content`) and
  hardlinks otherwise show up as false duplicates. Scanning `/mnt/data` too takes many minutes; run it
  as a background job with notify, not a foreground call.
- Video project `renders/` folders never overwrite (each pass gets `-vN`), and their `README.md` marks
  which file is the **current deliverable**. Read it before choosing what is "older"; keep the current
  deliverable plus its full-quality master.
- `~/Videos/wod-v5-mirror/.../renders/` holds v5+ renders that were never copied back to the HDD
  (that README says so). They are not duplicates; removing old ones there is permanent loss, so list
  them for Sai's OK, or move them to `/mnt/data` instead.
- `rocket-clicks-portfolio` keeps old passes in folders named `superseded*` / `_superseded` /
  `rejected` / `_rejected` (~3 GB total). These are explicit older versions and the easiest win.
- Only free space on the SSD counts; clearing old versions on the HDD (`/mnt/data`, 750+ GB free)
  does nothing for the warning.

## Pitfalls

- **Check that the HDD is mounted before anything else** (`findmnt /mnt/data`). If
  `systemd-fsck@…eb2e60f5…` failed at boot, `/mnt/data` and the `outputs/content` bind are empty dirs on
  the SSD. The HyperFrames history loop then flags every HDD project as ORPHAN, and those flags are
  false: never delete history on that basis. Fix: read-only pkexec diag (`smartctl -H -A /dev/sdb`,
  `e2fsck -fn /dev/sdb1`), then a guarded repair script (by-uuid→sdb1 guard, not-mounted guard,
  `e2fsck -fy`, a second `-fn` verify, `mount /mnt/data` + the bind target, list `lost+found`).
- To name the damaged inode's path when bitmaps are bad, use `debugfs -c -R "ncheck <ino>"`. Plain
  `debugfs` fails with "Block bitmap checksum does not match", which wastes a password prompt.
- Moving `~/Videos/*` to `/mnt/data/Videos/` (user-owned, no root): `rsync -aHX` in the background.
  Verify with a `rsync -an --delete` dry run plus file counts, then have Sai delete the SSD copy and leave a
  symlink at the old path, because the trees hold absolute symlinks.

- Sai's approvals config denies `rm -rf`. Don't route around it with `find -delete`, `shutil.rmtree`
  or similar; the rule means deletions of folders go through him. Use the tool's own cleaner
  (`uv cache prune`, `mise prune`, `npm cache clean`) or give him the exact paths to delete.
- Don't batch a deny-ruled command with safe cleaners in one terminal call; the whole call is
  refused and the safe steps don't run either.
- Hermes auto-prune of `state.db` is never the fix when the warning says the session DB is ~0 MB.
