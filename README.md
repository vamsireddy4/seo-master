<p align="center">
  <img src="assets/banner.png" alt="SEO Master: get found on Google and cited by AI. One skill audits any website, scores it, and hands you the fixes, keywords, backlinks and a week-by-week plan." width="100%">
</p>

<p align="center">
  <b>Know exactly why your site isn't ranking — or cited by AI — and what to fix first.</b><br>
  One skill for Google, direct answers, and ChatGPT/Claude/Gemini citations. Runs in Claude Code, Cursor, Codex, Gemini CLI, Copilot, Windsurf and 40+ more.
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#demo">Demo</a> ·
  <a href="#what-you-get">What you get</a> ·
  <a href="#scripts">Scripts</a>
</p>

---

## Install — 30 seconds

```bash
npx skills add vamsireddy4/seo-master
```

Then say:

```
Audit https://example.com for SEO, AEO and GEO. Competitors: a.com, b.com
```

That's it. No API keys. No installs. Python 3 standard library only.

## Demo

The agent crawls your site, double-checks every blocker, scores SEO / AEO / GEO separately, studies 5-8 competitors, and hands you a 30-45-60-90 fix plan.

<p align="center">
  <img src="assets/agent-demo.gif" alt="Screen recording of an seo-master audit running inside an AI agent." width="100%">
</p>

**A real result.** This is what the audit found on tooldirectoryai.com:

<p align="center">
  <img src="assets/scorecard.png" alt="Real audit of tooldirectoryai.com: overall 7.1 out of 10, SEO 8.1, AEO 7.2, GEO 5.4. Biggest lever is GEO: almost no third-party mentions. Top 3 fixes listed." width="100%">
</p>

Or run the scripts yourself:

```
$ python3 scripts/crawl.py https://example.com --sample 10
Crawled 10 pages. Saved to .audit/pages.json

$ python3 scripts/score.py .audit/checks.csv
  SEO  10.0/10 | AEO 5.0/10 | GEO 3.3/10 | COMPOSITE 6.8/10
       ! BLOCKER [GEO-01]: AI retrieval bot access

$ python3 scripts/verify_fixes.py .audit/fixes.json
PASS GEO-01 | Summary: 1/1 passed.
```

## What you get

<p align="center">
  <img src="assets/three-scores.png" alt="Three scores, not one: SEO is your shop on the main road, AEO is giving the answer first, GEO is AI recommending you by name. Weights 45, 25 and 30 percent." width="100%">
</p>

1. **Three scores, not one.** SEO, AEO and GEO separately — a GEO bot block never trashes your Google score.
2. **Blockers first.** Indexation traps, WAF walls, JS-only content. Each confirmed twice.
3. **Competitor intel.** 5-8 rivals, one-line strategy read each, gaps ranked by effort × impact.
4. **Fixes your dev can ship.** `fixes.json` names the file, the change, and the live check. `verify_fixes.py` proves it worked.
5. **Keyword plan.** 15-30 keywords, each mapped to one page: optimise an existing URL or create a new one. Demand comes from your Search Console data or a labelled estimate, never a made-up volume.
6. **Backlink & mention plan.** 15-25 real sites to get listed or mentioned on (roundups that name your competitors, review sites, directories, pages AI answers cite), each checked live, with an angle and 5 ready-to-send email drafts.
7. **30-45-60-90 roadmap + a week-by-week checklist.** Every task has a URL, a change, a metric and a check-by date. The Week 1-12 checklist tells the owner exactly what to do, where, and how to know it's done.
8. **PDF report.** Styled, with a download link.

<p align="center">
  <img src="assets/plan.png" alt="Every audit ends with a plan you can follow: a keyword plan of 15-30 keywords each mapped to one page, a backlink plan of 15-25 real sites checked live, and a week 1 to 12 checklist." width="100%">
</p>

**Never fakes numbers.** Every figure is Verified, Estimated or Not measured. Unmeasured work is excluded from the score — never counted as zero.

## How it works

<p align="center">
  <img src="assets/how-it-works.png" alt="From one URL to a plan in 4 phases: crawl, audit 12 steps across SEO AEO and GEO, compete against 5-8 rivals, deliver scores, PDF, keyword and backlink plan, weekly checklist and fixes.json. verify_fixes.py proves each fix is live." width="100%">
</p>

1. **Crawl** — 10 pages (quick) or 50-100 (full) into `.audit/pages.json`.
2. **Audit** — 12 checks across SEO, AEO and GEO. Training bots (`GPTBot`) and citation bots (`OAI-SearchBot`) judged separately.
3. **Compete** — 5-8 rivals mapped, then keyword, backlink and AI-citation gaps.
4. **Ship** — score, PDF for humans, `fixes.json` for agents, live verification.

