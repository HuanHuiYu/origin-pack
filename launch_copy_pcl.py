# -*- coding: utf-8 -*-
"""原样复刻 PCL 的完整启动命令（java21 + 版本目录 gameDir），用于验证崩溃是否被修复。"""
import subprocess, time, os, shlex, re

LOG = r'E:\GAME\PCL\Log1.txt'
JAVA = r'C:\Program Files\Microsoft\jdk-21.0.7.6-hotspot\bin\java.exe'
VER_DIR = r'E:\GAME\MC-Pack\.minecraft'
LATEST = os.path.join(VER_DIR, 'logs', 'latest.log')
RUN_OUT = r'E:\GAME\MC-Pack\test-run-pcl.log'

text = open(LOG, encoding='utf-8', errors='replace').read()
lines = [l for l in text.splitlines() if 'java.exe -XX:HeapDumpPath' in l and 'BootstrapLauncher' in l]
line = lines[-1]
i = line.find('启动进程：')
if i >= 0:
    line = line[i + len('启动进程：'):]
j = line.find('java.exe')
args_str = line[j + len('java.exe'):].strip()
args = [a.strip('"') for a in shlex.split(args_str, posix=False)]
OLD_ROOT = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
NEW_ROOT = r'E:\GAME\MC-Pack\.minecraft'
args = [a.replace(OLD_ROOT, NEW_ROOT) for a in args]

out = []
k = 0
while k < len(args):
    a = args[k]
    if a == '--accessToken':
        out.append(a); out.append('dummy-token-not-used'); k += 2; continue
    out.append(a); k += 1

env = dict(os.environ)
env.pop('JAVA_HOME', None)

start = time.time()
try:
    if os.path.exists(LATEST):
        os.remove(LATEST)
except Exception:
    pass
p = subprocess.Popen([JAVA] + out, cwd=VER_DIR, env=env,
                     stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
print('pid', p.pid, 'args', len(out))
time.sleep(8)
res = None
for _ in range(90):
    try:
        if p.poll() is not None:
            res = ('EXITED', p.returncode); break
    except Exception:
        pass
    time.sleep(2)
    if os.path.exists(LATEST):
        try:
            t = open(LATEST, encoding='utf-8', errors='replace').read()
        except Exception:
            continue
        if 'Created: 8192x4096x4' in t or 'Sound engine started' in t:
            res = ('RUNNING_OK', round(time.time() - start, 1)); break
        if 'GL20C.glLinkProgram' in t or 'igxelpicd64' in t:
            res = ('DRIVER_CRASH', round(time.time() - start, 1)); break
if res is None:
    try:
        p.kill()
    except Exception:
        pass
    res = ('TIMEOUT', round(time.time() - start, 1))
print('verdict:', res)
open(RUN_OUT, 'w', encoding='utf-8').write(str(res))
