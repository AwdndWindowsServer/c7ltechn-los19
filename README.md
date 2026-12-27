# Samsung Galaxy C7 (SM-C7000 / c7ltechn) — LineageOS 19.1 bring-up

非 Treble 方案：`TARGET_COPY_OUT_VENDOR=system/vendor`，使用原厂 Oreo vendor blobs 与预编译 3.18 内核，由 CNB 构建（`tjsyz-2026/cnb-aosp-build`，分支 `lineage`）。

## 刷机前：备份 EFS（必做）

TWRP 3.1.1 → Advanced → Terminal，逐条执行：

```sh
dd if=/dev/block/bootdevice/by-name/efs     of=/sdcard/c7-efs.img
dd if=/dev/block/bootdevice/by-name/modemst1 of=/sdcard/c7-modemst1.img
dd if=/dev/block/bootdevice/by-name/modemst2 of=/sdcard/c7-modemst2.img
dd if=/dev/block/bootdevice/by-name/persist  of=/sdcard/c7-persist.img
sync
ls -l /sdcard/c7-*.img
```

把 `/sdcard/c7-*.img` 复制到外置 SD 卡/电脑，至少保留 efs、modemst1、modemst2；不要只留在手机会被清空的分区里（格式化 Data 会清掉 `/sdcard`）。

## 校验镜像

把 `SHA256SUMS` 和镜像放在同一目录后执行（可选）：

```sh
sha256sum -c SHA256SUMS
```

## 建议刷入方式（raw 镜像）

1. TWRP → Wipe → Advanced Wipe → 选 Data → Repair or Change File System → Change File System → EXT4 → 格式化（本包不加密）。
2. 把 `system.img`、`boot.img` 放到手机存储。
3. TWRP 终端（或 Install Image 分别选 System/Boot）：

```sh
umount /system 2>/dev/null; umount /vendor 2>/dev/null
dd if=/sdcard/system.img of=/dev/block/bootdevice/by-name/system bs=1M
dd if=/sdcard/boot.img    of=/dev/block/bootdevice/by-name/boot   bs=1M
sync
```

也可以尝试卡刷 `lineage-19.1-*.zip`；TWRP 3.1.1 较老，若 OTA 脚本失败请改用上面的 raw 镜像方式。

`recovery.img` 是这套系统自己编译的 recovery，不是 TWRP；刷它之前先想好怎么再进 TWRP（fastboot 刷回原 TWRP）。首批测试只刷 `system` 和 `boot` 即可，保留 TWRP。

## 第一次开机与日志

第一次开机可能停在黑屏/开机动画数分钟。请先告诉我卡在什么画面：Samsung 标志、`KERNEL IS NOT SEANDROID ENFORCING` 警告、自动进 Download 模式、黑屏还是自动重启。若失败，重新进 TWRP，Terminal 执行并保存：

```sh
cat /proc/last_kmsg > /sdcard/last_kmsg.txt
dmesg > /sdcard/dmesg.txt
cat /tmp/recovery.log > /sdcard/recovery.log
sync
```

`c7capture` 会把 logcat 以 `LC:` 行写入 `/dev/kmsg`，所以 `/proc/last_kmsg` 里通常能看到 system_server、zygote 或 HAL 的错误。把 `last_kmsg.txt`、`recovery.log` 发回即可继续定位。

## 产物位置

CNB 构建页：<https://cnb.cool/tjsyz-2026/cnb-aosp-build/-/build/logs>；Release 标签形如 `lineage-19.1-vYYYYMMDD_HHMMSS`，附件包含 OTA zip、boot.img、recovery.img、system.img、build.log、SHA256SUMS。

`system.img` 约 3.5GB，超过 GitHub Release 单附件 2GB 限制，GitHub 镜像工作流会自动跳过它；`system.img` 请从 CNB Release 下载，`boot.img`、OTA zip、`recovery.img`、`SHA256SUMS`、`build.log` 会镜像到 GitHub。
