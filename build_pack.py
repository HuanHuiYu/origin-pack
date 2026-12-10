<<<<<<< HEAD
# -*- coding: utf-8 -*-
"""生成 Modrinth .mrpack 索引（1.20.1 Forge）。只写下载地址，不分发 jar。"""
import json, os, sys, time, urllib.request, urllib.parse, zipfile
import xml.etree.ElementTree as ET

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "dabaiyu-mcpack/0.1 (local build)"}
MC = "1.20.1"
LOADER = "forge"
ROOT = r"E:\GAME\MC-Pack"
BUILD = os.path.join(ROOT, "build")
OVR = os.path.join(ROOT, "overrides")

# CurseForge 上才有的模组：只写 forgecdn 直链，不打包 jar
EXTRA = [
    {
        "file": "solcarrot-1.20.1-1.15.1.jar",
        "url": "https://edge.forgecdn.net/files/4888/575/solcarrot-1.20.1-1.15.1.jar",
        "sha1": "f7fa1fd0c633b10f98d7f0f97766b95aac1a2dc0",
        "sha512": "fe329c46c6877924e02f88af125d0c3ca9638e6477cf71d3b398c2bcab7998808e4715c234782c0ffafd9a77b50f0915773d7731e8190375d2fd244e6a37921d",
        "size": 104185,
        "title": "Spice of Life: Carrot Edition",
    },
    {
        "file": "dragonmaid-1.2.8.jar",
        "url": "https://edge.forgecdn.net/files/9868/293/dragonmaid-1.2.8.jar",
        "sha1": "3711f7c5b65d3d52c83e642f0e4859a3928788ee",
        "sha512": "685716e6fbbee506214c48b45966b1c58ef9de11dbb6f4d2c80601f98fe0b469f86fa6279724860cbf3075fe0293a8a591c7c199da8f7225d9d0386e548d79f7",
        "size": 10497436,
        "title": "[IAF]: Dragon Maid Companion 龙女同伴",
    },
    {
        "file": "ftb-library-forge-2001.2.13.jar",
        "url": "https://edge.forgecdn.net/files/8226/927/ftb-library-forge-2001.2.13.jar",
        "sha1": "a5427d5ff07eb044144ed0b54308370d88bce17e",
        "sha512": "433c890fc64b31f140cdb92c6f03f78400bcc105229d1026dbbecb027ff75a8e2f94af5b1eef083d7cf3d37a9afa176731bc59cfeb771d01738353f9f1c113bf",
        "size": 780558,
        "title": "FTB Library (Forge)",
    },
    {
        "file": "ftb-quests-forge-2001.4.22.jar",
        "url": "https://edge.forgecdn.net/files/8078/538/ftb-quests-forge-2001.4.22.jar",
        "sha1": "70f3bd771ab3b5921ce1ff5f14166fab694ca1aa",
        "sha512": "7ffec667d4bb73e33e1815655361c93a7564d9040af937b26035bfa3cc26f6125962f173c623eb71cf949b0b0a49181a0459648007b3054e97150bd72fcc0bf8",
        "size": 1255469,
        "title": "FTB Quests",
    },
    {
        "file": "ftb-teams-forge-2001.3.2.jar",
        "url": "https://edge.forgecdn.net/files/7499/810/ftb-teams-forge-2001.3.2.jar",
        "sha1": "c49023f5d471aa1ba7fc624d2565fe9e82b7117e",
        "sha512": "45f8980fa1cfcb7cd772f6a03abb0ac680f7c502dc569839e325553dcaa9105148a2c27a214cd1f1131f6b06bca957f8dd01dfb4a1ccb8e13d49502513480cae",
        "size": 252579,
        "title": "FTB Teams",
    },
    {
        "file": "kaiju_calamity-1.0.0.jar",
        "url": "https://edge.forgecdn.net/files/6987/275/kaiju_calamity-1.0.0.jar",
        "sha1": "9dd0623cf3f41e89e699ff66ea7b75b7f1b8a097",
        "sha512": "4bbe6ba3bbdd63ba6b654bbd701b9f05af54570cc6b8e55e6e3757535349a5cd44531c6eb035f60191be526024d7b2ac2185fa40d53b953604ede2ae2822f7b7",
        "size": 27864977,
        "title": "Kaiju Calamity 怪兽浩劫",
    },
    {
        "file": "ZZ.JJThunder_To_The_Max_1.20.1_v0.2.0.jar",
        "url": "https://edge.forgecdn.net/files/5393/334/ZZ.JJThunder_To_The_Max_1.20.1_v0.2.0.jar",
        "sha1": "6d03410fa5ea72161868757cb3e09b60f868a80f",
        "sha512": "446d1318ce51aaa7177494984e5fc8cb7b73d8e1562c501a989607584588b602a044582e39059dd5b0f80701f164c69acef097a390fc036770fc05c59b6de2ea",
        "size": 108390,
        "title": "JJThunder To The Max",
    },
    {
        "file": "twilightforest-1.20.1-4.3.2508-universal.jar",
        "url": "https://edge.forgecdn.net/files/5468/648/twilightforest-1.20.1-4.3.2508-universal.jar",
        "sha1": "fa3b506a45d3e9c465551cd533fd50c899496e9f",
        "sha512": "340b42ca27cac8c011a97eff5999b675e5f7e13f9d5b035ca94767ce3868d2168dd3ad81448a2d5e7bdf06cf08ed6b4bcf90edf8df68e452d222448868aa6a7c",
        "size": 23332091,
        "title": "The Twilight Forest 暮色森林",
    },
    {
        "file": "AlwaysEat-5.2.jar",
        "url": "https://edge.forgecdn.net/files/3930/804/AlwaysEat-5.2.jar",
        "sha1": "250cafb62c3f73cce919a56899ebd94424036735",
        "sha512": "6456319e2353364b191835ae95618282c9175ee1e7b06e76bdcda49a38e4f660d971827bd4589e9ad3d3910bf85dcca92ea1c04ba7a9ba592af6c930b48db9b5",
        "size": 11372,
        "title": "AlwaysEat 吃不停",
    },
]

