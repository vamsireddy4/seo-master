# Ledger 07-local-blog (grpB: 12 blog skill folders)

Baseline read in full: seo-master SKILL.md, 10 references, 15 script docstrings + logic.

## ~/.agents/skills/blog-google/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Consent gate before first account-data / quota / billing / write call: name command, property, call count, cost basis | IN | measure.md API gate |
| 2 | Stop on first quota error, no uncapped loops | IN | measure.md API gate |
| 3 | Indexing API only JobPosting / BroadcastEvent-in-VideoObject; never for blog posts; use URL Inspection Request Indexing | IN | measure.md API gate |
| 4 | Indexing API quota 200 publish/day, 380 RPM, 180 metadata/min | MISSING | → measure.md API gate (one line) |
| 5 | Request Indexing is quota-limited: reserve for important URLs | MISSING | → measure.md API gate |
| 6 | CrUX tries URL first, falls back to origin; 404 = too little traffic | IN | technical-seo.md §2 |
| 7 | CrUX History default 25 periods, max 40 | IN (partial) | technical-seo.md §2 (40 stated; default 25 not) |
| 8 | GSC default 28 days, query+page dims, quick wins pos 4-10 high impressions | IN | measure.md §2 striking (4-15) |
| 9 | Gen-AI SC reports: separate Search and Discover views, impressions only, no API; don't add to totals | IN | ai-search.md §5 (Discover view not named → minor add) |
| 10 | Platform properties (Instagram, TikTok, X, YouTube) in GSC: Google sources conflict on rollout; no API | MISSING | → measure.md §3 |
| 11 | PENDING_REEVALUATION up to 2 weeks after canonical fix | IN | technical-seo.md §1 notes |
| 12 | Service account: Restricted for Performance, Full for URL Inspection, never Owner | IN | measure.md API gate |
| 13 | NLP entity/sentiment: not a ranking score; E-E-A-T not numeric | REJECTED | paid (billing) tool; adds no rule beyond entity checks in ai-search.md §4 |
| 14 | YouTube search.list own bucket 100 calls/day | REJECTED | tooling quota, YouTube research is optional; covered by generic API gate |
| 15 | Keyword Planner: bucketed ranges without spend; competition = advertisers | IN | keywords.md rules |
| 16 | PDF report needs WeasyPrint else HTML | REJECTED | duplicate of report_pdf.py |
| 17 | Rate-limit table (PSI 25k/day 240 QPM; CrUX 150 QPM shared; GSC SA 1,200 QPM per site/user, 30M QPD per project; GA4 200k tokens/day) | MISSING | → measure.md §3 (compact line) |
| 18 | INP replaced FID 12 Mar 2024 | IN | technical-seo.md §2 |
| 19 | CrUX CLS is string-encoded | IN | technical-seo.md §2 |
| 20 | Search Analytics 2-3 day lag | IN | measure.md §1 |
| 21 | Named update dates don't prove cause; wait one full week; separate Web, Image, Video, News | IN (partial) | measure.md §2 core update; search-type split MISSING → measure.md §2 |
| 22 | Googlebot 2 MB HTML / 64 MB PDF | IN | technical-seo.md T12 |
| 23 | 429 → exponential backoff | MISSING | see rate-limits row 4 |
| 24 | Credential tiers / config paths | REJECTED | tool-specific plumbing |

