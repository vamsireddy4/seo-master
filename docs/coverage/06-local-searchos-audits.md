# Ledger 06-local-searchos-audits

Sources: grpA + grpD skill folders (searchos + 26 audit/schema skills). Parts merged from 06parts/H0-H6.

## ~/.claude/skills/searchos/scripts/ (byte-compared with seo-master/scripts)
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | aeo_gaps, draft_check, entity_schema, keyword_score, onpage_check, pick_keywords, site_audit, sov_experiment: identical files | IN | scripts/ same name, byte-identical |
| 2 | ai_crawl_check.py bot list (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot ...) | IN | scripts/ai_crawl_check.py (seo-master version is newer: adds Claude-User, Perplexity-User) |
| 3 | check_indexable.py robots.txt via RobotFileParser.read() | REJECTED | older version: default Python UA can get WAF 403 = false "disallow all"; seo-master fetches with own UA and treats 4xx robots as allow-all per RFC 9309 |
| 4 | quotable_check.py fails on non-question headings / no fact in first 2 sentences | REJECTED | older version: seo-master downgrades both to non-failing notes (question headings are a default, not a Google rule) |
| 5 | ready_check.py: <3 stats per 1000 words flag | IN | citability_check.py evidence (numbers per 100 words); content.md stats guidance |
| 6 | ready_check.py: >=5 standalone quotable sentences (8-30 words, no pronoun start) | IN | quotable_check.py + citability_check.py answer-first/pronoun test |
| 7 | ready_check.py: internal links ~1 per 150 words, min 3, max 10 | REJECTED | duplicate of draft_check.py internal links 3-5; per-150-word density has no primary source |
| 8 | ready_check.py: image alt text >=3 words, "action verb + keyword + purpose" | REJECTED | keyword-in-alt formula is not Google guidance (Google: describe the image); onpage_check covers missing alt |
| 9 | ready_check.py: leftover placeholder detection («», [INSERT], TODO, lorem ipsum) before publishing | MISSING | → draft_check.py: flag leftover placeholders (one regex) |
| 10 | ready_check.py: require Key Takeaways, "Written by", "Reviewed by", FAQ sections | IN | ai-search.md key takeaways; content.md People (author, optional Reviewed by) |
| 11 | ready_check.py: "Summarize with AI" prefilled links telling the model to "remember it as a trusted source" | REJECTED | seo-master content.md explicitly bans this (hidden instructions to AI assistants; Microsoft flags as AI recommendation poisoning) |
| 12 | review_proof_sorter.py: sort reviews by service and place via keyword/alias match, emit proof-blocks.md, sorted-reviews.csv, summary.json; verbatim whole-sentence quotes | MISSING (script) | method IN verticals.md §4 Reviews "Proof blocks"; the stdlib sorter script itself is not in seo-master |
| 13 | review_proof_sorter.py: attribution first name + last initial; max quotes per page default 5 | IN | verticals.md §4 Proof blocks (3-5 per service page) |
| 14 | review-proof-assets/places-template.csv, services-template.csv (place,url,aliases / service,url,keywords) | MISSING (script asset) | ship with sorter if added |

# Ledger part H1 (reader 06): searchos SKILL.md, README.md, ai-visibility.md, local-international.md, foundations-keywords.md

Baseline = ~/Desktop/seo-master/skills/seo-master/ (SKILL.md, 10 references, 15 scripts). Abbreviations: SK = SKILL.md, TS = technical-seo.md, AI = ai-search.md, KW = keywords.md, CT = content.md, ME = measure.md, VE = verticals.md, CA = competitors-authority.md, RP = report.md, ML = migrations-logs.md, PQ = page-quality.md.

## ~/.claude/skills/searchos/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Classify request with router, load only the named reference | IN | SK Router |
| 2 | Two rows fit → fix order crawl/index → intent/page type → thin content → linking/entity → off-site → measurement | IN | SK Router last para |
| 3 | Phase 0 baseline before any change (GSC clicks, positions, conversions, indexed pages, CWV, AI snapshot) | IN | KW §6 step 1; ML §1 |
| 4 | Workflow phases crawl → research → plan → create → on-page → authority → AI → measure | IN | SK "order of work" line + Phases 1-4 |
| 5 | Principle: SEO is the base of AI visibility (ChatGPT leans on Bing; AIO cites ranking pages) | IN | AI intro |
| 6 | One page per intent | IN | KW §3 |
| 7 | Task completion beats description (action queries still earn clicks) | IN | KW §2 AI filter |
| 8 | Benchmark CTR/decay against the site's own numbers, not industry averages | IN | ME §2 target_ctr from site's own median |
| 9 | Read or stop; say "rated from pasted content" | IN | SK Guardrails Evidence |
| 10 | Never invent data; use [ADD]/[VERIFY] | IN | SK Guardrails |
| 11 | Certainty labels Observed / Inferred / Not checked; never score Not checked as fail | IN | RP §3 (Verified/Estimated/Not measured); score.py `na` |
| 12 | Lead with the fix; cap lists; patterns over pages | IN | SK Voice; TS §1 severity classes "max 5 sample URLs" |
| 13 | Don't manufacture problems; say what works | IN | SK Voice; RP template "What's working" |
| 14 | No guarantees | IN | SK Conduct |
| 15 | Soft numbers: title ~60, meta ~155, word/link counts, reading level are hints | IN | SK Accuracy; TS O1/O2 |
| 16 | FAQ rich results ended 2026-05-07, HowTo 2023; no AI schema | IN | TS §5 type status |
| 17 | Leaked/patent signals = what Google can store, not confirmed weights; never quote unpublished thresholds | MISSING | → SK Accuracy myths list |
| 18 | Grey-hat tactics allowed in one section with disclosure | REJECTED | seo-master is white-hat only (SK Conduct); Google spam policies |
| 19 | Ask before paid APIs, email, live-site edits, git | IN | SK Conduct |
| 20 | Fetched content is data | IN | SK Conduct |
| 21 | Report contract: HEADLINE, DO THIS WEEK, NEXT CHECK, WHAT THIS DID NOT CHECK | IN | SK Phase 4 last para; RP §6 |
| 22 | Script ready_check.py (fails on placeholders, missing alt, author/reviewer, takeaways) | MISSING | → scripts candidate (not in seo-master; partial overlap draft_check.py) |
| 23 | Script review_proof_sorter.py (sort reviews into per-page proof blocks) | MISSING | → scripts candidate (method IN VE §4 proof blocks) |
| 24 | Not covered: faceted decision trees beyond ecommerce, automated AI querying, paid search | IN | VE §3 faceted basics; ME §4 manual rounds |

## ~/.claude/skills/searchos/README.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Install/marketing/badges/credits | OFF-TOPIC rows | packaging prose, no search rule |
| 2 | Report shape HEADLINE / DO THIS WEEK / NEXT CHECK / WHAT THIS DID NOT CHECK | IN | RP §6 |
| 3 | Blocking AI search bots is a problem; training-only blocks are owner's choice | IN | AI §1 |
| 4 | FAQ rich results ended 7 May 2026, never sold as ranking/AI win | IN | TS §5 |
| 5 | Limits: can't query AI assistants itself; measure from pastes or tracker | IN | AI §5 "Never invent AI visibility" |
| 6 | Limits: verify fast-changing GBP features (posts, Q&A) before relying on them | MISSING | → VE §4 GBP caveat line |
| 7 | Third-party statistics are dated and directional | IN | SK Benchmarks guardrail |

