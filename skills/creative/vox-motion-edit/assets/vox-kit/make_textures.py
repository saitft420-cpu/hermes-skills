"""Generate the vox-kit texture pack (deterministic, seeded).

python make_textures.py <out_dir>

Writes:
  paper-cream.jpg     warm off-white paper with fibres + blotches (base layer, never #fff)
  paper-grey.jpg      50%-grey-centred paper grain, for mix-blend-mode: overlay on any colour
  halftone-grunge.png 50%-grey halftone + grunge, overlay/soft-light
  light-leak.jpg      black-backed warm leak, mix-blend-mode: screen
  grain.png           512px grey-centred grain tile (VoxFX.grain moves it per frame)
  dust.png            black-backed dust/scratches, screen
Real scans (texturelabs.org) look better; these are the always-available fallback.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(7)
W, H = 1080, 1920


def fbm(w, h, octaves=5, base=4, seed=0):
    r = np.random.default_rng(seed)
    acc = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        s = base * 2 ** o
        small = r.random((max(2, h * s // w), s)).astype(np.float32)
        img = Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        acc += np.asarray(img, np.float32) / 255 * amp; tot += amp; amp *= 0.5
    return acc / tot


def fibres(w, h, n, seed):
    r = np.random.default_rng(seed)
    im = Image.new("L", (w, h), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y = r.random() * w, r.random() * h
        a = r.random() * np.pi; L = 8 + r.random() * 40
        d.line([(x, y), (x + np.cos(a) * L, y + np.sin(a) * L)], fill=int(40 + r.random() * 80), width=1)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255


# paper-cream: base #F4EEDF-ish with low-freq blotches, fibres, fine grain
blot = fbm(W, H, 5, 3, 1) - 0.5
fine = rng.normal(0, 1, (H, W)).astype(np.float32)
fib = fibres(W, H, 5000, 2)
base = np.array([244, 238, 223], np.float32)
lum = 1 + blot * 0.07 + fine * 0.012 - fib * 0.05
cream = np.clip(base[None, None, :] * lum[..., None], 0, 255).astype(np.uint8)
Image.fromarray(cream).save(out / "paper-cream.jpg", quality=92)

# paper-grey: same structure centred on 128 for overlay
g = 128 + blot * 40 + fine * 6 - fib * 30
Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGB").save(out / "paper-grey.jpg", quality=92)

# halftone-grunge: dot screen modulated by noise, centred on 128
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
ang = np.deg2rad(45); period = 9.0
u = (xx * np.cos(ang) + yy * np.sin(ang)) / period; v = (-xx * np.sin(ang) + yy * np.cos(ang)) / period
cell = np.sqrt((u - np.round(u)) ** 2 + (v - np.round(v)) ** 2)
dens = fbm(W, H, 4, 3, 3)
dots = (cell < 0.18 + dens * 0.32).astype(np.float32)
grunge = fbm(W, H, 6, 8, 4)
ht = 128 + (dots - dots.mean()) * 70 * (0.4 + grunge) + (grunge - 0.5) * 50
Image.fromarray(np.clip(ht, 0, 255).astype(np.uint8)).save(out / "halftone-grunge.png", optimize=True)

# light-leak: black-backed warm blob from one edge
cx, cy = W * 0.95, H * 0.15
d = np.sqrt(((xx - cx) / W) ** 2 + ((yy - cy) / H) ** 2)
leak = np.clip(1 - d / 0.75, 0, 1) ** 2.2 * (0.8 + 0.2 * fbm(W, H, 3, 2, 5))
col = np.array([255, 150, 80], np.float32)
Image.fromarray(np.clip(leak[..., None] * col * 0.85, 0, 255).astype(np.uint8)).save(out / "light-leak.jpg", quality=92)

# grain tile 512x512 (iid noise tiles seamlessly), grey-centred. VoxFX.grain() jumps
# its offset every frame, so one tile gives moving grain.
r = np.random.default_rng(100)
n = Image.fromarray(np.clip(r.normal(128, 26, (256, 256)), 0, 255).astype(np.uint8)).resize((512, 512), Image.NEAREST)
n.filter(ImageFilter.GaussianBlur(0.5)).save(out / "grain.png", optimize=True)

# dust: black-backed specks and hairline scratches, screen
dust = np.zeros((H, W), np.float32)
r = np.random.default_rng(9)
for _ in range(260):
    x, y = r.integers(0, W), r.integers(0, H); s = r.integers(1, 4)
    dust[max(0, y - s):y + s, max(0, x - s):x + s] = 0.5 + r.random() * 0.5
for _ in range(6):
    x = r.integers(0, W); y0 = r.integers(0, H // 2); L = r.integers(H // 6, H // 2)
    dust[y0:y0 + L, x] = 0.35
dimg = Image.fromarray((dust * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
dimg.convert("RGB").save(out / "dust.png", optimize=True)
print("textures ->", out)
