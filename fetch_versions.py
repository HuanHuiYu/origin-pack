import json, os, urllib.request, urllib.parse

UA = {'User-Agent': 'mcpack-research/1.0'}
BASE = 'https://api.modrinth.com/v2'

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

slugs = ['voxy', 'kaleidoscope-cookery', 'civillis', 'civillis-technology-compatibility',
         'roadweaver', 'village-horizons-plus', 'maid-storage-manager', 'maid-restaurant']
out = {}
for slug in slugs:
    try:
        q = urllib.parse.quote(json.dumps(["1.20.1"]))
        ql = urllib.parse.quote(json.dumps(["forge"]))
        vs = get(f'{BASE}/project/{slug}/version?game_versions={q}&loaders={ql}')
        rows = []
        for v in vs[:3]:
            files = v.get('files') or []
            rows.append({'v': v.get('version_number'), 'loaders': v.get('loaders'),
                         'games': v.get('game_versions'), 'file': files[0]['filename'] if files else None})
        out[slug] = {'ok': True, 'n': len(vs), 'rows': rows}
    except Exception as e:
        out[slug] = {'ok': False, 'err': str(e)[:120]}

# 再搜几个关键词
for q in ['maid restaurant', 'restaurant', 'bangdream', 'bang dream minecraft', 'mygo', 'anime mod']:
    try:
        d = get(f'{BASE}/search?query={urllib.parse.quote(q)}&limit=6')
        out['search:' + q] = [{'slug': h['slug'], 'title': h['title'],
                               'desc': (h.get('description') or '')[:80]} for h in d.get('hits', [])]
    except Exception as e:
        out['search:' + q] = str(e)[:100]

p = r'E:\GAME\MC-Pack\modrinth_versions.json'
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('written', os.path.getsize(p))
