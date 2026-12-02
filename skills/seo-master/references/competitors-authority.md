# Pillar 3: Backlinks & Authority, plus Phase 3 Competitor Intelligence

## 1. Authority checks

Backlink numbers need a data source (Ahrefs, Semrush, Moz, Majestic, DataForSEO, Bing Webmaster Tools "Inbound links", GSC "Links" report). **No data source = the counts are "not measured".** Never estimate referring domains or DR from a crawl.

| ID | Check | Data needed | Severity |
|---|---|---|---|
| B1 | Referring domains vs the competitor median | backlink export | high |
| B2 | Quality mix: share of links from relevant, editorial, indexed sites | export | medium |
| B3 | Anchor text natural (branded + URL anchors dominate; exact-match money anchors under ~10%) | export | medium |
| B4 | No toxic patterns (PBN footprints, sitewide footer links, paid-link networks, sudden spikes) | export | high |
| B5 | Link velocity steady vs competitors (12-month trend) | export | low |
| B6 | Unlinked brand mentions exist on trusted sites (search `"Brand" -site:domain`) | web search | medium |
| B7 | E-E-A-T off-site: reviews on independent platforms, press, awards, author mentions | web search | medium |
| B8 | Local only: GBP complete, NAP identical across citations, review count/recency vs local pack | GBP / web search | high for local |

Without an export, B6-B8 can still be checked with web searches; score B1-B5 as `na`.

## 2. Picking competitors (3-5)

1. Use competitors the user names first.
2. Otherwise find them from evidence: for 5-10 of the site's money queries, list the domains that rank top 10 (web search) and the brands AI answers name. Count appearances.
3. Classify each:
   - **Direct**: same service, same customer, same business model, overlapping market.
   - **Search competitor**: ranks for your queries but sells something else (publishers, directories, marketplaces). Benchmark on content and SERP features, not business.
   - **Aspirational**: category leader far above your size. Use for patterns, not gap math.
4. Never pad the list with mismatches. "Global" or "remote" does not prove market overlap. State why each was chosen.

## 3. Gap analysis

### Keyword and topic gap
- With an export (Ahrefs/Semrush "Content gap", DataForSEO `domain_intersection`): queries where 2+ competitors rank top 10 and the site is absent.
- Without one: for each competitor, map their sitemap/navigation into page types and topics (`curl -s comp.com/sitemap.xml`), then list topics they cover that the site doesn't. Label volume "not measured".
- Question clusters: collect People Also Ask, autocomplete, Reddit/Quora threads, and competitor FAQ headings for the category.
- Classify each gap: **missing page**, **thin page**, **missing comparison** (vs/alternatives/pricing), **missing proof** (case studies, data), **wrong page type**.
- SERP-overlap rule for grouping: queries sharing 4+ top-10 URLs belong on one page; 0-1 shared = separate pages.

### Backlink and citation gap
- Referring domains linking to 2+ competitors but not the site = highest-value prospects (sort by authority × number of competitors linked).
- Roundups and "best X" lists that name competitors but not the site.
- Review platforms and directories where competitors have profiles and the site doesn't.
- Sources AI answers cite for category prompts (from the measurement in ai-search.md §5): those are the pages to get mentioned on.

### Lagging diagnostics
For each competitor, answer three questions:
1. What do they do well that we should learn from (not copy)?
2. What do they do poorly that gives us an opening?
3. What is nobody doing (white space)?

## 4. Competitor benchmark matrix (deliverable)

Fill every cell with an observed value and its source, or `not measured`. Mark the target's lagging cells.

| Dimension | Target | Comp A | Comp B | Comp C | Gap / lag |
|---|---|---|---|---|---|
| Ranking keywords (source) | | | | | |
| Referring domains (source) | | | | | |
| Content depth: # pages per key topic, comparison pages, original data | | | | | |
| Technical: CWV field p75, raw-HTML content, schema types | | | | | |
| AEO: answer-first pages, question H2s, tables, FAQ | | | | | |
| GEO: AI bot access, sourced stats, entity/sameAs, review platforms | | | | | |
| AI citations (prompts cited / run, per engine) | | | | | |

Then an effort × impact list of the lagging items:

| Lag | Impact (1-5) | Effort (1-5) | Quadrant |
|---|---|---|---|
| ... | | | Quick win (high impact, low effort) / Big bet / Fill-in / Skip |
