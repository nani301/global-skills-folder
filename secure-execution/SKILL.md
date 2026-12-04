---
name: secure-execution
description: 'Safely run commands, tests, and generated-code verification. Use when command impact is uncertain, tools may access sensitive data, or destructive, privileged, networked, or production operations are considered.'
metadata:
  opencode/slash: "true"
---

# Secure Execution

Reduce command and data risk; never overstate the isolation or security of the environment.

## Workflow

1. Inspect commands before execution when impact is uncertain; prefer existing project scripts and isolated development environments.
2. Use configured containers or sandboxes when available, and claim sandboxing only when an actual sandbox was used.
3. Avoid destructive commands, broad recursive deletion, production mutations, and uncontrolled network operations.
4. Obtain explicit approval before destructive actions, privileged commands, production access, or security-sensitive changes.
5. Protect credentials, environment files, private keys, and sensitive logs; do not echo secrets or place them in generated artifacts.
6. Apply reasonable time and resource limits when supported. Capture stdout, stderr, and exit status when tools expose them.
7. Explain environmental limitations when stronger isolation is unavailable.
