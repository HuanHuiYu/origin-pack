# -*- coding: utf-8 -*-
"""继续给 1.20.1-Forge_47.4.29.json 补 log4j-api / log4j-core（PCL 生成的 json 库列表残缺）"""
import json, hashlib, os

BASE = r'E:\GAME\.minecraft\libraries'
WANT = [
    ("org.apache.logging.log4j:log4j-api:2.19.0",
     "org/apache/logging/log4j/log4j-api/2.19.0/log4j-api-2.19.0.jar",
     "https://maven.minecraftforge.net/org/apache/logging/log4j/log4j-api/2.19.0/log4j-api-2.19.0.jar"),
    ("org.apache.logging.log4j:log4j-core:2.19.0",
     "org/apache/logging/log4j/log4j-core/2.19.0/log4j-core-2.19.0.jar",
     "https://maven.minecraftforge.net/org/apache/logging/log4j/log4j-core/2.19.0/log4j-core-2.19.0.jar"),
]

targets = [
    r'E:\GAME\.minecraft\versions\1.20.1-Forge_47.4.29\1.20.1-Forge_47.4.29.json',
    r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试\versions\1.20.1-Forge_47.4.29\1.20.1-Forge_47.4.29.json',
]

for jp in targets:
    if not os.path.exists(jp):
        print('missing', jp)
        continue
    j = json.load(open(jp, encoding='utf-8'))
    have = {l['name'] for l in j['libraries']}
    added = 0
    for name, rel, url in WANT:
        if name in have:
            continue
        p = os.path.join(BASE, rel.replace('/', '\\'))
        if not os.path.exists(p):
            print('jar missing', p)
            continue
        data = open(p, 'rb').read()
        j['libraries'].append({
            "downloads": {"artifact": {
                "path": rel,
                "sha1": hashlib.sha1(data).hexdigest(),
                "size": len(data),
                "url": url
            }},
            "name": name
        })
        added += 1
    with open(jp, 'w', encoding='utf-8') as f:
        json.dump(j, f, ensure_ascii=False, indent=4)
    print('patched', os.path.basename(os.path.dirname(jp)), 'added', added, 'libs now', len(j['libraries']))
