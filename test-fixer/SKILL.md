---
name: test-fixer
description: 'Diagnose and repair failing tests, builds, type checks, lint, and development workflows. Use when CI or local project checks fail.'
metadata:
  opencode/slash: "true"
---

# Build, Test, and Type Repair

Resolve the underlying failure while preserving intended behavior, project conventions, and existing quality controls.

## Workflow

1. Read project instructions and discover package managers, scripts, test conventions, compiler settings, and generated-file rules.
2. Reproduce the failure with the narrowest useful command; capture the first meaningful error and relevant output.
3. Trace import, dependency, typing, configuration, generated-file, implementation, or environment problems to their cause.
4. Make a minimal fix consistent with project tooling. Update tests only when behavior intentionally changes or regression coverage is needed.
5. Re-run the failing check after a meaningful fix, then run adjacent focused checks to catch regressions.
6. Report root cause, files changed, exact commands and observed results, and remaining failures. Distinguish pre-existing issues from regressions and environment failures.

## Guardrails

- Do not weaken assertions, delete tests, or change production behavior solely to silence a failure.
- Do not disable tests, lint, type checks, or validation to manufacture success.
- Do not add success-shaped fallbacks or broadly suppress errors.
- Do not change unrelated code or expand the task into dependency updates without need.
- If a failure depends on unavailable services, credentials, or platform setup, report that limitation explicitly and validate what can be checked locally.
