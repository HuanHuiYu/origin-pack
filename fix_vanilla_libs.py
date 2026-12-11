# -*- coding: utf-8 -*-
"""补齐原版 1.20.1 libraries（BMCLAPI）"""
import json, os, sys, urllib.request, ssl, time

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

MC = r"E:\GAME\.minecraft"
LIB = os.path.join(MC, "libraries")
VAN = os.path.join(MC, "versions", "1.20.1", "1.20.1.json")
UA = {"User-Agent": "Mozilla/5.0"}
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
BASES = ["https://bmclapi2.bangbang93.com/maven/", "https://libraries.minecraft.net/"]

v = json.load(open(VAN, encoding="utf-8"))


def path_of(l):
    d = l.get("downloads") or {}
    a = d.get("artifact") or {}
    if a.get("path"):
        return a["path"], a.get("url")
    nm = l.get("name", "")
    parts = nm.split(":")
    if len(parts) < 3:
        return None, None
    g, ar, ver = parts[0], parts[1], parts[2]
    cls = parts[3] if len(parts) > 3 else None
    fn = ar + "-" + ver + (("-" + cls) if cls else "") + ".jar"
    return os.path.join(g.replace(".", os.sep), ar, ver, fn), None


missing = []
for l in v.get("libraries", []):
    p, _ = path_of(l)
    if not p:
        continue
    full = os.path.join(LIB, p.replace("/", os.sep))
    if not (os.path.exists(full) and os.path.getsize(full) > 100):
        missing.append((l.get("name"), p))

print("van missing", len(missing))
for nm, p in missing[:8]:
    print(" ", nm)

for nm, p in missing:
    rel = p.replace("\\", "/")
    target = os.path.join(LIB, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(target), exist_ok=True)
    ok = False
    for attempt in range(4):
        for base in BASES:
            try:
                req = urllib.request.Request(base + rel, headers=UA)
                with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
                    data = r.read()
                if len(data) > 100:
                    open(target, "wb").write(data)
                    print("ok", rel, len(data))
                    ok = True
                    break
            except Exception:
                pass
        if ok:
            break
        time.sleep(1)
    if not ok:
        print("FAIL", rel)
print("done")
