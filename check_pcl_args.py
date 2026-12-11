# -*- coding: utf-8 -*-
"""分析 PCL 启动脚本里 -p / -cp 到底有没有 jopt、log4j"""
import re, sys

for path in [r'D:\pcl_err_1009\启动脚本.bat', r'D:\pcl_err_1011\启动脚本.bat']:
    try:
        t = open(path, encoding='utf-8', errors='replace').read()
    except Exception as e:
        print(path, 'ERR', e)
        continue
    print('==', path)
    for flag in ['-p ', '-cp ']:
        i = t.find(flag)
        if i < 0:
            print('  no', flag)
            continue
        seg = t[i + len(flag):]
        end = seg.find(' -')
        seg = seg[:end] if end > 0 else seg[:6000]
        jars = [j.strip().strip('"').split('\\')[-1] for j in seg.split(';') if j.strip()]
        print('  %s: %d jars' % (flag.strip(), len(jars)))
        print('   ', ' | '.join(jars[:12]))
        for kw in ['jopt', 'log4j']:
            hit = [j for j in jars if kw in j]
            print('   %s: %s' % (kw, hit if hit else 'MISSING'))
