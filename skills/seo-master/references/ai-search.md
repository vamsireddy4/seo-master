# Pillars 4 + 5: AEO Readiness and GEO Citability

**AI search is still search.**
- **Where each engine gets its pages:**
  - ChatGPT search and Copilot lean on Bing's index.
  - Claude uses Brave plus its own crawler.
  - Google AI Overviews / AI Mode use Google's index and need the page **indexed and snippet-eligible**.
- **Google's position:** its guide "Optimizing for generative AI features" (developers.google.com/search/docs/fundamentals/ai-optimization-guide) says no special markup, AI text file, llms.txt or chunking is needed. Treat AEO/GEO as labels for good SEO plus off-site corroboration, not as separate tricks.
- **Order of work:** fix crawl/index first (technical-seo.md), then AEO/GEO.

## 1. AI crawler access (GEO pillar, check against the RIGHT bot)

Check each claim against its own user agent. Re-verify the names on the vendor pages before publishing a report, because they change:
- OpenAI: developers.openai.com/api/docs/bots, formerly platform.openai.com/docs/bots
- Anthropic: support.claude.com, crawler article
- Perplexity: docs.perplexity.ai/guides/bots
- Google: developers.google.com/search/docs/crawling-indexing/google-common-crawlers

| Purpose | User agent | Controls | Default advice |
|---|---|---|---|
| Search index | `OAI-SearchBot` | ChatGPT search citations | **Must allow** (OpenAI recommends naming it explicitly) |
| Search index | `Claude-SearchBot` | Claude search results | **Must allow** |
| Search index | `PerplexityBot` | Perplexity index | **Must allow** |
| Search index | `Bingbot` | Bing, and through it Copilot and ChatGPT search | **Must allow** |
| Search index | `Googlebot` | Google Search **and** AI Overviews / AI Mode | **Must allow** |
| Search index | `Applebot` | Siri / Spotlight / Safari | Allow |
| User-triggered fetch | `ChatGPT-User`, `Claude-User`, `Perplexity-User` | Live fetch when a user asks. Anthropic says its bots honor robots.txt; ChatGPT-User may not; Perplexity-User generally doesn't | Allow |
| Training | `GPTBot`, `ClaudeBot`, `CCBot`, `Bytespider`, `meta-externalagent` | Model training only | **Owner's business choice**, never a default either way |
| Training token (never crawls) | `Google-Extended` | Gemini training/grounding. **No effect on Google Search or AI Overviews** | Owner's choice |
| Training token | `Applebot-Extended` | Apple model training | Owner's choice |

Hard rules:
- **Check the right bot for the claim.**
  - "Blocked from ChatGPT search" is decided by `OAI-SearchBot`, never `GPTBot`.
  - "Blocked from AI Overviews" is decided by `Googlebot`, never `Google-Extended`.
  - A log showing no GPTBot/ClaudeBot visits says nothing about search citations.
- **Severity:**
  - Blocking a **search** bot is a critical blocker.
  - Blocking a **training** bot is info only; ask whether it is deliberate.
  - Ask the owner's goal before recommending any allow or block.
- **RFC 9309 gotchas:**
  - A named group (`User-agent: GPTBot`) **replaces** the `*` group entirely; nothing is inherited.
  - Tokens match case-insensitively without a version (`GPTBot/1.1` is wrong).
  - The longest match wins, and Allow wins ties.
- **The CDN/WAF decides before robots.txt does.**
  - Test with `curl -s -o /dev/null -w "%{http_code}" -A "OAI-SearchBot" URL`.
  - A robots.txt that returns an HTML challenge page is "unverifiable", not "no rules".
  - A spoofed-UA curl from your own IP can be treated differently from the real crawler. Confirm with logs or the CDN's bot dashboard before calling a block certain.
- **Cloudflare** (detect it with `curl -sI URL | grep -iE '^server|^cf-ray'`):
  - AI bot policy is set per purpose (Search / Agent / Training): Allow, Block, or Block only on pages with ads.
  - The "Instruct AI bot traffic with robots.txt" / managed robots.txt setting writes Disallow rules.
  - Defaults have changed over time, so **read the zone's actual settings and never assume a default**.
  - AI Crawl Control shows per-crawler metrics.
  - A scanner running as a Worker in the same account can bypass the site's route and see a stale origin.
- **`Content-Signal: search=yes, ai-input=yes, ai-train=no`** lines are advisory, not enforcement. Repeat them in each named group. GSC may show "Syntax not understood", which is harmless.
- **Spoofing is common.** Verify bots in logs against the vendors' IP lists: openai.com/searchbot.json, openai.com/gptbot.json, openai.com/chatgpt-user.json, perplexity.ai/perplexitybot.json, developers.google.com/static/search/apis/ipranges/googlebot.json, bing.com/toolbox/bingbot.json. For Googlebot, also check reverse then forward DNS.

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

