# Why a script runs first

*Part of the ai-filter skill, `.claude/skills/ai-filter/SKILL.md`.*

From April to 7/28 the rule was prose alone, and it lost every time. When the model that wrote a
sentence is also the model judging it, "does this read like AI?" collapses into "does
this read like me?" and the answer is always yes. On 2026-07-28 Christian read four
freshly written sample notes and said the copy still reeked; the worst sentence in them
had been written twice in one paragraph and passed a filter that had sat in CLAUDE.md
since April.

So Layer 1 is a script with no stake in the prose: `scripts/ai_slop_lint.py`, with its
rules in `config/ai-slop-phrases.json`. Between 7/28 and 9/7 it logged roughly 570 runs.
The 9/7 upgrade added the portfolio style guide's rules and a Stop hook that bounces a reply.
Design: `docs/superpowers/specs/2026-09-07-ai-slop-linter-v2-design.md`.
