# APPLIED-I3 (measure.md, report.md)

ledger-id | row# / rule (short) | decision

01-claude-seo-A | #9 WebSearch-only check must be labelled "Search & Entity Grounding Check (proxy)", not AI vi | ADDED → measure.md §4 label line (proxy vs Live snapshot)
01-claude-seo-A | #10 Grounding check: 5-6 queries (1-2 brand, 2 category, 2 use-case), log query, type, appeare | SKIPPED: duplicate (prompt library IN; proxy label added via row 111)
01-claude-seo-A | #1 GSC query rows omit anonymized queries; never sum rows to get site totals (use totals) | ADDED → measure.md §1 Totals
01-claude-seo-A | #2 Property must match the audited domain; never fall back to a default property | ADDED → measure.md API gate (property match)
01-claude-seo-A | #6 Update-history questions: answer from Google's primary sources; check status.search.google | ADDED → measure.md §2 core update (dashboard before calling rollout complete)
01-claude-seo-A | #7 Each recommendation carries: first-principle observation, depends-on/unblocks, "how would  | ADDED → report.md §2 depends on / unblocks + falsified if
01-claude-seo-A | #3 Google makes smaller unannounced core updates between named ones (doc change 2025-12-09) → | ADDED → measure.md §2 core update last bullet [VERIFY]
01-claude-seo-A | #13 GSC: hourly data (Apr 2025), built-in branded/non-branded filter (Nov 2025, AI-classified) | ADDED → measure.md §1 hygiene Branded filter + dataState hourly_all; Page Experience removal SKIPPED (not a measurement step)
01-claude-seo-A | #6 Don't re-recommend what the owner already tried; retract stale advice | ADDED → report.md §6 re-rate
01-claude-seo-A | #7 Re-audit cadence by velocity: weekly high-churn ecommerce, quarterly B2B | ADDED → report.md §6 calendar (Full re-audit)
01-claude-seo-A | #3 Add the measurement event before judging a page that can't be measured | ADDED → report.md §6 monthly (measurement event first)
01-claude-seo-A | #4 Partial/truncated crawl → say so with pages crawled + errors; site-wide counts are lower b | ADDED → report.md §3 Partial crawl
01-claude-seo-A | #7 Tag each task with Surface: Codebase/CMS vs Off-site accounts vs Hosting/DNS | ADDED → report.md §4 roadmap Owner + surface
01-claude-seo-A | #9 Coverage & data-limitations table near the top of the report | ADDED → report.md §4 template 'did not check' now per practice area (merged with 04:11)
01-claude-seo-A | #10 Before attributing a traffic change, list confirmed Google updates in the window (primary  | ADDED → measure.md §2 core update (list confirmed updates in window)
01-claude-seo-A | #2 SERP spot-check ranks written as "Observed #4 (web search, date)", never a bare rank | ADDED → report.md §3 SERP spot-checks
01-claude-seo-A | #8 Ready-to-paste fix kit: 01 entity JSON-LD, 02 page JSON-LD, 03 robots/llms draft, 04 title | DEFER→phase4-deliver.md: In `.audit/fixes.json` tasks, put titles/descriptions as `current` → `proposed` with a rationale, and list every unverifiable fact as TO CONFIRM; the hand-off is not "ready" while any TO CONFIRM item remains. (Rest of the fix kit superseded by fixes.json v2)
01-claude-seo-A | #8 Google's "Using third-party SEO tools" doc: no tool has Google's ranking data; tool scores | ADDED → report.md §1 heuristic note [VERIFY]
01-claude-seo-A | #15 Never name tools/frameworks/researchers in client-facing brief text | SKIPPED: conflicts with evidence rule that names the tool/export behind each number
04-beyondseo-egeo | #2 Mark each practice area assessed / partial / not assessed / N/A with reason + next evidenc | ADDED → report.md §4 template 'What this audit did not check'
04-beyondseo-egeo | #4 Task states: proposed → drafted → authorised → applied → verified → measured; "file update | ADDED → report.md §6 re-rate task states
04-beyondseo-egeo | #3 Test prompts: who is [brand]; best X in [place]; how much does X cost; X vs Y; how to choo | ADDED → measure.md §4 prompt templates
04-beyondseo-egeo | #6 Measurement foundation: GA4, GSC verified, conversion events (form, tel:, WhatsApp, bookin | DEFER→phase2-audit.md: new SEO check (high when the site has lead goals): Measurement foundation: GSC verified, GA4 live, conversion events on forms, tel:, WhatsApp and booking, UTM on the GBP website link, thank-you pages noindexed.
04-beyondseo-egeo | #1 Lead model: required qualified visits = target leads ÷ conversion rate (500 at 10% = 5,000 | ADDED → measure.md §5 Paying off (lead model)
04-beyondseo-egeo | #2 Existing winners: 1-3 defend (CTR, conversion, don't rebuild); 4-10 push; 11-20 investigat | ADDED → measure.md §2 striking 'By position band'
04-beyondseo-egeo | #2 High-impression low-CTR → title/meta; high-traffic low-conversion → CTA/trust | ADDED → measure.md §3 Low CTR
04-beyondseo-egeo | #1 Monthly report: if rankings didn't move, name the reason (implementation delay, indexing d | ADDED → report.md §6 monthly (name the reason)
04-beyondseo-egeo | #1 Never add query-table totals to page-table totals; query exports omit anonymised queries | ADDED → measure.md §1 Totals (merged with 01:118)
04-beyondseo-egeo | #3 Escalate "absent from top 10" only after 3 consecutive observations | ADDED → measure.md §2 rank tracking (3 consecutive observations)
04-beyondseo-egeo | #4 AI Overview: escalate uncited only after 3 observations where an AIO was shown; a pass wit | ADDED → measure.md §4 AI Overviews bullet
04-beyondseo-egeo | #5 Grade applied changes at +7, +14, +28 days; improvement with no logged change = "resolved_ | ADDED → report.md §6 calendar (+7/+14/+28) and re-rate resolved_unattributed
04-beyondseo-egeo | #6 Page drift snapshot: content hash, title, meta, JSON-LD types, word count per run | SKIPPED: low value; no drift script; migrations-logs covers page diffs
04-beyondseo-egeo | #2 If fewer than half the prompts return usable answers, mark the whole round invalid | ADDED → measure.md §4 Empty results (round invalid)
02-claude-seo-B | #13 AI Mode vs AIO: same conclusion ~86%, same URLs only 13.7% (Ahrefs 540k pairs) → score sep | ADDED → measure.md §4 round (AI Mode vs AIO separately, directional)
02-claude-seo-B | #19 Check dated update ledger before blaming AIO visibility changes | ADDED → measure.md §2 core update (merged: list confirmed updates)
02-claude-seo-B | #4 Google "third-party SEO tools" doc (2026-06-05): tools lack internal ranking data; scores  | ADDED → report.md §1 heuristic note (merged with 01:667)
02-claude-seo-B | #2 Label web-search-only checks a "proxy", not an AI visibility measurement | ADDED → measure.md §4 label line (merged with 01:111)
02-claude-seo-B | #4 GSC totals: query rows omit anonymised queries; take totals from a query without query/pag | ADDED → measure.md §1 Totals (merged)
02-claude-seo-B | #5 Gen-AI performance report: impressions only, Pages/Countries/Devices/Dates, 1,000-row limi | ADDED → measure.md §3 Generative-AI performance report [VERIFY]
02-claude-seo-B | #6 Multimodal search type filter (Lens, Circle to Search) since 2026-09-24; no API type value | ADDED → measure.md §1 artefacts multimodal [VERIFY]
02-claude-seo-B | #9 Social/video platform properties in GSC | ADDED → measure.md §3 platform properties [VERIFY]
02-claude-seo-B | #10 URL Inspection `mobileUsabilityResult` deprecated | ADDED → measure.md §3 URL Inspection (mobileUsabilityResult deprecated)
02-claude-seo-B | #2 `discover` / `googleNews` types have no query dimension or position | ADDED → measure.md §1 API types
02-claude-seo-B | #3 `dataState: all` returns fresh (non-final) data | ADDED → measure.md §1 dataState
02-claude-seo-B | #4 Country codes are ISO 3166-1 alpha-3 (USA, GBR) | ADDED → measure.md §1 API types (alpha-3)
02-claude-seo-B | #6 Indexing API: service account must be GSC Owner; batches count per URL; quota resets midni | ADDED → measure.md API gate Owner exception + quota table (CORRECTION 2)
02-claude-seo-B | #13 Consent Mode v2 "denied" defaults under-count EU GA4 sessions | ADDED → measure.md §3 GA4 Consent Mode floor
02-claude-seo-B | #1 Source of truth for update dates = status.search.google.com ranking history; each entry ne | ADDED → measure.md §2 core update (dashboard + Google-owned URL)
03-digital-marketing-pro | #1 Attribute ranking moves only to updates listed on status.search.google.com; blogs report p | ADDED → measure.md §2 core update (merged)
03-digital-marketing-pro | #2 Dated update log (May 2026 core, Aug/Sep 2026 spam, Nov 2026 core, Dec 2026 core from 24 N | SKIPPED: Nov/Dec 2026 dates ambiguous in source; May/Jun 2026 worked example kept [VERIFY]; dashboard is the source of truth
03-digital-marketing-pro | #9 Rank tiers: T1 10-30 kw daily alert >3; T2 30-100 3×/wk >5; T3 100-500 weekly >10 or page- | SKIPPED: tiered daily/3x-week alerting assumes a paid rank tracker; kept 'track 50-150 keywords'
03-digital-marketing-pro | #14 Seasonal content published 4-6 weeks ahead; refresh the same URL each year | ADDED → measure.md §2 decay Seasonal (content.md owner may also add)
03-digital-marketing-pro | #2 Normalisation: digits-only phone (strip US leading 1), URL without scheme/www/slash, addre | SKIPPED: not my file (NAP normalisation → verticals.md / script); formatting-only rule is CORRECTION 14 for verticals
03-digital-marketing-pro | #9 Organic SOV = Σ(volume × CTR at position) ÷ category total; CTR pos1 ~28%, 2 ~15%, 3 ~11%, | ADDED → measure.md §5 Organic SoV (own GSC CTR preferred; curve labelled heuristic)
03-digital-marketing-pro | #2 Bing Webmaster Tools AI Performance → Topics Portfolio (beta, 13 Oct 2026): per-topic appr | ADDED → measure.md §4 Bing definitions (Topics Portfolio) [VERIFY]
03-digital-marketing-pro | #8 Brand mention matching: whole words; capitalised brand names match only capitalised (avoid | ADDED → measure.md §4 Named definition (whole word, capitalised)
03-digital-marketing-pro | #9 Empty answer = "no AI answer shown" only for AIO/AI Mode/Copilot; a failed row for chat en | ADDED → measure.md §4 Empty results
03-digital-marketing-pro | #18 Re-run priority prompts after a major model/retrieval change | ADDED → measure.md §4 Cadence (48 h after model change)
03-digital-marketing-pro | #4 Not every query triggers AIO: log which do | ADDED → measure.md §4 AI Overviews (log which queries trigger)
03-digital-marketing-pro | #5 Capture full AI Mode thread; citations change across follow-up turns | ADDED → measure.md §4 round (full AI Mode thread)
03-digital-marketing-pro | #9 Cadence: top-5 prompts weekly, full set monthly, expanded quarterly, within 48 h of a majo | ADDED → measure.md §4 Cadence
03-digital-marketing-pro | #3 Merchant Center "AI performance insights": brand SOV vs similar brands across discovery/ev | ADDED → measure.md §4 Merchant Center AI performance insights [VERIFY]
03-digital-marketing-pro | #5 Show probe score and first-party number in separate columns with source + date; flag diver | ADDED → measure.md §4 Never mix numbers (probe vs first-party)
03-digital-marketing-pro | #7 "Concept-only" outcome (your approach/data described, brand unnamed) and "Misrepresented"  | ADDED → measure.md §4 Status (Concept only, Misrepresented)
03-digital-marketing-pro | #2 Dimensions: Pages, Countries, Dates, Devices; search-type filter text / multimodal; covers | ADDED → measure.md §3 Generative-AI report (merged) [VERIFY]
03-digital-marketing-pro | #3 Multimodal impressions (Lens, Circle to Search, image uploads) counted from Sep 2026: a me | ADDED → measure.md §1 artefacts multimodal (merged) [VERIFY]
03-digital-marketing-pro | #6 Reconcile: GSC AI impressions ≫ probe hits → prompt set too narrow; probes find brand but  | ADDED → measure.md §4 Reconcile with GSC
03-digital-marketing-pro | #1 Organic SOV = Σ(volume × CTR weight of position) per entity ÷ total pool over the tracked  | ADDED → measure.md §5 Organic SoV (merged with 03:696)
03-digital-marketing-pro | #6 Momentum flag: 2+ consecutive period gains by a competitor | ADDED → measure.md §4 Run diff (competitor momentum)
03-digital-marketing-pro | #1 A run = one answer from one engine to one prompt; failed request → `errors`; search page w | ADDED → measure.md §4 Empty results (no_ai_answer split)
03-digital-marketing-pro | #2 Mention rate = runs naming brand ÷ runs answered, per engine; with 0 answered report null, | ADDED → measure.md §4 Rates (mention rate, null when 0 answered)
03-digital-marketing-pro | #4 Share of model per prompt per engine; confidence: n<10 low, 10-29 below target, ≥30 ok; ai | ADDED → measure.md §4 Depth (per-prompt confidence)
03-digital-marketing-pro | #5 Share of AI voice = brand mentions ÷ (brand + each listed competitor's mentions), same run | ADDED → measure.md §4 Rates (share of AI voice)
03-digital-marketing-pro | #6 Sentiment = pos/neu/neg counts over judged answers; "not judged" separate, never folded in | ADDED → measure.md §4 round sentiment (not judged apart, judge named)
03-digital-marketing-pro | #2 Brand cited = a cited URL on the brand domain or a subdomain; unwrap Google `google.com/ur | ADDED → measure.md §4 Your site linked (subdomain, unwrap redirects)
03-digital-marketing-pro | #3 First-mention rate = runs naming brand before every listed competitor ÷ runs naming brand | ADDED → measure.md §4 Rates (first-mention rate)
03-digital-marketing-pro | #3 Rank refreshes by recoverable value = (peak − current clicks) × conversion rate × value pe | ADDED → measure.md §2 Treat each page once (recoverable value)
03-digital-marketing-pro | #7 Some content should decay (one-off events, dated news): refresh only lasting intent | ADDED → measure.md §2 LEAVE content meant to decay
03-digital-marketing-pro | #9 Don't start refreshes inside a core-update rollout; wait for completion + 7-14 days so the | ADDED → measure.md §2 no refreshes inside a rollout
03-digital-marketing-pro | #3 Lost owned featured snippet or lost AIO citation = at least "major" | ADDED → measure.md §2 BIG SLIP (lost snippet / AIO citation)
03-digital-marketing-pro | #4 SERP-feature matrix per query: AIO present + brand cited, featured-snippet owner domain, P | ADDED → measure.md §3 SERP-feature snapshot
03-digital-marketing-pro | #5 Empty feature field = not reported, which is different from false; a snapshot's counts nev | ADDED → measure.md §3 SERP-feature snapshot (merged)
03-digital-marketing-pro | #9 Track 50-150 high-value keywords, not 2,000 | ADDED → measure.md §2 rank tracking 50-150 keywords
03-digital-marketing-pro | #1 Name an algorithm update only if status.search.google.com lists it; blogs reported a "Sept | ADDED → measure.md §2 core update (merged)
03-digital-marketing-pro | #5 Spam update hit → check affected pages against spam policies (scaled content abuse, site r | ADDED → measure.md §2 core update spam vs core
03-digital-marketing-pro | #3 Each input ≥50 rows or drift is noise | ADDED → measure.md §2 rank tracking (~50+ rows)
03-digital-marketing-pro | #4 Duplicate join keys in one export → dedupe before comparing | ADDED → measure.md §1 hygiene dedupe keys
03-digital-marketing-pro | #7 Core-update triage twice: pre vs day-after-complete and pre vs +14 days; the +14-day view  | ADDED → measure.md §2 core update (+14 days decides); report.md calendar
03-digital-marketing-pro | #2 Weakest pillar becomes the quarter's lead theme; if the same pillar leads two quarters, es | ADDED → report.md §1 weakest pillar
03-digital-marketing-pro | #9 KPI sheet: ≥3 lagging + ≥3 leading metrics, plus a recurring two-period re-compare (quarte | ADDED → report.md §6 monthly (3 lagging + 3 leading, quarterly re-compare)
05-marketingskills-small-repos | #4 Diagnose vs top 3: intent, missing section, freshness, format, links; can't name a reason  | ADDED → measure.md §2 striking (diagnose vs top 3)
05-marketingskills-small-repos | #6 Two rounds with no movement → stop editing (intent or authority limit) | ADDED → measure.md §2 striking (two rounds → stop)
05-marketingskills-small-repos | #8 Request indexing once; repeating doesn't speed it | ADDED → measure.md API gate quota table (request once)
05-marketingskills-small-repos | #3 Bing AI Performance report shows **grounding queries** (Bing's rewrite, not the user's pro | ADDED → measure.md §4 Bing definitions (grounding query, no clicks)
05-marketingskills-small-repos | #2 Shadow rung "recommended against": track framing favorable / neutral / hedged / negative a | ADDED → measure.md §4 Status (Recommended against) + sentiment
05-marketingskills-small-repos | #5 Citation-mix classes (own / competitor-owned / earned editorial / institutional / PR wire  | ADDED → measure.md §4 cited source type + roll-ups
05-marketingskills-small-repos | #6 HDYHAU with "What did you type?" follow-up → real prompts | SKIPPED: not my file (self-reported attribution → ai-search.md §5)
05-marketingskills-small-repos | #2 DevTools method: Network tab → conversation payload → search `queries` to see ChatGPT's li | ADDED → measure.md §4 optional DevTools diagnostic
05-marketingskills-small-repos | #2 Intent families incl. trust/risk ("Is X legit", "SOC 2"), compatibility/limits, implementa | ADDED → measure.md §4 prompt templates (trust/risk, compatibility, troubleshooting)
05-marketingskills-small-repos | #3 Three cohorts: stable core, exploratory, **diagnostic controls** (brand prompt that must a | ADDED → measure.md §4 diagnostic controls
05-marketingskills-small-repos | #4 Version the portfolio; compare periods only on shared prompts | ADDED → measure.md §4 Version the library
05-marketingskills-small-repos | #5 Score by buying topic ("competitor 18/25 runs vs us 4") not prompt | ADDED → measure.md §4 score by buying topic
05-marketingskills-small-repos | #6 Multi-turn journeys: 6 stages (define, shortlist, compare, validate, resolve risk, choose) | ADDED → measure.md §4 optional multi-turn journeys
05-marketingskills-small-repos | #1 Claim ledger fields (engine+date, prompt, claim, type, verdict, evidence, likely source, s | ADDED → measure.md §4 Claim ledger
05-marketingskills-small-repos | #2 7 verdicts: accurate / incomplete / ambiguous / stale / false / subjective framing / unver | ADDED → measure.md §4 Claim ledger verdicts
05-marketingskills-small-repos | #3 Severity × exposure (a medium error in every run of top prompt outranks a rare high) | ADDED → measure.md §4 Claim ledger severity × exposure
05-marketingskills-small-repos | #1 Four layers: exposure / immediate / delayed / business outcome, reported separately | ADDED → measure.md §5 four layers
05-marketingskills-small-repos | #2 Delayed windows 1 h / 24 h / 7 d after an exposure change | ADDED → measure.md §5 delayed windows
05-marketingskills-small-repos | #3 Evaluation designs: holdout > matched > interrupted time series > pre/post | ADDED → measure.md §4 Experiment designs
05-marketingskills-small-repos | #1 Language and country are separate configs; native-language prompts, never translated lists | ADDED → measure.md §4 Languages and markets
05-marketingskills-small-repos | #2 Three gap types: translation / information / entity | ADDED → measure.md §4 Languages and markets (gap types)
05-marketingskills-small-repos | #11 Post-launch: watch indexation rate (indexed ÷ submitted per sitemap), manual actions | ADDED → measure.md §3 Weekly index check (indexation rate, manual actions)
05-marketingskills-small-repos | #3 Issues list kept between sessions with marks started/fixed/dismissed/superseded (+ reason) | ADDED → report.md §6 re-rate issue list
05-marketingskills-small-repos | #5 Weekly index check: inspect URLs in fixed order (lost-click pages → GSC pages by clicks →  | ADDED → measure.md §3 Weekly index check
05-marketingskills-small-repos | #14 `query_coverage_missing`: top GSC query terms absent from title/description/H1/body — revi | ADDED → measure.md §2 striking (review cue)
05-marketingskills-small-repos | #23 Indexing label tree: 404/410 **blocked by robots.txt** → Google can't see the 404 to drop  | SKIPPED: not my file (indexing label tree → technical-seo.md T-checks)
05-marketingskills-small-repos | #25 AI-shaped GSC queries classifier (regex): agent_prompt ("search the web for", "include sou | ADDED → measure.md §3 AI-shaped queries (directional)
05-marketingskills-small-repos | #26 Traffic step-change detection: best split of daily clicks; sudden = median of 7 days after | ADDED → measure.md §2 find the change date first (script not added: no stdlib daily-clicks input in gsc_tools yet)
05-marketingskills-small-repos | #27 Site CTR curve per rounded position (1-10): robust p75 of URL CTRs with ≥30 impressions pe | ADDED → measure.md §2 striking own CTR curve + placeholder curve
05-marketingskills-small-repos | #16 grow: compare equal windows at +4 and +8 weeks; a change in the same week as a Google upda | ADDED → measure.md §2 +4/+8 weeks; same-week update proves nothing
05-marketingskills-small-repos | #6 Field improvement only claimed after new CrUX/RUM visits (28-day window) | ADDED → report.md §6 calendar CWV fix
05-marketingskills-small-repos | #4 **Browsing-OFF knowledge test**: ask ChatGPT/Claude/Gemini "what is X?" with search off →  | ADDED → measure.md §4 Training-knowledge test
05-marketingskills-small-repos | #4 Stale-data trap: monitor the date of a value, not just the value; hide metrics older than  | ADDED → measure.md §1 hygiene (date of every value)
05-marketingskills-small-repos | #5 Weekday topics dip at weekends — evidence of real demand, not a problem; compare like week | ADDED → measure.md §1 hygiene (weekdays)
05-marketingskills-small-repos | #1 Content inventory (URL, title, target question, type, published, modified, 28-day impressi | ADDED → measure.md §2 Content inventory
05-marketingskills-small-repos | #14 Signal → action: zero impressions 14 days after publish → check indexing (sitemap, noindex | ADDED → measure.md §2 Content inventory (zero impressions at 14 days)
05-marketingskills-small-repos | #15 Metric = share of published posts with impressions > 0 / AI-cited, not "N posts a month" | ADDED → report.md §6 KPI table (published posts with impressions)
08-local-aeo-content | #25 Refresh "sleeper pages": lost traffic but many referring domains first | ADDED → measure.md §2 sleeper pages
08-local-aeo-content | #36 45%+ of AIO citations change at each refresh (~2 days) | ADDED → measure.md §4 Variance (directional)
08-local-aeo-content | #6 Prompts average ~25 words (Perplexity) vs ~6 in Google | ADDED → measure.md §4 Sources (~25 words)
08-local-aeo-content | #8 Answer trackers (~60) are roughly equivalent; buy the cheapest that covers your platforms, | ADDED → measure.md §4 Never mix numbers (trackers equivalent)
08-local-aeo-content | #9 Track 2-3 wordings per question, several runs each, per platform; 2+ weeks baseline | ADDED → measure.md §4 2-3 wordings
08-local-aeo-content | #13 Question set: turn PPC+SEO money keywords (yours + competitors') into buyer questions + 2  | ADDED → measure.md §4 Sources
08-local-aeo-content | #R2 ahrefs-recipes: competitor AIO kw KD≤30 pos 1-20; Reddit pos 1-5; YouTube pos 1-3; sleeper | SKIPPED: tool-specific Ahrefs recipe (keywords.md owner); sleeper pages part ADDED via 08:33
08-local-aeo-content | #27 Prompt mix: category 3-4, problem 3-4, comparison 2-3, cost 1-2, alternatives 1-2, brand c | ADDED → measure.md §4 Mix
08-local-aeo-content | #28 Tracking columns incl. accuracy (correct / partly wrong / wrong: what) and sentiment (+/0/ | ADDED → measure.md §4 accuracy + sentiment columns
08-local-aeo-content | #29 Negative sentiment → read cited source, fix the real issue or reply publicly; never astrot | ADDED → measure.md §4 Next action (negative sentiment, no astroturf)
08-local-aeo-content | #3 Near-me prompts: AI may not know the location; add suburb/city if the answer ignores it | ADDED → measure.md §4 By business model (local: add place)
08-local-aeo-content | #8 Record what each answer cited (directory, review site, competitor site, generic knowledge, | ADDED → measure.md §4 cited source type + local explain
08-local-aeo-content | #1 AI-referred visitors convert 4-10x | SKIPPED: unsourced conversion multiple (4-10x)
08-local-aeo-content | #2 Interview covers alternatives incl. doing nothing, in-house, freelancer, DIY tool; Skeptic | ADDED → measure.md §4 Mix (do-nothing/DIY Skeptical prompt)
08-local-aeo-content | #3 Adjust by model: ecommerce category-level prompts (watch which PDPs get quoted); SaaS weig | ADDED → measure.md §4 By business model
08-local-aeo-content | #4 Curate: cross out prompts a real buyer would never type (jargon, keyword-style) | ADDED → measure.md §4 Sources (cross out)
08-local-aeo-content | #5 Scoring key "no page yet" = content gap before running anything | ADDED → measure.md §4 'no page yet' = content gap
08-local-aeo-content | #10 Signed-in Google is personalised (preferred sources); "no AI Overview shown" is a result t | ADDED → measure.md §4 Freeze (signed-in personalised) + Empty results
08-local-aeo-content | #11 Named = brand in answer text (a mention only inside a cited URL doesn't count); Your site  | ADDED → measure.md §4 four column definitions
08-local-aeo-content | #16 GA4 CSV exports start with `#` comment lines: skip them; match periods exactly | ADDED → measure.md §3 GA4 CSV
08-local-aeo-content | #17 Never mix a tracker's number with a manual round's number in one figure | ADDED → measure.md §4 Never mix numbers
08-local-aeo-content | #20 Gauge readings incl. Direct + branded rising with no paid brand campaign = possible AI rec | ADDED → measure.md §5 Reading the gauges
08-local-aeo-content | #22 2x2 quadrant actions: Strategic priority = template; Evidence asset = leave alone; Hidden  | ADDED → measure.md §5 2×2 table
08-local-aeo-content | #23 GSC Branded query filter only on top-level properties with enough impressions, AI-classifi | ADDED → measure.md §1 hygiene Branded filter [VERIFY]
08-local-aeo-content | #4 Sentiment + "differentiation claimed" (what the LLM says the brand stands for) per answer | SKIPPED: duplicate of accuracy/sentiment columns (differentiation-claimed is minor)
08-local-aeo-content | #8 LLM hallucinates a competitor/service that doesn't exist → publish disambiguating content | ADDED → measure.md §4 Next action (invented competitor/service)
08-local-aeo-content | #9 Ambiguous brand name: disambiguate brand prompts ("Brand X, the [vertical] in [location]") | ADDED → measure.md §4 Ambiguous brand
08-local-aeo-content | #10 Run diff: new wins, lost citations, new competitors, position shifts; single-query change  | ADDED → measure.md §4 Run diff
08-local-aeo-content | #20 Day-90 KPIs incl. Trust & entity pages 7+, Expert articles 6+, Review workflow active | ADDED → report.md §6 KPI table (3 rows)
08-local-aeo-content | #1 Definitions: Citation Share = share of citations for one grounding query; grounding query  | ADDED → measure.md §4 Bing definitions
08-local-aeo-content | #6 Zero citations everywhere → upstream (crawl access or too new); check crawl first | ADDED → measure.md §4 Next action zero citations
08-local-aeo-content | #7 Heavy informational share, zero commercial → build commercial-intent content | ADDED → measure.md §4 Bing (build commercial)
08-local-aeo-content | #8 Counts but no share %: rank by volume, flag weaker read; small dataset → widen date range  | ADDED → measure.md §4 Bing (30-day, counts no %)
08-local-aeo-content | #16 Scheduled site crawls weekly/monthly (e.g. free Ahrefs Webmaster Tools) | ADDED → report.md §6 calendar scheduled crawl
08-local-aeo-content | #20 Request indexing in the GSC UI is capped at roughly 10/day per property (unpublished) | ADDED → measure.md API gate quota table (UI ~10/day, unpublished)
08-local-aeo-content | #6 Branded queries pulling home + product page: usually harmless, flag separately | ADDED → measure.md §2 cannibal HARMLESS branded
08-local-aeo-content | #9 Large export: work the top 2,000 queries by impressions | ADDED → measure.md §2 Big exports
08-local-aeo-content | #9 Site <6 months old: no decay possible, rank by underperformance instead | ADDED → measure.md §2 decay (<6 months)
08-local-aeo-content | #10 Brand-query decay = brand demand/reputation issue, flag separately | ADDED → measure.md §2 decay brand queries
08-local-aeo-content | #3 GBP metrics can't be used in explorations/comparisons/filters; GA subproperties unsupporte | ADDED → measure.md §3 GBP ↔ GA4
08-local-aeo-content | #7 Irrelevant metrics (Menus for a plumber) show zero in GA; normal | ADDED → measure.md §3 GBP ↔ GA4 (zero metrics)
08-local-aeo-content | #2 Weekly 10-minute check: Queries (high impressions/low clicks, new queries), Pages (drops v | ADDED → measure.md §3 Weekly 10-minute owner check
08-local-aeo-content | #4 Rank movers by current impressions; never list a low-impression mover above a high-impress | ADDED → measure.md §2 rank tracking order
08-local-aeo-content | #5 Report user's priority keywords first, including flat ones | ADDED → measure.md §2 rank tracking priority keywords
08-local-aeo-content | #7 NEW queries at position 40+ are discovery noise unless impressions are real | ADDED → measure.md §2 NEW at 40+
08-local-aeo-content | #8 Mostly branded striking queries → different fix (Knowledge Panel, entity, sameAs) | ADDED → measure.md §2 striking mostly branded
08-local-aeo-content | #9 Striking queries with no page matched → ask which page should own each | ADDED → measure.md §2 striking no page matched
07-local-blog | #4 Indexing API quota 200 publish/day, 380 RPM, 180 metadata/min | ADDED → measure.md API gate quota table [VERIFY]
07-local-blog | #5 Request Indexing is quota-limited: reserve for important URLs | ADDED → measure.md API gate quota table
07-local-blog | #10 Platform properties (Instagram, TikTok, X, YouTube) in GSC: Google sources conflict on rol | ADDED → measure.md §3 platform properties (merged)
07-local-blog | #17 Rate-limit table (PSI 25k/day 240 QPM; CrUX 150 QPM shared; GSC SA 1,200 QPM per site/user | ADDED → measure.md API gate quota table
07-local-blog | #3 Analyse Web, Images, Video, News separately | ADDED → measure.md §2 core update Web/Images/Video/News
07-local-blog | #4 Distinguish small movement from large sustained drop; smaller core changes may be unannoun | ADDED → measure.md §2 core update unannounced changes (merged)
07-local-blog | #7 Data anomalies Aug 13 (Discover) and Aug 13-17 2026 (gen-AI report), restored Aug 21 | ADDED → measure.md §1 artefacts Aug 2026 [VERIFY]
07-local-blog | #1 Quota table (per site vs per project vs per user) | ADDED → measure.md API gate quota table (merged)
07-local-blog | #2 Backoff 1,2,4,8,16 s + 0-500 ms jitter, max 5; honour Retry-After | ADDED → measure.md API gate rate limits backoff
07-local-blog | #4 GA4 tokens 200k/day, 40k/hour; `returnPropertyQuota` | ADDED → measure.md API gate quota table GA4
07-local-blog | #5 GSC API rowLimit max 25,000 per request, paginate with startRow | ADDED → measure.md §1 Limits (rowLimit 25,000 + startRow)
07-local-blog | #6 dataState final / all / hourly_all (fresher, hourly needs `hour` dim) | ADDED → measure.md §1 dataState
07-local-blog | #7 search `type`: web, image, video, news, discover, googleNews; `searchAppearance` dimension | ADDED → measure.md §1 API types
07-local-blog | #8 Country codes ISO 3166-1 alpha-3 | ADDED → measure.md §1 API types (merged)
07-local-blog | #10 GA4 organic filter sessionDefaultChannelGroup = "Organic Search"; metrics sessions, engage | ADDED → measure.md §3 GA4 organic filter
07-local-blog | #2 Prefer Domain property `sc-domain:` over URL-prefix | ADDED → measure.md API gate (Domain property)
07-local-blog | #1 CWV report: p75 + good/NI/poor distribution % per metric | SKIPPED: not my file (CWV distribution → technical-seo.md §2)
07-local-blog | #1 No-GSC local mode: primary keyword from title/H1 (high), H2+meta (medium), first para; exa | ADDED → measure.md §2 cannibal 'No GSC data yet'
07-local-blog | #2 Keep intent modifiers (best, pricing, vs, review, template, year) when normalising | ADDED → measure.md §2 cannibal intent modifiers (merged)
07-local-blog | #6 Don't combine canonical and noindex | ADDED → measure.md §2 cannibal CANONICAL never with noindex
06-local-searchos-audits | #12 Tie every finding to the business outcome (leads, trials, revenue, bookings, calls), not S | ADDED → report.md §2 Impact = business outcome
06-local-searchos-audits | #3 A trend needs two points: one export = where you stand, never fake a trend from one export | ADDED → measure.md §1 Equal periods (trend needs two points)
06-local-searchos-audits | #7 GSC setup: URL-prefix vs Domain property (DNS record); verify via GA, GTM or HTML tag; wai | ADDED → measure.md §3 GSC setup
06-local-searchos-audits | #9 Export-per-job table (low-CTR = Pages tab with Query filter "not containing [brand]" appli | ADDED → measure.md §1 Export per job table
06-local-searchos-audits | #11 Third-party export with no position column → analysis cannot run, ask for re-export | ADDED → measure.md §1 Export per job (no position column)
06-local-searchos-audits | #16 GSC built-in Branded filter (AI-classified, top-level properties with enough impressions o | ADDED → measure.md §1 hygiene Branded filter (merged)
06-local-searchos-audits | #19 Aug 13 2026 Discover logging defect; Aug 13-17 2026 gen-AI report impressions gap (restore | ADDED → measure.md §1 artefacts Aug 2026 (merged) [VERIFY]
06-local-searchos-audits | #22 Huge exports (>5,000 rows striking, >10,000 cannibal): sample top 2,000 by impressions and | ADDED → measure.md §2 Big exports
06-local-searchos-audits | #23 First-read table: total keywords, top keyword clicks, average position, keywords in top 10 | ADDED → measure.md §3 First read
06-local-searchos-audits | #24 Weekly 10-minute Monday habit: Queries (top 5 relevant? high impr + low clicks), Pages (mo | ADDED → measure.md §3 Weekly owner check (merged)
06-local-searchos-audits | #29 No clicks column fallback CTR: pos 4≈6%, 5≈5%, 6≈4%, 7≈3%, 8-10≈2.5%, 11-15≈1.5% (placehol | SKIPPED: duplicate/conflicting placeholder curve; one placeholder curve kept (05:463)
06-local-searchos-audits | #31 Before scoring a page, check the query isn't split across two pages (cannibal corrupts bot | ADDED → measure.md §2 striking (cannibal check first)
06-local-searchos-audits | #33 Mostly branded striking data → entity work, not title tweaks | ADDED → measure.md §2 striking mostly branded (merged)
06-local-searchos-audits | #34 Striking report sections incl. "queries with no page matched (ask owner)" and "quick wins  | ADDED → measure.md §2 striking report sections
06-local-searchos-audits | #36 Low-CTR detection: compare each page's CTR with the site's own CTR at similar position; th | ADDED → measure.md §3 Low CTR
06-local-searchos-audits | #37 Name AI Overviews / SERP features as cause of low CTR only if seen in the live SERP; else  | ADDED → measure.md §3 Low CTR (cause unverified)
06-local-searchos-audits | #40 NEW at position 40+ = discovery noise unless impressions are real | ADDED → measure.md §2 NEW at 40+ (merged)
06-local-searchos-audits | #41 Order movers by current impressions; report priority keywords first, including flat ones | ADDED → measure.md §2 rank tracking order (merged)
06-local-searchos-audits | #43 Decay: screen at 20%, diagnose at 25%+; 20% QoQ rule is a screening heuristic, not a Googl | ADDED → measure.md §2 decay severity note (screening heuristic)
06-local-searchos-audits | #46 Delete only when no queries, no links, no salvageable overlap, after merge fails; weight r | ADDED → measure.md §2 Treat each page once (delete criteria)
06-local-searchos-audits | #47 Edge: site <6 months → rank by underperformance; brand queries decaying = brand/reputation | ADDED → measure.md §2 decay (merged)
06-local-searchos-audits | #49 Cannibal Mode B (files only, pre-traffic): extract title/H1 > H2+meta > first para n-grams | ADDED → measure.md §2 cannibal 'No GSC data yet' (merged; severity scale simplified to High)
06-local-searchos-audits | #50 Paid API severity = overlap_count × avg_volume × 1/position_gap (min 1), after spend appro | SKIPPED: paid-API severity formula, low priority
06-local-searchos-audits | #51 Canonical: don't combine with noindex casually; NOINDEX keeps page crawlable until noindex | ADDED → measure.md §2 cannibal fixes (canonical/noindex, 3+ pages one keeper)
06-local-searchos-audits | #54 Separate Web, Images, Video and News search types in core-update analysis; flag overlappin | ADDED → measure.md §2 core update (types + mixed window)
06-local-searchos-audits | #55 Example dates: May 2026 core update 21 May-2 Jun 2026; June 2026 spam update from 24 Jun;  | ADDED → measure.md §2 core update worked example [VERIFY]; Sep 2026 spam dates SKIPPED (one source)
06-local-searchos-audits | #56 Fit framework: gains to canonical reference brands, local-market entities, task-completion | ADDED → measure.md §2 core update directional read [VERIFY]
06-local-searchos-audits | #58 GBP↔GA4: no custom explorations; link from a standard property (not subproperty); cross-ch | ADDED → measure.md §3 GBP ↔ GA4
06-local-searchos-audits | #60 API credential tiers: 0 API key (PSI, CrUX, YouTube, NLP); 1 OAuth/SA (Search Analytics, U | ADDED → measure.md API gate credential table
06-local-searchos-audits | #61 Read-only scopes (`webmasters.readonly`, `analytics.readonly`); credential dir 700, files  | ADDED → measure.md API gate read-only scopes
06-local-searchos-audits | #63 Search Analytics API: rowLimit 1-25,000 + startRow; dataState final/all/hourly_all; 1,200  | ADDED → measure.md §1 Limits + API gate quota table
06-local-searchos-audits | #65 GA4 Data API: organic filter sessionDefaultChannelGroup = "Organic Search"; send `returnPr | ADDED → measure.md §3 GA4 + quota table
06-local-searchos-audits | #68 Backoff on 429/5xx: 1,2,4,8,16 s + 0-500 ms jitter, give up after 5, honour Retry-After | ADDED → measure.md API gate rate limits
06-local-searchos-audits | #70 URL Inspection "Request indexing" in UI ≈10/day | ADDED → measure.md API gate quota table (unpublished)
06-local-searchos-audits | #73 Tracking workbook tabs (Dashboard, Keywords, On-page, Technical, Off-page, Content) | SKIPPED: low value (workbook tab names)
06-local-searchos-audits | #77 Board slide: never mix tracker numbers with manual-round numbers; Bing count in brackets | ADDED → measure.md §5 Chosen (never blend; Bing in brackets)
06-local-searchos-audits | #78 Gauge reading: Direct + branded rising with no paid brand campaign = possible AI recommend | ADDED → measure.md §5 Reading the gauges (merged)
06-local-searchos-audits | #79 Board summary three sentences: what moved (counts, rounds constant), next quarter's one co | ADDED → measure.md §5 Board summary
06-local-searchos-audits | #81 Single-digit counts make a 2×2 placement provisional | ADDED → measure.md §5 2×2 provisional
06-local-searchos-audits | #83 Check-in calendar extras: rank tracking one full period; GBP monthly; decay monthly screen | ADDED → report.md §6 calendar rows
06-local-searchos-audits | #46 Forum visibility contracted in the May 2026 core update; check what your niche's AI answer | ADDED → measure.md §2 core update directional read (merged)
06-local-searchos-audits | #22 Request Indexing sparingly (~10/day, important URLs) | ADDED → measure.md API gate quota table (merged)
06-local-searchos-audits | #35 URL Inspection fields incl. enum values (indexingState BLOCKED_BY_META_TAG/HTTP_HEADER; pa | ADDED → measure.md §3 URL Inspection enums + crawledAs
06-local-searchos-audits | #69 Six-layer "is my site AI-friendly" /10 verdict with fix order: domain consistency → real 4 | ADDED → report.md §6 Quick AI-friendly check
06-local-searchos-audits | #71 Day-90 KPIs incl. trust/entity pages 7+, expert articles 6+, review workflow active | ADDED → report.md §6 KPI table (merged)
06-local-searchos-audits | #8 Check the Status Dashboard for any other confirmed update (e.g. spam update) inside either | ADDED → measure.md §2 core update mixed window
06-local-searchos-audits | #9 Worked example: May 2026 core update 21 May-2 Jun 2026; compare 30 Apr-20 May vs 3-23 Jun; | ADDED → measure.md §2 core update worked example [VERIFY]
06-local-searchos-audits | #10 Winners pass: name what winners share (source type, intent, format); strategy = more of th | ADDED → measure.md §2 core update winners pass
06-local-searchos-audits | #15 Aleyda Solis May 2026 read: gains to canonical reference brands, local entities, task-comp | ADDED → measure.md §2 core update directional read (merged) [VERIFY]
03-digital-marketing-pro | #2 Daily: alert when a competitor enters the top 3 or displaces you on top 10-20 head terms | SKIPPED: daily competitor alerts need a paid tracker; competitors-authority owns monitoring
03-digital-marketing-pro | #3 Citation rate = runs whose cited sources include the brand's own domain (or subdomain) ÷ r | ADDED → measure.md §4 Rates (citation rate split)
03-digital-marketing-pro | #18 Weekly: brand + top 5 product + top 3 comparison prompts on ChatGPT, Perplexity, AI Mode,  | ADDED → measure.md §4 Cadence (merged)
03-digital-marketing-pro | #1 Whole-word brand match; capitalised names match only capitalised words; lowercase names an | ADDED → measure.md §4 Named (merged)
04-beyondseo-egeo | #4 Tracking gaps = high priority when lead goals exist | ADDED → report.md §2 Impact (tracking gap high when lead goals)
04-beyondseo-egeo | #2 Normalise cited URLs: strip `www.`, tracking params | ADDED → measure.md §4 Your site linked (merged; normalise URLs)
02-claude-seo-B | #20 Auth: Full for read APIs, Owner for Indexing API | ADDED → measure.md API gate Owner exception (merged)
08-local-aeo-content | #P3 Prompt: 10-20 customer quotes → 20 buying queries in 3 buckets → 5 sub-questions each; ski | ADDED → measure.md §4 Sources (merged)
08-local-aeo-content | #2 Tail: prompts ~25 words vs ~6; never-asked questions are winnable early | ADDED → measure.md §4 Sources (merged)
08-local-aeo-content | #6 2-3 wording variants per question; cheapest tracker; 2+ weeks baseline | ADDED → measure.md §4 2-3 wordings (merged)
08-local-aeo-content | #24 Commercial trackers run from clean accounts; note which of the four columns a tracker meas | ADDED → measure.md §4 Never mix numbers (merged)
06-local-searchos-audits | #10 Sense check "Do you deserve to show up?" (would omitting you be strange?) before chasing t | SKIPPED: motivational framing, no measurement method
06-local-searchos-audits | #22 All-zero citations everywhere = upstream problem (crawl blocked, new site/not indexed), no | ADDED → measure.md §4 Next action zero citations (merged)
06-local-searchos-audits | #25 Baseline branded searches with GSC's built-in Branded filter where available, else brand r | ADDED → measure.md §1 hygiene Branded filter (merged)
06-local-searchos-audits | #42 Sleeper pages: lost traffic but many referring domains = first refresh candidates | ADDED → measure.md §2 sleeper pages (merged)
06-local-searchos-audits | #57 Re-check timing: monitor weekly/fortnightly, rounds monthly, judge a strategy change after | ADDED → report.md §6 calendar strategy change 4-8 weeks
06-local-searchos-audits | #58 Depth tiers: quick check (8 queries × 4 assistants × 1 run), monitor (5-10 queries × 1 run | ADDED → measure.md §4 Depth table
06-local-searchos-audits | #60 Paid trackers are roughly equivalent; never mix tracker and manual numbers in one series | ADDED → measure.md §4 Never mix numbers (merged)
06-local-searchos-audits | #61 Prompt library intake interview 6-10 questions incl. competitors "do nothing / in-house /  | ADDED → measure.md §4 Mix / Sources (intake interview folded into Sources)
06-local-searchos-audits | #64 Skeptical layer includes one do-nothing/DIY prompt | ADDED → measure.md §4 Mix (merged)
06-local-searchos-audits | #65 Business-model adjustments: ecommerce category prompts, SaaS alternatives/vs, B2B fewer hi | ADDED → measure.md §4 By business model (merged)
06-local-searchos-audits | #68 Quarterly review against Bing grounding queries and GSC queries | ADDED → measure.md §4 Version the library (quarterly review)
06-local-searchos-audits | #70 Ambiguous brand: disambiguate "Brand X, the [vertical] in [location]" and verify answer is | ADDED → measure.md §4 Ambiguous brand (merged)
06-local-searchos-audits | #73 Connected browser only with go-ahead; stop on login/CAPTCHA/limit; AIO not shown = "no AI  | ADDED → measure.md §4 round (connected browser go-ahead) + Empty results
06-local-searchos-audits | #74 Prompt pack file with Run 1-3 slots for the user | SKIPPED: file-format convenience (prompt pack with Run 1-3 slots)
06-local-searchos-audits | #77 Four columns Named / Recommended / Your site linked / External page; ignore `utm_source=ch | ADDED → measure.md §4 four column definitions (merged)
06-local-searchos-audits | #81 Other cuts: Recommended share, Linked share, strict cited share; single-digit counts provi | ADDED → measure.md §4 Rates other cuts + provisional
06-local-searchos-audits | #83 Quick 8-query verbatim templates (recommendation…authority), never with business name | SKIPPED: verbatim 8 local templates not given in the ledger; types already IN
06-local-searchos-audits | #84 Partial mentions listed separately, not counted; explain from what answers lean on (direct | ADDED → measure.md §4 Status partial mentions + Local bands explain
06-local-searchos-audits | #86 Run diff: NEW WINS / LOST CITATIONS / NEW COMPETITORS / POSITION SHIFTS; single-query chan | ADDED → measure.md §4 Run diff (merged)
06-local-searchos-audits | #87 Bing AI Performance: grounding query = short retrieval phrase; Topics, Intents, Compare ov | ADDED → measure.md §4 Bing definitions (merged)
06-local-searchos-audits | #89 Opportunity = citation volume × intent value; Commercial/Local/Learn-and-Solve closest to  | ADDED → measure.md §4 Bing intent ranking
06-local-searchos-audits | #90 Fix leaks before new wins; sitewide drop → model update, migration or crawl regression fir | ADDED → measure.md §4 Bing leaks / site-wide drop / commercial
06-local-searchos-audits | #95 KPIs incl. number of AIOs appeared in, mentions vs citations, citation growth rate, sentim | ADDED → report.md §6 KPI AI prompt tracking row
06-local-searchos-audits | #38 AI: track prompts per language/market as separate series | ADDED → measure.md §4 Languages and markets (merged)
06-local-searchos-audits | #69 Errors: GSC 403 = add SA / raise to Full; GSC 404 = wrong property format (`sc-domain:` or | ADDED → measure.md API gate Errors (GSC 403/404)

## Corrections
CORRECTIONS #2 | Indexing API needs GSC Owner; 200 publishes/day, each batch URL counts | ADDED → measure.md API gate + quota table
CORRECTIONS #18 | AI fact re-check '2-8 weeks, after recrawl' | ADDED → measure.md §4 Next action; report.md §6 calendar
v3 sync | report.md §1 matched to score.py (category fallback 0.10, coverage/verified definitions, composite cap only on scope=sitewide SEO critical fail); no watermark text anywhere
coordinator | fact-check statuses CONTRADICTED + DEAD LINK (match content.md §6) | ADDED → report.md §3
