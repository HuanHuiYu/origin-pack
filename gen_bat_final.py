# -*- coding: utf-8 -*-
"""生成 启动游戏.bat + args.txt（@argfile 绕开 cmd 长度限制）。"""
import json, os

BASE = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin'
VER = '1.20.1-Forge_47.4.13'

mp = [
    r'.\libraries\cpw\mods\securejarhandler\2.1.10\securejarhandler-2.1.10.jar',
    r'.\libraries\org\ow2\asm\asm\9.8\asm-9.8.jar',
    r'.\libraries\org\ow2\asm\asm-commons\9.8\asm-commons-9.8.jar',
    r'.\libraries\org\ow2\asm\asm-tree\9.8\asm-tree-9.8.jar',
    r'.\libraries\org\ow2\asm\asm-util\9.8\asm-util-9.8.jar',
    r'.\libraries\org\ow2\asm\asm-analysis\9.8\asm-analysis-9.8.jar',
    r'.\libraries\cpw\mods\bootstraplauncher\1.1.2\bootstraplauncher-1.1.2.jar',
    r'.\libraries\net\minecraftforge\JarJarFileSystems\0.3.19\JarJarFileSystems-0.3.19.jar',
]

j = json.load(open(os.path.join(BASE, '测试', 'versions', VER, VER + '.json'), encoding='utf-8'))
libs = [l for l in j['libraries'] if (l.get('downloads') or {}).get('artifact')]
cp_parts = [r'.\versions\%s\%s.jar' % (VER, VER)]
seen = set()
for l in libs:
    art = l['downloads']['artifact']
    fp = r'.\libraries\%s' % art['path'].replace('/', '\\')
    if fp in seen:
        continue
    seen.add(fp)
    cp_parts.append(fp)

ignore = 'securejarhandler-2.1.10.jar,asm-9.8.jar,asm-commons-9.8.jar,asm-tree-9.8.jar,asm-util-9.8.jar,asm-analysis-9.8.jar,bootstraplauncher-1.1.2.jar,JarJarFileSystems-0.3.19.jar,%s.jar' % VER

# 每行一个参数
args = [
    '-Xmx4096m', '-XX:+UseG1GC', '-XX:+UnlockExperimentalVMOptions', '-XX:G1NewSizePercent=20', '-XX:G1ReservePercent=20',
    '-XX:G1HeapRegionSize=32M', '-XX:MaxGCPauseMillis=50', '-XX:+PerfDisableSharedMem',
    '-XX:MinHeapFreeRatio=25', '-XX:MaxHeapFreeRatio=40', '-XX:-OmitStackTraceInFastThrow',
    '-Djdk.lang.Process.allowAmbiguousCommands=True',
    '-Dfml.ignoreInvalidMinecraftCertificates=True', '-Dfml.ignorePatchDiscrepancies=True',
    '-Dlog4j2.formatMsgNoLookups=true', '-Dstdout.encoding=utf-8', '-Dstderr.encoding=utf-8',
    '-Dfile.encoding=UTF-8',
    r'-DlibraryDirectory=.\libraries',
    '-p', ';'.join(mp),
    '--add-modules', 'ALL-MODULE-PATH',
    '-DignoreList=' + ignore,
    '--add-opens', 'java.base/java.util.jar=cpw.mods.securejarhandler',
    '--add-opens', 'java.base/java.lang.invoke=cpw.mods.securejarhandler',
    '--add-exports', 'java.base/sun.security.util=cpw.mods.securejarhandler',
    '--add-exports', 'jdk.naming.dns/com.sun.jndi.dns=java.naming',
    '-cp', ';'.join(cp_parts),
    'cpw.mods.bootstraplauncher.BootstrapLauncher',
    '--username', 'Player',
    '--version', VER,
    '--gameDir', '.',
    '--assetsDir', r'.\assets',
    '--assetIndex', '5',
    '--uuid', '00000000000000000000000000000000',
    '--accessToken', '0',
    '--clientId', '0',
    '--xuid', '0',
    '--userType', 'legacy',
    '--versionType', 'release',
    '--launchTarget', 'forgeclient',
    '--fml.forgeVersion', '47.4.13',
    '--fml.mcVersion', '1.20.1',
    '--fml.forgeGroup', 'net.minecraftforge',
    '--fml.mcpVersion', '20230612.114412',
]

args_txt = os.path.join(BASE, '测试', 'args.txt')
open(args_txt, 'w', encoding='utf-8', newline='\n').write('\n'.join(args))
print('args.txt lines:', len(args), 'bytes:', os.path.getsize(args_txt))

bat = r'''@echo off
chcp 65001 >nul
title 起点 Origin 0.1.0
cd /d "%~dp0"
set "JAVA_BIN="
if exist "%~dp0jre\jdk-17.0.21.1+2-jre\bin\java.exe" set "JAVA_BIN=%~dp0jre\jdk-17.0.21.1+2-jre\bin\java.exe"
if not defined JAVA_BIN if exist "C:\Program Files\Microsoft\jdk-21.0.7.6-hotspot\bin\java.exe" set "JAVA_BIN=C:\Program Files\Microsoft\jdk-21.0.7.6-hotspot\bin\java.exe"
if not defined JAVA_BIN if exist "C:\Program Files\Java\jdk-17\bin\java.exe" set "JAVA_BIN=C:\Program Files\Java\jdk-17\bin\java.exe"
if not defined JAVA_BIN if exist "C:\Program Files\Java\jdk-21\bin\java.exe" set "JAVA_BIN=C:\Program Files\Java\jdk-21\bin\java.exe"
if not defined JAVA_BIN for /f "delims=" %%j in ('where java 2^>nul') do set "JAVA_BIN=%%j"
if not defined JAVA_BIN (
  echo 没找到 Java 17/21，请先装 Java 17 或 21。
  pause
  exit /b 1
)
echo 启动 起点 Origin...
"%JAVA_BIN%" @args.txt
echo.
echo 游戏已退出。
pause
'''
out = os.path.join(BASE, '启动游戏-新.bat')
open(out, 'w', encoding='utf-8', newline='\r\n').write(bat)
print('written', out)

# 同步进 测试 目录
import shutil
shutil.copy(out, os.path.join(BASE, '测试', '启动游戏-新.bat'))
print('copied bat to 测试')
