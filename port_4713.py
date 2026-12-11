# -*- coding: utf-8 -*-
"""把 47.4.13 完整版本搬进测试目录，并补齐 libraries"""
import json, os, shutil

SRC = r'E:\GAME\MC-Pack\.minecraft'
DST = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
VER = '1.20.1-Forge_47.4.13'

src_v = os.path.join(SRC, 'versions', VER)
dst_v = os.path.join(DST, 'versions', VER)
os.makedirs(dst_v, exist_ok=True)

copied_v = 0
for fn in [VER + '.json', VER + '.jar']:
    s = os.path.join(src_v, fn)
    d = os.path.join(dst_v, fn)
    if os.path.exists(s) and not os.path.exists(d):
        shutil.copy2(s, d)
        copied_v += 1
print('version files copied:', copied_v)

j = json.load(open(os.path.join(src_v, VER + '.json'), encoding='utf-8'))
miss = []
for l in j['libraries']:
    a = l.get('downloads', {}).get('artifact')
    if not a or ':natives-' in l['name']:
        continue
    p = os.path.join(DST, 'libraries', a['path'])
    if not os.path.exists(p):
        sp = os.path.join(SRC, 'libraries', a['path'])
        if os.path.exists(sp):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            shutil.copy2(sp, p)
        else:
            miss.append(a['path'])
print('libraries copied, still missing:', len(miss))
for m in miss[:10]:
    print('  MISSING', m)
