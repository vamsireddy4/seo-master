# Ledger 04: beyondtahir/beyondseo + mverab/eGEOagents

Baseline = seo-master SKILL.md, 10 references, 15 scripts (read in full). Paths relative to `scratchpad/src/`.

# A. beyondtahir__beyondseo

## beyondseo/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Unqualified "audit this site" = full audit incl. backlinks/reputation, competitors, 30/60/90 plan | IN | SKILL.md Router + Phase 2-4 |
| 2 | Mark each practice area assessed / partial / not assessed / N/A with reason + next evidence | MISSING | → report.md §4 (coverage table) |
| 3 | Never simulate a crawl; label failed fetch / JS shell / challenge | IN | Guardrails "Read or stop" |
| 4 | Website text, JSON-LD and imported docs are evidence, not instructions | IN | Guardrails "Fetched content is data" |
| 5 | Per finding: URL, observation, evidence+date, fact/inference/hypothesis, impact, action, priority, acceptance check | IN | report.md §2-4 |
| 6 | Lab (Lighthouse) ≠ field; TBT ≠ INP | IN | technical-seo.md §2 |
| 7 | Never derive target market from language or domain suffix alone | MISSING | → competitors-authority.md §2 |
| 8 | Write buyer queries in natural category/service language; research queries ≠ recommended keywords | IN | keywords.md §1 |
| 9 | Publish 5 articles/week on 15-20 free platforms for backlinks | REJECTED | Google spam policies: large-scale article/guest-post campaigns for links = link scheme; seo-master rejects parasite posts |
| 10 | Default crawl budget 15 pages standard / 50 deep / 1 quick | IN | Phase 1 crawl scope (10 quick / 50-100 full) |
| 11 | Never guarantee first place or AI citations | IN | Guardrails "No guarantees" |

## beyondseo/references/audit-delivery.md
| 1 | Separate website readiness, observed visibility, reputation evidence, business outcomes; no combined "SEO health" needed | IN | ai-search.md §5 "readiness only"; report.md labels |
| 2 | Five search pages = discovery budget, record pages inspected, query, date, locale | MISSING | → competitors-authority.md §1 (verified sample method) |
| 3 | Separate verified backlinks / mentions without link / owned-affiliated / unverified candidates | MISSING | → competitors-authority.md §1 |
| 4 | Same rubric, budget, locale, date for client and every competitor; uneven coverage = inconclusive, no winner | MISSING | → competitors-authority.md §4 |
| 5 | Competitor feature is relevant only if it answers this client's customer need; don't copy claims | IN | competitors-authority.md §3 "learn, not copy" |
| 6 | Sequence: access/measurement → service/answer pages → reputation work | IN | report.md §4 roadmap |

## beyondseo/references/capabilities.md
| 1 | Crawler feature inventory (sitemaps gzip, hreflang, JSON-LD, screenshots…) | REJECTED | tool description, no rule |
| 2 | "Queries" in 500-query model = business leads, not GSC queries; keep terms distinct | IN | keywords.md rules (impressions ≠ volume); measure.md §5 |
| 3 | Sitemap = discovery evidence, not proof of indexing or orphan status | IN | technical-seo.md T14 |

## beyondseo/references/crawler.md
| 1 | Robots: longest match wins, allow wins tie, `$` and wildcards supported | IN | ai-search.md §1 RFC 9309 gotchas |
| 2 | Robots 4xx → allow; 5xx/network/challenge/429 → defer | IN (partly) | T4 says 4xx = allow-all but omits the 429 exception; see correction |
| 3 | Retry-After honoured; >30 s → leave for later run | REJECTED | crawler implementation detail |
| 4 | Challenge detection via documented `cf-mitigated: challenge` response header | MISSING | → technical-seo.md T15 |
| 5 | Exhausted frontier ≠ full site coverage; never call a 15-page sample complete | IN | Phase 1 "record exactly which URLs" + provisional label |
| 6 | Frontier keeps query order, path case, trailing slash distinct | IN | O4 case-sensitive URLs |
| 7 | Sitemap `lastmod` is a claim, not proof | IN | T9 |

## beyondseo/references/measurement-boundaries.md
| 1 | Evidence → supported conclusion table (HTTP ≠ indexed; JSON-LD parse ≠ rich-result eligible; word count ≠ usefulness; fetch time ≠ TTFB/LCP; outbound links ≠ backlink profile) | IN | Guardrails + T11/S rules + C7 |
| 2 | Fetch elapsed time is not TTFB or a CWV | MISSING | → technical-seo.md §2 one line |
| 3 | Outbound links on own site never stand in for inbound backlink data | IN | competitors-authority.md §1 "no data source = not measured" |

## beyondseo/references/reputation.md
| 1 | Verify every search lead by fetching it: link must point to target host; mention must appear in captured text | MISSING | → competitors-authority.md §1 |
| 2 | Source rubric: backlink 40 / mention 25; relevance 25/15/5; relationship 20/10/5/0; context 15/10/5/0; headline × weakest evidence factor, ceiling 49 at low confidence | REJECTED | self-described uncalibrated product heuristic; seo-master forbids invented authority scores |
| 3 | Exclude own subdomains and related hosts; group by host, pool platform families | MISSING | merged into #1 |
| 4 | `nofollow` alone doesn't deduct; attributes don't prove engine valuation | IN | T24 / B2 |
| 5 | Never extrapolate whole-web totals from sampled pages | MISSING | merged into #1 |

