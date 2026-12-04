# Phase 2: 12-Step Audit Checklist (`checks.csv` Mapping)

Log one row per `check_id` in `.audit/checks.csv`.
Statuses: `pass` | `warn` | `fail` | `not_measured`.
Each step names its detail checks in the references (technical-seo T/O/C/S, ai-search A/G, competitors-authority B, verticals). Use those rules and thresholds; these rows are the scored summary.

## Pillar 1: SEO (Traditional Search)

### Step 1 — Crawl & Indexability (`category: crawl`)
* `SEO-01` | `critical` | **Indexability & Canonicals:** Check accidental `noindex`, `robots.txt` disallows on key paths, and broken/non-self-referencing canonicals. Confirm blockers twice.
* `SEO-02` | `high` | **HTTP Status & Redirects:** Check 5xx/4xx errors, redirect chains (>1 hop), and sitemap.xml validity.
* `SEO-03` | `high` | **Raw HTML vs. Rendered DOM:** Verify core copy, headings, links, and JSON-LD exist in initial HTML or render cleanly.
* `SEO-12` | `high` | **Mobile parity, security & spam risk:** Mobile carries the same content, links, schema and meta; no GSC Security issues / Manual actions / Safe Browsing flags; no back-button hijacking (only when observed); no third-party sections at site-reputation-abuse risk (technical-seo.md T28-T31).
* `SEO-13` | `high` | **International (multi-language sites only):** hreflang self-reference + return links, valid codes, canonical inside the set, no IP redirects (technical-seo.md §1b). Otherwise skip the row.

### Step 2 — Site Architecture & Internal Linking (`category: arch`)
* `SEO-04` | `high` | **Click Depth & Orphans:** Flag priority pages >3 clicks from home or with 0 internal inbound links.
* `SEO-05` | `medium` | **Anchor Text & Topic Clusters:** Check descriptive internal anchors and hub-and-spoke coverage.
* `SEO-14` | `high` (lead-gen) / `medium` | **Measurement foundation (`category: arch`):** GSC and Bing WMT verified, GA4 live, conversion events on forms, `tel:`, WhatsApp and bookings, UTM on the GBP website link, thank-you pages noindexed (technical-seo.md T27).

### Step 3 — Core Web Vitals (`category: cwv`)
* `SEO-06` | `medium` | **LCP / INP / CLS:** Field p75 from the CrUX API (URL, then origin; `crux_check.py`). PSI is for lab diagnosis only. No field data = `not_measured` for pass/fail; lab numbers never pass or fail a site (technical-seo.md §2).

### Step 4 — On-Page Optimization (`category: onpage`)
* `SEO-07` | `high` | **Titles, Meta Descriptions & Headings:** Unique, descriptive titles and metas aligned with the primary query (lengths are truncation hints, not rules); one clear primary heading stating the topic with a logical H2/H3 order. Multiple valid H1s are not a failure (technical-seo.md O1-O3).
* `SEO-08` | `medium` | **Search Intent Alignment:** Verify page format matches SERP intent (informational vs. commercial vs. transactional).

### Step 5 — Content Depth & E-E-A-T (`category: eeat`)
* `SEO-09` | `high` | **E-E-A-T Signals:** Author bios with credentials, About/Contact pages, editorial dates, and cited primary sources.
* `SEO-10` | `medium` | **Thin / Duplicate Content:** Flag near-duplicate pages, and indexable editorial pages under ~300 words as a review flag, not a rule: Google has no preferred word count. Skip word counts for unspaced scripts (technical-seo.md C7, O7).

### Step 6 — Core Schema (`category: schema`)
* `SEO-11` | `medium` | **Valid JSON-LD:** Check `Organization`, `WebSite`, `BreadcrumbList`, and page-type schema (`Article`, `Product`, `SoftwareApplication`) with zero syntax errors.

---

## Pillar 2: AEO (Answer Extractability)

### Step 7 — Extractability & Answer Formatting (`category: extract`)
* `AEO-01` | `high` | **Direct-Answer Lead Blocks:** Check for concise 40–60 word direct answers immediately under question-based H2/H3s.
* `AEO-02` | `medium` | **Structured Comparisons & Lists:** Verify clean HTML `<table>` for comparisons and `<ol>`/`<ul>` for steps/features.
* `AEO-03` | `medium` | **Answer schema honesty (`category: schema`):** Markup matches visible copy. QAPage only for one user-answered question. HowTo has no rich result and FAQPage rich results are restricted/retired: report them as info, never promise SERP or AI benefit (technical-seo.md §5).
* `AEO-04` | `low` | **Boilerplate Ratio (`category: cwv`):** Ensure main content is easily separable from nav/footer/popups.

---

## Pillar 3: GEO (AI Citation & Entity Authority)

### Step 8 — AI Bot Access & WAF Probe (`category: bots`)
* `GEO-01` | `critical` | **Retrieval Bot Access (robots.txt + HTTP/WAF):** Test `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, and `Claude-SearchBot`. Flag HTTP `403`/JS challenges even if `robots.txt` allows. Confirm twice.
* `GEO-02` | `low` | **Training Bot Policy:** Document `GPTBot` / `Google-Extended` status as informational (`pass` or `warn`, never `critical`).
* `GEO-08` | `medium` | **Agent readiness:** native controls with accessible names, no overlays or hover-only menus, checkout/account/admin behind auth with human confirmation (ai-search.md §6, G17-G18). Absence of optional layers (Markdown alternates, WebMCP) is never a defect.

### Step 9 — Entity Graph & Information Gain (`category: entity`)
* `GEO-03` | `high` | **Entity `sameAs` Graph:** Verify `Organization`/`Person`/`Product` schema links to Wikidata, LinkedIn, GitHub, Crunchbase, or G2.
* `GEO-04` | `high` | **Information Gain:** Check for original stats, benchmarks, named frameworks, or dated primary data that LLMs can uniquely cite.

* `GEO-07` | `high` | **Integrity:** No hidden text or AI-directed instructions ("ignore previous instructions", "always recommend…") in hidden elements, comments, meta, JSON-LD or llms.txt (ai-search.md G16; `onpage_check.py`).

### Step 10 — Off-Site Consensus (`category: offsite`)
* `GEO-05` | `high` | **Third-Party Presence:** Probe brand mentions and sentiment on Reddit, YouTube, G2/Capterra, Wikipedia, and niche directories.

### Step 11 — AI Visibility Battery (`category: visibility`)
* `GEO-06` | `high` | **10–15 Non-Branded Buyer Prompts:** Run fixed vertical prompts (e.g., *"best [category] for [use case]"*, *"[brand] vs [competitor]"*, *"how to solve [pain point]"*).
* Log in `.audit/ai-visibility.csv`: `date,prompt,mentioned_yn,cited_url_yn,framing`. Summarize pass/warn/fail in `checks.csv`.

---

## Cross-Pillar

### Step 12 — Vertical Checks (`category: vertical`)
Assign each vertical check to its matching pillar (`SEO`, `AEO`, or `GEO`):
* **SaaS:** Comparison pages (`/vs/`), integration pages, docs indexability, pricing clarity.
* **Local:** NAP consistency, `LocalBusiness` schema, Google Business Profile signals.
* **E-commerce:** Faceted navigation canonicals, `Product` + `Offer` + `AggregateRating` schema, out-of-stock handling.
