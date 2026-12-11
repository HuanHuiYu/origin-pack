# -*- coding: utf-8 -*-
"""完成 Forge 47.4.29 到 E:\GAME\.minecraft 的组装（原版 1.20.1 + 版本 json）"""
import zipfile, json, os, sys, urllib.request, ssl, shutil

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

INST = r"E:\GAME\MC-Pack\forge-47.4.29-installer.jar"
MC = r"E:\GAME\.minecraft"
LIB = os.path.join(MC, "libraries")
VER_ID = "1.20.1-Forge_47.4.29"
UA = {"User-Agent": "Mozilla/5.0"}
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


# 1) 检查库
missing = []
seen = set()
for l in prof.get("libraries", []) + ver.get("libraries", []):
    nm = l.get("name") or ""
    if not nm or nm.endswith("@zip") or nm in seen:
        continue
    seen.add(nm)
    p = os.path.join(LIB, art_path(nm))
    if not (os.path.exists(p) and os.path.getsize(p) > 100):
        missing.append(nm)
print("missing libs:", len(missing), missing)

# 2) 原版 1.20.1
van_dir = os.path.join(MC, "versions", "1.20.1")
os.makedirs(van_dir, exist_ok=True)
van_json = os.path.join(van_dir, "1.20.1.json")
van_jar = os.path.join(van_dir, "1.20.1.jar")
if not os.path.exists(van_json):
    req = urllib.request.Request("https://bmclapi2.bangbang93.com/version/1.20.1/json", headers=UA)
    data = urllib.request.urlopen(req, timeout=60, context=ctx).read()
    open(van_json, "wb").write(data)
    print("van json", len(data))
if not os.path.exists(van_jar):
    req = urllib.request.Request("https://bmclapi2.bangbang93.com/version/1.20.1/client", headers=UA)
    with urllib.request.urlopen(req, timeout=300, context=ctx) as r, open(van_jar, "wb") as f:
        shutil.copyfileobj(r, f)
    print("van jar", os.path.getsize(van_jar))

# 3) Forge 版本目录
fv = dict(ver)
fv["id"] = VER_ID
vdir = os.path.join(MC, "versions", VER_ID)
os.makedirs(vdir, exist_ok=True)
json.dump(fv, open(os.path.join(vdir, VER_ID + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
shutil.copyfile(van_jar, os.path.join(vdir, VER_ID + ".jar"))
print("version dir ready:", vdir)
print("files:", os.listdir(vdir))
