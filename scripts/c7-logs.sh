#!/sbin/sh
# Run immediately in recovery after a failed boot. No upload or log deletion.
set -eu
umask 077
case "$#" in 1) ;; *) echo 'Usage: sh c7-logs.sh /external_sd' >&2; exit 1;; esac
case "$1" in /external_sd|/sdcard|/usb-otg|/tmp) ;; *) exit 1;; esac
cd "$1" || exit 1
base=$(pwd -P)
if [ "$base" != /tmp ]; then
  awk -v dir="$base" '$2==dir || (dir ~ /^\/data\/media(\/|$)/ && $2=="/data"){ok=1} END{exit !ok}' /proc/mounts || { echo 'Mount destination first' >&2; exit 1; }
else
  echo 'Temporary storage: copy logs before leaving recovery!'
fi
out="$base/c7-logs-$$"
mkdir "$out" || exit 1
cd "$out" || exit 1
previous=0
save() {
  name=$1; shift
  if "$@" > "$name.part" 2>> errors.txt && [ -s "$name.part" ]; then
    mv "$name.part" "$name" || exit 1
    echo "Saved $name"
  else
    echo "Unavailable or incomplete: $name" >&2
    return 1
  fi
}
if [ -r /proc/last_kmsg ] && save last_kmsg.txt cat /proc/last_kmsg; then previous=1; fi
store=/sys/fs/pstore
if ! awk '$3=="pstore" && $2=="/sys/fs/pstore"{ok=1} END{exit !ok}' /proc/mounts; then
  # A private read-only mount; never remove pstore records.
  tmp=/tmp/c7-pstore-$$
  if mkdir "$tmp" && mount -t pstore -o ro pstore "$tmp" 2>>errors.txt; then
    store=$tmp
    trap 'umount "$tmp" && rmdir "$tmp" || :' EXIT
  fi
fi
for f in "$store"/console-ramoops* "$store"/dmesg-ramoops*; do
  [ -r "$f" ] || continue
  if save "${f##*/}.txt" cat "$f"; then previous=1; fi
done
save recovery-dmesg.txt dmesg || :
if [ -r /tmp/recovery.log ]; then save recovery.log cat /tmp/recovery.log || :; fi
sync
echo "Logs: $out (review for private data before sharing)"
if [ "$previous" = 0 ]; then echo 'No previous boot kernel logs found; recovery logs alone do not prove what failed.' >&2; exit 2; fi
echo 'Captured kernel log records; verify boot identity and timestamps.'
