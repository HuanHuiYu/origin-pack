import json, os, urllib.request

UA = {'User-Agent': 'mcpack-research/1.0'}
BASE = 'https://api.modrinth.com/v2'

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

slugs = ['maid-restaurant', 'kaleidoscope-cookery', 'civillis', 'civillis-technology-compatibility',
         'roadweaver', 'village-horizons-plus', 'maid-storage-manager', 'occultism', 'botania']
out = {}
for slug in slugs:
    try:
        deps = get(f'{BASE}/project/{slug}/dependencies')
        out[slug] = [{'project': d.get('title') or d.get('project_id'), 'type': d.get('dependency_type')}
                     for d in deps.get('projects', [])]
    except Exception as e:
        out[slug] = {'err': str(e)[:100]}

p = r'E:\GAME\MC-Pack\modrinth_deps.json'
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('written', os.path.getsize(p))
