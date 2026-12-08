# Context.dev: brand, style and scrape data from a domain

Context.dev is a hosted web data API (scrape, crawl, map, search, brand lookup, styleguide, competitors, people,
news). Use it to shortcut step 3 of the brand procedure, and as the main collector for a full service teardown.
Still confirm against the page source and screenshots: the brand call's colour list is short (often 2 hexes) and is
the logo palette, not the interface palette.

## Before use
- The CLI is `context-dev`; it reads the key from the `CONTEXT_DEV_API_KEY` environment variable, which lives in
  the Hermes env file. Terminal calls don't inherit it automatically: export it from that file inside the same
  call that runs the CLI. Check that it exists without printing its value.
- **Run calls one at a time.** The account allows one in-flight request; parallel calls (backgrounded jobs, several
  tools at once) come back `429 RATE_LIMITED` (`limit_type: concurrency`, nothing charged). Chain them in one
  sequential loop instead.
- Read the balance from `key_metadata.credits_remaining` in any JSON response rather than assuming the free 1,000.
  Rough costs: scrape/map 1, crawl 1 per page, search 1 per 10 results, brand/styleguide/competitors 10, answers
  10 (fast) or 100 (ultra). Ask before big crawls, batches or monitors and always bound them.

## Calls
```bash
context-dev brand retrieve --type by_domain --domain <host> --format json \
  --transform '{title:brand.title,colors:brand.colors.#.hex,desc:brand.description}'
context-dev web extract-styleguide --domain <host> --format json > styleguide.json
context-dev web extract-competitors --domain <host> --format json > competitors.json
# whole site to markdown in one call (results[].markdown; ~1 min for ~120 pages)
context-dev web web-crawl-md --url https://www.<host>/ --max-pages 400 --max-depth 6 --include-links --include-images \
  --exclude-url-regex '(wp-content|wp-json|feed|/tag/|/author/|/page/[0-9]+)' --format json > crawl.json
context-dev web search --query '"<Brand>" -site:<host>' --num-results 20 --format json
```
- The CLI has no map or scrape command. Use the REST API on api.context.dev with the key as a bearer token:
  `GET /v1/web/urls?domain=<host>` (URL inventory, 1 credit) and `POST /v1/web/scrape` with body
  `{"url":..., "formats":{"markdown":true}, "sharedParams":{"mainContentOnly":true}}` (page text in
  `.markdown.data`), or an SDK.
- After a crawl, diff it against the site's own sitemap (`/sitemap_index.xml` and its child sitemaps, free to fetch)
  by URL slug, then scrape the missing URLs one by one. The crawl skips pages its depth or link graph never reaches,
  and an excluded legal page can hold contract rules.
- Write each `results[]` item to its own `pages/<slug>.md` with the URL in a header comment so later readers can
  grep and cite filenames.
- `news search --search-by` takes `type` `natural_language` or `entity`, not `query`.
- Use `--transform` (GJSON) to keep responses small; full brand payloads are large.

## Setup (if missing)
1. Key: when the user hands one over in chat, store it as `CONTEXT_DEV_API_KEY` in the Hermes env file (back the
   file up first, owner-only permissions), never repeat it in a reply, and tell the user it now sits in chat history
   and can be rotated on the context.dev API keys page.
2. CLI: latest Linux amd64 tarball from github.com/context-dot-dev/context-dev-cli/releases, binary into
   `~/.local/bin`. The checksum asset is `context-dev_<ver>_checksums.txt` (a plain `checksums.txt` URL 404s);
   verify with `sha256sum -c`.
3. Smoke test with one `brand retrieve` on a known domain.
4. Optional in-agent tools: the hosted MCP server `https://mcp.context.dev/mcp` with OAuth sign-in. It goes in the
   global Hermes config, so ask the user first; they finish sign-in in their browser.
