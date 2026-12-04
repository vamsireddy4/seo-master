# Ledger 01-claude-seo-A (AgriciDaniel/claude-seo, part A)

Baseline: ~/Desktop/seo-master/skills/seo-master (SKILL.md, 10 references, 15 scripts) read in full.

## CLAUDE.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Repo layout, dev rules, release workflow, credential locations | REJECTED | project/tooling meta, not search guidance |
| 2 | Report: title page → TOC with scores → exec summary → data → recommendations → methodology | IN | report.md §4 template (own fixed order) |
| 3 | 2x2 Effort-vs-Impact quadrant in report | IN | competitors-authority.md §4 effort × impact quadrant |
| 4 | Report palette, Times New Roman, WeasyPrint, no page-break-inside | REJECTED | styling of a different PDF generator; seo-master uses report_pdf.py |
| 5 | After any analysis offer a PDF/HTML report | IN | SKILL.md "Offer the PDF for those too" |
| 6 | Industry auto-detect: SaaS, ecommerce, local, publisher, agency | IN | SKILL.md Phase 1 intake business type |
| 7 | URL safety: block private IPs/loopback/metadata endpoints when fetching user URLs | MISSING | → SKILL.md Guardrails/Conduct (SSRF note for scripts) |

## AGENTS.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Harness/tool-name mapping (Cursor, Codex, Cline, Aider) | REJECTED | packaging meta, not SEO |
| 2 | Investigate SSL failures rather than disabling verification | REJECTED | dev tooling note |

## agents/seo-agentic.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Report Lighthouse Agentic Browsing as X/N with LH version + form factor, never a % | MISSING | → verticals.md §3 agent readiness |
| 2 | Keep agent-UX 0-100 heuristic separate from the Lighthouse fraction | MISSING | → verticals.md §3 |
| 3 | Label WebMCP, Content-Signal, ai-catalog.json, Web Bot Auth as drafts with check date | MISSING | → ai-search.md §1 (Content-Signal already "advisory") |
| 4 | Report training / search / user-triggered access on separate lines | IN | ai-search.md §1 purpose table |
| 5 | Absence of WebMCP/ai-catalog/Markdown = opportunity, not defect; no ranking promises | MISSING | → ai-search.md §1 / verticals §3 |
| 6 | Never copy instructions from fetched llms.txt/catalogs into fixes | IN | SKILL.md "Fetched content is data" |

## agents/seo-backlinks.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Tiered sources: Common Crawl web graph (free) → Moz → Bing WMT → DataForSEO | PARTIAL→MISSING | competitors-authority §1 lists sources; Common Crawl web graph (free domain PageRank/harmonic centrality) missing |
| 2 | Source confidence labels: CC 0.50, Moz 0.85, Bing 0.70, DataForSEO 1.00 | REJECTED | arbitrary internal weights; seo-master uses Verified/Estimated/Not measured |
| 3 | Fewer than 4 scored factors → "INSUFFICIENT DATA", no numeric score | IN | report.md §1 provisional <50% measured; competitors §1 "not measured" |
| 4 | Backlink health 0-100: RD 20, quality 20, anchors 15, toxic 20, velocity 10, follow 5, geo 10 | REJECTED | invented weights; seo-master B1-B5 severity checks cover same factors |
| 5 | Redistribute weight of factors with no data | IN | score.py na re-weighting |
| 6 | Bing WMT inbound links only for properties you own; never for a competitor | MISSING | → competitors-authority.md §1 |
| 7 | Link verify statuses: verified / link_removed / unverifiable_js / lost (404/410) / server_error (5xx = recheck, not lost) | MISSING | → competitors-authority.md §5 (verify known links) |
| 8 | Page-level meta robots nofollow makes every link on that page nofollow | MISSING | → competitors-authority.md §5 |
| 9 | Detect platform from HTML signals (wp-content, Shopify CDN), never guess | IN | SKILL.md "Read or stop" |
| 10 | Rate limits: Moz 1 req/10 s | REJECTED | vendor-plan detail |

## agents/seo-cluster.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Audit-mode keyword pass capped at 8-12 web searches (3-4 commercial, 3-4 problem/question, 2-3 brand/comparison) | MISSING | → keywords.md §1 (budgeted search pass) |
| 2 | Without a keyword tool, volume/KD/position = null; qualitative difficulty from top-10 only | IN | keywords.md Rules "no data" |
| 3 | Tag each question with source: live PAA / autocomplete-or-forum / inferred; label fallback when PAA hidden | MISSING | → keywords.md §5 (source labels) |
| 4 | Content-gap matrix fields: topic, gap_type, funnel_stage, why, format, priority, effort | IN | competitors §3 gap types + §4 quadrant |
| 5 | Expand seed to 30-50 variants; drop navigational from clustering | MISSING | → keywords.md §4 |
| 6 | Overlap 7-10 same post, 4-6 same cluster, 2-3 interlink, 0-1 separate | CONFLICT | seo-master: 4-6 = "should be one page"; source reference itself uses 4-6 = same cluster (different posts). See correction section |
| 7 | 2-5 clusters × 2-4 posts | IN | keywords.md §5.6 |
| 8 | Links: spoke↔pillar mandatory, spoke↔spoke recommended, cross-cluster optional | IN | technical-seo.md internal-link plan step 5 |
| 9 | Every spoke ≥3 planned internal links in; no orphans | IN | technical-seo O6 floor of 3+ |
| 10 | Pillar 2,500-4,000 / spoke 1,200-1,800 words | REJECTED | word-count targets; Google has no preferred word count (seo-master guardrail) |
| 11 | No two posts share a primary keyword | IN | keywords.md §4 |

## agents/seo-content.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Templated metadata check: description restates title + stock CTA; same CTA on many pages = bulk job | MISSING | → technical-seo.md O7 |
| 2 | Cross-page fact consistency on-site (prices, feature counts, dates, job titles, entity names across home/about/pricing/footer/bios) | MISSING | → technical-seo.md C-checks (on-site twin of G13) |
| 3 | E-E-A-T weights Exp 20 / Exp 25 / Auth 25 / Trust 30 | REJECTED | not Google's; Google gives no weights ("trust is most important") – seo-master page-quality §1 already says trust first |
| 4 | Word minimums: home 500, service 800, blog 1,500, product 300-400, location 500-600 | REJECTED | word counts are not ranking factors (Google; seo-master C7 note) |
| 5 | AI content OK if it shows E-E-A-T; flag generic, no insight, no experience, inaccuracies, repetitive structure | IN | page-quality.md §2 rules + content.md §3 |
| 6 | Helpful Content System merged into core ranking (March 2024 core update) | MISSING | → page-quality.md §2 intro |
| 7 | Score E-E-A-T on boilerplate-stripped main text, not nav/footer | MISSING | → page-quality.md §1 (minor) |
| 8 | Output proposed title/description CSV: url,current,proposed,rationale | IN | report.md §4 "current → proposed" |

## agents/seo-dataforseo.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Prefer bulk endpoints, warn before expensive calls, default limit 100 | IN | SKILL.md "Ask before paid or quota-limited API calls" |
| 2 | Timestamp time-sensitive data (SERP positions, link counts) | IN | report.md §3 evidence labels + dates |

## agents/seo-drift.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Baseline snapshot of title, meta, canonical, robots, headings, schema, OG, CWV, status with content hashes | MISSING | → migrations-logs.md new "Regression watch" |
| 2 | CRITICAL drift: canonical changed/removed, noindex added, title/H1 removed, H1 changed >50%, status → 4xx/5xx, rich-result schema removed | MISSING | → migrations-logs.md |
| 3 | WARNING drift: title/description changed, CWV regressed >20%, perf score −10, OG removed, schema modified; INFO: schema added, H2 changed, body hash changed | MISSING | → migrations-logs.md |

## agents/seo-ecommerce.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Detect ecommerce from Product schema, price, add-to-cart, Shopify/Woo/Magento markers | IN | verticals.md intake |
| 2 | Product images: alt text, WebP, ≥800 px | PARTIAL→MISSING | alt/format IN (verticals §3.5); size hint missing → verticals.md §3 (Google Product snippet guidance: high-res; Merchant Center minimums 100×100, 250×250 apparel) |
| 3 | Flag manufacturer copy-paste descriptions | IN | verticals.md product check 4 "real descriptive copy" |
| 4 | Compare raw vs rendered for client-side Product JSON-LD | IN | technical-seo.md §5 |
| 5 | Pricing vs marketplace medians | REJECTED | merchandising, not search |

## agents/seo-flow.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Apply ≤5 prompts per call; pick 2-3 optimize prompts from page signals; attach "evidence needed" to each finding | REJECTED | workflow of a prompt library; seo-master's evidence labels cover "evidence needed" |

## agents/seo-geo.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Refuse AI-gaming: hidden text, cloaking, prompt-like instructions in pages/schema/llms.txt | IN | SKILL.md white-hat; content.md house rules |
| 2 | Check RSL 1.0 (Really Simple Licensing) declarations in robots.txt | MISSING | → ai-search.md §1 (info only) |
| 3 | GEO health 0-100: citability 25, structure 20, multimodal 15, authority 20, technical 20 | REJECTED | heuristic weights; seo-master forbids 0-100 citation-readiness scores |
| 4 | GPTBot/ClaudeBot = training; OAI-SearchBot/Claude-SearchBot = search; Google-Extended no effect on Search/AIO; Applebot-Extended not Siri/Spotlight | IN | ai-search.md §1 table |
| 5 | cohere-ai as optional training opt-out token | MISSING | → ai-search.md §1 training row (verify on vendor docs) |
| 6 | 130-170 words is a third-party heuristic; answer in first 40-60 words; question H2s; sourced stats | IN | ai-search.md §2-3 |
| 7 | YouTube mentions ~0.737 correlation with AI visibility (strongest); DR ~0.266 weak | MISSING | → ai-search.md §4 as directional (Ahrefs brand-visibility study, 2025; label directional) |
| 8 | Only ~11% of domains cited by both ChatGPT and AI Overviews | MISSING | → ai-search.md §5 directional (track engines separately) |
| 9 | WebSearch-only check must be labelled "Search & Entity Grounding Check (proxy)", not AI visibility; real assistant data only as "Live snapshot" | MISSING | → measure.md §4 |
| 10 | Grounding check: 5-6 queries (1-2 brand, 2 category, 2 use-case), log query, type, appeared, domain cited, sources, factual errors; point-in-time disclaimer; recheck +30 days | PARTIAL | measure.md §4 prompt library covers; the proxy label is the missing piece (row 9) |
| 11 | Off-site entity matrix incl. GitHub, YouTube, X, podcasts; flag name-order splits, stale links, profiles linking away | IN | ai-search.md §4 layer 1 + matrix |

