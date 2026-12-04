# Pillar 3: Backlinks & Authority, Phase 3 Competitor Intelligence, Digital PR

## 1. Authority checks

Backlink numbers need a data source: Ahrefs, Semrush, Moz, Majestic, DataForSEO, Bing Webmaster Tools "Inbound links", or the GSC "Links" report. **No data source means the counts are "not measured".** Never estimate referring domains or DR from a crawl. Google does not use DA/DR; they are third-party proxies.
- **Free domain-level option:** the Common Crawl web graph gives in-degree, PageRank-style and harmonic-centrality ranks per domain. No anchors, no page level.
- Bing Webmaster Tools and GSC links work only for properties you own; never for a competitor.
- Never mix DR/DA from different providers in one audit.
- **Data gates:** an export older than 90 days → re-pull. Under 50 unique referring domains in a competitor export → truncated or a very new site; say so. Fewer than 5 domains linking to 2+ competitors → the competitors are badly chosen or the data is incomplete.
- **Evidence classes:** keep verified backlinks, mentions without a link, owned or affiliated properties, and unverified candidates in separate lists. Verify every search lead by fetching it (§5 Link verification): a link must point to the target host, and a mention must appear in the captured text.
- **Search-based discovery:** budget about 5 result pages per query, and record the query, date, locale and pages inspected.
- Leaked or patent material (NavBoost, siteAuthority) shows what Google can store, not confirmed weights. Never quote unpublished thresholds.

| ID | Check | Data needed | Severity |
|---|---|---|---|
| B1 | Referring domains vs the competitor median | backlink export | high |
| B2 | Quality mix: share of links from relevant, editorial, maintained pages | export | medium |
| B3 | Anchor text natural: branded and URL anchors dominate, no repeated exact-match money anchors (a heuristic; Google publishes no ratio) | export | medium |
| B4 | No link-scheme patterns: PBN footprints, sitewide footer links, paid links without `rel="sponsored"`, a sudden spike of low-quality links | export | high |
| B5 | Link trend (12 months), info only: Google documents no velocity signal and there is no safe links-per-month number. Act only on a B4 spike, or on 50%+ of links lost in a month (check Manual Actions and B11) | export | info |
| B6 | Unlinked brand mentions on trusted sites (search `"Brand" -site:domain`) | web search | medium |
| B7 | E-E-A-T off-site: reviews on independent platforms, press, awards, author mentions | web search | medium |
| B8 | Local only: GBP complete, NAP identical in meaning across citations, review count/recency vs the local pack (`verticals.md` §4) | GBP / web search | high for local |
| B9 | Reputation research (Quality Rater Guidelines §3.3: "required"). Search `[brand] -site:domain`, `[brand] reviews`, `[brand] scam`, `[brand] + [known issue]` and the CEO's name, then name and quote the sources and tag each top-10 result by sentiment, owned or not, and actionable or not. **AT RISK**: credible fraud reports, a pattern of the same detailed complaint, or no information at all for a site handling money, health or safety. **THIN**: little information on a small site (not a fail). Otherwise **PASS**. Displace negatives with owned profiles that rank for the brand (site, LinkedIn, Crunchbase, review platforms, YouTube), never by suppression | web search | high |
| B10 | Links are the bottleneck: page-level referring-domain gap between the target page and the 3-5 pages outranking it. Read as authority gap / content gap / low competition / foundation gap; only an authority gap justifies link work. A worse site outranking you usually means an authority gap | export or page-level data | medium |
| B11 | Lost-link reclamation: URLs with external backlinks that now 404 or chain (common after migrations) are 301'd to the closest live page; ask high-value linkers to update | export + crawl | medium |

Without an export, B6-B9 can still be checked with web searches; score B1-B5, B10 and B11 as `na`.

**Disavow and manual actions** (Google disavow docs):
- Disavow only for a manual action, or a large paid or spammy link pattern the site itself created. Never because a tool says "toxic": Google ignores random spam links.
- File: UTF-8 `.txt`, one `domain:example.com` or URL per line, `#` for comments.
- Manual action: remove or qualify (`rel="sponsored"` / `nofollow`) the links, document every attempt, disavow the rest, then file a reconsideration request.

