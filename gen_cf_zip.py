# -*- coding: utf-8 -*-
"""生成 CurseForge 格式整合包 zip（PCL2 可直接导入，mods 全打包不下载）。"""
import os, json, zipfile
import shutil

BASE = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin'
TEST = os.path.join(BASE, '测试')
OUT = os.path.join(BASE, '起点Origin-0.1.0-整合包.zip')

manifest = {
    "minecraft": {
        "version": "1.20.1",
        "modLoaders": [{"id": "forge-47.4.13", "primary": True}]
    },
    "manifestType": "minecraftModpack",
    "manifestVersion": 1,
    "name": "起点 Origin",
    "version": "0.1.0",
    "author": "HuanHuiYu",
    "description": "以 Create 机械动力为骨架的 1.20.1 长期生存整合包：机械动力、ars 魔法、冰火传说、女仆、生活与优化。",
    "files": [],
    "overrides": "overrides"
}

def add_dir(z, src, prefix):
    n = 0
    for root, dirs, files in os.walk(src):
        for f in files:
            full = os.path.join(root, f)
            rel = os.path.relpath(full, src).replace('\\', '/')
            z.write(full, prefix + '/' + rel)
            n += 1
    return n

with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_STORED, allowZip64=True) as z:
    z.writestr('manifest.json', json.dumps(manifest, ensure_ascii=False, indent=2))
    # 预置 options.txt：汉化包默认启用，玩家不用手动开
    opt = ('resourcePacks:["vanilla","file/CFPA-1.20-Translation.zip",'
           '"file/VM-Chinese-Mods-Translation.zip"]\n')
    z.writestr('overrides/options.txt', opt.encode('utf-8'))
    cnt = 0
    for sub in ['mods', 'config', 'resourcepacks', 'shaderpacks', 'defaultconfigs']:
        src = os.path.join(TEST, sub)
        if os.path.isdir(src):
            c = add_dir(z, src, 'overrides/' + sub)
            print(sub, c)
            cnt += c
    # 版本目录里 I18nUpdateMod 生成的转换包也带上，离线也够用
    conv = os.path.join(TEST, 'versions', '1.20.1-Forge_47.4.13', 'resourcepacks')
    if os.path.isdir(conv):
        for f in os.listdir(conv):
            if f.endswith('.zip') and 'Converted' in f:
                z.write(os.path.join(conv, f), 'overrides/resourcepacks/' + f)
                print('converted pack:', f)
                cnt += 1
print('total entries:', cnt)
print('zip MB:', round(os.path.getsize(OUT) / 1024 / 1024, 1))
