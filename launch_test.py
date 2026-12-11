# -*- coding: utf-8 -*-
"""用改编后的完整 47.4.29 json 启动测试目录（python 传参，避开 cmd 编码问题）"""
import json, os, subprocess

MC = r'E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\测试'
VER = '1.20.1-Forge_47.4.29'
VDIR = os.path.join(MC, 'versions', VER)
JAVA = r'E:\GAME\MC-Pack\jre17\jdk-17.0.21.1+2-jre\bin\java.exe'

j = json.load(open(os.path.join(VDIR, VER + '.json'), encoding='utf-8'))
assert j['id'] == VER

libs, missing = [], []
for l in j['libraries']:
    a = l.get('downloads', {}).get('artifact')
    if not a or ':natives-' in l['name']:
        continue
    p = os.path.join(MC, 'libraries', a['path'])
    if os.path.exists(p):
        libs.append(os.path.relpath(p, MC))
    else:
        missing.append(a['path'])

jar = os.path.join(VDIR, VER + '.jar')
args = []
if os.path.exists(jar):
    args.append('-cp')
    args.append(';'.join([jar] + libs))

# module-path（json 里 8 个）
mod_paths = []
for l in j['libraries']:
    n = l['name']
    if any(k in n for k in ['cpw.mods:bootstraplauncher', 'cpw.mods:securejarhandler',
                            'org.ow2.asm:asm', 'net.minecraftforge:JarJarFileSystems']):
        a = l.get('downloads', {}).get('artifact')
        p = os.path.join(MC, 'libraries', a['path'])
        if os.path.exists(p):
            mod_paths.append(os.path.relpath(p, MC))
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

natives = os.path.join(VDIR, VER + '-natives')
os.makedirs(natives, exist_ok=True)

TARGET = 'ALL-UNNAMED,cpw.mods.securejarhandler,cpw.mods.modlauncher,cpw.mods.bootstraplauncher'
cmd = [JAVA, '-Xmx4G', '-XX:+UseG1GC', '-Xss1M']
for pkg in ['java.lang', 'java.lang.invoke', 'java.lang.reflect', 'java.util',
            'java.util.jar', 'java.util.zip', 'java.nio', 'java.io', 'sun.nio.ch', 'java.net']:
    cmd += ['--add-opens', 'java.base/%s=%s' % (pkg, TARGET)]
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
] + args + [j['mainClass']] + game_args

print('missing libs:', len(missing))
print('mod_paths:', [os.path.basename(p) for p in mod_paths])
print('cp jars:', len(libs) + (1 if os.path.exists(jar) else 0))
out = subprocess.run(cmd, cwd=MC, capture_output=True)
print(out.stdout.decode('gbk', 'replace')[-3000:])
print('stderr:', out.stderr.decode('gbk', 'replace')[-600:])