## 2. Picking competitors (5-8)

1. Use the competitors the user names first.
2. Otherwise find them from evidence. For 5-10 of the site's money queries, list the domains ranking in the top 10 (web search) and the brands AI answers name, and count appearances. Keep the top 5-8 by appearance count. With an export, also run an "organic competitors" query (DataForSEO / Semrush) to catch unexpected ones.
3. Classify each one:
   - **Direct:** same service, same customer, same business model, overlapping market.
   - **Search competitor:** ranks for your queries but sells something else (publishers, directories, marketplaces). Benchmark it on content and SERP features, not business.
   - **Aspirational:** a category leader far above your size. Use it for patterns, not gap math. Keep at most 1-2 aspirational in the 5-8.
4. Never pad the list with mismatches. "Global" or "remote" does not prove market overlap, and neither does the site's language or domain suffix alone. State why each competitor was chosen. If fewer than 5 real overlaps exist, report what exists and say so.
5. **Fit heuristic** for borderline picks (review aid, not a score): services 40, customers 25, markets 15, business model 10, language 5, evidence 5.

## 3. Gap analysis

Tie every gap to a **named target search**. First ask "do you deserve to show up?": if the site is not genuinely among the best answers for that search, narrow the niche before chasing gaps.

### 3A. Strategy read (what each competitor is actually doing)

Do this before gap math, one short profile per competitor, only from pages you fetched. Each bullet needs an example URL. Anything inferred is labelled Estimated.
- **Page-type bet:** sitemap/nav page-type mix (money pages vs blog vs tools vs comparisons vs docs). Which type carries the rankings.
- **Intent bet:** money-query SERP vs informational coverage; which page type they point at each.
- **Internal-link bet:** hub pages that link out to the cluster, breadcrumb/category depth, same-anchor repetition.
- **Freshness bet:** `lastmod` spread, new vs updated ratio, decaying pages kept vs pruned.
- **AEO/GEO bet:** answer-first rate, question H2s, tables, stats with sources, quote-ready blocks.
- **Schema/entity bet:** schema types in raw HTML, Organization `sameAs` consistency, author pages.
- **Off-site bet:** only from exports or observed mentions. Never guess velocity or DR.
End each profile with one line: their strategy in one sentence, e.g. "Programmatic comparison pages + hub links, weak on sourcing."

**Observation limits:** not observed ≠ absent, and "no public pricing" ≠ free. A single scrape can't support "hasn't changed"; that needs dated snapshots or the Wayback Machine.

### Keyword and topic gap
- **With an export** (Ahrefs/Semrush "Content gap", DataForSEO `domain_intersection`): queries where 2+ competitors rank in the top 10 and the site is absent.
- **Without one:** map each competitor's sitemap or navigation into page types and topics (`curl -s comp.com/sitemap.xml`), then list topics they cover and the site doesn't. Label volume "not measured".
- When the site lists under 5 pages, ask whether more exist before analysing. Never guess what a vaguely named page covers. End with one summary line: "Site covers X of Y topics in this map."
- **70/30 outline gap:** collect the top-10 H2/H3s. Topics everyone covers are table stakes (~70%); topics only 1-2 cover, or none cover but matter, are the unique angle (~30%).
- **Question clusters:** People Also Ask, autocomplete, Reddit/Quora threads and competitor FAQ headings.
- **Gap types:** missing page, thin page, missing comparison (vs / alternatives / pricing), missing proof (case studies, data), wrong page type.
- **SERP-overlap grouping** (a hint): 7-10 shared top-10 URLs = one page; 4-6 = same cluster, one page only when volume, intent and SERP features also match; 2-3 = separate pages, heavily interlinked; 0-1 = separate.
- Re-run the gap quarterly, not monthly.

