# Pillar 1 + 2: Technical SEO and On-Page / Content

Run checks in this order. A failure higher up makes the checks below it moot (a noindexed page cannot rank, so its title doesn't matter yet).

**Data tiers** (say which one you had):
- **A: crawl export.** Screaming Frog (free up to 500 URLs): Internal tab, filter HTML, Export. For exports too big to paste, take the top 2,000 rows by Unique Inlinks plus Bulk Export > Response Codes > Client Error (4xx) Inlinks. Deep method: `migrations-logs.md` §2.
- **B: live fetch only.** Use the scripts and label it a "limited audit".
- **C: nothing fetchable.** Ask for robots.txt, the sitemap, one page's raw HTML and the top 10-20 URLs.

If a crawl ran without JavaScript rendering on a JS site, warn that word counts, links and titles may be wrong.

Calibrate: most small CMS sites are technically sound by default. Report a clean crawl as clean; never manufacture issues to fill a section.

## 1. Crawl and index (Technical pillar, run first)

| ID | Check | How (no paid tools) | Severity if failed |
|---|---|---|---|
| T1 | Homepage and key pages return 200 | `curl -sI URL` | critical |
| T2 | No `noindex` in meta robots **or** `X-Robots-Tag` header on pages meant to rank. `content="none"` = noindex + nofollow. A `nofollow` meta on key pages blocks discovery of their links. UA-scoped directives (`googlebot:` prefix, `<meta name="googlebot">`) apply only to that bot | `scripts/check_indexable.py URL...` | critical |
| T3 | robots.txt does not block Googlebot / Bingbot from key paths, or the CSS/JS/images needed to render them. A 404/410 URL blocked by robots.txt can't be seen as gone, so Google keeps it: allow it to drop | `check_indexable.py`; GSC robots.txt report (the old Tester is retired) | critical |
| T4 | robots.txt status: 4xx **except 429** = allow-all; **429, 5xx or unreachable = treated as disallow-all** (crawling paused). If a 5xx lasts over 30 days, Google uses its last cached copy, or treats the site as unrestricted if none is cached. Google reads only the first **500 KiB**; rules past it are ignored (Google robots.txt docs, RFC 9309) | `curl -sI /robots.txt`; `curl -s /robots.txt \| wc -c` | critical if 429/5xx |
| T5 | One canonical host (http→https, www↔apex) with **301/308**, not 302/307. One trailing-slash form and no `/index.html` duplicates: pick one, 301 the other, and use the same form in links, canonicals and the sitemap | `site_audit.py` | high |
| T6 | Redirects: at most 1 hop; no chains, loops or http→https→http bounces; every target returns 200. No meta-refresh or JS redirects where a 301/308 is possible | `curl -sIL URL \| grep -E "HTTP\|location"` | high |
| T7 | Real 404 for a nonexistent URL (no soft 404 / SPA catch-all 200). Also flag soft-404 content screens: an existing URL returns 200 but its title or H1 starts with "404" / "page not found" and it has ≤100 words of main text. Login walls: a 200 that is only a login form is a soft auth gate; protected URLs should return 401/403 and stay out of the sitemap. To rank gated content, server-render a teaser (first paragraph, key numbers) | `site_audit.py` | high |
| T8 | XML sitemap exists, is declared in robots.txt (`Sitemap:` line) and submitted in GSC + Bing WMT, lists only canonical 200 indexable URLs, with no duplicates and no session IDs or tokens. Same host, unless a cross-host sitemap is declared in that host's robots.txt (sitemaps.org). Every indexable content type is in it | `site_audit.py` | high |
| T9 | Sitemap format within limits (rules below); accurate W3C `<lastmod>`; `priority`/`changefreq` are ignored by Google (info only) | read sitemap | medium |
| T10 | Canonical: exactly one tag, in `<head>` (Google ignores it in `<body>` and ignores all of them if several disagree), absolute, self-referencing on indexable pages, equal to the final URL, never another host, a non-200, or a URL that is itself canonicalised (no A→B→C chains). An HTML tag and an HTTP `Link: rel="canonical"` header must agree. Use the header for PDFs | `site_audit.py` | high |
| T11 | Title, canonical, robots meta and main content are in the **raw server HTML**. Google renders JS and does read JSON-LD that JS adds, so for Google check the rendered DOM. Raw HTML matters for AI crawlers, which mostly don't run JS. Flag a JS gap when rendered-only words are ≥30% (and ≥25 words) or rendered-only links ≥30% (and ≥3), or when JS changes the title, canonical or robots (heuristic) | `ai_crawl_check.py` (words in raw HTML); `curl -sL URL > page.html` (a browser "Save as" saves the post-JS DOM) | critical when key pages are empty raw |
| T12 | Googlebot reads only the first **2 MB of uncompressed HTML** (64 MB for PDF). Keep head tags, schema and main content before the cutoff; watch inline base64/CSS/JS bloat | `curl -s URL \| wc -c` | medium |
| T13 | HTTPS everywhere, no mixed content. TLS certificate valid and covering apex + www: expired, wrong hostname or not yet valid = critical; expiring within 14 days = high; TLS ≤1.1 = medium. HSTS missing = low (preload needs `max-age` ≥ 31536000, `includeSubDomains`, `preload`). CSP, `X-Content-Type-Options`, framing and Referrer-Policy headers are security/trust items, **not ranking signals** (info). A 200 on `/.env`, `/.git/HEAD` or a `wp-config.php` backup is a critical security finding: report it, outside the SEO score | view source; `curl -vI https://host 2>&1 \| grep -i expire` | high |
| T14 | Orphans, three kinds. **True orphan**: in the sitemap/GSC/analytics but never linked (a crawl alone cannot find these; without a second URL list write "orphans not checked"). **Contextual orphan**: no body-copy links in. **Near-orphan**: ≤1 unique inlink. Match URL variants (slash, redirect, canonical) before calling a page orphaned; a capped or blocked crawl gives "possible orphan". Money pages within 3 clicks of home; flag depth ≥4 | crawl + URL list | medium |
| T15 | CDN/WAF does not 403/429/challenge crawlers. Detect a challenge by the `cf-mitigated: challenge` header, or by vendor markers on a 200/403/429/503 response with under 150 visible words: `_cf_chl_opt`/`cf-chl-` (Cloudflare), `px-captcha`/`_pxAppId` (PerimeterX), `captcha-delivery.com` (DataDome), `_Incapsula_Resource` (Imperva), `sec-if-cpt` (Akamai). Challenge titles: "Just a moment...", "Attention Required! \| Cloudflare", "Pardon Our Interruption", "Access to this page has been denied". Report the page as challenged and unaudited, not empty | `curl -A "Googlebot" URL` and with an AI UA | critical |
| T16 | hreflang (if multi-language): rules in §1b | view source | high |
| T17 | Pagination pages self-canonical (never canonical to page 1); `rel=prev/next` is unused by Google. Infinite scroll needs crawlable paginated URLs behind it | view source | medium |
| T21 | Internal links pointing at 3xx URLs: update the linking pages to the final URL | crawl export | medium |
| T22 | 4xx pages ranked by Unique Inlinks: 301 to the closest equivalent or fix the links. Deleted pages: 410 or 301 to the closest relevant page, **never everything to the homepage** (Google treats irrelevant redirects as soft 404s). Custom 404 keeps the nav and returns a real 404 | crawl export | high when linked |
| T23 | Indexability conflicts: non-indexable pages (noindex / canonicalised / redirect / blocked) that receive many inlinks. A whole template canonicalised to one URL = critical. Deliberate parameter/variant canonicals are fine | crawl export | high |
| T24 | Link `rel`: `sponsored` for paid links, `ugc` for user content, `nofollow` otherwise. All three are hints, not directives. UGC sections: consider noindexing posts from new users and link-shared pages by default | view source | medium |
| T25 | Crawl traps: faceted/filter, sort and internal-search parameters, session IDs in URLs, and infinite calendar/tag/pagination combinations create unbounded URL spaces. Block them in robots.txt or stop linking to them; confirm with log crawl waste (`migrations-logs.md` §3) | crawl + URL patterns | medium |
| T26 | Navigation and key links are crawlable `<a href>` elements, not JS click handlers, buttons, `#/` hash routes or links injected late by JS (Google: crawlable links). Internal `nofollow` also stops discovery. In Screaming Frog All Inlinks, count only Type = Hyperlink. No crawlable link on the start page and no sitemap = the crawl saw one page: say so | view source / rendered DOM | high for money pages |
| T27 | Measurement foundation: GSC and Bing WMT verified; GA4 installed; conversion events for form submits, `tel:`/WhatsApp clicks and bookings; GBP links UTM-tagged; thin thank-you pages noindexed. Missing tracking on a lead-gen site = high | view source / tag assistant | high |
| T28 | Mobile-first parity: the mobile page carries the same main content, links, headings, structured data, title/meta and robots directives as desktop, and loads the same resources. A separate mobile site is not required; parity is the risk (Google mobile-first indexing best practices) | fetch with a mobile UA, compare | high |
| T29 | Security flags: GSC Security issues / Manual actions empty; Google Safe Browsing (Transparency Report site status) clean. A flag can explain a sudden deindex or warning screen | GSC + transparencyreport.google.com/safe-browsing | critical if flagged |
| T30 | [VERIFY on Google's spam policies page] Back-button hijacking: Google lists it as a spam policy (announced 2026-04-13, enforced from 2026-06-15), including when done by third-party ad scripts. Flag only observed trapping (`history.pushState`/`replaceState` loops that stop the user leaving, or redirects on back). Normal History API use is not a finding | click in, press back, in a real browser | critical if observed |
| T31 | Site reputation abuse risk: hosted third-party sections (coupons, "Sponsored", "Partner Content", "Brand Studio" bylines, affiliate-heavy reviews) on a topic far from the main site, per subfolder. [VERIFY] regional enforcement differences | crawl subfolders + bylines | high |

Notes:
- robots.txt controls **crawling, not indexing**. A disallowed URL can still be indexed. To remove a page, use `noindex` and keep the page crawlable so Google sees it. Good Disallow candidates: admin, login, cart, account, thank-you, internal search.
- Removals tool hides a URL for about 6 months only; pair it with noindex, 404 or 410. "Remove outdated content" is for stale snippets of pages you don't own.
- Page-indexing reasons in GSC: "Crawled - currently not indexed" = Google saw it and judged value low; "Discovered - currently not indexed" = crawl capacity, weak linking or low expected value; "Duplicate, Google chose different canonical" = check the canonical signals (T10, links, sitemap). Label tree for URL Inspection: `measure.md` §3.
- Crawl budget matters only for very large or fast-changing sites (Google: about 1M+ URLs changing weekly, 10k+ changing daily) or when many URLs sit in "Discovered - currently not indexed". Index bloat hint: GSC indexed count above ~1.5× the sitemap's URLs (heuristic).
- Crawl rate: Googlebot ignores `Crawl-delay` and the manual crawl-rate setting is gone (Jan 2024). It backs off on its own on 500/503/429 and slow responses. For an emergency slow-down or planned downtime, serve 503 (or 429) with `Retry-After` for hours to a couple of days at most, never 200 or 404.
- JS gotchas:
  - If raw and rendered canonicals differ, Google may pick either. A raw-HTML `noindex` can stick even if JS removes it. Non-200 pages are not rendered.
  - Next.js can stream the canonical into `<body>`; fix it with `htmlLimitedBots`.
  - **CSR bailout trap:** SSR frameworks can silently fall back to client rendering (Next.js `useSearchParams` without Suspense). Re-curl representative pages after each deploy; a sudden drop in raw-HTML body characters is an incident.
  - Rendering choice: SSR or SSG for public pages, CSR only behind login. Dynamic rendering is a workaround Google no longer recommends: flag it as tech debt.
  - Head-script "SEO autopilot" tools that inject titles, meta or schema with JS are invisible to non-JS AI crawlers. Check the raw HTML.
- Baked-404 trap: on ISR/CDN setups, a temporary fetch failure that returns 404 gets cached. Throw instead.
- After a canonical fix, Google can keep the old choice for up to ~14 days. If the markup is right and the fix is newer than that, report `PENDING_REEVALUATION`, not a fail.
- Syndicated copies on other sites: ask partners to `noindex` them; a cross-domain canonical is not Google's recommended fix for syndication.
- IndexNow on publish (or from the RSS/Atom feed) reaches Bing, Yandex, Naver, Seznam and Yep; Google doesn't use it, so keep `<lastmod>` accurate. An IndexNow HTTP 200 means "URL received", not indexed; confirm with Bing Webmaster Tools URL Inspection.
- Don't assert a byte limit for a non-Google crawler unless its own docs state one.
- Reverse-proxied subfolder (blog on `/blog` served from another host): canonicals, sitemap and OG point at the main domain; assets route correctly; noindex only the origin hostname and confirm no `noindex` header leaks through to production. Test on staging first.
- **Discover** (only when it's a target): useful, original, timely content; titles that aren't clickbait; no special schema. Image ≥1200 px wide and >300,000 px total (ideally 16:9) via og:image or schema, with `max-image-preview:large`. Preferred Sources works at domain/subdomain level and isn't a ranking signal. [VERIFY] Google News takes no manual applications since 2025; inclusion is automatic.
- **"Read more" deep links:** target sections must be visible on load (not inside collapsed accordions), keep the URL hash, and not force a scroll reset.
- **[VERIFY] AMP:** no ranking benefit. Google reportedly sends users straight to publisher-hosted AMP pages since 2026-07-01, so stop recommending AMP Cache/SXG. Remove AMP with correct canonicals and redirects when it has no operational value.
- Crawl-issue severity classes (use them to order findings):
  - **BLOCKER**: stops crawling or indexing. Fix this week.
  - **EQUITY LEAK**: 404s with inlinks, chains, canonicalised pages with strong inlinks, deep money pages. Fix this month.
  - **QUALITY SIGNAL**: titles, meta, H1, thin pages, near-orphans. Roadmap.
  - Within a class, order by URLs affected, then Unique Inlinks touched. Quantify each finding ("23 URLs, 412 inlinks"), give one sentence on why it matters, and show at most 5 sample URLs plus the count.

**Sitemap rules (T8-T9).**
- Per file: 50,000 URLs or 50 MB uncompressed (gzip is fine, the limit is on the inflated file). Over the limit, the whole file is ignored: shard early. A sitemap index holds up to 50,000 sitemaps and must not list another index (nested indexes are not followed).
- UTF-8, absolute URLs, entity-escape `& ' " < >`.
- `<lastmod>` = the last significant change (main content, structured data, links), not a footer or copyright year. The same lastmod on every URL in a large file means it's fake: report it (low).
- `<xhtml:link>` hreflang children don't count toward 50,000 URLs, but they fill the 50 MB first: with full hreflang, plan ~2,000-5,000 URLs per file (heuristic).
- Split files by content type (products, posts, locations), not by locale, so GSC shows indexing per section.
- Before calling a sitemap missing, check every robots.txt `Sitemap:` line and `/sitemap.xml`, `/sitemap_index.xml`. Report stale declarations separately. The ping endpoint is retired (2023): submit in GSC and Bing WMT.
- Image sitemap: only `<image:image>` + `<image:loc>` are used, up to 1,000 images per `<url>`; caption, title, geo and license tags are deprecated.
- Video sitemap requires `thumbnail_loc`, `title`, `description`, and `content_loc` or `player_loc`.
- News sitemap: up to 1,000 `<news:news>` entries per file, only articles from the last 2 days, with publication name and language, `publication_date` and `title`.
- An HTML sitemap page can help users on large sites; it can't be submitted as a sitemap.

## 1b. International and hreflang (T16)

**Structure.**
- Subdirectory (`/de/`) is the usual default; ccTLD is the strongest country signal and suits separate entities; a subdomain behaves more like a separate site; avoid `?lang=` parameters. Never hide the locale from the URL (next-intl `localePrefix: 'always'`).
- Use language-only (`/es/`) unless price, legal or shipping differ by country; then language-region (`/es-mx/`).
- Google ignores geo meta tags, and the GSC International Targeting report was removed in 2022. Country is inferred from the ccTLD, hreflang and local signals (address, phone, currency, local links, GBP). hreflang is a signal, not a directive.
- Subfolders don't rank higher than subdomains, but they share links, sitemap and structure with less work.

**hreflang rules.**
- Codes: ISO 639-1 language, optional ISO 15924 script, optional ISO 3166-1 region: `en-GB`, `zh-Hans`, `zh-Hant`, `zh-Hans-US`. Invalid: `en-UK`, `eng`, `jp`, `EU`, `UN`, `es-LA`, or a region alone (`be` means Belarusian). Simplified and Traditional Chinese are different markets.
- Each page self-references and every alternate links back. `href` values are absolute URLs. No two annotations with the same code pointing to different URLs.
- Targets are 200, indexable and self-canonical. The canonical URL must be inside the hreflang set, or Google ignores hreflang on it. No cross-language canonical (it cancels hreflang). Same-language regional copies (example.de vs example.com/de) may be folded into one canonical even with hreflang.
- `x-default` is **recommended, not required** (Google localized-versions docs). With prefixed locales, the root `/` (language picker or redirecting home) is the natural x-default.
- Methods: `<link>` in head; HTTP `Link` header (PDFs); sitemap `xhtml:link` (best above ~20 versions per page or across domains, heuristic). Using more than one is allowed only if they match exactly. In a sitemap, declare the `xhtml` namespace and list every alternate, including itself, in each `<url>`. [VERIFY per version] Next.js `alternates.languages` omits the self link: add it.
- Cross-domain hreflang works; verify both properties in GSC.
- After a migration, update hreflang sets that still point at old URLs; they cancel the new ones.
- No IP or Accept-Language auto-redirects (Googlebot crawls mostly from the US); show a suggestion banner instead. CDN cache keys must include the locale.

**Localisation parity.**
- An alternate whose body is identical to the source except the nav = untranslated: critical.
- Translate titles, meta, headings, alt text, schema text and nav, not only the chrome. Currency, units, phone formats and legal references match the market (mismatch = high).
- `<html lang>` matches the body language (Google detects language from content, but set it anyway; Bing leans on `lang` and `content-language` more than hreflang). Set schema `inLanguage`.
- Machine translation is not spam in itself, but publish it only after fluent review; unreviewed translation at scale is scaled-content risk. [VERIFY] Google dropped its blanket advice to block auto-translated pages (2025): don't create thin locales, and noindex low-value ones that exist.
- Each page exists in every declared language, or is removed from the set.

**Checks and deliverable.** Crawler hreflang report, URL Inspection spot-checks, GSC performance by country. Deliver a coverage matrix (pages × codes: pass / warn / gap) and flag codes for markets that were dropped.

**Non-Google markets** need their own tools: Baidu Webmaster (mainland hosting needs an ICP licence; Simplified Chinese; light JS), Yandex Webmaster, Naver Search Advisor (verify, submit the sitemap, allow `Yeti` in robots.txt, request collection for key new pages), Seznam. Check current market share on StatCounter before prioritising.

## 2. Performance and UX (Technical pillar)

Core Web Vitals are judged on **field data (CrUX), 75th percentile, 28 days, mobile first**. Lab numbers (Lighthouse, a trace) are diagnostics, not pass/fail. Page experience is a tie-breaker: it matters most when content is comparable (Google).

| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP | ≤ 2.5 s | 2.5-4.0 s | > 4.0 s |
| INP | ≤ 200 ms | 200-500 ms | > 500 ms |
| CLS | ≤ 0.1 | 0.1-0.25 | > 0.25 |

CLS is the largest burst of shifts in a session window (shifts <1 s apart, window ≤5 s); shifts within 500 ms of user input are excluded.

Diagnostics only (not CWV):

| Metric | Good | Poor |
|---|---|---|
| TTFB | ≤ 800 ms | > 1.8 s |
| FCP | ≤ 1.8 s | > 3.0 s |
| Speed Index (lab) | ≤ 3.4 s | > 5.8 s |
| TBT (lab, rough INP proxy) | < 200 ms | > 600 ms |

**Data.**
- FID is retired (replaced by INP in March 2024). Never report it. "CWV 2.0" and "LCP lowered to 2.0 s" are not real.
- Report the good / needs-improvement / poor distribution alongside p75. Fetch or crawl elapsed time is not TTFB, LCP or any CWV.
- Field data, free: query the CrUX API (`chromeuxreport.googleapis.com`) for the URL first, then the origin. A 404 means too little Chrome traffic, not an error; report "no field data; lab only", or collect RUM with the `web-vitals` JS library. The CrUX API also returns LCP subparts (since early 2025) and `round_trip_time` (which replaced effective connection type).
- Google has signalled that CrUX may be removed from PSI, so use the CrUX API for field data and PSI for lab data: `https://pagespeedonline.googleapis.com/pagespeedonline/v5/runPagespeed?url=URL&strategy=mobile`. PSI's `loadingExperience` returns CLS ×100, while CrUX returns CLS p75 as a string. [VERIFY] The CrUX Dashboard (Looker Studio) shut down in Nov 2025; use CrUX Vis or the API.
- [VERIFY] Quotas: PSI ~240 queries/min and 25,000/day; CrUX API and CrUX History share ~150 queries/min.
- Trend with CrUX History: up to 40 weekly 28-day windows, updated Mondays. Drop weeks that return `"NaN"` densities or a null p75. Needs at least 8 points. Compare the mean of the first 4 with the last 4; a change within ±5% is stable.
- Claim a field improvement only after new visits fill the 28-day window. Re-check 28 days after the fix ships.
- Lab runs: at least 3 equivalent runs, report the median and range, and record URL, state, tool version, viewport, throttling and cache. A Lighthouse score is a lab diagnostic, never pass/fail.
- Field vs lab: poor + poor = reproducible; poor field + good lab = the lab missed real devices or flows; good field + poor lab = fragile, but don't claim users fail; no field data = lab for diagnosis only.
- [VERIFY CrUX release notes] Soft navigations: Chrome measures SPA route changes and CrUX has experimental soft-navigation metrics (2026). No ranking use is documented yet; warn SPA owners that their numbers may shift.

**Fixes.**
- LCP = TTFB + load delay + load duration + render delay. Name the dominant subpart (≥40% of LCP) and fix that one:
  - TTFB: caching, CDN, fewer redirects, faster origin.
  - Load delay: put the LCP image in the initial HTML with `fetchpriority="high"`, never lazy-loaded and never a CSS background; add `<link rel="preload" as="image">` only when a trace shows late discovery.
  - Load duration: right-size with `srcset`/`sizes`, AVIF/WebP, compress.
  - Render delay: render-blocking CSS/JS (split, inline only proven critical CSS), late fonts, client-rendered LCP (move to SSR/SSG).
- INP: break long tasks (>50 ms) with `scheduler.yield()` or `setTimeout`, delay third parties, debounce handlers, avoid layout thrashing, move heavy work to web workers, code-split. By phase: input delay (long tasks before the handler), processing (simplify the handler), presentation (smaller DOM, less layout). Show visible feedback before deferred work. Use `web-vitals/attribution` for field attribution.
- CLS: width/height or `aspect-ratio` on images and iframes; reserve `min-height` for ads, embeds and banners; never insert banners or consent bars above visible content (overlay them instead); `font-display` with metric overrides (`size-adjust`, ascent/descent) from the real fonts; animate `transform`/`opacity` only.
- Fix order with no trace:
  1. LCP image as above; images as WebP/AVIF with width/height set; `decoding="async"` on non-LCP images only
  2. Defer third-party JS
  3. Remove unused code
  4. Fonts: self-host, subset, preload the critical woff2
  5. Caching / CDN (Brotli, HTTP/2-3; 103 Early Hints when the trace shows slow HTML)
  6. Hosting
- A DOM under ~1,500 elements helps INP (Lighthouse also flags depth >32 or >60 children per parent).
- Back/forward cache: `Cache-Control: no-store` and `unload` listeners block it. Speculation Rules (conservative or moderate eagerness) can prerender likely next pages; gate analytics on `prerenderingchange`. `rel=prerender` is deprecated. These speed navigation; they are not LCP fixes.
- With a DevTools trace: read LCP breakdown, CLS culprits and render-blocking requests, then request chains, missing preloads, unused preconnects and cache headers. Quantify savings in ms or KB, never prioritise items that save ~0 ms, and say so when results are already good.
- Mobile: viewport meta present, no horizontal scroll, tap targets ≥ 24×24 CSS px (WCAG 2.2 AA; 48 px recommended), body text ≥ 16 px. No intrusive interstitials, standalone consent-redirect pages or heavy ad density over content.
- Accessibility basics (also how agents read the page): text contrast 4.5:1 (3:1 for large text), every interactive element has an accessible name and role, nothing interactive hidden from the accessibility tree, no duplicate IDs.

| ID | Check | Severity |
|---|---|---|
| T18 | LCP / INP / CLS field p75 all "good" | high (critical if all three poor) |
| T19 | Viewport meta, responsive layout | high |
| T20 | Text compression (gzip/brotli), caching headers | low |

## 3. On-page (On-Page & Content pillar)

Run `scripts/onpage_check.py URL "keyword" --base https://site`.

| ID | Check | Severity |
|---|---|---|
| O1 | Unique, descriptive `<title>`; primary term first, brand last after `\|`; location on local pages; matches the H1 (Google rewrites titles that don't, or that are "half-empty"). Width ~580-600 px (≈ 50-60 chars) is a **truncation hint, not a rule**. Under 30 chars = review. No word 3+ times (stuffing), no ALL CAPS or stacked punctuation. Use "free", a year or a number only if the page delivers it | high if missing/duplicate, low if long |
| O2 | Unique meta description, ~120-160 chars as a hint. Not a restatement of the title; no claim the page doesn't support; no disclaimers. Formula: question hook → value (price, place, outcome) → brand → CTA | medium |
| O3 | One clear primary heading stating the topic; logical H2/H3 hierarchy with no skipped levels. Multiple valid H1s are **not** a failure | medium |
| O4 | URL: lowercase (URLs are case-sensitive: pick one form and 301 the rest), hyphens not underscores, words not IDs, no date segments on evergreen pages, no double slashes or non-tracking parameters, non-ASCII percent-encoded, unchanged after publishing (don't change a slug to chase a year). Drop stop words only if the slug still reads naturally. Folders are for organisation; Google learns structure from links. Google sets no length limit. WordPress: Settings → Permalinks → Post name | low |
| O5 | Images: alt text that describes the image in context (decorative = `alt=""`; never the same alt on every image), descriptive file names, width/height set, modern formats. Judge the served format by `Content-Type`, not the extension. Responsive `srcset` + `sizes`, or `<picture>` AVIF → WebP → JPEG. Images only in `data-src` are invisible without JS. Size hints (not Google rules): hero <200 KB, content <100 KB, thumbnails <50 KB; JPEG/WebP quality 75-85. Sort image fixes by bytes saved. Google Images shows IPTC Creator, Credit and Copyright; EXIF and IPTC keywords are ignored (WebP: use XMP) | low |
| O6 | Internal links: descriptive anchors (never "click here" or a raw URL); one anchor phrase → one page; each URL once in body copy (`#fragments` count as the same URL); no self-links; no dead ends (zero links out); about 2-3 links at most per short paragraph. Floor of 3+ relevant body links into each key page; ~1 link per 150 words is an upper-bound hint. "Would this reader want that page?" beats any count. Broken external links = low. See the growth plan below | medium |
| O7 | Duplicate titles / descriptions across templates, and identical main-text bodies across URLs (hash match). Templated metadata is a separate finding: descriptions that restate the title plus the same stock CTA (site risk high at ≥30% of pages, medium at ≥10%, heuristic). Also duplicate title, meta or canonical tags inside one document. Fix the template once and say how many pages it touches | medium |
| O8 | Keyword cannibalisation: two pages competing for one intent. Use `gsc_tools.py cannibal` with GSC data (method in `measure.md` §2) | medium |
| O9 | Open Graph + Twitter set: `og:type`, `og:url` = canonical, `og:site_name`, `og:title`, `og:description`, `og:image` as an absolute URL at 1200×630 (1.91:1, not square) with `og:image:width`/`height`/`alt`, `twitter:card=summary_large_image`, `twitter:site`; `twitter:title` ≤70 chars, `twitter:description` ≤200 | low |
| O10 | `<!doctype html>`, `<meta charset="utf-8">` and `<html lang>` set; `lang` matches the body language | low |
| O11 | Title promise: what the title promises is delivered in the first 100 words (score the match 0-10, rewrite the opening if low). Review cue: top GSC query terms missing from the title, H1 or body; don't force exact phrases | medium |
| O12 | Conversion path: every CTA on home and key pages (book, demo, signup, contact, mailto) resolves with a 200. A dead CTA goes in the report's first line. CTA labels name the action and service ("Book an implant consultation"), not "Submit" or "Learn more". Put trust proof (rating, credentials) beside the CTA, repeat it after key sections, and state the response time | high |
| O13 | Page hygiene: no lorem ipsum or `[Business Name]` placeholders on live pages, no frames or deprecated tags, no links or buttons without accessible text | medium if placeholders, else low |

**Title rewrites (CTR-led).**
- Find pages with high impressions and CTR below the site's own CTR at the same position band (`measure.md` §2).
- Patterns: keyword + benefit, keyword + proof, keyword + specificity, question + answer, number + keyword. By page type: product (name + key spec), pricing ("[Product] Pricing: Plans from $X"), comparison ("[A] vs [B]: [deciding difference] ([Year])"), alternatives ("[N] Best [A] Alternatives in [Year] (Free & Paid)"), tool/template ("Free [X] ([Format])"), troubleshooting ("How to Fix [problem]").
- If the query is already in the title, change its order or prominence; don't add it again.
- Give 3-5 options per page. Take proof figures only from the user; otherwise leave a slot like `[review count]`. Say where to change it (Yoast/Rank Math SEO title field, Shopify "Search engine listing", Squarespace page SEO tab).
- Show the upside on real impressions, e.g. "2%→5% on 4,000 impressions = 80→200 clicks".
- Change one page at a time and judge after 28 days at a stable position. Hint for a cleaner test: pages with 100+ clicks/week, a 4-week baseline vs 4 weeks after; keep the change if CTR rises ~10% relative.

**Internal-link growth plan.**
1. Pick at most 5 targets: money pages (ask which ones earn revenue) plus pages with high impressions at positions ~4-20. Say it plainly when a money page is starved (an old news post has more body inlinks than the service page).
2. Donors are related pages that already get clicks. Skip off-topic pages even if they get traffic, tag, author, archive, search, pagination, filter, cart and account pages, and donors already linking in body copy (nav, footer, breadcrumb, related-post widgets and sitewide blocks don't count).
3. Place 3-5 links per target, each from a different donor. Take anchors from GSC queries the target already earns impressions for, varied across donors. Per row: from (clicks) | exact sentence or new sentence + section | anchor | final URL (never a redirect, noindex or canonicalised URL) | why.
4. With no crawl, find donors with `site:domain "phrase"` and label it a sample.
5. Topical clusters: hub ↔ spokes both ways; each spoke links to its hub in the first 3 paragraphs (and may repeat it in the conclusion) and to 2-3 siblings, ~5-7 internal links in total; every spoke within 2 clicks of the hub; hubs are real pages (own answer, overview, table), not link lists; informational pages link to 1-2 money pages in body copy.
6. Edge cases: a brand-new target with no impressions still gets links (measure indexing, not clicks); on multilingual sites link within the same language/market; links removed recently before a click drop are restored first, same pages, same wording; large ecommerce sites plan at category level and raise template links (breadcrumbs, related categories, menus) as separate dev tickets.
7. Cap the plan at 20 placements. Freeze other changes on the targets, then re-check at +14 and +28 days against an equal pre-period (and last year if seasonal); confirm donor recrawl with URL Inspection.

**New-page launch checklist.** Indexable 200 with a self-canonical; main content, title and meta in raw HTML; unique title, meta and H1; 3+ body links in (one from its hub) and 1-2 out; page-type schema matching the visible content; in the sitemap with an accurate `lastmod`; IndexNow ping; alt text and sized images; a working conversion path.

## 4. Content quality and E-E-A-T (On-Page & Content pillar)

| ID | Check | Severity |
|---|---|---|
| C1 | Page type matches the SERP (if the top 10 are product pages, a blog post can't win). SERP consensus >60% = strong, 40-60% = mixed, <40% = fragmented (room to differentiate). Mismatch: blog vs product/tool/local SERP = critical; blog vs comparison SERP or product page vs informational SERP = high. For AI targets, also check which page type the engines already cite | high |
| C2 | Information gain: own data, first-hand experience, original visuals, primary sources, a defensible position, something built. Grade it with `content.md` §3 | high |
| C3 | Author layer. Presence score X/6: author page, real credentials, Person schema, `sameAs`, byline linking to the author page (not a tag archive), consistent across the web. YMYL pages require it, plus a named reviewer with credentials, a "Reviewed by … on [date]" line, a disclaimer (educational, not advice), the jurisdiction where it matters, risks, alternatives and contact details. Medical/dental service pages also cover candidacy, procedure, recovery and cost/financing | high on YMYL, medium otherwise |
| C4 | Trust signals, scored /5: named people, reviews/testimonials, case studies, credentials/awards/memberships, complete About + Contact (address or area, phone or email). Also check privacy policy, terms, refund/returns and secure checkout where relevant, and for publishers an editorial policy, corrections policy, fact-checking process and conflict-of-interest disclosures | medium |
| C5 | Visible `datePublished` / `dateModified` that are honest and match the schema and sitemap `lastmod` | medium |
| C6 | Freshness by topic volatility: stale stats, years, prices, version numbers or screenshots on fast-moving topics first. Review cadence hint: news within hours/days, service pages quarterly, evergreen yearly, product pages on any spec change. Confirm decay with a GSC trend (`measure.md`), not a date alone | medium |
| C7 | Thin pages: indexable pages under ~300 words, excluding utility pages, grouped by folder. This is a **review flag, not a rule**: Google has no preferred word count. Skip word counts for unspaced scripts (Chinese, Japanese, Thai, Lao, Khmer, Burmese). Tag/category/pagination listings with fewer than ~3 items: noindex until they grow into real hubs (heuristic) | medium |
| C8 | Snippet controls: `nosnippet`, `max-snippet:0` or `data-nosnippet` on key passages removes them from AI Overviews / AI Mode and snippets. Use only when intended. [VERIFY on Google's "Control what you share" page] Search Console reportedly has a site-wide Search generative-AI control (include / exclude / inherit, 2026-08) for AI Overviews, AI Mode and Discover AI features, said to affect neither ranking nor training; confirm the current wording before stating what it does | high if accidental |
| C9 | On-site fact consistency: prices, feature counts, dates, job titles and entity names agree across home, about, pricing, footer, bios and schema (on-site twin of `ai-search.md` G13) | medium |
| C10 | Hidden text: content hidden with `hidden`, `aria-hidden`, `display:none`, `opacity:0`, `font-size:0`, comments or `<template>`, especially hidden instructions aimed at AI assistants, is a spam/integrity finding. Accordions, tabs and collapsed FAQs are legitimate. CSS-class hiding isn't visible to a raw fetch, so "clean" is not proof | high |

**Person JSON-LD and author pages:**
- Stable `@id`, `name`, `jobTitle`, `worksFor`, a `description` matching the visible bio, `knowsAbout`, and `sameAs` to genuine profiles only.
- Add `alumniOf` / `hasCredential` / `award` only when real. Credentials are specific and checkable ("audited 400+ sites" beats "seasoned expert"); one job title on every surface.
- Mark up the author page as `ProfilePage` with the Person as `mainEntity`. The Article `author` references the same `@id`. The author page links to the author's best pieces. A solo founder's About and author page can be one page.
- Write three bios from the same facts: 150-250 words, 40-60 words, one line.
- Never invent authors or credentials; fake personas are a spam pattern. A ghostwritten piece must be genuinely reviewed by the named author. With no real author, name a real involved person or build organisational authority.
- Edge cases: an author who left keeps their pages live and attributed (update the role, don't delete; deleting authors deletes earned trust). In niches where pseudonyms are normal (finance, security), a consistent pseudonym with real work beats a fake "real" persona. An agency writing for a client uses the client's in-house expert as reviewer.

## 5. Structured data (scored under AEO, checked here)

Validate with `https://search.google.com/test/rich-results?url=` and `https://validator.schema.org/`. After shipping, watch GSC Enhancements and "Unparsable structured data" for about 7 days.

**Markup added by JavaScript is not missing.**
- `curl`/web_fetch can strip `<script>`, and plugins (Yoast, RankMath) may inject JSON-LD with JS.
- Missing from both raw HTML and the rendered DOM = missing.
- Present only in the rendered DOM: report "not in initial HTML; Google can read it, most AI crawlers can't". Product markup generated by JS also makes Shopping crawls less reliable.
- Detect Microdata and RDFa too; Google supports all three formats. Recommend JSON-LD for new work.

**Rules:**
1. `@context` is `https://schema.org`; `@type` valid and current; required properties present; absolute URLs; `url`/`mainEntityOfPage` equals the page's canonical URL. Dates in ISO 8601 **with a time zone** (`2026-10-12T08:00:00+02:00`), with `dateModified` ≥ `datePublished`.
2. Markup matches visible content. No invented prices, ratings, counts, credentials or Clip offsets: leave the property out and list it as `TO CONFIRM`. Marking up content users can't see, or wrong data, can earn a manual action.
3. One `@graph` per page. Every `@id` reference resolves. Use stable ids: `/#organization`, `/#website`, `/author/{slug}#person`, `/{slug}#article`, `#breadcrumb`, `#primaryimage`, `#faq`, `#video-1`. Merge scattered blocks into one, and don't duplicate one the CMS already emits. A block without `@context`/`@type` can't attach (a rating never reaches its Product); the `@graph` container needs no `@type` and passes `@context` down.
4. Use the most specific type (`Dentist`, not `LocalBusiness`; `LegalService`, not the deprecated `Attorney`). One primary type per page for its main purpose; other entities are linked by `@id`, never competing top-level blocks. Several products on one page: `ItemList` pointing to each product's own URL, or `ProductGroup` for variants. BreadcrumbList positions run 1, 2, 3 with no gaps.
5. Build JSON-LD with a JSON encoder, then escape every `<` as `\u003c` before embedding (this also covers `</script>` and `<!--`).
6. Grade each entity:
   - **PASS**: valid and complete.
   - **WEAK**: recommended properties missing.
   - **BROKEN**: a required property is missing, or a structural error such as price without `priceCurrency`, FAQ question without answer, ListItem without `position`, Review without `itemReviewed`, `aggregateRating` without `ratingValue` and `reviewCount`/`ratingCount`, placeholder text (`[Business Name]`) in live markup, or an unresolved `@id`.
7. Fix order: BROKEN required properties → missing types that still earn a search feature → recommended-property polish. On a thin or template page, fix the content before adding schema that claims more than the page delivers.

**Default bundles by page type:** product = Product + Offer + BreadcrumbList; local = most specific LocalBusiness subtype + BreadcrumbList; article = Article + Person (author) + Organization (publisher) + BreadcrumbList; FAQPage only for a real, visible FAQ.

**Type status** (verify the current state at developers.google.com/search/updates before stating it):
- **Recommend:**
  - Organization (+ `sameAs`, `logo`, `contactPoint`, `foundingDate`, `founder`, `areaServed`, `knowsAbout`; shipping and return policies can be set at Organization level). Multi-location: Organization `subOrganization` ↔ each location's LocalBusiness `parentOrganization`
  - WebSite
  - Article/BlogPosting/TechArticle: **no required properties**. Recommended: author with `url`/`sameAs`, `datePublished`, `dateModified`, `headline`, `image`. Never use `articleBody` for an excerpt. Pillar `hasPart` / spoke `isPartOf` is valid schema.org but earns no Google feature
  - Product + Offer for merchant listings: `name`, `image`, `offers` with a single Offer (not AggregateOffer), `price` > 0 as a number without a currency symbol, `priceCurrency` in ISO 4217, `availability` as a full `https://schema.org/...` URL, a non-empty `brand.name`; `sku`/`gtin`. Sales: `priceValidUntil` or `validFrom`/`validThrough` in ISO 8601 with a time zone. `shippingDetails` (OfferShippingDetails: `shippingRate`, `handlingTime`/`transitTime` in days) and `hasMerchantReturnPolicy` (`returnPolicyCategory`, `merchantReturnDays`, `returnPolicyCountry`) when stated on the page. `ProductGroup` + `hasVariant` + `variesBy` for variants. [VERIFY] `hasCertification` (Certification with `issuedBy`, `certificationIdentification`) replaced EnergyConsumptionDetails (2025); member pricing via LoyaltyProgram; `hasAdultConsideration` for adult products
  - SoftwareApplication / WebApplication (browser SaaS: `applicationCategory`, `browserRequirements`): the rich result needs `name`, `offers.price` and `aggregateRating` **or** `review`; add `offers` only when the price is visible
  - LocalBusiness subtype: required `name` + `address` (PostalAddress); recommended `telephone`, `url`, `geo` (≥5 decimal places), `openingHoursSpecification`, `priceRange` (<100 chars), `image`, with NAP identical to GBP. One LocalBusiness with its own `@id` per location page. A service-area business without a public address doesn't qualify for the rich result; never mark up a hidden address
  - Service (`provider` → Organization `@id`, `areaServed` as named places, or a GeoCircle for a radius)
  - Course (schema.org only, since the Course Info rich result is retired): `provider`, `instructor`, `courseMode`, `hasCourseInstance`, on real course pages
  - Article primary image: an `ImageObject` (`#primaryimage`) with real width and height and a caption close to the alt. [VERIFY against Google's Article docs] Large images, ideally in several ratios (16:9, 4:3, 1:1). Licensable images: `license` + `acquireLicensePage` (or the IPTC fields)
  - BreadcrumbList: mirrors the URL path, every level linked except the current page (posts: Home → Category → Post; no category → "Blog"). [VERIFY] The breadcrumb display is desktop-only since Jan 2025
  - VideoObject (`name`, `description`, `thumbnailUrl`, `embedUrl`, `contentUrl` when known, `uploadDate`, `duration` as `PT#M#S`; `creator` recommended [VERIFY]; `interactionStatistic` only with real, current counts). YouTube embed: thumbnail `https://img.youtube.com/vi/{id}/hqdefault.jpg`. Key moments: `hasPart` Clip (`name`, `startOffset`, `endOffset`, `url` with `?t=`) or SeekToAction (`target` with `{seek_to_second_number}`). LIVE badge: `publication` BroadcastEvent (`isLiveBroadcast`, `startDate`, `endDate`)
  - Event (real dated events only, never business hours or standing specials). [VERIFY] Event rich results now cover only public, physically attended events (2025); online events can still use `eventAttendanceMode` + VirtualLocation as schema.org
  - JobPosting
  - ProfilePage (requires only `mainEntity`)
  - DiscussionForumPosting for forum threads; Education Q&A / Quiz (flashcards) for study content
  - Restaurant (`servesCuisine`, `menu`, `acceptsReservations`, `openingHoursSpecification`, which is the property Google documents)
- **Category pages:** `ItemList` + `BreadcrumbList`, never Product. Calculator pages: BreadcrumbList only.
- **QAPage:** only for one question with user-submitted answers. Not for editorial or support FAQs.
- **No rich result, don't sell it:**
  - HowTo (removed 2023).
  - FAQPage: limited to gov/health since 2023 and reported retired for all sites on 2026-05-07. Keep existing markup (info only) and never promise SERP or AI benefit from it.
- **Retired:** ClaimReview rich result (Fact Check Explorer still reads it), EstimatedSalary (use JobPosting `baseSalary`), LearningVideo (use VideoObject), VehicleListing (use Product), SpecialAnnouncement (use Event if dated), Course Info (2025), PracticeProblem (2026-01). [VERIFY] The Rich Results Test and GSC dropped retired types in Sep 2025, so don't ask users to validate them there. SearchAction no longer gives a sitelinks search box. Dataset only shows in Dataset Search. ItemList carousels cover only courses, movies, recipes and restaurants (plus EEA/Türkiye/South Africa betas).
- **Book Actions:** Google removed its phase-out notice on 2025-11-05, so treat it as still supported. [VERIFY at developers.google.com/search/updates]
- **Review snippets:**
  - Eligible types: Book, Course, Event, LocalBusiness, Movie, Product, SoftwareApp, Recipe and creative works.
  - Self-serving reviews on your own LocalBusiness/Organization are **ineligible**; LocalBusiness review markup is for sites that review other businesses. Never aggregate ratings from other sites or mark up scores you assigned. Product `aggregateRating` only when the genuine reviews are visible on that page.
  - Incentivised reviews need clear disclosure.
  - A comparison page gets no stars.
- There is **no AI-specific schema**. Schema helps machines understand entities; it is not a citation switch.

**Schema deliverable:** type line → JSON-LD → property table (property | REQUIRED/RECOMMENDED | value | source of the value) → `TO CONFIRM` placeholders with where to find each value → validation steps.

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
