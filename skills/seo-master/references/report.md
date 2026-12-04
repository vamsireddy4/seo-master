# Phase 4: Scoring, the Deliverable Report and the PDF

## 1. Scoring (SEO / AEO / GEO + composite, 0.0-10.0)

1. Write every check you ran to `.audit/checks.csv` with the columns:
   `check_id,pillar,category,check_name,severity,status,confidence,data_source,scope,affected_count,evidence,fix_effort,fix_impact`
   - `pillar`: `SEO` | `AEO` | `GEO` — routes the check into its sub-score.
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
- `not_measured` rows are dropped from numerator and denominator — never scored as 0. Coverage % and verified % print with every pillar.
- Check score: pass 1.0, warn 0.5, fail 0.0. Severity weights: critical 3, high 2, medium 1, low 0.5.
- A `critical` + `fail` caps **its own pillar** at 4.0. Only a sitewide SEO critical fail (noindex, 5xx) also caps the composite — a GEO-only WAF block never drags down Google SEO.
- **A Quality Rater "Lowest" trigger** (`page-quality.md` §1) is logged as a failed critical check in the matching pillar. A "Low" trigger is a high-severity fail.
- Label the result "provisional" when fewer than 3 pages were read, and "uncalibrated" when relevance was judged without seeing the SERP.

Bands: 9-10 exemplary, 7-8.9 strong, 5-6.9 average, 3-4.9 weak, 0-2.9 critical.

## 2. Prioritising findings

For every finding: **Priority = Impact + Confidence − Effort − Risk**, each scored 1-5.
- **Impact:** traffic, citations or revenue at stake. Money pages and template-wide issues score higher.
- **Confidence:** Verified 5, Likely 3, Estimated 1.
- **Effort:** dev or content time, labelled minutes / hours / dev ticket.
- **Risk:** the chance the change breaks something.

Break ties in this order: crawl/index blockers (BLOCKER) → equity leaks → template-level fixes (one fix, many pages) → page-level fixes.

**Destructive advice** (delete, merge, redirect, noindex, cross-URL canonical) needs that page's traffic, links, conversions or citations shown in the same row. Without that evidence, recommend the check, not the change.

## 3. Evidence labels (use on every number)

- **Verified:** observed in a fetch, export or tool output you ran or received this session. Say which. Something a fetch tool only *summarised* stays Estimated until seen in raw HTML.
- **Estimated:** reasoned from partial evidence. Say from what.
- **Not measured:** no data. Name the tool or export that would answer it.

Fact-check statuses for claims inside content (`content.md` §6): VERIFIED / PARAPHRASE / WEAK / NOT FOUND / UNVERIFIED / REJECTED SOURCE.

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

## 5. 30-45-60-90 Day Roadmap
| Window | Task (specific URL + change) | Pillar | Owner | Effort | Success metric + check date |
- Days 1-30: blockers, crawl/index, AI-bot access, titles/answers on money pages, entity schema, baseline measurement.
- Days 31-45: missing pages from the gap analysis (comparisons, alternatives, pricing, question clusters), internal-linking first pass.
- Days 46-60: one original data asset, review/profile corroboration, refresh one decayed cluster.
- Days 61-90: digital PR and roundup outreach for the link/citation gap, refresh remaining decayed pages, re-run the AI prompt set and this audit, re-prioritise.
Rank tasks by traffic + AI-citation ROI. "Improve AEO" or "build links" on its own is not a task:
every task names a URL, the change, a metric, a direction and a check-by date.

## What's working
[things to keep so nobody breaks them]

## What this audit did not check
[one line each: SKIPPED: [item] — needs [export, login or tool]]

## Next check
[date, what to re-run]
```

## 5. Deliver the PDF (always, after the Markdown)

1. Save the report as `seo-reports/<domain>-<YYYY-MM-DD>.md` in the working folder. Never overwrite an earlier report; dated files make re-rating possible.
2. Run `python3 scripts/report_pdf.py seo-reports/<domain>-<YYYY-MM-DD>.md`. It writes the `.pdf` next to the Markdown.
   - It uses headless Chrome, Chromium or Edge when installed (styled tables), otherwise a plain-text PDF built with the Python standard library.
   - **Every page carries the `@vamsireddy4` watermark centered at the bottom in 1px text.**
3. Give the user the printed `file://` link as a clickable Markdown link, e.g. `[Download the PDF report](file:///…/seo-reports/example.com-2026-12-02.pdf)`. If the user is on another machine (a web or cloud agent), attach or upload the PDF through whatever file tool the platform offers.
4. If no shell is available, give the Markdown report and tell the user to run `report_pdf.py` locally or print the page to PDF.

## 6. Other report formats

- **Re-rate** (after the user made changes): per item, old → new, what changed, VERDICT, STILL OPEN. Re-run only the checks that were worked on, and say plainly when nothing moved.
- **Module outputs** (keywords, content, GSC analysis, internal links): each ends with `DO THIS WEEK` (1-3 actions), `NEXT CHECK` (date + what to re-export) and `WHAT THIS DID NOT CHECK`.
- **Monthly report:** baseline vs now, trend, what was done (live URLs), what moved, what dropped (honestly), next month's plan. KPI order: organic conversions → GSC clicks/impressions → positions → indexed pages → AI citation share → links and mentions. In months 1-3, impressions rise before clicks.
- **Board slide:** four gauges (Eligible, Chosen, Arriving, Paying off). See `measure.md` §5.

**Check-in calendar:**

| Change | Re-check |
|---|---|
| Title / meta | After recrawl, then 28 days |
| Internal links | +14 and +28 days |
| Cannibalisation fix | 4-8 weeks |
| Canonical fix | 14 days |
| Migration | Launch, +7, +14, +28 days |
| Core update | At least 1 week after rollout completes |
| AI prompt round | Monthly; facts fixes after 2-4 weeks |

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
| AI prompt tracking | Monthly rounds running |
