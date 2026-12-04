# Pillar 3: Backlinks & Authority, Phase 3 Competitor Intelligence, Digital PR

## 1. Authority checks

Backlink numbers need a data source: Ahrefs, Semrush, Moz, Majestic, DataForSEO, Bing Webmaster Tools "Inbound links", or the GSC "Links" report. **No data source means the counts are "not measured".** Never estimate referring domains or DR from a crawl. Google does not use DA/DR; they are third-party proxies.

| ID | Check | Data needed | Severity |
|---|---|---|---|
| B1 | Referring domains vs the competitor median | backlink export | high |
| B2 | Quality mix: share of links from relevant, editorial, maintained pages | export | medium |
| B3 | Anchor text natural: branded and URL anchors dominate, no repeated exact-match money anchors (a heuristic; Google publishes no ratio) | export | medium |
| B4 | No link-scheme patterns: PBN footprints, sitewide footer links, paid links without `rel="sponsored"`, sudden spikes | export | high |
| B5 | Link velocity steady vs competitors (12-month trend) | export | low |
| B6 | Unlinked brand mentions on trusted sites (search `"Brand" -site:domain`) | web search | medium |
| B7 | E-E-A-T off-site: reviews on independent platforms, press, awards, author mentions | web search | medium |
| B8 | Local only: GBP complete, NAP identical across citations, review count/recency vs the local pack (`verticals.md` §4) | GBP / web search | high for local |
| B9 | Reputation research (Quality Rater Guidelines §3.3: "required"). Search `[brand] -site:domain` and `[brand] reviews -site:domain`, then name and quote the sources. **AT RISK**: credible fraud reports, a pattern of the same detailed complaint, or no information at all for a site handling money, health or safety. **THIN**: little information on a small site (not a fail). Otherwise **PASS** | web search | high |

Without an export, B6-B9 can still be checked with web searches; score B1-B5 as `na`.

## 2. Picking competitors (5-8)

1. Use the competitors the user names first.
2. Otherwise find them from evidence. For 5-10 of the site's money queries, list the domains ranking in the top 10 (web search) and the brands AI answers name, and count appearances. Keep the top 5-8 by appearance count.
3. Classify each one:
   - **Direct:** same service, same customer, same business model, overlapping market.
   - **Search competitor:** ranks for your queries but sells something else (publishers, directories, marketplaces). Benchmark it on content and SERP features, not business.
   - **Aspirational:** a category leader far above your size. Use it for patterns, not gap math. Keep at most 1-2 aspirational in the 5-8.
4. Never pad the list with mismatches. "Global" or "remote" does not prove market overlap. State why each competitor was chosen. If fewer than 5 real overlaps exist, report what exists and say so.

## 3. Gap analysis

Tie every gap to a **named target search**.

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

### Keyword and topic gap
- **With an export** (Ahrefs/Semrush "Content gap", DataForSEO `domain_intersection`): queries where 2+ competitors rank in the top 10 and the site is absent.
- **Without one:** map each competitor's sitemap or navigation into page types and topics (`curl -s comp.com/sitemap.xml`), then list topics they cover and the site doesn't. Label volume "not measured".
- **70/30 outline gap:** collect the top-10 H2/H3s. Topics everyone covers are table stakes (~70%); topics only 1-2 cover, or none cover but matter, are the unique angle (~30%).
- **Question clusters:** People Also Ask, autocomplete, Reddit/Quora threads and competitor FAQ headings.
- **Gap types:** missing page, thin page, missing comparison (vs / alternatives / pricing), missing proof (case studies, data), wrong page type.
- **SERP-overlap grouping:** 7-10 shared top-10 URLs = one page; 4-6 = should be one page; 2-3 = separate pages, heavily interlinked; 0-1 = separate.

### Backlink and citation gap
- Domains linking to 2+ competitors but not the site, **qualified by the linking page, not the domain** (see §5).
- Roundups and "best X" lists that name competitors but not the site. Search: `<topic> title:best OR title:vs -<Brand>`.
- Review platforms and directories where competitors have profiles and the site doesn't.
- Sources that AI answers cite for category prompts (`measure.md` §4). Those are the pages to get mentioned on.
- **AI gap model:** Visibility, Narrative (AI describes you wrong), Topic, Format, Web mentions, Demand. Put each in one bucket:
  - **Fix:** own pages.
  - **Build:** new content or formats.
  - **Influence:** third-party mentions.

