# -*- coding: utf-8 -*-
"""模拟 PCL 启动：Java 21 + gameDir=版本目录，跑 197 mods，看 twilight-iris-xe-fix 是否压住 Intel 驱动崩溃"""
import os, sys, json, time, subprocess

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

JAVA = r"C:\Program Files\Microsoft\jdk-21.0.7.6-hotspot\bin\java.exe"
ROOT = r"E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试"
VER = "1.20.1-Forge_47.4.13"
VDIR = os.path.join(ROOT, "versions", VER)
j = json.load(open(os.path.join(VDIR, f"{VER}.json"), encoding="utf-8"))
libs = j["libraries"]

def path_of(lib):
    p = lib.get("downloads", {}).get("artifact", {}).get("path")
    if p:
        return os.path.join(ROOT, "libraries", p.replace("/", os.sep))
    art = lib.get("name", "").split("@")[0]
    g, a, v, c = art.split(":")[:4] if len(art.split(":")) >= 4 else (art.split(":") + ["", "", ""])[:4]
    fn = f"{a}-{v}" + (f"-{c}" if c else "") + ".jar"
    return os.path.join(ROOT, "libraries", g.replace(".", os.sep), a, v, fn)

path_files, other = [], []
for lib in libs:
    if "classifiers" in lib.get("downloads", {}):
        n = lib["downloads"].get("natives", {})
        if n.get("windows"):
            path_files.append(os.path.join(ROOT, "libraries", n["windows"]["path"].replace("/", os.sep)))
        continue
    pth = path_of(lib)
    if lib.get("name", "").startswith("org.lwjgl") or lib.get("name", "").startswith("net.java.dev.jna"):
        (path_files if os.path.exists(pth) else other).append(pth)
    else:
        (path_files if os.path.exists(pth) else other).append(pth)

missing = [p for p in other if not os.path.exists(p)]
legacy_cp = [os.path.join(VDIR, f"{VER}.jar")] + [p for p in path_files if not p.endswith("minecraft-1.20.1-client.jar")]
cp = os.pathsep.join(legacy_cp)

natives = os.path.join(VDIR, f"{VER}-natives")
os.makedirs(natives, exist_ok=True)
mods_dir = os.path.join(VDIR, "mods")
mod_names = []
mod_paths = []
for f in sorted(os.listdir(mods_dir)):
    if f.endswith(".jar"):
        mod_names.append(f)
        mod_paths.append(os.path.join(ROOT, "libraries", "net", "minecraftforge", "securejarhandler") if False else os.path.join(mods_dir, f))

# 7 个 module-path jar
mp = []
for rel in [
    "cpw/mods/bootstraplauncher/1.1.2/bootstraplauncher-1.1.2.jar",
    "cpw/mods/securejarhandler/2.1.10/securejarhandler-2.1.10.jar",
    "org/ow2/asm/asm-commons/9.8/asm-commons-9.8.jar",
    "org/ow2/asm/asm-util/9.8/asm-util-9.8.jar",
    "org/ow2/asm/asm-analysis/9.8/asm-analysis-9.8.jar",
    "org/ow2/asm/asm-tree/9.8/asm-tree-9.8.jar",
    "org/ow2/asm/asm/9.8/asm-9.8.jar",
]:
    p = os.path.join(ROOT, "libraries", rel.replace("/", os.sep))
    if os.path.exists(p):
        mp.append(p)

cmd = [
    JAVA, f"-Djava.library.path={natives}", f"-Djna.tmpdir={natives}",
    f"-Dorg.lwjgl.system.SharedLibraryExtractPath={natives}",
    "-Dminecraft.launcher.brand=PCL", "-Dminecraft.launcher.version=408",
    f"-DlibraryDirectory={os.path.join(ROOT, 'libraries')}",
    "--add-opens=java.base/java.util.jar=cpw.mods.securejarhandler",
    "--add-opens=java.base/java.lang.invoke=cpw.mods.securejarhandler",
    "--add-exports=java.base/sun.security.util=cpw.mods.securejarhandler",
    "--add-exports=jdk.naming.dns/com.sun.jndi.dns=java.naming",
    "--module-path", ";".join(mp),
    "--add-modules", "ALL-MODULE-PATH",
    "-DignoreList=" + ",".join(mod_names + [f"{VER}.jar"]),
    "-Xmx4096m", "-XX:+UnlockExperimentalVMOptions", "-XX:+UseG1GC",
    "-XX:G1NewSizePercent=20", "-XX:G1ReservePercent=20", "-XX:G1HeapRegionSize=32M",
    "-XX:MaxGCPauseMillis=50", "-XX:+PerfDisableSharedMem",
    "-Dlog4j2.formatMsgNoLookups=true", "-Dstdout.encoding=utf-8", "-Dstderr.encoding=utf-8",
    "-cp", cp, j["mainClass"],
    "--username", "HuanHuiYu0304", "--version", VER,
    "--gameDir", VDIR,
    "--assetsDir", os.path.join(ROOT, "assets"),
    "--assetIndex", j.get("assetIndex", {}).get("id", "5"),
    "--uuid", "5ad69ee6db3e45fc83275494a0efa457", "--accessToken", "dummy",
    "--userType", "msa", "--versionType", "PCL",
    "--width", "854", "--height", "480",
    "--launchTarget", "forgeclient",
    "--fml.forgeVersion", "47.4.13", "--fml.mcVersion", "1.20.1",
    "--fml.forgeGroup", "net.minecraftforge", "--fml.mcpVersion", "20230612.114412",
]
print("missing libs:", len(missing), flush=True)

logfile = os.path.join(VDIR, "logs", "latest.log")
LOG = r"E:\GAME\MC-Pack\test-run-pcl.log"
with open(LOG, "w", encoding="utf-8") as f:
    p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=VDIR)

ok_sign = ["Sound engine started", "Created: 512x512x4 minecraft:textures/atlas/gui"]
bad_sign = ["Crash report", "A fatal error", "broken mod state", "EXCEPTION_ACCESS_VIOLATION"]
deadline = time.time() + 300
verdict = None
while time.time() < deadline:
    if p.poll() is not None:
        verdict = ("EXITED", p.returncode)
        break
    try:
        tail = open(logfile, encoding="utf-8", errors="replace").read()[-6000:]
    except Exception:
        tail = ""
    if any(s in tail for s in bad_sign):
        verdict = ("CRASH_SIGNAL", None)
        break
    if any(s in tail for s in ok_sign):
        verdict = ("RUNNING_OK", None)
        break
    time.sleep(2)
if verdict is None:
    verdict = ("TIMEOUT_STILL_RUNNING", None)
print("verdict:", verdict, flush=True)
if p.poll() is None:
    subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True)
    print("killed java", flush=True)
