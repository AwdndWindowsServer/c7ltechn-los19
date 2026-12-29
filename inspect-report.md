# C7 LOS19.1 artifact inspection

- dir: dl
- SHA256SUMS 311 bytes
- boot.img 15200272 bytes
- build.log 17187827 bytes
- resources.log 187574 bytes
- system.img.gz 924743233 bytes
## boot.img
- size: 15200272 (fba88ef78b5e7736f6e42adf18fce56c11cd19a4f576c7e96c4a5fa9a2ab1285)
- magic: b'ANDROID!'
- header: version=0 page=2048 kernel=13834125 ramdisk=1363416 second=0
- daemon: ends_with_SEANDROIDENFORCE=True tail=b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00SEANDROIDENFORCE'
- cmdline: console=null androidboot.hardware=qcom msm_rtb.filter=0x237 ehci-hcd.park=3 androidboot.bootdevice=7824900.sdhci lpm_levels.sleep_disabled=1 androidboot.selinux=permissive console=tty0 ignore_loglevel loglevel=7 buildvariant=userdebug
- kernel sha256: 60a4c415e31b250c90527c9faaa4449c2beb87014739d1ac7b2ea5641cba4405
- kernel gzip magic: 1f8b0800
- decompressed kernel: 34990480 bytes, Image magic=10000014
- DTB magic count in raw kernel/DTB area: 5, in decompressed kernel: 0
- DTB fstab string by-name/system: present
- permissive selinux in cmdline: yes
- ramdisk offset=13836288 size=1363416 magic=1f8b080000000000
- ramdisk uncompressed=2944000 magic=b'070701'
- ramdisk entries=13
- ramdisk required init           PRESENT
- note: AOSP 12 first-stage init reads fstab from the DTB; ramdisk fstab/init.qcom.rc are optional
- ramdisk optional init.rc        absent
- ramdisk optional default.prop   absent
- ramdisk optional vendor         absent
- ramdisk optional bin            absent
- ramdisk optional etc            absent
- ramdisk optional fstab.qcom     absent
- ramdisk optional init.qcom.rc   absent
- ramdisk optional ueventd.rc     absent
- ramdisk entry dir debug_ramdisk 0
- ramdisk entry dir dev 0
- ramdisk entry reg init 2941360
- ramdisk entry dir metadata 0
- ramdisk entry dir mnt 0
- ramdisk entry dir proc 0
- ramdisk entry dir second_stage_resources 0
- ramdisk entry dir sys 0
- ramdisk entry dir system 0
- ramdisk entry dir system/etc 0
- ramdisk entry dir system/etc/ramdisk 0
- ramdisk entry reg system/etc/ramdisk/build.prop 919
- ramdisk entry 0o0 TRAILER!!! 0
## system image
- decompressing dl/system.img.gz
- raw size: 3774873600
- raw magic: 00000000
- read-only e2fsck exit: 0
- file: /tmp/c7inspect-33zqsolx/system.raw: Linux rev 1.0 ext2 filesystem data, UUID=a466d102-2576-4b66-8741-2354b0b1a51b (extents) (large files) (huge files)
--- dumpe2fs header
- Filesystem UUID:          a466d102-2576-4b66-8741-2354b0b1a51b
- Filesystem revision #:    1 (dynamic)
- Filesystem features:      ext_attr dir_index filetype extent sparse_super large_file huge_file uninit_bg dir_nlink extra_isize
- Filesystem state:         clean
- Inode count:              230608
- Block count:              921600
- Block size:               4096
### root ls -l
debugfs 1.46.5 (30-Dec-2021)
      2   40755 (2)      0      0    4096 29-Dec-2026 04:37 .
      2   40755 (2)      0      0    4096 29-Dec-2026 04:37 ..
     11   40700 (2)      0      0   16384 29-Dec-2026 04:37 lost+found
     12   40755 (2)      0      0    4096 28-Dec-2026 23:39 acct
     13   40755 (2)      0      0    4096 28-Dec-2026 23:39 apex
     14  120644 (7)      0      0      11 29-Dec-2026 04:37 bin
     15  120644 (7)      0      0      50 29-Dec-2026 04:37 bugreports
     16   40770 (2)   1000   2001    4096 28-Dec-2026 23:39 cache
     17   40555 (2)      0      0    4096 28-Dec-2026 23:39 config
     18  120644 (7)      0      0      17 29-Dec-2026 04:37 d
     19   40771 (2)   1000   1000    4096 28-Dec-2026 23:39 data
     20   40755 (2)      0      0    4096 28-Dec-2026 23:39 data_mirror
     21   40755 (2)      0      0    4096 28-Dec-2026 23:39 debug_ramdisk
     22   40755 (2)      0      0    4096 28-Dec-2026 23:39 dev
     23   40755 (2)      0      0    4096 28-Dec-2026 23:39 dsp
     24   40755 (2)      0      0    4096 28-Dec-2026 23:39 efs
     25  120644 (7)      0      0      11 29-Dec-2026 04:37 etc
     26   40755 (2)      0      0    4096 28-Dec-2026 23:39 firmware
     27   40755 (2)      0      0    4096 28-Dec-2026 23:39 firmware-modem
     28  120750 (7)      0   2000      16 29-Dec-2026 04:37 init
     29  100750 (1)      0   2000     463 28-Dec-2026 23:39 init.environ.rc
     30   40755 (2)      0      0    4096 28-Dec-2026 23:39 linkerconfig
     31   40755 (2)      0   1000    4096 28-Dec-2026 23:39 mnt
     32   40755 (2)      0      0    4096 28-Dec-2026 23:39 odm
     43   40755 (2)      0      0    4096 28-Dec-2026 23:39 odm_dlkm
     45   40755 (2)      0      0    4096 28-Dec-2026 23:39 oem
     46   40755 (2)      0      0    4096 28-Dec-2026 23:39 persist
     47   40755 (2)      0      0    4096 28-Dec-2026 23:39 postinstall
     48   40755 (2)      0      0    4096 28-Dec-2026 23:39 proc
     49  120644 (7)      0      0      15 29-Dec-2026 04:37 product
     50  120644 (7)      0      0      21 29-Dec-2026 04:37 sdcard
     51   40755 (2)      0      0    4096 28-Dec-2026 23:39 second_stage_resources
     52  100644 (1)      0      0   590153 29-Dec-2026 02:22 sepolicy
     53   40751 (2)      0   1028    4096 28-Dec-2026 23:39 storage
     54   40755 (2)      0      0    4096 28-Dec-2026 23:39 sys
     55   40755 (2)      0      0    4096 29-Dec-2026 04:34 system
   5721  120644 (7)      0      0      18 29-Dec-2026 04:37 system_ext
   5722  120644 (7)      0      0      14 29-Dec-2026 04:37 vendor
   5723   40755 (2)      0      0    4096 28-Dec-2026 23:39 vendor_dlkm
