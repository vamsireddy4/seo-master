# Coverage: every source rule, and where it went

SEO Master was built by reading every SEO, AEO and GEO skill on the author's machine (91 local skills) and 11 public GitHub repos, **one file at a time**, and logging every concrete rule in a ledger:

- **IN**: already in SEO Master (the row names the file and check ID).
- **MISSING**: useful and not yet covered. These were then merged into the reference files (see the APPLIED logs).
- **REJECTED**: wrong, outdated, unsourced, grey-hat, or contradicted by a primary source (Google Search Central, vendor bot docs, RFC 9309, web.dev, Merchant Center Help, schema.org). Each row gives the reason.
- **OFF-TOPIC**: not about search.

## Ledgers (sources → rules)

| Ledger | Sources | IN | MISSING | REJECTED | OFF-TOPIC |
|---|---|---|---|---|---|
| [01-claude-seo-A](01-claude-seo-A.md) | AgriciDaniel/claude-seo (part A) | 149 | 189 | 87 | 1 |
| [02-claude-seo-B](02-claude-seo-B.md) | AgriciDaniel/claude-seo (part B) | 121 | 176 | 70 | 7 |
| [03-digital-marketing-pro](03-digital-marketing-pro.md) | indranilbanerjee/digital-marketing-pro (35 search skills) | 293 | 275 | 215 | 27 |
| [04-beyondseo-egeo](04-beyondseo-egeo.md) | beyondtahir/beyondseo + mverab/eGEOagents | 148 | 68 | 39 | 1 |
| [05-marketingskills-small-repos](05-marketingskills-small-repos.md) | coreyhaines31/marketingskills + firecrawl, iannuttall, web-quality, opc, SNLabat, fire-your-seo-agency | 203 | 186 | 62 | 4 |
| [06-local-searchos-audits](06-local-searchos-audits.md) | Local: searchos + 26 audit/schema/vertical skills | 787 | 404 | 101 | 3 |
| [07-local-blog](07-local-blog.md) | Local: 12 blog-SEO skills | 151 | 55 | 37 | 1 |
| [08-local-aeo-content](08-local-aeo-content.md) | Local: 52 AEO/GEO/AI-visibility + content/measurement skills | 463 | 190 | 55 | 4 |
| **Total** | | **2315** | **1543** | **666** | **48** |

Counts are table rows by status (the same rule can appear in several ledgers when several sources teach it).

## Merge logs (MISSING → reference files)

Each editor owned separate files, merged near-duplicates across ledgers, and logged a decision for every row.

| Log | Files | ADDED | SKIPPED (with reason) | DEFER (placed by the lead) |
|---|---|---|---|---|
| [APPLIED-I1](APPLIED-I1.md) | technical-seo.md | 356 | 60 | 7 |
| [APPLIED-I2](APPLIED-I2.md) | ai-search.md, page-quality.md | 164 | 19 | 6 |
| [APPLIED-I3](APPLIED-I3.md) | measure.md, report.md | 262 | 21 | 2 |
| [APPLIED-I4](APPLIED-I4.md) | keywords.md, content.md | 272 | 36 | 6 |
| [APPLIED-I5](APPLIED-I5.md) | verticals.md, competitors-authority.md, migrations-logs.md | 377 | 100 | 12 |

Deferred rows were applied to `SKILL.md`, `phase2-audit.md`, `phase3-competitors.md` and `phase4-deliver.md`. Script rows became `crux_check.py`, `drift_check.py`, `log_bots.py`, `link_check.py`, `rewrite_fidelity.py`, `review_proof_sorter.py` and extensions to `site_audit.py`, `onpage_check.py`, `draft_check.py`, `gsc_tools.py`, `keyword_score.py` and `aeo_gaps.py`.

## Corrections found in SEO Master itself