ROOTS = [
    # 优化
    "embeddium", "oculus", "modernfix", "ferrite-core", "entityculling",
    "immediatelyfast", "clumps", "attributefix",
    "entity-model-features", "entitytexturefeatures",
    # 界面/实用
    "jei", "mezzconfig", "jade", "xaeros-minimap", "xaeros-world-map", "appleskin",
    "libipn", "inventory-profiles-next", "controlling", "sophisticated-backpacks",
    "sophisticated-storage",
    "waystones", "torchmaster",
    # 科技 Create 系
    "create", "createaddition",
    "copycats", "create-connected", "create-diesel-generators",
    "create-enchantment-industry", "create-central-kitchen", "farmers-delight",
    "elytra-slot", "3dskinlayers", "fastleafdecay",
    # 能源/存储
    "powah", "pipez", "ae2",
    # 魔法
    "ars-nouveau", "irons-spells-n-spellbooks", "irons-lib", "ars-creo",
    "occultism", "botania",
    # 伙食与村庄
    "kaleidoscope-cookery", "maid-storage-manager", "maid-restaurant",
    "civillis", "civillis-technology-compatibility",
    "roadweaver", "village-horizons-plus",
    # 冒险
    "terralith", "geophilic", "tectonic", "lithostitched", "giant-natural-additions",
    "streams-reflowing", "particle-rain",
    "when-dungeons-arise", "yungs-better-dungeons",
    "yungs-better-mineshafts", "yungs-better-strongholds",
    "yungs-better-desert-temples", "yungs-better-witch-huts",
    "yungs-better-nether-fortresses",
    "better-combat", "simply-swords", "artifacts", "mowzies-mobs",
    "draconic-evolution", "codechicken-lib", "brandons-core",
    "slashblade-resharped", "simple-lucky-block", "freecam",
    # 冰火龙线 / 圣龙传说
    "ice-and-fire-dragons", "citadel", "saints-dragons",
    # 女仆线
    "touhou-little-maid", "tinkers-construct", "maidsconstruct",
    "patchouli",  # 龙女同伴(dragonmaid)的前置，必须显式带上
    # 生趣/装饰/键位
    "new-visual-keybing", "xplus-keyhints", "spawn-mod", "beadcraft",
    "ksyxis", "respawning-animals",
    # 从 1.21.1 包移植（换 1.20.1 版本）
    "alexs-mobs", "fowlplay", "overflowing-bars",
    "yacl", "architectury-api", "puzzles-lib",
    # 扩展模组（0.9.0）
    "create-new-age", "create-framed", "create_oxidized", "create-big-cannons",
    "create-railways-navigator", "dragonlib",
    "ars-additions", "ars-artifice", "ars-controle", "ars-caelum",
    "touhou-little-maid-spell", "spice-of-life-maid", "touhou-little-maid-heart-pact",
    "tlm-attributedisplay",
    "applied-energistics-2-wireless-terminals", "polymorphic-energistics",
    "extended-ae", "merequester",
    "aether-lost-content", "aether-enhanced-extinguishing", "aether-protect-your-moa",
    "the-twilight-forest-dungeons-villages", "twilight-treehouses",
    "irons-spellbooks-arcane-essence-blocks", "irons-spells-n-spellbooks-dynamic-skill-trees",
    "croptania", "butchery-alexs-mobs-addon",
    # 天境 / 生物群系（用户要求天境与暮色森林都加）
    "aether", "deep-aether", "biomes-o-plenty",
    # 生活与风貌扩充（用户"能加就加"）
    "immersive-aircraft", "exposure", "natures-compass", "carry-on",
    "construction-wand", "torcherino", "enchanting-infuser", "polymorph",
    "touhou-little-maid-epistalove", "oelib", "contact-loverekindled", "maidusehandcrank", "brewin-and-chewin",
    "thirst-was-taken", "immersive-melodies", "immersive-paintings",
    "dynamic-fps", "search-on-mcmod",
    # 乐事
    "coffee-delight", "corn-delight", "crabbers-delight", "cultural-delights",
    "cuisine-delight", "ends-delight", "fruits-delight", "more-delight",
    "mooncake-delight", "oceans-delight", "aquaculture-delight",
    "crate-delight", "ramadan-delight", "display-delight", "twilight-delight",
]

