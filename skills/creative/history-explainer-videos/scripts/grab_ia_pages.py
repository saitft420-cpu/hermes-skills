# Download Internet Archive page scans + normalized highlight boxes for quoted phrases.
# usage: python3 grab_ia_pages.py spec.json OUTDIR
# spec: [{"id":..., "item":<IA identifier>, "n":<leaf index>, "line":..., "highlight":[phrases], "note":...}]
# Writes OUTDIR/<id>.jpg and OUTDIR/ia_manifest.json; caches <item>_djvu.xml next to this script.
import json, os, re, sys, time, urllib.request, urllib.parse
import xml.etree.ElementTree as ET

spec = json.load(open(sys.argv[1])); out = sys.argv[2]
os.makedirs(out, exist_ok=True)
norm = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())
_pages = {}

def pages(item):
    if item in _pages: return _pages[item]
    cache = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{item}_djvu.xml")
    if not os.path.exists(cache):
        m = json.load(urllib.request.urlopen(f"https://archive.org/metadata/{item}"))
        x = [f["name"] for f in m["files"] if f["name"].endswith("_djvu.xml")][0]
        urllib.request.urlretrieve(f"https://archive.org/download/{item}/{urllib.parse.quote(x)}", cache)
    P = []
    for ev, el in ET.iterparse(cache):
        if el.tag == "OBJECT":
            w, h = int(el.get("width")), int(el.get("height"))
            words = []
            for wd in el.iter("WORD"):
                l, b, r, t = map(int, wd.get("coords").split(",")[:4])
                words.append((wd.text or "", l, min(b, t), r, max(b, t)))
            P.append((w, h, words)); el.clear()
    _pages[item] = P
    return P

def boxes(page, phrase):
    """One box per text line covered by the phrase; None if the phrase is not on the page."""
    w, h, words = page
    k = norm(phrase); N = [norm(x[0]) for x in words]
    for i in range(len(words)):
        acc = ""; j = i
        while j < len(words) and len(acc) < len(k):
            acc += N[j]; j += 1
            if acc == k or (acc.startswith(k) and len(acc) - len(k) < 4):
                lines = {}
                for x in words[i:j]:
                    key = min(lines, key=lambda q: abs(q - x[2]), default=None)
                    if key is None or abs(key - x[2]) > (x[4] - x[2]) * 0.8: key = x[2]
                    lines.setdefault(key, []).append(x)
                return [dict(x0=round(min(a[1] for a in L) / w, 4), y0=round(min(a[2] for a in L) / h, 4),
                             x1=round(max(a[3] for a in L) / w, 4), y1=round(max(a[4] for a in L) / h, 4))
                        for L in lines.values()]
            if not k.startswith(acc): break
    return None

manifest = []
for s in spec:
    fn = os.path.join(out, f"{s['id']}.jpg")
    if not os.path.exists(fn):
        u = f"https://archive.org/download/{s['item']}/page/n{s['n']}.jpg"
        for attempt in range(3):
            try:
                urllib.request.urlretrieve(u, fn); break
            except Exception as e:
                print("retry", s["id"], e); time.sleep(5)
        time.sleep(1)
    pg = pages(s["item"])[s["n"]]
    hl = []
    for ph in s.get("highlight", []):
        b = boxes(pg, ph)
        print(f"{s['id']}: {'OK ' if b else 'MISS'} {ph[:60]!r}")
        if b: hl.append(dict(phrase=ph, boxes=b))
    manifest.append(dict(s, file=os.path.basename(fn),
                         source_url=f"https://archive.org/details/{s['item']}/page/n{s['n']}/mode/1up",
                         license="Public domain (pre-1930 publication)", highlights=hl))
json.dump(manifest, open(os.path.join(out, "ia_manifest.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(manifest))
