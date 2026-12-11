# -*- coding: utf-8 -*-
"""把 overrides 的 mods/config/resourcepacks/shaderpacks/options.txt 同步进测试目录（两处）。"""
import os, shutil, zipfile, json

ROOT = r'E:\GAME\MC-Pack'
OVR = os.path.join(ROOT, 'overrides')
MC = os.path.join(ROOT, '.minecraft')
VER = os.path.join(MC, 'versions', '1.20.1-Forge_47.4.13')

# 1. 清空并重写 mods（两处）
mrpack = os.path.join(ROOT, 'build', 'mcpack-0.1.0.mrpack')
with zipfile.ZipFile(mrpack) as z:
    idx = json.loads(z.read('modrinth.index.json'))
mod_names = sorted(f['path'].split('/')[-1] for f in idx['files'])
print('mrpack mods:', len(mod_names))

for base in [os.path.join(MC, 'mods'), os.path.join(VER, 'mods')]:
    os.makedirs(base, exist_ok=True)
    for n in os.listdir(base):
        if n.endswith('.jar'):
            os.remove(os.path.join(base, n))
    for n in mod_names:
        src = os.path.join(MC, 'mods', n)
        if not os.path.exists(src):
            src = os.path.join(VER, 'mods', n)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(base, n))

# 2. 覆盖层文件（config/resourcepacks/shaderpacks/options.txt）
for sub in ['config', 'resourcepacks', 'shaderpacks']:
    s = os.path.join(OVR, sub)
    if not os.path.exists(s):
        continue
    for base in [MC, VER]:
        d = os.path.join(base, sub)
        os.makedirs(d, exist_ok=True)
        for n in os.listdir(s):
            dst = os.path.join(d, n)
            if os.path.isdir(os.path.join(s, n)):
                shutil.copytree(os.path.join(s, n), dst, dirs_exist_ok=True)
            else:
                shutil.copy2(os.path.join(s, n), dst)

opt = os.path.join(OVR, 'options.txt')
if os.path.exists(opt):
    for base in [MC, VER]:
        shutil.copy2(opt, os.path.join(base, 'options.txt'))

print('synced to', MC, 'and', VER)
print('ver mods:', len([n for n in os.listdir(os.path.join(VER, 'mods')) if n.endswith('.jar')]))
