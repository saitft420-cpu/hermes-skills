# Disk I/O stalls and desktop freezes

Use when the machine freezes while a monitor shows high disk I/O (or "Struggling / Disk I/O leading"). A gauge at 100% with only ~1 MB/s throughput means **latency**, not volume: diagnose per-request latency, not MB/s.

## 1. Measure (no root needed)

- Pressure: `cat /proc/pressure/{io,memory,cpu}`. io `full avg300` above ~5% means tasks are fully stalled on disk; that is the freeze. Memory PSI near 0 rules out swap thrashing (Omarchy uses zram, swappiness 150).
- Latency per device: sample `/proc/diskstats` twice ~15 s apart (fields after the name: reads, _, _, read_ms, writes, _, _, write_ms, inflight, io_ticks). `write_ms/writes` > ~2 ms on a SATA SSD or > ~10 ms on the `dm-*` (LUKS) device is pathological. Compare `sda` vs `dm-0`: a large gap = time lost above the disk (btrfs CoW/fsync, dm-crypt).
- Who writes: diff `/proc/<pid>/io` `write_bytes` over the same window (no iotop/strace needed); then `ls -l /proc/<pid>/fd | grep -E '\.(db|wal|log)'` to find the files.
- Kernel errors: `journalctl -k -b | grep -iE 'ata[0-9]|I/O error|hard resetting|blocked for more|hung_task'`.

## 2. Common causes and fixes

| Finding | Cause | Fix |
|---|---|---|
| `/sys/block/dm-0/queue/discard_max_bytes` = 0 while `sda`'s is non-zero; no `discard` in `findmnt -no OPTIONS /` | LUKS blocks TRIM, so the SSD never learns which blocks are free; budget DRAM-less SSDs then garbage-collect during writes and stall | Allow discards at boot (below), `systemctl enable --now fstrim.timer`, reboot, then `sudo fstrim -av` once |
| `fstrim.timer` disabled | No periodic TRIM | enable it (above) |
| SQLite DB on btrfs with thousands of extents (`filefrag file.db`) | btrfs CoW rewrites every page write to a new location | Rewrite it as NOCOW: `chattr +C` the dir, `touch new; chattr +C new; cat db > new`, checkpoint WAL first, keep the old file as backup. `+C` only takes effect on empty files, so copying into a +C file is the only way |
| `ata<N>: hard resetting link`, `PHYRdyChg`, link limited to 1.5 Gbps, but SMART shows 0 reallocated/pending and 0 UDMA_CRC | Loose SATA data/power cable or port, not a dying disk | Tell the user to reseat/replace cables with power off; anything on that mount freezes ~4 s per reset |
| The same link resets on two or more disks on different ports, each under heavy load | A shared cause: a SATA power splitter/Molex adapter or PSU rail feeding both, or the SATA controller. Two disks rarely fail together | Ask whether they share a power lead and move one to its own PSU cable. Until fixed, keep sustained writes (renders, big copies) on the system disk and use the flaky disks for storage only |

Read SMART with `smartctl -H -A /dev/sdX` inside the pkexec script (needs root).

## 3. LUKS allow-discards on Omarchy (Limine)

- Check which unlock hook the initramfs uses: `/etc/mkinitcpio.conf.d/00-omarchy-hooks.conf` sets the real HOOKS (the line in `/etc/mkinitcpio.conf` is overridden). Busybox `encrypt` hook + `cryptdevice=` on non-Apple machines.
- `encrypt` syntax: `cryptdevice=PARTUUID=<id>:root:allow-discards`. (`sd-encrypt` would instead need `rd.luks.options=discard`.)
- The source of the kernel cmdline is `/etc/default/limine` (`KERNEL_CMDLINE[default]+=`), plus drop-ins in `/etc/limine-entry-tool.d/`. Never edit `/boot/limine.conf` by hand.
- In the pkexec script: back up `/etc/default/limine` and `/boot/limine.conf`, `sed` the cryptdevice field, `grep` that the edit landed (restore the backup and exit if not), run `limine-update`, then `grep -c allow-discards /boot/limine.conf`. Only the main entry changes; snapshot entries keep their old cmdline, which is fine.
- Tell the user the tradeoff: discards reveal which blocks are free on the encrypted disk, but not their contents.

