# Measure, Diagnose, Refresh: Search Console, Google Data, AI Visibility, Board Reporting

**API gate:** before the first call that reads account data (GSC, GA4), spends a small quota or could bill:
- Name the command, property, call count and cost basis, then wait for a yes.
- Stop at the first quota error.
- Give service accounts GSC **Restricted** access (Full only for URL Inspection) and GA4 Viewer. Never Owner.
- The **Indexing API is only for JobPosting and BroadcastEvent-in-VideoObject pages.** Never use it to speed up indexing of articles. Use URL Inspection → Request indexing instead.

## 1. Search Console export pitfalls

- **Limits:** the UI export caps at **1,000 rows**, so a URL missing from a capped export is **unknown, not zero**. The API returns at most 50,000 rows/day per search type, sorted by clicks. Data is kept 16 months.
- **Data lag:** 2-3 days. The default window is the 28 days ending 3 days ago.
- **Query + page in one table** needs Looker Studio (Query + Landing Page), Search Analytics for Sheets, or the API. The UI tabs are separate, so map query → URL only when both are on the same row.
- **Reporting artefacts to check before judging:**
  - An impressions/CTR/position logging error ran **13 May 2025 → 27 Apr 2026**.
  - Google dropped `&num=100` in mid-September 2025, which cut impressions and improved average position.
  - Across those dates, judge on clicks.
  - Check the GSC data-anomalies page and status.search.google.com.
- **Hygiene:** strip branded queries, use identical filters (type, device, country, property) in both periods, and normalise scheme / `www` / tracking params on URLs.
- **Equal periods:** 7 or 28 days. Flag them if they differ by more than 1-2 days.

## 2. The four GSC analyses (`scripts/gsc_tools.py`)

**Striking distance:** `gsc_tools.py striking queries.csv [--brand X] [--target-ctr 0.07]`
- Scores positions 4-15. Positions 16-20 go on a watchlist.
- Lift = impressions × (target_ctr − current_ctr) × position_weight.
  - Position weights: 4 = 1.0, 5 = .95, 6 = .90, 7 = .85, 8 = .80, 9 = .75, 10 = .70, 11-15 = .55.
  - target_ctr = the site's own median CTR at positions 1-3 when there are 20+ such rows. Otherwise use 11% for informational sites and 7% for commercial ones as placeholders. **State the target used.**
- Sum lift by page and take the top 10 pages. Each gets four actions: title, meta, an on-page H2 that answers the query, and an internal link.
- A page with 5+ striking queries is a cluster opportunity.

**Rank tracking + decay:** `gsc_tools.py compare before.csv after.csv [--key page|query] [--capped]`
- **Rank classes:**
  - BIG WIN: +3 positions, or entered the top 10.
  - WIN: +1 to under +3.
  - FLAT: moved less than 1.
  - SLIP: −1 to under −3.
  - BIG SLIP: −3 or worse, or left the top 10.
  - NEW / LOST.
  - "Position down + impressions up" usually means visibility widened.
- **Decay severity** by click drop, with at least 20 prior clicks (lower the floor on small sites and say so):

  | Click drop | Severity |
  |---|---|
  | 20-39% | warning |
  | 40-59% | high |
  | 60%+ | critical |

  A page missing from a capped export is `needs_validation`. Compare the same period a year apart, or at least 6 months back, to separate seasonality.
- **Diagnose decay:**
  - **Freshness:** slow slide, impressions steady.
  - **Displacement:** step drop at a stable impression count.
  - **Intent shift:** position and impressions steady but CTR collapses. A hypothesis; check the live SERP.
  - **Demand:** impressions falling at a stable position.
  - **Seasonal.**
  - An even site-wide drop is an update or a technical event, not decay. A redesign or URL change makes the trend unmeasurable.
- **Treat each page once:** REFRESH (light 1-2 h, moderate 3-4 h, heavy 5+ h) / REWRITE / CONSOLIDATE (301) / RETARGET / LEAVE. Never prune first. Rank the work by recoverable clicks, not % drop.

**Cannibalisation:** `gsc_tools.py cannibal query_page.csv [--brand X]`
- **Candidate:** 2+ pages with ≥10 impressions each for one query. Ignore it if one page holds ≥90%.
- **Classes:**
  - **TRUE:** both pages in the top 20 and no page above ~70%.
  - **SECONDARY DRAG:** the winner is top-10 and a nibbler sits at 15-50.
  - **HARMLESS:** different intents.
  - **NEAR-DUPLICATE:** consolidate regardless of position.
