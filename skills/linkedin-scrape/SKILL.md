---
name: linkedin-scrape
description: >
  Scrape a LinkedIn profile's posts via Apify and normalize into corpus format. Uses the
  harvestapi/linkedin-profile-posts actor (no-cookie, no authentication required). Outputs individual
  markdown files with engagement metrics and YAML frontmatter. Triggers: "scrape linkedin",
  "linkedin scrape", "linkedin posts", "pull linkedin content".
---

# LinkedIn Scrape

Scrape a LinkedIn profile's posts via Apify and normalize into corpus-ready markdown files.

## Context

LinkedIn posts are first-order content — the subject's direct, unmediated writing. They're typically the highest-volume source in a corpus (post counts vary widely, from ~50 to 750+ depending on the subject). The scrape itself is straightforward; the value is in consistent normalization so downstream skills (corpus-assembly, corpus-ingestion) get uniform input.

## Prerequisites

1. **`APIFY_TOKEN` in environment** — check `$APIFY_TOKEN` before anything else. If missing, tell the user to set it.
2. **LinkedIn profile URL** — full URL like `https://www.linkedin.com/in/jane-doe`
3. **Corpus directory** — `knowledge/corpus/{subject}/.raw/linkedin/` (create if needed)

## Architecture

```
Input: Subject name + LinkedIn profile URL
         │
    Step 1 ── Check APIFY_TOKEN
         │
    Step 2 ── Run Apify actor (harvestapi/linkedin-profile-posts)
         │
    Step 3 ── Poll for completion
         │
    Step 4 ── Download results
         │
    Step 5 ── Normalize to markdown files
         │
    Step 6 ── Report
         │
    Output: knowledge/corpus/{subject}/.raw/linkedin/{NNN}-{YYYY-MM-DD}.md
```

## Workflow

### Step 1 — Check Prerequisites

```bash
echo $APIFY_TOKEN
```

If empty, stop and tell the user: "APIFY_TOKEN not found in environment. Set it with `export APIFY_TOKEN=your_token` before running this skill."

Verify the LinkedIn profile URL is well-formed (should contain `linkedin.com/in/`).

### Step 2 — Run Apify Actor

Use the `harvestapi/linkedin-profile-posts` actor (no-cookie, confirmed working across all subjects).

```bash
curl -s "https://api.apify.com/v2/acts/harvestapi~linkedin-profile-posts/runs?token=$APIFY_TOKEN" \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "targetUrls": ["{linkedin_profile_url}"],
    "maxPosts": {max_posts_or_750}
  }'
```

Save the run ID from the response for polling.

**Known ceiling:** The LinkedIn API enforces a platform-side limit. Expect 200-750 posts depending on the profile's activity level and LinkedIn's current restrictions.

### Step 3 — Poll for Completion

Poll the run status until it reaches `SUCCEEDED` or `FAILED`:

```bash
curl -s "https://api.apify.com/v2/actor-runs/{run_id}?token=$APIFY_TOKEN"
```

Check the `status` field. Poll every 15 seconds, for at most 10 minutes. If status is `FAILED`, `TIMED-OUT`, or `ABORTED`, report the error and stop. If the run is still not terminal after 10 minutes, stop polling and report the run ID so it can be checked manually.

### Step 4 — Download Results

Fetch the dataset items:

```bash
curl -s "https://api.apify.com/v2/actor-runs/{run_id}/dataset/items?token=$APIFY_TOKEN&format=json"
```

Parse the JSON response into individual post records.

### Step 5 — Normalize

For each post in the results:

1. **Extract fields:**
   - `text` or `commentary` — the post body
   - `postedDate` or `publishedAt` — post date (normalize to YYYY-MM-DD)
   - `url` or `postUrl` — direct link to the post
   - `numLikes`, `numComments`, `numReposts` — engagement metrics (default to 0 if missing)

2. **Sort posts** by date, most recent first

3. **Generate filename:** `{NNN}-{YYYY-MM-DD}.md` where NNN is the sequence number (001, 002, ...)

4. **Write markdown file** with frontmatter:

```yaml
---
source: linkedin
author: {Subject Name}
profile: {linkedin_profile_url}
date: {YYYY-MM-DD}
type: post
url: {post_url}
likes: {N}
comments: {N}
reposts: {N}
extracted: {YYYY-MM-DD}
---
```

5. **Content body:** Post text as-is. If the post includes images, append at the bottom:

```markdown

---
**Images:**
- {image_url_1}
- {image_url_2}
```

6. **Skip empty posts** — if post body is empty or whitespace-only, skip it

### Step 6 — Report

After normalization completes, report:
- Total posts downloaded from Apify
- Posts saved (after filtering empty ones)
- Total word count across all files
- Date range (oldest post → newest post)
- Output directory path

## Known Constraints

- LinkedIn scraper ceiling: ~200-750 posts depending on profile activity and LinkedIn's current API limits
- No sub-comments (top-level posts only)
- Some profiles return far fewer posts than expected (can range from 50 to 750)
- The no-cookie actor does not require LinkedIn authentication, making it more reliable but potentially limited in reach

## File Conventions

| Type | Pattern | Example |
|------|---------|---------|
| Post files | `knowledge/corpus/{subject}/.raw/linkedin/{NNN}-{YYYY-MM-DD}.md` | `knowledge/corpus/jane-doe/.raw/linkedin/001-2026-03-19.md` |
