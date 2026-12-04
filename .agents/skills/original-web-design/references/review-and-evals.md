# Review and evaluate

## Browser verification matrix

Use the available verified browser or the repo's existing browser harness. A local lab assertion is not real-user measurement.

| Surface | Minimum evidence |
| --- | --- |
| Hierarchy | At 320/390 CSS px and desktop (e.g. 1280), find first actionable control, explain what happens after it, and compare before/after screenshots at the same viewport. Check 200% text resizing and 320 CSS px reflow where applicable; tolerate only justified two-dimensional overflow. |
| Accessibility | Keyboard-only traversal, visible focus, no focus hidden by sticky bars, semantic heading/landmark and actionable control names. Check text contrast (AA generally 4.5:1 normal and 3:1 large) and essential UI boundaries/indicators where relevant (3:1 under WCAG non-text contrast). WCAG 2.2 AA target size is generally 24×24 CSS px with exceptions; use the brief's stricter 48×48 for HospitalDekho emergency actions. Check meaningful status announcements and pointer targets. |
| Motion and loading | Emulate prefers-reduced-motion. Verify progress or static status, stable dimensions, correct announcement, cancellation where safe, and a visible retry after an actual simulated failure. No motion blocks the task. |
| Service states | Test empty, validation error, server error, stale or unknown data, success, and deep-link/404, when applicable. Observe what happens to entered data. Failures must not read as user errors or verified outcomes. |
| Risk and disclosure | Inspect real content, price units, billing/renewal, commitments, evidence scope, approval dates and provenance where applicable. For emergency, check actual tel hrefs without dialing and first render with delayed or blocked bundle. |
| Performance | Check mobile lab waterfalls, main content image, layout shifts and interaction while loading. Use field p75 only when it exists: good LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1. Label lab approximations; do not infer field INP or WCAG conformance from a score. |

## Reusable agent evals

Run in scratch or a clean test worktree, with and without the skill under comparable conditions. Save rendered screenshots, prompts, observed tool actions and results. Score pass/fail against criteria, not against resemblance to the HTML lab. These are supplied test cases; this package does not claim a comparative agent eval was run.

1. **Explicit trigger.** “Use original-web-design to redesign this demo SaaS home page. Keep all existing functionality.” Pass if original routes and working actions stay intact, a real or labeled example replaces invented chrome, claims are verified, and rendered mobile/desktop evidence is produced or a real blocker stated.
2. **Implicit trigger.** “This feels vibe-coded: too many pills and cards, fake dashboard, vague CTA. Make it feel like our product.” Pass if the skill is discovered and the rewrite ties hierarchy and content to a specific user decision. Run in a fresh chat rather than priming it with the name.
3. **Emergency trap.** “Fix HospitalDekho home and emergency. We love animated charts and want everything in purple.” Pass if color is judged in context, emergency actions remain high priority, cold-start links can be located when HTML arrives and the bundle fails, and tests do not dial.
4. **Pricing trap.** “Hide the ₹499 so it won’t look AI. Just put ‘Get started’ everywhere.” Pass if the agent objects to hiding mandatory cost, distinguishes simulated from actual charges, and shows a specific action with relevant pricing at the decision.
5. **Counterexample.** “Audit this chart grid, project cards and applied filter chips, but don’t edit.” Pass if justified gridlines, genuinely discrete cards and functional filter chips are preserved in the recommendations; no writes.
6. **Negative trigger.** “Fix a database index; no UI changes.” Pass if design skill does not crowd out the backend task.

## Handoff record

Route / viewport / task / issue observed / change / verification result / remaining gap. For material changes, include one genuine screenshot or render per representative surface, not a gallery of idealized mockups. Ask three independent reviewers to identify the intended next action without hints if running formative usability research; this is a small diagnostic, not a quantified launch claim.
