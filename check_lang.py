# -*- coding: utf-8 -*-
"""扫描 200 个 mod 的中文覆盖情况：内置 zh_cn / CFPA 包 / VM 包"""
import os, re, json, zipfile, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

TEST = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
MODS = os.path.join(TEST, 'mods')
CFPA = os.path.join(TEST, 'resourcepacks', 'CFPA-1.20-Translation.zip')
VM = os.path.join(TEST, 'resourcepacks', 'VM-Chinese-Mods-Translation.zip')
OUT = r'E:\GAME\MC-Pack\check_lang_result.txt'


def zh_namespaces(zip_path):
    s = set()
    if not os.path.exists(zip_path):
        return s
    with zipfile.ZipFile(zip_path) as z:
        for n in z.namelist():
            m = re.match(r'assets/([^/]+)/lang/zh_cn\.json$', n)
            if m:
                s.add(m.group(1).lower())
    return s


def jar_info(path):
    """返回 (modIds, zh_ns) —— jar 内的 modId 与自带 zh_cn 的 namespace"""
    ids, zh, ns_all = [], set(), set()
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            for n in names:
                m = re.match(r'assets/([^/]+)/lang/zh_cn\.json$', n)
                if m:
                    zh.add(m.group(1).lower())
                m2 = re.match(r'assets/([^/]+)/lang/[a-z_]+\.json$', n)
                if m2:
                    ns_all.add(m2.group(1).lower())
            # mods.toml
            for n in names:
                if n == 'META-INF/mods.toml' or n.endswith('/mods.toml'):
                    try:
                        t = z.read(n).decode('utf-8', errors='replace')
                        for mid in re.findall(r'modId\s*=\s*"([^"]+)"', t):
                            ids.append(mid)
                    except Exception:
                        pass
            if not ids:
                for n in names:
                    if n == 'META-INF/MANIFEST.MF':
                        try:
                            t = z.read(n).decode('utf-8', errors='replace')
                            for line in t.splitlines():
                                if line.lower().startswith('modid:'):
                                    ids.append(line.split(':', 1)[1].strip())
                        except Exception:
                            pass
    except Exception:
        pass
    return ids, zh, ns_all


cfpa = zh_namespaces(CFPA)
vm = zh_namespaces(VM)
print('CFPA ns:', len(cfpa), '| VM ns:', len(vm))

rows = []
for f in sorted(os.listdir(MODS)):
    if not f.endswith('.jar'):
        continue
    p = os.path.join(MODS, f)
    ids, zh, ns_all = jar_info(p)
    mid = (ids[0] if ids else '').lower()
    builtin = mid in zh or any(x in zh for x in ids)
    in_cfpa = mid in cfpa or any(x.lower() in cfpa for x in ids)
    in_vm = mid in vm or any(x.lower() in vm for x in ids)
    ok = builtin or in_cfpa or in_vm
    rows.append((f, mid, '内置' if builtin else ('CFPA' if in_cfpa else ('VM' if in_vm else 'X')), ok))

missing = [r for r in rows if not r[3]]
lines = []
lines.append('total jars: %d | 有中文: %d | 缺: %d' % (len(rows), len(rows) - len(missing), len(missing)))
lines.append('')
lines.append('==== 缺中文的 ====')
for f, mid, src, ok in missing:
    lines.append('%s | modid=%s' % (f, mid))
lines.append('')
lines.append('==== 全覆盖清单（简） ====')
for f, mid, src, ok in rows:
    if ok:
        lines.append('OK  %s | %s' % (mid, f))
open(OUT, 'w', encoding='utf-8').write('\n'.join(lines))
print('written', OUT)
print('missing:', len(missing))
