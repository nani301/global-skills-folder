                                                                                                                                                                                                                                                                                                                      ---
name: codebase-explorer
description: 'Understand an unfamiliar codebase, architecture, execution paths, dependencies, and impact areas. Use when onboarding to a repository or locating where behavior is implemented.'
metadata:
  opencode/slash: "true"
---

# Codebase Explorer

Build a concise, evidence-based map of the repository relevant to the user's question.

## Workflow

1. Read repository instructions and inspect its actual files to identify language, frameworks, entry points, build system, configuration, and major dependencies.
2. Trace relevant behavior across components, hooks, services, APIs, data access, and tests; search definitions, callers, and data flow.
3. Identify duplicate implementations, dead code candidates, configuration mismatches, and hidden dependencies only when evidence supports them.
4. Report findings with exact repository-relative paths and line numbers when available, plus a concise impact map.
5. Distinguish confirmed evidence from hypotheses. Never invent paths, symbols, dependencies, or command output.
