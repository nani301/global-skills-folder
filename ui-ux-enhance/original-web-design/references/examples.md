# Seven signs: what the complaint actually means

Bhanu's reference uses stacked floating labels such as “Real-time,” “Lightning fast,” “Open source” and “Early access.” The problem is competition for attention and copy without a decision-making purpose, not the physical shape of a pill. The examples below are original and fictional. Compare structure, not colors alone.

| Sign | Bad first draft | Better revision | Valid exception |
| --- | --- | --- | --- |
| Gradient | Violet-to-blue radial glow under the cost result, with white labels over shifting backgrounds. | Warm paper, ink text, a quiet accent on the main action. Use hierarchy to make the cost result prominent; use numbers aligned on a consistent baseline. | An expressive launch campaign can use a gradient on a brand art layer if the CTA and text keep tested contrast. |
| Pill pile | 'New · AI-powered · Real-time · Trusted · Fast' before telling the user what the page does. | A clear heading first. For a hospital entry, one relevant state: 'Current coverage not verified'. Put the source and checked date by the claim. | An applied 'Hyderabad' filter can be a removable chip with a real accessible remove control. A noninteractive status is not a button. |
| Fake window | A rounded window with three colored dots showing a made-up patient dashboard and fake unread badges. | Show a genuine quote comparison or an explicitly marked fictional walkthrough. Crop the real surface for its task; remove decorative chrome. | Documentation about switching tabs in the macOS app may need to show the real window controls. |
| Icons | Sparkle, bolt, shield and rocket beside four headings, each doing the same visual job. | Give the primary action a label. Use a labeled phone icon for calling if useful, no icon on ordinary field labels, and one original mark for the brand. | Repeated universal controls may be icon-only when they have a robust accessible name and the interaction is discoverable. |
| Moving cards | Four equal floating cards put an emergency call, directory, quote and paid pack on the same level. | Keep call access out of the sales or planning flow; show a focused first action. Put multi-branch comparisons in predictable rows with the same fields in the same order. | A real gallery can use cards for complete, comparable items. A short confirmation transition can help show cause and effect. |
| Background grid | Faint dashboard grid behind a paragraph, a form, and a CTA. | Remove the pattern: use spacing, section alignment and fine dividers. In an estimate chart, render light gridlines only where they help read an axis. | A floor plan, map, graph or layout editor may require a visible grid to carry information. |
| Copy and pricing | 'Unlock seamless, AI-powered healthcare clarity.' Button: 'Get started.' Footer whisper: 'No credit card. No commitment. Cancel anytime.' | 'Compare two written hospital estimates.' Button: 'Compare estimates.' Near it: 'You’ll need each total, room type and number of nights.' If a separate export costs money, disclose the verified price before asking for payment. | 'No card needed' is useful when verified and a card requirement is a genuine signup concern. A ₹499 practice example must say 'Demo only. No payment is collected.' |

## Context 1: HospitalDekho, borrowed Android phone

- Emergency mode: action first, no signup or location gate, actual verified local numbers in the delivered HTML when network delivers it. Test links without dialing. The original HospitalDekho brief asks for a 48 × 48 CSS px emergency target. Simulate blocked JavaScript, warm and cold caches, pending origin, HTTP 5xx, true offline, and ordinary-route behavior. Do not promise first-visit offline access.
- Planned care: start with hospital search or the comparison action appropriate to the route, not both at equal visual weight. Show the branch, locality and status separately from prices, authorization and live availability.
- Comparison: fictional quote A is ₹68,000 for one night; B is ₹74,000 for two. Do not call A cheaper on the same basis. Lead with 'These estimates cover different stays.' If an extra night is documented as ₹8,000 and the other terms match, show A ₹76,000 vs B ₹74,000 under that explicit assumption.
- Copy on outage: 'We couldn’t load this case. Try again.' Only add 'Your entries are still here' when observed. On an empty search: 'No matches for “Lakdi-ka-Pul”. Try a different spelling or search by PIN.' Prefer fixing known aliases over making families work harder.
- Evidence: label historical data and fictional examples plainly. Do not present a scheme rate as a written quote or call approval as checked without evidence.

## Context 2: Developer SaaS versus public services

- SaaS marketing: make the primary action a real next step ('Create a project' or 'View an example deploy'). Put the hardest useful task in a real UI excerpt. Put material pricing or trial conditions near the decision and link to a detailed fee breakdown. Avoid fake metrics.
- Dashboard: filter chips represent actual state; e.g. a toggled status changes results and surfaces clear/remove controls. A checkout or billing screen gets explicit totals, aligned amounts, error recovery and no idle motion.
- Portfolio/editorial: an expressive palette, grid or intentional animation can earn its place; require a clear reading order, keyboard controls, and no dependence on motion to understand content. Do not transplant a transactional service aesthetic into every surface.

## AI Copy & Over-Honest CTA Microcopy Red Flags

AI-generated pages give themselves away in two places: **empty hype copy** and **defensive, over-honest reassurance** under generic CTAs.

| Pattern | AI / Vibe-Coded Tell | Human Product Revision |
| --- | --- | --- |
| **Hero headline** | `"Unlock seamless, AI-powered workflow clarity for modern teams"` | `"Ship API docs from your OpenAPI spec in one command"` |
| **Subheadline** | `"Everything you need to supercharge productivity and scale faster"` | `"Validates endpoints, generates TypeScript SDKs, and publishes versioned changelogs."` |
| **Primary CTA + whisper** | Button: `"Get started"` · Below: `"No credit card required · Free forever · Cancel anytime"` | Button: `"Start free workspace"` · Below: `"Free for up to 3 seats. Pro is $18/seat."` |
| **Feature grid** | 6 identical cards: `"Lightning Fast ⚡"`, `"Bank-Grade Security 🔒"`, `"AI-Powered ✨"`, `"24/7 Support 🚀"` | 3 scannable rows with concrete proof: `"Sub-50ms p95 edge routing"`, `"SOC 2 Type II + SAML SSO"`, `"CLI + GitHub Action"` |
| **Fake social proof** | `"Trusted by 10,000+ innovative teams worldwide"` | Omit unverified counts; show a real customer quote with name/role or a live interactive sample. |

## Code-Level Anti-Patterns to Reject

- **Fake macOS window:** `div` with `w-3 h-3 rounded-full bg-red-500 / bg-yellow-500 / bg-green-500` wrapping a hardcoded fake chart. *Fix:* Show a real, interactive product surface or cropped screenshot with real data.
- **Pill badge spam:** 3+ `rounded-full` marketing tags (`New ✨`, `Beta`, `Open Source`, `v2.0`) stacked above a headline. *Fix:* Keep at most one functional status/version link or remove completely.
- **Floating card syndrome:** `animate-bounce`, `animate-[float_...]`, or hover-lift on every card in a 3×2 grid. *Fix:* Use aligned rows or clean typography + rules; reserve motion for user-triggered state changes.
- **Decorative background grid:** Faint CSS `linear-gradient` 24px grid behind body copy and forms. *Fix:* Remove it; use whitespace and a `1px` structural hairline only where sections separate.