def get(url):
    req = urllib.request.Request(url, headers=UA)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            if attempt == 2:
                raise
            time.sleep(1.5)

def latest(slug):
    q = (API + "/project/" + slug + "/version?game_versions="
         + urllib.parse.quote('["1.20.1"]') + "&loaders=" + urllib.parse.quote('["forge"]'))
    return get(q)

def pick_file(v):
    prim = [f for f in v.get("files", []) if f.get("primary")]
    if prim:
        return prim[0]
    fs = [f for f in v.get("files", []) if not f["filename"].endswith("-sources.jar")]
    return fs[0] if fs else v["files"][0]

def forge_version():
    url = "https://maven.minecraftforge.net/net/minecraftforge/forge/maven-metadata.xml"
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            root = ET.fromstring(r.read())
        vs = [v.text for v in root.iter("version") if v.text and v.text.startswith("1.20.1-")]
        if not vs:
            return "47.4.29"
        def key(s):
            return tuple(int(x) for x in s.split("-")[1].split("."))
        return max(vs, key=key).split("-", 1)[1]
    except Exception as e:
        print("  forge metadata unavailable, fallback 47.4.29:", str(e)[:80])
        return "47.4.29"

def build():
    entries = {}       # project_id -> dict
    order = []
    queue = [(s, None) for s in ROOTS]
    warned = []
    while queue:
        slug, via = queue.pop(0)
        if slug in entries:
            continue
        try:
            vers = latest(slug)
        except Exception as e:
            warned.append(f"{slug}: 查询失败 {e}")
            continue
        if not vers:
            warned.append(f"{slug}: 没有 1.20.1 Forge 版本")
            continue
        v = vers[0]
        f = pick_file(v)
        pid = v["project_id"]
        entries[slug] = {
            "slug": slug, "pid": pid, "title": get(API + "/project/" + pid)["title"],
            "ver": v["version_number"], "file": f["filename"],
            "url": f["url"], "sha1": f["hashes"]["sha1"], "sha512": f["hashes"]["sha512"],
            "size": f["size"], "via": via,
        }
        order.append(slug)
        for d in v.get("dependencies", []):
            if d.get("dependency_type") != "required":
                continue
            dpid = d.get("project_id")
            if not dpid and d.get("version_id"):
                try:
                    dpid = get(API + "/version/" + d["version_id"]).get("project_id")
                except Exception:
                    dpid = None
            if not dpid:
                continue
            try:
                p = get(API + "/project/" + dpid)
            except Exception:
                warned.append(f"{slug}: 依赖 {dpid} 查不到")
                continue
            queue.append((p["slug"], slug))
        time.sleep(0.06)

    files = []
    for s in order:
        e = entries[s]
        files.append({
            "path": "mods/" + e["file"],
            "hashes": {"sha1": e["sha1"], "sha512": e["sha512"]},
            "env": {"client": "required", "server": "required"},
            "downloads": [e["url"]],
            "fileSize": e["size"],
        })
    for x in EXTRA:
        files.append({
            "path": "mods/" + x["file"],
            "hashes": {"sha1": x["sha1"], "sha512": x["sha512"]},
            "env": {"client": "required", "server": "required"},
            "downloads": [x["url"]],
            "fileSize": x["size"],
        })

    fv = forge_version()
    index = {
        "formatVersion": 1,
        "game": "minecraft",
        "versionId": "0.1.0",
        "name": "起点 Origin",
        "summary": "Create 主线 + Ars/神秘学/植物魔法 + 冰火龙女 + 森罗厨房 + 村庄道路 + 任务书，1.20.1 Forge",
        "files": files,
        "dependencies": {"minecraft": MC, "forge": fv},
    }

    os.makedirs(BUILD, exist_ok=True)
    idx_path = os.path.join(BUILD, "modrinth.index.json")
    with open(idx_path, "w", encoding="utf-8") as fh:
        json.dump(index, fh, ensure_ascii=False, indent=2)

    mrpack = os.path.join(BUILD, "mcpack-%s.mrpack" % index["versionId"])
    with zipfile.ZipFile(mrpack, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("modrinth.index.json", json.dumps(index, ensure_ascii=False, indent=2))
        if os.path.isdir(OVR):
            for dp, _, fn in os.walk(OVR):
                for n in fn:
                    p = os.path.join(dp, n)
                    z.write(p, "overrides/" + os.path.relpath(p, OVR).replace("\\", "/"))

    total = sum(e["size"] for e in entries.values()) + sum(x["size"] for x in EXTRA)
    print(f"[ok] mods={len(entries) + len(EXTRA)} (modrinth={len(entries)} extra={len(EXTRA)}) forge={fv} total={total/1024/1024:.1f}MB")
    print(f"[ok] mrpack={mrpack} ({os.path.getsize(mrpack)/1024/1024:.2f}MB)")
    if warned:
        print("[warn]")
        for w in warned:
            print("  -", w)
    for s in order:
        e = entries[s]
        tag = f" <- {e['via']}" if e["via"] else ""
        print(f"{s}|{e['ver']}|{e['size']/1024/1024:.2f}MB{tag}")

if __name__ == "__main__":
    build()
=======
# -*- coding: utf-8 -*-
"""生成 Modrinth .mrpack 索引（1.20.1 Forge）。只写下载地址，不分发 jar。"""
import json, os, sys, time, urllib.request, urllib.parse, zipfile
import xml.etree.ElementTree as ET

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "dabaiyu-mcpack/0.1 (local build)"}
MC = "1.20.1"
LOADER = "forge"
ROOT = r"E:\GAME\MC-Pack"
BUILD = os.path.join(ROOT, "build")
OVR = os.path.join(ROOT, "overrides")

