# -*- coding: utf-8 -*-
"""测试「双击即玩」bat 能否启动"""
import os, subprocess, time

DST = r"E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\起点Origin-双击即玩"
LOG = os.path.join(DST, r".minecraft\logs\latest.log")
BAT = os.path.join(DST, "启动游戏.bat")


def tail(n=4000):
    try:
        return open(LOG, encoding="utf-8", errors="replace").read()[-n:]
    except Exception:
        return ""


p = subprocess.Popen(["cmd", "/c", "启动游戏.bat"], cwd=DST,
                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
ok = ["Created: 512x512x4 minecraft:textures/atlas/gui", "Sound engine started"]
bad = ["Crash report", "A fatal error", "Exception in thread \"main\""]
deadline = time.time() + 420
verdict = None
while time.time() < deadline:
    if p.poll() is not None:
        verdict = ("EXITED", p.returncode, tail(2500))
        break
    t = tail()
    if any(s in t for s in ok):
        verdict = ("RUNNING_OK", None, "")
        break
    if any(s in t for s in bad):
        verdict = ("CRASH", None, t[-2500:])
        break
    time.sleep(4)
if verdict is None:
    verdict = ("TIMEOUT", None, tail(2000))
print("verdict:", verdict[0], verdict[1] if len(verdict) > 1 else "")
if verdict[0] != "RUNNING_OK":
    print(verdict[2])
if p.poll() is None:
    subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True)
    print("killed")
