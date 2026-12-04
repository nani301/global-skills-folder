# Technical foundations and engine controls

Research checked 2026-12-02. Reopen the relevant platform docs before implementation: capabilities, permissions, eligible markup and reporting change.

## HTTP and index intent

| Route class | Expected contract |
| --- | --- |
| Canonical public page | Successful 200, useful output without relying on clicks, links to other useful pages, correct language and approved preferred URL. Include in sitemap if intended for indexing. |
| Alternate/duplicate | Prefer a permanent redirect when retiring an alias, or point similar pages at the appropriate canonical and link to the preferred URL internally. Canonical is a signal, not a lock. Don't collapse truly distinct content, variants or languages without checking current rules. |
| Public but excluded | Use a crawl-readable noindex meta/header where supported, omit from sitemap. For filters and internal search, plan discovery and crawl controls so parameter combinations don't explode. Evaluate first; robots blocking can hide noindex from the crawler. |
| Signed-in app, records and previews | Authentication/isolation; absent from public sitemap, links and schema. No sensitive content in a successful publicly reachable response, including HTML source, JSON payloads or cached assets. Prefer separate preview auth over staging on an indexable host. |
| Removed URL | Select real equivalent and use a permanent redirect if available; otherwise 404/410 as appropriate, with recovery UX. Validate the direct HTTP response and link update. |

[Google technical requirements](https://developers.google.com/search/docs/essentials/technical), [JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics), [canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), [moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes).

- CMS: use one maintained source per title, description, canonical and JSON-LD. Avoid competing SEO plugins or direct production DB writes. Migrate fields deliberately if the current repo has aliases; don't mirror both naming conventions blindly.
- SSR/SSG: use framework-native metadata/routes, absolute canonicals from a safe approved production origin, genuine server status for not found. Client app: prerender public landing/content routes where it helps without rewriting the private app. Compare raw HTML, rendered DOM and headers at the actual host.
- Languages: distinct real locales may get separate URLs and reciprocal alternate annotations when appropriate. Keep each legitimate locale canonical to itself, use correct language/locale codes, avoid forced redirects and machine-translated doorway copy. [Google localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions).
- Use descriptive titles, natural headings and links, useful metadata and social previews, and conversions matched to actual visitor intent. No meta-keyword tricks, exact keyword density or fixed ranking timelines. [Google Search Essentials](https://developers.google.com/search/docs/essentials), [spam policies](https://developers.google.com/search/docs/essentials/spam-policies).

## Separate public discovery from training and real-time actions

| Surface | Know before modifying |
| --- | --- |
| Google Search, including AI Overviews/AI Mode | Google says ordinary Search SEO applies; no special markup or llms.txt needed. Review indexing and snippet eligibility plus Search Console generative AI controls when available. Googlebot, snippet controls and Search Console settings are distinct from Google-Extended. |
| Gemini / other Google generative products | Google-Extended is a robots product token, not a separate crawler; Google's current documentation describes non-Search training and grounding uses. Check the current controls and actual owner preference before choosing policy. |
| ChatGPT search | OAI-SearchBot supports search discovery; GPTBot is the training control. ChatGPT-User is for certain user-initiated visits, not an automatic search crawler or privacy boundary. Check current docs plus host/CDN behavior. Don't spoof bots or broaden firewall rules; owners can verify genuine bot traffic against the provider's documented addresses and approved logs. |
| Perplexity | PerplexityBot is its documented search crawler; Perplexity-User is a separate user-triggered fetcher. Consult its current guidance before writing directives. |
| Bing and Microsoft Copilot | Check Bing Webmaster Tools and, if available, AI Performance for measured surfaces; citation counts are not a position or an exhaustive list. IndexNow can notify supported search engines of authorized production URL changes; it cannot force indexing. |

[Google AI features](https://developers.google.com/search/docs/appearance/ai-features) · [Google AI optimization guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) · [Google AI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) · [Google-Extended](https://developers.google.com/crawling/docs/google-extended) · [OpenAI crawler docs](https://developers.openai.com/api/docs/bots) · [Perplexity bot docs](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) · [Bing AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) · [IndexNow FAQ](https://www.indexnow.org/faq).

A search-allowed/training-blocked ChatGPT policy is possible: document what the owner approved, then make targeted OAI-SearchBot and GPTBot decisions rather than blanket-allowing every bot. Inspect existing wildcard and specific bot groups for unintended exposure; use authentication for confidential data. Never copy a robots snippet over an existing policy without merging and testing the effective rules.

## Reject easy-looking shortcuts

- **40–60 words as a requirement:** not documented. Give adequate scope, definition and exceptions. [Featured snippets](https://developers.google.com/search/docs/appearance/featured-snippets).
- **FAQPage on every page:** Google's 2026 documentation update says FAQ rich results are no longer shown. HowTo rich results had already been retired; this does not ban visible FAQ or how-to content, or vocabulary for another documented consumer. [Changelog](https://developers.google.com/search/updates), [structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies).
- **AI schema / llms.txt / training opt-in as a citation prerequisite:** no universal requirement. Add optional interfaces only with a concrete documented consumer or owner requirement and maintenance plan. Never expose data for an assumed training advantage.
- **Instant indexing or one-size-fits-all ranking weeks:** neither an accepted sitemap, IndexNow submission, nor Search Console request proves inclusion. Google's Indexing API is limited to eligible JobPosting and livestream BroadcastEvent embedded in VideoObject pages. [Google Indexing API](https://developers.google.com/search/apis/indexing-api/v3/quickstart), [request recrawl](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl).
- **Research lift as a promise:** Aggarwal et al., KDD 2024, measured visibility in specific GEO experiments and reported variation across domains. Use it for test hypotheses about evidence clarity, not as a production forecast, rule about prose format, or evidence of revenue. [Original paper](https://arxiv.org/abs/2311.09735).
