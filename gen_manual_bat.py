# -*- coding: utf-8 -*-
"""用 mc-launcher-core 生成一份可直接双击的启动 bat（绕开 PCL 残缺的版本 json）"""
import os, sys
from minecraft_launcher_lib.command import get_minecraft_command

MC = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
VER = '1.20.1-Forge_47.4.29'
JAVA = r'C:\Program Files\Microsoft\jdk-21.0.7.6-hotspot\bin\java.exe'
BAT = os.path.join(MC, '启动游戏.bat')

if not os.path.exists(JAVA):
    print('java missing', JAVA)
    sys.exit(1)

options = {
    'username': 'Player',
    'uuid': '00000000000000000000000000000000',
    'token': '0',
    'jvmArguments': [],
    'gameDirectory': MC,
    'launcherName': 'origin-pack',
    'launcherVersion': '1.0.0',
}
try:
    cmd = get_minecraft_command(VER, MC, options, java_executable=JAVA)
except TypeError:
    cmd = get_minecraft_command(VER, MC, options)
print('cmd len', len(cmd))
print('first', cmd[0])
print('main', [c for c in cmd if 'BootstrapLauncher' in c or 'launchTarget' in c][:3])

# 找 -cp 与 -p 快速自检
for flag in ['-p', '-cp', '--module-path', '--add-modules']:
    if flag in cmd:
        print(flag, 'present')

lines = ['@echo off',
         'cd /d "%~dp0"',
         'title Origin 0.1.0',
         'echo 正在启动 起点 Origin ...',
         'echo.',
         '\"' + cmd[0] + '\" ' + ' '.join(('\"%s\"' % c) if (' ' in c or not c) else c for c in cmd[1:]),
         'echo.',
         'echo 游戏已退出。',
         'pause']
open(BAT, 'w', encoding='gbk', errors='replace').write('\r\n'.join(lines))
print('written', BAT)
