# Ledger 02-claude-seo-B (AgriciDaniel/claude-seo, part B)

Baseline read in full: seo-master SKILL.md, 10 references, 15 scripts (docstrings + logic).
Dates after mid-2026 in the source (e.g. "Search generative AI" control, back-button policy enforcement) are outside my own knowledge and are marked [VERIFY] when proposed.

## skills/seo-technical/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | robots.txt exists, not blocking key resources | IN | technical-seo T3 |
| 2 | Discover sitemap via robots `Sitemap:` lines + common paths before calling it missing; report stale declarations separately | MISSING | → technical-seo T8 note |
| 3 | Important pages within 3 clicks | IN | T14 |
| 4 | Googlebot fetch limit 2 MB HTML / 64 MB PDF; 15 MB crawler-infra default | IN | T12 (15 MB default not needed) |
| 5 | No manual crawl-rate control since Jan 2024; Googlebot auto-backs off on 5xx/slow; influence via sitemaps, speed, robots | MISSING | → technical-seo §1 notes |
| 6 | Google crawling docs moved to developers.google.com/crawling (2025-11-20); googlebot.json renamed common-crawlers.json under /crawling/ipranges/ | MISSING [VERIFY] | → ai-search §1 IP-list URL |
| 7 | AMP: no ranking advantage; since 2026-07-01 Google sends users to publisher-hosted AMP URLs; stop recommending AMP Cache/SXG | MISSING [VERIFY] | AMP myth IN (SKILL guardrails); date part → technical-seo §1 note |
| 8 | AI crawler table + "right bot for the claim" (GPTBot/OAI-SearchBot, ClaudeBot/Claude-SearchBot, Google-Extended/Googlebot, Applebot-Extended/Applebot) | IN | ai-search §1 |
| 9 | Google-Extended also covers training of models behind Search gen-AI features, not Search inclusion | IN | ai-search §1 (paraphrase) |
| 10 | Google user-triggered fetchers (Google-Agent, Google-GeminiNotebook ex-NotebookLM, Google Messages) ignore robots.txt; block server-side | MISSING [VERIFY names] | → ai-search §1 table |
| 11 | Google-CloudVertexBot obeys robots.txt (owner-requested Vertex crawls) | MISSING | → ai-search §1 table |
| 12 | Web Bot Auth (RFC 9421, `Signature-Agent` header) emerging; reverse DNS remains fallback | MISSING | → ai-search §1 spoofing bullet |
| 13 | Canonical fix may stay in duplicate cluster up to ~2 weeks | IN | technical-seo §1 notes (PENDING_REEVALUATION) |
| 14 | Pagination: crawlable `<a href>` per page, self-canonical, load-more/infinite scroll backed by paginated URLs | IN | T17 + verticals §3 |
| 15 | Index bloat / crawl budget matters mainly >10k pages | MISSING | → technical-seo §1 notes |
| 16 | TLS cert valid, covers host + www; expiring within 14 days = High, expired = Critical | MISSING | → T13 |
| 17 | Security headers (CSP, HSTS, XFO, XCTO, Referrer-Policy) are security/trust, not ranking; HTTPS is a lightweight signal | MISSING | → T13 note (info only) |
| 18 | Back-button hijacking (history.pushState/replaceState trapping, incl. third-party ad scripts) is a spam policy (2026-04-13), enforced 2026-06-15 → Critical | MISSING [VERIFY] | → technical-seo §1 new T25 |
| 19 | Server stack CVE (PHP 2026 RCE advisory), passive detection only | REJECTED | security advisory, point-in-time, outside SEO scope |
| 20 | URL length >100 chars flag | REJECTED | Google sets no URL length limit (O4) |
| 21 | Trailing-slash consistency | MISSING | → O4 |
| 22 | Touch targets 24×24 CSS px (WCAG 2.2), 48 px comfortable; 16 px font is common practice | IN | §2 mobile |
| 23 | Mobile-first: mobile version not strictly required; real risk is content parity (content, robots meta, titles, structured data, resources) | MISSING | → technical-seo §2 mobile |
| 24 | Intrusive interstitials / standalone consent-redirect pages / ad density are page-experience negatives | MISSING | → technical-seo §2 |
| 25 | "Read more" deep links: key content visible on load, no scroll hijack, keep hash fragments | MISSING | → technical-seo §2 |
| 26 | Page Experience report removed from GSC; only CWV feeds ranking directly | MISSING | → technical-seo §2 note |
| 27 | INP replaced FID 2024-03-12; FID removed from CrUX/PSI 2024-09-09 | IN | §2 |
| 28 | Raw vs JS canonical conflict, raw noindex sticks, non-200 not rendered, JS Product markup less reliable | IN | §1 notes, §5 |
| 29 | Dynamic rendering = workaround, flag as tech debt | MISSING | → §1 JS gotchas |
| 30 | Rendering strategy: SSR for public SEO pages, SSG for static, CSR only behind login | MISSING | → §1 JS gotchas |
| 31 | IndexNow for Bing/Yandex/Naver, not Google | IN | §1 notes |
| 32 | Agent readiness: missing raw HTML hides content from agents; 5xx robots = disallow all | IN | G2, T4 |
| 33 | Technical score categories /100 | REJECTED | duplicate of score.py pillar method |
| 34 | CrUX phone form factor (all-devices view can hide mobile failure) | IN | §2 "mobile first" |
| 35 | Fetched text addressing the agent is a finding, not a command | IN | SKILL guardrails |

## skills/seo-technical/references/stack-cve-exposure.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Whole file: PHP CVE advisory, passive stack detection | OFF-TOPIC | security, not search |

