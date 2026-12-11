# -*- coding: utf-8 -*-
"""照抄 PCL2 启动命令行（去掉 java.exe），替换相对路径，生成 args.txt + 启动游戏.bat"""
import os, re, shlex

line = [l for l in open(r"E:\GAME\PCL\LatestLaunch.bat", encoding="utf-8", errors="replace").read().splitlines()
        if "java.exe" in l][0]
line = re.sub(r'^\s*"[^"]*\.exe"\s+', "", line)
line = re.sub(r'^\s*\S*?\.exe\s+', "", line)
args = [a.strip('"') for a in shlex.split(line, posix=False)]

out = []
skip = False
for i, a in enumerate(args):
    if skip:
        skip = False
        continue
    if a in ("--clientId", "--xuid") and i + 1 < len(args):
        skip = True
        continue
    if a == "--accessToken":
        out += ["--accessToken", "0"]
        skip = True
        continue
    if a == "--uuid":
        out += ["--uuid", "00000000000000000000000000000000"]
        skip = True
        continue
    if a == "--username":
        out += ["--username", "Player"]
        skip = True
        continue
    out.append(a.replace(r"E:\GAME\.minecraft", ".minecraft"))

DST = r"E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\起点Origin-双击即玩"
with open(os.path.join(DST, "args.txt"), "w", encoding="gbk", newline="\r\n") as f:
    f.write("\n".join(out))

bat = [
    "@echo off",
    "chcp 936 >nul",
    "cd /d \"%~dp0\"",
    "set \"VER=1.20.1-Forge_47.4.29\"",
    "set \"NAT=.minecraft\\versions\\%VER%\\%VER%-natives\"",
    "if not exist \"%NAT%\" mkdir \"%NAT%\"",
    "echo Starting Origin 0.1.0 ...",
    "\"%~dp0jre\\jdk-17.0.21.1+2-jre\\bin\\java.exe\" @args.txt %*",
    "if errorlevel 1 pause",
]
with open(os.path.join(DST, "启动游戏.bat"), "w", encoding="gbk", newline="\r\n") as f:
    f.write("\n".join(bat))
print("args", len(out))
print("tail:", out[-8:])
