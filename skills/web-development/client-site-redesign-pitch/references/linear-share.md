# Sharing images and files on a Linear comment

Local paths and `MEDIA:` tags mean nothing on Linear. Upload each file as a
Linear asset, then reference the returned `assetUrl` in the comment body.
This uses the CC board's own GraphQL client (Resonans key, never the MCP
connector).

```js
// node upload.mjs, run from the folder holding the files
import { gql } from '/home/ceekaycabz/.claude/skills/linear-board/scripts/api.mjs';
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
const out = {};
for (const f of readdirSync('.')) {
  const buf = readFileSync(f);
  const ct = f.endsWith('.zip') ? 'application/zip' : 'image/jpeg';
  const r = await gql(`mutation($ct:String!,$fn:String!,$sz:Int!){fileUpload(contentType:$ct,filename:$fn,size:$sz){uploadFile{uploadUrl assetUrl headers{key value}}}}`,
                      { ct, fn: f, sz: buf.length });
  const u = (r.fileUpload || r.data?.fileUpload).uploadFile;
  const h = { 'Content-Type': ct, 'Cache-Control': 'public, max-age=31536000' };
  for (const x of u.headers) h[x.key] = x.value;   // signed headers are required
  const put = await fetch(u.uploadUrl, { method: 'PUT', headers: h, body: buf });
  if (!put.ok) throw new Error(f + ' ' + put.status);
  out[f] = u.assetUrl;
}
writeFileSync('assets.json', JSON.stringify(out, null, 1));
```

Comment body: a bold one-line caption then `![name](assetUrl)` per image,
and `[file.zip](assetUrl)` for downloads. Name files with a numeric prefix
(`1-hero.jpg`) and sort numerically so the comment reads in page order.
After posting, query the issue's latest comment and count `![` to confirm
every image landed.
