#!/system/bin/sh
# One-shot boot diagnostics -> /dev/kmsg ("DIAG:" lines in /proc/last_kmsg)
k() { printf '<6>DIAG: %s\n' "$1" > /dev/kmsg 2>/dev/null; }
k "=== c7 boot diag build=$(getprop ro.build.display.id) hardware=$(getprop ro.hardware) egl=$(getprop ro.hardware.egl) first_api=$(getprop ro.product.first_api_level)"
k "zygote=$(getprop ro.zygote) vndk=$(getprop ro.vndk.version) lite=$(getprop ro.vndk.lite) treble=$(getprop ro.treble.enabled)"
ls -l /dev/ion /dev/kgsl-3d0 /dev/kgsl-2d0 /dev/gpu /dev/graphics/fb0 /dev/mdss_rotator /dev/mdss_fb0 /dev/binder /dev/hwbinder /dev/vndbinder 2>&1 | while IFS= read -r l; do k "$l"; done
ls -l /vendor/lib64/hw/hwcomposer.msm8953.so /vendor/lib64/hw/gralloc.msm8953.so /vendor/lib64/hw/android.hardware.graphics.mapper@2.0-impl.so /vendor/bin/hw/android.hardware.graphics.composer@2.1-service /vendor/bin/hw/android.hardware.graphics.allocator@2.0-service /vendor/bin/hw/android.hardware.audio.service 2>&1 | while IFS= read -r l; do k "$l"; done
ls -l /vendor/etc/fstab.qcom /vendor/etc/init/hw/init.qcom.rc /vendor/ueventd.rc /system/bin/init 2>&1 | while IFS= read -r l; do k "$l"; done
getprop | grep -E '^\[init\.svc\.' | while IFS= read -r l; do k "$l"; done
echo "--- mounts ---" > /dev/kmsg
mount | grep -E ' (/system|/vendor|/data|/cache) ' | while IFS= read -r l; do k "$l"; done
