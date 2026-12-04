# Phase 2: 12-Step Audit Checklist (`checks.csv` Mapping)

Log one row per `check_id` in `.audit/checks.csv`.
Statuses: `pass` | `warn` | `fail` | `not_measured`.

## Pillar 1: SEO (Traditional Search)

### Step 1 — Crawl & Indexability (`category: crawl`)
* `SEO-01` | `critical` | **Indexability & Canonicals:** Check accidental `noindex`, `robots.txt` disallows on key paths, and broken/non-self-referencing canonicals. Confirm blockers twice.
* `SEO-02` | `high` | **HTTP Status & Redirects:** Check 5xx/4xx errors, redirect chains (>1 hop), and sitemap.xml validity.
* `SEO-03` | `high` | **Raw HTML vs. Rendered DOM:** Verify core copy, headings, links, and JSON-LD exist in initial HTML or render cleanly.

### Step 2 — Site Architecture & Internal Linking (`category: arch`)
* `SEO-04` | `high` | **Click Depth & Orphans:** Flag priority pages >3 clicks from home or with 0 internal inbound links.
* `SEO-05` | `medium` | **Anchor Text & Topic Clusters:** Check descriptive internal anchors and hub-and-spoke coverage.

### Step 3 — Core Web Vitals (`category: cwv`)
* `SEO-06` | `medium` | **LCP / INP / CLS:** Pull from PSI API (CrUX field data preferred, lab fallback). Mark `not_measured` if API unavailable.

### Step 4 — On-Page Optimization (`category: onpage`)
* `SEO-07` | `high` | **Titles, Meta Descriptions & H1s:** Check uniqueness, length, primary keyword alignment, and single H1 per page.
* `SEO-08` | `medium` | **Search Intent Alignment:** Verify page format matches SERP intent (informational vs. commercial vs. transactional).

### Step 5 — Content Depth & E-E-A-T (`category: eeat`)
* `SEO-09` | `high` | **E-E-A-T Signals:** Author bios with credentials, About/Contact pages, editorial dates, and cited primary sources.
* `SEO-10` | `medium` | **Thin / Duplicate Content:** Flag near-duplicate pages or thin pages (<300 words on editorial/pillar URLs).

### Step 6 — Core Schema (`category: schema`)
* `SEO-11` | `medium` | **Valid JSON-LD:** Check `Organization`, `WebSite`, `BreadcrumbList`, and page-type schema (`Article`, `Product`, `SoftwareApplication`) with zero syntax errors.

---

## Pillar 2: AEO (Answer Extractability)

### Step 7 — Extractability & Answer Formatting (`category: extract`)
* `AEO-01` | `high` | **Direct-Answer Lead Blocks:** Check for concise 40–60 word direct answers immediately under question-based H2/H3s.
* `AEO-02` | `medium` | **Structured Comparisons & Lists:** Verify clean HTML `<table>` for comparisons and `<ol>`/`<ul>` for steps/features.
* `AEO-03` | `medium` | **FAQ / HowTo / QAPage Schema (`category: schema`):** Validate answer-engine schema matching visible page copy.
* `AEO-04` | `low` | **Boilerplate Ratio (`category: cwv`):** Ensure main content is easily separable from nav/footer/popups.

---

## Pillar 3: GEO (AI Citation & Entity Authority)

### Step 8 — AI Bot Access & WAF Probe (`category: bots`)
* `GEO-01` | `critical` | **Retrieval Bot Access (robots.txt + HTTP/WAF):** Test `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, and `Claude-SearchBot`. Flag HTTP `403`/JS challenges even if `robots.txt` allows. Confirm twice.
* `GEO-02` | `low` | **Training Bot Policy:** Document `GPTBot` / `Google-Extended` status as informational (`pass` or `warn`, never `critical`).

### Step 9 — Entity Graph & Information Gain (`category: entity`)
* `GEO-03` | `high` | **Entity `sameAs` Graph:** Verify `Organization`/`Person`/`Product` schema links to Wikidata, LinkedIn, GitHub, Crunchbase, or G2.
* `GEO-04` | `high` | **Information Gain:** Check for original stats, benchmarks, named frameworks, or dated primary data that LLMs can uniquely cite.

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
