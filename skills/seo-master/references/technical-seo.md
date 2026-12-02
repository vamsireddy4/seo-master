# Pillar 1 + 2: Technical SEO and On-Page / Content

Run checks in this order. A failure higher up makes the checks below it moot (a noindexed page cannot rank, so its title doesn't matter yet).

## 1. Crawl and index (Technical pillar, run first)

| ID | Check | How (no paid tools) | Severity if failed |
|---|---|---|---|
| T1 | Homepage and key pages return 200 | `curl -sI URL` | critical |
| T2 | No `noindex` in meta robots **or** `X-Robots-Tag` header on pages meant to rank | `scripts/check_indexable.py URL...` | critical |
| T3 | robots.txt does not block Googlebot / Bingbot from key paths | `check_indexable.py` | critical |
| T4 | robots.txt status: 4xx = allow-all, **5xx or unreachable = treated as disallow-all** (RFC 9309) | `curl -sI /robots.txt` | critical if 5xx |
| T5 | One canonical host (http→https, www↔apex) with **301/308**, not 302/307 | `site_audit.py` | high |
| T6 | Redirects: at most 1 hop; no chains or loops | `curl -sIL URL \| grep -E "HTTP\|location"` | high |
| T7 | Real 404 for a nonexistent URL (no soft 404 / SPA catch-all 200) | `site_audit.py` | high |
| T8 | XML sitemap exists, is listed in robots.txt, lists only canonical 200 indexable URLs on the same host | `site_audit.py` | high |
| T9 | Sitemap per-file limit 50,000 URLs / 50 MB uncompressed; accurate W3C `<lastmod>`; `priority`/`changefreq` are ignored by Google (info only) | read sitemap | medium |
| T10 | Canonical tag present, absolute, self-referencing on indexable pages; never points to another host or a non-200 | `site_audit.py` | high |
| T11 | Main content, title, canonical, robots meta and JSON-LD are in the **raw server HTML** (not JS-only) | `ai_crawl_check.py` (words in raw HTML) | critical when key pages are empty |
| T12 | HTML under 2 MB (Googlebot reads only the first 2 MB of an HTML file) | `curl -s URL \| wc -c` | medium |
| T13 | HTTPS everywhere, no mixed content | view source | high |
| T14 | Important pages within 3 clicks of the homepage; no orphans (0 internal links in) | crawl sample | medium |
| T15 | CDN/WAF does not 403/429/challenge crawlers (Cloudflare "Just a moment...", Imperva, DDoS-Guard titles) | `curl -A "Googlebot" URL` and with an AI UA | critical |
| T16 | hreflang (if multi-language): self-reference, return links both ways, valid ISO 639-1 + ISO 3166-1 codes (`en-GB`, not `en-UK`), one `x-default` | view source | high |
| T17 | Pagination pages self-canonical (never canonical to page 1); `rel=prev/next` is unused by Google | view source | medium |

JS gotchas: if raw-HTML and rendered canonicals differ, Google may pick either. A raw-HTML `noindex` can stick even if JS removes it. Non-200 pages are not rendered. Next.js can stream the canonical into `<body>` (fix with `htmlLimitedBots`).

Baked-404 trap: on ISR/CDN setups, a temporary fetch failure that returns 404 gets cached; throw instead.

## 2. Performance and UX (Technical pillar)

Core Web Vitals are judged on **field data (CrUX), 75th percentile, 28 days, mobile first**. Lab numbers (Lighthouse, a trace) are diagnostics, not pass/fail.

| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP | ≤ 2.5 s | 2.5-4.0 s | > 4.0 s |
| INP | ≤ 200 ms | 200-500 ms | > 500 ms |
| CLS | ≤ 0.1 | 0.1-0.25 | > 0.25 |

- FID is retired (replaced by INP in March 2024). Never report FID. "CWV 2.0" or "LCP lowered to 2.0 s" are not real.
- TTFB under 800 ms (diagnostic). LCP = TTFB + load delay + load duration + render delay.
- Get real numbers free: `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=URL&strategy=mobile` (API key optional). If CrUX has no field data, say "no field data; lab only".
- Common fixes: `fetchpriority="high"` on the LCP image and never lazy-load it; width/height on images (CLS); WebP/AVIF; defer third-party JS; DOM under ~1,500 elements helps INP.
- Mobile: viewport meta present, no horizontal scroll, tap targets ≥ 24×24 CSS px (WCAG 2.2 AA; 48 px recommended), body text ≥ 16 px.

| ID | Check | Severity |
|---|---|---|
| T18 | LCP / INP / CLS field p75 all "good" | high (critical if all three poor) |
| T19 | Viewport meta, responsive layout | high |
| T20 | Text compression (gzip/brotli), caching headers | low |

## 3. On-page (On-Page & Content pillar)

Use `scripts/onpage_check.py URL "keyword" --base https://site`.

| ID | Check | Severity |
|---|---|---|
| O1 | Unique, descriptive `<title>`; primary term first, brand last. Width ~580 px (≈ 50-60 chars) is a **truncation hint, not a rule** | high if missing/duplicate, low if long |
| O2 | Unique meta description, ~120-160 chars hint; not a restatement of the title; matches intent | medium |
| O3 | One clear primary heading (H1) stating the topic; logical H2/H3 hierarchy, no skipped levels. Multiple valid H1s are not a failure | medium |
| O4 | URL: lowercase, hyphens, short, descriptive, no IDs or session params | low |
| O5 | Images: descriptive alt (decorative = `alt=""`), sized, modern formats | low |
| O6 | Internal links: descriptive anchors (never "click here"); 3-5 contextual links in and out per key page | medium |
| O7 | Duplicate titles / descriptions across templates (fix the template once, report how many pages it touches) | medium |
| O8 | Keyword cannibalization: two pages competing for one intent (compare titles/H1s; with GSC, >1 URL with impressions for a query) | medium |
| O9 | Open Graph + Twitter card set, `og:image` 1200×630 | low |
| O10 | `<html lang>` set | low |

## 4. Content quality and E-E-A-T (On-Page & Content pillar)

| ID | Check | Severity |
|---|---|---|
| C1 | Page type matches the SERP (if the top 10 are product pages, a blog post can't win). SERP consensus > 60% = strong | high |
| C2 | Information gain: own data, first-hand experience, original images, tools, a defensible opinion. Not a rewrite of the top 10 | high |
| C3 | Named author with bio page, credentials and `sameAs` profiles (YMYL: required) | high on YMYL, medium otherwise |
| C4 | Trust pages: About, Contact (real address/phone for local), Privacy, Terms, editorial/review policy | medium |
| C5 | Visible `datePublished` / `dateModified` that are honest | medium |
| C6 | Content decay: key pages not updated in 12+ months, outdated stats or years | medium |
| C7 | Thin pages: main pages with little unique content (word count is a coverage compass, never a ranking rule; homepage ~500, service ~800, blog ~1,500 are floors used only to spot thin pages) | medium |

## 5. Structured data (scored under AEO, checked here)

Validate with `https://search.google.com/test/rich-results?url=` and `https://validator.schema.org/`.

**Warning:** `curl`/web_fetch can strip `<script>`, and plugins (Yoast, RankMath) may inject JSON-LD with JS. Never report "no schema" from a stripped fetch; check the raw HTML with `curl -s URL | grep -c ld+json` or a rendered DOM.

Rules:
1. `@context` is `https://schema.org`; `@type` valid and current; required properties present; absolute URLs; ISO 8601 dates.
2. Markup must match visible content. No self-serving review stars on your own business. No invented prices, ratings or counts: leave the property out and list it as `TO CONFIRM`.
3. One `@graph` per page with stable `@id`s (`https://site/#organization`, `/#website`, `/about/#founder`) referenced across pages.
4. Use the most specific type (`Dentist`, not `LocalBusiness`).

Type status (verify current state at developers.google.com/search/updates before stating):
- **Recommend**: Organization (+ `sameAs`, `logo`, `contactPoint`), WebSite, Article/BlogPosting (author Person with `url`), Product + Offer (+ `MerchantReturnPolicy`, `OfferShippingDetails`), SoftwareApplication, LocalBusiness subtype, BreadcrumbList, VideoObject, Event, JobPosting, ProfilePage, QAPage (real user Q&A).
- **No rich result, don't sell it**: HowTo (removed 2023). FAQPage: rich results limited to gov/health since 2023 and reported retired for all sites 2026-05-07. Keep existing FAQ markup (info only), never promise SERP or AI benefit from it.
- **Retired 2025**: ClaimReview rich result, EstimatedSalary, LearningVideo, VehicleListing, SpecialAnnouncement. SearchAction no longer gives a sitelinks search box.
- There is **no AI-specific schema**. Schema helps machines understand entities; it is not a citation switch.

Templates: `scripts/entity_schema.py` builds Organization + WebSite `@graph` with `sameAs` and founders. Article skeleton:

```json
{"@context":"https://schema.org","@type":"Article","headline":"...","datePublished":"2026-01-15","dateModified":"2026-11-02",
 "author":{"@type":"Person","name":"...","url":"https://site/authors/name"},
 "publisher":{"@id":"https://site/#organization"},"mainEntityOfPage":"https://site/page","image":"https://site/img.jpg"}
```

| ID | Check | Severity |
|---|---|---|
| S1 | JSON-LD parses (invalid block = broken) | high |
| S2 | Organization/WebSite entity on homepage with `sameAs` | medium |
| S3 | Page-type schema present and matching visible content | medium |
| S4 | No deprecated/misleading markup, no fake ratings | high if fake ratings |
