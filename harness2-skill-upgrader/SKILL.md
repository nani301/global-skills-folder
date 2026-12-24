---
name: harness2-skill-upgrader
description: Improve an Agent Skill used by any compatible coding agent from completed task evidence, prompt iterations, failures, and verification results. Use when asked to upgrade a skill or turn a multi-prompt workflow into a reusable one-prompt workflow.
---

# Harness² skill upgrader

Use the propose, probe, compose, and reflect method from [Harness²](https://github.com/google-research/harness2). This skill adapts that method to local Agent Skills. The upstream research framework is a separate program.

1. Identify the skill and the task outcome it should support. Read its `SKILL.md`, referenced files, and existing project instructions. Check which tools and permissions the current coding agent actually provides.
2. Collect concrete evidence from the completed work. Use the user's prompts when available, the final artifact, failed attempts, corrections, tests, and review feedback. Record which later prompts supplied information the first prompt lacked. Do not infer unseen conversation history.
3. Define success criteria for a comparable future task. Keep requirements specific enough to test and broad enough to transfer to another project. Identify the smallest change in the skill that would have improved the first attempt.
4. Propose one or more targeted skill edits. Preserve the original skill's useful behavior, trigger boundaries, and author assets. Put reusable decisions in the skill and project-specific facts in project documentation. Avoid adding generic instructions, unverified claims, or a fixed stack when the skill is cross-stack.
5. Probe the candidate on a realistic task or replay the available task evidence in an isolated workspace. Compare the candidate with the original using the same inputs and checks. Inspect the resulting artifact, failures, and effort. If a live replay is unavailable, perform a bounded static review and state that the improvement is unverified in use.
6. Adopt only changes supported by the comparison. Run the skill validator when available and verify links, commands, and referenced files. Report what changed, what was tested, and which lessons remain uncertain.

When the user asks for a one-prompt workflow, create a concise intake step that extracts the needed project details, checks the repository, chooses relevant existing skills and tools, executes the task end to end, and verifies the result. Use prior prompt sequences as evidence of missing decisions. A skill can make those decisions reusable, while each new project still requires its own inputs and verification.

Use the same skill package in each compatible agent's personal skill directory. If the user requests automatic improvement after a task, apply this workflow to the skills actually used and update them only when the task provides evidence of a repeatable improvement. Preserve the source file and keep installed copies in sync.
