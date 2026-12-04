# Ledger 03-digital-marketing-pro

# 03-digital-marketing-pro, part A (technical SEO cluster)

SRC root: `src/indranilbanerjee__digital-marketing-pro/`

## skills/technical-seo/SKILL.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Crawl/index before everything; robots, sitemap, canonicals, JS, CWV, schema, hreflang audit dimensions | IN | SKILL.md Phase 2 order; technical-seo.md §1-5 |
| 2 | Field (CrUX) over lab; p75 thresholds LCP 2.5 / INP 200 / CLS 0.1 | IN | technical-seo.md §2 |
| 3 | Sitemap 50K URLs / 50 MB | IN | technical-seo.md T9 |
| 4 | Critical pages within 3 clicks | IN | technical-seo.md T14 |
| 5 | Check canonicals/meta robots are in server HTML, not JS-injected | IN | technical-seo.md T11 + notes |
| 6 | Unintended noindex after staging→production deploy | IN | migrations-logs.md §1 step 5-6 |
| 7 | Security headers: HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy | MISSING | → technical-seo.md §2 as an info-only row (not a ranking factor) |
| 8 | Check for exposed sensitive files (`/.env`, `/.git/`, `wp-config.php`) | MISSING | → technical-seo.md §1 notes, security info check |
| 9 | Mobile parity: same content, links, structured data and meta on mobile as desktop (mobile-first indexing) | MISSING | → technical-seo.md §2 mobile bullet (Google mobile-first indexing best practices) |
| 10 | Recommendation buckets 0-48 h / 1-2 wk / 2-8 wk / 2-6 mo | REJECTED | duplicate of report.md 30-60-90 + severity classes |
| 11 | Estimate traffic recovery per fix | REJECTED | conflicts with report.md §3 "never invent traffic" |
| 12 | Robots.txt spec deliverable "with crawl-delay settings" | REJECTED | Googlebot ignores Crawl-delay (SKILL.md myths) |
| 13 | Migration: keep old domain + redirects ≥12 months | IN | migrations-logs.md §1 "Keep redirects permanently" |
| 14 | Migration ranking dip "typically 2-8 weeks" | REJECTED | unsourced timeline; baseline uses "investigate if decline continues past 4 weeks" |
| 15 | Hreflang via XML sitemap above ~20 versions/page | MISSING | → technical-seo.md T16 note (heuristic) |
| 16 | Legacy debt order: index bloat/crawl waste → redirect chains → mixed content → orphans | IN | technical-seo.md §1 severity classes BLOCKER/EQUITY LEAK/QUALITY |
| 17 | "Every 100 ms LCP lifts conversions ~1%" | REJECTED | source itself labels it illustrative; unsourced |
| 18 | Dynamic rendering (Rendertron) as stopgap for CSR | REJECTED | Google calls dynamic rendering a workaround, not recommended (JS SEO docs); baseline recommends SSR/raw HTML |

## skills/technical-seo/core-web-vitals.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | LCP/INP/CLS good/NI/poor bands at p75 | IN | technical-seo.md §2 |
| 2 | TTFB target < 800 ms | IN | technical-seo.md §2 diagnostics |
| 3 | Preload a late-discovered LCP image (`<link rel="preload" as="image">`), and don't make the LCP image a CSS background | MISSING | → technical-seo.md §2 fix order step 1 (web.dev optimize-lcp) |
| 4 | `fetchpriority="high"`, never lazy-load LCP image, WebP/AVIF, width/height | IN | technical-seo.md §2 fix order 1 |
| 5 | Responsive images: `srcset` + `sizes`; `<picture>` AVIF→WebP→JPEG fallback | MISSING | → technical-seo.md O5 |
| 6 | Compression quality 75-85 for JPEG/WebP | MISSING | → technical-seo.md O5 (hint) |
| 7 | Render-blocking: inline critical CSS, `defer`/`async` non-critical JS | IN | technical-seo.md §2 fix order 2-3 (defer third-party JS, remove unused code) |
| 8 | INP: long tasks > 50 ms; break with `scheduler.yield()`/`setTimeout`, move heavy work to web workers, code-split | MISSING | → technical-seo.md §2 INP bullet (web.dev optimize-inp) |
| 9 | DOM > 1,500 at risk | IN | technical-seo.md §2 (~1,500) |
| 10 | DOM > 3,000 "red flag" | REJECTED | unsourced; baseline ~1,500 hint suffices |
| 11 | CLS fixes: width/height or `aspect-ratio`, reserve `min-height` for ads/embeds/banners, overlay (fixed) cookie bars, animate with `transform`, `font-display: optional` or fallback metric overrides (`size-adjust`) | MISSING | → technical-seo.md §2 CLS bullet (web.dev optimize-cls) |
| 12 | CLS = largest session window (≤5 s, 1 s gaps); user-initiated shifts within 500 ms excluded | MISSING | → technical-seo.md §2 note (web.dev/cls) |
| 13 | Lab CLS understates (no scroll); INP not measurable in lab (use TBT proxy) | IN | technical-seo.md §2 "lab = diagnostics", TBT row |
| 14 | RUM with the `web-vitals` JS library when CrUX has no data | MISSING | → technical-seo.md §2 field-data bullet |
| 15 | Priority: any "poor" metric → LCP → CLS → INP | REJECTED | unsourced ordering; baseline fix order is cause-based |
| 16 | "1 s LCP gain = +2-5% conversions"; "poor CWV can directly suppress rankings" | REJECTED | unsourced / overstated (Google: page experience is one of many signals) |
| 17 | WebP 25-35% / AVIF 50% smaller than JPEG | REJECTED | vendor figures vary by image; baseline already recommends the formats |
| 18 | Self-host and subset fonts, preload critical woff2 | MISSING | → technical-seo.md §2 fix list (minor) |
| 19 | Tools table (PSI, CrUX API/BigQuery, WebPageTest, Lighthouse CI) | IN | technical-seo.md §2 (CrUX API, PSI) |

## skills/technical-seo/crawlability.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | robots.txt controls crawling not indexing | IN | technical-seo.md §1 notes |
| 2 | `*` and `$` wildcards; path matching case-sensitive | MISSING | → ai-search.md §1 RFC 9309 gotchas (RFC 9309 §2.2.3) |
| 3 | Google ignores Crawl-delay; GSC crawl-rate limiter removed Jan 2024; Bing honours Crawl-delay | IN | technical-seo.md notes; SKILL.md myths |
| 4 | Never Disallow CSS/JS needed for rendering | MISSING | → technical-seo.md §1 notes (Google robots.txt intro) |
| 5 | robots.txt 5xx = "temporary allow-all" | REJECTED | wrong: Google treats 5xx as full disallow (cached copy up to 30 days); baseline T4 correct (RFC 9309 §2.3.1.4) |
| 6 | robots.txt 4xx = no restrictions | IN | technical-seo.md T4 |
| 7 | robots.txt size limit 500 KiB, rules past it ignored | MISSING | → technical-seo.md T4 (Google robots.txt spec; RFC 9309 ≥500 KiB) |
| 8 | GSC robots.txt report replaced the robots.txt Tester | MISSING | → technical-seo.md T3 "How" column |
| 9 | Sitemap index ≤ 50,000 sitemaps; gzip OK | MISSING | → technical-seo.md T9 |
| 10 | lastmod accurate, auto-"today" makes Google ignore it | IN | technical-seo.md T9 |
| 11 | Segment sitemaps by content type to read GSC indexing per section | MISSING | → technical-seo.md T8 note |
| 12 | Image sitemap with `image:title` / `image:caption` | REJECTED | Google deprecated those tags (Aug 2022); only `image:loc` used |
| 13 | Image sitemap (`image:loc`, up to 1,000 images per URL) | MISSING | → technical-seo.md T9 |
| 14 | Video sitemap needs `thumbnail_loc`, `title`, `description`, `content_loc` or `player_loc` | MISSING | → technical-seo.md T9 |
| 15 | News sitemap: articles < 2 days old, publication/name/language, publication_date, title; 1,000 URLs max per file | MISSING | → technical-seo.md T9 (Google News sitemap doc) |
| 16 | Crawl budget matters at 10,000+ pages | REJECTED | Google's threshold is 1M+ pages changing weekly or 10k+ changing daily; add correct rule (row 17) |
| 17 | Crawl budget only matters for 1M+ URLs changing weekly, 10k+ changing daily, or many "Discovered – currently not indexed" | MISSING | → technical-seo.md §1 notes (Google "Large site owner's guide to managing crawl budget") |
| 18 | TTFB < 200 ms ideal for crawling | REJECTED | unsourced; baseline TTFB ≤ 800 ms |
| 19 | Google stops after 5 redirect hops | REJECTED | Googlebot follows up to 10 hops (5 is the robots.txt redirect limit); baseline T6 "1 hop" stands |
| 20 | Crawl traps: session IDs, infinite calendars, sort/filter params | MISSING | → technical-seo.md §1 notes (crawl waste sources) |
| 21 | Planned downtime: 503 (+ Retry-After), not 200/404; 500/503/429 slow crawling | MISSING | → technical-seo.md §1 notes (Google "pause your business online" + crawl-rate docs) |
| 22 | JS: two-wave render; links must be `<a href>`; no `#/` hash routes (History API); server returns real 404/301 | MISSING (links, hash) / IN (status) | → technical-seo.md T11 notes (Google JS SEO basics) |
| 23 | Log metrics: bot 5xx < 1%, non-indexable crawl < 20% | MISSING | → migrations-logs.md §3 step 3 as heuristic flags |
| 24 | Bot response > 500 ms is a problem | REJECTED | unsourced |
| 25 | Reverse DNS googlebot.com/google.com to verify | IN | migrations-logs.md §3 step 2 |
| 26 | Compare sitemap vs logs (sitemap URLs never crawled) | IN | migrations-logs.md §3 step 4 |
| 27 | Orphan detection = crawl vs sitemap/GSC/logs | IN | technical-seo.md T14; migrations-logs.md §2 |
| 28 | Orphans with backlinks are first to rescue | IN | migrations-logs.md §1 step 2 (URLs with external backlinks) |
| 29 | GSC URL Parameters tool removed 2022 | MISSING | → verticals.md §3 faceted bullet (one line) |
| 30 | 50 cats × params = 250k URLs worked example | REJECTED | prose illustration |

## skills/technical-seo/indexation.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Self-referencing absolute canonical to a 200 | IN | technical-seo.md T10 |
| 2 | Canonical is a hint | IN | measure.md §2 cannibal |
| 3 | Multiple canonical tags → Google ignores all; canonical only honoured in `<head>` | MISSING / IN | multiple tags → technical-seo.md T10; head-only IN (notes, Next.js body canonical) |
| 4 | Canonical via HTTP `Link: <url>; rel="canonical"` for PDFs | MISSING | → technical-seo.md T10 |
| 5 | Canonical to noindex / redirected / chained URL = conflict | IN | technical-seo.md T10, T23 |
| 6 | Cross-domain canonical for syndication "stronger hint" | REJECTED | Google (2023 syndication guidance) recommends partners noindex syndicated copies; canonical alone is unreliable |
| 7 | Syndicated copies: ask partners to `noindex` (or canonical + link back) | MISSING | → content.md or technical-seo.md T10 note |
| 8 | Meta robots directive list (noindex, nosnippet, max-snippet, max-image-preview, unavailable_after, notranslate, noimageindex) | IN (snippet ones) / MISSING (`max-image-preview:large`) | C8 covers snippet controls; add `max-image-preview:large` for Discover-size images (Google Discover doc) |
| 9 | `noarchive` | REJECTED | Google removed cached pages (2024); directive no longer used by Google |
| 10 | Removals tool hides a URL ~6 months; must pair with noindex/404/410 | MISSING | → technical-seo.md §1 notes |
| 11 | "Remove outdated content" tool for stale snippets of others' pages | MISSING | → technical-seo.md §1 notes (minor) |
| 12 | 410 for permanently removed | IN | technical-seo.md T22 |
| 13 | Page-indexing reasons table: "Crawled – not indexed" = quality/value; "Discovered – not indexed" = crawl capacity/linking; "Duplicate, Google chose different canonical" | MISSING | → technical-seo.md §1 notes diagnosis table |
| 14 | Near-duplicate location pages need 60-70% unique content | REJECTED | Google publishes no uniqueness %; verticals.md §4 unique local detail covers it |
| 15 | Index bloat if GSC indexed count > 1.5× sitemap URLs | MISSING | → technical-seo.md T8 note (heuristic) |
| 16 | Index bloat sources: tag archives, internal search, deep pagination, profiles, staging | IN | technical-seo.md notes (Disallow candidates) + migrations-logs §2 |
| 17 | Request Indexing ~10-20/day | REJECTED | undocumented quota |
| 18 | Sitemap ping endpoint shut down 2023; submit in GSC + robots.txt `Sitemap:` | MISSING | → technical-seo.md T8 note |
| 19 | IndexNow for Bing/Yandex | IN | technical-seo.md notes |
| 20 | Indexing API only JobPosting/BroadcastEvent | IN | measure.md API gate |
| 21 | Indexation timeline by "site authority" | REJECTED | unsourced |
| 22 | Long-term `noindex, follow` | REJECTED | Google: long-standing noindex eventually stops following links; don't rely on it to pass equity |

## skills/technical-seo/site-architecture.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Hyphens not underscores, lowercase, readable, no IDs | IN | technical-seo.md O4 |
| 2 | URL < 100 chars | REJECTED | O4: Google sets no length limit |
| 3 | Trailing slash: pick one, 301 the other; also `index.html` → `/` | MISSING | → technical-seo.md T5 |
| 4 | Pillar 2,000-5,000 words / cluster 1,000-3,000 | REJECTED | Google has no preferred word count (page-quality.md §2) |
| 5 | Hub ↔ spoke linking | IN | technical-seo.md §3 growth plan step 5; keywords.md §5 |
| 6 | Hard vs soft silos | REJECTED | opinion; hub/spoke rules cover it |
| 7 | Key pages need ≥5 internal links | REJECTED | duplicate of O6 floor 3+ |
| 8 | Pages with 200+ links dilute PageRank | REJECTED | link-count caps are a myth (SKILL.md) |
| 9 | Descriptive anchors, vary naturally, no exact-match stuffing | IN | technical-seo.md O6 |
| 10 | View-all canonical for pagination | REJECTED | Google's current pagination doc: give each page its own canonical; T17 |
| 11 | Load-more/infinite scroll backed by crawlable `<a href="?page=2">` | IN | verticals.md §3 (products reachable) |
| 12 | Facet pagination: deeper pages canonical to page 1 | REJECTED | contradicts T17 |
| 13 | Faceted nav: block non-valuable facets with robots.txt, or keep filters in URL fragments (`#`), rather than relying on canonical/noindex | MISSING | → verticals.md §3 faceted (Google "Managing crawling of faceted navigation URLs", Dec 2024) |
| 14 | Breadcrumb JSON-LD; last item may omit `item`; match canonical category | IN | technical-seo.md §5 rule 4 + BreadcrumbList |
| 15 | Migration: update internal links, canonicals, sitemaps, hreflang, schema URLs | IN | migrations-logs.md §1 step 5 |
| 16 | Test 50+ redirect samples per template | IN | migrations-logs.md (test all, paced) |
| 17 | Migration traffic dip 10-30%, 90-100% back in 1-2 months | REJECTED | unsourced |
| 18 | Not recovered at 8 weeks checklist (redirects, noindex, canonicals, internal links, content parity, manual actions, CWV) | IN | migrations-logs.md §1 step 7 |

