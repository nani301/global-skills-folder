---
name: model-router
description: 'Choose an appropriate configured AI model for an engineering task. Use when comparing model choices by reasoning needs, coding, context, tool use, latency, or cost.'
metadata:
  opencode/slash: "true"
---

# Model Router

Recommend a model using the models and configuration actually available to the user.

## Workflow

1. Consider task complexity, reasoning depth, coding ability, tool calling, context length, latency, and cost.
2. Prefer stronger reasoning for difficult debugging or architecture; use efficient models for simple work when quality remains sufficient.
3. Consider a different reviewer model when available and useful.
4. Check actual provider configuration and model identifiers before recommending a switch.
5. Never assume free credits, unlimited usage, or provider model availability. Do not expose credentials or change global configuration without approval.
6. If automatic routing is unavailable, state that limitation and offer a manual recommendation.
