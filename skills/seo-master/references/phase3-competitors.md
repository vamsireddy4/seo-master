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

## 4. Benchmark Matrix & Effort x Impact Rank
* Build a comparison table: Target vs. Competitors across `SEO`, `AEO`, `GEO`, `AI Citations`, and `Off-Site Consensus`. Every cell has an observed value + source, or `not_measured`.
* Sort all `fail` and `warn` rows from `checks.csv` by:
  1. `critical` blockers first
  2. `fix_impact = H` + `fix_effort = S` (Quick Wins)
  3. `fix_impact = H` + `fix_effort = M/L` (Strategic Projects)
