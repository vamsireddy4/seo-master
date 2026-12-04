# Migrations, Crawl Exports, Server Logs, Repo Audits, Deploy Regression Watch

## 1. Site migration

1. **Dated baseline before anything else:**
   - Today's date and the launch date.
   - URL count.
   - Top 20 pages and top 20 queries (clicks, position).
   - Last 28 days vs the same 28 days last year.
   - A `drift_check.py baseline` snapshot of the top pages (§5).
   - With no GSC access, record what exists and mark the rest "not captured".
2. **Inventory:**
   - Split 200s from existing 3xx/404s.
   - Flag URLs that earn clicks but have no internal links, and URLs with external backlinks.
   - If already launched and traffic dropped, rebuild the old URL list from the old sitemap, GSC exports or the backlink profile.
3. **One-to-one map:** `old | new | change type | confirmed or guess`.
   - **Never bulk-redirect to the homepage.** Google treats irrelevant redirects as soft 404s.
   - Point to the end of any existing redirect chain.
4. **URLs with nowhere to land:** rebuild, redirect to the closest real parent or successor, or return a deliberate 404/410. Sort by what each costs to lose.
5. **Diff the old and new crawls:** titles, meta, headings and schema. Canonicals must point at the new URLs. A JS-only template on the new site is a launch blocker.
   - **Staging:** protect it with access control (HTTP auth, Cloudflare Access, IP allowlist), not just noindex, which is easy to forget at launch. If staging does use noindex, remove it at launch.
   - **Reverse-proxy subfolder** (e.g. a blog proxied to `/blog`): canonicals, sitemap and OG URLs show the main domain; assets are routed; noindex only the origin hostname, and confirm production responses carry no passed-through `X-Robots-Tag: noindex`. Test on staging first.
6. **Launch day:**
   - Remove the staging block.
   - Test redirects, including query strings, trailing slash, uppercase and paginated URLs. Every redirect is a 301 in 1 hop.
   - Read robots.txt line by line. **Never block the old URLs**: crawlers must see the redirects.
   - Submit the new sitemap, and keep the old sitemap live for a few weeks so crawlers find the redirects. Check analytics and conversion tags.
   - Use Search Console's Change of Address tool when the domain changes.
7. **Check-ins** at launch, +7, +14 and +28 days. Movement in the first two weeks is normal. Investigate if:
   - crawl errors climb,
   - old URLs are still served instead of redirected,
   - indexed pages drop sharply, or
   - the decline continues past 4 weeks.
8. **After launch:** reclaim backlinks pointing at URLs that now 404 or chain (`competitors-authority.md` B11).

**Bulk redirect changes:**
- Snapshot the current redirect rules first (rollback data). Validate each source and target, deploy in batches (e.g. 25) with spot checks, re-test, and keep the rollback ready.
- Pace the requests. Hundreds per second trigger rate limits, and a rate-limited failure looks exactly like a broken redirect.
- First pass: `curl -sIL URL | grep -iE "^HTTP|^location"` per row with a delay. `-I` sends HEAD, and servers often answer HEAD with 403/404/405/501 while GET works (RFC 9110 §9.3.2). Confirm every non-200 with a GET before reporting it: `curl -sL -o /dev/null -w "%{http_code} %{url_effective}" URL`.
- Report **redirect health** = clean single-hop 301s to a 200 ÷ all redirects tested.

**Other rules:**
- Keep redirects permanently.
- Avoid migrating just before peak season; split the move if needed.
- hreflang is its own workstream.
- On merges, decide which page wins each duplicate pair.
- Closing a physical location is a mini-migration: 301 its page to the nearest location or the hub (`verticals.md` §4 Multi-location).

## 2. Crawl exports (Screaming Frog, Sitebulb, Ahrefs, Semrush)

**Screaming Frog columns:** Address, Status Code, Indexability, Indexability Status, Title 1, Title 1 Pixel Width, Meta Description 1, H1-1, Word Count, Crawl Depth, Unique Inlinks, Canonical Link Element 1, Response Time.

