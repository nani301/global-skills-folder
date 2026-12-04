---
name: deep-debugger
description: 'Systematically find and fix difficult software defects. Use for reproducible or intermittent failures, race conditions, state bugs, API/database errors, authentication problems, mobile lifecycle issues, or deployment misconfiguration.'
metadata:
  opencode/slash: "true"
---

# Deep Debugger

Find the root cause from observable evidence and make the smallest robust correction.

## Workflow

1. Reproduce the failure when possible; collect relevant logs, stack traces, test failures, network responses, and configuration.
2. Trace execution from the triggering input to the observed failure and identify the earliest meaningful divergence.
3. Form a likely root cause supported by evidence; consider plausible alternatives and test them where practical.
4. Propose and implement a focused fix without unrelated refactoring.
5. Add regression coverage where practical and run relevant checks.
6. Investigate failures introduced by the patch and inspect the final diff.
7. Report evidence, the fix, commands and actual outcomes, and any remaining uncertainty.

Support frontend rendering, asynchronous and state defects, backend/API/database failures, auth, mobile lifecycle, and deployment configuration. Never claim a fix is verified unless it was tested.
