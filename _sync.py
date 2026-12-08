# -*- coding: utf-8 -*-
"""按 build/mcpack-<ver>.mrpack 同步 .minecraft/mods，并生成 docs/MODLIST.md。"""
import hashlib
import json
import os
import sys
import urllib.request
import zipfile

ROOT = r"E:\GAME\MC-Pack"
MODS = os.path.join(ROOT, ".minecraft", "mods")
DOCS = os.path.join(ROOT, "docs")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) mcpack/sync"}

ver = sys.argv[1] if len(sys.argv) > 1 else "0.4.0"
MRPACK = os.path.join(ROOT, "build", "mcpack-%s.mrpack" % ver)

with zipfile.ZipFile(MRPACK) as z:
    idx = json.loads(z.read("modrinth.index.json").decode("utf-8"))

want = {}
for f in idx["files"]:
    if f["path"].startswith("mods/"):
        want[os.path.basename(f["path"])] = f

present = {n for n in os.listdir(MODS) if n.endswith(".jar")}

removed = []
for n in sorted(present - set(want)):
    os.remove(os.path.join(MODS, n))
    removed.append(n)

added, bad = [], []
for name, f in want.items():
    if name in present:
        continue
    dst = os.path.join(MODS, name)
    try:
        req = urllib.request.Request(f["downloads"][0], headers=UA)
        data = urllib.request.urlopen(req, timeout=180).read()
        if hashlib.sha1(data).hexdigest() != f["hashes"]["sha1"]:
            bad.append(name)
            continue
        with open(dst, "wb") as out:
            out.write(data)
        added.append(name)
        print("+ %.2fMB %s" % (len(data) / 1048576, name))
    except Exception as e:
        bad.append(name + " " + str(e)[:70])

lines = [
    "# 模组清单（%s，%d 个）" % (idx["versionId"], len(want)),
    "",
    "从 `mcpack-%s.mrpack` 自动生成。装的时候直接下对应文件放到 mods 目录。" % idx["versionId"],
    "",
    "| # | 文件名 | 来源 | 下载 |",
    "|---|---|---|---|",
]
for i, (name, f) in enumerate(sorted(want.items()), 1):
    src = "CurseForge" if "forgecdn.net" in f["downloads"][0] else "Modrinth"
    lines.append("| %d | `%s` | %s | %s |" % (i, name, src, f["downloads"][0]))
lines.append("")
with open(os.path.join(DOCS, "MODLIST.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))

print("removed=%d added=%d bad=%d total=%d" % (len(removed), len(added), len(bad), len(want)))
for r in removed:
    print("-", r)
for b in bad:
    print("BAD", b)
