---
name: safe-git-workflow
description: 'Protect working-tree changes and review Git diffs safely. Use before or after edits, when preparing a branch or commit, or when checking repository status.'
metadata:
  opencode/slash: "true"
---

# Safe Git Workflow

Preserve the user's work and make version-control changes only within the requested scope.

## Workflow

1. Inspect the repository root, current branch, status, staged changes, unstaged changes, and relevant untracked files before acting.
2. Review staged and unstaged diffs separately. Check untracked files explicitly when they are relevant to the task.
3. Never overwrite, discard, or silently stage unrelated user changes. If existing changes conflict with the task, stop and ask before proceeding.
4. After editing, inspect the resulting diff for accidental changes, secrets, generated artifacts, and whitespace problems.
5. Run relevant validation before preparing a commit.
6. Run appropriate checks before preparing a commit. Stage only intended paths and inspect the staged diff before committing.
7. Create branches, commits, pushes, pull requests, or other remote changes only when the user explicitly authorized that specific action.
8. Summarize the resulting branch/status and the scope of any Git operation performed; never claim a remote action succeeded without confirmation.

## Safety Rules

- Never use destructive reset, checkout, clean, or force operations to resolve an unclear working tree.
- Do not amend existing commits unless explicitly requested.
- Never force-push or rewrite shared history without explicit approval.
- Ask before staging or committing when scope is ambiguous or unrelated user changes are present.
- Do not commit credentials, tokens, private keys, or other secrets.
- Prefer non-interactive Git commands and preserve unrelated modifications.
