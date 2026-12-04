# Phase 3: Competitor Analysis & Gap Math

## 1. Selection & Classification (5–8 Competitors)
Pick competitors appearing in both **Google SERPs** and **Phase 2 AI Visibility prompts**.
Classify each as:
* **Direct:** Same product/service and ICP.
* **Search:** Different business model competing for the same keywords (e.g., G2, Zapier blog, Reddit).
* **Aspirational:** Category leader setting the authority benchmark (max 1-2).

Never infer the target market from language or domain suffix alone; with a keyword/backlink export, also run an organic-competitors query (competitors-authority.md §2).

Save crawled competitor snapshots to `.audit/comp_<slug>.json`. If fewer than 5 real overlaps exist, report what exists and say so — never pad.

## 2. §3A Strategy Read (Mandatory)
Write **one dense sentence per competitor** covering:
`page-type | primary intent | internal link model | freshness cadence | AEO format | schema depth | off-site consensus`

*Example:* `Competitor X (Direct) wins BOFU commercial intent via 40+ programmatic /vs/ comparison tables updated quarterly, backed by SoftwareApplication+FAQ schema and 300+ G2 reviews cited by Perplexity.`

Each claim needs an example URL. Anything inferred is labelled Estimated. Detail source: `competitors-authority.md` §3A.

## 3. Gap Math (Run via Python)
Compute three concrete gaps without inventing numbers:
1. **Keyword / Topic Gap:** Topics/page types competitors rank for that target site lacks.
2. **Backlink / Authority Gap:** Referring domain or off-site consensus gap (mark `estimated` if no backlink API). Score B10 ("links are the bottleneck": page-level referring-domain gap vs the 3-5 outranking pages) before recommending link work. Uneven coverage across competitors = inconclusive; name no winner (competitors-authority.md §1, §4).
3. **AI-Citation Gap:** Prompts from the 15-prompt battery where competitors are cited and target site is absent.

## 4. Keyword & Backlink Research (mandatory in every audit)

Every audit ends with a plan the user can follow, so both lists are built here, from evidence, never from memory.

**Keyword list (15-30 keywords; method in keywords.md §1-4):**
1. Seeds: every service/product the site sells (each is a core keyword), the homepage topic, GSC queries if supplied, competitor page titles and URLs, People Also Ask, autocomplete, and the buyer prompts from Phase 2 Step 11.
2. Keep each keyword only if it passes the keywords.md §2 tests: business potential ≥1, intent the site can match, winnable SERP.
3. **Demand:** GSC impressions (with the date range) or a keyword tool's volume if the user supplied one. Otherwise write a demand label (High / Med / Low) with its source (autocomplete, PAA, forum threads, competitor dedicated pages). **Never invent a search volume.**
4. **Difficulty:** read the live SERP (who ranks: sites near your size, forums, or only giants) and label it `estimated`. Use KD only if a tool export is supplied.
5. Map each keyword to exactly **one** page: an existing URL to optimise, or a new page to create (`NEW: /slug`). Mix them: money keywords first, then comparison/alternatives/pricing (AI fan-out), then question keywords for answer blocks (AEO).
6. Save the list as `.audit/keywords.csv` with these columns: keyword,intent,demand,demand_source,difficulty,now_ranking,target_page,action,priority.

**Backlink & mention list (15-25 prospects; method in competitors-authority.md §5):**
1. Sources, in this order:
   - pages AI answers cited in Phase 2 Step 11
   - "best X" roundups and comparison lists that name competitors but not the site (search `<topic> best -<brand>`)
   - review platforms and directories competitors are listed on (G2, Capterra, Clutch, Product Hunt, industry and local directories)
   - resource pages (`<topic> inurl:resources`)
   - unlinked brand mentions (`"<brand>" -site:<domain>`)
   - competitors' referring domains if a backlink export is supplied
   - one digital-PR angle from the site's own data
2. **Fetch every prospect page before listing it.** It must be live and indexable, relevant, and must name competitors or the topic. Qualify the page, not the domain (Desk / Shelves / Basement).
3. One angle per prospect (missing alternative, better data, broken link, resource fit, review profile, unlinked mention) or drop it.
4. Never list paid links, PBNs, link exchanges, parasite posts or "guest post for a fee" sites. Never guess emails: record the public contact URL or "not found".
5. Save the list as `.audit/backlinks.csv` with these columns: site,page_url,why,type,angle,target_page,contact_path,priority,status.

## 5. Benchmark Matrix & Effort x Impact Rank
* Build a comparison table: Target vs. Competitors across `SEO`, `AEO`, `GEO`, `AI Citations`, and `Off-Site Consensus`. Every cell has an observed value + source, or `not_measured`.
* Sort all `fail` and `warn` rows from `checks.csv` by:
  1. `critical` blockers first
  2. `fix_impact = H` + `fix_effort = S` (Quick Wins)
  3. `fix_impact = H` + `fix_effort = M/L` (Strategic Projects)