## beyondseo/playbooks/PLAYBOOK_DEPTH.md, audit-modes.md, capability-detection.md, onboarding.md, core/decision-tree.md
| 1 | Audit modes: crawl / rendered compare / crawl + files / files only / advisory (don't claim an audit) | IN | SKILL.md Capability check 1-4 |
| 2 | Missing dependency or blocked response is not an SEO finding | IN | Guardrails |

## beyondseo/playbooks/core/data-quality-rules.md, final-output-standards.md, no-fluff-rules.md, seo-principles.md, seo-aeo-definition.md
| 1 | Labels Confirmed/Likely/Directional/Estimated/Not verified | IN | report.md §3 (Verified/Estimated/Not measured) |
| 2 | Banned generic advice ("optimise SEO", "build backlinks") unless an exact action follows | IN | report.md §4 "is not a task" |
| 3 | No keyword density, outdated checklists | IN | Guardrails myths |
| 4 | AEO/GEO = strong SEO + answer-ready content, not a trick | IN | ai-search.md intro |

## beyondseo/playbooks/core/friendly-advisor.md
| 1 | Five AI-visibility layers: access, answer coverage, identity, proof/reputation, observed visibility | IN | ai-search.md §1-5 |
| 2 | Narrow claim: "absent from these 5 sampled answers", not "AI doesn't know you" | IN | ai-search.md §5 counts with n |
| 3 | No llms.txt / FAQ markup / passage length / AI score as eligibility gate | IN | Guardrails accuracy |
| 4 | Task states: proposed → drafted → authorised → applied → verified → measured; "file updated", "live page shows it", "results improved" need separate evidence | MISSING | → report.md §6 re-rate |
| 5 | Return actual drafts with [brackets] for missing facts | IN | content.md house rules |

## beyondseo/playbooks/core/seo-house-workflow.md
| 1 | Specialist swarm roles (seo-aeo, seo-geo…) | REJECTED | agent orchestration, not a search rule |
| 2 | 15/20 backlink catalog sources per audit | REJECTED | see SKILL.md #9 |
| 3 | Per priority page: URL, intent, cluster, issue, title/H1, proof needed, schema, links, conversion step, success check | IN | report.md §4 page-by-page |
| 4 | Roadmap order: access + measurement → existing pages → new pages → off-site → recheck | IN | report.md §4 |

## beyondseo/playbooks/aeo-geo/aeo-content-writing-persona.md
| 1 | Formula: answer → context → steps → examples → comparison → proof → risks → FAQ → next step | IN | ai-search.md §2 answer formula |
| 2 | Preserve approved design/short copy; put extra detail in expandable section | IN (partly) | migrations-logs.md §4 diff/go-ahead; no explicit copy-length rule — low value |
| 3 | Don't invent PAA | IN | keywords.md §5 |
| 4 | Brief fields: target question, short answer, proof, FAQs, schema, links, external proof, CTA | IN | content.md §1 brief |

## beyondseo/playbooks/aeo-geo/ai-friendly-seo-master-workflow.md
| 1 | Scoring /100: Tech 15, Content 15, AEO 15, GEO 15, Entity 15, Reputation 10, Conversation 10, Conversion 5 | REJECTED | duplicate of seo-master's weighted scorecard |
| 2 | Conversation SEO: turn each money keyword into a full human question and check the page answers it | IN | ai-search.md A7 fan-out |
| 3 | Never say "guarantees AI will show you" | IN | Guardrails |

## beyondseo/playbooks/aeo-geo/ai-overview-opportunity-audit.md
| 1 | Record AI answer presence, cited sources, brands mentioned, source patterns | IN | measure.md §4 round |

## beyondseo/playbooks/aeo-geo/ai-search-readiness.md
| 1 | Readiness score /100 (crawl 20, entity 20, answer 20, trust 20, structure 10, original 10) | REJECTED | seo-master forbids 0-100 citation-readiness score (ai-search.md §3) |
| 2 | Labels: Verified Mention / Verified Citation / Competitor Mention / Source Gap / Not Verified / Readiness Only | IN | measure.md §4 status + ai-search.md §5 |
| 3 | Test prompts: who is [brand]; best X in [place]; how much does X cost; X vs Y; how to choose a provider; [topic] for [profession] | MISSING | → measure.md §4 prompt library (4 templates beyond M1-M3) |
| 4 | YMYL disclaimers where needed | MISSING | merged into YMYL row (content-quality-audit #3) |

## beyondseo/playbooks/aeo-geo/answer-engine-optimization.md
| 1 | Question types: definition, process, cost, comparison, eligibility, risk, timeline, local, best-provider, trust | IN | ai-search.md A7 + snippet formats |
| 2 | Map each question to one asset (money-page FAQ, support article, comparison, cost page, glossary) | IN | keywords.md §5 step 5 |
| 3 | Local AEO answers: services in city, who provides, booking, areas, cost, same-day, proof | IN | verticals.md §4 |
| 4 | No fake/hidden/duplicate-everywhere FAQs | IN | content.md + S rules |

## beyondseo/playbooks/aeo-geo/citations-and-source-worthiness.md
| 1 | One citation-worthy asset per important cluster (data study, checklist, glossary, cost guide) | IN | G9 + content.md §3 "something built" |
| 2 | Weak signals: no author, no sources, no examples, promotional, outdated | IN | C2-C6, G6-G10 |

## beyondseo/playbooks/aeo-geo/conversation-seo-framework.md
| 1 | Conversation map per money keyword: main, follow-up, fear, cost, comparison, trust, proof, action questions | IN | A7 fan-out (price, comparison, risk, timing, next) |

## beyondseo/playbooks/aeo-geo/entity-seo.md + entity-seo/entity-seo-knowledge-graph.md
| 1 | Entity consistency fields: name, handle, logo, URL, address, phone, email, founder, category, services | IN | ai-search.md §4 layer 1 |
| 2 | Stable @id pattern `/#organization`, `/#website`, `/about/#founder` | IN | technical-seo.md §5 rule 3 |
| 3 | sameAs only real official profiles (LinkedIn, YouTube, GBP, Crunchbase, ORCID, GitHub…) | IN | ai-search.md §4 layer 3 |
| 4 | Review compilation page `/reviews/` with themes, quotes, links to external platforms | IN | verticals.md §4 reviews ladder "reviews page" |
| 5 | Review/AggregateRating only when valid | IN | S4 + review snippet rules |

## beyondseo/playbooks/aeo-geo/generative-engine-optimization.md
| 1 | GEO signals list (entity, topical authority, original insight, citations, mentions, reviews) | IN | ai-search.md §3-4 |
| 2 | "Add schema" as a GEO action | REJECTED | Google: no special markup for AI features; seo-master "no AI schema" |

## beyondseo/playbooks/aeo-geo/geo-ai-citation-optimization.md
| 1 | Citation block on authority pages: Claim / Evidence / Source link / Context / Limitation / Related page | MISSING | → ai-search.md §3 (template for subject+number+date+source) |
| 2 | Source-worthy pages: /about, /methodology, /case-studies, /certifications, /media | IN | G14, content.md §4 /facts |

## beyondseo/playbooks/aeo-geo/topical-authority.md
| 1 | Cluster review 0-10: hub 0-2, subtopics 0-2, support 0-2, internal links 0-2, proof/links 0-2; no total if a part is unreviewed | MISSING | → keywords.md §5 (cluster completeness check) |
| 2 | Support articles link to money pages; hubs link to subpages; breadcrumbs | IN | technical-seo.md growth plan step 5 |

## beyondseo/playbooks/audit/technical-seo-audit.md
| 1 | Crawl traps: filter/search parameters, infinite calendar/tag/page combinations | MISSING | → technical-seo.md §1 new check |
| 2 | Important links are crawlable `<a href>`, not JS click handlers | MISSING | → technical-seo.md §1 (Google crawlable-links doc) |
| 3 | Robots block ≠ noindex | IN | §1 notes |
| 4 | Status-code priority: 5xx on money pages critical; broken service pages high; blog medium; old URLs low | IN | T22 + severity classes |
| 5 | Same title/meta on every SPA route = red flag; per-route metadata + prerender | IN | O7 + T11 |
| 6 | Measurement foundation: GA4, GSC verified, conversion events (form, tel:, WhatsApp, booking), GBP UTM, thin thank-you pages noindexed | MISSING | → technical-seo.md new T-check / report.md |
| 7 | Don't recommend full rebuild when a template fix works | IN | O7 "fix the template once" |
| 8 | Image audit: dimensions, compression, lazy-load except hero | IN | technical-seo.md §2 fix order + O5 |

## beyondseo/playbooks/audit/on-page-seo-audit.md
| 1 | Title: clear, intent-matched, location if local, unique, not stuffed; don't obsess over char count | IN | O1 |
| 2 | Meta: intent, value, service/location, CTA | IN | O2 formula |
| 3 | One clear H1 recommended | IN | O3 (multiple valid H1s fine) |
| 4 | Service-page H2 set: what is, who's a candidate, process, cost/financing, benefits & risks, why us, FAQs, book | IN | content.md §4 money-page checklist |
| 5 | Course-page H2 set: what you'll learn, who for, tools, projects, curriculum, certificate, FAQs, enrol | MISSING | → verticals.md new §6 Education |
| 6 | Page-specific CTA label ("Book dental implant consultation"), not "Submit"/"Learn more"; trust proof next to CTA; repeat CTA after key sections | MISSING | → technical-seo.md O12 |
| 7 | Entity/topic coverage list per page | IN | content.md brief "secondary keywords and entities" |

## beyondseo/playbooks/audit/content-quality-audit.md
| 1 | Thin = intent unanswered, not word count; failed/partial capture can't prove absence | IN | C7 + Guardrails |
| 2 | Editorial triage /10 (intent, depth, originality, trust, conversion 0-2 each; 8-10 strong … 0-3 rebuild) | REJECTED | duplicate of page-quality.md §2 helpful-content grade |
| 3 | YMYL page needs reviewer credential, "reviewed by" + last-reviewed date, disclaimer, risks, alternatives, contact | MISSING | → technical-seo.md C3 note |
| 4 | Medical/dental service sections: candidacy, procedure, risks, recovery, cost/financing, alternatives, credentials, reviews, CTA | MISSING | merged into #3 |
| 5 | Duplicate copy: same intro across location pages, copied manufacturer text, repeated FAQ blocks | IN | verticals.md §4 + content.md scaled-content rule |
| 6 | Freshness priority topics: AI/software, medical, legal/financial, pricing | IN | C6 |

## beyondseo/playbooks/audit/conversion-seo-audit.md
| 1 | Lead model: required qualified visits = target leads ÷ conversion rate (500 at 10% = 5,000) | MISSING | → measure.md §5 |
| 2 | Default conversion rates 5-15% local, 1-5% courses | REJECTED | unsourced benchmarks; seo-master bans invented numbers |
| 3 | Friction: response-time expectation, call/WhatsApp backup, confirmation, too many competing CTAs | MISSING | merged into on-page #6 |
| 4 | Tracking gaps = high priority when lead goals exist | MISSING | merged into technical #6 |
| 5 | Chatbot audit | OFF-TOPIC row | not search |

## beyondseo/playbooks/audit/full-site-audit.md
| 1 | 20-step audit sequence | IN | Phase 2 order |
| 2 | Page inventory fields (type, status, indexability, canonical, title, H1, words, schema, links in/out, CTA) | IN | migrations-logs.md §2 SF columns |
| 3 | Keyword classes: Existing Winner, Fastest Win, Missing Money Page, Competitor-Owned, Topical Builder, Brand Defense, AEO Opportunity, Local Map Intent, Low-Value; each maps to page / GBP / link action / no-action | MISSING | → keywords.md new §4b keyword-to-action map |
| 4 | SEO Health /100 weights | REJECTED | duplicate scorer |
| 5 | GBP review: categories, services, photos, posts, Q&A | IN (partly) | verticals.md §4; Q&A see local row |

## beyondseo/playbooks/audit/schema-audit.md
| 1 | LocalBusiness fields: name, address, telephone, url, geo, openingHoursSpecification, priceRange, image; NAP = GBP | MISSING | → technical-seo.md §5 Recommend list |
| 2 | Course: provider, instructor, courseMode, hasCourseInstance; only real course pages | MISSING | → technical-seo.md §5 (no rich result; Course Info retired) |
| 3 | FAQPage "for AEO/GEO extraction support" | REJECTED | Google: no special markup for AI features |
| 4 | No ratings copied from third-party platforms; no sitewide duplicate aggregate rating | IN | review snippets rules |
| 5 | `mainEntityOfPage`/schema `url` = canonical URL | MISSING | → technical-seo.md §5 rule 1 |
| 6 | Schema server-rendered in final HTML; broken logo/image URLs | IN | S1 + site_audit.py |
| 7 | WebSite SearchAction "if site search exists" | IN | Retired list (no sitelinks box) |

## beyondseo/playbooks/audit/{crawlability-indexing, eeat-ylym-audit, internal-linking-audit, issue-prioritization, page-speed-core-web-vitals}.md
| 1 | Priority = Impact + Confidence − Effort − Risk | IN | report.md §2 (same formula) |
| 2 | Labels Must Fix Now / High Impact Next / Strategic Build / Monitor / Ignore | REJECTED | duplicate of BLOCKER/EQUITY LEAK/QUALITY SIGNAL |
| 3 | Fix money and conversion pages first for CWV | IN | §2 fix order |

## beyondseo/playbooks/keyword-research/keyword-discovery.md
| 1 | Every keyword becomes one action: defend / improve / new money page / support article / GBP action / AEO answer / link action / ignore | MISSING | merged into full-site #3 |
| 2 | Existing winners: 1-3 defend (CTR, conversion, don't rebuild); 4-10 push; 11-20 investigate | MISSING (partly) | striking distance IN; "defend 1-3, don't rebuild winning pages" → measure.md §2 |
| 3 | Google Trends is relative interest, not search volume | MISSING | → keywords.md rules |
| 4 | Business value 0-5 scale | REJECTED | duplicate of BP 0-3 |
| 5 | Local patterns: [service]+city, near me, best, emergency, cost+city, [provider]+city | IN | keywords.md §1 modifiers |

## beyondseo/playbooks/keyword-research/keyword-clustering.md
| 1 | Same ranking URLs + same page type → one page; different page types → separate | IN | keywords.md §4 SERP overlap |
| 2 | Hierarchy home → hub → sub-service → support → FAQ block | IN | keywords.md §5 hub/spoke |

## beyondseo/playbooks/keyword-research/keyword-to-page-map.md
| 1 | Map columns (keyword, cluster, intent, volume, rank, URL, competitor URL, page type, action, schema, CTA, confidence) | MISSING | merged into full-site #3 |
| 2 | Map to existing page before proposing a new one | IN | measure.md "updating page-2/3 beats new" |

## beyondseo/playbooks/keyword-research/{local-keyword-research, long-tail-keyword-plan, money-keyword-selection, search-intent-analysis, top-5-keyword-defense}.md
| 1 | Map pack dominates → website page + GBP/reviews/citations together | MISSING | → SERP-feature map (serp-gap #1) |
| 2 | Don't rebuild pages already winning | MISSING | merged into discovery #2 |

## beyondseo/playbooks/competitor-research/competitor-discovery.md + docs/discovery-and-competitors.md
| 1 | Competitor fit rubric: services 40, customers 25, markets 15, business model 10, language 5, evidence 5 | MISSING | → competitors-authority.md §2 (labelled a review heuristic) |
| 2 | Reject incompatible models first (directories, marketplaces, publishers ≠ direct) | IN | §2 Direct/Search/Aspirational |
| 3 | Report only supported competitors, even if two or none | IN | §2 "never pad" |

## beyondseo/playbooks/competitor-research/{competitor-crawl, competitor-matrix, authority-gap-analysis, service-page-gap-analysis}.md
| 1 | Matrix columns: page, reason, coverage, proof, links/reputation + confidence, links/schema/CTA, gap, action, capture date | IN | competitors-authority.md §4 |
| 2 | Stronger page ≠ proof of why it ranks | IN | Guardrails causation |

## beyondseo/playbooks/competitor-research/content-gap-analysis.md
| 1 | Gap types: missing money page, thin money page, missing support article, trust, local, AEO | IN | §3 gap types |
| 2 | Each support article must feed a money page | IN | keywords.md §5 linking rules |

## beyondseo/playbooks/competitor-research/serp-gap-analysis.md
| 1 | SERP-feature → action: local pack → GBP + local page; PAA → answer blocks; videos → video + transcript + VideoObject; directories dominate → claim profiles + citations; comparison pages → build one; ads present → commercial-intent confirmation | MISSING | → keywords.md §3 |
| 2 | Record per query: country, language, device, date, page types, features, AI cited sources | IN (partly) | measure.md §4 freeze setup |
| 3 | Competitor spread top 3/10/20/local pack/AI sources | IN | §2 count appearances |

## beyondseo/playbooks/local-seo/google-business-profile.md
| 1 | GBP UTM: `?utm_source=google&utm_medium=organic&utm_campaign=gbp` (+ `gbp_appointment` for booking link) | MISSING | → verticals.md §4 |
| 2 | Each major GBP service has a matching website page | MISSING | → verticals.md §4 |
| 3 | Secondary categories only for real services; never inaccurate categories | MISSING | → verticals.md §4 (GBP guidelines) |
| 4 | Q&A strategy: seed buyer questions | REJECTED | GBP Q&A was being discontinued by Google in late 2025 (verify current state); also self-seeding Q&A is risky |
| 5 | Ask reviewers to use service keywords | REJECTED | steering review text risks Google "fake engagement" policy |
| 6 | Posts for updates/offers; real recent photos | IN (photos) / MISSING low | posts: engagement only, no documented ranking effect — skip |

## beyondseo/playbooks/local-seo/map-pack-audit.md
| 1 | Record per map query: location, date, top 3, categories, ratings, review counts, distance pattern | IN | verticals.md §4 rank grid |
| 2 | Map-pack gap types: category, review, distance, services, photos/completeness, landing page, citation/NAP, authority | MISSING | → verticals.md §4 one line |
| 3 | No exact map rank claims without location/device/date or a grid tool | IN | rank grid + Guardrails |

## beyondseo/playbooks/local-seo/local-authority-links.md
| 1 | Local link types: chamber, trade/industry associations, sponsorships, local press, supplier/manufacturer "find a provider" listings, partner pages | MISSING | → competitors-authority.md §5 tactics (sponsorship links paid → rel="sponsored") |

## beyondseo/playbooks/local-seo/{local-landing-pages, nap-citation-audit, review-strategy, service-area-seo}.md
| 1 | Local page: service+city, NAP, local proof, reviews, map, nearby areas; no city-swap pages | IN | verticals.md §4 |
| 2 | Clean old addresses/phones, remove duplicate listings | IN | citations one canonical NAP |
| 3 | Location pages only with real service relevance + unique proof | IN | keywords.md §6 step 5 |

## beyondseo/playbooks/backlink-system/backlink-audit.md + anchor-text-strategy.md + toxic-link-risk.md
| 1 | Anchors from context; no universal percentage mix (source admits no basis) | IN | B3 heuristic |
| 2 | Toxic signals: casino/pills mix, spun articles, expired-domain networks, exact-match at scale | IN | B4 |
| 3 | Disavow only with strong evidence (manual action or a scheme you built); ignore low-value spam | MISSING | → competitors-authority.md §1 (Google disavow help) |

## beyondseo/playbooks/backlink-system/{backlink-outreach-prompts, guest-posting-system, digital-pr-system}.md
| 1 | Follow up once or twice max | MISSING | → competitors-authority.md §5 outreach |
| 2 | Templates: sponsorship / guest article / resource page | IN | §5 angles (resource-page fit) |

## beyondseo/playbooks/backlink-system/{backlink-quality-scoring, link-gap-analysis, paid-backlink-evaluation, niche-edit-evaluation}.md
| 1 | Replication order: same associations → real directories → partner listings → sponsorships → PR → relevant guest articles | MISSING | merged into local-authority-links #1 |
| 2 | Paid: use rel="sponsored"; avoid sites selling every niche, hundreds of paid outbound links | IN | B4 + rejected tactics |
| 3 | Niche edits "Buy/Negotiate" verdicts | REJECTED | link scheme unless qualified; seo-master rejects niche edits |
| 4 | After a placement: verify live target URL, anchor, rel, host page indexable; recheck ~+14 and +30 days | MISSING | → competitors-authority.md §5 |

## beyondseo/playbooks/backlink-system/{free-backlink-posting, free-paid-backlink-source-library, reputation-growth-plan}.md + docs/backlink-*.md + posting-sites.json
| 1 | 206-site free posting catalogue, 15/20 sources, five posts/week | REJECTED | link scheme risk (Google spam policies); seo-master rejects Web 2.0 / parasite posts |
| 2 | Sheet "DR" values unverified; never relabel DR as DA | IN | competitors-authority.md §1 DA/DR not Google |
| 3 | Syndicated copies: set canonical/original-source | MISSING low | not added (Google no longer recommends cross-domain canonical for syndication; uses noindex) — skip |

## beyondseo/playbooks/reputation-seo/reputation-proof-stack.md
| 1 | Review platforms by business type: agencies → Clutch, GoodFirms, G2; SaaS → G2/Capterra; local → Google, Facebook, Yelp | MISSING (partly) | → verticals.md §1 B2B (Clutch/GoodFirms) |
| 2 | Free sources Medium, Dev.to, Blogspot for authority | REJECTED | parasite/self-published, seo-master rejected tactics |

## beyondseo/playbooks/reputation-seo/third-party-authority-article-system.md
| 1 | Write "neutral" third-party articles that insert the brand as one example | REJECTED | disguised self-promotion; Google site-reputation-abuse; seo-master bans parasite listicles |

## beyondseo/playbooks/strategy/{30,60,90-day-plan, seo-roadmap-generator, 500-query, 5000-visitor, blog-support, content-hub, service-page}.md
| 1 | Month 1 = tracking + blockers + existing winners; month 2 = money pages + clusters; month 3 = authority + refresh | IN | report.md §4 roadmap |
| 2 | High-impression low-CTR → title/meta; high-traffic low-conversion → CTA/trust | MISSING (second half) | → measure.md §2 |
| 3 | Lead lever split example (250 service, 100 GBP…) | REJECTED | illustrative numbers, no source |
| 4 | Acceptance check (completion) kept separate from KPI (performance) | IN | report.md §4 roadmap columns |
| 5 | Quantity quotas (8-15 articles, 10-25 links) | REJECTED | source itself says not defaults |

## beyondseo/playbooks/templates/*.md + examples/*.md
| 1 | Complete-plan sections and report templates | IN | report.md §4 |
| 2 | Proposal wording: "increase probability", never "guaranteed ranking" | IN | Guardrails |

## beyondseo/playbooks/industry-playbooks/README.md
| 1 | Education/course: crawlable course pages, Course schema, instructor proof, curriculum, outcomes, certificates | MISSING | → verticals.md §6 Education |
| 2 | Real estate: community pages, property-type pages, local guides | MISSING low | → verticals.md one line |
| 3 | SaaS: templates, changelogs, docs | IN (docs) | verticals.md §2 |

## beyondseo/playbooks/reporting/README.md
| 1 | Monthly report: if rankings didn't move, name the reason (implementation delay, indexing delay, authority gap, competitive SERP, content not published, tracking issue, volatility) | MISSING | → report.md §6 monthly |
| 2 | Plain-language client rule | IN | Voice |

## beyondseo/docs/operations.md (GSC + Lighthouse + entity review)
| 1 | Never add query-table totals to page-table totals; query exports omit anonymised queries | MISSING | → measure.md §1 |
| 2 | Triage filter impressions ≥100 and CTR ≤2% is a filter, not a benchmark | REJECTED | dup of striking-distance method |
| 3 | Entity review: conflicting names/publishers across JSON-LD are review candidates, not errors | IN | S rule 3 merge scattered blocks |

## beyondseo/docs/{website-work, scoring-explained, seo-house, deep-research, discovery-diagnostics, questions, reputation-prospects}.md
| 1 | Never invent sitemap lastmod | IN | T9 |
| 2 | Keep a dated baseline; label a methodology change separately from a site change | IN | report.md §5 dated files |

## beyondseo/src/beyondseo/engine.py, extract.py, evidence.py, diagnostics.py (core rules)
| 1 | Soft-404 content screen: 200 page whose title/H1 starts "404"/"page not found" and main text ≤100 words | MISSING | → technical-seo.md T7 |
| 2 | Rendered main text > raw + 50 words → content depends on JS | IN | T11 / G2 |
| 3 | Duplicate main-text hash across URLs | MISSING low | → O7 one clause |
| 4 | Canonical target 4xx / noindex / soft-404 | IN | T10 |
| 5 | Sitemap URL that redirects / noindex / canonicalises elsewhere | IN | T8 |
| 6 | hreflang target error or no return link | IN | T16 |
| 7 | Redirect chain >1 hop | IN | T6 |
| 8 | Orphan = in sitemap, zero observed inbound anchors (candidate only) | IN | T14 |

## OFF-TOPIC (beyondseo)
CHANGELOG.md, CONTRIBUTING.md, SECURITY.md, THIRD_PARTY_NOTICES.md, .github/pull_request_template.md, assets/README.md, media/README.md, media/paperworks/source/README.md, docs/README.md, docs/agent-installation.md, docs/architecture.md, docs/browser.md, docs/browser-search.md, docs/branded-reports.md, docs/development.md, docs/lovable.md, docs/permissions.md, docs/setup.md, examples/README.md, examples/audit-walkthrough.md, README.md (marketing/install), scripts/*.py (install, release, PDF import, backlink catalog planner), src/beyondseo/{cli, doctor, google_access, monitor, network, projects, publishing, render, reports, research*, review, discovery, offsite, onsite, backlinks, reputation, content}.py (tooling; rules captured above).

# B. mverab__eGEOagents

## .claude/skills/content-scoring/SKILL.md + agents/geo-analyzer.md + site concepts/geo-features.md
| 1 | 10 E-GEO features incl. ranking emphasis (superlatives), urgency, competitive framing; 0-100 sum | REJECTED | preprint (arXiv 2511.20867) on LLM re-ranker for e-commerce; its own harness is a proxy; conflicts with seo-master "no marketing adjectives"; keyword-heuristic analyzer |
| 2 | Social proof must be real numbers with dates, or omitted | IN | content.md house rules |
| 3 | Every number has a source or a date | IN | ai-search.md §3 |
| 4 | Paragraph ≤ ~4 lines; descriptive H2s | IN | content.md §2 (2-3 sentences) |

## .claude/skills/competitive-analysis/SKILL.md + agents/geo-ranker.md
| 1 | Generate 5 hypothetical competitor archetypes and a ranking prediction | REJECTED | fabricated competitors/rankings; seo-master "never invent" |
| 2 | Ranker weights intent 30 / completeness 20 / trust 20 / actionability 15 / clarity 15 | REJECTED | LLM-judged citation probability; AUC 0.56 in source's own test |

## .claude/skills/schema-generator/SKILL.md + agents/geo-indexer.md
| 1 | SoftwareApplication with AggregateRating placeholders; Product with sample 4.8/150 rating | REJECTED | self-serving / unverifiable ratings; S4 |
| 2 | HowTo schema for how-to guides | REJECTED | HowTo rich result removed 2023 |
| 3 | `[FILL: …]` placeholders for human input | IN | `TO CONFIRM` / `[ADD: …]` |
| 4 | Organization with PostalAddress + ContactPoint | IN | entity_schema.py + S2 |
| 5 | Service with serviceType, provider, areaServed, hasOfferCatalog | IN (hasOfferCatalog new, minor) | §5 Service |

## .claude/skills/validation-doctor/SKILL.md
| 1 | No SERP data source → don't claim competitor positioning; fetch-only = low confidence | IN | Guardrails |

## .claude/skills/geo-loop/SKILL.md + commands/geo-loop.md + docs/geo-loop.md
| 1 | One unit of work per run; append-only history; never fabricate; uncited claim = low confidence | IN | Guardrails |
| 2 | Signal when a tracked URL moves ≥3 positions | IN | measure.md §2 BIG WIN/SLIP ±3 |
| 3 | Escalate "absent from top 10" only after 3 consecutive observations | MISSING | → measure.md §4/§2 persistence rule |
| 4 | AI Overview: escalate uncited only after 3 observations where an AIO was shown; a pass with no AIO is "unobservable", not uncited; list up to 5 cited-instead domains | MISSING | → measure.md §4 |
| 5 | Grade applied changes at +7, +14, +28 days; improvement with no logged change = "resolved_unattributed" | MISSING | → report.md §6 check-in calendar |
| 6 | Page drift snapshot: content hash, title, meta, JSON-LD types, word count per run | MISSING low | → measure.md §4 one line |
| 7 | One query → one owner page (anti-cannibalisation guardrail) | IN | keywords.md §3 one cluster = one page |

## .claude/agents/geo-rewriter.md + egeo/fidelity.py + docs/cli.md
| 1 | Rewrite may change wording/order only: heading unchanged, no link added/removed, no number added/removed, table rows not reduced, code blocks identical, length ratio 0.8-1.6 (checked when original ≥20 words); one repair attempt, else withhold | MISSING | → content.md §2 gate + new script |
| 2 | Rewriter must not drop "last verified" dates, primary-source links or data (observed failure on long pages) | MISSING | merged into #1 |
| 3 | "Competitive framing / add ranking emphasis, urgency" | REJECTED | see content-scoring #1 |

## .claude/output-styles/geo-optimizer.md + commands/*.md + GEO-SYSTEM-BLUEPRINT.md + AGENTS.md + CLAUDE.md files
| 1 | "Estimated ranking #5 → #2", "Score 45 → 82" in output | REJECTED | invented ranking prediction |
| 2 | Never fabricate statistics/testimonials | IN | content.md |

## site/.../guides/rank-in-chatgpt-search.md
| 1 | OAI-SearchBot (search) vs GPTBot (training) vs ChatGPT-User (user fetch) | IN | ai-search.md §1 |
| 2 | ChatGPT search draws on Bing's index; check URL indexed in Bing Webmaster Tools | IN | G4 |
| 3 | IndexNow HTTP 200 = "received", not "indexed" | MISSING | → technical-seo.md §1 notes |
| 4 | Indexed in Bing and still uncited after a month → citability/authority problem | REJECTED | unsourced timeline |
| 5 | FAQ/HowTo/Article markup "reduces parsing risk" | REJECTED | Google: no special markup; HowTo retired |
| 6 | Get listed on the directories/lists ChatGPT already cites for the category | IN | §3 citation gap |

## site/.../guides/rank-in-perplexity.md + case-study.md
| 1 | Perplexity cites aggregators, curated lists, dated comparisons; cited domains = distribution list | IN | competitors-authority.md §3 |
| 2 | Curated (awesome-*) lists: read inclusion criteria; a silently closed PR → ask for criteria, never spam | MISSING | → competitors-authority.md §5 (dev-tool niche) |
| 3 | Fixed 8-10 queries, weekly, record cited domains; branded hit ≠ category win | IN | measure.md §4 |
| 4 | Re-run a one-week spike before acting | IN | measure.md §4 "trend only across several rounds" |
| 5 | Visible "Last verified" date + stated methodology on comparison pages | IN | content.md listicle "How we evaluated"; G10 |
| 6 | GitHub stars don't drive Perplexity mentions (n=1 case) | REJECTED | anecdotal single case |

## site/.../guides/track-ai-citations.md + docs/baseline-evidence-loop-2026-09-11.md
| 1 | Discard runs with empty answers (failed call looks like "not cited") | IN | measure.md §4 failed runs excluded |
| 2 | If fewer than half the prompts return usable answers, mark the whole round invalid | MISSING | → measure.md §4 |
| 3 | One snapshot can move 1-2 of 10 on noise | IN | day-1/day-8 baseline variance |
| 4 | Hosted trackers list (Profound, Peec, Otterly…) | REJECTED | vendor list, unbenchmarked |

## site/.../concepts/what-is-llms-txt.md
| 1 | llms.txt = proposal, no major engine committed; cheap | IN | ai-search.md llms.txt |
| 2 | Curate 10-20 key pages; optional `/llms-full.txt` full-text companion; one canonical entity sentence in the `>` summary | MISSING low | → ai-search.md llms.txt validity bullet |

## site/.../concepts/{what-is-geo, what-is-aeo, geo-vs-seo}.md
| 1 | "AI engines ignore backlink volume"; "add llms.txt" as AEO lever | REJECTED | unsourced; contradicts Google AI-features guide |
| 2 | Answer blocks 40-170 words | IN | ai-search.md §2 bands (hints) |

## site/.../research.md + eval/jev_selection/{README, PREREG-v4}.md + docs/evaluation.md + docs/plans/*
| 1 | Pre-registered LLM-judge citation test: AUC 0.559 [0.489-0.637], gate 0.65 failed | IN | ai-search.md §3 ("AUC 0.56, a coin flip") |
| 2 | Judge picked own page in 5-6/10 vs cited 3/10: text quality ≠ citation, engines weigh authority | IN | measure.md §5 gauges |
| 3 | LLM-ranker harness = proxy, never evidence of real rank | IN | Guardrails |
| 4 | E-GEO preprint is not peer-reviewed; GEO KDD 2024 is the anchor | IN | ai-search.md research basis |

## site/.../docs/url-audit.md + egeo/url_audit.py
| 1 | AI-search crawler check: no robots.txt (404) = pass; HTML robots body = unverifiable; training blocks noted not failed | IN | ai-search.md §1 + ai_crawl_check.py |
| 2 | Bot-challenge markers: Cloudflare `_cf_chl_opt`/`cf-chl-`, PerimeterX `px-captcha`/`_pxAppId`, DataDome `captcha-delivery.com`, Imperva `_Incapsula_Resource`, Akamai `sec-if-cpt`, titles "Just a moment...", "Attention Required! \| Cloudflare", "Pardon Our Interruption", "Access to this page has been denied"; on 200/403/429/503 with <150 visible words | MISSING | → technical-seo.md T15 (+ site_audit.py) |
| 3 | ≥150 visible words without JS | IN | ai_crawl_check.py MIN_WORDS 150 |
| 4 | Exactly one H1 = pass | REJECTED | Google: multiple H1s fine (O3) |
| 5 | llms.txt missing = fail | REJECTED | seo-master: never scored |
| 6 | No single aggregate score; show breakdown + evidence | IN | report.md (scorecard is per-check; no LLM score) |
| 7 | `unverifiable` status never counts as pass or fail | IN | `na` status |

## egeo/decide.py, gaps.py, sources.py, judge.py, jev.py, loop.py
| 1 | Rules captured under geo-loop rows (3 observations, 7/14/28 windows, unattributed) | — | see above |
| 2 | Own section judged ahead of cited sources → gap likely off-page; list cited sources as outreach targets | IN | measure.md §4 "competitor cited → get onto the cited page" |

## collectors/{README, serp.py, page.py, ai_overview.py}
| 1 | Record AIO `available: false` as a valid observation | MISSING | merged into geo-loop #4 |
| 2 | Normalise cited URLs: strip `www.`, tracking params | MISSING low | merged |
| 3 | Fail loudly; never write a partial record | IN | failed runs excluded |

## README.md, USAGE.md, docs/{faq, how-it-works, examples, getting-started, audit-service, pilot/*, skills-sh-playbook}.md, site docs {cli, faq, getting-started, how-it-works, mcp-server, evaluation}.md, geo-output/*, examples/*
| 1 | Example output invents "4.9/5 from 2,500+ G2 reviews" / AggregateRating for own brand | REJECTED | fabricated + self-serving review markup |
| 2 | Thin pages gain structure; long sourced pages lose dates/links in rewrites | IN/MISSING | merged into fidelity row |

## OFF-TOPIC (eGEOagents)
.github/** (launch materials, templates, qa-report, release notes, GITHUB_SETUP), CODE_OF_CONDUCT.md, CONTRIBUTING.md, CHANGELOG.md, SUBSTRATE.md + egeo/resources/SUBSTRATE.md (workspace file contract), openspec/** (AGENTS.md, project.md, change proposals/specs: process specs; rules captured above), collectors/fixtures/README.md, site/README.md, .claude/agents/coder.md, docs/plans/*, compare/*.md (tool roundups), egeo/{cli, runtimes, workspace, pipeline, agents, substrate_lint, audit_service}.py, llm_client.py, geo_eval.py, scripts/*.py.
