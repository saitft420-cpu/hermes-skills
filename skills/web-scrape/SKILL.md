---
name: web-scrape
description: >
  Scrape blog posts and website content via Apify and normalize into corpus format. Uses the
  apify/website-content-crawler actor for clean markdown extraction from any website. Supports
  sitemap-based discovery, URL prefix crawling, and manual URL lists. Triggers: "scrape blog",
  "web scrape", "scrape website", "blog scrape", "pull blog content", "scrape articles".
---

# Web Scrape

Scrape blog posts and website content via Apify and normalize into corpus-ready markdown files.

## Context

Blog and website content is first-order source material — the subject (or their company) authored it for publication. Unlike social media posts, blog articles are typically longer-form, more structured, and cover topics with more depth. They often contain frameworks, case studies, and how-to guides that are high-signal for corpus ingestion.

This skill is platform-agnostic. It works on any blog or content site (WordPress, Ghost, Webflow, Substack, custom CMS). The Apify actor handles rendering, JavaScript execution, and content extraction. The skill normalizes the output into the same markdown-with-frontmatter format used by `linkedin-scrape` and `x-scrape`.

## Prerequisites

1. **`APIFY_TOKEN` in environment** — check `$APIFY_TOKEN` before anything else. If missing, tell the user to set it.
2. **Target URL** — the blog index page or URL prefix (e.g., `https://coldiq.com/blog/`)
3. **Corpus directory** — `knowledge/corpus/{subject}/.raw/blog/` (create if needed)

## Architecture

```
Input: Subject name + blog URL + scrape mode
         │
    Step 1 ── Check APIFY_TOKEN
         │
    Step 2 ── Discover article URLs (crawl or manual list)
         │
    Step 3 ── Run Apify actor (apify/website-content-crawler)
         │
    Step 4 ── Poll for completion
         │
    Step 5 ── Download results
         │
    Step 6 ── Filter non-article pages
         │
    Step 7 ── Normalize to markdown files
         │
    Step 8 ── Report
         │
    Output: knowledge/corpus/{subject}/.raw/blog/{NNN}-{slug}.md
```

## Workflow

### Step 1 — Check Prerequisites

```bash
echo $APIFY_TOKEN
```

If empty, stop and tell the user: "APIFY_TOKEN not found in environment. Set it with `export APIFY_TOKEN=your_token` before running this skill."

Verify the target URL is well-formed and accessible.

### Step 2 — Discover Article URLs

Three modes, chosen based on what the user provides:

**Mode A: URL prefix crawl (default)**
Provide the blog index URL (e.g., `https://coldiq.com/blog/`). The actor will crawl from that URL and follow links matching the prefix. This is the most common mode — it discovers all articles linked from the blog listing pages.

**Mode B: Sitemap**
If the site has a sitemap (`/sitemap.xml`), fetch it first to get a complete URL list. Filter to blog/article URLs only. Pass the filtered list to the actor.

```bash
curl -s "{base_url}/sitemap.xml" | grep -o '<loc>[^<]*</loc>' | sed -E 's/<\/?loc>//g'
```

**Mode C: Manual URL list**
The user provides a list of specific URLs to scrape. Skip discovery entirely.

**Present the discovery results to the user before scraping.** Show the URL count and a sample of 5-10 URLs so they can confirm the scope.

### Step 3 — Run Apify Actor

Use `apify/website-content-crawler` — Apify's official general-purpose web content crawler. It renders pages (including JavaScript), extracts clean content, and outputs markdown.

```bash
curl -s "https://api.apify.com/v2/acts/apify~website-content-crawler/runs?token=$APIFY_TOKEN" \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "startUrls": [{"url": "{blog_index_url}"}],
    "crawlerType": "cheerio",
    "maxCrawlPages": {max_pages_or_200},
    "maxCrawlDepth": 2,
    "includeUrlGlobs": ["{url_prefix}**"],
    "excludeUrlGlobs": [
      "**?page=*",
      "**#*",
      "**/tag/**",
      "**/category/**",
      "**/author/**"
    ],
    "saveMarkdown": true,
    "removeElementsCssSelector": "nav, footer, header, .sidebar, .cookie-banner, .newsletter-signup, .social-share, .related-posts, .comments"
  }'
```

**Key parameters:**
- `crawlerType`: Use `cheerio` for static sites (faster, cheaper). Switch to `playwright:firefox` (or `playwright:adaptive`) if the site requires JavaScript rendering — bare `playwright` is not a valid crawlerType.
- `maxCrawlPages`: Default 200. Adjust based on expected article count.
- `maxCrawlDepth`: 2 is usually sufficient (index page → article page). Increase if articles are nested deeper.
- `includeUrlGlobs`: Restrict crawl to the blog section. Without this, the actor may crawl the entire site.
- `excludeUrlGlobs`: Skip pagination, tag, category, and author listing pages.
- `removeElementsCssSelector`: Strip navigation, footers, and other boilerplate.