### Backlink and citation gap
- Domains linking to 2+ competitors but not the site, **qualified by the linking page, not the domain** (see §5).
- Roundups and "best X" lists that name competitors but not the site. Search: `<topic> title:best OR title:vs -<Brand>`. Close each one two ways: an own comparison page, and outreach to the already-cited publication for its next update.
- Review platforms and directories where competitors have profiles and the site doesn't.
- Sources that AI answers cite for category prompts (`measure.md` §4). Those are the pages to get mentioned on.
- **AI gap model:** Visibility, Narrative (AI describes you wrong), Topic, Format, Web mentions, Demand. Put each in one bucket:
  - **Fix:** own pages.
  - **Build:** new content or formats.
  - **Influence:** third-party mentions.
- **Test:** "if a model ignored our domain, would the web still shortlist us?" If not, the gap is web mentions. Never concentrate on one third-party surface (citation sources shift); the owned site is the hedge.

### Lagging diagnostics
For each competitor, answer three questions:
1. What do they do well that we should learn from (not copy)?
2. What do they do poorly that gives us an opening?
3. What is nobody doing (white space)?

Add **trust signals /5** for the target and each competitor (`technical-seo.md` C4), a "What you do better" list with evidence, and a "Bottom line: fix first" line. Always say "links not compared" when no backlink export was given. When the content evidence doesn't explain why a competitor ranks above the site, say the gap is likely links or reputation (B10).

**Strategic lens (directional).** Zyppy's 2026 study of 400+ sites found these factors correlate with winning sites (Spearman):

| Factor | Correlation |
|---|---|
| Offers a product or service | 0.391 |
| Visitors can complete a task on the site | 0.381 |
| Proprietary assets | 0.357 |
| Tight topical focus | 0.250 |
| Strong brand | 0.206 |

Ahrefs (2025, 75k brands) found branded web mentions correlate with AI Overview visibility at about 0.66 and YouTube mentions at about 0.74, stronger than backlinks [VERIFY]. Use all of these as matrix rows, never as score weights. They are correlations, not causes.

## 4. Competitor benchmark matrix (deliverable)

Fill every cell with an observed value and its source, or `not measured`. Mark the target's lagging cells. Use the same rubric, search budget, locale and date for the client and every competitor; uneven coverage makes the comparison inconclusive, so name no winner.

| Dimension | Target | Comp A | Comp B | Comp C… (one column each, 5-8 total) | Gap / lag |
|---|---|---|---|---|---|
| Ranking keywords (source) | | | | | |
| Referring domains (source) | | | | | |
| Content depth: pages per key topic, comparison pages, original data | | | | | |
| Technical: CWV field p75, raw-HTML content, schema types | | | | | |
| AEO: answer-first pages, question H2s, tables, FAQ | | | | | |
| GEO: AI bot access, sourced stats, entity/sameAs, review platforms | | | | | |
| Trust signals /5 | | | | | |
| AI citations (prompts cited / runs, per engine) | | | | | |

- Keep three layers visible: **Observed** (with source and date), **Inferred** (labelled, with confidence), **Implication** (phrased as a question).
- Cross-check competitor claims ("10,000 customers") against their traffic and backlink scale before repeating them.

Then list the lagging items by effort × impact:

| Lag | Impact (1-5) | Effort (1-5) | Quadrant |
|---|---|---|---|
| ... | | | Quick win (high impact, low effort) / Big bet / Fill-in / Skip |

**60-day catch-up plan** (when asked): weeks 1-2 gap 1, weeks 3-4 gap 2, weeks 5-6 gap 3, weeks 7-8 the rest plus off-site work.

### Competitor monitoring
- **Daily:** alert when a competitor enters the top 3, or displaces the site, on the top 10-20 head terms.
- **Weekly:** new competitor posts (RSS or blog index), new referring domains, SERP features held (featured snippets, AI Overviews, PAA, knowledge panel).
- **Per tracked competitor page:** title, meta description, meta robots (a new noindex = page being dropped), canonical, schema `@type`s, OG tags, hreflang count. `scripts/drift_check.py baseline|compare URL` snapshots these.

## 5. Backlink prospecting and outreach

Before any link work, ask: which page are we building authority for, and why would anyone reference it? No good reason → fix the page first.