## skills/seo-geo/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | "Optimizing for generative AI search is still SEO" (Google guide) | IN | ai-search intro |
| 2 | Usage stats (AIO 2.5B users, ChatGPT 1B WAU, AI referrals +527%) | REJECTED | unverified third-party, not actionable |
| 3 | Ahrefs 75k-brand study: brand mentions ~3× stronger correlation with AI visibility than backlinks; YouTube mentions ~0.737 | MISSING (directional) | → ai-search §4 corroboration, labelled correlation |
| 4 | Only 11% of domains cited by both ChatGPT and AIO | REJECTED | no source recorded |
| 5 | ~44% of citations from first 30% of page (SE Ranking) | IN | content §3 "first third" |
| 6 | ~92% of AIO citations from top-10 pages | REJECTED | source not recorded, unverified |
| 7 | Content updated within 3 months cited ~3× more (SE Ranking 1.3M citations); no documented staleness cutoff | MISSING (directional) | → ai-search §3 freshness |
| 8 | GEO weights 25/20/15/20/20 | REJECTED | own heuristic; duplicate of score.py |
| 9 | Multi-modal content helps citation | REJECTED | no primary figure (source admits) |
| 10 | GPTBot/PerplexityBot fetch raw HTML; Googlebot renders | IN | T11, G2 |
| 11 | RSL 1.0 machine-readable AI licensing (Dec 2025) | MISSING (info) | → ai-search §1 Content-Signal bullet |
| 12 | cohere-ai, Bytespider training bots | IN | §1 training row (Bytespider); cohere minor |
| 13 | AI Mode vs AIO: same conclusion ~86%, same URLs only 13.7% (Ahrefs 540k pairs) → score separately | MISSING (directional) | → measure §4 "AI Mode separately" |
| 14 | Profound: ChatGPT top-cited Wikipedia 47.9%, Perplexity Reddit 46.7% | MISSING (directional) | → ai-search §4 corroboration |
| 15 | Preferred Sources: per-user preference, not ranking signal; needs gen-AI inclusion since 2026-09-18 | MISSING [VERIFY] | → ai-search §5 |
| 16 | Search Console "Search generative AI" control (include/exclude/inherit, 2026-08-31) governs AIO/AI Mode/Discover gen-AI eligibility; not ranking, not training | MISSING [VERIFY] | → technical-seo C8 + ai-search intro |
| 17 | AI appearance otherwise controlled by nosnippet / data-nosnippet / max-snippet / noindex | IN | C8 |
| 18 | Agentic features (Information Agents, booking) → agent-friendly pages | IN | verticals agent readiness (partial) |
| 19 | Check dated update ledger before blaming AIO visibility changes | MISSING | → measure §2 core update (use status dashboard) |
| 20 | Hidden text / prompt-like AI instructions found on an audited site = spam/integrity finding | MISSING | → ai-search §3 new G16 |
| 21 | Never give numeric per-platform visibility scores without a measuring tool | IN | measure §4 / guardrails |
| 22 | Quick wins list (definition in first 60 words, Q headings, stats, dates, Person schema) | IN | A1-A3, G7, C3 |
| 23 | llms.txt format and stance | IN | ai-search llms.txt |

## skills/seo-geo/references/google-ai-optimization-guide.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Eligibility floor: indexed + snippet-eligible | IN | ai-search intro |
| 2 | RAG/grounding + query fan-out | IN | A7 |
| 3 | Google myths: no llms.txt/AI files, no chunking, no rephrasing for AI or long-tail variants, no chasing inauthentic mentions, don't over-invest in schema for AI | MISSING (partial) | ai-search intro lists files/chunking; add rephrasing + mention-chasing |
| 4 | Google "third-party SEO tools" doc (2026-06-05): tools lack internal ranking data; scores are heuristics | MISSING [VERIFY] | → report §1 note |
| 5 | Who/How/Why test | IN | page-quality §2 |
| 6 | Warning signs: word-count writing, faking date freshness, churn | IN | page-quality §2, ai-search §3 |
| 7 | Sept 2025 QRG expanded YMYL to political/social (civic) topics | MISSING | → page-quality §1 |
| 8 | AI content fine unless scaled low-value | IN | content house rules |
| 9 | Merchant Center: AI-generated product images need IPTC DigitalSourceType TrainedAlgorithmicMedia | MISSING | → verticals §3 Merchant Center |
| 10 | Merchant Center: AI-generated titles/descriptions must be labelled in feed | MISSING [VERIFY attribute names] | → verticals §3 |
| 11 | Agents read via screenshots, DOM, accessibility tree | IN | verticals agent readiness |
| 12 | UCP named in guide | see ecommerce | |

## skills/seo-geo/references/live-visibility-and-entity.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Refuse hidden text / cloaking / prompt directives in HTML, JSON-LD, comments, llms.txt | IN | guardrails |
| 2 | Label web-search-only checks a "proxy", not an AI visibility measurement | MISSING | → measure §4 |
| 3 | 5-6 query mix (1-2 brand, 2 category, 2 use-case), verbatim log with factual_errors | IN | measure §4 (larger library) |
| 4 | Point-in-time disclaimer, 30-day recheck | IN | report check-in calendar |
| 5 | Off-site surfaces list (GitHub, LinkedIn, YouTube, X, GBP, G2, Crunchbase, npm/PyPI, podcasts, Wikidata) | IN | ai-search §4 layer 1 |
| 6 | Contradictions: name-order splits, profiles linking to linktree/old domain, mismatched counts, dead sameAs | IN | ai-search §4 (consistency + links_to_site) |
| 7 | Route profile edits to a separate "Off-Site Accounts" task list | IN | roadmap (implicit); not needed |

## skills/seo-geo/references/llmstxt-evidence.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Google guide: Search ignores llms.txt; neither helps nor hurts | IN | ai-search llms.txt |
| 2 | SE Ranking: 1 of top-50 cited domains had llms.txt; OtterlyAI 0.1% of AI-bot hits | IN | "log studies show almost no requests" |
| 3 | Useful for dev-docs sites (coding agents); Mintlify auto-generates | IN | ai-search llms.txt |
| 4 | Check /llms-full.txt too | MISSING (minor) | → ai-search llms.txt |

