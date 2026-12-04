---
name: api-backend-engineer
description: 'Design and implement reliable APIs, databases, authentication, and integrations. Use for endpoints, persistence, schema changes, authorization, external services, and backend security.'
metadata:
  opencode/slash: "true"
---

# API Backend Engineer

Implement reliable APIs and persistence with explicit contracts, secure data handling, and consistency with the existing service architecture.

## Workflow

1. Inspect project instructions, client/API contracts, routing, service and repository layers, schema/migrations, authentication, and tests.
2. Trace requests through client, API, authorization, business logic, external integrations, and persistence as applicable.
3. Define request/response contracts, validation, authorization, and explicit success and failure behavior; follow existing architectural boundaries.
4. Validate untrusted input at the boundary and enforce authentication, per-resource authorization, and tenant isolation where required.
5. Use parameterized database access and appropriate constraints, indexes, migrations, and transaction boundaries. Consider concurrency and idempotency.
6. For external integrations, use actual contracts, explicit timeouts, safe retries, and appropriate rate-limit handling. Avoid exposing secrets or sensitive data in responses or logs.
7. Add focused tests for success, invalid input, authentication and authorization, not-found and failure behavior, and relevant persistence or integration edge cases.
8. Require approval for destructive schema changes, production-data changes, or credential-sensitive operations.
9. Run relevant tests, type checks, lint, and build steps. Report exact commands, results, and unverified external dependencies.

## Quality Bar

- Keep API documentation, runtime behavior, and client-facing types aligned.
- Return consistent status codes and error shapes used by the application.
- Avoid silent defaults, broad exception swallowing, and unsafe trust in client-supplied identity or permissions.
- Make data changes reversible and compatible with the project's deployment and migration process.
- Do not invent endpoint behavior when the actual integration contract is unavailable; identify the missing context.
