# Measure, Diagnose, Refresh: Search Console, Google Data, AI Visibility, Board Reporting

**API gate:** before the first call that reads account data (GSC, GA4), spends a small quota or could bill:
- Name the command, property, call count and cost basis, then wait for a yes.
- The property must match the audited domain. Never fall back to a default or "first" property. Prefer a Domain property (`sc-domain:example.com`) over URL-prefix.
- Use read-only scopes (`webmasters.readonly`, `analytics.readonly`). Keep credential folders at `700` and key files at `600`.
- Give service accounts GSC **Restricted** access (Full only for URL Inspection) and GA4 Viewer. Never Owner, with one exception: the Indexing API requires the service account as a GSC **Owner**.
- The **Indexing API is only for JobPosting and BroadcastEvent-in-VideoObject pages.** Never use it to speed up indexing of articles. Use URL Inspection → Request indexing instead.
- **Errors:** GSC 403 = add the service account or raise it to Full. GSC 404 = wrong property format (`sc-domain:` vs URL-prefix with trailing slash). CrUX 404 = not enough traffic.
- **Rate limits:** on a per-minute 429 or a 5xx, back off 1, 2, 4, 8, 16 s plus 0-500 ms jitter, give up after 5 tries and honour `Retry-After`. On a daily-quota error, stop.

| Credential | APIs |
|---|---|
| API key only | PageSpeed Insights, CrUX, CrUX History |
| OAuth or service account | Search Analytics, URL Inspection, Indexing API |
| + GA4 property ID | GA4 Data API |
| + Google Ads developer token | Keyword Planner |

| API | Quota (Google docs; [VERIFY] before heavy use) |
|---|---|
| Search Analytics | 1,200 QPM per site and per user; 30M QPD per project |
| URL Inspection | 2,000/day and 600/min per site |
| Indexing API | 200 publishes/day (every URL in a batch counts), 380 RPM, 180 metadata reads/min; resets midnight Pacific |
| PageSpeed Insights | 25,000/day, 240 QPM |
| CrUX + CrUX History | 150 QPM, shared |
| GA4 Data API | 200,000 tokens/day and 40,000/hour per property; send `returnPropertyQuota: true` |
| GSC UI "Request indexing" | About 10/day per property (practitioner figure, unpublished). Reserve it for important URLs; request once, repeating doesn't speed it up |

## 1. Search Console export pitfalls

- **Limits:** the UI export caps at **1,000 rows**, so a URL missing from a capped export is **unknown, not zero**. The API returns at most 50,000 rows/day per search type, sorted by clicks, in pages of up to 25,000 rows (`rowLimit` + `startRow`). Data is kept 16 months, starting from when the property was added.
- **Totals:** query rows omit anonymised queries. Never sum query rows to get site totals, and never add a query table to a page table. Take totals from the chart or an API call with no query/page dimension.
- **Data lag:** 2-3 days. The default window is the 28 days ending 3 days ago. API `dataState`: `final` (default), `all` (fresher, not final), `hourly_all` (needs the `hour` dimension).
- **API types:** `web`, `image`, `video`, `news`, `discover`, `googleNews`, plus a `searchAppearance` dimension. `discover` and `googleNews` have no query dimension and no position. Countries are ISO 3166-1 alpha-3 (`USA`, `GBR`).
- **Query + page in one table** needs Looker Studio (Query + Landing Page), Search Analytics for Sheets, the API, or a per-page Queries export. The UI tabs are separate, so map query → URL only when both are on the same row.
- **Export per job:**

  | Job | Export |
  |---|---|
  | Low CTR / titles | Pages tab with a Query filter "not containing [brand]" applied **before** export |
  | Rank changes | 7 days (fast sites) or 28 days (most sites), two equal periods |
  | Decay | Last 3 months vs the same 3 months a year earlier |
  | Core update | ~3 weeks before vs ~3 weeks after, Pages tab |

  A third-party export with no position column can't be analysed; ask for a re-export.
- **Reporting artefacts to check before judging:**
  - An impressions/CTR/position logging error ran **13 May 2025 → 27 Apr 2026**.
  - Google dropped `&num=100` in mid-September 2025, which cut impressions and improved average position.
  - Across those dates, judge on clicks.
  - Discover logging defect on 13 Aug 2026; generative-AI report impressions gap 13-17 Aug 2026, restored 21 Aug [VERIFY on the GSC data-anomalies page].
  - Multimodal impressions (Lens, Circle to Search, image uploads) are counted from Sep 2026, with their own search-type filter and no API value. That is a measurement break: exclude the multimodal filter before calling a month-over-month rise growth [VERIFY].
  - Check the GSC data-anomalies page and status.search.google.com.
