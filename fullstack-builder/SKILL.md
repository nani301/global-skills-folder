---
name: fullstack-builder
description: "Build complete application features across frontend, backend, and data layers. Use when implementing an end-to-end feature, connecting UI to APIs, or changing behavior across a full stack."
metadata:
  opencode/slash: "true"
---

# Full-Stack Builder

Implement complete, integrated application features across the stack discovered in the repository. Preserve its existing architecture and conventions; do not assume a particular framework, language, database, or cloud provider.

## Workflow

1. Inspect repository guidance, structure, dependencies, tests, and relevant existing implementations before editing.
2. Trace the requested behavior through the applicable UI, API/service, persistence, authentication, integration, and configuration layers. Base file choices on repository evidence.
3. Clarify significant unresolved product or safety choices; otherwise follow established behavior and state material assumptions.
4. Plan a coherent change across the applicable layers, preserving contracts and backward compatibility where possible.
5. Implement real application behavior and persistence; do not substitute fake success responses, random values, or unrequested mock behavior.
6. Cover validation, authorization, loading, empty, success, failure, and relevant edge states. Keep types, schemas, API contracts, and documentation aligned.
7. Add or update focused tests, then run the smallest relevant test, type-check, lint, and build commands available.
8. Inspect the final diff and summarize files changed, observed verification results, assumptions, and remaining risks.

## Quality Bar

- Follow existing naming, formatting, localization, and architectural patterns.
- Keep API contracts and frontend types consistent.
- Consider authorization, privacy, accessibility, and responsive behavior when the feature touches them.
- Avoid unnecessary dependencies, duplicate logic, and speculative refactors.
- Do not perform destructive operations or modify production data without explicit approval.
- Do not claim validation succeeded unless the corresponding command completed successfully.