### Lagging diagnostics
For each competitor, answer three questions:
1. What do they do well that we should learn from (not copy)?
2. What do they do poorly that gives us an opening?
3. What is nobody doing (white space)?

Add **trust signals /5** for the target and each competitor (`technical-seo.md` C4), a "What you do better" list with evidence, and a "Bottom line: fix first" line. Always say "links not compared" when no backlink export was given.

**Strategic lens (directional).** Zyppy's 2026 study of 400+ sites found these factors correlate with winning sites (Spearman):

| Factor | Correlation |
|---|---|
| Offers a product or service | 0.391 |
| Visitors can complete a task on the site | 0.381 |
| Proprietary assets | 0.357 |
| Tight topical focus | 0.250 |
| Strong brand | 0.206 |

Use these as matrix rows, never as score weights. They are correlations, not causes.

## 4. Competitor benchmark matrix (deliverable)

Fill every cell with an observed value and its source, or `not measured`. Mark the target's lagging cells.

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

Then list the lagging items by effort × impact:

| Lag | Impact (1-5) | Effort (1-5) | Quadrant |
|---|---|---|---|
| ... | | | Quick win (high impact, low effort) / Big bet / Fill-in / Skip |

## 5. Backlink prospecting and outreach

From a competitor backlink export:
1. Normalise the columns and dedupe to one row per linking domain, keeping the strongest page.
2. Drop the unwinnable and count each reason: directories, syndicated press releases, footer/sidebar/blogroll/bio links, scraped copies, the competitor's own properties, UGC, sponsored placements (flag them), wrong language or market.
3. **Qualify on the linking page, not the domain.** In order of preference: page traffic + keyword count, then a page-level score, then a search for the page's title phrase, otherwise "unqualified".
   - **Desk** = ranks and has readers: worth having.
   - **Shelves** = indexed, no readers: marginal.
   - **Basement** = no search presence: worthless, and paying for it breaks Google's spam policy.
   - A high-DR domain with a zero-traffic page is the most common trap.
4. Give exactly one angle per prospect, or drop it: broken target (verified), out of date (verified), resource-page fit, better data, missing alternative, expert reference.
5. Record the contact path with its public source URL. **Never guess emails.**
- **Fast variant:** a competitor's backlinks, one link per domain, sorted newest first.

**Outreach is drafted, never sent.**
- Link and listicle emails: under 120 words, one specific detail from their article, the finding in the first two sentences, one ask, an honest differentiator, and admit a real weakness.
- Journalist pitches: under 150 words. Follow-ups: under 50 words. Mark `[variables]`.

**Tactics:**
- **Outdated-statistic play:** find a stale stat cited by pages that link to a top result, publish a fresh number, and email those linkers.
- **Journalist query platforms** (Source of Sources, Featured, Qwoted): 15 minutes a day.
- **Broken-link building.**
- **Linkable assets:** calculators and checkers for low-KD "tool" keywords.
- **Reddit:** post as yourself (name, company) with one genuinely useful answer.
- **YouTube:** keyword in the title and first description lines, chapters, and the keyword said aloud.
- **New sites:**
  - Months 1-2: profiles and citations, for legitimacy rather than rank.
  - Publish 10-15 strong pages before serious outreach.
  - Month 3 onward: quality links. 8-12 new quality mentions per 90 days is a solid pace.

**Rejected tactics** (Google link-spam / site-reputation-abuse policies; name and refuse them):
- Link exchanges.
- Niche edits and paid links without `rel="sponsored"`.
- Web 2.0 / profile "foundational links".
- PBNs.
- Parasite listicles on Medium, LinkedIn or Quora.
- Rigged "industry report" rankings.

## 6. Digital PR from own data

- **Find angles:** comparisons, counterintuitive findings, extremes, seasonality.
- **Every number** shows how it was computed, its n and its date range. Mark "Needs more data" for single-period trends or small groups. Never generalise customers into a population.
- **Study package:** headline, 2-3 sentence summary, why readers care, a quotable title, a methodology line, and aggregated, de-identified data (confirm the right to publish).
- **Targets** in 3 tiers by publication type: trade, national, local/niche.
- **Pace:** two research pieces a quarter is solid.
- **Press release:** one milestone, third person, who/what/why in under 50 words, one substantive quote, and links to the pages you want cited (not the homepage).
