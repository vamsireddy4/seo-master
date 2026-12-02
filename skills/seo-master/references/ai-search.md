# Pillars 4 + 5: AEO Readiness and GEO Citability

The one rule: **AI search is still search.** ChatGPT search and Copilot lean on Bing's index, Claude on Brave plus its own crawler, Google AI Overviews / AI Mode on Google's index. A page not in the engine's index cannot be cited. Fix crawl/index first (technical-seo.md), then AEO/GEO.

## 1. AI crawler access (GEO pillar, check against the RIGHT bot)

Check each claim against its own user agent. Re-verify names at the vendor pages before publishing a report (they change): platform.openai.com/docs/bots, support.claude.com (crawlers), docs.perplexity.ai/guides/bots, developers.google.com/search/docs/crawling-indexing/google-common-crawlers.

| Purpose | User agent | Controls | Default advice |
|---|---|---|---|
| Search index | `OAI-SearchBot` | ChatGPT search citations | **Must allow** |
| Search index | `Claude-SearchBot` | Claude search results | **Must allow** |
| Search index | `PerplexityBot` | Perplexity index | **Must allow** |
| Search index | `Bingbot` | Bing, so Copilot + ChatGPT search | **Must allow** |
| Search index | `Googlebot` | Google Search **and** AI Overviews / AI Mode | **Must allow** |
| Search index | `Applebot` | Siri / Spotlight / Safari | Allow |
| User-triggered fetch | `ChatGPT-User`, `Claude-User`, `Perplexity-User` | Live fetch when a user asks; may ignore robots.txt | Allow |
| Training | `GPTBot`, `ClaudeBot`, `CCBot`, `Bytespider`, `meta-externalagent` | Model training only | **Owner's business choice**, never a default either way |
| Training token (never crawls) | `Google-Extended` | Gemini training/grounding. **No effect on Google Search or AI Overviews** | Owner's choice |
| Training token | `Applebot-Extended` | Apple model training | Owner's choice |

Hard rules:
- "Blocked from ChatGPT search" is decided by `OAI-SearchBot`, never `GPTBot`. "Blocked from AI Overviews" is decided by `Googlebot`, never `Google-Extended`.
- Blocking a **search** bot = critical blocker. Blocking a **training** bot = info, ask if deliberate.
- RFC 9309 gotchas: a named group (`User-agent: GPTBot`) **replaces** the `*` group entirely, nothing inherits; tokens match case-insensitively without version (`GPTBot/1.1` is wrong); longest match wins, Allow wins ties.
- The CDN/WAF decides before robots.txt. Cloudflare's AI-bot "Block" setting and bot-fight modes can 403 AI crawlers (and, in some modes, regular search bots) whatever robots.txt says. Test: `curl -s -o /dev/null -w "%{http_code}" -A "OAI-SearchBot" URL`. A robots.txt that returns an HTML challenge page is "unverifiable", not "no rules".
- Bot IP lists for log verification (spoofing is common): openai.com/searchbot.json, openai.com/gptbot.json, openai.com/chatgpt-user.json, perplexity.ai/perplexitybot.json, developers.google.com/static/search/apis/ipranges/googlebot.json, bing.com/toolbox/bingbot.json.

Allow-all template (owner keeps training choice):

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

Remember: a named group replaces `*`, so repeat any `Disallow: /admin/` lines inside named groups.

### llms.txt

- An experimental proposal, not a standard. Google Search ignores it; no major AI engine has documented that it ranks or cites using it; studies of AI-bot logs show almost no requests for it.
- **Report presence as info only. It is never scored and never a blocker.** Recommend it only for developer-docs sites (coding agents read it) or on request.
- If present, check that it is valid: H1 title, a one-line `>` summary, markdown links to key pages, real 404 for unknown URLs.