# CurseForge 上才有的模组：只写 forgecdn 直链，不打包 jar
EXTRA = [
    {
        "file": "dragonmaid-1.2.8.jar",
        "url": "https://edge.forgecdn.net/files/9868/293/dragonmaid-1.2.8.jar",
        "sha1": "3711f7c5b65d3d52c83e642f0e4859a3928788ee",
        "sha512": "685716e6fbbee506214c48b45966b1c58ef9de11dbb6f4d2c80601f98fe0b469f86fa6279724860cbf3075fe0293a8a591c7c199da8f7225d9d0386e548d79f7",
        "size": 10497436,
        "title": "[IAF]: Dragon Maid Companion 龙女同伴",
    },
    {
        "file": "ftb-library-forge-2001.2.13.jar",
        "url": "https://edge.forgecdn.net/files/8226/927/ftb-library-forge-2001.2.13.jar",
        "sha1": "a5427d5ff07eb044144ed0b54308370d88bce17e",
        "sha512": "433c890fc64b31f140cdb92c6f03f78400bcc105229d1026dbbecb027ff75a8e2f94af5b1eef083d7cf3d37a9afa176731bc59cfeb771d01738353f9f1c113bf",
        "size": 780558,
        "title": "FTB Library (Forge)",
    },
    {
        "file": "ftb-quests-forge-2001.4.22.jar",
        "url": "https://edge.forgecdn.net/files/8078/538/ftb-quests-forge-2001.4.22.jar",
        "sha1": "70f3bd771ab3b5921ce1ff5f14166fab694ca1aa",
        "sha512": "7ffec667d4bb73e33e1815655361c93a7564d9040af937b26035bfa3cc26f6125962f173c623eb71cf949b0b0a49181a0459648007b3054e97150bd72fcc0bf8",
        "size": 1255469,
        "title": "FTB Quests",
    },
    {
        "file": "ftb-teams-forge-2001.3.2.jar",
        "url": "https://edge.forgecdn.net/files/7499/810/ftb-teams-forge-2001.3.2.jar",
        "sha1": "c49023f5d471aa1ba7fc624d2565fe9e82b7117e",
        "sha512": "45f8980fa1cfcb7cd772f6a03abb0ac680f7c502dc569839e325553dcaa9105148a2c27a214cd1f1131f6b06bca957f8dd01dfb4a1ccb8e13d49502513480cae",
        "size": 252579,
        "title": "FTB Teams",
    },
]