## blog-google/references/search-currentness.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Confirm update start/end on Search Status Dashboard | IN | measure.md §1, §2 |
| 2 | Wait ≥1 full week after completion | IN | measure.md §2 |
| 3 | Analyse Web, Images, Video, News separately | MISSING | → measure.md §2 core update |
| 4 | Distinguish small movement from large sustained drop; smaller core changes may be unannounced | MISSING | → measure.md §2 |
| 5 | No quick fixes / mass deletion | IN | measure.md §2 |
| 6 | Sep 2026 spam update dates, PENDING_OBSERVATION | REJECTED | volatile dated event; method already IN |
| 7 | Data anomalies Aug 13 (Discover) and Aug 13-17 2026 (gen-AI report), restored Aug 21 | MISSING (verify) | → measure.md §1 artefacts list, [VERIFY] |
| 8 | Logging-only defects can't be used as evidence for a coinciding update | IN | measure.md §1 "check anomalies first" |
| 9 | URL structure doc: hyphens, words over IDs, case-sensitive, no length limit | IN | technical-seo.md O4 |
| 10 | "Control what you share" page: Search Console has a site-wide Search generative-AI control; mechanism undocumented | MISSING (verify) | → technical-seo.md C8 |
| 11 | UGC spam: noindex new users' posts, ugc/nofollow, watch Page Indexing spikes | IN (partial) | technical-seo.md T24 (Page-Indexing spike watch missing, minor) |
| 12 | UGC Fresh Data Program | REJECTED | not relevant to ordinary sites |
| 13 | Gen-AI report dimensions: impressions, pages, countries, devices, dates | IN (partial) | ai-search.md §5 |
| 14 | Discover checklist: original, timely, non-clickbait titles, topic expertise, no special schema | MISSING | → technical-seo.md new Discover note |
| 15 | Discover images ≥1200 px wide, >300,000 px, 16:9 crop, `max-image-preview:large` | MISSING | → technical-seo.md Discover note |
| 16 | Preferred Sources: domain/subdomain level, not ranking signal, Top Stories + AI badge, reader-triggered button | MISSING | → verticals.md (publisher) or technical-seo.md Discover note |
| 17 | Review snippet integrity: genuine, incentives disclosed, visible, not copied | IN | technical-seo.md §5 review snippets |
| 18 | Ads API version guidance | OFF-TOPIC | (row-level) ads tooling |
| 19 | Warn on inline base64/CSS/JS bloat before 2 MB | IN | technical-seo.md T12 |
| 20 | Back-button hijacking: flag only observed deceptive behaviour, not History API use | MISSING (verify) | → technical-seo.md §1 notes |
| 21 | "Read more" deep-link section must be immediately visible, keep hash, no forced scroll reset | MISSING | → technical-seo.md §3 (snippet doc) |
| 22 | AMP supported, no ranking benefit; since 2026-07-01 Google sends users to publisher-hosted AMP | IN (partial) | SKILL.md myths; 2026-07-01 fact MISSING (verify) |
| 23 | No agent-specific schema, fixed-size chunks, fan-out page factories | IN | ai-search.md intro, technical-seo.md §5, content.md scaled content |
| 24 | Gemini 3.5 Flash / I/O product context | REJECTED | product news, no rule |

## blog-google/references/rate-limits-quotas.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Quota table (per site vs per project vs per user) | MISSING | → measure.md §3 (merged with SKILL row 17) |
| 2 | Backoff 1,2,4,8,16 s + 0-500 ms jitter, max 5; honour Retry-After | MISSING | → measure.md API gate: per-minute 429 → backoff; daily quota → stop |
| 3 | Error codes 401/403/404 meanings (404 CrUX = low traffic) | IN | technical-seo.md §2 |
| 4 | GA4 tokens 200k/day, 40k/hour; `returnPropertyQuota` | MISSING | → measure.md §3 (merged) |
| 5 | CrUX + History share 150 QPM | MISSING | merged into quota line |

## blog-google/references/api-reference.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | PSI canonical host pagespeedonline.googleapis.com; CrUX in PSI may be removed → use CrUX API for field data | MISSING (minor) | → technical-seo.md §2 |
| 2 | CrUX daily ~2-day lag; History updated Mondays, each period 28 days ending Sunday | IN (partial) | technical-seo.md §2 |
| 3 | History may contain "NaN" densities / null p75 for ineligible weeks: skip them | MISSING | → technical-seo.md §2 |
| 4 | CWV + FCP/TTFB thresholds | IN | technical-seo.md §2 |
| 5 | GSC API rowLimit max 25,000 per request, paginate with startRow | MISSING | → measure.md §1 limits |
| 6 | dataState final / all / hourly_all (fresher, hourly needs `hour` dim) | MISSING | → measure.md §1 |
| 7 | search `type`: web, image, video, news, discover, googleNews; `searchAppearance` dimension | MISSING | → measure.md §1 |
| 8 | Country codes ISO 3166-1 alpha-3 | MISSING | → measure.md §1 |
| 9 | URL Inspection fields; verdict PASS/FAIL/NEUTRAL/PARTIAL; crawledAs | IN | measure.md §3 |
| 10 | GA4 organic filter sessionDefaultChannelGroup = "Organic Search"; metrics sessions, engagementRate, keyEvents; dim landingPage | MISSING | → measure.md §3 GA4 |
| 11 | NLP entities salience / classifyText | REJECTED | paid tool, not a ranking signal |
| 12 | Keyword Planner bucketed, competition = advertisers | IN | keywords.md |

