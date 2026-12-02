<p align="center">
  <img src="assets/banner.png" alt="SEO Master: one Agent Skill that audits a website for SEO, AEO and GEO. Example scripts-only scorecard: 8.9 out of 10." width="100%">
</p>

<p align="center">
  <b>Audit any website for Google rankings, direct answers and AI citations, from inside your AI agent.</b><br>
  Works in Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, Windsurf and 40+ more.
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#demo">Demo</a> ·
  <a href="#what-you-get">What you get</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#scripts">Scripts</a>
</p>

---

## Install

```bash
npx skills add vamsireddy4/seo-master
```

Then ask your agent:

```
Audit https://example.com for SEO, AEO and GEO. Competitors: a.com, b.com
```

## Demo

### In Claude Code: `/seo-master https://tooldirectoryai.com/`

<p align="center">
  <img src="assets/agent-demo.gif" alt="Screen recording of Claude Code running /seo-master on tooldirectoryai.com: it re-runs the crawl and blocker checks, confirms every blocker with a second fetch, finds no critical blockers, keeps the score at 7.4/10 and lists three quick wins." width="100%">
</p>

An unedited screen recording of a real session. [Watch the MP4](assets/agent-demo.mp4).

The agent re-runs the crawl and blocker checks and confirms each one with a second fetch as Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot and PerplexityBot. It finds no critical blockers and keeps the full-audit score at **7.4/10**. It then lists three quick wins:
1. Start every tool page with an "X is a ... made by ..." sentence. That is one template change covering 1,410 pages.
2. Change `dateModified` and `lastmod` only when a page's content actually changes.
3. Make the tool and category counts match on the homepage, in llms.txt and in the sitemap.

### The scripts on their own

<p align="center">
  <img src="assets/demo.gif" alt="Terminal demo: installing seo-master, then auditing tooldirectoryai.com. AI bots are allowed, the page is indexable, 5 of 114 sections are answer-first, and the scripts-only composite score is 8.9." width="100%">
</p>

The same site, checked with just the bundled scripts. [Watch the MP4](assets/demo.mp4).

The scripts score it **8.9** because they cover fewer checks than the full agent audit, which adds competitors, content and entity review. The weakest pillar is **AEO (5.6/10)**: only 5 of 114 sections open with a direct 40-60 word answer.

## What you get

| # | Section | What's in it |
|---|---|---|
| 1 | **Executive scorecard** | Weighted 0-10 score across Technical, On-Page/Content, Authority, AEO and GEO, with coverage % and confidence |
| 2 | **Critical blockers** | Indexation traps, blocked AI search crawlers, CDN bot walls, JS-only content, broken schema, failing Core Web Vitals |
| 3 | **Competitor matrix** | 3-5 competitors compared on keywords, links, content depth, AEO and GEO, with the lagging gaps ranked by effort × impact |
| 4 | **Copy-ready fixes** | Rewritten titles and H1s, answer-first paragraphs, valid JSON-LD, internal-link targets |
| 5 | **30-60-90 roadmap** | Specific URL + change + metric for each task, ranked by traffic and AI-citation return |
| 6 | **PDF download** | The finished report as a styled PDF, with a clickable download link at the end of the reply. Every page has an `@vamsireddy4` watermark in 1px text at the bottom |

**It never makes up numbers.** Every number is labelled Verified, Estimated or Not measured. Checks it can't run are left out of the score and are never counted as fails. Any critical blocker caps the overall score at 4.0, because a site Google can't index isn't a 7.

## How it works

<p align="center">
  <img src="assets/how-it-works.png" alt="Four phases: 1 Crawl and audit, 2 AEO and GEO, 3 Competitors, 4 Score and deliver" width="100%">
</p>

The skill checks each AI crawler only for what it controls:
- ChatGPT search citations are controlled by `OAI-SearchBot`, not `GPTBot`.
- AI Overviews follow `Googlebot`, not `Google-Extended`.
- Blocking training crawlers is your business decision, so it is never flagged as an error.

## Beyond the audit

Version 2 merges about 90 more SEO, AEO and GEO skills into this one. The skill works out what you're asking for and loads only the files that task needs.

| Ask for | You get |
|---|---|
| Keywords, topical map, new-site plan | Validated keywords (traffic potential, business potential, difficulty, an AI-answer discount), intent tags, SERP-overlap clusters, a hub-and-spoke map and a publishing plan |
| Write or fact-check a page | A brief, draft rules, an information-gain grade, recipes for listicles, comparisons and calculators, a check of whether the page serves your ideal customer, and a claim-by-claim fact-check |
| A pasted Search Console export | Striking-distance lift, rank and decay classes, cannibalisation types, and core-update winners and losers, using `gsc_tools.py` |
| AI visibility tracking | A frozen prompt library, scoring rounds, citation share with n, Bing AI Performance buckets, test-vs-control experiments and a four-gauge board slide |
| "Grade this page like Google" | A Quality Rater "OUR" scorecard with Low/Lowest triggers, and Google's 32-question helpful-content grade |
| B2B, SaaS, ecommerce, local or restaurant | Checks specific to that type of site, plus Merchant Center feed rules, AI shopping-agent readiness, Google Business Profile and review handling |
| Migration, crawl export, server logs, site code | A redirect plan with check-ins, crawl issues grouped by severity, a verdict for each bot from the logs, and proposed code fixes shown as diffs for your approval |

