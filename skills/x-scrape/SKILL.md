---
name: x-scrape
description: >
  Scrape an X/Twitter profile's posts and thread replies via Apify, deduplicate across actors,
  and normalize into corpus format. Uses a multi-actor strategy with fallback chain. Supports
  optional reply enrichment for high-engagement posts. Triggers: "scrape x", "x scrape",
  "twitter scrape", "scrape tweets", "pull x content".
---

# X Scrape

Scrape an X/Twitter profile's posts + thread replies via Apify, deduplicate, filter, and normalize.

## Context

X scraping is the most complex platform scrape. No single Apify actor reliably captures everything — a search query returns at most ~600 posts and may not cover its whole date window, several actors cap Free Plan accounts at 10 items, and reply scraping requires batching in groups of 5 URLs. This skill codifies the multi-actor strategy and deduplication logic developed across multiple extraction runs.

X content varies dramatically by subject. Some people use X as top-of-funnel distribution (hooks + CTAs), while others have thread replies that contain deep methodology. The reply enrichment step is optional and should be calibrated per subject.

## Prerequisites

1. **`APIFY_TOKEN` in environment** — check `$APIFY_TOKEN` before anything else
2. **X handle** — e.g., `@janedoe` (with or without the @)
3. **Corpus directory** — `knowledge/corpus/{subject}/.raw/x/` (create if needed)

## Architecture

```
Input: Subject name + X handle + reply depth option
         │
    Step 1 ── Check APIFY_TOKEN
         │
    Step 2 ── Primary scrape (kaitoeasyapi tweet scraper, date-windowed)
         │
    Step 3 ── Supplementary scrape (scraper_one/x-posts-search)
         │
    Step 4 ── Deduplicate by tweet ID
         │
    Step 5 ── Filter trivial posts
         │
    Step 6 ── Reply enrichment (optional)
         │         ├─ Batch top posts in groups of 5
         │         └─ Run scraper_one/x-post-replies-scraper per batch
         │
    Step 7 ── Normalize to markdown files
         │
    Step 8 ── Report + signal assessment
         │
    Output: knowledge/corpus/{subject}/.raw/x/{NNN}-{YYYY-MM-DD}.md
```

## Workflow

### Step 1 — Check Prerequisites

```bash
[ -n "$APIFY_TOKEN" ] && echo "APIFY_TOKEN set" || echo "APIFY_TOKEN missing"
```

If empty, stop and tell the user to set it.

Normalize the X handle — strip leading `@` if present. Confirm the handle format looks valid.

### Step 2 — Primary Scrape

Use `kaitoeasyapi/twitter-x-data-tweet-scraper-pay-per-result-cheapest` ($0.18 per 1,000 tweets, no Free Plan cap). `sovereigntaylor/twitter-scraper` stopped resolving in August 2026.

```bash
curl -s "https://api.apify.com/v2/acts/kaitoeasyapi~twitter-x-data-tweet-scraper-pay-per-result-cheapest/runs?token=$APIFY_TOKEN" \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "twitterContent": "from:{handle_without_at} -filter:replies since:2026-01-01_00:00:00_UTC until:2026-06-30_23:59:59_UTC",
    "maxItems": 600,
    "queryType": "Latest"
  }'
```

Poll for completion (same pattern as linkedin-scrape Step 3). Download results.

**Expected yield:** up to ~600 items per query, and a query does not always cover its whole window — check the returned date range and split the window where it falls short. Drop `-filter:replies` for a second pull when the subject's replies carry methodology. Output fields: `id`, `text`, `createdAt` (`Thu Aug 27 21:32:45 +0000 2026`), `isReply`, `inReplyToUsername`, `likeCount`, `replyCount`, `retweetCount`, `quoteCount`, `viewCount`, `author.userName`, `extendedEntities.media[].media_url_https`.

### Step 3 — Supplementary Scrape

Use `scraper_one/x-posts-search` to catch recent posts not in the syndication results.

```bash
curl -s "https://api.apify.com/v2/acts/scraper_one~x-posts-search/runs?token=$APIFY_TOKEN" \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "query": "from:{handle_without_at}",
    "maxItems": 100
  }'
```

Poll for completion. Download results.

**Note:** This is a paid actor, and on the Apify Free Plan it returns 10 items whatever `maxItems` says (the run log prints the cap). If it fails or returns 0 results, continue with primary scrape results only — don't block the pipeline.

### Step 4 — Deduplicate

Merge results from both actors:
1. Extract tweet ID from each result (field varies by actor — check `id`, `tweetId`, `id_str`)
2. Build a map of tweet ID → record
3. When duplicates exist, keep the record with more metadata (engagement metrics, full text)
4. Log: "N tweets from primary, M from supplementary, K unique after dedup"

### Step 5 — Filter

