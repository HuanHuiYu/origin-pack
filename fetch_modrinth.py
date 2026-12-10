import json, urllib.request, os, time

UA = {'User-Agent': 'mcpack-research/1.0 (contact: local)'}
BASE = 'https://api.modrinth.com/v2'

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

out = {}
searches = ['voxy', 'kaleidoscope', 'civillis', 'roadweaver', 'road weaver', 'village horizon',
            'bandori', 'bang dream', 'maid kitchen', 'maid storage', 'touhou maid']
for q in searches:
    try:
        d = get(f'{BASE}/search?query={urllib.parse.quote(q)}&limit=5')
        hits = [{'slug': h['slug'], 'title': h['title'], 'desc': (h.get('description') or '')[:120],
                 'downloads': h.get('downloads')} for h in d.get('hits', [])]
        out[q] = hits
    except Exception as e:
        out[q] = {'err': str(e)[:120]}

p = r'E:\GAME\MC-Pack\modrinth_search.json'
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('written', os.path.getsize(p))