## Install anywhere

<p align="center">
  <img src="assets/agents.png" alt="Supported agents: Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, Windsurf, OpenCode, Goose, Roo, Kilo, and chat apps via upload" width="100%">
</p>

| Where | How |
|---|---|
| **Any agent** | `npx skills add vamsireddy4/seo-master`. Add `-g` for all projects, `-a '*'` for every detected agent, `-y` to skip prompts |
| **Claude Code plugin** | `/plugin marketplace add vamsireddy4/seo-master` then `/plugin install seo-master@seo-master` |
| **Gemini CLI** | `gemini extensions install https://github.com/vamsireddy4/seo-master` |
| **Manual** | Copy `skills/seo-master/` into `~/.claude/skills/`, `.cursor/skills/`, `~/.codex/skills/` or `.agents/skills/` |
| **ChatGPT, Gemini web, claude.ai Projects** | Upload `skills/seo-master/SKILL.md` and the files in `references/` as project knowledge, then say "Audit https://example.com". The model runs the same checks by hand |

## Scripts

All scripts are Python 3 standard library only, so there's nothing to install. Each has a `--selftest` flag.

| Script | What it checks |
|---|---|
| `site_audit.py` | Host and redirects, soft 404s, sitemap, canonicals, raw-HTML content, duplicate titles, JSON-LD, AI bots, llms.txt |
| `check_indexable.py` | noindex in meta tags and `X-Robots-Tag` headers; robots.txt rules for Googlebot, Bingbot and AI search bots |
| `ai_crawl_check.py` | Which AI search and training bots are blocked, and how many words exist without JavaScript |
| `onpage_check.py` | Title, meta, headings, links, alt text, canonical and schema for one page |
| `citability_check.py` | Per-section answer-first length, question headings, 130-170 word blocks, statistics and source links (warnings only) |
| `quotable_check.py` | Pronoun openers and vague words; non-question headings are only a note |
| `draft_check.py` | Pre-publish check of a draft: direct answer up top and keyword placement |
| `entity_schema.py` | Builds Organization + WebSite JSON-LD with `sameAs` |
| `keyword_score.py`, `pick_keywords.py` | Keyword scoring, and winnable long-tail keywords from an Ahrefs export |
| `gsc_tools.py` | Search Console striking distance, rank and decay comparison, cannibalisation |
| `aeo_gaps.py` | AI share of voice per engine and gap prompts, from real AI answers |
| `sov_experiment.py` | Test-vs-control lift with a permutation p-value |
| `score.py` | The weighted 0-10 executive scorecard |
| `report_pdf.py` | Markdown report → PDF with the `@vamsireddy4` 1px footer watermark; prints a clickable download link. Uses Chrome, Chromium or Edge if installed, otherwise a plain-text PDF |

```bash
cd skills/seo-master/scripts
for f in *.py; do python3 $f --selftest; done
```

## Repository layout

```
skills/seo-master/
  SKILL.md                     router, audit phases, guardrails, report order
  references/
    technical-seo.md           crawl, index, Core Web Vitals, on-page, E-E-A-T, schema, internal links
    ai-search.md               AI crawlers, Cloudflare, llms.txt, AEO, GEO citability, entity, attribution
    competitors-authority.md   backlinks, reputation, competitor gaps, prospecting, outreach, digital PR
    report.md                  scoring, prioritising, report template, PDF delivery, KPIs
    keywords.md                research, validation, intent, clustering, topical maps, new-site plan
    content.md                 briefs, drafts, information gain, page recipes, ICP fit, fact-checking
    measure.md                 Search Console analyses, Google data, AI visibility rounds, board slide
    verticals.md               B2B, SaaS, ecommerce + Merchant Center, local + reviews, restaurant
    page-quality.md            Quality Rater OUR, helpful-content 32, website score
    migrations-logs.md         migrations, crawl exports, server logs, repo audits
  scripts/                     15 stdlib Python scripts, each with --selftest
AGENTS.md                      pointer for agents that read AGENTS.md
.claude-plugin/                Claude Code plugin + marketplace
gemini-extension.json          Gemini CLI extension
```

## Sources

The skill combines about 90 SEO, AEO and GEO skills (audits, schema, content, Search Console, AI visibility, local, reviews and PR) with the methods of 11 open-source SEO projects:
- AgriciDaniel/claude-seo
- leopard627/fire-your-seo-agency
- indranilbanerjee/digital-marketing-pro
- SNLabat/SEO-GEO-AEO-Skill
- beyondtahir/beyondseo
- mverab/eGEOagents
- coreyhaines31/marketingskills
- firecrawl/firecrawl-workflows
- iannuttall/seo
- addyosmani/web-quality-skills
- resciencelab/opc-skills

Where these sources disagree, the skill follows Google Search Central, the crawler docs from each AI company, RFC 9309 and web.dev. For example:
- INP replaces FID.
- FAQ and HowTo rich results are never promised.
- llms.txt is reported but never scored.

## License

MIT © vamsireddy4