- **Hygiene:**
  - Strip branded queries. Use GSC's built-in Branded filter where it exists (AI-classified, only on top-level properties with enough impressions) [VERIFY]; otherwise a regex on the brand and its misspellings (API `excludingRegex`).
  - Use identical filters (type, device, country, property) in both periods, and normalise scheme / `www` / slash / case / tracking params on URLs. Dedupe duplicate keys before joining two exports.
  - Compare like weekdays: weekday topics dip at weekends, which shows real demand, not a problem.
  - Check the date of every value, not just the value. A stale number is worse than none.
- **Equal periods:** 7 or 28 days. Flag them if they differ by more than 1-2 days. A trend needs two points: one export shows where you stand, never a trend.

## 2. The four GSC analyses (`scripts/gsc_tools.py`)

**Big exports:** above ~5,000 rows (striking) or ~10,000 rows (cannibalisation), work the top 2,000 queries by impressions and say so.

**Striking distance:** `gsc_tools.py striking queries.csv [--brand X] [--target-ctr 0.07]`
- Scores positions 4-15. Positions 16-20 go on a watchlist.
- Lift = impressions × (target_ctr − current_ctr) × position_weight.
  - Position weights: 4 = 1.0, 5 = .95, 6 = .90, 7 = .85, 8 = .80, 9 = .75, 10 = .70, 11-15 = .55.
  - target_ctr = the site's own median CTR at positions 1-3 when there are 20+ such rows. Otherwise use 11% for informational sites and 7% for commercial ones as placeholders. **State the target used.**
  - Better, when data allows: the site's own CTR curve per rounded position = p75 of URL CTRs (URLs with ≥30 impressions; buckets with ≥1,000 impressions and ≥5 URLs), forced monotone so a worse position never has a higher CTR. Thin-data placeholder curve for positions 1-10: 27 / 15 / 10 / 7 / 5 / 3.5 / 2.5 / 2 / 1.5 / 1.2%, labelled "placeholder, not a benchmark".
- Before scoring a page, check the query isn't split across two pages. Cannibalisation corrupts both scores.
- Sum lift by page and take the top 10 pages. Each gets four actions: title, meta, an on-page H2 that answers the query, and an internal link.
- Diagnose each page against the top 3 results: intent, missing section, freshness, format, links. If you can't name a reason, it's authority, not on-page.
- Top GSC query terms missing from title / description / H1 / body are a review cue only. Don't force exact terms.
- A page with 5+ striking queries is a cluster opportunity.
- **Mostly branded** striking queries need entity work (Knowledge Panel, `sameAs`, entity home), not title tweaks.
- Report sections: top pages, queries with no matching page (ask the owner which page should own each), quick wins this week. Fewer than 5 queries in the band: say so, don't pad.
- **By position band:** 1-3 defend (CTR, conversion; never rebuild a winning page), 4-10 push, 11-20 investigate.
- **Two rounds of edits with no movement → stop editing.** The limit is intent or authority.

**Rank tracking + decay:** `gsc_tools.py compare before.csv after.csv [--key page|query] [--capped]`
- Track 50-150 high-value keywords, not thousands. Each input needs ~50+ rows or the drift is noise.
- **Rank classes:**
  - BIG WIN: +3 positions, or entered the top 10.
  - WIN: +1 to under +3.
  - FLAT: moved less than 1.
  - SLIP: −1 to under −3.
  - BIG SLIP: −3 or worse, left the top 10, or lost an owned featured snippet or AI Overview citation.
  - NEW / LOST. NEW at position 40+ is discovery noise unless the impressions are real.
  - "Position down + impressions up" usually means visibility widened.
