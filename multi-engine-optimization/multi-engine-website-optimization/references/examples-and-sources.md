# Patterns to adapt, not copy

These live examples show how major teams explain a task. They do not prove which feature earns a ranking or citation. The examples in this kit are original and fictional; never ship illustrative values as business facts.

| Reference | What to borrow for the right context | What not to infer |
| --- | --- | --- |
| [NHS: find urgent and emergency care](https://www.nhs.uk/nhs-services/urgent-and-emergency-care-services/find-urgent-and-emergency-care-services/) and [GOV.UK: service start](https://design-system.service.gov.uk/patterns/start-using-a-service/) | Organize by urgency or decision. Put instructions, constraints, and the next step together. | Do not republish foreign phone numbers or clinical guidance as local advice. |
| [Stripe India pricing](https://stripe.com/in/pricing) | Define currency, per-transaction basis, and conditions at the point of comparison. Put relevant limits and exceptions by the promised cost. | Stripe's prices and fee structure do not apply to another country or product. |
| [GitHub: about releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) and [linking to releases](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases) | Stable task-specific links and a distinction between latest and pinned version. Include prerequisites, tested version, and one working code example. | Do not migrate every route to a dated slug or assume screenshots equal documentation. |
| [Apple: compare iPhone models](https://www.apple.com/iphone/compare/) | Same labeled attributes at aligned positions, with scope attached to each spec. Keep the text available rather than flattening it into an image. | A table is not a shortcut to a rich result or citation. On a phone, support accessible reflow or labeled overflow. |
| [Apple Podcasts: transcripts](https://podcasters.apple.com/support/5316-transcripts-on-apple-podcasts) | Use a timestamped, reviewed transcript as a complement to the audio where you have rights. | Transcription or a structured data type is not a guarantee of podcast or Google placement. |

## HospitalDekho: health and insurance directory

**Before:** 66 automatically generated “best cashless hospital near me” pages; copied coverage, no branch identity, generic “Get started,” invented ratings, and FAQPage on all of them.

**After:** One useful Hyderabad finder and a public comparison guide. Branch pages only where an exact address, source, scope and a useful next step support a distinct page. A historical roster is not network proof. Patient case, exports and preferences remain authenticated, nonpublic and absent from sitemap and analytics payloads.

**Question: Does a hospital network listing guarantee cashless treatment?**  
**Answer:** No. Ask the insurer to confirm the exact branch and your policy, and ask the hospital insurance desk what written approval is required for this admission. A directory entry is not patient-specific approval. On a real release, attach the current issuer or scheme source and get qualified review. Do not present the fictional fixture as live insurance guidance.

**Comparison:** Quote A ₹68,000 for one night; quote B ₹74,000 for two. Show “Different stays; ask for the price of a second night” before comparing totals. Label source, branch, stay, reviewed date and unknowns. Emergency success is finding the correct, locally verified call action quickly, not completing a sale. See [the synthetic HTML fixture](../fixtures/estimate.html).

## SaaS and docs

**Before:** “Best AI productivity platform” in every title; feature pages repeat the home page; screenshots of invented analytics.  
**After:** One product page with a verified audience and working use case, distinct task docs like “Export completed projects as CSV,” a supported version and permissions note, and a replayable example with fictional records. Public pricing shows units, currencies, renewal or important restrictions when applicable. Private dashboards and private exports are excluded. If a competitor comparison cannot be substantiated, omit the claim instead of manufacturing a benchmark.

## Ecommerce, local service, and multilingual

- **Store:** “In stock” only when stock data and storefront agree. Generate eligible Product/Offer information from the same catalog fields as visible selected product, currency, price, and availability. Use [Google merchant listing guidance](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing) and confirm variant behavior, genuine reviews, policy and shipping inputs. Read checkout totals on a phone; no surprise charges.
- **Local service:** Do not publish 50 suburb pages that change only the city name. A genuine location page should support a choice with hours, accessible entrance or service area, contact, route and next action when confirmed. Review actual [Business Profile eligibility](https://support.google.com/business/answer/13763036) and [LocalBusiness structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business) before using them. A directory operator is not the owner of listed businesses.
- **Multilingual:** A Hindi or Telugu page needs helpful original translation, native review where practical, correct lang, linked alternate pages where appropriate, and correctly scoped prices or regions. A list of automatic language copies with missing evidence is not a language strategy.

## Podcast episode page

**Before:** An embedded player with a title, an AI-generated keyword block and a transcript hidden from readers.  
**After:** Stable episode URL; one-line topic and actual guest; playable audio; short takeaways, timestamps and edited accessible transcript (including mixed Hindi/English where used); primary source links for consequential claims; a next action meaningful to the listener. Start with questions listeners actually ask, e.g. “Does Google require 40–60 words to feature an answer?” Correct misinformation in show notes rather than parroting it; label quotes versus editorial corrections. Publisher confirms rights, names, attribution and consent. Don't add video markup for an audio-only episode or treat speculative keyword volumes as data.

## Evidence assets

Prefer an owned dataset, official documentation, named methodology, tested interactive example, accessible comparison table, verified transcript or a product screenshot with approval. Record claim, URL or file, scope, date, reviewer, update trigger and reuse rights. Cite at the point of claim. If building a chart or downloadable artifact, include a readable page summary and sensible filenames; never make a PDF or image the only path to a critical answer. A source link is not a license to copy its text or assets.

## Hub-and-Spoke Launch Blueprint (New Site)

Use a focused hub-and-spoke set of pages so low-competition, narrow-intent pages start earning impressions early and funnel internal authority to slower-to-rank commercial pages:

| Page Type | Primary Job | Surface Fit |
| --- | --- | --- |
| **Homepage** | Brand entity definition + primary category & routing | Brand SEO + AIO entity clarity (slowest for head terms) |
| **Service / Product Hub** | Commercial intent, pricing/conditions, primary conversion | SEO + SXO |
| **Long-Tail Guides / Comparisons** | Answer specific user questions with tables/steps | Fastest for SEO + AEO snippets + GEO citations |
| **Verified Location Pages** *(if local)* | Real address, hours, service area, local next step | Fast local SEO (never doorway clones) |
| **Visible FAQ Blocks** | One direct question + concise ~40–60w answer per block | AEO + GEO |
| **About / E-E-A-T Page** | Verifiable organization, team, methodology, and contact | Trust signal evaluated across the whole site |

## Common AI Mistakes to Avoid

- **Bolt-on SEO after launch:** Building a client-only SPA with blank `<title>` tags, no canonicals, and generic copy, then trying to "add SEO" at the end.
- **Keyword cannibalization:** Publishing 5 overlapping posts targeting the same question instead of one authoritative page.
- **Hidden or mismatched meta fields:** Writing `meta_description` in a CMS/DB while the template reads `metaDescription`.
- **Fake proof & guaranteed claims:** Inventing testimonials, claiming `"SEO-ready"` without checking rendered HTML, or promising #1 rankings / AI Overview citations.
