# APPLIED-I1 (technical-seo.md)

Format: ledger:line | rule (short) | outcome

01-cla:64 | [MISSING] Templated metadata check: description restates title + stock CTA; same CTA on many pages = bulk job | ADDED → O7
01-cla:65 | [MISSING] Cross-page fact consistency on-site (prices, feature counts, dates, job titles, entity names across  | ADDED → C9
01-cla:126 | [MISSING] Hero image <200 KB, thumbnails <100 KB (hint) | ADDED → O5 size hints
01-cla:135 | [PARTIAL→MISSING] LocalBusiness: most specific subtype, geo to 5 decimals, openingHoursSpecification | ADDED → §5 LocalBusiness
01-cla:143 | [MISSING] `LegalService` not deprecated `Attorney` | ADDED → §5 rule 4
01-cla:158 | [MISSING] Long tasks: break main-thread work into <50 ms chunks (INP) | ADDED → §2 INP
01-cla:159 | [PARTIAL→MISSING] CLS causes: images without width/height, injected content, web-font swaps, ads/embeds withou | ADDED → §2 CLS
01-cla:161 | [MISSING] CrUX Dashboard shut down end of Nov 2025 → use CrUX Vis or the API | ADDED → §2 Data [VERIFY]
01-cla:162 | [MISSING] LCP subparts available in CrUX API since Feb 2025 release | ADDED → §2 Data + LCP subpart map
01-cla:174 | [PARTIAL→MISSING] Detect JSON-LD, Microdata and RDFa; prefer JSON-LD | ADDED → §5 JS block (Microdata/RDFa)
01-cla:175 | [MISSING] No placeholder text ("[Business Name]") in live markup | ADDED → §5 rule 6 BROKEN
01-cla:176 | [MISSING] Never invent Clip startOffset/endOffset | ADDED → §5 rule 2
01-cla:183 | [MISSING] News sitemaps: ≤1,000 `<news:news>` per file | ADDED → Sitemap rules
01-cla:184 | [MISSING] Sitemap index must not list another index (nested indexes not followed) | ADDED → Sitemap rules
01-cla:185 | [MISSING] Identical lastmod across a whole file = fake; low | ADDED → Sitemap rules
01-cla:186 | [MISSING] No session IDs/tokens in sitemap URLs; no duplicates across files | ADDED → T8
01-cla:204 | [PARTIAL] 9 categories incl. security headers | ADDED → T13
01-cla:224 | [MISSING] Hidden AI-directive text found on an audited site is a spam/integrity finding | ADDED → C10
01-cla:235 | [PARTIAL→MISSING] Trust signals: privacy policy, terms, corrections/update history, refund policy, secure chec | ADDED → C4
01-cla:241 | [MISSING] Back-button hijacking is a spam policy (announced 2026-04-13, enforced 2026-06-15) | ADDED → T30 [VERIFY]
01-cla:252 | [PARTIAL] Alt text 10-125 chars; decorative `alt=""` or role="presentation" | SKIPPED: 125-char alt hint is not a Google rule, low value
01-cla:255 | [MISSING] Freshness cadence: news hours/days, evergreen review yearly, service pages quarterly, product on spe | ADDED → C6
01-cla:269 | [MISSING] Page experience is a tie-breaker: matters most when content is comparable | ADDED → §2 intro
01-cla:273 | [MISSING] Soft navigations: on by default Chrome 151; CrUX experimental soft-nav LCP/INP/CLS (Sep 2026); no ra | ADDED → §2 Data soft navigations [VERIFY]
01-cla:275 | [MISSING] CLS: iframes/images without size, content injected above, font swaps (font-display + preload), ads w | ADDED → §2 CLS (merged)
01-cla:276 | [MISSING] INP: long tasks <50 ms, debounce handlers, avoid layout thrashing / sync XHR | ADDED → §2 INP
01-cla:280 | [MISSING] Mobile-first indexing complete; mobile version must carry the same primary content, structured data  | ADDED → T28
01-cla:383 | [MISSING] `Attorney` deprecated by schema.org → LegalService + Person | ADDED → §5 rule 4 (dup of #5)
01-cla:384 | [MISSING] Required: name, address (PostalAddress); recommended geo (≥5 decimals), openingHoursSpecification, t | ADDED → §5 LocalBusiness (department/menu/servesCuisine: Restaurant line already IN)
01-cla:385 | [MISSING] SAB `areaServed` with named places + `sameAs` Wikidata (schema.org, not a Google-listed property) | ADDED → §5 Service
01-cla:398 | [MISSING] One LocalBusiness per location page with its own `@id`, linked to the Organization | ADDED → §5 LocalBusiness + Organization
01-cla:406 | [MISSING] WebApplication for browser SaaS (applicationCategory, offers, browserRequirements) | ADDED → §5 SoftwareApplication/WebApplication
01-cla:407 | [MISSING] Breadcrumb rich result desktop only since Jan 2025 | ADDED → §5 BreadcrumbList [VERIFY]
01-cla:408 | [MISSING] Event rich results only for public, physically held events (since 2025-06-05) | ADDED → §5 Event [VERIFY]
01-cla:409 | [MISSING] VideoObject: `creator` recommended; `interactionStatistic` only with real counts | ADDED → §5 VideoObject [VERIFY]
01-cla:410 | [MISSING] DiscussionForumPosting for forum threads | ADDED → §5 DiscussionForumPosting
01-cla:411 | [MISSING] Education Q&A / Quiz (Flashcard) is an active rich result | ADDED → §5 Education Q&A
01-cla:416 | [MISSING] Product Certification markup (Apr 2025), LoyaltyProgram / member pricing (Jun 2025), Organization-le | ADDED → §5 Product + Organization [VERIFY]
01-cla:417 | [MISSING] `returnPolicyCountry` required in MerchantReturnPolicy (Mar 2025) | ADDED → §5 Product
01-cla:461 | [PARTIAL→MISSING] P0: accessible names/roles, nothing interactive hidden from the a11y tree; CLS ≤ 0.1; primar | ADDED → §2 Accessibility basics
01-cla:501 | [MISSING] robots.txt 429: Google treats it like a server error (not "no file") | SKIPPED: already IN T4 (correction done earlier)
01-cla:588 | [PARTIAL→MISSING] IndexNow reaches Bing, Naver, Seznam.cz, Yandex, Yep (and Amazon); Google does not use it | ADDED → §1 notes IndexNow
01-cla:603 | [MISSING] Every post within 2 clicks of the pillar | ADDED → link plan step 5
01-cla:669 | [MISSING] Hidden-text check: inline/attribute hiding (hidden, aria-hidden, display:none, opacity:0, font-size: | ADDED → C10
01-cla:723 | [PARTIAL→MISSING] page_checks.py: title 30/60, meta 120/160, URL >100 chars, HTML >2 MB, thin <200 words, DOM  | ADDED → §2 DOM depth + O11 query cue; SKIPPED URL>100 chars (Google sets no limit) and term-ratio thresholds (unsourced)
01-cla:724 | [MISSING] page_checks: duplicate title/meta/canonical tags in one document; meta-refresh redirect (use 301/308 | ADDED → O7 / T6 / O13 / O4
01-cla:725 | [MISSING] page_checks: skip word counts for unspaced scripts (zh, ja, th, lo, km, my) when >30% of letters | ADDED → C7
01-cla:727 | [PARTIAL→MISSING] transport_check.py: cert expired / hostname mismatch / not yet valid = critical; untrusted = | ADDED → T13
01-cla:728 | [MISSING] HSTS preload needs max-age ≥ 31,536,000, includeSubDomains, preload | ADDED → T13
01-cla:737 | [PARTIAL] sitemap_discovery.py: gzip sitemaps inflated under 50 MiB cap; cross-host Sitemap: lines allowed by  | ADDED → T8 cross-host
02-cla:10 | [MISSING] Discover sitemap via robots `Sitemap:` lines + common paths before calling it missing; report stale  | ADDED → Sitemap rules
02-cla:13 | [MISSING] No manual crawl-rate control since Jan 2024; Googlebot auto-backs off on 5xx/slow; influence via sit | ADDED → §1 notes crawl rate
02-cla:15 | [MISSING [VERIFY]] AMP: no ranking advantage; since 2026-07-01 Google sends users to publisher-hosted AMP URLs | ADDED → §1 notes AMP [VERIFY]
02-cla:23 | [MISSING] Index bloat / crawl budget matters mainly >10k pages | ADDED → §1 notes crawl budget (Google thresholds used instead of >10k)
02-cla:24 | [MISSING] TLS cert valid, covers host + www; expiring within 14 days = High, expired = Critical | ADDED → T13
02-cla:25 | [MISSING] Security headers (CSP, HSTS, XFO, XCTO, Referrer-Policy) are security/trust, not ranking; HTTPS is a | ADDED → T13
02-cla:26 | [MISSING [VERIFY]] Back-button hijacking (history.pushState/replaceState trapping, incl. third-party ad script | ADDED → T30 (new ID, not T25 which was taken)
02-cla:29 | [MISSING] Trailing-slash consistency | ADDED → T5
02-cla:31 | [MISSING] Mobile-first: mobile version not strictly required; real risk is content parity (content, robots met | ADDED → T28
02-cla:32 | [MISSING] Intrusive interstitials / standalone consent-redirect pages / ad density are page-experience negativ | ADDED → §2 Mobile
02-cla:33 | [MISSING] "Read more" deep links: key content visible on load, no scroll hijack, keep hash fragments | SKIPPED: already IN (§1 notes Read more)
02-cla:34 | [MISSING] Page Experience report removed from GSC; only CWV feeds ranking directly | SKIPPED: "only CWV feeds ranking" conflicts with Google page-experience docs; tie-breaker line added instead
02-cla:68 | [MISSING [VERIFY]] Search Console "Search generative AI" control (include/exclude/inherit, 2026-08-31) governs | ADDED → C8 [VERIFY]
02-cla:130 | [MISSING] Web Risk / Safe Browsing flags can explain deindexing | ADDED → T29
02-cla:132 | [MISSING (minor)] `round_trip_time` replaced `effectiveConnectionType` in CrUX (Feb 2025) | ADDED → §2 Data
02-cla:145 | [MISSING] CrUX LCP subpart metrics (Jan 2025): image TTFB, load delay, load duration, render delay | ADDED → §2 Data + subpart map
02-cla:146 | [MISSING (minor)] CrUX History: "NaN" densities and null p75 in ineligible weeks | SKIPPED: already IN §2
02-cla:193 | [MISSING] Product/Offer required for merchant listings: name, image, offers; Offer (not AggregateOffer); price | ADDED → §5 Product
02-cla:194 | [MISSING] price is a number string without symbol; availability full schema.org URL; ISO 4217 currency; brand. | ADDED → §5 Product
02-cla:225 | [MISSING] Script subtags: zh-Hans / zh-Hant, zh-Hans-US valid | ADDED → §1b
02-cla:226 | [MISSING (examples)] Invalid: `eng`, `jp`, `en-uk`, `EU`, `UN`, `es-LA`, region alone (`be` = Belarusian) | ADDED → §1b
02-cla:227 | [MISSING] Signal heuristic ccTLD > hreflang > server location > address/currency; hreflang is a hint | ADDED → §1b
02-cla:228 | [MISSING] Google ignores geo meta tags; GSC International Targeting report removed 2022 | ADDED → §1b
02-cla:230 | [MISSING] Cross-domain hreflang works; verify both properties; sitemap method suits it | ADDED → §1b
02-cla:231 | [MISSING] Sitemap hreflang: xhtml namespace; every `<url>` lists all alternates incl. itself | ADDED → §1b
02-cla:240 | [MISSING [VERIFY]] June 2025: Google dropped robots-block advice for auto-translated pages; judge case by case | ADDED → §1b
02-cla:241 | [MISSING] Alternates whose body is identical except chrome = untranslated (critical) | ADDED → §1b
02-cla:242 | [MISSING (partial)] `<html lang>` vs body language mismatch; missing lang; `inLanguage` absent/wrong | ADDED → O10 + §1b parity
02-cla:248 | [MISSING] Parity: page exists in every declared language; title/meta/schema localised; no English left in nav/ | ADDED → §1b
02-cla:249 | [MISSING] Currency/unit mismatch (USD on € page) and wrong-jurisdiction legal refs = High | ADDED → §1b
02-cla:262 | [MISSING] Judge served format (Accept header + magic bytes, `Vary: Accept`), not URL extension | ADDED → O5
02-cla:263 | [MISSING (template)] `<picture>` AVIF → WebP → JPEG fallback | ADDED → O5
02-cla:264 | [MISSING] `srcset` + `sizes` responsive images | ADDED → O5
02-cla:268 | [MISSING] JS lazy-loaders (data-src) intentionally drop `loading`; but images only in data-src are invisible w | ADDED → O5
02-cla:270 | [MISSING] IPTC Creator/Credit/Copyright shown in Google Images; IPTC keywords and EXIF ignored | ADDED → O5
02-cla:271 | [MISSING] Licensable badge: ImageObject `license` + `acquireLicensePage`, or IPTC Web Statement of Rights / Li | ADDED → §5 image line
02-cla:281 | [MISSING (minor)] og:image:width / height / alt tags alongside og:image | ADDED → O9
02-cla:311 | [MISSING] LocalBusiness: required name + address; `geo` ≥5 decimal places; `priceRange` <100 chars; openingHou | ADDED → §5 LocalBusiness
02-cla:336 | [MISSING] Meta refresh redirect | ADDED → T6
02-cla:337 | [MISSING] Placeholder text (lorem ipsum) on live page | ADDED → O13
02-cla:340 | [MISSING (low)] Missing doctype/charset, frames, deprecated tags | ADDED → O10 / O13
02-cla:368 | [MISSING] Publisher: correction policy, editorial process, fact-checking, conflict disclosures | ADDED → C4
02-cla:369 | [MISSING [VERIFY]] Google News: no manual applications since March 2025; inclusion automatic | ADDED → §1 notes Discover [VERIFY]
02-cla:370 | [MISSING (partial)] Site reputation abuse risk for hosted third-party sections (coupons, reviews) | ADDED → T31
02-cla:388 | [MISSING] Templated metadata measured separately from body | ADDED → T31 [VERIFY]
02-cla:393 | [MISSING [VERIFY]] Site reputation abuse EEA split (2026-08-30) | ADDED → O7
02-cla:442 | [MISSING] Emergency crawl slow-down: 500/503/429 with Retry-After, short term only | ADDED → §1 notes crawl rate
02-cla:443 | [MISSING] UGC: noindex (or robots block) link-shared pages by default | ADDED → T24
02-cla:444 | [MISSING] Sitemaps: nested sitemap index unsupported; HTML sitemaps can't be submitted | ADDED → Sitemap rules
02-cla:465 | [IN (file) / MISSING (index)] 50,000 URLs / 50 MB per file; index ≤50,000 sitemaps; nested index not allowed | ADDED → Sitemap rules
02-cla:466 | [IN (accurate) / MISSING (definition)] lastmod = last significant change (main content, structured data, links | ADDED → Sitemap rules
02-cla:467 | [MISSING] All-identical lastmod across a large file = suspicious | ADDED → Sitemap rules
02-cla:468 | [MISSING (partial)] Duplicates, session IDs/tokens in URLs, cross-host URLs | ADDED → T8
02-cla:471 | [MISSING] Image sitemap: only `<image:image>` + `<image:loc>`, ≤1,000 images per `<url>`; caption/title/geo/li | ADDED → Sitemap rules
02-cla:472 | [MISSING] Video sitemap required: thumbnail_loc, title, description, content_loc or player_loc | ADDED → Sitemap rules
02-cla:473 | [MISSING] News sitemap: ≤1,000 `<news:news>` per file; articles from last 2 days; publication name/language, p | ADDED → Sitemap rules
02-cla:481 | [MISSING (partial)] Consensus bands: >60% strong, 40-60% mixed, <40% fragmented (differentiation chance) | ADDED → C1
02-cla:482 | [MISSING] Mismatch severity: blog vs product/tool/local SERP = Critical; blog vs comparison = High; product vs | ADDED → C1
02-cla:494 | [MISSING → baseline WRONG] agentic_check: robots.txt 429 = inconclusive; Google treats 429 like 5xx, other 4xx | SKIPPED: already fixed (T4 + check_indexable.py)
02-cla:496 | [MISSING (heuristic)] render_page js_gap: rendered-only words ≥30% and ≥25 words, or rendered-only links ≥30%  | ADDED → T11
02-cla:500 | [MISSING] parasite_risk: per-subfolder third-party bylines ("Sponsored", "Partner Content", "Brand Studio"), a | ADDED → T31
02-cla:501 | [MISSING (heuristic)] metadata_template: site risk high ≥30% templated pairs, medium ≥10% | ADDED → O7
02-cla:503 | [MISSING] transport_check: cert expired Critical, ≤14 days High, HSTS max-age ≥31536000 for preload | ADDED → T13
03-dig:16 | [MISSING] Security headers: HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy | ADDED → T13 (info, not §2)
03-dig:17 | [MISSING] Check for exposed sensitive files (`/.env`, `/.git/`, `wp-config.php`) | ADDED → T13
03-dig:18 | [MISSING] Mobile parity: same content, links, structured data and meta on mobile as desktop (mobile-first inde | ADDED → T28
03-dig:24 | [MISSING] Hreflang via XML sitemap above ~20 versions/page | ADDED → §1b methods (heuristic)
03-dig:34 | [MISSING] Preload a late-discovered LCP image (`<link rel="preload" as="image">`), and don't make the LCP imag | ADDED → §2 LCP load delay
03-dig:36 | [MISSING] Responsive images: `srcset` + `sizes`; `<picture>` AVIF→WebP→JPEG fallback | ADDED → O5
03-dig:37 | [MISSING] Compression quality 75-85 for JPEG/WebP | ADDED → O5 hint
03-dig:39 | [MISSING] INP: long tasks > 50 ms; break with `scheduler.yield()`/`setTimeout`, move heavy work to web workers | ADDED → §2 INP
03-dig:42 | [MISSING] CLS fixes: width/height or `aspect-ratio`, reserve `min-height` for ads/embeds/banners, overlay (fix | ADDED → §2 CLS
03-dig:43 | [MISSING] CLS = largest session window (≤5 s, 1 s gaps); user-initiated shifts within 500 ms excluded | ADDED → §2 CLS definition
03-dig:45 | [MISSING] RUM with the `web-vitals` JS library when CrUX has no data | ADDED → §2 Data RUM
03-dig:49 | [MISSING] Self-host and subset fonts, preload critical woff2 | ADDED → §2 fix order 4
03-dig:58 | [MISSING] Never Disallow CSS/JS needed for rendering | ADDED → T3
03-dig:61 | [MISSING] robots.txt size limit 500 KiB, rules past it ignored | ADDED → T4
03-dig:62 | [MISSING] GSC robots.txt report replaced the robots.txt Tester | ADDED → T3 How
03-dig:63 | [MISSING] Sitemap index ≤ 50,000 sitemaps; gzip OK | ADDED → Sitemap rules
03-dig:65 | [MISSING] Segment sitemaps by content type to read GSC indexing per section | ADDED → Sitemap rules
03-dig:67 | [MISSING] Image sitemap (`image:loc`, up to 1,000 images per URL) | ADDED → Sitemap rules
03-dig:68 | [MISSING] Video sitemap needs `thumbnail_loc`, `title`, `description`, `content_loc` or `player_loc` | ADDED → Sitemap rules
03-dig:69 | [MISSING] News sitemap: articles < 2 days old, publication/name/language, publication_date, title; 1,000 URLs  | ADDED → Sitemap rules
03-dig:71 | [MISSING] Crawl budget only matters for 1M+ URLs changing weekly, 10k+ changing daily, or many "Discovered – c | ADDED → §1 notes crawl budget
03-dig:74 | [MISSING] Crawl traps: session IDs, infinite calendars, sort/filter params | ADDED → T25
03-dig:75 | [MISSING] Planned downtime: 503 (+ Retry-After), not 200/404; 500/503/429 slow crawling | ADDED → §1 notes crawl rate
03-dig:76 | [MISSING (links, hash) / IN (status)] JS: two-wave render; links must be `<a href>`; no `#/` hash routes (Hist | ADDED → T26 + JS gotchas
03-dig:91 | [MISSING / IN] Multiple canonical tags → Google ignores all; canonical only honoured in `<head>` | ADDED → T10
03-dig:92 | [MISSING] Canonical via HTTP `Link: <url>; rel="canonical"` for PDFs | ADDED → T10
03-dig:95 | [MISSING] Syndicated copies: ask partners to `noindex` (or canonical + link back) | ADDED → §1 notes syndication
03-dig:96 | [IN (snippet ones) / MISSING (`max-image-preview:large`)] Meta robots directive list (noindex, nosnippet, max- | SKIPPED: already IN (Discover note)
03-dig:98 | [MISSING] Removals tool hides a URL ~6 months; must pair with noindex/404/410 | ADDED → §1 notes Removals
03-dig:99 | [MISSING] "Remove outdated content" tool for stale snippets of others' pages | ADDED → §1 notes Removals
03-dig:101 | [MISSING] Page-indexing reasons table: "Crawled – not indexed" = quality/value; "Discovered – not indexed" = c | ADDED → §1 notes page-indexing reasons
03-dig:103 | [MISSING] Index bloat if GSC indexed count > 1.5× sitemap URLs | ADDED → §1 notes index bloat (heuristic)
03-dig:106 | [MISSING] Sitemap ping endpoint shut down 2023; submit in GSC + robots.txt `Sitemap:` | ADDED → Sitemap rules
03-dig:117 | [MISSING] Trailing slash: pick one, 301 the other; also `index.html` → `/` | ADDED → T5
03-dig:137 | [MISSING] ccTLD vs subdomain vs subdirectory decision (subdirectory default; ccTLD for separate entities) | ADDED → §1b Structure
03-dig:140 | [MISSING] Script subtags `zh-Hans` / `zh-Hant` valid | ADDED → §1b
03-dig:162 | [MISSING [VERIFY]] VideoObject `creator` property (24 Sep 2026); review-snippet guideline vs fake/undisclosed  | ADDED → §5 VideoObject creator [VERIFY]; review part SKIPPED: already IN
03-dig:172 | [MISSING] hreflang `href` must be absolute (fully qualified) URLs | ADDED → §1b
03-dig:173 | [MISSING] No two annotations with the same code pointing to different URLs | ADDED → §1b
03-dig:175 | [MISSING] Language coverage matrix: pages × codes, pass/warn/gap; flag stale codes for dropped markets | ADDED → §1b checks
03-dig:184 | [MISSING] Redirect targets must return 200 (not 4xx/5xx); no http→https→http bounce | ADDED → T6
03-dig:194 | [MISSING] Flag fake lastmod: all URLs share one date | ADDED → Sitemap rules
03-dig:198 | [MISSING] Absolute URLs, UTF-8, entity-escape `& ' " < >` | ADDED → Sitemap rules
03-dig:208 | [MISSING] File-size tiers: thumb <50 KB (>200 critical), content <100 KB (>500), hero <200 KB (>700) | ADDED → O5 hints; SKIPPED "critical" tiers (not Google)
03-dig:209 | [MISSING] `decoding="async"` on non-LCP images, never on the LCP image | ADDED → §2 fix order 1
03-dig:213 | [MISSING] Sort image fixes by bytes saved | ADDED → O5
03-dig:226 | [MISSING / IN] Certification replaced EnergyConsumptionDetails (Apr 2025); SpecialAnnouncement retired | ADDED → §5 Product [VERIFY]
03-dig:227 | [MISSING (DiscussionForumPosting, Clip/SeekToAction, BroadcastEvent)] Supported: DiscussionForumPosting, Clip, | ADDED → §5 VideoObject/Discussion; Course/Dataset already IN
03-dig:248 | [MISSING (GSC report watch)] Validate (schema.org validator + Rich Results Test), then watch GSC Enhancements  | ADDED → §5 intro (GSC watch)
03-dig:254 | [MISSING] Title test: pages >100 clicks/week, 4-week baseline, 4-week test, chi-squared p<0.05, keep if CTR +1 | ADDED → Title rewrites as hint; SKIPPED chi-squared p<0.05 (false precision on GSC data)
03-dig:255 | [IN / MISSING] Never block CSS/JS; always `Sitemap:` line | ADDED → T3
03-dig:282 | [MISSING] Simplified vs Traditional are different markets, not a font swap | ADDED → §1b
03-dig:429 | [MISSING] Locator anti-patterns: JS-only, `#fragment` URLs, iframe locator, ZIP-gated list, all locations cano | SKIPPED: verticals.md (other integrator)
03-dig:431 | [MISSING] Schema: Organization `subOrganization` ↔ each location's LocalBusiness subtype with `parentOrganizat | ADDED → §5 Organization subOrganization
03-dig:436 | [MISSING] Multi-country: own GBP per country, ccTLD/subfolder, local directories (Yell, PagesJaunes, Das Telef | SKIPPED: verticals.md (other integrator); hreflang in §1b
03-dig:598 | [MISSING] Site trust pages: editorial policy and corrections policy | ADDED → C4
03-dig:660 | [MISSING] Title formulas: "[A] vs [B]: [Differentiator] ([Year])", "[N] Best [A] Alternatives in [Year] (Free  | ADDED → Title rewrites
03-dig:844 | [MISSING] Capture server HTML with `curl -L URL > page.html`; a browser "Save as" saves the post-JS DOM | ADDED → T11 How
03-dig:1105 | [MISSING] Local: Service + `areaServed` (GeoCircle for radius service areas) | ADDED → §5 Service
03-dig:1133 | [MISSING] EnergyConsumptionDetails replaced by Certification markup (April 2025) for merchant listings | ADDED → §5 Product [VERIFY] (replacement, not retired)
04-bey:39 | [MISSING] Challenge detection via documented `cf-mitigated: challenge` response header | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:46 | [MISSING] Fetch elapsed time is not TTFB or a CWV | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:132 | [MISSING] Crawl traps: filter/search parameters, infinite calendar/tag/page combinations | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:133 | [MISSING] Important links are crawlable `<a href>`, not JS click handlers | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:137 | [MISSING] Measurement foundation: GA4, GSC verified, conversion events (form, tel:, WhatsApp, booking), GBP UT | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:147 | [MISSING] Page-specific CTA label ("Book dental implant consultation"), not "Submit"/"Learn more"; trust proof | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:153 | [MISSING] YMYL page needs reviewer credential, "reviewed by" + last-reviewed date, disclaimer, risks, alternat | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:173 | [MISSING] LocalBusiness fields: name, address, telephone, url, geo, openingHoursSpecification, priceRange, ima | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:174 | [MISSING] Course: provider, instructor, courseMode, hasCourseInstance; only real course pages | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:177 | [MISSING] `mainEntityOfPage`/schema `url` = canonical URL | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:301 | [MISSING] Soft-404 content screen: 200 page whose title/H1 starts "404"/"page not found" and main text ≤100 wo | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:303 | [MISSING low] Duplicate main-text hash across URLs | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
04-bey:356 | [MISSING] IndexNow HTTP 200 = "received", not "indexed" | SKIPPED: already IN (integrated earlier: T15/§2/T25/T26/T27/O12/C3/§5/T7/O7/notes)
05-mar:14 | [MISSING] Crawl budget (large sites): parameters, facets, infinite scroll needs paginated fallback, no session | ADDED → T25 + T17
05-mar:15 | [MISSING] Trailing-slash consistency across links/canonicals/sitemap | ADDED → T5
05-mar:17 | [MISSING] Mobile: same content as desktop (mobile-first indexing parity), no separate m. site | ADDED → T28
05-mar:18 | [MISSING (low)] HSTS header (bonus); valid SSL cert | ADDED → T13
05-mar:21 | [IN-WRONG] x-default is recommended, not required | ADDED → §1b (correction 11: x-default recommended)
05-mar:22 | [MISSING] `<xhtml:link>` children don't count toward 50k; plan 2k-5k URLs/file with full hreflang (50 MB bites | ADDED → Sitemap rules (heuristic)
05-mar:23 | [MISSING] hreflang only on pages with wrong-language traffic; Bing treats hreflang as weak → add `<html lang>` | ADDED → §1b Bing line; SKIPPED "hreflang only on pages with wrong-language traffic" (conflicts with Google localized-versions)
05-mar:24 | [MISSING] Canonical URL must be inside the hreflang set or hreflang is ignored | ADDED → §1b
05-mar:25 | [MISSING] Next.js `alternates.languages` omits the self `<xhtml:link>`; add it explicitly | ADDED → §1b [VERIFY]
05-mar:26 | [MISSING] Locale in subdirectories; `?lang=` params not recommended; never hide locale from URL (next-intl `lo | ADDED → §1b Structure
05-mar:28 | [MISSING (low)] GSC International Targeting report deprecated | ADDED → §1b
05-mar:29 | [MISSING] AI translation not spam per se; translate main content not just chrome; thin locales drag site; don' | ADDED → §1b parity
05-mar:44 | [MISSING] Same-language regional duplicates (example.de vs .com/de) may share one preferred canonical; Google  | ADDED → §1b
05-mar:46 | [MISSING] Root `/` should be x-default when locales are prefixed | ADDED → §1b x-default
05-mar:47 | [MISSING (low)] Split sitemaps by content type, not locale | ADDED → Sitemap rules
05-mar:49 | [MISSING] Crawl budget only matters at 1M+ pages or 10k+ changing daily | ADDED → §1 notes crawl budget
05-mar:50 | [MISSING (low)] Locale signals: local address/phone, currency, local links, GBP | ADDED → §1b Structure
05-mar:59 | [MISSING] Title pattern table by page type (product, pricing, X vs Y: deciding difference, alternatives N+year | ADDED → Title rewrites
05-mar:60 | [MISSING] Only use "free", a year or a number if the page delivers; don't change slug to chase year | ADDED → O1 / O4
05-mar:74 | [MISSING] New-page launch checklist (3+ inlinks, unique title/meta, H1, self-canonical, sitemap, schema, serve | ADDED → New-page launch checklist
05-mar:92 | [MISSING] LocalBusiness rich result requires an address; areaServed alone doesn't qualify; never mark up a hid | ADDED → §5 LocalBusiness
05-mar:163 | [MISSING] YMYL domain tactics: "last reviewed" date, jurisdiction stated, educational-not-advice disclaimer, v | ADDED → C3 / C6
05-mar:271 | [MISSING] Subfolder over subdomain (Google ranks neither higher, but subfolder inherits internal links/structu | ADDED → §1b Structure
05-mar:276 | [MISSING (low)] Separate sitemaps by page type | ADDED → Sitemap rules
05-mar:290 | [MISSING] SoftwareApplication rich result needs name, offers.price and aggregateRating **or** review | ADDED → §5 SoftwareApplication
05-mar:291 | [MISSING (low)] Event online: `eventAttendanceMode` Online + `VirtualLocation` url; `eventStatus` | ADDED → §5 Event
05-mar:301 | [MISSING (low)] Breadcrumbs mirror URL path; every segment linked except current page | ADDED → §5 BreadcrumbList
05-mar:304 | [MISSING] Nav links must be crawlable HTML `<a href>`, not JS-only nav (Google link best practices) | ADDED → T26
05-mar:307 | [MISSING] Reverse-proxy subpath checklist: canonical/sitemap/OG show main domain; route assets; noindex the or | ADDED → §1 notes reverse proxy
05-mar:439 | [MISSING] `canonical_conflict` (HTML vs header targets differ), `canonical_multiple`, `canonical_outside_head` | ADDED → T10
05-mar:441 | [MISSING] `soft_authentication_gate`: 200 response that is a login form; protected URLs should 401/403 and sta | ADDED → T7
05-mar:442 | [MISSING] `crawl_single_page_reach`: no crawlable `<a href>` on start page and no sitemap → crawl covered 1 pa | ADDED → T26
05-mar:447 | [MISSING (low)] `broken_external_link` medium | ADDED → O6
05-mar:450 | [MISSING] `query_coverage_missing`: top GSC query terms absent from title/description/H1/body — review cue onl | ADDED → O11
05-mar:451 | [MISSING (low)] `duplicate_content` (same main content across URLs) | SKIPPED: already IN O7
05-mar:452 | [MISSING (low)] `nofollow` in meta robots on important pages blocks discovery | ADDED → T2
05-mar:456 | [IN-WRONG] `hreflang_x_default_missing` severity **low** | ADDED → §1b x-default
05-mar:457 | [IN-WRONG (script)] Robots meta `none` = noindex + nofollow; UA-scoped meta/X-Robots-Tag (`googlebot:` prefix) | ADDED → T2 (script part done per CORRECTIONS 19)
05-mar:459 | [MISSING] Indexing label tree: 404/410 **blocked by robots.txt** → Google can't see the 404 to drop it (fix: a | ADDED → T3 robots-blocked 404; label tree SKIPPED: measure.md §3 (other integrator)
05-mar:496 | [MISSING] Never robots-block CSS/JS/static resources needed for rendering | ADDED → T3
05-mar:514 | [MISSING] LCP subpart → fix map: late discovery → put in initial HTML + fetchpriority, preload **only** if tra | ADDED → §2 subpart map
05-mar:515 | [MISSING] INP phases: input delay (long tasks before handler → split tasks, delay third parties) / processing  | ADDED → §2 INP
05-mar:516 | [MISSING] CLS: reserve space for images (width/height or aspect-ratio), ads, embeds; never insert banners/cons | ADDED → §2 CLS
05-mar:517 | [MISSING (low)] Field improvement only claimed after new CrUX/RUM visits (28-day window) | ADDED → §2 Data
05-mar:526 | [MISSING (verify)] Google announced CrUX field data will be removed from the PSI API → query the CrUX API dire | SKIPPED: already IN; PSI host updated
05-mar:527 | [MISSING] Lab decisions: ≥3 equivalent runs, report median + range, record URL/state/tool version/viewport/thr | ADDED → §2 Data lab runs
05-mar:528 | [MISSING] Field/lab reconciliation: poor+poor = reproducible; poor field + good lab = local run missed real co | ADDED → §2 Data field vs lab
05-mar:590 | [MISSING (low)] Login-walled content isn't indexed; if gating, SSR a teaser (first paragraph, key numbers) | ADDED → T7
05-mar:591 | [MISSING] **CSR bailout trap**: SSR frameworks can silently fall back to client rendering (Next.js `useSearchP | ADDED → JS gotchas CSR bailout
05-mar:592 | [MISSING (low)] Sitemap must include every detail page; adding a new content type includes adding it to the si | ADDED → T8 / Sitemap rules
05-mar:597 | [MISSING (low)] No disclaimers inside meta descriptions | ADDED → O2
05-mar:643 | [MISSING] Naver Search Advisor (searchadvisor.naver.com): verify, submit sitemap, allow `Yeti` in robots.txt,  | ADDED → §1b Non-Google markets
05-mar:653 | [MISSING (low)] Thin tag/category/pagination listings (<3 posts) noindexed unless grown into hubs | ADDED → C7 (heuristic)
05-mar:654 | [MISSING (low)] RSS/Atom feed as crawler + IndexNow trigger input | ADDED → §1 notes IndexNow
06-loc:197 | [MISSING] hreflang is a signal, not a directive | ADDED → §1b
06-loc:198 | [MISSING] URL structure: ccTLD strongest signal; subfolder usual default; subdomain more like separate site; p | ADDED → §1b
06-loc:200 | [MISSING] Region code alone is invalid | ADDED → §1b
06-loc:202 | [MISSING] Translate titles, meta, headings, alt, schema text, nav; machine translation only with fluent review | ADDED → §1b
06-loc:204 | [IN (no redirect) / MISSING (banner)] No IP/language auto-redirects; show a suggestion banner instead | ADDED → §1b
06-loc:205 | [MISSING (first half)] Google detects language from visible content, not `lang`; still set `<html lang>` | ADDED → §1b
06-loc:206 | [MISSING] Checks: crawler hreflang report, URL Inspection spot-check, GSC by country | ADDED → §1b
06-loc:325 | [MISSING] Trust check: Trust Signals RAG (named team, credentials, reviews, detailed About / generic stock / n | SKIPPED: page-quality.md (other integrator); C4 covers
06-loc:644 | [MISSING] PSI 240 QPM / 25,000 QPD; CrUX API 150 QPM | ADDED → §2 Data quotas [VERIFY]
06-loc:680 | [MISSING] `nofollow`, `ugc`, `sponsored` are hints, not directives | ADDED → T24
06-loc:728 | [MISSING] LocalBusiness review markup is only for sites reviewing OTHER businesses; `aggregateRating` on a pro | ADDED → §5 Review snippets
06-loc:744 | [MISSING] No word repeated 3+ times in a title (stuffing flag) | ADDED → O1
06-loc:749 | [MISSING] Meta description accurate: no claim absent from the page | ADDED → O2
06-loc:752 | [MISSING] No `.html`/`.php` extension in URLs; folder = root keyword only; folders are for organisation (Googl | ADDED → O4; SKIPPED "no .html extension" (Google: extension irrelevant)
06-loc:753 | [MISSING] Drop stop words only if the slug still reads naturally | ADDED → O4
06-loc:766 | [MISSING] Fragments (`#x`) count as the same URL for the once-per-body rule | ADDED → O6
06-loc:767 | [MISSING] ~2-3 links max per short paragraph | ADDED → O6
06-loc:772 | [MISSING] Never the same alt on every image; vary alt by context | ADDED → O5
06-loc:773 | [MISSING] Images WebP/AVIF, target < ~100 KB, explicit width/height, lazy-load below the fold only | ADDED → O5
06-loc:775 | [MISSING] og:image absolute URL, 1.91:1 not square; og:title/og:description; twitter:title < 70 chars, twitter | ADDED → O9
06-loc:780 | [MISSING] No ALL CAPS, no excess punctuation in titles; location for local pages; brand last | ADDED → O1
06-loc:781 | [MISSING] Title rewrite output template + CMS steps (Yoast/Rank Math, Shopify, Squarespace) | ADDED → Title rewrites (CMS steps)
06-loc:782 | [MISSING] Wrong/invented schema can trigger a manual action; markup of invisible content is a manual-action ri | ADDED → §5 rule 2
06-loc:789 | [MISSING] Multiple page types on one page: one primary type + linked secondary, never competing top-level enti | ADDED → §5 rule 4
06-loc:790 | [MISSING] Schema deliverable: type line → JSON-LD → property table (REQUIRED/RECOMMENDED/Value/Source) → place | ADDED → §5 Schema deliverable
06-loc:795 | [MISSING] @id convention incl. `#primaryimage`, `#faq`, `#video-{n}` | ADDED → §5 rule 3
06-loc:797 | [MISSING] BreadcrumbList for posts: Home (1) → Category (2) → Post (3); no category → "Blog" | ADDED → §5 BreadcrumbList
06-loc:798 | [MISSING] ImageObject primary image: real width/height (positive integers), caption = alt, 1200x630 or 1920x10 | ADDED → §5 image line; SKIPPED fixed sizes (Google gives pixel minimums)
06-loc:799 | [MISSING] VideoObject from a YouTube embed: thumbnail `img.youtube.com/vi/{id}/hqdefault.jpg`, contentUrl/embe | ADDED → §5 VideoObject
06-loc:800 | [MISSING] Clusters: pillar Article `hasPart` spokes; spokes `isPartOf` pillar | ADDED → §5 Article (no Google feature)
06-loc:806 | [MISSING] Course list is still distinct from retired Course Info | SKIPPED: already IN (ItemList carousel line)
06-loc:825 | [MISSING] Credentials specific and verifiable ("audited 400+ sites" beats "seasoned expert"); one job title ac | ADDED → §4 Person
06-loc:827 | [MISSING] Author edge cases: author left → keep pages/attribution, update role; pseudonymous niche → consisten | ADDED → §4 Person edge cases
06-loc:832 | [MISSING] Spoke → pillar with pillar keyword anchor in first 3 paragraphs and again in conclusion; spoke total | ADDED → link plan step 5
06-loc:834 | [IN / MISSING] Floor 3+ relevant inlinks; "~1 link per 150 words" upper-bound hint | ADDED → O6
06-loc:835 | [MISSING] Related-post widgets and sitewide link blocks often hurt (leaky clusters) | ADDED → link plan step 2 (softened: not counted; "often hurt" unsourced)
06-loc:837 | [MISSING] Mine internal anchors from GSC queries the target already earns impressions for; never the same exac | ADDED → link plan step 3
06-loc:839 | [MISSING] Structure check "links Google may not follow": internal nofollow, buttons/scripts without `<a href>` | ADDED → T26
06-loc:840 | [MISSING] Starved money page: an old news post has more body inlinks than the service page | ADDED → link plan step 1
06-loc:842 | [MISSING] Link edge cases: exclude off-topic top-traffic donor; new target → measure indexing not clicks; mult | ADDED → link plan steps 2/6
06-loc:851 | [MISSING] Small CMS sites ~90% sound by default; calibrate; a clean crawl is reported as clean, don't manufact | ADDED → intro calibrate line
06-loc:860 | [MISSING] Quantify ("23 URLs, 412 inlinks affected") + one-sentence why per finding | ADDED → §1 severity classes
06-loc:864 | [MISSING] Sitemap auto-generated, submitted to GSC + Bing WMT; large sites add an HTML sitemap | ADDED → T8 + Sitemap rules
06-loc:870 | [MISSING] JS-injected links not reliably followed; keep nav and in-content links in HTML | ADDED → T26
06-loc:874 | [MISSING] hreflang set pointing at old URLs cancels the new ones | ADDED → §1b
06-loc:899 | [MISSING] Speed Index lab 3.4 s / 5.8 s | ADDED → §2 diagnostics table
06-loc:901 | [MISSING] Lighthouse ≥90 all four categories as lab target; GTmetrix fix High then Medium | ADDED → §2 Data (Lighthouse lab only); SKIPPED ≥90 target + GTmetrix (lab scores not pass/fail)
06-loc:902 | [MISSING] DevTools trace workflow: LCPBreakdown, CLSCulprits, RenderBlocking, network checks (render-blocking  | ADDED → §2 Fixes trace line
06-loc:903 | [MISSING] Accessibility: contrast 4.5:1 normal / 3:1 large, unnamed interactive elements, duplicate ARIA IDs | ADDED → §2 Accessibility
06-loc:905 | [MISSING] Quantify savings; never prioritise 0 ms items; say when results are good | ADDED → §2 Fixes trace line
06-loc:1294 | [MISSING] Label each property REQUIRED / RECOMMENDED with the source of its value (table) | ADDED → §5 Schema deliverable
06-loc:1308 | [MISSING] Fix order: broken required properties → missing high-value types (those still earning a search featu | ADDED → §5 rule 7
06-loc:1313 | [MISSING] Thin/template page: fix content before adding schema that claims more than the page delivers | ADDED → §5 rule 7
06-loc:1314 | [MISSING] Several products on one page: ItemList pointing to each product's own URL, or ProductGroup for varia | ADDED → §5 rule 4
06-loc:1320 | [MISSING] Default bundles: product = Product+Offer+BreadcrumbList; local = most specific LocalBusiness subtype | ADDED → §5 Default bundles
06-loc:1326 | [MISSING] Mixed page: primary type for main purpose, secondary as linked entity, no competing top-level types | ADDED → §5 rule 4 (dup)
07-loc:45 | [MISSING (verify)] "Control what you share" page: Search Console has a site-wide Search generative-AI control; | SKIPPED: already IN C8
07-loc:49 | [MISSING] Discover checklist: original, timely, non-clickbait titles, topic expertise, no special schema | SKIPPED: already IN Discover note
07-loc:50 | [MISSING] Discover images ≥1200 px wide, >300,000 px, 16:9 crop, `max-image-preview:large` | SKIPPED: already IN
07-loc:51 | [MISSING] Preferred Sources: domain/subdomain level, not ranking signal, Top Stories + AI badge, reader-trigge | SKIPPED: already IN
07-loc:55 | [MISSING (verify)] Back-button hijacking: flag only observed deceptive behaviour, not History API use | ADDED → T30 (merged with observed-only rule)
07-loc:56 | [MISSING] "Read more" deep-link section must be immediately visible, keep hash, no forced scroll reset | SKIPPED: already IN
07-loc:73 | [MISSING (minor)] PSI canonical host pagespeedonline.googleapis.com; CrUX in PSI may be removed → use CrUX API | ADDED → §2 Data PSI host
07-loc:75 | [MISSING] History may contain "NaN" densities / null p75 for ineligible weeks: skip them | SKIPPED: already IN
07-loc:98 | [MISSING (minor)] CWV report: p75 + good/NI/poor distribution % per metric | SKIPPED: already IN
07-loc:127 | [MISSING (minor)] Don't assert a crawler byte limit unless that crawler documents one | SKIPPED: already IN
07-loc:146 | [MISSING] ImageObject primary image, real dimensions, caption ≈ alt | ADDED → §5 image line caption≈alt
07-loc:149 | [MISSING] Escape `<` as `<` as well as `</` | ADDED → §5 rule 5 (correction 16; the \u003c had been lost in the file, restored)
07-loc:207 | [MISSING (minor)] WordPress Permalinks → Post name | SKIPPED: already IN O4
07-loc:264 | [MISSING] Trust indicators incl. editorial policy page | SKIPPED: already IN C4
07-loc:308 | [MISSING (minor)] twitter:title ≤70 chars, twitter:description ≤200 chars | SKIPPED: already IN O9
08-loc:168 | [MISSING] Per question, build the page type that is already **cited** (listicle, category, comparison, article | ADDED → C1
08-loc:440 | [MISSING] `<meta charset>` present | ADDED → O10
08-loc:443 | [MISSING] Internal links use the clean URL form the host serves (no `.html` when the host strips it) | SKIPPED: migrations-logs.md (other integrator); T21 covers
08-loc:447 | [MISSING] Title keyword stuffing: same word 3+ times in the title | ADDED → O1
08-loc:509 | [MISSING] Head-script "SEO on autopilot" tools (Seona, OTTO) are helpers not strategy | ADDED → JS gotchas head-script tools
08-loc:516 | [IN / MISSING] scaling: one shared template; avg of top 3 (skip Reddit); 2-4 images; 2-3 external links | SKIPPED: content.md (other integrator)
08-loc:533 | [MISSING] onpage: ≤2-3 links per short paragraph; never raw URLs as anchor text | ADDED → O6
08-loc:534 | [MISSING] onpage: never the same alt text on every image | ADDED → O5
08-loc:540 | [MISSING] technical: HTML sitemap page for large sites (users) | ADDED → Sitemap rules HTML sitemap
08-loc:564 | [IN / MISSING] Author page: positioning line, specific verifiable credentials ("audited 400+ sites" > "seasone | ADDED → §4 Person
08-loc:568 | [MISSING] No real human author → name a real involved person or build organisational authority; fake personas  | ADDED → §4 Person
08-loc:569 | [MISSING] Solo founder: about page and author page can be one page | ADDED → §4 Person
08-loc:570 | [MISSING] Pseudonymous niches (finance, security): a consistent pseudonymous entity with real work beats a fak | ADDED → §4 Person
08-loc:571 | [MISSING] Author left: keep their pages live with work attributed; deleting authors deletes earned trust | ADDED → §4 Person
08-loc:634 | [MISSING] Owner can record themselves answering and paste the transcript | SKIPPED: content.md (other integrator)
08-loc:766 | [MISSING] Orphans: allow URL variants (slash, redirect, canonical) before calling a page orphaned; capped/bloc | ADDED → T14
08-loc:767 | [MISSING] Internal nofollow and non-`<a href>` "links" (buttons, JS click handlers) aren't reliably followed | ADDED → T26
08-loc:768 | [MISSING] Large ecommerce: plan at category level; flag template links (breadcrumbs, related categories, menu) | ADDED → link plan step 6
08-loc:769 | [MISSING] Brand-new target with no impressions: link it anyway and measure indexing, not clicks | ADDED → link plan step 6
08-loc:770 | [MISSING] Multilingual: link within the same language/market version | ADDED → link plan step 6
08-loc:771 | [MISSING] Links recently removed and clicks dropped → restore them first, same pages same wording | ADDED → link plan step 6
08-loc:772 | [IN / MISSING] Freeze other changes to targets during the 14/28-day check; compare vs equal pre-period (and la | ADDED → link plan step 7
08-loc:782 | [MISSING] Mine anchors from GSC queries the target page already earns impressions for | ADDED → link plan step 3
08-loc:906 | [MISSING] Query already in the title → change order/prominence, don't add it again | ADDED → Title rewrites
08-loc:915 | [IN / MISSING] Find high-impression, low-CTR pages vs the site's own CTR at similar positions | ADDED → Title rewrites
01:160 | LCP preload hero / render-blocking | ADDED → §2 LCP subpart map
01:272 | LCP subparts in CrUX API | ADDED → §2 Data
01:278 | CrUX Dashboard shut down | ADDED → §2 Data [VERIFY] (dup)
01:415 | RRT tooling removal 2025-09-09 | ADDED → §5 Retired [VERIFY]
01:421 | no placeholder text in markup | ADDED → §5 rule 6
01:413 | Book Actions not retired | ADDED → §5 Book Actions (correction 1) [VERIFY]
01:606 | cluster QA scorecard | SKIPPED: low value, pieces covered by T14/O8/plan
01:684 | keyword in URL slug | SKIPPED: content.md / draft_check (other integrator)
01:734 | IndexNow key file | SKIPPED: script detail, not this file
02:37 | dynamic rendering = workaround | ADDED → JS gotchas
02:38 | SSR/SSG, CSR only behind login | ADDED → JS gotchas
02:166 | drift WARNING classes | SKIPPED: monitoring belongs to measure.md (other integrator)
02:167 | drift INFO classes | SKIPPED: same
02:195 | sale validFrom/priceValidUntil | ADDED → §5 Product
02:196 | aggregateRating ratingValue+count | ADDED → §5 rule 6
02:198 | hasAdultConsideration | ADDED → §5 Product [VERIFY]
02:199 | Product.category taxonomy | SKIPPED: minor, Merchant Center feed covers it (verticals)
02:250 | stale translation | ADDED → §1b parity (merged)
02:266 | decoding=async non-LCP | ADDED → §2 fix order 1
02:273 | WebP no IPTC, use XMP | ADDED → O5
02:363 | TechArticle | ADDED → §5 Article line
02:365 | hasCertification | ADDED → §5 Product [VERIFY]
02:399 | block without @context can't attach; @graph | ADDED → §5 rule 3
02:400 | detect Microdata/RDFa | ADDED → §5 JS block
02:405 | DiscussionForumPosting, Quiz | ADDED → §5 Recommend
02:406 | Book Actions not deprecated | ADDED → §5 Book Actions (correction 1)
02:407 | ClaimReview Fact Check Explorer | ADDED → §5 Retired
02:410 | Clip/SeekToAction/BroadcastEvent | ADDED → §5 VideoObject
02:417 | retired-type replacements | ADDED → §5 Retired
02:418 | RRT dropped retired types | ADDED → §5 Retired [VERIFY]
02:425 | BroadcastEvent LIVE | ADDED → §5 VideoObject
02:426 | Clip hasPart | ADDED → §5 VideoObject
02:427 | SeekToAction target | ADDED → §5 VideoObject
02:430 | Certification issuedBy | ADDED → §5 Product
02:431 | OfferShippingDetails / MerchantReturnPolicy | ADDED → §5 Product
02:446 | VideoObject creator + interactionStatistic | ADDED → §5 VideoObject
02:447 | spam policies apply to gen-AI responses (2026-05-15) | DEFER→SKILL.md: "[VERIFY] Google's spam policies also apply to content surfaced in AI Overviews / AI Mode answers; there is no AI-only loophole."
02:497 | CrUX History ≥3 values per window | SKIPPED: unclear, existing ≥8 points rule suffices
02:498 | dominant LCP subpart ≥40% → fix | ADDED → §2 subpart map
02:499 | bfcache killers, Speculation Rules | ADDED → §2 Fixes
03:138 | language-only vs language-region | ADDED → §1b Structure
03:141 | hreflang method choice | ADDED → §1b methods
03:143 | International Targeting removed | ADDED → §1b Structure
03:145 | localisation currency/units/phone | ADDED → §1b parity
03:148 | Baidu/Yandex/Naver/Seznam tools | ADDED → §1b Non-Google markets
03:151 | CDN cache key includes locale | ADDED → §1b; SKIPPED "Vary: Accept-Language not recommended" (unverified)
03:177 | zh vs zh-Hans/zh-Hant | ADDED → §1b
03:229 | lazy + decoding=async non-LCP | ADDED → §2 fix order 1
03:243 | max-image-preview:large | SKIPPED: already IN Discover note
03:264 | BroadcastEvent | ADDED → §5 VideoObject
03:265 | Clip / SeekToAction | ADDED → §5 VideoObject
03:268 | hasCertification | ADDED → §5 Product
03:270 | SoftwareApp needs rating or review | ADDED → §5 SoftwareApplication
03:281 | submit to Baidu/Yandex/Naver | ADDED → §1b Non-Google markets
03:839 | Google user-triggered fetchers ignore robots | SKIPPED: ai-search.md (other integrator)
04:262 | syndication canonical | ADDED → §1 notes (as noindex, per the ledger's own reasoning)
05:45 | hreflang ignored on canonicalised URL | ADDED → §1b
05:48 | trailing-slash consistency | ADDED → T5
05:306 | subfolder vs subdomain | ADDED → §1b Structure
05:446 | hsts_missing low | ADDED → T13
05:518 | TTFB/critical CSS/font-display | ADDED font-display → §2 CLS; SKIPPED critical CSS <14 KB (folklore heuristic)
05:519 | Speculation Rules | ADDED → §2 Fixes
05:531 | Brotli, HTTP/2-3, Early Hints | ADDED → §2 fix order 5
05:540 | don't block resources | ADDED → T3
05:659 | publish gate | ADDED → New-page launch checklist (merged)
05:666 | hubs stand as pages | ADDED → link plan step 5
07:68 | CrUX + History share 150 QPM | ADDED → §2 Data quotas [VERIFY]
CORR-1 | Book Actions not retired | ADDED → §5
CORR-11 | x-default recommended | ADDED → §1b
CORR-16 | escape every < as \u003c | ADDED → §5 rule 5
CORR-17 | PSI may lose CrUX | already IN; kept
DEFER→phase2-audit.md | SEO-07 "single H1 per page" | replace with: "One clear primary heading stating the topic; logical H2/H3 order. Multiple valid H1s are not a failure (technical-seo.md O3)."
DEFER→phase2-audit.md | SEO-06 PSI-first | replace with: "Field p75 from the CrUX API (URL, then origin); PSI for lab only. No field data = `not_measured` for pass/fail; lab is diagnosis only (technical-seo.md §2)."
DEFER→phase2-audit.md | AEO-03 FAQ/HowTo schema | replace with: "QAPage only for one user-answered question. HowTo has no rich result; FAQPage rich result is restricted/retired: info only, never promise SERP or AI benefit. Grade only that markup matches visible copy (technical-seo.md §5)."
DEFER→phase2-audit.md | SEO-10 "<300 words" | append: "review flag, not a rule; Google has no preferred word count; skip for unspaced scripts (technical-seo.md C7)."
DEFER→phase2-audit.md | new checks | add: "`SEO-12` | `high` | Mobile parity, security flags, back-button hijacking, site reputation abuse (technical-seo.md T28-T31)." and "`SEO-13` | `high` | hreflang / international (technical-seo.md §1b), only when multi-language."
DEFER→SKILL.md | Files table | technical-seo.md row: "Crawl/index (T1-T31), sitemaps, international/hreflang (§1b), CWV, on-page (O1-O13), content/E-E-A-T (C1-C10), schema (S1-S4), internal-link plans, launch checklist"
