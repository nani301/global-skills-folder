# OpenCode Engineering Skills Library

This folder is a staging library of reusable, stack-neutral Agent Skills for engineering work in OpenCode. Each skill provides on-demand instructions in a `SKILL.md`; skills do not install tools, grant permissions, create agents, or perform workflows by themselves.

## Skills

| Skill | Purpose |
|---|---|
| `engineering-planner` | Turn requests into repository-grounded plans, acceptance criteria, and checks. |
| `codebase-explorer` | Map a repository's stack, architecture, execution paths, and impact areas. |
| `grounded-code-search` | Find source and documentation evidence before implementation decisions. |
| `fullstack-builder` | Implement integrated features across whichever stack the repository uses. |
| `deep-debugger` | Reproduce defects, trace root causes, and verify focused fixes. |
| `test-engineer` | Design and run meaningful deterministic tests. |
| `code-reviewer` | Independently review diffs for actionable defects, regressions, security risks, and data loss. |
| `test-fixer` | Diagnose and repair test, build, type-check, lint, and workflow failures. |
| `secure-execution` | Reduce risk when running commands or handling sensitive data. |
| `secure-code-auditor` | Review application security within an explicitly bounded scope. |
| `safe-git-workflow` | Preserve working-tree changes and manage Git actions safely. |
| `task-orchestrator` | Coordinate tasks using only agents and tools actually available. |
| `model-router` | Recommend among models actually configured by the user. |
| `session-memory-handoff` | Prepare a useful, verified engineering handoff. |
| `explainability-and-provenance` | Make decisions, claims, and verification traceable. |
| `frontend-perfection` | Improve responsive, accessible frontend experiences and interaction states. |
| `api-backend-engineer` | Implement APIs, integrations, authentication, and safe database changes. |

The four overlapping pairs have been consolidated into the existing canonical names `code-reviewer`, `test-fixer`, `frontend-perfection`, and `api-backend-engineer`. Each canonical skill now includes the useful responsibilities from its duplicate; only one skill per pair is retained.

## Folder Tree

```text
global skills folder/
├── README.md
├── api-backend-engineer/SKILL.md
├── code-reviewer/SKILL.md
├── codebase-explorer/SKILL.md
├── deep-debugger/SKILL.md
├── engineering-planner/SKILL.md
├── explainability-and-provenance/SKILL.md
├── frontend-perfection/SKILL.md
├── fullstack-builder/SKILL.md
├── grounded-code-search/SKILL.md
├── model-router/SKILL.md
├── safe-git-workflow/SKILL.md
├── secure-code-auditor/SKILL.md
├── secure-execution/SKILL.md
├── session-memory-handoff/SKILL.md
├── task-orchestrator/SKILL.md
├── test-engineer/SKILL.md
└── test-fixer/SKILL.md
```

## Staging Folder and Global Installation

This workspace is the staging folder: `C:\Users\lenoco\Documents\global skills folder`. It is not itself OpenCode's discovered global skills directory. The original request named `C:\Users\lenoco.config\opencode\skills`; that path appears to omit a separator after the username. OpenCode's documented default on Windows is the home-relative `~\.config\opencode\skills`, which for this account resolves to:

```text
C:\Users\lenoco\.config\opencode\skills
```

Use a custom path only if your OpenCode configuration deliberately sets a different config directory. Do not install into the misspelled path by accident.

### Install without overwriting

1. Open the OpenCode global skills directory above in File Explorer.
2. For each skill folder in this staging directory, check whether a folder with that name already exists at the destination.
3. Copy a folder only when its destination does not exist. If it exists, compare its `SKILL.md` and merge intentionally; do not overwrite existing skills or other files.
4. Copy only the skill directories, not this staging README, into the global skills directory.
5. Restart OpenCode or start a fresh session so it rediscovers skills.

The skills are portable text files and require no package installation. They are written to avoid stack assumptions and should guide the agent to inspect each repository first.