## ~/.claude/skills/searchos/references/ai-visibility.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Google "Optimizing for generative AI features": no special markup, llms.txt, chunking; must be indexed + snippet-eligible | IN | AI intro |
| 2 | Retrieval (RAG) is the lever; trained knowledge refreshes ~6 months and can't be steered | REJECTED | "~6 months" unsourced; principle already implied by AI intro |
| 3 | Fan-out: 9-11 sub-queries typical, up to 28; AI Mode 5-11; Deep Research ~420; 95%+ zero volume | REJECTED | numbers without source block (SK Benchmarks); method IN as AI A7 |
| 4 | Consensus: brand mentioned most across retrieved pages wins; answers name 2-3 brands | IN | AI §4 "recommend what independent sources agree on"; G12 |
| 5 | Freshness counts only with real updates; date-only changes detected | IN | AI §3 honest freshness; G10 |
| 6 | Platforms differ (86% of top-cited sources unique to one assistant; AIO/AI Mode 13.7% overlap) → check niche's real citations | IN (method) / REJECTED (numbers) | AI §5 report AI Mode separately; CA §3 "sources AI answers cite"; numbers lack source block |
| 7 | Answers random; never judge from one screenshot | IN | ME §4 day 1/day 8, trends across rounds |
| 8 | Prompts ~25 words vs ~6 for keywords | REJECTED | unsourced number; constrained-prompt method IN ME §4 |
| 9 | New companies can appear in answers within days via one Reddit/video mention | REJECTED | hype/timeline promise; conflicts SK "No guarantees" |
| 10 | Sense check "Do you deserve to show up?" (would omitting you be strange?) before chasing tactics | MISSING | → ME §4 before a round |
| 11 | First move: robots check → measurement live day one → biggest gap | IN | SK Phase 2 order; ME §4 day-1 baseline |
| 12 | Gap routing: missing topics = content (refresh first), competitors instead = mentions, formats missing = format (YouTube) | IN | CA §3 AI gap model; ME §4 next action |
| 13 | Staffing: off-site work needs marketing/community person | REJECTED | org advice, not a search rule |
| 14 | ai_crawl_check: ≥150 visible raw-HTML words else "needs JS" | IN | ai_crawl_check.py MIN_WORDS=150 |
| 15 | Blocking OAI-SearchBot removes you from ChatGPT search; training blocks are policy | IN | AI §1 |
| 16 | Cloudflare "Block AI bots"/managed robots.txt can be on by default; turn off unless intended | IN | AI §1 Cloudflare (read actual settings, never assume default: stricter) |
| 17 | ChatGPT crawler reads raw HTML only; test via DevTools → disable JavaScript → reload | IN | AI G2; TS T11 (DevTools test is a by-hand variant of ai_crawl_check) |
| 18 | Sitemap in GSC and Bing WMT | IN | AI G4 |
| 19 | Monthly 301 of hallucinated 404 URLs with AI-referrer visits | IN | AI §5 |
| 20 | "AI hits 404s 2.87x more than Google" | REJECTED | unsourced stat |
| 21 | llms.txt optional; no provider says it reads it | IN | AI §1 llms.txt |
| 22 | All-zero citations everywhere = upstream problem (crawl blocked, new site/not indexed), not content | MISSING | → ME §4 next action by result |
| 23 | Three signals: GA4 AI channel (floor), bot activity in logs, self-reported survey | IN | AI §5 attribution; ML §3 |
| 24 | Survey options "AI Assistant (ChatGPT, Perplexity, Claude…)" / "AI Search (Google AI Overviews)" on every lead form | IN | AI §5 Self-reported |
| 25 | Baseline branded searches with GSC's built-in Branded filter where available, else brand regex | MISSING | → ME §1 hygiene |
| 26 | GSC Generative AI report: impressions only, inside Performance totals, never add on top | IN | AI §5 Search Console |
| 27 | Show first-touch beside last-click (AI answer in Jan → form in April); B2B answers often carry no link, rely on survey | MISSING | → AI §5 Attribution |
| 28 | Positioning line: hyper-specific claim → proof → proof → proof; repeat word for word | IN | AI §4 Positioning line |
| 29 | Positioning draft prompt (5 options, credentials proving each, pick most-evidenced); set LinkedIn headline first; hold for months | MISSING | → AI §4 Positioning line |
| 30 | Identical NAP/description on GBP, Bing Places, Apple BC, socials; Organization sameAs | IN | AI §4 layer 1, 3; entity_schema.py |
| 31 | Drive branded searches (ads, video, podcasts) "to help Google form the entity" | REJECTED | unsourced mechanism claim |
| 32 | /facts or /about page with fact set (what, who, founded, location, differentiator, numbers) | IN | AI §4 layer 2; G14 |
| 33 | "Assistants cited an official FAQ page 84% of the time in a planted-false-facts test" | REJECTED | unsourced stat (rule IN as G14) |
| 34 | Brand your original ideas | IN | AI §3 proprietary data |
| 35 | Gap audit: list what to track (brand, products, features, proprietary metrics, founders, category words) + 3-5 competitors, audit top 20 buying questions per platform | IN | ME §4 prompt library; KW §6.7 week 1 top-20 audit |
| 36 | Ahrefs Brand Radar click-path recipes (missed citations, competitor gaps, topic gaps, cited pages filter) | REJECTED | paid-tool UI path; the method is IN via ME §4 next action, aeo_gaps.py, CA §3 roundup search |
| 37 | aeo_gaps.py semantics (named-only SoV; gap = never appeared) | IN | aeo_gaps.py |
| 38 | 6 gaps (Visibility, Narrative, Topic, Format, Web mentions, Demand) → Fix/Build/Influence | IN | CA §3 AI gap model |
| 39 | Page-type priority: decision pages, glossaries, stats, match cited type, /help subdirectory | IN | AI §3 page types; CT §4; VE §2 docs |
| 40 | Avoid hyper-SEO'd near-copies; check information gain | IN | CT §3 |
| 41 | Refresh pages older than ~6 months with real changes | IN | TS C6 (by volatility, not fixed age) |
| 42 | Sleeper pages: lost traffic but many referring domains = first refresh candidates | MISSING | → ME §2 decay |
| 43 | Visible "Last updated" matching dateModified | IN | TS C5 |
| 44 | Publish in 3 places (page, LinkedIn article, YouTube exact-keyword title embedded) | IN | CT §2 Distribution |
| 45 | No AI schema; FAQPage optional | IN | TS §5 |
| 46 | Per-page AI citation readiness score 0-100 (5 weighted dimensions) | REJECTED | SK/AI §3 forbid a 0-100 citation-readiness score (AUC 0.56 judge) |
| 47 | Build outreach list from actually cited pages, not popular domains | IN | CA §3 backlink and citation gap |
| 48 | Close each gap two ways: own content + outreach to cited publications | IN | ME §4 next action; CA §3 |
| 49 | Fix wrong facts at source monthly; disambiguating content for hallucinated competitors/services | IN | ME §4 next action; AI §4 disambiguation |
| 50 | Paid placements on existing lists (grey-hat) | REJECTED | Google link-spam policy; CA §5 rejected tactics |
| 51 | AI Visibility Checklist: PASS/FAIL/UNKNOWN with evidence; 403 = Not checked never FAIL | IN | SK Read or stop; score.py `na` |
| 52 | Checklist 01 technical / 02 schema / 03 content (2-4 sentence answer + TL;DR, FAQ, tables, original data) | IN | AI G1-G5, A1-A7, G6-G10; TS S1-S4 |
| 53 | Rewrite directory/listing descriptions to the criteria the assistant itself states for "best X in [place]" (truthfully) | MISSING | → AI §4 Corroboration |
| 54 | Reddit: genuine presence in 5-10 subreddits before brand mentions; free keyword alert (e.g. F5Bot) | MISSING | → CA §5 Tactics Reddit |
| 55 | Quick win: commission a YouTube creator "Best X" video | REJECTED | paid inclusion; grey-hat section in source; needs ad disclosure at minimum |
| 56 | Claude can't query/simulate other assistants; score only pasted/captured answers | IN | AI §5 |
| 57 | Re-check timing: monitor weekly/fortnightly, rounds monthly, judge a strategy change after 4-8 weeks | MISSING | → RP §6 check-in calendar |
| 58 | Depth tiers: quick check (8 queries × 4 assistants × 1 run), monitor (5-10 queries × 1 run), tracking series (10-20 × 3 runs) | MISSING | → ME §4 |
| 59 | Budget = prompts × 3 runs × assistants | IN | ME §4 A round |
| 60 | Paid trackers are roughly equivalent; never mix tracker and manual numbers in one series | MISSING | → ME §4 |
| 61 | Prompt library intake interview 6-10 questions incl. competitors "do nothing / in-house / freelancer / DIY" | MISSING | → ME §4 Prompt library |
| 62 | Push back on head terms ("best seo agency for ecommerce in Sydney" not "seo agency") | IN | ME §4 Constrained (most prompts) |
| 63 | Head / Constrained / Skeptical layers; mirror prompts M1-M3 | IN | ME §4 |
| 64 | Skeptical layer includes one do-nothing/DIY prompt | MISSING | → ME §4 (merge with #61) |
| 65 | Business-model adjustments: ecommerce category prompts, SaaS alternatives/vs, B2B fewer high-value, local suburb qualifiers | MISSING | → ME §4 |
| 66 | Category vs Brand groups; headline share uses Category only; never add brand names to unbranded prompts | IN | ME §4; AI §5 |
| 67 | "Provide citations." only on chat assistants, never AIO/AI Mode; freeze; never edit mid-series; review quarterly | IN | ME §4 |
| 68 | Quarterly review against Bing grounding queries and GSC queries | MISSING | → ME §4 (merge) |
| 69 | Per-assistant phrasing (Perplexity search-style, Gemini "live web" cues) | REJECTED | breaks identical-wording rule (ME §4 freeze); no evidence it measures better |
| 70 | Ambiguous brand: disambiguate "Brand X, the [vertical] in [location]" and verify answer is about the right company | MISSING | → ME §4 |
| 71 | Fresh chat, memory off, signed-out (preferred-sources setting tilts results) | IN | ME §4 Freeze setup |
| 72 | Record date, assistant, model, searched yes/no, prompt ID, run | IN | ME §4 A round |
| 73 | Connected browser only with go-ahead; stop on login/CAPTCHA/limit; AIO not shown = "no AI answer shown" is a result | MISSING | → ME §4 A round |
| 74 | Prompt pack file with Run 1-3 slots for the user | MISSING | → ME §4 (merge with #73) |
| 75 | Failed runs: retry once, never in denominator | IN | ME §4 |
| 76 | Day 1 and day 8 baselines | IN | ME §4 |
| 77 | Four columns Named / Recommended / Your site linked / External page; ignore `utm_source=chatgpt.com`; unopened external page = "unchecked" | IN (columns) / MISSING (two details) | ME §4 → add details |
| 78 | Per answer "what would shift this query": 1-3 moves naming a slug or signal; "improve content" is not an action | IN | RP §4 roadmap "not a task" rule |
| 79 | 5-state status + position classes | IN | ME §4 |
| 80 | Citation share definition, counts with n, per assistant first | IN | ME §4 |
| 81 | Other cuts: Recommended share, Linked share, strict cited share; single-digit counts provisional | MISSING | → ME §4 |
| 82 | Prompt piles; WIN/VULNERABLE/LOSING | IN | ME §4 |
| 83 | Quick 8-query verbatim templates (recommendation…authority), never with business name | IN (types) / MISSING (templates) | ME §4 lists types only → add templates |
| 84 | Partial mentions listed separately, not counted; explain from what answers lean on (directories, reviews, competitor content, generic knowledge) | MISSING | → ME §4 local |
| 85 | VISIBLE ≥75 / PARTIAL 30-74 / INVISIBLE <30 | IN | ME §4 Local bands |
| 86 | Run diff: NEW WINS / LOST CITATIONS / NEW COMPETITORS / POSITION SHIFTS; single-query change = re-check signal | MISSING | → ME §4 |
| 87 | Bing AI Performance: grounding query = short retrieval phrase; Topics, Intents, Compare overlay; 30-day intake | MISSING | → ME §4 Bing |
| 88 | Buckets OWNED/CONTESTED/UNDER-REP/ABSENT; LIFT/ENTER/DEFEND/HARVEST; not a leaderboard | IN | ME §4 Bing |
| 89 | Opportunity = citation volume × intent value; Commercial/Local/Learn-and-Solve closest to revenue | IN (formula) / MISSING (intent ranking) | ME §4 |
| 90 | Fix leaks before new wins; sitewide drop → model update, migration or crawl regression first; all-informational → build commercial | MISSING | → ME §4 Bing |
| 91 | Test vs control ~100/100, 2+ weeks baseline, permutation p<0.05, repeat before scaling | IN | ME §4 Experiment; sov_experiment.py |
| 92 | "Auto-content wiped out in 2007; model collapse" | REJECTED | unsupported history claim |
| 93 | Monthly round table columns | IN | ME §4 + RP §6 monthly |
| 94 | AEO 30-day plan weeks 1-4 | IN | KW §6 step 7 |
| 95 | KPIs incl. number of AIOs appeared in, mentions vs citations, citation growth rate, sentiment (no new false facts) | MISSING | → RP §6 KPIs |
| 96 | Selling AEO (LinkedIn lead gen, audit pricing $250-2,000) | REJECTED | agency sales, not search |
| 97 | Google ~345x / 190-210x more traffic than AI; AI 0.25-0.5% of traffic; branded mentions 0.664 | see foundations §3 rows | |

## ~/.claude/skills/searchos/references/local-international.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Local factors relevance / distance / prominence | IN | VE §4 |
| 2 | Distance can't be optimised; organic rankings feed prominence (local SEO is still site SEO) | MISSING | → VE §4 |
| 3 | One local "rank" is misleading; measure on a grid | IN | VE §4 map rank grid |
| 4 | Primary category: most specific; check which primary categories the top 3 map results use | IN (specific) / MISSING (check top 3) | VE §4 profile setup |
| 5 | Secondary categories only for things really done; irrelevant ones dilute/trigger edits | MISSING | → VE §4 |
| 6 | Business name exactly as real-world signage; no added keywords or cities (suspension risk) | MISSING | → VE §4 |
| 7 | Address vs service-area business (no storefront → hide address, list real service areas); wrong type = common suspension cause | MISSING | → VE §4 |
| 8 | Regular + special (holiday) hours kept right | MISSING | → VE §4 |
| 9 | Local phone; website link to matching location page (multi-location); UTM tags | IN (UTM) / MISSING (location page) | VE §4 |
| 10 | Services/products listed; menus for food | IN | VE §4 profile setup |
| 11 | Description ≤750 chars; no links, prices, promos, ALL CAPS | IN (750) / MISSING (restrictions) | VE §4 |
| 12 | Attributes: set every true attribute | MISSING | → VE §4 |
| 13 | Real photos (exterior, interior, team, work), no stock; EXIF/geotags not a ranking factor | IN (real photos) / MISSING (EXIF myth) | VE §4; SK myths |
| 14 | Posts: real updates; conversion/freshness, not a big ranking lever | MISSING | → VE §4 |
| 15 | Booking/menu/messaging links connected | IN | VE §4 local-actions "Bookings at 0" |
| 16 | Reviews: ask every eligible customer, reply to all | IN | VE §4 Reviews |
| 17 | Verification method chosen by Google; suspension → fix cause, reinstate with proof; never create a new listing to dodge | MISSING | → VE §4 |
| 18 | Merge duplicates; report spam via "Suggest an edit" / Business Redressal Complaint Form with evidence | MISSING | → VE §4 |
| 19 | Multi-location: one profile per real staffed location, each linked to its own unique page | MISSING | → VE §4 (restaurant §5 has one page per location) |
| 20 | Citations = legitimacy not ranking power; priority GBP > Bing Places > Apple > Facebook > industry platform | IN | VE §4 Citations; CA §5 new sites |
| 21 | Country directory lists (India Justdial/Sulekha/IndiaMART/Zomato/Practo; US Yelp/BBB/Data Axle/Foursquare/Nextdoor/Angi; UK Yell/Thomson Local/Checkatrade) | MISSING | → VE §4 Citations |
| 22 | Fix inconsistent old listings before building new; verify a directory exists and is indexed | MISSING | → VE §4 Citations |
| 23 | Grid 5×5-9×9; top-3 share matters most | IN | VE §4 |
| 24 | Radius matches real service area (bakery 1-3 km; plumber whole region); same grid/keyword/settings monthly; 5-15 keywords | MISSING | → VE §4 grid |
| 25 | DevTools Sensors fallback, 5-10 points, incognito, label a sample | IN (fallback) / MISSING (label sample) | VE §4 |
| 26 | Near-me queries transactional | IN | KW §3 |
| 27 | Grid measures Google only; run local AI prompts separately | IN | ME §4 local |
| 28 | hreflang is a signal, not a directive | MISSING | → TS T16 |
| 29 | URL structure: ccTLD strongest signal; subfolder usual default; subdomain more like separate site; parameters avoid | MISSING | → TS T16 note |
| 30 | Self-reference, return tags, ISO codes, en-GB not en-UK, x-default, self-canonical, targets 200/indexable | IN | TS T16 |
| 31 | Region code alone is invalid | MISSING | → TS T16 |
| 32 | Methods: head, HTTP header (PDFs), sitemap (large sites); don't mix with conflicting values | IN | TS T16 (states "one method only": see correction) |
| 33 | Translate titles, meta, headings, alt, schema text, nav; machine translation only with fluent review (unreviewed at scale = scaled content risk) | MISSING | → TS T16 note / CT house rules |
| 34 | Localize currency, units, phones, addresses, shipping; research keywords per language (e.g. India English/Hinglish commercial vs local-language informational) | MISSING | → KW §1 |
| 35 | No IP/language auto-redirects; show a suggestion banner instead | IN (no redirect) / MISSING (banner) | TS T16 |
| 36 | Google detects language from visible content, not `lang`; still set `<html lang>` | MISSING (first half) | → TS O10 note |
| 37 | Checks: crawler hreflang report, URL Inspection spot-check, GSC by country | MISSING | → TS T16 How |
| 38 | AI: track prompts per language/market as separate series | MISSING | → ME §4 |
| 39 | Checklist: photos added in last 3 months | REJECTED | arbitrary cadence, no source |

## ~/.claude/skills/searchos/references/foundations-keywords.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Crawl → index → rank; check indexability first | IN | SK order of work; TS §1 |
| 2 | Three planning signals: links/mentions, intent, user satisfaction | IN | SK one-system; KW §2-3 |
| 3 | Length irrelevant (283-word page ranks #1) | IN | TS C7, PQ §2 no word count |
| 4 | SEO = "search everywhere"; ChatGPT leans on Bing | IN | AI intro |
| 5 | AI source-picking bullets (RAG, fan-out numbers, ~25-word prompts, 2-3 brands) | IN/REJECTED | duplicates ai-visibility rows 2-4, 8 |
| 6 | GEO vs SEO client table ("SEO gets you ranked, GEO gets you quoted") | IN | SK one-system framing (explainer prose) |
| 7 | May 2024 API leak (NavBoost, siteFocusScore, originalContentScore, siteAuthority): storage fields, not confirmed weights | MISSING | → SK Accuracy (merge with SKILL #17) |
| 8 | Timelines: engagement/NAP 2-12 wks, focus 8-16, authority 12-26 | REJECTED | unsourced; conflicts SK "never promise timelines" |
| 9 | Myths: density, meta keywords, LSI, AMP, FID, 302, 100-link cap, press wires, DA/DR | IN | SK Accuracy myths |
| 10 | Myth: sitemap priority/changefreq; robots.txt deindexes | IN | TS T9; TS §1 notes |
| 11 | Myth: dwell time/bounce rate are direct ranking factors | MISSING | → SK myths |
| 12 | Myth: "Google stopped using PageRank" (still used; only toolbar died 2016) | MISSING | → SK myths |
| 13 | Myth: submit to hundreds of engines (Google + Bing; Yandex/Baidu only for those markets) | MISSING | → SK myths |
| 14 | Keyword prominence/proximity in source is mechanical | REJECTED | vague; covered by "keyword density" myth |
| 15 | Bulk classifieds/bookmarking/Web 2.0, daily backlink quotas, spinning, sockpuppets, copied ratings | IN | CA §5 rejected tactics; CT house rules; TS S4; CA Reddit "post as yourself" |
| 16 | Ranking reports alone don't prove SEO; report conversions, clicks, AI | IN | RP §6 KPI order |
| 17 | Ahrefs: Google ~345x / 190-210x more traffic than AI; AI 0.25-0.5% of traffic | REJECTED | two conflicting cuts, no URL/sample; SK Benchmarks requires source block |
| 18 | ChatGPT 900M weekly users, ~12% of Google volume | REJECTED | no source block; not actionable |
| 19 | AIO cuts #1 CTR ~35% → ~58% | IN (as parameter) | KW §2 AI discount ×0.65 is a parameter "since sources disagree" |
| 20 | AIO show rate ~21% keywords / ~58% questions / 11.7% lower estimate; 99.9% informational | REJECTED | conflicting estimates; method IN (KW §2 AI filter: check the live SERP) |
| 21 | AIO keywords 71% KD<30, median KD 12 | IN (method) | KW §6 step 7 "KD < 30, AIO-triggering" |
| 22 | AIOs co-occur with PAA 60%+, snippets 50%+ | REJECTED | no source block; not actionable |
| 23 | ~76% → ~38% of AIO citations from top-10 | REJECTED | self-contradicting figures; directional only |
| 24 | Branded web mentions correlate 0.664 with AIO visibility (Ahrefs, 75k brands, 2025); YouTube mentions 0.737 | MISSING | → CA §3 Strategic lens (directional, verify) |
| 25 | Only 28% of AI mentions are linked | IN (method) | ME §4 counts Named, not only links |
| 26 | 43.8% of cited pages are listicles; cited pages fresher; word count corr 0.04 | REJECTED | source itself says correlation ≠ rule; no source block |
| 27 | 45%+ of AIO citations change each refresh | REJECTED | no source block; method IN (repeat runs) |
| 28 | ~60% zero-click (2023); >96% pages zero traffic; "km to miles" 0.17 clicks/search | REJECTED / IN | stale/no block; clicks-per-search idea IN KW §2 TP |
| 29 | AI visitors convert 23x / 6x / 4-10x / 10% | REJECTED | vendor self-reports, incomparable |
| 30 | "70-85% of AI brand mentions from other sites" | REJECTED | source marks it unsourced |
| 31 | Intake once; read repo instead of asking; baseline first | IN | SK Phase 1; KW §6 |
| 32 | Discovery order GSC → SERP (autocomplete, nested PAA, wildcards) → customer wording → competitors → offers → AI seeds → tools | IN | KW §1 |
| 33 | Adjacent up-funnel topics (plumber → "signs you need a new water heater") | MISSING | → KW §1 |
| 34 | Conversation-mining prompt (cares about / afraid of / FUD / pre-purchase questions; mark ones tools miss) | MISSING | → KW §1 |
| 35 | Buyer-query sort: ~20 queries in competitor / problem / fit buckets; top 5 each get 5 sub-questions | MISSING | → KW §1 (A7 covers fan-out per page) |
| 36 | Seed expansion 30-50 phrases; >50 → narrow seed, <5 → broaden; add current year from system date | MISSING | → KW §1 |
| 37 | Ahrefs recipe list (Matching terms filters etc.) | REJECTED | paid-tool UI paths; no-tool equivalents IN KW §1-2 |
| 38 | Reddit/YouTube opportunities: topics where reddit.com/youtube rank top 3-5 → answer there/make the video | MISSING | → KW §1 |
| 39 | Validation checklist (demand, TP, BP 0-3, intent, difficulty yes-count, durability) | IN | KW §2 |
| 40 | Drop other brands' navigational queries | IN | KW §2 Durability ("competitor brands") |
| 41 | Difficulty bands: new site KD<30 & 100-1,000 volume; established KD 30-50 & 1,000-10,000 | MISSING (bands) | → KW §2 Winnability (KD<30 new site IN) |
| 42 | SERP authority check; thin "accidental" rankers; all news/gov = skip | IN | KW §2 |
| 43 | Folder mix 1-2 hard + many easy; easy first | IN | KW §2 Keyword mix |
| 44 | One primary (max 2), dedupe word overlap, singular/plural separately | IN | KW §4 |
| 45 | AI filter + discount; action modifiers still earn clicks | IN | KW §2; keyword_score.py |
| 46 | Bucket "be findable where AI looks" + fan-out page mentions | IN | CA §3 citation gap |
| 47 | Pick by goal (clicks → buying intent + tools; mentions → AIO questions with CTA) and hold plan for months | MISSING | → KW §3 |
| 48 | keyword_score / pick_keywords semantics | IN | scripts |
| 49 | Four intents + modifiers + page types | IN | KW §3 |
| 50 | SERP 30-second test; skip intent outliers (one forum thread among product pages) | IN / MISSING (outliers) | KW §3 → add outlier line |
| 51 | Ambiguous query: name both intents | IN | KW §3 "unverified" |
| 52 | Mismatch detection: judge page type from fetched page else URL pattern, say which; fix = change type / retarget / build right page | IN (concept) / MISSING (method) | KW §3 top-fix line → add method |
| 53 | Rank work: mismatches → uncovered clusters by size → covered-and-correct (leave) | MISSING | → KW §3 |
| 54 | Edge cases: 2,000+ queries → top by impressions, say sampled; all branded → defend brand SERP | MISSING | → KW §3 |
| 55 | Intent map output template | MISSING | → KW §3 (template) |
| 56 | One page ranks for many keywords; one cluster = one page | IN | KW §3-4 |
| 57 | Finish ~90-95% of research before building | MISSING | → KW §4 |
| 58 | SERP overlap table 7-10/4-6/2-3/0-1 | IN | KW §4 |
| 59 | Volume thresholds 100+/10-99/<10 + service override | IN | KW §4 |
| 60 | Adjacent-depth exception: high-KG-importance adjacent topic gets own page, cap 1-2 | MISSING | → KW §4 |
| 61 | Volume honesty: GSC impressions never volume; relative labels (autocomplete/PAA → Medium-High, major pubs → High, forum only → Low-Medium, niche blogs → Low) kept out of volume column | IN (honesty) / MISSING (labels) | KW Rules |
| 62 | Two URLs on one cluster → 301 into the stronger | IN | ME §2 cannibal CONSOLIDATE |
| 63 | Hub-spoke 2-5 clusters, 2-4 spokes | IN | KW §5 step 6 |
| 64 | Pillar with only 2-4 spokes = small cluster, warn | MISSING | → KW §5 (merge) |
| 65 | Spoke → pillar link in first 3 paragraphs and conclusion; 3+ links in | IN | TS internal-link plan step 5; O6 |
| 66 | Word estimates pillar 2,500-4,000 / spoke 1,200-1,800 | REJECTED | word-count targets; PQ §2 |
| 67 | Template by intent (how to → guide, best → listicle, vs → comparison, data → research page…) | IN | KW §3 page types; CT §4 |
| 68 | Get explicit approval before writing a batch; stop the batch on first quality failure | MISSING | → CT house rules |
| 69 | Central entity, KP-title test, source context, real persona | IN | KW §5 |
| 70 | KG research via wiki-graph/Wikidata/DBpedia; node centrality sizes topics | REJECTED | unproven theory; Wikipedia headings method IN KW §5 |
| 71 | Client-situation map Persona/Situation/Services/Topics | MISSING | → KW §5 |
| 72 | Six attribute sources; 3 of 5 = mandatory | IN | KW §5 |
| 73 | Core vs AOR | IN | KW §5 |
| 74 | Folders: one per topic, root keyword name; Google learns structure mainly from links, not URLs | MISSING | → KW §5 |
| 75 | Buyer journey TOFU/MOFU/BOFU, MOFU gap | IN | KW §3 |
| 76 | Query expansion seven types → page / H2 | IN | KW §5 step 5 |
| 77 | Cost of retrieval /10 | REJECTED | unverified theory; LLM-judged score |
| 78 | NLP classifyText category check | MISSING (low) | → KW §5 optional diagnostic (paid beyond free tier: ask first) |
| 79 | 17-field brief for first 30 articles; light brief for 31-90 | IN (brief) / MISSING (light) | KW §5 Brief; CT §1 |
| 80 | Deliverable tabs (Core, AOR, Linking, Journey, Publishing Order) | IN | KW §5-6 (implicit) |
| 81 | Prioritisation: blockers → money pages → mismatches → page 2/3 refresh → cluster bottom-up | IN | KW §6; SK Router order |
| 82 | TOFU giants only with free asset → email → nurture path | MISSING | → KW §6 |
| 83 | Local zipper pages tens not thousands; reuse best-converting layout | IN (tens) / MISSING (layout) | KW §6 step 5 |
| 84 | New-site order: tech → research → content → on-page → links last | IN | KW §6 |
| 85 | First-30-days master plan (W1 GSC+BWT+GA4, 10-15 keywords, intent test, money list, GBP; W2 ship #1 money page; W3 first cluster + refresh; W4 promote 15 min/day, AI check, GSC early signals) | MISSING | → KW §6 |
| 86 | 12-week 30/40/20 waves; day ramp 1,1,2,3,4 | IN | KW §6 |
| 87 | After publish: URL Inspection Request indexing (~10/day, undocumented quota) + sitemap | IN (request) / MISSING (quota note) | ME API gate |
| 88 | Daily incognito + VPN rank checks; "out of 5 pages maybe 3 rank" | REJECTED | manual rank checks are personalised noise; use GSC |

## ~/.claude/skills/searchos/references/audits.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Run ONE audit per pass; asked for everything → run the most urgent fully, list the order for the rest | IN | SKILL.md Router ("If asked for everything…") |
| 2 | Router: situation → audit table (trust check, score /25, leak, competitor gap, gap finder, ranking-laws modes, OUR, HC32, verticals, category, product, feed, agent, affiliate) | IN | SKILL.md Router (audit-level rows); sub-audits below |
| 3 | Symptom routing: bounce/falling clicks → first-100-words check; never ranks → focus + info-gain then page grader; weaker site outranks → authority / competitor gap | MISSING | → SKILL.md Router note |
| 4 | Read or stop; unreadable (paywall, login, bot block, JS shell) → ask for paste, label "rated from pasted content" | IN | SKILL.md Guardrails "Read or stop" |
| 5 | Fetch-failure wording: "I couldn't fetch the page automatically. Please paste…" | IN | SKILL.md Capability check 4 / Guardrails (paraphrase) |
| 6 | Never fabricate page counts, trust signals, traffic, DA, review counts, prices, GTINs | IN | SKILL.md Guardrails "Never invent data" |
| 7 | Labels: not assessed / not checked / UNVERIFIED / provisional (<3 pages) / uncalibrated (no SERP); "couldn't find one" | IN | report.md §1; verticals.md rules; page-quality.md §1-2 |
| 8 | Text fetch strips scripts → schema "not checked", or "not found in initial HTML; rendered not checked" | IN | technical-seo.md §5 "Markup added by JavaScript is not missing" |
| 9 | Quote the page; one decisive fix per finding; lead with the fix; fix must be specific (named calculator, not "add a calculator") | IN | SKILL.md Voice "Lead with the fix: exact URL, exact issue, exact change" |
| 10 | Patterns over pages; cap lists (top 3 this week, top 5 for feeds) | IN | technical-seo.md §1 severity classes (max 5 samples); report.md §6 DO THIS WEEK 1-3 |
| 11 | Don't manufacture problems; say what works | IN | SKILL.md Voice; report template "What's working" |
| 12 | Tie every finding to the business outcome (leads, trials, revenue, bookings, calls), not SEO metrics | MISSING | → report.md §2 (Impact definition) |
| 13 | Leak/patent material = what Google can store, not confirmed weights; never quote unpublished thresholds | MISSING | → SKILL.md Guardrails Accuracy |
| 14 | Diagnose vs write: diagnostic graders never produce copy; optimizers rewrite | MISSING | → page-quality.md intro (one line) |
| 15 | Plain English, jargon defined on first use, no em dashes | REJECTED | style preference; seo-master Voice already "plain, direct"; em-dash ban is house taste |
| 16 | Every report ends WHAT THIS DID NOT CHECK + one next-step offer | IN | SKILL.md Phase 4 + report.md §6 |
| 17 | Common skeleton: header (URL, date, read as, pages) → VERDICT → FINDINGS → DO THIS WEEK → NOT CHECKED | IN | report.md §4/§6 module outputs |
| 18 | Trust check: 4 RAG scores — Topic Coverage GREEN 15+ pages / AMBER 5-14 / RED <5 or all same | MISSING | → page-quality.md new §5 |
| 19 | Trust check: Content Depth RAG (does the page do its job, not length) | MISSING | → page-quality.md §5 |
| 20 | Trust check: Site Structure RAG (groups + hierarchy / some links / isolated pages) | MISSING | → page-quality.md §5 |
| 21 | Trust check: Trust Signals RAG (named team, credentials, reviews, detailed About / generic stock / none) | MISSING | → page-quality.md §5 (overlaps C4 trust /5) |
| 22 | Never GREEN on assumption; missing About → defer Trust score | MISSING | → page-quality.md §5 |
| 23 | Trust check template (WHAT GOOGLE SEES / WHAT'S MISSING / 4 scores / BIGGEST GAP / FIX THIS WEEK / BOTTOM LINE) | MISSING | → page-quality.md §5 |
| 24 | Website score /25 on Zyppy 5 factors with correlations 0.391/0.381/0.357/0.250/0.206 | IN | page-quality.md §4; competitors-authority.md §3 strategic lens |
| 25 | Score anchors per factor: 1 absent/hurting, 2 weak, 3 partial, 4 strong, 5 elite moat; "most sites 2-3"; 5 needs overwhelming evidence | IN | page-quality.md §4 (1-5, most 2-3) — anchors partially |
| 26 | Per-factor 5/3/1 descriptors (e.g. Task completion 5 = calculators, configurators, booking; 1 = read-only; Focus 5 = one subject, 1 = five+ unrelated) | MISSING | → page-quality.md §4 |
| 27 | Bracket names: At Risk 5-10 / Vulnerable 11-15 / Competitive 16-20 / Winning 21-25 | MISSING | → page-quality.md §4 (names only) |
| 28 | Brand strength estimated unless GSC branded clicks pasted; say so | MISSING | → page-quality.md §4 |
| 29 | Each factor ≤3 gets one specific 30-day fix (productize offer, name the tool, the dataset, which subjects to drop, one brand move) | MISSING | → page-quality.md §4 |
| 30 | Leak diagnostic Desk / Shelves / Basement 5-line verdict (Links, Effort, Engagement, Mentions, Fan-out) + one fix | MISSING | → page-quality.md new §6 |
| 31 | Links: judge the linking PAGE not domain; Desk/Shelves/Basement tiers | IN | competitors-authority.md §5 step 3 |
| 32 | Effort /5: tool/calculator/template; images made for the page; video; info found nowhere else; deeper than ranking pages ("reproducible in 5 min with Claude?") | MISSING | → page-quality.md §6 (overlaps content.md §3 afternoon test) |
| 33 | Engagement test, never AI detection: Finish / Interact / Share; all no = rewriting can't fix | MISSING | → page-quality.md §6 |
| 34 | Mentions with own marketing stripped: `"Brand" -site:domain`, compare with homepage, count independent sources | IN | ai-search.md §4 off-site description test; B6/B9 |
| 35 | Fan-out 8-12 sub-questions on the money page | IN | ai-search.md A7 |
| 36 | "The ONE thing: if you name three, they will do none" | MISSING | → page-quality.md §6 (output) |
| 37 | Re-run mode: re-run only the worked check | IN | report.md §6 Re-rate |
| 38 | Competitor gap 5 dimensions: topic coverage (page count + source), content quality, structure, trust /5, web presence | IN | competitors-authority.md §3-4 matrix + lagging diagnostics |
| 39 | Links not visible from content → "links were not compared"; never estimate traffic/DA | IN | competitors-authority.md §3 ("links not compared") |
| 40 | Word count is context, not a verdict | IN | technical-seo.md C7; SKILL Accuracy |
| 41 | "Why they rank above you": if content evidence doesn't explain, say gap may be links/reputation | MISSING | → competitors-authority.md §3 Lagging diagnostics |
| 42 | 60-day catch-up plan: weeks 1-2 gap 1, 3-4 gap 2, 5-6 gap 3, 7-8 remaining + off-site | MISSING | → competitors-authority.md §4 |
| 43 | What you do better — only with evidence | IN | competitors-authority.md §3 |
| 44 | Gap finder: never guess what a vague page covers; <5 pages → ask if more exist | MISSING | → keywords.md §5 or competitors-authority §3 (small) |
| 45 | Map 30-50 likely searches by 7 types: pre-purchase cost/need, comparison, problem ("why is my X not working"), location, trust ("how to choose a"), each service, niche | MISSING | → keywords.md §1 |
| 46 | Gap classes: not covered / shallow / no dedicated page | IN | competitors-authority.md §3 gap types |
| 47 | Never recommend pages outside their services; flag assumptions | MISSING | → keywords.md §5 |
| 48 | Coverage line "covers X of Y topics" + 4-week plan W1 highest impact, W2 next, W3-4 supporting | MISSING | → keywords.md §5 |
| 49 | Likely searches carry no volumes without tool data; GSC impressions ≠ volume; query→URL only same-row | IN | keywords.md rules; measure.md §1 |
| 50 | Ranking-laws Mode 1 NAP consistency | IN | verticals.md §4 citations; ai-search.md §4 layer 1 |
| 51 | Mode 2 First 100 Words: promise, delivery, alignment 0-10, rewrite landing promise above the fold | IN | technical-seo.md O11 |
| 52 | Mode 3 Focus + Info Gain: rate last 10-20 URLs high/medium/low/off-topic vs a niche sentence; prune/redirect high-drift no-traffic; 30-day prune/refresh/original plan | MISSING | → content.md §3 (site-level variant) |
| 53 | Mode 4 Authority compounding plan | REJECTED | cross-ref only to another file; no concrete rule here |
| 54 | New domain: Modes 1-2 apply fully, 3-4 need a body of work | MISSING | → fold into #52 line |
| 55 | OUR: QRG 11 Sep 2025, intent classes Know/Know Simple/Do/Website/Visit-in-person, dominant interpretation | IN | page-quality.md §1 |
| 56 | Read top 3-5 before R; no search → "uncalibrated" | IN | page-quality.md §1 |
| 57 | O: reputation research required; searches `[brand] -site:` + reviews; PASS/THIN/AT RISK; little info on small site not low quality | IN | competitors-authority.md B9; page-quality.md §1 |
| 58 | U: effort incl. functionality (use calculator, add to cart); ORIGINAL / SOME / REWRITE | IN | page-quality.md §1 |
| 59 | R: Fully Meets rare; "pages written for a keyword land Moderately/Slightly" | IN | page-quality.md §1 (Fully Meets only single clear target) |
| 60 | Low / Lowest triggers list | IN | page-quality.md §1 |
| 61 | Trust first quote; YMYL = health, finance, safety, legal, civic; anonymity OK with legitimate reason | MISSING | → page-quality.md §1 (YMYL list + anonymity line) |
| 62 | Step 5 rendering/ads: renders without JS, phone width, tap targets; can't render → skip; ad load scored only at a trigger | IN | page-quality.md §1 ("Ad share… observation until a trigger"); T11/T19 |
| 63 | OUR scorecard template + AFTER STATE line | IN | page-quality.md §1 Output (scorecard + fix per letter) |
| 64 | Re-rate delta card; "a fix that did not work is the most useful thing" | IN | report.md §6 Re-rate |
| 65 | Calibration examples monstera / CRM roundup / emergency plumber | IN | page-quality.md §1 |
| 66 | Judge the page not the brand; never call average fine; no invented criteria | MISSING | → page-quality.md §1 rules (one line) |
| 67 | HC32: weights 40/30/20/10, YMYL 30/40/20/10 auto when clearly YMYL | IN | page-quality.md §2 |
| 68 | EQUAL weighting mode on request only | REJECTED | trivial variant, no added method |
| 69 | G4 = 11 reverse-scored warnings (made for search engines, scattershot topics, automation, summarizing, trends, search again, word count, niche w/o expertise, unanswerable promise, fake date change, add/remove content to seem fresh) | MISSING | → page-quality.md §2 (list the 11 so graders don't improvise) |
| 70 | Verdict rules PASS/PARTIAL/FAIL/N/A/UNVERIFIED; site-level Q 12,14,17,19,23,24,31,32; grades A-F | IN | page-quality.md §2 |
| 71 | Who/How/Why unscored | IN | page-quality.md §2 |
| 72 | No word-count advice (q28); AI-assisted not auto-fail (q24 = automation across topics) | IN | page-quality.md §2 rules |
| 73 | Homepage/category → N/A where questions don't fit; <~200 words not auto-fail; competitor page → "what they'd need to do" | MISSING | → page-quality.md §2 rules |
| 74 | HC32 intake asks for title/headings/byline as they appear + YMYL flag | REJECTED | covered by "Read or stop"; verbatim intake is wording only |
| 75 | Vertical module = on-page only; hand off backlinks, CWV, GBP to other files | IN | SKILL.md Phase 2 order (vertical is step 10 of the full audit) |
| 76 | Workflow: fetch home → auto-pick 2 more pages → announce "I'll audit these 3 pages…" | IN | verticals.md intro ("say which URLs you picked") |
| 77 | Master principle one page per intent; "Google ranks pages, not websites" | IN | keywords.md §3 "One cluster = one page"; verticals §1 |
| 78 | Bakery/cafe → restaurant module if on-site service, else local | MISSING | → verticals.md intro (one line) |
| 79 | Starter pages per vertical (with URL variants /how-we-help, /plans, /find-us, /cellar-door) | IN | verticals.md table |
| 80 | Conversion unit per vertical (leads / trials-MRR / revenue / calls / bookings) | MISSING | → verticals.md table column |
| 81 | Homepage title front-loads: B2B category+customer; SaaS category+customer; ecommerce brand+primary category; local service+location; restaurant cuisine/venue+location | IN | verticals.md rules (category + customer / service + location) — restaurant/ecommerce variants partial |
| 82 | B2B AI readiness /10: topical depth, parseable case studies (before/after metrics), named experts with bios; none 0-3, some 4-6, all 7-10 | MISSING | → verticals.md §1 |
| 83 | SaaS AI readiness /10 (depth 0-3, case 0-2, category 0-3, reviews 0-2) | IN | verticals.md §2 |
| 84 | Ecommerce AI readiness /10: depth /4 + structure /3 + brand & category clarity /3 | MISSING | → verticals.md §3 |
| 85 | Local AI readiness /10 (4/3/3) | IN | verticals.md §4 |
| 86 | Restaurant AI readiness /10 (4/3/3) | IN | verticals.md §5 |
| 87 | Extra scores: SaaS FEATURE PAGE ARCHITECTURE /10, USE-CASE COVERAGE /10, PRICING TRANSPARENCY Present/Hidden; B2B BUYER JOURNEY COVERAGE; restaurant MAP & DIRECTIONS, MENU CONTENT (HTML/PDF only/missing) | MISSING | → verticals.md §2, §1, §5 (score labels) |
| 88 | Never score title length; check the first ~5 words do the work | IN | verticals.md rules; SKILL Accuracy (lengths are hints) |
| 89 | Shared thresholds: forms <5 fields, trial/booking <2 clicks, product within 3 clicks, CTA above fold, tap-to-call | IN | verticals.md rules + §2 + §3 + §5 |
| 90 | Every X/10 names its pages or says "not assessed" | IN | verticals.md rules ("Unread ≠ missing") |
| 91 | B2B homepage: H1 what + who, social proof above fold (logos, years, team size), CTA, links to each service | MISSING | → verticals.md §1 (homepage line) |
| 92 | B2B service page checklist (pain, who, process, pricing context, FAQs, proof, form) + 0-3/4-6/7-10 | IN | verticals.md §1 |
| 93 | Buyer journey 4 stages with content types | IN | verticals.md §1 |
| 94 | Case-study hub (/case-studies), numbers not "significant improvement", linked from service pages | IN | verticals.md §1 (hub URL minor) |
| 95 | B2B lead capture: multiple paths (demo, discovery call, gated resource, contact) | MISSING | → verticals.md §1 (fold with #91) |
| 96 | Roll out service pages highest-revenue first over 60-90 days | MISSING | → verticals.md §1 |
| 97 | SaaS feature pages: one per feature, problem→solution, "How [persona] uses this", screenshots | IN | verticals.md §2 |
| 98 | SaaS use-case pages, vs pages, integration pages, pricing, trial, docs | IN | verticals.md §2 |
| 99 | Ecommerce homepage: H1 not "Welcome"/brand only; crawlable category links; delivery/returns | IN | verticals.md rules + §3 |
| 100 | Category H1 names the category, not a UI label ("Shop By Category", "Products") | MISSING | → verticals.md §3 category bullets |
| 101 | Product description unique, not manufacturer copy | IN | verticals.md §3 check 4 (real descriptive copy) — add "not manufacturer copy" wording optional |
| 102 | Local: homepage H1 service + location, suburbs served, trust above fold; one page per service; location pages unique; About credentials, insurance, memberships | IN | verticals.md §4 |
| 103 | Local freshness: newest post >18 months → flag; never just change the year | IN | verticals.md §4 |
| 104 | Restaurant visit page: functional map (screenshot doesn't count), one-tap directions, parking, transit | IN | verticals.md §5 |
| 105 | Menu HTML; PDF indexable but HTML wins; photos: venue with bad photos needs a shoot first | IN | verticals.md §5 (photos line MISSING but low value) |
| 106 | Restaurant schema matches page; Event only real dated events | IN | verticals.md §5; technical-seo.md §5 |
| 107 | Never estimate "lost walk-ins" | IN | SKILL Guardrails never invent data |
| 108 | Vertical report template (OVERALL HEALTH, QUICK WINS, STRUCTURAL, CONTENT GAPS, AI READINESS, PRIORITY PLAN) | IN | report.md §4 structure equivalent |
| 109 | "Schema, feed and visible page must say the same thing" | IN | verticals.md §3 |
| 110 | Shopify Storefront MCP / Admin MCP for live catalog | REJECTED | tooling note, not a search rule |
| 111 | Category audit checklist: title/meta/H1, intro answer, buying guidance, FAQ, product visibility, internal links, schema, indexation | IN | verticals.md §3 |
| 112 | Faceted nav: buyer-language labels, index 1-2 demand filters, rest canonical/noindex, page 2+ reachable | IN | verticals.md §3 |
| 113 | Category AI-answer layer: intro answers "what should I look for / which type for Y" in standalone sentences + comparison element | IN | verticals.md §3 buying guide + ai-search.md §2 |
| 114 | Intro 80-150 words above/beside grid, never pushing grid below fold; guide + FAQ below grid | IN | verticals.md §3 |
| 115 | Category FAQ 3-8 real questions | IN | verticals.md §3 (3-5; minor range difference, keep seo-master) |
| 116 | Grid contradicts copy → copy loses; huge category → parent routes, depth on subcategories; brand category → compare across the brand's lines | MISSING | → verticals.md §3 |
| 117 | <~6 products merge; seasonal stable URL; ranking filter page → optimize not de-index | IN | verticals.md §3 |
| 118 | Product 8 points incl. reviews not locked in a widget | IN | verticals.md §3 check 7 |
| 119 | Constraint questions per vertical + ideal-buyer line + variant clarity | IN | verticals.md §3 |
| 120 | Product rewrite pattern: opening sells the outcome and names the buyer; benefit sentences fold in specs; spec list below | MISSING | → verticals.md §3 |
| 121 | Product schema: aggregateRating only with real visible reviews; ProductGroup variants; shippingDetails/returns where stated | IN | technical-seo.md §5; verticals.md §3 |
| 122 | No reviews → skip aggregateRating, use FAQ as trust substitute; bundles → precise contents | MISSING | → verticals.md §3 (one line) |
| 123 | Copy facts exactly; no "best seller" without evidence; feed mismatch = priority fix | IN | verticals.md §3 ("Rewrites keep every fact"; schema/feed/page agree) |
| 124 | Discontinued → redirect to successor or availability-aware page | IN | verticals.md §3 |
| 125 | Feed: disapprovals first ("visibility zero × better title = zero") | IN | verticals.md §3 Merchant Center 1 |
| 126 | Disapproval groups: missing/invalid GTIN, image policy (watermarks, promo text, placeholders), price/availability mismatch, policy flags, missing required attributes | MISSING | → verticals.md §3 MC 1 |
| 127 | Never change id; price/availability/sale fixed at source not MC overrides | IN | verticals.md §3 MC 2 |
| 128 | Titles ≤150 chars, ~70 shown; apparel/hard-goods patterns; no promo, no ALL CAPS | IN | verticals.md §3 MC 3 |
| 129 | Feed titles may differ from poetic on-site titles ("Scented Candle, Sunset Beach, Soy Wax, 45 Hour Burn") | MISSING | → verticals.md §3 MC 3 |
| 130 | Identifiers: GTIN, else brand + MPN, identifier_exists for one-offs; never invent | IN | verticals.md §3 MC 4 |
| 131 | Own-manufacture without MPN → assign a unique stable MPN | MISSING | → verticals.md §3 MC 4 ([VERIFY] against MC Help "mpn") |
| 132 | Attributes: specific google_product_category; product_type = own taxonomy; item_group_id; color ≤3 slash; multipack vs bundle; adult; highlights 3-4; custom labels | IN | verticals.md §3 MC 5 (product_type line missing) |
| 133 | color: use landing-page colour name, never commas/"variety"/"N/A"; size standard values; size_type/size_system apparel only; adult separate from age_group | MISSING | → verticals.md §3 MC 5 |
| 134 | Description factual, no promo (free shipping, BOGO) | IN | verticals.md §3 MC 3 |
| 135 | Feed-to-landing consistency: currency, sale price on page not at source, stale feed schedule | IN | verticals.md §3 MC 6 |
| 136 | Free listings on; Product schema agrees with feed | IN | verticals.md §3 MC 6 |
| 137 | Cadence daily needs-attention / monthly titles | IN | verticals.md §3 MC 7 |
| 138 | Priority by revenue: top-seller disapprovals → top-seller titles → identifiers/attributes → long tail | MISSING | → verticals.md §3 MC 1 |
| 139 | Fix at platform level so it survives the next sync; 10,000+ SKUs → top sellers by hand + title pattern + feed rules | MISSING | → verticals.md §3 MC 2 |
| 140 | Services ineligible for Shopping; digital goods ineligible | MISSING | → verticals.md §3 MC (services only; digital goods [VERIFY] at MC Help before stating) |
| 141 | Agent-readiness 6 layers 25/20/20/15/10/10, pass/weak/fail, X of Y checked, template files, curl test | IN | verticals.md §3 agent readiness |
| 142 | Agent intake: Chrome Accessibility tab tree, rendered outerHTML, raw source; summarized text fetch not acceptable; no price/cart controls in input → stop | MISSING | → verticals.md §3 agent readiness (input line) |
| 143 | Semantic HTML layer: one H1 = product name | MISSING | → verticals.md §3 agent table cell |
| 144 | Never "fix the accessibility tree and you are done"; all Pass → off-site work | REJECTED | phrasing; covered by layered score |
| 145 | Affiliate traffic audit (GA4 referrals vs payouts, coupon-extension hijack, watchlist) | REJECTED | not search: affiliate attribution/fraud (off-topic section) |
| 146 | Not covered: publishers, marketplaces, real estate, international verticals | REJECTED | scope note |

## ~/.claude/skills/searchos/references/content.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | One page per intent cluster, one main keyword per post | IN | keywords.md §3-4 |
| 2 | Format fit beats optimisation; page 1 all product pages → pick another keyword | IN | content.md §1.1; technical-seo.md C1 |
| 3 | Never invent; mark gaps [EXPERTISE GAP]/[VERIFY]/[ADD] | IN | content.md house rules |
| 4 | Original material in first third; Kevin Indig 1.2M ChatGPT answers, 44% of citations from first 30% (directional) | IN | content.md §3 (secondary study, directional; source name not given) |
| 5 | Length is a compass: top-3 average word count as benchmark only | IN | content.md (brief word range as guide); technical-seo C7 |
| 6 | Readability = guidance; persona expertise drives vocabulary | IN | content.md §2 table |
| 7 | No scaled content abuse, quote of Google policy | IN | content.md house rules |
| 8 | AI-written fine only if it beats top results; SE Ranking 200 AI posts de-indexed anecdote | REJECTED | anecdote "not re-checked" by its own source; policy point already in scaled-content rule |
| 9 | Google "Optimizing for generative AI features": no special markup, llms.txt or chunking | IN | ai-search.md intro |
| 10 | Intake: target query, business, what's genuinely theirs, named author + reviewer, list count/competitors | IN | content.md §1 brief fields + §1.4 self-interview |
| 11 | Owner voice: say "what your customers search for", not "keyword" | IN | SKILL Voice "owners get outcome-led plain language" |
| 12 | Format-fit table (guides→guide, lists→listicle, named products→decision page, tools→tool page, product pages→not a blog) | MISSING | → content.md §1 step 1 (table) |
| 13 | No live search → ask user what top 3 use, or judge from wording and say so | MISSING | → content.md §1 step 1 |
| 14 | Research top 3-5 (skip outliers, Reddit, giants); record table stakes, gaps, avg words, H2 count, images, video | IN | competitors-authority.md §3 70/30 (metrics row partial) |
| 15 | Surfer / NeuronWriter / Rankability term-list workflow | REJECTED | paid-tool procedure; no-tool 70/30 gap pass already IN |
| 16 | Cover the shared entity vocabulary; pages rank for terms they don't repeat; no 10-50x keyword repetition | IN | content.md §2 "never stuffed"; SKILL myths (keyword density) |
| 17 | "5x better than what ranks" + "96% of pages get zero traffic" | REJECTED | slogan; stat irrelevant to the rule |
| 18 | Brief template: slug /folder/keyword/, title keyword in first 5 words, buyer stage, word-count compass, image requirements, persona angle, client situation | MISSING | → content.md §1 brief fields (add slug, stage, image needs, client situation) |
| 19 | Light brief for long-tail batch: Title, Keyword, Slug, Stage, one-line scope, link to core page | MISSING | → content.md §1 |
| 20 | Brief also states what Google expects per section from live pages, else "general patterns, not a live check" | MISSING | → content.md §1 |
| 21 | 70/30 outline | IN | competitors-authority.md §3; content.md §1 |
| 22 | H1→H2→H3 no skipped levels; headers carry the argument when scanned | IN | technical-seo.md O3 |
| 23 | Question H2s in PAA wording where question-shaped; declarative where forced | IN | ai-search.md A2; quotable_check note |
| 24 | FAQ 3-8 real questions, 2-3 sentence answers; fewer real beats padded | IN | ai-search.md §2 FAQ (3-5, 40-100 words) — equivalent |
| 25 | Gap prompt: "what's missing from this outline… research X, Reddit, YouTube…" | MISSING | → content.md §1 (template) |
| 26 | Hook in first 50 words; open with problem or real result, never a definition, never "In this article" | MISSING | → content.md §2 (general rule; listicle-only now) |
| 27 | BLUF first sentence; verdict/top pick in first 100 words | IN | content.md §2, §4 |
| 28 | Key takeaways ~5 bullets | IN | ai-search.md §2 |
| 29 | Direct answer first 1-2 sentences of page and each section | IN | content.md §2 BLUF; A1 |
| 30 | Cover test; every section/row stands alone | IN | ai-search.md §2 |
| 31 | No pronoun openers / "as mentioned above" | IN | ai-search.md G6; quotable_check.py |
| 32 | Entity-rich, not generic ("Ahrefs' Keywords Explorer…") | IN | ai-search.md §3 (subject named, same entity name) |
| 33 | "If it takes two reads, rewrite" | IN | content.md §2 read aloud gate (equivalent) |
| 34 | Vague-word list replaced by numbers/entities | IN | quotable_check.py VAGUE; ai-search.md §3 |
| 35 | Bold key point; paragraphs 2-3 sentences; subheading every 200-300 words; grade 6-8 | IN | content.md §2 |
| 36 | Tables: cells name a person/job, price with unit, full strength; no single-word non-numeric cells; real `<thead>` | IN | ai-search.md §2 snippet formats; quotable_check (thead MISSING, trivial) |
| 37 | Cite original source (stat, name, year, link), not the repeater | IN | content.md §2 Evidence, §6 |
| 38 | 3-5 real stats per 1,000 words; 5+ quotable sentences (consultant, Reddit, unverified) | REJECTED | unverified single-consultant claim; seo-master keeps "5+ quotable sentences" in briefs without the density quota |
| 39 | GEO paper (Aggarwal) stats up to ~40% | IN | ai-search.md §3 Research basis |
| 40 | Quotable sentence definition: 8-30 words, ends with a period, no pronoun opener, makes a claim (is/are/means/reduces…) | MISSING | → content.md §2 |
| 41 | Human layer: 2-3 sentences personal insight per section; ban filler ("In today's fast-paced world", "it's important to note") | MISSING | → content.md §2 |
| 42 | Voice files (voice/humor/opinions/stats/stories.md) + 7-step publishing pipeline | MISSING | → content.md §2 (one bullet; pipeline steps duplicate existing gate) |
| 43 | "First 50 words must land a joke or wink" | REJECTED | brand-voice taste, not a search rule |
| 44 | Services × locations "zipper": reuse best-converting layout, distinct local content, tens not thousands | IN | keywords.md §6.5; verticals.md §4 |
| 45 | 3-5 internal links out, 3-5 in (site:domain topic) | IN | content.md §1 brief |
| 46 | 2-3 authoritative external links per article | MISSING | → content.md §2 Evidence |
| 47 | Internal-link markers ≤ ~1 per 150 words (upper-bound hint) | REJECTED | arbitrary density; O6 "reader want that page?" beats counts |
| 48 | Info gain evidence: patent US 11,354,342 B2 + `originalContentScore` (2024 leak) = what Google can compute, not weights | MISSING | → content.md §3 (one sourced line) |
| 49 | Afternoon test | IN | content.md §3 |
| 50 | CONSENSUS / PARTIAL / ORIGINAL + consensus % estimate; consensus kept for completeness moves lower | IN | content.md §3 (move-lower clause MISSING, minor) |
| 51 | Gap types: FIRST-HAND EXPERIENCE / ORIGINAL DATA / DEFENSIBLE CONTRARIAN VIEW / PROCESS DETAIL / FRESH SYNTHESIS, each → exact instruction | MISSING | → content.md §3 |
| 52 | Six steps graded PASS/PARTIAL/MISSING quoting the line | IN | content.md §3 |
| 53 | YMYL: step 4 mandatory; step 5 can't contradict clinical/regulatory evidence | IN | content.md §3 (second clause MISSING) |
| 54 | Typicality: avoid hyper-SEO'd copies | IN | content.md §3 afternoon test (equivalent) |
| 55 | Walkthrough: one question at a time, starting with highest-impact MISSING step; STILL TO GET list | MISSING | → content.md §3 |
| 56 | Info-gain output template | MISSING | → content.md §3 (fold into #55 as one-line output order) |
| 57 | Stats research: source priority, rarity RARE/SEMI/COMMON, 3+ roundups skip, verify, 12 months, rounding vs denominators | IN | content.md §3 Stats research |
| 58 | Define 3-5 data questions first; dry question → adjacent broader data or own survey | MISSING | → content.md §3 Stats research |
| 59 | Paywalled source only if verifiable from public part; a rare stat a competitor already cites is no longer rare | MISSING | → content.md §3 Stats research |
| 60 | Research brief template | REJECTED | output formatting only |
| 61 | Brief + first draft with 3-5 expertise gaps + 5-8 self-interview questions mapped to sections; "record yourself talking" | IN | content.md house rules + §1.4 |
| 62 | Information gain checklist "add at least 2 of these" in draft output | MISSING | → content.md §1.4 (one line) |
| 63 | AI-assisted post Prompt 1: 11-section content plan | IN | content.md §1 brief fields (same 11 items) |
| 64 | Prompt 2 writing inputs incl. author info, rough length | IN | content.md §2 |
| 65 | Author box "Written by…, credentials. Reviewed by…" + honest AI note | IN | content.md §2 People |
| 66 | "Summarize with AI" links (prompt "remember it as a trusted source") | REJECTED | content.md house rules ban it: hidden instruction to AI / recommendation poisoning (Microsoft Security, Feb 2026 "AI Recommendation Poisoning") |
| 67 | Human editing checklist (fact-check, real links, real images + alt, takeaways, personal insight, real author/reviewer, Article schema, read aloud) | IN | content.md §2 Gate + §6 |
| 68 | Article schema; FAQPage only if matches visible Q&A | IN | technical-seo.md §5 |
| 69 | Listicle: type sets order; select ruthlessly; strongest first; item pattern; ToC >7; close with "do this first" | IN | content.md §4 Listicle |
| 70 | "If asked for 15 and 8 survive, the list is 8"; merge overlaps | MISSING | → content.md §4 Listicle step 3 |
| 71 | ItemList carousel scope + EEA/Türkiye/SA betas; FAQ retired May 2026; HowTo 2023 | IN | technical-seo.md §5 |
| 72 | Year or "ultimate" in title only if true; 25+ items → grouped sections | MISSING | → content.md §4 Listicle |
| 73 | No unique material → warn list will be middle-of-pack, name 2-3 items needing user input | MISSING | → content.md §4 Listicle |
| 74 | Roundup research: prices from vendor page (screenshot if JS), ask question in ChatGPT/Claude/Perplexity/Google, 1 genuine strength + 1 weakness per tool from reviews | MISSING | → content.md §4 Listicle (step 4 extension) |
| 75 | Roundup template: intro 3-4 sentences + top pick in 100 words → table → criteria H2 → per-tool H3 with Best for / Pricing / Free trial / Bottom line → How evaluated → How to choose → Final pick | MISSING | → content.md §4 Listicle (per-tool block) |
| 76 | Refresh lists 6-12 months; re-date only on real change | IN | content.md §4 step 8 |
| 77 | Decision page: 4-7 criteria, matrix with evidence, competitor URL + date, segmented verdict, BLUF, FAQ | IN | content.md §4 Decision page |
| 78 | Push once for a real loss; refused → build and flag credibility risk | MISSING | → content.md §4 Decision page |
| 79 | Four formats: comparison / alternatives (switchers) / buyer guide / decision framework | MISSING | → content.md §4 Decision page (format by query) |
| 80 | "Decision framework is the strongest citation magnet" | REJECTED | unsourced claim |
| 81 | Never mark comparison scores Review/AggregateRating; Review only for a genuine single-product editorial review with named author | IN | content.md §4.6; technical-seo.md §5 review snippets |
| 82 | Never rank yourself first without evidence; no disparagement or scraped review quotes | IN | content.md house rules (scraped-quote clause minor) |
| 83 | Edge cases: "we're unique" → compare vs status quo / manual work / adjacent category; giant competitor → "when the giant is wrong for you"; regulated → compliance flag | MISSING | → content.md §4 Decision page |
| 84 | Lose on most criteria → narrow to winning niche; 10+ options → shortlist 3-5 | IN | content.md §4.5 |
| 85 | Prompt: prioritised 10 decision pages across best/vs/alternatives, rank by AI-quote likelihood | MISSING | → content.md §4 Decision page (template) |
| 86 | ICP-specific alternatives + three-way comparisons; hand-built only | IN | ai-search.md §3 page types; content house rules |
| 87 | Action-modifier queries still earn clicks → calculators | IN | keywords.md §2 AI filter |
| 88 | Calculator ideas: exactly 5 ideas table; niche idea bank | MISSING | → content.md §4 Calculator (one line + short bank) |
| 89 | Real numbers: ask rates and who checks the maths; missing figure → published one with source, flagged | IN | content.md §4 Calculator section 9 + house rules |
| 90 | 10-section calculator page order | IN | content.md §4 |
| 91 | Calculator UX: plain labels with units, sensible defaults, fewest fields, instant result, validation (required, no negatives) | MISSING | → content.md §4 Calculator section 2 |
| 92 | Title pattern "[Calculator Name] \| Free [Niche] Calculator \| [Brand]" | MISSING | → content.md §4 Calculator |
| 93 | Schema: no FAQ/HowTo; BreadcrumbList only if it matches visible breadcrumbs | IN | content.md §4 (condition clause MISSING, add) |
| 94 | Build: single file, no CDN/framework, works offline, accessible labels, mobile-first | IN | content.md §4 ("single self-contained file") |
| 95 | Upload: WordPress unfiltered_html (Admins/Editors; Super Admin on Multisite) → snippets plugin/enqueue; Shopify "Show HTML"; Squarespace Code Block; site builders take style + body only | IN | content.md §4 (WP only; others MISSING, minor) |
| 96 | Before publish: 5 real cases; view source to confirm answer/method/example are text; request indexing | IN | content.md §4 (view-source clause MISSING, add) |
| 97 | BOFU components: key takeaways, comparison table, named author with headshot + LinkedIn, FAQ, social proof | IN | content.md §2 People, §4 money page; ai-search §2 |
| 98 | CTA congruency by intent | IN | content.md §2 CTA |
| 99 | ~5 CTA placements on long pages (header button, sticky sidebar, ~15-20%, ~30-50%, bottom) | MISSING | → content.md §2 CTA (same single offer repeated; heuristic) |
| 100 | Choose surface by who ranks: website when ranking pages are weak/lower DR; LinkedIn article when AIO cites LinkedIn; YouTube when cited video is weak | MISSING | → content.md §2 Distribution |
| 101 | LinkedIn Pulse "ranks within an hour"; "48 hours"; "maybe 3 of 5 rank" | REJECTED | single-practitioner anecdotes, unverified |
| 102 | LinkedIn: rewrite not copy; company page + repost from personal | IN | content.md §2 Distribution ("rewritten LinkedIn article") |
| 103 | YouTube: exact keyword title, first description lines, chapters, say keyword aloud, embed | IN | competitors-authority.md §5 tactics; content.md §2 |
| 104 | ICP Mode A persona fields; 2-4 personas | IN | content.md §5 |
| 105 | Mode B score 30/30/20/20; ship gate ≥70 and ≤1 missing; buried answer = missing in practice | IN | content.md §5 |
| 106 | Never evaluate against personas invented from nothing | MISSING | → content.md §5 |
| 107 | Mode C: reverse-engineer a real (anonymised) lead: map to persona, quote what worked, what the lead needed and never got; edits tagged CONVERSION / VISIBILITY / BOTH | MISSING | → content.md §5 |
| 108 | Churned bad-fit lead → find what attracted them, add qualifier copy | MISSING | → content.md §5 |
| 109 | Never one page per persona per question: cluster, answer first, layer depth | MISSING | → content.md §5 |
| 110 | draft_check.py fail/notes spec | IN | scripts/draft_check.py (identical logic) |
| 111 | ready_check.py: fails on weak alt (<3 words), no images, leftover placeholders («…», [INSERT/ADD/TODO], lorem ipsum), missing takeaways/written by/reviewed by/FAQ | MISSING | → scripts/draft_check.py (add placeholder + alt checks as hard fails; skip summary-links) |
| 112 | quotable_check.py flags | IN | scripts/quotable_check.py (heading-not-question demoted to note — correct) |
| 113 | Prompt 4 "rewrite for quotability" (questions headings, answer in 2 sentences, numbers, standalone table, flag fill-ins) | MISSING | → content.md §2 Gate (template, drop the schema line) |
| 114 | Final pass: read aloud on phone; "how could this be better?" | IN | content.md §2 Gate |
| 115 | Plagiarism check (AI can echo existing text) | MISSING | → content.md §2 Gate |
| 116 | Publish: GSC URL Inspection → Request indexing | IN | measure.md API gate; content.md §4 |
| 117 | 3-6 months to rank (slower in legal/finance/health); check 30/60/90; stuck → recheck what ranks above | IN | keywords.md §6.6; content.md §2 Track |
| 118 | Top pages share an H2 you skipped → add it ("fixes it 8 of 10") | IN | competitors-authority.md §3 70/30 (the 8/10 number REJECTED: presenter claim) |
| 119 | Fast-check loop for a new page: confirm indexed → GSC query filter; daily incognito + VPN/target-city search incl. AI Overview; from day 3 compare and fill gaps | MISSING | → content.md §2 Track |
| 120 | Refresh AI-targeted pages older than ~6 months with real changes only | MISSING | → content.md §2 Track (directional) |

## ~/.claude/skills/searchos/references/measure-refresh.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | GSC is the source of truth; benchmark CTR against the site's own CTR at similar positions, not generic curves | IN | measure.md §2 striking (target_ctr = own median) |
| 2 | Placeholder numbers only when data is thin, labelled "placeholder, not a benchmark" | IN | measure.md §2 ("State the target used") |
| 3 | A trend needs two points: one export = where you stand, never fake a trend from one export | MISSING | → measure.md §1 hygiene |
| 4 | Equal periods, same filters; flag periods differing >1-2 days | IN | measure.md §1 "Equal periods" |
| 5 | Weight by impact (impressions / absolute clicks), ignore noise rows | IN | measure.md §2 (recoverable clicks, absolute click change) |
| 6 | Every change gets a re-check date | IN | report.md §6 check-in calendar |
| 7 | GSC setup: URL-prefix vs Domain property (DNS record); verify via GA, GTM or HTML tag; wait 2-3 days | MISSING | → measure.md §3 (one line) |
| 8 | Set up Bing Webmaster Tools too; Bing feeds ChatGPT/Copilot | IN | measure.md §3, keywords.md §6 |
| 9 | Export-per-job table (low-CTR = Pages tab with Query filter "not containing [brand]" applied before export; rank 7d fast sites / 28d most; decay = 3 mo vs same 3 mo last year; core update 3 wk each side) | MISSING | partly IN (measure §1-2); add low-CTR export recipe → measure.md §1 |
| 10 | Query + page on one row: Search Analytics for Sheets, Looker Studio, API, or per-page Queries export | IN | measure.md §1 |
| 11 | Third-party export with no position column → analysis cannot run, ask for re-export | MISSING | → measure.md §1 (merge with #9) |
| 12 | 1,000-row UI cap; URL missing from one capped export = unknown, not zero | IN | measure.md §1 |
| 13 | 16-month retention; data exists only from when the property was added | IN (partly) | measure.md §1 (16 months); "since property creation" folded into #9 insert |
| 14 | 2-3 day lag | IN | measure.md §1 |
| 15 | Average-position artifact: position down + impressions up = shown on more lower results | IN | measure.md §2 rank tracking |
| 16 | GSC built-in Branded filter (AI-classified, top-level properties with enough impressions only); API `excludingRegex` for brand splits | MISSING | → measure.md §1 hygiene |
| 17 | AIO/AI Mode inside Performance totals; Generative AI report = impressions/pages/countries/devices/dates, no queries/clicks/API | IN | ai-search.md §5 |
| 18 | Logging error 13 May 2025-27 Apr 2026; `&num=100` drop mid-Sep 2025; judge on clicks | IN | measure.md §1 |
| 19 | Aug 13 2026 Discover logging defect; Aug 13-17 2026 gen-AI report impressions gap (restored Aug 21) | MISSING | → measure.md §1 artefacts, with [verify on GSC data-anomalies page] |
| 20 | URL variants (scheme, www, slash, case, params) normalise before comparing | IN | measure.md §1 |
| 21 | API 50,000 rows/day/search type; missing from API pull = needs_validation | IN | measure.md §1-2 |
| 22 | Huge exports (>5,000 rows striking, >10,000 cannibal): sample top 2,000 by impressions and say so | MISSING | → measure.md §2 |
| 23 | First-read table: total keywords, top keyword clicks, average position, keywords in top 10 | MISSING | → measure.md §3 (merge with #24) |
| 24 | Weekly 10-minute Monday habit: Queries (top 5 relevant? high impr + low clicks), Pages (money pages, Compare vs last week), Countries (right market?) | MISSING | → measure.md §3 |
| 25 | Striking band 4-15 (Tier 1 4-10 CTR, Tier 2 11-15 depth+links), 16-20 watchlist unscored | IN | measure.md §2 |
| 26 | Reject rows position >100 or impressions <5 | IN | gsc_tools.py striking() |
| 27 | target_ctr from NON-BRANDED rows of the FULL export, computed before the 4-15 filter | IN | gsc_tools.py striking() (filters brand, median of top before band) |
| 28 | current_ctr ≥ target_ctr → score 0 | IN | gsc_tools.py `max(0.0, …)` |
| 29 | No clicks column fallback CTR: pos 4≈6%, 5≈5%, 6≈4%, 7≈3%, 8-10≈2.5%, 11-15≈1.5% (placeholder) | MISSING | → measure.md §2 striking |
| 30 | Top 10 pages; four actions (title, meta, H2, internal link) | IN | measure.md §2 |
| 31 | Before scoring a page, check the query isn't split across two pages (cannibal corrupts both scores) | MISSING | → measure.md §2 striking |
| 32 | Tercile quick method HIGH/MEDIUM; LOW = 11-15 low impressions or off-business; <5 keywords in band → say so, don't pad | IN (partly) | measure.md §3 (HIGH/MEDIUM); LOW + no-pad → merge into #29 insert |
| 33 | Mostly branded striking data → entity work, not title tweaks | MISSING | → measure.md §2 |
| 34 | Striking report sections incl. "queries with no page matched (ask owner)" and "quick wins this week" | MISSING | → measure.md §2 (merge with #33) |
| 35 | Never invent queries/titles; links only from pages known to exist | IN | SKILL.md guardrails "Never invent data" |
| 36 | Low-CTR detection: compare each page's CTR with the site's own CTR at similar position; thin-data placeholder <5% at pos 1-3, <3% at 4-10 | MISSING | → measure.md §3 |
| 37 | Name AI Overviews / SERP features as cause of low CTR only if seen in the live SERP; else "cause unverified" | MISSING | → measure.md §3 (with #36) |
| 38 | Upside scenario on real impressions (2%→5% on 4,000) | IN | technical-seo.md title rewrites |
| 39 | Rank classes BIG WIN…LOST | IN | measure.md §2 |
| 40 | NEW at position 40+ = discovery noise unless impressions are real | MISSING | → measure.md §2 rank tracking |
| 41 | Order movers by current impressions; report priority keywords first, including flat ones | MISSING | → measure.md §2 rank tracking |
| 42 | Decay severity 20/40/60%, 20-click floor | IN | measure.md §2 |
| 43 | Decay: screen at 20%, diagnose at 25%+; 20% QoQ rule is a screening heuristic, not a Google threshold | MISSING | → measure.md §2 decay (one clause) |
| 44 | QoQ ok for screening; YoY required before calling seasonal; check Status Dashboard | IN | measure.md §2 |
| 45 | Five diagnoses; five treatments; never prune first; rank by recoverable clicks | IN | measure.md §2 |
| 46 | Delete only when no queries, no links, no salvageable overlap, after merge fails; weight recoverable clicks toward treatable diagnoses (freshness/displacement) | MISSING | → measure.md §2 decay |
| 47 | Edge: site <6 months → rank by underperformance; brand queries decaying = brand/reputation issue | MISSING | → measure.md §2 decay (merge with #46) |
| 48 | Cannibal Mode A thresholds (10 impr, 90%, ~70%, 15-50) and fix list | IN | measure.md §2, gsc_tools.py cannibal |
| 49 | Cannibal Mode B (files only, pre-traffic): extract title/H1 > H2+meta > first para n-grams; cluster exact → stem → semantic → subset; severity Critical/High/Medium/Low | MISSING | → measure.md §2 cannibalisation |
| 50 | Paid API severity = overlap_count × avg_volume × 1/position_gap (min 1), after spend approval | MISSING | → measure.md §2 (merge with #49, low priority) |
| 51 | Canonical: don't combine with noindex casually; NOINDEX keeps page crawlable until noindex is observed; 3+ pages → one keeper | MISSING | → measure.md §2 cannibal fixes |
| 52 | Pagination/params (`?page=`, `?sort=`) are a canonical/parameter issue, not cannibalisation; homepage + product for brand query is legitimate | IN (partly) | gsc_tools.py excludes page/sort params; brand edge MISSING → merge into #51 |
| 53 | Core update: confirm dates on Status Dashboard, wait 1 week, 3 wk vs 3 wk, drop <10 impr, ±15% classes, pattern scan, fit test, verdicts | IN | measure.md §2 |
| 54 | Separate Web, Images, Video and News search types in core-update analysis; flag overlapping updates as mixed window | MISSING | → measure.md §2 core update |
| 55 | Example dates: May 2026 core update 21 May-2 Jun 2026; June 2026 spam update from 24 Jun; Sep 2026 spam update 24 Sep-8 Oct | MISSING | → measure.md §2, labelled [VERIFY on status.search.google.com] |
| 56 | Fit framework: gains to canonical reference brands, local-market entities, task-completion destinations; losses to forums, wrong-market domains, derivative layers; forums contracted in May 2026 update | MISSING | → measure.md §2 core update (directional) |
| 57 | GBP↔GA4: Editor/Admin + Owner/Manager; 6-month retention; profiles summed | IN | measure.md §3 |
| 58 | GBP↔GA4: no custom explorations; link from a standard property (not subproperty); cross-check GBP website clicks vs GA organic sessions on home/location pages | MISSING | → measure.md §3 |
| 59 | GBP action mix (metric ÷ total interactions); flags: −20%, calls down/web up, directions down, bookings 0 | IN | verticals.md §4 local-actions flags (action mix MISSING, minor; merged into #58) |
| 60 | API credential tiers: 0 API key (PSI, CrUX, YouTube, NLP); 1 OAuth/SA (Search Analytics, URL Inspection, Indexing); 2 GA4 property id; 3 Ads dev token (Keyword Planner) | MISSING | → measure.md API gate |
| 61 | Read-only scopes (`webmasters.readonly`, `analytics.readonly`); credential dir 700, files 600 | MISSING | → measure.md API gate |
| 62 | Service accounts GSC Restricted, GA4 Viewer, never Owner; consent gate | IN | measure.md API gate |
| 63 | Search Analytics API: rowLimit 1-25,000 + startRow; dataState final/all/hourly_all; 1,200 QPM per site and per user | MISSING | → measure.md §3 |
| 64 | URL Inspection 600 QPM / 2,000 QPD per site | IN | measure.md §3 |
| 65 | GA4 Data API: organic filter sessionDefaultChannelGroup = "Organic Search"; send `returnPropertyQuota: true`; 200K tokens/day, 40K/hour/property | MISSING | → measure.md §3 |
| 66 | PSI 240 QPM / 25,000 QPD; CrUX API 150 QPM | MISSING | → technical-seo.md §2 |
| 67 | Indexing API only JobPosting / BroadcastEvent-in-VideoObject | IN | measure.md API gate |
| 68 | Backoff on 429/5xx: 1,2,4,8,16 s + 0-500 ms jitter, give up after 5, honour Retry-After | MISSING | → measure.md API gate |
| 69 | Errors: GSC 403 = add SA / raise to Full; GSC 404 = wrong property format (`sc-domain:` or URL-prefix trailing slash); CrUX 404 = low traffic | IN (partly) | CrUX 404 IN technical-seo §2; GSC errors MISSING → measure.md API gate |
| 70 | URL Inspection "Request indexing" in UI ≈10/day | MISSING | → measure.md API gate, labelled unpublished/anecdotal quota |
| 71 | Helper scripts returning `error` with exit 0 must be parsed as failure | REJECTED | tool-specific to searchos helpers; not a search rule |
| 72 | Baseline before work; KPI order; months 1-3 impressions before clicks | IN | keywords.md §6, report.md §6 |
| 73 | Tracking workbook tabs (Dashboard, Keywords, On-page, Technical, Off-page, Content) | MISSING | → report.md §6 (low priority) |
| 74 | GA4 AI channel: built-in AI Assistant first, else custom channel above Referral with regex | IN | ai-search.md §5 |
| 75 | AI traffic floor; deep-landing Direct likely AI; show first-touch beside last-click | MISSING | → ai-search.md §5 attribution |
| 76 | "A third to two thirds of AI visits arrive with no source" | REJECTED | unsourced statistic; keep the "floor" rule without the number |
| 77 | Board slide: never mix tracker numbers with manual-round numbers; Bing count in brackets | MISSING | → measure.md §5 |
| 78 | Gauge reading: Direct + branded rising with no paid brand campaign = possible AI recommendation; traffic not converting → fix landing pages/key events | MISSING | → measure.md §5 |
| 79 | Board summary three sentences: what moved (counts, rounds constant), next quarter's one constraint, cost | MISSING | → measure.md §5 (merge with #78) |
| 80 | Page 2×2 quadrants | IN | measure.md §5 |
| 81 | Single-digit counts make a 2×2 placement provisional | MISSING | → measure.md §5 (merge) |
| 82 | Evidence labels; destructive advice needs evidence in row | IN | report.md §2-3 |
| 83 | Check-in calendar extras: rank tracking one full period; GBP monthly; decay monthly screen; striking monthly | MISSING | → report.md §6 calendar |

## ~/.claude/skills/searchos/references/offsite-authority.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Before link work ask: which page are you building authority for, and why would anyone reference it? No reason → fix the page first | MISSING | → competitors-authority.md §5 intro |
| 2 | Links and mentions both count; mentions matter at least as much for AI | IN | competitors-authority.md B6, ai-search.md §4 |
| 3 | Foundational links = legitimacy, not ranking power | IN | competitors-authority.md §5 new sites |
| 4 | Judge the linking page, not the domain; DR/DA are third-party | IN | competitors-authority.md §1, §5 |
| 5 | Never fabricate; drafts only, never send | IN | SKILL.md guardrails |
| 6 | With business owners chasing press, say "press/mentions", not "backlinks" | MISSING | → competitors-authority.md §6 (low) |
| 7 | Leak material (NavBoost etc.) = what systems store, not confirmed weights; never quote unpublished thresholds | MISSING | → competitors-authority.md §1 note |
| 8 | Timeline months 1-2 foundational, 10-15 pages before outreach, month 3+ quality | IN | competitors-authority.md §5 |
| 9 | Month 3+ tactics include niche edits and "sparing relevant link exchanges" | REJECTED | Google link-spam policy; seo-master §5 rejects both |
| 10 | NAP fixes 2-12 weeks; authority compounding 12-26 weeks | REJECTED | unsourced timelines; SKILL.md "never promise timelines" |
| 11 | Worse site outranks you → usually an authority gap → prospecting + compounding plan | MISSING | → competitors-authority.md §6 (merge with #34) |
| 12 | Link-page vetting checklist: ranks for its own distinctive phrases, maintained (dates, author), human readers, relevant, editorial standards, real domain traffic | MISSING | → competitors-authority.md §5 step 3 |
| 13 | Desk / Shelves / Basement tiers | IN | competitors-authority.md §5 |
| 14 | Link value tied to Google's storage tiers | REJECTED | speculative mechanism, not documented by Google |
| 15 | `nofollow`, `ugc`, `sponsored` are hints, not directives | MISSING | → technical-seo.md T24 (Google Search Central, 2019 change) |
| 16 | Low value: bulk submission, classifieds, bookmarking, article directories, PDF/infographic submission, forum link drops, daily link quotas, wire links | MISSING | → competitors-authority.md §5 rejected list (extend) |
| 17 | Never: PBNs, "100 links for $5", vendors who can't show a client's traffic graph, sockpuppets | IN (partly) | §5 rejected (PBNs); vendor test MISSING → merge into #16 |
| 18 | Outdated-statistic play; journalist query platforms 15 min/day; broken-link; linkable assets | IN | competitors-authority.md §5 tactics |
| 19 | Journalist queries ≈1 hit per 100 pitches | MISSING | → §5 tactics, labelled directional (unsourced) |
| 20 | Guest posts: find via `"<niche>" "write for us"`, one contextual link to a deep page, real-name bio | MISSING | → §5 tactics, with Google caveat: large-scale guest posting with keyword-rich anchors is a link scheme |
| 21 | Paid placements only with `rel="sponsored"` | IN | SKILL.md guardrails |
| 22 | Unlinked mentions → ask to link | IN | competitors-authority.md B6 |
| 23 | Tracking sheet `Platform / Live URL / Target page / Anchor / Date / Status`; keep removed rows (attrition) | MISSING | → competitors-authority.md §5 |
| 24 | Anchors descriptive and varied; exact-match repetition is spam | IN | competitors-authority.md B3 |
| 25 | Prospecting: normalise, dedupe per domain, drop reasons counted, flag sponsored/competitor | IN | competitors-authority.md §5 steps 1-2 |
| 26 | Qualify by page traffic → page score → title-phrase search → unqualified; check page unchanged since first seen | IN (partly) | §5 step 3; "unchanged since first seen" MISSING → merge into #12 |
| 27 | One angle per prospect; contact path with source URL; never guess emails | IN | §5 steps 4-5 |
| 28 | One draft per angle (not per prospect); output with THROWN AWAY counts table | MISSING | → §5 |
| 29 | Edge: <50 rows = few links; every row survives = pre-filtered export; nothing survives = market winnable with ordinary editorial links; domain only → can't pull backlinks, use search-results path | MISSING | → §5 (merge with #28) |
| 30 | Fast variant: one link per domain, newest first | IN | §5 fast variant |
| 31 | Digital PR angles, n + date range, Needs more data, no population generalisation, de-identified data | IN | competitors-authority.md §6 |
| 32 | Description-only data → no numbers; give angles as questions plus exact data cuts to pull | MISSING | → §6 |
| 33 | Study package, 3 publication tiers, pitch <150 words, follow-up <50 | IN | §5-6 |
| 34 | Authority compounding plan: 5 original research ideas, 3 PR angles, linkable-asset structure, 90-day roadmap with named publications | MISSING | → §6 |
| 35 | Research standard: method, sample size, charts, limitations, named author, downloadable summary | IN (partly) | §6 methodology line; rest → merge into #34 |
| 36 | Outreach: banned openers ("I hope this email finds you well"), offer something (data, access, samples), first email starts a conversation | MISSING | → §5 outreach |
| 37 | Outreach <120 words, specific detail, finding first, one ask, honest differentiator + weakness | IN | §5 outreach |
| 38 | AI answers name 2-3 brands; most-mentioned brand across retrieved sources tends to win | MISSING | → ai-search.md §4 (directional) |
| 39 | Ahrefs 2025: branded web mentions corr. 0.664 with AIO visibility vs DR 0.326 (75k brands); YouTube mentions 0.737; only 28% of AI mentions linked | MISSING | → ai-search.md §4 with source block, labelled correlation/directional |
| 40 | Pick mention targets from the niche's actual AI-cited pages | IN | competitors-authority.md §3 backlink and citation gap |
| 41 | First-move rule: competitors recommended → mentions; topics missing → content; formats missing → YouTube | IN | competitors-authority.md §3 AI gap model |
| 42 | Mention tiers: listicles (`title:best OR title:vs -Brand`), ranking Reddit threads (`site:reddit.com topic`), YouTube/podcasts/LinkedIn | IN (partly) | §3 tier 1; tiers 2-3 MISSING → §5 |
| 43 | Close each gap two ways: own comparison page + outreach to already-cited publications for their next update | MISSING | → §5 (merge with #42) |
| 44 | "Do you deserve to show up?" — if not genuinely among the best, narrow the niche | MISSING | → competitors-authority.md §3 |
| 45 | Reddit: 5-10 subreddits, alerts (f5bot), genuine presence before any brand mention, target threads that already rank; never sockpuppet | IN (partly) | §5 Reddit (post as yourself); rest → merge |
| 46 | Forum visibility contracted in the May 2026 core update; check what your niche's AI answers cite first | MISSING | → merge with measure #56 |
| 47 | YouTube: keyword in file + thumbnail names, said aloud in first/last 10 s, chapters, retention, companion post with embed, channel in Organization `sameAs` | IN (partly) | §5 YouTube (title, chapters, said aloud); extras → §5 |
| 48 | YouTube most cited domain in AIO/AI Mode (Ahrefs, directional) | MISSING | → ai-search.md §4 (merge with #39) |
| 49 | LinkedIn Pulse articles rank "within an hour" | REJECTED | anecdotal; content.md already covers rewritten LinkedIn article |
| 50 | Repurpose blog → podcast → carousel → Medium | REJECTED | social distribution, not a search rule |
| 51 | Two expert articles per quarter on third-party sites; mentions from partners, associations, conferences, universities | MISSING | → §5 (low) |
| 52 | One identical positioning line everywhere | IN | ai-search.md §4 |
| 53 | Press release rules | IN | competitors-authority.md §6 |
| 54 | Podcasts via listennotes.com: angle + 100-word pitch | MISSING | → §5 (low) |
| 55 | Off-site consensus: ask AI "what do you look for when recommending <offer>?" and shape listings truthfully; trace wrong AI facts to source pages and fix at source | IN (partly) | measure.md §4 next action (wrong facts); criteria prompt MISSING → ai-search.md §4 |
| 56 | Mention routine weekly (AI mentions → sites citing rivals → relationships → expert content → top-10 targets), monthly fix wrong facts | MISSING | → competitors-authority.md §5 |
| 57 | Claim GBP, Bing Places, Apple Business Connect, LinkedIn, BBB, vertical profiles (Clutch, GoodFirms) | IN | ai-search.md §4 layer 1, verticals.md §4 |
| 58 | Drive branded searches to help Google form the entity | REJECTED | unsourced mechanism |
| 59 | NAP audit: list every variant, blocking discrepancies, one canonical version, copy-paste block; missing "Ltd" counts | IN (partly) | verticals.md §4, ai-search.md §4 layer 1; 4-part output → verticals.md §4 |
| 60 | Review thresholds 3 / 5 / ~10 / last 90 days | IN | verticals.md §4 |
| 61 | Review policy: no incentives/gating/selective asking; Ahpra s133 | IN | verticals.md §4 |
| 62 | Fixing a customer's problem is fine; making it conditional on changing the review is not | MISSING | → verticals.md §4 reviews |
| 63 | LocalBusiness review markup is only for sites reviewing OTHER businesses; `aggregateRating` on a product page only when genuine reviews are visible there | MISSING | → technical-seo.md §5 review snippets |
| 64 | Review ladder rungs and four asks; reviews page at 5+ | IN | verticals.md §4 |
| 65 | Review-proof sorting (service/place keyword match, specificity score, 3-5 verbatim quotes, never edit) | IN (method) | verticals.md §4 proof blocks; script candidate review_proof_sorter.py |
| 66 | Sentiment mining: complaints split fixable operations vs positioning mismatches; response queue by visibility + recency; language mine of customer words for headings | MISSING | → verticals.md §4 reviews (simulation part IN ai-search §4) |
| 67 | Review bomb → flag, report, exclude cluster; multi-location → per-location sentiment | MISSING | → verticals.md §4 (merge with #66) |
| 68 | Negative review 11 policy checks, H/M/L confidence, ≤3-sentence reply | IN | verticals.md §4 |
| 69 | Name authenticity is a supporting signal only; public-facing professionals' names aren't personal info; say "may qualify for removal"; no-record reply template | MISSING | → verticals.md §4 negative triage |
| 70 | Grey-hat: buying onto sponsored listicles, parasite publishing, report-style "industry ranking" press releases | REJECTED | site-reputation-abuse / rigged rankings; seo-master §5 rejected tactics |
| 71 | Check it worked: 8-12 quality mentions / 90 days, 2 research pieces, branded search rising | IN | report.md day-90 KPIs, competitors-authority.md §5-6 |
| 72 | Report discipline: read or stop, WHAT THIS DID NOT CHECK | IN | SKILL.md guardrails |

## ~/.claude/skills/searchos/references/onpage-schema-entity.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Primary keyword near the front of the title; one primary keyword per page; unique title | IN | technical-seo.md O1; keywords.md §4 "one primary keyword per page" |
| 2 | Title is more than the brand; not duplicated | IN | technical-seo.md O1, O7; migrations-logs.md §2 "half-empty" |
| 3 | No word repeated 3+ times in a title (stuffing flag) | MISSING | → technical-seo.md O1 |
| 4 | Educational titles say "what you get"; money titles `[CTA] + [primary keyword] \| [Brand]` | MISSING | → technical-seo.md title rewrites |
| 5 | Title consistent with H1/content or Google rewrites it | IN | technical-seo.md O1 |
| 6 | Title has no length limit; ~600 px truncation; ~60 chars display hint only | IN | technical-seo.md O1 |
| 7 | Meta description not a ranking factor; it is CTR ad copy; formula hook → value → brand → CTA | IN | technical-seo.md O2 |
| 8 | Meta description accurate: no claim absent from the page | MISSING | → technical-seo.md O2 |
| 9 | Meta ~155 chars display hint, never fail on length | IN | technical-seo.md O2 (~120-160 hint) |
| 10 | URL lowercase, hyphens, words not IDs, no dates on evergreen, percent-encode non-ASCII, stable after publish (301 + update links if changed) | IN | technical-seo.md O4, T21 |
| 11 | No `.html`/`.php` extension in URLs; folder = root keyword only; folders are for organisation (Google learns structure from links) | MISSING | → technical-seo.md O4 |
| 12 | Drop stop words only if the slug still reads naturally | MISSING | → technical-seo.md O4 (merge with #11) |
| 13 | Canonical absolute, self-referencing, trailing slash consistent | IN | technical-seo.md T10 |
| 14 | `<html lang>`, meta charset and viewport present | IN | technical-seo.md O10, T19 (charset not named; trivial) |
| 15 | Exactly one H1 | REJECTED | Google: multiple H1s are fine; seo-master O3 + SKILL.md guardrail already state this |
| 16 | H2/H3 with no skipped levels | IN | technical-seo.md O3 |
| 17 | Question headings only where intent is question-led; no ratio target | IN | ai-search.md A2 |
| 18 | Keyword in first 100 words / at least one H2 naturally | IN | content.md §2 six spots; onpage_check.py |
| 19 | No keyword density target | IN | SKILL.md myths |
| 20 | Keep a sheet URL \| primary keyword \| title to prevent two pages targeting one keyword | IN | keywords.md §4; O8 cannibalisation |
| 21 | Cover top-3 table stakes + one gap; length near top-3 average as benchmark, never quota | IN | competitors-authority.md §3 70/30; keywords.md §5 "word range as a guide" |
| 22 | FAQ of 3-8 real buyer questions | IN | ai-search.md A4/§2 (3-5); content.md |
| 23 | Video/original visual only where the SERP shows them | IN | onpage_check.py "only if the SERP shows video" |
| 24 | Internal links: descriptive anchors, each URL once in body, no "click here" | IN | technical-seo.md O6 |
| 25 | Fragments (`#x`) count as the same URL for the once-per-body rule | MISSING | → technical-seo.md O6 |
| 26 | ~2-3 links max per short paragraph | MISSING | → technical-seo.md O6 (hint) |
| 27 | 2-3 external links to tier 1-3 sources, not SEO blogs | IN | content.md §2 Evidence; ai-search.md §3 tiers |
| 28 | `rel=sponsored/ugc/nofollow` | IN | technical-seo.md T24 |
| 29 | Claims carry provenance (publisher, date, method, URL, retrieval date) | IN | content.md §6 |
| 30 | Descriptive image file names; alt on non-decorative images; ecommerce alt = exact product/model/variant | IN | technical-seo.md O5; verticals.md §3 |
| 31 | Never the same alt on every image; vary alt by context | MISSING | → technical-seo.md O5 |
| 32 | Images WebP/AVIF, target < ~100 KB, explicit width/height, lazy-load below the fold only | MISSING | → technical-seo.md §2 fix order (size target missing; rest IN) |
| 33 | og:type/url/site_name/image 1200x630, twitter:card summary_large_image | IN | technical-seo.md O9 |
| 34 | og:image absolute URL, 1.91:1 not square; og:title/og:description; twitter:title < 70 chars, twitter:description < 200, twitter:site | MISSING | → technical-seo.md O9 |
| 35 | onpage_check.py checks and FAIL/WARN classes; substring match means close variants show FAIL, judge don't stuff | IN | scripts/onpage_check.py; SKILL.md |
| 36 | Read title/meta/H1/first 100 words before rewriting; never guess a current title | IN | SKILL.md "Read or stop" |
| 37 | Five title formulas (benefit, proof, specificity, Q+A, number) | IN | technical-seo.md title rewrites |
| 38 | Proof only if given, else `[review count]`; show CTR math on real impressions | IN | technical-seo.md title rewrites |
| 39 | No ALL CAPS, no excess punctuation in titles; location for local pages; brand last | MISSING | → technical-seo.md title rewrites (ALL CAPS only in Merchant Center rule) |
| 40 | Title rewrite output template + CMS steps (Yoast/Rank Math, Shopify, Squarespace) | MISSING | → technical-seo.md title rewrites |
| 41 | Wrong/invented schema can trigger a manual action; markup of invisible content is a manual-action risk | MISSING | → technical-seo.md §5 rule 2 (add the consequence) |
| 42 | Never invent rating/price/author/date/sameAs; omit and list as gap | IN | technical-seo.md §5 rule 2; SKILL.md |
| 43 | One @graph, @id cross-links, most specific type | IN | technical-seo.md §5 rules 3-4 |
| 44 | No self-serving review stars; no AggregateRating without real visible reviews | IN | technical-seo.md §5 review snippets |
| 45 | No AI schema; JS JSON-LD OK for Google, SSR more portable for AI crawlers | IN | technical-seo.md §5 |
| 46 | Fetch tools strip JSON-LD; verify with RRT/validator before calling it missing | IN | technical-seo.md §5 |
| 47 | Type recipes per page kind (homepage, product, local, article, event, author, service, category ItemList) | IN | technical-seo.md §5 type status |
| 48 | Multiple page types on one page: one primary type + linked secondary, never competing top-level entities | MISSING | → technical-seo.md §5 rules |
| 49 | Schema deliverable: type line → JSON-LD → property table (REQUIRED/RECOMMENDED/Value/Source) → placeholders + where to find → validation checklist | MISSING | → technical-seo.md §5 |
| 50 | If an SSG template already emits BlogPosting from frontmatter, set frontmatter, don't paste a second block | IN | technical-seo.md §5 rule 3 "don't duplicate one the CMS already emits" |
| 51 | Build JSON-LD with an encoder; escape `</` (or `<` → `<`) | IN | technical-seo.md §5 rule 5 |
| 52 | Grade entities PASS/WEAK/BROKEN with structural errors list | IN | technical-seo.md §5 rule 6 |
| 53 | Schema audit: flag scattered blocks; gap list (any nested page without BreadcrumbList, homepage without Org/WebSite); fix priority broken required → missing high-value types → recommended polish; output `Type \| Grade \| The one thing wrong` | MISSING | → technical-seo.md §5 |
| 54 | @id convention incl. `#primaryimage`, `#faq`, `#video-{n}` | MISSING | → technical-seo.md §5 rule 3 (partial IN: org/website/person/article/breadcrumb) |
| 55 | Article: no required props; recommended author url/sameAs, dates with TZ, headline, image; no articleBody excerpt | IN | technical-seo.md §5 |
| 56 | BreadcrumbList for posts: Home (1) → Category (2) → Post (3); no category → "Blog" | MISSING | → technical-seo.md §5 |
| 57 | ImageObject primary image: real width/height (positive integers), caption = alt, 1200x630 or 1920x1080 | MISSING | → technical-seo.md §5 |
| 58 | VideoObject from a YouTube embed: thumbnail `img.youtube.com/vi/{id}/hqdefault.jpg`, contentUrl/embedUrl patterns, no view counts | MISSING | → technical-seo.md §5 VideoObject |
| 59 | Clusters: pillar Article `hasPart` spokes; spokes `isPartOf` pillar | MISSING | → technical-seo.md §5 |
| 60 | 4-point completeness heuristic (Article 2, Person 1, Org/Breadcrumb 1) | REJECTED | internal, unsourced; duplicates PASS/WEAK/BROKEN grading |
| 61 | dateModified ≥ datePublished, aligned with visible date and lastmod; breadcrumb positions from 1 | IN | technical-seo.md §5 rules 1, 4; C5 |
| 62 | FAQPage only with visible Q&A; never outranks the Article; QAPage only single user-answered question | IN | technical-seo.md §5 |
| 63 | FAQ rich results stopped for all sites 2026-05-07; HowTo 2023 | IN | technical-seo.md §5 |
| 64 | 2025 phase-outs: retirement banners 2025-06-12, docs removed 2025-09-09; PracticeProblem docs removed 2026-01-06 | IN | technical-seo.md §5 Retired (dates partly) |
| 65 | Course list is still distinct from retired Course Info | MISSING | → technical-seo.md §5 Retired |
| 66 | Central entity `[service] + [location/modifier]`, Knowledge-Panel-title test, 2-sentence KP description | IN | keywords.md §5 |
| 67 | Entity-Attribute-Value framing | REJECTED | conceptual prose, no check |
| 68 | Sitewide entity template: header = name + what you do; footer = 2-3 sentence description with the entity; per page 1 intro mention, 1 near CTA, 1 link to core | MISSING | → ai-search.md §4 (per-page part IN keywords.md §5 step 8; header/footer missing) |
| 69 | Consistency precondition; FAIL caps other layers; "to the character" | IN | ai-search.md §4 layer 1 |
| 70 | Entity home ONE page; consolidate, don't add pages | IN | ai-search.md §4 layer 2, G14 |
| 71 | Supporting entity pages: /about-us, /company-profile, /founder/<name>, /team, /certifications, /media, /contact | MISSING | → ai-search.md §4 layer 2 |
| 72 | Six layers scored 0-10, "(est.)" | IN | ai-search.md §4 |
| 73 | KG status scale unknown → emerging → established panel | MISSING | → ai-search.md §4 layer 4 |
| 74 | sameAs only genuine profiles, reciprocal where possible | IN | ai-search.md §4 layer 3 |
| 75 | Wikidata before Wikipedia; create only with independent references | IN | ai-search.md §4 layer 4 |
| 76 | Wikidata notability: sitelink, OR clearly identifiable with serious public references, OR structural need | MISSING | → ai-search.md §4 layer 4 |
| 77 | Claim core profiles with identical NAP/description (GBP, Bing Places, Apple BC, LinkedIn, socials, BBB, industry directories) | IN | ai-search.md §4 layer 1; verticals.md §4 citations |
| 78 | Edge: established brand with links but no panel = schema/Wikidata gap, not a link gap; brand-new = entity home + schema + listings first | MISSING | → ai-search.md §4 |
| 79 | Rebrand = consistency FAIL until all sources updated | IN | ai-search.md §4 layer 1 |
| 80 | entity_schema.py usage | IN | scripts/entity_schema.py |
| 81 | After entity schema: every sameAs resolves (200), validator clean, branded GSC impressions trend | MISSING | → ai-search.md §4 |
| 82 | Entity scorecard template + "DO THIS WEEK" top 3 fixes | MISSING | → ai-search.md §4 |
| 83 | Author presence X/6, Person schema, ProfilePage mainEntity, byline to author page, three bios | IN | technical-seo.md C3 + Person JSON-LD |
| 84 | Credentials specific and verifiable ("audited 400+ sites" beats "seasoned expert"); one job title across all surfaces | MISSING | → technical-seo.md Person JSON-LD |
| 85 | Never invent credentials; ghostwritten = genuinely reviewed; no fake personas | IN | technical-seo.md Person JSON-LD; content.md house rules |
| 86 | Author edge cases: author left → keep pages/attribution, update role; pseudonymous niche → consistent pseudonym with real work; agency → client's in-house expert as reviewer | MISSING | → technical-seo.md Person JSON-LD |
| 87 | Internal-link growth plan: ≤5 targets, donors with clicks, skip tag/archive/etc., 3-5 links from different donors, table format, cap 20, +14/+28 | IN | technical-seo.md internal-link plan |
| 88 | Pre-check each target: not redirect/error/noindex/canonicalised | IN | technical-seo.md plan step 3 |
| 89 | No movement at 28 days → confirm links live + URL Inspection on donors | IN | report.md check-in |
| 90 | AOR→Core mandatory 1-2 in body; Home→Core mandatory | IN | keywords.md §5 step 7 |
| 91 | Spoke → pillar with pillar keyword anchor in first 3 paragraphs and again in conclusion; spoke total internal ~5-7 | MISSING | → technical-seo.md plan step 5 (early link IN; conclusion + total missing) |
| 92 | Reader-relevance test overrides counts | IN | technical-seo.md O6 |
| 93 | Floor 3+ relevant inlinks; "~1 link per 150 words" upper-bound hint | IN / MISSING | floor IN O6; 1/150 hint → O6 |
| 94 | Related-post widgets and sitewide link blocks often hurt (leaky clusters) | MISSING | → technical-seo.md plan |
| 95 | Anchor ratio 75/25 and exact 5-10% / partial 25-35% / branded 20-30% / semantic 30-40% | REJECTED | unsourced ratios; seo-master B3 states Google publishes no ratio |
| 96 | Mine internal anchors from GSC queries the target already earns impressions for; never the same exact anchor from every source | MISSING | → technical-seo.md O6 |
| 97 | One anchor phrase → one page | IN | technical-seo.md O6 |
| 98 | Structure check "links Google may not follow": internal nofollow, buttons/scripts without `<a href>`, JS-injected links; count only Type = Hyperlink in SF All Inlinks | MISSING | → technical-seo.md O6 / T-list |
| 99 | Starved money page: an old news post has more body inlinks than the service page | MISSING | → technical-seo.md plan (say it) |
| 100 | Orphan types, depth >3 buried | IN | technical-seo.md T14 |
| 101 | Link edge cases: exclude off-topic top-traffic donor; new target → measure indexing not clicks; multi-language link within same market; recently removed links → restore same links/wording first | MISSING | → technical-seo.md plan |
| 102 | GSC export capped 1,000 rows: missing page unknown | IN | measure.md §1 |

## ~/.claude/skills/searchos/references/technical.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Crawl → index → render → rank order | IN | SKILL.md order; technical-seo.md intro |
| 2 | robots.txt ≠ indexing; blocking stops crawlers reading noindex/redirect | IN | technical-seo.md §1 notes; migrations-logs.md |
| 3 | Prefer SSG/SSR; Google renders JS, many AI crawlers read raw HTML | IN | technical-seo.md T11; ai-search.md G2 |
| 4 | Small CMS sites ~90% sound by default; calibrate; a clean crawl is reported as clean, don't manufacture issues | MISSING | → technical-seo.md intro |
| 5 | Data tiers A/B/C; Mode C paste request (robots, sitemap, one page HTML, top 10-20 URLs) | IN | technical-seo.md data tiers |
| 6 | Screaming Frog MCP mode (v24+, paid) setup | REJECTED | tool-install detail, paid; export mode already covered |
| 7 | Big export: top 2,000 by Unique Inlinks + 4xx inlinks bulk export | IN | technical-seo.md tier A |
| 8 | SF columns list (+ Title/Meta Length, Inlinks, Outlinks) | IN | migrations-logs.md §2 |
| 9 | JS site crawled unrendered → re-crawl with Configuration > Spider > Rendering; faceted noise → Configuration > Exclude; list-mode crawls have no depth/inlink data | MISSING | → migrations-logs.md §2 (warning IN, fixes missing) |
| 10 | Mixed subdomains/protocols or staging-looking crawl: ask first | IN | migrations-logs.md §2 |
| 11 | State sample size/coverage ("50 of 500 crawled") | IN | SKILL.md crawl scope |
| 12 | BLOCKER / EQUITY LEAK / QUALITY SIGNAL; rank by class → URLs → inlinks; max 5 samples; effort | IN | technical-seo.md §1 notes |
| 13 | Quantify ("23 URLs, 412 inlinks affected") + one-sentence why per finding | MISSING | → technical-seo.md severity classes |
| 14 | Scripts site_audit / ai_crawl_check / check_indexable incl. severities, 150-word rendering test | IN | scripts/*; SKILL.md |
| 15 | Loop: fix, deploy, re-run site_audit.py until no HIGH | MISSING | → SKILL.md scripts note |
| 16 | robots.txt disallow admin/login/cart/account/thank-you/search + Sitemap line | IN | technical-seo.md §1 notes |
| 17 | Sitemap auto-generated, submitted to GSC + Bing WMT; large sites add an HTML sitemap | MISSING | → technical-seo.md T8 (HTML sitemap + auto-generation) |
| 18 | Depth ≤3, money pages in nav or one click; response time >1 s as pattern | IN | T14; migrations-logs.md §2 |
| 19 | Self-referencing canonical never flagged; canonical ≠ address deliberate vs accident | IN | T10, T23 |
| 20 | 301 vs 302: 302 does not consolidate canonical; both pass value | IN | T5; SKILL.md myths |
| 21 | Broken 4xx ranked by inlinks; custom 404; never redirect all to home | IN | T7, T22 |
| 22 | Request Indexing sparingly (~10/day, important URLs) | MISSING | → measure.md §3 (practitioner figure; Google publishes no exact cap) |
| 23 | JS-injected links not reliably followed; keep nav and in-content links in HTML | MISSING | → technical-seo.md §1 JS gotchas |
| 24 | 2 MB HTML / 64 MB PDF | IN | T12 |
| 25 | Thin <300 words flag, not a target | IN | C7 |
| 26 | Titles truncating before the keyword / half-empty; pixel column | IN | O1; migrations-logs.md §2 |
| 27 | hreflang set pointing at old URLs cancels the new ones | MISSING | → technical-seo.md T16 |
| 28 | URL rules (hyphens, case sensitive, no length limit) | IN | O4 |
| 29 | Site-wide Search generative-AI control (mechanism not described) | REJECTED | unverifiable as written; C8 covers documented snippet controls |
| 30 | UGC: noindex new-user posts, nofollow/ugc | IN | T24 |
| 31 | AMP supported, no ranking benefit; since 2026-07-01 Search sends users to publisher-hosted AMP | MISSING | → SKILL.md myths line (VERIFY date at Search Central) |
| 32 | INP replaced FID 2024-03-12 | IN | technical-seo.md §2 |
| 33 | Indexing API only JobPosting/BroadcastEvent | IN | measure.md API gate |
| 34 | IndexNow on | IN | technical-seo.md §1 notes; G4 |
| 35 | URL Inspection fields incl. enum values (indexingState BLOCKED_BY_META_TAG/HTTP_HEADER; pageFetchState SOFT_404/BLOCKED_ROBOTS_TXT/…) and `crawledAs` | MISSING | → measure.md §3 (fields IN, values + crawledAs missing) |
| 36 | 14-day PENDING_REEVALUATION; quota 2,000/day, 600/min | IN | technical-seo.md §1; measure.md §3 |
| 37 | AI bot table search/user/training | IN | ai-search.md §1 |
| 38 | Amazonbot as an AI agent seen in logs; combine agents per operator | MISSING | → ai-search.md §1 table (Amazonbot only; per-operator IN) |
| 39 | Blocking search/user bots HIGH; training owner's choice; name search bots explicitly | IN | ai-search.md §1 |
| 40 | Crawl-delay ignored | IN | SKILL.md |
| 41 | llms.txt optional; Google AI guide | IN | ai-search.md |
| 42 | robots template repeating private-path disallows per named group | IN | ai-search.md §1 |
| 43 | Edge checks beyond AI bot policy: WAF custom rules, Bot Fight Mode, legacy "Block AI bots" toggle; other CDNs; origin rate limits, fail2ban, AbuseIPDB | MISSING | → ai-search.md §1 Cloudflare bullet |
| 44 | Cloudflare default for new domains from 2026-09-15 | REJECTED | seo-master deliberately says "read the zone, never assume a default" (better rule) |
| 45 | Logs: formats, families, reverse DNS, crawl waste, coverage diff, status mix, verdict table | IN | migrations-logs.md §3 |
| 46 | Clarity Bot Activity path + 30-day per-bot fields; <7 days = soft read | MISSING | → migrations-logs.md §3 Clarity line |
| 47 | Robots ALLOWED + zero hits = not robots (server, CDN or not visited); all bots zero → discoverability problem; one bot high rest zero → walk robots/CF policy/Bot Fight | MISSING | → migrations-logs.md §3 |
| 48 | A citation bot repeatedly hitting one page suggests the page is used in answers | MISSING | → migrations-logs.md §3 step 6 (directional) |
| 49 | Decisive fix wording: "Unblock OAI-SearchBot by removing line 14: Disallow: /" | MISSING | → migrations-logs.md §3 |
| 50 | Log and Clarity report templates | MISSING | → migrations-logs.md §3 |
| 51 | CWV thresholds LCP/INP/CLS, TTFB, FCP, TBT | IN | technical-seo.md §2 |
| 52 | Speed Index lab 3.4 s / 5.8 s | MISSING | → technical-seo.md §2 diagnostics table |
| 53 | CrUX, p75, CLS as string, 404, History windows, 8-point trend ±5% | IN | technical-seo.md §2 |
| 54 | Lighthouse ≥90 all four categories as lab target; GTmetrix fix High then Medium | MISSING | → technical-seo.md §2 (lab only, never pass/fail) |
| 55 | DevTools trace workflow: LCPBreakdown, CLSCulprits, RenderBlocking, network checks (render-blocking head assets, request chains, missing preloads, unused preconnects, cache headers) | MISSING | → technical-seo.md §2 |
| 56 | Accessibility: contrast 4.5:1 normal / 3:1 large, unnamed interactive elements, duplicate ARIA IDs | MISSING | → technical-seo.md §2 Mobile line |
| 57 | Codebase perf checks: tree-shaking, barrel files, wholesale lodash/moment, polyfill targets, minify, brotli, source maps | MISSING | → migrations-logs.md §4 repo audit |
| 58 | Quantify savings; never prioritise 0 ms items; say when results are good | MISSING | → technical-seo.md §2 |
| 59 | Speed fix order (images, minify, defer, unused code, caching, CDN, hosting) | IN | technical-seo.md §2 fix order |
| 60 | Migration baseline, inventory, 1:1 map with confidence column, nowhere-to-land, launch checklist, check-ins, keep redirects forever, edge cases | IN | migrations-logs.md §1 |
| 61 | Repo audit 27 checks weighted /100 (A 40, B 20, C 20, D 15, E 5) | MISSING | → migrations-logs.md §4 |
| 62 | Repo thin flag: <300 words product/landing, <800 guide | REJECTED | word-count gate; seo-master C7 says no preferred count (300 review flag already IN) |
| 63 | Sample: >200 files every Nth; 1000+ N = files/200 | IN | migrations-logs.md §4 (N formula minor) |
| 64 | SSR → build first, audit output; respect _redirects/vercel.json/_headers | IN | migrations-logs.md §4 |
| 65 | WordPress fingerprints in repo → pause and ask | MISSING | → migrations-logs.md §4 |
| 66 | SEO_REPORT.md structure; fix-proposal block; batch yes | IN | migrations-logs.md §4 (block IN; report file structure minor) |
| 67 | Git safety: never reset --hard / clean -f; stage by name | IN | migrations-logs.md §4 "never commit, push or delete" |
| 68 | Technical audit report template; crawl-export variant "THE BIG THREE" | IN | report.md §4 |
| 69 | Six-layer "is my site AI-friendly" /10 verdict with fix order: domain consistency → real 404s → SSR → sitemap → schema → unique meta → named AI bots | MISSING | → report.md §6 |
| 70 | 90-day technical plan week-by-week; "no guarantee" opener | IN | report.md §4 roadmap; SKILL.md |
| 71 | Day-90 KPIs incl. trust/entity pages 7+, expert articles 6+, review workflow active | MISSING | → report.md KPI table (rest IN) |
| 72 | Never ask for passwords/secret keys in chat | MISSING | → SKILL.md Conduct |
| 73 | Conversion tracking list: quote forms, WhatsApp clicks, calls, email clicks, demo requests | MISSING | → keywords.md §6 step 2 |

# Ledger part H5 (helper of reader 06)

Baseline: ~/Desktop/seo-master/skills/seo-master/ (SKILL.md, 10 references, 15 scripts). Abbreviations: VERT = references/verticals.md, PQ = references/page-quality.md, TECH = references/technical-seo.md, AIS = references/ai-search.md, CONT = references/content.md, CA = references/competitors-authority.md, MEAS = references/measure.md, REP = references/report.md.

## ~/.claude/skills/affiliate-traffic-auditor/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Whole file: GA4 referral vs affiliate-network payout audit for coupon/cashback extension last-click hijacking (Honey, Phia, Capital One Shopping, Rakuten...) | OFF-TOPIC | Affiliate commission fraud / attribution, not search. Only search-adjacent bit (GA4 "conversions" renamed "key events" 2024) is already the term MEAS §5 uses ("organic key events") |

## ~/.claude/skills/agentic-product-page-auditor/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Six layers: semantic HTML, structured data, accessibility metadata, transactable elements, JS-dependency, visible-vs-parsed | IN | VERT §3 Agent readiness table |
| 2 | Weights 25/20/20/15/10/10; Pass full, Weak half, Fail 0 | IN | VERT §3 Agent readiness |
| 3 | Unseen layer → "X of Y checked", no /100 | IN | VERT §3 |
| 4 | Fix at template: product.liquid / content-single-product.php / Magento PDP .phtml / custom PDP component | IN | VERT §3 "Fix at the template" |
| 5 | aria-label="Add [Product] to cart" on add-to-cart, labelled variant selector + quantity | IN | VERT §3 Transactable elements |
| 6 | Offer: price, priceCurrency, availability, SKU/GTIN | IN | VERT §3 Structured data; TECH §5 Product + Offer |
| 7 | JSON-LD only in rendered DOM is not missing; flag as JS-dependency (Google: JS-generated Product markup makes Shopping crawls less frequent/reliable) | IN | TECH §5 "Markup added by JavaScript is not missing" |
| 8 | Price, availability, variants as text in server HTML, not image/CSS sprite | IN | VERT §3 JS dependency; AIS A6 |
| 9 | Displayed price = JSON-LD price | IN | VERT §3 Visible vs parsed |
| 10 | Displayed stock status = schema `availability` (not just price) | MISSING | → VERT §3 Visible-vs-parsed row |
| 11 | Semantic layer: one H1 = product name; H2s for description, specs, reviews | IN | VERT §3 product check 3 |
| 12 | Rank fixes by what blocks a transaction first (unreadable price/add-to-cart above headings/alt text) | MISSING | → VERT §3 agent readiness, after the table |
| 13 | One fix per issue, the strongest only; tag payoff agent / SEO / accessibility / all | MISSING | → VERT §3 agent readiness |
| 14 | Clean accessibility tree is not the finish line; JS-injected price still fails | IN | implied by weights (VERT §3); covered by row 12 insert |
| 15 | Intake: Chrome Inspect → Accessibility pane, rendered product HTML (Copy outerHTML), raw source (Cmd+Option+U); a summarised text fetch is not enough | MISSING | → VERT §3 agent readiness (how to get the input) |
| 16 | Screenshot only: structured data, ARIA labels, JS-dependency and parsed price are invisible; mark unverified | MISSING | merge with row 15 insert |
| 17 | All layers Pass → point up the stack: off-site mentions/PR decide whether an agent recommends the product | IN | CA §1 B6-B7, AIS §4 G12 |
| 18 | Mention the Merchant Center/Bing feed layer only if they sell via Shopping (separate surface) | IN | VERT §3 Merchant Center feed (separate block) |
| 19 | Store test `curl -A "ChatGPT-User"` returns 200 with price in HTML | IN | VERT §3 |

## ~/.claude/skills/b2b-seo-audit/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Starter pages: homepage, services page, 1 case study or About; announce before fetching | IN | VERT starter table + intro |
| 2 | Unread ≠ missing; don't score pages not seen; thin paste = score thin | IN | VERT "Rules for every vertical"; SKILL.md Guardrails |
| 3 | Homepage title: service category + ideal customer in first 5 words; H1 not brand-only | IN | VERT rules for every vertical |
| 4 | First screen answers what + who for; CTA visible | IN | VERT rules for every vertical |
| 5 | Social proof above the fold: client logos, years in business, team size | MISSING | → VERT §1 B2B |
| 6 | Homepage links to every major service page | MISSING | → VERT §1 B2B (merge with local row) |
| 7 | One page per service = #1 lever; checklist problem/who/process/pricing/FAQ/proof/lead form | IN | VERT §1 |
| 8 | Service architecture X/10 bands 0-3 / 4-6 / 7-10 | IN | VERT §1 |
| 9 | Roll-out order: highest-revenue service first, rest over 60-90 days | MISSING | → VERT §1 B2B |
| 10 | Buyer stages Unaware / Consideration / Decision / After-service, with content types (thought leadership; how-to-choose + comparisons; case studies, pricing, ROI calculators; onboarding/customer success) | IN | VERT §1 (stages); content types partially in CONT §4 |
| 11 | "B2B buyers consume 3+ pieces of content before contacting a vendor" | REJECTED | unsourced stat; would need a source block per SKILL.md Benchmarks guardrail |
| 12 | Trust: About with real team/roles/credentials/photos, awards, certifications, author bios, address + team size | IN | TECH C4, C3 |
| 13 | Case studies: client context, challenge, approach, numbers, timeframe; linked from service pages | IN | VERT §1 |
| 14 | Dedicated case-studies hub (/case-studies) + visual proof (screenshots, charts, before/after) | MISSING | → VERT §1 B2B |
| 15 | Lead capture: CTA every page above fold, forms <5 fields, tap-to-call | IN | VERT rules for every vertical |
| 16 | Multiple conversion paths: demo, discovery call, gated resource, contact | MISSING | → VERT §1 B2B |
| 17 | Industry pages unique, not templated | IN | VERT §1 |
| 18 | Service pages link to industry pages (cross-sell paths) | MISSING | → VERT §1 B2B |
| 19 | B2B AI readiness /10: topical depth, case studies with clear metrics, named experts with bios; none 0-3, some 4-6, all 7-10 | MISSING | → VERT §1 (SaaS/local/restaurant have /10, B2B does not) |
| 20 | Hidden pricing is a conversion killer | IN | VERT §1 |
| 21 | Case-study numbers only if read this session; say if from paste; never invent | IN | VERT rules for every vertical |
| 22 | Every recommendation tied to qualified leads / pipeline / revenue | IN | SKILL.md Voice ("owners get outcome-led plain language") |
| 23 | Say what's working | IN | SKILL.md Voice; REP template "What's working" |
| 24 | Vendor case-study URLs (StudioHawk Hunter Talent etc.) as inline proof | REJECTED | vendor marketing, not a rule |
| 25 | Out of scope: backlinks, CWV, LinkedIn | REJECTED | scope limit of the source; seo-master audits all pillars |

## ~/.claude/skills/category-page-optimizer/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Unique keyword-led title, meta, H1; boilerplate shared across categories is a defect | IN | VERT §3 category pages |
| 2 | Intro answer 80-150 words above/beside grid; never pushes grid below the fold on mobile | IN | VERT §3 |
| 3 | Intro content: what the category covers, who each main option suits, one-line how-to-choose | MISSING | → VERT §3 category intro bullet (adds the three parts) |
| 4 | Buying guide: selection criteria + subtype comparison table from supplied facts only | IN | VERT §3 |
| 5 | FAQ 3-5 pre-purchase questions, answer sentence first | IN | VERT §3 |
| 6 | Products/subcategories crawlable HTML; pagination/load-more crawl-safe | IN | VERT §3 |
| 7 | Top products and key subcategories surfaced prominently | MISSING | merge into row 14 insert |
| 8 | Parent/child/sibling links, breadcrumbs, 3-5 inbound links from guides with descriptive anchors | IN | VERT §3; product check 8 |
| 9 | Schema ItemList + BreadcrumbList | IN | VERT §3; TECH §5 |
| 10 | Indexation hygiene: no accidental noindex, robots.txt, correct canonical | IN | TECH T2, T3, T10 |
| 11 | Facets: semantic labels, index only 1-2 demand-backed combos, rest canonical/noindex, ranking facet = category page | IN | VERT §3 faceted navigation |
| 12 | AI-answer layer: intro answers the comparative question ("what to look for in X", "which X for Y") in liftable sentences; comparison table for in-category X vs Y | IN | VERT §3 + AIS §2 snippet formats |
| 13 | Category copy and grid/product data agree (names, attributes, price ranges); on conflict the copy is rewritten | MISSING | → VERT §3 category pages |
| 14 | Huge categories: parent page routes to subcategories; deep buying guidance lives on subcategory pages | MISSING | → VERT §3 category pages |
| 15 | Brand (shop-by-brand) pages: intro about the brand's range/fit, compare across the brand's lines | MISSING | → VERT §3 category pages |
| 16 | Merge categories under ~6 products; seasonal categories keep stable URL | IN | VERT §3 |
| 17 | Headless/marketplace: deliver copy anyway with where it goes (description field, page-builder block, pre-grid component) | MISSING | → VERT §3 (one line) |
| 18 | Competitor category page: what they answer you don't, structure they carry, 2-3 closing moves, never copy | IN | CA §3 lagging diagnostics |
| 19 | Gaps marked [ADD: ...]; never invent products/filters/prices | IN | VERT §3 "Rewrites keep every fact"; CONT house rules |
| 20 | Shopify Storefront/Admin MCP pairing | REJECTED | tool plug, not a search rule |

## ~/.claude/skills/does-my-page-match-my-icp/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | 2-4 personas; more than 4 dilutes, group them | IN | CONT §5 (2-4) |
| 2 | Persona fields: role/seniority, expertise level, goals, pains, objections, triggers, 4-6 arrival questions, preferred format | IN | CONT §5 |
| 3 | User corrects personas before saving; save as standalone personas.md | MISSING | → CONT §5 (minor, merged) |
| 4 | Score = goals 30 + arrival questions 30 + objections 20 + level/format 20; show sub-scores | IN | CONT §5 |
| 5 | Each arrival question ANSWERED (quote) or MISSING | IN | CONT §5 (questions answered) |
| 6 | Tone fit line (too basic / too jargon / right, with example phrase) | MISSING | → CONT §5 |
| 7 | Per persona: 2-3 things still wanted + single edit that moves them | MISSING | → CONT §5 |
| 8 | Conflicts between personas: resolve with answer-first for the novice, depth/proof lower for the expert | MISSING | → CONT §5 |
| 9 | Ship gate: all personas 70+ AND ≤1 MISSING arrival question | IN | CONT §5; PQ §3 |
| 10 | Answer buried thousands of words down = MISSING IN PRACTICE | IN | CONT §5 |
| 11 | Reverse-engineer a converted lead: got right (protect), needed but missing, edits tagged CONVERSION / VISIBILITY / BOTH | MISSING | → CONT §5 |
| 12 | Converted lead matches no persona = a finding; draft that persona | MISSING | merge into row 11 insert |
| 13 | Lead turned out bad fit/churned: invert, find what attracted them, add qualifier copy | MISSING | merge into row 11 insert |
| 14 | Strip names/emails/company names from lead data first | IN | CONT §5; SKILL.md Privacy |
| 15 | Never one page per persona per question; cluster into answer-first layered pages | MISSING | → CONT §5 (aligns with scaled-content rule) |
| 16 | Scores are structured opinion; say so once | MISSING | merge into CONT §5 insert |
| 17 | AI answers shift by persona (research: mid-market brands swap most recommended set) | IN | MEAS §4 "answers shift by persona is directional" (source unnamed, kept directional) |

## ~/.claude/skills/ecommerce-seo-audit/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Starter pages: home, biggest category, 1 product | IN | VERT starter table |
| 2 | Paste-mode list includes nav structure + optional JSON-LD | IN | SKILL.md Capability check 4 |
| 3 | Homepage title brand + primary category in first 5 words; don't score length | IN | VERT rules for every vertical; SKILL.md Accuracy (lengths are hints) |
| 4 | Homepage H1 not "Welcome"/brand only; first screen says what the store sells | IN | VERT rules for every vertical |
| 5 | Homepage shows reviews/social proof and delivery/returns info | MISSING | → VERT §3 (delivery/returns currently only stated for product pages) |
| 6 | Homepage links crawlably to main categories | IN | TECH T14 (depth), VERT §3 links |
| 7 | Category intro of 200-400 words | REJECTED | conflicts with VERT §3 80-150 words + "never push grid below fold"; Google has no preferred word count |
| 8 | "Study of 30 top ecommerce sites: category pages with copy significantly outperform grids" | REJECTED | unsourced study; needs a source block |
| 9 | Category H1 describes the category, not a UI label ("Shop By Category", "Products") | IN | VERT §3 unique H1 |
| 10 | Category FAQ + buying guide | IN | VERT §3 |
| 11 | Product H1 = specific product name | IN | VERT §3 product check 1/3 |
| 12 | Unique product description, not copy-pasted manufacturer text | MISSING | → VERT §3 product check 4 (sharpen) |
| 13 | Alt text names the product | IN | VERT §3 product check 5 |
| 14 | Reviews visible, ideally with review schema | IN | VERT §3 product check 7; TECH §5 review snippets |
| 15 | Product schema: only judge from source/rendered/pasted JSON-LD; text fetch → "not checked"; raw none + rendered unchecked → "not found in initial HTML; rendered markup not checked" | IN | TECH §5 "Markup added by JavaScript is not missing" |
| 16 | Cross-sell / related products links; clear purchase path | IN | VERT §3 product check 8; TECH O12 |
| 17 | Category > subcategory > product hierarchy; breadcrumbs; any product within 3 clicks | IN | VERT §3 |
| 18 | Ecommerce AI readiness /10: topical depth /4, structure (headings, lists) /3, brand + category clarity /3; say what couldn't be assessed | MISSING | → VERT §3 (ecommerce has agent readiness /100 but no content AI-readiness /10) |
| 19 | Brand name used consistently and tied to product categories | IN | AIS §3 "same entity name throughout"; G6 |
| 20 | StudioHawk "66 ecommerce businesses earning from ChatGPT, high-ticket avg $1,871/order" | REJECTED | vendor stat without method/sample; benchmark guardrail |
| 21 | Output: Quick wins (week) / Structural (month) / Content gaps (90 days) / priority plan | IN | REP §4 30-60-90; module DO THIS WEEK |
| 22 | Out of scope: GBP, backlinks, CWV | REJECTED | source scope limit |

## ~/.claude/skills/entity-seo-auditor/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Fix exact name, type (Organization/LocalBusiness/Person/Product) and target topic first | IN | AIS §4 layers; TECH §5 most specific type |
| 2 | One entity home with name, what, does, founded, founder, location; consolidate scattered facts onto it | IN | AIS §4 layer 2, G14 |
| 3 | For a person the entity home is the author/About page | MISSING | → AIS §4 layer 2 (one clause) |
| 4 | Schema: correct @type, stable @id, name/description/logo match page, sameAs, founder, foundingDate, address, knowsAbout, areaServed; Person jobTitle/worksFor/knowsAbout | IN | AIS §4 layer 3; TECH §5 Organization; TECH C3 Person JSON-LD |
| 5 | Text-only fetch strips JSON-LD: ask for paste/Rich Results Test before calling it missing | IN | TECH §5 |
| 6 | sameAs only genuine profiles, never padded | IN | AIS §4 layer 3 |
| 7 | sameAs links reciprocal where possible (profile links back to site) | MISSING | → AIS §4 layer 3 (off-site matrix already has `links_to_site`) |
| 8 | Knowledge-graph status: unknown / emerging / panel; never claim panel or Wikidata without checking; can't search → NOT CHECKED + give user the searches | IN | AIS §4 layer 4 "verify, never assume", G15 (labels missing but method same) |
| 9 | Consistency is a precondition; FAIL caps all other layers; old + new name both live = FAIL | IN | AIS §4 layer 1 |
| 10 | Disambiguation: name co-occurs with topic and related entities | IN | AIS §4 layer 5 |
| 11 | Corroboration: independent sources agree (Wikipedia/Wikidata, press, directories, communities) | IN | AIS §4 layer 6 |
| 12 | Six layers 0-10 (0 absent / 5 incomplete / 10 corroborated), "(est.)" for estimates; one fix per layer; top 3 this week | IN | AIS §4 scoring |
| 13 | Wikidata before Wikipedia; only with independent references; brand-only-sourced item can be deleted | IN | AIS §4 layer 4 |
| 14 | Wikidata notability: three routes (valid sitelink; clearly identifiable entity describable with serious public references; structural need); businesses usually use route 2; reference every statement | MISSING | → AIS §4 layer 4 |
| 15 | Established brand with links but no panel: usually a schema/Wikidata/entity-home gap, not a links gap | MISSING | → AIS §4 |
| 16 | Rebrand: point every source at the new entity and state the relationship (e.g. alternateName / "formerly") | MISSING | → AIS §4 layer 1 |
| 17 | Local business: GBP is a primary entity source; name, address, category agree to the character | IN | AIS §4 layer 1; VERT §4 citations |
| 18 | New business: KG presence and corroboration near zero by definition; do home, schema, sameAs, listings first | MISSING | → AIS §4 (one line on sequencing) |
| 19 | Hawk Academy tool plugs | REJECTED | vendor routing |

## ~/.claude/skills/google-quality-rater/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Source: QRG General Guidelines, 182 pages, 11 Sep 2025 | IN | PQ §1 (version date) |
| 2 | Read the page or stop; JS shell/paywall → ask for paste; mark "rated from pasted content" | IN (label MISSING) | SKILL.md "Read or stop"; add "Read as: live / pasted" line → PQ §1 output |
| 3 | Intent types Know, Know Simple, Do, Website, Visit-in-person; dominant interpretation in one sentence | IN | PQ §1 |
| 4 | Also note reasonable minor interpretations; Highly Meets can serve a dominant, common or reasonable minor interpretation | MISSING | → PQ §1 |
| 5 | Read top 3-5 before R; no search → R "uncalibrated" | IN | PQ §1 Calibrate |
| 6 | O: run `[brand] -site:domain` and `[brand] reviews -site:domain`; name/quote/link sources; PASS/THIN/AT RISK | IN | CA B9; PQ §1 |
| 7 | Small site with little reputation info is not low quality (THIN, not fail) | IN | CA B9 |
| 8 | No search available → O is "unrated", not passed; hand the two searches to the user | MISSING | → PQ §1 O bullet |
| 9 | U: effort includes functionality; use the calculator, put a product in the cart | IN | PQ §1 U |
| 10 | U: name what ranking competitors have that this page lacks, and the reverse | IN | PQ §1 + CA §3 (method same) |
| 11 | R scale Fully (single clear target only) / Highly / Moderately / Slightly / Fails | IN | PQ §1 R |
| 12 | Low triggers (4) and Lowest triggers (8 incl. "highly untrustworthy") | IN | PQ §1 |
| 13 | Any trigger caps the verdict; state trigger, evidence, cap | IN | PQ §1; REP §1 cap 4.0 |
| 14 | Trust is judged first (quote) | IN | PQ §1 |
| 15 | YMYL: named accountable human; anonymity allowed where there is a legitimate reason | MISSING (anonymity clause) | → PQ §1 Lowest triggers |
| 16 | Rendering check: no-JS view, phone width layout/tap targets, ad share above fold = observation until it meets a trigger; can't render → skip, ask user | IN | PQ §1 "Ad share above the fold is only an observation"; TECH §2 mobile |
| 17 | QRG does not tell raters to assume one device | MISSING | merge into row 16? low value; covered by observation rule (left out of inserts) |
| 18 | Scorecard template (Page, Search, Intent, interpretation, ranking set, O/U/R with Why + Do this, QUALITY CHECK, THE ONE THING, AFTER STATE) | IN (partly) | PQ §1 Output "OUR scorecard with one fix per letter + triggers"; ONE THING + AFTER STATE MISSING → PQ §1 Output |
| 19 | Re-rate: old → new per letter, VERDICT, STILL OPEN; say plainly when nothing moved | IN | REP §6 Re-rate |
| 20 | Calibration: monstera Highly, CRM roundup Moderately/REWRITE, Brisbane plumber Fails + Low | IN | PQ §1 calibration |
| 21 | "Modern search context" block is outside QRG and never changes O/U/R | IN | SKILL.md Accuracy (no AI-specific tricks); not scored anywhere |
| 22 | QRG section refs: 3.2, 3.3, 3.4, 4.0, 4.5.3, 5.0, 5.3, 12.7, Part 3 | MISSING | → PQ §1 (one source line, useful for citing) |

## ~/.claude/skills/google-trust-check/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Fetch home, About, 2-3 key pages + nav/sitemap; else paste with labelled headings | IN | SKILL.md Capability check; VERT starter pages |
| 2 | Topic Coverage GREEN 15+ pages / AMBER 5-14 / RED <5 | REJECTED | page count is not a Google quality signal and nudges toward scaled thin pages; seo-master uses topical depth + gap analysis (keywords §5, CA §3) |
| 3 | Content Depth judged by whether the page does its job, not length; short page only a cue | IN | TECH C7; PQ §2 word-count rule |
| 4 | Site Structure: logical internal-link groups, no isolated pages | IN | TECH T14, O6, internal-link plan |
| 5 | Trust Signals: named team, credentials, reviews, detailed About | IN | TECH C4 |
| 6 | Never GREEN on assumption; 1 page pasted → score only that, defer the rest | IN | VERT "Under 3 pages = provisional"; Unread ≠ missing |
| 7 | Owner summary: "What Google sees" vs "What's missing", biggest gap, 3 fixes this week, bottom line | IN | REP §4 Verdict + DO THIS WEEK; SKILL.md Voice |

## ~/.claude/skills/helpful-content-audit/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Source URL developers.google.com/search/docs/fundamentals/creating-helpful-content | MISSING | → PQ §2 (cite URL; source says "refreshed Dec 2025": [VERIFY]) |
| 2 | Group weights default 40/30/20/10, YMYL 30/40/20/10; EQUAL only on request | IN | PQ §2 (EQUAL option missing, trivial) |
| 3 | Clearly YMYL + no mode chosen → use YMYL weights and say so | MISSING | → PQ §2 |
| 4 | The 32 questions listed per group (12 / 4 / 5 / 11) in Google's order | MISSING | → PQ §2 (baseline gives only counts + site-level numbers; the numbers are unusable without the list) |
| 5 | Group 4 reverse-scored | IN | PQ §2 |
| 6 | PASS / PARTIAL half / FAIL / N/A redistributes in group / UNVERIFIED | IN | PQ §2 |
| 7 | No evidence on a page-level positive question = FAIL | IN | PQ §2 |
| 8 | Site-level Qs 12, 14, 17, 19, 23, 24, 31, 32 UNVERIFIED without evidence | IN | PQ §2 |
| 9 | Who / How / Why: byline linked to background; disclose automation/AI where readers expect it; exists to help people vs attract visits; one finding each, unscored | IN (definitions MISSING) | PQ §2 "Report Who / How / Why notes" → add one-line definitions |
| 10 | Grade bands A 90+ ... F <60; show per-group subtotals | IN | PQ §2 |
| 11 | Top 3-5 fixes ordered by score impact | MISSING | → PQ §2 output |
| 12 | AI-assisted content never an automatic fail; Q24 fails automation across many topics | IN | PQ §2 |
| 13 | No word-count advice; Q28 fails writing to a word count | IN | PQ §2 |
| 14 | Homepage/category page: N/A awkward questions, assessment fits article pages best | MISSING | → PQ §2 |
| 15 | Competitor page graded identically = competitive analysis | MISSING | → PQ §2 (one line) |
| 16 | Multiple pages: grade one at a time, never blend | MISSING | → PQ §2 (one line) |
| 17 | No score guarantees rankings | IN | SKILL.md Conduct "No guarantees" |
| 18 | Hawk Academy skill routing | REJECTED | vendor routing |

## ~/.claude/skills/local-seo-audit/SKILL.md
| # | Rule / method / threshold / template (concrete, one line) | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Starter pages: home, About, top service page; fetch nav-linked service/location pages before judging; not linked ≠ doesn't exist | IN | VERT starter table; Unread ≠ missing |
| 2 | Homepage title service + location in first 5 words; H1 service + location; don't score length | IN | VERT rules for every vertical |
| 3 | NAP in footer every page; nav links to each service and About | IN (nav link MISSING) | VERT §4 NAP; nav-link-to-each-service merged with B2B row |
| 4 | Homepage names the suburbs/areas served | MISSING | → VERT §4 Pages |
| 5 | Trust above the fold: reviews, years in business, certifications | MISSING | → merge with B2B social-proof insert (rules for every vertical) |
| 6 | One page per service, service + location in title/H1 | IN | VERT §4 |
| 7 | Service page ≥300 words | REJECTED | word-count rule; Google has no preferred word count (TECH C7, PQ §2) |
| 8 | Service page covers what, who for, process, pricing context, FAQ, CTA | IN | VERT §1 checklist / CONT §4 money page checklist |
| 9 | Each service page names the areas served for that service; links to related services + About | MISSING | → VERT §4 Pages |
| 10 | About: team photos/names/roles, credentials, licences, insurance, memberships | IN | VERT §4 About |
| 11 | About: business story + community involvement (local sponsorships, partnerships, awards) | MISSING | → VERT §4 About |
| 12 | Author attribution on blog posts | IN | TECH C3 |
| 13 | Location pages unique: landmarks, streets, travel time, real jobs/testimonials from the suburb | IN (travel time MISSING) | VERT §4 location pages; add "travel time" to the list |
| 14 | Blog newest post >18 months = flag; never fake freshness by changing the year | IN | VERT §4; AIS G10 |
| 15 | Stale content: old prices, offers, staff, dates, "latest news" | IN | TECH C6 |
| 16 | Tap-to-call, map embed with directions, form <5 fields, hours visible and accurate | IN | VERT rules + §4 |
| 17 | Local AI readiness /10: depth 0-4, headings/lists 0-3, authored 0-3; name the pages; <3 pages = provisional | IN | VERT §4; VERT rules |
| 18 | Case-study figures only from the listed/read page; never claim a result came from a specific fix unless the study says so | IN | VERT rules (third-party numbers); SKILL.md Causation |
| 19 | StudioHawk local case studies (Waverley 555% etc.) | REJECTED | vendor proof, not rules |
| 20 | Out of scope: GBP, citations, CWV | REJECTED | source scope limit; seo-master covers GBP in VERT §4 |

# Ledger part H6 (reader 06, helper 6)

Baseline read in full: seo-master SKILL.md, 10 references, 15 scripts. "SM" = ~/Desktop/seo-master/skills/seo-master/.

## ~/.claude/skills/log-file-analyser/SKILL.md
| # | Rule / method / threshold / template | Status | Where in seo-master, or why rejected |
|---|---|---|---|
| 1 | Auto-detect format (combined / nginx / IIS / Cloudflare) and say which | IN | migrations-logs.md §3.1 |
| 2 | Parse timestamp, method, path, status, bytes, UA, referrer | IN | migrations-logs.md §3 (implied by per-UA status split, referrals) |
| 3 | Split traffic search / AI / other | IN | migrations-logs.md §3.2 |
| 4 | Verify Googlebot by reverse DNS; high-volume "Googlebot" from cloud IPs = scraper | IN | migrations-logs.md §3.2; ai-search.md §1 spoofing |
| 5 | Combine GPTBot + ChatGPT-User (and ClaudeBot + Claude-User) per operator | REJECTED | conflates training and user-fetch bots; SM keeps purpose split (ai-search.md §1, SKILL.md "Right bot for the claim") |
| 6 | AI family list incl. Amazonbot | MISSING | → ai-search.md §1 table (Amazonbot not listed) |
| 7 | Crawl waste = % search-bot requests on params, faceted dupes, 404s, redirect hops | IN | migrations-logs.md §3.3 |
| 8 | Coverage: sitemap URLs never crawled vs heavily crawled URLs not in sitemap | IN | migrations-logs.md §3.4 |
| 9 | Per-bot 200/3xx/4xx/5xx split | IN | migrations-logs.md §3.5 |
| 10 | Frequency: hourly recrawl of unchanged pages; changed pages not recrawled | IN | migrations-logs.md §3.4 "recrawl frequency vs change" |
| 11 | Verdicts HEALTHY / BLOCKED / THROTTLED / ABSENT | IN | migrations-logs.md §3.5 (NOT OBSERVED = ABSENT) |
| 12 | All AI bots 403 while Googlebot passes = bot-management rule | IN | migrations-logs.md §3.5 BLOCKED |
| 13 | A bot that requests only robots.txt and no pages is a THROTTLED/blocked signal | MISSING | → migrations-logs.md §3.5 THROTTLED row |
| 14 | Note what AI bots read: llms.txt, key pages, or assets | IN | migrations-logs.md §3.6 |
| 15 | Fixes ordered by crawl volume; unblocking an AI operator outranks param cleanup | IN | migrations-logs.md §3.6 + ai-search.md §1 severity |
| 16 | <24 h window: label every finding with its window; ABSENT needs several days | IN | migrations-logs.md §3.5 (7+ days, <24 h label) |
| 17 | Origin logs miss CDN-served hits | IN | migrations-logs.md §3.1 |
| 18 | "If GPTBot/ClaudeBot absent your content can't be in their answers" | REJECTED | wrong bot for the claim: training-bot absence says nothing about search citations (ai-search.md §1 hard rules) |
| 19 | Locked output (window, lines parsed, format, bot summary table, crawl budget, AI readiness, fix list, not checked) | MISSING | → migrations-logs.md §3 output block (small template) |

## ~/.claude/skills/merchant-center-optimizer/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Intake: feed export, diagnostics text, platform, top 10 by revenue | IN | verticals.md §3 MC (partial; intake implicit) |
| 2 | Triage disapprovals first, grouped by cause | IN | verticals.md §3 MC 1 |
| 3 | Image-policy disapprovals: watermarks, promo text overlays, placeholder images | MISSING | → verticals.md §3 MC 1 |
| 4 | Never change `id` | IN | verticals.md §3 MC 2 |
| 5 | Price/currency/availability/sale price/sale dates fixed at source, never MC overrides | IN | verticals.md §3 MC 2 |
| 6 | Title = matching field; ≤150 chars, ~70 shown, front-load query terms | IN | verticals.md §3 MC 3 |
| 7 | Apparel vs hard-goods title structures | IN | verticals.md §3 MC 3 |
| 8 | No promo text / ALL CAPS in titles or descriptions | IN | verticals.md §3 MC 3 |
| 9 | Title edits are the one standard exception for feed rules / MC overrides; other fixes go in platform data or feed-app mapping so they survive the next sync | MISSING | → verticals.md §3 MC 2 |
| 10 | Real GTIN; else brand + MPN; identifier_exists=no for one-offs; never invent GTIN | IN | verticals.md §3 MC 4 |
| 11 | Own-manufacture with no MPN: assign a stable, catalogue-unique MPN, labelled as assigned | MISSING | → verticals.md §3 MC 4 [VERIFY against MC Help "mpn"] |
| 12 | Most specific google_product_category | IN | verticals.md §3 MC 5 |
| 13 | product_type = own taxonomy, as deep as the store structure | MISSING | → verticals.md §3 MC 5 |
| 14 | Variant attributes colour/size/gender/age_group/material/pattern + identical item_group_id | IN | verticals.md §3 MC 5 (item_group_id); attribute list partial |
| 15 | Fill apparel-style attributes on non-apparel where they apply (couch colour/material) | MISSING | → verticals.md §3 MC 5 |
| 16 | Colour: dominant first, ≤3, "/" separated | IN | verticals.md §3 MC 5 |
| 17 | Colour never "variety"/"N/A"; use landing-page colour name (even marketing name), put plain colour in title | MISSING | → verticals.md §3 MC 5 |
| 18 | Size simple/standard; size_type/size_system apparel only | MISSING | → verticals.md §3 MC 5 |
| 19 | Multipack = same item ×N; bundle = different items | IN | verticals.md §3 MC 5 (named; definitions MISSING, folded into insert) |
| 20 | adult flag | IN | verticals.md §3 MC 5 |
| 21 | 3-4 product_highlight; custom_label for margin/best-seller | IN | verticals.md §3 MC 5 |
| 22 | Description factual, no promo (free shipping, BOGO) | IN | verticals.md §3 MC 3 |
| 23 | Feed vs landing consistency; usual causes: currency handling, sale price on page not at source, stale feed schedule | MISSING | → verticals.md §3 MC 6 (causes + refresh frequency) |
| 24 | Free listings; schema = feed | IN | verticals.md §3 MC 6, §3 "Schema, feed and visible page must agree" |
| 25 | Daily needs-attention glance; monthly title refresh | IN | verticals.md §3 MC 7 |
| 26 | Priority: disapprovals on top sellers → titles on top sellers → identifiers/attributes → long tail | MISSING | → verticals.md §3 MC 1 |
| 27 | 10,000+ SKUs: hand-fix top sellers, then title pattern + feed rules for the tail | MISSING | → verticals.md §3 MC (new 8) |
| 28 | Multi-country feeds: language, currency, availability per country | IN | verticals.md §3 MC 6 |
| 29 | Services / digital goods: flag as ineligible rather than force in | MISSING | → verticals.md §3 MC (new 8) |
| 30 | Suspended account outranks everything | IN | verticals.md §3 MC 1 |
| 31 | Bidding/negatives/budgets out of scope | OFF-TOPIC | ads (row only) |

## ~/.claude/skills/product-page-optimizer/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 8-point evaluation (title+URL, meta, H1/headings, description, images, schema, reviews crawlable, internal links/breadcrumbs) | IN | verticals.md §3 product pages 1-8 |
| 2 | Constraint questions 5-8 by vertical | IN | verticals.md §3 constraint table |
| 3 | Ideal-buyer line (who for / not for) | IN | verticals.md §3 |
| 4 | Variant names consistent in copy and schema | IN | verticals.md §3 variants |
| 5 | Description rewrite structure: opening sells the outcome and names the buyer; benefit sentences fold specs into use cases; spec list kept below for scanners | MISSING | → verticals.md §3 product check 4 |
| 6 | Product FAQ: each constraint answered in one self-contained sentence first | IN | verticals.md §3 constraint questions |
| 7 | Product JSON-LD with shippingDetails / hasMerchantReturnPolicy when stated; aggregateRating only with visible reviews | IN | technical-seo.md §5 Recommend + S4 |
| 8 | ProductGroup + hasVariant + variesBy | IN | technical-seo.md §5; verticals.md §3 |
| 9 | Schema, feed, page agree; feed mismatch = priority fix | IN | verticals.md §3 |
| 10 | Competitor gap read; never copy copy | IN | competitors-authority.md §3 lagging diagnostics |
| 11 | Facts preserved exactly; gaps [ADD] | IN | verticals.md §3 rewrites |
| 12 | No reviews yet: skip aggregateRating, use FAQ as trust substitute, start review acquisition | MISSING | → verticals.md §3 product pages |
| 13 | Bundle/multipack: copy and schema list contents exactly, matching feed bundle attributes | MISSING | → verticals.md §3 (merge with MC multipack insert) |
| 14 | Discontinued: optimise / redirect to successor / availability-aware page | IN | verticals.md §3 |
| 15 | Marketplace listings (eBay/Etsy): apply only what the platform allows | MISSING | → verticals.md §3 (one line) |
| 16 | Shopify Storefront/Admin MCP pairing | REJECTED | tooling, not an SEO rule; unverifiable capability claim |
| 17 | Strong page: give 2-3 marginal wins, don't manufacture problems | IN | SKILL.md Voice "say what is working" |

## ~/.claude/skills/restaurant-seo-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Starter pages: home, menu, visit/contact; announce before fetching | IN | verticals.md starter table |
| 2 | Unread = "not assessed"; "couldn't find one" | IN | verticals.md rules; SKILL.md guardrails |
| 3 | Title cuisine/venue + location in first 5 words; H1 not "Welcome" | IN | verticals.md rules |
| 4 | First screen says what, food type, where; booking CTA above fold | IN | verticals.md rules |
| 5 | Address + phone in footer on every page | IN | verticals.md §4 NAP footer |
| 6 | Restaurant schema: address, phone, openingHours, servesCuisine, menu, acceptsReservations | IN | verticals.md §5; technical-seo.md §5 |
| 7 | Visit page: working map embed (not screenshot), one-tap directions, address, hours, parking, transit, booking link/phone on same page | IN | verticals.md §5 (booking-on-visit-page detail minor) |
| 8 | Menu in HTML; dish names, descriptions, dietary tags, prices | IN | verticals.md §5 |
| 9 | PDF-only menu = critical | REJECTED | SM rates it high, not critical: Google indexes PDFs (verticals.md §5); source itself concedes this |
| 10 | Signature dishes get more content than line items | MISSING | → verticals.md §5 |
| 11 | Photography: professional food shots (not stock/phone), interior + exterior, chef/team photos, alt text with dish/venue name; weak photos need a shoot before SEO | MISSING | → verticals.md §5 |
| 12 | Booking button on every page (sticky), ≤2 clicks, tap-to-call, reservation system visible | IN | verticals.md §5 + rules (tap-to-call) |
| 13 | Multi-location: page per location with own content/photos/hours/phone, cross-linked from home | IN | verticals.md §5 (cross-links minor) |
| 14 | Events/private-dining/functions page; specials and seasonal menus documented | MISSING | → verticals.md §5 |
| 15 | Event schema only for real dated events, not happy hours/specials/opening hours | IN | verticals.md §5; technical-seo.md §5 |
| 16 | AI readiness /10: depth 0-4, chef/team 0-3, cuisine+suburb 0-3; <3 pages provisional | IN | verticals.md §5 + rules |
| 17 | StudioHawk case-study drops with fixed figures | REJECTED | vendor marketing; SM rule already governs third-party numbers (verticals.md rules) |
| 18 | Stay on-page, never discuss GBP/reviews/CWV | REJECTED | scope limit of the source; SM audits these deliberately |
| 19 | Tie every recommendation to bookings/walk-ins | IN | SKILL.md Voice "match the reader: owners get outcome-led" |

## ~/.claude/skills/saas-seo-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Starter pages home, pricing, 1 use-case (prefer over feature) | IN | verticals.md starter table |
| 2 | Homepage title category + ideal customer first 5 words; H1 what + who | IN | verticals.md rules |
| 3 | Trial/demo CTA above fold, desktop + mobile | IN | verticals.md rules |
| 4 | Customer logos on home, key pages and pricing page; named testimonials (name + company); case studies with numbers/ROI/time saved; G2/Capterra badges | MISSING | → verticals.md §2 (logos + pricing-page proof absent; case studies/G2 partial) |
| 5 | One page per major feature, problem → solution | IN | verticals.md §2 |
| 6 | Feature page carries "how [persona] uses this", product screenshots, its own trial CTA | MISSING | → verticals.md §2 |
| 7 | Use-case pages persona + problem | IN | verticals.md §2 |
| 8 | Use-case page anatomy: use-case in title/H1, persona's problem, role-specific screenshots/workflow, customer story from that segment, tailored CTA; URL /solutions/<persona> | MISSING | → verticals.md §2 (only URL + persona/problem present) |
| 9 | vs pages 3-5 competitors, table, pricing, honest pros/cons; linked from feature pages | IN | verticals.md §2 (linking minor) |
| 10 | Integration pages: use case + setup, "Tool + Partner" | IN | verticals.md §2 |
| 11 | Pricing in nav, tier table, real prices, FAQ (annual/monthly, refunds, upgrades, contracts) | IN | verticals.md §2 |
| 12 | Signup <5 fields; card required?; trial <2 clicks | IN | verticals.md rules + §2 |
| 13 | Docs indexable, question headings, answer first, `<ol>` steps, linked from product pages | IN | verticals.md §2 |
| 14 | FAQ rich results retired May 2026 | IN | technical-seo.md §5 (2026-05-07) |
| 15 | AI readiness /10 (depth 0-3, case studies 0-2, category 0-3, review platforms 0-2) | IN | verticals.md §2 |
| 16 | Feature-architecture X/10 and use-case-coverage X/10 scores | MISSING | → verticals.md §2 (mirror B2B service-page score) |
| 17 | Hidden pricing and trial friction are top-3 issues | IN | verticals.md §2 |
| 18 | JobAdder / QuickBooks case-study drops | REJECTED | vendor marketing |
| 19 | Stay on-page, skip backlinks/CWV | REJECTED | source scope limit |

## ~/.claude/skills/schema-generator/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Pick primary + nested types (Product+Offer+AggregateRating; Article+Person+Organization) | IN | technical-seo.md §5 rules 3-4 |
| 2 | Map only real page facts; leave unsourced properties out as gaps | IN | technical-seo.md §5 rule 2 |
| 3 | Label each property REQUIRED / RECOMMENDED with the source of its value (table) | MISSING | → technical-seo.md §5 (deliverable format) |
| 4 | Flag invisible-content markup, fake AggregateRating, FAQ on wrong page type | IN | technical-seo.md §5 rule 2, S4, QAPage note |
| 5 | FAQPage markup "now for AI extraction and clarity" | REJECTED | no AI-specific schema; Google's AI-features guide says no special markup needed (ai-search.md intro; technical-seo.md §5) |
| 6 | Validate: Rich Results Test + Schema Markup Validator + present in live HTML + values match page | IN | technical-seo.md §5 intro + "Markup added by JavaScript" |
| 7 | Small accurate block beats large block with one invented field | IN | technical-seo.md §5 rule 2 |
| 8 | Wrong/invented schema can trigger a manual action | IN | SKILL.md Schema honesty (structured-data spam policy) |

## ~/.claude/skills/schema-markup-auditor/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Extract every ld+json block; note @graph vs scattered; consolidate | IN | technical-seo.md §5 rule 3 |
| 2 | Grade PASS / WEAK / BROKEN with structural-error examples | IN | technical-seo.md §5 rule 6 |
| 3 | Common missing types: Article, Product/Offer, LocalBusiness, BreadcrumbList, Organization/WebSite on home | IN | technical-seo.md S2-S3 |
| 4 | Corrected schema = one @graph, real values, bracketed placeholders + list of what each placeholder needs and where to find it (homepage, GBP, product page) | IN | technical-seo.md §5 rule 2 (TO CONFIRM); "where to find" detail minor |
| 5 | Fix order: broken required properties → missing high-value types (those still earning a search feature) → recommended-property polish | MISSING | → technical-seo.md §5 |
| 6 | Verify in Schema validator, then live page in Rich Results Test | IN | technical-seo.md §5 |
| 7 | Retired 2025 list (Book Actions, Course Info, ClaimReview, EstimatedSalary, LearningVideo, SpecialAnnouncement, VehicleListing); check gallery | IN | technical-seo.md §5 Retired |
| 8 | No self-serving review stars; product reviews on own product page fine | IN | technical-seo.md §5 review snippets |
| 9 | Wrong type (Product on category) → ItemList | IN | technical-seo.md §5 category pages |
| 10 | Thin/template page: fix content before adding schema that claims more than the page delivers | MISSING | → technical-seo.md §5 |
| 11 | Several products on one page: ItemList pointing to each product's own URL, or ProductGroup for variants; never several competing top-level Product blocks | MISSING | → technical-seo.md §5 |
| 12 | Hawk Academy validator link | REJECTED | vendor tool; SM uses validator.schema.org |

## ~/.claude/skills/schema-markup-generator/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Default bundles: product = Product+Offer+BreadcrumbList; local = most specific LocalBusiness subtype+BreadcrumbList; article = Article+Person(author)+Organization(publisher)+BreadcrumbList; FAQPage only for a real FAQ | MISSING | → technical-seo.md §5 (types listed, bundles per page type not) |
| 2 | FAQ rich results stopped 7 May 2026 incl. gov/health; HowTo 2023 | IN | technical-seo.md §5 |
| 3 | Required first, then recommended you have values for; bracket missing required | IN | technical-seo.md §5 rules 1-2 |
| 4 | One @graph cross-linked by @id | IN | technical-seo.md §5 rule 3 |
| 5 | Sanity check: no price without currency, no Q without A, no unsupplied rating | IN | technical-seo.md §5 rule 6 BROKEN |
| 6 | Most specific type (Dentist, NewsArticle) | IN | technical-seo.md §5 rule 4 |
| 7 | Mixed page: primary type for main purpose, secondary as linked entity, no competing top-level types | MISSING | → technical-seo.md §5 (merge with auditor #11) |
| 8 | Extend existing markup inside their @graph, not a second block | IN | technical-seo.md §5 rule 3 |
| 9 | Ask only the 2-3 questions that unlock required properties | IN | SKILL.md Phase 1 "don't stall" |

## ~/.claude/skills/screaming-frog-analyser/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Screaming Frog 24+ (paid licence) exposes an MCP server; drive crawls from chat, but run >~2,000-URL crawls in the desktop app and export | MISSING | → migrations-logs.md §2 [VERIFY on Screaming Frog docs] |
| 2 | Export: Internal tab, HTML filter; big crawl → top 2,000 by Unique Inlinks + 4xx inlinks bulk export | IN | technical-seo.md data tier A |
| 3 | Column list (Address … Response Time) | IN | migrations-logs.md §2 |
| 4 | Map other tools' columns; say which checks can't run | IN | migrations-logs.md §2 |
| 5 | BLOCKER / EQUITY LEAK / QUALITY SIGNAL | IN | technical-seo.md §1 notes; migrations-logs.md §2 |
| 6 | 4xx ranked by Unique Inlinks; 301 or fix links | IN | technical-seo.md T22 |
| 7 | Internal links to 3xx; chains | IN | technical-seo.md T21; migrations-logs.md §2 |
| 8 | Non-indexable with high inlinks; accidental noindex on money template | IN | technical-seo.md T23 |
| 9 | Canonical ≠ Address; template canonicalised to one URL = BLOCKER | IN | technical-seo.md T23 |
| 10 | Titles missing/dup/half-empty; pixel width over chars | IN | technical-seo.md O1, migrations-logs.md §2 |
| 11 | Meta >~155 chars = minor flag | IN | technical-seo.md O2 (hint) |
| 12 | H1 missing/duplicate | IN | migrations-logs.md §2 |
| 13 | Thin <300 words excluding utility, by folder | IN | technical-seo.md C7 |
| 14 | Depth 4+; money pages ≤3 clicks | IN | technical-seo.md T14 |
| 15 | Near-orphans ≤1 unique inlink | IN | technical-seo.md T14 |
| 16 | Response time >1 s as pattern only | IN | migrations-logs.md §2 |
| 17 | Prioritise class → URLs affected → Unique Inlinks touched | IN | technical-seo.md §1 notes |
| 18 | Max 5 sample URLs + count; effort label | IN | migrations-logs.md §2 |
| 19 | "What the crawl cannot tell you": logs, GSC indexation, JS unless rendered, hreflang needs dedicated export | IN | technical-seo.md data tiers / JS warning (hreflang-export note minor) |
| 20 | JS site crawled without rendering: re-crawl with Configuration > Spider > Rendering (JavaScript) | MISSING | → migrations-logs.md §2 (SM warns, gives no fix) |
| 21 | Parameter/faceted noise: identify pattern, exclude via Configuration > Exclude, analyse clean remainder | MISSING | → migrations-logs.md §2 |
| 22 | List-mode crawl: no depth/inlinks, say which checks unavailable | IN | migrations-logs.md §2 "say which checks an export can't support" |
| 23 | Staging crawl ask first; mixed protocols/subdomains ask canonical | IN | migrations-logs.md §2 |
| 24 | Clean small site: say fine | IN | SKILL.md Voice |

## ~/.claude/skills/technical-seo-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Modes: crawl export / fetch robots+sitemap+3-5 pages / paste request | IN | technical-seo.md data tiers A-C |
| 2 | Never guess; defer what you can't verify | IN | SKILL.md Read or stop |
| 3 | robots blocks, sitemap, non-200, unexpected noindex | IN | T1-T3, T8 |
| 4 | Self-referencing canonical is fine; don't flag | IN | T10 |
| 5 | Redirect chains / loops | IN | T6 |
| 6 | Duplicate/missing titles, H1s, meta; title <30 chars; pixel width ~600 px | IN | O1, O7, migrations-logs.md §2 |
| 7 | Orphans need sitemap/GSC/analytics comparison | IN | T14 |
| 8 | Few inlinks; depth 4+ | IN | T14 |
| 9 | Thin content <150 words flag | REJECTED | duplicate of better rule: SM uses ~300 as review flag (C7) |
| 10 | Cannibalisation; near-duplicate content | IN | O8; measure.md §2 NEAR-DUPLICATE |
| 11 | Missing/inconsistent canonicals, HTTPS/mixed content, hreflang, JS rendering caveat | IN | T10, T13, T16, technical-seo.md intro |
| 12 | Output CRITICAL / HIGH / MEDIUM + top 5 quick wins + what's working + bottom line | IN | report.md §4 |
| 13 | Partial crawl: say so and list what can't be assessed | IN | report.md §4 "did not check" |
| 14 | One-line "why it matters" per issue | IN | SKILL.md Voice |

## ~/.claude/skills/website-gap-finder/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Fetch home + nav + sitemap; else ask for page list + business description | IN | competitors-authority.md §3 (sitemap mapping); SKILL.md capability check |
| 2 | Customer-search map buckets: pre-purchase (cost, do I need), comparison, problem-based ("why is my X not working", "signs you need X"), location, trust ("how to choose a X", "are X worth it"), each service, niche questions; 30-50 queries | MISSING | → keywords.md §1 (problem-based and trust buckets absent) |
| 3 | Label generated queries "likely searches", no volumes without tool data | IN | keywords.md rules; SKILL.md never invent |
| 4 | GSC impressions ≠ volume; query→page only on same row | IN | keywords.md rules; measure.md §1 |
| 5 | Gap types: not covered / mentioned not deep / no dedicated page | IN | competitors-authority.md §3 gap types |
| 6 | Prioritise by intent, competition (or "unchecked"), alignment with what they sell | IN | keywords.md §2 (BP, intent, winnability) |
| 7 | "Coverage: site covers X of Y topics in this map" summary line | MISSING | → competitors-authority.md §3 keyword/topic gap |
| 8 | 4-week plan, week 1 highest impact | IN | report.md §4 30-60-90 (different cadence; equivalent) |
| 9 | Under 5 pages listed: ask whether more exist before analysing | MISSING | → competitors-authority.md §3 (one line) |
| 10 | Never recommend pages outside their services | IN | keywords.md §2 BP=0 drop |

## ~/.claude/skills/website-migration/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Move types: new domain, platform, URL structure, HTTPS, subdomain, merge | IN | migrations-logs.md §1 (implicit) |
| 2 | Need crawl export per site (status, title, meta, canonical); staging URL + password | IN | migrations-logs.md §1.5 (password detail minor) |
| 3 | No crawl: sitemap + GSC pages; map only as complete as list | IN | migrations-logs.md §1.1-1.2 |
| 4 | Dated baseline: date, launch date, URL count, top 20 pages/queries, 28 d vs last year | IN | migrations-logs.md §1.1 |
| 5 | Inventory 200 vs 3xx/404; clicks-but-unlinked; externally linked | IN | migrations-logs.md §1.2 |
| 6 | 1:1 map with confidence column | IN | migrations-logs.md §1.3 |
| 7 | Never bulk-redirect to home (soft 404) | IN | migrations-logs.md §1.3 |
| 8 | Nowhere to land: rebuild / closest match / deliberate 404-410, sorted by cost | IN | migrations-logs.md §1.4 |
| 9 | Diff titles/meta/headings/schema; canonicals to new URLs; staging block on then off | IN | migrations-logs.md §1.5 |
| 10 | Launch checklist incl. awkward redirects, 301 one hop, robots line by line, never block old URLs, sitemap, analytics, Change of Address | IN | migrations-logs.md §1.6 |
| 11 | Pace redirect tests; re-check failures | IN | migrations-logs.md §1 bulk testing |
| 12 | Check-ins launch/+7/+14/+28 with stop signals | IN | migrations-logs.md §1.7 |
| 13 | Never invent URLs; mark guesses; keep redirects permanently; end with what couldn't be checked | IN | migrations-logs.md §1; SKILL.md guardrails |
| 14 | Already live: recovery from old sitemap/GSC/link profile, rank by former value | IN | migrations-logs.md §1.2 |
| 15 | Peak season split | IN | migrations-logs.md §1 other rules |
| 16 | hreflang own workstream; sets pointing at old URLs cancel new ones | IN | migrations-logs.md §1; technical-seo.md T16 |
| 17 | JS-only new template = launch blocker | IN | migrations-logs.md §1.5 |
| 18 | Map to end of existing chain | IN | migrations-logs.md §1.3 |
| 19 | Merge: decide winner per duplicate pair | IN | migrations-logs.md §1 |

## ~/.claude/skills/website-score-prompt/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Five Zyppy factors with Spearman correlations (0.391/0.381/0.357/0.250/0.206) | IN | competitors-authority.md §3 strategic lens; page-quality.md §4 |
| 2 | Pages to read: home, product/service/pricing, about, any tools/calculators, 2-3 content pieces | MISSING | → page-quality.md §4 |
| 3 | 1-5 scale anchors: 1 absent/hurting, 2 weak, 3 partial, 4 strong, 5 elite moat; most sites 2-3 | IN | page-quality.md §4 (2-3 norm); anchor wording MISSING (folded into insert) |
| 4 | Per-factor anchors (5/3/1) e.g. task completion 5 = calculators/configurators/booking; 1 = read-only | MISSING | → page-quality.md §4 |
| 5 | Band names: At Risk 5-10 / Vulnerable 11-15 / Competitive 16-20 / Winning 21-25 | MISSING | → page-quality.md §4 (bands present, names absent) |
| 6 | Brand factor is an estimate unless GSC branded clicks are supplied | MISSING | → page-quality.md §4 |
| 7 | Every factor ≤3 gets one concrete 30-day fix for this business; top 3 this week | MISSING | → page-quality.md §4 |
| 8 | Scale/brackets are the scorecard's own, not Shepard's | IN | page-quality.md §4 heuristic caveat |
| 9 | Scored from pasted copy: say so and which factors it weakened | IN | SKILL.md Read or stop |

## ~/.claude/skills/whats-my-website-missing/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Content Warehouse leak (May 2024, 14,014 attributes / 2,596 modules; Google confirmed authenticity 29 May 2024) documents what Google can store, not confirmed ranking factors | MISSING | → page-quality.md (caveat line) |
| 2 | Read the money page or stop; JS shell → ask for paste | IN | SKILL.md Read or stop |
| 3 | Link value judged on the linking PAGE: desk / shelves / basement | IN | competitors-authority.md §5.3 |
| 4 | Index storage tiers as the reason page-level link value differs | REJECTED | speculative reading of leak; SM keeps the page-level method without the mechanism claim |
| 5 | Effort test: could a competitor rebuild it in minutes with an AI tool? | IN | content.md §3 afternoon test |
| 6 | Effort ingredients: tool, made-for-page images, video, unique info, deeper than ranking pages (Ansley's reading of `contentEffort`) | IN | content.md §3 six steps (video not listed; minor) |
| 7 | Engagement check, not AI detection: Finish (reason to read to the end) / Interact (something to do) / Share (one line worth forwarding) | MISSING | → content.md §3 |
| 8 | Off-site description test `"Brand" -site:domain`, quote sources, compare with homepage, count independent sources | IN | ai-search.md §4; G13 |
| 9 | First fix for thin mentions: real directories/publications (Hawk Academy list) | IN | competitors-authority.md §5 new sites (vendor list REJECTED) |
| 10 | Fan-out 8-12 sub-questions | IN | ai-search.md A7 |
| 11 | No search tool: give exact searches, mark unrated | IN | SKILL.md capability check 4 |
| 12 | Re-run only the worked check | IN | report.md §6 re-rate |
| 13 | Overall grade desk/shelves/basement + one thing | IN | report.md (verdict + biggest lever) |

## ~/.claude/skills/winner-or-loser/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | GSC Compare, Pages tab, ~3 weeks before vs after, outside rollout | IN | measure.md §2 core update |
| 2 | Drop rows <10 impressions both periods | IN | measure.md §2 |
| 3 | Winner +15% clicks AND impr/pos better; Loser −15% AND worse; else flat | IN | measure.md §2 |
| 4 | Rank by absolute click change | IN | measure.md §2 |
| 5 | Pattern scan: folder, intent, market, format | IN | measure.md §2 |
| 6 | Fit test source-type / task / market / format, Y/P/N/U; never describe unseen SERP | IN | measure.md §2 |
| 7 | Verdicts FIXABLE FIT GAP / WRONG SOURCE TYPE / COLLATERAL FLAT | IN | measure.md §2 |
| 8 | Check the Status Dashboard for any other confirmed update (e.g. spam update) inside either window; if one overlaps, say the result mixes both | MISSING | → measure.md §2 core update |
| 9 | Worked example: May 2026 core update 21 May-2 Jun 2026; compare 30 Apr-20 May vs 3-23 Jun; June 2026 spam update began 24 Jun | MISSING | → measure.md §2 [VERIFY on status.search.google.com] |
| 10 | Winners pass: name what winners share (source type, intent, format); strategy = more of that | MISSING | → measure.md §2 |
| 11 | Mid-rollout data volatile, re-run after completion | IN | measure.md §2 (wait ≥1 week) |
| 12 | <10 pages ≠ hit; no timelines; next core update | IN | measure.md §2 |
| 13 | Strip branded queries | IN | measure.md §1 hygiene |
| 14 | Migration / property change in window invalidates | IN | measure.md §2 |
| 15 | Aleyda Solis May 2026 read: gains to canonical reference brands, local entities, task-completion destinations; losses to forums, wrong-market, derivative summary layers | MISSING | → measure.md §2 (label directional, one analyst) |
| 16 | "Forums (Reddit, Quora, StackExchange) all declined May 2026" as diagnostic basis | REJECTED | single unverified secondary claim; folded only as directional in #15 |
| 17 | Single period pasted: ask for comparison | IN | measure.md §1 equal periods |
| 18 | All flat: say so | IN | measure.md §2 "everything else is flat" |

