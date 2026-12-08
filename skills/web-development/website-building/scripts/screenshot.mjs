// Screenshot a localhost URL for design review.
// Usage: node screenshot.mjs http://localhost:3000 [label] [--mobile]
//
// Note: tall pages are captured in normal-viewport-height segments rather
// than one giant fullPage image. Resizing Chromium's viewport to a very tall
// height (to do a single fullPage capture) triggers a real Chromium
// compositor bug where content from far down the page (e.g. the footer)
// ghosts into the top of the image. Segmented capture avoids it entirely.
import puppeteer from "puppeteer";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const OUT_DIR = path.join(ROOT, "temporary screenshots");
if (!fs.existsSync(OUT_DIR)) fs.mkdirSync(OUT_DIR, { recursive: true });

const args = process.argv.slice(2);
const url = args.find((a) => !a.startsWith("--")) || "http://localhost:3000";
const label = args.filter((a) => !a.startsWith("--"))[1];
const mobile = args.includes("--mobile");

function nextIndex() {
  const existing = fs.readdirSync(OUT_DIR).filter((f) => /^screenshot-\d+/.test(f));
  const nums = existing.map((f) => parseInt(f.match(/^screenshot-(\d+)/)[1], 10));
  return nums.length ? Math.max(...nums) + 1 : 1;
}

const viewportW = mobile ? 390 : 1440;
const viewportH = mobile ? 844 : 900;
const SAFE_HEIGHT = 1600; // below this, a single fullPage capture is safe

const browser = await puppeteer.launch({ headless: "new" });
const page = await browser.newPage();
await page.setViewport({ width: viewportW, height: viewportH, deviceScaleFactor: 2 });
await page.goto(url, { waitUntil: "networkidle0", timeout: 30000 });

// Force scroll-triggered reveal animations visible (a resized/segmented
// capture won't naturally fire IntersectionObserver the way a real user
// scrolling would).
await page.evaluate(() => {
  document.querySelectorAll(".reveal").forEach((el) => el.classList.add("is-visible"));
});
await new Promise((r) => setTimeout(r, 250));

const idx = nextIndex();
const suffix = label ? `-${label}` : mobile ? "-mobile" : "";
const contentHeight = await page.evaluate(() => document.documentElement.scrollHeight);

if (contentHeight <= SAFE_HEIGHT) {
  const outPath = path.join(OUT_DIR, `screenshot-${idx}${suffix}.png`);
  await page.screenshot({ path: outPath, fullPage: true });
  console.log(`Saved: ${outPath}`);
} else {
  const saved = [];
  let y = 0;
  let part = 1;
  while (y < contentHeight) {
    await page.evaluate((y) => window.scrollTo(0, y), y);
    await new Promise((r) => setTimeout(r, 120));
    const outPath = path.join(OUT_DIR, `screenshot-${idx}${suffix}-part${part}.png`);
    await page.screenshot({ path: outPath, fullPage: false });
    saved.push(outPath);
    y += viewportH;
    part += 1;
  }
  saved.forEach((p) => console.log(`Saved: ${p}`));
}

await browser.close();