A named group replaces `*`, so repeat any `Disallow: /admin/` lines inside each named group.

### llms.txt

- It is an experimental proposal, not a standard. Google Search ignores it. No major AI engine has documented using it for ranking or citation, and AI-bot log studies show almost no requests for it.
- **Report its presence as info only. It is never scored and never a blocker.** Recommend it only for developer-docs sites (coding agents read it) or when asked.
- If present, check it is valid: an H1 title, a one-line `>` summary, markdown links to key pages, and a real 404 for unknown URLs.

| ID | Check | Severity |
|---|---|---|
| G1 | AI search bots + Googlebot + Bingbot not blocked (robots.txt **and** WAF/CDN) | critical |
| G2 | Key content in raw HTML (most AI crawlers don't run JS) | critical |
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
- **"How to"** → numbered steps, one action each, as a plain `<ol>`. HowTo schema gives nothing.
- **"X vs Y" / "best"** → a comparison **table** with real columns (Best for = a person or job, Starting price = a number with a unit, Key strength = one full clause), with "as of [date]" on prices.
- **"How much"** → a number or range first, then what drives it.
- **FAQ block:** 3-5 real customer questions with answers of 40-100 words. The visible text is the asset; FAQPage markup is optional.
- **Key takeaways:** about 5 bullets at the top of long pages.
- **"Cover test":** hide the rest of the page; each paragraph should still answer something.

Run `scripts/citability_check.py URL` (per-section answer-first, question headings, block length, stats, source links; warn-only) and `scripts/quotable_check.py page.md` (pronoun openers, vague words; question headings are a note).

| ID | Check | Severity |
|---|---|---|
| A1 | Key pages open with a direct answer / definition in the first 40-60 words | high |
| A2 | Question-phrased H2/H3s where the material is question-shaped (PAA, autocomplete, sales calls) | medium |
| A3 | Lists, numbered steps and comparison tables where the query implies them | medium |
| A4 | FAQ section with real questions on money pages | low |
| A5 | Schema present, valid and matching content (see technical-seo.md S1-S4) | medium |
| A6 | Pricing, specs and key facts as visible text, not only in images, PDFs or JS | high |
| A7 | **Fan-out coverage.** For each money page, list 8-12 sub-questions a buyer asks (price, comparison, risk, timing, what happens next, "can I / will it / does it") and mark each answered or missing. Missing ones are citation gaps | medium |

## 3. GEO: block-level citability

What makes a passage quotable by ChatGPT, Claude, Gemini or Perplexity:
- **Self-contained.** The subject is named, numbers carry units and an as-of date, and the method or source is stated. The unit of citability is subject + number + date + source.
- **One topic per page,** the same entity name throughout (no confusing synonyms), a topic statement in the intro, and a title that matches the content.
- **Evidence density.** Sourced statistics, named expert quotes, outbound citations to primary sources. Source tiers:
  - T1: official docs, .gov/.edu, standards, primary data.
  - T2: named studies with methodology.
  - T3: reputable reporting that links upstream.
  - Reject SEO blogs and affiliate roundups as evidence.
  - Several pages repeating one study count as **one** source.
- **Confident, specific phrasing.** No hedge stacks ("arguably", "some say") and no marketing adjectives ("seamless", "world-class").
- **Proprietary data** beats rewritten averages. Give original ideas a brand name ("the Acme X framework") so they stay attributed.
- **Honest freshness.** A visible `dateModified` that changes only when the content does. Changing only the date is not a refresh.
- **Decision pages** (vs / alternatives / best-for):
  - A BLUF verdict in the first 100 words that names the brand.
  - A segmented verdict ("choose A if…, choose B if…"), with at least one segment honestly pointing to a competitor.
  - Losses written as plainly as wins.
- **Page types that tend to get cited:**
  - ICP-specific alternatives ("X alternatives for graphic designers") and three-way comparisons.
  - Glossaries, stats pages built from your own data, and honest help-center pages under `/help` (not a subdomain).

**Research basis.** GEO (Aggarwal et al., KDD 2024, arXiv 2311.09735) found the largest visibility gains from adding citations, quotations and statistics: roughly +30-40% relative on its benchmark. Fluency and readability helped moderately; keyword stuffing hurt.
- Secondary sources quote conflicting per-method figures, so cite the paper, not a precise ladder.
- Gains were largest for lower-ranked sources; citing sources slightly hurt top-ranked ones.
- **Do not ship an LLM-judged "citation probability" or a 0-100 citation-readiness score.** A pre-registered test of such a judge scored AUC 0.56, a coin flip.
- Any other numeric AI-citation benchmark needs a source block (URL, publisher, method, sample, engine, date) or is labelled directional.

| ID | Check | Severity |
|---|---|---|
| G6 | Sections are self-contained (no pronoun openers, subject named, one topic per page) | medium |
| G7 | Statistics with source + date on informational pages | medium |
| G8 | Outbound citations to primary/authoritative sources (T1-T2) | low |
| G9 | Original data / first-hand evidence on at least one key page | medium |
| G10 | Honest, visible dates; volatile topics refreshed first | medium |

## 4. Entity and brand corroboration (GEO pillar)

AI engines recommend what independent sources agree on.

**Six entity layers, each scored 0-10** (0 absent, 5 incomplete, 10 corroborated; mark estimates "(est.)"):
1. **Consistency**, a precondition: the same name, one-liner, founder, founding year, category, URL and NAP on the site, schema, LinkedIn, Crunchbase, GBP, Bing Places, Apple Business Connect, G2/Capterra, GitHub, Product Hunt and directories. A missing "Ltd" counts as a mismatch. An old and a new name both live online counts as a FAIL. **A FAIL here caps every other layer.**
2. **Entity home:** ONE page holding name, what it is, what it does, founding date, founder and location. A plain `/about` or `/facts` page with exact prices and specs works well.
3. **Schema:** Organization with `@id`, `sameAs` (only profiles that really are the entity, never padded), `knowsAbout`, `areaServed`, `founder`, `foundingDate`.
4. **Knowledge Graph presence:** verify, never assume. Create a Wikidata item before attempting Wikipedia, and only when independent references exist; an item sourced only to the brand's own site can be deleted.
5. **Disambiguation:** the name co-occurs with its topic and related entities; use `disambiguatingDescription` if the name collides.
6. **Corroboration:** reviews (Google, G2, Capterra, Trustpilot), Reddit and forum mentions, "best X" roundups, press, YouTube, Wikipedia.

**Positioning line:** hyper-specific claim → proof → proof → proof, not a job title. Use it word for word on the site, social bios, review profiles, directories and podcast bios.

**Off-site description test:** search `"Brand" -site:domain`, quote what the web says the business does, and compare it with the homepage.

Off-site matrix columns: `platform | url | links_to_site | name_match | facts_match | notes`.

**Review sentiment as an AI input:**
- Write the 2-3 sentence description an AI would plausibly produce from the reviews. Label it a **simulation**.
- Compare it with the positioning: aligned, partial, or a different story.
- Unanswered recent negatives come first.

| ID | Check | Severity |
|---|---|---|
| G11 | Organization schema with `sameAs` + consistent entity facts across profiles | medium |
| G12 | Brand present on third-party review, list and forum sources for the category | high |
| G13 | No factual contradictions about the brand across sources (off-site description test) | high |
| G14 | A single entity home page | medium |
| G15 | Wikidata item / Knowledge Panel verified (not assumed) | low |

## 5. Measuring AI visibility and AI traffic

The full method is in `measure.md` §4: prompt library, rounds, scoring, Bing AI Performance and experiments. The rules that apply everywhere:
- **Never invent AI visibility.** Run real prompts, signed out or in a temporary chat, or ask the user to paste answers. Without either, label the GEO pillar "readiness only".
- **Never put the brand name in category prompts.** Keep Brand and Category prompts separate.
- **Report counts with n** ("cited 9 of 42"); failed runs never count in the denominator.
- **Report AI Mode separately from AI Overviews.**

**Attribution:**
- **GA4:** use the built-in AI Assistant channel if the property has one. Otherwise create a custom channel above Referral, Source matches regex `chatgpt\.com|perplexity|gemini\.google\.com|copilot\.microsoft\.com|claude\.ai|deepseek\.com`. Every AI traffic number is a **floor**: Copilot often lands in Direct, AI Overviews / AI Mode clicks sit in Organic, and app links arrive with no referrer.
- **Search Console:** AIO/AI Mode clicks and impressions are already inside the Performance totals; never add them twice. The separate generative-AI report shows impressions only, with no queries, clicks or API.
- **Self-reported:** add a "How did you hear about us?" field with the options "AI assistant (ChatGPT, Perplexity, Claude…)" and "AI search (Google AI Overviews)".
- **Hallucinated URLs:** every month, 301 any 404 URL that gets AI-referrer visits to the closest real page.