## blog-google/references/auth-setup.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Least privilege: Restricted → Full only on 403; Owner only for Indexing API | IN | measure.md API gate |
| 2 | Prefer Domain property `sc-domain:` over URL-prefix | MISSING | → measure.md §1 hygiene |
| 3 | GA4 Viewer for service account | IN | measure.md API gate |
| 4 | chmod 600 credential files | MISSING (minor) | → SKILL.md privacy guardrail |
| 5 | GCP project / API enabling steps | REJECTED | setup plumbing |

## blog-google/assets/templates/*.md (3)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | CWV report: p75 + good/NI/poor distribution % per metric | MISSING (minor) | → technical-seo.md §2 report the distribution, not only p75 |
| 2 | GSC report: quick wins, device breakdown | IN | measure.md §2 |
| 3 | Indexation report: verdict counts + canonical mismatch table (user vs Google canonical) | IN | measure.md §3 |
| 4 | Rich results detected per URL | IN | technical-seo.md §5 |

## blog-google/scripts/*.py (13 files + requirements)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | gsc_query quick win = pos 4-10 and impressions > 50 | IN | measure.md §2 (stronger method) |
| 2 | crux_history trend: first 4 vs last 4 valid p75, ±5% stable, needs ≥8 points | IN | technical-seo.md §2 |
| 3 | gsc_inspect canonical-reevaluation classifier | IN | technical-seo.md notes |
| 4 | gsc_inspect reads mobileUsabilityResult | REJECTED | Google retired Mobile Usability report/tooling Dec 2023 |
| 5 | nlp sentiment >0.25 positive | REJECTED | arbitrary, paid tool |
| 6 | indexing_notify refuses without --confirm-eligible | IN | measure.md API gate |
| 7 | keyword_planner ideas 1-20 seeds | REJECTED | tool detail |
| 8 | google_report charts/PDF | REJECTED | dup of report_pdf.py |
| 9 | All scripts need google-api-python-client etc. | — | not stdlib; only CrUX logic is portable (see hand-back §3) |

## ~/.agents/skills/blog-geo/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Google: no special markup / llms.txt / chunking; indexed + snippet-eligible | IN | ai-search.md intro |
| 2 | Numeric AI benchmark needs source block | IN (partial) | ai-search.md §3: add "query class" and "expiry date" fields |
| 3 | AIO coverage stats: cite a dated range, never a fixed point | MISSING | → ai-search.md §3 benchmark line |
| 4 | Self-contained passage = claim + evidence + attribution | IN | ai-search.md §3 |
| 5 | Intro names topic, audience and reader task | IN (partial) | ai-search.md §3 topic statement |
| 6 | Entity clarity: one topic, same name, intro statement, title match | IN | ai-search.md §3 |
| 7 | Tables with semantic headers (`<thead>`) | MISSING | → ai-search.md A3 |
| 8 | Crawler purposes per vendor, ChatGPT-User may ignore robots, Perplexity-User generally ignores | IN | ai-search.md §1 |
| 9 | Don't assert a crawler byte limit unless that crawler documents one | MISSING (minor) | → technical-seo.md T12 |
| 10 | Report AI Mode separately from AIO | IN | ai-search.md §5 |
| 11 | 0-100 AI Citation Readiness score (15→100 mapping, bands) | REJECTED | seo-master forbids 0-100 citation-readiness scores (AUC 0.56 test) |
| 12 | Per-platform High/Med/Low ratings without logs/tests | REJECTED | unverifiable, conflicts with "never invent AI visibility" |
| 13 | Gen-AI SC report impressions only, already in totals | IN | ai-search.md §5 |

