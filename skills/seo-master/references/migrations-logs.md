# Migrations, Crawl Exports, Server Logs, Repo Audits

## 1. Site migration

1. **Dated baseline before anything else:**
   - Today's date and the launch date.
   - URL count.
   - Top 20 pages and top 20 queries (clicks, position).
   - Last 28 days vs the same 28 days last year.
   - With no GSC access, record what exists and mark the rest "not captured".
2. **Inventory:**
   - Split 200s from existing 3xx/404s.
   - Flag URLs that earn clicks but have no internal links, and URLs with external backlinks.
   - If already launched and traffic dropped, rebuild the old URL list from the old sitemap, GSC exports or the backlink profile.
3. **One-to-one map:** `old | new | change type | confirmed or guess`.
   - **Never bulk-redirect to the homepage.** Google treats irrelevant redirects as soft 404s.
   - Point to the end of any existing redirect chain.
4. **URLs with nowhere to land:** rebuild, redirect to the closest real parent or successor, or return a deliberate 404/410. Sort by what each costs to lose.
5. **Diff the old and new crawls:** titles, meta, headings and schema. Canonicals must point at the new URLs. Keep staging blocked from indexing before launch, and remove the block at launch. A JS-only template on the new site is a launch blocker.
6. **Launch day:**
   - Remove the staging block.
   - Test redirects, including query strings, trailing slash, uppercase and paginated URLs. Every redirect is a 301 in 1 hop.
   - Read robots.txt line by line. **Never block the old URLs**: crawlers must see the redirects.
   - Submit the new sitemap. Check analytics and conversion tags.
   - Use Search Console's Change of Address tool when the domain changes.
7. **Check-ins** at launch, +7, +14 and +28 days. Movement in the first two weeks is normal. Investigate if:
   - crawl errors climb,
   - old URLs are still served instead of redirected,
   - indexed pages drop sharply, or
   - the decline continues past 4 weeks.

**Bulk-testing redirects:**
- Pace the requests. Hundreds per second trigger rate limits, and a rate-limited failure looks exactly like a broken redirect.
- Re-check every failure before reporting it.
- Use `curl -sIL URL | grep -iE "^HTTP|^location"` per row with a delay.

**Other rules:**
- Keep redirects permanently.
- Avoid migrating just before peak season; split the move if needed.
- hreflang is its own workstream.
- On merges, decide which page wins each duplicate pair.

## 2. Crawl exports (Screaming Frog, Sitebulb, Ahrefs, Semrush)

**Screaming Frog columns:** Address, Status Code, Indexability, Indexability Status, Title 1, Title 1 Pixel Width, Meta Description 1, H1-1, Word Count, Crawl Depth, Unique Inlinks, Canonical Link Element 1, Response Time.

Map other tools' columns to these, and say which checks an export can't support.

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

Group everything by folder or template. Show at most 5 sample URLs plus the count, and give an effort label (minutes / hours / dev ticket).

**Orphans:** compare the crawl against the sitemap, a GSC Pages export or analytics landing pages. Without a second list, write "orphans not checked".

**Staging crawls:** sitewide noindex or a dev subdomain means ask before diagnosing. A crawl that mixes protocols or subdomains: ask which property is canonical.

## 3. Server log files

1. **Auto-detect the format:** combined / nginx / IIS / Cloudflare. Origin logs miss hits the CDN served.
2. **Split traffic into search / AI / other** using the bot table in `ai-search.md` §1, which keeps search and training separate. Verify Googlebot by reverse then forward DNS, and the others against the vendor IP lists.
3. **Crawl waste** = % of search-bot requests spent on parameter URLs, 4xx and redirect hops.
4. **Coverage:** sitemap URLs never requested, and heavily crawled URLs missing from the sitemap. Compare recrawl frequency with how often pages change.
5. **Per-user-agent status split** (200 / 3xx / 4xx / 5xx), and a verdict per operator:

   | Verdict | Meaning |
   |---|---|
   | HEALTHY | Normal crawling |
   | NOT OBSERVED | Zero requests; this ≠ blocked |
   | BLOCKED | Mostly 403s or challenges, or a Disallow rule. AI bots blocked while Googlebot passes = a bot-management rule |
   | THROTTLED | High share of 429s |
   | SERVER ERROR | High share of 5xx |
   | OVER-SCRAPING | High volume with no referrals back from that operator |
   | VIOLATION | Ignores robots.txt; ask before tightening |

   - Needs 7+ days of logs (30 is better). With under 24 hours, label every finding with its time window.
6. Note whether AI bots read key pages or only assets. Order fixes by the crawl volume affected.

**Microsoft Clarity Bot Activity** needs a CDN or server integration. Cloudflare AI Crawl Control shows per-crawler metrics (24 h on the Free plan).

## 4. Repo audit (site source code)

- **Scope:**
  - Audit the build output for SSR/SSG frameworks.
  - Respect `_redirects`, `vercel.json` and `_headers` when judging canonicals and redirects.
  - Over 200 HTML files: sample every Nth file.
- **Checks:** run the T / O / S / G checks on the files. Skip checks that don't apply; never fail them.
- **Fixes go in one block per issue:** `FILE / ISSUE / PROPOSED EDIT old→new / WHY / GO-AHEAD?`, then wait for `yes` / `no` / `edit:` / `batch yes 1-5`.
- **Never commit, push or delete.**
