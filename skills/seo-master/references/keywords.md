# Keyword Research, Intent, Topical Maps and New-Site Plans

**Rules:**
- GSC impressions are **never** search volume. Label them "GSC impressions (date range)". With no keyword tool, write "no data" for volume.
- Keyword Planner without ad spend gives bucketed ranges, and its "competition" column measures advertisers, not organic difficulty.
- Volume tools disagree by 20-50% on the same keyword. Report a range or name the tool, never a precise-looking single number.
- Google Trends shows relative interest (0-100), not search volume.
- CPC / top-of-page bid is a commercial-value signal (useful for Business potential), not a difficulty signal.

## 1. Ideation (cheapest first)

1. GSC queries, if the site has any. **Backlog priority:** impressions + low rank > impressions with no dedicated page > estimated demand.
2. Incognito autocomplete, People Also Ask (including nested PAA) and "People also search for". Wildcards like `cleaning _ services`.
   - Modifiers: for, vs, how to, cost, pricing, best, review, alternative, free, tools, examples, template, mistakes, checklist, for beginners, plus the current year (from the system date).
   - Expand each seed to 30-50 variants. Over 50 → narrow the seed; under 5 → broaden it. Drop navigational terms before clustering.
3. **Customer words:** Reddit and forum phrasing; sales-call, support and review transcripts (what customers care about, fear, doubt and ask before buying). Use their phrasing ("my team keeps missing client emails"), not jargon ("workflow inefficiency"). In surveys, a theme named by 30%+ of respondents is high priority. Mark questions the keyword tools miss.
4. **Customer-search map** (30-50 likely searches) across seven buckets: pre-purchase (cost, "do I need"), comparison, problem ("why is my X not working", "signs you need X"), location, trust ("how to choose a X", "are X worth it"), each service, niche questions. For buyer prompts, group about 20 queries into competitor / problem / fit buckets and give the top 5 in each 5 sub-questions.
5. **Adjacent up-funnel topics** the same buyer searches first (plumber → "signs you need a new water heater").
6. Competitor sitemaps and navigation.
7. The business's own offer list. **Every service or product sold is a core keyword.**
8. **Local patterns:** service + city / neighbourhood / ZIP, near me, open now, best, cost (`verticals.md` §4).
9. **Other markets:** research natively per market and language with local tools (Keyword Planner set to that country, Baidu, Naver, Yandex Wordstat). Never translate a keyword list. Localise currency, units and phrasing (e.g. India: English or Hinglish for commercial terms, the local language for many informational ones).
10. **Off-site openings:** where reddit.com ranks top 5 or a YouTube video ranks top 3 for a topic, answer in the thread or make the video too.
11. An LLM, for seed ideas only and never without validation. Prompt: "10 seed keywords of 1-2 words + 5+ modifiers; seeds and modifiers share no words", or "30 questions someone asks before buying <category>".
12. Keyword Planner (12-month range; "All locations" for city keywords) or Ahrefs/Semrush for volume and KD.

**Audit-mode budget:** with no keyword tool, cap the pass at 8-12 web searches (3-4 commercial, 3-4 problem/question, 2-3 brand/comparison) and say it was sampled.

## 2. Validate each keyword

| Test | Rule |
|---|---|
| Demand | 100+/month as a rough floor; lower is fine for B2B and high-ticket |
| Traffic potential (TP) | The traffic of the current #1 page, not raw volume. Watch clicks per search |
| Business potential (BP) 0-3 | 3 = product solves it directly ("buy used golf clubs"), 2 = helps ("best golf clubs"), 1 = loosely related ("what is a handicap"), 0 = none ("happy gilmore review"). **Drop at 0** |
| Meaning | The same term can mean different things by market or language ("OPC" = industrial protocol or one-person company). Read the SERP per market and add modifiers that carry your meaning |
| Intent match | Can you produce the dominant content type, format and angle on page 1? If not, drop it |
| Difficulty (yes-count 0-4) | Against the top pages: do you have (1) comparable quality links, (2) similar authority, (3) as much topical focus, (4) something better to offer? |
| Winnability | New site: KD ≤ 30 and 100-1,000 searches (`pick_keywords.py` defaults to the stricter KD 20), with some ranking pages at a DR near yours. Established site: KD 30-50 and 1,000-10,000. Skip a SERP that is all DR 80+, all news, or all government. A page ranking "by accident" (thin, off-topic) is a good sign |
| SERP features | Record which features show (AI Overview, featured snippet, PAA, video, images, local pack, discussions) and which you can realistically win |
| AI filter | "Can an AI answer fully satisfy this query?" Yes → it's a mention target, not a click target; discount TP. Default ×0.65 is a parameter, and recent data suggests a bigger loss: Pew (Jul 2025) found clicks on 8% of visits with an AI summary vs 15% without; Ahrefs (Dec 2025) found position-1 CTR about 58% lower with an AI Overview (directional). Action modifiers (`calculator, checker, generator, converter, estimator, template, finder, planner, booking, near me, buy, price`) still earn clicks |
| Durability | Google Trends at 12 months and 5 years. Drop competitor brands, job-seeker queries and anything with no conversion path |

