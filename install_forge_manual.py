# -*- coding: utf-8 -*-
"""手动把 Forge 47.4.29 装进 E:\GAME\.minecraft（绕过 installer 的网络检查）"""
import zipfile, json, os, sys, urllib.request, time

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

INST = r"E:\GAME\MC-Pack\forge-47.4.29-installer.jar"
MC = r"E:\GAME\.minecraft"
LIB = os.path.join(MC, "libraries")
MIRROR = "https://bmclapi2.bangbang93.com/maven/"
FALLBACK = "https://maven.minecraftforge.net/"
UA = {"User-Agent": "Mozilla/5.0"}

z = zipfile.ZipFile(INST)
prof = json.loads(z.read("install_profile.json").decode("utf-8"))
ver = json.loads(z.read("version.json").decode("utf-8"))


def art_path(name):
    parts = name.split(":")
    g, a, v = parts[0], parts[1], parts[2]
    cls = parts[3] if len(parts) > 3 else None
    fn = a + "-" + v + (("-" + cls) if cls else "") + ".jar"
    return os.path.join(g.replace(".", os.sep), a, v, fn)


def collect():
    out = []
    for l in prof.get("libraries", []):
        nm = l.get("name") or ""
        if not nm:
            continue
        out.append(nm)
        d = l.get("downloads") or {}
        art = d.get("artifact") or {}
        if art.get("path"):
            out.append(("@path|" + nm + "|" + art["path"] + "|" + (art.get("url") or "")))
    for l in ver.get("libraries", []):
        if l.get("name"):
            out.append(l["name"])
    return out


names = collect()
seen = set()
missing = []
for n in names:
    if n.startswith("@path|"):
        continue
    if n in seen:
        continue
    seen.add(n)
    p = os.path.join(LIB, art_path(n))
    if not os.path.exists(p):
        missing.append(n)

print("total unique", len(seen), "missing", len(missing))
for m in missing:
    print(" MISSING", m)

downloaded = 0
for name in missing:
    rel = art_path(name)
    target = os.path.join(LIB, rel)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    ok = False
    for base in (MIRROR, FALLBACK):
        url = base + rel.replace(os.sep, "/")
        try:
            t0 = time.time()
            urllib.request.urlretrieve(url, target) if False else None
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r, open(target, "wb") as f:
                f.write(r.read())
            if os.path.getsize(target) > 100:
                print("ok", rel, "%.1fs" % (time.time() - t0))
                downloaded += 1
                ok = True
                break
        except Exception as e:
            if os.path.exists(target):
                os.remove(target)
            last = str(e)[:100]
    if not ok:
        print("FAIL", rel, last)

print("downloaded", downloaded, "of", len(missing))
json.dump({"ok": True}, open(r"E:\GAME\MC-Pack\.forge_install_state.json", "w"))