- root /init    Inode: 28   Type: symlink    Mode:  0750   Flags: 0x0; Fast link dest: "/system/bin/init"
- root /bin     Inode: 14   Type: symlink    Mode:  0644   Flags: 0x0; Fast link dest: "/system/bin"
- root /etc     Inode: 25   Type: symlink    Mode:  0644   Flags: 0x0; Fast link dest: "/system/etc"
- root /vendor  Inode: 5722   Type: symlink    Mode:  0644   Flags: 0x0; Fast link dest: "/system/vendor"
- root /system  Inode: 55   Type: directory    Mode:  0755   Flags: 0x80000
- image prefix: '/system'
- /dsp security.selinux: u:object_r:mnt_vendor_file:s0
- /persist security.selinux: u:object_r:mnt_vendor_file:s0
- /firmware security.selinux: u:object_r:mnt_vendor_file:s0
- /firmware-modem security.selinux: u:object_r:mnt_vendor_file:s0
- /efs security.selinux: u:object_r:efs_file:s0
- /system/product/app/webview/webview.apk: manifest present, ZIP CRC passed (263033511 bytes)
### build.prop keys
- ro.build.id=SQ3A.220705.004
- ro.build.display.id=lineage_c7ltechn-userdebug 12 SQ3A.220705.004 eng.runner.20261228.233427 test-keys
- ro.build.version.incremental=eng.runner.20261228.233427
- ro.build.version.sdk=32
- ro.build.version.preview_sdk=0
- ro.build.version.preview_sdk_fingerprint=REL
- ro.build.version.codename=REL
- ro.build.version.all_codenames=REL
- ro.build.version.release=12
- ro.build.version.release_or_codename=12
- ro.build.version.security_patch=2025-03-05
- ro.build.version.base_os=
- ro.build.version.min_supported_target_sdk=23
- ro.build.date=Mon Dec 28 23:31:04 UTC 2026
- ro.build.date.utc=1798500664
- ro.build.type=userdebug
- ro.build.user=runner
- ro.build.host=runnervmqxpcs
- ro.build.tags=test-keys
- ro.build.flavor=lineage_c7ltechn-userdebug
- ro.build.product=c7ltechn
- ro.build.description=c7ltechn-user 8.0.0 R16NW C7000ZCS3CRJ1 release-keys
- ro.lineage.device=c7ltechn
- ro.secure=1
- ro.debuggable=1
- ro.build.fingerprint=samsung/c7ltechn/c7ltechn:8.0.0/R16NW/C7000ZCS3CRJ1:user/release-keys
- ro.lineage.version=19.1-20261228-UNOFFICIAL-c7ltechn
- ro.lineage.releasetype=UNOFFICIAL
- ro.lineage.build.version=19.1
- ro.lineage.display.version=19-20261228-UNOFFICIAL-c7ltechn
- ro.lineage.build.version.plat.sdk=9
- ro.lineage.build.version.plat.rev=0
- ro.zygote=zygote64_32
- /system/build.prop                                                               PRESENT
- /system/bin/init                                                                 PRESENT
- /system/bin/app_process64                                                        PRESENT
- /system/bin/netd                                                                 PRESENT
- /system/lib64/libhidlbase.so                                                     PRESENT
- /system/lib64/libhwbinder.so                                                     PRESENT
- /system/lib64/libbinder.so                                                       PRESENT
- /system/lib64/libc.so                                                            PRESENT
- /system/lib64/libcutils.so                                                       PRESENT
- /system/vendor/build.prop                                                        PRESENT
- /system/vendor/lib64/libc.so                                                     missing
- /system/vendor/lib64/libcutils.so                                                missing
- /system/vendor/lib64/hw/hwcomposer.msm8953.so                                    PRESENT
- /system/vendor/lib64/hw/gralloc.msm8953.so                                       PRESENT
- /system/vendor/lib64/hw/audio.primary.msm8953.so                                 missing
- /system/vendor/lib64/hw/audio_policy.msm8953.so                                  missing
- /system/vendor/lib64/hw/sensors.msm8953.so                                       PRESENT
- /system/vendor/lib64/hw/camera.msm8953.so                                        missing
- /system/vendor/lib/hw/hwcomposer.msm8953.so                                      PRESENT
- /system/vendor/lib/hw/gralloc.msm8953.so                                         PRESENT
- /system/vendor/lib/hw/audio.primary.msm8953.so                                   PRESENT
- /system/vendor/lib/hw/sensors.msm8953.so                                         PRESENT
- /system/vendor/lib/hw/camera.msm8953.so                                          missing
- /system/vendor/bin/hw/android.hardware.graphics.composer@2.1-service             PRESENT
- /system/vendor/bin/hw/android.hardware.graphics.allocator@2.0-service            PRESENT
- /system/etc/init/hw/init.rc                                                      PRESENT
- /system/vendor/etc/init/hw/init.qcom.rc                                          PRESENT
- /system/vendor/etc/fstab.qcom                                                    PRESENT
- /system/vendor/ueventd.rc                                                        PRESENT
- /system/apex/com.android.runtime.apex                                            missing
### /system/vendor/etc/fstab.qcom
debugfs 1.46.5 (30-Dec-2021)
# Android fstab file for Samsung Galaxy C7 (SM-C7000)
# /boot and /recovery entries are required by release tools (CheckSize)
/dev/block/platform/soc/7824900.sdhci/by-name/boot        /boot      emmc  defaults                                                     defaults
/dev/block/platform/soc/7824900.sdhci/by-name/recovery    /recovery  emmc  defaults                                                     defaults