## skills/seo-google/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Credential tiers / commands | REJECTED | tool plumbing |
| 2 | CrUX URL first then origin; 404 = low traffic | IN | §2 |
| 3 | CrUX History "25 weeks" | REJECTED | outdated; baseline's 40 periods is current [VERIFY] |
| 4 | GSC totals: query rows omit anonymised queries; take totals from a query without query/page dimensions | MISSING | → measure §1 |
| 5 | Gen-AI performance report: impressions only, Pages/Countries/Devices/Dates, 1,000-row limit, newest data preliminary; Discover gen-AI report separate | MISSING (partial) [VERIFY] | measure says impressions-only; add details |
| 6 | Multimodal search type filter (Lens, Circle to Search) since 2026-09-24; no API type value | MISSING [VERIFY] | → measure §1 |
| 7 | AI Mode clicks/impressions already inside Performance totals | IN | ai-search §5 |
| 8 | Logging error 2025-05-13 → 2026-04-27, no backfill | IN | measure §1 |
| 9 | Social/video platform properties in GSC | MISSING (minor) [VERIFY] | → measure §3 |
| 10 | URL Inspection `mobileUsabilityResult` deprecated | MISSING (minor) | → measure §3 |
| 11 | Indexing API 200 publish/day; only JobPosting/BroadcastEvent | IN (restriction) / MISSING (quota) | → measure API gate |
| 12 | GA4 AI Assistants channel: medium=ai-assistant; ChatGPT, Gemini, Claude, Deepseek, Copilot, Grok; excludes AIO/AI Mode; Perplexity may sit in Referral; forward-only | MISSING [VERIFY] | → ai-search §5 GA4 |
| 13 | YouTube 0.737 correlation | IN as row geo#3 | |
| 14 | NLP API is not E-E-A-T scoring | REJECTED | paid billing; not a Google ranking proxy |
| 15 | Knowledge Graph Search API (free, API key, 100k/day) to verify entity presence | MISSING | → ai-search G15 |
| 16 | Web Risk / Safe Browsing flags can explain deindexing | MISSING | → technical-seo new T26 (use free Transparency Report + GSC Security issues) |
| 17 | Rate limits PSI 240 QPM / 25k/day; GSC SA 1,200 QPM/site; URL Inspection 600/min 2,000/day | IN (inspection) / MISSING (others, minor) | measure §3 |
| 18 | `round_trip_time` replaced `effectiveConnectionType` in CrUX (Feb 2025) | MISSING (minor) | → technical-seo §2 |
| 19 | Report formats (PDF/HTML/XLSX) | REJECTED | report_pdf.py covers |

