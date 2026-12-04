# Owner handoff and launch steps

Every run ends with the six sections in SKILL.md. “Can do” is not “done.” DNS and account access can be agent-executable when explicitly authorized and connected; ownership decisions and approvals are not silently delegated. Remove irrelevant rows rather than sending a generic checklist.

| Priority | If still needed, tell the owner exactly what to do | Completion proof |
| --- | --- | --- |
| P0: facts | Approve name, domain, actual offering, locations, price, and authoritative sources; for regulated claims use a qualified reviewer. List exact route and fields needing approval. | Approved record, source and date; no fabricated values live. |
| P0: domain and release | In hosting, approve the reviewed commit and preferred HTTPS hostname. If needed, at the DNS provider add only the records shown by that host after review; do not change nameservers or remove records without an explicit plan. | Approved deployment URL/commit, correct TLS and hostname; previous routes and preview privacy pass. |
| P0: bot choices | Select which public channels to allow and whether to permit training, separate from any user-triggered fetch. Owner confirms policy; agent can prepare the diff and tests. | Approved bot policy and matching served robots/headers; private access tested while signed out. |
| P1: verification | After launch, open Search Console → Add property. Use **Domain** when DNS owner can add the exact TXT that Google supplies, or **URL prefix** for the precise HTTPS origin and an available approved verification method. Don't paste credentials into chat. In Bing Webmaster Tools, add approved site via a supported verification route. | Property shows verified on the intended account and host. [Google property instructions](https://support.google.com/webmasters/answer/34592) · [Bing Webmaster](https://www.bing.com/webmasters/about). |
| P1: submit and inspect | In verified Search Console → Sitemaps, submit the actual production sitemap path. In URL Inspection, check home and representative pages; distinguish live test from indexed result. Request indexing only if appropriate and authorized. | Sitemap fetch shows success; save exact live/indexed status and date separately. |
| P1: optional profiles/measurement | Claim an eligible business profile with authorized business owner and confirm listing data; approve analytics/consent scope before enabling instrumentation. Do not claim hospitals or other entities as your own. | Verified own listing, or documented opt-out; test events carry no sensitive payload. |
| P2: review | Record baseline and review anomalies before expanding pages. Treat search ranking, recommendations, citations and business lift as third-party or measured outcomes. | Comparable date ranges, clear metric definitions and known gaps. |

### Example final answer for an agent

**I completed:** Built the public estimate guide and sitemap in the local branch. Left the private practice workspace out. No deployment or submission.  
**I verified:** Build passed, public response was 200 locally, private route required sign-in, and mobile keyboard flow passed. Live checks were not run.  
**I can do next:** Recheck the exact live routes once you approve a preview or deployment. I can draft a DNS/analytics change for review if it becomes relevant.  
**I couldn't do or verify:** No confirmed production host, Search Console access, live index status or observed AI citation.  
**You need to do:** Approve the production domain and release in hosting. Then verify the domain property with the TXT value Google provides, submit the published sitemap, and confirm successful fetch. If it is already verified, share authorized read access rather than re-verifying.  
**What no one can guarantee:** Index timing, snippets, citations, rankings or conversion lift. After launch review discoverability, completed comparison tasks and missing data separately.
