# -*- coding: utf-8 -*-
"""重试下载 Forge 47.4.29 缺失库（多轮重试）"""
import zipfile, json, os, sys, urllib.request, time, ssl

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

INST = r"E:\GAME\MC-Pack\forge-47.4.29-installer.jar"
LIB = r"E:\GAME\.minecraft\libraries"
BASES = [
    "https://bmclapi2.bangbang93.com/maven/",
    "https://maven.minecraftforge.net/",
]
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

z = zipfile.ZipFile(INST)
prof = json.loads(z.read("install_profile.json").decode("utf-8"))
ver = json.loads(z.read("version.json").decode("utf-8"))


def art_path(name):
    parts = name.split(":")
    g, a, v = parts[0], parts[1], parts[2]
    cls = parts[3] if len(parts) > 3 else None
    fn = a + "-" + v + (("-" + cls) if cls else "") + ".jar"
    return os.path.join(g.replace(".", os.sep), a, v, fn)


wanted = []
for l in prof.get("libraries", []) + ver.get("libraries", []):
    nm = l.get("name") or ""
    if not nm or nm.endswith("@zip"):
        continue
    wanted.append(nm)
wanted = sorted(set(wanted))

todo = []
for nm in wanted:
    p = os.path.join(LIB, art_path(nm))
    if not (os.path.exists(p) and os.path.getsize(p) > 100):
        todo.append(nm)

print("todo", len(todo))
for nm in todo:
    rel = art_path(nm).replace(os.sep, "/")
    target = os.path.join(LIB, art_path(nm))
    os.makedirs(os.path.dirname(target), exist_ok=True)
    ok = False
    for attempt in range(6):
        for base in BASES:
            try:
                req = urllib.request.Request(base + rel, headers=UA)
                with urllib.request.urlopen(req, timeout=40, context=ctx) as r:
                    data = r.read()
                if len(data) > 100:
                    open(target, "wb").write(data)
                    print("ok", nm, len(data))
                    ok = True
                    break
            except Exception as e:
                last = str(e)[:60]
        if ok:
            break
        time.sleep(2)
    if not ok:
        print("FAIL", nm, last)
print("done")