Local repo? Fixes point at the exact source file. Client site? Same pipeline, paths stay empty. No shell (ChatGPT web, Gemini web)? All 12 steps run by hand, nothing skipped.

## Beyond audits

Keywords and topical maps · page briefs and fact-checks · Search Console decay and cannibalisation · AI visibility tracking · Quality Rater grading · B2B/SaaS/ecommerce/local playbooks · migrations and log analysis · link prospecting and digital PR. Ask, and the skill loads just that module.

## Install anywhere

<p align="center">
  <img src="assets/agents.png" alt="Works in code and in chat: install with npx skills add in Claude Code, Cursor, Codex, Gemini CLI, Copilot and 40 more, or paste the instructions and upload one knowledge file in ChatGPT, Gemini or Claude.ai." width="100%">
</p>

| Where | How |
|---|---|
| Any agent | `npx skills add vamsireddy4/seo-master` (`-g` for all projects) |
| Claude Code | `/plugin marketplace add vamsireddy4/seo-master`, `/plugin install seo-master@seo-master` |
| Gemini CLI | `gemini extensions install https://github.com/vamsireddy4/seo-master` |
| Manual | Copy `skills/seo-master/` into your agent's skills folder |

## Use it in ChatGPT, Gemini and Claude chat

Chat apps can't install a skill folder, so the [`chat/`](chat/) folder has a ready-made bundle: one instructions file, one knowledge file with the whole method, and two offline scripts.

| App | Setup (once) |
|---|---|
| **ChatGPT** (Custom GPT, Plus or higher) | Explore GPTs → Create → Configure. Paste [`chat/INSTRUCTIONS.md`](chat/INSTRUCTIONS.md) into **Instructions**. Upload [`chat/seo-master-knowledge.md`](chat/seo-master-knowledge.md), [`chat/score.py`](chat/score.py) and [`chat/report_pdf.py`](chat/report_pdf.py) as **Knowledge**. Turn on **Web Search** and **Code Interpreter & Data Analysis**. Save. |
| **ChatGPT** (Project) | New project → Instructions: paste `chat/INSTRUCTIONS.md` → Files: add the same 3 files. |
| **Gemini** (Gem) | Gems → New Gem. Paste `chat/INSTRUCTIONS.md` into **Instructions**, add `chat/seo-master-knowledge.md` as **Knowledge**. Save. |
| **Claude.ai** (Project) | New project → Set project instructions: paste `chat/INSTRUCTIONS.md` → Add `chat/seo-master-knowledge.md` to project knowledge. |

Then just type: `Audit https://example.com`. The chat app browses the site, runs all 12 steps, scores SEO / AEO / GEO and writes the full report. ChatGPT also turns it into a PDF with `report_pdf.py`; in other apps you get the same report as clean Markdown tables.

What differs from coding agents: chat apps fetch pages with their browsing tool instead of `crawl.py`, so checks needing raw HTTP headers or a WAF probe are marked `estimated`. The scoring rules, checks and report are the same.

Maintainers: after editing the skill, run `python3 build_chat.py` (and `--check` before pushing) to refresh `chat/`.

## Scripts

23 scripts, zero dependencies, each with `--selftest`. The big four: `crawl.py` (crawl) · `score.py` (score) · `verify_fixes.py` (prove fixes live) · `report_pdf.py` (PDF). Plus audits (`site_audit`, `check_indexable`, `ai_crawl_check`, `onpage_check`), content (`citability_check`, `quotable_check`, `draft_check`, `entity_schema`), research (`keyword_score`, `pick_keywords`, `gsc_tools`, `aeo_gaps`, `sov_experiment`), monitoring (`crux_check`, `drift_check`, `log_bots`, `link_check`), and content safety (`rewrite_fidelity`, `review_proof_sorter`).

```bash
cd skills/seo-master/scripts
for f in *.py; do python3 $f --selftest; done
```

Layout: `SKILL.md` (router) · `references/` (12-step checklist, competitors, delivery + 10 knowledge files) · `scripts/` (23 tools) · `docs/coverage/` (proof ledgers).

Built from 91 SEO/AEO/GEO skills and 11 open-source projects, read rule by rule. [COVERAGE.md](docs/coverage/COVERAGE.md) shows every source rule as IN (with its file and check ID), ADDED, or REJECTED with the reason. Where sources disagree, Google Search Central, vendor crawler docs, RFC 9309 and web.dev win.

## License

MIT © vamsireddy4
