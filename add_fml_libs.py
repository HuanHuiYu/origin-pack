# -*- coding: utf-8 -*-
"""给改编 json 补 47.4.29 的 fmlcore/javafmllanguage/lowcodelanguage/mclanguage 库"""
import json, os, shutil

TEST = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
PCL = r'E:\GAME\.minecraft'
JP = os.path.join(TEST, 'versions', '1.20.1-Forge_47.4.29', '1.20.1-Forge_47.4.29.json')

extra = []
for name in ['fmlcore', 'javafmllanguage', 'lowcodelanguage', 'mclanguage']:
    rel = 'net/minecraftforge/%s/1.20.1-47.4.29/%s-1.20.1-47.4.29.jar' % (name, name)
    extra.append(('net.minecraftforge:%s:1.20.1-47.4.29' % name, rel))

for root in (TEST, PCL):
    p = os.path.join(root, 'versions', '1.20.1-Forge_47.4.29', '1.20.1-Forge_47.4.29.json')
    if not os.path.exists(p):
        continue
    j = json.load(open(p, encoding='utf-8'))
    have = {l['name'] for l in j['libraries']}
    added = 0
    for name, rel in extra:
        if name in have:
            continue
        # 确保 jar 到位
        d = os.path.join(root, 'libraries', rel)
        if not os.path.exists(d):
            for base in (PCL,):
                sp = os.path.join(base, 'libraries', rel)
                if os.path.exists(sp):
                    os.makedirs(os.path.dirname(d), exist_ok=True)
                    shutil.copy2(sp, d)
                    break
        if os.path.exists(d):
            j['libraries'].append({
                'name': name,
                'downloads': {'artifact': {'path': rel, 'url': ''}},
            })
            added += 1
    json.dump(j, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(os.path.basename(os.path.dirname(root)), 'added:', added, '| total libs:', len(j['libraries']))