## skills/technical-seo/international-seo.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | ccTLD vs subdomain vs subdirectory decision (subdirectory default; ccTLD for separate entities) | MISSING | → technical-seo.md new §1b International (Google "Managing multi-regional sites") |
| 2 | Language-only (`/es/`) vs language-region (`/es-mx/`) when price/legal/shipping differ | MISSING | → §1b |
| 3 | ISO 639-1 + ISO 3166-1; `en-GB` not `en-UK` | IN | technical-seo.md T16 |
| 4 | Script subtags `zh-Hans` / `zh-Hant` valid | MISSING | → T16 (Google supports ISO 15924 script codes) |
| 5 | Three methods: head / HTTP header (PDFs) / sitemap `xhtml:link` | IN (one method) / MISSING (when to use) | add method choice to §1b |
| 6 | Self-ref, return links, x-default, hreflang to canonical 200 URLs | IN | T16 |
| 7 | GSC International Targeting tool removed; geo inferred from ccTLD, hreflang, local signals | MISSING | → §1b (Search Console removed it 2022) |
| 8 | No IP redirects; suggest via banner | IN | T16 |
| 9 | Localization: currency, units, phone, payments, local testimonials | MISSING | → §1b (one line) |
| 10 | Keyword research natively per market, never translate a keyword list | MISSING | → keywords.md §1 |
| 11 | Market-share table (Naver ~55%, Baidu ~65%, Yandex ~60%, Seznam ~25%) | REJECTED | dated/unsourced numbers; keep only the rule (row 12) |
| 12 | Non-Google markets need their own webmaster tools: Baidu (ICP licence for mainland hosting, Simplified Chinese, JS-light), Yandex, Naver Search Advisor, Seznam | MISSING | → §1b (verify current share on StatCounter) |
| 13 | Baidu uses meta keywords | REJECTED | unverified; conflicts with myth list unless sourced to Baidu docs |
| 14 | Yandex behavioural factors heavily weighted | REJECTED | unsourced |
| 15 | CDN cache keys must include language/region; `Vary: Accept-Language` not recommended | MISSING (cache key) | → §1b one line |
| 16 | GDPR/CCPA/Impressum legal pages | REJECTED | not search |
| 17 | `priceCurrency` matches local currency per locale | IN | verticals.md §3 Merchant Center multi-country |

## skills/tech-seo-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Attribute ranking moves only to updates listed on status.search.google.com; blogs report phantom updates (e.g. "Sept 2026 core update" not on the dashboard) | MISSING | → measure.md §2 core-update block |
| 2 | Dated update log (May 2026 core, Aug/Sep 2026 spam, Nov 2026 core, Dec 2026 core from 24 Nov) | MISSING (dated) | → measure.md §2 as "as of 2026-12-01, re-read dashboard" note [VERIFY] |
| 3 | Site reputation abuse split at EEA border since 30 Aug 2026 (outside EEA: manual action demotes section; inside: section ranks separately) | MISSING [VERIFY] | → competitors-authority.md §5 rejected tactics note (src cites developers.google.com/search/blog/2026/08/...) |
| 4 | No technical fix undoes a quality/spam hit | IN | measure.md §2 "no quick fixes" |
| 5 | VideoObject `creator` property (24 Sep 2026); review-snippet guideline vs fake/undisclosed incentivised reviews (24 Jul 2026) | MISSING [VERIFY] | → technical-seo.md §5 VideoObject + review snippets |
| 6 | Cloudflare 15 Sep 2026: AI-crawler "Block" and "Block on pages with ads" now also stop Googlebot, Bingbot, Applebot; "Disallow AI Training" keeps search bots | MISSING [VERIFY] | → ai-search.md §1 Cloudflare bullet (src: blog.cloudflare.com/accountable-mixed-use-ai-crawlers) |
| 7 | Lab vs field disagree → trust field | IN | technical-seo.md §2 |
| 8 | Robots vs meta robots conflict; most restrictive wins | IN | technical-seo.md notes |
| 9 | 0-100 health score | REJECTED | duplicate; report.md 0-10 scorer |

