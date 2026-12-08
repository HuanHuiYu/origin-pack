import json, os, hashlib, urllib.request, concurrent.futures, time

IDX = r"E:\GAME\MC-Pack\build\modrinth.index.json"
DEST = r"E:\GAME\MC-Pack\.minecraft\mods"
os.makedirs(DEST, exist_ok=True)
idx = json.load(open(IDX, encoding="utf-8"))
files = idx["files"]
print(f"files: {len(files)}", flush=True)


def sha1_of(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def fetch(f):
    name = os.path.basename(f["path"])
    out = os.path.join(DEST, name)
    want = f["hashes"]["sha1"]
    if os.path.exists(out) and os.path.getsize(out) == f["fileSize"] and sha1_of(out) == want:
        return (name, "cached")
    last = None
    for attempt in range(3):
        try:
            tmp = out + ".part"
            urllib.request.urlretrieve(f["downloads"][0], tmp)
            if sha1_of(tmp) != want:
                os.remove(tmp)
                last = "sha1 mismatch"
                continue
            os.replace(tmp, out)
            return (name, "ok")
        except Exception as e:
            last = str(e)[:120]
            time.sleep(1.5 * (attempt + 1))
    return (name, "FAIL " + str(last))


t0 = time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(fetch, files))

ok = sum(1 for _, s in results if s in ("ok", "cached"))
print(f"done {ok}/{len(files)} in {time.time()-t0:.0f}s", flush=True)
for n, s in results:
    if s.startswith("FAIL"):
        print("FAIL", n, s, flush=True)