## 4. Getting data off a disk that dropped off the bus

Signs: `ata<N>: ... connection status changed` / `DevExch`, then `SATA link down`, the disk re-attaches under a new name (`sdc` → `sdd`), and every path under its mounts returns `Input/output error`. `findmnt <path>` still shows the OLD device with `emergency_ro,shutdown`: mounts and bind mounts do not follow a re-enumerated disk, so nothing on them is readable until they are remounted.

1. **Stop every writer first** (renders, builds, syncs). A retry hammers a link that is resetting.
2. **The user runs one root script** (`sudo bash ~/<task>.sh`; write it with `set -e`, a backup of `/etc/fstab` via `cp -n`, and a `findmnt` check at the end): `umount -l` the stale bind and mount, then mount the source **read-only with no journal replay**: `mount -o ro,noload /dev/disk/by-uuid/<uuid> <mnt>`. A plain mount (or fsck) would write to the flaky disk. Point the bind at the new home and comment out the bad disk's fstab line so it is not mounted writable at boot.
3. **Check the DESTINATION's health before copying onto it:** `journalctl -k | grep <dest-dev>` must show no `EXT4-fs error`. Then copy (`rsync -aHAX`, in the background with a log).
4. **Verify the copy by content, not by rsync's exit code.** rsync can exit 0 with an empty error log while the destination filesystem silently writes 0-byte files (ext4 `bad block bitmap checksum` / `Delayed block allocation failed ... Data will be lost` on the destination). Compare `find . -type f -printf '%s %p\n' | sort -k2` lists from both sides and count mismatches and 0-byte files, then `rsync -nrc` (checksum dry run) on the project that matters. Re-read a suspect source file twice with `md5sum` to tell a flaky source from a bad destination.
5. **If the destination shows ext4 errors, stop writing to it:** with corrupt free-space bitmaps new writes can land on blocks already in use and damage existing data. It needs `umount` + `e2fsck -f -n` (dry) then `e2fsck -f -y` before any re-copy; the source stays mounted read-only meanwhile.
   - Put it in one user-run script: unmount the bind and the disk (print `fuser -vm` and exit if busy; `cd ~` your own shells first), `smartctl -H -A` (PASSED with 0 reallocated / pending / UDMA_CRC = filesystem damage, not hardware), the dry run, the repair, a second dry run that must exit 0, remount, and `chown` the logs to the user. e2fsck takes minutes: if the user reports done while `pgrep e2fsck` still shows it, wait and re-read the log tail (`repair exit` and `re-check exit` lines) before trusting it.
6. **Re-copy with checksums** from the read-only source (`rsync -aHAXc --itemize-changes`; `>fcs` lines are the files it repaired), re-run step 4's list diff (must be empty, equal 0-byte counts), then resume the job. Tell the user that data already on the repaired disk before the copy has no second copy to check against, so they should spot-check anything important there.

## 5. Hermes's own database (`~/.hermes/state.db`)

Hermes's gateway, desktop app and every `hermes chat -q` worker write to it, and `~/.hermes/logs/errors.log` lines like `read pool at capacity ... slow storage` confirm it is stalling. The agent cannot fix it from inside Hermes: the DB is open in the agent's own process tree, and the terminal tool refuses any command or script that mentions stopping/restarting `hermes-gateway`. Write the NOCOW rewrite as a script the user runs from a normal terminal after closing Hermes Desktop. The script should stop the gateway, refuse if any `/proc/*/fd` still points at the DB, `pragma wal_checkpoint(TRUNCATE)` + `quick_check`, copy into a `+C` file, `cmp`, `chmod --reference`, swap with the original kept as a backup, then start the gateway. Test it first on a throwaway SQLite DB under the scratch dir using an env override for the DB directory and a flag to skip the systemctl lines.
