# Relocating a folder to another disk (free the SSD, keep every path working)

For "move project X to my hard drive", "put my data on the other disk", "send new files there from now on".
For a disk that just dropped out or went read-only and the data must come off it, see section 7 first.

## 1. Size it up before copying anything (one batched, read-only call)

```
du -sh <dir>/* <dir>/.[!.]* | sort -rh | head      # where the bytes actually are
git -C <repo> ls-files <subdir> | wc -l              # is the heavy part tracked by git?
lsblk -dno ROTA /dev/sdX                             # 1 = spinning disk
find <dir> -type l ...; grep -rIlE 'parents\[[3-9]\]|(\.\./){4,}' <heavy-subdir>   # code that walks up to the repo root
# who is working in there right now:
for p in /proc/[0-9]*; do c=$(readlink $p/cwd 2>/dev/null) || continue; case "$c" in <dir>|<dir>/*) echo "${p#/proc/} $c";; esac; done
```

- **Offer the split, not just the whole move.** One subfolder usually holds most of the bytes (renders,
  media, caches). On a spinning disk git, installs and builds get slower, so say that and offer "move only
  the heavy folder, keep the rest on the SSD". Pick the heaviest folder that git does not track, so tracked
  files never change type.
- **Check for live work first.** Another agent session or a render with its cwd inside the folder keeps
  writing to the old inode after a rename, while absolute paths go to the new place, so its output splits
  between two trees. Copying is safe while it runs; the switch is not.

## 2. Copy now, switch later

- `rsync -aHAX <src>/ <dst>/` reads only, so start it at once even if the folder is busy. Tens of GB to a
  hard disk runs past the foreground limit: give it a long timeout so it becomes a tracked background job,
  and answer "is it still going?" with `du -sh <dst>` against the source size.
- Mirror the layout on the target (`/mnt/data/<project>/<same/sub/path>`), so the origin of each folder is
  obvious later.
- "Move everything from disk A to disk B": put the top-level folders and their sizes in the first reply, and
  ask which ones belong on B, before or alongside starting the copy. Users often narrow it to one folder.
- If the user narrows the plan after a full copy, `mv` the wanted subfolder into place on the target (same
  filesystem, instant) and remove the rest of that fresh duplicate. A stale second copy of a repo, with its
  `.git` and `.env`, is clutter and a leak risk. Confirm the originals exist before removing it.
- If the copy was stopped partway, keep the partial target of the wanted folder and re-run the same rsync on
  it. rsync skips files that already match, so the copy picks up where it stopped. Remove only the unwanted
  partial folders.
- Run removal of old target folders and the new rsync in sequence (one call, `&&`), never as parallel tool
  calls. If they run in parallel, the `rm -rf` can delete what the new rsync is writing.
- Copy jobs wrapped as `rsync ...; echo exit=$? >> log` notify "exit 0" even after you kill them, because
  the `echo` succeeded. Read the `exit=` line in the log (20 = killed) before calling a copy complete.
- **rsync exit 0 does not prove the copy.** It checks the bytes it sent, not what the destination
  filesystem stored. Always compare size+path lists of both trees afterwards and read
  `journalctl -k` for errors on the destination device during the copy window (recipe:
  `linux-system-changes` → `references/disk-io-freezes.md` §4).

## 3. Bind mount, not symlink

Mount the target folder back at the original path:

```
<dst> <src> none bind,nofail,x-systemd.requires-mounts-for=<disk mountpoint> 0 0
```

- **Moving between two data disks:** an existing bind mount whose source is on the old disk must be
  repointed in the same switch. Grep `/etc/fstab` for the old mountpoint and update both the bind source and
  `x-systemd.requires-mounts-for=`, then `umount` and remount the bind target. Otherwise the project path
  keeps serving the old disk's copy, and deleting that copy empties the folder.
- A symlinked directory changes the physical path, so scripts that resolve their own location and walk up
  to the repo root land on the other disk and break. A symlink over a path that holds tracked files also
  shows them to git as deleted. A bind mount keeps the path, `..`, and git's view of the folder unchanged.
