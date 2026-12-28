#!/sbin/sh
# SM-C7000, TWRP. Read-only access to block devices. No network transfer.
set -eu
umask 077
die() { echo "STOP: $*" >&2; exit 1; }
[ "$#" = 1 ] || die 'Usage: sh c7-backup.sh /external_sd'
case "$1" in /external_sd|/sdcard|/usb-otg|/external_sd/|/sdcard/|/usb-otg/) ;; *) die 'Choose /external_sd, /usb-otg or /sdcard' ;; esac
cd "$1" || die 'Destination unavailable'
base=$(pwd -P)
awk -v dir="$base" '$2==dir || (dir ~ /^\/data\/media(\/|$)/ && $2=="/data"){ok=1} END{exit !ok}' /proc/mounts || die 'Mount storage in TWRP first'
for tool in sha256sum readlink dd wc; do command -v "$tool" >/dev/null || die "Missing $tool"; done
resolve() {
  for d in /dev/block/bootdevice/by-name /dev/block/platform/soc/7824900.sdhci/by-name /dev/block/platform/7824900.sdhci/by-name; do
    for n in "$1" "$2"; do
      [ -b "$d/$n" ] || continue
      readlink -f "$d/$n"; return
    done
  done
  die "Missing partition $1"
}
seen=' '
check() {
  node=$(resolve "$1" "$2") || exit 1
  case "$seen" in *" $node "*) die "Duplicate partition $node" ;; esac
  seen="$seen$node "
  read -r sectors < "/sys/class/block/${node##*/}/size" || die "Cannot size $node"
  [ "$sectors" = "$3" ] || die "Wrong size $1: $sectors sectors, expected $3"
  echo "$1: $node ($sectors sectors)"
}
check boot BOOT 65536
check system SYSTEM 7372800
check efs EFS 32768; efs=$node
check modemst1 MODEMST1 8192; m1=$node
check modemst2 MODEMST2 8192; m2=$node
check persist PERSIST 65536; persist=$node
mkdir c7-private-backup || die 'Cannot create directory; never overwrite an old backup'
cd c7-private-backup || exit 1
backup() {
  file="c7-$1.img"
  dd if="$2" of="$file.part" bs=1048576 || die "Read/write error: $1"
  [ "$(wc -c < "$file.part")" -eq "$3" ] || die "Short backup: $1"
  sync
  src=$(sha256sum "$2") || die "Cannot hash $2"
  dst=$(sha256sum "$file.part") || die "Cannot hash $file"
  [ "${src%% *}" = "${dst%% *}" ] || die "Hash mismatch: $1"
  mv "$file.part" "$file"
  printf '%s  %s\n' "${src%% *}" "$file" >> SHA256SUMS.part
}
backup efs "$efs" 16777216
backup modemst1 "$m1" 4194304
backup modemst2 "$m2" 4194304
backup persist "$persist" 33554432
sha256sum -c SHA256SUMS.part || die 'Final verification failed'
mv SHA256SUMS.part SHA256SUMS
sync
echo "VERIFIED: $base/c7-private-backup (56 MiB). Copy privately off phone and verify again before wiping."