## skills/hreflang-check/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Self-reference, bidirectional, valid codes, x-default | IN | T16 |
| 2 | hreflang `href` must be absolute (fully qualified) URLs | MISSING | → T16 |
| 3 | No two annotations with the same code pointing to different URLs | MISSING | → T16 |
| 4 | Consistent protocol/www/trailing slash across the set (must equal each target's canonical) | IN | T16 (targets canonical) |
| 5 | Language coverage matrix: pages × codes, pass/warn/gap; flag stale codes for dropped markets | MISSING | → technical-seo.md §1b deliverable |
| 6 | Group fixes by template ("missing on all 47 posts" = one fix) | IN | technical-seo.md O7 / report.md tie-break template-level |
| 7 | `zh` generic vs `zh-Hans`/`zh-Hant` for distinct markets | MISSING | merged with international row 4 |
| 8 | 0-100 hreflang score | REJECTED | unsourced weighting |

## skills/redirect-manager/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 301 for permanent; chains → point first hop at final URL; detect loops | IN | T5, T6; migrations-logs.md §1 |
| 2 | Redirect targets must return 200 (not 4xx/5xx); no http→https→http bounce | MISSING | → T6 |
| 3 | 302 for geo-redirects | REJECTED | contradicts T16 (no IP/language auto-redirects) |
| 4 | Snapshot redirect rules before bulk changes; deploy in batches, re-test, keep rollback | MISSING | → migrations-logs.md §1 bulk-testing |
| 5 | Execution approval gate before live edits | IN | SKILL.md guardrails "Ask before editing a live site" |
| 6 | Redirect health % = clean single-hop / total | MISSING | → migrations-logs.md §1 (minor metric) |

## skills/sitemap-manager/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 50K / 50 MB per file; listed in robots.txt; only canonical 200 indexable | IN | T8, T9 |
| 2 | Flag fake lastmod: all URLs share one date | MISSING | → T9 |
| 3 | priority/changefreq ignored by Google | IN | T9 |
| 4 | Sample 20-50 sitemap URLs for status | IN | site_audit.py sample |
| 5 | Sitemap URLs blocked by robots.txt or noindexed | IN | T8 |
| 6 | Absolute URLs, UTF-8, entity-escape `& ' " < >` | MISSING | → T9 |
| 7 | "Nest sitemap indexes if more needed" | REJECTED | Google does not support nested sitemap index files |
| 8 | Exclude login/cart/search/faceted/paginated from sitemap | IN | T8 + Disallow candidates |
| 9 | Industry sitemap templates (SaaS/ecom/local/publisher) | REJECTED | prose; T8 segmentation row covers it |

## skills/image-seo-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Alt present, descriptive, not filename/stuffed | IN | O5 |
| 2 | Alt 10-125 chars | REJECTED | screen-reader folklore, no spec |
| 3 | File-size tiers: thumb <50 KB (>200 critical), content <100 KB (>500), hero <200 KB (>700) | MISSING | → O5 as review hints (heuristic, not Google) |
| 4 | `decoding="async"` on non-LCP images, never on the LCP image | MISSING | → technical-seo.md §2 fix order 1 |
| 5 | Lazy-load below-fold only; flag lazy hero | IN | §2 fix order 1 |
| 6 | width/height or aspect-ratio | IN | §2 fix order 1 |
| 7 | Descriptive hyphenated lowercase filenames | IN | O5 |
| 8 | Sort image fixes by bytes saved | MISSING | → O5 (minor) |
| 9 | JPEG XL not in Chrome stable; browser-support % | REJECTED | date-sensitive trivia |

## skills/multilingual-score/SKILL.md
OFF-TOPIC (translation QA, brand voice, compliance scoring; no search rules).

## skills/context-engine/google-seo-reference.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Crawl → index → serve | IN | SKILL.md order of work |
| 2 | Spam policies: cloaking, doorways, hidden text, keyword stuffing, link spam, scaled content, site reputation abuse | IN | SKILL.md white-hat list |
| 3 | Also: sneaky redirects, scraped content, thin affiliate pages, expired-domain abuse | MISSING | → SKILL.md white-hat list (Google spam policies) |
| 4 | CWV bands; INP replaced FID 12 Mar 2024 | IN | §2 |
| 5 | Certification replaced EnergyConsumptionDetails (Apr 2025); SpecialAnnouncement retired | MISSING / IN | Certification → technical-seo.md §5; SpecialAnnouncement IN |
| 6 | Supported: DiscussionForumPosting, Clip, SeekToAction, BroadcastEvent, MerchantReturnPolicy, OfferShippingDetails, Course, Dataset | MISSING (DiscussionForumPosting, Clip/SeekToAction, BroadcastEvent) | → technical-seo.md §5 Recommend list |
| 7 | JSON-LD preferred | IN | §5 templates |
| 8 | Non-LCP images lazy + `decoding="async"` | MISSING | merged with image row 4 |
| 9 | GSC AI Performance report (3 Jun 2026) shows AIO + AI Mode impressions, no clicks, with a property-level AI opt-out toggle | MISSING [VERIFY] | → ai-search.md §5 Search Console bullet (overlaps gsc-ai-performance reader) |
| 10 | GA4 AI Assistant channel group (13 May 2026) | IN | ai-search.md §5 |
| 11 | Google: no llms.txt / AI schema / separate AI eligibility | IN | ai-search.md intro |
| 12 | Google-Extended controls Gemini training, not AIO | IN | ai-search.md §1 |
| 13 | "Speakable content" as a signal | REJECTED | Speakable is a beta for US-English news publishers only |
| 14 | "Established domain authority" | REJECTED | DA is not a Google metric |
| 15 | AI Mode 1B users / Gemini model names | REJECTED | trivia, unverifiable |

## skills/context-engine/seo-execution-guide.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Yoast/RankMath/Webflow field names and API endpoints | REJECTED | platform API trivia, not search rules |
| 2 | Title 60 / description 160 hard max | REJECTED | O1/O2: hints, not rules |
| 3 | RankMath advanced robots `max-image-preview:large` | MISSING | merged with indexation row 8 |
| 4 | URL Inspection fields | IN | measure.md §3 |
| 5 | Indexing API 200/day; use for priority pages / refreshed content | REJECTED | Google limits Indexing API to JobPosting/BroadcastEvent (measure.md API gate) |
| 6 | "Ping Google after sitemap regeneration" | REJECTED | ping endpoint retired 2023 |
| 7 | Bulk redirect protocol: snapshot, validate source+target, batches of 25 with spot checks, crawl all sources after, rollback | MISSING | merged with redirect row 4 |
| 8 | Validate (schema.org validator + Rich Results Test), then watch GSC Enhancements / "Unparsable structured data" for 7 days | MISSING (GSC report watch) | → technical-seo.md §5 validate line |
| 9 | Rank tiers: T1 10-30 kw daily alert >3; T2 30-100 3×/wk >5; T3 100-500 weekly >10 or page-1 exit | MISSING | → measure.md §2 rank tracking (overlaps rank-monitor reader) |
| 10 | Featured snippet detectable via GSC `searchAppearance=RICH_RESULT` | REJECTED | GSC has no featured-snippet appearance filter |
| 11 | Snippet formats: paragraph 40-60 words, list 5-8 items, table 3+ rows | IN (40-60, tables) / MISSING (list 5-8) | → ai-search.md §2 snippet formats |
| 12 | Decay: clicks −30% or −5 positions from peak | REJECTED | duplicate of measure.md decay bands |
| 13 | Re-index refreshed content via Indexing API | REJECTED | see row 5 |
| 14 | Title test: pages >100 clicks/week, 4-week baseline, 4-week test, chi-squared p<0.05, keep if CTR +10% relative at stable position | MISSING | → technical-seo.md §3 title rewrites |
| 15 | Never block CSS/JS; always `Sitemap:` line | IN / MISSING | Sitemap IN (T8); CSS/JS merged with crawlability row 4 |
| 16 | Pagination self-canonical | IN | T17 |
| 17 | Cross-domain canonical for syndication | REJECTED | see indexation row 6 |

## skills/context-engine/schema-templates.json
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | HowTo/FAQ deprecations | IN | §5 |
| 2 | VideoObject template (name, description, thumbnailUrl, uploadDate, duration, contentUrl, embedUrl) | IN | §5 VideoObject |
| 3 | BroadcastEvent in `publication` (isLiveBroadcast, startDate, endDate) for LIVE badge | MISSING | → §5 Recommend |
| 4 | Key moments: `hasPart` Clip (name, startOffset, endOffset, url) or SeekToAction (`target` with `{seek_to_second_number}`) | MISSING | → §5 Recommend |
| 5 | ProductGroup + hasVariant + variesBy + productGroupID | IN | §5 / verticals.md §3 |
| 6 | ProfilePage + Person mainEntity | IN | §4 Person JSON-LD |
| 7 | Product `hasCertification` → Certification (issuedBy, certificationIdentification) | MISSING | → §5 Product line |
| 8 | OfferShippingDetails / MerchantReturnPolicy templates | IN | §5 Product + Offer |
| 9 | SoftwareApplication with offers | IN (partial) / MISSING | rich result also needs aggregateRating or review (Google SoftwareApp doc) → §5 |
| 10 | ItemList for listicles | IN | §5 (no carousel except listed types) |
| 11 | SoftwareSourceCode | REJECTED | no Google rich result; schema.org only |

## skills/context-engine/multilingual-execution-guide.md (§8 ZH, §10 Multilingual SEO only; rest OFF-TOPIC)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Localized keyword research with local tools (Keyword Planner per country, Baidu, Naver, Yandex Wordstat) | MISSING | merged with international row 10 → keywords.md §1 |
| 2 | hreflang reciprocal + x-default + region codes (zh-CN/zh-TW, pt-BR/pt-PT) | IN | T16 |
| 3 | Per-language sitemaps or one sitemap with `xhtml:link` | IN | T16 (one method) |
| 4 | "Set geo-targeting in GSC" | REJECTED | GSC International Targeting report removed (2022) |
| 5 | Submit to Baidu Webmaster, Yandex Webmaster, Naver Search Advisor | MISSING | merged with international row 12 |
| 6 | Simplified vs Traditional are different markets, not a font swap | MISSING | merged with T16 script-subtag row |
| 7 | PRC Advertising Law bans unsubstantiated superlatives | REJECTED | legal, not search |

## scripts/tech-seo-auditor.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Non-200 = critical; noindex meta/X-Robots-Tag = critical | IN | T1, T2 (check_indexable.py) |
| 2 | Redirect chain > 2 hops = high | REJECTED | baseline stricter: T6 ≤1 hop |
| 3 | Title 30-60 / description 120-160 deductions | REJECTED | baseline treats lengths as hints (O1/O2) |
| 4 | Missing canonical −8, missing viewport high | IN | T10, T19 |
| 5 | Single-fetch TTFB >1,000 ms high, >3,000 critical | REJECTED | one lab fetch from one location; baseline uses field TTFB ≤800 ms as diagnostic |
| 6 | Missing HSTS low; missing Cache-Control low; no gzip/br medium | MISSING (HSTS info) / IN (T20) | HSTS → merged with SKILL row 7 |
| 7 | 0-100 score with fixed deductions | REJECTED | duplicate of score.py |

## scripts/crawler-log-report.py + scripts/crawler_ranges.json
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Classify bot hits verified / spoofed / unverified against vendor IP lists | IN (method) | migrations-logs.md §3 step 2; ai-search.md §1 spoofing |
| 2 | Anthropic publishes IPs at `claude.com/crawling/bots.json`; Perplexity-User at `perplexity.ai/perplexity-user.json`; OpenAI `adsbot.json`; Applebot `search.developer.apple.com/applebot.json`; Google lists now at `developers.google.com/static/crawling/ipranges/{common-crawlers,user-triggered-fetchers,user-triggered-fetchers-google,user-triggered-agents}.json` | MISSING [VERIFY] | → ai-search.md §1 spoofing list |
| 3 | Bot tokens `OAI-AdsBot` (OpenAI ads), `Google-Agent` (user-triggered agent), `Google-GeminiNotebook` (user fetch) | MISSING [VERIFY] | → ai-search.md §1 bot table |
| 4 | IP lists change weekly; re-download if older than 14 days or genuine bots read as spoofed | MISSING | → migrations-logs.md §3 step 2 |
| 5 | Spoofed traffic: robots.txt won't stop it; block networks at firewall/CDN | MISSING | → migrations-logs.md §3 VIOLATION row |
| 6 | ≥20% 4xx/5xx for a crawler → check paths before reading visits as interest | MISSING | → migrations-logs.md §3 verdict table (heuristic) |
| 7 | Privacy: never print full IPs; show /24 (IPv4) or /48 (IPv6), strip query strings | MISSING | → migrations-logs.md §3 + SKILL.md privacy |
| 8 | Search bot not seen ≠ blocked | IN | migrations-logs.md §3 NOT OBSERVED |
| 9 | Combined / JSONL (Cloudflare Logpush) formats, .gz | IN | migrations-logs.md §3 step 1 |

## scripts/seo-executor.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Change log of meta/schema/redirect/indexing changes with ids and status | REJECTED | bookkeeping; report.md re-rate format covers tracking |

## scripts/schema-generator.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Article "required": headline, author, datePublished | REJECTED | Google: Article has no required properties (baseline §5 correct) |
| 2 | Builders for FAQ/HowTo/Product/LocalBusiness/Event/Clip/SeekToAction/ProductGroup | REJECTED | duplicate of entity_schema.py + §5 templates; Product recommends aggregateRating without honesty gate |

# 03-digital-marketing-pro, part B (local SEO, reputation, reviews)

## skills/local-seo/SKILL.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Local ranking = proximity, relevance, prominence | IN | verticals.md §4 "relevance, distance and prominence" |
| 2 | Primary category = most specific; GBP completeness first | IN | verticals.md §4 profile setup |
| 3 | 2026 Google agentic booking (local services, home repair, beauty, pet care): GBP must accept bookings via a supported provider / Reserve with Google; list price ranges | MISSING | → verticals.md §4 GBP (with "verify current coverage" caveat; baseline only has "bookings at 0" flag) |
| 4 | Serve `AvailabilityFeed` structured data for agentic booking | REJECTED | No such schema.org type; Reserve with Google / Actions Center uses partner feeds, not page markup |
| 5 | SAB: hide address, set service areas by city/ZIP, never a P.O. box or virtual office | MISSING | → verticals.md §4 (GBP guidelines: "Service-area businesses") |
| 6 | SAB location pages become service-area pages per city served | MISSING | → verticals.md §4 pages |
| 7 | Multi-location 50+: bulk GBP via API/bulk upload; prioritise high-revenue/under-performing locations | MISSING | → verticals.md §4 multi-location |
| 8 | Saturated markets: differentiate on review velocity/response quality, posts, neighbourhood-level content, community links | REJECTED | Opinion; "posts/velocity as ranking signals" undocumented by Google |
| 9 | Wide-area business: substantial pages for primary markets only, service-area targeting for the rest, no doorway pages | IN | keywords.md §6.5 "tens, not thousands"; verticals.md §4 unique local detail |
| 10 | New business: claim GBP day 1, aggregators week 1, 20-30 citations month 1, first 10-20 reviews, 3-6 months to local-pack visibility | MISSING | → verticals.md §4 (as a sequence; numbers labelled heuristics) |
| 11 | GBP = "60-80% of local pack impact" | REJECTED | Source itself says illustrative, not measured |
| 12 | April 2026 review-spam update tightened enforcement | REJECTED | Unverified ("reportedly") |
| 13 | Treat each location as its own GBP; cross-link location pages | IN/MISSING | Own GBP per location implied; cross-link nearby locations → see multi-location rows |
| 14 | AI Overviews/AI Mode surface local results; run AI prompts per location quarterly | IN | measure.md §4 local 8 query types + local bands |
| 15 | KPIs: local pack position, GBP impressions/actions, review volume, citation accuracy | IN | verticals.md §4 local-actions flags, map grid |

## skills/local-seo-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Audit order: GBP → NAP → citations → keywords → location pages → reviews → schema → local links → 2-3 competitor benchmark | IN | verticals.md §4 + competitors-authority §4 |
| 2 | Overall local visibility score 0-100 = mean of NAP consistency and GBP completeness | REJECTED | Arbitrary composite; seo-master scores via score.py checks |
| 3 | "Expected local ranking improvement" in report | REJECTED | Guardrail: no promised outcomes |
| 4 | Quick wins top 5 + 90-day plan | IN | report.md §4 roadmap |

## skills/local-seo/gbp-optimization.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | "7x more clicks", "520% more calls", "2,717% more directions" | REJECTED | Unsourced vendor stats |
| 2 | Business name = real-world name; no keywords, locations or taglines (suspension risk) | MISSING | → verticals.md §4 profile setup (GBP "Guidelines for representing your business") |
| 3 | Primary category most specific; check top-3 local-pack competitors' primary categories (GMBSpy/Pleper or manual) | MISSING (competitor check) | → verticals.md §4 |
| 4 | Up to 9 secondary categories; only for services actually offered | MISSING | → verticals.md §4 |
| 5 | Local phone number rather than toll-free; matches citations | MISSING | → verticals.md §4 (GBP guidelines prefer a local number) |
| 6 | Multi-location: GBP website link → that location's page, not the homepage | MISSING | → verticals.md §4 |
| 7 | Description ≤750 chars | IN | verticals.md §4 |
| 8 | Description: no URLs, phone numbers, promo language or ALL CAPS | MISSING | → verticals.md §4 (GBP description guidelines) |
| 9 | Fill every attribute that genuinely applies; review quarterly | MISSING | → verticals.md §4 |
| 10 | Photos: min 25 / target 100+, per-type minimums | REJECTED | Unsourced targets |
| 11 | Geo-tag photo EXIF | REJECTED | Myth; Google has said EXIF geodata is not used for ranking |
| 12 | Photo spec: ≥720 px wide; logo ≥250×250 | MISSING (corrected) | → verticals.md §4: Google spec JPG/PNG, 10 KB-5 MB, 720×720 recommended, 250×250 minimum |
| 13 | Posts: What's New/Event/Offer, 1,500 chars, first ~100 visible | MISSING | → verticals.md §4 (info, not a ranking lever) |
| 14 | Posts weekly / 3-5 per week; "10x engagement with photo"; posts add keyword signals | REJECTED | Unsourced; Google documents no ranking effect |
| 15 | Q&A seeding (ask from personal account, answer as business), upvote own answers | REJECTED | GBP Q&A was retired in 2025 (Google replaced it with AI answers); verify before advising |
| 16 | Products (≤1,000 chars) and Services (≤300 chars per service) filled with prices | MISSING | → verticals.md §4 "Services and products filled in" + limits |
| 17 | Special/holiday hours set ahead; "More hours" for secondary hour sets | MISSING | → verticals.md §4 |
| 18 | Booking URL in Appointment field; test monthly | IN | verticals.md §4 "Bookings at 0" flag (partial) |
| 19 | Messaging: enable only if replying within 24 h | REJECTED | GBP chat/messaging discontinued July 2024 |
| 20 | Insights: Direct vs Discovery > 60%, photo views | REJECTED | Metrics removed when Insights became the Performance report (2022) |
| 21 | Low directions vs impressions → check address and map pin | MISSING | → verticals.md §4 local-actions flags |
| 22 | Suspension triggers: keyword name, fake/virtual address, duplicate listings, fake reviews, category abuse | MISSING | → verticals.md §4 |
| 23 | If suspended: fix, file the reinstatement form with proof (signage photo, licence, utility bill); never create a new listing | MISSING | → verticals.md §4 |
| 24 | Reinstatement 3-14 business days; contact @GoogleMyBiz | REJECTED | Unsourced timing |
| 25 | Fake-review report flow; respond without accusing | IN | verticals.md §4 negative review triage |
| 26 | Fake-review signals (no history, no detail, clusters, no customer record, wrong services) | MISSING | → verticals.md §4 triage |
| 27 | Removal review 5-14 days | REJECTED | Unsourced; Google gives no SLA |
| 28 | Practitioner listings: own listing when public-facing with own phone; department listings with distinct name/hours/phone | MISSING | → verticals.md §4 (GBP guidelines: individual practitioners, departments) |

## skills/local-seo/citation-management.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Citations "top-5 factor", avg 85 citations in top 3 | REJECTED | Unsourced |
| 2 | Canonical NAP chosen once, character-for-character; missing "Ltd"/suite = mismatch | IN | verticals.md §4 + ai-search.md §4 consistency |
| 3 | Common drift sources: old name, old address, tracking numbers, franchise names, aggregator propagation | MISSING | → verticals.md §4 citations |
| 4 | Tier 1 list: GBP, Apple, Bing, Yelp, Facebook, YP, BBB, Foursquare, Nextdoor, LinkedIn | IN (partial) | verticals.md §4 order GBP > Apple > Bing > Yelp |
| 5 | Industry citation sources (health: Healthgrades/Zocdoc/Vitals; legal: Avvo/FindLaw/Justia/Super Lawyers; restaurants: OpenTable/TripAdvisor; home: Angi/HomeAdvisor/Thumbtack/Houzz; real estate: Zillow/Realtor.com; auto: Cars.com/DealerRater/CarGurus) | MISSING | → verticals.md §4 |
| 6 | DA numbers per directory | REJECTED | Third-party proxy; baseline: DA/DR not Google metrics |
| 7 | Aggregators: Data Axle, Localeze, Foursquare first; 4-12 weeks to propagate | MISSING | → verticals.md §4 (US; label propagation time an estimate) |
| 8 | Localeze "powers Bing, Apple" | REJECTED | Dated/unsourced; ownership and feeds changed |
| 9 | Free manual citation search: `"business name" "phone"` and `"street address"` | MISSING | → verticals.md §4 |
| 10 | Score each citation: exact / minor variation / major discrepancy / duplicate / missing | MISSING | → verticals.md §4 |
| 11 | Remediation order: major errors on tier 1 → aggregators → duplicates → minor variations → new citations | MISSING | → verticals.md §4 |
| 12 | Re-audit quarterly and after any NAP change; watch public "suggested edits" | MISSING | → verticals.md §4 |
| 13 | Citation velocity 5-10/week; spikes look unnatural; returns diminish after 80-100 | REJECTED | Unsourced |
| 14 | Duplicates: keep the listing with most reviews; Google Maps "Suggest an edit → Remove → Duplicate"; never delete a listing with reviews | MISSING | → verticals.md §4 |
| 15 | Multi-location: unique NAP per location (no HQ phone everywhere); one master location data source | MISSING | → verticals.md §4 multi-location |
| 16 | Citation vs local link distinction | IN | competitors-authority.md §5 "months 1-2: profiles and citations for legitimacy" |

## skills/local-seo/local-content.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 46% local intent, near-me +500%, 58% voice, "2-3x pack" , 52% faster | REJECTED | Unsourced stats |
| 2 | Local keyword patterns: service+city / +neighbourhood / near me / +ZIP / best / open now / cost | MISSING | → keywords.md §1 or verticals.md §4 |
| 3 | Implicit-local queries (dentist, plumber, restaurant) trigger the pack with no place name: optimise the bare service term | MISSING | → keywords.md §3 intent |
| 4 | Location page blocks: H1 service+place, unique intro, NAP, map, hours, services, team, local testimonials, directions from landmarks, areas served, real photos, CTA, LocalBusiness schema | IN (mostly) | verticals.md §4 pages + §5; directions/team MISSING detail |
| 5 | Unique-word minimums (500 per location page, 600 per city page, 800-1,200 total) | REJECTED | Google has no word count; baseline C7 |
| 6 | City pages only with a real connection (customers, jobs, team) and in proportion to capacity | IN | content.md house rules + verticals.md §4 |
| 7 | City-page unique content: local regulations/permits, local projects, area FAQs, local data | IN (partial) | verticals.md §4 "landmarks, jobs done, reviews" |
| 8 | Map pin dragged to the exact building | MISSING | → verticals.md §4 |
| 9 | Proximity radius varies by category (tight for restaurants, wider for attorneys) | MISSING | → verticals.md §4 map grid note (directional) |
| 10 | FAQPage schema on local FAQs for rich results | REJECTED | FAQ rich results gone; baseline technical-seo §5 |
| 11 | SAB page: no street address, areas/ZIPs served, response time, area testimonials/projects, Service + areaServed schema | MISSING | → verticals.md §4 |
| 12 | Localised testimonials: ask "which neighbourhood?" and permission to quote | MISSING | → verticals.md §4 proof blocks |
| 13 | Voice search optimisation (conversational FAQs) | IN | ai-search.md §2 voice <30 words |
| 14 | Seasonal content published 4-6 weeks ahead; refresh the same URL each year | MISSING | → content.md §2 or measure.md decay |
| 15 | Blog cadence by business size | REJECTED | Unsourced; baseline "quality sets the pace" |

## skills/local-seo/multi-location.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | GBP organization account + location groups; Owner limited to 1-2 people | MISSING | → verticals.md §4 multi-location |
| 2 | Roles incl. "Communications Manager" | REJECTED | Current GBP roles are Primary owner / Owner / Manager; verify in GBP Help |
| 3 | Franchisor owns the GBP organization; franchisees added as managers | MISSING | → verticals.md §4 |
| 4 | Template + mandatory unique local blocks (team, testimonials ≥3, community, directions, areas, local FAQ) | IN (partial) | verticals.md §4 |
| 5 | Unique-word tiers by chain size (600/400/300) | REJECTED | No Google word count |
| 6 | Store locator: one crawlable URL per location, HTML links (not JS search box), hub → state → city → location, all in the sitemap, "nearby locations" links | MISSING | → verticals.md §4 |
| 7 | Locator anti-patterns: JS-only, `#fragment` URLs, iframe locator, ZIP-gated list, all locations canonicalised to one | MISSING | → verticals.md §4 (ties to T10/T23) |
| 8 | Hierarchy levels: state page at 3+ locations, city page at 2+ in a city | MISSING | → verticals.md §4 (heuristic) |
| 9 | Schema: Organization `subOrganization` ↔ each location's LocalBusiness subtype with `parentOrganization`, `@id`, PostalAddress, GeoCoordinates, OpeningHoursSpecification, areaServed | MISSING | → technical-seo.md §5 |
| 10 | AggregateRating on own LocalBusiness | REJECTED | Self-serving reviews ineligible; baseline technical-seo §5 |
| 11 | Opening checklist: page live early, GBP verified at opening, aggregators, tier-1 citations, reviews from week 2 | MISSING | → verticals.md §4 |
| 12 | Closing: mark GBP "Permanently closed" (don't delete), 301 page to nearest location or hub, update aggregators/citations, check monthly for 6 months | MISSING | → verticals.md §4 + migrations-logs.md |
| 13 | Review benchmarks per location (avg <4.0 red flag, <3 new/month, response targets) | REJECTED | Unsourced thresholds |
| 14 | Multi-country: own GBP per country, ccTLD/subfolder, local directories (Yell, PagesJaunes, Das Telefonbuch), local engines (Naver, Baidu, Yandex) | MISSING | → verticals.md §4 (hreflang is T16) |
| 15 | Report "discovery vs direct" | REJECTED | Metric removed 2022 |

## skills/reputation-management/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | No review gating | IN | verticals.md §4 |
| 2 | "Incentives for leaving a review (not positive) allowed with disclosure" | REJECTED for Google | Google prohibits any incentive; FTC rule bans sentiment-conditioned incentives. Platform-specific only (G2/Capterra) |
| 3 | Yelp: never solicit reviews | MISSING | → verticals.md §4 reviews (Yelp Support "Don't ask for reviews") |
| 4 | Ask timing: G2/Capterra after 30-60 days use | MISSING | → verticals.md §2 SaaS review presence (heuristic) |
| 5 | Response: acknowledge, apologise without admitting fault, resolve, move offline; legal review triggers | IN (partial) | verticals.md §4 public reply ≤3 sentences, no accusations; escalation triggers MISSING |
| 6 | Ask customer to update review after offline fix (never pressure) | REJECTED | Conflicts with own review-management-platforms.md "never ask to change"; keep neutral |
| 7 | Crisis tiers, brand safety, sentiment tooling | OFF-TOPIC | PR/ads, not search |
| 8 | Regulated: never confirm a patient/client relationship (HIPAA) | IN | verticals.md §4 |
| 9 | Fake-review attack: document pattern, report with evidence, respond professionally | IN | verticals.md §4 triage |
| 10 | Glassdoor: never try to identify anonymous reviewers | OFF-TOPIC | Employer brand |

## skills/reputation-management/review-strategy.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Platform rules: Yelp no solicitation; Amazon only "Request a Review"/Vine; Trustpilot must invite all customers, not cherry-pick; Google allows asking, no incentives, no gating | MISSING | → verticals.md §4 reviews |
| 2 | On-site single-device review stations get IP-filtered | REJECTED | Not in Google policy; anecdotal |
| 3 | Email ask 3-7 days after delivery, SMS 2-5 days | MISSING | → verticals.md §4 ladder (heuristic, merged with timing table) |
| 4 | Response templates by rating | IN (partial) | verticals.md §4; see review-management-platforms rules |
| 5 | Workflow SLAs (2 h categorise, 4 h negatives) | REJECTED | Unsourced ops targets |
| 6 | Review velocity is a Google ranking signal | REJECTED | Google documents review count and score (prominence), not velocity |
| 7 | Velocity targets by size | REJECTED | Unsourced |
| 8 | Send review requests after positive support interactions (CSAT 4-5) | REJECTED | Sentiment-filtered asks = review gating (Google policy, FTC 16 CFR 465 suppression) |
| 9 | Loyalty points "for sharing feedback" | REJECTED | Thinly disguised incentive; Google bans incentives |
| 10 | Platform removal timelines | REJECTED | Unsourced |
| 11 | Sentiment ratio 70:20:10, rating 4.2+ | REJECTED | Unsourced benchmarks |

## skills/reputation-management/review-management-platforms.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Platform MAU figures | REJECTED | Unsourced, drift |
| 2 | Industry review-platform priority matrix (restaurant, hotel, healthcare, legal, SaaS, ecommerce, home services, automotive) | MISSING | → verticals.md §4 (merged with citation sources) |
| 3 | Request timing by business type (services 1-3 days, restaurants same/next day, products 7-14, SaaS 30-60, hotels day after checkout) | MISSING | → verticals.md §4 (heuristic) |
| 4 | Channel response rates (email 5-15%, SMS 15-25%, in-person 30-50%) | REJECTED | Unsourced |
| 5 | Post-support asks only after CSAT 4-5; star pre-selection URLs | REJECTED | Gating |
| 6 | Review landing page: Google first/largest, 2-3 platforms | MISSING | → verticals.md §4 (no rating question first) |
| 7 | Reply rules: unique per review, named person, no private details, no public compensation, never argue | MISSING | → verticals.md §4 |
| 8 | Reply length ≤150 words positive / ≤200 negative | REJECTED | Duplicate; baseline ≤3 sentences is stricter and fine |
| 9 | AggregateRating for LocalBusiness from first-party on-site reviews | REJECTED | Self-serving LocalBusiness/Organization reviews ineligible regardless of source (Google review-snippet docs) |
| 10 | Fake-review red flags: cluster timing, generic text, new/one-review accounts, copied text, location mismatch, sudden rating shift | MISSING | → verticals.md §4 triage (merged with gbp #26) |
| 11 | Never report competitors' reviews unless they violate policy | MISSING | → verticals.md §4 |
| 12 | Google: employee reviews prohibited | MISSING | → verticals.md §4 (Google conflict-of-interest policy; baseline lists category only) |
| 13 | "Review recency is a confirmed local ranking factor" | REJECTED | Google names review count and score only |
| 14 | Yelp recommendation filter cannot be appealed | MISSING | → verticals.md §4 (Yelp Support) |
| 15 | FTC Consumer Reviews and Testimonials Rule, 16 CFR 465 (effective 21 Oct 2024): bans fake/AI reviews, undisclosed insider reviews, review suppression, sentiment-conditioned incentives; Consumer Review Fairness Act voids non-disparagement clauses | MISSING | → verticals.md §4 reviews + SKILL guardrails |
| 16 | Defamation: opinion vs provably false fact; exhaust platform process first | IN | verticals.md §4 "Defamation is a separate legal route" |
| 17 | Monitoring tool prices | REJECTED | Prices drift |
| 18 | Sentiment = (pos − neg)/total > 0.70 | REJECTED | Unsourced benchmark |
| 19 | Review theme extraction (quality, service, price, speed, cleanliness, staff names) | IN | ai-search.md §4 review sentiment simulation (partial) |
| 20 | Competitor review comparison table (rating, count, top themes, response rate, monthly velocity) | MISSING | → verticals.md §4 inventory (vs local pack, B8) |

## skills/reputation-management/recovery-playbooks.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | SERP audit: brand, brand reviews, brand scam, brand + issue, CEO name; each top-10 result tagged sentiment / owned / actionable | MISSING | → competitors-authority.md B9 |
| 2 | KPI: share of page-1 brand results positive/neutral (target >80%) | MISSING (no target) | → competitors-authority.md B9 (drop the target) |
| 3 | Displacement via owned profiles that rank for brand (site, LinkedIn, Crunchbase, review platforms, YouTube) | MISSING | → competitors-authority.md B9 |
| 4 | Satellite Medium/guest posts and PR-wire releases to push results down | REJECTED | Press-wire links myth; parasite/site-reputation-abuse risk |
| 5 | FAQ schema for SERP features | REJECTED | FAQ rich results gone |
| 6 | KPI targets (−20-30% negatives day 30, 0-1 by day 90) | REJECTED | Guarantees/unsourced |
| 7 | Branded search volume (GSC) recovery as a KPI | IN | measure.md §5 branded clicks |
| 8 | Stakeholder/advocacy/CSR plans | OFF-TOPIC | PR |

## skills/reputation-management/crisis-communication.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Whole file (crisis tiers, 72-hour timeline, holding statements) | OFF-TOPIC | PR crisis comms |

## skills/reputation-management/brand-safety.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Whole file (ad adjacency, GARM, partner vetting) | OFF-TOPIC | Advertising |

## skills/reputation-management/sentiment-monitoring.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Social listening tools, sentiment scales, alert reports | OFF-TOPIC | Social listening |
| 2 | Crisis-trigger queries "brand scam/lawsuit/breach" | IN via B-row | merged into recovery-playbooks #1 |

## skills/review-response/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Classify review: positive/neutral/negative; negative severity minor / service failure / defect / safety-legal | MISSING | → verticals.md §4 triage |
| 2 | Escalation flags: health/safety, legal threat, discrimination/harassment | MISSING | → verticals.md §4 |
| 3 | Vary language across batch replies | MISSING | merged with reply rules |
| 4 | Insert keywords into review replies for SEO | REJECTED | No Google evidence owner replies affect ranking; reads as spam |
| 5 | Never disclose private info, no over-promising | IN | verticals.md §4 (regulated) + merged rule |

## scripts/local-seo-checker.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | NAP score per citation: name 30 (contains = 15), address 30 (partial = 15), phone 25, website 15; citation <70 = inconsistent | MISSING | → script `nap_check.py` (stdlib, see hand-back) |
| 2 | Normalisation: digits-only phone (strip US leading 1), URL without scheme/www/slash, address abbreviations expanded (St→Street, Ste→Suite) | MISSING | → script; report formatting-only differences separately from real mismatches |
| 3 | GBP completeness: 16 weighted fields (category 10, description 10 if >250 chars, photos ≥10, reviews ≥10, response ≥80%, Q&A ≥5, attributes ≥3) | REJECTED | Arbitrary weights; Q&A retired |
| 4 | Industry tip: upload menu as PDF | REJECTED | Contradicts verticals.md §5 (HTML menu) |

## scripts/review-response-drafter.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Keyword-list sentiment + rating templates | REJECTED | Template generator; LLM drafts better, no rule value |
| 2 | Escalation trigger lists (health_safety, legal, profanity, discrimination) | MISSING | merged into review-response #2 |
| 3 | Word caps per platform (Google 150, Yelp 200) | REJECTED | Unsourced |

# Ledger part C (03-digital-marketing-pro): digital PR, backlinks, competitors, entity

Root: `src/indranilbanerjee__digital-marketing-pro/`

## skills/digital-pr/SKILL.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Journalist-request platforms: Qwoted, Featured, Source of Sources; check which ones are still running before recommending one | IN | competitors-authority.md §5 Tactics (journalist query platforms, 15 min/day) |
| 2 | Media tiers: T1 national, T2 industry/large digital, T3 niche/local/podcasts/newsletters | IN | competitors-authority.md §6 Targets in 3 tiers |
| 3 | Angle types: data, trend, counterintuitive, human interest, timely; a story bank of 5-10 angles ranked by newsworthiness | IN (partial) | §6 Find angles (comparisons, counterintuitive, extremes, seasonality); the story-bank count is minor |
| 4 | Pitch: subject line under 60 chars, reader-benefit opener, 2-3 sentence hook, offer, credibility line, CTA, under 200 words | REJECTED | duplicates a stricter rule: §5 says journalist pitches stay under 150 words |
| 5 | Follow-up: one after 3-5 business days, two at most | MISSING | §5 caps follow-up length (<50 words) but not their number or timing |
| 6 | Source-request reply: answer the exact question in 2-3 sentences, add one unique data point, 1-2 sentence credentials, under 300 words, reply within 2-3 h | MISSING | not in §5; turnaround speed and structure are absent |
| 7 | Thought-leadership cadence (bylines 1-2/mo, LinkedIn 2-4/mo, podcasts 1-2/mo, quarterly talks, 1-2 research pieces/yr) | REJECTED | unsourced cadence, mostly social; §6 already sets "two research pieces a quarter" |
| 8 | E-E-A-T signals: experience (case studies), expertise (credentials), authority (mentions/links), trust (accuracy, sourcing, authorship, HTTPS, NAP) | IN | technical-seo.md C2-C4, competitors-authority.md B7 |
| 9 | Author schema + author bio pages | IN | technical-seo.md §4 Person JSON-LD |
| 10 | Small brand from zero: online presence → source-request quotes → T3 outlets → original data → T2 only after 5-10 placements; expect 6-12 months | MISSING | sequencing for a brand with no coverage is not in §6 (only new-site link months 1-3 in §5) |
| 11 | Regulated industries: add 3-5 business days for legal review; pre-cleared statement library | OFF-TOPIC | PR process, no search angle |
| 12 | Crisis PR steps | OFF-TOPIC | reputation comms, not search |

## skills/digital-pr/link-building-tactics.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Digital PR rated "DA 70-95 sites" authority potential | REJECTED | DA is a third-party proxy (baseline B-section); tier by publication type, not DA |
| 2 | Original research / data studies earn links for years | IN | competitors-authority.md §6 |
| 3 | Tools and calculators as linkable assets | IN | §5 Linkable assets |
| 4 | Expert roundups | REJECTED | low-value; often reciprocal-link pattern, no primary support |
| 5 | Strategic guest posting on editorial sites | REJECTED | Google link-spam policy names "large-scale article marketing or guest posting campaigns with keyword-rich anchor text"; allowed only nofollow/sponsored or purely editorial, so don't list as a link tactic |
| 6 | Broken-link building | IN | §5 Tactics |
| 7 | Source-request platforms, success rate "5-15%" | REJECTED | rate unsourced |
| 8 | Podcast guesting (show-note links) | MISSING | not listed in §5 tactics |
| 9 | Infographics with attribution embeds | REJECTED | Google lists embedded "widget/infographic" links with keyword anchors as link schemes; low value |
| 10 | Resource-page outreach (.edu/.gov resource pages) | IN | §5 angle "resource-page fit" |
| 11 | Testimonial links for tools you use | REJECTED | exchange-of-value link; grey area under Google link-spam policy |
| 12 | Unlinked brand mentions → ask for a link | IN | competitors-authority.md B6 |
| 13 | Templates: digital PR, guest post, broken link, source request, resource page | IN | §5 outreach rules (<120 / <150 / <50 words) |
| 14 | Link quality table: relevance, editorial in-body placement, linking page has own traffic, few external links on page (50+ = farm pattern) | IN (partial) | §5 Qualify on the linking page (Desk/Shelves/Basement); "50+ outbound links on page" heuristic not stated |
| 15 | Quality bar "DA/DR 40+" | REJECTED | domain metric; baseline qualifies on page, not domain |
| 16 | Anchor targets: branded 40-60%, generic 15-25%, partial 10-20%, exact <5%, naked URL 5-10%; exact >10% → dilute | REJECTED | Google publishes no ratio; baseline B3 rightly calls it a heuristic. "Build branded anchors to dilute" = manipulating anchors |
| 17 | Red flags: PBNs, link exchanges, paid without sponsored, irrelevant directories, comment spam, excessive reciprocal, spun syndication, widget links | IN | competitors-authority.md §5 Rejected tactics; B4 |
| 18 | Velocity: spike with no content/event trigger is unnatural | IN | B4 sudden spikes, B5 |
| 19 | Gap method: 3-5 competitors; drop DR<20, spam score >30%, no organic traffic; domains linking to 2+ competitors not you | IN (partial) | §3 Backlink gap (2+ competitors) and §5 drop-unwinnable; DR/spam-score cut-offs rejected as domain metrics |
| 20 | SaaS: integration-partner pages, G2/Capterra, open-source docs | IN | verticals.md §2 integration pages, review presence |
| 21 | Ecommerce: pitch seasonal gift guides 3-4 months before the holiday; supplier/manufacturer "authorised retailer" pages | MISSING | not in verticals.md §3 or §5 |
| 22 | Local: chamber of commerce, sponsorships, community partners, "best of [city]" lists | IN (partial) | verticals.md §4 citations; sponsorships/chamber not named |
| 23 | Healthcare/finance: association directories, regulator licensed-provider lists | MISSING | not named |
| 24 | Affiliate program directories | REJECTED | affiliate links must be sponsored; no SEO value |

## skills/digital-pr/eeat-authority.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Experience/Expertise/Authority/Trust checklists | IN | technical-seo.md C2-C4, page-quality.md §1 |
| 2 | Author page: headshot, credentials, role, experience, published work, social links | IN | C3 author layer /6 |
| 3 | Person schema: name, url, jobTitle, worksFor, alumniOf, sameAs, knowsAbout | IN | technical-seo.md §4 Person JSON-LD |
| 4 | Site trust pages: editorial policy and corrections policy | MISSING | C4 trust signals lack editorial/corrections policy |
| 5 | Content trust: source citations, expert quotes, dated stats, byline, visible dates, methodology | IN | ai-search.md §3, C5 |
| 6 | Wikipedia: create citable research, never edit Wikipedia directly about yourself | IN (partial) | ai-search.md §4 layer 4 (Wikidata before Wikipedia, independent refs); COI rule not explicit |
| 7 | YMYL: credentialed author, licensed reviewer, disclosure, conservative claims, more frequent updates, primary sources, disclaimers | IN | C3 YMYL, content.md §3 (YMYL primary sources) |
| 8 | Measure DA/DR "increasing trend" | REJECTED | third-party proxy, not a Google metric |
| 9 | Measure brand search volume (Trends), Knowledge Panel accuracy, media mentions | IN | measure.md §5 branded search, G15 |

## skills/digital-pr/press-releases.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Release structure: headline, dateline, 5W lead, quote, boilerplate | IN | competitors-authority.md §6 Press release |
| 2 | Wire distribution for SEO value ($500-2,000) | REJECTED | Google: links in widely distributed press releases are link schemes unless nofollow; baseline myth list "press-wire links" |
| 3 | Owned newsroom archive of all releases | OFF-TOPIC | minor |
| 4 | Release types table | OFF-TOPIC | PR, no search angle |

## skills/digital-pr/media-outreach.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Read a journalist's last 5-10 articles before pitching | IN (partial) | §5 "one specific detail from their article" |
| 2 | Cadence: pitch day 0, follow-up day 3-4, final day 7-8, stop after 2 | MISSING | merged with digital-pr/SKILL.md #5 |
| 3 | Never pitch Fri/weekends; Tue-Thu 7-9 AM / 4-5 PM | REJECTED | unsourced timing folklore |
| 4 | Templates (product launch, data, expert commentary) | IN | §5/§6 |
| 5 | Press kit contents | OFF-TOPIC | PR asset |

## skills/digital-pr/newsjacking.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Score relevance/audience/value/safety/timeliness 1-5; 20+ go, 15-19 caution, <15 skip; 4-24 h window | OFF-TOPIC | PR/comms; no search rule |
| 2 | Never newsjack tragedies; verify every claim | OFF-TOPIC | brand safety |

## skills/digital-pr/thought-leadership.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Byline: pitch the topic in 2-3 sentences, one outlet at a time, non-promotional, real expert | OFF-TOPIC | editorial PR; link angle covered by §6 |
| 2 | LinkedIn 3-5 posts/week, 40/30/20/10 mix | OFF-TOPIC | social |
| 3 | Media placements target 2-4/month | REJECTED | unsourced; baseline §5 gives 8-12 quality mentions / 90 days |

## skills/backlink-gap/SKILL.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | 2+ competitors needed for shared signal; 3-5 is best; 1 competitor = noise | IN | competitors-authority.md §2 (3-5) and §3 (2+) |
| 2 | Gate data_freshness: backlink exports older than 90 days → re-pull | MISSING | not in §3/§5 |
| 3 | Gate sample_size: each export ≥50 unique referring domains, else truncated/too new | MISSING | |
| 4 | Gate link_overlap_signal: fewer than 5 domains linking to ≥2 competitors → competitors badly chosen or data incomplete | MISSING | |
| 5 | Budget guard: confirm before backlink-API pulls over ~200 credits | IN | SKILL.md Conduct "Ask before paid or quota-limited API calls" |
| 6 | Priority = 0.40 DR + 0.25 linking-competitor count + 0.20 traffic + 0.15 topical | REJECTED | domain-level, DR-heavy; contradicts §5 "qualify on the linking page, not the domain" |
| 7 | Never mix DR/DA from different providers in one audit | MISSING | |
| 8 | Work broken-link candidates (competitor-linked URLs returning 4xx) first; reply-rate figures are unmeasured | IN (partial) | §5 angle "broken target (verified)"; "work first" ordering missing (merged below) |
| 9 | 3-5 personalised pitches/week per outreach person; the output is a backlog, not a send queue | MISSING | |
| 10 | Re-run the gap quarterly, not monthly | MISSING | |
| 11 | YMYL: set min DR 40 | REJECTED | domain metric gate; page-level qualification is the baseline rule |

## skills/competitor-pages/SKILL.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Page types: X vs Y, alternatives, best-of roundup, comparison table | IN | content.md §4 Decision page, verticals.md §2 vs pages |
| 2 | Comparison table with "Pricing (from)", "as of [date]" | IN | ai-search.md §2 table rules, content.md §4 |
| 3 | Link a source for each competitor data point; review quarterly or on major competitor change | IN (partial) | content.md §4 (URL + date or [VERIFY]); quarterly review cadence missing |
| 4 | Product + AggregateRating schema on X vs Y pages | REJECTED | Google review-snippet policy: no self-serving/aggregated ratings; baseline: comparison pages get no stars |
| 5 | SoftwareApplication with offers | IN | technical-seo.md §5 (offers only when price visible) |
| 6 | ItemList schema on roundups | REJECTED | ItemList carousels only for courses/movies/recipes/restaurants (baseline §5); no rich result for software roundups |
| 7 | Query patterns: A vs B, A alternatives, best [category] tools, A vs B for [use], A vs B pricing, is A better than B | IN (partial) | keywords.md §3 commercial modifiers; "for [use case]" and "pricing" variants not listed |
| 8 | Title formulas: "[A] vs [B]: [Differentiator] ([Year])", "[N] Best [A] Alternatives in [Year] (Free & Paid)" | MISSING | technical-seo.md O1 has patterns but no decision-page formulas |
| 9 | CTAs: above fold summary, after table, bottom; none inside competitor sections | MISSING | content.md §4 decision-page order lacks CTA placement |
| 10 | Trust: last-updated date, author, methodology, own-product affiliation disclosure, honest competitor strengths | IN (partial) | §4 "losses as plain as wins", "How we evaluated"; affiliation disclosure not explicit |
| 11 | Minimum 1,500 words | REJECTED | Google has no preferred word count (page-quality.md §2) |
| 12 | Volume signal High/Medium per pattern | REJECTED | invented volumes |

## skills/entity-audit/SKILL.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Source of truth = brand's own fact sheet; compare every platform against it | IN | ai-search.md §4 layer 1 |
| 2 | Wikidata properties to check: P856 website, P571 inception, P159 HQ, P452 industry, P112 founder, P169 CEO, P31 instance of, P2002 X, P2003 Instagram, P2013 Facebook, P4264 LinkedIn company | MISSING | §4 layer 4 says create/verify Wikidata but names no properties |
| 3 | Knowledge Panel: claimed or not, facts vs fact sheet, logo/images current; claim via Google's verification | IN (partial) | G15 verify KP; claiming not described |
| 4 | Wikipedia: if no article, judge notability by significant coverage in reliable independent sources; fix errors via the talk page, not direct edits | MISSING | §4 says Wikidata first; talk-page/COI route absent |
| 5 | Directories: name, address, phone, URL, description, category; NAP mismatches weigh most | IN | §4 layer 1, verticals.md §4 |
| 6 | Severity: critical = website/NAP mismatch, high = founding date/industry, medium = missing social profile, low = description wording | MISSING | no severity ladder in §4 |
| 7 | Consistency score = matching properties ÷ checked properties across platforms | IN (partial) | §4 six layers 0-10; a match-rate formula is not given (merged with #6) |
| 8 | Fix order: Wikidata → Knowledge Panel → Wikipedia → directories | REJECTED | unsourced ranking "by AI visibility impact"; baseline orders by consistency precondition first, which is better supported |

## skills/context-engine/competitor-3-question-output.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Per competitor: learn from (not copy) / their weakness = our opening / white space nobody covers | IN | competitors-authority.md §3 Lagging diagnostics |
| 2 | Generic answers ("strong brand") fail; each needs evidence | IN | §4 "observed value and its source" |
| 3 | Move types: adopt-and-adapt / differentiate-against / create-new-territory with risk levels | OFF-TOPIC | strategy framing beyond search |

## skills/context-engine/competitive-monitoring-guide.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Categories: direct / indirect / aspirational / emerging | IN (partial) | §2 Direct / Search competitor / Aspirational; "emerging" is a business, not search, category |
| 2 | Daily: alert when a competitor enters the top 3 or displaces you on top 10-20 head terms | MISSING | merged into monitoring list below |
| 3 | Weekly: new competitor posts (RSS/blog index), new referring domains, SERP features held (featured snippets, AI Overviews, PAA, KP) | MISSING | |
| 4 | Monthly SOV recalculation; quarterly content-gap vs top 3 | IN (partial) | measure.md §5; cadence not stated |
| 5 | Change detection: hash main content (exclude nav/footer); minor/moderate/major diff classes | MISSING | |
| 6 | Track per competitor page: title, meta description, meta robots (noindex = page being dropped), canonical, schema @types, OG, hreflang count | MISSING | |
| 7 | Sitemap diff: URL count and new URLs vs last snapshot = new sections | MISSING | §3 uses sitemaps once, not as a diff |
| 8 | `site:` page-count tracking | REJECTED | Google says site: counts are rough estimates, not for measurement |
| 9 | Organic SOV = Σ(volume × CTR at position) ÷ category total; CTR pos1 ~28%, 2 ~15%, 3 ~11%, 4 ~8%, 5 ~7%, 6-10 2-5%, 11-20 0.5-2% | MISSING (with caveat) | measure.md §5 names SOV but no formula; CTR curve must be labelled a third-party estimate or replaced by the site's own GSC CTR by position |
| 10 | Social SOV, paid SOV, composite weights 35/20/15/15/15 | OFF-TOPIC / REJECTED | non-search channels; weights unsourced |
| 11 | Competitor content push >2x cadence: only answer overlapping keywords you can rank for; don't chase off-strategy topics | IN (partial) | keywords.md §5; minor |
| 12 | Ad library monitoring, win/loss CRM, alert tiers, DB schema | OFF-TOPIC | ads/CRM |

## scripts/backlink_gap.py
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Gates: mtime <90 days, ≥50 RDs per file, ≥2 competitor files (warn), ≥5 domains shared by ≥2 competitors; status ready needs freshness+sample+overlap | MISSING | merged with backlink-gap #2-4 |
| 2 | Gap set = domains linking to ≥1 competitor and not you | REJECTED | baseline's 2+ competitor rule is stronger; keep ≥1 only as a long list |
| 3 | Priority weights 0.40/0.25/0.20/0.15, normalised to the gap set's max; topical default 0.5 | REJECTED | domain-level DR weighting (see backlink-gap #6) |
| 4 | Root-domain normalisation and column aliasing across Ahrefs/Semrush/SE Ranking exports | IN | §5 step 1 normalise + dedupe |

## scripts/link-profile-analyzer.py
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Health score 0-100: diversity min(25, ratio×35) + authority min(25, %DA41+ × 0.35) + follow 25/15/≥5 + anchors 25/15/10 | REJECTED | invented weights on DA; not a Google measure |
| 2 | Nofollow >70% = "high_nofollow" flag; dofollow >95% "suspicious, natural is 20-30% nofollow" | REJECTED | unsourced; Google publishes no follow ratio |
| 3 | Exact-match anchors >30% = over-optimised; branded <20% = low | REJECTED | conflicts with its own sibling doc (<5%/>10%); no published ratio (baseline B3 heuristic is right) |
| 4 | Any non-brand anchor ≤3 words classified "exact match" | REJECTED | classifier is wrong (generic phrases become "exact") |
| 5 | Domain diversity (unique domains ÷ links) <0.3 high, <0.5 medium | REJECTED | sitewide links legitimately inflate counts; unsourced |
| 6 | DA buckets 0-20/21-40/41-60/61-80/81-100; flag >40% at DA 0-20 | REJECTED | DA is a proxy; baseline qualifies pages |

## scripts/competitor-tracker.py
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Keyword SOV points = 11 − rank for ranks 1-10, else 0; share = points ÷ total | REJECTED | a linear curve ignores the steep CTR drop; the CTR-weighted formula (monitoring-guide #9) is better |
| 2 | Baseline/scan/diff of tagline, features, pricing, win/loss | OFF-TOPIC | business tracking, not search |

## scripts/competitor-scraper.py
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Robots verdict: 5xx/unreachable = disallow-all, 4xx = allow-all (RFC 9309 §2.3.1) | IN | technical-seo.md T4 |
| 2 | Name your crawler honestly in the UA (no rotating browser UAs); 0.5-1.5 s random delay; ≤5 redirects; public-address check per hop | IN (partial) | migrations-logs.md §1 pacing; honest UA for competitor fetches not stated (minor) |
| 3 | Extract headings, social links, schema @types, tech stack signals | IN | §2 "run the same core checks on their key pages" |
| 4 | Needs requests + bs4 | — | not stdlib |

## scripts/benchmark_book.py
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | A benchmark needs a source URL and as-of date; fresh ≤90 d, aging ≤365 d (warn), older refused | IN | SKILL.md Benchmarks (source block), content.md §3 (>12 months risky) |
| 2 | CPM/CPC/CPL vocabulary | OFF-TOPIC | paid media |

# 03-digital-marketing-pro, part D (AEO/GEO, agent readiness, AI monitoring)

## skills/aeo-audit/SKILL.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Audit AI Mode and AI Overviews as separate surfaces; never roll into "Google AI" | IN | ai-search.md §5 "Report AI Mode separately from AI Overviews" |
| 2 | Bing Webmaster Tools AI Performance → Topics Portfolio (beta, 13 Oct 2026): per-topic approx citations, sites cited, Top Opportunity Queries (grounding queries where others are cited, you aren't); seed prompt set from them; figures approximate, no clicks | MISSING | → measure.md §4 Bing AI Performance |
| 3 | GSC AI performance report = impressions only, no clicks; clicks from GA4 | IN | ai-search.md §5 Attribution |
| 4 | GA4 built-in "AI Assistant" channel group (May 2026) | IN | ai-search.md §5 GA4 |
| 5 | Google AI Optimization Guide: no llms.txt, no AI schema, snippet-eligible = AI-eligible | IN | ai-search.md intro; SKILL.md Accuracy |
| 6 | Google "Information Agents" as 7th probe target | REJECTED | speculative product announcement; nothing to measure yet |
| 7 | Probe set ≥10 queries (below = anecdotal); max ~25 per session | IN | measure.md §4 (10-20 prompts) |
| 8 | Gate: ≥4 of 6 platforms, ≥2 competitors on same set | IN | measure.md §4 (tally competitors same way); competitors-authority §4 |
| 9 | Fact-check every "brand appears" result; at least the top-cited fact per platform | IN | measure.md §4 "Wrong facts → fix entity sources"; content.md §6 |
| 10 | Score per platform, never average across platforms | IN | measure.md §4 citation share per assistant |
| 11 | Every recommendation: metric, direction, check-by date | IN | report.md §4 roadmap rule |
| 12 | Synthetic probes overstate presence; reconcile with GSC actuals | IN | ai-search.md §5 (floors), measure.md §4 |

## skills/aeo-geo/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | AI Mode is a distinct surface (Gemini model, >1B monthly users) | IN | ai-search.md §5 (separate reporting); user-count is marketing data, not a rule |
| 2 | No llms.txt / no AI schema / eligibility = indexed + snippet | IN | ai-search.md intro |
| 3 | Opt out of AIO/AI Mode only via nosnippet / data-nosnippet / max-snippet / noindex; no AI-specific directive | IN | technical-seo.md C8 |
| 4 | Google-Extended controls Gemini/Vertex training & grounding, not Search | IN | ai-search.md §1 table |
| 5 | Search Console → Settings → "Search generative AI" exclusion (worldwide since 31 Aug 2026): removes the property from AIO, AI Mode and Discover AI features; not a ranking signal elsewhere; no effect on training; applies in 1-2 days; loses the AI-feature impressions and the Preferred Source badge | MISSING | → ai-search.md §1 (opt-out controls) |
| 6 | Preferred Sources: readers mark a site preferred → more Top Stories + "preferred" badge in AIO/AI Mode; add button or deep link `google.com/preferences/source?q=<domain>`; domains/subdomains only, not subfolders | MISSING | → ai-search.md §4 or content distribution |
| 7 | Answer-gathering order: connector → API keys → manual; cap API calls (default 30) and ask before raising | IN | measure.md API gate |
| 8 | Brand mention matching: whole words; capitalised brand names match only capitalised (avoid "buffer of time") | MISSING | → measure.md §4 round (tally rule) |
| 9 | Empty answer = "no AI answer shown" only for AIO/AI Mode/Copilot; a failed row for chat engines | MISSING | → measure.md §4 (denominator rule) |
| 10 | Entity consistency is "the single highest-leverage AEO investment" | REJECTED | unsourced ranking of levers; baseline already treats consistency as precondition (ai-search §4) |
| 11 | "AI citations stickier than rankings; expect 3-6 months" | REJECTED | unsourced timeline; SKILL.md no-guarantees rule |
| 12 | "AI platforms detect and demote tricks faster than search" | REJECTED | unsourced claim (the white-hat rule itself is IN) |
| 13 | Re-test 2-4 weeks after publishing | IN | measure.md §4 (re-check in 2-4 weeks) |
| 14 | Agentic commerce: feed first, checkout partner-gated | IN | verticals.md §3 Merchant Center / agent readiness |
| 15 | Common-word brands: qualifiers, co-occurrence, disambiguatingDescription | IN | ai-search.md §4 layer 5 |
| 16 | Parent/sub-brand: separate entities, parent-child in schema (`parentOrganization`/`subOrganization`) | MISSING | → ai-search.md §4 |
| 17 | YMYL: expert authors, primary sources, review disclosure | IN | technical-seo.md C3; content.md §3 |
| 18 | Re-run priority prompts after a major model/retrieval change | MISSING | → measure.md §4 (merged with cadence row) |
| 19 | EU AI Act Art. 50 disclosure for AI content | OFF-TOPIC-row | compliance, not search (skip) |

## skills/aeo-geo/ai-visibility-audit.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 15-25 queries in 4 categories (recommendation, comparison, informational, problem-solving), 4-6 each, ≥3 where brand should appear | IN | measure.md §4 prompt library (layers + Brand/Category); taxonomy differs but covers it |
| 2 | Record date, model, mention type, exact text, position, competitors, cited URL, accuracy | IN | measure.md §4 round columns |
| 3 | Run ChatGPT 2-3 times per query | IN | measure.md §4 (3 runs) |
| 4 | Not every query triggers AIO: log which do | MISSING | merged with aeo-geo #9 → measure.md §4 |
| 5 | Capture full AI Mode thread; citations change across follow-up turns | MISSING | → measure.md §4 |
| 6 | Per-query score 5 Cited / 4 Recommended / 3 Referenced / 2 Mentioned / 0 Absent / −2 Misrepresented; Visibility Score = sum ÷ max ×100; bands 80/60/40/20 | REJECTED | arbitrary weights; baseline reports counts per status (measure.md §4), which is more honest |
| 7 | Rescale old 5-platform baselines ×1.2 | REJECTED | invalid normalisation; rerun instead (baseline: never edit prompts mid-series) |
| 8 | First-mention rate per brand | IN | measure.md §4 Position "first named" |
| 9 | Cadence: top-5 prompts weekly, full set monthly, expanded quarterly, within 48 h of a major model update | MISSING | → measure.md §4 |

## skills/aeo-geo/citation-optimization.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Definitive statement + source pattern | IN | ai-search.md §3 self-contained (subject+number+date+source) |
| 2 | Data-first section openers | IN | ai-search.md §3 evidence density; quotable_check.py |
| 3 | Definition format "X is…" + 3-5 traits | IN | ai-search.md §2 snippet formats |
| 4 | Comparison tables, numbered steps | IN | ai-search.md §2 |
| 5 | Paragraphs 2-4 sentences; front-load key info; no hedges; recency "as of"; attribute primary | IN | content.md §2; ai-search.md §3 |
| 6 | FAQ rich results gov/health only since Aug 2023; HowTo ended Sep 2023 | IN | technical-seo.md §5 |
| 7 | Article schema with `datePublished` "YYYY-MM-DD" | REJECTED | baseline rule (ISO 8601 with time zone) is stricter/better |
| 8 | Definitive guides 3,000+ words | REJECTED | word-count target; Google has no preferred length |
| 9 | Example stats (FirstPageSage CAC, Litmus $36 ROI) | REJECTED | unverified example data |
| 10 | Earn Wikipedia references, never edit your own article | MISSING | → ai-search.md §4 layer 4 (COI rule) |
| 11 | Secure .edu/.gov backlinks | REJECTED | Google: TLD gives no special link value; not a tactic |
| 12 | Republish → wait 2-4 weeks → re-test → compare to baseline | IN | measure.md §4 |

## skills/aeo-geo/entity-consistency.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Fact grid (name, founding, founders/CEO, HQ, category, employee range, products, URL, socials) × sources | IN | ai-search.md §4 layer 1, off-site matrix |
| 2 | Mark each cell Correct / Incorrect / Missing / Outdated; outdated leadership counts | MISSING | → ai-search.md §4 off-site matrix (add `outdated`) |
| 3 | Name variants (Inc/Corp) = critical mismatch | IN | ai-search.md §4 ("missing Ltd" = mismatch) |
| 4 | Claim the Knowledge Panel ("Claim this knowledge panel") and suggest edits | MISSING | → ai-search.md §4 layer 4; source says "via Search Console" which is imprecise; Google's KP help uses Google-account verification |
| 5 | KG weights: Wikipedia/Wikidata "highest" | REJECTED | unsourced weighting |
| 6 | Wikidata item: P31 instance of, P856 website, P571 inception, P112 founded by, P159 HQ, P452 industry, social IDs (P2002 X, P4264 LinkedIn company); a reference on every claim; P1889 "different from" for name collisions | MISSING | → ai-search.md §4 layer 4/5 |
| 7 | Disclose COI when editing own Wikidata item; use talk page for disputes | MISSING | merged with citation-optimization #10 |
| 8 | Monitoring: KP weekly screenshot, "What is [Brand]?" spot-check in AIO + AI Mode weekly, Wikidata monthly, full consistency scan quarterly, Wikipedia watchlist | MISSING | → ai-search.md §4 (cadence line) |

## skills/aeo-geo/llm-content-strategy.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 3-5 core topics × 10-20 subtopics, audit coverage + AI citation status | IN | keywords.md §5 topical map + A7 fan-out |
| 2 | Authority score per topic (depth 20, freshness 15, data 20, author 15, links 15, schema 10, AI rate 5) | REJECTED | arbitrary weights; uses word count and schema as citation levers |
| 3 | Gap types coverage/depth/freshness/authority/structure/entity | IN | competitors-authority.md §3 gap types + AI gap model |
| 4 | Impact × effort quadrant | IN | competitors-authority.md §4 |
| 5 | Definitional / comparison / how-to / stats templates | IN | ai-search.md §2; content.md §1, §4 |
| 6 | How-to template: Prerequisites section before steps | MISSING | → content.md §1 default skeleton (minor) |
| 7 | 90-day plan (baseline, entity, Wikidata, gap pages; original research; re-test) | IN | report.md §4 30-60-90 |

## skills/agent-readiness-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Search, user-fetch bots must be allowed; training bots = owner policy | IN | ai-search.md §1 table |
| 2 | `OAI-AdsBot` (validates pages submitted as ChatGPT ads): must be allowed if the brand runs ChatGPT Ads | MISSING | → ai-search.md §1 table |
| 3 | `Google-Agent` (Google-hosted agents acting on a user's request; user-triggered, generally ignores robots.txt; Web Bot Auth identity `agent.bot.goog` in testing) | MISSING | → ai-search.md §1 table |
| 4 | `Google-GeminiNotebook` replaces `Google-NotebookLM` (old token supported until Aug 2026): rules naming the old token reach nothing | MISSING | → ai-search.md §1 table |
| 5 | Google's user-triggered fetchers generally ignore robots.txt (like Perplexity-User) | MISSING | merged into rows 3-4 |
| 6 | PerplexityBot not used for training; Anthropic honours robots.txt for all 3 bots; Applebot-Extended never crawls | IN | ai-search.md §1 table |
| 7 | robots.txt 4xx = allow-all, 5xx/unreachable = disallow-all (RFC 9309) | IN | technical-seo.md T4 |
| 8 | Merge every group naming the token; longest match wins; Allow wins ties; `*` and `$` wildcards | IN | ai-search.md §1 RFC 9309 gotchas (merge of repeated groups not stated → minor) |
| 9 | Test the paths that matter (`/products/`), not only `/`; report allowed / partially_blocked / blocked | MISSING | → ai-search.md §1 (G1 how) |
| 10 | Capture server HTML with `curl -L URL > page.html`; a browser "Save as" saves the post-JS DOM | MISSING | → technical-seo.md T11 note |
| 11 | No-JS fail: visible text < ~250 chars, an app-shell root (`#root`, `#__next`, `#app`, `#__nuxt`, `#___gatsby`) holding little text, or a must-have phrase (product name, price) absent from server HTML | MISSING | → ai-search.md G2 (method); baseline has 150-word floor only |
| 12 | Product without `offers` = warn (merchant listings need name, image, offers); no Organization anywhere = warn | IN | verticals.md §3 agent readiness; technical-seo S2 |
| 13 | Accessibility basics for browser agents: html lang, img alt, labelled inputs, named buttons | IN | verticals.md §3 agent readiness (accessible names), O5, O10 |
| 14 | Merchant feed required attributes: id, title, description, link, image_link, availability, price; availability ∈ in_stock/out_of_stock/preorder/backorder; price "15.00 USD" form | MISSING | → verticals.md §3 Merchant Center |
| 15 | `native_commerce(checkout_eligibility)` TRUE/FALSE (default FALSE): only TRUE listings show "Buy" for checkout on Google (UCP; select merchants; US/CA/AU); return policy + support contact are account-level manual checks | MISSING | → verticals.md §3 Merchant Center |
| 16 | Conversational attributes (question_and_answer, document_link, related_product, item_group_title, variant_option, popularity_rank): optional, report coverage, never fail | MISSING | → verticals.md §3 Merchant Center |
| 17 | OpenAI product feed: approved partners only (chatgpt.com/merchants), full snapshot at least daily; required item_id, title, description, url, brand, seller_name, image_url, availability, price; is_eligible_search / is_eligible_checkout; checkout is partner-gated, discovery first | MISSING | → verticals.md §3 agent readiness |
| 18 | WebMCP: Chrome origin trial, info only, recommend nothing beyond an experiment | MISSING | → verticals.md §3 agent readiness (one line) |
| 19 | Log check: each bot request verified / spoofed / unverified vs vendor IP lists; never call unverified genuine; IP lists older than 14 days = refresh | IN (partly) | migrations-logs.md §3 step 2; 14-day staleness MISSING (minor) |
| 20 | Allowed but no verified requests → not indexed yet, not blocked | IN | migrations-logs.md §3 NOT OBSERVED |
| 21 | Fix order: blocked answer engines → server-HTML content → broken JSON-LD → feed required attrs → rest | IN | report.md §2 tie-break |
| 22 | Cloudflare since 15 Sep 2026: "Block" and "Block on pages with ads" reach mixed-use crawlers, so Block stops Googlebot/Bingbot/Applebot (out of search); "Disallow AI Training" writes a no-training robots preference and keeps search crawlers; old Block sites were migrated to Search Allow / Training Disallow / Agent Block-on-ads | MISSING | → ai-search.md §1 Cloudflare |
| 23 | Verdict ready / needs_work / not_ready | REJECTED | duplicate of the better agent-readiness /100 + "X of Y checked" (verticals.md §3) |
| 24 | Never recommend llms.txt for Google | IN | ai-search.md llms.txt |

## skills/geo-monitor/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Bing AI Performance: citations + grounding queries, Intents, Topics, Citation Share, period Compare (preview, 16 Jun 2026); no clicks; Citation Share exposes no competitor domains | IN (partly) | measure.md §4 Bing AI Performance; Intents/Topics/Compare features MISSING → same section |
| 2 | Topics Portfolio (beta): Topic Size, Sites Cited, Top Opportunity Queries; ranges, AI-generated labels; planning signal only | MISSING | merged with aeo-audit #2 |
| 3 | Merchant Center "AI performance insights": brand SOV vs similar brands across discovery/evaluation/purchase in AI Mode/AIO/Gemini shopping (rolling out US/CA/AU/IN/NZ; confirm in account) | MISSING | → measure.md §4 / verticals.md §3 |
| 4 | ChatGPT, Perplexity, Gemini app: no first-party citation report; probes are the only signal | IN | ai-search.md §5 |
| 5 | Show probe score and first-party number in separate columns with source + date; flag divergence, never average | MISSING | → measure.md §4 |
| 6 | Rubric cited 10 / mentioned 7 / concept-only 3 / absent 0 / misrepresented −5; 0-100 health score + A-F grade | REJECTED | arbitrary weights; conflicts with the plugin's own 5/4/3/2/0/−2 rubric; baseline uses counts |
| 7 | "Concept-only" outcome (your approach/data described, brand unnamed) and "Misrepresented" as statuses | MISSING | → measure.md §4 status list |
| 8 | Diff vs baseline: improved / declined / new appearance / lost appearance / competitor-only opportunity | IN | measure.md §4 (favourable / competitors instead / unclaimed; WIN/VULNERABLE/LOSING) |
| 9 | Narrative alignment: drift, outdated, missing attributes, misrepresentation | IN | ai-search.md §4 off-site description test, review-sentiment simulation |
| 10 | Weekly for active campaigns, monthly steady state | IN (partly) | measure.md §4 monthly; weekly merged into cadence MISSING |

## skills/gsc-ai-performance/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | GSC generative-AI report: impressions only, no queries, clicks or API | IN | ai-search.md §5 |
| 2 | Dimensions: Pages, Countries, Dates, Devices; search-type filter text / multimodal; covers AIO, AI Mode and Discover generative features; backfilled from 18 May 2026; worldwide since 31 Aug 2026 | MISSING | → measure.md §3 or ai-search.md §5 |
| 3 | Multimodal impressions (Lens, Circle to Search, image uploads) counted from Sep 2026: a measurement break; exclude the multimodal filter before calling a MoM rise growth | MISSING | → measure.md §1 reporting artefacts |
| 4 | Report missing = too few AI-feature impressions, or site excluded via the generative AI control | MISSING | → ai-search.md §5 |
| 5 | GA4 AI Assistant channel (medium = ai-assistant) excludes AIO/AI Mode, which land in Organic Search; no documented way to split them | IN | ai-search.md §5 |
| 6 | Reconcile: GSC AI impressions ≫ probe hits → prompt set too narrow; probes find brand but few impressions → low-demand topics, shift effort | MISSING | → measure.md §4 |
| 7 | "Pages cited per query group" metric | REJECTED | contradicts the same file's (correct) "no Queries dimension" |
| 8 | Opt out when YMYL E-E-A-T not yet audited / reputation management active | REJECTED | weak, fear-based; keep the evidence rule (opt out only where AI substitutes for a paid product, record before/after) |
| 9 | "An AIO impression means the page was used as a grounding source, a stricter bar" | REJECTED | unsourced interpretation of Google's impression counting |
| 10 | Monthly dated CSV export archive | IN | measure.md §3 (GBP log monthly) / report.md cadence |
| 11 | Google: "No third-party tool has access to our internal ranking or AI systems" | IN | ai-search.md §5 never invent visibility (quote optional) |

## skills/share-of-voice/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Organic SOV = Σ(volume × CTR weight of position) per entity ÷ total pool over the tracked set; weights 1=100, 2≈65, 3≈45, 4≈30, 5≈22 … 10≈10, page 2 = 0 | MISSING | → measure.md §5 Eligible gauge (label curve a heuristic; prefer the site's own GSC CTR by position) |
| 2 | Paid SOV from auction insights; Meta ad data | OFF-TOPIC-row | paid media |
| 3 | Social SOV volume share; sentiment weights 1.5 / 1.0 / 0.5 | OFF-TOPIC-row | social |
| 4 | AI SOV weighted by engine market share | REJECTED | baseline: per assistant, never blended |
| 5 | Overall SOV weights organic 35 / paid 25 / social 25 / AI 15 | REJECTED | arbitrary composite |
| 6 | Momentum flag: 2+ consecutive period gains by a competitor | MISSING | → measure.md §4 (trend rule; baseline only "holds across several rounds" for own brand) |
| 7 | "Could add an estimated 12 points of SOV" style forecasts | REJECTED | invented forecast |

## skills/share-of-voice/x-twitter-source-evidence.md
OFF-TOPIC (X/Twitter social-listening evidence packet).

## skills/context-engine/ai-visibility-metrics.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | A run = one answer from one engine to one prompt; failed request → `errors`; search page with no AI answer → `no_ai_answer`; neither enters any rate | MISSING (part) | measure.md §4 has "failed runs never enter the denominator"; no_ai_answer split MISSING |
| 2 | Mention rate = runs naming brand ÷ runs answered, per engine; with 0 answered report null, never 0% | MISSING | → measure.md §4 |
| 3 | Citation rate = runs whose cited sources include the brand's own domain (or subdomain) ÷ runs answered; read beside mention rate | MISSING | baseline merges both into "citation share" → split |
| 4 | Share of model per prompt per engine; confidence: n<10 low, 10-29 below target, ≥30 ok; aim 30-50 runs | MISSING | → measure.md §4 (baseline 3 runs gives no per-prompt confidence) |
| 5 | Share of AI voice = brand mentions ÷ (brand + each listed competitor's mentions), same runs; state the competitor list | MISSING | → measure.md §4 (aeo_gaps.py computes a per-engine share only) |
| 6 | Sentiment = pos/neu/neg counts over judged answers; "not judged" separate, never folded into neutral; name the judge | MISSING | → measure.md §4 |
| 7 | AI Visibility Score 0-100 (5/4/3/2/0/−2) | REJECTED | see ai-visibility-audit #6 |
| 8 | Never compare numbers computed with different definitions, engines or competitor lists; vendor "average share of model" = vendor study, labelled | IN (partly) | measure.md §4 never edit prompts mid-series; report.md benchmarks rule; competitor-list clause MISSING (merged row 5) |

## skills/context-engine/geo-execution-guide.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Query matrix: informational / navigational / transactional / comparison / problem-solution | IN | measure.md §4; keywords.md §3 |
| 2 | Probe Claude/Gemini with web search on and off; record which | IN | measure.md §4 ("whether it searched the web") |
| 3 | AIO test logged-out / incognito | IN | measure.md §4 freeze setup |
| 4 | Meta AI as a probe engine | REJECTED | no stable cited-source surface to measure; optional at most |
| 5 | Rubric 10/8/7/5/3/0/−5; platform weights by traffic; bands 8/5/2/0 | REJECTED | third conflicting rubric; averaging across engines |
| 6 | Competitive GEO score = yours ÷ (yours + competitors) | IN | measure.md §4 share (count-based) |
| 7 | ChatGPT favours DA 70+ domains, Wikipedia, Reddit | REJECTED | DA is not a search metric; unsourced |
| 8 | Perplexity heavily favours top-10 results | REJECTED | unsourced as a rule (directional at most) |
| 9 | Bing "aggressive" on schema; social signals count more | REJECTED | unsourced |
| 10 | Gemini: FAQ schema "feeds directly into Knowledge Graph" | REJECTED | unsourced; FAQ rich results gone |
| 11 | Claim KP: "Claim this knowledge panel", verify via an official profile (Search Console, YouTube, etc.), then suggest edits | MISSING | merged with entity-consistency #4 |
| 12 | Wikidata extra properties P169 (CEO), P1056 (product/service); P553/P554 for socials | MISSING (P169, P1056) / REJECTED (P553/P554) | P553/P554 are the old generic pattern; use platform-specific IDs (P2002, P4264) |
| 13 | "Wikidata feeds KG, Alexa, Siri, AI training: high leverage" | REJECTED | unsourced impact claim |
| 14 | Wikipedia: never create/edit own page; request via Articles for Creation / Requested articles; notability needs significant coverage in multiple reliable independent sources; paid editors must disclose | MISSING | merged with citation-optimization #10 |
| 15 | Directory audit incl. data aggregators (Data Axle, Foursquare, Localeze); http vs https URL mismatches; GBP > Apple > Bing > Yelp | IN (order) / MISSING (aggregators, URL scheme) | verticals.md §4 citations; likely duplicate of local-SEO fork |
| 16 | Definitive 3,000+ word guides, quarterly update | REJECTED | word-count target |
| 17 | Publish on Medium "high DA" | REJECTED | DA myth; parasite-content risk |
| 18 | Weekly: brand + top 5 product + top 3 comparison prompts on ChatGPT, Perplexity, AI Mode, AIO; flag new misrepresentations | MISSING | merged into cadence row |
| 19 | Monthly 50-200 queries | REJECTED | conflicts with baseline's smaller, repeated set; more prompts ≠ better without repeats |
| 20 | Narrative flags: outdated / inaccurate / negative framing / missing key info | MISSING (part) | merged with entity-consistency #2 |
| 21 | Correction timelines (1-2 weeks, 2-4 weeks, 1-3 months) | REJECTED | unsourced; baseline re-check at 2-4 weeks without promise |
| 22 | Negative framing: "publish positive content at scale, overwhelm" | REJECTED | scaled-content risk; fix sources instead |
| 23 | Dark funnel proxies: branded search, HDYHAU field, correlate with 2-4 week lag (directional) | IN | measure.md §5; ai-search.md §5 self-reported |

## scripts/agent-readiness-audit.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | RFC 9309 parser: merges all groups naming a token, falls back to `*`, longest match, Allow wins ties, `*`/`$` | MISSING (as code) | baseline check_indexable uses stdlib first-match parser (ponytail-noted); port ~60 lines |
| 2 | Required roles = search, user, ads; fail if blocked on any tested path | MISSING | merged with SKILL rows 2, 9 |
| 3 | Retired-token warning (Google-NotebookLM) | MISSING | merged |
| 4 | `--min-text 250` chars; SPA root ids root/app/__next/__nuxt/___gatsby/svelte | MISSING | merged with SKILL #11 |
| 5 | Feed: required attrs, availability enum, price regex `NUMBER CUR`, native_commerce TRUE/FALSE, conversational coverage %; ACP required fields | MISSING | merged with SKILL #14-17 |

## scripts/geo-tracker.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | RESULT_SCORES cited 10 / mentioned 7 / concept-only 3 / absent 0 / misrepresented −5; averages across platforms | REJECTED | arbitrary; averages engines (contradicts its own "never average" rule) |
| 2 | Trend = mean of second half vs first half of all scores, ±1 point | REJECTED | mixes engines and prompts; baseline "trend only across several rounds" is better |
| 3 | Entity status present / absent / inconsistent / outdated | MISSING | merged with entity-consistency #2 |

## scripts/ai-visibility-checker.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Whole-word brand match; capitalised names match only capitalised words; lowercase names any case | MISSING | merged with aeo-geo #8 |
| 2 | Brand cited = a cited URL on the brand domain or a subdomain; unwrap Google `google.com/url?url=` and `/goto?url=` redirects first | MISSING | → measure.md §4 |
| 3 | First-mention rate = runs naming brand before every listed competitor ÷ runs naming brand | MISSING | → measure.md §4 (baseline has "first named" position, no rate) |
| 4 | Empty answer = no_ai_answer only for Google AI Mode / AIO / Bing Copilot; error for chat engines | MISSING | merged |
| 5 | `--max-calls 30` planned before sending; ask before raising | IN | measure.md API gate |
| 6 | Record per row whether the answer came from live web search or model memory | IN | measure.md §4 |
| 7 | Manual SCORING_TEMPLATE (mentioned 1, recommended 3, first 5, detailed 4, negative −2) | REJECTED | 4th conflicting rubric |
| 8 | Query templates (recommendation, comparison, informational, problem-solving) | IN | measure.md §4 mirror prompts + layers |

## scripts/gsc-ai-performance.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Parse GSC AI export: impressions, pages, country, device, date aliases; totals and mixes | IN (method) | trivial CSV summing; gsc_tools.py pattern covers it; not worth a script |
| 2 | Search Analytics API searchType has web/image/video/news/discover, no AI value; recheck later | IN | ai-search.md §5 "no API" |

## skills/keyword-research/SKILL.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Volume/KD only from a connected tool; never fabricate; record provider + pull date | IN | keywords.md Rules; SKILL.md Guardrails "never invent data" |
| 2 | Providers disagree 20-50% on volume for the same keyword: report ranges, not point estimates | MISSING | → keywords.md §2 note |
| 3 | KD is a heuristic; a niche-authority site can beat KD-70 against generalists | IN | keywords.md §2 difficulty yes-count + winnability (KD is third-party) |
| 4 | Four intent buckets with modifiers (how/what; brand; best/review/vs; buy/pricing/demo/trial) | IN | keywords.md §3 |
| 5 | Map each cluster to a content format by intent + SERP features | IN | keywords.md §3 page type; C1 |
| 6 | Competitor keyword gap from competitor ranking keywords | IN | competitors-authority.md §3 |
| 7 | Long-tail + PAA question variants as low-difficulty entry points | IN | keywords.md §1 |
| 8 | Note which SERP features each primary keyword shows and which are attainable | MISSING | → keywords.md §2 (SERP-feature column) |
| 9 | Flag seasonal/trending keywords for time-sensitive scheduling | IN | keywords.md §2 Durability (Trends 12 m / 5 y) |
| 10 | Check the query the user actually typed in GSC, not the tracked seed (AI rewrites queries) | IN | measure.md §2 (GSC query data); keywords.md §1 |
| 11 | Hand off to clustering once ≥20 raw keywords | REJECTED | arbitrary count; baseline clusters any set by SERP overlap |
| 12 | Don't re-research the same set quarterly unless business/market/competition changed | REJECTED | conflicts with keywords.md §5 "review the map quarterly"; opinion |
| 13 | "Buy X" at 200/mo beats "what is X" at 5,000/mo for commercial brands | IN | keywords.md §2 Business potential 0-3 |

## skills/keyword-cluster/SKILL.md + scripts/keyword_cluster.py (+ deprecated keyword-clusterer.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | SERP-overlap clustering: Jaccard of top-10 URL sets ≥0.4 (≈6+ shared URLs) merges keywords; lexical token Jaccard 0.3 only as fallback, labelled lower confidence | IN | keywords.md §4 SERP-overlap table (shared-URL counts) |
| 2 | Pillar = highest-volume, shortest keyword in cluster; up to 12 spokes | IN | keywords.md §5 hub/spoke (2-4 spokes per cluster) |
| 3 | priority = 0.40·log-volume + 0.30·(1−KD/100) + 0.30·commercial-term share | REJECTED | arbitrary weights; keyword_score.py TP×BP formula is the better documented method |
| 4 | Gate: ≥80% of seeds land in a cluster, else lower overlap or expand seeds | MISSING | → keywords.md §4 (coverage check) |
| 5 | Gate: two cluster pillars with ≥60% token overlap and the same intent = cannibalisation warning before writing | MISSING | → keywords.md §4 |
| 6 | Gate: >50% single-keyword (pillar-only) clusters = threshold too strict; re-run at lower overlap | MISSING | → keywords.md §4 (merge with #4) |
| 7 | Gate: ≥2 anchor-text variants per cluster to avoid exact-match anchor repetition internally | REJECTED | conflicts with technical-seo.md O6 "one anchor phrase → one page"; Google has no internal-anchor over-optimisation rule |
| 8 | Don't cluster raw GSC query dumps without filtering (thousands of variants collapse into one mega-cluster) | MISSING | → keywords.md §4 |
| 9 | Budget guard: >500 credits of SERP pulls → ask first | IN | measure.md API gate; SKILL.md "Ask before paid calls" |
| 10 | Build order: top 10% priority Q1, next 30% Q2, rest backlog | REJECTED | arbitrary cadence; keywords.md §6 money-pages-first ordering is better |
| 11 | Intent by regex: question word first → informational; commercial terms → commercial; login/checkout → transactional | IN | keywords.md §3 modifiers (live SERP is ground truth) |
| 12 | keyword-clusterer.py word-overlap 0.25 clustering | REJECTED | deprecated by its own author; lexical only |

## skills/content-brief/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Brief fields: primary/secondary keywords, questions, angle vs top results, H2/H3 outline, title/meta/slug/links/schema, success metric | IN | content.md §1 brief fields; keywords.md §5 brief |
| 2 | Keyword placement in title, intro, ≥2 H2s, conclusion, meta; no density target | IN | content.md §2 six spots (baseline says ≥1 H2) |
| 3 | Word-count target per section | REJECTED | page-quality.md §2: writing to a word count is a failure; keywords.md gives "word range as a guide" only |
| 4 | AI-image model picks (Nano Banana Pro, Gemini Omni), C2PA signing, EU AI Act Art. 50 disclosure | OFF-TOPIC (rows) | not search; legal/creative tooling |
| 5 | Name a human editor for YMYL pieces | IN | content.md §2 People (real author, Reviewed by) |

## skills/content-decay-scan/SKILL.md + creative-fatigue-predictor.py decay_scan/priority_refresh
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Default decay flags: −15% traffic over 3 months, −10 positions on primary keyword, 18+ months since update, −20% conversion rate | REJECTED | arbitrary; measure.md §2 decay severity (20/40/60% with ≥20 prior clicks, equal periods, YoY for seasonality) is better |
| 2 | Script decay score: MoM traffic drop >30% +30, >10% +15; >50% vs 6 mo +25; each KW −3+ positions +10 (max 25); not updated >12 mo +20, >6 mo +10; ≥60 rewrite, ≥40 major refresh, ≥20 minor, ≥10 consolidate | REJECTED | month-over-month ignores seasonality; "consolidate" at the lowest score is illogical; age alone is not decay (C6) |
| 3 | Rank refreshes by recoverable value = (peak − current clicks) × conversion rate × value per conversion, when conversion data exists | MISSING | → measure.md §2 "Treat each page once" (extends "rank by recoverable clicks") |
| 4 | Priority tiers Critical top 10% / High next 20% / Medium next 30% / Monitor rest | REJECTED | arbitrary percentile cut |
| 5 | Refresh recovers 60-80% of lost traffic in 2-4 months | REJECTED | source itself labels it illustrative; SKILL.md: never promise timelines |
| 6 | Seasonal swings, core updates and SERP-feature changes look like decay; cross-check first | IN | measure.md §2 Diagnose decay |
| 7 | Some content should decay (one-off events, dated news): refresh only lasting intent | MISSING | → measure.md §2 (LEAVE criterion) |
| 8 | Refresh > delete; a decayed page with backlinks beats a 404 + redirect | IN | measure.md §2 "Never prune first" |
| 9 | Don't start refreshes inside a core-update rollout; wait for completion + 7-14 days so the lift is attributable | MISSING | → measure.md §2 core-update block |
| 10 | Lost AI citations → entity/schema/author consistency refresh, not a traditional content refresh | IN | ai-search.md §4 (entity layers); measure.md §4 next action "wrong facts → fix entity sources" |

## skills/rank-monitor/SKILL.md + serp-snapshot-format.md + scripts/serp-snapshot.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | GSC gives position/impressions/clicks/CTR but no per-query SERP-feature layout or AI Overview citation list | IN | ai-search.md §5 Search Console note |
| 2 | Alert classes: minor 3-5 positions, major 5-10, critical >10 or page 1 → page 2 | IN | measure.md §2 rank classes (BIG SLIP −3 or left top 10) |
| 3 | Lost owned featured snippet or lost AIO citation = at least "major" | MISSING | → measure.md §2 rank classes |
| 4 | SERP-feature matrix per query: AIO present + brand cited, featured-snippet owner domain, PAA present, Knowledge Panel, Local Pack, image/video, shopping/sitelinks; diff against last snapshot | MISSING | → measure.md §3 |
| 5 | Empty feature field = not reported, which is different from false; a snapshot's counts never extend to queries it didn't include | MISSING | → measure.md §3 (merge with #4) |
| 6 | Featured snippet formats: paragraph 40-60 words, list 5-8 items, or table | IN | ai-search.md §2 (40-60 words, lists, tables); 5-8 items is a hint only |
| 7 | Position deltas noisier than click/impression deltas (8↔12 bounces) | IN | measure.md §2 "judge on clicks" |
| 8 | GSC lag ~3 days | IN | measure.md §1 |
| 9 | Track 50-150 high-value keywords, not 2,000 | MISSING | → measure.md §2 rank tracking (hint) |
| 10 | Daily for head/campaign terms, weekly for long tail | REJECTED | GSC data lags 2-3 days; daily rank checks add noise not signal; no source |

## skills/serp-tracker/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Deprecated pointer to rank-monitor --features; AIO = binary presence/citation only | IN | duplicate of rank-monitor rows |

## skills/seo-audit/SKILL.md + dimension-checklists.md + evals/evals.json
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Name an algorithm update only if status.search.google.com lists it; blogs reported a "September 2026 core update" that the dashboard does not list | MISSING | → measure.md §2 core-update block |
| 2 | Dated update list: Nov 2026 core (10 Nov, 13 d 20 h), Dec 2026 core (from 24 Nov, rolling on 1 Dec), Sep 2026 spam (24 Sep), Aug 2026 spam, May 2026 core | REJECTED | date-sensitive list goes stale; keep the rule (#1), not the list |
| 3 | No reactive changes during a rollout; wait for "complete" + 7-14 days | IN | measure.md §2 (wait ≥1 week after rollout) |
| 4 | Diagnose scope first: sitewide vs one section vs one template, segmented by page group | IN | measure.md §2 "look for patterns first (folder, intent…)" |
| 5 | Spam update hit → check affected pages against spam policies (scaled content abuse, site reputation abuse, expired-domain abuse) before anything else; core update → quality/E-E-A-T, not rumoured signals | MISSING | → measure.md §2 core-update block |
| 6 | Site reputation abuse enforcement differs at the EEA border since 30 Aug 2026 (outside: manual action demotes; inside: section separated and ranks on its own) | MISSING | → competitors-authority.md §5 Rejected tactics note [VERIFY on Search Central blog] |
| 7 | Every recommendation has metric + direction + check-by date | IN | report.md §4 roadmap rule |
| 8 | Gate: ≥90% of sitemap URLs crawled, else input incomplete | MISSING | → SKILL.md Phase 1 crawl scope (full audits) |
| 9 | Sites >10k pages: audit one representative URL per template | IN | SKILL.md Phase 1 (one page per template) |
| 10 | Title 50-60 chars incl. keyword; meta 150-160 with CTA | IN | O1/O2 (as hints; baseline 120-160) |
| 11 | "One H1" | REJECTED | O3: multiple H1s are fine (Google Search Central) |
| 12 | Schema opportunities incl. FAQ, HowTo | REJECTED | HowTo removed 2023; FAQ limited (technical-seo.md §5) |
| 13 | Toxic links to disavow | REJECTED | Google: disavow only for a manual action or links you built; B4 covers link schemes |
| 14 | "Domain authority signals" as a dimension | REJECTED | DA/DR not Google metrics (competitors-authority.md §1) |
| 15 | E-E-A-T scoring is judgement (~1 point disagreement); calibrate to YMYL | IN | page-quality.md; C3 YMYL severity |
| 16 | Quick wins = <2 h with immediate impact; strategic = this quarter | IN | report.md §2 effort labels / quadrants |
| 17 | Parallel dispatch of independent dimensions; prioritisation sequential | OFF-TOPIC (row) | agent orchestration |

## skills/seo-drift/SKILL.md + scripts/seo_drift.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Both snapshots from the same source; same filters | IN | measure.md §1 hygiene |
| 2 | Windows must not overlap | IN | measure.md §1 equal periods (implicit); gsc_tools compare |
| 3 | Each input ≥50 rows or drift is noise | MISSING | → measure.md §2 compare (minimum sample) |
| 4 | Duplicate join keys in one export → dedupe before comparing | MISSING | → measure.md §1 hygiene |
| 5 | Classes growth / decline / reshuffle (impressions up + position worse) / stable (<5% noise; 10% for YMYL) / new / lost | IN | measure.md §2 rank classes + "position down + impressions up = visibility widened" |
| 6 | Distribution triggers: >40% decline = update/competitor, >20% reshuffle = intent shift, >30% growth, >15% new | REJECTED | arbitrary, unsourced thresholds |
| 7 | Core-update triage twice: pre vs day-after-complete and pre vs +14 days; the +14-day view decides | MISSING | → measure.md §2 core-update block (merge with wait rule) |
| 8 | GSC AI report (impressions only) → impressions-only drift, never CTR | IN | ai-search.md §5 |
| 9 | Lost AI Mode impressions = leading indicator of organic decline | REJECTED | unsourced causal claim |
| 10 | Position inverted (lower = better) when ranking gains | IN | gsc_tools.py compare |

## skills/seo-implement/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Show before/after diff; proceed only on explicit "yes"; never auto-retry a failed write | IN | SKILL.md Conduct; migrations-logs.md §4 |
| 2 | Snapshot pre-change values (title, meta, schema, canonical, redirects) as rollback data; read values back after deploy and diff against the approved spec; test redirect status + destination | MISSING | → migrations-logs.md §4 |
| 3 | WordPress fields: Yoast `_yoast_wpseo_title` / `_yoast_wpseo_metadesc`, or RankMath / AIOSEO equivalents; Webflow page SEO settings | MISSING | → migrations-logs.md §4 (low value; one line) |
| 4 | Risk high for >5 pages, any redirect or canonical change | IN | report.md §2 Destructive advice / Risk |
| 5 | Offer 302 redirects as an option | REJECTED | T5/migrations: permanent moves are 301/308 |
| 6 | "Request indexing" via Search Console | IN | measure.md API gate (URL Inspection, not Indexing API) |
| 7 | Schema auto-generation incl. FAQ, HowTo | REJECTED | technical-seo.md §5 |

## skills/seo-plan/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Specialist outputs older than 30 days are stale; ask before re-running paid pulls | IN | measure.md API gate |
| 2 | Weakest pillar becomes the quarter's lead theme; if the same pillar leads two quarters, escalate or recalibrate | MISSING | → report.md §2 |
| 3 | CWV targets LCP <2.5 s, INP <200 ms, CLS <0.1 | IN | technical-seo.md §2 |
| 4 | 12-month phases: Foundation w1-4, Expansion w5-12, Scale w13-24, Authority m7-12 | IN | report.md §4 30-60-90 + keywords.md §6 (horizon differs, method same) |
| 5 | Publisher/media vertical: sections, topic hubs, author pages, editorial-standards page; Article/NewsArticle + Person + Organization schema; link strategy = original research and data exclusives | MISSING | → verticals.md (new §6 Publisher) |
| 6 | Local: Service + `areaServed` (GeoCircle for radius service areas) | MISSING | → technical-seo.md §5 Service line |
| 7 | Local schema "Review" | REJECTED | self-serving reviews ineligible (technical-seo.md §5) |
| 8 | SaaS schema FAQPage/HowTo | REJECTED | technical-seo.md §5 |
| 9 | KPI sheet: ≥3 lagging + ≥3 leading metrics, plus a recurring two-period re-compare (quarterly) | MISSING | → report.md §6 Monthly report |
| 10 | YMYL: treat E-E-A-T as its own pillar | IN | page-quality.md §2 YMYL weights; C3 |
| 11 | Agency template = B2B service | IN | verticals.md §1 |

## skills/programmatic-seo/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Scaled content abuse = many pages made mainly to rank, "no matter how it's created" | IN | content.md House rules; SKILL.md White-hat |
| 2 | Uniqueness % = words unique to the page ÷ total words, measured against every other page in the set (nav/footer excluded, template boilerplate included); <40% thin flag, <30% stop | MISSING | → content.md House rules (as heuristic) |
| 3 | Human review of a 5-10% sample before publishing | MISSING | → content.md House rules |
| 4 | Roll out in batches of 50-100; watch indexing 2-4 weeks before expanding; never 500+ at once | MISSING | → content.md House rules / keywords.md §6 #5 |
| 5 | Standalone value test: worth publishing if no sibling pages existed? | MISSING | → content.md House rules |
| 6 | Safe at scale: integrations with real setup docs, templates/tools, glossary with examples, data pages with per-record stats; risky: city-swap, "best X for [industry]" without industry value, "[competitor] alternative" without data | IN (partial) | keywords.md §6 #5 (no doorways); content.md house rules; add safe list with #2 |
| 7 | Duplicate data rows (>80% field overlap) = duplicate pages | MISSING | → content.md (merge with #2) |
| 8 | URLs <100 chars | REJECTED | O4: Google sets no length limit |
| 9 | Sitemap split at 50k, lastmod from data timestamp, exclude noindexed | IN | T8/T9 |
| 10 | 45% figure = Google's March 2024 core update estimate (less low-quality unoriginal content) | MISSING | → content.md House rules note (only if a stat is quoted) |
| 11 | Pages <300 words flag | IN | C7 |
| 12 | Site reputation abuse: programmatic content hosted on someone else's high-authority domain | IN | competitors-authority.md §5 Rejected tactics (parasite) |

## skills/page-seo-analysis/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Title 50-60 / meta 150-160 / H1 / keyword placement not density | IN | O1, O2, O3, content.md §2 |
| 2 | Deprecations: HowTo (Sep 2023), FAQ gov/health (Aug 2023), SpecialAnnouncement (Jul 2025) | IN | technical-seo.md §5 |
| 3 | EnergyConsumptionDetails replaced by Certification markup (April 2025) for merchant listings | MISSING | → technical-seo.md §5 Retired [VERIFY at developers.google.com/search/updates] |
| 4 | Score /80 across 8 dimensions ×10 | REJECTED | duplicate of score.py pillar model |
| 5 | LCP image fetchpriority, lazy-load, dimensions | IN | technical-seo.md §2 |

## skills/landing-page-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| — | Whole file: CRO (message match to ads/email, form friction, trust badges, industry CR benchmarks) | OFF-TOPIC | conversion, not search; overlapping bits (first screen, CTA, forms <5 fields, speed, mobile) are already IN verticals.md rules + O12 |

## skills/verify-claims/SKILL.md + scripts/claim-verifier.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Extract claim types: stats, rankings ("#1", "fastest"), awards/certifications, named citations, customer counts/SLAs, temporal ("as of", "latest") | IN (partial) | content.md §6 #1-2; awards/certifications not named → MISSING (one word) |
| 2 | CONTRADICTED status: the source shows a different value (script: numbers differ >50%) → correct to the source value | MISSING | → content.md §6 status table |
| 3 | Evidence older than 12 months → stale, refresh | IN | content.md §3 (12 months on fast topics), §6 stale cap 0.5 |
| 4 | Score = (verified×100 + partial×60) ÷ claims | REJECTED | duplicate; content.md §6 per-claim scores are finer |
| 5 | No evidence = list as unverified + offer an evidence template | IN | content.md §6 "Uncited claims are UNVERIFIED" |
| 6 | Fuzzy match ≥0.6 verified, ≥0.8 strong; ±10% number tolerance | REJECTED | string-similarity matching cannot verify a fact; content.md §6 requires an exact value fetched this session |

## scripts/content-scorer.py (called by page-seo-analysis, programmatic-seo)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Keyword density ideal 0.8-3% | REJECTED | myth (SKILL.md Accuracy); contradicts the source's own page-seo-analysis |
| 2 | Ideal word counts per content type | REJECTED | Google: no preferred word count |
| 3 | Keyword in first 100 words | IN | content.md §2 spot 2; O11 |
| 4 | Meta 120-160 chars | IN | O2 |
| 5 | Paragraphs >100 words flagged | IN | content.md §2 (2-3 sentence paragraphs) |
| 6 | Needs textstat + nltk | REJECTED (script) | not stdlib; draft_check.py already covers it |

## skills/context-engine/scoring-rubrics.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Content Quality SEO row: keyword in title, H1, first 100 words, meta; clusters, links, schema, intent | IN | content.md §2; O1-O6 |
| — | Rest of file (ads, email, social, PR, voice, multilingual scores) | OFF-TOPIC | not search |