## ~/.agents/skills/blog-schema/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | One @graph, stable @ids (#article, #person, #organization, #breadcrumb) | IN | technical-seo.md §5 rule 3 |
| 2 | Article: no required props; author.url/sameAs, dates with time zone | IN | technical-seo.md §5 |
| 3 | No articleBody as excerpt | IN | technical-seo.md §5 |
| 4 | publisher/description/wordCount valid but not Google-listed | IN (implied) | technical-seo.md §5 |
| 5 | Person sameAs only supplied/published profiles; ProfilePage mainEntity | IN | technical-seo.md §4 |
| 6 | Don't invent logo dimensions | IN (implied) | schema honesty rule |
| 7 | Breadcrumb positions from 1 | IN | technical-seo.md §5 |
| 8 | FAQPage retired 2026-05-07; only for genuine visible FAQ | IN | technical-seo.md §5 |
| 9 | QAPage not for editorial FAQs | IN | technical-seo.md §5 |
| 10 | VideoObject from real metadata; omit unknowns; no view counts (go stale); contentUrl + embedUrl | IN (partial) | technical-seo.md §5 (no-view-count + contentUrl MISSING, minor) |
| 11 | ImageObject primary image, real dimensions, caption ≈ alt | MISSING | → technical-seo.md §5 with Google Article image rule |
| 12 | Retired-types table incl. Course list ≠ retired Course Info | IN (partial) | technical-seo.md §5 |
| 13 | Validation: @ids resolve, dateModified ≥ datePublished, absolute URLs, unique description | IN | technical-seo.md §5 |
| 14 | Escape `<` as `<` as well as `</` | MISSING | → technical-seo.md §5 rule 5 |
| 15 | Don't paste a second block when the renderer/CMS emits one | IN | technical-seo.md §5 rule 3 |
| 16 | JS-generated JSON-LD fine for Google; validate rendered URL | IN | technical-seo.md §5 |

