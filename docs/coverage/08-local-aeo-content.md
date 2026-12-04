# Ledger 08-local-aeo-content (sources: grpC + grpE)

Baseline = ~/Desktop/seo-master/skills/seo-master (SKILL.md, 10 refs, 15 scripts), read in full.
Script note: every source script except `_to_delete/seo/scripts/check_post.py` and `review-proof-sorter/scripts/review_proof_sorter.py` is byte-identical to, or an older version of, the same-named seo-master script (diffed: 0-22 changed lines, baseline is the newer one). They are marked IN once below and not re-listed per skill.

## ~/.claude/skills/aeo (SKILL.md, references/stats.md, scripts/ai_crawl_check.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | One prompt fans out into 9-28 sub-queries, 95%+ zero volume → optimise topical depth, not single queries | IN | ai-search.md A7 fan-out coverage |
| 2 | Three citation drivers: consensus, freshness, authority (SEO first) | IN | SKILL.md order of work; ai-search §3-4 |
| 3 | 76% of AIO citations from top-10 pages (later studies ~38%) | MISSING | → directional benchmarks block, ai-search §3 (shows SEO still the foundation; studies disagree) |
| 4 | Google sends ~190-210x more traffic than all AI platforms; AI ~0.25% of visits but converts high | MISSING | → directional benchmarks block |
| 5 | No Disallow for GPTBot, ClaudeBot, Google-Extended | REJECTED | training bots are owner's choice (ai-search §1; OpenAI/Anthropic/Google bot docs) |
| 6 | Blocking OAI-SearchBot removes you from ChatGPT search | IN | ai-search §1 |
| 7 | Cloudflare "Instruct AI bot traffic with robots.txt" writes Disallow rules | IN | ai-search §1 Cloudflare |
| 8 | ChatGPT crawler no JS, Gemini/Copilot render; DevTools disable-JS reload test | IN | T11, G2, ai_crawl_check.py |
| 9 | Monthly: 301 404 URLs with AI-referrer visits | IN | ai-search §5 hallucinated URLs |
| 10 | llms.txt optional | IN | ai-search §1 llms.txt |
| 11 | GA4 AI channel regex above Referral | IN | ai-search §5 |
| 12 | Watch OAI-SearchBot / ChatGPT-User fetches of money pages in logs | IN | migrations-logs §3 step 6 |
| 13 | "How did you hear" options AI Assistant / AI Search | IN | ai-search §5 |
| 14 | List branded entities (brand, products, features, proprietary metrics, founders) for tracking | IN | measure §4 Brand prompts; ai-search §4 |
| 15 | Check each platform separately (only 7 of top-50 cited domains shared by AIO/ChatGPT/Perplexity) | IN | measure §4 per-assistant share (stat → benchmarks) |
| 16 | Missed citations: mentioned but not cited | IN | measure §4 next action |
| 17 | 6 gaps (Visibility/Narrative/Topic/Format/Web mentions/Demand) → Fix/Build/Influence | IN | competitors-authority §3 AI gap model |
| 18 | LLM seed prompt: "10 seed keywords 1-2 words + 5+ modifiers, seeds and modifiers share no words" | MISSING | → keywords §1 item 6 |
| 19 | BID scoring (business potential, intent, difficulty) | IN | keywords §2 |
| 20 | AI filter: tool/action modifiers (calculator, checker, generator, template, finder, planner, maker) | IN | keywords §2 AI filter |
| 21 | Mention-gap filter best/top/vs/review/alternative | IN | measure §4 "competitors instead" |
| 22 | BLUF per section; atomic chunks; entity-rich naming; declarative sentences | IN | ai-search §2-3, G6 |
| 23 | Brand original ideas | IN | ai-search §3 |
| 24 | Word count corr. 0.04 with citations; 53.4% of cited pages <1,000 words | MISSING | → benchmarks block (supports "word counts are hints") |
| 25 | Refresh "sleeper pages": lost traffic but many referring domains first | MISSING | → measure §2 decay treatment |
| 26 | Date-only update is detected/useless | IN | ai-search §3 honest freshness |
| 27 | Official FAQ/facts page with exact data (planted-fact test: ChatGPT cited official FAQ 84%) | IN | ai-search §4 entity home `/facts` |
| 28 | Brand web mentions corr. 0.664 with AIO visibility vs DR 0.326, RDs 0.295, backlinks 0.218; only 28% of AI mentions linked | MISSING | → benchmarks block + B6 note "unlinked mentions count" |
| 29 | Listicle search `<topic> title:best OR title:vs -<Brand>` | IN | competitors-authority §3 |
| 30 | Find Reddit/forum threads already ranking top 5 for the topic, reply helpfully | MISSING | → competitors-authority §5 Reddit tactic |
| 31 | YouTube: keyword in title, description, chapters, say aloud | IN | competitors-authority §5 |
| 32 | Monthly mention check; correct wrong info at source | IN | measure §4 next action |
| 33 | First move: topic gap → refresh; competitors recommended → mentions; format gap → YouTube | IN | competitors-authority §3 Fix/Build/Influence |
| 34 | Platforms cite differently: ChatGPT high-DR publishers, Perplexity closest to Google top 10 (28.6% vs 8-10%), AI Mode YouTube/forums/Quora | MISSING | → benchmarks block |
| 35 | Measure three ways: referrals, bots, survey | IN | ai-search §5 |
| 36 | 45%+ of AIO citations change at each refresh (~2 days) | MISSING | → measure §4 rationale for 3 runs / multi-round trends |
| 37 | 5.9% of sites block GPTBot | REJECTED | trivia, not actionable |
| 38 | AIO cuts #1 CTR 58% | IN | keywords §2 AI filter (discount param, sources disagree) |
| 39 | scripts/ai_crawl_check.py | IN | older copy of seo-master script |

## ~/.claude/skills/aeo-30-day-plan (SKILL.md, scripts/aeo_gaps.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | AIO keywords mostly 3+ words; 71% KD<30, median KD 12 vs 33; 99.2% informational | MISSING | → benchmarks block (directional, Ahrefs 300k kw) |
| 2 | ~40% of AIO citations rank below position 10 | MISSING | merge with aeo #3 (studies range 38-76% from top 10) |
| 3 | Recipe: Questions preset + SERP feature AIO + 4+ words | MISSING | → keywords §2 Ahrefs recipes |
| 4 | Recipe: competitor organic kw where target ranks in AIO, KD ≤30, pos 1-20 | MISSING | → keywords §2 recipes |
| 5 | Recipe: AIO + informational, exclude branded/local, pick buying-angle queries | MISSING | → keywords §2 recipes |
| 6 | Recipe: FS + AIO + PAA together (PAA co-occurs 60%+, FS 50%+) | MISSING | → keywords §2 recipes |
| 7 | H2s worded as the PAA questions; quotable answer in first 2-3 sentences; then depth; images; CTA | IN | ai-search A1-A2, content §1 |
| 8 | Brand Radar gap rules / aeo_gaps.py fallback | IN | measure §4, aeo_gaps.py (identical) |
| 9 | Close a gap with better content + pitch the publications already cited | IN | measure §4 next action; competitors-authority §3 |
| 10 | Weekly AIO mention check / PR routine | IN | measure §4 rounds; competitors-authority §6 |
| 11 | 30-day plan weeks 1-4 | IN | keywords §6 item 7 |
| 12 | Monthly KPIs: AIOs appeared in, SoV, AI traffic, citation growth | IN | report §6 KPIs, measure §5 |
| 13 | "40% of searches answered by AI by mid-2026" | REJECTED | forecast, not a fact |

## ~/.claude/skills/aeo-80-20/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Fan-out: AI Mode 5-11 searches, Deep Research 420 → cover the topic | IN | ai-search A7 |
| 2 | Consensus / freshness (2.9 vs 3.9 yrs avg age) / authority | IN | ai-search §3-4 (stat → benchmarks) |
| 3 | Brand Radar missed citations / competitor / topic gaps | IN | measure §4, competitors-authority §3 |
| 4 | LLM seed prompt; Include→Any word modifiers (best, review, how to, vs, budget, for beginners) | MISSING | merged → keywords §1 seed prompt + §2 recipes |
| 5 | AI filter: still target AI-satisfied queries but for the mention, not the click | IN | keywords §2 AI filter, §3 AI-answer vs click query |
| 6 | 43.8% of ChatGPT-cited pages are lists | MISSING | → benchmarks block |
| 7 | "Refresh anything older than ~6 months" | REJECTED | blanket age rule; baseline C6 refreshes by volatility + GSC decay, date-only refresh is useless |
| 8 | Four writing rules BLUF / atomic / entity-rich / declarative | IN | ai-search §2-3 |
| 9 | Mention tiers: editorial, communities, own channels | IN | ai-search §4 corroboration; competitors-authority §5 |
| 10 | YouTube search hits not viral; find via Site Explorer youtube.com/watch pos 1-3 | IN | competitors-authority §5 YouTube (recipe → keywords recipes) |
| 11 | Cloudflare toggle "on by default" | REJECTED | defaults changed over time; baseline says read zone settings, never assume (ai-search §1) |
| 12 | Check Disallow for GPTBot/ClaudeBot/Google-Extended as "blocking AI" | REJECTED | training bots ≠ search visibility (ai-search §1) |
| 13 | A page repeatedly fetched by ChatGPT-User is probably being used in answers | MISSING | → migrations-logs §3 step 6 (directional log signal) |
| 14 | GA4 AI channel undercounts; paid ChatGPT in-content links send no referrer | IN | ai-search §5 "floor" |
| 15 | Self-reported attribution catches AI→Google→organic visits | IN | ai-search §5 |
| 16 | First-move decision by biggest gap | IN | competitors-authority §3 |