| ID | Check | Severity |
|---|---|---|
| G1 | AI search bots + Googlebot + Bingbot not blocked (robots.txt **and** WAF) | critical |
| G2 | Key content in raw HTML (most AI crawlers don't run JS) | critical |
| G3 | Training-bot policy is deliberate (info) | low |
| G4 | Site indexed in Bing (`site:domain` on bing.com; Bing Webmaster Tools set up; IndexNow optional) | high |
| G5 | Brand findable in Brave Search (Claude) | medium |

## 2. AEO: direct-answer extractability

Layered answer rule (the sources' different numbers fit together):
1. **Lead sentence**: one sentence that answers the heading outright, naming the subject (not "it").
2. **Answer block**: the first paragraph under a question H2/H3 is **40-60 words** (featured-snippet / PAA size). Voice answers under ~30 words.
3. **Self-contained passage**: the full section reads correctly out of context, roughly **130-170 words** (heuristic for AI passage extraction; Google says chunking isn't required, so never sacrifice the reader for it).

Answer formula: direct answer → context → steps → example → comparison → proof → limits → next step.

Snippet formats by question type:
- "What is X" → definition: "X is [category] that [does what]." then 3-5 key traits.
- "How to" → numbered steps, one action each (plain `<ol>`; HowTo schema gives nothing).
- "X vs Y" / "best" → comparison **table** with real columns (price, limits, who it suits), "as of [date]" on prices.
- "How much" → a number or range first, then what drives it.
- FAQ block: 3-5 real customer questions, answers 40-100 words. Visible text is the asset; FAQPage markup is optional.

Run `scripts/citability_check.py URL` (per-section answer-first, question headings, block length, stats, source links) and `scripts/quotable_check.py page.md` (pronoun openers, vague words).

| ID | Check | Severity |
|---|---|---|
| A1 | Key pages open with a direct answer / definition in the first 40-60 words | high |
| A2 | Question-phrased H2/H3s matching real queries (PAA, "People also ask", autocomplete, sales calls) | medium |
| A3 | Lists, numbered steps and comparison tables where the query implies them | medium |
| A4 | FAQ section with real questions on money pages | low |
| A5 | Schema present, valid and matching content (see technical-seo.md S1-S4) | medium |
| A6 | Pricing, specs and key facts as visible text, not only in images/PDF/JS | high |

## 3. GEO: block-level citability

What makes a passage quotable by ChatGPT, Claude, Gemini, Perplexity:
- **Self-contained**: subject named, numbers with units and an as-of date, method or source stated. Unit of citability = subject + number + date + source.
- **Evidence density**: sourced statistics, named expert quotes, outbound citations to primary sources. Aim for at least one sourced fact per section on informational pages.
- **Confident, specific phrasing**: no hedge stacks ("arguably", "some say"), no marketing adjectives ("seamless", "world-class").
- **Proprietary data** beats rewritten averages: original surveys, benchmarks, pricing indexes, case-study numbers.
- **Freshness**: visible honest `dateModified`; AI engines skew to recently updated pages (correlation studies; treat as directional).

Research basis (GEO, Aggarwal et al., KDD 2024, arXiv 2311.09735): adding citations, quotations and statistics gave the largest visibility gains (roughly +30-40% relative on its benchmark), fluency/readability helped moderately, keyword stuffing hurt. Secondary sources quote different per-method figures; cite the paper, not a precise ladder. Gains were largest for lower-ranked sources, and citing sources slightly hurt top-ranked ones. Do not ship an LLM-judged "citation probability": a pre-registered test of such a judge scored AUC 0.56 (coin flip).

| ID | Check | Severity |
|---|---|---|
| G6 | Sections are self-contained (no pronoun openers, subject named) | medium |
| G7 | Statistics with source + date on informational pages | medium |
| G8 | Outbound citations to primary/authoritative sources | low |
| G9 | Original data / first-hand evidence on at least one key page | medium |
| G10 | Honest, visible dates; key pages updated in the last 6-12 months | medium |

## 4. Entity and brand corroboration (GEO pillar)

AI engines recommend what independent sources agree on. Check:
- Identical brand name, description, founding year, address/phone (NAP) on the site, Organization schema, LinkedIn, Crunchbase, GBP, Wikidata, major directories.
- `sameAs` in Organization schema linking every official profile; About page that states the entity facts plainly.
- Third-party corroboration: reviews (G2/Capterra/Trustpilot/Google), Reddit/forum mentions, "best X" roundups, press, YouTube, Wikipedia/Wikidata.
- Off-site matrix: `platform | url | links_to_site | name_match | facts_match | notes`.

| ID | Check | Severity |
|---|---|---|
| G11 | Organization schema with `sameAs` + consistent entity facts across profiles | medium |
| G12 | Brand present on third-party review/list/forum sources for the category | high |
| G13 | No factual contradictions about the brand across sources | high |

## 5. Measuring AI visibility (only with real answers)

Never invent AI visibility. Either run real prompts or ask the user to paste answers.
- Prompt set: 10-25 prompts: 2 brand ("what is BRAND"), 4+ category ("best X for Y"), 4+ comparison ("BRAND vs COMP", "COMP alternatives"), 4+ problem ("how do I solve P").
- Engines: ChatGPT, Perplexity, Google AI Overviews, AI Mode, Gemini, Copilot, Claude. Score each engine separately; never average away a zero.
- Per answer record: `query, engine, date, brand_mentioned, brand_cited(url), competitors_named, cited_sources, accuracy`.
- Run each prompt 3-5 times (answers vary). Report as a rate with n ("cited 2/5, n=5"); with 0 runs the rate is null, not 0%.
- Share of voice and gap queries: `scripts/aeo_gaps.py answers.csv --brand BRAND` (columns `query,engine,brands`).
- Without live access, label the GEO pillar "readiness only" and keep visibility "not measured".
