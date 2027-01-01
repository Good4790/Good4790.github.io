#!/usr/bin/env python3
"""重生成 flat APT 源索引：debs/*.deb -> Packages / Packages.gz / Release
用法：在 gh-pages 分支根目录执行 python3 scripts/regen_apt.py
"""
import glob, os, time, gzip, hashlib, subprocess

DEB_DIR = "debs"
entries = []
for deb in sorted(glob.glob(os.path.join(DEB_DIR, "*.deb"))):
    ctl = subprocess.check_output(["dpkg-deb", "-f", deb]).decode("utf-8", "replace").rstrip("\n")
    data = open(deb, "rb").read()
    entries.append(ctl + "\nFilename: %s\nSize: %d\nMD5sum: %s\nSHA256: %s\n" % (
        deb, len(data), hashlib.md5(data).hexdigest(), hashlib.sha256(data).hexdigest()))

packages = "\n".join(entries) + "\n"
open("Packages", "w").write(packages)
with gzip.GzipFile("Packages.gz", "wb", compresslevel=9, mtime=0) as f:
    f.write(packages.encode())

def dg(p, a):
    h = hashlib.new(a); h.update(open(p, "rb").read()); return h.hexdigest()

release = """Origin: 飘散的烟
Label: 飘散的烟
Icon: https://good4790.github.io/CydiaIcon.png
Suite: stable
Version: 1.3
Codename: ios
Architectures: iphoneos-arm iphoneos-arm64 iphoneos-arm64e
Components: main
Description: 飘散的烟 · 越狱插件源（Sileo / Zebra 添加 deb https://good4790.github.io/ ./）
Date: %s
MD5Sum:
 %s %d Packages
 %s %d Packages.gz
SHA256:
 %s %d Packages
 %s %d Packages.gz
""" % (time.strftime("%a, %d %b %Y %H:%M:%S +0000", time.gmtime()),
       dg("Packages", "md5"), os.path.getsize("Packages"),
       dg("Packages.gz", "md5"), os.path.getsize("Packages.gz"),
       dg("Packages", "sha256"), os.path.getsize("Packages"),
       dg("Packages.gz", "sha256"), os.path.getsize("Packages.gz"))
open("Release", "w").write(release)
print("indexed %d packages" % len(entries))

# 顺手重生成首页
import subprocess as _sp, sys as _sys
_sp.call([_sys.executable, "scripts/gen_index.py"])
