# Ledger 05: marketingskills (11 skills) + firecrawl-seo-audit + iannuttall/seo + web-quality-skills + opc seo-geo + SEO-GEO-AEO-Skill + fire-your-seo-agency

Baseline = ~/Desktop/seo-master/skills/seo-master (SKILL.md, 10 refs, 15 scripts), read in full.
Skipped per brief: evals/*.json (tests), images, lockfiles, *.test.ts.

## coreyhaines31__marketingskills/skills/seo-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | web_fetch/curl can't see JS-injected JSON-LD; use rendered DOM / Rich Results Test / SF | IN | technical-seo.md §5 "Markup added by JavaScript is not missing" |
| 2 | Priority order crawl → technical → on-page → content → authority | IN | SKILL.md order of work; technical-seo.md intro |
| 3 | Fastest wins after foundations = pages at positions 8-20 | IN | measure.md §2 striking distance (4-15, watch 16-20) |
| 4 | Sitemap only canonical indexable URLs, referenced in robots.txt, submitted in GSC | IN | T8 |
| 5 | Important pages within 3 clicks | IN | T14 |
| 6 | Crawl budget (large sites): parameters, facets, infinite scroll needs paginated fallback, no session IDs in URLs | MISSING | → technical-seo.md new T-row (infinite scroll + session IDs not covered) |
| 7 | Trailing-slash consistency across links/canonicals/sitemap | MISSING | → technical-seo.md T5/T10 note |
| 8 | CWV LCP<2.5 s, INP<200 ms, CLS<0.1 | IN | technical-seo.md §2 |
| 9 | Mobile: same content as desktop (mobile-first indexing parity), no separate m. site | MISSING | → T19 (content parity not stated) |
| 10 | HSTS header (bonus); valid SSL cert | MISSING (low) | → T13 note |
| 11 | hreflang: self-ref, reciprocal, ISO codes, x-default, targets 200/indexable/canonical | IN | T16 (but T16 says "one x-default" as a must — see correction) |
| 12 | Multiple hreflang methods must agree; a conflicting pair is dropped | IN | T16 "one method only" (stricter; fine) |
| 13 | x-default is recommended, not required | IN-WRONG | T16 lists it as a requirement; correct per Google localized-versions |
| 14 | `<xhtml:link>` children don't count toward 50k; plan 2k-5k URLs/file with full hreflang (50 MB bites first) | MISSING | → T9 |
| 15 | hreflang only on pages with wrong-language traffic; Bing treats hreflang as weak → add `<html lang>` + `content-language` meta | MISSING | → T16 note |
| 16 | Canonical URL must be inside the hreflang set or hreflang is ignored | MISSING | → T16 |
| 17 | Next.js `alternates.languages` omits the self `<xhtml:link>`; add it explicitly | MISSING | → T16 / migrations-logs repo audit |
| 18 | Locale in subdirectories; `?lang=` params not recommended; never hide locale from URL (next-intl `localePrefix:'always'`) | MISSING | → T16 |
| 19 | No IP/Accept-Language negotiation (Googlebot US, no Accept-Language) | IN | T16 |
| 20 | GSC International Targeting report deprecated | MISSING (low) | → T16 note |
| 21 | AI translation not spam per se; translate main content not just chrome; thin locales drag site; don't noindex thin locales, don't create them | MISSING | → T16 note / content.md |
| 22 | Title ~50-60 chars, query first | IN | O1 |
| 23 | Meta description 150-160 chars | IN | O2 (~120-160 as hint) |
| 24 | One H1 per page; multiple H1s = issue | REJECTED | Google: multiple H1s fine (SKILL.md guardrail) |
| 25 | Keyword in first 100 words | IN | content.md §2 six spots / O11 |
| 26 | Images: lazy loading, responsive images, WebP | IN | O5 + §2 fix order (never lazy-load LCP) |
| 27 | Engagement signals (time on page, bounce) as audit items | REJECTED | not documented Google ranking inputs; unmeasurable proxies |
| 28 | Out-of-stock pages mishandled (ecommerce) | IN | verticals.md §3 discontinued |
| 29 | SEOmator: a check it couldn't run stays "not measured", never a pass | IN | score.py na rule |

## .../seo-audit/references/international-seo.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Three hreflang methods equal; conflicting pair dropped | IN | T16 |
| 2 | 67% / 31% / 8.9% hreflang error stats | REJECTED | third-party stats, not needed for a check |
| 3 | Same-language regional duplicates (example.de vs .com/de) may share one preferred canonical; Google may fold near-identical regional pages despite hreflang | MISSING | → T16 (T16 says "no cross-language canonical" but is silent on same-language) |
| 4 | Google ignores hreflang on a URL canonicalised elsewhere | MISSING | merge with seo-audit #16 |
| 5 | Root `/` should be x-default when locales are prefixed | MISSING | → T16 |
| 6 | Split sitemaps by content type, not locale | MISSING (low) | → T9 |
| 7 | Mueller "consistency is the biggest technical factor" (trailing slash) | MISSING | merge with seo-audit #7 |
| 8 | Crawl budget only matters at 1M+ pages or 10k+ changing daily | MISSING | → technical-seo.md §1 notes (Google crawl-budget doc) |
| 9 | Locale signals: local address/phone, currency, local links, GBP | MISSING (low) | → T16 note |
| 10 | Helpful-content system merged into core March 2024, site-wide | IN | implied page-quality §2; fine |

## .../seo-audit/references/title-tags.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Read the SERP first: format, expected modifiers, gap | IN | C1, content.md §1 intent check |
| 2 | Structure query + reason to click + brand-if-it-helps | IN | O1, title rewrites |
| 3 | Brand last; unknown brand adds truncation risk, can drop | IN | O1 |
| 4 | Title pattern table by page type (product, pricing, X vs Y: deciding difference, alternatives N+year, listicle, how-to w/o obstacle, definition, guide, template/tool "Free X (Format)", troubleshooting "How to Fix") | MISSING | → technical-seo.md title rewrites |
| 5 | Only use "free", a year or a number if the page delivers; don't change slug to chase year | MISSING | → O1/O4 |
| 6 | Google rewrite triggers: long, boilerplate-stuffed, misaligned with H1, generic | IN | O1 (partial: boilerplate repetition) |
| 7 | Low CTR at top-5 = title/meta problem; judge after 3-4 weeks | IN | title rewrites (28 days) |
| 8 | Bulk audit table Page/Current/Proposed/Reason; 2-3 options only for money/top-5 pages, one for long tail | IN | title rewrites (3-5 options) — near-dup |

## .../seo-audit/references/rankings-push.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Buckets: striking 8-20 w/ impression floor; weak CTR pos 1-5; near-top 4-7 on revenue query | IN | measure.md §2-3 |
| 2 | GSC logging error 13 May 2025 → 27 Apr 2026 (impressions/CTR/position) | IN | measure.md §1 |
| 3 | Check cannibalisation before touching a page | IN | O8 |
| 4 | Diagnose vs top 3: intent, missing section, freshness, format, links; can't name a reason → it's authority, not on-page | MISSING | → measure.md §2 striking-distance actions |
| 5 | Smallest change; add missing section not a rewrite | IN | measure.md decay REFRESH ladder |
| 6 | Two rounds with no movement → stop editing (intent or authority limit) | MISSING | → measure.md §2 |
| 7 | New-page launch checklist (3+ inlinks, unique title/meta, H1, self-canonical, sitemap, schema, server HTML, indexable, conversion path) | MISSING | → technical-seo.md new "launch checklist" (pieces exist, no checklist) |
| 8 | Request indexing once; repeating doesn't speed it | MISSING | → measure.md §3 URL Inspection |

## .../seo-audit/references/local-seo.md, local-seo-profile-and-citations.md, local-seo-pages-and-measurement.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Separate map pack vs organic diagnosis; record query, date, search location, device | MISSING | → verticals.md §4 |
| 2 | Relevance, distance, prominence; bigger service area doesn't make you nearer | IN | verticals.md §4 |
| 3 | Fix order: wrong/duplicate/suspended profile → contact/visit facts → categories/pages → reviews/citations | MISSING | → verticals.md §4 |
| 4 | SAB: hide address; never publish home address; no profile per city | MISSING | → verticals.md §4 |
| 5 | Name = real-world name, no keywords in GBP name | MISSING | → verticals.md §4 (Google business representation guidelines) |
| 6 | Description: no promos or links | MISSING | → verticals.md §4 |
| 7 | GBP Q&A API discontinued 3 Nov 2025; don't prescribe Q&A seeding | MISSING | → verticals.md §4 |
| 8 | Posts: no posting-frequency ranking claim | MISSING (low) | → verticals.md §4 |
| 9 | Citation cleanup table columns (entity, URL, observed facts, truth, action, status, date); abbreviation isn't a conflict | IN-WRONG | verticals.md says "a missing Ltd counts as a mismatch"; source says compare meaning. Keep strict for entity consistency but don't treat abbreviations as identity conflicts |
| 10 | Correct/merge duplicates before adding listings | MISSING | → verticals.md §4 citations |
| 11 | Neutral review request template; no gating, incentives, scripted wording | IN | verticals.md §4 reviews |
| 12 | Location page contents (details, hours, services there, booking, parking, staff evidence); service-area page says it's a service area | IN | verticals.md §4 pages (partial) |
| 13 | LocalBusiness rich result requires an address; areaServed alone doesn't qualify; never mark up a hidden address | MISSING | → technical-seo.md §5 |
| 14 | Don't import GBP rating into markup | IN | technical-seo.md §5 review snippets |
| 15 | Call tracking: keep canonical NAP number in citations | MISSING | → verticals.md §4 |
| 16 | Measurement table: qualified calls/bookings, profile interactions ≠ sales | IN | verticals.md local-actions + measure.md §3 |

## .../seo-audit/references/ai-writing-detection.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Em dash as "primary AI tell"; overused verbs/adjectives lists | REJECTED | style folklore; Google: AI-assisted not a fail; seo-master "ignore AI-detector scores" |
| 2 | Cut filler/empty intensifiers and marketing adjectives | IN | ai-search.md §3 confident phrasing; quotable_check vague words |

## coreyhaines31__marketingskills/skills/ai-seo/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Check each engine's index first (Google, Bing for ChatGPT/Copilot, Brave for Claude) | IN | ai-search.md intro, G4, G5 |
| 2 | Google: no special markup/files/chunking; don't write separate AI content (scaled content abuse) | IN | ai-search.md intro |
| 3 | Query fan-out: cover 5-10 related sub-queries, one owning page per fact family | IN | A7 (fan-out coverage) |
| 4 | Query types by awareness stage (problem/solution/product/most aware); keep only revenue prompts; collapse wording variants | IN | measure.md §4 layers + Brand/Category |
| 5 | Wrong/vague AI fact → fix the page that should state it; absent → cited sources = PR target list | IN | measure.md §4 next action |
| 6 | `meta-webindexer` = Meta AI search crawler (allow); `meta-externalfetcher` user fetch, may bypass robots; `facebookexternalhit` link previews | MISSING | → ai-search.md §1 bot table (verify on developers.facebook.com/docs/sharing/webmasters/web-crawlers) |
| 7 | Default one `*` allow rule; a named allowlist silently excludes agent-search APIs (Exa, Tavily, Brave, Parallel); named groups only for deliberate exceptions | MISSING | → ai-search.md §1 note beside allow-all template |
| 8 | GEO per-method ladder (+41% quotes, +31% stats, +28% fluency, −8% stuffing) | REJECTED | seo-master deliberately cites the paper, not a ladder (secondary figures conflict) |
| 9 | Citing sources: 5th-ranked +115%, top-ranked −30% | IN | ai-search.md §3 "largest for lower-ranked" |
| 10 | "Recently updated within 6 months"; quarterly refresh minimum; monthly for ChatGPT | REJECTED | fixed cadences unsourced; seo-master C6 refresh by volatility + honest dates |
| 11 | `/pricing.md` file for agents | REJECTED | no engine documents reading it; A6 visible HTML pricing covers it |
| 12 | OKF `/okf/` bundle | REJECTED | no search/AI signal; experimental |
| 13 | Schema table for AI incl. HowTo, FAQPage | REJECTED | HowTo gone, FAQ retired; no AI schema (technical-seo §5) |
| 14 | Proof as text: testimonials, ratings, customer logos in HTML text, not images or widget scripts ("if you can't select it, an agent may not read it") | MISSING | → ai-search.md A6 |
| 15 | Keep authoritative content ungated (AI can't read gated/PDF-only/form-walled) | MISSING | → A6 (calculator "no email gate" only) |
| 16 | Agents use accessibility tree: label interactive elements, semantic landmarks | IN | verticals.md §3 agent readiness |
| 17 | 3-5 runs per prompt per platform, report rate with n | IN | measure.md §4 (3 runs) |
| 18 | GSC Generative AI performance report: impressions only | IN | ai-search.md §5 |
| 19 | FTC 2024 consumer-reviews rule (16 CFR Part 465) bans fake / brand-run "independent" reviews | MISSING | → verticals.md §4 reviews + SKILL guardrail |
| 20 | Keyword stuffing −8% | IN | ai-search.md §3 "keyword stuffing hurt" |
| 21 | AIO on ~48% of queries, −58% CTR pos 1 | REJECTED | sample-specific vendor stats; keyword AI filter covers it |

## .../ai-seo/references/agent-readiness.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Content in initial HTML; no WAF challenge; real status codes; SPA 200-for-everything | IN | T7, T11, T15, G2 |
| 2 | Throttle with 429 + `Retry-After`, not a challenge page | MISSING | → ai-search.md §1 CDN/WAF bullet |
| 3 | Price only in JSON-LD or hydration payload (annual price behind a toggle) is unseen; repeat every critical fact as visible text | MISSING | → A6 detail |
| 4 | `/cart` and `/checkout` can be WAF-blocked for agent UAs while home passes; curl with ChatGPT-User/Claude-User/Perplexity-User | MISSING | → verticals.md §3 store test |
| 5 | MerchantReturnPolicy / OfferShippingDetails | IN | technical-seo §5 Product |
| 6 | Link discovery files (llms.txt etc.) from pages; 86-100% arrive via links | MISSING (low) | → ai-search.md llms.txt "if present" (vendor data; info only) |
| 7 | Markdown mirror / content negotiation did not change task success | REJECTED as lever | vendor's own experiment found no effect |
| 8 | llms-full.txt, AI Catalog, WebMCP, UCP, MCP/CLI, AgentReady IDs, is-agentic / Frase scores | REJECTED | emerging vendor conventions, not search; no documented citation effect |
| 9 | Fenced, language-tagged code blocks in docs (agents lift code verbatim) | MISSING (low) | → verticals.md §2 SaaS docs |
| 10 | Citation-source volatility: never concentrate on one third-party surface; owned site is the hedge | MISSING | → competitors-authority.md §3 AI gap model note |
| 11 | Prefilled checkout link, skill file for product | OFF-TOPIC | product/conversion, not search |

## .../ai-seo/references/platform-ranking-factors.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Index + crawl + extractable = baseline per engine | IN | ai-search.md |
| 2 | Evidence order: official docs > controlled experiments > observational > case studies | IN | SKILL.md Phase 0 step 3 / benchmarks guardrail |
| 3 | Bing AI Performance report shows **grounding queries** (Bing's rewrite, not the user's prompt); no clicks | MISSING | → measure.md §4 Bing AI Performance |
| 4 | Brave submit-url has no console; confirm via search.brave.com referrals in analytics | MISSING (low) | → G5 |
| 5 | SE Ranking referring-domain correlation for ChatGPT | REJECTED | vendor correlation; B1 covers RDs |
| 6 | Perplexity FAQ schema boost, publishing velocity, PDF priority; Copilot <2 s threshold | REJECTED | unconfirmed third-party claims; contradicts FAQ retirement |
| 7 | Purpose-split robots template (search allow / training disallow / Google-Extended) | IN | ai-search.md §1 template |
| 8 | ChatGPT-User may ignore robots, Perplexity-User generally does | IN | ai-search.md §1 |
| 9 | Claude avoids self-ranked "best X"; prefers juried awards | REJECTED | single anecdote; decision-page honesty rules already IN |

## .../ai-seo/references/content-patterns.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Definition / steps / comparison table / FAQ 50-100 words / listicle blocks | IN | ai-search.md §2 snippet formats (FAQ 40-100) |
| 2 | Pros/cons block + verdict for "is X worth it / should I" queries | MISSING | → ai-search.md §2 snippet formats |
| 3 | Fact-family fan-out matrix: fact family / observed-or-inferred / buyer need / current best source / competitor source / our owning page / gap; one owning page per fact; inferred rows = hypotheses; never a doorway per fan-out | MISSING | → A7 (extends it from a list to a source-owning matrix) |
| 4 | Engine priors: ChatGPT broad vocabulary, Perplexity stays near prompt terms, Copilot compresses to short queries | REJECTED | vendor priors, unverified |
| 5 | YMYL domain tactics: "last reviewed" date, jurisdiction stated, educational-not-advice disclaimer, version numbers on software facts | MISSING | → content.md §2 People / C5 |
| 6 | Voice answer under 30 words | IN | ai-search.md §2 |
| 7 | "Snippets within 2-4 weeks", "1,500-2,500 words optimal" | REJECTED | unsourced; Google has no preferred length |

## .../ai-seo/references/citations-vs-recommendations.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Ladder retrieved → cited → mentioned → recommended | IN | measure.md §4 status values |
| 2 | Shadow rung "recommended against": track framing favorable / neutral / hedged / negative and trace its sources | MISSING | → measure.md §4 status |
| 3 | Self-promo "best X" listicles can feed competitors (69% study); emerging brands: name the leader first honestly, show where you go further | MISSING | → content.md §4 listicle (directional, Amsive 2026) |
| 4 | Test: "if a model ignored our domain, would the web still shortlist us?" | MISSING | → competitors-authority.md §3 AI gap |
| 5 | Citation-mix classes (own / competitor-owned / earned editorial / institutional / PR wire / UGC-social / marketplace-review / unknown) → roll-ups Owned / Earned / Community; follow the mix per engine | MISSING | → measure.md §4 |
| 6 | HDYHAU with "What did you type?" follow-up → real prompts | MISSING | → ai-search.md §5 self-reported |
| 7 | Branded search lift as AI proxy | IN | measure.md §5 |
| 8 | Scrunch 2×, SimilarWeb 2.5×, 9% visible referrals | REJECTED | vendor figures; floors rule covers |

## .../ai-seo/references/format-volatility.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | ChatGPT 5.6 listicle −50.5%, comparison −32.1% | REJECTED | single vendor snapshot; keep as directional at most |
| 2 | DevTools method: Network tab → conversation payload → search `queries` to see ChatGPT's literal fan-out searches; work back from `site:` domains (G2/Gartner) | MISSING | → measure.md §4 (diagnostic; never auto-publish a page per fan-out) |
| 3 | Non-determinism rigor: rates with n, 4/5→3/5 is noise | IN | measure.md §4 |
| 4 | Split causes: technical / comprehension / trust | IN | measure.md §4 next action (equivalent) |

## .../ai-seo/references/prompt-portfolio.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Write the decision first; build from real demand (reported prompts > tool data > research > rewritten search terms) | IN | measure.md §4 |
| 2 | Intent families incl. trust/risk ("Is X legit", "SOC 2"), compatibility/limits, implementation/troubleshooting | MISSING | → measure.md §4 prompt library |
| 3 | Three cohorts: stable core, exploratory, **diagnostic controls** (brand prompt that must always hit, unrelated prompt that must never) | MISSING | → measure.md §4 |
| 4 | Version the portfolio; compare periods only on shared prompts | MISSING | → measure.md §4 freeze rule |
| 5 | Score by buying topic ("competitor 18/25 runs vs us 4") not prompt | MISSING | → measure.md §4 |
| 6 | Multi-turn journeys: 6 stages (define, shortlist, compare, validate, resolve risk, choose); record per turn where you drop off | MISSING | → measure.md §4 |
| 7 | Daily runs ≈ 10×/day within 2 pp (Profound) | REJECTED | vendor; small-set 3-run rule IN |

## .../ai-seo/references/positioning-and-consensus.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Profiles describe same segment/category as About | IN | ai-search.md §4 consistency |
| 2 | Repositioning/rebrand: baseline old + new segment prompts, warn of dip, move off-site first, keep old-segment pages until tracking shows new association | MISSING | → ai-search.md §4 (practitioner sequence) |
| 3 | Ask affiliates to swap a central con for another true one; never ask to remove true criticism | MISSING (low) | → ai-search.md §4 |
| 4 | Invented awards / brand-run review sites | IN | white-hat guardrail |

## .../ai-seo/references/answer-accuracy.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Claim ledger fields (engine+date, prompt, claim, type, verdict, evidence, likely source, severity, owner) | MISSING | → measure.md §4 |
| 2 | 7 verdicts: accurate / incomplete / ambiguous / stale / false / subjective framing / unverifiable | MISSING | → measure.md §4 |
| 3 | Severity × exposure (a medium error in every run of top prompt outranks a rare high) | MISSING | → measure.md §4 |
| 4 | Fix source first: trace → own page with dated fact → profiles → third-party factual correction → retest | IN | measure.md §4 next action (shorter) |
| 5 | Retest window 4-8 weeks | IN-CONFLICT | seo-master says 2-4 weeks; both directional — say "2-8 weeks, depends on recrawl" |
| 6 | Never edit Wikipedia about yourself | MISSING | → ai-search.md §4 layer 4 (Wikipedia COI guideline) |

## .../ai-seo/references/ai-attribution.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Four layers: exposure / immediate / delayed / business outcome, reported separately | MISSING | → measure.md §5 |
| 2 | Delayed windows 1 h / 24 h / 7 d after an exposure change | MISSING | → measure.md §5 |
| 3 | Evaluation designs: holdout > matched > interrupted time series > pre/post | MISSING | → measure.md §4 experiment |
| 4 | Say observation vs association vs causal result | IN | guardrail "moved after, not because" (partial) |
| 5 | AI referrer channel grouping | IN | ai-search.md §5 |

## .../ai-seo/references/content-types.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | SaaS: what/who in first paragraph, specific metrics, visible pricing | IN | verticals.md §2 |
| 2 | Segment/industry pages, real specifics, no name-swap | IN | verticals.md §1 |
| 3 | Docs: numbered steps, prerequisites, expected outcome | IN | verticals.md §2 docs |
| 4 | HowTo schema for docs; GBP Q&A answered | REJECTED | HowTo gone; GBP Q&A discontinued |

## .../ai-seo/references/multilingual-and-commerce.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Language and country are separate configs; native-language prompts, never translated lists | MISSING | → measure.md §4 |
| 2 | Three gap types: translation / information / entity | MISSING | → measure.md §4 |
| 3 | AI shopping fit check: physical consumer goods strong; software/services weak | MISSING | → verticals.md §3 |
| 4 | Track included / headline merchant / among offers separately | MISSING | → verticals.md §3 |
| 5 | Feed, page, schema, marketplace must agree | IN | verticals.md §3 |

## .../ai-seo/references/youtube-ai-citations.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Question/task title, terms spoken aloud, chapters | IN | competitors-authority.md §5 YouTube |
| 2 | Upload corrected captions (product names right); description restates key points as bullets; pinned comment with summary steps + links | MISSING | → competitors-authority.md §5 YouTube |
| 3 | Ungate demos publicly | MISSING (low) | merge with ai-seo #15 |

## .../ai-seo/references/linkedin-ai-citations.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Publish on own site first; LinkedIn version adapted (LinkedIn sets own canonical) | IN | content.md §2 distribution |
| 2 | Check LinkedIn articles for crawler-only noindex (meta + X-Robots-Tag per UA via curl) | MISSING (low) | → content.md §2 distribution |
| 3 | Post's first words = URL slug | MISSING (low) | → content.md §2 |
| 4 | Engagement/follower stats, per-engine LinkedIn shares | REJECTED | dated vendor snapshots |

## .../ai-seo/references/okf.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Ship an OKF bundle | REJECTED | no documented search/AI effect; experimental spec |

## .../ai-seo/references/agent-defaults.md
OFF-TOPIC (which dev-tool vendor coding agents pick; not search). Its one search-relevant rule (no agent-facing instructions that push your product = prompt injection) is IN (content.md house rules, SKILL guardrail).

## coreyhaines31__marketingskills/skills/programmatic-seo (SKILL.md, references/playbooks.md, implementation-platforms.md)
seo-master only forbids scaled abuse (content.md house rules; keywords.md §6.5 "tens, not thousands"); it has no "when pSEO is legitimate" gate.
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Unique value per page; not swapped variables; conditional sections that branch on data | MISSING | → keywords.md new §7 "Pages at scale" gate |
| 2 | Data defensibility: proprietary > product-derived > UGC > licensed > public | MISSING | → keywords.md §7 |
| 3 | Subfolder over subdomain (Google ranks neither higher, but subfolder inherits internal links/structure) | MISSING | → technical-seo.md §3 O4 or keywords §7 |
| 4 | 12 playbooks with patterns + URL shapes (templates, curation, conversions, comparisons, examples, locations, personas, integrations, glossary, translations, directory, profiles) and per-playbook value requirements | MISSING | → keywords.md §7 (one table: pattern → minimum unique value) |
| 5 | Validate pattern demand: aggregate volume, head-vs-tail distribution, trend | IN | keywords.md §2 |
| 6 | Hub-and-spoke, cross-link spokes, breadcrumbs, every page reachable | IN | keywords.md §5, technical-seo §3 |
| 7 | "Noindex very thin variations" | REJECTED | better rule already IN: don't create pages without value (content.md); and international ref says noindex wastes crawl |
| 8 | Separate sitemaps by page type | MISSING (low) | → T9 |
| 9 | Platform must: hold item count for next year, refresh data without full rebuild, server-render, branch on data, per-page noindex/canonical, query related items | MISSING | → keywords.md §7 (checklist) |
| 10 | Launch the 20-50 strongest pages first, confirm they index and rank, then scale | MISSING | → keywords.md §7 / §6 |
| 11 | Post-launch: watch indexation rate (indexed ÷ submitted per sitemap), manual actions | MISSING | → measure.md §3 |
| 12 | Vendor platform table (Webflow/Framer/Ploy limits) | REJECTED | vendor specifics, dated |

## coreyhaines31__marketingskills/skills/schema (SKILL.md, references/schema-examples.md)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Schema.org validity ≠ Google feature eligibility; check the search gallery first; ask which consumer needs the markup | IN | technical-seo §5 type status |
| 2 | FAQ rich results stopped 7 May 2026, docs removed June; HowTo retired 2023; sitelinks search box retired Nov 2024 (WebSite still gives site names) | IN | technical-seo §5 |
| 3 | Don't treat a missing report for a retired type as broken; don't remove unrelated supported markup | IN | §5 "keep existing markup (info only)" |
| 4 | Article "required: headline, image, datePublished, author" | REJECTED | Google Article docs: no required properties (seo-master correct) |
| 5 | Product "required: offers" | REJECTED (partial) | Google: name + one of offers / review / aggregateRating for snippets; merchant listings need offers |
| 6 | SoftwareApplication rich result needs name, offers.price and aggregateRating **or** review | MISSING | → technical-seo §5 type list (Google SoftwareApplication docs) |
| 7 | Event online: `eventAttendanceMode` Online + `VirtualLocation` url; `eventStatus` | MISSING (low) | → technical-seo §5 Event |
| 8 | Escape every `<` as `<` when embedding JSON-LD (Next.js guide) | IN (variant) | §5 rule 5 escapes `</`; `<` is stricter (also stops `<!--`) — suggest switching |
| 9 | Dates ISO 8601, absolute URLs, exact enumerations | IN | §5 rule 1 |
| 10 | Validate with Rich Results Test (supported features) + validator.schema.org | IN | §5 |

## coreyhaines31__marketingskills/skills/site-architecture (SKILL.md + references)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Important pages ≤3 clicks; flag depth ≥4 | IN | T14 |
| 2 | URL: readable, hyphens, lowercase, no dates, no IDs/query params for content, consistent parent, trailing-slash policy | IN | O4 (trailing slash MISSING, see seo-audit #7) |
| 3 | Breadcrumbs mirror URL path; every segment linked except current page | MISSING (low) | → technical-seo §5 BreadcrumbList / O6 |
| 4 | 5-10 internal links per 1,000 words | REJECTED | arbitrary count; seo-master O6 says reader-test beats counts |
| 5 | Architecture deliverable: ASCII tree + URL map (page, URL, parent, nav location, priority) | MISSING (low) | → keywords.md §5 topical map output |
| 6 | Nav links must be crawlable HTML `<a href>`, not JS-only nav (Google link best practices) | MISSING | → O6 |
| 7 | "Header links pass the most PageRank" | REJECTED | unsourced |
| 8 | Subfolder vs subdomain: no Google ranking preference; subfolder shares links/sitemap with less work | MISSING | merge with programmatic-seo #3 |
| 9 | Reverse-proxy subpath checklist: canonical/sitemap/OG show main domain; route assets; noindex the origin hostname only and confirm production responses carry no passed-through noindex; test on staging | MISSING | → migrations-logs.md §1 or technical-seo §1 note |
| 10 | Migration: crawl and save URL/title/meta/canonical/H1/status first; keep URLs if possible; CMS imports often drop routes, metadata, redirects and schema; one-to-one 301s; never all to homepage | IN (mostly) | migrations-logs.md §1; "imports drop metadata/redirects/schema" MISSING (low) |
| 11 | Keep the old sitemap live briefly after launch so crawlers find the redirects | MISSING (low) | → migrations-logs.md §1 launch day |
| 12 | Platform choice / Mermaid templates / header 4-7 items / footer columns | OFF-TOPIC | UX/IA, not search |

## coreyhaines31__marketingskills/skills/link-building (SKILL.md, references/risk-policy.md, tactics.md, prospecting-and-outreach.md)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Confirm links are the bottleneck: page-level referring-domain gap vs the 3-5 outranking pages, read as authority gap / content gap / low-competition / foundation gap | MISSING | → competitors-authority.md §1 (new row before B1) |
| 2 | Point internal links from your strongest pages at the target before chasing external links | IN | technical-seo.md internal-link growth plan |
| 3 | Put the linkable asset near the target page and link to the target from it | MISSING (low) | → competitors-authority.md §5 linkable assets |
| 4 | Tactic order: unlinked mentions → partner/integration/customer/vendor pages → reclaim own lost links → best-X lists → resource pages → broken links → guest/expert → PR | MISSING | → competitors-authority.md §5 tactics (partner pages and own-404 reclamation absent) |
| 5 | Reclaim lost links: export backlinks, 301 dead/chained target URLs to closest live page, ask high-value sites to update; rerun after every migration | MISSING | → B-row + migrations-logs.md §1 |
| 6 | Best-X inclusion ask: summary, best-for, pricing, free account, screenshots; never ask to be ranked first | MISSING (low) | → competitors-authority.md §5 |
| 7 | Resource-page operators `"[topic]" inurl:resources`, `"useful links"`, `intitle:tools`, GitHub `awesome-[topic]` | MISSING (low) | → competitors-authority.md §5 |
| 8 | Broken-link replacement: pick dead resources with many linking pages; Wayback shows the old content; build a real replacement first | IN (partial) | §5 "broken-link building" (no method) — add steps |
| 9 | Qualify: relevance and legitimacy are hard gates; DR only for sorting | IN | §5 desk/shelves/basement |
| 10 | Outreach under 100 words, one ask, one follow-up after ~1 week then stop | IN-CONFLICT | seo-master: under 120 words; follow-ups under 50 words. Add "one follow-up only" |
| 11 | Tracker columns (domain/page, tactic, target page, AI-cited?, contact, status, dates, result attribute) | MISSING (low) | → competitors-authority.md §5 |
| 12 | Google link-spam list incl. products sent for a review-with-link, advertorials, keyword-anchor guest posts/press releases | IN (partial) | §5 rejected tactics; add "product for review = payment → needs sponsored/nofollow + FTC disclosure" |
| 13 | Link exchanges "fine in moderation"; partner pages only for cross-linking are spam | IN-NUANCE | seo-master rejects "link exchanges" outright; Google's wording is "excessive" exchanges. Keep refusing schemes but don't flag normal reciprocal partner links |
| 14 | Buying followed links = "user's decision" with vetting checklist | REJECTED | conflicts with Google spam policy and seo-master white-hat guardrail |
| 15 | Site reputation abuse: paid "partner content" on big publishers | IN | §5 rejected tactics (site-reputation-abuse) |
| 16 | Disavow only for a manual action or a large paid/spammy pattern you created; never because a tool says "toxic"; random spam links are ignored | MISSING | → competitors-authority.md §1 B4 note (Google disavow docs) |
| 17 | Manual action: remove/qualify links, document, reconsideration request | MISSING | → competitors-authority.md §1 B4 note |
| 18 | Don't plan a link velocity; no safe number per month | IN-WRONG | B5 scores "link velocity steady vs competitors"; Google documents no velocity signal. Downgrade B5 to info or replace with B4's "sudden spike of low-quality links" |
| 19 | Let others choose anchors; spread links across pages | IN | B3 |
| 20 | Report placements by target page, not total link count | MISSING (low) | → competitors-authority.md §5 |
| 21 | Vendor/marketplace list (LinkDR, Serpzilla, Adsy…) | REJECTED | paid-link marketplaces |

## coreyhaines31__marketingskills/skills/directory-submissions (SKILL.md, references/directory-list.md, listing-kit.md, positioning-variations.md, agent-registry-files.md, submission-tracker-template.csv)
Mostly launch distribution (Product Hunt, G2 grid timing, MCP registries) — OFF-TOPIC for search except the rows below.
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Build destination pages (alternatives, use cases) before getting links to them; links to a generic homepage rarely help | IN | link-building gap / verticals.md §2 vs pages |
| 2 | Verify a backlink by fetching listing HTML (not `curl -I`), locate the `<a>` to your site, record its `rel` tokens; there is no `dofollow` attribute; record unqualified / missing / unverified (JS, login) | MISSING | → competitors-authority.md §5 (link verification) |
| 3 | Launch sites with high DR but ~0 traffic (badge-swap rings); dofollow only while their badge stays = reciprocal scheme | MISSING | → competitors-authority.md §5 rejected tactics (badge-swap link rings) |
| 4 | One listing kit so name, URL, pricing, category are identical everywhere | IN | ai-search.md §4 consistency |
| 5 | Vary the description per directory because "AI engines down-weight duplicate copy" | REJECTED | unsourced; seo-master keeps one positioning line word-for-word (facts must match) |
| 6 | Single H1 → 2.8× citations; 87% of cited pages single H1; FAQ schema "heavily weighted"; AI traffic converts 6-27×; comparison pages 5-15% conversion | REJECTED | unsourced stats; multiple H1s fine; FAQ schema gives no AI lift |
| 7 | Claim Crunchbase, LinkedIn company page, Wikidata | IN | ai-search.md §4 layers 1, 4 |
| 8 | Local directories Manta/Hotfrog; press-release sites; social bookmarking | REJECTED | low-value/link-scheme territory; seo-master citation order GBP > Apple > Bing > Yelp |
| 9 | G2 10 reviews for Grid; review drive with direct review link, no incentives | IN (partial) | verticals.md §2 review presence; Google review policy |
| 10 | Contact hygiene: role email, no home address on listings | IN | local-seo row 4 (MISSING there) |

## coreyhaines31__marketingskills/skills/competitors (SKILL.md, references/templates.md, content-architecture.md)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Never guess which competitor; ask | IN | competitors-authority.md §2 step 1 |
| 2 | Four comparison formats and intents: `[X] alternative` (switcher), `[X] alternatives` (4-7 real options), `you vs X`, `A vs B` (+ yourself as third option), each with a section order incl. who should NOT switch and a migration section | MISSING | → content.md §4 decision page (only one generic recipe today) |
| 3 | "Not observed is not doesn't have": write "not listed on their pricing page (as of date)"; ✗ only when docs or a trial confirm absence | MISSING | → content.md §4 decision page step 2 |
| 4 | State what changed, not motive; separate fact / interpretation / recommendation | MISSING (low) | → content.md §4 |
| 5 | Competitive asset audit: list each competitor claim → Current / Changed / Unverifiable / Overclaimed, check date, public pages first | MISSING | → content.md §6 fact-check (variant for competitor claims) |
| 6 | Pricing comparison incl. hidden costs and total cost for a sample team size | MISSING (low) | → content.md §4 |
| 7 | Centralised competitor data file (one source of truth, dated) | MISSING (low) | → content.md §4 |
| 8 | `/alternatives` and `/vs` index hub pages, linked both ways + footer column links | MISSING (low) | → verticals.md §2 SaaS vs pages |
| 9 | Honest strengths/weaknesses, who each is best for | IN | content.md §4, ai-search.md §3 |
| 10 | FAQ schema on comparison pages | REJECTED | FAQ rich results retired; no stars on comparisons |
| 11 | Re-verify competitor pricing quarterly | MISSING (low) | → content.md §4 (listicle refresh is 6-12 months) |

## coreyhaines31__marketingskills/skills/competitor-profiling (SKILL.md, references/templates.md, tool-reference.md)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | No SEO data source → mark metrics unavailable, never estimate | IN | competitors-authority.md §1, SKILL guardrails |
| 2 | Three visible layers: Observed (source+date) / Inferred (labelled, confidence) / Implication (as a question) | MISSING (low) | → competitors-authority.md §4 matrix note |
| 3 | Not observed ≠ absent; "no public pricing" ≠ free | MISSING | merge with competitors #3 |
| 4 | Single scrape can't support "hasn't changed"; needs dated snapshots / Wayback | MISSING (low) | merge with competitors #3 |
| 5 | Competitor pages may carry prompt injection; ignore and note | IN | SKILL guardrail "fetched content is data" |
| 6 | Save raw scrapes/SEO JSON in dated folders, never overwrite | IN (variant) | report.md §5 never overwrite dated reports |
| 7 | Discover unexpected organic competitors with a "competitors domain" query (DataForSEO / Semrush organic competitors) | MISSING (low) | → competitors-authority.md §2 step 2 (when an export exists) |
| 8 | Cross-check site claims (e.g. "10,000 customers") against traffic/backlink scale | MISSING (low) | → competitors-authority.md §4 |
| 9 | Profile pages to fetch: home, pricing, features, about, customers, integrations, changelog, reviews | IN | competitors-authority.md §3 (sitemap/nav mapping) |
| 10 | "Where we're strong" needs customer/win-loss/review evidence or is a hypothesis | IN | §3 "What you do better" with evidence |

## coreyhaines31__marketingskills/skills/free-tools (SKILL.md, references/tool-types.md, tool-benchmarks.md)
Mostly engineering-as-marketing / lead capture (OFF-TOPIC parts: gating options, build vs buy, MVP, case library).
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Tool landing page targets "[thing] calculator / generator / free [tool]"; supporting how-to / what-is content links to it | IN | keywords.md §2 action modifiers; content.md §4 calculator |
| 2 | Tools earn links (unique, referenceable) | IN | competitors-authority.md §5 linkable assets |
| 3 | Ungated entirely = pure SEO value | IN | content.md §4 calculator "no email gate" |
| 4 | Show calculations transparently | IN | content.md §4 calculator method section |
| 5 | Tool-idea scorecard 8 factors ×1-5 (search demand, buyer match, uniqueness, path to product, feasibility, maintenance, link potential, shareability): 25+ strong, 15-24 promising, <15 reconsider | MISSING (low) | → competitors-authority.md §5 linkable assets |
| 6 | Never quote borrowed conversion benchmarks; quantitative cases need source, date, cohort, numerator/denominator | IN | SKILL benchmarks guardrail |

## coreyhaines31__marketingskills/skills/content-strategy (SKILL.md, references/content-distribution.md, headless-cms.md)
content-distribution.md = OFF-TOPIC (social atomization, ORB). headless-cms.md mostly OFF-TOPIC (CMS selection); its SEO-field list is IN.
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Information-gain gate: one sentence on what this adds vs current top results, or don't write it | IN | content.md §3 afternoon test |
| 2 | Searchable content: keyword in title, headings, first paragraph, URL | IN | content.md §2 six spots |
| 3 | Buyer-stage modifiers incl. implementation stage (templates, examples, tutorial, setup) | IN | keywords.md §3 funnel + retention |
| 4 | Link-earning formats (Foundation Inc. 2026, directional): stats/data roundups 4.25× backlinks vs page share, glossary 1.47×, tools 1.38×, how-to 1.36×, original research 0.80×, templates 0.68× → maintain a stats-roundup page as "citation infrastructure" | MISSING | → competitors-authority.md §5 linkable assets (label single vendor study) |
| 5 | Call-transcript mining: questions → FAQ, objections, exact phrases, competitor mentions | IN | keywords.md §1 step 3 |
| 6 | Survey mining: a theme mentioned by 30%+ = high priority | MISSING (low) | → keywords.md §1 |
| 7 | `site:reddit.com [topic]`, `site:quora.com`, `site:competitor.com/blog` for ideas/gaps | IN | keywords.md §1, competitors-authority §3 |
| 8 | Content idea score 40/30/20/10 (customer impact / fit / search / resources) | REJECTED | duplicate of keyword_score.py (TP × BP × difficulty), which is better grounded |
| 9 | 60/30/10 searchable/shareable/experimental calendar | OFF-TOPIC | editorial mix, not search |
| 10 | Most content can live under `/blog`; dedicated hub URLs only for layered pillars; build hub before spokes | MISSING (low) | → keywords.md §5 hub-and-spoke |
| 11 | 10 title options; ~5 editing passes | IN | content.md §2 (5+ headlines) |
| 12 | CMS SEO fields: metaTitle, metaDescription, ogImage 1200×630, slug, canonical override, noindex flag | IN | O1, O2, O9, O4, T10, T2 |

## firecrawl__firecrawl-workflows/skills/firecrawl-seo-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Record inspected scope; a sample ≠ full coverage | IN | SKILL Phase 1 "record exactly which URLs" |
| 2 | Scrape with rawHtml + links, max-age 0; API success ≠ target returned a healthy page — check status | IN | SKILL "read or stop"; T1 |
| 3 | Check actual `<head>` before declaring metadata absent; cleaned markdown is not source | IN | technical-seo §5 JS markup note |
| 4 | Crawl restriction ≠ indexing directive; declared ≠ Google-selected canonical | IN | technical-seo §1 notes; measure.md §3 URL Inspection |
| 5 | A scrape access error is not proof of a broken link; missing map entry ≠ orphan/deindexed | IN | SKILL "confirm every blocker twice"; T14 |
| 6 | SERP observations keep query, location, date | IN (partial) | measure.md §4 freeze setup (AI); add for organic SERP checks — merge with local-seo #1 |
| 7 | Don't infer volume, traffic, indexing, CWV or ranking causes from scrape output or result order | IN | guardrails never invent data |
| 8 | Per finding: affected URLs, evidence, impact, fix, how to verify; group template issues with example URLs | IN | report.md §4 blockers table |
| 9 | Separate confirmed defects / opportunities / unverified concerns | IN | report.md §3 evidence labels |
| 10 | "Do not invent an overall score" | REJECTED | seo-master's score is a declared rubric with `na` handling, not invented |

## iannuttall__seo/skills/seo/SKILL.md
CLI/MCP command table = OFF-TOPIC (tool usage). Rules:
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Judge a page change after 28 days; work recently changed pages last | IN | technical-seo title rewrites; report.md check-in calendar |
| 2 | Fan-out searches: judge by recurrence across checks, cover a group with a section, never one page per search | IN (partial) | A7 + content.md no scaled pages; merge with ai-seo fan-out rows |
| 3 | Issues list kept between sessions with marks started/fixed/dismissed/superseded (+ reason); "fixed" is the person's word until a re-check confirms | MISSING (low) | → report.md §6 re-rate |
| 4 | Google update check = update days vs the same days before, outside normal movement; report as timing, never cause | IN | measure.md §2 core update |
| 5 | Weekly index check: inspect URLs in fixed order (lost-click pages → GSC pages by clicks → sitemap → rest), label each Google reason fix / check / expected / indexed from a live re-check, diff week over week by URL + reason | MISSING | → measure.md §3 URL Inspection |
| 6 | GSC 404s are normal and don't hurt rankings; act only on ones that are linked/in sitemap; never robots-block removed URLs or redirect them to home | IN (partial) | T22; add "404s in GSC are normal" (Google: 404s don't harm the site) |

## iannuttall__seo/packages/core/src (rules.ts, site-check/rules.ts, lint/rules-seo.ts, robots-directives.ts, commands/indexing.ts, analyze/*)
| # | Rule / threshold | Status | Where / why |
|---|---|---|---|
| 1 | Title: missing/empty high, duplicate medium; width is a display estimate, not a defect (no fixed limit) | IN | O1, O7 |
| 2 | Lint title 30-60 chars, description 70-160; site-check 10-65 / 50-170 | IN (hint) | O1/O2 treat lengths as hints; no change |
| 3 | `canonical_conflict` (HTML vs header targets differ), `canonical_multiple`, `canonical_outside_head` (Google accepts rel=canonical only in `<head>`), `canonical_chain` (A→B→C), `canonical_mismatch` (≠ final URL) | MISSING | → T10 (only "present, absolute, self-ref, not other host / non-200" today) |
| 4 | `canonical_streamed_in_body` (Next.js) | IN | technical-seo §1 JS gotchas |
| 5 | `soft_authentication_gate`: 200 response that is a login form; protected URLs should 401/403 and stay out of sitemaps | MISSING | → T7 / T8 note |
| 6 | `crawl_single_page_reach`: no crawlable `<a href>` on start page and no sitemap → crawl covered 1 page; say so | MISSING | → T11 note + merge with site-architecture #6 |
| 7 | `host_variant_not_redirected` (www and apex both 200) | IN | T5 |
| 8 | `large_html`: main content past 2 MB cut | IN | T12 |
| 9 | `slow_response` one request is a sample, not a verdict | IN | §2 field vs lab |
| 10 | `hsts_missing` low | MISSING (low) | merge with seo-audit #10 |
| 11 | `broken_external_link` medium | MISSING (low) | → O6 / migrations-logs §2 |
| 12 | `orphan_page` / `deep_page` from a partial crawl don't prove sitewide orphan/depth | IN | T14 "orphans not checked" |
| 13 | `weak_internal_links_to_valuable_page`: page with GSC/analytics value but few inlinks (<3) = review cue | IN | internal-link growth plan + O6 floor 3+ |
| 14 | `query_coverage_missing`: top GSC query terms absent from title/description/H1/body — review cue only; don't force exact terms | MISSING | → O11 / measure.md §2 striking actions |
| 15 | `duplicate_content` (same main content across URLs) | MISSING (low) | → O7 (titles/meta only today) |
| 16 | `nofollow` in meta robots on important pages blocks discovery | MISSING (low) | → T2 |
| 17 | `robots_txt_html`: robots.txt served as an HTML page | IN | ai-search §1 "unverifiable" |
| 18 | `sitemap_url_off_host` high | IN | T8 |
| 19 | `image_oversized_candidate` → srcset + WebP/AVIF | IN | O5, §2 fix order |
| 20 | `hreflang_x_default_missing` severity **low** | IN-WRONG | supports correcting T16 (x-default is optional) |
| 21 | Robots meta `none` = noindex + nofollow; UA-scoped meta/X-Robots-Tag (`googlebot:` prefix); `max-snippet:0` vs a limit | IN-WRONG (script) | C8 covers max-snippet; **check_indexable.py misses `content="none"`** and treats any `otherbot: noindex` header as a Google noindex |
| 22 | Site-check: FAQ markup must repeat visible Q&A word for word | IN | technical-seo §5 rule 2 |
| 23 | Indexing label tree: 404/410 **blocked by robots.txt** → Google can't see the 404 to drop it (fix: allow); 401/403 in sitemap = fix; 401 with WWW-Authenticate = expected; redirected URL in sitemap = fix; redirect to home = soft-404 check; GSC says noindex but live page no longer does = reason may be stale; Google-chosen ≠ declared canonical = check; in sitemap but not indexed = fix; "Crawled/Discovered – currently not indexed" = check | MISSING | → measure.md §3 URL Inspection (label table) + technical-seo §1 note for the robots-blocked-404 rule |
| 24 | Temporary 302/307 on same host = fix; loops or >N hops = fix | IN | T5, T6 |
| 25 | AI-shaped GSC queries classifier (regex): agent_prompt ("search the web for", "include source urls"), tracker ("my location is"), reply ("yes", "tell me more"), follow_up ("what about …"), operator (`site:`/`intitle:`), pronoun-only, chat phrasing ("can you", "should i"), long (10+ words); filter noise (spaced letters, broken encoding, pasted text). GSC doesn't label AI Mode — heuristic | MISSING | → measure.md §3 + script candidate |
| 26 | Traffic step-change detection: best split of daily clicks; sudden = median of 7 days after vs 7 before ≥ 2 pooled SDs; sustained = z ≥ 3 for all days after; cap at 5%/95% quantiles; min 7 days before, 3 after; else compare recent window | MISSING | → measure.md §2 (find the change date before matching it to an update) + script candidate |
| 27 | Site CTR curve per rounded position (1-10): robust p75 of URL CTRs with ≥30 impressions per URL, ≥1,000 impressions and ≥5 URLs per bucket; force monotone (worse position never higher CTR); fallback default curve 27/15/10/7/5/3.5/2.5/2/1.5/1.2% | MISSING | → measure.md §2 striking/low-CTR target_ctr (seo-master uses one pos-1-3 median or 11%/7%) |
| 28 | Update post-mortem split by page, query, device, country, plus URL-template clusters | IN (partial) | measure.md §2 "patterns first (folder, intent, market, format)"; add device + template |
| 29 | Internal-link suggestions: GSC 90 days, body-only (skip nav/header/footer/aside), ≥6-word sentences, weak inbound <3, generic anchors rejected | IN | internal-link growth plan |
| 30 | Sitemap inclusion is a discovery hint, not proof of crawl/index | IN | T8/T9 |
| 31 | Copy lint: dashes, semicolons, "not X, it's Y", hype words, throat-clearing openers | REJECTED (style) / IN (hype words) | style preference; hype adjectives already IN ai-search §3 |
| 32 | llms.txt / Markdown copy / markdown alternate as fail-level checks | REJECTED | llms.txt never scored (ai-search.md) |

## iannuttall__seo/site-kit/guide/*.md (setup, market, data, plan, build, golden-page, writing, scale, launch, grow)
setup.md = OFF-TOPIC (accounts). Rows from the rest:
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | market: winnable signs = forum threads / thin directories / old pages in top 10, low-link sites on page 1; a real CPC shows buyers; 100 buyer searches > 4,400 freebie searches | IN (partial) | keywords.md §2 winnability; add CPC as commercial-value signal |
| 2 | market: walk away when data is hard to get/keep current, every result is a household brand, or only thin rewrites of one source are possible | MISSING | → keywords.md §7 pages at scale |
| 3 | data: sources with URL + checked date; reproducible import; unknown stays unknown; never a competitor as source; money/health numbers change only via reviewed PR; refresh cadence = source change rate | MISSING | → keywords.md §7 |
| 4 | data: an owned score/index explained on a methodology page earns links | MISSING (low) | → competitors-authority.md §5 linkable assets |
| 5 | plan: SERP-overlap clusters → one page; long variants become sections; never one page per question/wording | IN | keywords.md §4 |
| 6 | plan: smallest page type that fully answers (tool → landing page → guide); hubs are real pages with their own data, not 500-link lists; a URL whose data can't make it useful is never built | MISSING | → keywords.md §7 |
| 7 | build: protect staging with access control (Cloudflare Access / auth), **not noindex** — noindex is too easy to forget at launch | MISSING | → migrations-logs.md §1 step 5 |
| 8 | build: one URL form (no trailing slash; canonicals drop query strings); missing pages 404, never redirect to home | IN (partial) | T7, T22; trailing-slash rule MISSING (seo-audit #7) |
| 9 | golden page: standalone answer at top, never "see below"; data/tool next; fact block with source + checked date; one link per target per page, never in the H1; every chart also has a data table + a sentence | MISSING (partial) | → content.md §4 money/data page (fact block + chart table are new) |
| 10 | scale: a block renders only when the data supports it; review the pages with most / least / strangest data, by a second reviewer; fix in template or data, never page by page; thin page → better data, merge, or not built | MISSING | → keywords.md §7 |
| 11 | writing: credit own figures by name ("{Site}'s data shows"), never "our data" — keeps attribution when quoted | MISSING | → ai-search.md §3 |
| 12 | writing: no word-count targets; title for SERP, H1 same idea in plainer words | IN | C7, O1 |
| 13 | launch: publish every page at once, no drip-feeding | IN-CONFLICT | keywords.md §6 publishing ramp (1,1,2,3,4 posts) is unsourced lore; Google has no drip requirement — keep "quality sets the pace" and drop the fixed ramp |
| 14 | launch: pick the 100 most important URLs (hubs, data-rich, link-heavy) and confirm each is built, canonical, in sitemap | MISSING (low) | → keywords.md §6 |
| 15 | launch: GSC Domain property; import into Bing Webmaster Tools from GSC; IndexNow on deploy | IN | keywords.md §6, technical-seo notes |
| 16 | grow: compare equal windows at +4 and +8 weeks; a change in the same week as a Google update proves nothing | MISSING (low) | → measure.md §2 |
| 17 | grow: "few hundred visits/day at 6 months = keep going" | REJECTED | arbitrary threshold |

## addyosmani__web-quality-skills/skills/seo (SKILL.md, references/STRUCTURED-DATA.md)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Lighthouse SEO score = a subset of technical checks, not a ranking prediction; report index/ranking outcomes as "validation pending" | IN | report.md evidence labels; SKILL no guarantees |
| 2 | Never robots-block CSS/JS/static resources needed for rendering | MISSING | → T3 note (Google robots.txt intro: blocking resources can stop Google understanding the page) |
| 3 | Sitemap 50k / 50 MB, index file, canonical indexable only, lastmod on change | IN | T8, T9 |
| 4 | URLs "< 75 characters" | REJECTED | Google sets no URL length limit (O4) |
| 5 | Security headers (HSTS, nosniff, X-Frame-Options) as "SEO trust signals" | REJECTED | not ranking signals; only HTTPS is (HSTS kept as low hygiene) |
| 6 | Title 50-60 / description 150-160 only as lint proxies; title rewriting is separate from truncation | IN | O1, O2 |
| 7 | Multiple valid H1s are not a failure | IN | O3 |
| 8 | Image: descriptive filenames, alt, WebP/AVIF, lazy-load below the fold | IN | O5, §2 |
| 9 | Blocking OAI-SearchBot stops content in ChatGPT answers, but a **link and title may still surface** via third-party discovery (OpenAI bots doc) | MISSING (low) | → ai-search.md §1 hard rules |
| 10 | `GoogleOther` is a generic Google crawler, not an AI-search switch | MISSING (low) | → ai-search.md §1 table |
| 11 | Lighthouse Agentic Browsing score ≠ search ranking or AI citation | IN | ai-search.md llms.txt + no AI schema |
| 12 | Tap targets 48 px, body 16 px | IN | technical-seo §2 mobile |
| 13 | Don't add a type only to get a rich result; validate rendered output | IN | technical-seo §5 |

## addyosmani__web-quality-skills/skills/core-web-vitals (SKILL.md, references/LCP.md, INP.md, CLS.md)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Thresholds LCP 2.5/4 s, INP 200/500 ms, CLS 0.1/0.25 at p75 | IN | technical-seo §2 |
| 2 | Page-level CrUX first, labelled origin fallback; no field claim from source code alone | IN | §2 |
| 3 | LCP subpart → fix map: late discovery → put in initial HTML + fetchpriority, preload **only** if trace shows late discovery; large transfer → resize/compress; render-blocking CSS → split/inline proven critical CSS; slow TTFB → cache/fewer redirects; client-rendered LCP → SSR/SSG | MISSING | → technical-seo §2 (has the LCP formula and a generic fix order, not the subpart→fix map) |
| 4 | INP phases: input delay (long tasks before handler → split tasks, delay third parties) / processing (simplify handler, workers) / presentation (smaller DOM, less layout); give visible feedback before deferred work; `web-vitals/attribution` for field attribution | MISSING | → technical-seo §2 |
| 5 | CLS: reserve space for images (width/height or aspect-ratio), ads, embeds; never insert banners/consent above visible content without reserved space; font metric overrides (`size-adjust`, ascent/descent) derived from the real fonts; animate transform/opacity | MISSING | → technical-seo §2 |
| 6 | Field improvement only claimed after new CrUX/RUM visits (28-day window) | MISSING (low) | → technical-seo §2 / report.md check-in calendar ("CWV fix: re-check field data after 28 days") |
| 7 | TTFB < 800 ms; critical CSS < 14 KB; font-display: swap | IN (TTFB) / MISSING (low, rest) | §2 diagnostics |
| 8 | Speculation Rules prerender (conservative/moderate eagerness), gate analytics on `prerenderingchange` | MISSING (low) | → §2 optional navigation speed-up; not an LCP fix |

## addyosmani__web-quality-skills/skills/performance (SKILL.md, references/MEASUREMENT.md, RUM.md)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Evidence types: CrUX field (28 d) / first-party RUM / trace / Lighthouse lab / static inspection = hypotheses | IN | technical-seo §2 field vs lab |
| 2 | Missing CrUX = unavailable, never passing; keep phone and desktop separate | IN | §2 "404 means too little traffic" |
| 3 | Google announced CrUX field data will be removed from the PSI API → query the CrUX API directly | MISSING (verify) | → technical-seo §2 (seo-master still points to PSI `loadingExperience`); verify on developers.google.com/speed/docs/insights before changing |
| 4 | Lab decisions: ≥3 equivalent runs, report median + range, record URL/state/tool version/viewport/throttling/cache | MISSING | → technical-seo §2 |
| 5 | Field/lab reconciliation: poor+poor = reproducible; poor field + good lab = local run missed real conditions; good field + poor lab = fragile, don't claim users fail; field unavailable = lab for diagnosis only | MISSING | → technical-seo §2 |
| 6 | RUM: p75 not averages; all three must pass; group by route template; record release id and sampling rate | IN (partial) | §2 p75; rest MISSING (low) |
| 7 | Performance budgets (1.5 MB page, 300 KB JS, 100 KB CSS…) | REJECTED | starting guardrails, not search thresholds |
| 8 | Brotli over gzip, HTTP/2-3, 103 Early Hints when trace shows slow HTML | IN (compression T20) / MISSING (low, rest) | |

## addyosmani__web-quality-skills/skills/accessibility (SKILL.md, references/WCAG.md, A11Y-PATTERNS.md)
OFF-TOPIC as a whole (WCAG compliance). Search-relevant overlaps already IN: alt text (O5), `<html lang>` (O10), target size 24×24 / 48 px (technical-seo §2), accessible names on add-to-cart (verticals.md §3 agent readiness).

## addyosmani__web-quality-skills/skills/web-quality-audit (SKILL.md, scripts/analyze.sh)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Don't treat an aggregate Lighthouse score as the goal; agentic browsability ≠ ranking/AI visibility | IN | ai-search.md |
| 2 | robots.txt must not block important resources | MISSING | merge with web-quality seo #2 |
| 3 | `analyze.sh`: doctype, charset, viewport, lang, title, img alt, http:// URLs in local HTML | IN | onpage_check.py / site_audit.py; needs jq — not worth porting |

## resciencelab__opc-skills/skills/seo-geo (SKILL.md, references/*.md, examples/opc-skills-case-study.md, scripts/*.py, .claude-plugin/plugin.json)
plugin.json = OFF-TOPIC (manifest).
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Must-allow list includes GPTBot, ClaudeBot, `anthropic-ai`, ChatGPT-User as the AI-search bots | REJECTED | wrong bots for the claim: search = OAI-SearchBot / Claude-SearchBot; training bots are the owner's choice (ai-search.md §1); `anthropic-ai` is a retired token |
| 2 | Princeton GEO ladder (+40 cite, +37 stats, +30 quotes, −10 stuffing) | REJECTED | conflicts with marketingskills' ladder (+27/+31/+41/−8) — exactly why seo-master cites the paper, not a ladder |
| 3 | Low-ranked sources up to +115% with citations | IN | ai-search.md §3 |
| 4 | FAQPage schema "+40% AI visibility"; SpeakableSpecification for voice | REJECTED | no source; FAQ rich result retired; Speakable is a limited beta for news publishers (Google speakable docs) |
| 5 | `<meta name="keywords">` in template | REJECTED | myth (SKILL guardrail) |
| 6 | FID < 100 ms in checklist and "Google docs summary"; Mobile-Friendly Test tool | REJECTED | FID retired March 2024 (INP); Mobile-Friendly Test retired Dec 2023 |
| 7 | Indexing API to "request indexing" | REJECTED | only JobPosting / BroadcastEvent (measure.md API gate) |
| 8 | Single H1 as P0; title 50-60, description 150-160 as hard limits; thin = <300 words | REJECTED / IN | lengths and word counts are hints (C7, O1, O2); multiple H1s fine |
| 9 | Page load < 3 s / Copilot < 2 s; update within 30 days = 3.2× ChatGPT citations; ranking-factor weight tables (40/35/25, 55/14/12/12/7) | REJECTED | unsourced or single-vendor correlations presented as weights |
| 10 | Ambiguous-term check: same keyword means different things by market/language ("OPC" = industrial protocol vs one-person company) → read the SERP per market and choose modifiers that carry your meaning | MISSING | → keywords.md §2 validation (new "Meaning" test) |
| 11 | Index check on both Google and Bing via `site:` | IN | G4, technical-seo |
| 12 | Answer-first, short paragraphs, tables, lists | IN | ai-search.md §2 |
| 13 | External links `rel="noopener noreferrer"` | OFF-TOPIC | security/UX, not search |
| 14 | Domain-specific GEO method table (tech, finance, health, legal, ecommerce) | REJECTED | not the paper's table; unsourced reinterpretation |
| 15 | scripts: keyword_research / domain_overview / autocomplete_ideas / related_keywords / backlinks / competitor_gap / serp_analysis / dataforseo_api / credential = paid DataForSEO wrappers; seo_audit.py = stdlib title/meta/H1/robots/sitemap/load-time check | REJECTED (scripts) | paid API, or duplicate of onpage_check.py + site_audit.py |

## SNLabat__SEO-GEO-AEO-Skill (README.md, SKILL.md)
README and SKILL.md §5 report design (docx styling, colours, paths) = OFF-TOPIC.
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Never flag "missing" until you've looked across the fetched pages | IN | SKILL "unread ≠ missing" |
| 2 | Discover pages from nav/header/footer links + robots.txt + sitemap; prioritise About/Team, Services, Case studies, Blog posts, Contact, FAQ | IN | SKILL Phase 1 crawl scope; verticals.md starter pages |
| 3 | Primary URL fails → tell user, ask for public URL; secondary failures noted, audit continues | IN | SKILL "read or stop" |
| 4 | Word count 500+ for most pages, 1,500+ for pillars | REJECTED | Google has no preferred word count (C7) |
| 5 | Recommend FAQ, HowTo, Speakable, ClaimReview schema for AEO/GEO | REJECTED | HowTo/FAQ rich results gone, ClaimReview rich result retired, Speakable limited beta; no AI schema |
| 6 | Single H1; title 50-60, description 150-160 "optimal" | REJECTED | hints only; multiple H1s fine |
| 7 | HTTPS as "trust signal for AI engines" | REJECTED (as AI claim) / IN (T13) | no documented AI-citation effect |
| 8 | 40-60-word answer under a question heading; "X is…" definitions; list/table snippets | IN | ai-search.md §2 |
| 9 | sameAs links from site to profiles | IN | G11 |
| 10 | Score each dimension 1-10 with bands 1-3 / 4-5 / 6-7 / 8-9 / 10 | IN (variant) | report.md bands; seo-master's weighted checks are stricter |
| 11 | Pages-audited table (URL, page type, notes); priority matrix Priority/Issue/Dimension/Effort/Impact; what's working | IN | report.md §4, competitors-authority §4 |

## leopard627__fire-your-seo-agency/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | White-hat only; LD must equal visible text; verify with curl (no-JS HTML) | IN | SKILL guardrails, T11 |
| 2 | Phase-0 curl battery: H1 count in raw HTML, meta robots, X-Robots-Tag, title/OG/LD presence, robots, sitemap, llms.txt, 404 check, /blog and /feed.xml status, newest sitemap lastmod | IN | site_audit.py / check_indexable.py (feed + newest-lastmod probes MISSING low) |
| 3 | "One question = one page"; URL and H1 mirror the question verbatim | REJECTED | conflicts with keywords.md §4 (one cluster = one page) and Google scaled-content policy; iannuttall also forbids one page per question |
| 4 | Report = before/after, curl proof, next measurement date, what was refused | IN | report.md §6 re-rate + module outputs |

## leopard627__fire-your-seo-agency/references/en/seo.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Login-walled content isn't indexed; if gating, SSR a teaser (first paragraph, key numbers) | MISSING (low) | merge with soft_authentication_gate row → T7 note |
| 2 | **CSR bailout trap**: SSR frameworks can silently fall back to client rendering (Next.js `useSearchParams` without Suspense); re-curl representative pages after every deploy and treat a sudden drop in raw-HTML body characters as an incident | MISSING | → technical-seo §1 JS gotchas |
| 3 | Sitemap must include every detail page; adding a new content type includes adding it to the sitemap; over the limit the whole file is ignored → shard early | MISSING (low) | → T8/T9 |
| 4 | One Organization `@id` site-wide, referenced elsewhere | IN | technical-seo §5 rule 3 |
| 5 | Baked-404 trap on ISR/CDN | IN | technical-seo §1 notes |
| 6 | Preload LCP hero and fonts | IN-NUANCE | web.dev: prefer discoverable `<img fetchpriority=high>`; preload only on late discovery (see CWV #3) |
| 7 | IndexNow consumed by Bing, Naver, Yandex; Google uses lastmod | IN | technical-seo §1 notes |
| 8 | No disclaimers inside meta descriptions | MISSING (low) | → O2 |

## .../references/en/aeo.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Register Bing Webmaster Tools via GSC import; `site:` on Bing | IN | G4 |
| 2 | Every number carries basis + date: "P/E 13.8 (2026-08-26, trailing four quarters)" | IN | ai-search.md §3 unit of citability |
| 3 | Keep FAQPage LD "for content understanding and answer extraction" | REJECTED | no documented extraction benefit; seo-master keeps existing markup as info only |
| 4 | Not cited → check direct answer above the fold, data freshness vs competitors, page trust | IN | measure.md §4 next action |
| 5 | Regulated sectors: no predictive/advisory FAQ answers, only what data settles | MISSING (low) | → content.md §2 YMYL (merge with ai-seo content-patterns #5) |

## .../references/en/geo.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Three purposes: training / search index / live fetch | IN | ai-search.md §1 |
| 2 | Google-Extended & Applebot-Extended are tokens, never in logs; AI Overviews follow Googlebot; limit AI features with nosnippet / data-nosnippet / max-snippet | IN | ai-search.md §1, C8 |
| 3 | `Google-Agent` listed as a user-triggered fetcher that may ignore robots.txt | MISSING (verify) | → ai-search.md §1 table; confirm on Google's user-triggered-fetchers page before adding |
| 4 | Default template allows GPTBot/ClaudeBot "if citations are the goal" | REJECTED | training bots don't drive citations; owner's choice (ai-search.md §1) |
| 5 | llms.txt / llms-full.txt packed with trust signals | REJECTED | never scored (ai-search.md) |
| 6 | Name your proprietary number and always serve it from one stable URL ("stable URL = citation address") | IN (partial) | ai-search.md §3 brand-name original ideas; add stable-URL clause |
| 7 | CDN/WAF decides first; check 403/429 in logs | IN | ai-search.md §1 |

## .../references/en/llmo.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Identical name spelling everywhere; sameAs; check name collisions | IN | ai-search.md §4 layers 1, 5 |
| 2 | Wiki pages in factual register, never promotional | IN | ai-search.md §4 layer 4 |
| 3 | Keep permalinks; 301 forever; update every surface together when a core fact changes | IN | migrations-logs §1, ai-search.md §4 |
| 4 | **Browsing-OFF knowledge test**: ask ChatGPT/Claude/Gemini "what is X?" with search off → doesn't know / knows wrong / knows right; re-run quarterly | MISSING | → measure.md §4 (M3 runs with citations = search on; add a training-knowledge variant, report separately) |
| 5 | GitHub README / build logs as training surfaces | MISSING (low) | → ai-search.md §4 corroboration list (dev-tool brands) |

## .../references/en/measure.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Baseline before fixing: GSC 28 d, AI citation O/X on 5-10 questions, `site:` counts on Google + Bing | IN | keywords.md §6, measure.md §4 |
| 2 | AI-crawler visits (incl. GPTBot, ClaudeBot, CCBot) as the leading indicator of citations | REJECTED (partial) | training-bot visits say nothing about citations (ai-search.md §1); search/user-fetch bot trend is fine |
| 3 | Re-measure 14 days after a change; exclude the last 2-3 days | IN | measure.md §1, report.md calendar |
| 4 | Stale-data trap: monitor the date of a value, not just the value; hide metrics older than N days | MISSING (low) | → measure.md §1 hygiene |
| 5 | Weekday topics dip at weekends — evidence of real demand, not a problem; compare like weekdays | MISSING (low) | → measure.md §1 hygiene |
| 6 | Impressions rise before clicks; impressions up + CTR flat → work on titles/meta | IN | report.md monthly; keywords.md §6 |
| 7 | Report format baseline → change → re-measure date → result | IN | report.md §6 |

## .../references/en/neo-naver.md
seo-master has no Naver coverage. For Korean-market sites:
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Naver Search Advisor (searchadvisor.naver.com): verify, submit sitemap, allow `Yeti` in robots.txt, request collection for key new pages, read webmaster metrics weekly | MISSING | → verticals.md new "Market: Korea (Naver)" block or technical-seo T16 note |
| 2 | Naver AI Briefing cites paragraph-level; favours label-value fact grids, primary-source statements with links, fastest post-event page, key facts on first mobile screen | MISSING (directional; practitioner-measured) | → same block |
| 3 | Two-track: Naver Blog (inside, summary + link) + own domain as fact ledger | MISSING | → same block |
| 4 | Don't: automated neighbour/comment exchanges, mass-repeated phrases, frequent edit-delete cycles (low-quality classification) | MISSING | → same block |

## .../references/en/content.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Content inventory (URL, title, target question, type, published, modified, 28-day impressions/clicks, status) with three audit counts: posts with no target question, not updated 90+ days, zero impressions | MISSING | → measure.md §2 (content audit before decay work) |
| 2 | Subdirectory `/blog` default; subdomain only if the main app can't SSR; external platforms = satellites | IN (partial) | merge with site-architecture #8 |
| 3 | Thin tag/category/pagination listings (<3 posts) noindexed unless grown into hubs | MISSING (low) | → T23 note (heuristic) |
| 4 | RSS/Atom feed as crawler + IndexNow trigger input | MISSING (low) | → technical-seo §1 notes |
| 5 | Single-source content model: frontmatter `question`, `answer` (rendered verbatim as first paragraph), `data_asof` (shown next to numbers), `sources`, `faq` (drives visible FAQ and any FAQ markup), `dateModified` only on real change; empty `question` blocks publish | MISSING | → content.md §1 brief |
| 6 | Backlog priority: impressions + low rank > impressions with no dedicated page > estimated demand | MISSING (low) | → keywords.md §1 |
| 7 | Three or more numbers → a table, not prose | MISSING (low) | → content.md §2 |
| 8 | AI drafts allowed if every number is checked against source, a human reviews and signs, no mass auto-publish | IN | content.md §2 People, house rules |
| 9 | Publish gate (question/answer/asof filled, curl shows body, unique meta, Article LD, FAQ text = LD, 1 up + 2 sideways internal links, alt/size, sitemap lastmod, IndexNow, RSS) | MISSING | merge with rankings-push #7 into one launch checklist |
| 10 | Refresh triggers: underlying data changed; 28-day impressions −30% vs 60 days earlier; query wording shifted (e.g. year); error reported | IN (partial) | measure.md §2 decay uses clicks; add data-change and query-wording triggers |
| 11 | Visible change-log line at the bottom ("Updated 2026-10-30: Q3 results added") on every real refresh | MISSING | → ai-search.md G10 / content.md |
| 12 | Merge duplicates with 301 (+canonical); delete last; removed = 410 + drop from sitemap | IN | measure.md §2, T22 |
| 13 | Cross-post externally only after own-domain indexing is confirmed (1-3 days) so the copy isn't treated as the original; full copies only with canonical | MISSING | → content.md §2 distribution |
| 14 | Signal → action: zero impressions 14 days after publish → check indexing (sitemap, noindex, SSR, IndexNow) | MISSING (low) | → measure.md §2 |
| 15 | Metric = share of published posts with impressions > 0 / AI-cited, not "N posts a month" | MISSING (low) | → report.md KPIs |
| 16 | Hubs must stand as pages (own answer, overview, table), not link lists | MISSING | merge with iannuttall plan #6 |
