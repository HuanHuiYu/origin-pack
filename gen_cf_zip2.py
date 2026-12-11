# -*- coding: utf-8 -*-
"""生成 PCL 可直接导入的整合包 zip：mods 全打包 + 汉化资源包 + 默认光影。"""
import os, json, zipfile

SRC = r'E:\GAME\MC-Pack\.minecraft'
OUT = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\起点Origin-0.1.0-整合包.zip'

manifest = {
    "minecraft": {"version": "1.20.1",
                  "modLoaders": [{"id": "forge-47.4.13", "primary": True}]},
    "manifestType": "minecraftModpack",
    "manifestVersion": 1,
    "name": "起点 Origin",
    "version": "0.1.0",
    "author": "HuanHuiYu",
    "description": "以 Create 机械动力为骨架的 1.20.1 长期生存整合包：机械动力、ars 魔法、冰火传说、女仆、生活与优化。内置完整中文翻译与默认光影。",
    "files": [],
    "overrides": "overrides"
}

OPT = ('version:\n'
       'resourcePacks:["vanilla","file/CFPA-1.20-Translation.zip",'
       '"file/VM-Chinese-Mods-Translation.zip","file/Origin-LangFix.zip"]\n')

def add_tree(z, src, prefix):
    n = 0
    base = os.path.abspath(src)
    for root, dirs, files in os.walk(base):
        for f in files:
            full = os.path.join(root, f)
            rel = os.path.relpath(full, base).replace('\\', '/')
            z.write(full, prefix + '/' + rel)
            n += 1
    return n

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED, compresslevel=1, allowZip64=True) as z:
    z.writestr('manifest.json', json.dumps(manifest, ensure_ascii=False, indent=2))
    z.writestr('overrides/options.txt', OPT.encode('utf-8'))
    cnt = 0
    for sub in ['mods', 'config', 'resourcepacks', 'shaderpacks', 'defaultconfigs', 'tacz']:
        s = os.path.join(SRC, sub)
        if os.path.isdir(s):
            c = add_tree(z, s, 'overrides/' + sub)
            print(sub, c)
            cnt += c
    conv = os.path.join(SRC, 'versions', '1.20.1-Forge_47.4.13', 'resourcepacks')
    rpdir = os.path.join(SRC, 'resourcepacks')
    if os.path.isdir(conv):
        for f in os.listdir(conv):
            if f.endswith('.zip') and 'Converted' in f and not os.path.exists(os.path.join(rpdir, f)):
                z.write(os.path.join(conv, f), 'overrides/resourcepacks/' + f)
                print('converted:', f)
                cnt += 1
print('total entries:', cnt)
print('zip MB:', round(os.path.getsize(OUT) / 1024 / 1024, 1))