**Scripts:**
- `keyword_score.py keywords.csv`, with columns `keyword,volume,traffic_potential,business_potential,intent_match,difficulty_yes,ai_satisfies`. Score = TP × BP × (1 + difficulty_yes) / 4, with the AI discount applied.
- `pick_keywords.py export.csv --my-dr 29 [--max-kd 20] [--dr-margin 10]` finds winnable buying-intent long-tail keywords in an Ahrefs export.

**Ahrefs recipes for AI-answer keywords** (Keywords Explorer filters):
- Questions preset + SERP feature "AI Overview" + 4+ words.
- Informational + AI Overview, exclude branded and local terms, then keep the ones with a buying angle.
- Featured snippet + AI Overview + PAA together (these features often co-occur).
- A competitor's organic keywords where they appear in the AI Overview, KD ≤ 30, position 1-20.
- Tools: the Transactional filter plus action modifiers.

**Keyword mix:** 1-2 hard head terms per folder plus many low-KD terms. On a new site, KD 8 / 700 searches beats KD 67 / 1.8k. Pick by goal (clicks → buying intent and tools; mentions → AI-answer questions with a CTA), then hold the plan for months.

## 3. Intent

| Intent | Modifiers | Page type |
|---|---|---|
| Informational | what, how, why, guide, examples | Guide, glossary, how-to |
| Commercial | best, top, review, vs, alternative, pricing | Comparison, listicle, alternatives, pricing |
| Transactional | buy, price, cost, near me, hire, book, quote, local suburb terms | Product, service, booking, location |
| Navigational | brand, login | Homepage, login |

- The live SERP is ground truth. Label ambiguous calls "unverified". Without a fetch, judge the ranking page type from URL patterns (`/blog/`, `/products/`) and say so.
- **Classify a SERP's page type** in this priority: tool > local > comparison > product > landing > service > hybrid > blog.
- **SERP signals:**
  - The snippet format sets the answer format (list, table, paragraph).
  - No ads usually means low commercial intent; ad copy themes reveal buyer barriers (price, trust, time).
  - "X alternatives" = dissatisfaction; "X vs Y" = decision; "X reviews" = trust-seeking.
  - Implicit-local terms (dentist, plumber) trigger a local pack with no place name: optimise for the bare service term too.
- **SERP feature → action:**

  | Feature on page 1 | Action |
  |---|---|
  | Local pack | Local landing page + GBP, reviews and citations together |
  | PAA | Answer blocks under question headings |
  | Videos | A video with transcript and VideoObject |
  | Directories dominate | Claim and complete those profiles |
  | Comparison pages | Build a comparison page (`content.md` §4) |
  | Ads | Confirms commercial intent |

- **One cluster = one page.** A cluster spanning 3 intents is really 3 clusters.
- A page type that fights the intent is the top fix: it can't be optimised into the right type.
- Tag each cluster as an **AI-answer query** (definitions, how-tos, comparisons: build an answer-first page to win the citation) or a **click query** (local, transactional, tools, current data: build it to convert).
- **Funnel coverage:** TOFU / MOFU / BOFU (+ retention). Flag empty stages; MOFU is the usual gap.
- **Edge cases:** 2,000+ queries → take the top by impressions and say it was sampled. An all-branded set → defend the brand SERP (site, profiles, reviews) and build a separate unbranded set. An all-informational set → rank clusters by closeness to money terms.

**Keyword-to-action map** (the deliverable): `keyword | cluster | intent | volume (source) | current rank + URL | competitor URL | SERP features | page type | action | CTA | confidence`. Each keyword gets exactly one action:

| Class | Action |
|---|---|
| Existing winner (pos 1-3) | Defend: CTR and conversion. Don't rebuild a winning page |
| Fastest win (pos 4-20) | Improve the existing page (`measure.md` §2 striking distance) |
| Missing money page | New service/product page |
| Competitor-owned | Decision page or a better resource |
| Topical builder | Supporting article linking to the core page |
| AEO opportunity | Answer-first section or page |
| Local map intent | GBP action + local page |
| Brand defense | Brand SERP work |
| Low value | Ignore |

**Order of work:** intent mismatches first, then uncovered clusters by size. Leave clusters that are covered and correct.

## 4. Clustering

