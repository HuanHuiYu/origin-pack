# -*- coding: utf-8 -*-
"""筛出真正有界面文本（有 en_us.lang）但缺中文的模组"""
import os, re, json, zipfile, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

TEST = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
MODS = os.path.join(TEST, 'mods')
CFPA = os.path.join(TEST, 'resourcepacks', 'CFPA-1.20-Translation.zip')
VM = os.path.join(TEST, 'resourcepacks', 'VM-Chinese-Mods-Translation.zip')
OUT = r'E:\GAME\MC-Pack\check_lang_text.txt'


def zh_namespaces(zip_path):
    s = set()
    if os.path.exists(zip_path):
        with zipfile.ZipFile(zip_path) as z:
            for n in z.namelist():
                m = re.match(r'assets/([^/]+)/lang/zh_cn\.json$', n)
                if m:
                    s.add(m.group(1).lower())
    return s


def info(path):
    zh, en, ids = set(), set(), []
    try:
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                m = re.match(r'assets/([^/]+)/lang/(zh_cn|en_us)\.json$', n)
                if m:
                    (zh if m.group(2) == 'zh_cn' else en).add(m.group(1).lower())
                if n == 'META-INF/mods.toml' or n.endswith('/mods.toml'):
                    try:
                        t = z.read(n).decode('utf-8', errors='replace')
                        ids += re.findall(r'modId\s*=\s*"([^"]+)"', t)
                    except Exception:
                        pass
    except Exception:
        pass
    return ids, zh, en


cfpa = zh_namespaces(CFPA)
vm = zh_namespaces(VM)
need, no_text = [], []
for f in sorted(os.listdir(MODS)):
    if not f.endswith('.jar'):
        continue
    p = os.path.join(MODS, f)
    ids, zh, en = info(p)
    mid = (ids[0] if ids else '').lower()
    has_text = bool(en)
    covered = bool(zh) or mid in cfpa or mid in vm or any(x.lower() in cfpa or x.lower() in vm for x in ids)
    if covered:
        continue
    if has_text:
        need.append((f, mid, len(en), sorted(en)[:3]))
    else:
        no_text.append((f, mid))

lines = []
lines.append('有英文文本但缺中文: %d' % len(need))
for f, mid, n, sample in need:
    lines.append('%s | modid=%s | en_ns=%s' % (f, mid, sample))
lines.append('')
lines.append('无界面文本（前置/优化/地形，无需汉化）: %d' % len(no_text))
for f, mid in no_text:
    lines.append('%s | %s' % (mid, f))
open(OUT, 'w', encoding='utf-8').write('\n'.join(lines))
print('need:', len(need), '| no_text:', len(no_text))