Remove trivial posts:
- Posts with fewer than 5 words
- Emoji-only posts
- Posts that are just a URL with no commentary
- Retweets without quote text (pure RTs, not quote tweets)

Log how many posts were filtered and why.

### Step 6 — Reply Enrichment (Optional)

**Skip this step if the user specified `reply_depth: none`.**

Reply enrichment adds thread replies to the corpus. Valuable when the subject's replies contain methodology, but low-value when replies are just CTAs or engagement bait.

**For `reply_depth: top-20`:**
1. Sort posts by reply count, take top 20
2. Batch into groups of 5 URLs (actor limit: 5 URLs per run)
3. For each batch, run `scraper_one/x-post-replies-scraper`:

```bash
curl -s "https://api.apify.com/v2/acts/scraper_one~x-post-replies-scraper/runs?token=$APIFY_TOKEN" \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "urls": ["{url1}", "{url2}", "{url3}", "{url4}", "{url5}"],
    "maxReplies": 50
  }'
```

4. Poll and download each batch
5. Separate replies by author:
   - **Creator self-replies** (`type: self-reply`) — the subject replying to their own tweet (may contain methodology)
   - **Audience replies** — other users replying (skip unless `reply_depth: all`)

**For `reply_depth: all`:**
Same as top-20 but process ALL posts that have replies, not just top 20. Include audience replies with `author_type: audience` in frontmatter.

### Step 7 — Normalize

For each post/reply:

1. **Extract fields:**
   - `full_text` or `text` — tweet content
   - `created_at` or `timestamp` — normalize to YYYY-MM-DD
   - `url` — direct tweet URL (construct from handle + tweet ID if not provided)
   - `favorite_count`/`likes`, `reply_count`/`replies`, `retweet_count`/`retweets`, `quote_count`/`quotes`

2. **Sort** by date, most recent first

3. **Determine type:**
   - `post` — standalone tweet
   - `thread-reply` — reply to another user's tweet
   - `self-reply` — reply to the subject's own tweet

4. **Generate filename:** `{NNN}-{YYYY-MM-DD}.md`

5. **Write markdown file** with frontmatter:

```yaml
---
source: x
author: {Subject Name}
profile: https://x.com/{handle}
date: {YYYY-MM-DD}
type: {post | thread-reply | self-reply}
url: {tweet_url}
likes: {N}
replies: {N}
retweets: {N}
quotes: {N}
extracted: {YYYY-MM-DD}
---
```

For reply-enriched posts, add `reply_to: {parent_tweet_id}` and optionally `author_type: {creator | audience}` to frontmatter.

6. **Content body:** Tweet text as-is. If tweet includes images, append:

```markdown

---
**Images:**
- {image_url}
```

### Step 8 — Report

After normalization:
- Total posts from primary actor
- Total posts from supplementary actor
- Unique posts after dedup
- Posts filtered (and reasons)
- Reply enrichment results (if applicable): total replies, creator self-replies vs. audience
- Final file count saved
- Total word count
- Date range
- **Signal assessment:** Based on content, characterize the subject's X usage:
  - Distribution-heavy (hooks + CTAs, low methodology density)
  - Methodology-heavy (thread replies with deep content)
  - Mixed (some methodology, some distribution)
  - This assessment helps calibrate expectations for corpus-ingestion

## Actor Fallback Chain

If primary actors fail, try alternatives in this order:

| Priority | Actor | Type | Notes |
|----------|-------|------|-------|
| 1 | `sovereigntaylor/twitter-scraper` | Syndication | Free, ~100 post cap |
| 2 | `scraper_one/x-posts-search` | Search | Paid, catches recent posts |
| 3 | `web.harvester/easy-twitter-search-scraper` | Authenticated search | Requires rental, but handles date-windowed queries |
| fallback | Flag for manual intervention | — | If all actors fail, document what was tried |

**Actors confirmed dead (do not retry):**
- `quacker/twitter-scraper` — syndication API blocked
- `shanes/tweet-flash` — developer shut down
- `pratikdani/discover-twitter-profiles-posts` — returns 0 results

## Known Constraints

- Syndication API caps at ~100 most recent posts
- Reply scraper caps at 5 URLs per run — batching required
- Some actors fail silently (expect to try multiple actors before finding working ones)
- Thread-reply signal value varies by subject — always assess before deep reply scraping
- X rate limits can cause intermittent failures — retry once before flagging

## File Conventions

| Type | Pattern | Example |
|------|---------|---------|
| Post files | `knowledge/corpus/{subject}/.raw/x/{NNN}-{YYYY-MM-DD}.md` | `knowledge/corpus/jane-doe/.raw/x/001-2026-03-20.md` |

## References

- `skills/corpus-extraction/references/platform-actors.md` — actor status registry (active/dead X actors, run ID refs)