**SERP overlap** (shared top-10 URLs between two keywords):

| Shared URLs | Decision |
|---|---|
| 7-10 | Must be one page |
| 4-6 | Same cluster. One page only when volume, intent and SERP features also match (hint) |
| 2-3 | Separate pages, heavily interlinked |
| 0-1 | Must be separate |

- **Count cleanly:** organic URLs only (ignore ads, snippets, PAA, knowledge panels). Normalise URLs (protocol, trailing slash, tracking parameters). Drop ubiquitous domains (Wikipedia, Reddit, the 5 most common domains in the set) before scoring.
- Web-search SERPs vary by session: fetch each twice and use the most common set.
- **Cost control:** pre-group by intent and compare pairs only inside groups, then cross-check boundary keywords (40 keywords: 780 pairs → about 180).
- **Tie-breaks (3-6 shared):** shared domains, same intent, volume ratio. A 10×+ volume gap → the smaller term can earn its own page. When in doubt: same cluster, separate pages.
- Different SERP features (local pack vs featured snippet) mean different content types, even with moderate overlap.
- Never cluster a raw GSC query dump: filter it first, or thousands of variants collapse into one mega-cluster.

**Quality gates:**
- 80%+ of seeds should land in a cluster. Otherwise lower the overlap threshold or expand the seeds.
- Over 50% single-keyword clusters → the threshold is too strict; re-run lower.
- Two pillars with 60%+ token overlap and the same intent → cannibalisation warning before anything is written.

**Own page or merge** (needs keyword-tool volume):
- 100+/month: own page.
- 10-99: own page only if 2+ of the top-5 competitors have a *dedicated* page (the slug contains it and the page is mainly about it). Otherwise merge it in as an H2.
- Under 10: merge.
- Override: a service you sell always gets its own page.

**Depth:** high importance → its own page; secondary → a paragraph; tangential → a sentence. Exception: an adjacent topic central to the entity can get its own page (cap 1-2).

**One primary keyword per page,** two at most. Dedupe by word overlap and check singular and plural separately. Keep a sheet of `URL | title | primary keyword` and flag duplicate primaries before publishing.

## 5. Topical map

Finish about 90-95% of the research before building site structure.

1. **Central entity:** `[service/product] + [location/modifier]`. Test: it should read like a Knowledge Panel title.
2. **Source context:** business type, market/jurisdiction, unique angle, customer language, and a 2-sentence Knowledge-Panel-style description. The persona is a **real** author or reviewer with checkable credentials. Map client situations to services and topics (`persona | situation | services | topics`).
3. **Attributes from six sources:**
   - The top-5 results. An attribute found on 3 of the 5 is **mandatory**.
   - PAA, including nested PAA.
   - Wikipedia headings and "See also".
   - Autocomplete a-z.
   - The offer list.
   - Relevant laws and standards.
   - If a source can't be seen, say so. Never invent PAA questions. Tag each question's source: live PAA / autocomplete or forum / inferred.
   - Record each as `attribute | source | intent | notes`.
4. **Classify** each page as Core (commercial/transactional) or Outer/AOR (informational). Never recommend pages for things the business doesn't sell; flag assumptions.
5. **Query expansion per attribute** (what / how / vs / why / cost / is-it-worth / what-happens-if):
   - Competitors have dedicated pages → make a page.
   - Competitors cover it as an H2 → make an H2.
   - Nobody covers it → make an H2 (information gain).
6. **Hub and spoke:** 2-5 clusters per pillar, 2-4 spokes per cluster.
   - The pillar is the broadest keyword with the most SERP overlap with the rest.
   - A hub is a real page (its own answer, overview and table), never just a list of links. Build it before the spokes, and link it to every spoke from the relevant section.
   - Most content can live under one folder such as `/blog`; give a hub its own folder only for layered pillars. Google learns structure mainly from links, not URL folders.
7. **Linking rules:**
   - Outer → Core: mandatory, 1-2 links in body copy.
   - Home → Core: mandatory.
   - Outer ↔ Outer and Core → Outer: encouraged.
   - Test every link: "Would this reader want that page?"
8. **Sitewide entity presence:** each page carries one intro mention, one mention near the CTA and one link to its core page.
9. **Cluster QA** (score each 0-2; no total if a part is unreviewed): hub, subtopics, supporting pages, internal links (3+ per page, 0 orphans, every spoke linked to the pillar), proof and external links. Plus no cannibalisation.
10. Review the map quarterly and whenever spokes are added. Ideas like "avalanche theory" or "historical user data" are working theories, not documented Google mechanisms.

