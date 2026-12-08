---
name: google-ads-keyword-research
description: Use when planning Google Ads keywords without Planner.
---

# Google Ads keyword research without Keyword Planner access

Pulls real Keyword Planner volumes/bids and competitor ads with free tools. Usually one workstream of a
full client plan: see skill `client-marketing-plan` for the orchestration and deliverable shape.

## Real volume + bid data (free)
- Ahrefs, Semrush, WordStream FKT, SE Ranking and SpyFu all CAPTCHA/401 the agent browser. Don't solve CAPTCHAs; skip them.
- KWS Trends works: https://www.kwstrends.com/google-ads-keyword-tool returns Google Keyword Planner avg monthly searches (last 12 months), monthly counts, top-of-page bid low/high **in USD**, competition. Countries: us, uk, ca, au, de, fr, es, it, jp, in. Limit ~20 lookups/browser/day; one lookup = up to 200 keywords.
- Call its API from a page on www.kwstrends.com (browser_exec, own `session=` name) instead of typing into the textarea (fill_input drops newlines):
  `fetch('/api/ads-volume',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mode:'volume'|'ideas',keywords:[...],url:'',country:'au'})}).then(r=>r.text())`
  Save the raw JSON to the project for provenance.
- Convert USD bids with a dated, sourced FX rate. Label them as top-of-page bid ranges, not CPCs.
- Planner gives close variants identical figures. Dedupe by (volume, 12 monthly counts) before totalling; bids can differ by cents between volume and ideas pulls.
- Very low top-of-page bids on a big generic term (e.g. 'virtual assistant australia') = job-seeker traffic; exclude.

## Competitor ads
- Live SERP ads are geo-served by IP, so a non-local browser can't see them. Use Ads Transparency Center: `https://adstransparency.google.com/?region=AU&domain=<domain>&format=TEXT&hl=en` (add hl=en or UI is localised). Count from text 'N ads'; creative links are `a[href*=creative]` (only ~4 load without scrolling).
- Creative detail page text has 'Last shown: <date>'. Ad text is an image (`html-renderer img`, tpc.googlesyndication.com/archive/simgad/...); download and read with vision, or screenshot after `window.scrollTo(0,420)` when the image URL 500s.

## Budget model
- Ceiling clicks = deduped volume x impression share x CTR (cite a benchmark CTR). Spend in two orders (cheapest CPC first vs strongest intent first) at low/mid/high bid cases; report booked calls at 3/5/8% with sourced benchmarks. State the conversion-rate ratio needed for intent-first to win.
- Keep the model in a rerunnable script so Keyword Planner forecasts can replace assumptions later.
