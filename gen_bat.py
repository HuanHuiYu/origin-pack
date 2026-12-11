# -*- coding: utf-8 -*-
"""生成「双击即玩」启动包（Forge 标准 module-path + cp 全库 + argfile）"""
import json, os

VER = "1.20.1-Forge_47.4.29"
SRC = os.path.join(r"E:\GAME\.minecraft\versions", VER)
DST = r"E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\起点Origin-双击即玩"
j = json.load(open(os.path.join(SRC, VER + ".json"), encoding="utf-8"))
LIB = ".minecraft\\libraries\\"

libs = []
for l in j["libraries"]:
    a = l.get("downloads", {}).get("artifact")
    if not a or ":natives-" in l["name"]:
        continue
    libs.append(LIB + a["path"].replace("/", "\\"))

# module-path：BootstrapLauncher 必需的模块
MODP = [
    LIB + "cpw\\mods\\securejarhandler\\2.1.10\\securejarhandler-2.1.10.jar",
    LIB + "org\\ow2\\asm\\asm\\9.9.1\\asm-9.9.1.jar",
    LIB + "org\\ow2\\asm\\asm-commons\\9.9.1\\asm-commons-9.9.1.jar",
    LIB + "org\\ow2\\asm\\asm-tree\\9.9.1\\asm-tree-9.9.1.jar",
    LIB + "org\\ow2\\asm\\asm-util\\9.9.1\\asm-util-9.9.1.jar",
    LIB + "org\\ow2\\asm\\asm-analysis\\9.9.1\\asm-analysis-9.9.1.jar",
    LIB + "cpw\\mods\\modlauncher\\10.0.9\\modlauncher-10.0.9.jar",
    LIB + "cpw\\mods\\bootstraplauncher\\1.1.2\\bootstraplauncher-1.1.2.jar",
    LIB + "org\\apache\\logging\\log4j\\log4j-api\\2.19.0\\log4j-api-2.19.0.jar",
    LIB + "org\\apache\\logging\\log4j\\log4j-core\\2.19.0\\log4j-core-2.19.0.jar",
    LIB + "net\\sf\\jopt-simple\\jopt-simple\\5.0.4\\jopt-simple-5.0.4.jar",
]
missing = [p for p in MODP if not os.path.exists(os.path.join(DST, p))]
print("missing module jars:", missing)

mod_names = [os.path.basename(p) for p in MODP]
jar = ".minecraft\\versions\\%s\\%s.jar" % (VER, VER)
cp = ";".join([jar] + libs)

repl = {
    "${auth_player_name}": "Player",
    "${version_name}": VER,
    "${game_directory}": ".minecraft",
    "${assets_root}": ".minecraft\\assets",
    "${assets_index_name}": "5",
    "${auth_uuid}": "00000000000000000000000000000000",
    "${auth_access_token}": "0",
    "${clientid}": "0",
    "${auth_xuid}": "0",
    "${user_type}": "legacy",
    "${version_type}": "release",
}
gargs = [repl.get(a, a) for a in j["arguments"]["game"] if isinstance(a, str)]

OPENS = "ALL-UNNAMED,cpw.mods.securejarhandler,cpw.mods.modlauncher,cpw.mods.bootstraplauncher"
args = ["-Xmx4G", "-XX:+UseG1GC", "-Xss1M"]
for pkg in ["java.lang", "java.lang.invoke", "java.lang.reflect", "java.util",
            "java.util.jar", "java.util.zip", "java.nio", "java.io",
            "sun.nio.ch", "java.net"]:
    args += ["--add-opens", "java.base/%s=%s" % (pkg, OPENS)]
args += [
    "-Djava.library.path=.minecraft\\versions\\%s\\%s-natives" % (VER, VER),
    "-Djna.tmpdir=.minecraft\\versions\\%s\\%s-natives" % (VER, VER),
    "-Dorg.lwjgl.system.SharedLibraryExtractPath=.minecraft\\versions\\%s\\%s-natives" % (VER, VER),
    "-Dio.netty.native.workdir=.minecraft\\versions\\%s\\%s-natives" % (VER, VER),
    "-Dminecraft.launcher.brand=origin-pack",
    "-Dminecraft.launcher.version=0.1.0",
    "-Dlog4j2.formatMsgNoLookups=true",
    "-Dstdout.encoding=utf-8", "-Dstderr.encoding=utf-8",
    "-DlibraryDirectory=.minecraft\\libraries",
    "--module-path", ";".join(MODP),
    "--add-modules", "ALL-MODULE-PATH",
    "-DignoreList=" + ",".join(mod_names + [os.path.basename(jar)]),
    "-cp", cp,
    j["mainClass"],
] + gargs

with open(os.path.join(DST, "args.txt"), "w", encoding="gbk", newline="\r\n") as f:
    f.write("\n".join(args))

bat = [
    "@echo off",
    "chcp 936 >nul",
    "cd /d \"%~dp0\"",
    "set \"VER=" + VER + "\"",
    "set \"NAT=.minecraft\\versions\\%VER%\\%VER%-natives\"",
    "if not exist \"%NAT%\" mkdir \"%NAT%\"",
    "echo Starting Origin 0.1.0 ...",
    "\"%~dp0jre\\jdk-17.0.21.1+2-jre\\bin\\java.exe\" @args.txt %*",
    "if errorlevel 1 pause",
]
with open(os.path.join(DST, "启动游戏.bat"), "w", encoding="gbk", newline="\r\n") as f:
    f.write("\n".join(bat))
print("written")
