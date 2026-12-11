# -*- coding: utf-8 -*-
"""把新的启动游戏.bat + args.txt 打进完整客户端 zip（替换旧 bat）。"""
import zipfile, os, shutil

BASE = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin'
ZIP = os.path.join(BASE, '起点Origin-0.1.0-完整客户端.zip')
NEW = ZIP + '.new'
BAT = os.path.join(BASE, '启动游戏-新.bat')
ARGS = os.path.join(BASE, '测试', 'args.txt')

with zipfile.ZipFile(ZIP) as zi, zipfile.ZipFile(NEW, 'w', zipfile.ZIP_STORED, allowZip64=True) as zo:
    for info in zi.infolist():
        n = info.filename
        if n.lower().endswith('.bat'):
            continue
        with zi.open(n) as f, zo.open(info, 'w') as g:
            shutil.copyfileobj(f, g, 1 << 20)
    zo.write(BAT, '启动游戏.bat')
    zo.write(ARGS, 'args.txt')

size = os.path.getsize(NEW)
print('new zip MB:', round(size / 1024 / 1024, 1))
os.replace(NEW, ZIP)
print('replaced:', ZIP)
