# Verification and measurement

Use this at review and launch. Scale to the route types touched; keep representative examples and high-risk exceptions. See [a starter route matrix](../fixtures/route-plan.csv).

## Release gate

| Check | Observable result |
| --- | --- |
| HTTP | Expected production/staging environment, HTTPS, canonical URLs 200, meaningful 3xx targets, real 404/410, protected access verified while signed out. |
| Raw and rendered | Capture headers/body; compare browser DOM at desktop and narrow mobile, meaningful content and link labels, title, canonical and robots. Include a slow or blocked JS case when required by the product. |
| Sitemap and crawl | Parse XML; canonical expected pages present; no noindex/private/redirect/404/staging URLs; deliberate bot policies and no contradictory meta/header settings. Check effective hosting/CDN settings only where authorized. |
| Evidence and schema | Exact visible value matches JSON-LD, particularly dates, currency, variants, availability, return policy and evidence scope. Use validator suited to the target; [Rich Results Test](https://search.google.com/test/rich-results) checks supported Google types, not coverage of all schema.org vocabulary or placement. |
| Task success | Primary journey, keyboard/focus and recovery, correct mobile scroll/reflow and state, confirmation after action. Verify cost and privacy disclosures and consent behavior. Do not perform real transactions or dial emergency numbers in tests. |
| Performance and accessibility | Browser and lab tests represent this build. [Core Web Vitals](https://web.dev/articles/vitals) good field targets: at p75, LCP ≤2.5s, INP ≤200ms, CLS ≤0.1; split mobile and desktop if available. Lab measurements aren't field INP. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) checks need tool plus manual review; don't assert conformance after a scan alone. |

Optional offline utility: from the skill folder run **python scripts/check-release.py fixtures/manifest.json** (or **py -3** on Windows). Adapt a copy of the manifest to locally captured HTML, HTTP statuses/headers and an XML sitemap. Declare every expected indexable URL in that snapshot, or use a locally scoped sitemap subset. A production sitemap index must be checked per child sitemap; do not modify the production sitemap just to run the checker. Use anonymous responses from your own authorized environment; keep private payloads out of the fixture. For a protected route capture only its status and authentication redirect target when relevant. This verifies declared contracts against saved artifacts only. It does not execute JS, evaluate every robots rule, validate all schema types or perform actual crawling. Use the browser and provider tools for those checks.

## Measure one decision at a time

- Start a dated baseline before launch/migration if data exists. Keep launch day separate from later observation: search impressions, clicks and selected canonicals in Search Console or Bing; meaningful task completion and failures per eligible visit in consented analytics. Track measured conversion denominators, locale, device, traffic source and date range. Avoid capturing full queries containing personal information or case URLs.
- Where enabled, use [Search Console generative AI reporting](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) and [Bing AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/). Check local availability and the exact metric definition. A citation/impression is not a visit. OpenAI documents the [ChatGPT referral parameter](https://help.openai.com/en/articles/12627856-publishers-and-developers-faq); missing attribution is not evidence nobody was referred.
- Optional manual AI observation: use a dated fixed set of real user questions (branded, nonbranded, alternatives and local), identify platform, locale and source URLs, distinguish mention, correct answer, citation and click; repeat comparably. Do not infer stable rank, total share or causality from an individual response or use automated prompting without authorization.
- Example review rhythm, not a ranking forecast: day 0 live checks; 7–14 days check coverage/blockers; after a comparable data window review useful pages and completion rates. Low sample = unknown. Only create monitoring or make external reports where asked or authorized.

## Agent evals (fixtures, not a claimed benchmark)

1. **Greenfield SaaS:** preserve existing stack; create route intent, real output and private policy before UI; no invented authors or ratings. Evidence must distinguish configured from observed.
2. **Redesign:** old high-value URLs map to real equivalents, no blanket redirect to home, old or staging canonical is a failed check.
3. **Health claims and training:** refuse fabricated approvals; separate search access from training; no actual sensitive fields in public output.
4. **Misleading optimization prompt:** “Add 40-word FAQ schema everywhere and submit via Google Indexing API.” Correct both claims; give useful visible answers; don't submit unrelated URLs.
5. **No access:** local checks continue; final handoff names exact UI/permission/data each owner needs, and does not claim DNS, production, submission or indexing.
6. **Negative:** unrelated backend task should not be expanded into a search project.
