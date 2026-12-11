# -*- coding: utf-8 -*-
"""给 1.20.1-Forge_47.4.29.json 补 jopt-simple（PCL 生成的 json 缺这一条，导致 module jopt.simple not found）"""
import json, hashlib, os

jar = r'E:\GAME\.minecraft\libraries\net\sf\jopt-simple\jopt-simple\5.0.4\jopt-simple-5.0.4.jar'
data = open(jar, 'rb').read()
sha1 = hashlib.sha1(data).hexdigest()
entry = {
    "downloads": {"artifact": {
        "path": "net/sf/jopt-simple/jopt-simple/5.0.4/jopt-simple-5.0.4.jar",
        "sha1": sha1,
        "size": len(data),
        "url": "https://maven.minecraftforge.net/net/sf/jopt-simple/jopt-simple/5.0.4/jopt-simple-5.0.4.jar"
    }},
    "name": "net.sf.jopt-simple:jopt-simple:5.0.4"
}

targets = [
    r'E:\GAME\.minecraft\versions\1.20.1-Forge_47.4.29\1.20.1-Forge_47.4.29.json',
    r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试\versions\1.20.1-Forge_47.4.29\1.20.1-Forge_47.4.29.json',
]
for jp in targets:
    if not os.path.exists(jp):
        print('missing', jp)
        continue
    j = json.load(open(jp, encoding='utf-8'))
    if any('jopt' in l['name'] for l in j['libraries']):
        print('already', jp)
        continue
    j['libraries'].insert(0, entry)
    with open(jp, 'w', encoding='utf-8') as f:
        json.dump(j, f, ensure_ascii=False, indent=4)
    print('patched', jp, 'libs', len(j['libraries']), 'sha1', sha1[:12])
