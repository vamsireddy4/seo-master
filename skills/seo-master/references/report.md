# Phase 4: Scoring and the Deliverable Report

## 1. Scoring (0.0-10.0)

1. Write every check you ran to `checks.csv` with columns `pillar,check,severity,status,evidence`:
   - `pillar`: technical | onpage | authority | aeo | geo
   - `severity`: from the check tables (critical 4, high 3, medium 2, low 1 weight)
   - `status`: pass | partial | fail | **na** (not measured)
2. Run `python3 scripts/score.py checks.csv`. It prints the scorecard table.

Pillar mapping of the check IDs: Technical = T1-T20; On-Page & Content = O1-O10, C1-C7; Authority = B1-B8; AEO = A1-A6, S1-S4; GEO = G1-G13.

| Pillar | Weight | Why |
|---|---|---|
| Technical SEO | 25% | Crawl → index → rank: nothing else counts if this fails |
| On-Page & Content | 25% | Intent match and information gain decide rankings and citations |
| Backlinks & Authority | 20% | Off-site corroboration drives both rankings and AI recommendations |
| AEO Readiness | 15% | Answer extraction for snippets, PAA, voice and AI answers |
| GEO Citability | 15% | AI crawler access, quotable passages, entity consistency |

Rules built into the scorer:
- `na` checks are excluded and the pillar is re-weighted. Never score "not measured" as a fail.
- A pillar with under 50% of its checklist weight measured is **provisional**.
- **Any failed critical check caps the composite at 4.0** (an unindexable site is not a 7).
- Coverage % and confidence (high ≥ 80%, medium ≥ 50%, low) print with the composite.

Bands: 9-10 exemplary, 7-8.9 strong, 5-6.9 average, 3-4.9 weak, 0-2.9 critical.

The scorer also gives the report's five named pillars: SEO = On-Page & Content, Technical Health = Technical SEO, Authority = Backlinks & Authority, AEO, GEO.

## 2. Prioritising findings

For every finding: **Priority = Impact + Confidence − Effort − Risk** (each 1-5).
- Impact: traffic/citation/revenue at stake (money pages, template-wide issues score higher).
- Confidence: Verified 5, Likely 3, Estimated 1.
- Effort: dev/content time. Risk: chance the change breaks something.

Ties: crawl/index blockers first, then template-level fixes (one fix, many pages), then page-level.

## 3. Evidence labels (use on every number)

- **Verified**: observed in a fetch, export or tool output you ran or received this session (say which).
- **Estimated**: reasoned from partial evidence (say from what).
- **Not measured**: no data; name the tool/export that would answer it.

Never invent traffic, search volume, backlink counts, DR, rankings, AI citation rates or CWV numbers.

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
Only critical/high items: indexation traps, blocked search or AI search bots, WAF challenges,
JS-only content, broken/invalid schema, poor field CWV. If none: say "No critical blockers found" and list what was checked.

## 3. Competitor Benchmark & Lagging Matrix
[matrix from competitors-authority.md §4, with sources per cell]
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

## 5. 30-60-90 Day Roadmap
| Window | Task (specific URL + change) | Pillar | Owner | Effort | Success metric + check date |
- Days 1-30: blockers, crawl/index, AI-bot access, titles/answers on money pages, entity schema, baseline measurement.
- Days 31-60: missing pages from the gap analysis (comparisons, alternatives, pricing, question clusters), original data asset, internal linking, review/profile corroboration.
- Days 61-90: digital PR and roundup outreach for the link/citation gap, refresh decayed pages, re-run AI prompt set and this audit, re-prioritise.
Ranked by traffic + AI-citation ROI. "Improve AEO" or "build links" alone is not a task.

## What this audit did not check
[each unmeasured item + the export, login or tool that would answer it (GSC, Bing WMT, backlink tool, CrUX, AI prompt runs)]

## Next check
[date, what to re-run]
```

## 5. Copy-ready fix kit (optional, when the user wants files)

Write next to the report: `robots.txt` (proposed), `schema-org.jsonld`, `schema-<page>.jsonld`, `titles-meta.csv` (url, current title, proposed title, current description, proposed description, reason), `answer-rewrites.md`, `TO-CONFIRM.md` (facts that need the owner before going live).
