# Integration Guide — bug-tracker

## Setup (one-time)

After installing the skill, make scripts executable and add them to PATH:

```bash
chmod +x skills/bug-tracker/scripts/bug-report
chmod +x skills/bug-tracker/scripts/cron-wrap
ln -sf $(pwd)/skills/bug-tracker/scripts/bug-report ~/.local/bin/bug-report
ln -sf $(pwd)/skills/bug-tracker/scripts/cron-wrap ~/.local/bin/cron-wrap
```

Test it:
```bash
bug-report --source manual --title "Test report" --severity info --message "Hello from bug-tracker 🜏"
```

---

## Cron Jobs

Wrap any cron command with `cron-wrap`:

**Before:**
```bash
# openclaw cron
python3 scripts/beeper_notion_tasks.py
```

**After:**
```bash
cron-wrap "beeper-notion-tasks" python3 scripts/beeper_notion_tasks.py
```

For cron jobs defined in OpenClaw config (`openclaw.json` → `crons`), update the command field:
```json
{
  "name": "beeper-notion-tasks",
  "schedule": "*/30 * * * *",
  "command": "cron-wrap beeper-notion-tasks python3 scripts/beeper_notion_tasks.py"
}
```

---

## Sub-Agents

From within a sub-agent or session, call `bug-report` via `exec`:

```python
# On unexpected error in sub-agent
exec(command="bug-report --source 'subagent:label' --title 'Task failed unexpectedly' --severity error --message 'details here'")
```

Or use the Python script directly from another Python script:
```python
import subprocess
subprocess.run([
    "bug-report",
    "--source", "subagent:daily-journal",
    "--title", "Daily journal sub-agent failed",
    "--severity", "error",
    "--message", str(exception),
])
```

---

## Heartbeat

In heartbeat checks, when a silent check fails (e.g., Notion API error, Beeper timeout):

```bash
bug-report \
  --source heartbeat \
  --title "Notion API unreachable during heartbeat" \
  --severity warn \
  --message "Connection refused after 3 retries" \
  --context "check=notion,time=$(date -u +%H:%M)"
```

---

## Shell Scripts

Wrap entire scripts or specific blocks:

```bash
# Option 1: wrap the whole script with cron-wrap (easiest)
cron-wrap "my-script" bash /path/to/script.sh

# Option 2: trap inside a script
trap 'bug-report --source script:my-script --title "Script crashed" --severity error --context "line=$LINENO,exit=$?"' ERR
```

---

## Manual Reports

From the terminal or any agent session at any time:

```bash
# Quick error
bug-report --source manual --title "Something broke" --severity critical --message "Details..."

# Pipe output
some-command 2>&1 | bug-report --source manual --title "Command failed" --message -

# Warn about something that didn't crash but smells off
bug-report --source manual --title "Unusual state detected" --severity warn --context "tasks_pending=47"
```

---

## Severity Guide

| Level | When to use |
|-------|-------------|
| `critical` | Complete system failure, data loss risk, needs immediate attention |
| `error` | Job/task/script failed with non-zero exit or exception (default) |
| `warn` | Degraded behavior, skipped step, something fishy but non-fatal |
| `info` | Noteworthy events, non-errors worth logging (e.g., large queue detected) |

---

## Source Naming Convention

Use `type:name` format for easy scanning in Discord:

| Source string | When |
|---------------|------|
| `cron:job-name` | Cron job failures (auto-set by cron-wrap) |
| `subagent:label` | Sub-agent session errors |
| `heartbeat` | Heartbeat check failures |
| `script:name` | Standalone scripts |
| `hook:name` | OpenClaw hooks |
| `manual` | Direct call by agent or human |
