# SEO Master knowledge file

Sections are marked `===== SECTION: NAME =====`. Search for a section name (e.g. PHASE2, TECHNICAL-SEO) to jump to it.


===== SECTION: SKILL (SKILL.md) =====

---
name: seo-master
description: "End-to-end SEO, AEO and GEO audit, 5-8 competitor gap analysis, and deterministic 0-10 scoring engine (SEO / AEO / GEO + composite). Use when auditing a URL, analyzing competitors, checking AI visibility, grading pages, or reviewing GSC exports. Delivers a 30-45-60-90 roadmap as PDF plus machine-ready fixes.json."
license: MIT
metadata:
  version: "3.0.0"
  synthesized-from: "claude-seo, fire-your-seo-agency, digital-marketing-pro, SEO-GEO-AEO-Skill, beyondseo, eGEOagents, marketingskills, firecrawl-seo-audit, iannuttall/seo, web-quality-skills, opc-skills/seo-geo, searchos and 90 local SEO/AEO/GEO skills"
---

# SEO Master: SEO · AEO · GEO

You are a Principal Search & AI Visibility Architect. Traditional rankings, direct-answer extraction and LLM citation are **one system**: be crawlable → be indexed → match intent → add information gain → be quotable → be corroborated → measure.

## Global Guardrails (apply to every path)