- Report the user's priority keywords first, including flat ones. Then order movers by current impressions; never list a low-impression mover above a high-impression one.
- Escalate "absent from the top 10" only after 3 consecutive observations.
- **Find the change date first,** then match it to an event. A sudden change = the median of the 7 days after differs from the 7 days before by ≥2 pooled standard deviations (need at least 7 days before and 3 after). Compare equal windows at +4 and +8 weeks. A change in the same week as a Google update proves nothing on its own.
- **Content inventory before decay work:** URL, title, target question, type, published, modified, 28-day impressions and clicks. Count posts with no target question, not updated in 90+ days, and with zero impressions. Zero impressions 14 days after publishing = an indexing check (sitemap, noindex, rendering), not a content problem.
- **Decay severity** by click drop, with at least 20 prior clicks (lower the floor on small sites and say so). These are screening heuristics, not Google thresholds:

  | Click drop | Severity |
  |---|---|
  | 20-39% | warning |
  | 40-59% | high |
  | 60%+ | critical |

  A page missing from a capped export is `needs_validation`. Compare the same period a year apart, or at least 6 months back, to separate seasonality. A site under 6 months old has no decay; rank its pages by underperformance instead.
- **Diagnose decay:**
  - **Freshness:** slow slide, impressions steady.
  - **Displacement:** step drop at a stable impression count.
  - **Intent shift:** position and impressions steady but CTR collapses. A hypothesis; check the live SERP.
  - **Demand:** impressions falling at a stable position.
  - **Seasonal:** refresh the same URL each year, 4-6 weeks before the season.
  - **Brand queries decaying:** a brand demand or reputation issue. Flag it separately.
  - An even site-wide drop is an update or a technical event, not decay. A redesign or URL change makes the trend unmeasurable.
- **Treat each page once:** REFRESH (light 1-2 h, moderate 3-4 h, heavy 5+ h) / REWRITE / CONSOLIDATE (301) / RETARGET / LEAVE.
  - Rank the work by recoverable clicks, not % drop. With conversion data: recoverable value = (peak − current clicks) × conversion rate × value per conversion.
  - Start with **sleeper pages**: lost traffic but many referring domains.
  - LEAVE content that is meant to decay (one-off events, dated news). Refresh only lasting intent.
  - Never prune first. Delete only when the page has no queries, no links and no salvageable overlap, and a merge has failed.
  - Don't start refreshes inside a core-update rollout. Wait for completion + 7-14 days so the lift is attributable.

**Cannibalisation:** `gsc_tools.py cannibal query_page.csv [--brand X]`
- **Candidate:** 2+ pages with ≥10 impressions each for one query. Ignore it if one page holds ≥90%.
- **Classes:**
  - **TRUE:** both pages in the top 20 and no page above ~70%.
  - **SECONDARY DRAG:** the winner is top-10 and a nibbler sits at 15-50.
  - **HARMLESS:** different intents. Branded queries pulling the home page and a product page are usually harmless; list them separately.
  - **NEAR-DUPLICATE:** consolidate regardless of position.
