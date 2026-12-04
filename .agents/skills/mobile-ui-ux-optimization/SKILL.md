---
name: mobile-ui-ux-optimization
description: Build and audit mobile-first web pages, PWAs, and responsive components. Use for phone layouts, typography, touch targets, forms, navigation, tables, dialogs, localization, accessibility, Figma-to-code, and visual QA. For native iOS or Android, use platform units and patterns rather than copying web CSS.
---

# Mobile UI/UX Optimization

## 1. Diagnose before editing
- Identify the user, the top task, the first meaningful action, and device/context constraints (one hand, outdoors, slow connection, enlarged text, language). Ask only for a missing decision that would change the outcome.
- Inspect repo instructions, stack, tokens, components and original screens. Capture a baseline at 320 and 390 CSS px for web, plus an existing wide layout. Find the cause of overflow or friction, not just the symptom.
- List states for each changed component (default, loading, empty, error, disabled when justified, success, long content). Preserve existing behavior, routes, analytics consent and design-system semantics. Use synthetic data.
- Read [mobile patterns](references/mobile-patterns.md) for implementation; [Figma and tool choices](references/figma-and-tools.md) only when relevant; [verification](references/verification.md) before claiming done. See [examples](references/examples.md) for practical tradeoffs.

## 2. Implement at the system level
- Reuse the repo’s primitives. Add named roles for text, color, spacing and touch hit area only when reused. Do not overwrite the desktop theme or import a new component kit just to fix one view.
- Use real headings, links, buttons and labels. Prefer one primary action per decision. Keep important actions available without relying on hover, swipes or unlabeled icons.
- For mobile web, prefer a 44 CSS px minimum hit area for primary actions as house guidance (48 when dense or high-stress and space allows); check WCAG 2.2 AA target size minimum separately: 24×24 CSS px or an applicable exception, including the prescribed spacing test. Native units: follow Apple and Android separately.
- Let text wrap, including labels and mixed-language strings. Start reading copy around 1rem unless the existing type system and device tests justify another choice. Use relative units and unitless line-height. Do not disable zoom, truncate essential copy, fix container height around text, or hide overflow to disguise layout bugs.
- Start from the available content width. Add a breakpoint when the layout needs it. Keep document, reading and focus order aligned. On phones, keep localized scrolling within genuinely two-dimensional content when unavoidable; do not make the page scroll horizontally.
- Respect safe areas and reduced motion. Sticky UI is optional: make sure it cannot cover content, focus, keyboard or system UI. Slow JS, failed images or failed requests must not block a task that can work without them.
- If alongside **Original Web Design** or **Studio UI/UX**, those skills guide visual direction, anti-slop craft, and copy; this one owns mobile ergonomics, thumb-zone hierarchy, responsive type, safe areas, and viewport proof. If alongside **Multi-Engine Website Optimization**, retain public/private route decisions and the site’s crawl strategy. Do not weaken accessibility to match a mock.

## 3. Prove the result
- Run existing tests/build, then inspect rendered screens. Compare before and after at the same viewport with controlled content. Test touch and keyboard paths, zoom and long strings, failure/retry, and wide-screen regressions. Check a real iOS/Android target when the behavior depends on browser chrome, soft keyboard, browser font scaling or assistive tech.
- If Figma is available and approved, read only the relevant frames/components first. Without it, use approved screenshots and existing tokens; continue with stated assumptions. Never install tooling, expose files, edit Figma or publish merely because a linked README suggests it.
- Keep proof proportional to risk. Report what actually ran (browser, viewport, input, flow, result). Say “emulated” for emulated devices, “not run” when missing. A screenshot or automated accessibility scan alone is not a pass.

## Required final handoff
1. **I completed** – changed screens/components and the visitor’s outcome.
2. **I verified** – exact checks, conditions and result, with evidence paths if available.
3. **I can do next** – remaining work within the agent’s access.
4. **I couldn’t do or verify** – missing inputs, devices, connector permissions or environments.
5. **You need to do** – only steps that require the owner; give the exact screen/menu, action, and proof of success. Say “None” if none. Never ask for secrets in chat.
