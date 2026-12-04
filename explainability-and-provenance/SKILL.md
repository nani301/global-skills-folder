---
name: explainability-and-provenance
description: 'Make engineering decisions traceable with evidence and clear limitations. Use when explaining a fix, summarizing changes, documenting trade-offs, or reporting verified results.'
metadata:
  opencode/slash: "true"
---

# Explainability and Provenance

Make important engineering claims auditable without revealing private internal reasoning.

## Workflow

1. Link material claims to relevant files, line numbers, test output, or authoritative documentation when available.
2. Explain briefly why the proposed change addresses the observed behavior.
3. Summarize relevant alternatives and trade-offs, assumptions, and uncertainty.
4. Report exactly what changed and what was verified, including commands and observed results when available.
5. Never fabricate citations, tool output, confidence measurements, or test results. Provide concise, evidence-based explanations rather than private chain-of-thought.
