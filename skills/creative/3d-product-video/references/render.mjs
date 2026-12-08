// Headless GPU frame renderer for a three.js plate page exposing window.renderFrame(t,K,shutter,fps), __ready, __meta.
// usage (from <project>/): node tools/render.mjs --out plates --name plate.mp4 --fps 30 --K 4 --shutter 0.5 --ss 1.5 [--page spot.html]
//        node tools/render.mjs --out plates/chk --stills "1.2,5.5" --ss 1
// --name MUST end in .mp4. Writes <name>.camera.json (per-frame t, angle, dist, back).
import { chromium } from '../../../node_modules/playwright/index.mjs';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
import { spawn } from 'node:child_process';
const A = Object.fromEntries(process.argv.slice(2).reduce((a, x, i, arr) => x.startsWith('--') ? [...a, [x.slice(2), arr[i + 1]]] : a, []));
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const mime = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.png': 'image/png', '.json': 'application/json', '.css': 'text/css', '.ttf': 'font/ttf', '.f32': 'application/octet-stream' };
const srv = http.createServer((q, r) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': mime[path.extname(f)] || 'application/octet-stream', 'access-control-allow-origin': '*' }); fs.createReadStream(f).pipe(r);
}).listen(0);
const port = srv.address().port;
const br = await chromium.launch({ args: ['--use-angle=gl', '--use-gl=angle', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] });
const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
pg.on('console', m => { const t = m.text(); if (/error|warn|fail/i.test(t)) console.log('[page]', t.slice(0, 400)); });
pg.on('pageerror', e => console.log('[pageerror]', String(e).slice(0, 600)));
await pg.goto(`http://localhost:${port}/tools/${A.page || 'spot.html'}?ss=${A.ss || 1.5}`);
await pg.waitForFunction('window.__ready===true', null, { timeout: 120000 });
const meta = await pg.evaluate('window.__meta'); console.log('meta', JSON.stringify(meta));
const fps = +(A.fps || 30), K = +(A.K || 1), shutter = +(A.shutter || 0.5);
fs.mkdirSync(A.out, { recursive: true });
if (A.stills) {
  for (const t of A.stills.split(',').map(Number)) {
    const r = await pg.evaluate(([t, K, sh, fps]) => window.renderFrame(t, K, sh, fps), [t, K, shutter, fps]);
    fs.writeFileSync(path.join(A.out, `s_${t.toFixed(2)}.png`), Buffer.from(r.data.split(',')[1], 'base64'));
  }
} else {
  const t0 = +(A.t0 || 0), t1 = +(A.t1 || meta.T_END), n = Math.round((t1 - t0) * fps);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path.join(A.out, A.name || 'plate.mp4')], { stdio: ['pipe', 'inherit', 'inherit'] });
  const log = []; const t00 = Date.now();
  for (let i = 0; i < n; i++) {
    const t = t0 + i / fps;
    const r = await pg.evaluate(([t, K, sh, fps]) => window.renderFrame(t, K, sh, fps), [t, K, shutter, fps]);
    log.push({ i, t: +t.toFixed(4), angle: r.info.angle, dist: r.info.dist, back: r.info.back });
    if (!ff.stdin.write(Buffer.from(r.data.split(',')[1], 'base64'))) await new Promise(res => ff.stdin.once('drain', res));
    if (i % 30 === 0) console.log(`frame ${i}/${n} ${(Date.now() - t00) / 1000 | 0}s`);
  }
  ff.stdin.end(); await new Promise(res => ff.on('close', res));
  fs.writeFileSync(path.join(A.out, (A.name || 'plate.mp4') + '.camera.json'), JSON.stringify(log));
}
await br.close(); srv.close();
