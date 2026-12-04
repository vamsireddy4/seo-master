# Pillar 1 + 2: Technical SEO and On-Page / Content

Run checks in this order. A failure higher up makes the checks below it moot (a noindexed page cannot rank, so its title doesn't matter yet).

**Data tiers** (say which one you had):
- **A: crawl export.** Screaming Frog (free up to 500 URLs): Internal tab, filter HTML, Export. For exports too big to paste, take the top 2,000 rows by Unique Inlinks plus Bulk Export > Response Codes > Client Error (4xx) Inlinks. Deep method: `migrations-logs.md` §2.
- **B: live fetch only.** Use the scripts and label it a "limited audit".
- **C: nothing fetchable.** Ask for robots.txt, the sitemap, one page's raw HTML and the top 10-20 URLs.

If a crawl ran without JavaScript rendering on a JS site, warn that word counts, links and titles may be wrong.

## 1. Crawl and index (Technical pillar, run first)

| ID | Check | How (no paid tools) | Severity if failed |
|---|---|---|---|
| T1 | Homepage and key pages return 200 | `curl -sI URL` | critical |
| T2 | No `noindex` in meta robots **or** `X-Robots-Tag` header on pages meant to rank | `scripts/check_indexable.py URL...` | critical |
| T3 | robots.txt does not block Googlebot / Bingbot from key paths | `check_indexable.py` | critical |
| T4 | robots.txt status: 4xx **except 429** = allow-all; **429, 5xx or unreachable = treated as disallow-all** (crawling paused). If a 5xx lasts over 30 days, Google uses its last cached copy, or treats the site as unrestricted if none is cached (Google robots.txt docs, RFC 9309) | `curl -sI /robots.txt` | critical if 429/5xx |
| T5 | One canonical host (http→https, www↔apex) with **301/308**, not 302/307 | `site_audit.py` | high |
| T6 | Redirects: at most 1 hop; no chains or loops | `curl -sIL URL \| grep -E "HTTP\|location"` | high |
| T7 | Real 404 for a nonexistent URL (no soft 404 / SPA catch-all 200). Also flag soft-404 content screens: an existing URL returns 200 but its title or H1 starts with "404" / "page not found" and it has ≤100 words of main text. Fix the status code and the links pointing to it | `site_audit.py` | high |
| T8 | XML sitemap exists, is listed in robots.txt, lists only canonical 200 indexable URLs on the same host | `site_audit.py` | high |
| T9 | Sitemap per-file limit 50,000 URLs / 50 MB uncompressed; accurate W3C `<lastmod>`; `priority`/`changefreq` are ignored by Google (info only) | read sitemap | medium |
| T10 | Canonical tag present, absolute, self-referencing on indexable pages; never points to another host or a non-200 | `site_audit.py` | high |
| T11 | Title, canonical, robots meta and main content are in the **raw server HTML**. Google renders JS and does read JSON-LD that JS adds, so for Google check the rendered DOM. Raw HTML matters for AI crawlers, which mostly don't run JS | `ai_crawl_check.py` (words in raw HTML) | critical when key pages are empty raw |
| T12 | Googlebot reads only the first **2 MB of uncompressed HTML** (64 MB for PDF). Keep head tags, schema and main content before the cutoff; watch inline base64/CSS/JS bloat | `curl -s URL \| wc -c` | medium |
| T13 | HTTPS everywhere, no mixed content | view source | high |
| T14 | Orphans, three kinds. **True orphan**: in the sitemap/GSC/analytics but never linked (a crawl alone cannot find these; without a second URL list write "orphans not checked"). **Contextual orphan**: no body-copy links in. **Near-orphan**: ≤1 unique inlink. Money pages within 3 clicks of home; flag depth ≥4 | crawl + URL list | medium |
| T15 | CDN/WAF does not 403/429/challenge crawlers. Detect a challenge by the `cf-mitigated: challenge` header, or by vendor markers on a 200/403/429/503 response with under 150 visible words: `_cf_chl_opt`/`cf-chl-` (Cloudflare), `px-captcha`/`_pxAppId` (PerimeterX), `captcha-delivery.com` (DataDome), `_Incapsula_Resource` (Imperva), `sec-if-cpt` (Akamai). Challenge titles: "Just a moment...", "Attention Required! \| Cloudflare", "Pardon Our Interruption", "Access to this page has been denied". Report the page as challenged and unaudited, not empty | `curl -A "Googlebot" URL` and with an AI UA | critical |
| T16 | hreflang (if multi-language): self-reference, return links both ways, valid ISO 639-1 + ISO 3166-1 codes (`en-GB`, not `en-UK`), one `x-default`, targets are 200 + indexable + canonical, pick one method (head, header or sitemap); if more than one is used the annotations must match exactly, no cross-language canonical (it cancels hreflang), no IP/language auto-redirects (Googlebot crawls mostly from the US) | view source | high |
| T17 | Pagination pages self-canonical (never canonical to page 1); `rel=prev/next` is unused by Google | view source | medium |
| T21 | Internal links pointing at 3xx URLs: update the linking pages to the final URL | crawl export | medium |
| T22 | 4xx pages ranked by Unique Inlinks: 301 to the closest equivalent or fix the links. Deleted pages: 410 or 301 to the closest relevant page, **never everything to the homepage** (Google treats irrelevant redirects as soft 404s). Custom 404 keeps the nav and returns a real 404 | crawl export | high when linked |
| T23 | Indexability conflicts: non-indexable pages (noindex / canonicalised / redirect / blocked) that receive many inlinks. A whole template canonicalised to one URL = critical. Deliberate parameter/variant canonicals are fine | crawl export | high |
| T24 | Link `rel`: `sponsored` for paid links, `ugc` for user content, `nofollow` otherwise. UGC sections: consider noindexing posts from new users | view source | medium |
| T25 | Crawl traps: faceted/filter and internal-search parameters, and infinite calendar/tag/pagination combinations, create unbounded URL spaces. Block them in robots.txt or stop linking to them; confirm with log crawl waste (`migrations-logs.md` §3) | crawl + URL patterns | medium |
| T26 | Navigation and key links are crawlable `<a href>` elements, not JS click handlers or buttons (Google: crawlable links) | view source / rendered DOM | high for money pages |
| T27 | Measurement foundation: GSC and Bing WMT verified; GA4 installed; conversion events for form submits, `tel:`/WhatsApp clicks and bookings; GBP links UTM-tagged; thin thank-you pages noindexed. Missing tracking on a lead-gen site = high | view source / tag assistant | high |

Notes:
- robots.txt controls **crawling, not indexing**. A disallowed URL can still be indexed. To remove a page, use `noindex` and keep the page crawlable so Google sees it. Good Disallow candidates: admin, login, cart, account, thank-you, internal search.
- JS gotchas: if raw and rendered canonicals differ, Google may pick either. A raw-HTML `noindex` can stick even if JS removes it. Non-200 pages are not rendered. Next.js can stream the canonical into `<body>`; fix it with `htmlLimitedBots`.
- Baked-404 trap: on ISR/CDN setups, a temporary fetch failure that returns 404 gets cached. Throw instead.
- After a canonical fix, Google can keep the old choice for up to ~14 days. If the markup is right and the fix is newer than that, report `PENDING_REEVALUATION`, not a fail.
- Googlebot ignores `Crawl-delay`. Use IndexNow on publish for Bing/Yandex; Google doesn't support it, so keep `<lastmod>` accurate. An IndexNow HTTP 200 means "URL received", not indexed; confirm with Bing Webmaster Tools URL Inspection.
- Don't assert a byte limit for a non-Google crawler unless its own docs state one.
- **Discover** (only when it's a target): useful, original, timely content; titles that aren't clickbait; no special schema. Image ≥1200 px wide and >300,000 px total (ideally 16:9) via og:image or schema, with `max-image-preview:large`. Preferred Sources works at domain/subdomain level and isn't a ranking signal.
- **"Read more" deep links:** target sections must be visible on load (not inside collapsed accordions), keep the URL hash, and not force a scroll reset.
- **[VERIFY] AMP:** no ranking benefit. Google reportedly sends users straight to publisher-hosted AMP pages since 2026-07-01. Remove AMP with correct canonicals and redirects when it has no operational value.
- **[VERIFY] Back-button hijacking** is a spam issue only when deceptive behaviour is observed. Normal History API use is not a finding.
- Crawl-issue severity classes (use them to order findings):
  - **BLOCKER**: stops crawling or indexing. Fix this week.
  - **EQUITY LEAK**: 404s with inlinks, chains, canonicalised pages with strong inlinks, deep money pages. Fix this month.
  - **QUALITY SIGNAL**: titles, meta, H1, thin pages, near-orphans. Roadmap.
  - Within a class, order by URLs affected, then Unique Inlinks touched. Show at most 5 sample URLs plus the count.

## 2. Performance and UX (Technical pillar)

Core Web Vitals are judged on **field data (CrUX), 75th percentile, 28 days, mobile first**. Lab numbers (Lighthouse, a trace) are diagnostics, not pass/fail.

| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP | ≤ 2.5 s | 2.5-4.0 s | > 4.0 s |
| INP | ≤ 200 ms | 200-500 ms | > 500 ms |
| CLS | ≤ 0.1 | 0.1-0.25 | > 0.25 |

Diagnostics only (not CWV):

| Metric | Good | Poor |
|---|---|---|
| TTFB | ≤ 800 ms | > 1.8 s |
| FCP | ≤ 1.8 s | > 3.0 s |
| TBT (lab, rough INP proxy) | < 200 ms | > 600 ms |

- FID is retired (replaced by INP in March 2024). Never report it. "CWV 2.0" and "LCP lowered to 2.0 s" are not real.
- Report the good / needs-improvement / poor distribution alongside p75. Fetch or crawl elapsed time is not TTFB, LCP or any CWV.
- Field data, free: query the CrUX API (`chromeuxreport.googleapis.com`) for the URL first, then the origin. A 404 means too little Chrome traffic, not an error; report "no field data; lab only". PSI: `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=URL&strategy=mobile`. Note that PSI's `loadingExperience` returns CLS ×100, while CrUX returns CLS p75 as a string.
- Google has signalled that CrUX may be removed from PSI, so use the CrUX API for field data and PSI for lab data.
- Trend with CrUX History: up to 40 weekly 28-day windows, updated Mondays. Drop weeks that return `"NaN"` densities or a null p75. Needs at least 8 points. Compare the mean of the first 4 with the last 4; a change within ±5% is stable.
- LCP = TTFB + load delay + load duration + render delay.
- Fix order with no trace:
  1. LCP image with `fetchpriority="high"` and never lazy-loaded; images as WebP/AVIF with width/height set
  2. Defer third-party JS
  3. Remove unused code
  4. Caching / CDN
  5. Hosting
- A DOM under ~1,500 elements helps INP.
- Mobile: viewport meta present, no horizontal scroll, tap targets ≥ 24×24 CSS px (WCAG 2.2 AA; 48 px recommended), body text ≥ 16 px.

| ID | Check | Severity |
|---|---|---|
| T18 | LCP / INP / CLS field p75 all "good" | high (critical if all three poor) |
| T19 | Viewport meta, responsive layout | high |
| T20 | Text compression (gzip/brotli), caching headers | low |

## 3. On-page (On-Page & Content pillar)

Run `scripts/onpage_check.py URL "keyword" --base https://site`.

| ID | Check | Severity |
|---|---|---|
| O1 | Unique, descriptive `<title>`; primary term first, brand last after `\|`; matches the H1 (Google rewrites titles that don't, or that are "half-empty"). Width ~580-600 px (≈ 50-60 chars) is a **truncation hint, not a rule**. Under 30 chars = review | high if missing/duplicate, low if long |
| O2 | Unique meta description, ~120-160 chars as a hint. Not a restatement of the title. Formula: question hook → value (price, place, outcome) → brand → CTA | medium |
| O3 | One clear primary heading stating the topic; logical H2/H3 hierarchy with no skipped levels. Multiple valid H1s are **not** a failure | medium |
| O4 | URL: lowercase (URLs are case-sensitive: pick one form and 301 the rest), hyphens not underscores, words not IDs, no date segments on evergreen pages, non-ASCII percent-encoded, unchanged after publishing. Google sets no length limit. WordPress: Settings → Permalinks → Post name | low |
| O5 | Images: alt text that describes the image (decorative = `alt=""`), descriptive file names, sized, modern formats | low |
| O6 | Internal links: descriptive anchors (never "click here"); one anchor phrase → one page; each URL once in body copy; no self-links; no dead ends (zero links out). Floor of 3+ relevant body links into each key page. "Would this reader want that page?" beats any count. See the growth plan below | medium |
| O7 | Duplicate titles / descriptions across templates, and identical main-text bodies across URLs (hash match). Fix the template once and say how many pages it touches | medium |
| O8 | Keyword cannibalisation: two pages competing for one intent. Use `gsc_tools.py cannibal` with GSC data (method in `measure.md` §2) | medium |
| O9 | Open Graph + Twitter set: `og:type`, `og:url` = canonical, `og:site_name`, `og:image` 1200×630, `twitter:card=summary_large_image`; `twitter:title` ≤70 chars, `twitter:description` ≤200 | low |
| O10 | `<html lang>` set | low |
| O11 | Title promise: what the title promises is delivered in the first 100 words (score the match 0-10, rewrite the opening if low) | medium |
| O12 | Conversion path: every CTA on home and key pages (book, demo, signup, contact, mailto) resolves with a 200. A dead CTA goes in the report's first line. CTA labels name the action and service ("Book an implant consultation"), not "Submit" or "Learn more". Put trust proof (rating, credentials) beside the CTA, repeat it after key sections, and state the response time | high |

**Title rewrites (CTR-led).**
- Patterns: keyword + benefit, keyword + proof, keyword + specificity, question + answer, number + keyword.
- Give 3-5 options per page. Take proof figures only from the user; otherwise leave a slot like `[review count]`.
- Show the upside on real impressions, e.g. "2%→5% on 4,000 impressions = 80→200 clicks".
- Change one page at a time and judge after 28 days.

**Internal-link growth plan.**
1. Pick at most 5 targets: money pages (ask which ones earn revenue) plus pages with high impressions at positions ~4-20.
2. Donors are related pages that already get clicks. Skip tag, author, archive, search, pagination, filter, cart and account pages, and donors already linking in body copy (nav, footer and breadcrumb links don't count).
3. Place 3-5 links per target, each from a different donor. Per row: from (clicks) | exact sentence or new sentence + section | anchor | final URL (never a redirect, noindex or canonicalised URL) | why.
4. With no crawl, find donors with `site:domain "phrase"` and label it a sample.
5. Topical clusters: hub ↔ spokes both ways; each spoke links to its hub early and links to 2-3 siblings; informational pages link to 1-2 money pages in body copy.
6. Cap the plan at 20 placements. Re-check at +14 and +28 days.

## 4. Content quality and E-E-A-T (On-Page & Content pillar)

| ID | Check | Severity |
|---|---|---|
| C1 | Page type matches the SERP (if the top 10 are product pages, a blog post can't win). SERP consensus > 60% = strong | high |
| C2 | Information gain: own data, first-hand experience, original visuals, primary sources, a defensible position, something built. Grade it with `content.md` §3 | high |
| C3 | Author layer. Presence score X/6: author page, real credentials, Person schema, `sameAs`, byline linking to the author page (not a tag archive), consistent across the web. YMYL pages require it, plus a named reviewer with credentials, a "Reviewed by … on [date]" line, a disclaimer, risks, alternatives and contact details. Medical/dental service pages also cover candidacy, procedure, recovery and cost/financing | high on YMYL, medium otherwise |
| C4 | Trust signals, scored /5: named people, reviews/testimonials, case studies, credentials/awards/memberships, complete About + Contact (address or area, phone or email). Also check for an editorial policy page | medium |
| C5 | Visible `datePublished` / `dateModified` that are honest and match the schema and sitemap `lastmod` | medium |
| C6 | Freshness by topic volatility: stale stats, years, prices or screenshots on fast-moving topics first. Confirm decay with a GSC trend (`measure.md`), not a date alone | medium |
| C7 | Thin pages: indexable pages under ~300 words, excluding utility pages, grouped by folder. This is a **review flag, not a rule**: Google has no preferred word count | medium |
| C8 | Snippet controls: `nosnippet`, `max-snippet:0` or `data-nosnippet` on key passages removes them from AI Overviews / AI Mode and snippets. Use only when intended. [VERIFY] Search Console lists a site-wide generative-AI control; its mechanism isn't documented, so don't claim what it does | high if accidental |

**Person JSON-LD for authors:**
- Stable `@id`, `name`, `jobTitle`, `worksFor`, a `description` matching the visible bio, `knowsAbout`, and `sameAs` to genuine profiles only.
- Add `alumniOf` / `hasCredential` / `award` only when real.
- Mark up the author page as `ProfilePage` with the Person as `mainEntity`. The Article `author` references the same `@id`.
- Write three bios from the same facts: 150-250 words, 40-60 words, one line.
- Never invent authors or credentials. A ghostwritten piece must be genuinely reviewed by the named author.

## 5. Structured data (scored under AEO, checked here)

Validate with `https://search.google.com/test/rich-results?url=` and `https://validator.schema.org/`.

**Markup added by JavaScript is not missing.**
- `curl`/web_fetch can strip `<script>`, and plugins (Yoast, RankMath) may inject JSON-LD with JS.
- Missing from both raw HTML and the rendered DOM = missing.
- Present only in the rendered DOM: report "not in initial HTML; Google can read it, most AI crawlers can't". Product markup generated by JS also makes Shopping crawls less reliable.

**Rules:**
1. `@context` is `https://schema.org`; `@type` valid and current; required properties present; absolute URLs; `url`/`mainEntityOfPage` equals the page's canonical URL. Dates in ISO 8601 **with a time zone** (`2026-10-12T08:00:00+02:00`), with `dateModified` ≥ `datePublished`.
2. Markup matches visible content. No invented prices, ratings, counts or credentials: leave the property out and list it as `TO CONFIRM`.
3. One `@graph` per page. Every `@id` reference resolves. Use stable ids: `/#organization`, `/#website`, `/author/{slug}#person`, `/{slug}#article`, `#breadcrumb`. Merge scattered blocks into one, and don't duplicate one the CMS already emits.
4. Use the most specific type (`Dentist`, not `LocalBusiness`). BreadcrumbList positions run 1, 2, 3 with no gaps.
5. Build JSON-LD with a JSON encoder, then escape `</` as `<\/` and `<` as `<` before embedding.
6. Grade each entity:
   - **PASS**: valid and complete.
   - **WEAK**: recommended properties missing.
   - **BROKEN**: a required property is missing, or a structural error such as price without `priceCurrency`, FAQ question without answer, ListItem without `position`, Review without `itemReviewed`, or an unresolved `@id`.

**Type status** (verify the current state at developers.google.com/search/updates before stating it):
- **Recommend:**
  - Organization (+ `sameAs`, `logo`, `contactPoint`, `foundingDate`, `founder`, `areaServed`, `knowsAbout`)
  - WebSite
  - Article/BlogPosting: **no required properties**. Recommended: author with `url`/`sameAs`, `datePublished`, `dateModified`, `headline`, `image`. Never use `articleBody` for an excerpt.
  - Product + Offer (`sku`/`gtin`, `shippingDetails`, `hasMerchantReturnPolicy` when stated on the page); `ProductGroup` + `hasVariant` + `variesBy` for variants
  - SoftwareApplication (with `offers` only when the price is visible)
  - LocalBusiness subtype: `name`, `address` (PostalAddress), `telephone`, `url`, `geo`, `openingHoursSpecification`, `priceRange`, `image`, with NAP identical to GBP
  - Service (`provider` → Organization `@id`, `areaServed`)
  - Course (schema.org only, since the Course Info rich result is retired): `provider`, `instructor`, `courseMode`, `hasCourseInstance`, on real course pages
  - Article primary image: an `ImageObject` with real width and height. [VERIFY against Google's Article docs] Large images, ideally in several ratios (16:9, 4:3, 1:1)
  - BreadcrumbList
  - VideoObject (`name`, `description`, `thumbnailUrl`, `embedUrl`, `contentUrl` when known, `uploadDate`, `duration` as `PT#M#S`; never view counts, which go stale)
  - Event (real dated events only, never business hours or standing specials)
  - JobPosting
  - ProfilePage (requires only `mainEntity`)
  - Restaurant (`servesCuisine`, `menu`, `acceptsReservations`, `openingHoursSpecification`, which is the property Google documents)
- **Category pages:** `ItemList` + `BreadcrumbList`, never Product. Calculator pages: BreadcrumbList only.
- **QAPage:** only for one question with user-submitted answers. Not for editorial or support FAQs.
- **No rich result, don't sell it:**
  - HowTo (removed 2023).
  - FAQPage: limited to gov/health since 2023 and reported retired for all sites on 2026-05-07. Keep existing markup (info only) and never promise SERP or AI benefit from it.
- **Retired:** ClaimReview rich result, EstimatedSalary, LearningVideo, VehicleListing, SpecialAnnouncement, Book Actions, Course Info (2025), PracticeProblem (2026-01). SearchAction no longer gives a sitelinks search box. Dataset only shows in Dataset Search. ItemList carousels cover only courses, movies, recipes and restaurants (plus EEA/Türkiye/South Africa betas).
- **Review snippets:**
  - Eligible types: Book, Course, Event, LocalBusiness, Movie, Product, SoftwareApp, Recipe and creative works.
  - Self-serving reviews on your own LocalBusiness/Organization are **ineligible**. Never aggregate ratings from other sites or mark up scores you assigned.
  - Incentivised reviews need clear disclosure.
  - A comparison page gets no stars.
- There is **no AI-specific schema**. Schema helps machines understand entities; it is not a citation switch.

Templates: `scripts/entity_schema.py` builds the Organization + WebSite `@graph` with `sameAs` and founders. Article skeleton:

```json
{"@context":"https://schema.org","@type":"Article","@id":"https://site/page#article","headline":"...",
 "datePublished":"2026-01-15T09:00:00+00:00","dateModified":"2026-11-02T10:00:00+00:00",
 "author":{"@id":"https://site/author/name#person"},"publisher":{"@id":"https://site/#organization"},
 "mainEntityOfPage":"https://site/page","image":"https://site/img.jpg"}
```

| ID | Check | Severity |
|---|---|---|
| S1 | JSON-LD parses; no BROKEN entities | high |
| S2 | Organization/WebSite entity on the homepage with `sameAs` | medium |
| S3 | Page-type schema present and matching visible content (dates agree with the visible date and sitemap) | medium |
| S4 | No deprecated or misleading markup, no fake or self-serving ratings | high if fake ratings |