- **Exactly one fix:**
  - CONSOLIDATE with a 301 (preferred when both pages aren't needed; canonical is only a hint).
  - CANONICAL, for near-duplicates.
  - DIFFERENTIATE: retitle, new H1, new opening.
  - DEMOTE INTERNAL LINKS.
  - NOINDEX, only when removal is intended.
  - NO ACTION, documented.
- Pick the keeper by better position, more clicks, more links and best intent match. Re-check in 4-8 weeks.

**Core-update winners and losers:**
- Compare ~3 weeks before vs ~3 weeks after, both windows outside the rollout. Wait at least 1 week after the rollout completes.
- Drop rows with under 10 impressions in both periods.
- **Classes:**
  - Winner: clicks +15% AND impressions or position better.
  - Loser: clicks −15% AND worse.
  - Everything else is flat.
- Rank by absolute click change and look for patterns first (folder, intent, market, format). Fewer than 10 affected pages is not "a hit".
- **Fit test** on the top 10 losers: source type, task completion, market and format, each Y / P / N / Unchecked. Never describe a SERP you haven't seen.
- **Verdicts:** FIXABLE FIT GAP / WRONG SOURCE TYPE / COLLATERAL FLAT.
- No quick fixes or mass deletions. Recovery usually shows at the next core update; never promise a timeline. A migration inside the window invalidates the analysis.

## 3. Other Google data

- **GSC simple striking score:** HIGH = position 4-10 and in the top third by impressions; MEDIUM = 4-10 lower down, or 11-15 in the top third.
- **URL Inspection fields:** verdict, coverageState, robotsTxtState, indexingState, pageFetchState, googleCanonical vs userCanonical, lastCrawlTime. Quota 2,000/day and 600/min per site.
- **CrUX / CrUX History:** see `technical-seo.md` §2.
- **GA4:** AI channel and attribution floors in `ai-search.md` §5.
- **GBP ↔ GA4 link:** needs GA Editor/Admin **and** GBP Owner/Manager (Admin → Product links). Data is kept 6 months, so log it monthly. Multiple profiles are summed. Local-actions flags are in `verticals.md` §4.
- **Bing Webmaster Tools:** query exports support the same two-period comparison. Bing feeds ChatGPT and Copilot.

## 4. AI visibility measurement

**Prompt library:**
- 10-20 prompts in three layers: Head, Constrained (most prompts), Skeptical. Tag each Brand or Category, plus a page you hope gets cited and the page expected instead.
- Start with three mirror prompts, verbatim:
  - M1 "Best [what you sell] for [your customer type] in [city or country]. Provide citations."
  - M2 "Who should I hire for [the thing you do], and why them? Provide citations."
  - M3 "What do you know about [brand]? Provide citations."
- Add "Provide citations." in chat assistants only, never on AI Overviews or AI Mode.
- **Freeze the setup:** country, assistants, signed out or temporary chat, citation line.
- **Never edit a prompt mid-series;** a changed prompt gets a new ID. Review quarterly.
- Add 1-2 persona-framed prompts. That answers shift by persona is directional, not established.
- **Local businesses:** 8 query types without the business name (recommendation, near-me, problem, evaluation, speciality, specialist near-me, use-case, authority).

**A round:**
- Budget = prompts × 3 runs × assistants. Use a fresh temporary chat for every answer.
- Record date, model, whether it searched the web, and four yes/no columns: Named / Recommended / Your site linked / External page about you linked.
- **Status:** Recommended and cited / Recommended / Cited as a source / Mentioned only / Absent. **Position:** first named / in a list / in passing / footnote.
- **Citation share** = Category answers that name you or link your site ÷ completed Category answers, per assistant. Failed runs never enter the denominator. Report counts ("9 of 42"). Tally competitors the same way.
- Sort prompts by majority of runs: favourable / competitors instead / unclaimed.
- **Per query across assistants:** WIN (cited everywhere) / VULNERABLE (cited in 1-2) / LOSING (cited nowhere).
- **Local bands:** VISIBLE ≥75%, PARTIAL 30-74%, INVISIBLE <30%.
- Take baselines on day 1 and day 8 to see natural variance. Call something a trend only when it holds across several rounds.
- **Next action by result:**
  - Wrong facts → fix the entity sources and re-check in 2-4 weeks.
  - Competitor cited → get onto the cited page.
  - Mentioned but your URL not cited → write that exact answer page.
- `aeo_gaps.py answers.csv --brand X` computes share of voice and gap queries (columns `query,engine,brands`).

**Bing Webmaster Tools AI Performance** (verify the report exists for the property):
- Buckets: OWNED ≥~40% citation share, CONTESTED ~10-40%, UNDER-REPRESENTED <~10% on high volume, ABSENT.
- Opportunity = citations × intent value.
- One move per bucket: LIFT / ENTER / DEFEND (falling share) / HARVEST. It is not a competitor leaderboard.

**Experiment:** `sov_experiment.py results.csv` (columns `question,group,before,after`)
- At least 2 weeks of baseline.
- Random test/control split (e.g. 100/100); change only the test group.
- One-sided permutation test at p < 0.05, then repeat it before trusting the result.

## 5. Board slide (four gauges)

- **Eligible:** top-10 keyword count and share of voice; positions 4-15 = the opportunity list.
- **Chosen:** AI citation share.
- **Arriving:** AI sessions beside branded clicks and Direct, labelled a floor.
- **Paying off:** value per lead = average deal value × close rate; organic CPA = SEO cost ÷ organic key events.

**Reading the gauges:**
- Rankings up but citations flat → nothing unique to quote; add information gain.
- Citations up but rankings flat → work off-site.
- Branded search up while rankings fall → AI is building demand.

**Page 2×2** (split at the median: citations × AI sessions): Strategic priority / Evidence asset / Hidden opportunity / Dead weight.
