---
name: third-party-skill-installation
description: Use when installing a third-party skill bundle or MCP tool.
---

# Installing third-party skill bundles and agent tools

Applies to requests like "install X's skills", "add the skills from repo Y", "make those the default", or "install this" pointing at a repo for an MCP server/agent tool with its own `setup` command that registers into many agents (Claude Code, Codex, OpenCode, Hermes...). For that second kind follow `references/mcp-tool-setup.md`, not the hub procedure below.

## Procedure

1. **Clarify scope first** (one `clarify` call, two questions): where it goes (Hermes global `~/.hermes/skills` / Claude Code plugin / repo-local) and what "default" means (replace overlapping skills vs coexist). "Default" is ambiguous; don't guess.
2. **Survey the bundle**: `git clone --depth 1` into the scratch dir, `find skills -name SKILL.md`, read frontmatter (`name`, `description`, `disable-model-invocation`). Take the stable folders; skip `in-progress/`, `deprecated/`, and niche `misc/` unless asked.
3. **Check name collisions** against `hermes skills list`. Skip or rename (`--name`) any clash: a duplicate name shadows the user's existing skill.
4. **Verify resolution once**: `hermes skills inspect <owner>/<repo>/<skill>`.
5. **Install via the Hermes hub, not `npx skills`**: loop `hermes skills install <owner>/<repo>/<skill> --category <author> --yes`. The hub records provenance so `hermes skills update` works, and support files (`references/`, `scripts/`, extra .md) come along. Spot-check one multi-file skill dir afterwards.
6. **Make it the default by disabling overlaps, never deleting**: `hermes config set skills.disabled '["old-a","old-b"]'`. Map overlaps explicitly (e.g. built-in test-driven-development to tdd, systematic-debugging to a debugging skill, requesting-code-review to code-review, spike to prototype); keep built-ins with no real equivalent. The command prints "not a recognized config key" but the setting is read; confirm with `hermes skills list` showing `disabled`. Undo: `'[]'`. `skills.disabled` is a full-list overwrite: merge with any existing value (`hermes config get skills.disabled`) first.
7. **Report**: installed list, the overlap swap table, what was skipped and why, that changes apply next session, any one-time setup skill the bundle ships (e.g. a `setup-*` skill run per repo), and which skills are user-invoked only (`disable-model-invocation: true`).

## Pitfalls

- MCP/agent tools with their own `setup`: always dry-run first and register against a globally installed binary, never the npx cache path; details in `references/mcp-tool-setup.md`.

- "Install the skills from this video/article": most items in Hermes-upgrade roundups are built-in config toggles, not skills. Separate the real installs from the toggles, back up `~/.hermes/config.yaml`, and ask which toggles to flip (approvals mode, webapp, etc. change behavior). Check keys in `~/.hermes/hermes-agent/website/docs/` before `hermes config set`.
- `hermes gateway restart` is blocked from inside the agent (the guard stops it killing its own parent). Ask the user to run it from their own terminal.
- Hub-installed skills are protected: don't patch them later; adapt behavior via the user's own skills or config instead.
- Pass `--yes` to `hermes skills install` when running non-interactively, or it waits on a confirmation prompt.