From a competitor backlink export:
1. Normalise the columns and dedupe to one row per linking domain, keeping the strongest page.
2. Drop the unwinnable and count each reason in a "thrown away" table: directories, syndicated press releases, footer/sidebar/blogroll/bio links, scraped copies, the competitor's own properties, UGC, sponsored placements (flag them), wrong language or market.
3. **Qualify on the linking page, not the domain.** In order of preference: page traffic + keyword count, then a page-level score, then a search for the page's title phrase, otherwise "unqualified".
   - **Desk** = ranks and has readers: worth having.
   - **Shelves** = indexed, no readers: marginal.
   - **Basement** = no search presence: worthless, and paying for it breaks Google's spam policy.
   - A high-DR domain with a zero-traffic page is the most common trap.
   - **Vetting checklist:** the page ranks for its own distinctive phrases, is maintained (dates, author), has human readers, is relevant, has editorial standards, and the domain has real traffic.
4. Give exactly one angle per prospect, or drop it: broken target (verified), out of date (verified), resource-page fit, better data, missing alternative, expert reference.
5. Record the contact path with its public source URL. **Never guess emails.**
- **Fast variant:** a competitor's backlinks, one link per domain, sorted newest first.
- **Edge cases:** under 50 rows = few links to learn from; every row survives = the export was probably pre-filtered; nothing survives = the market is winnable with ordinary editorial links; only a domain and no export = use the search-results path.

**Outreach is drafted, never sent.** The output is a backlog, not a send queue; 3-5 personalised pitches a week per person is a realistic pace.
- One draft per angle (not per prospect), with `[variables]`.
- Link and listicle emails: under 120 words, one specific detail from their article, the finding in the first two sentences, one ask, an honest differentiator, and admit a real weakness. Offer something (data, access, samples). No stock openers ("I hope this email finds you well"). For relationship prospects, the first email starts a conversation rather than asking for the link.
- Journalist pitches: under 150 words. Follow-ups: under 50 words, at most two (e.g. day 3-4 and day 7-8), then stop.
- "Best X" inclusion asks: send a summary, who it's best for, pricing, a free account and screenshots. Never ask to be ranked first.

**Tactics**, roughly in this order of effort:
1. **Unlinked mentions** (B6): ask for the link.
2. **Partner, integration, customer, supplier and manufacturer pages** ("find a provider", "authorised retailer" listings).
3. **Reclaim the site's own lost links** (B11), and rerun after every migration.
4. **"Best X" lists** and **resource pages**: find with `"[topic]" inurl:resources`, `"useful links"`, `intitle:tools`, or GitHub `awesome-[topic]` lists. For curated lists, read the inclusion criteria; if a pull request is closed silently, ask for the criteria, never resubmit repeatedly.
5. **Broken-link building.**
6. **Outdated-statistic play:** find a stale stat cited by pages that link to a top result, publish a fresh number, and email those linkers.
7. **Guest and expert articles:** find with `"<niche>" "write for us"`. Short pitch, follow their length rules, one contextual link to a relevant deep page, a real-name bio. About two a quarter is plenty; large-scale guest posting with keyword-rich anchors is a link scheme (Google spam policy).
8. **Digital PR** (§6) and **journalist query platforms** (Source of Sources, Featured, Qwoted): 15 minutes a day; expect roughly 1 hit per 100 pitches (directional).

