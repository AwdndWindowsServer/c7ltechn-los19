# Samsung Galaxy C7 (SM-C7000 / c7ltechn) — LineageOS 19.1 bring-up

非 Treble 方案：`TARGET_COPY_OUT_VENDOR=system/vendor`，使用原厂 Oreo vendor blobs 与预编译 3.18 内核，由 GitHub Actions 构建（`.github/workflows/build-los19.yml`）。成功后附件会发布到 GitHub Release `c7-los19-v1`，并通过 `.github/workflows/relay-cnb.yml` 镜像到 CNB Release（供国内较快的下载）。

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

把 `/sdcard/c7-*.img` 复制到外置 SD 卡/电脑并确认复制成功；不要只留在手机里，因为下一步格式化 Data 会清空 `/sdcard`。

## 下载与校验

GitHub Actions：<https://github.com/AwdndWindowsServer/c7ltechn-los19/actions>；Release：<https://github.com/AwdndWindowsServer/c7ltechn-los19/releases>。CNB 中继仓库：<https://cnb.cool/tjsyz-2026/cnb-aosp-build/-/releases>。

需要下载：

- `boot.img`
- `system.img.gz`（若发布页把它拆成了 `system.img.gz.partaa`、`system.img.gz.partab`…，先按文件名顺序合并：`cat system.img.gz.part* > system.img.gz`）
- `SHA256SUMS`（可选）

在电脑上把文件放在同一目录后校验：

```sh
cat system.img.gz.part* > system.img.gz  # 只有在文件被拆分时才需要
sha256sum -c SHA256SUMS --ignore-missing
```

`SHA256SUMS` 也列出了 `build.log` / `resources.log`，没有下载这两个日志时用 `--ignore-missing` 即可只校验已下载的镜像；下载了日志就去掉该参数。

## 刷入方式（raw 镜像）

当前产物只有 raw `system.img.gz` 与 `boot.img`，没有 OTA 卡刷包。本包不加密 Data。

1. TWRP → Wipe → Advanced Wipe → 选 Data → Repair or Change File System → Change File System → EXT4 → 格式化。
2. 准备镜像：把 `system.img.gz`、`boot.img` 放在外置 SD 卡（TWRP 里通常是 `/external_sd`）。若没有外置 SD 卡，注意格式化 Data 会清掉 `/sdcard`：应在格式化 Data 之前把镜像放好并先刷镜像，或格式化后再用 MTP/adb push 传入。
3. TWRP 终端执行（按实际文件名调整；如果 transfer 的是已解压的 `system.img`，用注释里的 dd 命令）：

```sh
umount /system 2>/dev/null; umount /vendor 2>/dev/null
zcat /external_sd/system.img.gz > /dev/block/bootdevice/by-name/system
# zcat 不存在时用：gzip -dc /external_sd/system.img.gz > /dev/block/bootdevice/by-name/system
# 或者（已解压的 raw system.img）：dd if=/external_sd/system.img of=/dev/block/bootdevice/by-name/system bs=1M
dd if=/external_sd/boot.img of=/dev/block/bootdevice/by-name/boot bs=1M
sync
```

只刷 `system` 与 `boot`，保留现有 TWRP 3.1.1 recovery。若文件名拆成了多个 part，也可以不先合并，直接 `cat /external_sd/system.img.gz.part* | zcat > /dev/block/bootdevice/by-name/system`。写入 system 后大约需要几分钟，请等待命令返回及 `sync` 完成。

## 第一次开机与日志

第一次开机可能停在黑屏/开机动画数分钟。请先告诉我卡在什么画面：Samsung 标志、`KERNEL IS NOT SEANDROID ENFORCING` 警告、自动进 Download 模式、黑屏还是自动重启。若失败，重新进 TWRP，Terminal 执行并保存：

```sh
cat /proc/last_kmsg > /sdcard/last_kmsg.txt 2>/dev/null
cat /sys/fs/pstore/console-ramoops* > /sdcard/pstore.txt 2>/dev/null
dmesg > /sdcard/dmesg.txt
cat /tmp/recovery.log > /sdcard/recovery.log
sync
```

`c7capture` 会把 logcat 以 `LC:` 行写入 `/dev/kmsg`，`c7diag` 会写入 `DIAG:` 行，所以 `/proc/last_kmsg` 里通常能看到 system_server、zygote 或 HAL 的错误。把 `last_kmsg.txt`（若不存在则用 `pstore.txt`）、`recovery.log` 发回即可继续定位。

## 重建

在 GitHub Actions 页面选择 **Build C7 LOS19.1 (GitHub Actions)** → Run workflow（`release_name` 默认 `v1`，`publish=1`）。构建完成后，若需要 CNB 中继，运行 **Relay build artifact to CNB** workflow，填入本次 `run_id` 与 tag（默认 `c7-los19-v1`）。