/dev/block/platform/soc/7824900.sdhci/by-name/system      /system    ext4  ro,barrier=1,discard                                         wait
/dev/block/platform/soc/7824900.sdhci/by-name/userdata    /data      ext4  nosuid,nodev,noatime,noauto_da_alloc,barrier=1,data=ordered  wait,check
/dev/block/platform/soc/7824900.sdhci/by-name/cache       /cache     ext4  nosuid,nodev,noatime,barrier=1,data=ordered                 wait,check
/dev/block/platform/soc/7824900.sdhci/by-name/misc        /misc      emmc  defaults                                                     defaults

/devices/soc/7824900.sdhci/mmc_host*      auto       vfat  defaults                                                     wait,voldmanaged=sdcard1:auto,noemulatedsd
### /system/vendor/etc/init/hw/init.qcom.rc
debugfs 1.46.5 (30-Dec-2021)
# Android 12 non-SAR: first-stage init mounts /system using the fstab embedded
# in the kernel DTB. The second-stage fstab is in /vendor/etc.
on early-init
    mkdir /firmware 0771 system system
    mkdir /firmware-modem 0771 system system
    mkdir /dsp 0771 media media
    mkdir /efs 0771 system radio
    mkdir /persist 0771 system system
    symlink /data/tombstones /tombstones
    chown system system /dev/kgsl-3d0
    chmod 0666 /dev/kgsl-3d0