ROOTS = [
    # 优化
    "embeddium", "oculus", "modernfix", "ferrite-core", "entityculling",
    "immediatelyfast", "clumps", "attributefix",
    # 界面/实用
    "jei", "jade", "xaeros-minimap", "xaeros-world-map", "appleskin",
    "mouse-tweaks", "controlling", "sophisticated-backpacks",
    "waystones", "torchmaster",
    # 科技 Create 系
    "create", "createaddition",
    "copycats", "create-connected", "create-diesel-generators",
    "create-enchantment-industry", "create-central-kitchen", "farmers-delight",
    # 能源/存储
    "powah", "pipez", "ae2",
    # 魔法
    "ars-nouveau", "irons-spells-n-spellbooks", "irons-lib", "ars-creo",
    "occultism", "botania",
    # 伙食与村庄
    "kaleidoscope-cookery", "maid-storage-manager", "maid-restaurant",
    "civillis", "civillis-technology-compatibility",
    "roadweaver", "village-horizons-plus",
    # 冒险
    "terralith", "when-dungeons-arise", "yungs-better-dungeons",
    "yungs-better-mineshafts", "yungs-better-strongholds",
    "yungs-better-desert-temples", "yungs-better-witch-huts",
    "yungs-better-nether-fortresses",
    "better-combat", "simply-swords", "artifacts",
    # 冰火龙线
    "ice-and-fire-dragons", "citadel",
    # 女仆线
    "touhou-little-maid", "tinkers-construct", "maidsconstruct",
    "patchouli",  # 龙女同伴(dragonmaid)的前置，必须显式带上
    # 生趣/装饰/键位
    "new-visual-keybing", "spawn-mod", "beadcraft",
    # 从 1.21.1 包移植（换 1.20.1 版本）
    "alexs-mobs", "fowlplay", "overflowing-bars",
    "yacl", "architectury-api", "puzzles-lib",
]

def get(url):
    req = urllib.request.Request(url, headers=UA)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            if attempt == 2:
                raise
            time.sleep(1.5)

def latest(slug):
    q = (API + "/project/" + slug + "/version?game_versions="
         + urllib.parse.quote('["1.20.1"]') + "&loaders=" + urllib.parse.quote('["forge"]'))
    return get(q)

def pick_file(v):
    prim = [f for f in v.get("files", []) if f.get("primary")]
    if prim:
        return prim[0]
    fs = [f for f in v.get("files", []) if not f["filename"].endswith("-sources.jar")]
    return fs[0] if fs else v["files"][0]

def forge_version():
    url = "https://maven.minecraftforge.net/net/minecraftforge/forge/maven-metadata.xml"
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            root = ET.fromstring(r.read())
        vs = [v.text for v in root.iter("version") if v.text and v.text.startswith("1.20.1-")]
        if not vs:
            return "47.4.29"
        def key(s):
            return tuple(int(x) for x in s.split("-")[1].split("."))
        return max(vs, key=key).split("-", 1)[1]
    except Exception as e:
        print("  forge metadata unavailable, fallback 47.4.29:", str(e)[:80])
        return "47.4.29"

