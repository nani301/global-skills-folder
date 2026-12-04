# Web UI, Browser Testing & Animation Reconstruction

Use this guide for **authorized** web UI reconstruction, design-system extraction, accessibility auditing, and motion/animation analysis.

---

## 1. Authorized Evaluation Rules

1. Evaluate only sites/apps you own, control, or have explicit permission to inspect.
2. Ask the user before touching authenticated flows, private APIs, or non-public endpoints.
3. Record **observable structure, behavior, layout tokens, and timing**—then build an **original implementation** without copying proprietary source, protected images/fonts/SVGs, branding, or private data.

---

## 2. Structural & Visual Capture (Playwright / Puppeteer / CDP)

### Key Extraction Targets
- **DOM & Landmark Tree**: Semantic structure (`header`, `nav`, `main`, `aside`, `footer`), heading hierarchy, and interactive controls.
- **Computed Design Tokens**: Font families/sizes/weights/line-heights, color palette (backgrounds, text, borders, accents), spacing scale, border radii, shadows, and z-index layers.
- **Responsive Breakpoints**: Capture layout & screenshots at `375x812` (mobile), `768x1024` (tablet), and `1440x900` (desktop).
- **Interaction States**: Document `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, and `error` states.

### Playwright Inspection Snippet (Authorized Reference)
```javascript
// Run against an authorized local or permitted URL
const { chromium } = require('playwright');
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
await page.goto(targetUrl, { waitUntil: 'networkidle' });

const snapshot = await page.evaluate(() => {
  const cs = getComputedStyle(document.body);
  return {
    title: document.title,
    bodyFont: cs.fontFamily,
    bodySize: cs.fontSize,
    bg: cs.backgroundColor,
    landmarks: [...document.querySelectorAll('header,nav,main,aside,footer')].map(el => ({
      tag: el.tagName.toLowerCase(),
      rect: el.getBoundingClientRect()
    }))
  };
});
```

---

## 3. Animation & Motion Analysis

Extract exact timing, easing, and trigger mechanics using the **Web Animations API** and **Chrome DevTools Protocol (CDP)** rather than guessing:

```javascript
// Inspect all active CSS / WAAPI animations on the page
const animations = await page.evaluate(() =>
  document.getAnimations().map(anim => {
    const t = anim.effect?.getTiming?.() || {};
    return {
      id: anim.id || null,
      target: anim.effect?.target?.tagName,
      className: anim.effect?.target?.className,
      duration: t.duration,
      delay: t.delay,
      easing: t.easing,
      iterations: t.iterations,
      fill: t.fill,
      keyframes: anim.effect?.getKeyframes?.()
    };
  })
);
```

- **CSS Transitions / Keyframes**: Inspect `transitionDuration`, `transitionTimingFunction`, `animationName` via `getComputedStyle(el)`.
- **Lottie (`lottie-web`)**: Check for `.json` animation payloads or `<canvas>` / `<svg>` Lottie containers; document frame rate, loop behavior, and trigger events (hover, scroll, click) without redistributing proprietary Lottie files.
- **GSAP / Scroll-Driven Motion**: Observe scroll thresholds (`IntersectionObserver` or scroll-position triggers) and transform/opacity deltas across scroll offsets, then reimplement using native CSS `animation-timeline` or clean-room GSAP/WAAPI code.

---

## 4. Accessibility & Parity Verification

1. **Automated A11y Baseline (`axe-core`)**: Run `@axe-core/playwright` on both the authorized reference and your clean-room rebuild to ensure zero critical/serious WCAG violations.
2. **Component Isolation (Storybook)**: Reconstruct atomic components (buttons, inputs, cards, modals, nav) in Storybook first, verifying props, states, and keyboard navigation (`Tab`, `Enter`, `Escape`, arrow keys).
3. **Visual & Behavioral Diff**: Use Playwright screenshots and E2E assertions (or Cypress/TestCafe) to verify layout, responsive wrapping, and state transitions match the specification.
4. **Handoff**: Pair with `stitch::extract-design-md` to formalize `DESIGN.md` tokens, and `modern-web-guidance` for modern HTML/CSS/JS implementation patterns.