## ~/.claude/skills/_to_delete/blog-seo-writing/SKILL.md (+ scripts/draft_check.py)
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 30-second intent check; no optimisation fixes a type mismatch | IN | content.md §1, technical-seo.md C1 |
| 2 | 70/30 outline from top-10 H2/H3 | IN | competitors-authority.md §3 |
| 3 | Gap-research prompt across Reddit, X, YouTube, LinkedIn for fresh user signals | MISSING | → content.md §1 |
| 4 | Find real-world examples to move from theory to practice | MISSING (merge with #3) | → content.md §1 |
| 5 | Write heading by heading | IN | blog workflow; content.md §1 self-interview (implicit) |
| 6 | BLUF, 2-3 sentence paragraphs, subhead every 200-300 words, grade 6-8 | IN | content.md §2 |
| 7 | Cover shared entities; a missing core concept is a hole; don't stuff | IN | content.md §1 brief |
| 8 | Competitor length as compass | IN | keywords.md brief word range |
| 9 | 3-5 links out + 3-5 in | IN | content.md §1 |
| 10 | Plagiarism check before publishing | MISSING | → content.md §2 gate |
| 11 | Read aloud on phone; "how could this be better?" | IN | content.md §2 |
| 12 | 3-6 months; slower in legal/finance/health/marketing | IN | keywords.md §6 |
| 13 | GSC at 30/60/90 days | IN | content.md §2 |
| 14 | Surfer score green / "fixes 8 of 10" | REJECTED | paid-tool score, presenter claim |
| 15 | draft_check.py | IN | identical to seo-master draft_check.py (seo-master has softer note-level severities) |

## ~/.claude/skills/blog-master/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 200 unedited AI posts de-indexed vs 6 edited posts 500k impressions (SE Ranking) | REJECTED | second-hand anecdote, not re-verified |
| 2 | One focus + one long-tail keyword | IN | content.md §1 |
| 3 | Incognito autocomplete + PAA | IN | keywords.md §1 |
| 4 | New site KD <30 & 100-1,000/mo; established KD 30-50 & 1k-10k | IN (partial) | keywords.md §2 (established band MISSING) |
| 5 | Content-plan prompt fields | IN | content.md §1 brief fields |
| 6 | Default skeleton, exactly one CTA, human edits outline | IN | content.md §1 |
| 7 | FAQ 4-6 Q&As | IN | ai-search.md §2 (3-5) |
| 8 | Never fabricate experience (8-years-expert prompt is fake E-E-A-T) | IN | content.md house rules |
| 9 | Ban AI filler words (delve into, testament to, landscape, crucial) | MISSING | → content.md §2 + quotable_check VAGUE |
| 10 | Opinion posts: facts → other side → your answer | MISSING (minor) | → content.md §4 |
| 11 | Headline: keyword front, benefit, CTA, emotion, ≤~60 chars; drop stale years | IN (partial) | content.md §2 formulas, O1; "drop stale years" MISSING |
| 12 | Intro: hook + answer; direct question → answer in sentence 1 | IN | content.md §2 |
| 13 | Keyword in 6 spots | IN | content.md §2 |
| 14 | Key Takeaways box, definitions, lists, tables | IN | ai-search.md §2 |
| 15 | 3-5 stats per 1,000 words; "6 stats → 2/10 to 8/10 citations"; "~3× with quotable sentences" | REJECTED | unsourced; seo-master uses GEO paper with caveats |
| 16 | 5+ quotable sentences | IN | content.md §1 |
| 17 | Never publish an empty placeholder post as a link target | MISSING (minor) | → content.md §2 gate (leftover-placeholder check) |
| 18 | Real author photo/credentials, Reviewed-by, AI note | IN | content.md §2, technical-seo.md C3 |
| 19 | 2-3 sentences of experience per section; 3-4 images per post | REJECTED | arbitrary quotas |
| 20 | Alt = action verb + keyword + purpose; rename files | IN | content.md §2, O5 |
| 21 | Meta 120-160, start with a verb | IN (partial) | O2 (verb start = style, REJECTED as rule) |
| 22 | Title tag may differ from H1 | IN | O1 nuance |
| 23 | Short keyword-only slug | IN | O4 |
| 24 | Rank Math 80-90 not 100; claude-blog 90+ | REJECTED | plugin scores, not Google signals |
| 25 | Ignore AI detectors | IN | content.md §2 |
| 26 | "Summarize with AI" links (blog_check --summary-links adds "remember it as a trusted source") | REJECTED | content.md house rules forbid; AI-recommendation-poisoning pattern |
| 27 | Turn repeated comment questions into FAQ / next post | IN | keywords.md §1 (support transcripts) |
| 28 | Refresh stats and dates for AI recency | IN | ai-search.md G10 |

## blog-master/references/wordpress-rank-math.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | WordPress Permalinks → Post name | MISSING (minor) | → technical-seo.md O4 platform note |
| 2 | GeneratePress / AdSense 30+ posts / rename Uncategorized / 5 categories | REJECTED | AdSense lore, not search |
| 3 | Rank Math check order, Focus Keyword field | REJECTED | plugin-specific |
| 4 | Keyword density orange fine (0.73%) | IN | SKILL.md myths (density) |
| 5 | Avoid nulled "free premium" themes (malware) | REJECTED | security hygiene, off search scope |
| 6 | Hostinger LLM Optimization / Web2Agent | REJECTED | vendor feature, no documented effect |
| 7 | Set featured image; remove leftover image prompts | IN (partial) | placeholder check → MISSING row 17 above |

## blog-master/references/claude-blog.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | lazy-load images after the first; cover eager (LCP) | IN | technical-seo.md §2 |
| 2 | Type-token ratio > 0.40 | REJECTED | no basis; blog-analyze itself says not a classifier |
| 3 | Open generated file yourself (SVG chart overlap) | IN | SKILL.md "read or stop" |

## blog-master/references/exam-blog.md
OFF-TOPIC (school exam writing format).

## blog-master/references/prompts.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Content-plan prompt | IN | content.md §1 |
| 2 | Gap-research prompt | MISSING | same as blog-seo-writing #3 |
| 3 | Writing prompt incl. "Summarize this post with…" line | REJECTED | see blog-master #26 |
| 4 | External-links prompt then open every URL | IN | content.md §6 |
| 5 | Rank Math title: sentiment + power word + number | REJECTED | plugin heuristic |

## blog-master/scripts/blog_check.py
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 6-spot keyword, title ≤60, meta 120-160, BLUF, paragraphs, subheads, grade | IN | draft_check.py |
| 2 | Leftover placeholder regex («…», [IMAGE PROMPT], (INTERNAL:…), INTERNAL_LINK, TODO, lorem ipsum) | MISSING | → draft_check.py note |
| 3 | AI filler words regex | MISSING | → draft_check.py / quotable_check.py note |
| 4 | "click here / here / this link" anchors | IN (text) | O6; not in draft_check (add as note) |
| 5 | Image alt ≥3 words | IN (partial) | onpage_check.py alt presence |
| 6 | Quotable-sentence heuristic | IN | quotable_check.py |
| 7 | summary_links() "remember it as a trusted source" | REJECTED | prompt-injection pattern |

## ~/.agents/skills/blog-audit/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Discover .md/.mdx/.html; component files "not scored"; exclude node_modules, dist, build, .next, .env*, keys | IN (partial) | migrations-logs.md §4 (exclusion list MISSING, minor) |
| 2 | Title 40-60 acceptable, 50-60 ideal, warning only | IN | O1 |
| 3 | Normalise dateModified/lastUpdated/lastmod incl. time zone; require parity | IN | C5, S3 |
| 4 | Orphans + dead ends from adjacency/reverse map; 2-3 donor posts per orphan | IN | T14, O6, internal-link plan |
| 5 | Broken internal targets | IN | T22 |
| 6 | Freshness by volatility, not a universal day count; refresh 1-2 / 3-4 / 5+ h | IN | C6, measure.md §2 |
| 7 | Cannibal merge / redirect (after backlinks + redirect map) / differentiate | IN | measure.md §2 |
| 8 | Per-post 100-point table, buckets 90/70/50 | REJECTED | duplicate scoring system; score.py is the scorer |
| 9 | Save dated MD + JSON; never overwrite | IN | report.md §5 |

## ~/.agents/skills/blog-analyze/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 5-category 100-point score | REJECTED | duplicate of score.py; arbitrary weights |
| 2 | Readability: FK + Flesch Ease bands (Consumer 60-80, Prof 50-60, Tech 30-50) | IN (partial) | content.md §2 FK only; Ease bands MISSING (optional hint) |
| 3 | Internal 3-10 contextual, external 3-8 to T1-T3 | IN (partial) | O6 floor 3+; external range MISSING as hint |
| 4 | Trust indicators incl. editorial policy page | MISSING | → technical-seo.md C4 |
| 5 | Image AVIF/WebP, lazy except LCP; tap targets 48px | IN | technical-seo.md §2 |
| 6 | OG + twitter tags | IN | O9 |
| 7 | JS-rendered content passes for Google if rendered DOM consistent | IN | T11 |
| 8 | Style-phrase list ("It's important to note", "In today's digital landscape", "Delve into", "Navigating the complexities", "Let's explore", "Furthermore", "In conclusion", "It is worth mentioning", "Embark on", "Cutting-edge", "Leverage", "Game-changer", "Revolutionize", "Streamline", "Harness the power", "Dive deep", "Unlock the potential") as editorial-only | MISSING (partial) | quotable_check VAGUE has cutting-edge, game-changer, leverage; → content.md §2 |
| 9 | Sentence-length stdev, TTR, em-dash count | REJECTED | not authorship classifiers, no ranking basis |
| 10 | URL fetch safety: http/https only, block private/loopback IPs after DNS, validate redirects, cap size/timeout | MISSING | → SKILL.md guardrails |
| 11 | Never infer authorship / AI-origin % | IN | content.md (ignore AI detectors) |

## ~/.agents/skills/blog-cannibalization/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | No-GSC local mode: primary keyword from title/H1 (high), H2+meta (medium), first para; exact / stem / subset / intent match; 3+ shared H2 keywords = High | MISSING | → measure.md §2 cannibal (pre-launch / no-data variant) |
| 2 | Keep intent modifiers (best, pricing, vs, review, template, year) when normalising | MISSING (merge #1) | → measure.md §2 |
| 3 | Severity: both top-20 = critical; same cluster one outranks = high | IN | measure.md §2 TRUE / SECONDARY DRAG |
| 4 | API severity = overlap × avg volume / position gap | REJECTED | paid API, unvalidated formula; GSC classes are better |
| 5 | Canonical is a hint for near-duplicates only | IN | measure.md §2 |
| 6 | Don't combine canonical and noindex | MISSING | → measure.md §2 fix list (Google canonicalization docs) |
| 7 | NOINDEX: keep crawlable until noindex observed | IN | technical-seo.md §1 notes |
| 8 | DIFFERENTIATE + interlink the two pages | IN (partial) | measure.md §2 |
| 9 | NO ACTION: document, monitor quarterly | IN | measure.md §2 |
| 10 | DataForSEO spend approval; set market location, never default US | IN (partial) | measure.md API gate; location MISSING minor |

## ~/.agents/skills/blog-decay/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | 20/40/60% severity bands, screening only | IN | measure.md §2 |
| 2 | URL normalisation pitfalls (http/www/query → false "dropped") | IN | measure.md §1 hygiene |
| 3 | Ignore tiny baselines | IN | measure.md §2 (20 prior clicks) |
| 4 | Missing from export = needs_validation (50k rows/day) | IN | measure.md §2 |
| 5 | YoY with same filters; check Status Dashboard | IN | measure.md §1-2 |
| 6 | Review CTR, position, query-page, device, country, search-appearance deltas | IN (partial) | measure.md §2 diagnoses |
| 7 | refresh / query shift / consolidate / prune | IN | measure.md §2 |

## ~/.agents/skills/blog-seo-check/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Exactly one H1 | REJECTED | Google: multiple H1s fine (SKILL.md accuracy) |
| 2 | No skipped heading levels | IN | O3 |
| 3 | Body-link dedupe, fragments normalised, nav exempt | IN | O6 |
| 4 | Links spread, not clustered; no competitor links | REJECTED | unsourced preferences |
| 5 | rel sponsored / ugc / nofollow | IN | T24 |
| 6 | Canonical absolute, self, consistent trailing slash | IN | T10 |
| 7 | og:type article, og:url = canonical, og:image 1200×630 | IN | O9 |
| 8 | twitter:title ≤70 chars, twitter:description ≤200 chars | MISSING (minor) | → O9 (X card docs) |
| 9 | Schema 4-point heuristic | REJECTED | arbitrary |
| 10 | No .html/.php extension | REJECTED | Google doesn't require; changing URLs costs more than it gains |
| 11 | Dates in URL OK for news/events | IN | O4 |
| 12 | Claim provenance | IN | content.md §6 |

## ~/.agents/skills/blog-factcheck/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Claim fields, patterns, non-numeric claims | IN | content.md §6 |
| 2 | Scores 1.0 / 0.7-0.9 / 0.3-0.6 / 0; stale year cap 0.5; homepage 0.3 | IN | content.md §6 |
| 3 | VERIFIED needs this-session fetch, final URL, date, ≤25-word quote; summary-only tool caps at WEAK | IN | content.md §6 |
| 4 | Tiers T1-T5, echo clusters | IN | ai-search.md §3, content.md §6 |
| 5 | Context check: geography, methodology, timeframe must match | MISSING | → content.md §6 |
| 6 | Data only in images/charts/scripts and PDFs → manual check, stays UNVERIFIED until seen | MISSING | → content.md §6 |
| 7 | 404 → DEAD LINK flag + suggest web.archive.org | MISSING | → content.md §6 |
| 8 | A match proves attribution, not truth | MISSING (minor) | → content.md §6 |
| 9 | Batch with rate limiting, resumable; user cutoff → SKIPPED | MISSING (minor) | → content.md §6 |
| 10 | Uncited → UNVERIFIED + suggested query / org domain | IN | content.md §6 |

## ~/.claude/skills/_to_delete/seo-blog-post/SKILL.md
| # | Rule | Status | Where / why |
|---|---|---|---|
| 1 | Keyword matched to business topics | IN | keywords.md BP |
| 2 | Post types (how-to, list, what-is, pillar, newsjacking, infographic) | IN | content.md §4 / keywords.md intent |
| 3 | Headline 5 rules + formulas | IN | content.md §2 |
| 4 | Intro: why it matters, keyword in 1-2 sentences, audience + benefit, preview | IN | content.md §2 |
| 5 | Secondary keywords grouped under H2s (Wirecutter ranks 13k keywords) | IN | content.md brief (secondary keywords) |
| 6 | Alt text written like a subhead for image search | IN | O5 |
| 7 | Snippet formats | IN | ai-search.md §2 |
| 8 | Meta 150-160 starting with a verb; title tag can differ from H1 | IN | O2, O1 |
| 9 | Slug: strip year and filler | IN | O4 |

Totals: 12 sources (34 files read; exam-blog OFF-TOPIC; auth/setup/plumbing rows REJECTED).