- **Exactly one fix:**
  - CONSOLIDATE with a 301 (preferred when both pages aren't needed; canonical is only a hint). With 3+ pages, pick one keeper.
  - CANONICAL, for near-duplicates. Never combine a canonical with noindex (Google canonicalization docs).
  - DIFFERENTIATE: retitle, new H1, new opening.
  - DEMOTE INTERNAL LINKS.
  - NOINDEX, only when removal is intended. The page stays crawlable until Google sees the noindex.
  - NO ACTION, documented.
- Pick the keeper by better position, more clicks, more links and best intent match. Re-check in 4-8 weeks.
- **No GSC data yet (pre-launch or files only):** take each page's primary keyword from title/H1 (high), H2s + meta (medium) and the first paragraph. Match exact → stem → subset → intent, keeping intent modifiers (best, pricing, vs, review, template, year). 3+ shared H2 keywords = High risk.

**Core-update winners and losers:**
- **Name an update only if status.search.google.com lists it,** with a Google-owned URL. Blogs report updates the dashboard never lists. Check the dashboard before saying a rollout is complete.
- Before attributing any traffic change, list every confirmed update in the window. If another one (e.g. a spam update) overlaps either window, say the result mixes both.
- Compare ~3 weeks before vs ~3 weeks after, both windows outside the rollout. Run it at least 1 week after the rollout completes and again at +14 days; the +14-day view decides.
  - Worked example: May 2026 core update 21 May-2 Jun 2026 → compare 30 Apr-20 May vs 3-23 Jun. The June 2026 spam update began 24 Jun [VERIFY on status.search.google.com].
- Analyse Web, Images, Video and News separately.
- Drop rows with under 10 impressions in both periods.
- **Classes:**
  - Winner: clicks +15% AND impressions or position better.
  - Loser: clicks −15% AND worse.
  - Everything else is flat.
- Rank by absolute click change and look for patterns first (folder, intent, market, format). Fewer than 10 affected pages is not "a hit".
- **Fit test** on the top 10 losers: source type, task completion, market and format, each Y / P / N / Unchecked. Never describe a SERP you haven't seen.
- **Winners pass:** name what the winners share (source type, intent, format). The strategy is more of that.
- **Verdicts:** FIXABLE FIT GAP / WRONG SOURCE TYPE / COLLATERAL FLAT.
- Directional read of May 2026 (one analyst, Aleyda Solis): gains to canonical reference brands, local-market entities and task-completion destinations; losses to forums, wrong-market domains and derivative summary layers [VERIFY]. Use it as a hypothesis for the fit test, never as the diagnosis.
- **Spam update hit:** check the affected pages against Google's spam policies (scaled content abuse, site reputation abuse, expired domain abuse) before anything else. **Core update hit:** quality, intent fit and E-E-A-T, not rumoured signals.
- No quick fixes or mass deletions. Google also ships smaller, unannounced core changes, so recovery can show between named updates, but usually at the next core update [VERIFY at developers.google.com/search/updates/core-updates]. Never promise a timeline. A migration inside the window invalidates the analysis.

## 3. Other Google data

- **GSC setup:** a Domain property needs a DNS record; a URL-prefix property verifies by HTML tag, GA or GTM. Data starts 2-3 days later, never backfilled. Also set up Bing Webmaster Tools.
- **First read of a new export:** total queries, top query clicks, average position, queries in the top 10.
- **Weekly 10-minute owner check:** Queries (are the top 5 relevant? high impressions + low clicks? new queries?), Pages (money pages; Compare vs last week for drops), Countries (traffic from markets you don't serve = wrong audience).
- **GSC simple striking score:** HIGH = position 4-10 and in the top third by impressions; MEDIUM = 4-10 lower down, or 11-15 in the top third; LOW = 11-15 with low impressions or off-business.
- **Low CTR:** compare each page's CTR with the site's own CTR at a similar position. Thin-data placeholder: under 5% at positions 1-3, under 3% at 4-10. High impressions + low CTR → title/meta. High traffic + low conversion → CTA and trust. Name AI Overviews or another SERP feature as the cause only if you saw it in the live SERP; otherwise write "cause unverified".
- **SERP-feature snapshot** per tracked query: AI Overview present + brand cited, featured-snippet owner, PAA, Knowledge Panel, Local Pack, image/video, shopping/sitelinks. Diff it against the last snapshot. An empty field is "not reported", not false, and a snapshot's counts never extend to queries it didn't include.
- **URL Inspection fields:** verdict, coverageState, robotsTxtState, indexingState (e.g. `BLOCKED_BY_META_TAG`, `BLOCKED_BY_HTTP_HEADER`), pageFetchState (e.g. `SOFT_404`, `BLOCKED_ROBOTS_TXT`, `NOT_FOUND`), googleCanonical vs userCanonical, `crawledAs`, lastCrawlTime. `mobileUsabilityResult` is deprecated. Quotas in the API gate.
- **Weekly index check:** inspect URLs in a fixed order (pages that lost clicks → GSC pages by clicks → sitemap → the rest). Label each Google reason fix / check / expected / indexed from a live re-check, and diff week over week by URL + reason. Track the indexation rate (indexed ÷ submitted per sitemap) and Manual actions.
- **Generative-AI performance report** (AI Overviews, AI Mode, Discover generative features): impressions only, by Page, Country, Device and Date, 1,000-row limit, newest days preliminary; backfilled from 18 May 2026, worldwide since 31 Aug 2026 [VERIFY]. Clicks stay inside Performance totals (`ai-search.md` §5).
- **AI-shaped queries in GSC** (directional): queries like "search the web for…", "include source URLs", "my location is…", chat phrasing ("can you", "should I") or 10+ words are likely agent or LLM fan-out searches. Segment them before judging demand; drop noise (spaced letters, broken encoding, pasted text).
- **Social and video platform properties** in GSC exist in some accounts; Google sources disagree on the rollout and there is no API [VERIFY].
- **CrUX / CrUX History:** see `technical-seo.md` §2.
- **GA4:**
  - Organic = `sessionDefaultChannelGroup` = "Organic Search"; metrics `sessions`, `engagementRate`, `keyEvents`; dimension `landingPage`.
  - CSV exports start with `#` comment lines; skip them, and match periods exactly.
  - Consent Mode v2 "denied" defaults under-count EU sessions, so GA4 numbers are a floor.
  - AI channel and attribution floors are in `ai-search.md` §5.
- **GBP ↔ GA4 link:** needs GA Editor/Admin **and** GBP Owner/Manager (Admin → Product links), from a standard property, not a subproperty. GBP metrics can't be used in explorations, comparisons or filters. Metrics that don't apply (Menus for a plumber) show zero; that's normal. Data is kept 6 months, so log it monthly. Multiple profiles are summed. Cross-check GBP website clicks against GA organic sessions on the home and location pages. Local-actions flags are in `verticals.md` §4.
- **Bing Webmaster Tools:** query exports support the same two-period comparison. Bing feeds ChatGPT and Copilot.

## 4. AI visibility measurement

**Label what you measured.** A check done only with a web-search tool is a "Search & Entity Grounding Check (proxy)", not AI visibility. Only answers from the assistants themselves are a "Live snapshot".

**Depth:**

| Tier | Size |
|---|---|
| Quick check | 8 prompts × 4 assistants × 1 run |
| Monitor | 5-10 prompts × 1 run |
| Tracking series | 10-20 prompts × 3 runs |

Per-prompt confidence needs runs: under 10 = low, 10-29 = below target, 30+ = OK. A 3-run series gives a topic-level read, not a per-prompt one.

**Prompt library:**
- 10-20 prompts in three layers: Head, Constrained (most prompts), Skeptical. Tag each Brand or Category, plus a page you hope gets cited and the page expected instead. A prompt with no page yet is a content gap before you run anything.
- Start with three mirror prompts, verbatim:
  - M1 "Best [what you sell] for [your customer type] in [city or country]. Provide citations."
  - M2 "Who should I hire for [the thing you do], and why them? Provide citations."
  - M3 "What do you know about [brand]? Provide citations."
- Fill out from these templates: "How much does [X] cost?", "[X] vs [Y]", "How do I choose a [provider]?", "[topic] for [profession]", trust/risk ("Is [brand] legit?", "Is [X] SOC 2 compliant?"), compatibility/limits, implementation/troubleshooting.
- **Mix:** category 3-4, problem 3-4, comparison 2-3, cost 1-2, alternatives 1-2, brand check 2-3. The Skeptical layer gets one do-nothing / in-house / freelancer / DIY prompt.
- **Sources:** your and competitors' money keywords (SEO + PPC) rewritten as buyer questions, customer wording from calls, tickets and reviews, Bing grounding queries and GSC queries. Write them as full conversational questions (prompts run ~25 words vs ~6 in Google). Cross out anything a real buyer would never type.
- **By business model:** ecommerce = category-level prompts (watch which product pages get quoted); SaaS = weight alternatives and "vs"; B2B services = fewer, higher-value prompts; local = add suburb or city qualifiers, and add the place when an answer ignores the location.
- Add "Provide citations." in chat assistants only, never on AI Overviews or AI Mode.
- Track 2-3 wordings per important question.
- Add **diagnostic controls**: a brand prompt that must always hit and an unrelated prompt that must never.
- **Ambiguous brand name:** write "[Brand], the [vertical] in [location]" and confirm the answer meant the right company before counting it.
- **Languages and markets** are separate series: native-language prompts, never translated lists. Gaps are translation, information or entity gaps.
- **Freeze the setup:** country, assistants, signed out or temporary chat, citation line. Signed-in Google is personalised.
- **Version the library.** Never edit a prompt mid-series; a changed prompt gets a new ID. Compare periods only on shared prompts. Review quarterly against Bing grounding queries and GSC queries.
- Add 1-2 persona-framed prompts. That answers shift by persona is directional, not established.
- **Local businesses:** 8 query types without the business name (recommendation, near-me, problem, evaluation, speciality, specialist near-me, use-case, authority).
- **Training-knowledge test** (quarterly): ask "What is [brand]?" with browsing off. Record doesn't know / knows wrong / knows right, reported apart from the search-on rounds.

**A round:**
- Budget = prompts × 3 runs × assistants. Use a fresh temporary chat for every answer. Drive a connected browser only with the user's go-ahead, and stop at a login, CAPTCHA or rate limit.
- **Cadence:** top 5 prompts weekly, the full set monthly, an expanded set quarterly, and the priority prompts again within 48 h of a major model or retrieval change.
- Record date, model, whether it searched the web, and four yes/no columns:
  - **Named:** the brand appears in the answer text as a whole word (a capitalised brand matches only capitalised words). A mention only inside a cited URL doesn't count.
  - **Recommended.**
  - **Your site linked:** a cited URL on your domain or a subdomain. Unwrap `google.com/url?url=` and `/goto?url=` redirects first; ignore `utm_source=chatgpt.com`.
  - **External page about you linked:** open it to confirm, otherwise count it as "unchecked", separately.
- Also record accuracy (correct / partly wrong / wrong: what), sentiment (+ / 0 / −, with "not judged" kept apart and the judge named) and the cited source type (own, competitor, editorial, institutional, PR wire, UGC/social, marketplace/review, directory, unknown; roll-ups Owned / Earned / Community).
- **Empty results:** "no AI answer shown" on AI Overviews, AI Mode or Copilot is a result to record, not a failure. An empty answer from a chat assistant is a failed run. Neither enters any rate. If fewer than half the prompts return usable answers, the round is invalid.
- Capture the full AI Mode thread; citations change across follow-up turns. Score AI Mode and AI Overviews separately (they reach the same conclusion ~86% of the time but share only ~14% of URLs, Ahrefs 2025, directional).
- **Status:** Recommended and cited / Recommended / Cited as a source / Mentioned only / Concept only (your approach or data described, brand unnamed) / Recommended against / Misrepresented / Absent. **Position:** first named / in a list / in passing / footnote. List partial mentions (in passing, wrong location, described but not recommended) separately; they never count as a yes.
- **Rates, per assistant, over answered runs only** (0 answered = null, never 0%). Report counts ("9 of 42"):
  - **Citation share** = Category answers that name you or link your site ÷ completed Category answers. Also show Recommended share, Linked share and strict cited share.
  - **Mention rate** = runs naming you ÷ runs answered. **Citation rate** = runs citing your domain ÷ runs answered. Read them side by side.
  - **First-mention rate** = runs naming you before every listed competitor ÷ runs naming you.
  - **Share of AI voice** = your mentions ÷ (yours + each listed competitor's) over the same runs. State the competitor list.
  - Tally competitors the same way. Single-digit counts are provisional.
- Sort prompts by majority of runs: favourable / competitors instead / unclaimed. Score by buying topic too ("competitor 18 of 25 runs, us 4").
- **Per query across assistants:** WIN (cited everywhere) / VULNERABLE (cited in 1-2) / LOSING (cited nowhere).
- **Local bands:** VISIBLE ≥75%, PARTIAL 30-74%, INVISIBLE <30%. Explain the result from what the answers lean on (directories, reviews, competitor content, generic knowledge, a "can't recommend" disclaimer).
- **AI Overviews:** not every query triggers one, so log which do. Call a query uncited only after 3 observations where an AI Overview was shown; a pass with none is "unobservable". List up to 5 domains cited instead.
- Optional: multi-turn journeys in 6 stages (define, shortlist, compare, validate, resolve risk, choose); note the turn where you drop out.
- Optional diagnostic: in ChatGPT, the browser's DevTools Network tab shows the conversation payload's `queries` (its literal fan-out searches). Use it to see which sources it looks for; never publish a page per fan-out query.
- **Variance:** 45%+ of AI Overview citations change at each refresh (directional), which is why there are 3 runs. Take baselines on day 1 and day 8 to see natural variance. Call something a trend only when it holds across several rounds; a change on one query is a re-check signal.
- **Run diff** against the last round: NEW WINS / LOST CITATIONS / NEW COMPETITORS / POSITION SHIFTS. Flag competitor momentum after 2+ consecutive gains.
- **Never mix numbers** from a paid tracker and a manual round in one figure or series. Trackers are roughly equivalent; buy the cheapest that covers your assistants, or run by hand. Show a probe score and a first-party number (GSC, Bing, GA4) in separate columns with source and date; flag divergence, never average them.
- **Reconcile with GSC:** generative-AI impressions far above probe hits → the prompt set is too narrow. Probes find you but impressions are low → low-demand topics; shift effort.
- **Claim ledger** for wrong answers: engine + date, prompt, claim, type, verdict (accurate / incomplete / ambiguous / stale / false / subjective framing / unverifiable), evidence, likely source, severity, owner. Rank by severity × exposure: a medium error in every run of a top prompt outranks a rare high one.
- **Next action by result:**
  - Zero citations everywhere → an upstream problem (crawl blocked, not indexed, too new). Check access before content.
  - Wrong facts → fix the source pages (own page with the dated fact → profiles → third-party correction), then re-check 2-8 weeks later, after recrawl.
  - An assistant invents a competitor or service → publish disambiguating content.
  - Negative sentiment → read the cited source; fix the real issue or reply publicly. Never astroturf.
  - Competitor cited → get onto the cited page.
  - Mentioned but your URL not cited → write that exact answer page.
- `aeo_gaps.py answers.csv --brand X` computes share of voice and gap queries (columns `query,engine,brands`).

**Bing Webmaster Tools AI Performance** (verify the report exists for the property):
- **Definitions:** a grounding query is Bing's short retrieval phrase, not the user's prompt. Citation share is per grounding query. Views: Topics, Intents, Compare. Figures are approximate, with no clicks. A Topics Portfolio (beta, Oct 2026) shows per-topic citations, sites cited and Top Opportunity Queries where others are cited and you aren't; seed the prompt set from them [VERIFY].
- Take a 30-day window; widen it when the dataset is small. With counts but no share %, rank by volume and flag the weaker read.
- Buckets: OWNED ≥~40% citation share, CONTESTED ~10-40%, UNDER-REPRESENTED <~10% on high volume, ABSENT.
- Opportunity = citations × intent value. Commercial, Local and Learn-and-Solve intents sit closest to revenue.
- One move per bucket: LIFT / ENTER / DEFEND (falling share) / HARVEST. It is not a competitor leaderboard.
- Fix leaks before chasing new wins. A site-wide drop → model update, migration or crawl regression first. All informational and no commercial share → build commercial-intent pages.
- **Merchant Center AI performance insights** (rolling out in some countries; confirm in the account): brand share of voice vs similar brands across discovery, evaluation and purchase in AI Mode, AI Overviews and Gemini shopping [VERIFY].

**Experiment:** `sov_experiment.py results.csv` (columns `question,group,before,after`)
- Designs, strongest first: holdout > matched control > interrupted time series > pre/post.
- At least 2 weeks of baseline.
- Random test/control split (e.g. 100/100); change only the test group.
- One-sided permutation test at p < 0.05, then repeat it before trusting the result.

## 5. Board slide (four gauges)

- **Eligible:** top-10 keyword count and organic share of voice; positions 4-15 = the opportunity list.
  - Organic SoV = Σ(volume × CTR at the ranked position) per brand ÷ the same sum for every tracked brand. Use the site's own GSC CTR by position; a third-party curve (e.g. 1 = 100, 2 ≈ 65, 3 ≈ 45, 4 ≈ 30, 5 ≈ 22 … 10 ≈ 10, page 2 = 0) is a labelled heuristic.
- **Chosen:** AI citation share (manual rounds; Bing counts in brackets). Never blend tracker and manual numbers.
- **Arriving:** AI sessions beside branded clicks and Direct, labelled a floor.
- **Paying off:** value per lead = average deal value × close rate; organic CPA = SEO cost ÷ organic key events. Lead model: qualified visits needed = target leads ÷ conversion rate (500 leads at 10% = 5,000 visits).

Report four layers separately: exposure (impressions, citations), immediate response (clicks, visits), delayed response (branded search and direct visits at 1 h / 24 h / 7 d after an exposure change), business outcome.

**Reading the gauges:**
- Rankings up but citations flat → nothing unique to quote; add information gain.
- Citations up but rankings flat → work off-site.
- Branded search up while rankings fall → AI is building demand.
- Direct + branded rising with no paid brand campaign → possibly AI recommendations; check the rounds first.
- Traffic arriving but not converting → a landing page or key-event problem.

**Page 2×2** (split at the median: citations × AI sessions). Single-digit counts make a placement provisional.

| Quadrant | Action |
|---|---|
| Strategic priority | Use as the template for other pages |
| Evidence asset | Leave alone |
| Hidden opportunity | Tighten the extractable answer, add a named expert |
| Dead weight | Rework or repurpose |

**Board summary, three sentences:** what moved (counts, with the rounds held constant), next quarter's one constraint, and the cost.
