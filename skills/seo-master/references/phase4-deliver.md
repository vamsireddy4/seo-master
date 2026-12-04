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