on fs
    wait /dev/block/platform/soc/${ro.boot.bootdevice}
    symlink /dev/block/platform/soc/${ro.boot.bootdevice} /dev/block/bootdevice
    mount_all /vendor/etc/fstab.qcom

    wait /dev/block/bootdevice/by-name/persist
    mount ext4 /dev/block/bootdevice/by-name/persist /persist nosuid nodev noatime noauto_da_alloc,discard,journal_async_commit
    mkdir /persist/data 0700 system system
    mkdir /persist/bms 0700 root system
    restorecon_recursive /persist

    wait /dev/block/bootdevice/by-name/efs
    mount ext4 /dev/block/bootdevice/by-name/efs /efs nosuid nodev noatime noauto_da_alloc,discard,journal_async_commit
    chown radio system /efs
    chmod 0771 /efs
    restorecon_recursive /efs

    wait /dev/block/bootdevice/by-name/dsp
    mount ext4 /dev/block/bootdevice/by-name/dsp /dsp ro nosuid nodev barrier=1

    wait /dev/block/bootdevice/by-name/apnhlos
    mount vfat /dev/block/bootdevice/by-name/apnhlos /firmware ro shortname=lower,uid=1000,gid=1000,dmask=227,fmask=337,context=u:object_r:firmware_file:s0

    wait /dev/block/bootdevice/by-name/modem
    mount vfat /dev/block/bootdevice/by-name/modem /firmware-modem ro shortname=lower,uid=1000,gid=1000,dmask=227,fmask=337,context=u:object_r:firmware_file:s0

on late-fs
    start c7capture

on post-fs-data
    mkdir /data/tombstones 0771 system system
    mkdir /tombstones/modem 0771 system system
    mkdir /tombstones/lpass 0771 system system
    mkdir /tombstones/wcnss 0771 system system
    mkdir /tombstones/dsps 0771 system system
    mkdir /persist/data/sfs 0700 system system
    mkdir /persist/data/tz 0700 system system
    mkdir /efs/nxp 0770 audioserver audio

on early-boot
    chown system system /dev/ion
    chmod 0664 /dev/ion
    chown system system /dev/kgsl-3d0
    chmod 0666 /dev/kgsl-3d0
    chown system system /dev/mdss_rotator
    chmod 0664 /dev/mdss_rotator
    chown system input /dev/input/event*
    chmod 0660 /dev/input/event*
    start c7diag

on boot
    chown system system /dev/ion
    chmod 0664 /dev/ion
    chown system system /dev/mdss_rotator
    chmod 0664 /dev/mdss_rotator
    chmod 0660 /dev/gpu
    write /sys/kernel/debug/tracing/tracing_on 0
    chmod 0660 /dev/diag
    chown system system /dev/diag
    chmod 0660 /dev/ipa
    chown system system /dev/ipa

service c7diag /system/bin/sh /system/bin/c7diag.sh
    user root
    oneshot
    disabled

service c7capture /system/bin/sh /system/bin/c7capture.sh
    class late_start
    user root
    oneshot
    disabled
