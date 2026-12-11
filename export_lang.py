# -*- coding: utf-8 -*-
"""导出缺中文模组的 en_us.json 到 lang_src 目录"""
import os, re, json, zipfile, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

TEST = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
MODS = os.path.join(TEST, 'mods')
OUTDIR = r'E:\GAME\MC-Pack\lang_src'
os.makedirs(OUTDIR, exist_ok=True)

TARGETS = set("""balm caelus citadel dragonlib geckolib guideme tectonic terrablender
betterfortresses betterwitchhuts betterdeserttemples bettermineshafts betterstrongholds
croptania aether_protect_your_moa aether_enhanced_extinguishing giant_natural_additions
kaiju_calamity kc carryon arcaneessenceblock simpleluckyblock simplytooltips irons_lib
codechickenlib damage_tester""".split())

for f in sorted(os.listdir(MODS)):
    if not f.endswith('.jar'):
        continue
    p = os.path.join(MODS, f)
    try:
        with zipfile.ZipFile(p) as z:
            for n in z.namelist():
                m = re.match(r'assets/([^/]+)/lang/en_us\.json$', n)
                if not m:
                    continue
                ns = m.group(1)
                if ns not in TARGETS:
                    continue
                d = json.loads(z.read(n).decode('utf-8', errors='replace'))
                dst = os.path.join(OUTDIR, ns + '.json')
                with open(dst, 'w', encoding='utf-8') as fh:
                    json.dump(d, fh, ensure_ascii=False, indent=1, sort_keys=True)
                print(ns, len(d), '->', dst)
    except Exception as e:
        print('ERR', f, str(e)[:60])
