<p align="center">
  <img src="assets/banner.png" alt="SEO Master: one Agent Skill that audits a website for SEO, AEO and GEO." width="100%">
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

### In your agent

The agent crawls the site, confirms every blocker with a second fetch, scores SEO / AEO / GEO separately, benchmarks 5-8 competitors, and delivers a 30-45-60-90 roadmap with copy-ready fixes.

<p align="center">
  <img src="assets/agent-demo.gif" alt="Screen recording of an seo-master audit running inside an AI agent." width="100%">
</p>

An unedited screen recording of a real session. [Watch the MP4](assets/agent-demo.mp4).

### The scripts on their own

Zero installs. Python 3 standard library only.

```
$ python3 scripts/crawl.py https://example.com --sample 10 --out .audit/pages.json
Crawled 10 pages from https://example.com. Saved to .audit/pages.json

$ python3 scripts/score.py .audit/checks.csv --out .audit/scores.json
========================================================
  COMPOSITE SCORE: 6.8/10
========================================================
  SEO  10.0/10  | Coverage: 100.0% | Verified: 100.0%
  AEO  5.0/10   | Coverage: 100.0% | Verified: 100.0%
  GEO  3.3/10   | Coverage: 100.0% | Verified: 100.0%
       ! BLOCKER [GEO-01] (sitewide): AI retrieval bot access
========================================================

$ python3 scripts/verify_fixes.py .audit/fixes.json
PASS GEO-01 (https://example.com/robots.txt)
Summary: 1/1 passed. Saved to .audit/verify_results.json
```

A GEO-only blocker caps GEO, never your Google SEO. Unmeasured checks are excluded, never scored as zero.

## What you get

| # | Section | What's in it |
|---|---|---|
| 1 | **Scorecard** | SEO / AEO / GEO sub-scores + weighted composite 0-10, with coverage % and verified % |
| 2 | **Critical blockers** | Indexation traps, blocked AI crawlers, CDN bot walls, JS-only content, broken schema, failing CWV |
| 3 | **Competitor matrix** | 5-8 competitors with one-line strategy reads, gaps ranked by effort × impact |
| 4 | **Copy-ready fixes** | Rewritten titles and H1s, answer-first paragraphs, valid JSON-LD, internal-link targets |
| 5 | **30-45-60-90 roadmap** | URL + change + metric per task, ranked by traffic and citation return |
| 6 | **Agent handoff** | `fixes.json` with file paths and live checks, so a coding agent can patch and verify |
| 7 | **PDF download** | Styled PDF with a clickable link. Every page carries a `@vamsireddy4` watermark in 1px text |

**It never makes up numbers.** Every number is Verified, Estimated or Not measured. A failed critical check caps its own pillar at 4.0. Only a sitewide SEO blocker (noindex, 5xx) caps the composite.

## How it works

<p align="center">
  <img src="assets/how-it-works.png" alt="Four phases: 1 Crawl and audit, 2 AEO and GEO, 3 Competitors, 4 Score and deliver" width="100%">
</p>

1. **Crawl.** `crawl.py` saves page summaries to `.audit/pages.json`. No shell? The agent fetches the same pages by hand.
2. **Audit.** 12 steps across SEO, AEO and GEO. Each AI crawler is judged only by what it controls: `OAI-SearchBot` for ChatGPT citations, `Googlebot` for AI Overviews. Training blocks are never flagged.
3. **Competitors.** 5-8 rivals, one-line strategy read each, then keyword, backlink and citation gaps.
4. **Deliver.** `score.py` writes `scores.json`. Human report goes to PDF. `fixes.json` goes to your coding agent. `verify_fixes.py` confirms each fix live.

Have the repo locally? The skill maps URLs to source files, so fixes name the exact file to edit. Client or competitor site? Same pipeline, file paths stay `null`.

## Beyond the audit

One skill, many modules. It loads only the files your task needs.

| Ask for | You get |
|---|---|
| Keywords, topical map, new-site plan | Validated keywords, intent tags, SERP-overlap clusters, hub-and-spoke map |
| Write or fact-check a page | Brief, draft rules, information-gain grade, claim-by-claim fact-check |
| A pasted Search Console export | Striking distance, rank and decay classes, cannibalisation, update winners and losers |
| AI visibility tracking | Prompt battery, scoring rounds, citation share, board slide |
| "Grade this page like Google" | Quality Rater scorecard plus the 32-question helpful-content grade |
| B2B, SaaS, ecommerce, local, restaurant | Vertical checks plus Merchant Center, GBP and review handling |
| Migration, crawl export, server logs, site code | Redirect plan, grouped crawl issues, per-bot log verdicts, diffs for approval |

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
| **ChatGPT, Gemini web, claude.ai Projects** | Upload `skills/seo-master/SKILL.md` plus `references/` as project knowledge, then say "Audit https://example.com". Web-only deep mode runs all 12 steps by hand |

## Scripts

All scripts are Python 3 standard library only, so there's nothing to install. Each has a `--selftest` flag.

| Script | What it does |
|---|---|
| `crawl.py` | Disk-first crawl of 10-100 pages into `.audit/pages.json` |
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
| `score.py` | SEO / AEO / GEO + composite scorer with scoped 4.0 caps (`checks.csv --out scores.json`) |
| `verify_fixes.py` | Runs `fixes.json` live checks incl. 5-bot WAF probe, writes `verify_results.json`, exits 1 on fail |
| `report_pdf.py` | Markdown report → PDF with the `@vamsireddy4` 1px footer watermark; prints a clickable download link |

```bash
cd skills/seo-master/scripts
for f in *.py; do python3 $f --selftest; done
```

## Repository layout

```
skills/seo-master/
  SKILL.md                     router, 4-phase pipeline, guardrails, dual deliver
  references/
    phase2-audit.md            12-step SEO / AEO / GEO checklist with checks.csv mapping
    phase3-competitors.md      5-8 selection, strategy read, gap math, matrix
    phase4-deliver.md          human report + fixes.json handoff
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
  scripts/                     17 stdlib Python scripts, each with --selftest
AGENTS.md                      pointer for agents that read AGENTS.md
.claude-plugin/                Claude Code plugin + marketplace
gemini-extension.json          Gemini CLI extension
```

## Sources

The skill combines about 90 SEO, AEO and GEO skills with the methods of 11 open-source SEO projects:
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

Where sources disagree, the skill follows Google Search Central, each AI company's crawler docs, RFC 9309 and web.dev. For example:
- INP replaces FID.
- FAQ and HowTo rich results are never promised.
- llms.txt is reported but never scored.

## License

MIT © vamsireddy4