### ls /system/vendor/lib64/hw
debugfs 1.46.5 (30-Dec-2021)
   5286   40755 (2)      0   2000    4096 29-Dec-2026 03:23 .
   5268   40755 (2)      0   2000   12288 29-Dec-2026 03:13 ..
   5287  100644 (1)      0      0   184520 28-Dec-2026 23:40 android.hardware.bluetooth@1.0-impl-qti.so
   5288  100644 (1)      0      0   19232 29-Dec-2026 03:11 android.hardware.gatekeeper@1.0-impl.so
   5289  100644 (1)      0      0   143984 28-Dec-2026 23:40 android.hardware.gnss@1.0-impl-qti.so
   5290  100644 (1)      0      0   20352 29-Dec-2026 03:11 android.hardware.graphics.allocator@2.0-impl.so
   5291  100644 (1)      0      0   44096 29-Dec-2026 03:11 android.hardware.graphics.mapper@2.0-impl.so
   5292  100644 (1)      0      0   36040 28-Dec-2026 23:40 android.hardware.health@1.0-impl.so
   5293  100644 (1)      0      0   40120 29-Dec-2026 03:11 android.hardware.keymaster@3.0-impl.so
   5294  100644 (1)      0      0   24696 29-Dec-2026 03:11 android.hardware.light@2.0-impl.so
   5295  100644 (1)      0      0   15928 29-Dec-2026 03:11 android.hardware.memtrack@1.0-impl.so
   5296  100644 (1)      0      0   23688 29-Dec-2026 03:11 android.hardware.nfc@1.0-impl.so
   5297  100644 (1)      0      0   23416 29-Dec-2026 03:11 android.hardware.power@1.0-impl.so
   5298  100644 (1)      0      0   27656 28-Dec-2026 23:40 android.hardware.tests.libhwbinder@1.0-impl.so
   5299  100644 (1)      0      0   23440 29-Dec-2026 03:11 android.hardware.thermal@1.0-impl.so
   5300  100644 (1)      0      0   11504 29-Dec-2026 03:09 audio.primary.default.so
   5301  100644 (1)      0      0   41048 29-Dec-2026 03:11 audio.r_submix.default.so
   5302  100644 (1)      0      0   23896 29-Dec-2026 03:11 audio.usb.default.so
   5303  100644 (1)      0      0   23776 28-Dec-2026 23:40 com.qualcomm.qti.ant@1.0-impl.so
   5304  100644 (1)      0      0   11192 29-Dec-2026 03:09 fingerprint.default.so
   5305  100644 (1)      0      0   15312 28-Dec-2026 23:40 gatekeeper.msm8953.so
   5306  100644 (1)      0      0   15920 29-Dec-2026 03:09 gralloc.default.so
   5307  100644 (1)      0      0   73360 29-Dec-2026 03:11 gralloc.msm8953.so
   5308  100644 (1)      0      0   288552 29-Dec-2026 03:23 hwcomposer.msm8953.so
   5309  100644 (1)      0      0   69208 28-Dec-2026 23:40 keystore.msm8953.so
   5310  100644 (1)      0      0   11496 29-Dec-2026 03:09 lights.qcom.so
   5311  100644 (1)      0      0   10944 29-Dec-2026 03:15 local_time.default.so
   5312  100644 (1)      0      0   11200 29-Dec-2026 03:09 memtrack.msm8953.so
   5313  100644 (1)      0      0   208536 29-Dec-2026 03:15 nfc_nci.default.so
   5314  100644 (1)      0      0    7096 29-Dec-2026 03:16 power.default.so
   5315  100644 (1)      0      0   24024 28-Dec-2026 23:40 power.qcom.so
   5316  100644 (1)      0      0   134544 28-Dec-2026 23:40 sensors.msm8953.so
   5317  100644 (1)      0      0    6832 28-Dec-2026 23:40 thermal.msm8953.so
   5318  100644 (1)      0      0   15168 28-Dec-2026 23:40 vendor.nxp.nxpnfc@1.0-impl.so
   5319  100644 (1)      0      0   218768 28-Dec-2026 23:40 vendor.qti.gnss@1.0-impl.so
   5320  100644 (1)      0      0   23784 28-Dec-2026 23:40 vendor.qti.hardware.fm@1.0-impl.so
   5321  100644 (1)      0      0   19232 28-Dec-2026 23:40 vendor.qti.hardware.iop@1.0-impl.so
   5322  100644 (1)      0      0   192808 28-Dec-2026 23:40 vendor.samsung.hardware.camera.provider@2.4-impl.so
   5323  100644 (1)      0      0   60880 28-Dec-2026 23:40 vendor.samsung.hardware.gnss@1.0-impl.so
   5324  100644 (1)      0      0   11152 29-Dec-2026 03:23 vibrator.default.so
   5325  100644 (1)      0      0   11360 28-Dec-2026 23:40 vr.msm8998.so
   5326  100644 (1)      0      0   5299008 28-Dec-2026 23:40 vulkan.msm8953.so