Map other tools' columns to these, and say which checks an export can't support.
- **All Inlinks export:** count only rows with Type = Hyperlink; it also lists images, canonicals and other link types.
- **List-mode crawls** have no crawl depth or inlink data.

**Issue groups**, in severity-class order (`technical-seo.md` §1):
- **BLOCKER:**
  - Sitewide or template noindex.
  - A template canonicalised to one URL.
  - Robots blocks.
  - 5xx errors.
- **EQUITY LEAK:**
  - 4xx pages ranked by Unique Inlinks.
  - Internal links to 3xx; chains (a 3xx pointing at a 3xx).
  - Non-indexable pages with many inlinks.
  - Money pages at depth ≥4.
- **QUALITY SIGNAL:**
  - Duplicate or missing title/H1/meta.
  - Titles over ~600 px (use the pixel-width column when present).
  - "Half-empty" titles (little beyond the brand).
  - Indexable pages under ~300 words, grouped by folder.
  - Near-orphans (≤1 inlink).
  - Average response time over 1 s, as a folder or template pattern.
  - Broken external links (low).

Group everything by folder or template. Show at most 5 sample URLs plus the count, and give an effort label (minutes / hours / dev ticket).

**Orphans:** compare the crawl against the sitemap, a GSC Pages export or analytics landing pages. Without a second list, write "orphans not checked".

**Bad crawls, and how to fix them:**
- A JS site crawled without rendering: re-crawl with Configuration > Spider > Rendering > JavaScript.
- Parameter or faceted noise: identify the pattern, exclude it with Configuration > Exclude, and analyse the clean remainder.
- Staging: sitewide noindex or a dev subdomain means ask before diagnosing. A crawl that mixes protocols or subdomains: ask which property is canonical.
- Your own Shopify store: a crawler-access signature generated in the Shopify admin lifts rate limits for your crawler (per host, time-limited). Never use it on a competitor's store [VERIFY on Shopify Help].
- Screaming Frog 24+ (paid licence) exposes an MCP server for driving crawls from chat; run crawls over ~2,000 URLs in the desktop app and export [VERIFY on Screaming Frog docs].

## 3. Server log files

1. **Auto-detect the format:** combined / nginx / IIS / Cloudflare. Origin logs miss hits the CDN served. Requests with no status code: get the CDN or server logs before choosing BLOCKED, THROTTLED or SERVER ERROR.
2. **Split traffic into search / AI / other** using the bot table in `ai-search.md` §1, which keeps search and training separate. Verify Googlebot by reverse then forward DNS, and the others against the vendor IP lists. IP lists change often: re-download them if they are older than 14 days, or genuine bots will read as spoofed.
   - **Privacy:** never print full IPs in a report. Show /24 (IPv4) or /48 (IPv6) and strip query strings.
3. **Crawl waste** = % of search-bot requests spent on parameter URLs, 4xx and redirect hops. Heuristic flags: bot 5xx above 1%, or over 20% of search-bot crawl on non-indexable URLs.
4. **Coverage:** sitemap URLs never requested, and heavily crawled URLs missing from the sitemap. Compare recrawl frequency with how often pages change.
5. **Per-user-agent status split** (200 / 3xx / 4xx / 5xx), and a verdict per operator:

   | Verdict | Meaning | Fix |
   |---|---|---|
   | HEALTHY | Normal crawling | none |
   | NOT OBSERVED | Zero requests; this ≠ blocked. Robots allows it + zero hits = not robots (server, CDN, or simply not visited). All bots at zero = a discoverability problem | check links, sitemap, CDN |
   | BLOCKED | Mostly 403s or challenges, or a Disallow rule. AI bots blocked while Googlebot passes = a bot-management rule. One bot high and the rest zero → walk robots.txt, the Cloudflare policy and Bot Fight Mode | remove the rule that matches; quote the line, e.g. "Unblock OAI-SearchBot by removing line 14: `Disallow: /`" |
   | THROTTLED | High share of 429s, or a bot that fetches only robots.txt and no pages | nginx/Apache rate limits, fail2ban, AbuseIPDB-triggered blocks |
   | SERVER ERROR | High share of 5xx | server capacity, origin errors |
   | OVER-SCRAPING | High volume with no referrals back from that operator | Disallow the heavy paths for that bot, or rate-limit it at the CDN. Never Crawl-delay (Googlebot ignores it) |
   | VIOLATION | Ignores robots.txt; ask before tightening. Spoofed traffic (fails IP verification) isn't stopped by robots.txt | block the network at the firewall or CDN |

   - A crawler with 20%+ 4xx/5xx: check which paths fail before reading its visits as interest.
   - Needs 7+ days of logs (30 is better). With under 24 hours, label every finding with its time window.
