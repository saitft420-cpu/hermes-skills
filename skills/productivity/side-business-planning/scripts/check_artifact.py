"""Headless check for a standalone HTML artifact.

Usage:
  uv run --with playwright python check_artifact.py "/abs/path/Page.html" [outdir]

Uses the system Chromium (no `playwright install` needed). Writes desktop (1400px) and
phone (390px) full-page screenshots, prints console/page errors, and lists elements
wider than the phone viewport. If the overflow list is empty and the phone screenshot
is exactly 390px wide, there is no horizontal scroll. Inspect the PNGs with
vision_analyze, cropping tall pages into regions.
"""
import asyncio, os, shutil, sys, urllib.parse
from playwright.async_api import async_playwright

path = os.path.abspath(sys.argv[1])
out = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("TMPDIR", "/tmp")
url = "file://" + urllib.parse.quote(path)
exe = shutil.which("chromium") or shutil.which("google-chrome-stable")

OVERFLOW_JS = """(()=>{const W=innerWidth,o=[];document.querySelectorAll('body *').forEach(e=>{
const r=e.getBoundingClientRect();if(r.right>W+1)o.push(e.tagName+'.'+e.className+' '+Math.round(r.right))});
return o.slice(0,20)})()"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=exe)
        errs = []
        for w, h, name in [(1400, 900, "desktop"), (390, 844, "phone")]:
            pg = await b.new_page(viewport={"width": w, "height": h})
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            await pg.goto(url)
            await pg.wait_for_timeout(1200)
            # force scroll-reveal elements visible so full-page shots aren't blank
            await pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
            await pg.wait_for_timeout(700)
            if name == "phone":
                print("overflow:", await pg.evaluate(OVERFLOW_JS))
            shot = os.path.join(out, f"artifact_{name}.png")
            await pg.screenshot(path=shot, full_page=True)
            print("screenshot:", shot)
        print("errors:", errs)
        await b.close()

asyncio.run(main())