**For sitemap or manual URL mode**, replace `startUrls` with the full list:
```json
"startUrls": [
  {"url": "https://example.com/blog/article-1"},
  {"url": "https://example.com/blog/article-2"}
]
```
And set `maxCrawlDepth: 0` (don't follow links from the provided URLs).

Save the run ID from the response for polling.

### Step 4 — Poll for Completion

Poll the run status until it reaches `SUCCEEDED` or `FAILED`:

```bash
curl -s "https://api.apify.com/v2/actor-runs/{run_id}?token=$APIFY_TOKEN"
```

Check the `data.status` field. Poll every 15 seconds. If status is `FAILED` or `TIMED-OUT`, report the error and stop.

### Step 5 — Download Results

Fetch the dataset items:

```bash
curl -s "https://api.apify.com/v2/actor-runs/{run_id}/dataset/items?token=$APIFY_TOKEN&format=json"
```

Parse the JSON response into individual page records.

### Step 6 — Filter Non-Article Pages

The crawler may capture non-article pages (index pages, about pages, contact pages). Filter them out:

1. **Remove listing/index pages** — pages whose content is primarily a list of links to other articles
2. **Remove utility pages** — about, contact, privacy, terms, careers, etc.
3. **Remove pages with very short content** — under 100 words of body text (likely nav-only pages)
4. **Remove duplicate content** — some sites serve the same article at multiple URLs (with/without trailing slash, with UTM params)

Log how many pages were filtered and why.

### Step 7 — Normalize

For each article page in the filtered results:

1. **Extract fields:**
   - `url` — the article URL
   - `title` — page title or first H1
   - `text` or `markdown` — the article content (actor outputs markdown)
   - `publishedDate` — if available from metadata (og:article:published_time, schema.org, etc.)
   - `author` — if available from metadata

2. **Sort articles** by published date if available, otherwise by URL alphabetically

3. **Generate filename:** `{NNN}-{slug}.md` where:
   - NNN is the sequence number (001, 002, ...)
   - slug is derived from the URL path or title (kebab-case, max 60 chars)

4. **Write markdown file** with frontmatter:

```yaml
---
source: web
author: {Author Name or Site Name}
site: {domain}
date: {YYYY-MM-DD or "unknown"}
type: article
url: {article_url}
title: {article_title}
extracted: {YYYY-MM-DD}
---
```

5. **Content body:** The article content as markdown. The actor's `saveMarkdown: true` (its default) handles conversion from HTML. If the markdown quality is poor (lots of artifacts, broken links), note it in the report.

6. **Skip empty articles** — if body text is empty or whitespace-only after stripping frontmatter, skip it

### Step 8 — Report

After normalization completes, report:
- Total pages crawled by Apify
- Pages filtered (listing pages, utility pages, short content, duplicates)
- Articles saved (after filtering)
- Total word count across all files
- Date range (if publish dates were extractable)
- Output directory path
- Content quality note (clean markdown vs. artifacts)

## Actor Fallback Chain

| Priority | Actor | Notes |
|----------|-------|-------|
| 1 | `apify/website-content-crawler` | Official Apify actor. Handles JS rendering, outputs markdown. |
| 2 | `apify/cheerio-scraper` | Lighter weight, no JS rendering. Use if website-content-crawler is overkill. |
| 3 | Manual fetch via `curl` + HTML-to-markdown | Last resort for simple static sites. |

## Known Constraints

- Blog structures vary wildly. The `excludeUrlGlobs` and `removeElementsCssSelector` may need per-site tuning.
- Some blogs use infinite scroll — `cheerio` crawler type won't handle this. Switch to `playwright:firefox` if articles aren't being discovered.
- Publish dates are often missing or inconsistent. The skill tries multiple metadata sources but defaults to "unknown" if none are found.
- Paywalled or gated content will be scraped as the teaser/excerpt only. Note this in the report if detected.
- Substack blogs have their own structure — the URL prefix is usually `{name}.substack.com/p/`. The actor handles this fine but the `excludeUrlGlobs` may need adjustment.

## File Conventions

| Type | Pattern | Example |
|------|---------|---------|
| Article files | `knowledge/corpus/{subject}/.raw/blog/{NNN}-{slug}.md` | `knowledge/corpus/alex-vacca/.raw/blog/001-anatomy-of-7m-arr-lead-gen-agency.md` |

## References

- `skills/linkedin-scrape/SKILL.md` — sibling platform scrape skill (frontmatter pattern)
- `skills/x-scrape/SKILL.md` — sibling platform scrape skill (multi-actor strategy pattern)
- `skills/corpus-extraction/references/platform-actors.md` — Apify actor registry (add web actors here after first successful run)