### ls /system/vendor/lib/hw
debugfs 1.46.5 (30-Dec-2021)
   4508   40755 (2)      0   2000    4096 29-Dec-2026 03:23 .
   4490   40755 (2)      0   2000   28672 29-Dec-2026 03:13 ..
   4509  100644 (1)      0      0   209368 29-Dec-2026 03:12 android.hardware.audio.effect@7.0-impl.so
   4510  100644 (1)      0      0   163744 29-Dec-2026 03:12 android.hardware.audio@7.0-impl.so
   4511  100644 (1)      0      0   146924 28-Dec-2026 23:39 android.hardware.bluetooth@1.0-impl-qti.so
   4512  100644 (1)      0      0   24476 29-Dec-2026 03:12 android.hardware.gatekeeper@1.0-impl.so
   4513  100644 (1)      0      0   118480 28-Dec-2026 23:39 android.hardware.gnss@1.0-impl-qti.so
   4514  100644 (1)      0      0   41496 29-Dec-2026 03:12 android.hardware.graphics.mapper@2.0-impl.so
   4515  100644 (1)      0      0   33100 28-Dec-2026 23:39 android.hardware.health@1.0-impl.so
   4516  100644 (1)      0      0   37548 29-Dec-2026 03:12 android.hardware.keymaster@3.0-impl.so
   4517  100644 (1)      0      0   12832 29-Dec-2026 03:12 android.hardware.light@2.0-impl.so
   4518  100644 (1)      0      0    9304 29-Dec-2026 03:12 android.hardware.memtrack@1.0-impl.so
   4519  100644 (1)      0      0   24880 29-Dec-2026 03:12 android.hardware.nfc@1.0-impl.so
   4520  100644 (1)      0      0   24620 29-Dec-2026 03:12 android.hardware.power@1.0-impl.so
   4521  100644 (1)      0      0   28816 28-Dec-2026 23:39 android.hardware.tests.libhwbinder@1.0-impl.so
   4522  100644 (1)      0      0   28836 29-Dec-2026 03:12 android.hardware.thermal@1.0-impl.so
   4523  100644 (1)      0      0   20980 29-Dec-2026 03:09 audio.primary.default.so
   4524  100644 (1)      0      0   398820 29-Dec-2026 03:12 audio.primary.msm8953.so
   4525  100644 (1)      0      0   38504 29-Dec-2026 03:12 audio.r_submix.default.so
   4526  100644 (1)      0      0   25160 29-Dec-2026 03:11 audio.usb.default.so
   4527  100644 (1)      0      0   25004 28-Dec-2026 23:39 com.qualcomm.qti.ant@1.0-impl.so
   4528  100644 (1)      0      0   16380 29-Dec-2026 03:09 fingerprint.default.so
   4529  100644 (1)      0      0   20404 28-Dec-2026 23:39 gatekeeper.msm8953.so
   4530  100644 (1)      0      0   21080 29-Dec-2026 03:09 gralloc.default.so
   4531  100644 (1)      0      0   62852 29-Dec-2026 03:12 gralloc.msm8953.so
   4532  100644 (1)      0      0   224080 29-Dec-2026 03:23 hwcomposer.msm8953.so
   4533  100644 (1)      0      0   62636 28-Dec-2026 23:39 keystore.msm8953.so
   4534  100644 (1)      0      0    6472 29-Dec-2026 03:09 lights.qcom.so
   4535  100644 (1)      0      0    3756 29-Dec-2026 03:15 local_time.default.so
   4536  100644 (1)      0      0   16216 29-Dec-2026 03:09 memtrack.msm8953.so
   4537  100644 (1)      0      0   181860 29-Dec-2026 03:15 nfc_nci.default.so
   4538  100644 (1)      0      0   16224 29-Dec-2026 03:16 power.default.so
   4539  100644 (1)      0      0   29204 28-Dec-2026 23:39 power.qcom.so
   4540  100644 (1)      0      0   116360 28-Dec-2026 23:39 sensors.msm8953.so
   4541  100644 (1)      0      0    6252 28-Dec-2026 23:39 thermal.msm8953.so
   4542  100644 (1)      0      0   20396 28-Dec-2026 23:39 vendor.nxp.nxpnfc@1.0-impl.so
   4543  100644 (1)      0      0   177444 28-Dec-2026 23:39 vendor.qti.gnss@1.0-impl.so
   4544  100644 (1)      0      0   24992 28-Dec-2026 23:39 vendor.qti.hardware.fm@1.0-impl.so
   4545  100644 (1)      0      0   24476 28-Dec-2026 23:39 vendor.qti.hardware.iop@1.0-impl.so
   4546  100644 (1)      0      0   155088 28-Dec-2026 23:39 vendor.samsung.hardware.camera.provider@2.4-impl.so
   4547  100644 (1)      0      0   58340 28-Dec-2026 23:39 vendor.samsung.hardware.gnss@1.0-impl.so
   4548  100644 (1)      0      0   16320 29-Dec-2026 03:23 vibrator.default.so
   4549  100644 (1)      0      0   16440 28-Dec-2026 23:39 vr.msm8998.so
   4550  100644 (1)      0      0   3439700 28-Dec-2026 23:39 vulkan.msm8953.so