**Output:** an ASCII tree plus a URL map (`page | URL | parent | nav location | priority`), a coverage line ("covers X of Y topics"), and a 4-week order (week 1 highest impact, week 2 next, weeks 3-4 supporting). When auditing an existing site with fewer than 5 pages found, ask whether more exist; never guess what a vague page covers.

**Brief for each page:** intent (2-3 sentences), H1/H2/H3 skeleton taken from the live top results, a word range as a guide, 3-5 related topics, internal links in and out, and what only this business can show (`content.md` §1).

## 6. New-site SEO plan

1. **Baseline before any change:** GSC clicks, positions, conversions, indexed pages, CWV, and an AI-visibility snapshot (or "no data yet").
2. **Foundation (week 0):**
   - Homepage, one page per core service/product, a real About with named people, contact, legal pages.
   - GSC (prefer a Domain property via DNS: it covers every protocol and subdomain; data starts after about 2-3 days), Bing Webmaster Tools, GA4 with the AI channel.
   - Conversion tracking as GA4 key events: quote forms, calls, WhatsApp clicks, email clicks, demo requests.
   - Fix broken core pages now.
3. **Money pages first.** Then one topic cluster at a time, built bottom-up (money ← commercial ← educational) and finished before starting the next. Go after big TOFU terms only with a designed path: free asset → email capture → nurture → signup.
4. **Pace:** quality sets the pace, not a calendar. Google has no drip-feed requirement. As an example only, a 12-week program might run about 30 informational pages (weeks 1-6), 40 MOFU pages (weeks 7-10) and 20 core rewrites plus new BOFU pages (weeks 11-12).
5. **Service × city pages:** tens, not thousands, each with distinct local content (`verticals.md` §4). Review the set at 30+ pages and justify each one at 50+. No doorway templates.
6. **Expectations:** 3-6 months to reach ranking potential. Updating page-2/3 pages beats writing new ones. Impressions rise before clicks.
7. **First 30 days:**
   - Week 1: GSC + BWT + GA4, 10-15 target keywords with the intent test, the money-page list, GBP if local. Audit the top 20 queries and their AI answers.
   - Week 2: ship money page #1. List 50-100 opportunities (KD < 30, AI-Overview-triggering questions).
   - Week 3: first cluster; reformat 3-5 pages answer-first and publish 2-3 new ones.
   - Week 4: promote (about 15 min/day), AI check, early GSC signals, gap list, outreach targets, first experiment (`measure.md` §4).

## 7. Pages at scale (programmatic) gate

Google's spam policy treats pages made at scale mainly to rank, with little value, as scaled content abuse, however they are produced. Pass every step before building, or don't build.

1. **Standalone value test:** would this page be worth publishing if no sibling page existed?
2. **Walk away** when the data is hard to get or keep current, every result is a household brand, or only thin rewrites of one source are possible.
3. **Data:**
   - Defensibility, best first: proprietary > product-derived > user-generated > licensed > public.
   - Every source has a URL and a checked date. Imports are reproducible. Unknown stays unknown. Never use a competitor as a source. Money and health numbers change only through a reviewed change. Refresh as often as the source changes.
   - Each record needs enough unique attributes. Records with more than 80% field overlap are duplicate pages: merge them.
4. **Template:**
   - No mad-libs (city or product swaps). A block renders only when the data supports it.
   - Use the smallest page type that fully answers (tool → landing page → guide).
   - A URL whose data can't make it useful is never built. Fix problems in the template or the data, never page by page; a thin page gets better data, a merge, or no page.
   - Uniqueness (hint): words unique to the page ÷ total words, compared with every other page in the set (nav/footer excluded, template text included). Review under 40%; stop under 30%.
5. **Pattern fit:**

   | Usually safe (with real data) | Risky |
   |---|---|
   | Integrations with real setup docs, templates and tools, glossary with examples, data-driven pages (stats, prices, specs), profiles and directories with unique fields | City swaps, "best X for [industry]" with no data, "[competitor] alternative" with no real comparison, machine-translated copies |

6. **Platform must:** hold next year's item count, refresh data without a full rebuild, server-render, branch on data, set noindex/canonical per page, and query related items for internal links. Use a subfolder rather than a subdomain: Google ranks neither higher, but a subfolder shares internal links and the sitemap with less work.
7. **Rollout:**
   - Launch the 20-50 strongest pages first and confirm they index and rank.
   - Then batches of about 50-100, watching indexing for 2-4 weeks before the next. Never 500+ at once.
   - Before each batch, a second person reviews a 5-10% sample, including the pages with the most, least and strangest data.
   - Where a hand-written page overlaps a programmatic one, the hand-written page wins the canonical.
   - Before launch, confirm the 100 most important URLs (hubs, data-rich, most-linked) are built, self-canonical and in the sitemap.
   - Monthly: indexed count vs intended count, per sitemap.
