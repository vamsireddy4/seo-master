# Keyword Research, Intent, Topical Maps and New-Site Plans

**Rules:**
- GSC impressions are **never** search volume. Label them "GSC impressions (date range)". With no keyword tool, write "no data" for volume.
- Keyword Planner without ad spend gives bucketed ranges, and its "competition" column measures advertisers, not organic difficulty.

## 1. Ideation (cheapest first)

1. GSC queries, if the site has any.
2. Incognito autocomplete, People Also Ask (including nested PAA) and "People also search for". Wildcards like `cleaning _ services` and modifiers `for / vs / how / cost / best`.
3. Reddit and forum phrasing; sales-call and support transcripts (what customers care about, fear, doubt and ask before buying).
4. Competitor sitemaps and navigation.
5. The business's own offer list. **Every service or product sold is a core keyword.**
6. An LLM, for seed ideas only and never without validation.
7. Keyword Planner (12-month range; "All locations" for city keywords) or Ahrefs/Semrush for volume and KD.

## 2. Validate each keyword

| Test | Rule |
|---|---|
| Demand | 100+/month as a rough floor; lower is fine for B2B and high-ticket |
| Traffic potential (TP) | The traffic of the current #1 page, not raw volume. Watch clicks per search |
| Business potential (BP) 0-3 | 3 = product solves it directly ("buy used golf clubs"), 2 = helps ("best golf clubs"), 1 = loosely related ("what is a handicap"), 0 = none ("happy gilmore review"). **Drop at 0** |
| Intent match | Can you produce the dominant content type, format and angle on page 1? If not, drop it |
| Difficulty (yes-count 0-4) | Against the top pages: do you have (1) comparable quality links, (2) similar authority, (3) as much topical focus, (4) something better to offer? |
| Winnability | New site: KD ≤ 30 (`pick_keywords.py` defaults to the stricter 20) and some ranking pages with DR near yours. Skip a SERP that is all DR 80+, all news, or all government. A page ranking "by accident" (thin, off-topic) is a good sign |
| AI filter | "Can an AI answer fully satisfy this query?" Yes → it's a mention target, not a click target; discount TP (×0.65 by default, a parameter, since sources disagree on AIO click loss). Action modifiers (`calculator, checker, generator, converter, estimator, template, finder, planner, booking, near me, buy, price`) still earn clicks |
| Durability | Google Trends at 12 months and 5 years. Drop competitor brands, job-seeker queries and anything with no conversion path |

**Scripts:**
- `keyword_score.py keywords.csv`, with columns `keyword,volume,traffic_potential,business_potential,intent_match,difficulty_yes,ai_satisfies`. Score = TP × BP × (1 + difficulty_yes) / 4, with the AI discount applied.
- `pick_keywords.py export.csv --my-dr 29 [--max-kd 20] [--dr-margin 10]` finds winnable buying-intent long-tail keywords in an Ahrefs export.

**Keyword mix:** 1-2 hard head terms per folder plus many low-KD terms. On a new site, KD 8 / 700 searches beats KD 67 / 1.8k.

## 3. Intent

| Intent | Modifiers | Page type |
|---|---|---|
| Informational | what, how, why, guide, examples | Guide, glossary, how-to |
| Commercial | best, top, review, vs, alternative, pricing | Comparison, listicle, alternatives, pricing |
| Transactional | buy, price, cost, near me, hire, book, quote, local suburb terms | Product, service, booking, location |
| Navigational | brand, login | Homepage, login |

- The live SERP is ground truth. Label ambiguous calls "unverified".
- **One cluster = one page.** A cluster spanning 3 intents is really 3 clusters.
- A page type that fights the intent is the top fix: it can't be optimised into the right type.
- Tag each cluster as an **AI-answer query** (definitions, how-tos, comparisons: build an answer-first page to win the citation) or a **click query** (local, transactional, tools, current data: build it to convert).
- **Funnel coverage:** TOFU / MOFU / BOFU (+ retention). Flag empty stages; MOFU is the usual gap.

## 4. Clustering

