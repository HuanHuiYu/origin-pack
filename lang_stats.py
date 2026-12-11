# -*- coding: utf-8 -*-
"""统计缺中文模组的 en_us 条目数，输出到文件供翻译"""
import os, re, json, zipfile, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

TEST = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
MODS = os.path.join(TEST, 'mods')
OUT = r'E:\GAME\MC-Pack\lang_stats.txt'

rows = []
for f in sorted(os.listdir(MODS)):
    if not f.endswith('.jar'):
        continue
    p = os.path.join(MODS, f)
    try:
        with zipfile.ZipFile(p) as z:
            names = z.namelist()
            has_zh = any(re.match(r'assets/[^/]+/lang/zh_cn\.json$', n) for n in names)
            if has_zh:
                continue
            for n in names:
                m = re.match(r'assets/([^/]+)/lang/en_us\.json$', n)
                if not m:
                    continue
                ns = m.group(1)
                try:
                    d = json.loads(z.read(n).decode('utf-8', errors='replace'))
                    rows.append((f, ns, len(d)))
                except Exception:
                    rows.append((f, ns, -1))
    except Exception:
        pass

rows.sort(key=lambda r: -r[2])
lines = ['file | namespace | en_entries']
for f, ns, n in rows:
    lines.append('%s | %s | %d' % (f, ns, n))
open(OUT, 'w', encoding='utf-8').write('\n'.join(lines))
print('rows:', len(rows))
for f, ns, n in rows:
    print(n, ns, '|', f[:40])
