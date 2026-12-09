# -*- coding: utf-8 -*-
"""把启航2.8(1.21.1 NeoForge) 的 mod 清单按 1.20.1 Forge 可用性分类"""
import os, re, json, sys, time, urllib.request, urllib.parse

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

OUT = r"E:\GAME\MC-Pack\check_result.txt"

D = r"E:\永幻系统\资源\游戏\mincareft\世界\新：模拟大都市\游戏（请查阅好版本号，此版本为2.7）\.minecraft\versions\新：模拟大都市：启航2.8\mods"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) mcpack/0.5"}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    for i in range(2):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            if i == 1:
                return None
            time.sleep(1.2)

def clean_name(f):
    n = f[:-4]
    n = re.sub(r"^\[[^\]]*\]\s*", "", n)
    n = re.sub(r"[-_ ]?(v?\d+\.\d+.*)$", "", n, flags=re.I)
    n = n.strip(" -_")
    return n

def search_1201(name):
    facets = json.dumps([["project_type:mod"], ["versions:1.20.1"], ["categories:forge"]])
    q = urllib.parse.quote(name)
    url = "https://api.modrinth.com/v2/search?query=%s&facets=%s&limit=3" % (q, urllib.parse.quote(facets))
    d = get(url)
    if not d or not d.get("hits"):
        return None
    for h in d["hits"]:
        t = (h["title"] or "").lower()
        if name.lower()[:6] in t or h["slug"].lower()[:6] in name.lower():
            return h["slug"] + " | " + h["title"] + " | " + str(h.get("license", ""))
    return None

files = sorted(f for f in os.listdir(D) if f.endswith(".jar"))
seen = {}
for f in files:
    n = clean_name(f)
    key = n.lower()
    if key not in seen:
        seen[key] = f

ok, no = [], []
for i, (n, f) in enumerate(sorted(seen.items())):
    r = search_1201(n)
    if r:
        ok.append((n, r))
    else:
        no.append(n)
    if i % 20 == 0:
        print("progress", i, "/", len(seen), flush=True)

print("\n==== 有 1.20.1 Forge 版 ====")
lines = []
for n, r in ok:
    lines.append("OK   %s -> %s" % (n, r))
lines.append("")
lines.append("==== 1.20.1 没找到 ====")
for n in no:
    lines.append("NO   %s" % n)
lines.append("")
lines.append("summary: ok=%d no=%d total=%d" % (len(ok), len(no), len(seen)))
open(OUT, "w", encoding="utf-8").write("\n".join(lines))
print("written:", OUT)
print("summary: ok=%d no=%d total=%d" % (len(ok), len(no), len(seen)))
