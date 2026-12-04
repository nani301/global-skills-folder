---
name: studio-ui-ux
description: End-to-end human-designer UI/UX craft for building, redesigning, or auditing web apps, dashboards, and landing pages. Combines product-grounded visual direction, 4px spacing & semantic token discipline, Don Norman & Nielsen usability heuristics, WCAG 2.2 AA accessibility, complete interaction states, and live browser verification—eliminating generic AI-generated UI. Use when designing new UI, polishing/unslopping existing screens, or performing a UI/UX & accessibility upgrade.
---

# Studio UI/UX Craft

Design and ship interfaces with the restraint, intentionality, and usability rigor of a senior human product designer. Every layout, token, state, and word must earn its place.

---

## 1. Product Direction (Before Writing Code)

Never start with colors or components. Define these 5 lines from the product itself:

- **Product & User:** What this screen helps whom accomplish, in one plain sentence.
- **Character:** 2–3 concrete adjectives (e.g., `calm, exact, tactile` or `fast, dense, technical`). *Banned:* clean, modern, sleek, minimal, premium.
- **World:** The physical or domain reference that sets surface tint and visual tone (e.g., paper & ink, instrument panel, studio drafting table).
- **Focal Moment:** The **one** place on the screen that carries rich color, material, or detail (a live preview, a data chart, a hero object).
- **Signature Detail:** One small, consistent craft detail unique to this product (e.g., live status indicator, tabular-numeral alignment, keyboard shortcut hints).

If the product already has a real brand (logo, typeface, primary color), preserve it and build around it.

---

## 2. Information Architecture & Usability (Norman + Nielsen)

Before styling, verify the interaction model works:

- **Clear Conceptual Model:** Group related controls together; separate navigation from primary actions and isolate destructive actions.
- **Affordances & Signifiers:** Interactive elements must look interactive (clear hit targets, hover/focus feedback, unambiguous labels). Never rely on color alone to convey meaning or state.
- **Error Prevention & Recovery:** Use inline validation, smart defaults, undo or confirmation for destructive actions, and plain-language error messages that state **what happened** and **how to fix it**.
- **Complete State Matrix:** Every interactive view/component must handle:
  `default` · `hover` · `focus-visible` · `active/pressed` · `disabled` · `loading/skeleton` · `empty` (with next action) · `error` (with recovery) · `success`

---

## 3. Visual Craft & Anti-Slop Rules

Apply these passes in order: **Spacing → Copy → Type → Color → Layout → Icons → Motion**.

### Spacing & Layout
- **4px Grid:** All margins, paddings, gaps, and control heights use multiples of 4px (`4, 8, 12, 16, 20, 24, 32, 48, 64`). Remove arbitrary values (`mt-[13px]`, `py-[11px]`).
- **Proximity:** Inner-group gap < between-group gap. Same-role items (list rows, cards in a row) share exact heights and padding.
- **Alignment:** Icons sit in a fixed-width column; labels align on one vertical line; numeric columns right-align with `tabular-nums`.
- **Adaptive Structure:** Never stretch a mobile layout across wide viewports—use wide space for context (e.g., list-detail, supporting pane, multi-column grid) while keeping prose line lengths `< 75ch`.

### Copy
- **Specific & Plain:** Headlines state what the product does for whom. No hype (`supercharge`, `seamless`, `unlock`, `AI-powered`, `magic`).
- **Sentence Case Everywhere:** Never use tracked-out `ALL-CAPS` eyebrows or exclamation marks in UI chrome.
- **Action-Oriented Labels:** Buttons say what happens (`Save changes`, `Create workspace`), not `Submit`. Omit trailing periods on headings, labels, and buttons.
- **No Slop Badges:** Remove decorative `New ✨`, `PRO`, `Beta 🚀` pills unless functionally required.

### Typography
- **Deliberate Pairing:** 1 typeface for UI, plus at most 1 partner (monospace for numbers/code, or a distinct display face for large hero headings).
- **Restrained Weights:** Use `400` and `500` (`600` max for rare emphasis). Never `700–900` headings or gradient text. Hierarchy comes from **size + color**, not heavy weight.

### Color & Chrome
- **Quiet Chrome:** Build background, raised surfaces, hairlines (`6–10%` ink opacity), and 3 text roles (`primary`, `secondary`, `muted`) from **one** tinted neutral ramp.
- **Single Accent:** Reserve the accent color for the primary CTA, active selection, and the focal moment.
- **Zero AI Slop:** No multi-hue surface gradients, no gradient text, no colored glows/shadows, no decorative background blobs, no neon borders. Depth on dark UI comes from surface steps + hairlines; on light UI from small neutral shadows.

### Icons & Motion
- **Consistent Icons:** Replace all UI emojis with one line-icon set (e.g., Lucide) at one size (`16px` or `18px`) and stroke (`1.5`), colored by their text role.
- **Purposeful Motion:** Use motion only to confirm user actions or clarify state transitions. Avoid staggered fade-up entrances on every section or pulsing elements. Always respect `prefers-reduced-motion`.

---

## 4. Accessibility & Quality Gate (WCAG 2.2 AA)

Before finishing any UI task, verify:
- [ ] **Contrast:** `>= 4.5:1` for normal text, `>= 3:1` for large text, icons, and borders.
- [ ] **Keyboard & Focus:** Full Tab navigation order, no keyboard traps, visible `:focus-visible` ring on every interactive control, Escape closes modals/menus.
- [ ] **Semantics:** Native `<button>`, `<a>`, `<label>`, landmark regions (`<main>`, `<nav>`), and `aria-*` only where native HTML falls short.
- [ ] **Touch Targets:** Minimum `44×44px` hit area on mobile/touch controls.
- [ ] **Live Verification:** Inspect the rendered UI in a browser (desktop + mobile widths) and fix any layout, overflow, contrast, or state defects before reporting completion.