### ls /system/vendor/bin/hw
debugfs 1.46.5 (30-Dec-2021)
   4095   40755 (2)      0   2000    4096 29-Dec-2026 03:13 .
   4007   40755 (2)      0   2000    8192 29-Dec-2026 03:23 ..
   4096  100755 (1)      0   2000    8836 29-Dec-2026 03:12 android.hardware.audio.service
   4097  100755 (1)      0   2000   11032 28-Dec-2026 23:39 android.hardware.bluetooth@1.0-service-qti
   4098  100755 (1)      0   2000   35940 29-Dec-2026 03:12 android.hardware.cas@1.2-service
   4099  100755 (1)      0   2000   21288 29-Dec-2026 03:11 android.hardware.configstore@1.1-service
   4100  100755 (1)      0   2000   20372 28-Dec-2026 23:39 android.hardware.drm@1.0-service.widevine
   4101  100755 (1)      0   2000   11024 29-Dec-2026 03:11 android.hardware.gatekeeper@1.0-service
   4102  100755 (1)      0   2000   11216 29-Dec-2026 03:11 android.hardware.graphics.allocator@2.0-service
   4103  100755 (1)      0   2000   83896 29-Dec-2026 03:11 android.hardware.graphics.composer@2.1-service
   4104  100755 (1)      0   2000   11032 29-Dec-2026 03:11 android.hardware.keymaster@3.0-service
   4105  100755 (1)      0   2000   11240 29-Dec-2026 03:11 android.hardware.light@2.0-service
   4106  100755 (1)      0   2000    9160 29-Dec-2026 03:13 android.hardware.media.omx@1.0-service
   4107  100755 (1)      0   2000   11240 29-Dec-2026 03:11 android.hardware.memtrack@1.0-service
   4108  100755 (1)      0   2000   11024 29-Dec-2026 03:11 android.hardware.power@1.0-service
   4109  100755 (1)      0   2000   11024 29-Dec-2026 03:11 android.hardware.thermal@1.0-service
   4110  100755 (1)      0   2000   42112 29-Dec-2026 03:11 android.hardware.usb@1.0-service
   4111  100755 (1)      0   2000   15280 28-Dec-2026 23:39 macloader
   4112  100755 (1)      0   2000   11088 28-Dec-2026 23:39 mfgloader
   4113  100755 (1)      0   2000   15248 29-Dec-2026 03:11 rild
   4114  100755 (1)      0   2000   40840 28-Dec-2026 23:39 vendor.display.color@1.0-service
   4115  100755 (1)      0   2000   36472 28-Dec-2026 23:39 vendor.nxp.nxpnfc@1.0-service
   4116  100755 (1)      0   2000   15520 28-Dec-2026 23:39 vendor.qti.hardware.perf@1.0-service
   4117  100755 (1)      0   2000   11352 28-Dec-2026 23:39 vendor.qti.hardware.qdutils_disp@1.0-service-qti
   4118  100755 (1)      0   2000   23896 28-Dec-2026 23:39 vendor.qti.hardware.tui_comm@1.0-service-qti
   4119  100755 (1)      0   2000   36784 28-Dec-2026 23:39 vendor.samsung.hardware.biometrics.fingerprint@2.1-service
   4120  100755 (1)      0   2000   11032 28-Dec-2026 23:39 vendor.samsung.hardware.gnss@1.0-service
   4121  100755 (1)      0   2000   20024 28-Dec-2026 23:39 vendor.samsung.hardware.miscpower@1.0-service
   4122  100755 (1)      0   2000   24264 28-Dec-2026 23:39 vendor.samsung.hardware.vibrator@1.0-service
### ls /system/vendor/etc/vintf
debugfs 1.46.5 (30-Dec-2021)
   4445   40755 (2)      0   2000    4096 29-Dec-2026 00:29 .
   4288   40755 (2)      0   2000    4096 29-Dec-2026 02:23 ..
   4446  100644 (1)      0      0     391 29-Dec-2026 00:29 compatibility_matrix.xml
   4447   40755 (2)      0   2000    4096 29-Dec-2026 00:29 manifest
   4450  100644 (1)      0      0    4058 29-Dec-2026 00:29 manifest.xml
