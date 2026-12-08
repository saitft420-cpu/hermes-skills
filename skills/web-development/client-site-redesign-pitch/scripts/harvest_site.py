#!/usr/bin/env python3
"""Fetch a site's pages and pull out what a brand brief needs.

usage: harvest_site.py <base-url> <out-dir> [path ...]
  default paths: /   (pass every nav page: / /features /pricing /about ...)

Writes <out>/html/<slug>.html, <out>/text/<slug>.txt and <out>/logo.svg (first
inline svg whose class contains 'logo'). Prints per-page status, the most used
colours, font stacks, border radii, Google Fonts links, and every referenced
image/video URL. Stdlib only; sends a browser User-Agent (bare clients get 403).
"""
import collections, os, re, sys, urllib.request
from html.parser import HTMLParser

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"


class Text(HTMLParser):
    BLOCK = {'p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'section', 'br', 'a', 'button', 'tr', 'td'}

    def __init__(self):
        super().__init__(); self.out = []; self.skip = 0

    def handle_starttag(self, t, a):
        if t in ('script', 'style', 'svg'): self.skip += 1
        if t in self.BLOCK: self.out.append('\n')
        if t in ('h1', 'h2', 'h3', 'h4'): self.out.append('#' * int(t[1]) + ' ')
        if t == 'a': self.out.append(f"[href={dict(a).get('href')}] ")

    def handle_endtag(self, t):
        if t in ('script', 'style', 'svg'): self.skip -= 1

    def handle_data(self, d):
        if not self.skip: self.out.append(d)


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode('utf-8', 'replace')


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    base, out = sys.argv[1].rstrip('/'), sys.argv[2]
    paths = sys.argv[3:] or ['/']
    os.makedirs(f'{out}/html', exist_ok=True); os.makedirs(f'{out}/text', exist_ok=True)
    colors, fonts, radii, gfonts, media = (collections.Counter() for _ in range(5))
    logo = None
    for p in paths:
        slug = p.strip('/').replace('/', '__') or 'index'
        try:
            code, s = fetch(base + (p if p.startswith('/') else '/' + p))
        except Exception as e:
            print(f'{p}: FAILED {e}'); continue
        open(f'{out}/html/{slug}.html', 'w').write(s)
        t = Text(); t.feed(s)
        txt = re.sub(r'\n\s*\n+', '\n', re.sub(r'[ \t]+', ' ', ''.join(t.out)))
        open(f'{out}/text/{slug}.txt', 'w').write(txt)
        print(f'{p}: {code} html={len(s)} text={len(txt)}')
        for m in re.findall(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b', s): colors[m.lower()] += 1
        for m in re.findall(r'font-family:\s*([^;}"]+)', s): fonts[m.strip()] += 1
        for m in re.findall(r'border-radius:\s*([^;}"]+)', s): radii[m.strip()] += 1
        for m in re.findall(r'https://fonts\.googleapis[^"\']+', s): gfonts[m] += 1
        for m in re.findall(r'(?:src|href|data-src|poster)="([^"]+\.(?:png|PNG|jpe?g|webp|gif|svg|mp4|webm)[^"]*)"', s):
            media[m] += 1
        if logo is None:
            m = re.search(r'<svg[^>]*class="[^"]*logo[^"]*".*?</svg>', s, re.S)
            if m:
                logo = m.group(0); open(f'{out}/logo.svg', 'w').write(logo)
    print('\nCOLOURS', colors.most_common(40))
    print('\nFONTS', fonts.most_common(10))
    print('\nRADII', radii.most_common(12))
    print('\nGOOGLE FONTS', list(gfonts) or 'none (system stack)')
    print('\nLOGO', f'{out}/logo.svg' if logo else 'none inline with class*=logo; check the favicon')
    print('\nMEDIA')
    for m, n in media.most_common(): print(f'  {n:3} {m}')


if __name__ == '__main__':
    main()
