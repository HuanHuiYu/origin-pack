import json, os, subprocess, time

BASE = r"E:\GAME\MC-Pack"
MC = os.path.join(BASE, ".minecraft")
VER = "1.20.1-Forge_47.4.13"
VDIR = os.path.join(MC, "versions", VER)
JAVA = r"E:\GAME\MC-Pack\jre17\jdk-17.0.21.1+2-jre\bin\java.exe"
LOG = os.path.join(BASE, "test-run.log")

j = json.load(open(os.path.join(VDIR, VER + ".json"), encoding="utf-8"))

libs, missing = [], []
for l in j["libraries"]:
    a = l.get("downloads", {}).get("artifact")
    if not a or ":natives-" in l["name"]:
        continue
    p = os.path.join(MC, "libraries", a["path"])
    (missing if not os.path.exists(p) else libs).append(a["path"] if not os.path.exists(p) else p)

jar = os.path.join(VDIR, VER + ".jar")
cp = ";".join([jar] + libs)
natives = os.path.join(VDIR, VER + "-natives")

WANT = {
    "cpw.mods:bootstraplauncher:1.1.2",
    "cpw.mods:securejarhandler:2.1.10",
    "org.ow2.asm:asm:9.8",
    "org.ow2.asm:asm-commons:9.8",
    "org.ow2.asm:asm-tree:9.8",
    "org.ow2.asm:asm-util:9.8",
    "org.ow2.asm:asm-analysis:9.8",
}
mod_paths = []
for l in j["libraries"]:
    if l["name"] in WANT:
        a = l.get("downloads", {}).get("artifact")
        if a:
            p = os.path.join(MC, "libraries", a["path"])
            if os.path.exists(p):
                mod_paths.append(p)
mod_names = [os.path.basename(p) for p in mod_paths]

repl = {
    "${auth_player_name}": "TestPlayer",
    "${version_name}": VER,
    "${game_directory}": MC,
    "${assets_root}": os.path.join(MC, "assets"),
    "${assets_index_name}": j["assetIndex"]["id"],
    "${auth_uuid}": "00000000000000000000000000000000",
    "${auth_access_token}": "0",
    "${clientid}": "0",
    "${auth_xuid}": "0",
    "${user_type}": "legacy",
    "${version_type}": "release",
}

game_args = []
for a in j["arguments"]["game"]:
    if isinstance(a, str):
        game_args.append(repl.get(a, a))

cmd = [
    JAVA, "-Xmx4G", "-XX:+UseG1GC", "-Xss1M",
]
OPENS_TARGET = "ALL-UNNAMED,cpw.mods.securejarhandler,cpw.mods.modlauncher,cpw.mods.bootstraplauncher"
for pkg in ["java.lang", "java.lang.invoke", "java.lang.reflect", "java.util",
            "java.util.jar", "java.util.zip", "java.nio", "java.io",
            "sun.nio.ch", "java.net"]:
    cmd += ["--add-opens", f"java.base/{pkg}={OPENS_TARGET}"]

cmd += [
    f"-Djava.library.path={natives}",
    f"-Djna.tmpdir={natives}",
    f"-Dorg.lwjgl.system.SharedLibraryExtractPath={natives}",
    "-Dminecraft.launcher.brand=dsh-mcpack",
    "-Dminecraft.launcher.version=0.1.0",
    "-Dfile.encoding=UTF-8",
    f"-DlibraryDirectory={os.path.join(MC, 'libraries')}",
    "--module-path", ";".join(mod_paths),
    "--add-modules", "ALL-MODULE-PATH",
    "-DignoreList=" + ",".join(mod_names + [os.path.basename(jar)]),
    "-cp", cp,
    j["mainClass"],
] + game_args

print("missing libs:", len(missing), flush=True)
for m in missing[:10]:
    print("  MISSING", m, flush=True)

with open(LOG, "w", encoding="utf-8") as f:
    p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=MC)

ok_sign = ["Created: 512x512x4 minecraft:textures/atlas/gui", "Sound engine started"]
bad_sign = ["Crash report", "A fatal error", "Failed to start the minecraft server"]

deadline = time.time() + 300
verdict = None
while time.time() < deadline:
    if p.poll() is not None:
        verdict = ("EXITED", p.returncode)
        break
    try:
        tail = open(LOG, encoding="utf-8", errors="replace").read()[-6000:]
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
print("---- log tail ----", flush=True)
tail = open(LOG, encoding="utf-8", errors="replace").read()[-4000:]
print(tail, flush=True)
if p.poll() is None:
    subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True)
    print("killed java", flush=True)

