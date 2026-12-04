# Phase 4: Dual Delivery Spec

## Deliverable A: Human Report (Fixed Order -> `report_pdf.py`)
Render sections in this exact sequence:
1. **Scorecard:** Composite + SEO / AEO / GEO scores from `.audit/scores.json` (include Coverage % and Verified %, plus any 4.0 cap callouts).
2. **Critical Blockers:** Every `critical` + `fail` check with double-verified evidence.
3. **Competitor Matrix & §3A Strategy Read:** Benchmark table + 1-sentence reads + gap summary.
4. **Page-Level Fixes:** Specific URLs, current issue, and exact recommended change.
5. **30-45-60-90 Day Roadmap:**
   * **Days 1–30:** Critical blockers, WAF/bot fixes, internal link quick wins.
   * **Days 31–45:** AEO answer blocks, comparison tables, schema deployment.
   * **Days 46–60:** High-intent gap pages, E-E-A-T upgrades, information-gain assets.
   * **Days 61–90:** Off-site consensus (directories, G2, Reddit/YouTube), re-run AI visibility battery.
6. **Quick Wins:** Top 5 `High Impact / Small Effort` items.
7. **Not Checked / Data Limits:** Explicit list of `not_measured` items and why.
8. **Next Check:** Recommended re-audit date and specific KPIs to compare against baseline.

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
