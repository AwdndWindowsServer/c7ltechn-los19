#!/usr/bin/env python3
"""Inspect C7 LOS19 boot.img and system.img.gz artifacts without mounting."""
import gzip
import hashlib
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile
import zlib

REQUIRED_RAMDISK = ['init']
OPTIONAL_RAMDISK = ['init.rc', 'default.prop', 'vendor', 'bin', 'etc', 'fstab.qcom', 'init.qcom.rc', 'ueventd.rc']
VENDOR_PROPS = ('ro.build.version.release', 'ro.build.version.sdk', 'ro.lineage.version',
                'ro.build.fingerprint', 'ro.hardware', 'ro.sf.lcd_density', 'ro.zygote',
                'ro.vndk.version', 'ro.debuggable', 'ro.secure', 'ro.product.device',
                'ro.product.first_api_level', 'ro.crypto.state', 'ro.kernel.ebpf.supported')


def align4(n):
    return (n + 3) & ~3


def run(cmd, timeout=600):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
    return p.returncode, p.stdout.decode('utf-8', 'replace')


def list_cpio(data):
    entries = []
    pos = 0
    while pos + 110 <= len(data):
        if data[pos:pos+6] not in (b'070701', b'070702'):
            raise ValueError('invalid cpio magic at offset %d' % pos)
        mode = int(data[pos+14:pos+22], 16)
        filesize = int(data[pos+54:pos+62], 16)
        namesize = int(data[pos+94:pos+102], 16)
        if namesize < 1 or pos + 110 + namesize > len(data):
            raise ValueError('truncated cpio name')
        if data[pos+110+namesize-1] != 0:
            raise ValueError('cpio name is not NUL terminated')
        name = data[pos+110:pos+110+namesize-1].decode('utf-8', 'replace')
        dataoff = align4(pos + 110 + namesize)
        if dataoff + filesize > len(data):
            raise ValueError('truncated cpio payload for %s' % name)
        blob = data[dataoff:dataoff+filesize]
        entries.append((name, mode, filesize, blob))
        pos = align4(dataoff + filesize)
        if name == 'TRAILER!!!':
            return entries
    raise ValueError('cpio trailer missing')


