import json, os, subprocess, time, sys

MC = r"E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试"
VER = "1.20.1-Forge_47.4.13"
VDIR = os.path.join(MC, "versions", VER)
JAVA = r"E:\GAME\MC-Pack\jre17\jdk-17.0.21.1+2-jre\bin\java.exe"
LOG = os.path.join(MC, "..", "test-run.log")
LOG = os.path.abspath(os.path.join(MC, "logs", "test-run.log"))

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

j = json.load(open(os.path.join(VDIR, VER + ".json"), encoding="utf-8"))

libs, missing = [], []
for l in j["libraries"]:
    a = l.get("downloads", {}).get("artifact")
    if not a or ":natives-" in l["name"]:
        continue
    p = os.path.join(MC, "libraries", a["path"])
    if os.path.exists(p):
        libs.append(os.path.relpath(p, MC))
    else:
        missing.append(a["path"])

jar = os.path.join(VDIR, VER + ".jar")
jar_rel = os.path.relpath(jar, MC)
cp = ";".join([jar_rel] + libs)
natives = os.path.join(VDIR, VER + "-natives")
os.makedirs(natives, exist_ok=True)

mod_paths = []
for l in j["libraries"]:
    n = l["name"]
    if any(k in n for k in ["cpw.mods:bootstraplauncher", "cpw.mods:securejarhandler",
                            "org.ow2.asm:asm"]):
        a = l.get("downloads", {}).get("artifact")
        p = os.path.join(MC, "libraries", a["path"])
        if os.path.exists(p):
            mod_paths.append(os.path.relpath(p, MC))
mod_names = [os.path.basename(p) for p in mod_paths]

repl = {
    "${auth_player_name}": "TestPlayer",
    "${version_name}": VER,
    "${game_directory}": MC,
    "${assets_root}": os.path.join(MC, "assets"),
    "${assets_index_name}": j.get("assetIndex", {}).get("id", "5"),
    "${auth_uuid}": "00000000000000000000000000000000",
    "${auth_access_token}": "0",
    "${clientid}": "0",
    "${auth_xuid}": "0",
    "${user_type}": "legacy",
    "${version_type}": "release",
}
game_args = [repl.get(a, a) for a in j["arguments"]["game"] if isinstance(a, str)]

cmd = [JAVA, "-Xmx4G", "-XX:+UseG1GC", "-Xss1M"]
TARGET = "ALL-UNNAMED,cpw.mods.securejarhandler,cpw.mods.modlauncher,cpw.mods.bootstraplauncher"
for pkg in ["java.lang", "java.lang.invoke", "java.lang.reflect", "java.util",
            "java.util.jar", "java.util.zip", "java.nio", "java.io", "sun.nio.ch", "java.net"]:
    cmd += ["--add-opens", "java.base/%s=%s" % (pkg, TARGET)]
cmd += [
    "-Djava.library.path=%s" % natives,
    "-Djna.tmpdir=%s" % natives,
    "-Dorg.lwjgl.system.SharedLibraryExtractPath=%s" % natives,
    "-Dminecraft.launcher.brand=dsh-mcpack",
    "-Dminecraft.launcher.version=0.1.0",
    "-Dfile.encoding=UTF-8",
    "-DlibraryDirectory=%s" % os.path.join(MC, "libraries"),
    "--module-path", ";".join(mod_paths),
    "--add-modules", "ALL-MODULE-PATH",
    "-DignoreList=" + ",".join(mod_names + [os.path.basename(jar)]),
    "-cp", cp,
    j["mainClass"],
] + game_args

print("missing libs:", len(missing), "| cp:", len(libs) + 1, "| mod_paths:", len(mod_paths), flush=True)

logfile = os.path.join(MC, "logs", "latest.log")
with open(LOG, "w", encoding="utf-8") as f:
    p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=MC)

ok_sign = ["Sound engine started", "Created: 512x512x4 minecraft:textures/atlas/gui"]
bad_sign = ["Crash report", "A fatal error", "broken mod state"]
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
    if any(s in tail for s in ok_sign):
        verdict = ("RUNNING_OK", None)
        break
    if any(s in tail for s in bad_sign):
        verdict = ("CRASH_SIGNAL", None)
        break
    time.sleep(2)
if verdict is None:
    verdict = ("TIMEOUT_STILL_RUNNING", None)

print("verdict:", verdict, flush=True)
tail = open(logfile, encoding="utf-8", errors="replace").read()[-2500:]
print(tail, flush=True)
if p.poll() is None:
    subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True)
    print("killed java", flush=True)