**Channel notes:**
- **Local links:** chamber of commerce, trade and industry associations, local press, sponsorships (a paid sponsorship link needs `rel="sponsored"`), "best of" lists.
- **Ecommerce:** pitch seasonal gift guides 3-4 months before the holiday.
- **Linkable assets:** calculators and checkers for low-KD "tool" keywords; a maintained statistics roundup (Foundation 2026, a single vendor study: stats roundups earned about 4× the backlinks their page share predicts, glossaries, tools and how-tos about 1.4×, directional); an owned score or index explained on a methodology page. Put the asset near the target page and link to the target from it. Score tool ideas 1-5 on search demand, buyer match, uniqueness, path to product, feasibility, maintenance, link potential and shareability: 25+ strong, 15-24 promising, under 15 reconsider.
- **Reddit:** post as yourself (name, company) with one genuinely useful answer. Pick 5-10 relevant subreddits, set free keyword alerts (e.g. F5Bot), build presence before mentioning the brand, and reply in threads already ranking top 5 for the topic. AI-cited Reddit posts are often over a year old, so it's a long game.
- **YouTube:** keyword in the title and first description lines, chapters, and the keyword said aloud. Upload corrected captions (product names right), restate the key points as bullets in the description, pin a comment with summary steps and links, publish a companion blog post, and add the channel to Organization `sameAs`. If the ranking video is weak (old, faceless, few views), make a better one.
- **Podcasts:** episode pages on Spotify, Apple and YouTube are durable mentions. Find shows on listennotes.com and pitch a host-audience angle in about 100 words.
- **Mention routine:** weekly, check AI answers for mentions, then sites citing rivals, relationships, expert content and top-10 targets; monthly, fix wrong facts about the brand.
- **New sites:**
  - Months 1-2: profiles and citations, for legitimacy rather than rank.
  - Publish 10-15 strong pages before serious outreach.
  - Month 3 onward: quality links. 8-12 new quality mentions per 90 days is a solid pace.
- **Vendors:** vet any link vendor by a client's traffic graph across the engagement, not by a DR list.

**Tracking:** one sheet with `Platform / Live URL / Target page / Anchor / rel / Date / Status`, plus tactic, contact and whether the page is AI-cited. Keep removed rows to measure attrition. Report placements by target page, not by total link count.

### Link verification
- Fetch the linking page's HTML with GET (not `curl -I`; servers often answer HEAD with 403/404/405/501), find the `<a>` pointing at the site, and record its `rel` tokens. There is no `dofollow` attribute. A page-level `<meta name="robots" content="nofollow">` makes every link on that page nofollow.
- **Statuses:** verified / link_removed / lost (404 or 410) / server_error (5xx: recheck, not lost) / unverifiable (JS-rendered, login-walled or social pages; never call these "link removed") / error = could not check.
- After a placement: verify the live URL, anchor, `rel` and that the host page is indexable; recheck at about +14 and +30 days.

**Rejected tactics** (Google link-spam / site-reputation-abuse / expired-domain-abuse policies; name and refuse them):
- **Excessive** link exchanges, and partner pages built only to cross-link. Normal reciprocal partner links are fine.
- Niche edits and paid links without `rel="sponsored"`.
- Web 2.0 / profile "foundational links", bulk directory submission, classifieds, social bookmarking, article directories, PDF/infographic submission sites, forum link drops, daily link quotas, wire-release links.
- PBNs, and expired domains bought to pass their old authority to unrelated content.
- Badge-swap launch-site rings: high-DR, near-zero-traffic launch directories that keep a link only while your badge stays up are a reciprocal scheme.
- Parasite listicles on Medium, LinkedIn or Quora, and hosted third-party sections (coupons, reviews) that exploit the host's rankings. Since 2026-08-30, Google may treat such sections on EEA sites as separate from the host rather than issue a manual action [VERIFY on the Search Central blog].
- Rigged "industry report" rankings.

## 6. Digital PR from own data

- With business owners chasing press, say "press" or "mentions", not "backlinks".
- **Find angles:** comparisons, counterintuitive findings, extremes, seasonality. If the user only described the data, give no numbers: give the angles as questions to test, plus the exact data cuts to pull.
- **Every number** shows how it was computed, its n and its date range. Mark "Needs more data" for single-period trends or small groups. Never generalise customers into a population.
- **Study package:** headline, 2-3 sentence summary, why readers care, a quotable title, a methodology line, and aggregated, de-identified data (confirm the right to publish).
- **Targets** in 3 tiers by publication type: trade, national, local/niche.
- **Pace:** two research pieces a quarter is solid.
- **Authority compounding plan** (when asked): 5 original research ideas, 3 PR angles, a linkable-asset structure, and a 90-day roadmap naming target publications.
- **Press release:** one milestone, third person, who/what/why in under 50 words, one substantive quote, and links to the pages you want cited (not the homepage).