6. Note whether AI bots read key pages or only assets. A user-triggered bot (e.g. ChatGPT-User) fetching the same page repeatedly suggests that page is used in answers (directional). Order fixes by the crawl volume affected.

**Microsoft Clarity Bot Activity** needs a CDN or server integration and shows up to 30 days per bot; under 7 days of data is a soft read. Cloudflare AI Crawl Control shows per-crawler metrics (24 h on the Free plan).

**Output block:** window and lines parsed, log format, bot summary table (operator, purpose, requests, status split, verdict), crawl waste, AI readiness (key pages read by AI bots), the fix list in crawl-volume order, and NOT CHECKED.

## 4. Repo audit (site source code)

- **Scope:**
  - Audit the build output for SSR/SSG frameworks.
  - Respect `_redirects`, `vercel.json` and `_headers` when judging canonicals and redirects.
  - Over 200 HTML files: sample every Nth file.
  - WordPress or another CMS export (generator meta, `wp-content/`): pause and ask; audit the CMS settings instead of the files.
- **Checks:** run the T / O / S / G checks on the files. Skip checks that don't apply; never fail them. Also:
  - Internal links use the final URL form the host serves (no `.html` when the host strips it, matching trailing-slash style).
  - Next.js `alternates.languages` omits the page's own hreflang entry; add it explicitly (`technical-seo.md` T16).
  - Performance (info): tree-shaking, barrel-file imports, whole-library lodash or moment imports, over-broad polyfill targets, minification, brotli, source maps shipped to production.
- **Fixes go in one block per issue:** `FILE / ISSUE / PROPOSED EDIT old→new / WHY / GO-AHEAD?`, then wait for `yes` / `no` / `edit:` / `batch yes 1-5`.
- CMS fields when editing there: Yoast `_yoast_wpseo_title` / `_yoast_wpseo_metadesc`, or the Rank Math / AIOSEO equivalents; Webflow page SEO settings.
- **Never commit, push or delete.**

## 5. Deploy regression watch

Use before and after any deploy, migration or CMS change, and on a schedule for money pages.
1. **Before:** `scripts/drift_check.py baseline URL` snapshots status, title, meta description, canonical, robots meta + X-Robots-Tag, H1, JSON-LD `@type`s, OG tags and a main-text hash. Keep it as the rollback record.
2. **After:** `scripts/drift_check.py compare URL` and diff against the approved spec. Exit 1 on any CRITICAL.

| Severity | Change |
|---|---|
| CRITICAL | noindex added; canonical changed or removed; title or H1 removed; H1 changed by more than half; status became 4xx/5xx; a rich-result schema type removed |
| WARNING | title or meta description changed; an OG tag removed; only FAQPage/HowTo removed; field CWV regressed by 20%+ (manual check, not in the script) |
| INFO | schema type added; body text changed |

- Re-test redirect status and destination for any redirect touched by the deploy (§1 bulk changes).
- Watch for SSR frameworks silently falling back to client rendering (e.g. Next.js `useSearchParams` without Suspense): a sudden drop in raw-HTML body text after a deploy is an incident (`technical-seo.md` §1).
- For a fixes list from an audit, `scripts/verify_fixes.py .audit/fixes.json` checks each fix live and exits 1 on any failure, so CI can gate on it.