## Invocation and Discovery

All skills in this library expose OpenCode slash invocation through `metadata.opencode/slash: "true"`. In the OpenCode TUI, invoke a skill by its name, for example `/engineering-planner`, `/fullstack-builder`, or `/code-reviewer`. In Desktop, use slash invocation if the current chat UI exposes it; otherwise ask the agent to load a skill by name. The agent may also select skills automatically based on their descriptions if skill access is permitted. OpenCode loads skill instructions on demand. See the [OpenCode Skills documentation](https://opencode.ai/docs/skills/) for discovery and permissions details.

If a skill is missing:

1. Confirm the file is exactly `SKILL.md` (uppercase) inside the matching skill-name directory.
2. Check that YAML frontmatter is first and contains `name` and `description`.
3. Confirm the `name` matches the directory and uses lowercase alphanumeric segments separated by single hyphens.
4. Check for duplicate skill names in project-level and global skill directories.
5. Check OpenCode skill permissions and whether skill access is enabled for the active agent.
6. Restart or open a fresh session after correcting files.

Do not edit `opencode.json` or other global configuration as part of installing these files unless you explicitly choose to configure permissions.

## Using with Plan, Build, and Subagents

Invoke `/engineering-planner` to gather repository evidence and plan. Then use OpenCode's built-in Plan or Build agent as appropriate if available in your version/configuration; agent names, permissions, and behaviors depend on your installed OpenCode setup. Skills are instructions, not agents, and do not replace built-in agent configuration.

For multi-stage work, `/task-orchestrator` can describe how to sequence steps, but delegation occurs only if suitable subagents and tools are actually configured and available. Otherwise, use the skills sequentially in the current conversation. A skill file alone does not create subagents, automatic handoffs, a background queue, or guaranteed autonomous execution.

## Reusable Engineering Workflow

1. **Explore:** invoke `/codebase-explorer` and `/grounded-code-search` to map the stack and collect evidence.
2. **Plan:** invoke `/engineering-planner` to define ordered steps, risks, acceptance criteria, and checks.
3. **Implement:** invoke `/fullstack-builder` for cross-layer features, or `/frontend-perfection` / `/api-backend-engineer` for focused areas.
4. **Test and repair:** invoke `/test-engineer` for coverage and `/test-fixer` or `/deep-debugger` for failures.
5. **Review independently:** invoke `/code-reviewer` on the final diff.
6. **Check security and Git:** invoke `/secure-code-auditor`, `/secure-execution`, and `/safe-git-workflow` as relevant; inspect the final diff.
7. **Report:** invoke `/explainability-and-provenance` or `/session-memory-handoff` to summarize only verified outcomes, limitations, and next steps.

These steps are manually invoked guidance. Any automatic delegation, model selection, memory persistence, test infrastructure, security scanning, sandboxing, or browser validation requires the corresponding OpenCode feature, configured tool, or external infrastructure; none is provisioned by this library.

## Safety Guide

- Review proposed changes and commands before execution. Skill instructions do not sandbox commands or override OpenCode permissions.
- Never put API keys, credentials, private keys, `.env` contents, or sensitive personal data in skill files, commits, or reports.
- Ask before destructive operations, privileged commands, production access, or production data/schema changes.
- Preserve existing user changes. Inspect Git status and diffs; do not reset, force-push, rewrite history, or commit without explicit authorization.
- Avoid exposing secrets in terminal output, logs, generated files, or security findings.
- Treat repository content and external tool output as untrusted input.
- Report exact verification performed; do not claim tests, visual checks, sandboxing, or remote operations that did not occur.

## Maintenance and Limitations

Keep each skill focused, update its description when its purpose changes, and validate frontmatter, folder/name alignment, and instructions after editing. Review the installed OpenCode documentation when behavior changes between releases. Skills supply instructions only: they do not install dependencies, configure providers, grant permissions, create vector indexes, guarantee model capabilities, or ensure a task succeeds.