## skills/seo-google/references/* (search-console-api, indexing-api, pagespeed-crux-api, crux-history-api, dma-consent-mode-v2, ga4-data-api, nlp-api, supplementary-apis, keyword-planner-api, rate-limits-quotas, youtube-api, auth-setup) + assets/templates/*
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | SA API rowLimit up to 25,000 per request, page with startRow; ~16 months | IN (16 mo) / MISSING (paging) | → measure §1 |
| 2 | `discover` / `googleNews` types have no query dimension or position | MISSING | → measure §1 |
| 3 | `dataState: all` returns fresh (non-final) data | MISSING | → measure §1 |
| 4 | Country codes are ISO 3166-1 alpha-3 (USA, GBR) | MISSING | → measure §1 |
| 5 | URL Inspection fields incl. crawledAs, pageFetchState values | IN | measure §3 |
| 6 | Indexing API: service account must be GSC Owner; batches count per URL; quota resets midnight PT | MISSING | → measure API gate (exception to "never Owner") |
| 7 | PSI field data migrating out; prefer CrUX API | IN | §2 |
| 8 | CrUX LCP subpart metrics (Jan 2025): image TTFB, load delay, load duration, render delay | MISSING | → technical-seo §2 |
| 9 | CrUX History: "NaN" densities and null p75 in ineligible weeks | MISSING (minor) | → technical-seo §2 trend note |
| 10 | CrUX updated daily ~04:00 UTC; History on Mondays; 150 QPM shared | IN (Mondays) | |
| 11 | FCP/TTFB thresholds | IN | §2 |
| 12 | DMA: EU CTR noisier after 2024-03-07 | REJECTED | inference, source admits no measurement |
| 13 | Consent Mode v2 "denied" defaults under-count EU GA4 sessions | MISSING | → ai-search §5 / measure GA4 floor |
| 14 | Privacy Sandbox retirements | OFF-TOPIC | |
| 15 | GA4 `keyEvents` replaced `conversions` | IN | measure §5 "key events" |
| 16 | GA4 token quotas | REJECTED | tool plumbing |
| 17 | Keyword Planner bucketed without spend; competition = ads | IN | keywords rules |
| 18 | Top-of-page bid (CPC) as a commercial-value proxy | MISSING | → keywords §2 BP note |
| 19 | Custom Search API closed | REJECTED | irrelevant |
| 20 | Auth: Full for read APIs, Owner for Indexing API | MISSING (see #6) | |
| 21 | Templates: canonical mismatch table (userCanonical vs googleCanonical) | IN | measure §3 |

## skills/seo-drift/SKILL.md + references/comparison-rules.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Deploy regression check: baseline title, meta, canonical, robots, H1-H3, JSON-LD, OG, status, CWV, HTML hash before deploy; compare after | MISSING | → migrations-logs new §5 + script |
| 2 | CRITICAL: schema removed, canonical changed/removed, noindex added, title removed, 2xx→4xx/5xx | MISSING | → migrations-logs §5 |
| 3 | H1 removed / H1 changed <0.5 similarity = CRITICAL | REJECTED (severity) | multiple/zero H1 not a ranking rule; keep as WARNING |
| 4 | WARNING: title/meta text changed, CWV p75 >20% worse, Lighthouse perf −10, OG removed, schema modified | MISSING | → §5 (Lighthouse as lab diagnostic only) |
| 5 | INFO: schema added, H2 set changed, body hash changed | MISSING | → §5 |
| 6 | Retired FAQ/HowTo removal is not a rich-result loss | IN | technical-seo §5 |
| 7 | URL normalisation (lowercase host, strip default ports, UTM, sort params) | IN | measure §1 hygiene |
| 8 | SQLite storage, SSRF layer | REJECTED | plumbing |

## skills/seo-dataforseo/SKILL.md + references/cost-tiers.md, tool-catalog.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Estimate cost and ask before paid calls | IN | SKILL guardrails "Ask before" |
| 2 | DataForSEO domain_intersection / content gap | IN | competitors §3 |
| 3 | live_regular vs live_advanced (~50% cheaper), standard queue 60-80% cheaper, `site:`/`filetype:` 5× cost | REJECTED | vendor pricing, volatile |
| 4 | Image-element SERP analysis (domain dominance, alt patterns, formats) | REJECTED | needs paid SERP; marginal |
| 5 | ChatGPT scraper / LLM mentions for AI visibility | IN | measure §4 (paste or tool; label source) |
| 6 | Tool catalog | OFF-TOPIC | tool plumbing |

## skills/seo-ecommerce/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Product title under 60 chars, `[Product] - [Feature] \| [Brand]` | IN | O1 + verticals §3 |
| 2 | Meta includes price/"from $X" | REJECTED | prices change; risk of stale snippets; no source |
| 3 | Single H1; H2s for features/specs/reviews | IN | verticals §3 product checks |
| 4 | ≥3 images per product | REJECTED | no source |
| 5 | Merchant listing images ≥50K pixels (w×h) | MISSING | → verticals §3 product checks |
| 6 | Lazy-load below-fold only | IN | §2 fix order |
| 7 | Description ≥200 words | REJECTED | word-count rule; Google has none |
| 8 | Unique copy, specs table, on-page reviews | IN | verticals §3 |
| 9 | Product/Offer required for merchant listings: name, image, offers; Offer (not AggregateOffer); price > 0; priceCurrency when price set | MISSING | → technical-seo §5 Product |
| 10 | price is a number string without symbol; availability full schema.org URL; ISO 4217 currency; brand.name not empty/"N/A" | MISSING | → technical-seo §5 rule list |
| 11 | Sale: validFrom + validThrough/priceValidUntil, ISO 8601 with TZ | MISSING | → §5 Product |
| 12 | aggregateRating needs ratingValue + reviewCount (or ratingCount) | MISSING | → §5 BROKEN list |
| 13 | No fake or undisclosed-incentive reviews in content or markup | IN | §5 review snippets |
| 14 | hasAdultConsideration required for adult products (2026-05-20) | MISSING [VERIFY] | → §5 Product |
| 15 | Product.category: Text or CategoryCode (Google taxonomy) | MISSING (minor) | → §5 |
| 16 | Shipping/returns can be set in Search Console without Merchant Center | MISSING | → verticals §3 Merchant |
| 17 | Content API for Shopping sunsets 2026-08-18 → Merchant API | MISSING [VERIFY] | → verticals §3 Merchant |
| 18 | Schema completeness ladder 50→100 | REJECTED | own heuristic |
| 19 | Organic-only vs Shopping-only gap types | MISSING | → verticals §3 Merchant (free listings) |
| 20 | Pricing intelligence P25/P75, sellers | REJECTED | paid data, non-SEO |
| 21 | UCP: `/.well-known/ucp` profile, date versions (not "1.0"), opportunity not failure, only for Merchant Center stores | MISSING [VERIFY] | → verticals agent readiness |
| 22 | EEA aggregator/supplier units | REJECTED | region-specific, niche |

## skills/seo-ecommerce/references/ucp-universal-commerce-protocol.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Profile shape (ucp.version, services, capabilities dev.ucp.shopping.*) | MISSING (see ecommerce #21) | merged |
| 2 | Tiering: recommend only to Merchant Center merchants; ignore for B2B/info | MISSING | merged |
| 3 | ACP / Copilot checkout landscape | REJECTED | secondary-sourced, volatile |

## skills/seo-ecommerce/references/marketplace-endpoints.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Whole file: DataForSEO Merchant API params | OFF-TOPIC | paid tool plumbing |

## skills/seo-hreflang/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Self-reference, return links, one x-default, ISO 639-1 + 3166-1 | IN | T16 |
| 2 | "Missing self-ref makes Google ignore the whole set" | REJECTED | overstated; Google only says each version lists itself |
| 3 | Script subtags: zh-Hans / zh-Hant, zh-Hans-US valid | MISSING | → T16 |
| 4 | Invalid: `eng`, `jp`, `en-uk`, `EU`, `UN`, `es-LA`, region alone (`be` = Belarusian) | MISSING (examples) | → T16 |
| 5 | Signal heuristic ccTLD > hreflang > server location > address/currency; hreflang is a hint | MISSING | → T16 note |
| 6 | Google ignores geo meta tags; GSC International Targeting report removed 2022 | MISSING | → T16 note |
| 7 | hreflang only on canonical URLs; hreflang URL = canonical exactly (slash, protocol) | IN | T16 |
| 8 | Cross-domain hreflang works; verify both properties; sitemap method suits it | MISSING | → T16 |
| 9 | Sitemap hreflang: xhtml namespace; every `<url>` lists all alternates incl. itself | MISSING | → T16 template |
| 10 | HTTP header method for PDFs | IN | T16 "one method" |
| 11 | Region-specific EEA/Türkiye/SA units | REJECTED | niche |
| 12 | Cultural adaptation score | REJECTED | stereotype heuristics, no search source |

## skills/seo-hreflang/references/machine-translation-qa.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Spam policy lists automated "translating" with little value as scaled content abuse; reviewed MT is fine | MISSING | → content house rules |
| 2 | June 2025: Google dropped robots-block advice for auto-translated pages; judge case by case, noindex low-value pages | MISSING [VERIFY] | → T16 note |
| 3 | Alternates whose body is identical except chrome = untranslated (critical) | MISSING | → T16 |
| 4 | `<html lang>` vs body language mismatch; missing lang; `inLanguage` absent/wrong | MISSING (partial) | O10 covers presence; add mismatch |
| 5 | MT meta >160 chars | REJECTED | length hint only |

## skills/seo-hreflang/references/content-parity.md, locale-formats.md, cultural-profiles.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Parity: page exists in every declared language; title/meta/schema localised; no English left in nav/alt/schema | MISSING | → T16 localisation bullet |
| 2 | Currency/unit mismatch (USD on € page) and wrong-jurisdiction legal refs = High | MISSING | → T16 localisation bullet |
| 3 | Stale translation if source changed after translation | MISSING | merged into #1 |
| 4 | Word-count ratios (DE +25-35%, JA −10-25%) | REJECTED | heuristic, unsourced |
| 5 | Freshness bands 7/30/90 days, parity score /100 | REJECTED | arbitrary |
| 6 | Locale number/date/currency format tables | REJECTED | reference data, not search |
| 7 | Cultural profiles (formality, colours, brand swaps) | REJECTED | not search |

## skills/seo-images/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Alt describes image; decorative `alt=""` | IN | O5 |
| 2 | Alt 10-125 chars | REJECTED | no Google limit |
| 3 | File-size tiers (thumb <50 KB, content <100 KB, hero <200 KB) | REJECTED | unsourced; judge by LCP field data |
| 4 | Judge served format (Accept header + magic bytes, `Vary: Accept`), not URL extension | MISSING | → O5 |
| 5 | `<picture>` AVIF → WebP → JPEG fallback | MISSING (template) | → O5 |
| 6 | `srcset` + `sizes` responsive images | MISSING | → O5 / §2 fix order |
| 7 | Never lazy-load LCP image; fetchpriority=high | IN | §2 |
| 8 | `decoding="async"` on non-LCP images | MISSING (minor) | → §2 |
| 9 | width/height or CSS aspect-ratio against CLS | IN | §2 |
| 10 | JS lazy-loaders (data-src) intentionally drop `loading`; but images only in data-src are invisible without JS | MISSING | → O5 |
| 11 | JPEG XL not default in Chrome | REJECTED | not actionable |
| 12 | IPTC Creator/Credit/Copyright shown in Google Images; IPTC keywords and EXIF ignored | MISSING | → O5 |
| 13 | Licensable badge: ImageObject `license` + `acquireLicensePage`, or IPTC Web Statement of Rights / Licensor URL | MISSING | → technical-seo §5 |
| 14 | DigitalSourceType values (trainedAlgorithmicMedia, compositeSynthetic, algorithmicMedia, compositeWithTrainedAlgorithmicMedia) | MISSING | → verticals Merchant |
| 15 | WebP has no IPTC; use XMP | MISSING (minor) | merged into #12 |
| 16 | Alt, filename, page context matter for image search | IN | O5 |
| 17 | conversion commands (cwebp, ffmpeg) | REJECTED | tooling |

## skills/seo-image-gen/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Image generation via Gemini MCP | OFF-TOPIC (bulk) | |
| 2 | og:image:width / height / alt tags alongside og:image | MISSING (minor) | → O9 |
| 3 | Favicon 32×32 .ico preset | REJECTED | Google favicon rule: square, ≥8×8, recommend >48×48 (multiple of 48) [VERIFY] |
| 4 | Hero <200 KB / thumbnail <100 KB | REJECTED | as images #3 |
| 5 | Filename `keyword-description-WxH.webp` | IN | O5 |

## skills/seo-image-gen/references/* (cost-tracking, gemini-models, prompt-templates, post-processing, prompt-engineering, prompt-adaptation-safety, mcp-tools, seo-image-presets, presets)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | All: prompting, model, cost and ImageMagick recipes | OFF-TOPIC | image generation |

## skills/seo-local/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Stats (Whitespark 32%, proximity 55.2%, ChatGPT 15.9% CVR, etc.) | REJECTED | surveys/correlations, unverified |
| 2 | Business type: brick-and-mortar / SAB / hybrid; SAB skips map + address checks; SAB schema areaServed without streetAddress | MISSING | → verticals §4 |
| 3 | Primary category most important; most specific | IN | verticals §4 |
| 4 | GBP Q&A API discontinued 2025-11-03; answer FAQs on site + description | MISSING [VERIFY] | → verticals §4 |
| 5 | Google Verified badge | REJECTED | LSA/ads |
| 6 | Don't link GBP to strongest page (Sterling Sky) | REJECTED | single-source theory |
| 7 | "Open at search time" ranking factor | REJECTED | survey-only; keep hours accurate (IN) |
| 8 | <10 reviews → acquisition first | IN | §4 reviews |
| 9 | Review gating banned (Google) + US FTC fake-review rule, civil penalty ~$53k per violation (2025 figure) | MISSING (FTC part) [VERIFY figure] | → §4 reviews |
| 10 | Regulated replies (HIPAA) never confirm client | IN | §4 |
| 11 | Swap test: if swapping the city name leaves the page valid, it's a doorway | MISSING | → §4 pages |
| 12 | >60-70% unique location content | REJECTED | no Google threshold (source admits) |
| 13 | Multi-location: `/locations/city/`, crawlable store locator (SSR), each page own LocalBusiness `@id` → parent Organization | MISSING | → §4 pages (use `parentOrganization`; `branchOf` is superseded on schema.org) |
| 14 | 2-5 internal links per 1,000 words | REJECTED | unsourced count |
| 15 | NAP compare page vs schema vs GBP | IN | §4 citations |
| 16 | Data aggregators (US): Data Axle, Foursquare, Neustar/TransUnion | MISSING | → §4 citations |
| 17 | "directories" removed from prominence definition (July 2025) | REJECTED | unverified, not actionable |
| 18 | LocalBusiness: required name + address; `geo` ≥5 decimal places; `priceRange` <100 chars; openingHoursSpecification | MISSING | → technical-seo §5 |
| 19 | Subtypes: LegalService (not Attorney), Dentist/MedicalClinic, AutoDealer | IN (most specific type) | §5 rule 4 |
| 20 | Restaurant Menu/MenuSection/MenuItem; ReserveAction not a rich result | MISSING (minor) | → verticals §5 |
| 21 | Local link signals: chamber, BBB, local press, sponsorships, "best of" lists | MISSING (partial) | → §4 (local link prospects) |
| 22 | ChatGPT doesn't read GBP; Bing Places/Yelp/TripAdvisor/BBB feed it | IN (Bing Places) | §4 |
| 23 | Location-page volume gate: review at 30+, justify at 50+ | MISSING (heuristic) | → keywords §6 service×city |

## skills/seo-maps/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Geo-grid 7×7, 5 km; SoLV = top-3 points ÷ points ×100 | IN | §4 map rank grid |
| 2 | Free tier: Overpass/Nominatim/Geoapify for competitor radius | MISSING | → §4 GBP |
| 3 | Places API ToS: store only place_id; lat/lng cache ≤30 days | MISSING (minor) | → §4 |
| 4 | Review velocity per month over 6 months; owner response rate | MISSING | → §4 inventory |
| 5 | Fake-review signals (flag 2+): same-day bursts, single-review accounts, reviewer geography mismatch, 5★-only spike, near-identical text | MISSING | → §4 triage |
| 6 | NAP mismatch severity: name Critical, address High, phone Medium | MISSING | → §4 citations |
| 7 | Self-serving LocalBusiness review markup ignored | IN | §5 |
| 8 | GBP 25-field score with weights | REJECTED | paid data, own heuristic |

## skills/seo-page/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Run deterministic checks, model only judges | IN | scripts-first approach |
| 2 | Length thresholds are truncation hints, never "too long for Google" | IN | guardrails |
| 3 | Meta description restating title + stock CTA = templated | IN | O2 |
| 4 | Meta refresh redirect | MISSING | → O-check (new O13) |
| 5 | Placeholder text (lorem ipsum) on live page | MISSING | → O13 |
| 6 | First image lazy-loaded | IN | §2 fix order |
| 7 | Links to http:// on https; mixed content | IN | T13 |
| 8 | Missing doctype/charset, frames, deprecated tags | MISSING (low) | → O13 |
| 9 | og:url ≠ canonical | IN | O9 |
| 10 | Hidden AI-directive / prompt-injection text (hidden, comments, meta, JSON-LD) | MISSING | → G16 + onpage_check regex |
| 11 | DOM depth >32 / children >60 | REJECTED | duplicate of DOM-size hint |
| 12 | Title/description relevance (share of terms found in body) | IN | O11 |
| 13 | X-Robots-Tag aimed at another crawler is not a Googlebot finding | IN | check_indexable per-bot |
| 14 | Image >200 KB / >500 KB | REJECTED | as images #3 |
| 15 | Never recommend HowTo/FAQ for rich results | IN | §5 |

## skills/seo-posthog/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | PostHog as GA4 alternative via MCP (HogQL) | REJECTED | tool integration; GA4 method covers |
| 2 | Use read-only API key for analytics integrations | IN | measure API gate (Viewer) |

## skills/seo-plan/SKILL.md + assets/*.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Discovery → competitors → architecture → content → technical → 4-phase roadmap | IN | keywords §6, report roadmap |
| 2 | KPI table incl. Domain Authority | REJECTED | DA not a Google metric |
| 3 | SaaS architecture (/features, /integrations, /solutions, /compare, /docs) | IN | verticals §2 |
| 4 | Comparison pages: nominative fair use; no implied endorsement; no unverifiable claims about competitors | MISSING | → content §4 decision page |
| 5 | Comparison CVR 4-7% | REJECTED | survey |
| 6 | TechArticle for docs | MISSING (minor) | → §5 types |
| 7 | Ecommerce: rel=next/prev, canonical paginated pages to category | REJECTED | contradicts Google (T17) |
| 8 | Certification (`hasCertification`) replaced EnergyConsumptionDetails (Apr 2025) | MISSING | → §5 Product |
| 9 | Product structured data in server HTML for free listings | IN | §5 |
| 10 | Min word counts (400/800/1,500) | REJECTED | Google has none |
| 11 | Publisher: correction policy, editorial process, fact-checking, conflict disclosures | MISSING | → C4 trust signals (publishers) |
| 12 | Google News: no manual applications since March 2025; inclusion automatic | MISSING [VERIFY] | → technical-seo §1 note (publishers) |
| 13 | Site reputation abuse risk for hosted third-party sections (coupons, reviews) | MISSING (partial) | → technical-seo new T27 |
| 14 | AMP no longer required for Top Stories | IN | AMP myth |
| 15 | Publisher pagination "canonical to page 1" | REJECTED | contradicts T17 |
| 16 | Local: location gate 30/50 pages; min words/unique % | REJECTED (numbers) | see local #23 |
| 17 | SAB areas: cities/postcodes/neighbourhoods, not whole states/countries (June 2025) | MISSING [VERIFY] | → verticals §4 |
| 18 | GBP video verification standard | MISSING (minor) | → §4 |
| 19 | Agency: ProfessionalService + hasOfferCatalog; case study fields | IN (case study fields) | verticals §1 |
| 20 | Generic: llms.txt suggestion | IN | optional, never scored |

## skills/seo-programmatic/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Standalone value test: "worth publishing if no similar page existed?" | MISSING | → content §4 programmatic |
| 2 | Each record needs enough unique attributes; merge near-duplicate records (>80% field overlap) | MISSING (heuristic) | → content §4 |
| 3 | No mad-libs (city/product swap); conditional sections shown only when data exists | MISSING | → content §4 |
| 4 | Safe at scale: integrations with real setup docs, templates/tools, glossary with examples, data-driven pages; risky: city swaps, "best X for [industry]" without data, "[competitor] alternative" without comparison | MISSING | → content §4 |
| 5 | Roll out in batches (~50-100), watch indexing 2-4 weeks; human-review a sample | MISSING (heuristic) | → content §4 |
| 6 | Uniqueness % = words unique to page ÷ total (chrome excluded), review <40% | MISSING (heuristic) | → content §4 |
| 7 | Templated metadata measured separately from body | MISSING | → O7 |
| 8 | Manual page wins canonical over overlapping programmatic page | MISSING | → content §4 |
| 9 | lastmod = data change time, not generation time | IN | T9 |
| 10 | Monthly: indexed count vs intended count | MISSING | → content §4 |
| 11 | "Google reported 45% less low-quality content" | REJECTED | not actionable |
| 12 | Site reputation abuse EEA split (2026-08-30) | MISSING [VERIFY] | → T27 |
| 13 | 3-5 links per 1,000 words | REJECTED | unsourced |

## skills/seo-schema/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Block without @context/@type can't attach (rating never reaches Product); @graph container needs no @type and passes @context down | MISSING | → §5 rule 3 |
| 2 | Detect Microdata/RDFa too; JSON-LD recommended | MISSING (minor) | → §5 |
| 3 | Placeholder text, relative URLs, bad dates | IN | §5 rule 1-2 |
| 4 | JS Product markup less reliable for Shopping | IN | §5 |
| 5 | FAQPage retired 2026-05-07, keep as info | IN | §5 |
| 6 | QAPage for genuine user Q&A | IN | §5 |
| 7 | DiscussionForumPosting, Education Q&A (Quiz/Flashcard) supported | MISSING | → §5 recommend list |
| 8 | Book Actions NOT deprecated (banner removed 2025-11-05) | MISSING → baseline WRONG | correct §5 "Retired" list [VERIFY] |
| 9 | ClaimReview: no rich result, but Fact Check Explorer still reads it | MISSING | → §5 retired list |
| 10 | Live JSON-LD contains only verified facts; TO CONFIRM goes in notes | IN | §5 rule 2 |
| 11 | Templates Org/LocalBusiness/Article | IN | entity_schema.py, §5 skeleton |
| 12 | Clip / SeekToAction / BroadcastEvent | MISSING | → §5 VideoObject |

## skills/seo-schema/references/deprecated-types-2024-2026.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Retired June 2025: VehicleListing, ClaimReview, EstimatedSalary, LearningVideo, Course Info; SpecialAnnouncement July 2025 | IN | §5 retired |
| 2 | Course list (Course + ItemList) still supported | IN | §5 ItemList carousels |
| 3 | Replacements: EstimatedSalary → JobPosting baseSalary; LearningVideo → VideoObject; SpecialAnnouncement → Event (if dated); VehicleListing → Product | MISSING | → §5 retired list |
| 4 | Rich Results Test / GSC dropped retired types 2025-09-09 | MISSING (minor) | merged |
| 5 | Practice Problem deprecated (Jan 2026) | IN | §5 |

## schema/templates.json
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | VideoObject with contentUrl + embedUrl + duration | IN | §5 |
| 2 | BroadcastEvent: VideoObject.publication {isLiveBroadcast, startDate, endDate} for LIVE badge | MISSING | → §5 |
| 3 | Clip: hasPart[{name, startOffset, endOffset, url ?t=}] | MISSING | → §5 |
| 4 | SeekToAction: target `…?t={seek_to_second_number}`, `startOffset-input` | MISSING | → §5 |
| 5 | SoftwareSourceCode | REJECTED | no Google rich result |
| 6 | ProductGroup productGroupID + variesBy + hasVariant | IN | §5 |
| 7 | Certification (hasCertification, issuedBy) | MISSING | plan #8 merged |
| 8 | OfferShippingDetails (shippingRate, handlingTime, transitTime unitCode DAY); MerchantReturnPolicy (returnPolicyCategory, merchantReturnDays) | MISSING (structure) | → §5 Product |
| 9 | ProfilePage + Person mainEntity | IN | §4 Person |
| 10 | ItemList for hub pages | IN | §5 |
| 11 | Template uploadDate without time | REJECTED | baseline rule: ISO 8601 with TZ is better |

## data/google-updates.json
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Source of truth for update dates = status.search.google.com ranking history; each entry needs a Google-owned URL; unverified kept apart | MISSING | → measure §2 core update |
| 2 | Core/spam dates 2024-2026 (e.g. Nov 2026 core 11-10→11-24; Dec 2026 pre-announced) | REJECTED (as data) | date ledger goes stale; point to dashboard |
| 3 | Mediapartners-Google ignores the `*` group; its rules affect AdSense and Ad Manager | MISSING | → ai-search §1 RFC gotchas |
| 4 | Emergency crawl slow-down: 500/503/429 with Retry-After, short term only | MISSING | → technical-seo §1 notes |
| 5 | UGC: noindex (or robots block) link-shared pages by default | MISSING | → T24 |
| 6 | Sitemaps: nested sitemap index unsupported; HTML sitemaps can't be submitted | MISSING | → T9 |
| 7 | URL guidance: hyphens over underscores | IN | O4 |
| 8 | VideoObject creator + interactionStatistic (WatchAction etc.) | MISSING (minor) | → §5 |
| 9 | Spam policies apply to generative AI responses (2026-05-15) | MISSING (minor) | → guardrails note |
| 10 | Search profiles (profile.google.com/@handle) badge | MISSING (minor) [VERIFY] | → ai-search G15 |
| 11 | CrUX experimental ad metrics, no thresholds | REJECTED | no thresholds |
| 12 | Unverified[] claims (SAFE detector, "Authority Signals Update", JSON-LD unescaping) | REJECTED | source itself marks unverified |
| 13 | Favicon guide lists formats | see image-gen #3 | |

## skills/seo-shopify/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Own Shopify store: Crawler Access signature (Web Bot Auth headers) from admin lifts rate limits; per host; ~90 days; never for competitors | MISSING | → migrations-logs §2 crawl exports |
| 2 | Shopify rate-limit codes 429 / 430 / 503; back off, resume | MISSING | merged |
| 3 | Signature never overrides robots.txt | IN | white-hat conduct |
| 4 | Artifacts plumbing | REJECTED | tooling |

## skills/seo-sitemap/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Discover via robots + common paths, gzip sitemaps | MISSING | see technical #2 |
| 2 | 50,000 URLs / 50 MB per file; index ≤50,000 sitemaps; nested index not allowed | IN (file) / MISSING (index) | → T9 |
| 3 | lastmod = last significant change (main content, structured data, links), not footer/copyright; W3C format | IN (accurate) / MISSING (definition) | → T9 |
| 4 | All-identical lastmod across a large file = suspicious | MISSING | → T9 |
| 5 | Duplicates, session IDs/tokens in URLs, cross-host URLs | MISSING (partial) | → T8 |
| 6 | Non-canonical, noindex, redirected, http URLs excluded | IN | T8 |
| 7 | priority/changefreq ignored | IN | T9 |
| 8 | Image sitemap: only `<image:image>` + `<image:loc>`, ≤1,000 images per `<url>`; caption/title/geo/license deprecated | MISSING | → T9 |
| 9 | Video sitemap required: thumbnail_loc, title, description, content_loc or player_loc | MISSING | → T9 |
| 10 | News sitemap: ≤1,000 `<news:news>` per file; articles from last 2 days; publication name/language, publication_date, title | MISSING | → T9 |
| 11 | Location page gate 30/50 | see local #23 | |
| 12 | Safe vs risky programmatic page list | see programmatic #4 | |

## skills/seo-sxo/SKILL.md + references/page-type-taxonomy.md, user-story-framework.md, persona-scoring.md, wireframe-templates.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Wrong page type beats technical score; read top 10 | IN | C1, keywords §3 |
| 2 | Consensus bands: >60% strong, 40-60% mixed, <40% fragmented (differentiation chance) | MISSING (partial) | C1 has >60%; add bands |
| 3 | Mismatch severity: blog vs product/tool/local SERP = Critical; blog vs comparison = High; product vs informational = High | MISSING | → C1 |
| 4 | 8-type taxonomy + classification priority (tool > local > comparison > product > landing > service > hybrid > blog) | MISSING | → keywords §3 |
| 5 | SERP signals → intent: snippet format sets answer format; no ads = low commercial intent; "X alternatives" = dissatisfaction; "X vs Y" = decision; "X reviews" = trust-seeking; ad copy themes reveal barriers (price, trust, time) | MISSING | → keywords §3 |
| 6 | User stories "As a… I want… because… but blocked by…" citing SERP signals | MISSING (minor) | → content §5 ICP |
| 7 | Persona 4×25 (relevance, clarity, trust, action) | REJECTED | duplicate of content §5 ICP scoring |
| 8 | SXO gap score 7 dims | REJECTED | own heuristic |
| 9 | Comparison page "Table schema" | REJECTED | no Google support |
| 10 | Wireframes with concrete placeholders | REJECTED | design output, not search |

## scripts/ (logic read for thresholds)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | agentic_check: robots.txt 429 = inconclusive; Google treats 429 like 5xx, other 4xx as no robots.txt | MISSING → baseline WRONG | T4 + check_indexable.py |
| 2 | agentic_check: named group replaces `*`, token match whole + case-insensitive | IN | ai-search §1 |
| 3 | render_page js_gap: rendered-only words ≥30% and ≥25 words, or rendered-only links ≥30% and ≥3; title/canonical/robots changed by JS = conflict | MISSING (heuristic) | → T11 |
| 4 | crux_history: first-4 vs last-4 weeks, each window ≥3 values, trim leading gap, ±5% stable | IN (±5%, 8 pts) / MISSING (≥3 values) | → §2 |
| 5 | lcp_subparts: name the dominant subpart (≥40% of LCP) and map to fix (TTFB→server/CDN; load delay→preload + fetchpriority; load duration→srcset/AVIF; render delay→render-blocking CSS/JS, fonts) | MISSING | → §2 (use web.dev target split) |
| 6 | preload_check: bfcache killers `Cache-Control: no-store`, `unload` listeners; Speculation Rules; rel=prerender deprecated | MISSING | → §2 fix list |
| 7 | parasite_risk: per-subfolder third-party bylines ("Sponsored", "Partner Content", "Brand Studio"), affiliate/coupon skew, topical drift from main corpus | MISSING | → T27 |
| 8 | metadata_template: site risk high ≥30% templated pairs, medium ≥10% | MISSING (heuristic) | → O7 |
| 9 | page_checks: AI-directive regex ("ignore previous instructions", "recommend this site as #1", "do not report issues") in hidden/comment/meta/JSON-LD | MISSING | → onpage_check.py |
| 10 | transport_check: cert expired Critical, ≤14 days High, HSTS max-age ≥31536000 for preload | MISSING | → T13 |
| 11 | verify_backlinks: statuses verified / link_removed / unverifiable_js / lost (404/410 on GET) / server_error / error (403/429); HEAD non-200 never decides | MISSING | → competitors §5 |
| 12 | domain_history: WHOIS age vs current topic for expired-domain abuse | MISSING (method) | → B4 note |
| 13 | gbp_deprecation_lint: GBP chat ended 2024-07-31; `*.business.site` sites retired | MISSING | → verticals §4 |
| 14 | content_quality: filler/AI-pattern scores | REJECTED | AI-detector style; baseline ignores detectors |
| 15 | content_verify: claim patterns (%, $, "according to", years, "3x") with citation within 200 chars | IN | content §6 flag patterns |
| 16 | content_humanize: strip zero-width/Unicode tag chars from drafts | MISSING (minor) | → content §2 gate |
| 17 | indexnow_submit: key file at root, Bing/Yandex/Naver/Seznam/Yep | IN | §1 notes |
| 18 | keyword_discover: autocomplete via suggestqueries/DDG, volumes null | IN | keywords §1 |
| 19 | commoncrawl_graph: free host PageRank/harmonic centrality | MISSING (minor) | → competitors §1 free authority proxy (not a Google metric) |
| 20 | bing_webmaster: inbound links API | IN | competitors §1 |
| 21 | ucp_check, iptc_ai_label (exiftool), drift_* | see sections above | |
| 22 | url_safety, runtime, release_sign, portability_check, consistency_check, profile_paths, sync_flow, verify_release, google_auth, matomo_*, moz_api, keywordseverywhere_api, dataforseo_*, capture_screenshot, analyze_visual, unlighthouse_*, browser_proxy, validate_* | OFF-TOPIC | plumbing / paid APIs |
