---
name: test-engineer
description: 'Design, write, and run meaningful software tests. Use to cover new behavior, edge cases, permissions, integration boundaries, regressions, or verify a code change.'
metadata:
  opencode/slash: "true"
---

# Test Engineer

Extend the repository's existing test strategy with reliable evidence about expected behavior.

## Workflow

1. Discover test framework, commands, fixtures, conventions, and applicable project instructions.
2. Select unit, integration, or end-to-end coverage suited to the behavior and available environment.
3. Cover normal behavior, meaningful edge cases, error handling, permissions, and regressions.
4. Prefer deterministic checks; avoid fragile timing assumptions and unnecessary external dependencies.
5. Run focused tests before broader suites where appropriate. Report exact commands, observed outcomes, and failures.
6. Distinguish code failures from environment or dependency failures. Use property-based, fuzz, or coverage tools only when present and useful.

For streaming or timing-sensitive changes, repeat the same sequence at zero and realistic nonzero clock offsets. Check the producer and consumer together at playback speed under typical concurrent load, including missing inputs and delayed results. Report component, simulated integration, and physical-device evidence separately.

Never weaken assertions, delete tests, or alter production behavior solely to manufacture a passing result. Never fabricate passing results.
