"""Vox-style caption clips from word timestamps.

python vox_captions.py words.json [--style pill|chip] [--max-words 3] [--offset 0] > captions.html

words.json: either faster-whisper segments [{"words":[{"w","s","e"}...]}...]
(the format of corpus-media whisper_run.py) or a flat [{"word"|"w","start"|"s","end"|"e"}].

Rules (Chris Moran Shorts): 1-3 words per card, ALL CAPS (CSS), hard swap with no
pop animation, break on punctuation and pauses, each card holds until the next
starts (or 0.15 s after its last word when the speaker pauses > 0.6 s).
Paste the output inside the composition that owns the caption track.
"""
import argparse, html, json, re

ap = argparse.ArgumentParser()
ap.add_argument("words")
ap.add_argument("--style", default="pill", choices=["pill", "chip"])
ap.add_argument("--max-words", type=int, default=3)
ap.add_argument("--max-chars", type=int, default=16)
ap.add_argument("--offset", type=float, default=0.0)
a = ap.parse_args()

raw = json.load(open(a.words))
words = []
for item in raw:
    for w in item.get("words", [item]):
        t = (w.get("w") or w.get("word") or "").strip()
        if t:
            words.append((t, float(w.get("s", w.get("start"))), float(w.get("e", w.get("end")))))

groups, cur = [], []
for i, (t, s, e) in enumerate(words):
    if cur:
        gap = s - cur[-1][2]
        text = " ".join(x[0] for x in cur + [(t, s, e)])
        if len(cur) >= a.max_words or gap > 0.35 or len(text) > a.max_chars or re.search(r"[.,!?;:]$", cur[-1][0]):
            groups.append(cur); cur = []
    cur.append((t, s, e))
if cur:
    groups.append(cur)

out = [f'<div class="vox-caps" id="caps" data-layout-allow-caption-zone>']
for i, g in enumerate(groups):
    start = g[0][1] + a.offset
    nxt = groups[i + 1][0][1] + a.offset if i + 1 < len(groups) else None
    end = g[-1][2] + a.offset + 0.15
    if nxt is not None and nxt - (g[-1][2] + a.offset) <= 0.6:
        end = nxt
    text = html.escape(re.sub(r"[.,!?;:]+$", "", " ".join(x[0] for x in g)))
    out.append(f'  <div id="cap-{i+1:03d}" class="clip vox-cap {a.style}" data-start="{start:.3f}" '
               f'data-duration="{max(0.08, end - start):.3f}" data-track-index="20">{text}</div>')
out.append("</div>")
print("\n".join(out))