### ls /system/vendor/etc/init
debugfs 1.46.5 (30-Dec-2021)
   4331   40755 (2)      0   2000    4096 29-Dec-2026 03:23 .
   4288   40755 (2)      0   2000    4096 29-Dec-2026 02:23 ..
   4332  100644 (1)      0      0     418 29-Dec-2026 02:22 android.hardware.audio.service.rc
   4333  100644 (1)      0      0     199 28-Dec-2026 23:39 android.hardware.bluetooth@1.0-service-qti.rc
   4334  100644 (1)      0      0     188 29-Dec-2026 02:22 android.hardware.cas@1.2-service.rc
   4335  100644 (1)      0      0     302 29-Dec-2026 02:22 android.hardware.configstore@1.1-service.rc
   4336  100644 (1)      0      0     225 28-Dec-2026 23:39 android.hardware.drm@1.0-service.widevine.rc
   4337  100644 (1)      0      0     125 29-Dec-2026 02:22 android.hardware.gatekeeper@1.0-service.rc
   4338  100644 (1)      0      0     367 29-Dec-2026 02:22 android.hardware.graphics.allocator@2.0-service.rc
   4339  100644 (1)      0      0     342 29-Dec-2026 02:22 android.hardware.graphics.composer@2.1-service.rc
   4340  100644 (1)      0      0     217 29-Dec-2026 02:22 android.hardware.keymaster@3.0-service.rc
   4341  100644 (1)      0      0     250 29-Dec-2026 02:22 android.hardware.light@2.0-service.rc
   4342  100644 (1)      0      0     211 29-Dec-2026 03:13 android.hardware.media.omx@1.0-service.rc
   4343  100644 (1)      0      0     195 29-Dec-2026 02:22 android.hardware.memtrack@1.0-service.rc
   4344  100644 (1)      0      0     119 29-Dec-2026 02:22 android.hardware.power@1.0-service.rc
   4345  100644 (1)      0      0     123 29-Dec-2026 02:22 android.hardware.thermal@1.0-service.rc
   4346  100644 (1)      0      0     175 29-Dec-2026 02:22 android.hardware.usb@1.0-service.rc
   4347  100644 (1)      0      0     751 29-Dec-2026 02:22 boringssl_self_test.rc
   4348   40755 (2)      0   2000    4096 29-Dec-2026 02:22 hw
   4350  100644 (1)      0      0     537 29-Dec-2026 02:22 init.00_ril.rc
   4351  100644 (1)      0      0     523 29-Dec-2026 02:22 init.chip_special.rc
   4352  100644 (1)      0      0    2082 29-Dec-2026 02:22 init.rilchip.rc
   4353  100644 (1)      0      0    1391 29-Dec-2026 02:22 init.rilcommon.rc
   4354  100644 (1)      0      0     178 29-Dec-2026 02:22 rild.rc
   4355  100644 (1)      0      0     108 28-Dec-2026 23:39 vendor.nxp.nxpnfc@1.0-service.rc
   4356  100644 (1)      0      0     125 28-Dec-2026 23:39 vendor.qti.hardware.perf@1.0-service.rc
   4357  100644 (1)      0      0     144 28-Dec-2026 23:39 vendor.qti.hardware.qdutils_disp@1.0-service-qti.rc
   4358  100644 (1)      0      0     144 28-Dec-2026 23:39 vendor.qti.hardware.tui_comm@1.0-service-qti.rc
   4359  100644 (1)      0      0     332 28-Dec-2026 23:39 vendor.samsung.hardware.biometrics.fingerprint@2.1-service.rc
   4360  100644 (1)      0      0     133 28-Dec-2026 23:39 vendor.samsung.hardware.gnss@1.0-service.rc
   4361  100644 (1)      0      0     134 28-Dec-2026 23:39 vendor.samsung.hardware.miscpower@1.0-service.rc
   4362  100644 (1)      0      0     132 28-Dec-2026 23:39 vendor.samsung.hardware.vibrator@1.0-service.rc
   4363  100644 (1)      0      0     212 29-Dec-2026 02:22 vendor_flash_recovery.rc
   4364  100644 (1)      0      0     302 29-Dec-2026 03:23 vndservicemanager.rc
### ls /system/vendor
debugfs 1.46.5 (30-Dec-2021)
   3997   40755 (2)      0   2000    4096 29-Dec-2026 04:34 .
     55   40755 (2)      0      0    4096 29-Dec-2026 04:34 ..
   3998   40755 (2)      0   2000    4096 29-Dec-2026 02:45 app
   4005   40755 (2)      0   2000    4096 28-Dec-2026 23:39 bhy_firmware
   4007   40755 (2)      0   2000    8192 29-Dec-2026 03:23 bin
   4287  100600 (1)      0      0    1195 29-Dec-2026 04:34 build.prop
   4288   40755 (2)      0   2000    4096 29-Dec-2026 02:23 etc
   4454   40755 (2)      0   2000    4096 28-Dec-2026 23:39 firmware
   4486   40755 (2)      0   2000    4096 28-Dec-2026 23:39 framework
   4490   40755 (2)      0   2000   28672 29-Dec-2026 03:13 lib
   5268   40755 (2)      0   2000   12288 29-Dec-2026 03:13 lib64
   5709   40755 (2)      0   2000    4096 29-Dec-2026 02:19 odm
   5714   40755 (2)      0   2000    4096 29-Dec-2026 04:34 odm_dlkm
   5717  100644 (1)      0      0     469 28-Dec-2026 23:40 ueventd.rc
   5718   40755 (2)      0   2000    4096 29-Dec-2026 04:34 vendor_dlkm
