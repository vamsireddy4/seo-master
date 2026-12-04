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
