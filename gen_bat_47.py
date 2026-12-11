# -*- coding: utf-8 -*-
"""给测试目录生成可直接双击的启动 bat（47.4.29，手搓参数，已在 47.4.13 上验证过同套写法）"""
import json, os

MC = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
VER = '1.20.1-Forge_47.4.13'
VDIR = os.path.join(MC, 'versions', VER)
JAVA = r'E:\GAME\MC-Pack\jre17\jdk-17.0.21.1+2-jre\bin\java.exe'
BAT = os.path.join(MC, '启动游戏.bat')

j = json.load(open(os.path.join(VDIR, VER + '.json'), encoding='utf-8'))

libs, missing = [], []
for l in j['libraries']:
    a = l.get('downloads', {}).get('artifact')
    if not a or ':natives-' in l['name']:
        continue
    p = os.path.join(MC, 'libraries', a['path'])
    if os.path.exists(p):
        libs.append(p)
    else:
        missing.append(a['path'])

jar = os.path.join(VDIR, VER + '.jar')
if not os.path.exists(jar):
    print('MISSING client jar', jar)

cp = ';'.join([jar] + libs)
natives = os.path.join(VDIR, VER + '-natives')

# module-path：bootstrap / securejarhandler / asm 全家 / JarJarFileSystems（与 json 版本一致）
mod_paths = []
for l in j['libraries']:
    n = l['name']
    if any(k in n for k in ['cpw.mods:bootstraplauncher', 'cpw.mods:securejarhandler',
                            'org.ow2.asm:asm', 'net.minecraftforge:JarJarFileSystems']):
        a = l.get('downloads', {}).get('artifact')
        if a:
            p = os.path.join(MC, 'libraries', a['path'])
            if os.path.exists(p):
                mod_paths.append(p)
mod_names = [os.path.basename(p) for p in mod_paths]

repl = {
    '${auth_player_name}': 'Player',
    '${version_name}': VER,
    '${game_directory}': MC,
    '${assets_root}': os.path.join(MC, 'assets'),
    '${assets_index_name}': j.get('assetIndex', {}).get('id', '5'),
    '${auth_uuid}': '00000000000000000000000000000000',
    '${auth_access_token}': '0',
    '${clientid}': '0',
    '${auth_xuid}': '0',
    '${user_type}': 'legacy',
    '${version_type}': 'release',
}

game_args = []
for a in j['arguments']['game']:
    if isinstance(a, str):
        game_args.append(repl.get(a, a))

OPENS_TARGET = 'ALL-UNNAMED,cpw.mods.securejarhandler,cpw.mods.modlauncher,cpw.mods.bootstraplauncher'
cmd = [JAVA, '-Xmx4G', '-XX:+UseG1GC', '-Xss1M']
for pkg in ['java.lang', 'java.lang.invoke', 'java.lang.reflect', 'java.util',
            'java.util.jar', 'java.util.zip', 'java.nio', 'java.io',
            'sun.nio.ch', 'java.net']:
    cmd += ['--add-opens', 'java.base/%s=%s' % (pkg, OPENS_TARGET)]
cmd += [
    '-Djava.library.path=%s' % natives,
    '-Djna.tmpdir=%s' % natives,
    '-Dorg.lwjgl.system.SharedLibraryExtractPath=%s' % natives,
    '-Dminecraft.launcher.brand=origin-pack',
    '-Dminecraft.launcher.version=1.0.0',
    '-Dfile.encoding=UTF-8',
    '-DlibraryDirectory=%s' % os.path.join(MC, 'libraries'),
    '--module-path', ';'.join(mod_paths),
    '--add-modules', 'ALL-MODULE-PATH',
    '-DignoreList=' + ','.join(mod_names + [os.path.basename(jar)]),
    '-cp', cp,
    j['mainClass'],
] + game_args

print('missing libs:', len(missing))
for m in missing[:8]:
    print('  MISSING', m)
print('mod_paths:', [os.path.basename(p) for p in mod_paths])
print('cp jars:', len(libs) + 1)

# 写 bat：参数带空格/特殊字符的用引号包
def q(s):
    if not s:
        return '""'
    if any(c in s for c in ' ;&|<>^'):
        return '"' + s + '"'
    return s

lines = ['@echo off',
         'cd /d "%~dp0"',
         'title 起点 Origin 0.1.0',
         'echo 正在启动 起点 Origin，请稍候...',
         'echo.',
         ' '.join(q(c) for c in cmd),
         'echo.',
         'echo 游戏已退出。',
         'pause']
open(BAT, 'w', encoding='gbk', errors='replace').write('\r\n'.join(lines))
print('written', BAT)
