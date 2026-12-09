# -*- coding: utf-8 -*-
"""0.8.0 交付：README 更新 + 复制到交付目录（mods/resourcepacks/mrpack）"""
import os, shutil, json, zipfile, glob

ROOT = r"E:\GAME\MC-Pack"
DEST = r"E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin"
VER = "0.8.0"

# README
readme = os.path.join(ROOT, "README.md")
t = open(readme, encoding="utf-8").read()
t = t.replace("112 个 mod", "153 个 mod")
t = t.replace("mcpack-0.7.0.mrpack", "mcpack-%s.mrpack" % VER)
t = t.replace("mcpack-0.7.1.mrpack", "mcpack-%s.mrpack" % VER)
t = t.replace("112 个 jar", "153 个 jar")
if "**0.8.0**" not in t:
    t = t.replace("- **0.7.1**", "- **0.8.0** 按「能加就加」补天境、深入天境、暮色森林、超多生物群系、乐事与生活饰品，153 个\n- **0.7.1**")
open(readme, "w", encoding="utf-8").write(t)

# 交付目录整理
mdir = os.path.join(DEST, "mods")
os.makedirs(mdir, exist_ok=True)
for f in os.listdir(mdir):
    p = os.path.join(mdir, f)
    if os.path.isfile(p):
        os.remove(p)
for f in glob.glob(os.path.join(DEST, "mcpack-*.mrpack")):
    os.remove(f)

mrpack = os.path.join(ROOT, "build", "mcpack-%s.mrpack" % VER)
z = zipfile.ZipFile(mrpack)
index = json.loads(z.read("modrinth.index.json"))
files = [f for f in index["files"] if f["path"].startswith("mods/")]
copied = 0
for f in files:
    name = os.path.basename(f["path"])
    src = os.path.join(ROOT, ".minecraft", "mods", name)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(mdir, name))
        copied += 1
    else:
        print("MISSING", name)

rp = os.path.join(ROOT, ".minecraft", "resourcepacks")
destrp = os.path.join(DEST, "resourcepacks")
if os.path.isdir(rp):
    shutil.copytree(rp, destrp, dirs_exist_ok=True)

shutil.copy2(mrpack, DEST)
print("copied", copied, "| mrpack", os.path.getsize(mrpack), "| mods in index", len(files))
