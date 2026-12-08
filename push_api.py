# 走 api.github.com 推送（github.com:443 当前不通）
import base64, json, os, subprocess, urllib.request, urllib.error

TOKEN = os.environ['GITHUB_TOKEN'].strip()
OWNER, REPO = 'HuanHuiYu', 'origin-pack'
API = f'https://api.github.com/repos/{OWNER}/{REPO}'
H = {'Authorization': f'Bearer {TOKEN}', 'Accept': 'application/vnd.github+json',
     'User-Agent': 'origin-pack-builder'}

def call(method, url, data=None):
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, method=method, headers=H)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, method, url, e.read().decode()[:400])
        raise

work = r'E:\GAME\MC-Pack'
files = subprocess.check_output(['git', '-C', work, 'ls-files'], text=True).splitlines()
files = [f for f in files if os.path.isfile(os.path.join(work, f))]
print('files:', len(files))

ref = call('GET', API + '/git/ref/heads/main')
parent = ref['object']['sha']
print('parent:', parent)

tree = []
for f in files:
    with open(os.path.join(work, f), 'rb') as fh:
        content = base64.b64encode(fh.read()).decode()
    blob = call('POST', API + '/git/blobs', {'content': content, 'encoding': 'base64'})
    tree.append({'path': f.replace('\\', '/'), 'mode': '100644', 'type': 'blob', 'sha': blob['sha']})
    print('  blob', f, blob['sha'][:8])

new_tree = call('POST', API + '/git/trees', {'tree': tree})
commit = call('POST', API + '/git/commits', {
    'message': '0.5.1: add Entity Model Features, Entity Texture Features, Fresh Animations resourcepack (91 mods)',
    'tree': new_tree['sha'], 'parents': [parent]})
call('PATCH', API + '/git/refs/heads/main', {'sha': commit['sha'], 'force': True})
print('pushed commit:', commit['sha'])

verify = call('GET', API + '/git/ref/heads/main')
print('remote main now:', verify['object']['sha'])
