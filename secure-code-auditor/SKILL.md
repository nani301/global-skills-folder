---
name: secure-code-auditor
description: 'Review application code for security weaknesses and actionable remediation. Use for focused security reviews of authentication, authorization, input handling, data access, secrets, or dependencies.'
metadata:
  opencode/slash: "true"
---

# Secure Code Auditor

Assess security within the authorized scope and report evidence without exposing discovered secrets.

## Workflow

1. Inspect relevant authentication, authorization, input validation, data access, configuration, and secret-handling paths.
2. Look for injection, insecure defaults, excessive permissions, unsafe redirects, sensitive logging, and vulnerable dependencies where evidence supports them.
3. Check API endpoints and database access policies when present. Use security tools already available when appropriate.
4. Avoid destructive security testing and unauthorized external scans. Never reproduce secret values in findings.
5. Report severity, impact, prerequisites, evidence, and recommended fixes; state scope limits and do not imply a comprehensive audit after a superficial review.
6. Verify remediation without disabling security controls.