- `chattr +i` the empty mountpoint directory before mounting. If the disk is ever missing, writes fail
  loudly instead of landing on the SSD and getting hidden under the mount later.
- **Git stops at mount boundaries.** From inside the bind mount `git` reports "not a git repository
  (Stopping at filesystem boundary)". Set `GIT_DISCOVERY_ACROSS_FILESYSTEM=1`: an `export` in `~/.bashrc`
  above the non-interactive `return`, plus `~/.config/environment.d/<name>.conf` for services and apps
  (those pick it up on restart or next login). Test with `git rev-parse --show-toplevel` from a deep
  folder in a fresh `bash -lic`. Tell the user this was added.

## 4. The switch script (root, one pkexec)

Keep it on the target disk, not in scratch: scratch is pruned after a day and the switch may wait longer.
Order inside the script:

1. Preconditions: target disk mounted, source is a real directory and not already a mountpoint, backup name free.
2. `busy` check: any process with cwd under the source, or an open file there
   (`find /proc/[0-9]*/fd -lname "$SRC/*"`). If busy, print who and exit without changing anything.
3. Final sync that deletes nothing outright:
   `rsync -aHAX --delete --backup --backup-dir=<disk>/<project>/replaced-by-sync-<stamp> "$SRC/" "$DST/"`.
   Files changed or removed since the first copy are moved aside, and the copy still ends as an exact mirror
   (without `--delete`, files the build removed on purpose would come back).
4. Checksum compare: `rsync -aHAXnc --delete --itemize-changes` must print nothing. This is the evidence for
   deleting the original later.
5. `busy` check again, then `mv "$SRC" "$SRC.ssd-backup-<date>"`, `mkdir`, `chown`, `chattr +i`, fstab backup
   and line, `systemctl daemon-reload`, `mount "$SRC"`.
6. Print `mountpoint`, `findmnt`, a listing, `findmnt --verify`, `df -h`.

- Run the script unprivileged once while the folder is busy. It must stop at the busy check with nothing
  changed, which proves the guard and the syntax without a password prompt.
- Give the pkexec call a timeout above the foreground cap so it runs as a tracked background job. A
  foreground timeout that kills the script between the rename and the mount leaves the folder empty.
- **Never delete the original in the switch.** Rename it to a dated backup and leave it, and the moved-aside
  folder, until the user has checked the new setup and says to delete. Disk space is only reported as
  freed after that.

## 5. Waiting for a running job to end

- `tail --pid=<pid> -f /dev/null; echo done` as a background job with notify gives one notification when the
  session or build exits. Then re-run the unprivileged busy check and start the switch; the password
  dialog needs the user at the machine, so say that when setting up the wait.
- Don't wait with `while pgrep -f '<pattern>'`: the loop's own command line contains the pattern and it
  never ends.
- In `/proc` scans under `set -e`, write `c=$(readlink "$p/cwd" 2>/dev/null) || continue`. A bare assignment
  fails on the first unreadable process and the script exits with an empty result that looks like "nothing
  is running".

## 6. Verify after the switch, then report

- A test file written at the original path appears under the disk's own path.
- File counts match between the mount and the backup; the newest files from the last build are present.
- `git status` entry count changed only by the new backup folder; git resolves the repo from inside the mount.
- Report: what moved and what stayed (and why the tracked part stayed), the backup and moved-aside paths with
  sizes, the fstab and env changes, and the one real-use test for the user (open the heaviest project and
  render or preview from the moved folder, where the slower disk would show).

## 7. Evacuating a disk that dropped out (EIO, emergency_ro)

The full recipe (stale-mount diagnosis, `ro,noload` remount script, verifying the copy by file list, fsck of
a damaged destination, checksum re-copy) lives in `linux-system-changes` → `references/disk-io-freezes.md` §4.
What changes here: the bind line is repointed to the new disk in the same user-run script (section 3's
rule), the bad disk's own fstab line is commented out rather than removed, and the project path keeps
working from the moment that script runs. Don't relaunch the job that hit the EIO until the copy is verified.
