# -*- coding: utf-8 -*-
"""把 起点Origin 交付目录打成 zip"""
import os, zipfile, time, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = r"E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin"
OUT = os.path.join(ROOT, "起点Origin-0.1.0.zip")
TMP = OUT + ".part"

if os.path.exists(TMP):
    os.remove(TMP)

t0 = time.time()
n = 0
with zipfile.ZipFile(TMP, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for dirpath, dirnames, filenames in os.walk(ROOT):
        for f in filenames:
            if f.endswith(".part") or f.endswith(".zip"):
                continue
            full = os.path.join(dirpath, f)
            rel = os.path.relpath(full, ROOT)
            z.write(full, rel)
            n += 1
os.replace(TMP, OUT)
print("files=%d size=%d bytes %.1fMB time=%.0fs" % (n, os.path.getsize(OUT), os.path.getsize(OUT) / 1048576, time.time() - t0))
