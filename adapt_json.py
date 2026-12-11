# -*- coding: utf-8 -*-
"""把 47.4.13 的完整 json 改编成 47.4.29，补齐全部库，写进测试目录和 PCL 目录"""
import json, os, shutil

BASE = r'E:\GAME\MC-Pack\.minecraft'
TEST = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
PCL = r'E:\GAME\.minecraft'

src_json = os.path.join(BASE, 'versions', '1.20.1-Forge_47.4.13', '1.20.1-Forge_47.4.13.json')
j = json.load(open(src_json, encoding='utf-8'))

j['id'] = '1.20.1-Forge_47.4.29'
j['version'] = '1.20.1-Forge_47.4.29'

REPL = {
    'net.minecraftforge:fmlloader:1.20.1-47.4.13': 'net.minecraftforge:fmlloader:1.20.1-47.4.29',
    'net.minecraftforge:fmlearlydisplay:1.20.1-47.4.13': 'net.minecraftforge:fmlearlydisplay:1.20.1-47.4.29',
    'net.minecraftforge:eventbus:6.0.5': 'net.minecraftforge:eventbus:6.2.33',
    'org.ow2.asm:asm:9.8': 'org.ow2.asm:asm:9.9.1',
    'org.ow2.asm:asm-commons:9.8': 'org.ow2.asm:asm-commons:9.9.1',
    'org.ow2.asm:asm-tree:9.8': 'org.ow2.asm:asm-tree:9.9.1',
    'org.ow2.asm:asm-util:9.8': 'org.ow2.asm:asm-util:9.9.1',
    'org.ow2.asm:asm-analysis:9.8': 'org.ow2.asm:asm-analysis:9.9.1',
}

def munge(name):
    parts = name.split(':')
    g, a = parts[0].split('.'), parts[1]
    v = parts[2]
    cls = parts[3] if len(parts) > 3 else ''
    fn = f'{a}-{v}' + (f'-{cls}' if cls else '') + '.jar'
    return '/'.join(g) + '/' + a + '/' + v + '/' + fn

changed = 0
for l in j['libraries']:
    old = l['name']
    new = old
    if old in REPL:
        new = REPL[old]
    elif '1.20.1-47.4.13' in old:
        new = old.replace('1.20.1-47.4.13', '1.20.1-47.4.29')
    if new != old:
        l['name'] = new
        art = l.setdefault('downloads', {}).setdefault('artifact', {})
        art['path'] = munge(new)
        art.pop('sha1', None)
        art.pop('size', None)
        changed += 1

# forge client jar
for l in j['libraries']:
    if l['name'].startswith('net.minecraftforge:forge:1.20.1-47.4.13'):
        l['name'] = 'net.minecraftforge:forge:1.20.1-47.4.29'
        art = l['downloads']['artifact']
        art['path'] = 'net/minecraftforge/forge/1.20.1-47.4.29/forge-1.20.1-47.4.29-client.jar'
        art.pop('sha1', None)
        art.pop('size', None)

print('changed libs:', changed)

# 改 --fml.forgeVersion
ga = j['arguments']['game']
for i, a in enumerate(ga):
    if a == '47.4.13':
        ga[i] = '47.4.29'
    elif isinstance(a, str) and a.endswith('47.4.13'):
        ga[i] = a.replace('47.4.13', '47.4.29')
print('fml version args updated')

# 收集库到测试目录
copied, missing = 0, []
for l in j['libraries']:
    a = l.get('downloads', {}).get('artifact')
    if not a or 'natives-' in l['name']:
        continue
    p = os.path.join(TEST, 'libraries', a['path'])
    if os.path.exists(p):
        continue
    for base in (PCL, BASE):
        sp = os.path.join(base, 'libraries', a['path'])
        if os.path.exists(sp):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            shutil.copy2(sp, p)
            copied += 1
            break
    else:
        missing.append(a['path'])

print('libs copied:', copied, 'missing:', len(missing))
for m in missing[:10]:
    print('  MISSING', m)

# 写 json 到两个位置
for root in (TEST, PCL):
    d = os.path.join(root, 'versions', '1.20.1-Forge_47.4.29')
    os.makedirs(d, exist_ok=True)
    json.dump(j, open(os.path.join(d, '1.20.1-Forge_47.4.29.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('json written:', d)

# forge client jar 搬到两个位置
for root in (TEST, PCL):
    d = os.path.join(root, 'libraries', 'net', 'minecraftforge', 'forge', '1.20.1-47.4.29')
    target = os.path.join(d, 'forge-1.20.1-47.4.29-client.jar')
    if not os.path.exists(target):
        for base in (PCL, BASE):
            cands = [
                os.path.join(base, 'libraries', 'net', 'minecraftforge', 'forge', '1.20.1-47.4.29', 'forge-1.20.1-47.4.29-client.jar'),
                os.path.join(base, 'versions', '1.20.1-Forge_47.4.29', '1.20.1-Forge_47.4.29.jar'),
            ]
            for c in cands:
                if os.path.exists(c):
                    os.makedirs(d, exist_ok=True)
                    shutil.copy2(c, target)
                    print('forge jar ->', target)
                    break
            else:
                continue
            break