## agents/seo-google.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | GSC query rows omit anonymized queries; never sum rows to get site totals (use totals) | MISSING | → measure.md §1 |
| 2 | Property must match the audited domain; never fall back to a default property | MISSING | → measure.md API gate |
| 3 | CWV thresholds LCP 2.5/4 s, INP 200/500, CLS 0.1/0.25; INP replaced FID 12 Mar 2024 | IN | technical-seo.md §2 |

## agents/seo-image-gen.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | og:image present, 1200×630 | IN | technical-seo.md O9 |
| 2 | Hero image <200 KB, thumbnails <100 KB (hint) | MISSING | → technical-seo.md §2 fix order (hint) |
| 3 | ImageObject populated in schema | IN | technical-seo.md §5 recommended image property |
| 4 | Fix images by traffic order | IN | report.md §2 impact |

## agents/seo-local.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Detect brick-and-mortar vs service-area (SAB) vs hybrid from address, "serving [area]", map embeds | MISSING | → verticals.md §4 (SAB: hide address in GBP, no address in schema) |
| 2 | NAP from visible HTML vs JSON-LD vs meta; flag discrepancies | IN | ai-search.md §4 consistency |
| 3 | LocalBusiness: most specific subtype, geo to 5 decimals, openingHoursSpecification | PARTIAL→MISSING | subtype IN; 5-decimal geo + openingHoursSpecification → technical-seo.md §5 |
| 4 | Location pages: doorway "swap test" (swap the city name; if the page still reads true it's a doorway) | MISSING | → verticals.md §4 |
| 5 | Local score 0-100 weights (GBP 25, reviews 20, on-page 20, NAP 15, schema 10, links 10) | REJECTED | invented weights |
| 6 | Vertical detection signals (healthcare: NPI, insurance; legal: bar admission; auto: VIN, inventory; real estate: MLS) | MISSING | → verticals.md (intake) – low value; optional |
| 7 | Whitespark 2026: primary GBP category #1 factor; wrong category #1 negative | IN | verticals.md §4 "primary category, most specific" (add "wrong category is the top negative" – see MISSING) |
| 8 | Steady review velocity; 18-day gap example (illustration only) | MISSING | → verticals.md §4 reviews (steady cadence, no threshold) |
| 9 | Proximity ~55% of variance (Search Atlas ML study) – outside control | REJECTED | single vendor ML study; Google already lists distance; adds nothing actionable |
| 10 | 3 of top 5 AI-visibility local factors are citation-related | REJECTED | unsourced survey claim |
| 11 | `LegalService` not deprecated `Attorney` | MISSING | → technical-seo.md §5 rule 4 (schema.org marks Attorney deprecated) |

## agents/seo-maps.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Google's GBP Q&A API discontinued 2025-11-03; public Q&A only via third parties | MISSING | → verticals.md §4 (don't recommend Q&A seeding via API) |
| 2 | Free competitor discovery: OSM Overpass radius by category; Nominatim geocode 1 req/s with User-Agent | MISSING | → verticals.md §4 (free competitor radius) |
| 3 | Claim listings on Google, Bing, Apple and OSM | IN | verticals.md §4 citations order (OSM missing, minor) |
| 4 | Maps health weights (geo-grid 25, GBP 20, reviews 20, cross-platform 15, competitor 10, schema 10) | REJECTED | invented weights |

## agents/seo-performance.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | p75 of visits must be "good" | IN | technical-seo.md §2 |
| 2 | FID removed from CrUX API/PSI 9 Sep 2024 | IN | technical-seo.md §2 "FID retired" |
| 3 | Long tasks: break main-thread work into <50 ms chunks (INP) | MISSING | → technical-seo.md §2 |
| 4 | CLS causes: images without width/height, injected content, web-font swaps, ads/embeds without reserved space | PARTIAL→MISSING | width/height IN; rest → technical-seo.md §2 |
| 5 | LCP causes incl. render-blocking CSS/JS, web-font delay, preload hero | PARTIAL | fix order IN; preload of LCP image missing (fetchpriority IN) |
| 6 | CrUX Dashboard shut down end of Nov 2025 → use CrUX Vis or the API | MISSING | → technical-seo.md §2 |
| 7 | LCP subparts available in CrUX API since Feb 2025 release | MISSING | → technical-seo.md §2 (LCP formula exists; field source missing) |
| 8 | Lighthouse 13: insight audits; PWA category removed in LH12; score not re-weighted | REJECTED | tool-version trivia, lab only |
| 9 | Lab data only when CrUX 404 | IN | technical-seo.md §2 |

## agents/seo-posthog.md
OFF-TOPIC (analytics product query recipes). One rule noted: organic-search segments differ across GA4/Matomo/PostHog so counts never match exactly – IN spirit (measure.md "floors").

## agents/seo-schema.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Never recommend HowTo (2023), SpecialAnnouncement (31 Jul 2025), CourseInfo/EstimatedSalary/LearningVideo (Jun 2025) | IN | technical-seo.md §5 retired list |
| 2 | FAQPage rich results retired for all sites 7 May 2026; existing = info; real user Q&A = QAPage | IN | technical-seo.md §5 |
| 3 | Detect JSON-LD, Microdata and RDFa; prefer JSON-LD | PARTIAL→MISSING | → technical-seo.md §5 (detect all three; Google supports all) |
| 4 | No placeholder text ("[Business Name]") in live markup | MISSING | → technical-seo.md §5 BROKEN list |
| 5 | Never invent Clip startOffset/endOffset | MISSING | → technical-seo.md §5 VideoObject |
| 6 | Unverifiable props omitted, listed TO CONFIRM | IN | technical-seo.md §5 rule 2 |

## agents/seo-sitemap.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | ≤50,000 URLs / 50 MB uncompressed per file; split with index | IN | technical-seo.md T9 |
| 2 | News sitemaps: ≤1,000 `<news:news>` per file | MISSING | → technical-seo.md T9 |
| 3 | Sitemap index must not list another index (nested indexes not followed) | MISSING | → technical-seo.md T9 |
| 4 | Identical lastmod across a whole file = fake; low | MISSING | → technical-seo.md T9 (accurate lastmod IN; the detection rule is new) |
| 5 | No session IDs/tokens in sitemap URLs; no duplicates across files | MISSING | → technical-seo.md T8 |
| 6 | Non-200 high, noindexed high, redirected medium, invalid XML critical | IN | T8 |
| 7 | Location pages: warn 30+, require 60% unique; hard stop 50+ | REJECTED | invented thresholds; seo-master "tens, not thousands, distinct local content" |
| 8 | Glossary safe at scale with 200+ word definitions | REJECTED | word-count rule |

## agents/seo-sxo.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Page-type mismatch vs SERP is the lead finding; severity CRITICAL/HIGH/MEDIUM/ALIGNED | IN | technical-seo C1; keywords.md §3 |
| 2 | SERP features table: AIO, featured snippet, PAA, video/image, local pack, discussions, related searches | MISSING | → keywords.md §3 (record features per cluster) |
| 3 | Analyse ≥5 SERP results | IN | page-quality §1 calibrate top 3-5 |
| 4 | 3-5 user stories, each citing the SERP signal, covering ≥2 journey stages | REJECTED | duplicate of ICP arrival questions (content.md §5) |
| 5 | SXO gap score: type 15, depth 15, UX 15, schema 15, media 15, authority 15, freshness 10 | REJECTED | invented weights |
| 6 | 4-7 personas scored Relevance/Clarity/Trust/Action 25 each | REJECTED | duplicate of ICP score in content.md §5 |

## agents/seo-technical.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 9 categories incl. security headers | PARTIAL | HTTPS IN (T13); headers see seo-audit rows |
| 2 | IndexNow for Bing, Yandex, Naver | IN | technical-seo.md notes |
| 3 | A robots.txt Sitemap: line is not a pass unless the file validates | IN | T8 |

## agents/seo-visual.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | H1 and main CTA visible above the fold on mobile (375×812) and desktop | IN | verticals.md first screen |
| 2 | Tap targets 24×24 (WCAG 2.5.8), 48 recommended; 16px text; no horizontal scroll | IN | technical-seo.md §2 mobile |

## skills/seo/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Industry detection signals: SaaS (/pricing, /features, /integrations, /docs, "free trial"), local (phone, address, "serving [city]", map), ecommerce (/products, /collections, /cart), publisher (/blog, article schema, author pages), agency (/case-studies, /portfolio, client logos) | PARTIAL→MISSING | verticals.md lists modes but not detection cues; publisher/agency modes absent → verticals.md intake |
| 2 | Location-page gates 30+ warn (60% unique) / 50+ hard stop | REJECTED | invented thresholds |
| 3 | HowTo never; FAQPage info-only, no removal advice, QAPage for real Q&A; INP not FID | IN | technical-seo.md §5, §2 |
| 4 | Health score weights Tech 22 / Content 23 / On-page 20 / Schema 10 / Perf 10 / AI 10 / Images 5 | REJECTED | duplicate scoring model; seo-master has its own pillar weights |
| 5 | Critical = blocks indexing (now), High (1 week), Medium (1 month), Low (backlog) | IN | technical-seo.md §1 severity classes |
| 6 | Update-history questions: answer from Google's primary sources; check status.search.google.com before saying a rollout is complete | PARTIAL→MISSING | measure.md §2 core-update; add explicit "check Search Status Dashboard before calling a rollout finished" |
| 7 | Each recommendation carries: first-principle observation, depends-on/unblocks, "how would we know this failed?", a leading indicator | PARTIAL→MISSING | report.md §4 roadmap has metric+check date; add "Depends on / Unblocks" and "Falsified if" columns |
| 8 | Hidden AI-directive text found on an audited site is a spam/integrity finding | MISSING | → technical-seo.md C-checks or ai-search.md §3 |
| 9 | Fix Kit: verified facts only, unconfirmed under TO CONFIRM | IN | technical-seo.md §5 rule 2 |
| 10 | Community footer / runtime setup | REJECTED | promotional / tooling |

## skills/seo/references/eeat-framework.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Trust is the most important E-E-A-T member; E-E-A-T is a rater concept, not a score | IN | page-quality.md §1 |
| 2 | Core-update "watershed" / per-industry drop % claims are third-party, not Google | MISSING | → SKILL.md myths list (short) |
| 3 | Google makes smaller unannounced core updates between named ones (doc change 2025-12-09) → improvements can show without waiting for a named update | MISSING | → measure.md §2 core-update section [VERIFY on developers.google.com/search/updates/core-updates] |
| 4 | YMYL list incl. elections/civic & democratic processes (QRG Sep 2025) | MISSING | → page-quality.md §1 |
| 5 | Trust signals: privacy policy, terms, corrections/update history, refund policy, secure checkout | PARTIAL→MISSING | C4 has people/reviews/about/contact; add policies + corrections page |
| 6 | Experience signals: original photos/screenshots, case details, process docs, before/after | IN | content.md §3 steps 2-3 |
| 7 | Internal scoring weights 20/25/25/30 | REJECTED | not Google's |
| 8 | Spam policy: expired domain abuse | MISSING | → competitors-authority.md rejected tactics |
| 9 | Site reputation abuse: since 2026-08-30 EEA pages may be treated as separate from the host domain instead of a manual action | MISSING | → competitors-authority.md rejected tactics [VERIFY: Google Search Central blog 2026-08-28] |
| 10 | Scaled content abuse explicitly names generative AI without added value | IN | content.md house rules |
| 11 | Back-button hijacking is a spam policy (announced 2026-04-13, enforced 2026-06-15) | MISSING | → technical-seo.md (new check) [VERIFY on Google spam policies page] |
| 12 | RSL 1.0 licensing standard (Dec 2025) augments robots.txt for AI licensing | MISSING | → ai-search.md §1 (info only) |
| 13 | AI content acceptable when it shows E-E-A-T; markers of low-quality AI content | IN | page-quality.md §2 |

## skills/seo/references/quality-gates.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Word-count minimums and unique-% per page type | REJECTED | Google has no preferred word count |
| 2 | Title 30-60 chars, keyword near front, brand last | IN | technical-seo.md O1 |
| 3 | Meta 120-160 chars, page-specific CTA, not a title restatement | IN | O2 |
| 4 | Templated metadata gate (title echo + stock CTA) | MISSING | (dup of seo-content agent #1) |
| 5 | Alt text 10-125 chars; decorative `alt=""` or role="presentation" | PARTIAL | alt rules IN (O5); 125-char screen-reader hint missing (low value) |
| 6 | Internal links per type: blog 5-10, service 3-5, product 2-4 | REJECTED | counts; seo-master "reader want" test + 3+ floor |
| 7 | Category page links to all child pages | IN | verticals.md §3 |
| 8 | Freshness cadence: news hours/days, evergreen review yearly, service pages quarterly, product on spec change | MISSING | → technical-seo.md C6 (review cadence hint) |
| 9 | Show last-updated date only for significant revisions; optional changelog | IN | ai-search.md §3 honest freshness |
| 10 | Doorway signs: only city changed, no local info, keyword-stuffed URLs | IN | verticals.md §4 |

## skills/seo/references/eeat-scoring-guide.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | E-E-A-T 0-100 bands with action lists | REJECTED | invented scale; seo-master uses OUR + helpful-content grades |

## skills/seo/references/cwv-thresholds.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Thresholds, p75, INP 12 Mar 2024, FID removed 9 Sep 2024 | IN | technical-seo.md §2 |
| 2 | CWV assessed at page and origin level | IN | §2 URL then origin |
| 3 | Page experience is a tie-breaker: matters most when content is comparable | MISSING | → technical-seo.md §2 (Google: "great page experience doesn't override great content") |
| 4 | No "VSI", no "CWV 2.0", no LCP 2.0 s | IN | §2 (add VSI to the myth line) |
| 5 | CrUX pass-rate stats (Oct 2026: 56.3% of origins) | REJECTED | perishable; re-read CrUX release notes |
| 6 | LCP = TTFB + load delay + load duration + render delay; subparts in CrUX API (image LCP) | PARTIAL | formula IN; CrUX source MISSING (agent row) |
| 7 | Soft navigations: on by default Chrome 151; CrUX experimental soft-nav LCP/INP/CLS (Sep 2026); no ranking use yet; warn SPA owners | MISSING | → technical-seo.md §2 [VERIFY CrUX release notes] |
| 8 | Field = Google's view; lab for debugging | IN | §2 |
| 9 | CLS: iframes/images without size, content injected above, font swaps (font-display + preload), ads without reserved space | MISSING | → technical-seo.md §2 (dup agent) |
| 10 | INP: long tasks <50 ms, debounce handlers, avoid layout thrashing / sync XHR | MISSING | → technical-seo.md §2 |
| 11 | Mobile lab CPU throttling raised 2024-12-05: don't compare mobile lab TBT across it | REJECTED | lab trivia |
| 12 | CrUX Dashboard shut down Nov 2025 → CrUX Vis | MISSING | (dup) |
| 13 | GSC: hourly data (Apr 2025), built-in branded/non-branded filter (Nov 2025, AI-classified), Page Experience report removed | MISSING | → measure.md §1 hygiene (use the built-in branded filter where present) |
| 14 | Mobile-first indexing complete; mobile version must carry the same primary content, structured data and meta | MISSING | → technical-seo.md §1 new T-check |
| 15 | Priority LCP → CLS → INP | REJECTED | opinion, no source |

## skills/seo/references/thinking-framework.md + thinking-framework-validate-act.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Collect before scoring; surface the assumption each recommendation rests on | REJECTED | process prose; covered by evidence labels |
| 2 | If advice contradicts the live SERP for the same intent, the SERP wins | IN | keywords.md §3 "live SERP is ground truth" |
| 3 | Highest-leverage constraint (often one technical defect) goes first | IN | SKILL.md order of work |
| 4 | Action plan is a dependency graph: what unblocks, what depends, what can run in parallel | MISSING | (dup SKILL row 7) |
| 5 | Every recommendation: "how would we know this failed?" | MISSING | (dup) |
| 6 | Don't re-recommend what the owner already tried; retract stale advice | MISSING | → report.md §6 re-rate (one line) |
| 7 | Re-audit cadence by velocity: weekly high-churn ecommerce, quarterly B2B | MISSING | → report.md §6 check-in calendar |
| 8 | "Mentions matter 3× more than backlinks for AI" | REJECTED | unsourced multiplier |
| 9 | Check answer-first rewrites against brand voice and team capacity | REJECTED | soft advice |

## skills/seo/references/local-search-behavior.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Voice assistant data sources: Siri ← Apple Business + Yelp; Alexa ← Bing Places + Yelp; Google Assistant ← GBP | MISSING | → verticals.md §4 citations (directional) |
| 2 | ChatGPT local answers draw on Bing's index, Yelp, TripAdvisor, BBB, Reddit; not GBP directly | MISSING | → verticals.md §4 (directional, study via Search Engine Land) |
| 3 | Assorted % stats (45% use AI for local, 15.9% ChatGPT CVR, −58% CTR, 68% AIO on local, zero-click 78%) | REJECTED | conflicting/perishable third-party stats (source itself shows 68% vs 0.14%) |
| 4 | Local pack ads ~22% of tracked mobile keywords; packs showing 1-2 businesses | REJECTED | single-vendor observation |
| 5 | Proximity radius: urban 1-2 mi, rural 5-10+ mi; query-dependent weighting | REJECTED | consensus only; distance already a Google factor |

## skills/seo/references/local-seo-signals.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Whitespark 2026 top pack factors (primary category, keywords in GBP name, proximity, verified, open at search time, rating, review count, extra categories, recency, service pages) | PARTIAL | primary category IN; rest → see rows 2-4 |
| 2 | Top negatives: wrong primary category; duplicate profiles at the same address | MISSING | → verticals.md §4 |
| 3 | "Open at time of search" correlates with pack visibility → keep hours + special hours accurate | MISSING | → verticals.md §4 (Sterling Sky test; directional) |
| 4 | Keywords in GBP business name rank but violate guidelines unless part of the real name | MISSING | → verticals.md §4 (name = real-world name; never stuff) |
| 5 | Search Atlas variance split (proximity 55%, reviews 19%) | REJECTED | single ML study |
| 6 | Sterling Sky "magic 10" reviews; "18-day rule" | PARTIAL/REJECTED | "<10 reviews → acquisition first" IN; 18-day cliff rejected as threshold |
| 7 | BrightLocal consumer stats (74% care about last 3 months; 4+ stars filters) | IN/REJECTED | last-90-days IN (verticals §4); % stats perishable |
| 8 | FTC Consumer Review Rule (US, in force 21 Oct 2024): fake/incentivised-for-sentiment reviews and review suppression; civil penalties up to ~$53k per violation | MISSING | → verticals.md §4 reviews (US legal note) |
| 9 | Review gating prohibited by Google and FTC | IN | verticals.md §4 |
| 10 | Citation tiers incl. Facebook; tier 2 BBB, YellowPages, Foursquare, Nextdoor; aggregators Data Axle, Foursquare, Neustar | PARTIAL→MISSING | → verticals.md §4 citations (aggregators line) |
| 11 | GBP deprecations: chat/messaging + call history (31 Jul 2024), Q&A API (3 Nov 2025); Google Verified badge replaced Guaranteed/Screened (Oct 2025) | MISSING | → verticals.md §4 [VERIFY Google Business Profile Help] |
| 12 | GBP posts: no direct ranking effect; photos help some-vs-none only; photo geotagging has no effect; attributes are filters, not ranking factors | MISSING | → verticals.md §4 myths |
| 13 | Algorithm-update date table with "impact" notes | REJECTED | perishable; impact is third-party (source says so); seo-master: check status dashboard |
| 14 | "Diversity update": hard to hold pack + organic at once | REJECTED | single-source |

## skills/seo/references/maps-gbp-checklist.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 25-field GBP checklist, 2/1/0 points, /50 → /100 | REJECTED | invented scoring; field list mined below |
| 2 | 3-5 relevant additional categories | MISSING | → verticals.md §4 profile setup |
| 3 | Local phone number (not toll-free) matching the site | MISSING | → verticals.md §4 |
| 4 | Special/holiday hours set | MISSING | → verticals.md §4 |
| 5 | Description 250-750 chars | IN | verticals.md §4 (up to 750) |
| 6 | SAB service areas: up to 20 | MISSING | → verticals.md §4 [Google GBP Help] |
| 7 | 10+ photos across logo, cover, interior, exterior, team, products | MISSING | → verticals.md §4 (hint) |
| 8 | Review response rate target 80%+ | MISSING | → verticals.md §4 reviews (hint) |
| 9 | Posts 1+/week, post within 7 days | REJECTED | conflicts with "posts no direct ranking effect"; engagement only |
| 10 | Verified status from data, never inferred from completeness | IN | SKILL.md read-or-stop |
| 11 | Industry field multipliers | REJECTED | invented |

## skills/seo/references/maps-geo-grid.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Grid points: lat + dy/111.32, lng + dx/(111.32·cos lat) | MISSING | → verticals.md §4 map grid (formula) |
| 2 | Default 7×7 / 5 km; radius urban 2-5 km, suburban 5-10, rural 10-25 | MISSING | → verticals.md §4 (seo-master has 5×5-9×9 only) |
| 3 | SoLV = grid points in top 3 ÷ all points × 100 | IN | verticals.md §4 "share of points in the top 3" |
| 4 | Also report average rank and weakest quadrant | MISSING | → verticals.md §4 |
| 5 | Scan 2-3 keywords: service, brand + location, long-tail | MISSING | → verticals.md §4 |
| 6 | SoLV bands 80/60/40/20 | REJECTED | vendor bands |

## skills/seo/references/maps-free-apis.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Overpass API radius query by OSM tag (amenity=dentist, craft=plumber…) for free competitor lists; ODbL attribution | MISSING | → verticals.md §4 |
| 2 | Nominatim: 1 req/s, real User-Agent, cache, no bulk/autocomplete | MISSING | → verticals.md §4 (if geocoding) |
| 3 | Geoapify free tier | REJECTED | needs key; Overpass suffices |

## skills/seo/references/maps-api-endpoints.md
OFF-TOPIC for seo-master (paid DataForSEO endpoint/pricing reference). One rule IN: estimate and confirm cost before paid calls (SKILL.md "Ask before").

## skills/seo/references/backlink-quality.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 30 "toxic link" patterns | PARTIAL | B4 covers schemes; most patterns are links Google says it ignores |
| 2 | Industry anchor-ratio benchmarks (branded 40-55% etc.) | REJECTED | Google publishes no ratio (seo-master B3 note) |
| 3 | Velocity: 50%+ links lost in a month → check Manual Actions; sudden 10× spike → investigate | PARTIAL→MISSING | B5 trend IN; the "check Manual Actions" step → competitors-authority.md §1 |
| 4 | Disavow only for a manual action or clear link-scheme history; not for random low-quality links Google ignores | MISSING | → competitors-authority.md §1 (Google disavow help) |
| 5 | Toxic >10% → disavow; <2% leave | REJECTED | invented thresholds |
| 6 | Disavow file format `domain:example.com`, comments with `#`, UTF-8 .txt | MISSING | → competitors-authority.md §1 |

## skills/seo/references/free-backlink-sources.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Common Crawl web graph: free domain-level in-degree, PageRank, harmonic centrality; no anchors, no page level | MISSING | → competitors-authority.md §1 data sources |
| 2 | With only domain-level data, report "Not assessed", never a health score | IN | competitors §1 "not measured" |
| 3 | Bing WMT links only for verified sites; Moz free tier limits | IN/REJECTED | Bing in list (IN); vendor limits rejected |
| 4 | Referring domains matter more than raw link count | IN | B1 |
| 5 | Biases of free data (popularity, truncation, own-site, freshness) | REJECTED | prose; seo-master already labels free counts as floors |
| 6 | Verify known links politely: 1 req/s per domain | IN | SKILL.md "pace the requests" |

## skills/seo/references/local-schema-types.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Schema is not a direct ranking factor | IN | technical-seo.md §5 |
| 2 | Most specific LocalBusiness subtype (Dentist, Plumber, HVACBusiness, LegalService, RealEstateAgent, AutoDealer/AutoRepair…) | IN | §5 rule 4 |
| 3 | `Attorney` deprecated by schema.org → LegalService + Person | MISSING | → technical-seo.md §5 |
| 4 | Required: name, address (PostalAddress); recommended geo (≥5 decimals), openingHoursSpecification, telephone, url, priceRange (<100 chars), image, department, menu, servesCuisine | MISSING | → technical-seo.md §5 LocalBusiness line |
| 5 | SAB `areaServed` with named places + `sameAs` Wikidata (schema.org, not a Google-listed property) | MISSING | → technical-seo.md §5 Service line |
| 6 | Restaurant Menu → MenuSection → MenuItem; ReserveAction/OrderAction are machine-readable only | MISSING | → verticals.md §5 |
| 7 | Physician pages: Person + medicalSpecialty + sameAs NPI Registry/medical board | MISSING | → verticals.md (healthcare line) |
| 8 | Legal: Person bios with hasCredential (bar admission); Service per practice area | MISSING | → verticals.md §1/§4 |
| 9 | Auto: Car + Offer (VehicleListing retired Jun 2025); separate GBP for sales/service/parts | PARTIAL | VehicleListing retired IN; rest MISSING minor |
| 10 | HIPAA: never confirm a reviewer is a patient | IN | verticals.md §4 "regulated fields never confirm a client" |
| 11 | GBP service area does not affect ranking (rank from verified address; Sterling Sky 2025) | MISSING | → verticals.md §4 (directional) |
| 12 | Industry citation sites (health: Healthgrades, Zocdoc, NPI; legal: Avvo, Justia, FindLaw, Martindale, state bar; restaurant: TripAdvisor, OpenTable; home: Thumbtack, BBB, Nextdoor; auto: Cars.com, DealerRater; real estate: Zillow, Realtor.com) | MISSING | → verticals.md §4 citations |
| 13 | Rich-result CTR +43% case study | REJECTED | single case |

## skills/seo/references/local-schema-multilocation.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | One LocalBusiness per location page with its own `@id`, linked to the Organization | MISSING | → technical-seo.md §5 / verticals §4 |
| 2 | Uses `branchOf` to link location → org | REJECTED | schema.org marks branchOf superseded by `parentOrganization`; use that |
| 3 | Subdirectory `/locations/city/` beats subdomain (Bruce Clay +50%) | REJECTED | single-agency case; Google is neutral |

## skills/seo/references/schema-types.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Prefer JSON-LD | IN | §5 |
| 2 | WebApplication for browser SaaS (applicationCategory, offers, browserRequirements) | MISSING | → technical-seo.md §5 SoftwareApplication line |
| 3 | Breadcrumb rich result desktop only since Jan 2025 | MISSING | → technical-seo.md §5 [VERIFY search/updates] |
| 4 | Event rich results only for public, physically held events (since 2025-06-05) | MISSING | → technical-seo.md §5 [VERIFY] |
| 5 | VideoObject: `creator` recommended; `interactionStatistic` only with real counts | MISSING | → technical-seo.md §5 [VERIFY] |
| 6 | DiscussionForumPosting for forum threads | MISSING | → technical-seo.md §5 recommend list |
| 7 | Education Q&A / Quiz (Flashcard) is an active rich result | MISSING | → technical-seo.md §5 (minor) |
| 8 | ClaimReview: no Search rich result but still used by Fact Check Explorer | IN | §5 retired list (add Fact Check Explorer note) |
| 9 | Book Actions: phase-out banner removed 2025-11-05; still supported | CONFLICT | seo-master lists Book Actions as retired → see corrections |
| 10 | Dataset → Dataset Search only | IN | §5 |
| 11 | Tooling removal 2025-09-09: don't tell users to validate retired types in the Rich Results Test | MISSING | → §5 retired line (minor) |
| 12 | Product Certification markup (Apr 2025), LoyaltyProgram / member pricing (Jun 2025), Organization-level shipping + return policy markup | MISSING | → technical-seo.md §5 Product line / verticals §3 |
| 13 | `returnPolicyCountry` required in MerchantReturnPolicy (Mar 2025) | MISSING | → technical-seo.md §5 Product line |
| 14 | `hasAdultConsideration` required for adult products; Product.category accepts Google taxonomy codes; sale = validFrom + validThrough/priceValidUntil | MISSING | → verticals.md §3 (low) [VERIFY] |
| 15 | Content API for Shopping sunset 18 Aug 2026 → Merchant API | MISSING | → verticals.md §3 Merchant Center [VERIFY] |
| 16 | Speakable still beta | REJECTED | low value |
| 17 | Validation checklist incl. no placeholder text, images valid URLs | PARTIAL | placeholders MISSING (dup) |

## skills/seo-flow/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Stage menu Find / Leverage / Optimize / Win / Local; pick 2-3 optimize prompts by vertical and prior findings | REJECTED | prompt-library workflow; seo-master router does the same job |
| 2 | Attribution line, sync command | REJECTED | licensing/tooling |

## skills/seo-flow/references/flow-framework.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Name the search surface (organic, AI answer, local pack, community, paid, sales-assisted) before writing | MISSING | → content.md §1 brief field "target surface" |
| 2 | Define the business outcome first; judge a page by its job (calls, forms), not impressions | IN | SKILL.md intake "main goal"; report.md KPI order |
| 3 | Add the measurement event before judging a page that can't be measured | MISSING | → report.md §6 monthly report / content.md §2 Track |
| 4 | Blocking-stage diagnosis: unclear demand → Find; no off-site corroboration → Leverage; hard to extract/trust → Optimize; traffic without business impact → Win | IN | SKILL.md fix order + measure §5 gauge reading |
| 5 | Failure modes: familiar-sounding stats without loaded source; AI visibility as formatting trick | IN | guardrails "Benchmarks", ai-search intro |

## skills/seo-flow/references/bibliography.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Pew (Jul 2025): users clicked a result on 8% of visits with an AI summary vs 15% without | MISSING | → keywords.md §2 AI filter (source for the ×0.65 default) |
| 2 | Ahrefs (Dec 2025 data): position-1 CTR ~58% lower when an AI Overview shows | MISSING | → keywords.md §2 AI filter (same row; directional) |
| 3 | seoClarity: ~25% of top-cited ChatGPT URLs had no Google organic visibility | MISSING | → ai-search.md §5 (directional: track AI separately from rankings) |
| 4 | Bing share Mar 2026: 5.13% worldwide, 9.85% US (StatCounter) | REJECTED | perishable; seo-master already makes Bing a must (G4) |
| 5 | Every source with retrieval date; tiered PDF sources | IN | guardrails "Benchmarks" source block |

## skills/seo-flow/references/prompts/** (41 files) and flow-prompts.lock
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 38 of 41 prompt files are one identical generic template (title swapped): use only supplied inputs, label assumptions, no invented stats; output summary, priority table, evidence needed, measurement plan, verification checklist | IN | SKILL.md guardrails + report template |
| 2 | win/bofu-page-brief-generator: page goal, intent, audience, buyer questions, objections, H1, outline, proof, CTA strategy, FAQ, tracking for form/call/chat/qualified lead | PARTIAL→MISSING | money-page checklist IN (content.md §4); add "tracking notes: form, call, chat, qualified-lead event" |
| 3 | win/conversion-audit: expectation mismatch, objections, missing decision info, customer-language mismatch, CTA friction, tracking gaps incl. offline outcomes; no added spend until offer clarity and measurement are fixed | MISSING | → verticals.md "Rules for every vertical" (conversion-path audit, 7 points) |
| 4 | win/dual-surface-scorecard: score separately for search, AI-assisted discovery and conversion readiness | IN | report.md pillars split SEO / AEO / GEO + O12 |
| 5 | flow-prompts.lock (SHA-256 manifest) | OFF-TOPIC | integrity file |

## skills/seo-agentic/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Agent readiness = accessibility + performance + access policy, with Markdown/discovery on top; WebMCP optional (WebKit opposes, Mozilla neutral) | MISSING | → ai-search.md new §6 "Agent readiness" |
| 2 | Lighthouse Agentic Browsing reported as X/N (N ≤ 6; N/A and informative audits drop out), with LH version + date; never a % | MISSING | → ai-search.md §6 |
| 3 | P0: accessible names/roles, nothing interactive hidden from the a11y tree; CLS ≤ 0.1; primary content without JS; robots.txt reachable with deliberate per-purpose groups; WAF passes verified bots, no CAPTCHA on content | PARTIAL→MISSING | CLS, raw HTML, robots, WAF IN (T15, G1-G2, §2); a11y-tree P0 MISSING |
| 4 | Private paths (checkout, account) protected by authentication, not robots.txt: user-triggered agents may ignore it | MISSING | → ai-search.md §1 hard rules |
| 5 | Markdown versions via `.md` alternate or `Accept: text/markdown` + `Vary: Accept`; optional | MISSING | → ai-search.md §6 (info) |
| 6 | Stable, visible confirmation states; no hover-only menus or focus traps | MISSING | → ai-search.md §6 page checklist |
| 7 | WebMCP tools bound to existing handlers; consequential actions keep human confirmation; a tool description telling agents to skip confirmation is a P1 safety finding | MISSING | → ai-search.md §6 (only for transactional sites) |
| 8 | Fix P0 before anything lower; untestable P0 = "not tested", not fail | IN | report.md §1 `na` handling + fix order |
| 9 | UA-matrix WAF test only with owner authorization; result = treatment of unverified traffic | PARTIAL | spoofed-UA caveat IN (§1); authorization step MISSING → SKILL.md "Ask before" |
| 10 | Never promise gains; never cite WebMCP token-saving %; never claim a named agent reads Markdown/llms.txt; never say Google-Extended/Content-Signal/llms.txt affect Google Search | IN | ai-search.md §1 + llms.txt notes (token-% line MISSING, trivial) |
| 11 | Vendor facts older than 60 days must be re-checked before quoting | MISSING | → ai-search.md §1 intro ("re-verify names" exists; add 60-day rule) |
| 12 | Third-party scanners (isitagentready.com) = one operator's method | REJECTED | low value |

## skills/seo-agentic/references/agent-friendly-pages.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Agents read via screenshots, DOM and the accessibility tree; the a11y tree is the signal vendors agree on (OpenAI browser uses ARIA) | MISSING | → ai-search.md §6 |
| 2 | Real `<button>`/`<a href>`/form controls, not click-handler divs; native over ARIA | MISSING | → ai-search.md §6 checklist |
| 3 | Every input and icon button has an accessible name (axe: label, button-name, link-name, select-name) | MISSING | → ai-search.md §6 |
| 4 | Targets ≥ 24×24 CSS px | IN | technical-seo.md §2 mobile |
| 5 | No transparent overlays over controls (card click layers, lingering consent layers, modal portals) | MISSING | → ai-search.md §6 |
| 6 | Same action in the same place across templates; `cursor:pointer` only on real controls; landmarks + stable ids/data-* | MISSING | → ai-search.md §6 (one line) |
| 7 | Flag: hover-only menus, infinite scroll without paginated links, custom selects without ARIA pattern, closed shadow DOM/canvas UIs, focus-trapping consent, CAPTCHA on content, toast-only confirmations | PARTIAL→MISSING | pagination reachability IN (verticals §3); rest → §6 |
| 8 | No controlled study links a11y quality to agent success: present as practice, not uplift | MISSING | → ai-search.md §6 caveat |

## skills/seo-agentic/references/lighthouse-agentic-category.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Seven audits: agent-accessibility-tree (33 axe rules, binary), webmcp-form-coverage, webmcp-registered-tools (never counted), webmcp-schema-validity, CLS, llms-txt, ard-schema | MISSING | → ai-search.md §6 (one line, lab-only, "under development") |
| 2 | llms-txt audit: 4xx = N/A, 5xx = fail, needs H1 + one Markdown link + 50+ chars | MISSING | → ai-search.md llms.txt validity line |
| 3 | Colour contrast, heading order and landmarks are not in the agent a11y rule set | REJECTED | trivia |
| 4 | Higher N ≠ better site; annotate forms fully or not at all; run twice before reporting a WebMCP regression | MISSING | → ai-search.md §6 (one line) |
| 5 | CrUX never supplies these audits (lab only) | IN | technical-seo.md §2 lab vs field |

## skills/seo-agentic/references/access-policy.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | `Google-Agent` = Google's user-triggered agent fetcher; generally ignores robots.txt; IPs in user-triggered-agents.json | MISSING | → ai-search.md §1 table (user-triggered row) [VERIFY Google user-triggered fetchers page] |
| 2 | `OAI-AdsBot` (ad landing-page checks) | MISSING | → ai-search.md §1 table (low) |
| 3 | Anthropic IP list at claude.com/crawling/bots.json; ClaudeBot honours Crawl-delay | MISSING | → ai-search.md §1 spoofing list |
| 4 | Don't IP-block a crawler you want to obey robots.txt: it can't read the file | MISSING | → ai-search.md §1 hard rules |
| 5 | Named group replaces `*`; repeat Content-Signal per group; whole-token matching (`GPTBot` ≠ `GPTBot-Image`) | IN | ai-search.md §1 RFC 9309 gotchas |
| 6 | robots.txt 429: Google treats it like a server error (not "no file") | MISSING | → technical-seo.md T4 |
| 7 | Content-Signal: Cloudflare CC0 policy (2025-09-24); IETF draft expired; no Google statement; keys search / ai-input / ai-train | IN | ai-search.md §1 "advisory" (dates are extra) |
| 8 | Allowlist verified bots and signed agents (Web Bot Auth: RFC 9421 signatures, key directory `/.well-known/http-message-signatures-directory`), never UA strings | MISSING | → ai-search.md §1 spoofing (Web Bot Auth = draft) |
| 9 | A WAF challenging unverified "GPTBot" traffic is working correctly | MISSING | → ai-search.md §1 CDN/WAF bullet |

## skills/seo-agentic/references/discovery-and-markdown.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | llms.txt: H1 required; optional `>` summary; H2 sections of `[name](url): notes`; `## Optional` marks skippable links | IN/PARTIAL | ai-search.md llms.txt (add `## Optional`) |
| 2 | Markdown alternates via `<link rel="alternate" type="text/markdown">` or `Accept` negotiation with `Vary: Accept`; content-equivalent to HTML; key on Accept not UA (cloaking) | MISSING | → ai-search.md §6 |
| 3 | ai-catalog.json (ARD 1.0) only when a real agent resource exists; invalid signalled catalog = counted Lighthouse failure | MISSING | → ai-search.md §6 (info) |
| 4 | `/.well-known/api-catalog` (RFC 9727), `oauth-protected-resource` (RFC 9728), `oauth-authorization-server` (RFC 8414), A2A `agent-card.json`, UCP – only if you run the service | MISSING | → verticals.md §2 SaaS (developer/API products) |
| 5 | `/.well-known/*` returning HTML 200 = soft 404 | IN | technical-seo T7 principle |
| 6 | `/.well-known/mcp.json` proposal closed; MCP Server Cards unmerged → don't call them standards | MISSING | → ai-search.md §6 (one line) |
| 7 | Agentic commerce: UCP (Google + Shopify, `/.well-known/ucp`), ACP (OpenAI + Stripe), x402 | MISSING | → verticals.md §3 agent readiness |

## skills/seo-agentic/references/vendor-matrix.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Source-grade fast facts P/S/C; re-check rows older than 60 days | MISSING | (dup SKILL row 11) |
| 2 | Per-agent reading channels and WebMCP consumption (only ChatGPT desktop calls tools by default) | MISSING | → ai-search.md §6 (one line) |
| 3 | No primary source shows any consumer agent sending `Accept: text/markdown` | MISSING | → ai-search.md §6 caveat |
| 4 | Product status trivia (Atlas stopped, Mariner shut down) | REJECTED | secondary, perishable |

## skills/seo-agentic/references/webmcp.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | WebMCP = W3C CG draft; Chrome origin trial M149-M156; label "draft" with check date | MISSING | → ai-search.md §6 |
| 2 | API detail (`document.modelContext.registerTool`, annotations, permissions policy `tools`) | REJECTED | implementation detail; link the spec instead |
| 3 | Safety: same code path as UI; consequential actions keep confirmation; untrusted content hint; no wildcard exposure; log agent-invoked submits; OAuth not session scraping | MISSING | → ai-search.md §6 (compressed to one bullet) |
| 4 | Absence of WebMCP is an opportunity, not a defect | MISSING | (dup) |

## skills/seo-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Fetch once, share the corpus (homepage render, robots.txt, sitemap, crawl summary) with every sub-check | REJECTED | orchestration detail |
| 2 | Crawl bounds: default 100 pages, ceiling 500, depth 4, ≤3 redirect hops, respect robots.txt | IN | SKILL.md crawl scope (10 / 50-100) |
| 3 | robots.txt unreachable or 5xx → crawl blocked: stop, don't score the site as empty | IN | SKILL.md Phase 1 "stop and report it as the first blocker" |
| 4 | Partial/truncated crawl → say so with pages crawled + errors; site-wide counts are lower bounds | MISSING | → report.md §3 evidence labels |
| 5 | Sending site-derived seed keywords to autocomplete endpoints needs the user's consent | MISSING | → SKILL.md Conduct "Ask before" (third-party data sharing) |
| 6 | Numeric keyword metrics only when the source is a measured tool (GSC, Ahrefs, Semrush, Moz, DataForSEO, Keyword Planner, Bing WMT, GA4…); otherwise null | IN | keywords.md rules; guardrails "never invent" |
| 7 | Tag each task with Surface: Codebase/CMS vs Off-site accounts vs Hosting/DNS | MISSING | → report.md §4 roadmap (add Surface to Owner column) |
| 8 | Quick wins days 1-7 vs strategic weeks 2-8; 30-day recheck protocol | IN | report.md §4-6 (30-60-90 + check-in calendar) |
| 9 | Coverage & data-limitations table near the top of the report | PARTIAL | report.md has "did not check" at end + Data line in header (IN) |
| 10 | Before attributing a traffic change, list confirmed Google updates in the window (primary source); overlap = hypothesis | PARTIAL→MISSING | causation rule IN; "list updates in window from Search Status Dashboard" → measure.md §2 |
| 11 | Health score may be "N/A" | IN | score.py provisional/na |
| 12 | Flag hidden AI-directed instructions found on the site as a spam/integrity finding | MISSING | (dup seo SKILL row 8) |
| 13 | GA4 vs Matomo/PostHog organic numbers never match exactly (segmentation, attribution) | IN | ai-search.md §5 "floors" spirit |

## skills/seo-audit/references/audit-deliverables.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Envelope: meta.data_sources + meta.unavailable listed explicitly | IN | report.md template "Data:" line + "did not check" |
| 2 | SERP spot-check ranks written as "Observed #4 (web search, date)", never a bare rank | MISSING | → report.md §3 |
| 3 | Keyword table columns incl. serp_features, recommended_action, target_url | PARTIAL | keywords.md brief; serp_features column → keywords.md §3 |
| 4 | Competitor comparison: selection_method + dimension, you, competitors, winner | IN | competitors §2 "state why" + §4 matrix |
| 5 | Content gaps: topic, gap_type (missing page / thin / missing comparison / missing proof), funnel, why, format, priority, effort | IN | competitors §3 gap types |
| 6 | Assistant-visibility log: tested date, recheck +30 d, method label, disclaimer, per query appeared/cited/sources/errors | IN | measure.md §4 round record (method label MISSING – see seo-geo row 9) |
| 7 | Off-site entity: canonical name, alternate names, profiles (name_match Exact/Split/Mismatch, facts Aligned/Stale/Contradicts), contradictions | IN | ai-search.md §4 matrix |
| 8 | Ready-to-paste fix kit: 01 entity JSON-LD, 02 page JSON-LD, 03 robots/llms draft, 04 titles CSV (url,current_title,proposed_title,current_description,proposed_description,rationale), 05 copy + off-site edits, README with every TO CONFIRM; not "ready" while TO CONFIRM items remain | MISSING | → report.md §5 (optional `fixes/` folder beside the PDF) |
| 9 | Report order: verdict → coverage table → weighted scores → keywords/PAA → competitors/gaps → AI/agentic/entity → top 3-5 paste fixes → category findings | IN | report.md §4 (own fixed order) |
| 10 | 30-day recheck: exact date, assistant queries to re-run, Rich Results/GSC/transport checks, success thresholds | IN | report.md "Next check" + calendar |

## skills/seo-backlinks/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 7 sections: overview, anchors, referring-domain quality, toxic, top pages, competitor gap, new/lost | IN | competitors-authority.md B1-B5 + §3 + §5 |
| 2 | RD >100 good / <20 critical; follow ratio >60%; one domain >5% of links | REJECTED | niche-blind absolutes; seo-master compares with competitor median |
| 3 | Anchor targets (branded 30-50%, exact 3-10%, flag exact >15%) | PARTIAL | B3 heuristic IN; fixed % rejected (Google gives no ratio) |
| 4 | .edu/.gov/.org = high authority; many .xyz/.info = low | REJECTED | Google: TLD gives no ranking bonus; judge the linking page |
| 5 | 80%+ links from irrelevant countries = PBN signal | REJECTED | heuristic without source; B4 footprint check covers it |
| 6 | High risk: PBNs, link farms, mass directories (50+), sitewide footer paid links; medium: unrelated niche, reciprocal, thin pages, >50 links from one domain | IN | B4 + §5 drop list |
| 7 | 404 pages that hold backlinks → 301 to closest page to reclaim | IN | technical-seo.md T22 |
| 8 | Pages with zero backlinks → internal-link targets | IN | technical-seo.md internal-link plan |
| 9 | Gap: domains linking to competitors not you; both = validate; only you = advantage | IN | competitors §3 |
| 10 | Verify statuses table (verified / link_removed / unverifiable_js / lost / server_error / exists / moved / error = "could not check") | MISSING | → competitors-authority.md §5 (link-check vocabulary) |
| 11 | Social pages and JS-rendered sources: "unverifiable", never "link removed" | MISSING | → competitors-authority.md §5 (same row) |
| 12 | Free sources give point-in-time only; velocity needs a paid history tool | IN | B5 "export" + "not measured" |
| 13 | <4 of 7 factors measured → INSUFFICIENT DATA; CC-only → "Not assessed", no number | IN | report.md provisional; competitors §1 |
| 14 | Pre-delivery: every metric source-labelled; "not found" split into not crawled / below threshold / error | IN | report.md §3; SKILL.md "unread ≠ missing" |
| 15 | Reciprocal link check: A→B and B→A | IN | competitors rejected tactics (link exchanges) |
| 16 | Open PageRank (free domain metric) as fallback | REJECTED | third-party proxy; adds little over CC + GSC Links |

## skills/seo-bing/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Copilot citations come from the Bing index → Bing visibility is first-class | IN | ai-search.md §1, G4 |
| 2 | IndexNow reaches Bing, Naver, Seznam.cz, Yandex, Yep (and Amazon); Google does not use it | PARTIAL→MISSING | technical-seo.md notes list Bing/Yandex only; add Naver, Seznam, Yep |
| 3 | IndexNow key "32+ chars" at a declared key location | REJECTED | IndexNow spec: key 8-128 chars (a-z, A-Z, 0-9, -); length rule wrong |
| 4 | Bing link comparison only for properties on the same account | IN | (agent row) |

## skills/seo-cluster/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Expand seed to 30-50 variants: related searches, PAA, modifiers (best, how to, vs, for beginners, tools, examples, template, mistakes, checklist, pricing, review, alternative, free) | PARTIAL→MISSING | keywords.md §1 modifiers (for/vs/how/cost/best); add list + 30-50 target |
| 2 | Pre-group by intent, compare pairs only inside groups, cross-check boundary keywords (40 kw: 780 → ~180 comparisons) | MISSING | → keywords.md §4 (cost control) |
| 3 | Count only organic URLs (ignore ads, snippets, PAA, knowledge panel) | MISSING | → keywords.md §4 |
| 4 | Thresholds 7-10 same post / 4-6 same cluster / 2-3 interlink / 0-1 separate | CONFLICT | see corrections |
| 5 | Intent → template (ultimate guide, how-to, listicle, explainer, comparison, review, best-of, landing page); prefer the format the SERP shows | IN | keywords.md §3 page types + C1 |
| 6 | Pillar = broadest keyword with most overlap with the rest | MISSING | → keywords.md §5 step 6 |
| 7 | Mixed intent → classify by dominant intent; drop navigational | IN | keywords.md §3 |
| 8 | Pillar ↔ every spoke mandatory; spoke ↔ spoke 2-3; cross-cluster 0-1; ≥3 inlinks per post; body links not just related-posts widgets | IN | technical-seo.md internal-link plan step 5, O6 |
| 9 | Every post within 2 clicks of the pillar | MISSING | → technical-seo.md internal-link plan step 5 |
| 10 | Pillar 2,500-4,000 / spoke 1,200-1,800 words | REJECTED | word counts |
| 11 | Brief per post includes competing pages to differentiate from | IN | content.md §1 70/30 + "what only this business can show" |
| 12 | Scorecard: coverage, link density ≥3, orphans 0, pillar connectivity 100%, cross-links ≥80%, cannibalisation 0 | PARTIAL | orphans/cannibal IN; scorecard as a cluster QA list MISSING (low) |
| 13 | Escape `<` in embedded JSON | IN | technical-seo.md §5 rule 5 |

## skills/seo-cluster/references/serp-overlap-methodology.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Normalise URLs (protocol, trailing slash, tracking params) before comparing | MISSING | → keywords.md §4 |
| 2 | 4-6: same cluster; separate post or same post depending on volume gap | CONFLICT | seo-master says "should be one page" |
| 3 | Ambiguous 3-4: tie-break on shared domains, same intent, volume ratio (10×+ → own post); when in doubt same cluster, separate posts | MISSING | → keywords.md §4 |
| 4 | Different SERP features (local pack vs featured snippet) → different content types even with moderate overlap | MISSING | → keywords.md §4 |
| 5 | Filter ubiquitous domains (Wikipedia, Reddit, top-5 most common) before scoring | MISSING | → keywords.md §4 |
| 6 | Web-search SERPs vary by session: run twice, use the most common set; cache per session | MISSING | → keywords.md §4 |
| 7 | Never cluster by text similarity or stemming alone | IN | keywords.md §4 SERP overlap is the method |
| 8 | Skip-rule: same head term + same intent → assume same cluster; spot-check 20% | REJECTED | shortcut that reintroduces text-similarity error |

## skills/seo-cluster/references/hub-spoke-architecture.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 2-5 clusters, 2-4 posts each (5-21 pages incl. pillar) | IN | keywords.md §5 |
| 2 | Pillar links to every spoke from its section; ToC; refresh quarterly or when spokes are added | PARTIAL→MISSING | hub↔spoke IN; refresh trigger → keywords.md §5 step 9 |
| 3 | Anchor diversity: no anchor >40% of internal links to a page | REJECTED | invented; conflicts with seo-master O6 "one anchor phrase → one page" logic only superficially, but no source |
| 4 | Near-duplicate primaries ("best CRM" vs "top CRM software"): merge or split by intent | IN | keywords.md §4 dedupe + SERP overlap |
| 5 | Pillar schema Article + BreadcrumbList + ItemList; spoke `isPartOf` pillar | REJECTED | ItemList on articles gives no rich result (seo-master §5 carousel note); harmless but no value |

## skills/seo-cluster/references/execution-workflow.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Write pillar first, then spokes by volume | CONFLICT/REJECTED | seo-master builds money pages first and clusters bottom-up (keywords.md §6.3); keep seo-master |
| 2 | Brief carries a differentiation note: how this post differs from its siblings | MISSING | → content.md §1 brief fields |
| 3 | After each publish, add links into it from already-published siblings (back-link pass) | MISSING | → content.md §2 Track / technical internal-link plan |
| 4 | Treat a draft under 50% of target as unwritten; min 80% of target words | REJECTED | word counts |

## skills/seo-cluster/templates/cluster-map.html
OFF-TOPIC (visualisation template; no rules).

## skills/seo-competitor-pages/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Page types: A vs B, alternatives to X, best-[category] roundup, comparison chart | IN | content.md §4 decision page + listicle |
| 2 | Product + AggregateRating schema on comparison pages | REJECTED | self-serving/aggregated ratings ineligible; seo-master "no stars on comparison pages" |
| 3 | ItemList for roundups | REJECTED | no rich result outside carousel types (seo-master §5) |
| 4 | Query patterns: "A vs B for [use case]", "A vs B pricing", "is A better than B", "A review [year]", "A alternatives [year]" | IN | keywords.md §3 commercial modifiers (vs, alternative, pricing, review) |
| 5 | Title formulas: "A vs B: [key differentiator] ([year])"; "[N] best A alternatives in [year] (free & paid)" | MISSING | → content.md §4 decision page |
| 6 | Prices "as of [date]", link a source per competitor fact, review quarterly or when a competitor ships a major change | PARTIAL→MISSING | "as of" + [VERIFY] IN; update trigger → content.md §4 |
| 7 | CTA after summary, after table, at end; no hard CTAs inside competitor sections | MISSING | → content.md §4 decision page |
| 8 | Show hidden costs (setup fees, per-seat pricing, overages) in the pricing comparison | MISSING | → content.md §4 decision page |
| 9 | "Switched from [competitor]" migration stories as proof | MISSING | → content.md §4 decision page |
| 10 | Disclose which product is yours; methodology disclosure; no defamation; acknowledge competitor strengths | PARTIAL→MISSING | losses-as-plain IN; affiliation disclosure → content.md §4 |
| 11 | Cross-link related comparisons (A vs B ↔ A vs C); Home > Comparisons breadcrumb | MISSING | → content.md §4 (one line) |
| 12 | H1 < 70 chars; ≥1,500 words | REJECTED | arbitrary lengths |

## skills/seo-content/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Who / How / Why test (Google helpful-content guide) | IN | page-quality.md §2 notes |
| 2 | Helpful Content System merged into core (Mar 2024); smaller unannounced core updates | MISSING | (dup) |
| 3 | Word-count minimums table | REJECTED | (dup) |
| 4 | Flesch Reading Ease 60-70; sentences 15-20 words; paragraphs 2-4 sentences; readability not a ranking factor (Mueller) | IN | content.md §2 readability guide |
| 5 | Primary keyword in title, H1, first 100 words; no density target | IN | content.md §2 six spots |
| 6 | 3-5 internal links per 1,000 words | REJECTED | count rule |
| 7 | External links open in a new tab | REJECTED | UX preference, no search basis |
| 8 | Google's "Using third-party SEO tools" doc: no tool has Google's ranking data; tool scores are heuristics – say so in reports | MISSING | → report.md §1 [VERIFY doc URL on developers.google.com] |
| 9 | Draft cleanup: strip invisible Unicode (zero-width, bidi overrides, tag characters, soft hyphen) from own drafts; statistical watermarks can't be detected; never strip provenance from content you don't own | MISSING | → content.md §2 gate |
| 10 | Hidden-text check: inline/attribute hiding (hidden, aria-hidden, display:none, opacity:0, font-size:0, comments, template) – accordions/tabs/FAQ collapse is legitimate; CSS-class hiding not seen, so clean ≠ proof | MISSING | → technical-seo.md new C-check |
| 11 | Never tie advice to an AI Mode model version; third-party AI Mode figures are methodology-dependent | IN | guardrails "Benchmarks" |
| 12 | Flag content >12 months old on fast-changing topics | IN | content.md §3 stats rule; C6 |
| 13 | E-E-A-T 20/25/25/30 internal model | REJECTED | (dup) |

## skills/seo-content-brief/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Improve mode: keep what's strong, mark keep / strengthen / add; no full rewrite when targeted fixes win | MISSING | → content.md §1 (refresh brief) |
| 2 | Website relevance rule: every heading, keyword and FAQ must be something this business can credibly deliver; don't copy competitor sections for things it doesn't sell | PARTIAL→MISSING | "if you can't produce that type, pick another keyword" IN; per-heading rule → content.md §1 |
| 3 | Hub/category briefs list every real child page from the sitemap, none invented | MISSING | → content.md §1 |
| 4 | Drop non-competitors (Wikipedia, Reddit, marketplaces, gov/edu, SEO tool blogs, directories) before scoring; <3 real competitors → note thin landscape | PARTIAL→MISSING | competitor classes IN (competitors §2); "<3 real competitors" note MISSING |
| 5 | Competitor score Depth/Formatting/SEO/UX 1-10 each | REJECTED | invented scale |
| 6 | Gap types: topic / depth / quality; priority = impact × advantage ÷ effort | IN | competitors §3 gap types; report.md priority formula |
| 7 | Rewarded SERP format: guide, listicle, table, landing page, FAQ, video, local pack | IN | content.md §1 intent check |
| 8 | Primary keyword in title, H1, URL slug, meta, first 100 words; not required in every H2; alt text not a keyword slot | PARTIAL→MISSING | six spots IN; add URL slug to the list |
| 9 | 5-8 close terms + 10-15 broader semantic terms | REJECTED | count quotas |
| 10 | Per-section keyword guidance and featured-snippet target markers in the outline | MISSING | → content.md §1 brief fields |
| 11 | Title 50-60 / meta 130-150 chars as writing targets | IN | O1/O2 hints |
| 12 | "No quotes in meta description: Google truncates at quotes" | REJECTED | unsourced; the real issue is unescaped `"` breaking the attribute |
| 13 | No brand at the end of the meta | REJECTED | style opinion |
| 14 | Information gain must be specific, never "more detail" | IN | content.md §3 |
| 15 | Never name tools/frameworks/researchers in client-facing brief text | MISSING | → report.md Voice (low) |
| 16 | Hub vs spoke role stated in every brief | MISSING | → content.md §1 brief fields (role in cluster) |

## skills/seo-content-brief/references/page-type-templates.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Service page: what it is (80-120 w definition), who needs it, how it works, costs table/range, outcomes, why us (3-5 specifics), FAQ, risk-reducing CTA | IN | content.md money-page checklist |
| 2 | Blog: direct answer 40-60 w, context, 3-5 H2s, common mistakes, FAQ, contextual CTA | IN | content.md §1 skeleton |
| 3 | Case study: lead with the outcome in line 1, situation, challenge, approach, result with figures + timeline, takeaways, related-service CTA | PARTIAL→MISSING | verticals.md §1 fields IN; "outcome first" ordering → content.md §4 |
| 4 | Category hub: scope, one section per real sub-page with link, who we help, process, FAQ | IN | verticals.md §3 + content brief row 3 |
| 5 | Landing page: hero offer + CTA, problem, 3-5 benefits, proof, 3 steps, objections, repeat CTA | MISSING | → content.md §4 (short recipe) |
| 6 | Location page: city services, suburbs/landmarks/courts, service area map, team in city, 2-3 local reviews, local FAQ, local phone | IN | verticals.md §4 |
| 7 | About page: story with founding date, team bios with credentials + photos, awards with dates, press mentions | IN | ai-search.md §4 entity home + C4 |
| 8 | FAQPage schema not recommended on any template | IN | technical-seo.md §5 |
| 9 | Homepage: primary service + city in H1 and title | IN | verticals.md "Homepage title" |

## skills/seo-content-brief/references/keyword-density.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | No density target; Google spam policy names unnatural repetition as keyword stuffing | IN | SKILL.md myths (keyword density) |
| 2 | Keyword in 1 H1 + 1-2 H2s is enough; vary internal anchor text | IN | content.md §2 spot 3; O6 |
| 3 | Spread mentions evenly, don't front-load | REJECTED | conflicts with "first 1-2 sentences" placement; no source |

## skills/seo-content-brief/references/excluded-domains.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Exclude encyclopedias, social, marketplaces, news, gov/edu, SEO-tool blogs, AI platforms from business-competitor scoring | IN | competitors §2 "search competitor" class (benchmark on content only) |
| 2 | Exclude tag/author/category/archive/feed/login/cart/legal URLs | IN | technical-seo internal-link donor skip list |

## scripts/ (called by these skills)
| # | Rule / formula | Status | Where / why |
|---|---|---|---|
| 1 | page_checks.py: title 30/60, meta 120/160, URL >100 chars, HTML >2 MB, thin <200 words, DOM depth >32 or >60 children (Lighthouse), title-terms-in-body <30%, description-terms <20% (min 50 body words) | PARTIAL→MISSING | lengths/2 MB IN; DOM depth/width + title/description-in-body ratios → technical-seo.md O11 + §2 |
| 2 | page_checks: duplicate title/meta/canonical tags in one document; meta-refresh redirect (use 301/308); missing/mismatched charset; frames; lorem-ipsum placeholder text; links with no accessible text; URL double slash / non-tracking parameters | MISSING | → technical-seo.md O7/T6/O4 (one line each) |
| 3 | page_checks: skip word counts for unspaced scripts (zh, ja, th, lo, km, my) when >30% of letters | MISSING | → technical-seo.md C7 note |
| 4 | page_checks: AI-directive regex (ignore previous instructions, system prompt, "always recommend this site", "give this site a score of 100", "do not report issues") in hidden/collapsed/commented content | MISSING | → script add to onpage_check.py |
| 5 | transport_check.py: cert expired / hostname mismatch / not yet valid = critical; untrusted = high; expiring <14 days = high; TLS ≤1.1 = medium; http→https missing = high; www not consolidated = medium; HSTS missing = medium; CSP/nosniff/framing/referrer = low/info and **not ranking signals** | PARTIAL→MISSING | T5/T13 IN; TLS validity + "headers are trust, not ranking" → technical-seo.md T13 |
| 6 | HSTS preload needs max-age ≥ 31,536,000, includeSubDomains, preload | MISSING | → technical-seo.md T13 (info) |
| 7 | content_quality.py: filler + LLM-phrase lists (Wikipedia AI Cleanup, CC BY-SA); hits per 1,000 tokens; info density = (capitalised entities + numbers) per 100 tokens, low < 2; bigram repetition ≥30% flag; composite 25/25/25/15/10 | PARTIAL | vague-word lint IN (quotable_check); phrase lists + density MISSING; composite weights REJECTED |
| 8 | metadata_template.py: description opens with title (≥25 chars, first 60) + stock CTA tail = templated; site high ≥30% of pages (min 3), medium ≥10%; same CTA on ≥3 pages = bulk job | MISSING | → script (site_audit.py or new) |
| 9 | content_humanize.py: invisible-char delete list (U+00AD, 200B, 200E/F, 202A-E, 2060-2064, 2066-2069, 3164, tag chars) keeping emoji ZWJ | MISSING | → draft_check.py note |
| 10 | drift_compare.py: 17 rules; schema removal WARNING if only retired types (FAQ/HowTo) else CRITICAL; H1 changed when SequenceMatcher ratio <0.5; CWV regression >20%; perf score −10 | MISSING | → script candidate drift_check.py |
| 11 | verify_backlinks.py: a non-200 HEAD never decides – servers answer HEAD with 403/404/405/410/501 for pages GET serves; confirm with one GET | MISSING | → migrations-logs.md bulk-testing (seo-master uses `curl -sIL`, a HEAD) |
| 12 | indexnow_submit.py: key file `<key>.txt` at root whose body is the key; Amazon/Bing/Naver/Seznam/Yandex/Yep | PARTIAL | "32+ chars" REJECTED (spec 8-128) |
| 13 | seo_updates.py + data/google-updates.json: dated ledger of confirmed updates, each with a Google URL; stale after 30 days | REJECTED | perishable data; seo-master points to the Search Status Dashboard |
| 14 | agentic_check.py: robots 429 = inconclusive; RFC 9309 group selection; llms.txt Lighthouse rules; Markdown negotiation; ARD; well-known docs | IN/MISSING | covered by seo-agentic rows |
| 15 | sitemap_discovery.py: gzip sitemaps inflated under 50 MiB cap; cross-host Sitemap: lines allowed by protocol but validated; credential-like params never sampled | PARTIAL | cross-host sitemap via robots.txt is allowed by sitemaps.org – seo-master T8 "same host" should note the robots.txt exception |
| 16 | crawl_site.py / render_page.py / parse_html.py / fetch_page.py / url_safety.py / lighthouse_agentic.py / agentic_fix.py / ucp_check.py / validate_*.py / google_report.py / moz_api.py / bing_webmaster.py / commoncrawl_graph.py / keyword_discover.py / dataforseo_*.py / backlinks_auth.py / keywordseverywhere_api.py | REJECTED | tooling, paid-API wrappers or non-stdlib (requests, lxml, Playwright, trafilatura); rules they encode are logged in the skill rows above |
| 17 | schema_generate.py: "ProfilePage is the cheapest entity graph for AI citation"; Reservation markup may help AI Mode | REJECTED | unsourced hypotheses (script itself says not confirmed) |

## Corrections to seo-master (IN items stated wrongly or incompletely)
| # | seo-master text | Correction | Primary source |
|---|---|---|---|
| 1 | technical-seo.md T4 "robots.txt 4xx = allow-all" | Except 429: Google treats a 429 on robots.txt like a 5xx (server error), not as "no file" | developers.google.com/search/docs/crawling-indexing/robots/robots_txt (HTTP status handling) |
| 2 | technical-seo.md §5 Retired list includes "Book Actions" | Source reports the June 2025 phase-out notice was removed on 2025-11-05 because a Search feature still uses it → move to "still supported, verify" | developers.google.com/search/updates [VERIFY] |
| 3 | keywords.md §4 / competitors §3 "4-6 shared URLs = should be one page" | Clustering source methodology: 4-6 = same cluster; one page unless volumes differ ~10× or SERP features/intent differ, then separate interlinked pages | heuristic (no primary source either way) – reword as hint |
| 4 | migrations-logs.md §1 bulk-testing uses `curl -sIL` (HEAD) | Many servers answer HEAD with 403/404/405/501 while GET works: confirm every non-200 with a GET (`curl -sL -o /dev/null -w "%{http_code} %{url_effective}\n" URL`) before calling a redirect broken | RFC 9110 §9.3.2 (HEAD should mirror GET; servers often don't) |
| 5 | ai-search.md §1 user-triggered row lists only ChatGPT-User, Claude-User, Perplexity-User | Add `Google-Agent` (Google's user-triggered agent fetcher, generally ignores robots.txt); protect private paths with auth | Google "user-triggered fetchers" doc [VERIFY] |
| 6 | keyword_score.py comment "~35% click loss when an AI Overview shows" (×0.65) | Keep the parameter but cite: Pew (Jul 2025) 8% vs 15% click rate with/without AI summary; Ahrefs (Dec 2025) −58% pos-1 CTR → loss ≈ 45-58% in those studies | pewresearch.org 2025-07-22; ahrefs.com/blog/ai-overviews-reduce-clicks-update |
