# Disks: locked/encrypted drives, wiping, formatting, mounting

For "I can't use my drive", "it says encrypted", "wipe/format this disk", "make the drive show up".

## 1. Diagnose without root (one batched call)

```
lsblk -o NAME,SIZE,TYPE,FSTYPE,FSVER,LABEL,UUID,MOUNTPOINTS,TRAN,MODEL,RM,RO
udisksctl status; udisksctl info -b /dev/sdXN
grep -v '^#' /etc/fstab; ls -la /dev/mapper/
pacman -Q cryptsetup dislocker ntfs-3g udisks2
efibootmgr          # is a Windows Boot Manager entry still there?
```

- `FSTYPE` names the lock: `crypto_LUKS` (Linux; the mapped child under it is the Omarchy root and is fine),
  `BitLocker` (Windows). A BitLocker label has the form `<PC name> <letter>: <date encrypted>`, which tells
  the user which Windows install and which account era the key belongs to.
- Grep the journal narrowly (`bitlk|bitlocker|udisks.*(fail|error)|I/O error`). Patterns like `sd[a-z]` or
  `cryptsetup` match the boot banner of every boot and bury the answer.
- Say first whether the Linux system disk is healthy, so the user knows their working system is not at risk.
- "Do I have a second SSD / the other one is N GB": add `ROTA` to lsblk (0 = SSD) and map each disk to its role
  (Linux root, data mount, unused Windows). Marketing sizes differ from lsblk (256 GB shows as 238.5G, 240 GB
  as 223.6G); when the size the user names is the system disk, say so plainly and point at the disk that is
  actually idle.

## 2. Root read-only check: how is it locked, is the disk healthy

One pkexec script (pattern in SKILL.md step 3), changes nothing, prints no keys:

```
cryptsetup bitlkDump /dev/sdXN        # per BitLocker partition
smartctl -H -A /dev/sdX | grep -iE 'overall-health|Reallocated_Sector|Current_Pending|Offline_Uncorrectable|Power_On_Hours|UDMA_CRC'
```

Read the `Keyslots` section. The protectors decide which options exist:

| Protection line | Meaning | Can Linux unlock? |
|---|---|---|
| `recovery passphrase` | 48-digit recovery key | Yes, with the key |
| `passphrase` | user-set password | Yes, with the password |
| `TPM` | Windows boot unlocks via the motherboard chip | No |
| `startup key` on a data volume | auto-unlock key stored inside the Windows install | No (only from that Windows) |
| `clear key` | protection suspended / not yet activated | Yes, no secret needed |

The first 8 hex characters of the recovery-passphrase keyslot GUID are the **Key ID** shown at
`account.microsoft.com/devices/recoverykey`. Give the user that ID per volume so they pick the right key.

## 3. Options to present (easiest first)

1. Boot Windows (it auto-unlocks its own volumes) and turn BitLocker off for the data drive; Linux then reads
   it with no key. Decrypting a 1 TB HDD takes hours.
2. Fetch the recovery key from the Microsoft account that set up that Windows, then unlock from Linux:
   Nautilus prompt, or `cryptsetup open --type bitlk /dev/sdXN name` and mount with the kernel `ntfs3` driver.
3. No key and Windows won't boot: data is unrecoverable; wipe and reformat.

- If Secure Boot was switched off to install Omarchy, the TPM protector may refuse and Windows asks for the
  recovery key at boot. Warn that option 1 can turn into option 2.
- Never have the user paste a recovery key or password in chat. They type it into the Nautilus prompt or
  their own terminal; offer to prepare the unlock/mount around that.

## 4. Wipe and reformat (destructive)

- **Scope:** wipe only the disk the user meant. When several disks share the same lock, take the one that
  matches their words (e.g. "hard drive" = the rotational one, `lsblk -o ROTA`), leave the rest alone, and say
  in the report which were left untouched. Name the exact disk before the password dialog; approving the
  dialog is their consent to erase it.
- **Target by `/dev/disk/by-id/ata-<model>_<serial>`**, resolved with `readlink -f` inside the script. `sdX`
  letters can change between boots, and the wrong letter erases the wrong disk.
- **Guards inside the script, before any write:** serial matches (`lsblk -dno SERIAL`), byte size matches
  (`lsblk -dno SIZE -b`), nothing mounted from it, no `crypt|lvm|raid` children.
- **Run the guard commands unprivileged first** (plus `bash -n script.sh`). A guard that trips on a typo
  costs the user a password prompt for nothing.
- Core sequence:

```
wipefs -a "${DEV}"?* || true; wipefs -a "$DEV"
printf 'label: gpt\n,,L\n' | sfdisk --wipe always --wipe-partitions always "$DEV"
udevadm settle
mkfs.ext4 -F -L data -m 0 -E root_owner=1000:1000 "${DEV}1"
```

  `-m 0` drops the 5% root reserve (about 46 GB on 1 TB, useless on a data disk). `root_owner` makes the
  filesystem writable by the user with no later chown. On an SSD, `mkfs.ext4` already discards the whole
  partition; never add `blkdiscard` after mkfs, because it erases the filesystem just created.
- **Wiping a disk that held Windows leaves a dead `Windows Boot Manager` UEFI entry.** Before the wipe, match
  the entry's `HD(n,GPT,<partuuid>)` against `lsblk -no NAME,PARTUUID /dev/sdX`; if it points at this disk,
  delete it in the same script, guarded by that PARTUUID:
  `efibootmgr | grep -q '^BootNNNN\* Windows Boot Manager.*<partuuid>' && efibootmgr -b NNNN -B`.
  Mention in the pre-dialog warning that the Windows boot entry goes too.
- Add `trap 'echo "FAILED at line $LINENO"; chmod 644 "$LOG"' ERR` so a `set -e` abort still leaves a
  readable log saying where it stopped.

## 5. Make it usable: mount at boot

An internal disk is a "system" device to udisks, so opening it from the file manager asks for the admin
password every time. A formatted disk without an fstab entry is therefore not yet usable day to day; add the
entry in the same script and tell the user it was added.

```
cp -a /etc/fstab "/etc/fstab.bak-$(date +%Y%m%d-%H%M%S)"
UUID=<uuid>  /mnt/data  ext4  defaults,noatime,nofail,x-systemd.device-timeout=10s,x-gvfs-show,x-gvfs-name=Data  0 2
mkdir -p /mnt/data; systemctl daemon-reload; mount /mnt/data
```

- Give each data disk its own mount point and gvfs name (`/mnt/data` = Data HDD, `/mnt/ssd` = SSD); check
  `ls /mnt` and fstab first so a second disk never collides with an existing mount.
- `nofail` + a short device timeout: a missing or dead data disk must never block boot.
- `x-gvfs-show`: mounts under `/mnt` are hidden from the Nautilus sidebar without it.
- End the script with `lsblk`, `df -h`, `ls -ld <mount>`, `findmnt --verify`, then do an unprivileged
  `touch`/`rm` write test on the mount before reporting.

## 6. Filesystem choice and report

- Default ext4 for a Linux-only data disk. If the user still boots Windows and wants both systems to read it,
  exFAT; offer the switch while the disk is still empty.
- Report: free space and mount point, that the format is Linux-only, the fstab line and its backup path,
  which other disks were left untouched, and any SMART counter worth watching.