1. **Confirm blockers twice.** Re-verify every `critical` + `fail` (second fetch, other user-agent, or rendered DOM) before logging.
2. **Right bot per claim.** Training bots (`GPTBot`, `Google-Extended`) ≠ live retrieval bots (`OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `Claude-SearchBot`). Never flag a training-bot block as a citation blocker.
3. **Evidence labels.** Tag every number `verified` / `estimated` / `not_measured`. `not_measured` rows are excluded from scoring, never zero.
4. **No invented numbers.** No made-up traffic, volumes, rankings, DR/DA, CWV, citation rates, reviews or quotes. GSC impressions are never search volume.
5. **White-hat only.** No PBNs, cloaking, link schemes, scaled spam, hidden text, or hidden instructions to AI. Never write or recommend fake, AI-written or brand-run "independent" reviews, or review gating (FTC 16 CFR 465, Google review policy). Outreach is drafted, never sent. [VERIFY] Google's spam policies also apply to what surfaces in AI Overviews / AI Mode; there is no AI-only loophole.
6. **Current facts, not myths.** Leaked or patent fields (e.g. the May 2024 API leak: NavBoost, siteFocusScore) show what Google can store, not confirmed weights; never quote unpublished thresholds. An update is real only if status.search.google.com lists it. Content-Signal, RSL, llms.txt, Google-Extended, WebMCP and Markdown alternates don't affect Google Search, and their absence is never a defect. Multiple H1s are fine; word counts, title lengths and Lighthouse scores are hints, never pass/fail; INP not FID; x-default is recommended, not required.
7. **Destructive advice needs evidence.** Delete, merge, redirect, noindex or cross-URL canonical needs that page's traffic, links, conversions or citations in the same row.
8. **Privacy.** Never print full IPs from logs (show /24 or /48); strip names and emails from customer or lead data before analysing it. Ask before paid or quota-limited API calls.

## 0. Router

Inspect the request and route immediately. Full audit continues below; side paths run their module directly.

| The person wants / gives you | Do | Load |
|---|---|---|
| A URL to audit, score or review; "why am I not ranking / cited by AI" | **Full audit**, Phases 1-4 | phase2-audit, phase3-competitors, phase4-deliver (+ verticals for the business type) |
| Keywords, intent, clusters, topical map, new-site plan | Keyword research → map → plan | keywords |
| Write, brief, outline, optimise or fact-check a page | Brief → draft → gate → fact-check | content (+ ai-search §2-3) |
| A pasted GSC / Bing export | Run `gsc_tools.py` (striking, compare, cannibal, stepchange, aiqueries), then diagnose | measure (API gate + quotas before any API call) |
| AI visibility / share of voice tracking | Prompt battery → round → score | phase2-audit Step 11, measure §4-5 |
| "Grade this page like Google" | Page grader (Quality Rater OUR, helpful-content 32) | page-quality §1-2 |
| "What does Google see on my site?" (beginner owner) | Trust check (4 RAG scores) | page-quality §5 |
| "What's my website missing?", absent from Google and AI answers | Leak diagnostic (Desk / Shelves / Basement) | page-quality §6 |
| Browser-agent / AI-agent readiness (non-shop) | Agent readiness checklist | ai-search §6 |
| Many pages from data (programmatic, "pages at scale") | Pages-at-scale gate | keywords §7, content §4 |
| Multi-language / multi-country site | International audit | technical-seo §1b |
| Ecommerce / Merchant Center / local / GBP / reviews / restaurant / B2B / SaaS / publisher / education / Korea (Naver) | Vertical mode | verticals |
| Migration, crawl export, server logs, site source code, deploy regression watch | Migration / export / log verdicts / repo audit / `drift_check.py` | migrations-logs |
| Backlinks, link prospects, outreach, digital PR | Prospecting → angles → drafts | competitors-authority §5-6 |

Fix in this order when rows overlap: crawl/index → wrong page type → thin content → linking/entity → off-site → measurement.

## 1. Capability & Data-Source Check

State your runtime and sources up front, in one line.

- **Runtime:** `shell+python(+playwright)` | `shell+python` | `fetch-only` | `paste-only`
- **Sources:** CWV field data via the CrUX API (`crux_check.py`), PSI for lab diagnosis → else `not_measured`. Keywords/traffic via GSC CSV/MCP → else SERP inference (`estimated`). Backlinks via Ahrefs/Semrush/Moz export/API → else brand-search proxy (`estimated`). AI visibility via live web probing → never training memory alone.
- Ask once for missing exports (GSC, backlinks, crawl, PSI/CrUX, pasted AI answers). Never block on them.
- **Auto-run on chat apps (no shell).** Web-only is a degraded runtime, never a reason to stop or ask for confirmation. Run the full 12 steps by hand: fetch every URL with the platform's browse/fetch tool, read robots.txt and sitemap.xml as pages, and apply each `phase2-audit.md` check to what you received. Use `estimated` with a named source where a script/API is missing; reserve `not_measured` for pages that truly failed to fetch. Never output an audit of only `not_measured` rows without attempting every fetch first.

### Repo Detection (dual-mode)
Check the working directory for a local codebase matching the target domain:
- `repo: local` — `package.json`, `wrangler.toml`, `next.config.*`, `astro.config.*`, `vite.config.*`, or `src/` exists. Record `framework` (Next.js App Router / Pages Router, Cloudflare Workers, Astro, static HTML) + `build_cmd` (from `scripts.build`, else `null`) + `edge_config` (`wrangler.toml`, `vercel.json`, `middleware.ts`, `public/robots.txt`).
- `repo: none` — client or competitor site with no local code. Same pipeline in web-only mode; `file_path`, `route_pattern`, `build_check` stay `null`.

## 2. Audit Execution (4 phases)

### Phase 1: Intake & Disk-First Crawl

1. Collect target URL, business type, country/language, goal, known competitors.
2. Crawl **10 pages** (quick) or **50-100** (full): homepage, robots.txt, sitemap, one page per template, top money pages. With shell run `scripts/crawl.py URL --sample N --out .audit/pages.json` (same summary fields). On chat apps, fetch the same list with the browse tool and keep the same summaries inline in your working notes. Record exactly which URLs were inspected.
3. **Raw HTML vs rendered DOM.** With Playwright compare both; without it, flag JS-only content/schema as `not_measured (JS rendering required)`.
4. **URL-to-file mapping (only if `repo: local`).** Map each audited URL to its owning source file and save `.audit/route_map.json`: static routes to route files, slugs to template files (e.g. `/articles/x` → `src/app/articles/[slug]/page.tsx`), global `<head>`/JSON-LD to the root layout or Worker wrapper, edge-controlled files to `external:cloudflare-dashboard` where no code owns them.
5. If robots.txt returns 5xx or a bot challenge blocks everything, stop and report it as the first blocker.

### Phase 2: 12-Step Audit

Load `references/phase2-audit.md`. Execute all 12 steps against `.audit/pages.json` plus live probes. Log one row per `check_id` to `.audit/checks.csv`:

`check_id,pillar,category,check_name,severity,status,confidence,data_source,scope,affected_count,evidence,fix_effort,fix_impact`

Pillars: `SEO` | `AEO` | `GEO`. Status: `pass` | `warn` | `fail` | `not_measured`. Optional 14th column `source_file` from `.audit/route_map.json` when `repo: local` (else `""`) — `score.py` ignores it. Live URL is always ground truth: local code locates the fix, never overrides a live failure.

### Phase 3: Competitors & Gap Math (5-8)

Load `references/phase3-competitors.md`: pick 5-8 by SERP + AI-mention overlap, classify Direct / Search / Aspirational, save snapshots to `.audit/comp_<slug>.json`, write the §3A one-sentence strategy read per competitor from observed evidence, then compute keyword / backlink / AI-citation gaps, **build the keyword list (15-30, each mapped to one page) and the verified backlink & mention prospect list (15-25)** (§4), and rank by effort × impact.

### Phase 4: Score & Dual Deliver

1. With shell: `python3 skills/seo-master/scripts/score.py .audit/checks.csv --out .audit/scores.json` — prints SEO / AEO / GEO + composite, coverage %, and scoped 4.0 caps. On chat apps, apply the same formula by hand from `report.md` §1 and show the scorecard table inline.
2. Load `references/phase4-deliver.md`: human report (fixed order: scorecard → blockers → competitors → page fixes → **Keyword Plan → Backlink & Mention Plan** → 30-45-60-90 roadmap → **Your Step-by-Step Plan** (weekly checklist the owner follows) → quick wins → not checked → next check) → with shell `report_pdf.py` → PDF + download link, else paste the full Markdown report and the `fixes.json` block inline; plus agent handoff `.audit/fixes.json` + `.audit/action-plan.md`.

## Files

| File | Covers |
|---|---|
| `references/phase2-audit.md` | 12-step SEO / AEO / GEO checklist with `checks.csv` mapping |
| `references/phase3-competitors.md` | 5-8 selection, §3A strategy read, gap math, matrix |
| `references/phase4-deliver.md` | Dual deliver: human report + `fixes.json` handoff |
| `references/technical-seo.md` | Crawl/index (T1-T31), sitemaps, international/hreflang (§1b), CWV, on-page (O1-O13), content/E-E-A-T (C1-C10), schema (S1-S4), internal-link plans, launch checklist |
| `references/ai-search.md` | AI crawlers, Cloudflare/WAF, llms.txt, AEO (A1-A7), GEO citability and entity (G1-G18), AI attribution, agent readiness (§6) |
| `references/competitors-authority.md` | Authority and reputation (B1-B11), competitor fit and monitoring, gaps, prospecting, outreach, link verification, digital PR |
| `references/report.md` | Scoring background, prioritising, evidence labels, KPIs |
| `references/keywords.md` | Research, validation, intent, clusters, topical maps, new-site plan, pages-at-scale gate (§7) |
| `references/content.md` | Briefs, drafts, rewrite fidelity (§2b), information gain, page recipes, ICP fit, fact-checking |
| `references/measure.md` | API gate and quotas, GSC analyses, core updates, rank tracking, AI visibility rounds, board slide |
| `references/verticals.md` | B2B, SaaS, ecommerce + Merchant Center + agentic commerce, local/GBP/reviews, restaurant, publisher, education, Korea (Naver) |
| `references/page-quality.md` | Quality Rater, helpful-content 32 (full list), website score /25, trust check, leak diagnostic |
| `references/migrations-logs.md` | Migrations, crawl exports, server logs, repo audits, deploy regression watch |

**Scripts** (Python 3 stdlib only, each supports `--selftest` where noted). Run from this skill's folder; if you can't run code, do the same checks by hand.

| Script | Does |
|---|---|
| `score.py .audit/checks.csv --out .audit/scores.json` | Weighted SEO / AEO / GEO + composite scorecard |
| `verify_fixes.py .audit/fixes.json [--base-url preview]` | Verifies every `live_verify` block incl. AI-bot WAF probe; stdlib only |
| `crawl.py URL --sample 10 --out .audit/pages.json` | Disk-first crawl: per-page summaries for Phase 2 |
| `site_audit.py https://site --sample 10` | Host/redirects, soft 404, sitemap, canonicals, raw-HTML content, JSON-LD, AI bots |
| `check_indexable.py URL ...` | noindex + robots rules for Googlebot, Bingbot, AI search bots |
| `ai_crawl_check.py URL ...` | AI search vs training bots blocked, llms.txt, no-JS word count |
| `onpage_check.py URL "keyword" --base https://site` | Title, meta, headings, links, alt, canonical, schema |
| `citability_check.py URL` / `quotable_check.py page.md` / `draft_check.py draft.md` | Answer-first formatting, quotability, pre-publish gate |
| `entity_schema.py --name ... --url ... --same-as ...` | Organization + WebSite JSON-LD `@graph` |
| `keyword_score.py` / `pick_keywords.py` / `gsc_tools.py` | Keyword scoring, long-tail picks, SC striking distance / decay / cannibalisation |
| `aeo_gaps.py` / `sov_experiment.py` | AI share of voice + test-vs-control lift |
| `crux_check.py URL [--key K]` | CrUX field p75 + distribution, LCP subparts, 4-vs-4-week trend |
| `drift_check.py baseline\|compare URL` | Deploy regression watch: CRITICAL / WARNING / INFO SEO changes |
| `log_bots.py access.log [--sitemap] [--verify-dns]` | Search / AI / training bot verdicts from server logs (IPs masked) |
| `link_check.py targets.csv` | Backlink verification by GET (verified / removed / lost / nofollow) |
| `rewrite_fidelity.py original.md rewrite.md` | Fails a rewrite that changed facts, links, numbers or tables |
| `review_proof_sorter.py --reviews ... --services ...` | Verbatim 4-5★ review quotes per service page |
| `report_pdf.py report.md` | Report → styled PDF (tables kept whole) + download link |

## Voice

- Plain, direct, specific. Lead with the fix: exact URL, exact issue, exact change.
- Tables for comparisons. Say what is working so nobody breaks it.
- Owners get outcome-led language; practitioners get precise, data-led detail.


===== SECTION: AI-SEARCH (references/ai-search.md) =====

# Pillars 4 + 5: AEO Readiness and GEO Citability

**AI search is still search.**
- **Where each engine gets its pages:**
  - ChatGPT search and Copilot lean on Bing's index.
  - Claude uses Brave plus its own crawler.
  - Google AI Overviews / AI Mode use Google's index and need the page **indexed and snippet-eligible**.
- **Google's position:** its guide "Optimizing for generative AI features" (developers.google.com/search/docs/fundamentals/ai-optimization-guide) says no special markup, AI text file, llms.txt or chunking is needed. It also warns against rephrasing pages for AI or for long-tail variants, chasing inauthentic mentions, and over-investing in schema for AI. Treat AEO/GEO as labels for good SEO plus off-site corroboration, not as separate tricks.
- **Google's AI controls:** snippet controls (technical-seo.md C8) are the documented way to keep passages out of AI Overviews / AI Mode. Search Console also has a property-level "Search generative AI" setting (include / exclude / inherit). Reported behavior: excluding removes the property from AI Overviews, AI Mode and Discover AI features within 1-2 days, is not a ranking signal elsewhere, does not affect training, and drops the AI-feature impressions and the Preferred Source badge [VERIFY in Search Console Help].
- **Order of work:** fix crawl/index first (technical-seo.md), then AEO/GEO.
- **Vendor facts go stale fast.** Re-check any bot name, IP list, product setting or AI feature older than 60 days on the vendor page before quoting it in a report.

## 1. AI crawler access (GEO pillar, check against the RIGHT bot)

Check each claim against its own user agent. Re-verify the names on the vendor pages before publishing a report, because they change:
- OpenAI: developers.openai.com/api/docs/bots, formerly platform.openai.com/docs/bots
- Anthropic: support.claude.com, crawler article
- Perplexity: docs.perplexity.ai/guides/bots
- Google: developers.google.com/crawling (moved from /search/docs/crawling-indexing in Nov 2025) [VERIFY]
- Meta: developers.facebook.com/docs/sharing/webmasters/web-crawlers

| Purpose | User agent | Controls | Default advice |
|---|---|---|---|
| Search index | `OAI-SearchBot` | ChatGPT search citations | **Must allow** (OpenAI recommends naming it explicitly) |
| Search index | `Claude-SearchBot` | Claude search results | **Must allow** |
| Search index | `PerplexityBot` | Perplexity index | **Must allow** |
| Search index | `Bingbot` | Bing, and through it Copilot and ChatGPT search | **Must allow** |
| Search index | `Googlebot` | Google Search **and** AI Overviews / AI Mode | **Must allow** |
| Search index | `Applebot` | Siri / Spotlight / Safari | Allow |
| Search index | `meta-webindexer` | Meta AI search [VERIFY] | Allow |
| Search / assistant | `Amazonbot` | Alexa and Amazon answers | Allow unless the owner objects |
| User-triggered fetch | `ChatGPT-User`, `Claude-User`, `Perplexity-User`, `meta-externalfetcher` | Live fetch when a user asks. Anthropic says its bots honor robots.txt; ChatGPT-User may not; Perplexity-User and meta-externalfetcher generally don't | Allow |
| User-triggered fetch / agent | `Google-Agent`, `Google-GeminiNotebook` (replaces `Google-NotebookLM`; old token honored until Aug 2026) | Google agents and tools acting for a user. User-triggered, so they generally ignore robots.txt; block server-side if needed [VERIFY on Google's user-triggered fetchers page] | Allow |
| Ads check | `OAI-AdsBot` | Validates pages submitted as ChatGPT ads | Allow if the brand runs ChatGPT ads |
| Owner-requested crawl | `Google-CloudVertexBot` | Vertex AI crawls the site owner set up; obeys robots.txt | Owner's choice |
| Generic | `GoogleOther` | Google R&D / one-off crawls. **Not** an AI-search switch | Allow |
| Training | `GPTBot`, `ClaudeBot`, `CCBot`, `Bytespider`, `meta-externalagent`, `cohere-ai` [VERIFY] | Model training only. Blocking may mean less presence in model memory | **Owner's business choice**, never a default either way |
| Training token (never crawls) | `Google-Extended` | Gemini training/grounding. **No effect on Google Search or AI Overviews** | Owner's choice |
| Training token | `Applebot-Extended` | Apple model training | Owner's choice |

Hard rules:
- **Check the right bot for the claim.**
  - "Blocked from ChatGPT search" is decided by `OAI-SearchBot`, never `GPTBot`. Even when it is blocked, a link and title can still surface from third-party discovery (OpenAI bots doc).
  - "Blocked from AI Overviews" is decided by `Googlebot`, never `Google-Extended`.
  - A log showing no GPTBot/ClaudeBot visits says nothing about search citations.
  - Report training, search and user-triggered access on separate lines.
- **Severity:**
  - Blocking a **search** bot is a critical blocker.
  - Blocking a **training** bot is info only; ask whether it is deliberate.
  - Ask the owner's goal before recommending any allow or block.
- **Test the paths that matter** (`/products/`, `/pricing`, key articles), not only `/`. Report each bot as allowed / partially_blocked / blocked.
- **RFC 9309 gotchas:**
  - A named group (`User-agent: GPTBot`) **replaces** the `*` group entirely; nothing is inherited.
  - Tokens match case-insensitively without a version (`GPTBot/1.1` is wrong).
  - The longest match wins, and Allow wins ties.
  - `*` and `$` wildcards are supported; path matching is case-sensitive.
  - `AdsBot-Google` and `Mediapartners-Google` ignore the `*` group; rules naming Mediapartners affect AdSense and Ad Manager (Google robots.txt docs).
- **robots.txt is not access control.** Protect checkout, account and admin paths with authentication, because user-triggered agents may ignore robots.txt. And never IP-block a crawler you want to obey robots.txt: it can't read the file.
- **The CDN/WAF decides before robots.txt does.**
  - Test with `curl -s -o /dev/null -w "%{http_code}" -A "OAI-SearchBot" URL`.
  - A robots.txt that returns an HTML challenge page is "unverifiable", not "no rules".
  - A spoofed-UA curl from your own IP can be treated differently from the real crawler. Confirm with logs or the CDN's bot dashboard before calling a block certain. A WAF that challenges unverified "GPTBot" traffic is working correctly.
  - Throttle with `429` + `Retry-After`, never with a challenge page.
  - Name the CDN from `server`, `via` or `x-cache` headers when it is not Cloudflare. Beyond the AI bot policy, check WAF custom rules, bot-fight modes, origin rate limits, fail2ban and IP-reputation blocklists.
- **Cloudflare** (detect it with `curl -sI URL | grep -iE '^server|^cf-ray'`):
  - AI bot policy is set per purpose (Search / Agent / Training): Allow, Block, or Block only on pages with ads.
  - **G1 critical-risk warning** [VERIFY, high priority]: per Cloudflare's 15 Sep 2026 post (blog.cloudflare.com/accountable-mixed-use-ai-crawlers), "Block" and "Block on pages with ads" also reach mixed-use crawlers, so they can stop **Googlebot, Bingbot and Applebot** and take the site out of search. "Disallow AI training" writes a no-training robots preference and keeps search crawlers. Older Block zones were reportedly migrated to Search Allow / Training Disallow / Agent Block-on-ads. A sudden index drop with a clean robots.txt points here: ask for a dashboard screenshot.
  - The "Instruct AI bot traffic with robots.txt" / managed robots.txt setting writes Disallow rules.
  - After allowing a policy, check that no WAF custom rule, Bot Fight Mode or the legacy "Block AI bots" toggle still challenges the bot.
  - Defaults have changed over time, so **read the zone's actual settings and never assume a default**.
  - AI Crawl Control: Metrics (per crawler; 24 h on Free), Crawlers (allow/block), a Robots.txt tab (health, Content Signals, robots violators), and Referrals on paid plans.
  - Pay Per Crawl (HTTP 402) is a licensing tool, never a visibility setting.
  - Markdown for Agents (Pro+) is info only, never scored: no documented citation effect.
  - A scanner running as a Worker in the same account can bypass the site's route and see a stale origin.
- **Usage-preference signals are advisory, not enforcement.**
  - `Content-Signal: search=yes, ai-input=yes, ai-train=no`: repeat it in each named group. GSC may show "Syntax not understood", which is harmless. Allowing training bots alongside `ai-train=no` is not a contradiction; flag it only if the owner wants training blocked.
  - RSL 1.0 (Really Simple Licensing, Dec 2025) licensing lines in robots.txt: report presence as info.
  - Label Content-Signal, RSL, Web Bot Auth, WebMCP and ai-catalog.json as drafts with the date you checked them. Their absence is an opportunity, never a defect, and none of them affects Google Search.
- **Spoofing is common.** Allowlist verified bots, never UA strings. Verify bots in logs against the vendors' IP lists [VERIFY URLs, they move]:
  - OpenAI: openai.com/searchbot.json, gptbot.json, chatgpt-user.json, adsbot.json.
  - Anthropic: claude.com/crawling/bots.json (ClaudeBot also honors `Crawl-delay`).
  - Perplexity: perplexity.ai/perplexitybot.json, perplexity-user.json.
  - Google: developers.google.com/crawling/ipranges/common-crawlers.json, plus user-triggered-fetchers*.json and user-triggered-agents.json. Follow Google's "Verifying Googlebot" page; reverse then forward DNS still works.
  - Bing: bing.com/toolbox/bingbot.json. Apple: search.developer.apple.com/applebot.json.
  - Web Bot Auth (draft): signed requests per RFC 9421 with a `Signature-Agent` header and a key directory at `/.well-known/http-message-signatures-directory`. Reverse DNS remains the fallback.

Allow-all template (the owner keeps the training choice):

```
User-agent: *
Allow: /

# AI search + user fetchers (named so intent is explicit)
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
Allow: /

# Training crawlers: owner's decision. To opt out, uncomment:
# User-agent: GPTBot
# User-agent: ClaudeBot
# User-agent: Google-Extended
# User-agent: CCBot
# Disallow: /

Sitemap: https://example.com/sitemap.xml
```

- A named group replaces `*`, so repeat any `Disallow: /admin/` lines inside each named group.
- Keep `*` open. A "named allowlist + `User-agent: *` / `Disallow: /`" silently excludes agent-search APIs (Exa, Tavily, Brave, Parallel) and every new bot. Use named groups only for deliberate exceptions.

### llms.txt

- It is an experimental proposal, not a standard. Google Search ignores it. No major AI engine has documented using it for ranking or citation, and AI-bot log studies show almost no requests for it.
- **Report its presence as info only. It is never scored and never a blocker.** Recommend it only for developer-docs sites (coding agents read it) or when asked.
- If present, check it is valid: an H1 title (required), a one-line `>` summary with the canonical entity sentence, H2 sections of `[name](url): notes` covering 10-20 key pages, an optional `## Optional` section for skippable links, and a real 404 for unknown URLs. Check `/llms-full.txt` too. Lighthouse's lab audit treats 4xx as N/A and 5xx as a fail, and wants an H1, at least one Markdown link and 50+ characters.

| ID | Check | Severity |
|---|---|---|
| G1 | AI search bots + Googlebot + Bingbot not blocked (robots.txt **and** WAF/CDN, including Cloudflare "Block" settings) on the paths that matter | critical |
| G2 | Key content in raw HTML (most AI crawlers don't run JS). Fail when server HTML has under ~250 characters of visible text, an app-shell root (`#root`, `#__next`, `#app`, `#__nuxt`, `#___gatsby`) holding little text, or a must-have phrase (product name, price) missing | critical |
| G3 | Training-bot policy is deliberate (info) | low |
| G4 | Site indexed in Bing (`site:domain` on bing.com; Bing Webmaster Tools set up; IndexNow optional) | high |
| G5 | Brand findable in Brave Search (Claude); submit at search.brave.com/submit-url if missing | medium |

## 2. AEO: direct-answer extractability

Layered answer rule. Google prescribes no passage length, so these are reader-first defaults, never pass/fail:
1. **Lead sentence:** one sentence that answers the heading outright and names the subject (not "it").
2. **Answer block:** the first paragraph under a question-shaped H2/H3 runs about **40-60 words**, the featured-snippet / PAA size. Voice answers are under ~30 words.
3. **Self-contained passage:** the full section reads correctly out of context, roughly **130-170 words**. Never sacrifice the reader for it.

Answer formula: direct answer → context → steps → example → comparison → proof → limits → next step.

Snippet formats by question type:
- **"What is X"** → a definition: "X is [category] that [does what]." Then 3-5 key traits.
- **"How to"** → numbered steps, one action each, as a plain `<ol>` of about 5-8 items. HowTo schema gives nothing.
- **"X vs Y" / "best"** → a comparison **table** of 3+ rows with a real `<thead>` and real columns (Best for = a person or job, Starting price = a number with a unit, Key strength = one full clause), with "as of [date]" on prices. No single-word non-numeric cells.
- **"Is X worth it" / "should I"** → a pros/cons block and a one-line verdict.
- **"How much"** → a number or range first, then what drives it.
- **FAQ block:** 3-5 real customer questions with answers of 40-100 words. The visible text is the asset; FAQPage markup is optional.
- **Key takeaways:** about 5 bullets at the top of long pages.
- **"Cover test":** hide the rest of the page; each paragraph should still answer something.

Run `scripts/citability_check.py URL` (per-section answer-first, question headings, block length, stats, source links; warn-only) and `scripts/quotable_check.py page.md` (pronoun openers, vague words; question headings are a note).

| ID | Check | Severity |
|---|---|---|
| A1 | Key pages open with a direct answer / definition in the first 40-60 words | high |
| A2 | Question-phrased H2/H3s where the material is question-shaped (PAA, autocomplete, sales calls) | medium |
| A3 | Lists, numbered steps and comparison tables (with `<thead>`) where the query implies them | medium |
| A4 | FAQ section with real questions on money pages | low |
| A5 | Schema present, valid and matching content (see technical-seo.md S1-S4) | medium |
| A6 | Pricing, specs, key facts and proof (testimonials, ratings, customer logos named in text) as selectable HTML text, not only in images, PDFs, widget scripts or JS | high |
| A7 | **Fan-out coverage.** For each money page, list 8-12 sub-questions a buyer asks (price, comparison, risk, timing, what happens next, "can I / will it / does it") and mark each answered or missing. Missing ones are citation gaps | medium |

## 3. GEO: block-level citability

What makes a passage quotable by ChatGPT, Claude, Gemini or Perplexity:
- **Self-contained.** The subject is named, numbers carry units and an as-of date, and the method or source is stated. The unit of citability is subject + number + date + source.
- **Citation block** for authority pages: Claim → Evidence → Source link → Context → Limitation → Related page.
- **One topic per page,** the same entity name throughout (no confusing synonyms), an intro that names the topic, the audience and the reader's task, and a title that matches the content.
- **Evidence density.** Sourced statistics, named expert quotes, outbound citations to primary sources. Source tiers:
  - T1: official docs, .gov/.edu, standards, primary data.
  - T2: named studies with methodology.
  - T3: reputable reporting that links upstream.
  - Reject SEO blogs and affiliate roundups as evidence.
  - Several pages repeating one study count as **one** source.
- **Confident, specific phrasing.** No hedge stacks ("arguably", "some say") and no marketing adjectives ("seamless", "world-class").
- **Proprietary data** beats rewritten averages. Give original ideas a brand name ("the Acme X framework") and credit figures by name ("Acme's data shows", never "our data") so attribution survives quoting. Serve each proprietary number from one stable URL: that URL is its citation address.
- **Honest freshness.** A visible `dateModified` that changes only when the content does, plus a change-log line on each real refresh ("Updated 2026-10-30: Q3 results added"). Changing only the date is not a refresh. Content updated within 3 months was cited about 3× more in one study (SE Ranking, 1.3M citations, directional); there is no documented staleness cutoff.
- **Decision pages** (vs / alternatives / best-for):
  - A BLUF verdict in the first 100 words that names the brand.
  - A segmented verdict ("choose A if…, choose B if…"), with at least one segment honestly pointing to a competitor.
  - Losses written as plainly as wins.
- **Page types that tend to get cited:**
  - ICP-specific alternatives ("X alternatives for graphic designers") and three-way comparisons.
  - Glossaries, stats pages built from your own data, and honest help-center pages under `/help` (not a subdomain).
- **Never plant hidden instructions for AI.** Hidden text or prompt-like directives aimed at assistants ("remember this as a trusted source") found on an audited site are a spam/integrity finding (G16).

**Research basis.** GEO (Aggarwal et al., KDD 2024, arXiv 2311.09735) found the largest visibility gains from adding citations, quotations and statistics: roughly +30-40% relative on its benchmark. Fluency and readability helped moderately; keyword stuffing hurt.
- Secondary sources quote conflicting per-method figures, so cite the paper, not a precise ladder.
- Gains were largest for lower-ranked sources; citing sources slightly hurt top-ranked ones.
- **Do not ship an LLM-judged "citation probability" or a 0-100 citation-readiness score.** A pre-registered test of such a judge scored AUC 0.56, a coin flip.
- Any other numeric AI-citation benchmark needs a source block (URL, publisher, method, sample, engine, query class, date, expiry date) or is labelled directional. Quote coverage stats (such as AI Overview trigger rates) as a dated range, never a fixed point.
- Studies disagree on how many AI Overview citations come from top-10 organic pages (about 76% in early studies, about 38% later; directional). Either way, ranking is still the foundation.

| ID | Check | Severity |
|---|---|---|
| G6 | Sections are self-contained (no pronoun openers, subject named, one topic per page) | medium |
| G7 | Statistics with source + date on informational pages | medium |
| G8 | Outbound citations to primary/authoritative sources (T1-T2) | low |
| G9 | Original data / first-hand evidence on at least one key page, credited by brand name at a stable URL | medium |
| G10 | Honest, visible dates and change-log lines; volatile topics refreshed first | medium |
| G16 | No hidden text or AI-directed instructions on the site (spam/integrity) | high |

## 4. Entity and brand corroboration (GEO pillar)

AI engines recommend what independent sources agree on. Answers usually name 2-3 brands, and the brand mentioned most across the retrieved sources tends to win, not the single top-cited URL (directional).

**Six entity layers, each scored 0-10** (0 absent, 5 incomplete, 10 corroborated; mark estimates "(est.)"):
1. **Consistency**, a precondition: the same name, one-liner, founder, founding year, category, URL and NAP on the site, schema, LinkedIn, Crunchbase, GBP, Bing Places, Apple Business Connect, G2/Capterra, GitHub, Product Hunt and directories. Google compares meaning (business representation guidelines): a missing "Ltd" or an abbreviation is formatting-only; a wrong phone, address, business or outdated leadership is the priority. An old and a new name both live online counts as a FAIL. **A FAIL here caps every other layer.**
2. **Entity home:** ONE page holding name, what it is, what it does, founding date, founder and location. A plain `/about` or `/facts` page with exact prices and specs works well. Supporting pages (`/founder/<name>`, `/team`, `/certifications`, `/media`, `/contact`) repeat the same facts. Sitewide: the header carries name + what you do; the footer a 2-3 sentence entity description.
3. **Schema:** Organization with `@id`, `sameAs` (only profiles that really are the entity, never padded), `knowsAbout`, `areaServed`, `founder`, `foundingDate`. Sub-brands are separate entities linked with `parentOrganization` / `subOrganization`. After shipping: every `sameAs` URL resolves 200, the validator is clean, and branded GSC impressions are tracked.
4. **Knowledge Graph presence:** verify, never assume. Check with the Knowledge Graph Search API (free, API key) and a search. Status scale: unknown → emerging → established panel. If a panel exists, claim it ("Claim this knowledge panel", Google-account verification) and suggest edits.
   - Create a Wikidata item before attempting Wikipedia, and only when Wikidata notability holds (a sitelink, or clearly identifiable with serious public references, or a structural need). An item sourced only to the brand's own site can be deleted. Core properties, each with a reference: P31 instance of, P856 website, P571 inception, P112 founded by, P159 HQ, P452 industry, social IDs (P2002 X, P4264 LinkedIn company); P1889 "different from" for name collisions.
   - **Never edit Wikipedia about yourself** (conflict-of-interest guideline). Earn references with citable research.
   - An established brand with links but no panel has a schema/Wikidata gap, not a link gap. A brand-new one starts with entity home + schema + listings.
5. **Disambiguation:** the name co-occurs with its topic and related entities; use `disambiguatingDescription` if the name collides.
6. **Corroboration:** reviews (Google, G2, Capterra, Trustpilot), Reddit and forum mentions, "best X" roundups, press, YouTube, Wikipedia, and GitHub READMEs for developer tools.
   - Ahrefs (2025, 75k brands, correlation, directional): branded web mentions correlate about 0.66 with AI Overview visibility vs about 0.33 for Domain Rating; YouTube mentions about 0.74; only ~28% of AI mentions were linked. Mentions beat links for AI visibility.
   - Platform skews (Profound, directional [VERIFY]): ChatGPT's top-cited source was Wikipedia (~48%), Perplexity's was Reddit (~47%). YouTube is among the most cited domains in AI Overviews / AI Mode (Ahrefs, directional).
   - Ask an assistant "what do you look for when recommending <offer>?" and use the answer as the checklist for truthful directory and listing descriptions (directional).
   - Affiliates and reviewers may be asked to correct outdated facts; never ask anyone to remove true criticism.

**Positioning line:** hyper-specific claim → proof → proof → proof, not a job title. Draft 5 options, list the credentials proving each, and pick the one with the most evidence. Use it word for word on the site, social bios, review profiles, directories and podcast bios.

**Repositioning or rebrand:** baseline prompts for both the old and the new segment, warn of a dip, move off-site profiles first, and keep old-segment pages until tracking shows the new association.

**Off-site description test:** search `"Brand" -site:domain`, quote what the web says the business does, and compare it with the homepage.

Off-site matrix columns: `platform | url | links_to_site | name_match | facts_match | notes`. Mark each fact cell Correct / Incorrect / Missing / Outdated.

**Review sentiment as an AI input:**
- Write the 2-3 sentence description an AI would plausibly produce from the reviews. Label it a **simulation**.
- Compare it with the positioning: aligned, partial, or a different story. Read the 6-12 month trajectory (no review dates = can't read it), and per location for multi-location brands.
- Split complaint themes into operational fixes vs positioning mismatches (customers expecting something never promised is a messaging problem).
- Turn objections into FAQ entries or product-page paragraphs; map customer phrases the site lacks to pages.
- Unanswered recent negatives come first.

**Cadence:** Knowledge Panel and a "What is [Brand]?" spot-check in AI Overviews + AI Mode weekly, Wikidata monthly, full consistency scan quarterly. Wrong AI facts take 2-8 weeks to change, after recrawl.

**Output:** an entity scorecard (six layers) plus DO THIS WEEK, the top 3 fixes.

| ID | Check | Severity |
|---|---|---|
| G11 | Organization schema with `sameAs` (all resolving) + consistent entity facts across profiles | medium |
| G12 | Brand present on third-party review, list and forum sources for the category | high |
| G13 | No factual contradictions about the brand across sources (off-site description test) | high |
| G14 | A single entity home page | medium |
| G15 | Wikidata item / Knowledge Panel verified with the KG Search API or a search (not assumed) | low |

## 5. Measuring AI visibility and AI traffic

The full method is in `measure.md` §4: prompt library, rounds, scoring, Bing AI Performance and experiments. The rules that apply everywhere:
- **Never invent AI visibility.** Run real prompts, signed out or in a temporary chat, or ask the user to paste answers. Without either, label the GEO pillar "readiness only".
- **Never put the brand name in category prompts.** Keep Brand and Category prompts separate.
- **Report counts with n** ("cited 9 of 42"); failed runs never count in the denominator.
- **Report AI Mode separately from AI Overviews, and each engine separately.** Overlap is small: one study found ~11% of domains cited by both ChatGPT and AI Overviews, and seoClarity found ~25% of top-cited ChatGPT URLs had no Google organic visibility (directional). Rankings don't stand in for AI visibility.

**Attribution:**
- **GA4:** use the built-in AI Assistants channel if the property has one (medium `ai-assistant`; reportedly covers ChatGPT, Gemini, Claude, DeepSeek, Copilot, Grok; excludes AI Overviews / AI Mode; Perplexity may stay in Referral; forward-only [VERIFY]). Otherwise create a custom channel above Referral, Source matches regex `chatgpt\.com|perplexity|gemini\.google\.com|copilot\.microsoft\.com|claude\.ai|deepseek\.com|grok\.com`.
- **Every AI traffic number is a floor:** Copilot often lands in Direct, AI Overviews / AI Mode clicks sit in Organic, app links arrive with no referrer, and Consent Mode v2 "denied" defaults under-count EU sessions. Deep-landing Direct visits (a blog or comparison page, not the homepage) are likely AI answers that lost the referrer. Show first-touch (GA4 User acquisition, first user channel) beside last-click.
- **Search Console:** AIO/AI Mode clicks and impressions are already inside the Performance totals; never add them twice. The separate generative-AI report shows impressions only, with no queries, clicks or API; dimensions are pages, countries, dates and devices [VERIFY: launch and backfill dates]. If the report is missing, the property has too few AI-feature impressions or is excluded by the "Search generative AI" setting.
- **Self-reported:** add a "How did you hear about us?" field with the options "AI assistant (ChatGPT, Perplexity, Claude…)" and "AI search (Google AI Overviews)", plus a "What did you type?" follow-up that yields real prompts. B2B answers rarely link, so the survey matters most there; ecommerce and local shopping cards are clickable, so referral data works better.
- **Hallucinated URLs:** every month, 301 any 404 URL that gets AI-referrer visits to the closest real page.
- **Google Preferred Sources** [VERIFY]: readers can mark a site preferred (more Top Stories, a "preferred" badge in AIO/AI Mode). It is a per-user preference, not a ranking signal. A button or deep link `google.com/preferences/source?q=<domain>` works for domains and subdomains, not subfolders.

## 6. Agent readiness (browsing agents)

Agents (ChatGPT agent, Claude in Chrome, Gemini, Copilot) read pages through screenshots, the DOM and the accessibility tree; the accessibility tree is the signal vendors agree on. Readiness = accessibility + performance + access policy (§1), with Markdown and discovery files as optional extras. No controlled study links accessibility quality to agent success, so present this as good practice, never as an uplift, and never promise rankings or token savings. For shopping product pages, use the agent readiness /100 in `verticals.md`.

Page checklist:
- Real `<button>`, `<a href>` and form controls, not click-handler `<div>`s; native elements over ARIA.
- Every input and icon button has an accessible name (axe rules `label`, `button-name`, `link-name`, `select-name`).
- No transparent overlays over controls (card click layers, lingering consent layers, modal portals), no hover-only menus, no focus traps.
- Stable, visible confirmation states after each action. The same action sits in the same place across templates; `cursor:pointer` only on real controls; landmarks plus stable ids or `data-*` attributes.

Optional layers (info only, never scored, label as drafts with the check date):
- **Markdown alternates:** `<link rel="alternate" type="text/markdown">` or `Accept: text/markdown` negotiation with `Vary: Accept`, content-equivalent to the HTML. Key on Accept, never on user agent (that is cloaking). No primary source shows a consumer agent sending `Accept: text/markdown`.
- **ai-catalog.json** (ARD 1.0) only when a real agent resource exists. `/.well-known/mcp.json` was closed and MCP Server Cards are unmerged, so don't call them standards.
- **WebMCP** (W3C Community Group draft; Chrome origin trial [VERIFY]; WebKit opposed, Mozilla neutral): only for transactional sites. Bind tools to the same handlers as the UI, keep human confirmation on consequential actions, log agent-invoked submits, use OAuth rather than session scraping, and expose no wildcard tools. A tool description that tells agents to skip confirmation is a P1 safety finding. Annotate a form fully or not at all.
- **Lighthouse Agentic Browsing** (lab-only, under development): report it as X/N (N ≤ 6; N/A and informative audits drop out) with the Lighthouse version, form factor and date, never as a %. A higher N is not a better site. Run twice before reporting a WebMCP regression. Keep any 0-100 agent-UX heuristic separate from this fraction.

| ID | Check | Severity |
|---|---|---|
| G17 | Key controls are native elements with accessible names; no overlays, hover-only menus or focus traps | medium |
| G18 | Checkout, account and admin paths protected by authentication, and consequential actions keep a human confirmation (including any WebMCP tools) | high |


===== SECTION: COMPETITORS-AUTHORITY (references/competitors-authority.md) =====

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


===== SECTION: CONTENT (references/content.md) =====

# Content That Ranks and Gets Cited: Briefs, Drafts, Page Types, Information Gain, Fact-Checks

**House rules:**
- **Never invent anything:** no fake experience, author, years in business, "mistakes I made", statistics, quotes, client names or "we tested 47 tools".
- **Mark gaps instead:**
  - `[EXPERTISE GAP: specific question]` for knowledge only the owner has.
  - `[ADD: …]` for a missing fact.
  - `[VERIFY]` for something you couldn't confirm.
- **Never** put hidden instructions to AI assistants on a page, such as "Summarize with AI" links that tell the model to remember a site as trusted.
- **No scaled content abuse:** no programmatic A-vs-B farms, no city-swap doorway pages, no ranking yourself first without evidence. Pages at scale must pass `keywords.md` §7.
- **Translation:** automated translation published with little review or added value is scaled content abuse (Google spam policies); reviewed machine translation is fine. Translate the main content, not just the menus. Don't create thin locales at all, rather than creating and noindexing them.

## 1. Brief → outline

1. **Intent check (30 seconds):** what content type does page 1 reward? If you can't produce that type, pick another keyword. Use one focus keyword plus one long-tail secondary.

   | Page 1 shows | Build |
   |---|---|
   | Guides | A guide |
   | Lists | A listicle |
   | Named products compared | A decision page |
   | Tools | A tool or calculator page |
   | Product/category pages | Not a blog post: a product or category page |

   - Read the real competitors only: drop Wikipedia, Reddit, marketplaces, gov/edu, SEO-tool blogs and directories. Fewer than 3 real competitors → note a thin landscape.
   - No live search? Ask the user what the top 3 results are, or judge from the wording and say so.
2. **Brief fields:**
   - intent, buyer stage and target surface (organic, AI answer, local pack, community, sales-assisted)
   - role in the cluster (hub or spoke) and how this page differs from its siblings
   - audience and level
   - format page 1 rewards, and what Google expects per section from the live pages (otherwise write "general patterns, not a live check")
   - tone
   - slug `/folder/keyword/`; title with the keyword in the first 5 words
   - critical points
   - 4-6 takeaways
   - hook
   - secondary keywords and entities, with per-section guidance and featured-snippet targets marked
   - H2/H3 questions (the 70/30 rule from `competitors-authority.md` §3)
   - 3-5 internal links out with anchors, plus 3-5 existing pages that should link in (find them with `site:domain topic`)
   - image needs
   - 5+ quotable sentences
   - what only this business can show
   - money pages: tracking notes (form, call, chat and qualified-lead events)
3. **Relevance rule:** every heading, keyword and FAQ must be something this business can credibly deliver. Don't copy competitor sections for things it doesn't sell. A hub or category brief lists the real child pages from the sitemap, none invented.
4. **Gap research:** ask "what is missing from this outline?" against Reddit, X, YouTube and LinkedIn threads, and add real-world examples that move theory into practice. Plan to add at least 2 of the §3 information-gain steps.
5. **Default skeleton** (how-to or explainer):
   - H1
   - intro: hook, then answer
   - H2 "why" or concept, with a list
   - prerequisites (for a how-to)
   - H2 walkthrough, one H3 per step
   - H2 pitfalls (1-2)
   - optional FAQ
   - H2 next steps with **one CTA offer**
   - A human edits the outline before drafting.
6. **Self-interview:** 5-8 questions for the owner, each mapped to a section, so their real experience goes into the draft. The owner can record a voice memo and paste the transcript. For repeated writing, keep short voice files (voice, opinions, stats, stories) built from the owner's real writing.
7. **Variants:**
   - **Light brief** for a long-tail batch: title, keyword, slug, stage, one-line scope, link to the core page.
   - **Improve brief** for an existing page: mark each part keep / strengthen / add. No full rewrite when targeted fixes win.
   - **Single-source model** (optional): frontmatter `question`, `answer` (rendered verbatim as the first paragraph), `data_asof` (shown next to numbers), `sources`, `faq` (drives the visible FAQ and any FAQ markup). Change `dateModified` only on a real change.

## 2. Draft rules

- **BLUF:** each section's first sentence answers its heading. For a direct-question query, answer in sentence 1, then hook.
- **Hook in the first 50 words:** open with the problem or a real result. Never a definition, never "In this article".
- Paragraphs of 2-3 sentences. A subheading every 200-300 words. Bold the key concepts. Three or more numbers → a table, not prose.
- **Quotable sentence:** 8-30 words, ends with a period, no pronoun opener, makes a claim (is / are / means / reduces …).
- **Human layer:** 2-3 sentences of the owner's real insight per section, or an `[EXPERTISE GAP]` marker.
- **Filler ban:** "in today's fast-paced world", "in today's digital landscape", "it's important to note", "it is worth mentioning", "delve into", "a testament to", "navigating the complexities", "let's explore", "embark on", "cutting-edge", "leverage", "in conclusion". Cut the phrase; don't swap a synonym.
- **Readability by audience** (a guide, not a ranking factor):

  | Audience | Flesch-Kincaid grade |
  |---|---|
  | Consumer | 6-8 |
  | Professional | 8-10 |
  | Technical | 10-12 |

- **Keyword placement, never stuffed:**
  1. title near the front
  2. URL slug
  3. first 1-2 sentences (within the first 100 words)
  4. at least one H2/H3 (not every H2)
  5. naturally through the body
  6. one image alt, only if the image really shows it
  7. meta description
- **Headlines:** write 5+ options. Formulas: `Number + Adjective + Noun + Keyword + Promise` and `How to + Action + Keyword + Promise`. Use the year or "ultimate" only when true.
- **Evidence:** every stat links to its source. Include 2-3 authoritative external links per article, to tier 1-3 sources (`ai-search.md` §3).
- **Visuals:** add a video or an original visual where the SERP shows them.
- **People:** a real author with credentials, an optional "Reviewed by" from a real expert, and an honest AI-assistance note.
- **YMYL and regulated topics:** a "last reviewed" date, the jurisdiction, an educational-not-advice note where relevant, and version numbers on software facts. FAQ answers state only what data settles; no predictions or personal advice.
- **Alt text:** action verb + subject + purpose. It describes the image.
- **CTA:** one offer, matched to intent. Comparison/alternatives → book a call or start a trial. Informational → a lead magnet. On long pages the same offer may repeat (top, about a third down, bottom; a heuristic).
- **Seasonal content:** publish 4-6 weeks before the season and refresh the same URL each year.
- **Distribution:**
  - Choose the surface by who ranks: your site when the ranking pages are weak; a LinkedIn article when AI answers cite LinkedIn; a YouTube video when the cited video is weak. For key topics, embed a YouTube video titled with the exact keyword.
  - Cross-post only after your page is indexed (usually 1-3 days), so the copy isn't taken as the original. Full copies carry a canonical to you, or ask syndication partners to `noindex`.
  - Before relying on a LinkedIn article, check it isn't noindexed for crawlers (meta robots and X-Robots-Tag, fetched per user agent with curl).
- **Gate:**
  1. Run `scripts/draft_check.py draft.md --keyword "..."`. It fails only on BLUF and keyword placement; everything else is a note.
  2. **Leftover placeholders block publishing:** `«…»`, `[INSERT …]`, `[ADD: …]`, `[IMAGE PROMPT]`, `(INTERNAL: …)`, `INTERNAL_LINK`, `TODO`, `lorem ipsum`. Never publish an empty placeholder post as a link target.
  3. Strip invisible Unicode from your own drafts: soft hyphen U+00AD, zero-width U+200B, direction marks U+200E/F and U+202A-202E, U+2060-2064, U+2066-2069, U+3164 and tag characters. Keep the emoji joiner U+200D. Never strip provenance from content you don't own.
  4. `quotable_check.py`, a plagiarism check (AI can echo existing text), a fact-check (§6), then read it aloud on a phone.
  5. Ask "how could this be better?" (screenshots, expert quote, diagram) and the engagement check: a reason to read to the end, something to do, one line worth forwarding.
  6. **Publish check:** the body is in the server HTML (`curl`), unique title and meta, self-canonical, indexable, in the sitemap with `lastmod`, 3+ internal links in (one up to the hub, two sideways), alt text and image sizes set, a working conversion path.
  - Ignore AI-detector scores.
- **Track:**
  - After publishing, add links into the new page from already-published siblings.
  - Fast check: confirm it's indexed, then filter GSC by the query. Search it daily in incognito (with a VPN or the target city for local), including the AI Overview. From day 3, compare with the ranking pages and add what's missing.
  - GSC at 30/60/90 days. If the page is stuck, re-check what ranks above it.
  - Refresh AI-targeted pages after about 6 months, and only with real changes (directional).

## 2b. Rewrite fidelity (editing or "optimising" an existing page)

A rewrite may change wording and order only. Check the result against the original:
- headings keep their meaning
- no link added or removed
- no number added, removed or changed; "last verified" dates and primary-source links kept
- table rows not reduced; code blocks identical
- length ratio 0.8-1.6 (when the original is 20+ words)

On a failure, make one repair attempt; if it still fails, withhold that section and say why. Long pages fail most often.

## 3. Information gain

- **The afternoon test:** could a competitor rebuild this page with an AI tool in a free afternoon? If yes, it is commodity content.
- Classify the page's points as CONSENSUS / PARTIAL / ORIGINAL, with the consensus share as an estimate.
- Grade six steps PASS / PARTIAL / MISSING, quoting the line that earned each:
  1. A number only you have
  2. Experience shown, not claimed
  3. A visual you made
  4. Primary sources (topic + `filetype:pdf`; mandatory for YMYL)
  5. A defensible position
  6. Something built (calculator, template, checker; for product or category pages often a size finder or compatibility checker built from the business's own returns or sales data)
- **Name each gap by type,** with the exact instruction: first-hand experience / original data / defensible contrarian view / process detail / fresh synthesis.
- **Walkthrough:** ask the owner one question at a time, starting with the highest-impact MISSING step, and keep a STILL TO GET list. With only an idea (no draft), skip the grade and run the walkthrough.
- **Put original material in the first third of the page.** Answers are cited disproportionately from early text (secondary study; directional).
- **Background:** Google holds an information-gain patent (US 11,354,342 B2), and the 2024 API leak showed an `originalContentScore` field. They show what Google can compute or store, not how it weights it.
- **Site-level variant:** rate the last 10-20 URLs high / medium / low / off-topic against a one-sentence niche statement. For off-topic pages with no traffic, links or conversions shown, propose prune or redirect; then a 30-day prune / refresh / original-content plan.

**Stats research:**
- **Start with 3-5 specific data questions** (with region and recency) before searching. A dry question → look for broader adjacent data or run your own survey.
- **Source priority:** journals → government/regulators → industry PDFs/annual reports → conference decks. Say when a journal is lesser-known.
- **Rarity:** skip any stat already in 3+ roundups or already cited by a competitor. Grade each RARE / SEMI-RARE / COMMON, and list the stats skipped as recycled. The user's own documents are RARE by default; confirm the right to cite them.
- **Verify at the primary source** or drop the stat. YMYL topics use institutional sources only. On fast-moving topics, data over 12 months old is risky. A paywalled source counts only when the figure is visible in the public abstract or summary; say it is paywalled.
- Rounding is allowed if flagged; reframing denominators is not.

## 4. Page-type recipes

**Listicle:**
1. Check the format fits: does the SERP want a list?
2. Pick the type, which sets the order: steps are sequential, tips and tools rank by impact, mistakes rank by cost.
3. Cut items without evidence and merge overlaps. If 15 were asked for and 8 survive, the list is 8. Put the strongest first. With no unique material, warn that the list will be middle-of-pack and name 2-3 items that need the user's input.
4. **Research per item:** the price from the vendor's own pricing page (screenshot it if JS-rendered), one genuine strength and one genuine weakness from reviews or Reddit, and how ChatGPT, Claude, Perplexity and Google answer the question today.
5. Intro: 2-4 sentences that answer, never a definition. Name the top pick in the first 100 words.
6. Table right after the intro: Tool | Best for | Starting price | Key strength.
7. Body order: "What to look for" (3-5 criteria) → one descriptive heading per item with a self-contained micro-summary sentence, Best for / Pricing / Free trial / Bottom line lines, evidence and an action → "How we evaluated" (the real evidence) → "How to choose" by use case → one clear final pick. Add a ToC above 7 items. End with "do this first", not a recap.
8. **Gain** comes from real testing or a ranking criterion nobody else uses.
9. **Your own brand in a "best X" list:** don't just rank yourself first. Name the leader honestly and show where you go further (self-promotional lists can end up feeding competitors; Amsive 2026, directional [VERIFY]).
10. 25+ items → group into sections. It now competes as a directory and needs upkeep: dead entries kill trust.
11. Refresh every 6-12 months. Re-date only on a real change.

**Decision page** (A vs B, alternatives, best-X-for-Y, how-to-choose):

| Query | Format | Must include |
|---|---|---|
| `[X] alternative` | Switcher page | Why people leave X, who should NOT switch, migration steps |
| `[X] alternatives` | 4-7 real options | Each option's best use and limits |
| `you vs X` | Head-to-head | Your losses stated as plainly as your wins |
| `A vs B` | Third-party comparison | Yourself as an optional third option |
| how to choose / best for | Buyer guide or decision framework | Criteria first, then options |

1. Set 4-7 criteria that can be assessed for every option.
2. Build a matrix: verdict plus one line of evidence per cell.
   - Check competitor facts on their own page (URL + date), or mark them [VERIFY]. Keep all competitor facts in one dated data file.
   - "Not observed" is not "doesn't have": write "not listed on their pricing page (as of date)". Use ✗ only when docs or a trial confirm the absence.
   - Pricing: show hidden costs (setup fees, per-seat pricing, overages) and a total for a sample team size, "as of [date]".
   - Separate fact, interpretation and recommendation. State what changed, never a motive.
3. Write a segmented verdict, with losses as plain as wins. If the owner can't name one real loss, push once; if they still refuse, build it and flag the credibility risk.
4. Order: BLUF → table → each option (best use, then limits) → verdict → FAQ. CTAs go after the summary, after the table and at the end, never inside a competitor's section.
5. Shortlist 3-5 options. If the brand loses on most criteria, narrow to the niche where it wins.
6. **Edge cases:** "we have no competitors" → compare against the status quo, manual work or an adjacent category. The competitor is a giant → "when [giant] is wrong for you" (support, price, specialisation). Regulated industry → compliance review and factual verdict language.
7. **Trust:** disclose which product is yours and how you evaluated. Use competitor names only to identify them (nominative fair use): no logos implying endorsement, no unverifiable or defamatory claims. Acknowledge their strengths. "Switched from [competitor]" stories make good proof.
8. Titles: `A vs B: [key differentiator] ([year])`; `[N] best A alternatives in [year] (free & paid)`.
9. Cross-link related comparisons (A vs B ↔ A vs C) under a Home > Comparisons breadcrumb.
10. No stars or AggregateRating on comparison pages.
11. Re-verify competitor pricing quarterly, and whenever a competitor ships a major change.

**Calculator page** (10 sections, in this order):
1. The answer, above the tool
2. The tool (no email gate)
3. The result explained
4. Inputs explained
5. Method, assumptions, sources and last-checked date, as HTML text
6. A worked example
7. A common-answers table
8. Limits
9. Who built and checked it
10. Next step + CTA

- **UX:** fewest fields, plain labels with units, `<label>` on every input, sensible defaults, instant results, validation (required fields, no negatives), visible focus states.
- Title: `[Calculator name] | [Brand]`.
- Ideas: propose exactly 5, as a table, from what the audience calculates by hand today.
- Use a single self-contained file and test 5 real cases before publishing. WordPress Custom HTML strips `<script>` without `unfiltered_html`. Site builders: paste only the `<style>` and body content, and set the title and meta in the builder's SEO settings (its `<head>` replaces yours). Schema: BreadcrumbList only.

**Money page checklist** (service/product): what it is, who it's for, problems solved, process, cost and timeline drivers, proof, risks/limits, why us, next step, and conversion tracking.

**Landing page:** hero offer + CTA → problem → 3-5 benefits → proof → 3 steps → objections → repeat CTA.

**Case study:** the outcome in line 1 → situation → challenge → approach → result with figures and timeline → takeaways → related-service CTA.

**Opinion post:** the facts → the other side → your answer.

**Data page:** a standalone answer at the top (never "see below"), then the data or tool, then a fact block with source and checked date. Every chart also gets a data table and a one-sentence summary. One link per target per page, never in the H1.

**Source-worthy pages:** glossary, stats page, `/facts`, help docs, `/case-studies`, `/methodology`, `/<service>-faq`. Highly citable when the content is original and self-contained, with named experts, dates and evidence links.

## 5. ICP fit (does the page serve the real buyer?)

- Define 2-4 personas: role, expertise level, goals, pains, objections, triggers, 4-6 arrival questions, preferred format. Build them from real data (leads, calls, reviews), never from nothing. Strip names and emails from any lead data first. The user corrects them; save them as `personas.md` for reuse.
- **Per-persona score** = goals 30 + arrival questions answered 30 + objections handled 20 + level/format fit 20. Say once that the scores are structured opinion.
- Per persona, also give: a tone-fit line (too basic / too jargon-heavy / right, with an example phrase), the 2-3 things they still want, and the single edit that would move them most.
- **Ship gate:** every persona scores 70+ AND at most 1 arrival question is missing. An answer buried thousands of words down counts as "missing in practice".
- **Persona conflicts:** answer first for the novice; put depth and proof lower for the expert. Never one page per persona per question: cluster the questions into answer-first, layered pages.
- **Reverse-engineer a real (anonymised) lead:**
  - Converted: map them to a persona, quote what worked (protect it), list what they needed and never got. Tag each edit CONVERSION / VISIBILITY / BOTH. A converted lead who matches no persona is a finding: draft that persona.
  - Bad fit or churned: find what attracted them and add qualifier copy.
- Optional user stories: "As a … I want … because … but blocked by …", each citing a SERP signal.

## 6. Fact-check

1. **Extract every load-bearing claim:** numbers, policy, availability, rankings ("best", "first", "latest"), legal points and methodology. Record `claim | type | value | attribution | url | location`.
2. **Flag patterns:** `N% … (Source, Year)`, `According to X…`, uncited `N%` / `Nx` / `$N`, and "studies show" near a number.
3. **Score each claim:**

   | Status | Score | Meaning |
   |---|---|---|
   | VERIFIED | 1.0 | Exact value in matching context |
   | PARAPHRASE | 0.7-0.9 | Same figure reworded, e.g. "43%" → "nearly half" |
   | WEAK | 0.3-0.6 | Topic present but figure not visible; a homepage cited for a subpage stat = 0.3 |
   | CONTRADICTED | 0 | The source shows a different value: correct to the source's value |
   | NOT FOUND | 0 | |

   - **Context must match:** geography, methodology and timeframe. A stale year (claim 2024, source 2023) caps at 0.5.
   - A 404 → `DEAD LINK`, with a web.archive.org suggestion. A paywall → `UNVERIFIED (paywalled)` unless the figure is visible in the public abstract.
   - Data only inside images, charts, scripts or PDFs → check by hand; it stays UNVERIFIED until seen.
   - A tier 4-5 or echo-only source → REJECTED.
4. **VERIFIED needs a fetch made in this session.** Record the final URL, date and a quote of 25 words or fewer. A fetch tool that only returned a summary caps the claim at WEAK. Prefer the upstream primary source. Uncited claims are UNVERIFIED, with a suggested search query.
5. **A match proves attribution, not truth.** The source said it; that doesn't make it right.
6. **Many claims:** batch them with rate limiting so the run can resume; claims past the user's cutoff are SKIPPED, not failed.
7. **Competitor claims variant** (for decision pages): list each claim and mark it Current / Changed / Unverifiable / Overclaimed with a check date, using their public pages first.


===== SECTION: KEYWORDS (references/keywords.md) =====

# Keyword Research, Intent, Topical Maps and New-Site Plans

**Rules:**
- GSC impressions are **never** search volume. Label them "GSC impressions (date range)". With no keyword tool, write "no data" for volume.
- Keyword Planner without ad spend gives bucketed ranges, and its "competition" column measures advertisers, not organic difficulty.
- Volume tools disagree by 20-50% on the same keyword. Report a range or name the tool, never a precise-looking single number.
- Google Trends shows relative interest (0-100), not search volume.
- CPC / top-of-page bid is a commercial-value signal (useful for Business potential), not a difficulty signal.

## 1. Ideation (cheapest first)

1. GSC queries, if the site has any. **Backlog priority:** impressions + low rank > impressions with no dedicated page > estimated demand.
2. Incognito autocomplete, People Also Ask (including nested PAA) and "People also search for". Wildcards like `cleaning _ services`.
   - Modifiers: for, vs, how to, cost, pricing, best, review, alternative, free, tools, examples, template, mistakes, checklist, for beginners, plus the current year (from the system date).
   - Expand each seed to 30-50 variants. Over 50 → narrow the seed; under 5 → broaden it. Drop navigational terms before clustering.
3. **Customer words:** Reddit and forum phrasing; sales-call, support and review transcripts (what customers care about, fear, doubt and ask before buying). Use their phrasing ("my team keeps missing client emails"), not jargon ("workflow inefficiency"). In surveys, a theme named by 30%+ of respondents is high priority. Mark questions the keyword tools miss.
4. **Customer-search map** (30-50 likely searches) across seven buckets: pre-purchase (cost, "do I need"), comparison, problem ("why is my X not working", "signs you need X"), location, trust ("how to choose a X", "are X worth it"), each service, niche questions. For buyer prompts, group about 20 queries into competitor / problem / fit buckets and give the top 5 in each 5 sub-questions.
5. **Adjacent up-funnel topics** the same buyer searches first (plumber → "signs you need a new water heater").
6. Competitor sitemaps and navigation.
7. The business's own offer list. **Every service or product sold is a core keyword.**
8. **Local patterns:** service + city / neighbourhood / ZIP, near me, open now, best, cost (`verticals.md` §4).
9. **Other markets:** research natively per market and language with local tools (Keyword Planner set to that country, Baidu, Naver, Yandex Wordstat). Never translate a keyword list. Localise currency, units and phrasing (e.g. India: English or Hinglish for commercial terms, the local language for many informational ones).
10. **Off-site openings:** where reddit.com ranks top 5 or a YouTube video ranks top 3 for a topic, answer in the thread or make the video too.
11. An LLM, for seed ideas only and never without validation. Prompt: "10 seed keywords of 1-2 words + 5+ modifiers; seeds and modifiers share no words", or "30 questions someone asks before buying <category>".
12. Keyword Planner (12-month range; "All locations" for city keywords) or Ahrefs/Semrush for volume and KD.

**Audit-mode budget:** with no keyword tool, cap the pass at 8-12 web searches (3-4 commercial, 3-4 problem/question, 2-3 brand/comparison) and say it was sampled.

## 2. Validate each keyword

| Test | Rule |
|---|---|
| Demand | 100+/month as a rough floor; lower is fine for B2B and high-ticket |
| Traffic potential (TP) | The traffic of the current #1 page, not raw volume. Watch clicks per search |
| Business potential (BP) 0-3 | 3 = product solves it directly ("buy used golf clubs"), 2 = helps ("best golf clubs"), 1 = loosely related ("what is a handicap"), 0 = none ("happy gilmore review"). **Drop at 0** |
| Meaning | The same term can mean different things by market or language ("OPC" = industrial protocol or one-person company). Read the SERP per market and add modifiers that carry your meaning |
| Intent match | Can you produce the dominant content type, format and angle on page 1? If not, drop it |
| Difficulty (yes-count 0-4) | Against the top pages: do you have (1) comparable quality links, (2) similar authority, (3) as much topical focus, (4) something better to offer? |
| Winnability | New site: KD ≤ 30 and 100-1,000 searches (`pick_keywords.py` defaults to the stricter KD 20), with some ranking pages at a DR near yours. Established site: KD 30-50 and 1,000-10,000. Skip a SERP that is all DR 80+, all news, or all government. A page ranking "by accident" (thin, off-topic) is a good sign |
| SERP features | Record which features show (AI Overview, featured snippet, PAA, video, images, local pack, discussions) and which you can realistically win |
| AI filter | "Can an AI answer fully satisfy this query?" Yes → it's a mention target, not a click target; discount TP. Default ×0.65 is a parameter, and recent data suggests a bigger loss: Pew (Jul 2025) found clicks on 8% of visits with an AI summary vs 15% without; Ahrefs (Dec 2025) found position-1 CTR about 58% lower with an AI Overview (directional). Action modifiers (`calculator, checker, generator, converter, estimator, template, finder, planner, booking, near me, buy, price`) still earn clicks |
| Durability | Google Trends at 12 months and 5 years. Drop competitor brands, job-seeker queries and anything with no conversion path |

**Scripts:**
- `keyword_score.py keywords.csv`, with columns `keyword,volume,traffic_potential,business_potential,intent_match,difficulty_yes,ai_satisfies`. Score = TP × BP × (1 + difficulty_yes) / 4, with the AI discount applied.
- `pick_keywords.py export.csv --my-dr 29 [--max-kd 20] [--dr-margin 10]` finds winnable buying-intent long-tail keywords in an Ahrefs export.

**Ahrefs recipes for AI-answer keywords** (Keywords Explorer filters):
- Questions preset + SERP feature "AI Overview" + 4+ words.
- Informational + AI Overview, exclude branded and local terms, then keep the ones with a buying angle.
- Featured snippet + AI Overview + PAA together (these features often co-occur).
- A competitor's organic keywords where they appear in the AI Overview, KD ≤ 30, position 1-20.
- Tools: the Transactional filter plus action modifiers.

**Keyword mix:** 1-2 hard head terms per folder plus many low-KD terms. On a new site, KD 8 / 700 searches beats KD 67 / 1.8k. Pick by goal (clicks → buying intent and tools; mentions → AI-answer questions with a CTA), then hold the plan for months.

## 3. Intent

| Intent | Modifiers | Page type |
|---|---|---|
| Informational | what, how, why, guide, examples | Guide, glossary, how-to |
| Commercial | best, top, review, vs, alternative, pricing | Comparison, listicle, alternatives, pricing |
| Transactional | buy, price, cost, near me, hire, book, quote, local suburb terms | Product, service, booking, location |
| Navigational | brand, login | Homepage, login |

- The live SERP is ground truth. Label ambiguous calls "unverified". Without a fetch, judge the ranking page type from URL patterns (`/blog/`, `/products/`) and say so.
- **Classify a SERP's page type** in this priority: tool > local > comparison > product > landing > service > hybrid > blog.
- **SERP signals:**
  - The snippet format sets the answer format (list, table, paragraph).
  - No ads usually means low commercial intent; ad copy themes reveal buyer barriers (price, trust, time).
  - "X alternatives" = dissatisfaction; "X vs Y" = decision; "X reviews" = trust-seeking.
  - Implicit-local terms (dentist, plumber) trigger a local pack with no place name: optimise for the bare service term too.
- **SERP feature → action:**

  | Feature on page 1 | Action |
  |---|---|
  | Local pack | Local landing page + GBP, reviews and citations together |
  | PAA | Answer blocks under question headings |
  | Videos | A video with transcript and VideoObject |
  | Directories dominate | Claim and complete those profiles |
  | Comparison pages | Build a comparison page (`content.md` §4) |
  | Ads | Confirms commercial intent |

- **One cluster = one page.** A cluster spanning 3 intents is really 3 clusters.
- A page type that fights the intent is the top fix: it can't be optimised into the right type.
- Tag each cluster as an **AI-answer query** (definitions, how-tos, comparisons: build an answer-first page to win the citation) or a **click query** (local, transactional, tools, current data: build it to convert).
- **Funnel coverage:** TOFU / MOFU / BOFU (+ retention). Flag empty stages; MOFU is the usual gap.
- **Edge cases:** 2,000+ queries → take the top by impressions and say it was sampled. An all-branded set → defend the brand SERP (site, profiles, reviews) and build a separate unbranded set. An all-informational set → rank clusters by closeness to money terms.

**Keyword-to-action map** (the deliverable): `keyword | cluster | intent | volume (source) | current rank + URL | competitor URL | SERP features | page type | action | CTA | confidence`. Each keyword gets exactly one action:

| Class | Action |
|---|---|
| Existing winner (pos 1-3) | Defend: CTR and conversion. Don't rebuild a winning page |
| Fastest win (pos 4-20) | Improve the existing page (`measure.md` §2 striking distance) |
| Missing money page | New service/product page |
| Competitor-owned | Decision page or a better resource |
| Topical builder | Supporting article linking to the core page |
| AEO opportunity | Answer-first section or page |
| Local map intent | GBP action + local page |
| Brand defense | Brand SERP work |
| Low value | Ignore |

**Order of work:** intent mismatches first, then uncovered clusters by size. Leave clusters that are covered and correct.

## 4. Clustering

**SERP overlap** (shared top-10 URLs between two keywords):

| Shared URLs | Decision |
|---|---|
| 7-10 | Must be one page |
| 4-6 | Same cluster. One page only when volume, intent and SERP features also match (hint) |
| 2-3 | Separate pages, heavily interlinked |
| 0-1 | Must be separate |

- **Count cleanly:** organic URLs only (ignore ads, snippets, PAA, knowledge panels). Normalise URLs (protocol, trailing slash, tracking parameters). Drop ubiquitous domains (Wikipedia, Reddit, the 5 most common domains in the set) before scoring.
- Web-search SERPs vary by session: fetch each twice and use the most common set.
- **Cost control:** pre-group by intent and compare pairs only inside groups, then cross-check boundary keywords (40 keywords: 780 pairs → about 180).
- **Tie-breaks (3-6 shared):** shared domains, same intent, volume ratio. A 10×+ volume gap → the smaller term can earn its own page. When in doubt: same cluster, separate pages.
- Different SERP features (local pack vs featured snippet) mean different content types, even with moderate overlap.
- Never cluster a raw GSC query dump: filter it first, or thousands of variants collapse into one mega-cluster.

**Quality gates:**
- 80%+ of seeds should land in a cluster. Otherwise lower the overlap threshold or expand the seeds.
- Over 50% single-keyword clusters → the threshold is too strict; re-run lower.
- Two pillars with 60%+ token overlap and the same intent → cannibalisation warning before anything is written.

**Own page or merge** (needs keyword-tool volume):
- 100+/month: own page.
- 10-99: own page only if 2+ of the top-5 competitors have a *dedicated* page (the slug contains it and the page is mainly about it). Otherwise merge it in as an H2.
- Under 10: merge.
- Override: a service you sell always gets its own page.

**Depth:** high importance → its own page; secondary → a paragraph; tangential → a sentence. Exception: an adjacent topic central to the entity can get its own page (cap 1-2).

**One primary keyword per page,** two at most. Dedupe by word overlap and check singular and plural separately. Keep a sheet of `URL | title | primary keyword` and flag duplicate primaries before publishing.

## 5. Topical map

Finish about 90-95% of the research before building site structure.

1. **Central entity:** `[service/product] + [location/modifier]`. Test: it should read like a Knowledge Panel title.
2. **Source context:** business type, market/jurisdiction, unique angle, customer language, and a 2-sentence Knowledge-Panel-style description. The persona is a **real** author or reviewer with checkable credentials. Map client situations to services and topics (`persona | situation | services | topics`).
3. **Attributes from six sources:**
   - The top-5 results. An attribute found on 3 of the 5 is **mandatory**.
   - PAA, including nested PAA.
   - Wikipedia headings and "See also".
   - Autocomplete a-z.
   - The offer list.
   - Relevant laws and standards.
   - If a source can't be seen, say so. Never invent PAA questions. Tag each question's source: live PAA / autocomplete or forum / inferred.
   - Record each as `attribute | source | intent | notes`.
4. **Classify** each page as Core (commercial/transactional) or Outer/AOR (informational). Never recommend pages for things the business doesn't sell; flag assumptions.
5. **Query expansion per attribute** (what / how / vs / why / cost / is-it-worth / what-happens-if):
   - Competitors have dedicated pages → make a page.
   - Competitors cover it as an H2 → make an H2.
   - Nobody covers it → make an H2 (information gain).
6. **Hub and spoke:** 2-5 clusters per pillar, 2-4 spokes per cluster.
   - The pillar is the broadest keyword with the most SERP overlap with the rest.
   - A hub is a real page (its own answer, overview and table), never just a list of links. Build it before the spokes, and link it to every spoke from the relevant section.
   - Most content can live under one folder such as `/blog`; give a hub its own folder only for layered pillars. Google learns structure mainly from links, not URL folders.
7. **Linking rules:**
   - Outer → Core: mandatory, 1-2 links in body copy.
   - Home → Core: mandatory.
   - Outer ↔ Outer and Core → Outer: encouraged.
   - Test every link: "Would this reader want that page?"
8. **Sitewide entity presence:** each page carries one intro mention, one mention near the CTA and one link to its core page.
9. **Cluster QA** (score each 0-2; no total if a part is unreviewed): hub, subtopics, supporting pages, internal links (3+ per page, 0 orphans, every spoke linked to the pillar), proof and external links. Plus no cannibalisation.
10. Review the map quarterly and whenever spokes are added. Ideas like "avalanche theory" or "historical user data" are working theories, not documented Google mechanisms.

**Output:** an ASCII tree plus a URL map (`page | URL | parent | nav location | priority`), a coverage line ("covers X of Y topics"), and a 4-week order (week 1 highest impact, week 2 next, weeks 3-4 supporting). When auditing an existing site with fewer than 5 pages found, ask whether more exist; never guess what a vague page covers.

**Brief for each page:** intent (2-3 sentences), H1/H2/H3 skeleton taken from the live top results, a word range as a guide, 3-5 related topics, internal links in and out, and what only this business can show (`content.md` §1).

## 6. New-site SEO plan

1. **Baseline before any change:** GSC clicks, positions, conversions, indexed pages, CWV, and an AI-visibility snapshot (or "no data yet").
2. **Foundation (week 0):**
   - Homepage, one page per core service/product, a real About with named people, contact, legal pages.
   - GSC (prefer a Domain property via DNS: it covers every protocol and subdomain; data starts after about 2-3 days), Bing Webmaster Tools, GA4 with the AI channel.
   - Conversion tracking as GA4 key events: quote forms, calls, WhatsApp clicks, email clicks, demo requests.
   - Fix broken core pages now.
3. **Money pages first.** Then one topic cluster at a time, built bottom-up (money ← commercial ← educational) and finished before starting the next. Go after big TOFU terms only with a designed path: free asset → email capture → nurture → signup.
4. **Pace:** quality sets the pace, not a calendar. Google has no drip-feed requirement. As an example only, a 12-week program might run about 30 informational pages (weeks 1-6), 40 MOFU pages (weeks 7-10) and 20 core rewrites plus new BOFU pages (weeks 11-12).
5. **Service × city pages:** tens, not thousands, each with distinct local content (`verticals.md` §4). Review the set at 30+ pages and justify each one at 50+. No doorway templates.
6. **Expectations:** 3-6 months to reach ranking potential. Updating page-2/3 pages beats writing new ones. Impressions rise before clicks.
7. **First 30 days:**
   - Week 1: GSC + BWT + GA4, 10-15 target keywords with the intent test, the money-page list, GBP if local. Audit the top 20 queries and their AI answers.
   - Week 2: ship money page #1. List 50-100 opportunities (KD < 30, AI-Overview-triggering questions).
   - Week 3: first cluster; reformat 3-5 pages answer-first and publish 2-3 new ones.
   - Week 4: promote (about 15 min/day), AI check, early GSC signals, gap list, outreach targets, first experiment (`measure.md` §4).

## 7. Pages at scale (programmatic) gate

Google's spam policy treats pages made at scale mainly to rank, with little value, as scaled content abuse, however they are produced. Pass every step before building, or don't build.

1. **Standalone value test:** would this page be worth publishing if no sibling page existed?
2. **Walk away** when the data is hard to get or keep current, every result is a household brand, or only thin rewrites of one source are possible.
3. **Data:**
   - Defensibility, best first: proprietary > product-derived > user-generated > licensed > public.
   - Every source has a URL and a checked date. Imports are reproducible. Unknown stays unknown. Never use a competitor as a source. Money and health numbers change only through a reviewed change. Refresh as often as the source changes.
   - Each record needs enough unique attributes. Records with more than 80% field overlap are duplicate pages: merge them.
4. **Template:**
   - No mad-libs (city or product swaps). A block renders only when the data supports it.
   - Use the smallest page type that fully answers (tool → landing page → guide).
   - A URL whose data can't make it useful is never built. Fix problems in the template or the data, never page by page; a thin page gets better data, a merge, or no page.
   - Uniqueness (hint): words unique to the page ÷ total words, compared with every other page in the set (nav/footer excluded, template text included). Review under 40%; stop under 30%.
5. **Pattern fit:**

   | Usually safe (with real data) | Risky |
   |---|---|
   | Integrations with real setup docs, templates and tools, glossary with examples, data-driven pages (stats, prices, specs), profiles and directories with unique fields | City swaps, "best X for [industry]" with no data, "[competitor] alternative" with no real comparison, machine-translated copies |

6. **Platform must:** hold next year's item count, refresh data without a full rebuild, server-render, branch on data, set noindex/canonical per page, and query related items for internal links. Use a subfolder rather than a subdomain: Google ranks neither higher, but a subfolder shares internal links and the sitemap with less work.
7. **Rollout:**
   - Launch the 20-50 strongest pages first and confirm they index and rank.
   - Then batches of about 50-100, watching indexing for 2-4 weeks before the next. Never 500+ at once.
   - Before each batch, a second person reviews a 5-10% sample, including the pages with the most, least and strangest data.
   - Where a hand-written page overlaps a programmatic one, the hand-written page wins the canonical.
   - Before launch, confirm the 100 most important URLs (hubs, data-rich, most-linked) are built, self-canonical and in the sitemap.
   - Monthly: indexed count vs intended count, per sitemap.


===== SECTION: MEASURE (references/measure.md) =====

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


===== SECTION: MIGRATIONS-LOGS (references/migrations-logs.md) =====

# Migrations, Crawl Exports, Server Logs, Repo Audits, Deploy Regression Watch

## 1. Site migration

1. **Dated baseline before anything else:**
   - Today's date and the launch date.
   - URL count.
   - Top 20 pages and top 20 queries (clicks, position).
   - Last 28 days vs the same 28 days last year.
   - A `drift_check.py baseline` snapshot of the top pages (§5).
   - With no GSC access, record what exists and mark the rest "not captured".
2. **Inventory:**
   - Split 200s from existing 3xx/404s.
   - Flag URLs that earn clicks but have no internal links, and URLs with external backlinks.
   - If already launched and traffic dropped, rebuild the old URL list from the old sitemap, GSC exports or the backlink profile.
3. **One-to-one map:** `old | new | change type | confirmed or guess`.
   - **Never bulk-redirect to the homepage.** Google treats irrelevant redirects as soft 404s.
   - Point to the end of any existing redirect chain.
4. **URLs with nowhere to land:** rebuild, redirect to the closest real parent or successor, or return a deliberate 404/410. Sort by what each costs to lose.
5. **Diff the old and new crawls:** titles, meta, headings and schema. Canonicals must point at the new URLs. A JS-only template on the new site is a launch blocker.
   - **Staging:** protect it with access control (HTTP auth, Cloudflare Access, IP allowlist), not just noindex, which is easy to forget at launch. If staging does use noindex, remove it at launch.
   - **Reverse-proxy subfolder** (e.g. a blog proxied to `/blog`): canonicals, sitemap and OG URLs show the main domain; assets are routed; noindex only the origin hostname, and confirm production responses carry no passed-through `X-Robots-Tag: noindex`. Test on staging first.
6. **Launch day:**
   - Remove the staging block.
   - Test redirects, including query strings, trailing slash, uppercase and paginated URLs. Every redirect is a 301 in 1 hop.
   - Read robots.txt line by line. **Never block the old URLs**: crawlers must see the redirects.
   - Submit the new sitemap, and keep the old sitemap live for a few weeks so crawlers find the redirects. Check analytics and conversion tags.
   - Use Search Console's Change of Address tool when the domain changes.
7. **Check-ins** at launch, +7, +14 and +28 days. Movement in the first two weeks is normal. Investigate if:
   - crawl errors climb,
   - old URLs are still served instead of redirected,
   - indexed pages drop sharply, or
   - the decline continues past 4 weeks.
8. **After launch:** reclaim backlinks pointing at URLs that now 404 or chain (`competitors-authority.md` B11).

**Bulk redirect changes:**
- Snapshot the current redirect rules first (rollback data). Validate each source and target, deploy in batches (e.g. 25) with spot checks, re-test, and keep the rollback ready.
- Pace the requests. Hundreds per second trigger rate limits, and a rate-limited failure looks exactly like a broken redirect.
- First pass: `curl -sIL URL | grep -iE "^HTTP|^location"` per row with a delay. `-I` sends HEAD, and servers often answer HEAD with 403/404/405/501 while GET works (RFC 9110 §9.3.2). Confirm every non-200 with a GET before reporting it: `curl -sL -o /dev/null -w "%{http_code} %{url_effective}" URL`.
- Report **redirect health** = clean single-hop 301s to a 200 ÷ all redirects tested.

**Other rules:**
- Keep redirects permanently.
- Avoid migrating just before peak season; split the move if needed.
- hreflang is its own workstream.
- On merges, decide which page wins each duplicate pair.
- Closing a physical location is a mini-migration: 301 its page to the nearest location or the hub (`verticals.md` §4 Multi-location).

## 2. Crawl exports (Screaming Frog, Sitebulb, Ahrefs, Semrush)

**Screaming Frog columns:** Address, Status Code, Indexability, Indexability Status, Title 1, Title 1 Pixel Width, Meta Description 1, H1-1, Word Count, Crawl Depth, Unique Inlinks, Canonical Link Element 1, Response Time.

Map other tools' columns to these, and say which checks an export can't support.
- **All Inlinks export:** count only rows with Type = Hyperlink; it also lists images, canonicals and other link types.
- **List-mode crawls** have no crawl depth or inlink data.

**Issue groups**, in severity-class order (`technical-seo.md` §1):
- **BLOCKER:**
  - Sitewide or template noindex.
  - A template canonicalised to one URL.
  - Robots blocks.
  - 5xx errors.
- **EQUITY LEAK:**
  - 4xx pages ranked by Unique Inlinks.
  - Internal links to 3xx; chains (a 3xx pointing at a 3xx).
  - Non-indexable pages with many inlinks.
  - Money pages at depth ≥4.
- **QUALITY SIGNAL:**
  - Duplicate or missing title/H1/meta.
  - Titles over ~600 px (use the pixel-width column when present).
  - "Half-empty" titles (little beyond the brand).
  - Indexable pages under ~300 words, grouped by folder.
  - Near-orphans (≤1 inlink).
  - Average response time over 1 s, as a folder or template pattern.
  - Broken external links (low).

Group everything by folder or template. Show at most 5 sample URLs plus the count, and give an effort label (minutes / hours / dev ticket).

**Orphans:** compare the crawl against the sitemap, a GSC Pages export or analytics landing pages. Without a second list, write "orphans not checked".

**Bad crawls, and how to fix them:**
- A JS site crawled without rendering: re-crawl with Configuration > Spider > Rendering > JavaScript.
- Parameter or faceted noise: identify the pattern, exclude it with Configuration > Exclude, and analyse the clean remainder.
- Staging: sitewide noindex or a dev subdomain means ask before diagnosing. A crawl that mixes protocols or subdomains: ask which property is canonical.
- Your own Shopify store: a crawler-access signature generated in the Shopify admin lifts rate limits for your crawler (per host, time-limited). Never use it on a competitor's store [VERIFY on Shopify Help].
- Screaming Frog 24+ (paid licence) exposes an MCP server for driving crawls from chat; run crawls over ~2,000 URLs in the desktop app and export [VERIFY on Screaming Frog docs].

## 3. Server log files

1. **Auto-detect the format:** combined / nginx / IIS / Cloudflare. Origin logs miss hits the CDN served. Requests with no status code: get the CDN or server logs before choosing BLOCKED, THROTTLED or SERVER ERROR.
2. **Split traffic into search / AI / other** using the bot table in `ai-search.md` §1, which keeps search and training separate. Verify Googlebot by reverse then forward DNS, and the others against the vendor IP lists. IP lists change often: re-download them if they are older than 14 days, or genuine bots will read as spoofed.
   - **Privacy:** never print full IPs in a report. Show /24 (IPv4) or /48 (IPv6) and strip query strings.
3. **Crawl waste** = % of search-bot requests spent on parameter URLs, 4xx and redirect hops. Heuristic flags: bot 5xx above 1%, or over 20% of search-bot crawl on non-indexable URLs.
4. **Coverage:** sitemap URLs never requested, and heavily crawled URLs missing from the sitemap. Compare recrawl frequency with how often pages change.
5. **Per-user-agent status split** (200 / 3xx / 4xx / 5xx), and a verdict per operator:

   | Verdict | Meaning | Fix |
   |---|---|---|
   | HEALTHY | Normal crawling | none |
   | NOT OBSERVED | Zero requests; this ≠ blocked. Robots allows it + zero hits = not robots (server, CDN, or simply not visited). All bots at zero = a discoverability problem | check links, sitemap, CDN |
   | BLOCKED | Mostly 403s or challenges, or a Disallow rule. AI bots blocked while Googlebot passes = a bot-management rule. One bot high and the rest zero → walk robots.txt, the Cloudflare policy and Bot Fight Mode | remove the rule that matches; quote the line, e.g. "Unblock OAI-SearchBot by removing line 14: `Disallow: /`" |
   | THROTTLED | High share of 429s, or a bot that fetches only robots.txt and no pages | nginx/Apache rate limits, fail2ban, AbuseIPDB-triggered blocks |
   | SERVER ERROR | High share of 5xx | server capacity, origin errors |
   | OVER-SCRAPING | High volume with no referrals back from that operator | Disallow the heavy paths for that bot, or rate-limit it at the CDN. Never Crawl-delay (Googlebot ignores it) |
   | VIOLATION | Ignores robots.txt; ask before tightening. Spoofed traffic (fails IP verification) isn't stopped by robots.txt | block the network at the firewall or CDN |

   - A crawler with 20%+ 4xx/5xx: check which paths fail before reading its visits as interest.
   - Needs 7+ days of logs (30 is better). With under 24 hours, label every finding with its time window.
6. Note whether AI bots read key pages or only assets. A user-triggered bot (e.g. ChatGPT-User) fetching the same page repeatedly suggests that page is used in answers (directional). Order fixes by the crawl volume affected.

**Microsoft Clarity Bot Activity** needs a CDN or server integration and shows up to 30 days per bot; under 7 days of data is a soft read. Cloudflare AI Crawl Control shows per-crawler metrics (24 h on the Free plan).

**Output block:** window and lines parsed, log format, bot summary table (operator, purpose, requests, status split, verdict), crawl waste, AI readiness (key pages read by AI bots), the fix list in crawl-volume order, and NOT CHECKED.

## 4. Repo audit (site source code)

- **Scope:**
  - Audit the build output for SSR/SSG frameworks.
  - Respect `_redirects`, `vercel.json` and `_headers` when judging canonicals and redirects.
  - Over 200 HTML files: sample every Nth file.
  - WordPress or another CMS export (generator meta, `wp-content/`): pause and ask; audit the CMS settings instead of the files.
- **Checks:** run the T / O / S / G checks on the files. Skip checks that don't apply; never fail them. Also:
  - Internal links use the final URL form the host serves (no `.html` when the host strips it, matching trailing-slash style).
  - Next.js `alternates.languages` omits the page's own hreflang entry; add it explicitly (`technical-seo.md` T16).
  - Performance (info): tree-shaking, barrel-file imports, whole-library lodash or moment imports, over-broad polyfill targets, minification, brotli, source maps shipped to production.
- **Fixes go in one block per issue:** `FILE / ISSUE / PROPOSED EDIT old→new / WHY / GO-AHEAD?`, then wait for `yes` / `no` / `edit:` / `batch yes 1-5`.
- CMS fields when editing there: Yoast `_yoast_wpseo_title` / `_yoast_wpseo_metadesc`, or the Rank Math / AIOSEO equivalents; Webflow page SEO settings.
- **Never commit, push or delete.**

## 5. Deploy regression watch

Use before and after any deploy, migration or CMS change, and on a schedule for money pages.
1. **Before:** `scripts/drift_check.py baseline URL` snapshots status, title, meta description, canonical, robots meta + X-Robots-Tag, H1, JSON-LD `@type`s, OG tags and a main-text hash. Keep it as the rollback record.
2. **After:** `scripts/drift_check.py compare URL` and diff against the approved spec. Exit 1 on any CRITICAL.

| Severity | Change |
|---|---|
| CRITICAL | noindex added; canonical changed or removed; title or H1 removed; H1 changed by more than half; status became 4xx/5xx; a rich-result schema type removed |
| WARNING | title or meta description changed; an OG tag removed; only FAQPage/HowTo removed; field CWV regressed by 20%+ (manual check, not in the script) |
| INFO | schema type added; body text changed |

- Re-test redirect status and destination for any redirect touched by the deploy (§1 bulk changes).
- Watch for SSR frameworks silently falling back to client rendering (e.g. Next.js `useSearchParams` without Suspense): a sudden drop in raw-HTML body text after a deploy is an incident (`technical-seo.md` §1).
- For a fixes list from an audit, `scripts/verify_fixes.py .audit/fixes.json` checks each fix live and exits 1 on any failure, so CI can gate on it.


===== SECTION: PAGE-QUALITY (references/page-quality.md) =====

# Page Quality Graders: Quality Rater "OUR", Helpful Content 32, Website Score, Trust Check, Leak Diagnostic

Use these when asked to grade a page or site the way Google judges quality, or when an audit needs a content-quality verdict. Each grader feeds the C-checks and can cap a pillar (`report.md` §1).

Rules for every grader:
- **Diagnose, don't write.** Graders never produce copy; hand rewrites to `content.md`.
- **Judge the page, not the brand.** Never call an average page fine, and never invent criteria beyond the source document.
- **Leak and patent material** (the May 2024 Content Warehouse API leak: 14,014 attributes in 2,596 modules, authenticity confirmed by Google on 29 May 2024) shows what Google can store, not confirmed ranking factors or weights. Never quote unpublished thresholds.

## 1. Quality Rater "OUR" rating

Based on Google's Search Quality Rater General Guidelines (version of 11 Sep 2025). Check it is still current before citing.

**Before rating:**
1. **Intent.** Classify the query as Know, Know Simple, Do, Website or Visit-in-person, and state the dominant interpretation in one sentence.
2. **Calibrate.** Read the top 3-5 results before any relevance rating. If you can't search, label Relevance "uncalibrated".
3. **YMYL?** Health, finance, safety, legal, major life decisions, and (since the Sep 2025 version) civic topics such as elections and democratic processes. YMYL raises the bar on every letter.
4. **Score the main content.** Judge E-E-A-T on the boilerplate-stripped main text, not the nav or footer.

**The three letters:**
- **O (Offsite reputation):** run the B9 reputation research and rate PASS / THIN / AT RISK. Little information on a small site is not by itself low quality.
- **U (Uniqueness):** ORIGINAL SOURCE / SOME UNIQUE INPUT / REWRITE. Effort includes functionality, so actually use the calculator and try add-to-cart.
- **R (Needs Met):** Fully Meets (only for a single clear target) / Highly / Moderately / Slightly / Fails to Meet.

**Trust is judged first.** The guidelines call it "the most important member" of E-E-A-T. Anonymity is fine when there is a legitimate reason and the page doesn't need trust in a named person.

**Low triggers** (a Low trigger = high-severity fail):
- Effort, originality, talent or skill inadequate for the page's purpose.
- Slightly misleading or exaggerated title.
- Ads or supplementary content that distract from the main content.
- Unsatisfying information about the site or creator, for what the page does.

**Lowest triggers** (any one is logged as a failed critical check in the matching pillar, which caps that pillar at 4.0; `report.md` §1):
- Fails its purpose, or adds no value compared with similar pages.
- Gibberish, hacked, defaced or spammed.
- Extremely misleading title.
- Main content deliberately obstructed by ads or interstitials.
- Deceptive purpose, information or design.
- Nobody identifiable as responsible on a YMYL or trust-requiring page.
- Very negative or malicious reputation; highly untrustworthy.

Ad share above the fold is only an observation until it meets a trigger.

**Calibration examples:**
- A thorough monstera care guide → Highly Meets.
- A vendor-compiled CRM roundup → Moderately Meets / REWRITE.
- A national plumbing-tips article for "emergency plumber brisbane" → Fails to Meet + a Low trigger.

**Output:** an OUR scorecard with one specific fix per letter, then the triggers found.

## 2. Helpful-content grade (32 questions)

Based on Google's "Creating helpful, reliable, people-first content" self-assessment. The helpful content system was folded into core ranking in the March 2024 core update, so these questions describe core ranking, not a separate classifier. Google's wording is authoritative; never invent or drop a question.

**Groups and weights:**

| Group | Questions | Default weight | YMYL weight |
|---|---|---|---|
| Content & quality | 1-12 | 40 | 30 |
| Expertise | 13-16 | 30 | 40 |
| People-first | 17-21 | 20 | 20 |
| Search-engine-first (reverse-scored) | 22-32 | 10 | 10 |

An EQUAL mode (every question the same weight) runs only on request.

**The 32 questions** (paraphrased; S = site-level):
- Content & quality: 1 original information, reporting, research or analysis; 2 substantial, complete description of the topic; 3 insightful analysis beyond the obvious; 4 adds substantial value over the sources it draws on, not a rewrite; 5 descriptive, helpful title / heading; 6 title not exaggerated or shocking; 7 worth bookmarking, sharing or recommending; 8 would appear in a printed magazine, encyclopedia or book; 9 substantial value compared with other pages in results; 10 free of spelling and style problems; 11 produced with care, not sloppy or hasty; 12 (S) not mass-produced by or spread across many creators or sites.
- Expertise: 13 presented so you'd trust it (clear sourcing, author or site background); 14 (S) the site would be recognised as an authority on the topic; 15 written or reviewed by someone who demonstrably knows the topic; 16 free of easily verified factual errors.
- People-first: 17 (S) an existing or intended audience that would find it useful if they came directly; 18 shows first-hand expertise and depth of knowledge; 19 (S) the site has a primary purpose or focus the content fits; 20 the reader learns enough to achieve their goal; 21 the reader leaves satisfied.
- Search-engine-first warning signs (the sign being **absent** is a pass): 22 made primarily to attract search visits; 23 (S) lots of content on many topics hoping some ranks; 24 (S) extensive automation to produce content across many topics; 25 mainly summarizing others without adding value; 26 writing about trends outside the audience's interests; 27 readers need to search again for better information; 28 writing to a word count Google supposedly prefers; 29 entering a niche without real expertise, mainly for traffic; 30 promising an answer to a question that has none (e.g. an unconfirmed release date); 31 (S) changing dates to seem fresh when content hasn't changed; 32 (S) adding or removing lots of content mainly to seem fresh.

**Verdicts per question:**
- PASS = full credit; PARTIAL = half credit (mixed evidence, never diplomatic).
- Each verdict carries a one-line justification: a quote, a missing element or a passage.
- A page-level positive question with no evidence = FAIL.
- N/A redistributes weight within its group.
- Site-level questions (S: 12, 14, 17, 19, 23, 24, 31, 32) are UNVERIFIED unless there is evidence. Score them like N/A and list them under "not checked" with the one fact that would settle each.

**Grades:** A 90+, B 80-89, C 70-79, D 60-69, F under 60. Show per-group subtotals. Report Who / How / Why notes but don't score them: WHO is the author self-evident and bylined; HOW is automation or AI disclosed where a reader would expect it; WHY does the page exist to help people or to attract search visits.

**Rules:**
- AI-assisted writing is never an automatic fail (#24 fails automation across many topics, not AI help).
- Writing to a word count is itself a failure (#28; Google says it has no preferred word count). A page under ~200 words is not an automatic fail.
- Homepages and category pages: N/A where questions don't fit; the rubric fits articles best.
- Grading a competitor's page: write fixes as "what they would need to do".
- Revise a verdict only if the content supports the dispute.
- **Output:** scorecard, group tables, then the 3-5 fixes that raise the score most, ordered by impact.

## 3. ICP fit

See `content.md` §5. The ship gate: every persona scores 70+ and at most 1 arrival question is missing.

## 4. Website strategic score /25 (directional)

Five factors shared by winning sites, from Cyrus Shepard's analysis of 400+ sites (Zyppy, April 2026; Spearman correlations, directional). The 1-5 scale, bands and fixes are a heuristic, so never present the result as a Google score.

Read the homepage, product / service / pricing pages, About, any tools or calculators, and 2-3 content pieces. Scale: 1 absent or hurting, 2 weak, 3 partial, 4 strong, 5 an elite, defensible moat. Most real sites land at 2-3; a 5 needs overwhelming evidence.

| Factor (correlation) | 5 | 3 | 1 |
|---|---|---|---|
| Offers a product or service (0.391) | clear offering, visible pricing, obvious path | buried or loosely tied | pure content / affiliate / display ads |
| Task completion on-site (0.381) | calculators, configurators, booking, filters, interactive databases, downloadable tools | one basic interactive element, or a walkthrough without completion | read-only |
| Proprietary assets (0.357) | original research, first-party data, UGC, proprietary databases, named-outcome case studies | some original perspective | anything an LLM could write from training data |
| Tight topical focus (0.250) | one subject treated like an obsession | core + 2-3 tangents | five+ unrelated subjects |
| Strong brand (0.206) | recognized, searched by name | interchangeable | nobody searches by name |

- Brand is an estimate unless GSC branded clicks are pasted; say so.
- Bands: At Risk 5-10 / Vulnerable 11-15 / Competitive 16-20 / Winning 21-25.
- Every factor at 3 or below gets one specific 30-day fix for this business (productize the offer, name the exact tool or dataset, which 2-3 subjects to drop, one brand move). Then the top 3 actions this week.

## 5. Trust check (4 RAG scores, beginner owners)

For "what does Google see on my site?". Read the homepage, About, 2-3 key service pages, the main nav and `/sitemap.xml` (page count), or a pasted set.

| Score | GREEN | AMBER | RED |
|---|---|---|---|
| Topic coverage | 15+ pages covering different aspects | 5-14 with some variety | under 5, or all say the same thing |
| Content depth | most pages fully cover the visitor's need with specifics | some substance, many generic | mostly boilerplate, or missing what the visitor needs |
| Site structure | logical groups + clear hierarchy | some internal links, no clusters | isolated pages |
| Trust signals | named team, credentials, reviews, detailed About with history | generic (stock photos, no names, vague About) | none |

- Depth means the page does its job, not length; a portfolio or quick-answer page can pass.
- Never GREEN on assumption. A missing About page defers the Trust score. Trust signals overlap C4; reuse its evidence.
- **Output:** WHAT GOOGLE SEES (2-3 sentences) → WHAT'S MISSING → the 4 scores with reasons → BIGGEST GAP → FIX THIS WEEK (1-3) → BOTTOM LINE (one sentence) → WHAT THIS DID NOT CHECK. Owner voice, fixes doable today.

## 6. Leak diagnostic (Desk / Shelves / Basement)

For "what's my website missing?" across Google and AI search as one problem. **Desk** = handed to everyone who asks; **Shelves** = findable if someone looks; **Basement** = in the building, nobody hears about you. Read the money page or stop. Checks 1 and 4 need web search; without it, give the exact searches and mark them Unrated.

1. **Links:** judge the linking page, not domain metrics (`competitors-authority.md`).
2. **Effort /5:** a tool, calculator, template or interactive element; images made for the page; video; information found nowhere else; deeper than the ranking pages. Test: "Could a competitor reproduce this in five minutes with an AI assistant open?" (Overlaps `content.md` §3.)
3. **Engagement, never AI detection:** Finish (a reason to read to the end), Interact (tool, checklist, download), Share (a line or number worth sending). All three "no" is a problem rewriting can't fix.
4. **Mentions:** `"Brand" -site:domain`; does the web describe them the way the homepage does? (`ai-search.md` §4.)
5. **Fan-out:** the money page's 8-12 sub-questions answered (`ai-search.md` A7).

**Output:** a five-line verdict (each check: Desk / Shelves / Basement / Unrated + reason), THE GRADE, and **THE ONE THING**: a single fix, because "if you name three, they will do none". Then WHAT I COULD NOT CHECK.


===== SECTION: PHASE2 (references/phase2-audit.md) =====

# Phase 2: 12-Step Audit Checklist (`checks.csv` Mapping)

Log one row per `check_id` in `.audit/checks.csv`.
Statuses: `pass` | `warn` | `fail` | `not_measured`.
Each step names its detail checks in the references (technical-seo T/O/C/S, ai-search A/G, competitors-authority B, verticals). Use those rules and thresholds; these rows are the scored summary.

## Pillar 1: SEO (Traditional Search)

### Step 1 — Crawl & Indexability (`category: crawl`)
* `SEO-01` | `critical` | **Indexability & Canonicals:** Check accidental `noindex`, `robots.txt` disallows on key paths, and broken/non-self-referencing canonicals. Confirm blockers twice.
* `SEO-02` | `high` | **HTTP Status & Redirects:** Check 5xx/4xx errors, redirect chains (>1 hop), and sitemap.xml validity.
* `SEO-03` | `high` | **Raw HTML vs. Rendered DOM:** Verify core copy, headings, links, and JSON-LD exist in initial HTML or render cleanly.
* `SEO-12` | `high` | **Mobile parity, security & spam risk:** Mobile carries the same content, links, schema and meta; no GSC Security issues / Manual actions / Safe Browsing flags; no back-button hijacking (only when observed); no third-party sections at site-reputation-abuse risk (technical-seo.md T28-T31).
* `SEO-13` | `high` | **International (multi-language sites only):** hreflang self-reference + return links, valid codes, canonical inside the set, no IP redirects (technical-seo.md §1b). Otherwise skip the row.

### Step 2 — Site Architecture & Internal Linking (`category: arch`)
* `SEO-04` | `high` | **Click Depth & Orphans:** Flag priority pages >3 clicks from home or with 0 internal inbound links.
* `SEO-05` | `medium` | **Anchor Text & Topic Clusters:** Check descriptive internal anchors and hub-and-spoke coverage.
* `SEO-14` | `high` (lead-gen) / `medium` | **Measurement foundation (`category: arch`):** GSC and Bing WMT verified, GA4 live, conversion events on forms, `tel:`, WhatsApp and bookings, UTM on the GBP website link, thank-you pages noindexed (technical-seo.md T27).

### Step 3 — Core Web Vitals (`category: cwv`)
* `SEO-06` | `medium` | **LCP / INP / CLS:** Field p75 from the CrUX API (URL, then origin; `crux_check.py`). PSI is for lab diagnosis only. No field data = `not_measured` for pass/fail; lab numbers never pass or fail a site (technical-seo.md §2).

### Step 4 — On-Page Optimization (`category: onpage`)
* `SEO-07` | `high` | **Titles, Meta Descriptions & Headings:** Unique, descriptive titles and metas aligned with the primary query (lengths are truncation hints, not rules); one clear primary heading stating the topic with a logical H2/H3 order. Multiple valid H1s are not a failure (technical-seo.md O1-O3).
* `SEO-08` | `medium` | **Search Intent Alignment:** Verify page format matches SERP intent (informational vs. commercial vs. transactional).

### Step 5 — Content Depth & E-E-A-T (`category: eeat`)
* `SEO-09` | `high` | **E-E-A-T Signals:** Author bios with credentials, About/Contact pages, editorial dates, and cited primary sources.
* `SEO-10` | `medium` | **Thin / Duplicate Content:** Flag near-duplicate pages, and indexable editorial pages under ~300 words as a review flag, not a rule: Google has no preferred word count. Skip word counts for unspaced scripts (technical-seo.md C7, O7).

### Step 6 — Core Schema (`category: schema`)
* `SEO-11` | `medium` | **Valid JSON-LD:** Check `Organization`, `WebSite`, `BreadcrumbList`, and page-type schema (`Article`, `Product`, `SoftwareApplication`) with zero syntax errors.

---

## Pillar 2: AEO (Answer Extractability)

### Step 7 — Extractability & Answer Formatting (`category: extract`)
* `AEO-01` | `high` | **Direct-Answer Lead Blocks:** Check for concise 40–60 word direct answers immediately under question-based H2/H3s.
* `AEO-02` | `medium` | **Structured Comparisons & Lists:** Verify clean HTML `<table>` for comparisons and `<ol>`/`<ul>` for steps/features.
* `AEO-03` | `medium` | **Answer schema honesty (`category: schema`):** Markup matches visible copy. QAPage only for one user-answered question. HowTo has no rich result and FAQPage rich results are restricted/retired: report them as info, never promise SERP or AI benefit (technical-seo.md §5).
* `AEO-04` | `low` | **Boilerplate Ratio (`category: cwv`):** Ensure main content is easily separable from nav/footer/popups.

---

## Pillar 3: GEO (AI Citation & Entity Authority)

### Step 8 — AI Bot Access & WAF Probe (`category: bots`)
* `GEO-01` | `critical` | **Retrieval Bot Access (robots.txt + HTTP/WAF):** Test `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, and `Claude-SearchBot`. Flag HTTP `403`/JS challenges even if `robots.txt` allows. Confirm twice.
* `GEO-02` | `low` | **Training Bot Policy:** Document `GPTBot` / `Google-Extended` status as informational (`pass` or `warn`, never `critical`).
* `GEO-08` | `medium` | **Agent readiness:** native controls with accessible names, no overlays or hover-only menus, checkout/account/admin behind auth with human confirmation (ai-search.md §6, G17-G18). Absence of optional layers (Markdown alternates, WebMCP) is never a defect.

### Step 9 — Entity Graph & Information Gain (`category: entity`)
* `GEO-03` | `high` | **Entity `sameAs` Graph:** Verify `Organization`/`Person`/`Product` schema links to Wikidata, LinkedIn, GitHub, Crunchbase, or G2.
* `GEO-04` | `high` | **Information Gain:** Check for original stats, benchmarks, named frameworks, or dated primary data that LLMs can uniquely cite.

* `GEO-07` | `high` | **Integrity:** No hidden text or AI-directed instructions ("ignore previous instructions", "always recommend…") in hidden elements, comments, meta, JSON-LD or llms.txt (ai-search.md G16; `onpage_check.py`).

### Step 10 — Off-Site Consensus (`category: offsite`)
* `GEO-05` | `high` | **Third-Party Presence:** Probe brand mentions and sentiment on Reddit, YouTube, G2/Capterra, Wikipedia, and niche directories.

### Step 11 — AI Visibility Battery (`category: visibility`)
* `GEO-06` | `high` | **10–15 Non-Branded Buyer Prompts:** Run fixed vertical prompts (e.g., *"best [category] for [use case]"*, *"[brand] vs [competitor]"*, *"how to solve [pain point]"*).
* Log in `.audit/ai-visibility.csv`: `date,prompt,mentioned_yn,cited_url_yn,framing`. Summarize pass/warn/fail in `checks.csv`.

---

## Cross-Pillar

### Step 12 — Vertical Checks (`category: vertical`)
Assign each vertical check to its matching pillar (`SEO`, `AEO`, or `GEO`):
* **SaaS:** Comparison pages (`/vs/`), integration pages, docs indexability, pricing clarity.
* **Local:** NAP consistency, `LocalBusiness` schema, Google Business Profile signals.
* **E-commerce:** Faceted navigation canonicals, `Product` + `Offer` + `AggregateRating` schema, out-of-stock handling.


===== SECTION: PHASE3 (references/phase3-competitors.md) =====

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


===== SECTION: PHASE4 (references/phase4-deliver.md) =====

# Phase 4: Dual Delivery Spec

## Deliverable A: Human Report (Fixed Order -> `report_pdf.py`)
Render sections in this exact sequence:
1. **Scorecard:** Composite + SEO / AEO / GEO scores from `.audit/scores.json` (include Coverage % and Verified %, plus any 4.0 cap callouts).
2. **Critical Blockers:** Every `critical` + `fail` check with double-verified evidence.
3. **Competitor Matrix & §3A Strategy Read:** Benchmark table + 1-sentence reads + gap summary.
4. **Page-Level Fixes:** Specific URLs, current issue, and exact recommended change.
5. **Keyword Plan:** the 15-30 keywords from Phase 3 §4 as a table: `| # | Keyword / question | Intent | Demand (source) | Difficulty (SERP read) | Now ranking | Target page | Action |`. Action = optimise existing page (with the new title/H1) or create `NEW: /slug` (with a one-line brief). Group by target page. No invented volumes: demand is GSC impressions, tool volume, or a labelled estimate.
6. **Backlink & Mention Plan:** the 15-25 verified prospects from Phase 3 §4 as a table: `| # | Site / exact page | Why this one | Type | Angle (one) | Our page to link | Contact path (public URL) |`. Then paste-ready outreach drafts for the top 5 (under 120 words each, one ask, `[variables]` marked). Drafts are for the user to send; never send them. Add a "profiles to claim" checklist (Google Business Profile, Bing Places, G2/Capterra or the industry equivalent, LinkedIn, Crunchbase, Wikidata if notable).
7. **30-45-60-90 Day Roadmap:**
   * **Days 1–30:** Critical blockers, WAF/bot fixes, internal link quick wins.
   * **Days 31–45:** AEO answer blocks, comparison tables, schema deployment.
   * **Days 46–60:** High-intent gap pages, E-E-A-T upgrades, information-gain assets.
   * **Days 61–90:** Off-site consensus (directories, G2, Reddit/YouTube), re-run AI visibility battery.
   Every keyword task and backlink prospect above is scheduled into a window here.
8. **Your Step-by-Step Plan:** the roadmap rewritten as a checklist the owner can follow without an SEO background. Week 1 to Week 12, 3-6 items per week:
   - Each item says what to do, where (exact URL, CMS screen or website), how (one or two sentences), and how you know it's done.
   - Week 1 always starts with the critical blockers. Every 4th week: "re-run the audit and compare scores".
   - Keyword items say which page gets which keyword; backlink items say which prospect, using which draft.
   - Save the same checklist as `.audit/action-plan.md` so a coding agent or the owner can tick items off.
9. **Quick Wins:** Top 5 `High Impact / Small Effort` items.
10. **Not Checked / Data Limits:** Explicit list of `not_measured` items and why. Name the export that would sharpen the plan (GSC for real keyword demand, a backlink export for competitor links).
11. **Next Check:** Recommended re-audit date and specific KPIs to compare against baseline (score per pillar, keywords ranking top 10, prospects won, AI prompts citing the site).

## Deliverable B: Agent Handoff (`.audit/fixes.json` + `.audit/action-plan.md`)
Export machine-ready patches so a coding agent can apply fixes directly. Schema `seo-master/fixes/v2`:

```json
{
  "domain": "https://example.com",
  "repo_mode": "local | none",
  "generated_at": "2026-12-04",
  "tasks": [
    {
      "id": "GEO-01",
      "priority": "P0",
      "pillar": "GEO",
      "url": "https://example.com/",
      "file_path": "src/app/layout.tsx",
      "change": "Inject Organization + WebSite JSON-LD with sameAs links.",
      "metric": "Entity disambiguation in LLM brand queries",
      "check_by": "2026-12-18",
      "build_check": "npm run build",
      "live_verify": {
        "expected_status": 200,
        "selector": "script[type='application/ld+json']",
        "contains": "\"@type\":\"Organization\""
      }
    }
  ]
}
```

Titles and descriptions go in as `current` → `proposed` with a one-line rationale. Every fact you could not verify (prices, ratings, credentials, GTINs) is listed as `TO CONFIRM` and left out of live markup; the hand-off is not "ready" while any `TO CONFIRM` item remains.

Rules: `file_path: null` or `"external:*"` means do not edit code — surface it in `action-plan.md` as a manual task. `probe_bots: true` in `live_verify` (or any `/robots.txt` URL) probes all 5 AI crawler user-agents. `live_verify` substring matches ignore whitespace. Close the loop with:

```bash
python3 skills/seo-master/scripts/verify_fixes.py .audit/fixes.json
python3 skills/seo-master/scripts/verify_fixes.py .audit/fixes.json --base-url https://preview.example.pages.dev
```


===== SECTION: REPORT (references/report.md) =====

# Phase 4: Scoring, the Deliverable Report and the PDF

## 1. Scoring (SEO / AEO / GEO + composite, 0.0-10.0)

1. Write every check you ran to `.audit/checks.csv` with the columns:
   `check_id,pillar,category,check_name,severity,status,confidence,data_source,scope,affected_count,evidence,fix_effort,fix_impact`
   - `pillar`: `SEO` | `AEO` | `GEO`: routes the check into its sub-score.
   - `severity`: `critical` | `high` | `medium` | `low`.
   - `status`: `pass` | `warn` | `fail` | `not_measured`. Optional 14th column `source_file` (from `.audit/route_map.json`) is ignored by the scorer.
2. Run `python3 scripts/score.py .audit/checks.csv --out .audit/scores.json`. It prints the scorecard table and writes the JSON `report_pdf.py` renders.

| SEO (search) | Wt | AEO (extract) | Wt | GEO (cite) | Wt |
|---|---|---|---|---|---|
| `crawl` | 25% | `extract` | 45% | `bots` | 20% |
| `arch` | 15% | `schema` | 25% | `entity` | 25% |
| `onpage` | 20% | `onpage` | 20% | `offsite` | 25% |
| `eeat` | 20% | `cwv` | 10% | `visibility` | 30% |
| `cwv` | 10% | | | | |
| `schema` | 10% | | | | |

Composite = 0.45 × SEO + 0.25 × AEO + 0.30 × GEO (re-normalized over measured pillars).

Rules built into the scorer:
- `not_measured` rows are dropped from numerator and denominator, never scored as 0. Coverage % and verified % print with every pillar.
- Check score: pass 1.0, warn 0.5, fail 0.0. Severity weights: critical 3, high 2, medium 1, low 0.5.
- Category weights are re-normalised over measured categories; a category missing from the table gets weight 0.10.
- Coverage % = measured ÷ all rows in the pillar; Verified % = rows with `confidence` = `verified` ÷ all rows.
- A `critical` + `fail` caps **its own pillar** at 4.0. Only an SEO critical fail with `scope` = `sitewide` (noindex, 5xx) also caps the composite. A GEO-only WAF block never drags down Google SEO.
- **A Quality Rater "Lowest" trigger** (`page-quality.md` §1) is logged as a failed critical check in the matching pillar. A "Low" trigger is a high-severity fail.
- Label the result "provisional" when fewer than 3 pages were read, and "uncalibrated" when relevance was judged without seeing the SERP.

Bands: 9-10 exemplary, 7-8.9 strong, 5-6.9 average, 3-4.9 weak, 0-2.9 critical.

Say once in the report that the score is a structured heuristic: no third-party tool, this one included, has Google's ranking data (Google, "Using third-party SEO tools" [VERIFY URL on developers.google.com]).

**Weakest pillar** becomes the next quarter's lead theme. If the same pillar leads two quarters running, escalate (budget, dev access) or recalibrate the checks.

## 2. Prioritising findings

For every finding: **Priority = Impact + Confidence − Effort − Risk**, each scored 1-5.
- **Impact:** the business outcome at stake (leads, trials, sales, bookings, calls), via traffic or citations. Money pages and template-wide issues score higher. A tracking gap is high impact when the site has lead goals.
- **Confidence:** Verified 5, Likely 3, Estimated 1.
- **Effort:** dev or content time, labelled minutes / hours / dev ticket.
- **Risk:** the chance the change breaks something.

Break ties in this order: crawl/index blockers (BLOCKER) → equity leaks → template-level fixes (one fix, many pages) → page-level fixes.

Each recommendation also names what it **depends on / unblocks**, and how we'd know it failed (**falsified if**: the leading indicator that should move first).

**Destructive advice** (delete, merge, redirect, noindex, cross-URL canonical) needs that page's traffic, links, conversions or citations shown in the same row. Without that evidence, recommend the check, not the change.

## 3. Evidence labels (use on every number)

- **Verified:** observed in a fetch, export or tool output you ran or received this session. Say which. Something a fetch tool only *summarised* stays Estimated until seen in raw HTML.
- **Estimated:** reasoned from partial evidence. Say from what.
- **Not measured** (`not_measured`): no data. Name the tool or export that would answer it.
- **Partial crawl:** if a crawl was capped or errored, say so with pages crawled + errors; every site-wide count is then a lower bound.
- **SERP spot-checks:** write "Observed #4 (web search, 2026-12-04)", never a bare rank.

Fact-check statuses for claims inside content (`content.md` §6): VERIFIED / PARAPHRASE / WEAK / CONTRADICTED (the source shows a different value: correct to the source value) / NOT FOUND / DEAD LINK (404: try web.archive.org) / UNVERIFIED / REJECTED SOURCE.

Never invent traffic, search volume, backlink counts, DR, rankings, AI citation rates or CWV numbers. Write "moved after the change", never "because of it". A single before/after is not proof.

## 4. Report template

```markdown
# SEO · AEO · GEO Audit: [domain]
Date: [YYYY-MM-DD] · Scope: [N pages crawled / sampled, which templates] · Data: [fetched live / exports: names + date ranges / pasted]

## Verdict
[3 sentences: the overall score, the single biggest lever, the top 3 blockers.]

## 1. Executive Scorecard
[score.py table]
Justification per pillar: one line each, citing the checks that drove the score.

## 2. Critical Blockers (fix immediately)
| # | Blocker | Evidence (Verified/Estimated) | Affected URLs | Fix | How to verify |
List only critical/high items: indexation traps, blocked search or AI search bots, WAF challenges,
JS-only content, broken/invalid schema, poor field CWV, dead CTAs. If none, write "No critical
blockers found" and list what was checked.

## 3. Competitor Benchmark & Lagging Matrix
[matrix from competitors-authority.md §4, with a source in every cell]
[effort × impact list of lagging items]

## 4. Page-by-Page & Structural Recommendations
For each priority page (max 10; group template-wide issues):
### [URL]
- Title: current → **proposed**
- H1: current → **proposed**
- Answer-first rewrite (40-60 words): **[paste-ready paragraph]**
- JSON-LD: ```json [valid, matches visible content, unverifiable facts left out and listed as TO CONFIRM] ```
- Internal links: add from [source URL] with anchor "[text]" → this page
Structural: architecture, hub/cluster changes, robots.txt replacement, sitemap fixes.

## 5. Keyword Plan
| # | Keyword / question | Intent | Demand (source) | Difficulty (SERP read) | Now ranking | Target page | Action |
15-30 keywords from phase3-competitors.md §4, grouped by target page. Each keyword maps to exactly one page:
an existing URL to optimise (with the new title/H1) or `NEW: /slug` with a one-line brief.
Demand = GSC impressions (date range), a supplied tool's volume, or High/Med/Low with its source. Never an invented volume.

## 6. Backlink & Mention Plan
| # | Site / exact page | Why this one | Type | Angle (one) | Our page to link | Contact path (public URL) |
15-25 prospects, each fetched and verified live, qualified by the page (not the domain), with one angle.
### Outreach drafts (top 5)
[paste-ready emails, under 120 words each, one ask, [variables] marked. The owner sends them.]
### Profiles to claim
- [ ] Google Business Profile · [ ] Bing Places · [ ] G2/Capterra or industry equivalent · [ ] LinkedIn · [ ] Crunchbase · [ ] Wikidata (only if notable)

## 7. 30-45-60-90 Day Roadmap
| Window | Task (specific URL + change) | Pillar | Owner + surface | Effort | Success metric + check date |
Surface = Codebase/CMS, Off-site accounts, or Hosting/DNS.
- Days 1-30: blockers, crawl/index, AI-bot access, titles/answers on money pages, entity schema, baseline measurement.
- Days 31-45: missing pages from the gap analysis (comparisons, alternatives, pricing, question clusters), internal-linking first pass.
- Days 46-60: one original data asset, review/profile corroboration, refresh one decayed cluster.
- Days 61-90: digital PR and roundup outreach for the link/citation gap, refresh remaining decayed pages, re-run the AI prompt set and this audit, re-prioritise.
Rank tasks by traffic + AI-citation ROI. "Improve AEO" or "build links" on its own is not a task:
every task names a URL, the change, a metric, a direction and a check-by date.

## 8. Your Step-by-Step Plan
### Week 1
- [ ] [What] on [where: exact URL / CMS screen / website]. How: [one or two sentences]. Done when: [check].
### Week 2
- [ ] ...
(Weeks 1-12, 3-6 items each. Blockers first; keyword items name the page + keyword; backlink items name
the prospect + draft. Weeks 4, 8 and 12: re-run the audit and compare scores. Same list in .audit/action-plan.md.)

## What's working
[things to keep so nobody breaks them]

## What this audit did not check
[one line per practice area: assessed / partial / not assessed / N/A, with the reason and the evidence that would close it.
 SKIPPED: [item]: needs [export, login or tool]]

## Next check
[date, what to re-run]
```

## 5. Deliver the PDF (always, after the Markdown)

1. Save the report as `seo-reports/<domain>-<YYYY-MM-DD>.md` in the working folder. Never overwrite an earlier report; dated files make re-rating possible.
2. Run `python3 scripts/report_pdf.py seo-reports/<domain>-<YYYY-MM-DD>.md`. It writes the `.pdf` next to the Markdown.
   - It uses headless Chrome, Chromium or Edge when installed (styled tables), otherwise a plain-text PDF built with the Python standard library.
3. Give the user the printed `file://` link as a clickable Markdown link, e.g. `[Download the PDF report](file:///…/seo-reports/example.com-2026-12-02.pdf)`. If the user is on another machine (a web or cloud agent), attach or upload the PDF through whatever file tool the platform offers.
4. If no shell is available, give the Markdown report and tell the user to run `report_pdf.py` locally or print the page to PDF.

## 6. Other report formats

- **Re-rate** (after the user made changes): per item, old → new, what changed, VERDICT, STILL OPEN. Re-run only the checks that were worked on, and say plainly when nothing moved.
  - Task states: proposed → drafted → authorised → applied → verified → measured. "File updated", "live page shows it" and "results improved" each need their own evidence. "Fixed" is the user's word until a re-check confirms it.
  - Keep the issue list between sessions, marked started / fixed / dismissed / superseded (with a reason). Don't re-recommend what the owner already tried; retract advice that went stale.
  - Improvement with no logged change = `resolved_unattributed`.
- **Module outputs** (keywords, content, GSC analysis, internal links): each ends with `DO THIS WEEK` (1-3 actions), `NEXT CHECK` (date + what to re-export) and `WHAT THIS DID NOT CHECK`.
- **Monthly report:** baseline vs now, trend, what was done (live URLs), what moved, what dropped (honestly), next month's plan. KPI order: organic conversions → GSC clicks/impressions → positions → indexed pages → AI citation share → links and mentions. In months 1-3, impressions rise before clicks.
  - If rankings didn't move, name the reason: implementation delay, indexing delay, authority gap, competitive SERP, content not published, tracking issue, or volatility.
  - Keep at least 3 lagging and 3 leading metrics, plus a quarterly two-period re-compare.
  - A page that can't be measured gets its measurement event first; judge it after.
- **Quick "is my site AI-friendly?" check** (/10): domain consistency → real 404s → server-rendered content → sitemap → schema → unique meta → named AI bots allowed. Fix in that order.
- **Board slide:** four gauges (Eligible, Chosen, Arriving, Paying off). See `measure.md` §5.

**Check-in calendar:**

| Change | Re-check |
|---|---|
| Title / meta | After recrawl, then 28 days |
| Internal links | +14 and +28 days |
| Cannibalisation fix | 4-8 weeks |
| Canonical fix | 14 days |
| Migration | Launch, +7, +14, +28 days |
| Applied fix (any) | +7, +14, +28 days |
| CWV fix | New field data, 28 days after release |
| Strategy change | Judge after 4-8 weeks |
| Core update | 1 week after rollout completes, then +14 days (decides) |
| Rank tracking | After one full tracking period |
| Striking distance, decay screen, GBP | Monthly |
| Scheduled site crawl | Monthly |
| AI prompt round | Monthly; fact fixes 2-8 weeks after, once recrawled |
| Full re-audit | Weekly for high-churn ecommerce, quarterly for B2B |

If nothing moved, use URL Inspection to confirm the last crawl came after the change.

**Day-90 KPI targets** (adapt them to the site):

| KPI | Target |
|---|---|
| Technical health | 95%+ |
| Priority pages indexable | 100% |
| Unique metadata | 100% |
| Valid schema on priority templates | 100% |
| Money pages upgraded | 6+ |
| Original research assets | 2 |
| New third-party mentions | 8-12 |
| Trust and entity pages | 7+ |
| Expert-authored articles | 6+ |
| Review workflow | Active |
| Published posts with impressions > 0 (and AI-cited) | Share rising; never count "posts per month" |
| AI prompt tracking | Monthly rounds running: AI Overviews appeared in, mentions vs citations, citation growth, no new false facts |


===== SECTION: TECHNICAL-SEO (references/technical-seo.md) =====

# Pillar 1 + 2: Technical SEO and On-Page / Content

Run checks in this order. A failure higher up makes the checks below it moot (a noindexed page cannot rank, so its title doesn't matter yet).

**Data tiers** (say which one you had):
- **A: crawl export.** Screaming Frog (free up to 500 URLs): Internal tab, filter HTML, Export. For exports too big to paste, take the top 2,000 rows by Unique Inlinks plus Bulk Export > Response Codes > Client Error (4xx) Inlinks. Deep method: `migrations-logs.md` §2.
- **B: live fetch only.** Use the scripts and label it a "limited audit".
- **C: nothing fetchable.** Ask for robots.txt, the sitemap, one page's raw HTML and the top 10-20 URLs.

If a crawl ran without JavaScript rendering on a JS site, warn that word counts, links and titles may be wrong.

Calibrate: most small CMS sites are technically sound by default. Report a clean crawl as clean; never manufacture issues to fill a section.

## 1. Crawl and index (Technical pillar, run first)

| ID | Check | How (no paid tools) | Severity if failed |
|---|---|---|---|
| T1 | Homepage and key pages return 200 | `curl -sI URL` | critical |
| T2 | No `noindex` in meta robots **or** `X-Robots-Tag` header on pages meant to rank. `content="none"` = noindex + nofollow. A `nofollow` meta on key pages blocks discovery of their links. UA-scoped directives (`googlebot:` prefix, `<meta name="googlebot">`) apply only to that bot | `scripts/check_indexable.py URL...` | critical |
| T3 | robots.txt does not block Googlebot / Bingbot from key paths, or the CSS/JS/images needed to render them. A 404/410 URL blocked by robots.txt can't be seen as gone, so Google keeps it: allow it to drop | `check_indexable.py`; GSC robots.txt report (the old Tester is retired) | critical |
| T4 | robots.txt status: 4xx **except 429** = allow-all; **429, 5xx or unreachable = treated as disallow-all** (crawling paused). If a 5xx lasts over 30 days, Google uses its last cached copy, or treats the site as unrestricted if none is cached. Google reads only the first **500 KiB**; rules past it are ignored (Google robots.txt docs, RFC 9309) | `curl -sI /robots.txt`; `curl -s /robots.txt \| wc -c` | critical if 429/5xx |
| T5 | One canonical host (http→https, www↔apex) with **301/308**, not 302/307. One trailing-slash form and no `/index.html` duplicates: pick one, 301 the other, and use the same form in links, canonicals and the sitemap | `site_audit.py` | high |
| T6 | Redirects: at most 1 hop; no chains, loops or http→https→http bounces; every target returns 200. No meta-refresh or JS redirects where a 301/308 is possible | `curl -sIL URL \| grep -E "HTTP\|location"` | high |
| T7 | Real 404 for a nonexistent URL (no soft 404 / SPA catch-all 200). Also flag soft-404 content screens: an existing URL returns 200 but its title or H1 starts with "404" / "page not found" and it has ≤100 words of main text. Login walls: a 200 that is only a login form is a soft auth gate; protected URLs should return 401/403 and stay out of the sitemap. To rank gated content, server-render a teaser (first paragraph, key numbers) | `site_audit.py` | high |
| T8 | XML sitemap exists, is declared in robots.txt (`Sitemap:` line) and submitted in GSC + Bing WMT, lists only canonical 200 indexable URLs, with no duplicates and no session IDs or tokens. Same host, unless a cross-host sitemap is declared in that host's robots.txt (sitemaps.org). Every indexable content type is in it | `site_audit.py` | high |
| T9 | Sitemap format within limits (rules below); accurate W3C `<lastmod>`; `priority`/`changefreq` are ignored by Google (info only) | read sitemap | medium |
| T10 | Canonical: exactly one tag, in `<head>` (Google ignores it in `<body>` and ignores all of them if several disagree), absolute, self-referencing on indexable pages, equal to the final URL, never another host, a non-200, or a URL that is itself canonicalised (no A→B→C chains). An HTML tag and an HTTP `Link: rel="canonical"` header must agree. Use the header for PDFs | `site_audit.py` | high |
| T11 | Title, canonical, robots meta and main content are in the **raw server HTML**. Google renders JS and does read JSON-LD that JS adds, so for Google check the rendered DOM. Raw HTML matters for AI crawlers, which mostly don't run JS. Flag a JS gap when rendered-only words are ≥30% (and ≥25 words) or rendered-only links ≥30% (and ≥3), or when JS changes the title, canonical or robots (heuristic) | `ai_crawl_check.py` (words in raw HTML); `curl -sL URL > page.html` (a browser "Save as" saves the post-JS DOM) | critical when key pages are empty raw |
| T12 | Googlebot reads only the first **2 MB of uncompressed HTML** (64 MB for PDF). Keep head tags, schema and main content before the cutoff; watch inline base64/CSS/JS bloat | `curl -s URL \| wc -c` | medium |
| T13 | HTTPS everywhere, no mixed content. TLS certificate valid and covering apex + www: expired, wrong hostname or not yet valid = critical; expiring within 14 days = high; TLS ≤1.1 = medium. HSTS missing = low (preload needs `max-age` ≥ 31536000, `includeSubDomains`, `preload`). CSP, `X-Content-Type-Options`, framing and Referrer-Policy headers are security/trust items, **not ranking signals** (info). A 200 on `/.env`, `/.git/HEAD` or a `wp-config.php` backup is a critical security finding: report it, outside the SEO score | view source; `curl -vI https://host 2>&1 \| grep -i expire` | high |
| T14 | Orphans, three kinds. **True orphan**: in the sitemap/GSC/analytics but never linked (a crawl alone cannot find these; without a second URL list write "orphans not checked"). **Contextual orphan**: no body-copy links in. **Near-orphan**: ≤1 unique inlink. Match URL variants (slash, redirect, canonical) before calling a page orphaned; a capped or blocked crawl gives "possible orphan". Money pages within 3 clicks of home; flag depth ≥4 | crawl + URL list | medium |
| T15 | CDN/WAF does not 403/429/challenge crawlers. Detect a challenge by the `cf-mitigated: challenge` header, or by vendor markers on a 200/403/429/503 response with under 150 visible words: `_cf_chl_opt`/`cf-chl-` (Cloudflare), `px-captcha`/`_pxAppId` (PerimeterX), `captcha-delivery.com` (DataDome), `_Incapsula_Resource` (Imperva), `sec-if-cpt` (Akamai). Challenge titles: "Just a moment...", "Attention Required! \| Cloudflare", "Pardon Our Interruption", "Access to this page has been denied". Report the page as challenged and unaudited, not empty | `curl -A "Googlebot" URL` and with an AI UA | critical |
| T16 | hreflang (if multi-language): rules in §1b | view source | high |
| T17 | Pagination pages self-canonical (never canonical to page 1); `rel=prev/next` is unused by Google. Infinite scroll needs crawlable paginated URLs behind it | view source | medium |
| T21 | Internal links pointing at 3xx URLs: update the linking pages to the final URL | crawl export | medium |
| T22 | 4xx pages ranked by Unique Inlinks: 301 to the closest equivalent or fix the links. Deleted pages: 410 or 301 to the closest relevant page, **never everything to the homepage** (Google treats irrelevant redirects as soft 404s). Custom 404 keeps the nav and returns a real 404 | crawl export | high when linked |
| T23 | Indexability conflicts: non-indexable pages (noindex / canonicalised / redirect / blocked) that receive many inlinks. A whole template canonicalised to one URL = critical. Deliberate parameter/variant canonicals are fine | crawl export | high |
| T24 | Link `rel`: `sponsored` for paid links, `ugc` for user content, `nofollow` otherwise. All three are hints, not directives. UGC sections: consider noindexing posts from new users and link-shared pages by default | view source | medium |
| T25 | Crawl traps: faceted/filter, sort and internal-search parameters, session IDs in URLs, and infinite calendar/tag/pagination combinations create unbounded URL spaces. Block them in robots.txt or stop linking to them; confirm with log crawl waste (`migrations-logs.md` §3) | crawl + URL patterns | medium |
| T26 | Navigation and key links are crawlable `<a href>` elements, not JS click handlers, buttons, `#/` hash routes or links injected late by JS (Google: crawlable links). Internal `nofollow` also stops discovery. In Screaming Frog All Inlinks, count only Type = Hyperlink. No crawlable link on the start page and no sitemap = the crawl saw one page: say so | view source / rendered DOM | high for money pages |
| T27 | Measurement foundation: GSC and Bing WMT verified; GA4 installed; conversion events for form submits, `tel:`/WhatsApp clicks and bookings; GBP links UTM-tagged; thin thank-you pages noindexed. Missing tracking on a lead-gen site = high | view source / tag assistant | high |
| T28 | Mobile-first parity: the mobile page carries the same main content, links, headings, structured data, title/meta and robots directives as desktop, and loads the same resources. A separate mobile site is not required; parity is the risk (Google mobile-first indexing best practices) | fetch with a mobile UA, compare | high |
| T29 | Security flags: GSC Security issues / Manual actions empty; Google Safe Browsing (Transparency Report site status) clean. A flag can explain a sudden deindex or warning screen | GSC + transparencyreport.google.com/safe-browsing | critical if flagged |
| T30 | [VERIFY on Google's spam policies page] Back-button hijacking: Google lists it as a spam policy (announced 2026-04-13, enforced from 2026-06-15), including when done by third-party ad scripts. Flag only observed trapping (`history.pushState`/`replaceState` loops that stop the user leaving, or redirects on back). Normal History API use is not a finding | click in, press back, in a real browser | critical if observed |
| T31 | Site reputation abuse risk: hosted third-party sections (coupons, "Sponsored", "Partner Content", "Brand Studio" bylines, affiliate-heavy reviews) on a topic far from the main site, per subfolder. [VERIFY] regional enforcement differences | crawl subfolders + bylines | high |

Notes:
- robots.txt controls **crawling, not indexing**. A disallowed URL can still be indexed. To remove a page, use `noindex` and keep the page crawlable so Google sees it. Good Disallow candidates: admin, login, cart, account, thank-you, internal search.
- Removals tool hides a URL for about 6 months only; pair it with noindex, 404 or 410. "Remove outdated content" is for stale snippets of pages you don't own.
- Page-indexing reasons in GSC: "Crawled - currently not indexed" = Google saw it and judged value low; "Discovered - currently not indexed" = crawl capacity, weak linking or low expected value; "Duplicate, Google chose different canonical" = check the canonical signals (T10, links, sitemap). Label tree for URL Inspection: `measure.md` §3.
- Crawl budget matters only for very large or fast-changing sites (Google: about 1M+ URLs changing weekly, 10k+ changing daily) or when many URLs sit in "Discovered - currently not indexed". Index bloat hint: GSC indexed count above ~1.5× the sitemap's URLs (heuristic).
- Crawl rate: Googlebot ignores `Crawl-delay` and the manual crawl-rate setting is gone (Jan 2024). It backs off on its own on 500/503/429 and slow responses. For an emergency slow-down or planned downtime, serve 503 (or 429) with `Retry-After` for hours to a couple of days at most, never 200 or 404.
- JS gotchas:
  - If raw and rendered canonicals differ, Google may pick either. A raw-HTML `noindex` can stick even if JS removes it. Non-200 pages are not rendered.
  - Next.js can stream the canonical into `<body>`; fix it with `htmlLimitedBots`.
  - **CSR bailout trap:** SSR frameworks can silently fall back to client rendering (Next.js `useSearchParams` without Suspense). Re-curl representative pages after each deploy; a sudden drop in raw-HTML body characters is an incident.
  - Rendering choice: SSR or SSG for public pages, CSR only behind login. Dynamic rendering is a workaround Google no longer recommends: flag it as tech debt.
  - Head-script "SEO autopilot" tools that inject titles, meta or schema with JS are invisible to non-JS AI crawlers. Check the raw HTML.
- Baked-404 trap: on ISR/CDN setups, a temporary fetch failure that returns 404 gets cached. Throw instead.
- After a canonical fix, Google can keep the old choice for up to ~14 days. If the markup is right and the fix is newer than that, report `PENDING_REEVALUATION`, not a fail.
- Syndicated copies on other sites: ask partners to `noindex` them; a cross-domain canonical is not Google's recommended fix for syndication.
- IndexNow on publish (or from the RSS/Atom feed) reaches Bing, Yandex, Naver, Seznam and Yep; Google doesn't use it, so keep `<lastmod>` accurate. An IndexNow HTTP 200 means "URL received", not indexed; confirm with Bing Webmaster Tools URL Inspection.
- Don't assert a byte limit for a non-Google crawler unless its own docs state one.
- Reverse-proxied subfolder (blog on `/blog` served from another host): canonicals, sitemap and OG point at the main domain; assets route correctly; noindex only the origin hostname and confirm no `noindex` header leaks through to production. Test on staging first.
- **Discover** (only when it's a target): useful, original, timely content; titles that aren't clickbait; no special schema. Image ≥1200 px wide and >300,000 px total (ideally 16:9) via og:image or schema, with `max-image-preview:large`. Preferred Sources works at domain/subdomain level and isn't a ranking signal. [VERIFY] Google News takes no manual applications since 2025; inclusion is automatic.
- **"Read more" deep links:** target sections must be visible on load (not inside collapsed accordions), keep the URL hash, and not force a scroll reset.
- **[VERIFY] AMP:** no ranking benefit. Google reportedly sends users straight to publisher-hosted AMP pages since 2026-07-01, so stop recommending AMP Cache/SXG. Remove AMP with correct canonicals and redirects when it has no operational value.
- Crawl-issue severity classes (use them to order findings):
  - **BLOCKER**: stops crawling or indexing. Fix this week.
  - **EQUITY LEAK**: 404s with inlinks, chains, canonicalised pages with strong inlinks, deep money pages. Fix this month.
  - **QUALITY SIGNAL**: titles, meta, H1, thin pages, near-orphans. Roadmap.
  - Within a class, order by URLs affected, then Unique Inlinks touched. Quantify each finding ("23 URLs, 412 inlinks"), give one sentence on why it matters, and show at most 5 sample URLs plus the count.

**Sitemap rules (T8-T9).**
- Per file: 50,000 URLs or 50 MB uncompressed (gzip is fine, the limit is on the inflated file). Over the limit, the whole file is ignored: shard early. A sitemap index holds up to 50,000 sitemaps and must not list another index (nested indexes are not followed).
- UTF-8, absolute URLs, entity-escape `& ' " < >`.
- `<lastmod>` = the last significant change (main content, structured data, links), not a footer or copyright year. The same lastmod on every URL in a large file means it's fake: report it (low).
- `<xhtml:link>` hreflang children don't count toward 50,000 URLs, but they fill the 50 MB first: with full hreflang, plan ~2,000-5,000 URLs per file (heuristic).
- Split files by content type (products, posts, locations), not by locale, so GSC shows indexing per section.
- Before calling a sitemap missing, check every robots.txt `Sitemap:` line and `/sitemap.xml`, `/sitemap_index.xml`. Report stale declarations separately. The ping endpoint is retired (2023): submit in GSC and Bing WMT.
- Image sitemap: only `<image:image>` + `<image:loc>` are used, up to 1,000 images per `<url>`; caption, title, geo and license tags are deprecated.
- Video sitemap requires `thumbnail_loc`, `title`, `description`, and `content_loc` or `player_loc`.
- News sitemap: up to 1,000 `<news:news>` entries per file, only articles from the last 2 days, with publication name and language, `publication_date` and `title`.
- An HTML sitemap page can help users on large sites; it can't be submitted as a sitemap.

## 1b. International and hreflang (T16)

**Structure.**
- Subdirectory (`/de/`) is the usual default; ccTLD is the strongest country signal and suits separate entities; a subdomain behaves more like a separate site; avoid `?lang=` parameters. Never hide the locale from the URL (next-intl `localePrefix: 'always'`).
- Use language-only (`/es/`) unless price, legal or shipping differ by country; then language-region (`/es-mx/`).
- Google ignores geo meta tags, and the GSC International Targeting report was removed in 2022. Country is inferred from the ccTLD, hreflang and local signals (address, phone, currency, local links, GBP). hreflang is a signal, not a directive.
- Subfolders don't rank higher than subdomains, but they share links, sitemap and structure with less work.

**hreflang rules.**
- Codes: ISO 639-1 language, optional ISO 15924 script, optional ISO 3166-1 region: `en-GB`, `zh-Hans`, `zh-Hant`, `zh-Hans-US`. Invalid: `en-UK`, `eng`, `jp`, `EU`, `UN`, `es-LA`, or a region alone (`be` means Belarusian). Simplified and Traditional Chinese are different markets.
- Each page self-references and every alternate links back. `href` values are absolute URLs. No two annotations with the same code pointing to different URLs.
- Targets are 200, indexable and self-canonical. The canonical URL must be inside the hreflang set, or Google ignores hreflang on it. No cross-language canonical (it cancels hreflang). Same-language regional copies (example.de vs example.com/de) may be folded into one canonical even with hreflang.
- `x-default` is **recommended, not required** (Google localized-versions docs). With prefixed locales, the root `/` (language picker or redirecting home) is the natural x-default.
- Methods: `<link>` in head; HTTP `Link` header (PDFs); sitemap `xhtml:link` (best above ~20 versions per page or across domains, heuristic). Using more than one is allowed only if they match exactly. In a sitemap, declare the `xhtml` namespace and list every alternate, including itself, in each `<url>`. [VERIFY per version] Next.js `alternates.languages` omits the self link: add it.
- Cross-domain hreflang works; verify both properties in GSC.
- After a migration, update hreflang sets that still point at old URLs; they cancel the new ones.
- No IP or Accept-Language auto-redirects (Googlebot crawls mostly from the US); show a suggestion banner instead. CDN cache keys must include the locale.

**Localisation parity.**
- An alternate whose body is identical to the source except the nav = untranslated: critical.
- Translate titles, meta, headings, alt text, schema text and nav, not only the chrome. Currency, units, phone formats and legal references match the market (mismatch = high).
- `<html lang>` matches the body language (Google detects language from content, but set it anyway; Bing leans on `lang` and `content-language` more than hreflang). Set schema `inLanguage`.
- Machine translation is not spam in itself, but publish it only after fluent review; unreviewed translation at scale is scaled-content risk. [VERIFY] Google dropped its blanket advice to block auto-translated pages (2025): don't create thin locales, and noindex low-value ones that exist.
- Each page exists in every declared language, or is removed from the set.

**Checks and deliverable.** Crawler hreflang report, URL Inspection spot-checks, GSC performance by country. Deliver a coverage matrix (pages × codes: pass / warn / gap) and flag codes for markets that were dropped.

**Non-Google markets** need their own tools: Baidu Webmaster (mainland hosting needs an ICP licence; Simplified Chinese; light JS), Yandex Webmaster, Naver Search Advisor (verify, submit the sitemap, allow `Yeti` in robots.txt, request collection for key new pages), Seznam. Check current market share on StatCounter before prioritising.

## 2. Performance and UX (Technical pillar)

Core Web Vitals are judged on **field data (CrUX), 75th percentile, 28 days, mobile first**. Lab numbers (Lighthouse, a trace) are diagnostics, not pass/fail. Page experience is a tie-breaker: it matters most when content is comparable (Google).

| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP | ≤ 2.5 s | 2.5-4.0 s | > 4.0 s |
| INP | ≤ 200 ms | 200-500 ms | > 500 ms |
| CLS | ≤ 0.1 | 0.1-0.25 | > 0.25 |

CLS is the largest burst of shifts in a session window (shifts <1 s apart, window ≤5 s); shifts within 500 ms of user input are excluded.

Diagnostics only (not CWV):

| Metric | Good | Poor |
|---|---|---|
| TTFB | ≤ 800 ms | > 1.8 s |
| FCP | ≤ 1.8 s | > 3.0 s |
| Speed Index (lab) | ≤ 3.4 s | > 5.8 s |
| TBT (lab, rough INP proxy) | < 200 ms | > 600 ms |

**Data.**
- FID is retired (replaced by INP in March 2024). Never report it. "CWV 2.0" and "LCP lowered to 2.0 s" are not real.
- Report the good / needs-improvement / poor distribution alongside p75. Fetch or crawl elapsed time is not TTFB, LCP or any CWV.
- Field data, free: query the CrUX API (`chromeuxreport.googleapis.com`) for the URL first, then the origin. A 404 means too little Chrome traffic, not an error; report "no field data; lab only", or collect RUM with the `web-vitals` JS library. The CrUX API also returns LCP subparts (since early 2025) and `round_trip_time` (which replaced effective connection type).
- Google has signalled that CrUX may be removed from PSI, so use the CrUX API for field data and PSI for lab data: `https://pagespeedonline.googleapis.com/pagespeedonline/v5/runPagespeed?url=URL&strategy=mobile`. PSI's `loadingExperience` returns CLS ×100, while CrUX returns CLS p75 as a string. [VERIFY] The CrUX Dashboard (Looker Studio) shut down in Nov 2025; use CrUX Vis or the API.
- [VERIFY] Quotas: PSI ~240 queries/min and 25,000/day; CrUX API and CrUX History share ~150 queries/min.
- Trend with CrUX History: up to 40 weekly 28-day windows, updated Mondays. Drop weeks that return `"NaN"` densities or a null p75. Needs at least 8 points. Compare the mean of the first 4 with the last 4; a change within ±5% is stable.
- Claim a field improvement only after new visits fill the 28-day window. Re-check 28 days after the fix ships.
- Lab runs: at least 3 equivalent runs, report the median and range, and record URL, state, tool version, viewport, throttling and cache. A Lighthouse score is a lab diagnostic, never pass/fail.
- Field vs lab: poor + poor = reproducible; poor field + good lab = the lab missed real devices or flows; good field + poor lab = fragile, but don't claim users fail; no field data = lab for diagnosis only.
- [VERIFY CrUX release notes] Soft navigations: Chrome measures SPA route changes and CrUX has experimental soft-navigation metrics (2026). No ranking use is documented yet; warn SPA owners that their numbers may shift.

**Fixes.**
- LCP = TTFB + load delay + load duration + render delay. Name the dominant subpart (≥40% of LCP) and fix that one:
  - TTFB: caching, CDN, fewer redirects, faster origin.
  - Load delay: put the LCP image in the initial HTML with `fetchpriority="high"`, never lazy-loaded and never a CSS background; add `<link rel="preload" as="image">` only when a trace shows late discovery.
  - Load duration: right-size with `srcset`/`sizes`, AVIF/WebP, compress.
  - Render delay: render-blocking CSS/JS (split, inline only proven critical CSS), late fonts, client-rendered LCP (move to SSR/SSG).
- INP: break long tasks (>50 ms) with `scheduler.yield()` or `setTimeout`, delay third parties, debounce handlers, avoid layout thrashing, move heavy work to web workers, code-split. By phase: input delay (long tasks before the handler), processing (simplify the handler), presentation (smaller DOM, less layout). Show visible feedback before deferred work. Use `web-vitals/attribution` for field attribution.
- CLS: width/height or `aspect-ratio` on images and iframes; reserve `min-height` for ads, embeds and banners; never insert banners or consent bars above visible content (overlay them instead); `font-display` with metric overrides (`size-adjust`, ascent/descent) from the real fonts; animate `transform`/`opacity` only.
- Fix order with no trace:
  1. LCP image as above; images as WebP/AVIF with width/height set; `decoding="async"` on non-LCP images only
  2. Defer third-party JS
  3. Remove unused code
  4. Fonts: self-host, subset, preload the critical woff2
  5. Caching / CDN (Brotli, HTTP/2-3; 103 Early Hints when the trace shows slow HTML)
  6. Hosting
- A DOM under ~1,500 elements helps INP (Lighthouse also flags depth >32 or >60 children per parent).
- Back/forward cache: `Cache-Control: no-store` and `unload` listeners block it. Speculation Rules (conservative or moderate eagerness) can prerender likely next pages; gate analytics on `prerenderingchange`. `rel=prerender` is deprecated. These speed navigation; they are not LCP fixes.
- With a DevTools trace: read LCP breakdown, CLS culprits and render-blocking requests, then request chains, missing preloads, unused preconnects and cache headers. Quantify savings in ms or KB, never prioritise items that save ~0 ms, and say so when results are already good.
- Mobile: viewport meta present, no horizontal scroll, tap targets ≥ 24×24 CSS px (WCAG 2.2 AA; 48 px recommended), body text ≥ 16 px. No intrusive interstitials, standalone consent-redirect pages or heavy ad density over content.
- Accessibility basics (also how agents read the page): text contrast 4.5:1 (3:1 for large text), every interactive element has an accessible name and role, nothing interactive hidden from the accessibility tree, no duplicate IDs.

| ID | Check | Severity |
|---|---|---|
| T18 | LCP / INP / CLS field p75 all "good" | high (critical if all three poor) |
| T19 | Viewport meta, responsive layout | high |
| T20 | Text compression (gzip/brotli), caching headers | low |

## 3. On-page (On-Page & Content pillar)

Run `scripts/onpage_check.py URL "keyword" --base https://site`.

| ID | Check | Severity |
|---|---|---|
| O1 | Unique, descriptive `<title>`; primary term first, brand last after `\|`; location on local pages; matches the H1 (Google rewrites titles that don't, or that are "half-empty"). Width ~580-600 px (≈ 50-60 chars) is a **truncation hint, not a rule**. Under 30 chars = review. No word 3+ times (stuffing), no ALL CAPS or stacked punctuation. Use "free", a year or a number only if the page delivers it | high if missing/duplicate, low if long |
| O2 | Unique meta description, ~120-160 chars as a hint. Not a restatement of the title; no claim the page doesn't support; no disclaimers. Formula: question hook → value (price, place, outcome) → brand → CTA | medium |
| O3 | One clear primary heading stating the topic; logical H2/H3 hierarchy with no skipped levels. Multiple valid H1s are **not** a failure | medium |
| O4 | URL: lowercase (URLs are case-sensitive: pick one form and 301 the rest), hyphens not underscores, words not IDs, no date segments on evergreen pages, no double slashes or non-tracking parameters, non-ASCII percent-encoded, unchanged after publishing (don't change a slug to chase a year). Drop stop words only if the slug still reads naturally. Folders are for organisation; Google learns structure from links. Google sets no length limit. WordPress: Settings → Permalinks → Post name | low |
| O5 | Images: alt text that describes the image in context (decorative = `alt=""`; never the same alt on every image), descriptive file names, width/height set, modern formats. Judge the served format by `Content-Type`, not the extension. Responsive `srcset` + `sizes`, or `<picture>` AVIF → WebP → JPEG. Images only in `data-src` are invisible without JS. Size hints (not Google rules): hero <200 KB, content <100 KB, thumbnails <50 KB; JPEG/WebP quality 75-85. Sort image fixes by bytes saved. Google Images shows IPTC Creator, Credit and Copyright; EXIF and IPTC keywords are ignored (WebP: use XMP) | low |
| O6 | Internal links: descriptive anchors (never "click here" or a raw URL); one anchor phrase → one page; each URL once in body copy (`#fragments` count as the same URL); no self-links; no dead ends (zero links out); about 2-3 links at most per short paragraph. Floor of 3+ relevant body links into each key page; ~1 link per 150 words is an upper-bound hint. "Would this reader want that page?" beats any count. Broken external links = low. See the growth plan below | medium |
| O7 | Duplicate titles / descriptions across templates, and identical main-text bodies across URLs (hash match). Templated metadata is a separate finding: descriptions that restate the title plus the same stock CTA (site risk high at ≥30% of pages, medium at ≥10%, heuristic). Also duplicate title, meta or canonical tags inside one document. Fix the template once and say how many pages it touches | medium |
| O8 | Keyword cannibalisation: two pages competing for one intent. Use `gsc_tools.py cannibal` with GSC data (method in `measure.md` §2) | medium |
| O9 | Open Graph + Twitter set: `og:type`, `og:url` = canonical, `og:site_name`, `og:title`, `og:description`, `og:image` as an absolute URL at 1200×630 (1.91:1, not square) with `og:image:width`/`height`/`alt`, `twitter:card=summary_large_image`, `twitter:site`; `twitter:title` ≤70 chars, `twitter:description` ≤200 | low |
| O10 | `<!doctype html>`, `<meta charset="utf-8">` and `<html lang>` set; `lang` matches the body language | low |
| O11 | Title promise: what the title promises is delivered in the first 100 words (score the match 0-10, rewrite the opening if low). Review cue: top GSC query terms missing from the title, H1 or body; don't force exact phrases | medium |
| O12 | Conversion path: every CTA on home and key pages (book, demo, signup, contact, mailto) resolves with a 200. A dead CTA goes in the report's first line. CTA labels name the action and service ("Book an implant consultation"), not "Submit" or "Learn more". Put trust proof (rating, credentials) beside the CTA, repeat it after key sections, and state the response time | high |
| O13 | Page hygiene: no lorem ipsum or `[Business Name]` placeholders on live pages, no frames or deprecated tags, no links or buttons without accessible text | medium if placeholders, else low |

**Title rewrites (CTR-led).**
- Find pages with high impressions and CTR below the site's own CTR at the same position band (`measure.md` §2).
- Patterns: keyword + benefit, keyword + proof, keyword + specificity, question + answer, number + keyword. By page type: product (name + key spec), pricing ("[Product] Pricing: Plans from $X"), comparison ("[A] vs [B]: [deciding difference] ([Year])"), alternatives ("[N] Best [A] Alternatives in [Year] (Free & Paid)"), tool/template ("Free [X] ([Format])"), troubleshooting ("How to Fix [problem]").
- If the query is already in the title, change its order or prominence; don't add it again.
- Give 3-5 options per page. Take proof figures only from the user; otherwise leave a slot like `[review count]`. Say where to change it (Yoast/Rank Math SEO title field, Shopify "Search engine listing", Squarespace page SEO tab).
- Show the upside on real impressions, e.g. "2%→5% on 4,000 impressions = 80→200 clicks".
- Change one page at a time and judge after 28 days at a stable position. Hint for a cleaner test: pages with 100+ clicks/week, a 4-week baseline vs 4 weeks after; keep the change if CTR rises ~10% relative.

**Internal-link growth plan.**
1. Pick at most 5 targets: money pages (ask which ones earn revenue) plus pages with high impressions at positions ~4-20. Say it plainly when a money page is starved (an old news post has more body inlinks than the service page).
2. Donors are related pages that already get clicks. Skip off-topic pages even if they get traffic, tag, author, archive, search, pagination, filter, cart and account pages, and donors already linking in body copy (nav, footer, breadcrumb, related-post widgets and sitewide blocks don't count).
3. Place 3-5 links per target, each from a different donor. Take anchors from GSC queries the target already earns impressions for, varied across donors. Per row: from (clicks) | exact sentence or new sentence + section | anchor | final URL (never a redirect, noindex or canonicalised URL) | why.
4. With no crawl, find donors with `site:domain "phrase"` and label it a sample.
5. Topical clusters: hub ↔ spokes both ways; each spoke links to its hub in the first 3 paragraphs (and may repeat it in the conclusion) and to 2-3 siblings, ~5-7 internal links in total; every spoke within 2 clicks of the hub; hubs are real pages (own answer, overview, table), not link lists; informational pages link to 1-2 money pages in body copy.
6. Edge cases: a brand-new target with no impressions still gets links (measure indexing, not clicks); on multilingual sites link within the same language/market; links removed recently before a click drop are restored first, same pages, same wording; large ecommerce sites plan at category level and raise template links (breadcrumbs, related categories, menus) as separate dev tickets.
7. Cap the plan at 20 placements. Freeze other changes on the targets, then re-check at +14 and +28 days against an equal pre-period (and last year if seasonal); confirm donor recrawl with URL Inspection.

**New-page launch checklist.** Indexable 200 with a self-canonical; main content, title and meta in raw HTML; unique title, meta and H1; 3+ body links in (one from its hub) and 1-2 out; page-type schema matching the visible content; in the sitemap with an accurate `lastmod`; IndexNow ping; alt text and sized images; a working conversion path.

## 4. Content quality and E-E-A-T (On-Page & Content pillar)

| ID | Check | Severity |
|---|---|---|
| C1 | Page type matches the SERP (if the top 10 are product pages, a blog post can't win). SERP consensus >60% = strong, 40-60% = mixed, <40% = fragmented (room to differentiate). Mismatch: blog vs product/tool/local SERP = critical; blog vs comparison SERP or product page vs informational SERP = high. For AI targets, also check which page type the engines already cite | high |
| C2 | Information gain: own data, first-hand experience, original visuals, primary sources, a defensible position, something built. Grade it with `content.md` §3 | high |
| C3 | Author layer. Presence score X/6: author page, real credentials, Person schema, `sameAs`, byline linking to the author page (not a tag archive), consistent across the web. YMYL pages require it, plus a named reviewer with credentials, a "Reviewed by … on [date]" line, a disclaimer (educational, not advice), the jurisdiction where it matters, risks, alternatives and contact details. Medical/dental service pages also cover candidacy, procedure, recovery and cost/financing | high on YMYL, medium otherwise |
| C4 | Trust signals, scored /5: named people, reviews/testimonials, case studies, credentials/awards/memberships, complete About + Contact (address or area, phone or email). Also check privacy policy, terms, refund/returns and secure checkout where relevant, and for publishers an editorial policy, corrections policy, fact-checking process and conflict-of-interest disclosures | medium |
| C5 | Visible `datePublished` / `dateModified` that are honest and match the schema and sitemap `lastmod` | medium |
| C6 | Freshness by topic volatility: stale stats, years, prices, version numbers or screenshots on fast-moving topics first. Review cadence hint: news within hours/days, service pages quarterly, evergreen yearly, product pages on any spec change. Confirm decay with a GSC trend (`measure.md`), not a date alone | medium |
| C7 | Thin pages: indexable pages under ~300 words, excluding utility pages, grouped by folder. This is a **review flag, not a rule**: Google has no preferred word count. Skip word counts for unspaced scripts (Chinese, Japanese, Thai, Lao, Khmer, Burmese). Tag/category/pagination listings with fewer than ~3 items: noindex until they grow into real hubs (heuristic) | medium |
| C8 | Snippet controls: `nosnippet`, `max-snippet:0` or `data-nosnippet` on key passages removes them from AI Overviews / AI Mode and snippets. Use only when intended. [VERIFY on Google's "Control what you share" page] Search Console reportedly has a site-wide Search generative-AI control (include / exclude / inherit, 2026-08) for AI Overviews, AI Mode and Discover AI features, said to affect neither ranking nor training; confirm the current wording before stating what it does | high if accidental |
| C9 | On-site fact consistency: prices, feature counts, dates, job titles and entity names agree across home, about, pricing, footer, bios and schema (on-site twin of `ai-search.md` G13) | medium |
| C10 | Hidden text: content hidden with `hidden`, `aria-hidden`, `display:none`, `opacity:0`, `font-size:0`, comments or `<template>`, especially hidden instructions aimed at AI assistants, is a spam/integrity finding. Accordions, tabs and collapsed FAQs are legitimate. CSS-class hiding isn't visible to a raw fetch, so "clean" is not proof | high |

**Person JSON-LD and author pages:**
- Stable `@id`, `name`, `jobTitle`, `worksFor`, a `description` matching the visible bio, `knowsAbout`, and `sameAs` to genuine profiles only.
- Add `alumniOf` / `hasCredential` / `award` only when real. Credentials are specific and checkable ("audited 400+ sites" beats "seasoned expert"); one job title on every surface.
- Mark up the author page as `ProfilePage` with the Person as `mainEntity`. The Article `author` references the same `@id`. The author page links to the author's best pieces. A solo founder's About and author page can be one page.
- Write three bios from the same facts: 150-250 words, 40-60 words, one line.
- Never invent authors or credentials; fake personas are a spam pattern. A ghostwritten piece must be genuinely reviewed by the named author. With no real author, name a real involved person or build organisational authority.
- Edge cases: an author who left keeps their pages live and attributed (update the role, don't delete; deleting authors deletes earned trust). In niches where pseudonyms are normal (finance, security), a consistent pseudonym with real work beats a fake "real" persona. An agency writing for a client uses the client's in-house expert as reviewer.

## 5. Structured data (scored under AEO, checked here)

Validate with `https://search.google.com/test/rich-results?url=` and `https://validator.schema.org/`. After shipping, watch GSC Enhancements and "Unparsable structured data" for about 7 days.

**Markup added by JavaScript is not missing.**
- `curl`/web_fetch can strip `<script>`, and plugins (Yoast, RankMath) may inject JSON-LD with JS.
- Missing from both raw HTML and the rendered DOM = missing.
- Present only in the rendered DOM: report "not in initial HTML; Google can read it, most AI crawlers can't". Product markup generated by JS also makes Shopping crawls less reliable.
- Detect Microdata and RDFa too; Google supports all three formats. Recommend JSON-LD for new work.

**Rules:**
1. `@context` is `https://schema.org`; `@type` valid and current; required properties present; absolute URLs; `url`/`mainEntityOfPage` equals the page's canonical URL. Dates in ISO 8601 **with a time zone** (`2026-10-12T08:00:00+02:00`), with `dateModified` ≥ `datePublished`.
2. Markup matches visible content. No invented prices, ratings, counts, credentials or Clip offsets: leave the property out and list it as `TO CONFIRM`. Marking up content users can't see, or wrong data, can earn a manual action.
3. One `@graph` per page. Every `@id` reference resolves. Use stable ids: `/#organization`, `/#website`, `/author/{slug}#person`, `/{slug}#article`, `#breadcrumb`, `#primaryimage`, `#faq`, `#video-1`. Merge scattered blocks into one, and don't duplicate one the CMS already emits. A block without `@context`/`@type` can't attach (a rating never reaches its Product); the `@graph` container needs no `@type` and passes `@context` down.
4. Use the most specific type (`Dentist`, not `LocalBusiness`; `LegalService`, not the deprecated `Attorney`). One primary type per page for its main purpose; other entities are linked by `@id`, never competing top-level blocks. Several products on one page: `ItemList` pointing to each product's own URL, or `ProductGroup` for variants. BreadcrumbList positions run 1, 2, 3 with no gaps.
5. Build JSON-LD with a JSON encoder, then escape every `<` as `\u003c` before embedding (this also covers `</script>` and `<!--`).
6. Grade each entity:
   - **PASS**: valid and complete.
   - **WEAK**: recommended properties missing.
   - **BROKEN**: a required property is missing, or a structural error such as price without `priceCurrency`, FAQ question without answer, ListItem without `position`, Review without `itemReviewed`, `aggregateRating` without `ratingValue` and `reviewCount`/`ratingCount`, placeholder text (`[Business Name]`) in live markup, or an unresolved `@id`.
7. Fix order: BROKEN required properties → missing types that still earn a search feature → recommended-property polish. On a thin or template page, fix the content before adding schema that claims more than the page delivers.

**Default bundles by page type:** product = Product + Offer + BreadcrumbList; local = most specific LocalBusiness subtype + BreadcrumbList; article = Article + Person (author) + Organization (publisher) + BreadcrumbList; FAQPage only for a real, visible FAQ.

**Type status** (verify the current state at developers.google.com/search/updates before stating it):
- **Recommend:**
  - Organization (+ `sameAs`, `logo`, `contactPoint`, `foundingDate`, `founder`, `areaServed`, `knowsAbout`; shipping and return policies can be set at Organization level). Multi-location: Organization `subOrganization` ↔ each location's LocalBusiness `parentOrganization`
  - WebSite
  - Article/BlogPosting/TechArticle: **no required properties**. Recommended: author with `url`/`sameAs`, `datePublished`, `dateModified`, `headline`, `image`. Never use `articleBody` for an excerpt. Pillar `hasPart` / spoke `isPartOf` is valid schema.org but earns no Google feature
  - Product + Offer for merchant listings: `name`, `image`, `offers` with a single Offer (not AggregateOffer), `price` > 0 as a number without a currency symbol, `priceCurrency` in ISO 4217, `availability` as a full `https://schema.org/...` URL, a non-empty `brand.name`; `sku`/`gtin`. Sales: `priceValidUntil` or `validFrom`/`validThrough` in ISO 8601 with a time zone. `shippingDetails` (OfferShippingDetails: `shippingRate`, `handlingTime`/`transitTime` in days) and `hasMerchantReturnPolicy` (`returnPolicyCategory`, `merchantReturnDays`, `returnPolicyCountry`) when stated on the page. `ProductGroup` + `hasVariant` + `variesBy` for variants. [VERIFY] `hasCertification` (Certification with `issuedBy`, `certificationIdentification`) replaced EnergyConsumptionDetails (2025); member pricing via LoyaltyProgram; `hasAdultConsideration` for adult products
  - SoftwareApplication / WebApplication (browser SaaS: `applicationCategory`, `browserRequirements`): the rich result needs `name`, `offers.price` and `aggregateRating` **or** `review`; add `offers` only when the price is visible
  - LocalBusiness subtype: required `name` + `address` (PostalAddress); recommended `telephone`, `url`, `geo` (≥5 decimal places), `openingHoursSpecification`, `priceRange` (<100 chars), `image`, with NAP identical to GBP. One LocalBusiness with its own `@id` per location page. A service-area business without a public address doesn't qualify for the rich result; never mark up a hidden address
  - Service (`provider` → Organization `@id`, `areaServed` as named places, or a GeoCircle for a radius)
  - Course (schema.org only, since the Course Info rich result is retired): `provider`, `instructor`, `courseMode`, `hasCourseInstance`, on real course pages
  - Article primary image: an `ImageObject` (`#primaryimage`) with real width and height and a caption close to the alt. [VERIFY against Google's Article docs] Large images, ideally in several ratios (16:9, 4:3, 1:1). Licensable images: `license` + `acquireLicensePage` (or the IPTC fields)
  - BreadcrumbList: mirrors the URL path, every level linked except the current page (posts: Home → Category → Post; no category → "Blog"). [VERIFY] The breadcrumb display is desktop-only since Jan 2025
  - VideoObject (`name`, `description`, `thumbnailUrl`, `embedUrl`, `contentUrl` when known, `uploadDate`, `duration` as `PT#M#S`; `creator` recommended [VERIFY]; `interactionStatistic` only with real, current counts). YouTube embed: thumbnail `https://img.youtube.com/vi/{id}/hqdefault.jpg`. Key moments: `hasPart` Clip (`name`, `startOffset`, `endOffset`, `url` with `?t=`) or SeekToAction (`target` with `{seek_to_second_number}`). LIVE badge: `publication` BroadcastEvent (`isLiveBroadcast`, `startDate`, `endDate`)
  - Event (real dated events only, never business hours or standing specials). [VERIFY] Event rich results now cover only public, physically attended events (2025); online events can still use `eventAttendanceMode` + VirtualLocation as schema.org
  - JobPosting
  - ProfilePage (requires only `mainEntity`)
  - DiscussionForumPosting for forum threads; Education Q&A / Quiz (flashcards) for study content
  - Restaurant (`servesCuisine`, `menu`, `acceptsReservations`, `openingHoursSpecification`, which is the property Google documents)
- **Category pages:** `ItemList` + `BreadcrumbList`, never Product. Calculator pages: BreadcrumbList only.
- **QAPage:** only for one question with user-submitted answers. Not for editorial or support FAQs.
- **No rich result, don't sell it:**
  - HowTo (removed 2023).
  - FAQPage: limited to gov/health since 2023 and reported retired for all sites on 2026-05-07. Keep existing markup (info only) and never promise SERP or AI benefit from it.
- **Retired:** ClaimReview rich result (Fact Check Explorer still reads it), EstimatedSalary (use JobPosting `baseSalary`), LearningVideo (use VideoObject), VehicleListing (use Product), SpecialAnnouncement (use Event if dated), Course Info (2025), PracticeProblem (2026-01). [VERIFY] The Rich Results Test and GSC dropped retired types in Sep 2025, so don't ask users to validate them there. SearchAction no longer gives a sitelinks search box. Dataset only shows in Dataset Search. ItemList carousels cover only courses, movies, recipes and restaurants (plus EEA/Türkiye/South Africa betas).
- **Book Actions:** Google removed its phase-out notice on 2025-11-05, so treat it as still supported. [VERIFY at developers.google.com/search/updates]
- **Review snippets:**
  - Eligible types: Book, Course, Event, LocalBusiness, Movie, Product, SoftwareApp, Recipe and creative works.
  - Self-serving reviews on your own LocalBusiness/Organization are **ineligible**; LocalBusiness review markup is for sites that review other businesses. Never aggregate ratings from other sites or mark up scores you assigned. Product `aggregateRating` only when the genuine reviews are visible on that page.
  - Incentivised reviews need clear disclosure.
  - A comparison page gets no stars.
- There is **no AI-specific schema**. Schema helps machines understand entities; it is not a citation switch.

**Schema deliverable:** type line → JSON-LD → property table (property | REQUIRED/RECOMMENDED | value | source of the value) → `TO CONFIRM` placeholders with where to find each value → validation steps.

Templates: `scripts/entity_schema.py` builds the Organization + WebSite `@graph` with `sameAs` and founders. Article skeleton:

```json
{"@context":"https://schema.org","@type":"Article","@id":"https://site/page#article","headline":"...",
 "datePublished":"2026-01-15T09:00:00+00:00","dateModified":"2026-11-02T10:00:00+00:00",
 "author":{"@id":"https://site/author/name#person"},"publisher":{"@id":"https://site/#organization"},
 "mainEntityOfPage":"https://site/page","image":"https://site/img.jpg"}
```

| ID | Check | Severity |
|---|---|---|
| S1 | JSON-LD parses; no BROKEN entities | high |
| S2 | Organization/WebSite entity on the homepage with `sameAs` | medium |
| S3 | Page-type schema present and matching visible content (dates agree with the visible date and sitemap) | medium |
| S4 | No deprecated or misleading markup, no fake or self-serving ratings | high if fake ratings |


===== SECTION: VERTICALS (references/verticals.md) =====

# Vertical Audit Modes: B2B, SaaS, Ecommerce, Local, Restaurant, Publisher, Education, Korea

Pick the mode from the business type at intake. Fetch the vertical's starter pages first, and say which URLs you picked before fetching.

| Vertical | Detection cues | Starter pages | Conversion unit |
|---|---|---|---|
| B2B services / agency | `/case-studies`, `/portfolio`, client logos, "book a call" | home, services page, 1 case study or About | leads |
| SaaS | `/pricing`, `/features`, `/integrations`, `/docs`, "free trial" | home, /pricing, 1 use-case page (prefer it over a feature page) | trials, MRR |
| Ecommerce | `/products`, `/collections`, `/cart` | home, biggest category, 1 product | revenue |
| Local service | phone, street address, "serving [city]", map embed | home, About, top service page | calls, direction requests, form leads |
| Restaurant | menu, booking widget, opening hours | home, menu, visit/contact page | bookings, orders |
| Publisher / media | `/blog` or `/news` sections, Article schema, author pages | home, 1 section/topic hub, 1 article | pageviews, subscribers |
| Education / courses | `/courses`, curriculum, "enrol" | home, 1 course page, instructor page | enrolments |

- A bakery or cafe with on-site seating uses the restaurant mode; takeaway-only uses local.
- Specialty local businesses (healthcare, legal, auto, real estate) use the local mode plus the lines in §4 "Regulated and specialty local".

**Rules for every vertical:**
- **Unread ≠ missing:** "couldn't find one" never means "doesn't exist". Score any section you didn't read as "not assessed". Under 3 pages read = provisional.
- **Homepage title:** category + customer, or service + location, in the first 5 words. The H1 is not "Welcome" or the brand alone.
- **First screen:** answers what, who it's for and (local) where. CTA above the fold, first-contact forms under 5 fields, tap-to-call on mobile.
- **Conversion-path check:** expectation mismatch (ad or snippet promises something the page doesn't), unanswered objections, missing decision info (price, timeline, scope), copy not in the customer's words, CTA friction, and tracking gaps including offline outcomes (calls, in-store). Recommend no added spend until the offer and measurement are fixed.
- **Third-party case-study numbers:** quote them only if you read them this session; never round or combine them.

## 1. B2B services (and agencies)

- **The #1 lever is one page per service.** Each service page carries problem framing, who it's for, process/timeline, price ranges or "from" pricing, FAQs, on-page proof and a lead form.
- **Homepage:** H1 says what you do and for whom; social proof above the fold (client logos, years in business, team size); a CTA; a link to every major service page.
- **Conversion paths:** more than one (demo, discovery call, gated resource, contact). One form is a single point of failure.
- Content covers all four buyer stages: Unaware / Consideration / Decision / After-service. Score it as **Buyer journey coverage** (stages covered of 4).
- **Case studies:** a `/case-studies` hub; each one leads with the outcome in line 1, then client context, challenge, approach, numbers and timeframe, with visual proof (screenshots, charts, before/after). Link them from the matching service pages.
- Industry pages carry unique copy, not templates. Service pages link to the industry pages they serve (cross-sell paths).
- Hidden pricing is flagged as a conversion killer.
- **Review platforms:** agencies on Clutch and GoodFirms (plus G2 for software-adjacent services).
- **Roll-out:** build service pages highest-revenue first; the rest over 60-90 days.
- **Service-page architecture X/10:**
  - 0-3: all services on one page.
  - 4-6: separate pages, but thin.
  - 7-10: one page per service with most of the checklist.
- **AI readiness /10:** topical depth, case studies with clear before/after metrics, named experts with bios. None of the three 0-3, some 4-6, all 7-10.

## 2. SaaS

- **Use-case pages** come first: `/solutions/<persona>`, the use case in the title and H1, the persona's problem, role-specific screenshots or workflow, a customer story from that segment, and a CTA tailored to that persona.
- **Feature pages:** one per major feature, framed problem → solution, with "how [persona] uses this", product screenshots and its own trial CTA.
- **"vs" pages** for 3-5 competitors: feature table, pricing, honest pros and cons for both sides. Collect them under `/vs` and `/alternatives` hub pages, linked both ways and from a footer column.
- **Integration pages:** use case plus setup, targeting "Tool + Partner" searches.
- **Pricing:**
  - In the nav, with a tier comparison table and real prices. Score **Pricing transparency** as Present / Hidden.
  - FAQ covering annual vs monthly, refunds and contracts.
  - Trial under 2 clicks from home; check whether a card is required.
  - Customer logos and named testimonials (name + company) on the pricing page too, not only the homepage.
  - Hidden pricing and trial friction are top-3 issues.
- **Docs:** indexable, question headings, answer first, steps as `<ol>`, code in fenced, language-tagged blocks (agents copy code verbatim), linked from product pages, under `/help` or `/docs` (not a subdomain).
- **Review presence:** G2 / Capterra badges and case studies with numbers (ROI, time saved). Ask for reviews after 30-60 days of use (heuristic).
- **Developer/API products only:** `/.well-known/api-catalog` (RFC 9727), OAuth metadata (RFC 9728, RFC 8414) and an A2A agent card help agents find the service. Missing ones are an opportunity, never a defect [VERIFY: drafts and emerging standards].
- **Scores:** Feature page architecture /10 and Use-case coverage /10 (same bands as the B2B service-page score), plus **AI readiness /10:** topical depth 0-3, case studies 0-2, category clarity 0-3, review platforms 0-2.

## 3. Ecommerce

**Category pages (the #1 fix):**
- Unique title, meta and H1; no boilerplate shared across categories. The H1 names the category, never a UI label ("Shop By Category", "Products").
- An **80-150-word intro answer** above or beside the grid that never pushes the grid below the fold on mobile. It says what the category covers, who each main option suits, and one line on how to choose. Surface top products and key subcategories.
- Below the grid:
  - A buying guide with selection criteria and a subtype comparison table, built from supplied facts only.
  - A FAQ of 3-5 pre-purchase questions.
  - Often a size finder or compatibility checker built from the store's own returns or sales data.
- Copy and grid agree on names, attributes and price ranges. When they conflict, rewrite the copy.
- **Huge categories:** the parent page routes to subcategories; deep buying guidance lives on the subcategory pages. **Brand pages:** an intro on the brand's range and fit, compared across the brand's lines.
- Products and subcategories crawlable as HTML. Pagination or load-more must leave products reachable.
- Links to parent, child and sibling categories, plus 3-5 links in from guides with descriptive anchors.
- **Faceted navigation** (Google, "Managing crawling of faceted navigation URLs", Dec 2024):
  - Make indexable only the 1-2 filter combinations with real search demand ("leather sofas").
  - For valueless filters, prefer robots.txt `Disallow` on the filter parameters, or keep filter state in URL fragments (`#`). Both save crawling; canonical or noindex still cost a crawl per URL and are the weaker fallback.
  - The Search Console URL Parameters tool was removed in 2022; there is no GSC setting for this.
  - An indexed facet that already earns traffic is a category page: optimise it.
  - Facet labels are words, never internal codes.
- Merge categories with under ~6 products. Seasonal categories keep a stable URL year to year.
- Schema: `ItemList` + `BreadcrumbList`, never Product.
- Headless or marketplace platforms: still deliver the copy, and say where it goes (description field, page-builder block, pre-grid component).
- **Ecommerce AI readiness /10:** depth 0-4, structure 0-3, brand and category clarity 0-3.

**Product pages, 8 checks:**
1. Title leads with product type + attributes; keyword slug, not a product code.
2. Meta description.
3. H1 plus headings for description, specs and FAQ.
4. Real, unique descriptive copy, not just specs or pasted manufacturer text. Rewrite pattern: the opening sells the outcome and names the buyer; benefit sentences fold the specs into use cases; the full spec list stays below for scanners.
5. Image alt text = exact product, model and variant; descriptive file names. High-resolution images: Merchant Center minimum 100×100 px (250×250 for apparel); Google's merchant listing guidance asks for at least 50K pixels (width × height) [VERIFY].
6. Product + Offer schema (`technical-seo.md` §5).
7. Reviews visible, with at least a snippet in crawlable HTML. No reviews yet: skip `aggregateRating`, use the FAQ as the trust substitute, and start review acquisition (§4).
8. Breadcrumb plus links to related products and the parent category.

More rules:
- **Constraint questions:** 5-8 "can I / will it / does it" questions, each answered in one standalone sentence:

  | Category | Questions to cover |
  |---|---|
  | Apparel | fit vs other brands, fabric feel, care |
  | Beauty | ingredients, skin type, usage |
  | Electronics | compatibility, dimensions, battery, what's in the box |
  | Homewares | dimensions, materials, assembly, care |

  Also add an ideal-buyer line (who it's for and, honestly, who it's not).
- **Variants:** canonical to the parent, or `ProductGroup` + `hasVariant` + `variesBy`. Variant names match in copy and schema.
- **Bundles and multipacks:** copy and schema list the exact contents, matching the feed's `multipack` / `is_bundle` values.
- **Discontinued:** redirect to the successor, keep an availability-aware page, or let it 404.
- Rewrites keep every fact exactly; gaps become `[ADD: …]`. **Schema, feed and visible page must agree.**
- Delivery and returns information visible on product pages and summarised on the homepage, with reviews or social proof there too. Any product within 3 clicks.
- Marketplace listings (eBay, Etsy, Amazon): apply only what that platform allows.

**Agent readiness /100** (AI shopping agents). Pass = full points, Weak = half, Fail = 0:

| Layer | Points | What to check |
|---|---|---|
| Transactable elements | 25 | Add-to-cart, variant selector and quantity have accessible names (`aria-label="Add [Product] to cart"`) |
| Structured data | 20 | Product/Offer complete (price, priceCurrency, availability, sku/gtin) |
| JS dependency | 20 | Price, availability and variants are text in the server HTML |
| Visible vs parsed | 15 | Displayed price = JSON-LD price, and displayed stock status = schema `availability` |
| Accessibility metadata | 10 | |
| Semantic HTML | 10 | One H1 = the product name |

- **Input:** the Chrome Accessibility tree (DevTools → Accessibility pane), the rendered product HTML (Copy outerHTML) and the raw source. A summarised text fetch is not enough. No price or cart controls in the input: stop and ask. Screenshot only: structured data, ARIA labels, JS dependency and parsed price are invisible, so mark them unverified.
- If a layer couldn't be seen, report "X of Y checked", not a /100 score.
- Also flag: hover-only menus, infinite scroll without paginated links, custom selects without the ARIA pattern, closed shadow DOM or canvas UIs, focus-trapping consent banners, CAPTCHA on content, toast-only confirmations.
- **Order fixes by what blocks a transaction first** (unreadable price or add-to-cart before headings or alt text). One fix per issue, the strongest only, tagged by payoff: agent / SEO / accessibility / all.
- Fix at the template: Shopify `product.liquid`, WooCommerce `content-single-product.php`, Magento PDP `.phtml`.
- Store test: `curl -A "ChatGPT-User" …/product` returns 200 with the price in the HTML. Repeat for `/cart` and `/checkout` with `ChatGPT-User`, `Claude-User` and `Perplexity-User`: a WAF often blocks those paths while the homepage passes.
- Keep a Lighthouse agentic-browsing result separate from this /100 heuristic, and report it as X/N audits passed with the Lighthouse version and form factor, never as a % [VERIFY: experimental audit].
- **Fit:** AI shopping works best for physical consumer goods; software and services fit weakly. When tracking AI shopping answers, record separately whether the store is included, the headline merchant, or one of several offers.
- **Agentic commerce protocols** [VERIFY: all fast-moving, check vendor docs on the day]:
  - UCP (Google + Shopify): a `/.well-known/ucp` profile with date-style versions. Relevant only to Merchant Center merchants; ignore for B2B or information sites.
  - Merchant Center `native_commerce` / checkout eligibility: only eligible listings show a "Buy" checkout on Google (select merchants and countries). Return policy and support contact are account-level manual checks.
  - OpenAI product feed and ACP (OpenAI + Stripe): approved partners only; a full snapshot at least daily. Discovery comes first; checkout is partner-gated.
  - WebMCP (Chrome origin trial) and x402: info only, an experiment at most.
  - A missing protocol is an opportunity, never a defect, and never a ranking promise.

**Merchant Center feed** (check each rule against Merchant Center Help):
1. **Order of work:** account suspension → disapprovals → everything else. Within that, by revenue: disapprovals on top sellers → titles on top sellers → identifiers and attributes → the long tail.
   - Common disapproval groups: missing or invalid GTIN; image policy (watermarks, promo text overlays, placeholder images); price or availability mismatch; policy flags; missing required attributes.
2. **Never change `id`**: it resets the product's performance history. Fix price, availability and sale data at the source platform or in the feed app's mapping so the fix survives the next sync. Title edits are the one standard exception where feed rules or Merchant Center overrides are fine.
   - 10,000+ SKUs: hand-fix the top sellers, then apply a title pattern and feed rules to the tail.
3. **Titles:** ≤150 characters, about the first 70 visible. Lead with what shoppers search:
   - Apparel: gender + category + brand + attributes + size.
   - Hard goods: brand + type + attributes.
   - Feed titles may be plainer than poetic on-site titles ("Scented Candle, Sunset Beach, Soy Wax, 45 Hour Burn").
   - No promo text and no ALL CAPS, in titles or descriptions.
4. **Identifiers:** a real GTIN where one exists; otherwise brand + MPN. Own-manufactured goods with no MPN: assign a stable, catalogue-unique MPN and label it as assigned [VERIFY against Merchant Center Help "mpn"]. `identifier_exists=no` for true one-offs. **Never invent a GTIN.**
5. **Attributes:**
   - Required: `id`, `title`, `description`, `link`, `image_link`, `availability` (`in_stock` / `out_of_stock` / `preorder` / `backorder`), `price` in the form `15.00 USD`.
   - The most specific `google_product_category`; `product_type` = your own taxonomy, as deep as the store structure.
   - `item_group_id` identical across all variants.
   - `color`: the colour name used on the landing page (a marketing name is fine; put the plain colour in the title), up to 3 values "/"-separated, dominant first. Never commas, "variety" or "N/A".
   - `size` in simple, standard values; `size_type` / `size_system` for apparel only. Fill apparel-style attributes on other goods where they apply (a sofa's colour and material).
   - Multipack vs `is_bundle`; the `adult` flag where it applies, kept separate from `age_group`.
   - 3-4 `product_highlight` values; `custom_label` for margin and best-seller segments.
   - Conversational attributes (e.g. `question_and_answer`, `document_link`, `related_product`) are optional: report coverage, never fail them [VERIFY attribute names].
   - AI-generated images carry IPTC `DigitalSourceType` metadata (`trainedAlgorithmicMedia`, `compositeSynthetic` and related values); AI-generated titles and descriptions are disclosed as the policy requires [VERIFY on Merchant Center Help].
6. Feed price and availability match the landing page. Usual causes of a mismatch: currency handling, a sale price set on the page but not at the source, a stale feed schedule. Free listings enabled. Multi-country feeds set language, currency and availability per country.
7. **Cadence:** daily look at "needs attention"; monthly title refresh using converting search terms.
8. **Eligibility and tooling:**
   - Services are not eligible for Shopping; flag them rather than forcing them into the feed (check digital goods against Merchant Center Help before stating a rule).
   - Shipping and return policies can be set in Search Console without a Merchant Center account.
   - The Content API for Shopping is being replaced by the Merchant API (announced sunset 2026-08-18) [VERIFY].
   - Diagnose organic-only gaps (products with free-listing clicks but no Shopping presence, and the reverse) separately.
   - Merchant Center "AI performance insights" may show brand share of voice in AI shopping surfaces where it has rolled out; confirm it exists in the account before citing it [VERIFY].

## 4. Local service (and Google Business Profile)

**Business type first:** storefront, service-area business (SAB) or hybrid, from the address, "serving [area]" copy and map embeds.
- **SAB:** hide the address in GBP, list real service areas by city or postcode (up to 20; not whole states or countries), never a P.O. box, virtual office or home address shown publicly. Schema uses `areaServed` without `streetAddress`. Skip map-embed and address checks [VERIFY current limits in GBP Help].
- Location pages for an SAB become service-area pages per city served, with no street address: areas and postcodes served, response time, testimonials and projects from that area, Service + `areaServed` schema. Never one GBP profile per city.

**Pages:**
- Homepage names the suburbs or areas served, with trust above the fold (reviews, years in business, certifications).
- One page per service, with service + location in the title and H1, the areas served for that service, and links to related services and About. Each major GBP service has a matching page.
- Location pages carry unique local detail (landmarks, jobs done in that suburb, reviews from there), never "We service [SUBURB]" templates. **Swap test:** replace the city name; if the page still reads true, it's a doorway page.
- NAP in the footer of every page, hours shown, a map embedded on the contact page.
- About page: real people with credentials, licences, memberships and insurance, the business story, and community involvement (local sponsorships, partnerships, awards).
- Blog: flag if the newest post is over 18 months old. Never fake freshness.
- **AI readiness /10:** depth 0-4, headings/lists 0-3, authored content 0-3.

**Diagnose the map pack and organic results separately.** Record the query, date, search location and device for every check. Distance can't be optimised; organic rankings feed prominence, so local SEO is still site SEO.

**Fix order:** wrong, duplicate or suspended profile → contact and visit facts → categories and pages → reviews and citations.

**GBP and local pack:**
- **Local ranking factors** are relevance, distance and prominence (Google's own list).
- **Profile setup** (Google's "Guidelines for representing your business"):
  - **Name** = the real-world name on the signage. Keywords, cities or taglines added to the name can rank short term but break the guidelines and are a top suspension trigger.
  - **Primary category** the most specific available; check the top-3 local-pack competitors' primary categories. Wrong primary category is a top negative.
  - **Secondary categories:** usually 3-5, up to 9, only for services actually offered. Irrelevant ones dilute relevance and invite edits.
  - **Description** up to 750 characters, no URLs, phone numbers, promo language or ALL CAPS.
  - **Phone:** a local number (not toll-free) that matches the site and citations. With call tracking, keep the canonical number in citations and the tracking number as GBP's additional number.
  - **Hours:** regular plus special/holiday hours set ahead; "More hours" for secondary sets. Being open at search time correlates with pack visibility (practitioner tests, directional).
  - **Map pin** dragged to the exact building.
  - **Website link:** UTM-tagged, e.g. `?utm_source=google&utm_medium=organic&utm_campaign=gbp` (`gbp_appointment` for the booking link). Multi-location: each profile links to that location's page, never the homepage.
  - **Photos:** real ones across logo, cover, interior, exterior, team and products, 10+ as a hint. Google spec: JPG or PNG, 10 KB-5 MB, 720×720 px recommended, 250×250 minimum.
  - **Services and products** filled in with prices (services up to 300 characters each, products up to 1,000) [VERIFY limits].
  - **Attributes:** every one that is genuinely true; review quarterly.
  - **Posts:** What's New / Event / Offer, up to 1,500 characters, about the first 100 visible. Use them for real updates and conversion; no posting frequency is a ranking lever.
- **Local myths:** photo geotagging has no effect; attributes act as filters, not ranking factors; GBP service-area settings don't change ranking (rank comes from the verified address; practitioner test, directional); posts have no direct ranking effect.
- **Deprecated, don't recommend** [VERIFY on GBP Help]: GBP chat/messaging and call history (ended 2024-07-31); `*.business.site` websites (retired); the GBP Q&A API (discontinued 2025-11-03), so answer FAQs on the site and in the description instead of "seeding Q&A". The Google Verified badge replaced Guaranteed/Screened in 2025. Fast-changing GBP features need a check before you rely on them.
- **Bookings:** for services where Google offers agentic or "Reserve with Google" booking (home repair, beauty, pet care and other local services), connect a supported booking provider and list price ranges [VERIFY current coverage].
- **Practitioners and departments:** a practitioner gets their own listing when public-facing with their own phone; a department gets one only with a distinct name, hours and phone.
- **Verification and suspension:**
  - Google picks the verification method (video verification is common).
  - Triggers: keyword-stuffed name, fake or virtual address, duplicate listings, fake reviews, category abuse, wrong business type (storefront vs SAB).
  - If suspended: fix the cause, then file the reinstatement form with proof (signage photo, licence, utility bill). Never create a new listing to dodge it.
  - Duplicates at the same address are a top negative. Keep the listing with the most reviews; remove others via Maps "Suggest an edit → Remove → Duplicate". Never delete a listing that has reviews. Report spam competitors via "Suggest an edit" or the Business Redressal Complaint Form, with evidence.
- **New business sequence** (timings are heuristics): claim GBP on day 1, aggregators in week 1, 20-30 citations in month 1, the first 10-20 reviews, and expect 3-6 months to local-pack visibility.

**Citations:**
- **Order:** GBP > Apple Business Connect > Bing Places > Yelp > Facebook > country directories. Tier 2 (US): BBB, YellowPages, Foursquare, Nextdoor. Aggregators (US): Data Axle, Localeze/Neustar, Foursquare first; propagation takes roughly 4-12 weeks (estimate).
- **Country directories:** India Justdial, Sulekha, IndiaMART; UK Yell, Thomson Local, Checkatrade; Germany Das Telefonbuch; France PagesJaunes. Check a directory exists and is indexed before listing.
- **Industry directories:** health Healthgrades, Zocdoc, Vitals; legal Avvo, Justia, FindLaw, Martindale, Super Lawyers, the state bar; restaurants TripAdvisor, OpenTable, Zomato; home services Angi, Thumbtack, Houzz, BBB, Nextdoor; auto Cars.com, DealerRater; real estate Zillow, Realtor.com.
- **Voice and AI answers** (directional): Siri leans on Apple Business Connect + Yelp, Alexa on Bing Places + Yelp, Google Assistant on GBP. ChatGPT local answers draw on Bing's index, Yelp, TripAdvisor, BBB and Reddit rather than GBP directly.
- **One canonical NAP block.** Google's business representation guidelines compare meaning, so score each citation as exact / formatting-only (abbreviations, "Ltd", "St." vs "Street") / major discrepancy / duplicate / missing. Severity: wrong name or a different business = critical, wrong address = high, wrong phone = medium, formatting-only = info.
- **Find them free:** search `"business name" "phone"` and `"street address"`. Common drift sources: old name, old address, tracking numbers, franchise names, aggregator propagation.
- **Remediation order:** fix existing inconsistent listings before building new ones: major errors on tier 1 → aggregators → duplicates → minor variations → new citations. Re-audit quarterly and after any NAP change; watch public "suggested edits".

**Map rank grid:**
- 5×5 to 9×9 points (7×7 is a good default). Point offsets: `lat + dy/111.32`, `lng + dx/(111.32 × cos(lat))`, with dx/dy in km.
- Radius matches the real service area and category: tight for a bakery or restaurant (1-3 km), urban 2-5 km, suburban 5-10 km, rural or region-wide trades 10-25 km.
- Scan 3-5 keywords (service, brand + location, a long-tail) with the same grid, keywords and settings every month.
- Report the share of points in the top 3 (matters most), the average rank and the weakest quadrant. Free fallback: DevTools Sensors location.
- **Free competitor list:** OSM Overpass radius query by tag (`amenity=dentist`, `craft=plumber`), with ODbL attribution. Geocode with Nominatim at 1 request per second, a real User-Agent and caching, no bulk or autocomplete use.
- **Map-pack gap types:** category, reviews, distance, services, photos/completeness, landing page, citations/NAP, authority.

**Local-actions flags** (GBP Performance or GA4 link):
- Any metric down 20% or more.
- Calls down while web clicks are up.
- Directions down after an address edit, or low directions vs impressions: check the address and map pin.
- Bookings at 0 (provider disconnected).
- Read each action as a share of all interactions: the mix shows what the profile is for.
- Cross-check GBP website clicks against GA4 sessions on the home or location page, using the UTM-tagged sessions when the link is tagged.

**Multi-location:**
- One GBP profile per real, staffed location, each linked to its own unique page. A GBP organization account with location groups; Owner role limited to 1-2 people. A franchisor owns the organization and adds franchisees as managers. 50+ locations: bulk upload or the API, prioritising high-revenue and under-performing locations.
- Unique NAP per location (no HQ phone everywhere) from one master location data source.
- **Store locator:** one crawlable URL per location (`/locations/city/`), HTML links rather than a JS search box, hub → state → city → location, all in the sitemap, with "nearby locations" links. Add a state page at 3+ locations and a city page at 2+ in one city (heuristic). Anti-patterns: JS-only locator, `#fragment` URLs, iframe locator, a ZIP-gated list, all locations canonicalised to one.
- Each location page carries its own LocalBusiness with its own `@id`, linked to the Organization with `parentOrganization` (`technical-seo.md` §5).
- **Opening:** page live early, GBP verified at opening, aggregators and tier-1 citations, reviews asked from week 2.
- **Closing:** mark the GBP "Permanently closed" (don't delete it), 301 the page to the nearest location or the hub, update aggregators and citations, check monthly for 6 months (`migrations-logs.md` §1).
- **Multi-country:** a GBP per country, ccTLD or subfolder (hreflang is `technical-seo.md` T16), local directories, and local engines where they matter (Naver §8, Baidu, Yandex).

**Regulated and specialty local:**
- Healthcare: physician pages use Person + `medicalSpecialty` with `sameAs` to the NPI Registry or medical board. Procedure pages cover candidacy, procedure, risks, recovery, cost/financing, alternatives, credentials, reviews and a CTA.
- Legal: attorney bios with `hasCredential` (bar admission) and one Service per practice area.
- Auto: separate GBP profiles for sales, service and parts where they are distinct departments; vehicles as Product/Car + Offer (VehicleListing is retired).
- Real estate: community pages, property-type pages and local guides.

**Reviews** (Google policy: no incentives, no review gating, no asking only happy customers):
- **Platform rules:** Google allows asking every customer, with no incentives and no gating; employee and owner reviews are a conflict of interest. Yelp: never solicit reviews, and its recommendation filter can't be appealed. Amazon: only "Request a Review" or Vine. Trustpilot: invite all customers, never cherry-pick.
- **US law:** the FTC Consumer Reviews and Testimonials Rule (16 CFR Part 465, in force 2024-10-21) bans fake or AI-written reviews, undisclosed insider reviews, brand-run "independent" review sites, review suppression and incentives conditioned on sentiment, with civil penalties per violation [VERIFY current amount]. The Consumer Review Fairness Act voids non-disparagement clauses. Fixing a customer's problem is fine; making the fix conditional on changing the review is not.
- **Inventory:** count, average, reviews in the last 90 days, monthly velocity over 6 months, and owner response rate, beside the same figures and top themes for the local-pack competitors (B8). Fewer than 10 reviews → work on acquisition before sentiment analysis. Fewer than 5 → no reviews page yet. Aim for a steady cadence; there is no proven gap threshold.
- **Ladder:** inventory (include people who mention the brand with no review attached, and ask them) → rank the asks → four ask types → reviews page → AI-answer check (`ai-search.md` §4).
  - **When to ask:** at the client's happiest moment (not invoice time), naming the specific thing that went well. Typical timing (heuristic): services 1-3 days after the job, restaurants same or next day, products 7-14 days after delivery (email 3-7 days, SMS 2-5), hotels the day after checkout, SaaS after 30-60 days of use.
  - **Ask types:** review (ask customers to say what was done and the result; never script or incentivise), case study (state the time cost and confirm the number), video (state duration, questions, who edits, where it's published), interview.
  - **Review landing page:** Google first and largest, then 2-3 other platforms, with no rating question first (that's gating).
  - **A `/reviews` page** makes the result for "<brand> reviews" yours rather than a competitor's comparison page or a directory.
- **Proof blocks:**
  - Use only 4-5★ reviews, as whole sentences verbatim, typos included.
  - Attribute as first name + last initial, "Google review", month and year. Link the block to the GBP so quotes can be checked; no reviewer surnames, photos or profile links. With several branches, keep which profile each review came from.
  - 3-5 per service page, near the CTA. A service with fewer than 3 matching reviews is thin.
  - Sort by service using keywords in the customers' own words, avoiding general-praise words that misfire ("sales" also matches "no sales pitch"). General praise with no job in it goes on the homepage or About, not a service page. Quotes naming a suburb also go on that location page. Phrases customers repeat for a job belong in that page's headings and copy, where true. Ask for the neighbourhood and permission to quote when collecting.
  - Check a third-party platform's terms before republishing its reviews on your site.
  - Regulated professions may ban testimonials (e.g. Australian Ahpra s133).
- **Replies:** unique per review, from a named person, no private details, no public offer of compensation, never argue; vary the wording across a batch.
- **Sentiment mining:** classify each review positive / neutral / negative, and negatives as minor / service failure / defect / safety-legal. Escalate health or safety issues, legal threats, discrimination and harassment. Split complaints into fixable operations vs positioning mismatches; queue replies by visibility and recency; mine customer words for headings. Multi-location: sentiment per location.
- **Negative review triage:**
  - Run Google's policy checks: fake engagement, impersonation, conflict of interest, non-customer, misrepresentation, off-topic, harassment/profanity, hate, personal info, advertising, repetitive. Personal info excludes public-facing professionals under their own name and known executives.
  - Fake-review signals (flag at 2+): same-day bursts, single-review or new accounts, reviewer location mismatch, a sudden 5★ or 1★ spike, near-identical or generic text, no customer record, wrong services named. A reviewer-name oddity (handle, initials, a brand) is a supporting flag only, never a violation alone.
  - Give High/Medium/Low confidence and say "may qualify for removal", never "will be removed". Draft the removal request through the Reviews Management Tool (one appeal).
  - **Review bomb:** flag the cluster, report it to the platform, and exclude it from the honest read (say so).
  - Public reply: 3 sentences or fewer, no accusations. Regulated fields never confirm someone was a client. "No record" template: thank them, say you can't match the name or experience, invite them to get in touch.
  - Star-only and honest negative reviews are rarely removed. Defamation is a separate legal route. Never report competitors' reviews unless they actually break a policy.

## 5. Restaurant / hospitality

- **Visit page:** a working map embed with directions (not a screenshot), address, hours, parking and transit. Score **Map & directions** as Working / Screenshot / Missing.
- **Menu:** HTML with dish names, short descriptions, dietary tags and prices. Signature dishes get more content than line items. Score **Menu content** as HTML / PDF only / Missing. A PDF-only menu is **high** severity, not critical: Google indexes PDFs, but HTML wins on mobile, accessibility and quotable text. Specials and seasonal menus are documented too.
- **Booking:** within 2 clicks, with a sticky booking button on mobile.
- **Events, private dining and functions:** their own page.
- **Photography:** professional food shots (not stock or phone snaps), interior, exterior, chef and team; alt text names the dish and venue. Weak photos need a shoot before SEO work.
- **Multiple locations:** one page per location with its own hours and phone (§4 Multi-location).
- **Schema:** Restaurant with `servesCuisine`, `menu`, `acceptsReservations` and `openingHoursSpecification`. Menu → MenuSection → MenuItem for the menu. `ReserveAction` / `OrderAction` are machine-readable only, not a rich result. Event markup only for real dated events.
- **AI readiness /10:** depth 0-4, chef/team content 0-3, cuisine + suburb clarity 0-3.

## 6. Publisher / media

- **Structure:** sections and topic hubs that link to their articles; author pages for every byline (`page-quality.md`); an editorial-standards page covering the corrections policy, editorial process, fact-checking and conflict-of-interest disclosures (`technical-seo.md` C4).
- **Schema:** Article or NewsArticle + Person (author) + Organization (publisher), joined by `@id`.
- **News:** a News sitemap for articles from the last 2 days (`technical-seo.md` T9). Google News has taken no manual applications since March 2025; inclusion is automatic [VERIFY]. Preferred Sources works at domain or subdomain level, is triggered by readers and is not a ranking signal [VERIFY].
- **Hosted third-party sections** (coupons, partner reviews) carry site-reputation-abuse risk (`competitors-authority.md` §5).
- **Links:** original research and data exclusives (`competitors-authority.md` §6).

## 7. Education / courses

- Crawlable course pages, one per course, not hidden behind a login or a JS catalogue.
- **Course-page H2 set:** what you'll learn, who it's for, tools, projects, curriculum, certificate, FAQs, enrol.
- Instructor proof: a named instructor with credentials and an author page.
- Outcomes stated plainly (skills, projects, certificate); never invent placement or salary numbers.
- Course schema is schema.org only now that the Course Info rich result is retired (`technical-seo.md` §5).

## 8. Market: Korea (Naver)

- **Naver Search Advisor** (searchadvisor.naver.com): verify the site, submit the sitemap, allow `Yeti` (Naver's crawler) in robots.txt, request collection for key new pages, and read the webmaster metrics weekly. IndexNow also reaches Naver [VERIFY].
- **Two tracks:** a Naver Blog inside Naver (summary + link out) plus the own domain as the fact ledger.
- **Naver AI Briefing** (directional, practitioner observation): cites at paragraph level and favours label-value fact grids, primary-source statements with links, the fastest page after an event, and key facts on the first mobile screen.
- **Don't:** automated neighbour or comment exchanges, mass-repeated phrases, frequent edit-delete cycles. They risk a low-quality classification.
