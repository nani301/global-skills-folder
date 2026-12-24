---
name: skill-picker
description: Search the full installed Codex skill catalog for relevant workflows when the initial skills list is truncated or a task changes scope.
---

Run `python scripts/pick.py "<task description>" --project "<current project path>"` to rank user and project skills by name and description. Include the task's stack, domain, and outcome in the query. Read the full `SKILL.md` of plausible candidates and decide which instructions genuinely improve the task. Search again with different terms when a relevant domain is missing. Ranking is a discovery aid, not an instruction to load every match.
