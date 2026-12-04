# Mobile UI/UX Optimization

A portable, dependency-free skill. It does not install Figma, import assets, or write to your project. The HTML example is a standalone fictional fixture you can open directly in a browser.

## Use it in Codex or Google Antigravity
1. Extract this ZIP. Copy the entire `mobile-ui-ux-optimization` folder to `.agents/skills/` in the root of the project.
2. Start a fresh agent chat in that project. Confirm the skill appears in the agent's skill list or selector, then name/select it explicitly on the first task. If the selector does not show it, point the agent to the exact `SKILL.md` and ask it to read it; that is a manual fallback, not proof of native discovery.
3. Try this prompt:

> Use mobile-ui-ux-optimization. Optimize this flow for real phones without changing unrelated screens or replacing the design system. Start from the main user action and show the original 320px and 390px layouts. Fix typography, touch areas, accessibility and component states first. Use Figma read-only if a relevant frame is available; otherwise use the repo. Run before/after browser checks, including one wide layout. End with what you did, what you verified, what you can still do, what you couldn't verify, and exact steps that require me. Don't deploy.

For regular team use, commit the reviewed folder to your starter repository or each project's repo (only if you have permission). If you want explicit selection for mobile work, add an instruction to the existing root AGENTS.md without replacing unrelated rules: “For phone layouts, typography, touch interactions, or Figma-to-code, use mobile-ui-ux-optimization and state which mobile checks actually ran.” This is a project setup, not global enforcement.

[Codex guide](https://learn.chatgpt.com/docs/build-skills) · [Antigravity guide](https://antigravity.google/docs/skills)