## ~/.claude/skills/aeo-complete (SKILL.md, references/{ahrefs-recipes,listicle-writer,prompts,stats}.md, 5 scripts)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | RAG: AEO works on what gets retrieved, not the trained model | IN | ai-search intro "AI search is still search" |
| 2 | The brand named most across all citations wins, not the #1 cited URL; answers usually name 2-3 brands | MISSING | → ai-search §4 corroboration (directional, Graphite/Ethan Smith) |
| 3 | Answers are random; only 14% source overlap across platforms → SoV over runs/platforms | IN | measure §4 |
| 4 | AI 0.25-0.5% of visits; 23x (Ahrefs) / 6x (Webflow) conversion | MISSING | → benchmarks block (merged with aeo #4) |
| 5 | New brands can appear within days via a cited Reddit thread/video/listicle | MISSING | → benchmarks block (directional) |
| 6 | Prompts average ~25 words (Perplexity) vs ~6 in Google | MISSING | → measure §4 prompt library: write prompts as full conversational questions |
| 7 | Schema "at least Organization + FAQ" | REJECTED | FAQPage gives no SERP/AI benefit for normal sites (technical-seo §5); Organization IN S2 |
| 8 | Answer trackers (~60) are roughly equivalent; buy the cheapest that covers your platforms, or run by hand | MISSING | → measure §4 (one line) |
| 9 | Track 2-3 wordings per question, several runs each, per platform; 2+ weeks baseline | MISSING (wordings) / IN (baseline) | wordings → measure §4; 2-week baseline IN measure §4 Experiment |
| 10 | GSC: watch brand-name searches grow | IN | measure §5 |
| 11 | Positioning line claim→proof×3; LinkedIn headline first, then word for word everywhere | IN | ai-search §4 positioning line |
| 12 | Official FAQ/facts page | IN | ai-search §4 |
| 13 | Question set: turn PPC+SEO money keywords (yours + competitors') into buyer questions + 2 alt phrasings; add customer wording from calls/tickets/reviews; bucket competitor / problem / fit terms; 5 sub-questions each | MISSING | → measure §4 prompt library (source + buckets) |
| 14 | KD ≤30 then SERP DR check; skip all-DR-80+ | IN | keywords §2 winnability |
| 15 | Target by goal: clicks (buying intent, tools) vs mentions (AIO questions) | IN | keywords §2-3 |
| 16 | "Pivoting resets your authority with AI" | REJECTED | unsourced mechanism; topical focus already IN (competitors-authority §3 Zyppy) |
| 17 | Start with best-X-for-Y, X vs Y, competitor alternatives pages | IN | ai-search §3 decision pages, content §4 |
| 18 | Help center under /help, interlinked; write pages for odd sales/support questions incl. honest workarounds | IN / MISSING | /help IN ai-search §3; "page per odd support question incl. workarounds" → content §4 help docs |
| 19 | H2 = buyer question in PAA wording ("How much does X cost?" not "Pricing") | IN | ai-search A2 |
| 20 | Table cells: person/job, price+unit, full-clause strength; cover test | IN | ai-search §2 |
| 21 | 5 takeaways, comparison table, named author+headshot→LinkedIn, FAQ 5-8 Qs | IN | ai-search §2, technical-seo C3 |
| 22 | Information gain list + typicality check | IN | content §3 |
| 23 | ~5 CTAs at header / sidebar / 15-20% / 30-50% / bottom | REJECTED | CRO, not search; conflicts content §1 one-CTA skeleton |
| 24 | CTA matched to intent | IN | content §2 CTA |
| 25 | Publish 3 places: page + rewritten LinkedIn article + YouTube with exact keyword embedded | IN | content §2 distribution |
| 26 | Tier-1 targets incl. publisher networks (Dotdash Meredith; Yelp/Tripadvisor for local) | MISSING | → competitors-authority §5 (one line) |
| 27 | Find citable articles by asking each engine "best tools for [category]" | IN | competitors-authority §3 AI-cited sources |
| 28 | Pitch <120 words, specific detail, honest differentiator, free access, real weakness | IN | competitors-authority §5 |
| 29 | Reddit: name, company, one useful answer; fake accounts removed | IN | competitors-authority §5 |
| 30 | YouTube: if the ranking video is weak (old, faceless, few views) make a better one | MISSING | → competitors-authority §5 YouTube |
| 31 | Press release rules (one milestone, 3rd person, who/what/why <50 words, one quote, link cited pages) | IN | competitors-authority §6 |
| 32 | Podcasts: episode pages on Spotify/Apple/YouTube are durable mentions; find shows on listennotes.com; pitch host-audience angles | MISSING | → competitors-authority §5 tactics |
| 33 | Test vs control 100/100, repeat before trusting | IN | measure §4 Experiment |
| 34 | Fast post-publish check: indexed → GSC query filter; daily incognito + VPN at target city; day 3 compare with ranking pages | MISSING | → content §2 Track (merged with rank-in-48-hours) |
| 35 | Monthly KPI list | IN | report §6, measure §5 |
| 36 | 30-day starter | IN | keywords §6 |
| 37 | Selling AEO / audit pricing / LinkedIn lead-gen | OFF-TOPIC (section) | sales, not search |
| R1 | ahrefs-recipes: seeds+modifiers, Questions+AIO+4 words, informational+AIO buying angle, FS+AIO+PAA, tools Transactional, SERP DR column | MISSING (recipes) / IN (DR) | → keywords §2 recipes block |
| R2 | ahrefs-recipes: competitor AIO kw KD≤30 pos 1-20; Reddit pos 1-5; YouTube pos 1-3; sleeper pages | MISSING | → keywords §2 recipes / measure §2 |
| R3 | Brand Radar setup + rules | IN | measure §4 (tool-neutral) |
| L1 | listicle: prices from vendor page; JS-rendered price → read from screenshot | IN | content §4 listicle step 4 |
| L2 | listicle: ask the AI engines the main question first; note cited articles | IN | measure §4 / competitors-authority §3 |
| L3 | listicle: 1 genuine strength + 1 genuine weakness per item from reviews/Reddit | MISSING | → content §4 listicle |
| L4 | listicle: H2 "What to look for" (3-5 criteria); per item H3 with Best for / Pricing / Free trial / Bottom line lines; "How to choose" by use case; final 1 clear pick | MISSING | → content §4 listicle |
| L5 | intro 3-4 sentences, no definition, top pick in first 100 words; table right after intro | IN | content §4 |
| P1 | Prompt: positioning line (5 options, credentials proving each, pick most evidence) | MISSING | → ai-search §4 positioning line (template) |
| P2 | Prompt: rank 10 pages from best-X / me-vs-competitor / competitor-alternatives | IN | ai-search §3 decision pages |
| P3 | Prompt: 10-20 customer quotes → 20 buying queries in 3 buckets → 5 sub-questions each; skip purely educational | MISSING | merged with #13 |
| P4-P6 | Page rewrite / outreach / press-release prompts | IN | rules in ai-search §2, competitors-authority §5-6 |
| P7 | Podcast pitch prompt (10 angles, 100-word pitch, 3 talking points, 1 surprising point) | MISSING | merged with #32 |
| S1 | stats: AIO share of keywords 11.7% (300k study) vs 20.5-21% (Ahrefs) → quote a range | MISSING | → benchmarks block |
| S2 | stats: "70-85% of AI brand mentions come from other sites" | REJECTED | unsourced |
| S3 | stats: ChatGPT overlap with Google ~35%, Perplexity ~70% (garbled transcript) | REJECTED | conflicts with Ahrefs 8-10% / 28.6%; unverifiable |
| X | scripts ai_crawl_check, aeo_gaps, pick_keywords, quotable_check, sov_experiment | IN | older/identical copies of seo-master scripts |

## ~/.claude/skills/aeo-content-playbook (SKILL.md, references/prompts.md, references/listicle-writer.md, scripts/quotable_check.py)
listicle-writer.md is byte-identical to aeo-complete's; prompts.md = Prompts 1-7 of aeo-complete. Rows below are only items not already ledgered under aeo-complete.
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | AI answers name 2-3 brands and hide sources: be a named brand, not a ranked link | MISSING | merged with aeo-complete #2 |
| 2 | Positioning line, LinkedIn first, word for word on every profile | IN | ai-search §4 |
| 3 | Problem terms in the customer's own words ("my team keeps missing client emails", not "workflow inefficiency") | MISSING | merged with aeo-complete #13 |
| 4 | Headings = customer questions; answer in first 2 sentences; specifics; named sources; standalone rows; cover test | IN | ai-search §2-3 |
| 5 | Outreach to articles AI cites (Prompt 5) | IN | competitors-authority §5 |
| 6 | Press release picked up by trade sites via a wire | REJECTED | press-wire links are a myth for ranking (SKILL.md guardrails); mention value already IN §6 |
| 7 | Podcasts via listennotes.com | MISSING | merged with aeo-complete #32 |
| 8 | Track: 10 real buyer questions in 4 engines; GSC brand searches; signup source with tracked links | IN | measure §4-5, ai-search §5 |
| 9 | Selling AEO to clients | OFF-TOPIC (section) | sales |
| 10 | "70-85% of AI brand mentions come from other sites" | REJECTED | unsourced (the source itself says so) |

## ~/.claude/skills/aeo-share-of-voice (SKILL.md, scripts/sov_experiment.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Head: LLM recommends the entity mentioned most across its citations | MISSING | merged with aeo-complete #2 |
| 2 | Tail: prompts ~25 words vs ~6; never-asked questions are winnable early | MISSING | merged with aeo-complete #6 |
| 3 | Webflow ~6x LLM conversion | MISSING | benchmarks block (merged) |
| 4 | Answers are a weighted random sample → SoV over repeats, variants, surfaces | IN | measure §4 |
| 5 | Money keywords → questions; tail from calls/tickets/Reddit; group by topic | MISSING | merged with aeo-complete #13 |
| 6 | 2-3 wording variants per question; cheapest tracker; 2+ weeks baseline | MISSING / IN | merged with aeo-complete #8-9 |
| 7 | Per question, build the page type that is already **cited** (listicle, category, comparison, article, tool) | MISSING | → technical-seo C1 note: for AI targets check the cited page type, not only the SERP |
| 8 | Answer the main question and every follow-up / sub-question in the topic | IN | ai-search A7 |
| 9 | Write in depth about your own product: features, use cases, integrations, languages, pricing | IN | verticals §2 SaaS |
| 10 | Information gain + typicality | IN | content §3 |
| 11 | Off-site by source group: video (B2B niche opening), UGC (most cited), tier-1 then tier-2 affiliates | IN / MISSING | Reddit/YouTube IN; publisher networks → merged aeo-complete #26 |
| 12 | Help center: subdomain → /help, interlinked, odd tail questions, honest workarounds, community contributions | IN / MISSING | merged with aeo-complete #18 |
| 13 | Test vs control; control absorbs randomness + AI-usage growth; repeat | IN | measure §4 Experiment |
| 14 | B2B answers rarely link → survey; ecommerce/local shopping cards are clickable so referral data works better there | MISSING | → ai-search §5 attribution (one clause) |
| 15 | AI-assisted not fully automatic content (scaled content wiped out) | IN | content house rules (scaled content abuse) |
| 16 | 10-12% of content AI-generated; overlap 35%/70% | REJECTED | garbled transcript, unverified |

## content-studio~g2/skills/ai-visibility (SKILL.md + references/{SEO-AEO-PLAYBOOK,geo-audit-original,cloudflare,prompt-set-template,schema-snippets}.md)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Audit pasted robots/HTML instead of fetching; mark unknowns `[CHECK: what]` | IN | SKILL.md capability check, "Read or stop" |
| 2 | Fetch once with a normal UA and once as OAI-SearchBot (403/challenge/empty body) | IN | T15, ai-search §1 |
| 3 | ClaudeBot listed as a visibility-critical bot (SKILL.md) | REJECTED | ClaudeBot is Anthropic's training crawler (the skill's own snippets note says so); search = Claude-SearchBot (ai-search §1) |
| 4 | `User-agent: *` + `Disallow: /` blocks every bot without its own group | IN | ai-search §1 RFC 9309 |
| 5 | Training-bot block trade-off: less presence in model memory | MISSING | → ai-search §1 table, training row (one clause) |
| 6 | llms.txt courtesy file, low priority | IN | ai-search §1 |
| 7 | Sitemap lists every public page (not homepage-only); honest lastmod | IN | T8-T9 |
| 8 | JSON-LD types Organization/WebSite/Product or SoftwareApplication/Article/Person; hygiene, not a citation lever | IN | technical-seo §5 |
| 9 | Title ≤60 chars, meta ≤155; homepage title says what the company is | IN | O1-O2 (hints), verticals homepage title |
| 10 | Content-Signal: allowing training bots + `ai-train=no` is not a contradiction; flag only if owner wants training blocked | MISSING | → ai-search §1 Content-Signal bullet |
| 11 | No canonical to the homepage from every page | IN | T23 |
| 12 | `<div id="root">` shell invisible to AI crawlers | IN | T11, G2 |
| 13 | Dead CTA = P1 in the report's first line | IN | O12 |
| 14 | Cloudflare detect via `server`/`cf-ray`; else name the CDN from `server`/`via`/`x-cache` | IN / MISSING | detect IN ai-search §1; `via`/`x-cache` for other CDNs → ai-search §1 (one clause) |
| 15 | AI Crawl Control tabs: Metrics (Free = 24 h, UA detection only), Crawlers (per-crawler allow/block + robots violations), Robots.txt tab (health, Content Signals, violators), Referrals (paid plans) | IN / MISSING | Metrics+24h IN migrations-logs §3; Robots.txt tab violators + paid Referrals → ai-search §1 Cloudflare |
| 16 | Managed robots.txt + Bot Preference Sync from Search/Agent/Training policies | IN | ai-search §1 |
| 17 | Markdown for Agents (Pro+): `cf zones settings get content_converter`, `curl -H 'Accept: text/markdown'`; Free → serve text/markdown from own worker | MISSING | → ai-search §1 Cloudflare, info only, never scored (no documented citation effect) |
| 18 | AEO Visibility Dashboard / Agent Readiness (early access) | REJECTED | vendor early-access product, not a check; measurement stays prompt-round based (measure §4) |
| 19 | Pay Per Crawl (HTTP 402) is not for visibility goals | MISSING | → ai-search §1 Cloudflare (one clause) |
| 20 | Spoofed-UA curl may differ; confirm in Crawlers tab; same-account Worker sees stale origin | IN | ai-search §1 |
| 21 | Content-Signal GSC "Syntax not understood" harmless | IN | ai-search §1 |
| 22 | Recommend dashboard changes, never make them unasked | IN | SKILL.md conduct "Ask before … editing a live site" |
| 23 | Bing WMT (import from GSC fastest) + sitemap; IndexNow ping per publish | IN | G4, technical-seo notes |
| 24 | Target >80% of public URLs indexed | REJECTED | arbitrary; Google does not index everything; baseline KPI = priority pages 100% (report §6) |
| 25 | Entity table name / one-liner / founder / category / URL across profiles; sameAs = exactly those | IN | ai-search §4 |
| 26 | Off-site: Reddit, review directories (G2/Capterra/Clutch), YouTube with transcripts+chapters, podcasts, listicles | IN | ai-search §4, competitors-authority §5 |
| 27 | Prompt mix: category 3-4, problem 3-4, comparison 2-3, cost 1-2, alternatives 1-2, brand check 2-3 | MISSING | → measure §4 prompt library |
| 28 | Tracking columns incl. accuracy (correct / partly wrong / wrong: what) and sentiment (+/0/-) | MISSING | → measure §4 round columns |
| 29 | Negative sentiment → read cited source, fix the real issue or reply publicly; never astroturf | MISSING | → measure §4 next action |
| 30 | Wrong facts → fix entity sources, re-check 2-4 weeks; competitor cited → get on that page; mentioned not cited → write that page | IN | measure §4 |
| 31 | Weekly cadence, trend over 4+ weeks | IN | measure §4 "several rounds" (baseline monthly) |
| 32 | P1/P2/P3 fix list with evidence, fix, location, live verification | IN | report §2, §4 |
| 33 | No placement promises; no fake reviews/astroturf/cloaking; placeholders not invented values | IN | SKILL.md guardrails |
| 34 | Schema snippets (Organization, WebSite, SoftwareApplication offers only if visible, FAQPage verbatim, Article, Person, @graph) | IN | technical-seo §5, entity_schema.py |
| 35 | JSON-LD server-rendered, not client-JS only | IN | technical-seo §5 |
| 36 | robots template repeating `Disallow: /admin/` in every named group | IN | ai-search §1 template note |
| 37 | geo-audit-original: flag posts >60 days for freshness | REJECTED | blanket age rule (C6 volatility + GSC decay) |
| 38 | geo-audit-original: answer in first 150 words; question H2s | IN | A1-A2 |
| 39 | geo-audit-original: each post links to 2+ related posts + 1 conversion page | IN | technical-seo §3 growth plan step 5 |
| 40 | geo-audit-original: after deploy verify analytics fire and re-curl fixed URLs live | IN | migrations-logs §1 launch day; report re-rate |
| 41 | PLAYBOOK publishing gate (one question, answer first, one original passage, sourced stats, identifiable author, hub + 2-3 links, visual only if it helps, human review) | IN | content §1-2, §6 |
| 42 | PLAYBOOK runbook / daily post cadence / AIOS product | OFF-TOPIC (section) | project ops |

## ~/.claude/skills/ai-visibility-check/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Never simulate other AIs' answers; stop at query generation until real answers are pasted | IN | ai-search §5, SKILL.md "Never invent data" |
| 2 | 8 local query types (recommendation, near-me, problem, evaluation, speciality, specialist near-me, use-case, authority), no business name | IN | measure §4 local businesses |
| 3 | Near-me prompts: AI may not know the location; add suburb/city if the answer ignores it | MISSING | → measure §4 local businesses (one clause) |
| 4 | Fresh/temporary chat, memory off | IN | measure §4 freeze setup |
| 5 | Score X/Y with clear Yes only; list Partial (in passing, wrong location, described not recommended) separately | IN | measure §4 status classes, "Mentioned only" |
| 6 | VISIBLE ≥75 / PARTIAL 30-74 / INVISIBLE <30 | IN | measure §4 local bands |
| 7 | Position: first / in list of 3-5 / buried | IN | measure §4 position |
| 8 | Record what each answer cited (directory, review site, competitor site, generic knowledge, "can't recommend" disclaimer) and tie each action to that evidence | MISSING | → measure §4 round columns ("cited source type") |
| 9 | Partial pastes: score only what was given, list what's missing | IN | "Read or stop" |

## ~/.claude/skills/ai-visibility-checklist/SKILL.md (focal 2026 checklist)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | AI-referred visitors convert 4-10x | MISSING | benchmarks block (merged; "reportedly", unsourced range) |
| 2 | PASS/FAIL/UNKNOWN with one evidence line; never PASS without evidence | IN | SKILL.md log, `na` status |
| 3 | robots.txt must not block GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot | REJECTED | training bots are owner's choice (ai-search §1) |
| 4 | CDN/WAF "Block AI bots" check | IN | ai-search §1, T15 |
| 5 | Raw HTML vs rendered (no-JS test) | IN | T11, G2 |
| 6 | Sitemap in GSC and Bing WMT; `site:` check of key pages | IN | G4, technical-seo |
| 7 | /facts or /about page: what, who, founding date, location, difference, key numbers, links | IN | ai-search §4 entity home |
| 8 | Organization schema with sameAs to every profile incl. GBP, foundingDate | IN | technical-seo §5, S2 |
| 9 | FAQPage on every key page "single highest-impact change" | REJECTED | FAQ rich results gone; no AI-specific schema (technical-seo §5, Google AI-features guide) |
| 10 | Article/LocalBusiness/Product/Service/Person schema | IN | technical-seo §5 |
| 11 | Open with a 2-4 sentence direct answer + TL;DR; 44% of citations from first third | IN | ai-search A1, content §3 first third |
| 12 | FAQ at the bottom of important pages; comparison tables | IN | A3-A4 |
| 13 | Hard numbers, named expert quotes, one original data point | IN | G7-G9 |
| 14 | Best-X-for-Y, X vs Y, glossary, stats round-ups | IN | ai-search §3 page types |
| 15 | Still rank in classic search (AI relies on search) | IN | ai-search intro |
| 16 | Visible "Last updated" matching dateModified | IN | C5 |
| 17 | GBP + directories + NAP identical | IN | verticals §4, ai-search §4 |
| 18 | Ask an AI "what do you look for when recommending <offer>?" and use the answer as the checklist for directory/listing descriptions | MISSING | → ai-search §4 corroboration (directional) |
| 19 | 3+ industry publication mentions | IN | report §6 KPI 8-12 new mentions / 90 days |
| 20 | Reviews that describe specific outcomes | MISSING | → verticals §4 reviews: ask customers to say what was done and the result (never script or incentivise) |
| 21 | "What do you know about <brand>?" → fix the wrong cited sources | IN | measure §4 M3 + next action |
| 22 | Reddit: pick 5-10 relevant subreddits, keyword alerts (e.g. F5Bot), build presence before mentioning the brand; avg AI-cited Reddit post >1 year old (long game) | MISSING | → competitors-authority §5 Reddit |
| 23 | LinkedIn long-form articles (not posts), structured answer-first, cited in AIO for B2B | IN | content §2 distribution |
| 24 | YouTube: keyword in title, description, chapters; first/last 10 s of speech | IN | competitors-authority §5 |
| 25 | YouTube: keyword in video file name and thumbnail file name | REJECTED | unsourced; YouTube ranking docs don't name file names |
| 26 | Companion blog post per video; channel in Organization sameAs | MISSING | → competitors-authority §5 YouTube |
| 27 | Parasite SEO on Medium/Substack/LinkedIn/Quora with brand on top; "publish Best X articles on reputable sites" | REJECTED | site-reputation abuse / parasite listicles (competitors-authority §5 rejected tactics) |
| 28 | Report-style "Top leaders ranked" press release via newswire | REJECTED | rigged industry-report rankings (rejected tactics) |
| 29 | Get included on sources that cite competitors | IN | competitors-authority §3 |
| 30 | Hire a creator for a "Best X" video | IN | aeo-complete sponsorship (needs disclosure; not a ranking link) |
| 31 | Output: scorecard by section, Top 5 fixes, quick wins, NEEDS YOU | IN | report §4 |

## ~/.claude/skills/ai-visibility-dashboard/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 10-20 prompts in Head / Constrained / Skeptical layers; M1-M3 mirror prompts verbatim; Brand vs Category groups; page hoped vs expected instead | IN | measure §4 prompt library |
| 2 | Interview covers alternatives incl. doing nothing, in-house, freelancer, DIY tool; Skeptical layer gets one do-nothing/DIY prompt | MISSING | → measure §4 prompt library |
| 3 | Adjust by model: ecommerce category-level prompts (watch which PDPs get quoted); SaaS weight alternatives/vs; B2B services fewer higher-value prompts; local suburb qualifiers | MISSING | → measure §4 prompt library |
| 4 | Curate: cross out prompts a real buyer would never type (jargon, keyword-style) | MISSING | → measure §4 prompt library |
| 5 | Scoring key "no page yet" = content gap before running anything | MISSING | → measure §4 prompt library |
| 6 | "Provide citations." only in chat assistants, not AIO/AI Mode | IN | measure §4 |
| 7 | Never edit a prompt mid-series; review quarterly; Bing grounding queries + GSC queries as new prompt sources | IN / MISSING | rule IN; sources → measure §4 |
| 8 | Budget = prompts × 3 × assistants; start with one assistant; minimum round = 3 mirror prompts × 3 runs on one assistant (9 answers) | IN / MISSING | budget IN; minimum round → measure §4 |
| 9 | Fresh temporary chat per answer; record model and whether it searched | IN | measure §4 |
| 10 | Signed-in Google is personalised (preferred sources); "no AI Overview shown" is a result to record | MISSING | → measure §4 round rules |
| 11 | Named = brand in answer text (a mention only inside a cited URL doesn't count); Your site linked ignores `utm_source=chatgpt.com`; External page linked must be opened, else "unchecked" counted separately | MISSING | → measure §4 four columns (scoring definitions) |
| 12 | Failed runs: retry once; never in denominator | IN / MISSING | denominator IN; "retry once" → measure §4 |
| 13 | Counts not percentages; citation share definition; competitor tally | IN | measure §4 |
| 14 | Three piles by majority; "mixed" when runs split | IN / MISSING | piles IN; "mixed" → measure §4 |
| 15 | Day 1 / day 8 baselines show variance but don't set a noise threshold; trend only across several rounds | IN | measure §4 |
| 16 | GA4 CSV exports start with `#` comment lines: skip them; match periods exactly | MISSING | → measure §3 GA4 |
| 17 | Never mix a tracker's number with a manual round's number in one figure | MISSING | → measure §4 |
| 18 | Eligible gauge without a rank tracker: target queries in GSC top 10; SoV needs a tracker | IN | measure §5 |
| 19 | Paying off: value per lead, organic CPA, paid CPA; show first-touch (GA4 User acquisition, first user channel) beside last-click | IN / MISSING | CPA IN measure §5; first-touch → ai-search §5 |
| 20 | Gauge readings incl. Direct + branded rising with no paid brand campaign = possible AI recommendation (check rounds first); traffic arriving but not converting = landing page / key-event problem | MISSING | → measure §5 reading the gauges |
| 21 | Deep-landing Direct visits (blog/comparison, not homepage) are likely AI answers that lost the referrer | MISSING | → ai-search §5 attribution |
| 22 | 2x2 quadrant actions: Strategic priority = template; Evidence asset = leave alone; Hidden opportunity = tighten extractable answer + named expert; Dead weight = rework or repurpose; single-digit counts = provisional | MISSING | → measure §5 page 2×2 (actions) |
| 23 | GSC Branded query filter only on top-level properties with enough impressions, AI-classified; fallback = regex on brand + misspellings | MISSING | → measure §1 |
| 24 | Commercial trackers run from clean accounts; note which of the four columns a tracker measures | MISSING | merged with aeo-complete #8 |
| 25 | Evidence labels Observed/Inferred/Not checked; web search is a sample not a ranking; fetch summaries are Inferred | IN | report §3, SKILL.md guardrails |
| 26 | Improve a relevant existing page before building a new one | IN | keywords §6 item 6 |
| 27 | Journey closing step (Hawk Academy) | OFF-TOPIC (section) | course workflow |

## ~/.claude/skills/ai-citation-monitor/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Push back on head-term queries; track constrained ones ("best seo agency for ecommerce in Sydney") | IN | measure §4 Constrained layer |
| 2 | Never add brand/competitor names to unbranded queries; BRANDED reported separately | IN | measure §4 |
| 3 | Status Recommended / Cited as source / both / Mentioned only / Absent; position classes | IN | measure §4 |
| 4 | Sentiment + "differentiation claimed" (what the LLM says the brand stands for) per answer | MISSING | merged into measure §4 columns (accuracy/sentiment) |
| 5 | WIN / VULNERABLE / LOSING | IN | measure §4 |
| 6 | Every action names a page slug or signal ("improve content" is not an action) | IN | report §4 roadmap rule |
| 7 | Missing responses = "No data, re-run" and out of every share | IN | measure §4 failed runs |
| 8 | LLM hallucinates a competitor/service that doesn't exist → publish disambiguating content | MISSING | → measure §4 next action |
| 9 | Ambiguous brand name: disambiguate brand prompts ("Brand X, the [vertical] in [location]") and confirm the answer meant the right company before counting | MISSING | → measure §4 |
| 10 | Run diff: new wins, lost citations, new competitors, position shifts; single-query change = re-check, not trend | MISSING / IN | diff headings → measure §4; trend rule IN |
| 11 | Re-run weekly/fortnightly | IN | measure §4 (baseline: monthly) |

## ~/.claude/skills/ai-era-seo-strategy/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Three buckets: be findable where AI looks / get mentioned on fan-out pages / classic SEO for action queries | IN | keywords §3 AI-answer vs click query; competitors-authority §3 |
| 2 | AIO click loss for #1 grew from ~35% to ~58% | IN | keywords §2 AI filter (discount param) |
| 3 | 86% of top-cited sources unique to one assistant; AIO leans YouTube/Reddit/Quora, ChatGPT publishers/news, Perplexity niche/regional (tendencies) | MISSING | → benchmarks block (merged with aeo #34) |
| 4 | Pick target domains from the niche's actual cited domains, not platform stats | IN | competitors-authority §3 AI-cited sources |
| 5 | AI cites specific pages: target the fan-out pages (lists, comparisons, reviews) on a domain, not the domain | IN | competitors-authority §5 "qualify on the linking page" |
| 6 | Manual fan-out search: `best <category>`, `<competitor> vs`, `<competitor> alternatives`, `<category> review` | IN | competitors-authority §3 roundup search |
| 7 | Outreach: offer free samples/access for inclusion | IN | competitors-authority §5 (disclosure rules apply) |
| 8 | Action modifiers calculator/checker/generator/converter/estimator; spot-check live SERP for AIO | IN | keywords §2 |
| 9 | Re-run citation check after 4-8 weeks | IN | report §6 check-in calendar |

## ~/.claude/skills/ai-friendly-seo-audit (SKILL.md, references/90-day-plan.md, scripts/site_audit.py, scripts/ai_crawl_check.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Six layers (traditional, AEO, GEO, entity, reputation, conversational) | IN | five scored pillars, report §1 |
| 2 | site_audit.py checks (host, 302 vs 301, soft 404, sitemap, <150 raw words, duplicate meta, broken schema logo URL, AI bots, llms.txt) | IN | seo-master site_audit.py (newer copy) |
| 3 | Fix order: domain consistency → real 404s → SSR → sitemap → schema → unique meta → explicit AI bots | IN | technical-seo §1 order + severity classes |
| 4 | Score /10, what's good, fix first with evidence, not-verified list | IN | report §4 |
| 5 | Name OAI-SearchBot explicitly (OpenAI recommends) | IN | ai-search §1 |
| 6 | Week 1: allow GPTBot and ClaudeBot by name | REJECTED | training bots = owner's choice |
| 7 | Generate the sitemap automatically with every article + accurate lastmod | IN | T8-T9 |
| 8 | Unproven awards/partnerships/ratings: back with a visible page or remove | IN | content house rules; page-quality Low triggers |
| 9 | Steady review requests after each project; reply to every review; no bursts | IN / MISSING | no-burst IN (B4 spikes, reviews policy); "reply to every review" → verticals §4 reviews |
| 10 | Conversion tracking from week 3: quote forms, calls, WhatsApp clicks, email clicks, demo requests as GA4 key events | MISSING | → keywords §6 foundation |
| 11 | Entity/trust pages: /about, /founder/<name>, /team, /certifications, /media, /contact, all with the same facts | IN / MISSING | entity home IN ai-search §4; trust-page set → content §4 (source-worthy pages) |
| 12 | Source-worthy pages: /case-studies, /client-results, /reviews, /methodology, /<service>-faq with named experts, dates, evidence links | MISSING | → content §4 (one line, merged with #11) |
| 13 | Money-page 9 questions | IN | content §4 money page checklist |
| 14 | Conversational articles: cost in <market> in <year>, how to choose, A vs B, how long | IN | ai-search A7 fan-out |
| 15 | Internal linking: articles → service + case studies; service → proof/reviews/leaders; breadcrumbs; home → money pages | IN | technical-seo §3 growth plan, keywords §5 linking rules |
| 16 | GBP + Bing Places per office; niche profiles (Clutch, GoodFirms, DesignRush) | IN | verticals §4 citations |
| 17 | 2 expert-led articles on third-party sites | IN | competitors-authority §5 (editorial only, not parasite) |
| 18 | 2 original research assets with method, n, charts, limitations | IN | competitors-authority §6 |
| 19 | Monthly 30 buyer questions across 5 engines | IN | measure §4 |
| 20 | Day-90 KPIs incl. Trust & entity pages 7+, Expert articles 6+, Review workflow active | MISSING | → report §6 KPI table (3 rows missing) |
| 21 | "Expect visible change after ~1.5 months" | REJECTED | timeline promise (SKILL.md no guarantees) |
| 22 | Apify token / paid crawlers | REJECTED | paid tool, not needed for the method |

## ~/.claude/skills/citation-share-auditor/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Definitions: Citation Share = share of citations for one grounding query; grounding query = short retrieval phrase, not the user prompt; Topics, Intents, Compare | MISSING | → measure §4 Bing AI Performance (definitions line) |
| 2 | OWNED ≥~40 / CONTESTED ~10-40 / UNDER-REPRESENTED <~10 high volume / ABSENT | IN | measure §4 |
| 3 | Opportunity = citations × intent value; Commercial, Local, Learn-and-Solve closest to revenue | IN / MISSING | formula IN; intent ranking → measure §4 |
| 4 | LIFT / ENTER / DEFEND / HARVEST; not a competitor leaderboard | IN | measure §4 |
| 5 | Falling share on an owned/contested commercial query is the most urgent finding | IN | measure §4 DEFEND |
| 6 | Zero citations everywhere → upstream (crawl access or too new); check crawl first | MISSING | → measure §4 Bing AI Performance |
| 7 | Heavy informational share, zero commercial → build commercial-intent content | MISSING | → measure §4 Bing AI Performance |
| 8 | Counts but no share %: rank by volume, flag weaker read; small dataset → widen date range (30-day baseline) | MISSING | → measure §4 (one clause) |
| 9 | Sitewide Compare drop → check update window, migration, crawl regression first | IN | measure §2 (even site-wide drop = update/technical event) |

## ~/.claude/skills/clarity-ai-bot-auditor/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Clarity Bot Activity needs a CDN/server integration (Settings → AI Visibility; WordPress plugin auto-enables); shows access, not citations | IN | migrations-logs §3 note |
| 2 | Verdicts HEALTHY / NOT OBSERVED / BLOCKED / THROTTLED / SERVER ERROR / OVER-SCRAPING / VIOLATION; separate verdict per agent; training-bot block is valid | IN | migrations-logs §3 |
| 3 | Unsuccessful requests without status codes → get CDN/server logs before choosing BLOCKED vs THROTTLED vs SERVER ERROR | MISSING | → migrations-logs §3 step 5 |
| 4 | Robots tester says ALLOWED but zero requests → cause is server/CDN or no visits; stays NOT OBSERVED | IN | migrations-logs §3 NOT OBSERVED ≠ blocked |
| 5 | Cloudflare: after allowing a policy, check no WAF custom rule, Bot Fight Mode or legacy "Block AI bots" still challenges it | MISSING | → ai-search §1 Cloudflare |
| 6 | Cloudflare default for zones added from 15 Sep 2026 (allow Search, block Training/Agent on ad pages) | REJECTED | date unverified here; baseline rule "read the zone's actual settings, never assume a default" already covers it |
| 7 | Server-side bot blockers: nginx/Apache rate limits, fail2ban, AbuseIPDB triggers | MISSING | → migrations-logs §3 BLOCKED/THROTTLED fixes |
| 8 | OVER-SCRAPING fix: disallow the heavy paths for that bot or rate-limit at the CDN; never Crawl-delay | MISSING | → migrations-logs §3 verdict table |
| 9 | VIOLATION: ask before tightening | IN | migrations-logs §3 |
| 10 | <7 days of data → come back later; label windows | IN | migrations-logs §3 |
| 11 | One fix per bot; weight by recent volume; quote the exact robots line to remove | IN | report §4, Voice |

## ~/.claude/skills/geo (SKILL.md, scripts/entity_schema.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Entities with machine IDs (Knowledge Graph, Wikidata) | IN | ai-search §4 |
| 2 | Measure SoV + position + source URLs; sources = outreach list; manual 5-10 fresh chats | IN | measure §4 |
| 3 | Claim GBP, Bing Places, Apple Business Connect, socials, WhatsApp Business, BBB; same NAP + description | IN / MISSING | IN ai-search §4, verticals §4; BBB (US) → verticals §4 citations list |
| 4 | Yext/aggregators push listings to directories | IN | verticals §4 citations (tool choice) |
| 5 | Driving branded searches makes Google create an entity | REJECTED | unsourced (the skill itself says no test was shown) |
| 6 | Organization + WebSite JSON-LD with sameAs, founders, foundingDate; VideoObject fields; validator.schema.org | IN | technical-seo §5, entity_schema.py (identical) |
| 7 | Repurpose into audio/image; republish the article on Medium / LinkedIn Pulse | REJECTED (verbatim republish) | duplicate syndication; baseline requires a rewritten LinkedIn article (content §2); audio/podcast IN via competitors-authority |
| 8 | Press releases republished on hundreds of sites build backlinks | REJECTED | press-wire links are a myth (SKILL.md); value is the mention (competitors-authority §6) |
| 9 | Guest posts on relevant industry sites | IN | competitors-authority §5 (editorial) |

## ~/.claude/skills/geo-5-pillars/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Prompts ~5x longer than keywords; mine sales calls/support/chats/Reddit with an LLM for cares, fears/FUD, pre-purchase questions; flag ones a keyword tool wouldn't show | IN | keywords §1 item 3; measure §4 prompt library |
| 2 | YouTube mentions corr. ~0.737, impressions ~0.717, web mentions ~0.66-0.71; YouTube most cited in AIO/AI Mode, ChatGPT's 6th | MISSING | benchmarks block (merged) |
| 3 | Get into videos via sponsorships/creator collaborations + own channel | IN | competitors-authority §5 YouTube (disclosed) |
| 4 | ICP-specific alternatives ("X alternatives for graphic designers"), lead with the real strength for that ICP | IN | ai-search §3 page types |
| 5 | Three-way listicles "Giant A vs Giant B vs You" | IN | ai-search §3 |
| 6 | Buy into competitors' paid listicles (Ahrefs Backlinks → Sponsored filter / "sponsored" disclosures) | REJECTED | paid placement = ad; must carry rel="sponsored" + disclosure, experts call it temporary; outside baseline white-hat list (competitors-authority §5) |
| 7 | "Do you deserve to show up?"; absence means the world doesn't talk about you yet | IN | page-quality §4 strategic score; competitors-authority §3 Zyppy lens |
| 8 | Niche topic gaps (Brand Radar Topics contains `crm` → nonprofit crm etc.) | IN | competitors-authority §3 AI gap model (Topic) |
| 9 | Build a better business (pillar 5) | IN | page-quality §4 |

## ~/.claude/skills/geo-vs-seo/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | SEO gets ranked, GEO gets quoted; AI platforms use search engines | IN | ai-search intro |
| 2 | Unit of optimisation = passage that stands alone | IN | G6 |
| 3 | Question headings, answer right below naming the subject, cite research, screenshots, short paragraphs | IN | ai-search §2-3, content §2 |
| 4 | Measure exposure: AI mentions, branded + direct traffic | IN | measure §5 |
| 5 | 60% of searches zero-click; Perplexity 0.5M→15M users | REJECTED | dated 2024 stats, not actionable |

## ~/.claude/skills/3-ranking-laws-cheat-sheet/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | "3 laws" from NavBoost / siteFocusScore / originalContentScore / site-wide quality modifier (May 2024 leak, patents) as ranking mechanisms | REJECTED | leaked field names don't show use or weighting; baseline labels such ideas working theories (keywords §5.9); not a primary source |
| 2 | NAP audit: every variant, "Ltd"/suburb capitalisation counts; one canonical copy-paste NAP block | IN | ai-search §4 layer 1, verticals §4 |
| 3 | First-100-words promise check, score 0-10, rewrite | IN | O11 |
| 4 | Topical audit: score each page high/medium/low/off-topic vs core niche; prune/refresh/original backlog | IN | competitors-authority §3 topical focus; measure §2 decay treatment (never prune first) |
| 5 | DA plan: 5 data-study ideas from internal data, 3 PR angles, linkable asset, 90-day roadmap | IN | competitors-authority §6 |
| 6 | Never quote unpublished Google thresholds (dwell-time seconds, "average" scores) | IN | SKILL.md accuracy guardrails |
| 7 | Timelines: NAP 2-12 wks, content focus 8-16 wks, authority 12-26 wks | REJECTED | timeline promises (SKILL.md "No guarantees") |
| 8 | Run one mode per pass; "all four" → most urgent first, list the rest | IN | SKILL.md router |

## ~/.claude/skills/claude-code-seo/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Audit every HTML file; >200 files sample every Nth (N = files/200); SSR framework → audit build output | IN | migrations-logs §4 |
| 2 | No title/meta length target (Google sets none) | IN | O1-O2 hints |
| 3 | Exactly one `<h1>` per page | REJECTED | multiple H1s are fine (SKILL.md, O3) |
| 4 | Canonical, OG (title/description/type/url/image), twitter:card, `lang`, viewport, no mixed content | IN | T10, O9, O10, T19, T13 |
| 5 | `<meta charset>` present | MISSING | → technical-seo O10 (add "and `<meta charset>`") — trivial |
| 6 | JSON-LD parses; Breadcrumb on nested pages; Article on posts; Organization on home; no placeholder values | IN | technical-seo §5, S1-S3 |
| 7 | Heading hierarchy no skips | IN | O3 |
| 8 | Internal links use the clean URL form the host serves (no `.html` when the host strips it) | MISSING | → migrations-logs §4 checks (link to final URL; T21 analogue) |
| 9 | Every in-repo href resolves to a file or a `_redirects` entry; `_redirects` covers obvious 404 patterns | IN | migrations-logs §4 scope, T22 |
| 10 | ≥1 link to a related page and ≥1 to a hub/home; no "click here" | IN | O6, keywords §5 linking |
| 11 | Word count 300 product/landing, 800 guide | IN / REJECTED | 300 review flag IN C7; 800 guide floor rejected (no preferred word count) |
| 12 | Title keyword stuffing: same word 3+ times in the title | MISSING | → technical-seo O1 (one clause) |
| 13 | robots.txt points to sitemap; sitemap excludes noindexed pages | IN | T8 |
| 14 | Score /100 weighted A40/B20/C20/D15/E5 | REJECTED | duplicate scoring scheme; seo-master uses score.py pillars |
| 15 | WordPress/CMS export detected (generator meta, wp-content) → audit the CMS, pause | MISSING | → migrations-logs §4 scope |
| 16 | Fix blocks FILE/ISSUE/PROPOSED EDIT/WHY/GO-AHEAD; never commit/push/delete | IN | migrations-logs §4 |
| 17 | Respect `_redirects`/`vercel.json`/`_headers` | IN | migrations-logs §4 |

## ~/.claude/skills/_to_delete/seo (SKILL.md, scripts/check_post.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | One target keyword before optimising | IN | content §1 |
| 2 | Outline first; real H2/H3 tags (bold isn't a heading); lists | IN | content §1-2, O3 |
| 3 | Match what ranks for length/structure/intent | IN | C1, content §1 intent check |
| 4 | Depth: examples, case studies, data, visuals, author bio, cited sources, FAQ | IN | content §2-3 |
| 5 | 8th grade (Hemingway), 2-3 sentence paragraphs, read aloud | IN | content §2 |
| 6 | Internal + few credible external links, descriptive anchors | IN | O6, content §2 |
| 7 | 6-spot keyword placement, meta ≤~160 | IN | content §2, O2 |
| 8 | LLM prompt forcing the keyword into every spot incl. alt text | REJECTED | conflicts with "alt only if the image shows it" (content §2) |
| 9 | scripts/check_post.py (6 spots, meta ≤160, paragraphs ≤3 sentences, FAQ, links) | REJECTED (script) | duplicate of seo-master draft_check.py, and it fails a draft with no keyword in an alt, which contradicts content §2 |

## ~/.claude/skills/seo-fundamentals (SKILL.md, scripts/keyword_score.py, scripts/check_indexable.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Crawl → index → rank; a non-indexable page can't rank | IN | SKILL.md order of work |
| 2 | Length doesn't matter (283-word page ranks #1) | IN | C7, guardrails |
| 3 | Google sends ~345x more traffic than chatbots; 76% AIO citations from top 10 | MISSING | benchmarks block (range 190-345x across Ahrefs studies) |
| 4 | Volume alone misleads: clicks per search ("km to miles" ~0.17) | IN | keywords §2 TP / clicks per search |
| 5 | TP > volume because a top page ranks for ~1,000 keywords | IN | keywords §2 |
| 6 | BP 0-3 golf examples; intent type/format/angle; difficulty 4 yes-questions | IN | keywords §2 |
| 7 | AI filter; AIO on ~21% of keywords / ~58% of questions | IN / MISSING | filter IN; stat → benchmarks |
| 8 | Top 3 results, skip outliers, content-gap shared keywords = subtopic checklist | IN | competitors-authority §3 70/30 |
| 9 | Short descriptive slug; keyword in title; internal links | IN | O4, content §2 |
| 10 | BLUF / atomic / entity-rich; refresh slipped pages first | IN | ai-search §2-3, keywords §6 |
| 11 | Created links barely help; bought links violate policy; earned links via value exchange | IN | competitors-authority §5 rejected tactics |
| 12 | First outreach email starts a conversation rather than asking for the link (for relationship prospects) | MISSING | → competitors-authority §5 outreach (one clause) |
| 13 | Outdated-statistic play | IN | competitors-authority §5 |
| 14 | Unlinked brand mentions count | IN | B6 (benchmark → benchmarks block) |
| 15 | Leftover staging noindex; run check_indexable.py after every deploy | IN / MISSING | noindex IN migrations-logs §1; "after every deploy" → report §6 check-in calendar |
| 16 | Scheduled site crawls weekly/monthly (e.g. free Ahrefs Webmaster Tools) | MISSING | → report §6 check-in calendar ("Scheduled crawl: monthly") |
| 17 | check_indexable.py checks GPTBot/ClaudeBot | REJECTED | older script; seo-master version checks search bots only and handles WAF/5xx robots correctly |
| 18 | keyword_score.py | IN | identical |

## ~/.claude/skills/seo-playbook (SKILL.md + references/{claude-code-scaling,link-building,onpage-checklist,outdated-myths,reporting,technical-checklist}.md)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Baseline before changing anything; fix crawl/index first | IN | keywords §6, SKILL.md order |
| 2 | Ideation list incl. wildcard `cleaning _ services`, customer vocabulary, Keyword Planner 12-month / All locations | IN | keywords §1 |
| 3 | Root + modifiers (best, buy, price, cheapest, near me, for sale, professional) + location | IN | keywords §1 item 2 modifiers (list slightly shorter; same method) |
| 4 | Adjacent up-funnel topics the same audience searches before buying (plumber → "signs you need a new water heater") | MISSING | → keywords §1 ideation |
| 5 | LLM "30 questions someone asks before buying <category>" as seeds only | MISSING | merged with aeo #18 seed prompt |
| 6 | Sweet spot demand/fit/intent/difficulty; KD ≤30, prefer single digits; Trends 12 mo + 5 yr; drop competitor brands, job-seeker, no conversion path | IN | keywords §2 |
| 7 | Pruning: relevance → word-overlap dedupe → 1 primary (max 2) by volume ÷ difficulty; singular/plural separately | IN | keywords §4 |
| 8 | Keep a sheet URL \| primary keyword \| title and flag duplicate primaries before publishing | MISSING | → keywords §4 (pre-publish cannibalisation guard) |
| 9 | AI-satisfiable keywords only if they feed a cluster or you can go far deeper | IN | keywords §2-3 |
| 10 | Money pages first; cluster bottom-up; finish before next; page 2-3 refresh beats new | IN | keywords §6 |
| 11 | TOFU giants only with a designed path: free asset → email capture → nurture → signup | MISSING | → keywords §6 (one line) |
| 12 | Research top 3-5, skip Reddit/forums/giants as format benchmarks; record avg words, H2 count, image count, table stakes, gaps | IN / MISSING | 70/30 IN; "skip UGC/giant outliers; record H2 + image counts" → content §1 brief |
| 13 | FAQ 4-8 PAA questions | IN | A4 (3-5; same method) |
| 14 | >96% of pages get zero Google traffic (Ahrefs) → aim far better than what ranks | MISSING | benchmarks block (directional) |
| 15 | Human adds: first-hand, opinions (overrated/underrated/wrong), original data, sourced expert quotes, numbers, voice; first 50 words must hook | IN | content §1-3 |
| 16 | Content-optimiser term lists (Surfer/NeuronWriter) for topic/entity coverage | IN | content §1 brief "secondary keywords and entities" |
| 17 | Lighthouse 90-100 on all four categories as a target | REJECTED | lab scores are diagnostics, not pass/fail (technical-seo §2) |
| 18 | Head-script "SEO on autopilot" tools (Seona, OTTO) are helpers not strategy | MISSING | → technical-seo T11 note: JS-injected titles/meta/schema from head-script tools are invisible to non-JS AI crawlers; verify raw HTML |
| 19 | Vet any link vendor by a client's traffic graph across the engagement | MISSING | → competitors-authority §5 |
| 20 | Request indexing in the GSC UI is capped at roughly 10/day per property (unpublished) | MISSING | → measure §3 URL Inspection (UI cap vs API quota) |
| 21 | Publish at a steady human cadence; never dump hundreds of pages | IN | keywords §6 ramp |
| 22 | Phase 7 AI search items | IN | ai-search, measure §4 |
| S1 | scaling: service keywords sorted by CPC = money keywords | MISSING | → keywords §2 (CPC as a commercial-value signal, not difficulty) |
| S2 | scaling: voice files (voice, opinions, stats, stories) from the owner's real writing/transcripts | MISSING | → content §1 self-interview |
| S3 | scaling: one shared template; avg of top 3 (skip Reddit); 2-4 images; 2-3 external links | IN / MISSING | template IN; "2-3 external links to T1-T3 sources" → content §2 evidence (hint) |
| S4 | scaling: zipper service × city, unique local content, tens not thousands | IN | keywords §6.5, verticals §4 |
| S5 | scaling: test landing-page variants with ads first | REJECTED | CRO, not search |
| S6 | scaling: publishing ramp 1,1,2,3,4 on days 1/2/3/5/8 | IN | keywords §6 |
| L1 | links: months 1-2 foundational, 10-15 pages before outreach, month 3+ quality | IN | competitors-authority §5 new sites |
| L2 | links: month 3+ includes niche edits and link exchanges "sparingly" | REJECTED | rejected tactics (competitors-authority §5) |
| L3 | links: journalist queries ~1 hit per 100 pitches | MISSING | → competitors-authority §5 journalist platforms (set expectations) |
| L4 | links: broken-link building, linkable tool assets, competitor backlinks newest first | IN | competitors-authority §5 |
| L5 | links: guest-post prospect search `"<niche>" "write for us"` | MISSING | → competitors-authority §5 |
| L6 | links: guest-post craft: short pitch, follow their length rules, 1 contextual link to a relevant deep page, real-name bio | MISSING | → competitors-authority §5 |
| L7 | links: paid placements only with rel="sponsored" | IN | B4, T24 |
| L8 | links: vet by real organic traffic, relevance, indexed, editorial standards; DA/DR only to filter | IN | competitors-authority §5 Desk/Shelves/Basement |
| L9 | links: tracking sheet Platform \| Live URL \| Target page \| Anchor \| Date \| Status; keep removed rows | MISSING | → competitors-authority §5 |
| L10 | links: low-value list (bulk submission, classifieds, bookmarking, article dirs, Web 2.0, PDF submission, quotas) | IN | competitors-authority §5 rejected, SKILL.md myths |
| O1 | onpage: title <60 chars hint; money-page pattern `[CTA] + [keyword] \| [Brand]`; educational "what you get" | IN | O1 + title patterns |
| O2 | onpage: exactly one H1 | REJECTED | multiple H1s fine (O3) |
| O3 | onpage: keyword in first 100 words; long-tail may be split across a sentence | IN | content §2 six spots |
| O4 | onpage: ≤2-3 links per short paragraph; never raw URLs as anchor text | MISSING | → technical-seo O6 (hint) |
| O5 | onpage: never the same alt text on every image | MISSING | → technical-seo O5 |
| O6 | onpage: add a video or original visual where the SERP shows them | MISSING | → content §2 |
| O7 | onpage: URL categorised, stop words dropped, 301 on change | IN | O4 |
| M1 | myths: W3C validation not a ranking factor; dwell time/bounce not confirmed direct factors; PageRank still used internally; "submit to hundreds of search engines"; anonymous sock-puppet Q&A accounts; copying competitor schema incl. ratings | MISSING | → SKILL.md "Myths to correct" list (several not listed) |
| M2 | myths: density, meta keywords, LSI, FAQ/HowTo, priority/changefreq, robots≠noindex, 302, AMP, FID, DA/DR, 100 links, OG 1200×630, press wires | IN | SKILL.md guardrails, technical-seo |
| R1 | reporting: audit separate from progress reports; KPI order; early signals; monthly structure; workbook tabs | IN | report §6 |
| T1 | technical: HTML sitemap page for large sites (users) | MISSING | → technical-seo T8 note (info) |
| T2 | technical: disallow candidates, sitemap rules, 3 clicks, silo structure | IN | technical-seo §1, keywords §5 |
| T3 | technical: images <~100 KB, minify, defer/async, caching, CDN, hosting order | IN | technical-seo §2 fix order |
| T4 | technical: "page loads <3 s", Lighthouse ≥90 all four | REJECTED | not CWV; lab only |
| T5 | technical: 302 for maintenance/rebuild; redirect to a topically relevant page | IN | T5, T22 |

## ~/.claude/skills/rank-in-48-hours (SKILL.md, scripts/pick_keywords.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | "48 hours" is a focus device, not a promise | IN | SKILL.md no guarantees |
| 2 | Skip head terms; buying modifiers; seeds + Include Any word; low KD; then SERP DR near yours (29 vs 13/24/37 ok; all 80s skip) | IN | keywords §2 winnability, pick_keywords.py (identical) |
| 3 | Check which pages AI cites for the keyword before writing | IN | content §1 / measure §4 |
| 4 | Where to rank: own site if ranking pages are weaker; LinkedIn article (company page, reshared) if AIO cites one; YouTube if ranking video is weak; ideally all three with video embedded | IN / MISSING | 3-channel distribution IN content §2; "pick the channel by what is already cited/ranking and how weak it is" → content §2 distribution |
| 5 | Page components: ~5 takeaways, comparison table, named author + headshot → LinkedIn, FAQ 5-8, information gain | IN | ai-search §2, C3, content §3 |
| 6 | CTA congruency (comparison → call/audit; informational → lead magnet) | IN | content §2 CTA |
| 7 | ~5 CTA placements | REJECTED | CRO; conflicts content §1 one-CTA skeleton (as aeo-complete #23) |
| 8 | Track: indexed → GSC Query filter; daily incognito + VPN at a target city incl. AIO; from day 3 compare with ranking pages and add what's missing | MISSING | → content §2 Track (fast check; merged with aeo-complete #34) |
| 9 | Take more shots; keep improving live pages instead of 50 weak ones | IN | keywords §6 "quality sets the pace" |

## ~/.claude/skills/author-authority-builder/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Presence score X/6 (page, credentials, schema, sameAs, byline link, cross-web consistency) | IN | C3 |
| 2 | Thin credentials → surface real first-hand work (projects, clients), never inflate titles | IN | C3 "never invent", content house rules |
| 3 | Author page: positioning line, specific verifiable credentials ("audited 400+ sites" > "seasoned expert"), first-hand work, topics covered **with links to their best pieces**, links to profiles = sameAs | IN / MISSING | mostly IN C3; "author page links to the author's best pieces" → C3 |
| 4 | Person schema fields, ProfilePage, Article author @id, three bios | IN | technical-seo §4 Person JSON-LD |
| 5 | Byline → author page not tag archive; one job title everywhere; per-profile headline edits | IN | C3 |
| 6 | Ghostwritten content needs genuine review by the named author; agency: client's expert as named reviewer | IN | technical-seo §4 |
| 7 | No real human author → name a real involved person or build organisational authority; fake personas are a spam pattern | MISSING | → technical-seo §4 Person bullets |
| 8 | Solo founder: about page and author page can be one page | MISSING | → technical-seo §4 (one clause) |
| 9 | Pseudonymous niches (finance, security): a consistent pseudonymous entity with real work beats a fake "real" persona | MISSING | → technical-seo §4 (one clause) |
| 10 | Author left: keep their pages live with work attributed; deleting authors deletes earned trust | MISSING | → technical-seo §4 (one clause) |

## ~/.claude/skills/calculator-page-builder/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 10-section calculator page order (answer above tool … next step) | IN | content §4 calculator page |
| 2 | No email/phone gate before the result | IN | content §4 |
| 3 | Result explained in words: meaning, likely range, what moves it, which service fits | IN | content §4 item 3 |
| 4 | Missing rates: use a common published figure, cite it, flag it; never invent a rate, source or credential | IN | content house rules [VERIFY] |
| 5 | Method, assumptions, sources and last-checked date in HTML, not only in the script; verify via view-source | IN | content §4 item 5 |
| 6 | Schema: BreadcrumbList only, no FAQ/HowTo | IN | technical-seo §5 |
| 7 | Single self-contained file; test 5 real cases; WordPress unfiltered_html | IN | content §4 |
| 8 | Site builders: paste only `<style>` + body content; set title/meta in the builder's SEO settings because the builder's `<head>` replaces the file's | MISSING | → content §4 calculator (one line) |
| 9 | Accessible labels with units, input validation, focus states | MISSING | → content §4 calculator (accessibility basics) |
| 10 | Link the calculator from popular pages + nav; request indexing | IN | technical-seo §3 growth plan, measure §3 |
| 11 | Title "[Calculator] \| Free [Niche] Calculator \| [Brand]" | IN | O1 patterns |
| 12 | Niche idea bank | REJECTED | examples, not rules; keyword demand decides (keywords §2 action modifiers) |

## ~/.claude/skills/cannibalization-detector/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Needs query + page in one table (Looker / Search Analytics for Sheets / API); query-only data → stop | IN | measure §1 |
| 2 | Candidate: 2+ pages ≥10 impressions; ignore if one page ≥90% | IN | measure §2 |
| 3 | TRUE / SECONDARY DRAG / HARMLESS / NEAR-DUPLICATE thresholds | IN | measure §2 |
| 4 | One fix: CONSOLIDATE / CANONICAL / DIFFERENTIATE / DEMOTE INTERNAL LINKS; keeper criteria; re-check 4-8 weeks | IN | measure §2 |
| 5 | Order the list by combined impressions, not query count | IN | gsc_tools.py cannibal sorts by impressions |
| 6 | Branded queries pulling home + product page: usually harmless, flag separately | MISSING | → measure §2 cannibalisation (one clause) |
| 7 | `?page=` / `?sort=` variants are a canonical/parameter issue, not cannibalisation | IN | gsc_tools.py cannibal skips `[?&](page\|sort)=` (prose in measure §2 could say so) |
| 8 | 3+ competing pages: one keeper, consolidate or differentiate the rest | IN | measure §2 "exactly one fix", keeper |
| 9 | Large export: work the top 2,000 queries by impressions | MISSING | → measure §2 (merge with T-tier 2,000-row rule) |
| 10 | No position column → flag by impressions, true-vs-harmless call weaker | IN | report §3 evidence labels |

## ~/.claude/skills/competitor-backlink-scanner/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Normalise columns, report missing; dedupe to one row per domain | IN | competitors-authority §5 step 1 |
| 2 | Drop-reason list with counts | IN | competitors-authority §5 step 2 |
| 3 | Qualify on the linking page ladder (traffic+kw → page score → title-phrase search → unqualified) | IN | competitors-authority §5 step 3 |
| 4 | One angle per prospect; broken/out-of-date claims only when verified, else "to confirm" | IN | competitors-authority §5 step 4 |
| 5 | Contact path with source URL; never guess emails | IN | competitors-authority §5 step 5 |
| 6 | One outreach draft per angle (not per prospect) with [variables] | MISSING | → competitors-authority §5 outreach (one clause) |
| 7 | Flag direct competitors' paid placements rather than silently dropping | IN | competitors-authority §5 "sponsored placements (flag them)" |
| 8 | Edge: every row survives → export probably pre-filtered; nothing survives → market winnable with ordinary editorial links | MISSING | → competitors-authority §5 (one line) |
| 9 | Can't fetch backlinks without an export; search path finds resource pages/listicles only | IN | competitors-authority §1 "not measured" |
| 10 | Drafts only, never send, no mass blasts | IN | SKILL.md conduct |

## ~/.claude/skills/competitor-gap-check/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Tie every conclusion to a named target search | IN | competitors-authority §3 |
| 2 | Fetch mode vs paste-only mode; never score unseen pages | IN | SKILL.md "Read or stop" |
| 3 | Five dimensions: topic coverage (with page-count source), content quality, structure, trust /5, web presence (`brand -site:domain` or "not checked") | IN | competitors-authority §3-4, C4, B6 |
| 4 | Backlinks/DA not visible from content → "links not compared" | IN | competitors-authority §3 |
| 5 | If on-page evidence doesn't explain the gap, say it may be links/reputation you couldn't see | IN | report §4 "What this audit did not check" |
| 6 | 3 biggest gaps with what they do / what you do citing specifics; "What you do better"; bottom line | IN | competitors-authority §3 lagging diagnostics |
| 7 | 60-day catch-up plan by gap | IN | report §4 30-60-90 roadmap |

## ~/.claude/skills/content-brief-draft/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Brief: intent, H1/H2/H3 skeleton from ranking pages (or say "general patterns, not a live check"), word range, 3-5 related topics | IN | content §1, keywords §5 brief |
| 2 | 3-5 `[EXPERTISE GAP: question]` markers per draft; never invent stats, prices, stories, quotes, results, credentials | IN / MISSING | markers + never-invent IN content house rules; "aim for 3-5 gaps per draft" → content §1 |
| 3 | 5-8 self-interview questions mapped to sections | IN | content §1 item 4 |
| 4 | Owner can record themselves answering and paste the transcript | MISSING | → content §1 self-interview (merged with seo-playbook S2 voice files) |
| 5 | Information-gain checklist: add at least 2 unique elements | IN | content §3 |
| 6 | No "in today's digital landscape" filler | IN | content §2 / seo-playbook |

## ~/.claude/skills/content-decay-detector/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Two equal periods, same period a year ago or ≥6 months back; GSC Compare tab | IN | measure §1-2 |
| 2 | GSC keeps 16 months, and only from when the property was added: check both periods have data | IN / MISSING | 16 months IN; "collection starts when the property is added" → measure §1 |
| 3 | 1,000-row cap: URL in one export only = unknown; report matched-URL count | IN / MISSING | cap IN; "report how many URLs matched" → measure §2 (one clause) |
| 4 | Flag ≥25% click drop on pages with ≥20 prior clicks; state the floor | IN | measure §2 (20% warning band) |
| 5 | Diagnoses freshness / displacement / intent shift (hypothesis) / demand / seasonal | IN | measure §2 |
| 6 | One treatment; never prune first; delete only with no queries, links or merge option | IN | measure §2 |
| 7 | Rank by recoverable clicks, weighted to treatable diagnoses | IN | measure §2 |
| 8 | Top-3 refresh briefs (stale sections, competitor coverage, unique addition, exact lost queries) | IN | measure §2 + content §3 |
| 9 | Site <6 months old: no decay possible, rank by underperformance instead | MISSING | → measure §2 decay (one clause) |
| 10 | Brand-query decay = brand demand/reputation issue, flag separately | MISSING | → measure §2 decay (one clause) |
| 11 | Even site-wide drop → update/technical; redesign/URL change → unmeasurable | IN | measure §2 |
| 12 | 13 May 2025-27 Apr 2026 logging error; &num=100 mid-Sep 2025; judge on clicks | IN | measure §1 |

## ~/.claude/skills/data-pr-outreach/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Angles: comparisons, counterintuitive, extremes, seasonal/YoY | IN | competitors-authority §6 |
| 2 | Every number from supplied data with calculation + n + date range; "Needs more data"; never generalise customers to a population | IN | competitors-authority §6 |
| 3 | If the user only described the data: no numbers, give angles as questions to test plus the exact data cuts to pull | MISSING | → competitors-authority §6 (one clause) |
| 4 | Study package (headline, summary, why readers care, quotable title, methodology); aggregated de-identified one-pager; check right to publish | IN | competitors-authority §6 |
| 5 | 3 publication tiers; pitches <150 words, data point in first 2 sentences, offer full dataset; follow-up <50 words | IN | competitors-authority §5-6 |
| 6 | Never invent journalist names, emails or articles | IN | SKILL.md never invent |

## ~/.claude/skills/decision-content-builder/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Formats: A vs B, alternatives, best X for Y, how-to-choose framework | IN | content §4 decision page |
| 2 | 4-7 criteria assessable for every option; drop flattering-only criteria | IN | content §4 |
| 3 | Matrix verdict + evidence; competitor facts checked on their page (URL + date) or [VERIFY] | IN | content §4 |
| 4 | Segmented verdict with a real segment pointing at a competitor; losses as plain as wins | IN | ai-search §3, content §4 |
| 5 | BLUF in first 100 words naming brand → table → options → verdict → FAQ 3-5 | IN | content §4 |
| 6 | No Review/AggregateRating on comparison scores; FAQ rich results gone (7 May 2026) | IN | technical-seo §5 |
| 7 | Refuse programmatic A-vs-B farms; no "we tested 47 tools" | IN | content house rules |
| 8 | Owner can't name one loss → push once, then flag the credibility risk in the output | MISSING | → content §4 decision page (one clause) |
| 9 | "We have no competitors" → compare against status quo / manual / adjacent category | MISSING | → content §4 decision page |
| 10 | Competitor is a giant → frame "when [giant] is wrong for you" (support, price, specialisation) | MISSING | → content §4 decision page |
| 11 | Loses on most criteria → narrow to the winning niche; 10+ options → shortlist 3-5 | IN | content §4 |
| 12 | Regulated industries: compliance review, factual verdict language | MISSING | → content §4 decision page (one clause) |

## ~/.claude/skills/gbp-analytics-connector/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Link needs GA Editor/Admin + GBP Owner/Manager; Admin → Product links | IN | measure §3 |
| 2 | 6-month retention → log monthly; multi-profile data summed | IN | measure §3 |
| 3 | GBP metrics can't be used in explorations/comparisons/filters; GA subproperties unsupported | MISSING | → measure §3 GBP ↔ GA4 (one clause) |
| 4 | Action mix: each metric as a share of interactions shows what the profile is for | MISSING | → verticals §4 local-actions flags |
| 5 | Flags: any metric −20%, calls down while web clicks up, directions down after address edit, bookings 0 | IN | verticals §4 |
| 6 | Cross-check GBP website clicks vs GA sessions on home/location pages, matching UTM-tagged sessions when the link is tagged | MISSING | → verticals §4 (UTM link IN; reconciliation step missing) |
| 7 | Irrelevant metrics (Menus for a plumber) show zero in GA; normal | MISSING | → measure §3 (one clause) |
| 8 | "Profiles with fresh photos get more direction requests" | REJECTED | unsourced |
| 9 | Address edits reflect after a delay; don't diagnose gaps within days | IN | verticals §4 "directions down after an address edit" (timing nuance trivial) |

## ~/.claude/skills/google-review-handler/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 11 policy checks with Google's Maps-policy headings; single strongest category; High/Medium/Low confidence | IN | verticals §4 negative review triage |
| 2 | Report via the review's Report option or the Reviews Management Tool (status + one appeal) | IN | verticals §4 |
| 3 | Personal-info ground excludes public-facing professionals under their own name and known executives | MISSING | → verticals §4 triage (one clause) |
| 4 | Reviewer-name oddity (handle, initials, brand) is a supporting flag only, never a violation alone | MISSING | → verticals §4 triage |
| 5 | Never offer a refund/discount/gift conditional on removing or changing a review | IN | verticals §4 "no incentives" |
| 6 | Public reply ≤3 sentences, no accusations; regulated fields never confirm client status; compliance sign-off | IN | verticals §4 |
| 7 | Separate "no record of this customer" reply template (thank, can't match name/experience, invite contact) | MISSING | → verticals §4 triage (template) |
| 8 | Defamation = separate legal removal route, get legal advice, don't call it defamatory in the policy request | IN | verticals §4 |
| 9 | Star-only and honest negatives rarely removed → go straight to reply | IN | verticals §4 |

## ~/.claude/skills/gsc-quick-start/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Domain property (DNS) covers all protocol/subdomain versions; URL-prefix can verify via GA/GTM or HTML tag; data appears after ~2-3 days | MISSING | → keywords §6 foundation (prefer a Domain property) |
| 2 | Weekly 10-minute check: Queries (high impressions/low clicks, new queries), Pages (drops via Compare), Countries (traffic from markets you don't serve = wrong audience) | MISSING | → measure §3 (weekly owner check) |
| 3 | Export capped at 1,000 rows; "total keywords" means rows in the export; own average vs GSC average | IN | measure §1 |
| 4 | AIO/AI Mode inside Performance; Generative AI report impressions only | IN | ai-search §5 |
| 5 | Striking distance 4-15, HIGH/MEDIUM relative scoring, 16-20 watchlist; don't pad when <5 | IN | measure §2-3 |
| 6 | Don't quote industry CTR curves; use the site's own CTR column | IN | measure §2 target_ctr = own median |
| 7 | Actions: titles for high-impression/low-click, answer the query more fully, 3-5 internal links, update slipping pages, new page for impressions with no dedicated page | IN | measure §2, technical-seo §3 |

## ~/.claude/skills/information-gain/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Judge against the top 5 for the target query, or say "general knowledge, not a live check"; no query → ask | IN | content §3, page-quality calibrate |
| 2 | CONSENSUS / PARTIAL / ORIGINAL; consensus % as an estimate | IN | content §3 |
| 3 | Gap types: experience, original data, contrarian view, process detail, fresh synthesis | IN | content §3 six steps |
| 4 | Every gap → a shippable instruction naming the section and data | IN | content §3 "quoting the line"; report rules |
| 5 | Consensus content kept for completeness goes lower; original first third (44% of citations from first 30%, 1.2M answers) | IN | content §3 first third (directional) |
| 6 | Listicle/roundup gain = real testing or a ranking criterion nobody else uses | MISSING | → content §4 listicle (one clause) |
| 7 | Pure AI draft → fix is interviewing the owner, not rewording | IN | content §1 self-interview |
| 8 | Patent / leak framing | REJECTED as mechanism | patent/leak ≠ ranking proof (the source says so too); baseline cites Google's helpful-content questions instead |

## ~/.claude/skills/information-gain-finder/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Afternoon test | IN | content §3 |
| 2 | Six steps PASS/PARTIAL/MISSING with quoted line; never quote a line not in the draft | IN | content §3 |
| 3 | YMYL: step 4 mandatory, position must not contradict clinical/regulatory evidence | IN | content §3 "mandatory for YMYL" |
| 4 | Walkthrough one question at a time, business-specific question ("how many hot water systems did you replace last year…") | IN | content §1 self-interview |
| 5 | Idea-only input: skip the grade, run the walkthrough | MISSING | → content §3 (one clause) |
| 6 | Product/category page: step 6 is often a size finder or compatibility checker built from the business's own returns/sales data | MISSING | → content §3 step 6 / verticals §3 |
| 7 | Output: upgraded plan with original material in first third + STILL TO GET list | IN | content §3 |
| 8 | Placeholders "[your number here]", never invented | IN | content house rules |

## ~/.claude/skills/information-gain-stats-researcher/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Narrow to 3-5 specific data questions (+ region, recency) before searching | MISSING | → content §3 stats research |
| 2 | Source priority journals → government → industry PDFs → decks; `filetype:pdf` | IN | content §3 |
| 3 | Skip stats in 3+ roundups; RARE / SEMI-RARE / COMMON | IN | content §3 |
| 4 | Verify at primary or drop; never launder via a blog | IN | content §3, §6 |
| 5 | Paywalled: keep only if the figure is visible in the public abstract/summary, and say it's paywalled | MISSING | → content §6 fact-check (refines "paywall → UNVERIFIED") |
| 6 | Lesser-known journal: say so so the user can judge | MISSING | → content §3 (one clause) |
| 7 | Output a "skipped as recycled" list of the stats everyone else cites | MISSING | → content §3 (one clause) |
| 8 | Dry question → adjacent data or make-your-own survey/internal data | IN | content §3 "a number only you have" |
| 9 | Fast-moving topics >12 months risky; YMYL institutional only; rounding flagged, no denominator reframing | IN | content §3 |
| 10 | User's own documents are RARE by default; confirm right to cite | MISSING | → content §3 (one clause) |
| 11 | GEO paper "up to 40%" | IN | ai-search §3 (cites paper, ~30-40%) |

## ~/.claude/skills/internal-linking/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Dated baseline (export range; target clicks/impressions/position) before links go in | IN | technical-seo §3 re-check +14/+28; report §6 |
| 2 | ≤5 targets: money pages (ask, never guess) + pages at ~5-20 / high impressions low clicks | IN | technical-seo §3 step 1 |
| 3 | Donors: related pages with clicks; skip tag/author/archive/search/pagination/filter/cart/account; body links only count | IN | technical-seo §3 step 2 |
| 4 | No crawl → `site:domain "phrase"` donors, labelled a sample | IN | technical-seo §3 step 4 |
| 5 | 3-5 links per target from different donors; target must not redirect/error/noindex/canonicalise away | IN | technical-seo §3 step 3 |
| 6 | Anchor varies across donors; never the same exact keyword everywhere | IN | O6, B3 |
| 7 | Screaming Frog All Inlinks: count only rows with Type = Hyperlink (it also lists images, canonicals etc.) | MISSING | → migrations-logs §2 crawl exports |
| 8 | Orphans: allow URL variants (slash, redirect, canonical) before calling a page orphaned; capped/blocked crawl → "possible orphan" | MISSING | → technical-seo T14 (one clause) |
| 9 | Internal nofollow and non-`<a href>` "links" (buttons, JS click handlers) aren't reliably followed | MISSING | → technical-seo O6 |
| 10 | Large ecommerce: plan at category level; flag template links (breadcrumbs, related categories, menu) separately as dev tickets | MISSING | → technical-seo §3 growth plan (one line) |
| 11 | Brand-new target with no impressions: link it anyway and measure indexing, not clicks | MISSING | → technical-seo §3 growth plan |
| 12 | Multilingual: link within the same language/market version | MISSING | → technical-seo §3 growth plan (or T16) |
| 13 | Links recently removed and clicks dropped → restore them first, same pages same wording | MISSING | → technical-seo §3 growth plan |
| 14 | Freeze other changes to targets during the 14/28-day check; compare vs equal pre-period (and last year if seasonal); confirm donor recrawl via URL Inspection | IN / MISSING | URL Inspection IN report §6; "freeze other changes on targets" → technical-seo §3 step 6 |
| 15 | Money pages in main nav or one click from it; depth >3 flagged | IN | T14 |

## ~/.claude/skills/internal-linking-optimizer/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Ignore nav/header/footer for equity analysis; body links are the currency | IN | technical-seo §3 |
| 2 | Cluster health: dense inside, deliberate between | IN | keywords §5 linking rules |
| 3 | Seven problems (orphans, starved money pages, missing hub↔spoke, one-way clusters, generic anchors, exact-match pileups, redirected/broken targets) | IN | T14, T21, O6, keywords §5 |
| 4 | 75/25 descriptive-vs-variant anchor ratio | REJECTED | Google publishes no anchor ratio (B3 heuristic note); baseline rule "one anchor phrase → one page" |
| 5 | Mine anchors from GSC queries the target page already earns impressions for | MISSING | → technical-seo §3 growth plan step 3 |
| 6 | Cap at 20 placements; state sampled vs full graph | IN | technical-seo §3 step 6 |
| 7 | JS-injected links invisible to fetches and most crawlers | IN | T11 (raw HTML) |

## ~/.claude/skills/keyword-clustering/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | One keyword ≠ one page; cluster by shared intent / SERP overlap | IN | keywords §3-4 |
| 2 | Cluster spanning 3 intents = 3 clusters | IN | keywords §3 |
| 3 | Primary + supporting keywords, intent stage, target page, priority; flag existing cannibalisation → 301 | IN | keywords §4, measure §2 |
| 4 | Order by volume vs current coverage | IN | keywords §4 |

## ~/.claude/skills/listicle-builder/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Format-fit check: does the SERP want a list; single process → guide format | IN | content §4 listicle step 1 |
| 2 | List type sets order (steps sequential, tips/tools by impact, mistakes by cost); cut items without evidence; strongest first | IN | content §4 |
| 3 | Descriptive H2, self-contained micro-summary first line, evidence, action | IN | content §4 |
| 4 | Intro answers in 2 sentences; ToC >7 items; close with "do this first"; FAQ 3-5 | IN | content §4 |
| 5 | ItemList carousels only for courses/movies/recipes/restaurants (+ EEA/Türkiye/South Africa betas); FAQ/HowTo no rich result | IN | technical-seo §5 |
| 6 | 2-4 internal links from item bodies to deeper pages | IN | technical-seo §3 |
| 7 | Refuse scaled list farms; buying comparisons → decision page rules | IN | content house rules, §4 |
| 8 | 25+ item lists: group into sections; it now competes as a directory and needs maintenance (dead entries kill trust) | MISSING | → content §4 listicle (one clause) |
| 9 | Year in the title only when the content reflects that year; no "ultimate" on a thin list | IN | page-quality Low trigger (exaggerated title); ai-search §3 honest freshness |
| 10 | Refresh every 6-12 months; re-date only on real change | IN | content §4 listicle step 8 |

## ~/.claude/skills/new-site-seo-plan (SKILL.md, scripts/onpage_check.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Competition over volume (KD 8 / 700 beats KD 67 / 1.8k) | IN | keywords §2 keyword mix |
| 2 | Finish ~90-95% of keyword research before building the site structure | MISSING | → keywords §5 topical map (one clause: map first, then build) |
| 3 | One page per topic; a page can rank for ~1,000+ variants | IN | keywords §4 |
| 4 | Semantic coverage, outline from top 3-4, optimiser term list | IN | content §1, competitors-authority §3 |
| 5 | AI-written content quality bar (semantic, structured, better than top results, native language, active voice) | IN | content §2 gate |
| 6 | Per-page: keyword in title, H2, image alt; ≥1 video; ≥1 external + internal link as hard requirements | REJECTED (as required) | seo-master onpage_check.py makes H2/alt/video/external notes, not fails (alt only if the image shows it; video only if SERP shows it) |
| 7 | Internal links: every page linked from ≥1 other page | IN | T14, O6 |
| 8 | Hosting speed "under 3 s"; SSL; mobile; sitemap; minimal redirects; fix 404s; robots; canonicals | IN / REJECTED | IN technical-seo §1-2; "<3 s load" rejected (not a CWV) |
| 9 | Months 1-2 foundational links incl. Web 2.0, forum and profile links; month 3 niche edits and link exchanges | REJECTED | rejected tactics (competitors-authority §5) |
| 10 | Competitor backlinks one-per-domain, newest first | IN | competitors-authority §5 fast variant |
| 11 | scripts/onpage_check.py | IN | older copy (baseline relaxed 4 checks) |

## ~/.claude/skills/rank-tracker/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | GSC position is the honest rank source; can't see live SERPs or competitors' positions | IN | measure §2, SKILL.md "Read or stop" |
| 2 | Equal periods (7 or 28 days), flag >1-2 day difference; Compare export usable | IN | measure §1 |
| 3 | BIG WIN / WIN / FLAT / SLIP / BIG SLIP / NEW / LOST | IN | measure §2 |
| 4 | Rank movers by current impressions; never list a low-impression mover above a high-impression one | MISSING | → measure §2 rank tracking |
| 5 | Report user's priority keywords first, including flat ones | MISSING | → measure §2 rank tracking |
| 6 | Position down + impressions up = widened visibility artefact; impressions collapsed at stable position = demand/SERP layout | IN | measure §2 |
| 7 | NEW queries at position 40+ are discovery noise unless impressions are real | MISSING | → measure §2 rank tracking (one clause) |
| 8 | Watchlist positions 8-20 by impressions | IN | measure §2 striking (4-15 + 16-20 watchlist) |
| 9 | Same method on Bing WMT query data | IN | measure §3 |

## ~/.claude/skills/review-engine/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Ladder: inventory → rank asks → 4 ask types → reviews page → AI check | IN | verticals §4 reviews ladder |
| 2 | Inventory: count, rating, recency, last-90-days count; mark reviews that name a specific service | IN | verticals §4 |
| 3 | Inventory brand mentions with no review attached and ask those people | MISSING | → verticals §4 ladder step 1 |
| 4 | Empty profiles on directories/marketplaces/associations that already rank are gaps | IN | competitors-authority §3 "review platforms where competitors have profiles" |
| 5 | Google reviews: ask every eligible customer (or an unbiased selection), never selectively; the ranked list only decides who gets a personal nudge first | IN | verticals §4 (no gating / no asking only happy customers) |
| 6 | Ask timing: at the client's happiest moment (not invoice time), naming the specific thing that went well | MISSING | → verticals §4 ladder (ask types) |
| 7 | Case-study ask states time cost and confirms the number; video ask states duration, questions, editor, where it's published; interview ask yields three rungs | MISSING | → verticals §4 ladder (ask types, one line each) |
| 8 | /reviews page so the result for "<brand> reviews" is yours, not a competitor's comparison page or a directory | MISSING | → verticals §4 ladder (purpose of the reviews page) |
| 9 | Self-serving review markup → no stars; LocalBusiness review markup only for sites reviewing other businesses | IN | technical-seo §5 review snippets |
| 10 | Quote verbatim incl. typos; first name + date | IN | verticals §4 proof blocks |
| 11 | <5 reviews → no reviews page yet | IN | verticals §4 |
| 12 | Check a third-party platform's terms before republishing its reviews on your site | MISSING | → verticals §4 proof blocks |
| 13 | Mostly negative reviews → stop the ladder; fix the underlying problem and responses | IN | verticals §4 ("unanswered recent negatives come first") |
| 14 | Regulated professions' testimonial rules | IN | verticals §4 (Ahpra s133) |

## ~/.claude/skills/review-proof-sorter (SKILL.md, README.md, INSTALL.md, scripts/review_proof_sorter.py, assets/*.csv)
INSTALL.md / README.md: install instructions, OFF-TOPIC.
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Only 4-5★ as proof, whole sentences verbatim incl. typos, first name + last initial, "Google review", month/year; 3-5 per service page near the CTA; <3 = thin | IN | verticals §4 proof blocks |
| 2 | Ahpra s133: registered health businesses use only non-clinical reviews (booking, parking, front desk, wait) | IN | verticals §4 (named; the non-clinical carve-out is a detail) |
| 3 | No self-serving Review/AggregateRating for own reviews | IN | technical-seo §5 |
| 4 | Sort keywords in customers' words per service; avoid general-praise keywords ("sales" hits "no sales pitch") | MISSING | → verticals §4 proof blocks (method line) |
| 5 | General praise with no job in it → homepage/About, not a service page | MISSING | → verticals §4 proof blocks |
| 6 | Quotes naming a suburb also go on that location page | MISSING | → verticals §4 proof blocks (feeds the unique local detail rule) |
| 7 | Phrases customers repeat for a job → use in that page's headings/copy where true | MISSING | → verticals §4 proof blocks |
| 8 | Link each proof block to the Google Business Profile so quotes can be checked; no reviewer surnames, photos or profile links | MISSING | → verticals §4 proof blocks |
| 9 | Several branches: keep which profile each review came from | MISSING | → verticals §4 (one clause) |
| 10 | Script: stdlib keyword first pass by service + place, whole-sentence quote picker, customer n-grams, sorted-reviews.csv + proof-blocks.md; then a human/LLM fixes the sort by meaning | MISSING (script) | worth adding as scripts/review_proof.py (needs a --selftest; currently has none) |

## ~/.claude/skills/review-sentiment-optimizer/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Simulated AI description from reviews, labelled a simulation, vs positioning: aligned/partial/different | IN | ai-search §4 review sentiment |
| 2 | Unanswered recent negatives first, ranked by visibility and recency | IN | ai-search §4 |
| 3 | <~10 reviews → acquisition before analysis | IN | verticals §4 |
| 4 | 6-12 month sentiment trajectory (no dates → can't read it) | MISSING | → ai-search §4 review sentiment (one clause) |
| 5 | Split complaint themes into operational fixes vs positioning mismatches (customers expecting something never promised = messaging problem) | MISSING | → ai-search §4 review sentiment |
| 6 | Objections in reviews → FAQ entries or product-page paragraphs; customer phrases the site lacks → map to pages | MISSING | → ai-search §4 review sentiment (merged with review-proof-sorter #7) |
| 7 | Ask at the right moment (post-delivery / post-result) with a low-friction link; reply to every review | MISSING | merged with review-engine #6 / ai-friendly #9 |
| 8 | Multi-location: sentiment per location (one bad branch skews the brand story) | MISSING | → ai-search §4 review sentiment (one clause) |
| 9 | Review-bomb cluster: flag, report to the platform, exclude from the honest read and say so | MISSING | → verticals §4 negative triage |
| 10 | No fake/incentivised/gated reviews; self-serving schema is spam | IN | SKILL.md, technical-seo §5 |

## ~/.claude/skills/search-intent-mapper/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Intent from modifiers; SERP is ground truth; ambiguous → "unverified" | IN | keywords §3 |
| 2 | AI-answer vs click query per cluster | IN | keywords §3 |
| 3 | One cluster = one page; mismatched page type = top fix | IN | keywords §3, C1 |
| 4 | Without fetch, judge page type from URL pattern (/blog/, /products/) and say so | MISSING | → keywords §3 (one clause) |
| 5 | Order: mismatches → uncovered clusters by size → covered-and-correct (leave alone) | IN | keywords §3 "top fix" + report §2 |
| 6 | Huge export: cluster top queries by impressions, say sampled | IN | merged with cannibalisation #9 |
| 7 | All-branded keyword set → defend the brand SERP (site, profiles, reviews own it); unbranded needs a new set | MISSING | → keywords §3 (one clause) |
| 8 | All-informational set → rank clusters by closeness to money terms | MISSING | → keywords §3 funnel coverage (one clause) |
| 9 | Near-me/suburb queries transactional even without buy words | IN | keywords §3 table |
| 10 | Other brands' navigational queries aren't opportunities | IN | keywords §2 durability (drop competitor brands) |

## ~/.claude/skills/striking-distance-finder/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Query + page on one row (Sheets add-on, Looker, API tools, or per-page Queries export) | IN | measure §1 |
| 2 | Drop rows with position >100 or impressions <5 | IN | gsc_tools.py striking filter |
| 3 | Lift formula, position weights, target_ctr = own non-branded median at 1-3 (20+ rows) else 11% / 7% placeholders; current ≥ target → 0 | IN | measure §2, gsc_tools.py |
| 4 | No clicks column → estimate CTR from a position curve (pos 4 ≈ 6% … 11-15 ≈ 1.5%) | REJECTED | invented CTR curve; baseline uses the site's own CTR and says "never quote industry CTR averages" (measure §2) |
| 5 | Sum by page, top 10, four actions (title, meta, on-page H2, internal link); 5+ queries = cluster | IN | measure §2 |
| 6 | Internal link with exact-match anchor | REJECTED | conflicts with O6/B3 (vary anchors, one phrase → one page, no exact-match on every link) |
| 7 | Query already in the title → change order/prominence, don't add it again | MISSING | → technical-seo title rewrites (one clause) |
| 8 | Mostly branded striking queries → different fix (Knowledge Panel, entity, sameAs) | MISSING | → measure §2 striking (one clause) |
| 9 | Striking queries with no page matched → ask which page should own each | MISSING | → measure §2 striking (one clause) |
| 10 | >5,000 rows → top 2,000 by impressions | IN | technical-seo data tier A (2,000 rows) |
| 11 | Titles can move CTR within ~2 weeks of recrawl; Google may rewrite: check the live SERP | IN | report §6 check-in calendar, O1 |

## ~/.claude/skills/title-tag-optimizer/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Find high-impression, low-CTR pages vs the site's own CTR at similar positions | IN / MISSING | high-imp/low-CTR IN measure §2-3; "compare with own CTR at the same position band" → technical-seo title rewrites |
| 2 | Fallback thresholds <5% at 1-3, <3% at 4-10 | REJECTED | unsourced CTR benchmarks (baseline: use own data) |
| 3 | Filter brand queries out before exporting Pages; else say brand effects weren't assessed | IN | measure §1 hygiene |
| 4 | AIO/SERP features can depress CTR; name as cause only if seen live, else "unverified" | IN | measure §2 intent-shift hypothesis |
| 5 | Read current title/H1/first 100 words; never guess the current title | IN | SKILL.md "Read or stop" |
| 6 | 3-5 options, 5 patterns, proof only from the user else `[review count]`, upside maths on real impressions | IN | technical-seo title rewrites |
| 7 | Keep the query the page already ranks for; consistent with H1; no ALL CAPS; brand last; location for local | IN | O1, verticals homepage title, Merchant Center no-caps rule |
| 8 | CMS paths to edit titles (Yoast/Rank Math, Shopify, Squarespace) | REJECTED | platform UI trivia, not a rule |
