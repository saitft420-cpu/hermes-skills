---
name: bug-tracker
description: Centralized bug and error reporting system. Collects errors from cron jobs, scripts, and manual calls, writes them to the Discord #bugs-and-fixes channel and a local error log. Use when reporting errors, integrating new scripts with error reporting, or reviewing the integration guide.
---

# bug-tracker

Centralized error reporting. Any system can call `bug-report` to log failures to the Discord #bugs-and-fixes channel and the local error log.

## Scripts

- `scripts/bug-report` — CLI: sends structured error report to Discord #bugs-and-fixes + local log
- `scripts/cron-wrap` — Bash wrapper: runs any command, auto-reports on non-zero exit

## Setup (run once after skill install or update)

```bash
chmod +x skills/bug-tracker/scripts/bug-report
chmod +x skills/bug-tracker/scripts/cron-wrap
ln -sf $(pwd)/skills/bug-tracker/scripts/bug-report ~/.local/bin/bug-report
ln -sf $(pwd)/skills/bug-tracker/scripts/cron-wrap ~/.local/bin/cron-wrap
```

Test:
```bash
bug-report --source manual --title "Test" --severity info --message "bug-tracker is live"
```

## Quick Reference

**Send a report:**
```bash
bug-report --source <source> --title "<title>" [--severity error|warn|critical|info] [--message "<msg>"] [--context "key=val,key=val"]
```

**Wrap a cron/script:**
```bash
cron-wrap "job-name" command [args...]
```

## Delivery

All bug reports go to:
1. **Discord `#bugs-and-fixes`** — the `scripts/bug-report` CLI posts a severity-coloured
   embed to the channel webhook. This is where bugs actually land; the CLI has never
   written to Notion, whatever older prose said.
2. **Local log** — append to `memory/state/error-log.jsonl`
3. **macOS notification** — for critical/error severity only, via the notification queue

## Source Naming Convention
`type:name` — e.g. `cron:beeper-notion-tasks`, `cron:daily-reconstruction`, `script:name`, `manual`

## Severity: `critical` → `error` (default) → `warn` → `info`

## Integration Guide
See `references/integration.md` for: cron job wiring, script traps, manual reports, and severity guide.
