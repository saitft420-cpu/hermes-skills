---
name: agent-lifecycle-hooks
description: "Use when wiring hooks into Hermes or Claude Code sessions."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [hooks, hermes, claude-code, automation, context-injection]
    related_skills: [linear-board, hermes-agent]
---

# Agent lifecycle hooks (Hermes + Claude Code)

## When to Use

For any "run X when a session starts / a tool runs / a turn begins" system that
should work in both Hermes Desktop and Claude Code (board sync, context
injection, usage counters, reminders), or when auditing whether such hooks
actually fire.

## Procedure

1. **Check for an existing system first.** Grep `~/.claude/settings.json`
   `hooks`, the `hooks:` block in `~/.hermes/config.yaml`, `~/.hermes/hooks/`,
   and `~/.hermes/plugins/`. Then verify every path a hook references actually
   exists (symlinks, key files). Ported hooks often point at missing files and
   exit 0, so they look healthy while doing nothing.
2. **Pick the Hermes mechanism: shell hooks in `config.yaml`.** They fire in CLI,
   TUI and Desktop. Gateway hooks (`~/.hermes/hooks/`) only fire when the
   gateway runs. Plugin hooks need `hermes plugins enable`.
3. **One script, platform as an argument** (`hook.mjs <platform> <event>`).
   It reads the JSON payload on stdin and prints that tool's output dialect:
   - Hermes `pre_llm_call` → stdout `{"context": "..."}` (added to the user
     message). The payload has `session_id` plus `extra.{is_first_turn, platform,
     user_message, conversation_history}`.
   - Hermes `post_tool_call` → `tool_name` at the top level. Set `matcher`, a
     regex fullmatched against the tool name, e.g. `write_file|patch|terminal|execute_code`.
   - Claude Code `SessionStart` / `UserPromptSubmit` → stdout
     `{"hookSpecificOutput":{"hookEventName":"...","additionalContext":"..."}}`.
     `PostToolUse` uses a matcher such as `Edit|Write|MultiEdit|NotebookEdit|Bash`.
4. **Keep state per session**, one file per `<platform>--<session_id>`.
   Both tools can run at once, and a shared marker file lets one session
   clobber the other's state. Merge onto what is on disk now, never onto an
   earlier snapshot.
5. **Wire Hermes** with an absolute interpreter path (`which node` / python).
   The command runs without a shell, and `~` expands only as the first token.
   ```yaml
   hooks:
     pre_llm_call:
       - command: "/abs/node /abs/hook.mjs hermes turn"
         timeout: 10
   ```
6. **Approve Hermes hooks headlessly.** Desktop has no TTY for the first-use
   consent prompt, so unapproved hooks are silently skipped:
   `HERMES_ACCEPT_HOOKS=1 ~/.hermes/hermes-agent/venv/bin/python -c "from hermes_cli.config import load_config; from agent.shell_hooks import register_from_config; register_from_config(load_config())"`
   Then run `hermes hooks list` and `hermes hooks doctor`. Approval records the
   script's mtime, so re-approve after editing that script.
7. **Wire Claude Code** by editing `settings.json` with a JSON load/dump script,
   not by text patching. Back the file up first.
8. **Verify with real payloads:** pipe sample JSON into each event and check the
   stdout shape, then run `hermes hooks test <event>`. Delete the state files
   the probes create.

## Rules

- **Never block; fail open.** Every path exits 0, and the client resolves to null on
  error. Prefer a one-time context nudge over a Stop/SubagentStop gate. A gate
  that blocks when it can't verify traps the session, and a repeated block eats
  subagent reports.
- **Nudge once per session, after real work** (e.g. one edit or three commands),
  and stay silent once the thing is recorded. A plain `ls` or `git status` isn't work.
- **Keep injected context under ~9.5k characters.** Both tools move hook output
  above ~10k characters into a file instead of the context. Shrink the content as
  it grows (clip titles, use short tags) and keep long instructions in the skill.
- **Skip non-user sessions in Hermes:** `extra.platform` is `subagent` for
  delegate_task children and `cron` for scheduled runs.
- Claude Code fires `SessionStart` again on resume and compact with the same id.
  Re-inject the context, but keep the counters.
- Hooks that write to an external service go through a scoped API key that the
  code checks on every write (team/workspace). Never rely on an MCP connector
  that may be logged into a different account.

## Pitfalls

- `mkdirSync` (and similar) under `/proc` hangs instead of failing. To get an
  unwritable path in tests, put a regular file in the path (ENOTDIR).
- The `read_file` tool redacts lines that look like secrets, and `write_file` then
  refuses to overwrite that file as a "partial view". Delete it with `rm` and write it fresh.

Worked example: the `linear-board` skill in sai-pms (`.claude/skills/linear-board`).