def build():
    entries = {}       # project_id -> dict
    order = []
    queue = [(s, None) for s in ROOTS]
    warned = []
    while queue:
        slug, via = queue.pop(0)
        if slug in entries:
            continue
        try:
            vers = latest(slug)
        except Exception as e:
            warned.append(f"{slug}: 查询失败 {e}")
            continue
        if not vers:
            warned.append(f"{slug}: 没有 1.20.1 Forge 版本")
            continue
        v = vers[0]
        f = pick_file(v)
        pid = v["project_id"]
        entries[slug] = {
            "slug": slug, "pid": pid, "title": get(API + "/project/" + pid)["title"],
            "ver": v["version_number"], "file": f["filename"],
            "url": f["url"], "sha1": f["hashes"]["sha1"], "sha512": f["hashes"]["sha512"],
            "size": f["size"], "via": via,
        }
        order.append(slug)
        for d in v.get("dependencies", []):
            if d.get("dependency_type") != "required":
                continue
            dpid = d.get("project_id")
            if not dpid and d.get("version_id"):
                try:
                    dpid = get(API + "/version/" + d["version_id"]).get("project_id")
                except Exception:
                    dpid = None
            if not dpid:
                continue
            try:
                p = get(API + "/project/" + dpid)
            except Exception:
                warned.append(f"{slug}: 依赖 {dpid} 查不到")
                continue
            queue.append((p["slug"], slug))
        time.sleep(0.06)

    files = []
    for s in order:
        e = entries[s]
        files.append({
            "path": "mods/" + e["file"],
            "hashes": {"sha1": e["sha1"], "sha512": e["sha512"]},
            "env": {"client": "required", "server": "required"},
            "downloads": [e["url"]],
            "fileSize": e["size"],
        })
    for x in EXTRA:
        files.append({
            "path": "mods/" + x["file"],
            "hashes": {"sha1": x["sha1"], "sha512": x["sha512"]},
            "env": {"client": "required", "server": "required"},
            "downloads": [x["url"]],
            "fileSize": x["size"],
        })

    fv = forge_version()
    index = {
        "formatVersion": 1,
        "game": "minecraft",
        "versionId": "0.5.0",
        "name": "起点 Origin",
        "summary": "Create 主线 + Ars/神秘学/植物魔法 + 冰火龙女 + 森罗厨房 + 村庄道路 + 任务书，1.20.1 Forge",
        "files": files,
        "dependencies": {"minecraft": MC, "forge": fv},
    }

    os.makedirs(BUILD, exist_ok=True)
    idx_path = os.path.join(BUILD, "modrinth.index.json")
    with open(idx_path, "w", encoding="utf-8") as fh:
        json.dump(index, fh, ensure_ascii=False, indent=2)

    mrpack = os.path.join(BUILD, "mcpack-0.5.0.mrpack")
    with zipfile.ZipFile(mrpack, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("modrinth.index.json", json.dumps(index, ensure_ascii=False, indent=2))
        if os.path.isdir(OVR):
            for dp, _, fn in os.walk(OVR):
                for n in fn:
                    p = os.path.join(dp, n)
                    z.write(p, "overrides/" + os.path.relpath(p, OVR).replace("\\", "/"))

    total = sum(e["size"] for e in entries.values()) + sum(x["size"] for x in EXTRA)
    print(f"[ok] mods={len(entries) + len(EXTRA)} (modrinth={len(entries)} extra={len(EXTRA)}) forge={fv} total={total/1024/1024:.1f}MB")
    print(f"[ok] mrpack={mrpack} ({os.path.getsize(mrpack)/1024/1024:.2f}MB)")
    if warned:
        print("[warn]")
        for w in warned:
            print("  -", w)
    for s in order:
        e = entries[s]
        tag = f" <- {e['via']}" if e["via"] else ""
        print(f"{s}|{e['ver']}|{e['size']/1024/1024:.2f}MB{tag}")

if __name__ == "__main__":
    build()
>>>>>>> 7b23136 (0.5.0: 89 mods - restore occultism/botania, add cookery, maid restaurant/storage, civillis, roadweaver, village horizons)