def inspect_boot(path, out):
    b = open(path, 'rb').read()
    out.append('## boot.img')
    out.append('- size: %d (%s)' % (len(b), hashlib.sha256(b).hexdigest()))
    out.append('- magic: %r' % b[:8])
    if len(b) > 33554432:
        out.append('ERROR: boot image exceeds C7 boot partition (33554432 bytes)')
    if len(b) < 608 or b[:8] != b'ANDROID!':
        out.append('ERROR: not an Android boot image')
        return
    ksize, kaddr, rsize, raddr, secsize, secaddr, tags, page, hdrver = struct.unpack_from('<9I', b, 8)
    out.append('- header: version=%d page=%d kernel=%d ramdisk=%d second=%d' % (hdrver, page, ksize, rsize, secsize))
    out.append('- daemon: ends_with_SEANDROIDENFORCE=%s tail=%r' % (b.endswith(b'SEANDROIDENFORCE'), b[-32:]))
    cmdline = b[64:64+512].split(b'\0')[0].decode('utf-8', 'replace')
    out.append('- cmdline: %s' % cmdline)
    if page != 2048 or hdrver != 0 or not ksize or not rsize:
        out.append('ERROR: unsupported C7 boot header or empty payload')
        return
    if page + ((ksize + page - 1) // page) * page + rsize > len(b):
        out.append('ERROR: truncated boot payload')
        return
    if not b.endswith(b'SEANDROIDENFORCE'):
        out.append('ERROR: SEANDROIDENFORCE trailer missing')
    koff = page
    kdata = b[koff:koff+ksize]
    out.append('- kernel sha256: %s' % hashlib.sha256(kdata).hexdigest())
    out.append('- kernel gzip magic: %s' % kdata[:4].hex())
    kdec = kdata
    if kdata[:2] == b'\x1f\x8b':
        try:
            d = zlib.decompressobj(31)
            kdec = d.decompress(kdata) + d.flush()
        except Exception as e:
            out.append('ERROR decompressing kernel: %s' % e)
    out.append('- decompressed kernel: %d bytes, Image magic=%s' % (len(kdec), kdec[:4].hex()))
    out.append('- DTB magic count in raw kernel/DTB area: %d, in decompressed kernel: %d' % (kdata.count(b'\xd0\x0d\xfe\xed'), kdec.count(b'\xd0\x0d\xfe\xed')))
    if b'7824900.sdhci/by-name/system' in kdata:
        out.append('- DTB fstab string by-name/system: present')
    if b'androidboot.selinux=permissive' in cmdline.encode():
        out.append('- permissive selinux in cmdline: yes')
    roff = koff + ((ksize + page - 1) // page) * page
    rdata = b[roff:roff+rsize]
    out.append('- ramdisk offset=%d size=%d magic=%s' % (roff, rsize, rdata[:8].hex()))
    if rdata[:2] == b'\x1f\x8b':
        uncomp = gzip.decompress(rdata)
    elif rdata[:4] == b'\x04\x22\x4d\x18':
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(rdata)
            tmp = f.name
        decoded = subprocess.run(['lz4', '-dc', tmp], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=600)
        rc, outtxt = decoded.returncode, decoded.stdout
        os.unlink(tmp)
        if rc != 0:
            out.append('ERROR lz4 decompress: %s' % outtxt[:500])
            return
        uncomp = outtxt
    elif rdata[:2] == b'\xfd\x37':
        import lzma
        uncomp = lzma.decompress(rdata)
    else:
        uncomp = rdata
    out.append('- ramdisk uncompressed=%d magic=%r' % (len(uncomp), uncomp[:6]))
    entries = list_cpio(uncomp)
    names = [e[0] for e in entries]
    init = next((e for e in entries if e[0] in ('init', './init')), None)
    if init is None or (init[1] & 0o170000) != 0o100000 or not init[3].startswith(b'\x7fELF'):
        out.append('ERROR: ramdisk init must be a regular ELF executable')
    out.append('- ramdisk entries=%d' % len(entries))
    for req in REQUIRED_RAMDISK:
        out.append('- ramdisk required %-14s %s' % (req, 'PRESENT' if req in names else 'MISSING'))
    out.append('- note: AOSP 12 first-stage init reads fstab from the DTB; ramdisk fstab/init.qcom.rc are optional')
    for req in OPTIONAL_RAMDISK:
        out.append('- ramdisk optional %-14s %s' % (req, 'present' if req in names else 'absent'))
    for name, mode, size, blob in entries:
        ftype = mode & 0o170000
        kind = 'dir' if ftype == 0o040000 else ('lnk' if ftype == 0o120000 else ('reg' if ftype == 0o100000 else oct(ftype)))
        out.append('- ramdisk entry %s %s %d' % (kind, name, size))
        ftype = mode & 0o170000
        if name in ('vendor', 'bin', 'etc', 'system', 'data', 'sdcard') and ftype == 0o120000:
            out.append('- symlink %s -> %s' % (name, blob.decode('utf-8', 'replace')))
        if name == 'default.prop':
            for line in blob.decode('utf-8', 'replace').splitlines():
                if line.startswith(('ro.hardware=', 'ro.bootimage.build.fingerprint', 'ro.build.version', 'ro.lineage', 'ro.zygote', 'ro.sf.lcd_density', 'ro.debuggable')):
                    out.append('- default.prop: %s' % line)
        if name == 'init.rc':
            for line in blob.decode('utf-8', 'replace').splitlines():
                if line.startswith('import') or 'mount_all' in line:
                    out.append('- init.rc: %s' % line)


def debugfs(img, cmd, timeout=600):
    rc, out = run(['debugfs', '-R', cmd, img], timeout=timeout)
    return rc, out


def inspect_webview(raw, sysprefix, work, out):
    # The build repacks and signs the APK; the source LFS digest no longer applies.
    path = sysprefix + '/product/app/webview/webview.apk'
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        apk = os.path.join(tmp, 'webview.apk')
        rc, _ = debugfs(raw, 'dump %s "%s"' % (path, apk))
        if rc or not os.path.isfile(apk):
            out.append('ERROR: cannot extract ' + path)
            return
        try:
            with zipfile.ZipFile(apk) as z:
                if z.getinfo('AndroidManifest.xml').file_size == 0:
                    raise ValueError('empty AndroidManifest.xml')
                bad = z.testzip()
                if bad is not None:
                    raise ValueError('CRC failure: ' + bad)
                out.append('- %s: manifest present, ZIP CRC passed (%d bytes)' %
                           (path, os.path.getsize(apk)))
        except (KeyError, ValueError, zipfile.BadZipFile, RuntimeError, zlib.error) as exc:
            out.append('ERROR: invalid installed WebView APK: %s' % exc)


def inspect_mount_labels(raw, work, out):
    # Check the actual ext4 xattrs, not just the source policy patterns.
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        for name in ('dsp', 'persist', 'firmware', 'firmware-modem', 'efs'):
            path = '/' + name
            expected = 'u:object_r:%s:s0' % ('efs_file' if name == 'efs' else 'mnt_vendor_file')
            dest = os.path.join(tmp, name)
            rc, stat = debugfs(raw, 'stat ' + path)
            if rc or 'Type: directory' not in stat:
                out.append('ERROR: missing mount directory ' + path)
                continue
            rc, _ = debugfs(raw, 'ea_get -f "%s" %s security.selinux' % (dest, path))
            if rc or not os.path.isfile(dest):
                out.append('ERROR: cannot read security.selinux on ' + path)
                continue
            with open(dest, 'rb') as f:
                label = f.read().removesuffix(b'\0').decode('ascii', 'replace')
            if label != expected:
                out.append('ERROR: %s label %r, expected %s' % (path, label, expected))
            else:
                out.append('- %s security.selinux: %s' % (path, label))


def inspect_system(gzpath, work, out):
    out.append('## system image')
    raw = os.path.join(work, 'system.raw')
    if gzpath.endswith('.gz') or open(gzpath, 'rb').read(2) == b'\x1f\x8b':
        out.append('- decompressing %s' % gzpath)
        with gzip.open(gzpath, 'rb') as fi, open(raw, 'wb') as fo:
            shutil.copyfileobj(fi, fo, 8 * 1024 * 1024)
    else:
        shutil.copyfile(gzpath, raw)
    out.append('- raw size: %d' % os.path.getsize(raw))
    with open(raw, 'rb') as f:
        magic = f.read(4)
    out.append('- raw magic: %s' % magic.hex())
    if magic == bytes.fromhex('3aff26ed'):
        out.append('ERROR: sparse image is unsafe for raw flashing; converting only for diagnostics')
        raw2 = raw + '.raw2'
        rc, txt = run(['simg2img', raw, raw2])
        if rc != 0:
            out.append('ERROR simg2img: %s' % txt[:1000])
            return
        os.replace(raw2, raw)
        with open(raw, 'rb') as f:
            out.append('- after simg2img magic: %s' % f.read(4).hex())
    if os.path.getsize(raw) > 3774873600:
        out.append('ERROR: system image exceeds C7 system partition (3774873600 bytes)')
    with open(raw, 'rb') as f:
        f.seek(1080)
        if f.read(2) != b'\x53\xef':
            out.append('ERROR: system image has no ext filesystem superblock')
            return
    rc, txt = run(['e2fsck', '-fn', raw])
    out.append('- read-only e2fsck exit: %d' % rc)
    if rc != 0:
        out.append('ERROR: filesystem check failed: ' + txt[-2000:])
        return
    rc, txt = run(['file', raw])
    out.append('- file: %s' % txt.strip())
    rc, txt = run(['dumpe2fs', '-h', raw])
    out.append('--- dumpe2fs header')
    for line in txt.splitlines():
        if line.startswith(('Filesystem features', 'Filesystem state', 'Block size', 'Filesystem revision', 'Filesystem UUID', 'Inode count', 'Block count')):
            out.append('- ' + line)
    rc, roots = debugfs(raw, 'ls -l /')
    out.append('### root ls -l')
    out.append(roots.strip()[:20000])
    # Non-SAR boot: first stage mounts this image at /system, pivots to it, then
    # runs /system/bin/init.  The new root must therefore contain a nested
    # /system tree plus the root symlinks copied from TARGET_ROOT_OUT.
    for rel in ['/init', '/bin', '/etc', '/vendor', '/system']:
        rc, st = debugfs(raw, 'stat ' + rel)
        if 'File not found' in st or 'Inode:' not in st:
            out.append('- root %-8s MISSING' % rel)
            continue
        parts = []
        for line in st.splitlines():
            line = line.strip()
            if 'Type:' in line or line.startswith('Fast link dest:'):
                parts.append(line)
        out.append('- root %-8s %s' % (rel, '; '.join(parts)[:300]))
    rc, sbuild = debugfs(raw, 'stat /system/build.prop')
    sysprefix = '/system' if 'Inode:' in sbuild else ''
    out.append('- image prefix: %r' % sysprefix)
    inspect_mount_labels(raw, work, out)
    inspect_webview(raw, sysprefix, work, out)
    buildprop = sysprefix + '/build.prop'
    rc, bp = debugfs(raw, 'cat ' + buildprop)
    out.append('### build.prop keys')
    for line in bp.splitlines():
        if line.startswith(VENDOR_PROPS) or line.startswith('ro.lineage.') or line.startswith('ro.build.'):
            out.append('- ' + line)
    rels = ['/build.prop', '/bin/init', '/bin/app_process64', '/bin/netd',
            '/lib64/libhidlbase.so', '/lib64/libhwbinder.so', '/lib64/libbinder.so',
            '/lib64/libc.so', '/lib64/libcutils.so',
            '/vendor/build.prop', '/vendor/lib64/libc.so', '/vendor/lib64/libcutils.so',
            '/vendor/lib64/hw/hwcomposer.msm8953.so', '/vendor/lib64/hw/gralloc.msm8953.so',
            '/vendor/lib64/hw/audio.primary.msm8953.so', '/vendor/lib64/hw/audio_policy.msm8953.so',
            '/vendor/lib64/hw/sensors.msm8953.so', '/vendor/lib64/hw/camera.msm8953.so',
            '/vendor/lib/hw/hwcomposer.msm8953.so', '/vendor/lib/hw/gralloc.msm8953.so',
            '/vendor/lib/hw/audio.primary.msm8953.so', '/vendor/lib/hw/sensors.msm8953.so',
            '/vendor/lib/hw/camera.msm8953.so',
            '/vendor/bin/hw/android.hardware.graphics.composer@2.1-service',
            '/vendor/bin/hw/android.hardware.graphics.allocator@2.0-service',
            '/etc/init/hw/init.rc',
            '/vendor/etc/init/hw/init.qcom.rc', '/vendor/etc/fstab.qcom',
            '/vendor/ueventd.rc', '/apex/com.android.runtime.apex']
    required = {'/build.prop', '/bin/init', '/bin/app_process64', '/etc/init/hw/init.rc',
                '/vendor/etc/init/hw/init.qcom.rc', '/vendor/etc/fstab.qcom'}
    for rel in rels:
        f = sysprefix + rel
        rc, statout = debugfs(raw, 'stat ' + f)
        ok = 'File not found' not in statout and 'Inode:' in statout
        out.append('- %-80s %s' % (f, 'PRESENT' if ok else 'missing'))
        if not ok and rel in required:
            out.append('ERROR: missing required system file ' + f)
    for rel in ['/vendor/etc/fstab.qcom', '/vendor/etc/init/hw/init.qcom.rc']:
        f = sysprefix + rel
        rc, txt = debugfs(raw, 'cat ' + f)
        out.append('### ' + f)
        out.append(txt.strip()[:20000])
    for rel in ['/vendor/lib64/hw', '/vendor/lib/hw', '/vendor/bin/hw', '/vendor/etc/vintf', '/vendor/etc/init']:
        f = sysprefix + rel
        rc, txt = debugfs(raw, 'ls -l ' + f)
        out.append('### ls ' + f)
        out.append(txt.strip()[:20000])
    rc, txt = debugfs(raw, 'ls -l ' + sysprefix + '/vendor')
    out.append('### ls ' + sysprefix + '/vendor')
    out.append(txt.strip()[:20000])


def main():
    if len(sys.argv) < 3:
        print('usage: inspect-artifacts.py <artifact_dir> <report.md>')
        return 2
    d, report = sys.argv[1], sys.argv[2]
    out = ['# C7 LOS19.1 artifact inspection', '', '- dir: %s' % d]
    for name in sorted(os.listdir(d)):
        p = os.path.join(d, name)
        out.append('- %s %d bytes' % (name, os.path.getsize(p)))
    boot = os.path.join(d, 'boot.img')
    if os.path.exists(boot):
        try:
            inspect_boot(boot, out)
        except Exception as e:
            out.append('ERROR: boot inspection failed: %s' % e)
    else:
        out.append('ERROR: boot.img missing')
    sysgz = os.path.join(d, 'system.img.gz')
    sysimg = os.path.join(d, 'system.img')
    work = tempfile.mkdtemp(prefix='c7inspect-', dir='/tmp')
    if os.path.exists(sysgz) or os.path.exists(sysimg):
        try:
            inspect_system(sysgz if os.path.exists(sysgz) else sysimg, work, out)
        except Exception as e:
            out.append('ERROR: system inspection failed: %s' % e)
    else:
        out.append('ERROR: system.img.gz/system.img missing')
    open(report, 'w').write('\n'.join(out) + '\n')
    print('\n'.join(out))
    shutil.rmtree(work)
    return 1 if any(line.startswith('ERROR') for line in out) else 0


if __name__ == '__main__':
    sys.exit(main())
