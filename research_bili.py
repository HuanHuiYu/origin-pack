import json, urllib.request, os

bvs = ['BV1JcrWBNEFz', 'BV121v6B2EhD', 'BV1ettszEEqm', 'BV1uPb2zMESG',
       'BV1jeoPYxEQ3', 'BV1Az4gzDEPo', 'BV1NkSSBrEFf', 'BV19Tx3zqEsH']

out = []
for bv in bvs:
    rec = {'bvid': bv}
    try:
        req = urllib.request.Request(
            f'https://api.bilibili.com/x/web-interface/view?bvid={bv}',
            headers={'User-Agent': 'Mozilla/5.0', 'Referer': 'https://www.bilibili.com/'})
        d = json.load(urllib.request.urlopen(req, timeout=25))
        v = d.get('data') or {}
        rec.update({
            'title': v.get('title'), 'owner': (v.get('owner') or {}).get('name'),
            'desc': v.get('desc'), 'view': (v.get('stat') or {}).get('view'),
            'pubdate': v.get('pubdate'),
        })
    except Exception as e:
        rec['err'] = str(e)[:150]
    out.append(rec)

p = r'E:\GAME\MC-Pack\research_bili.json'
with open(p, 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print('written', os.path.getsize(p))
