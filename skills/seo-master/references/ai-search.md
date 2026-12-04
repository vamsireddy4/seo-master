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