**SERP overlap** (shared top-10 URLs between two keywords):

| Shared URLs | Decision |
|---|---|
| 7-10 | Must be one page |
| 4-6 | Should be one page |
| 2-3 | Separate pages, heavily interlinked |
| 0-1 | Must be separate |

**Own page or merge** (needs keyword-tool volume):
- 100+/month: own page.
- 10-99: own page only if 2+ of the top-5 competitors have a *dedicated* page (the slug contains it and the page is mainly about it). Otherwise merge it in as an H2.
- Under 10: merge.
- Override: a service you sell always gets its own page.

**Depth:** high importance → its own page; secondary → a paragraph; tangential → a sentence.

**One primary keyword per page,** two at most. Dedupe by word overlap and check singular and plural separately.

## 5. Topical map

1. **Central entity:** `[service/product] + [location/modifier]`. Test: it should read like a Knowledge Panel title.
2. **Source context:** business type, market/jurisdiction, unique angle, customer language, and a 2-sentence Knowledge-Panel-style description. The persona is a **real** author or reviewer with checkable credentials.
3. **Attributes from six sources:**
   - The top-5 results. An attribute found on 3 of the 5 is **mandatory**.
   - PAA, including nested PAA.
   - Wikipedia headings and "See also".
   - Autocomplete a-z.
   - The offer list.
   - Relevant laws and standards.
   - If a source can't be seen, say so. Never invent PAA questions.
   - Record each as `attribute | source | intent | notes`.
4. **Classify** each page as Core (commercial/transactional) or Outer/AOR (informational).
5. **Query expansion per attribute** (what / how / vs / why / cost / is-it-worth / what-happens-if):
   - Competitors have dedicated pages → make a page.
   - Competitors cover it as an H2 → make an H2.
   - Nobody covers it → make an H2 (information gain).
6. **Hub and spoke:** 2-5 clusters per pillar, 2-4 spokes per cluster.
7. **Linking rules:**
   - Outer → Core: mandatory, 1-2 links in body copy.
   - Home → Core: mandatory.
   - Outer ↔ Outer and Core → Outer: encouraged.
   - Test every link: "Would this reader want that page?"
8. **Sitewide entity presence:** each page carries one intro mention, one mention near the CTA and one link to its core page.
9. Review the map quarterly. Ideas like "avalanche theory" or "historical user data" are working theories, not documented Google mechanisms.

**Brief for each page:** intent (2-3 sentences), H1/H2/H3 skeleton taken from the live top results, a word range as a guide, 3-5 related topics, internal links in and out, and what only this business can show.

## 6. New-site SEO plan

1. **Baseline before any change:** GSC clicks, positions, conversions, indexed pages, CWV, and an AI-visibility snapshot (or "no data yet").
2. **Foundation (week 0):** homepage, one page per core service/product, a real About with named people, contact, legal pages, GSC + Bing Webmaster Tools + GA4 (with the AI channel). Fix broken core pages now.
3. **Money pages first.** Then one topic cluster at a time, built bottom-up (money ← commercial ← educational) and finished before starting the next.
4. **Publishing ramp:**
   - First week: 1, 1, 2, 3, 4 posts on days 1/2/3/5/8, then steady.
   - A 12-week program might run about 30 informational pages (weeks 1-6), 40 MOFU pages (weeks 7-10) and 20 core rewrites plus new BOFU pages (weeks 11-12).
   - Quality sets the pace, not the calendar.
5. **Service × city pages:** tens, not thousands, each with distinct local content (`verticals.md` §4). No doorway templates.
6. **Expectations:** 3-6 months to reach ranking potential. Updating page-2/3 pages beats writing new ones. Impressions rise before clicks.
7. **AEO 30-day starter:**
   - Week 1: audit the top 20 queries and AI answers.
   - Week 2: list 50-100 opportunities (KD < 30, AIO-triggering questions).
   - Week 3: reformat 3-5 pages answer-first and publish 2-3 new ones.
   - Week 4: gap list, outreach targets, first experiment (`measure.md` §4).
