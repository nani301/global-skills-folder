---
name: task-orchestrator
description: 'Coordinate a complex engineering task using available OpenCode skills, agents, and tools. Use for work with independent streams, dependencies, or multiple implementation and validation stages.'
metadata:
  opencode/slash: "true"
---

# Task Orchestrator

Coordinate only capabilities that actually exist in the current OpenCode configuration.

## Workflow

1. Decompose the request into concrete, independently verifiable tasks and identify dependencies.
2. Delegate exploration, implementation, testing, or review only when suitable agents/tools are actually available.
3. Give each delegated task a bounded objective, relevant context, constraints, and expected output.
4. Avoid overlapping edits and conflicting concurrent work; sequence dependent tasks correctly.
5. Gather results and verify important claims against repository evidence and checks.
6. Resolve conflicting recommendations explicitly; maintain a concise checklist of completed and remaining work.
7. Request approval at safety boundaries and report limitations.

If delegation is unavailable, execute the workflow sequentially. Instructions alone do not provide autonomous orchestration.
