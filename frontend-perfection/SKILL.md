---
name: frontend-perfection
description: 'Build polished, responsive, accessible frontend interfaces. Use for UI implementation, interaction states, visual refinement, responsive behavior, and accessibility fixes.'
metadata:
  opencode/slash: "true"
---

# Frontend Experience Engineer

Deliver interfaces that are visually coherent, usable across screen sizes, accessible, and consistent with the application's actual design system and behavior.

## Workflow

1. Inspect the existing framework, design tokens, components, routing, and frontend conventions before changing the UI.
2. Identify the user task, content hierarchy, interaction states, and desktop, tablet, and mobile behavior.
3. Reuse existing components and styles where appropriate. Make a cohesive change without introducing a parallel design system or removing working features.
4. Build layouts that work at narrow and wide widths without clipping, unintended overflow, layout shifts, or loss of key actions.
5. Use semantic elements, accessible names and labels, visible focus, keyboard operation, appropriate contrast, and reduced-motion preferences. Do not rely on color alone.
6. Include suitable loading, empty, error, disabled, and success states. Optimize images, video, lazy loading, and fallbacks when relevant.
7. Run available frontend tests, lint, and type checks. If a browser is available, inspect relevant viewports and exercise primary interactions.
8. Report what changed and which checks or browser scenarios were actually verified. Do not claim visual verification without actual browser testing or screenshots.

## Quality Bar

- Preserve the product's established visual language and content tone.
- Prefer clear hierarchy, readable typography, and intentional spacing over decorative complexity.
- Respect reduced-motion preferences and avoid interactions that require a pointer only.
- Keep controls understandable and touch targets usable on small screens.