DONE already (don't redo):
- T4 robots.txt: 429 is treated like 5xx; 30-day cached-copy rule. (Also fixed in scripts.)
- Restaurant / LocalBusiness: `openingHoursSpecification`, not `openingHours`.
- T16 hreflang: several methods are allowed if they match exactly.
- Scripts now use an RFC 9309 longest-match parser (ai_crawl_check.parse_robots / is_allowed).

TO APPLY:
1. technical-seo.md §5: "Book Actions" may NOT be retired. Google removed its phase-out notice on 2025-11-05. Move it out of the retired list and add "[VERIFY at developers.google.com/search/updates]".
2. measure.md API gate "never Owner": exception. The Indexing API requires the service account as a GSC **Owner**. Quota is 200 publishes/day, and each URL in a batch counts.
3. ai-search.md §1, Googlebot IP list URL: may be stale. Use `developers.google.com/crawling/ipranges/common-crawlers.json` (and user-triggered-fetchers*.json, user-triggered-agents.json), and point to Google's "Verifying Googlebot" page [VERIFY].
4. ai-search.md §5 GA4 regex: add `perplexity` (already) and `grok\.com`. Note that the native AI Assistants channel excludes AI Overviews / AI Mode [VERIFY].
5. ai-search.md §1 Cloudflare [VERIFY, high priority]: per Cloudflare's 15 Sep 2026 post, "Block" / "Block on pages with ads" may also stop Googlebot, Bingbot and Applebot. "Disallow AI training" keeps search bots. Add a G1 critical-risk warning: a sudden index drop with a clean robots.txt points here; ask for a dashboard screenshot.
6. verticals.md §3 faceted navigation: Google's Dec 2024 faceted-navigation guidance prefers robots.txt Disallow or URL fragments (#) for valueless filters, to save crawling, over canonical/noindex. The URL Parameters tool was removed in 2022.
7. ai-search.md §1 user-triggered row: add `Google-Agent` (generally ignores robots.txt) [VERIFY].
8. migrations-logs.md §1 bulk redirect test: `curl -sIL` sends HEAD, and servers often answer HEAD with 403/404/405/501 while GET works. Confirm every non-200 with `curl -sL -o /dev/null -w "%{http_code} %{url_effective}" URL` (RFC 9110 §9.3.2).
9. keywords.md §4 and competitors-authority.md §3, "4-6 shared URLs = should be one page": soften to "same cluster; one page only when volume, intent and SERP features also match (hint)".
10. keyword_score.py comment "~35% click loss": the parameter stays 0.65, but note that Pew 2025 (8% vs 15% clicks) and Ahrefs Dec 2025 (−58% position-1 CTR) suggest a 45-58% loss. Make the discount a CLI option if cheap.
11. technical-seo.md T16: `x-default` is recommended, not required.
12. competitors-authority.md B5 "link velocity": Google documents no velocity signal. Downgrade to info, or fold into B4 ("sudden spike of low-quality links").
13. keywords.md §6: drop the unsourced 1,1,2,3,4 publishing ramp. Google has no drip-feed requirement; keep "quality sets the pace".
14. verticals.md §4 and ai-search.md §4, "a missing Ltd counts as a mismatch": Google's business representation guidelines compare meaning. Abbreviations and suffixes are cosmetic (report them as formatting-only); a wrong phone, address or business is the priority.
15. competitors-authority.md rejected tactics: "link exchanges" → "**excessive** link exchanges / partner pages built only to cross-link" (Google spam policy). Normal reciprocal partner links are fine.
16. technical-seo.md §5 rule 5: escaping every `<` as `<` is preferred (it also stops `<!--`). Already written that way; make sure the wording says so.
17. [VERIFY] PSI may lose CrUX field data. Already noted in §2; prefer the CrUX API.
18. AI facts re-check timing: use "2-8 weeks, after recrawl" consistently (ai-search.md, measure.md, report.md).
19. check_indexable.py: meta robots "none" and UA-scoped X-Robots-Tag. DONE in script.

