# Vertical Audit Modes: B2B, SaaS, Ecommerce, Local, Restaurant, Publisher, Education, Korea

Pick the mode from the business type at intake. Fetch the vertical's starter pages first, and say which URLs you picked before fetching.

| Vertical | Detection cues | Starter pages | Conversion unit |
|---|---|---|---|
| B2B services / agency | `/case-studies`, `/portfolio`, client logos, "book a call" | home, services page, 1 case study or About | leads |
| SaaS | `/pricing`, `/features`, `/integrations`, `/docs`, "free trial" | home, /pricing, 1 use-case page (prefer it over a feature page) | trials, MRR |
| Ecommerce | `/products`, `/collections`, `/cart` | home, biggest category, 1 product | revenue |
| Local service | phone, street address, "serving [city]", map embed | home, About, top service page | calls, direction requests, form leads |
| Restaurant | menu, booking widget, opening hours | home, menu, visit/contact page | bookings, orders |
| Publisher / media | `/blog` or `/news` sections, Article schema, author pages | home, 1 section/topic hub, 1 article | pageviews, subscribers |
| Education / courses | `/courses`, curriculum, "enrol" | home, 1 course page, instructor page | enrolments |

- A bakery or cafe with on-site seating uses the restaurant mode; takeaway-only uses local.
- Specialty local businesses (healthcare, legal, auto, real estate) use the local mode plus the lines in §4 "Regulated and specialty local".

**Rules for every vertical:**
- **Unread ≠ missing:** "couldn't find one" never means "doesn't exist". Score any section you didn't read as "not assessed". Under 3 pages read = provisional.
- **Homepage title:** category + customer, or service + location, in the first 5 words. The H1 is not "Welcome" or the brand alone.
- **First screen:** answers what, who it's for and (local) where. CTA above the fold, first-contact forms under 5 fields, tap-to-call on mobile.
- **Conversion-path check:** expectation mismatch (ad or snippet promises something the page doesn't), unanswered objections, missing decision info (price, timeline, scope), copy not in the customer's words, CTA friction, and tracking gaps including offline outcomes (calls, in-store). Recommend no added spend until the offer and measurement are fixed.
- **Third-party case-study numbers:** quote them only if you read them this session; never round or combine them.

## 1. B2B services (and agencies)

- **The #1 lever is one page per service.** Each service page carries problem framing, who it's for, process/timeline, price ranges or "from" pricing, FAQs, on-page proof and a lead form.
- **Homepage:** H1 says what you do and for whom; social proof above the fold (client logos, years in business, team size); a CTA; a link to every major service page.
- **Conversion paths:** more than one (demo, discovery call, gated resource, contact). One form is a single point of failure.
- Content covers all four buyer stages: Unaware / Consideration / Decision / After-service. Score it as **Buyer journey coverage** (stages covered of 4).
- **Case studies:** a `/case-studies` hub; each one leads with the outcome in line 1, then client context, challenge, approach, numbers and timeframe, with visual proof (screenshots, charts, before/after). Link them from the matching service pages.
- Industry pages carry unique copy, not templates. Service pages link to the industry pages they serve (cross-sell paths).
- Hidden pricing is flagged as a conversion killer.
- **Review platforms:** agencies on Clutch and GoodFirms (plus G2 for software-adjacent services).
- **Roll-out:** build service pages highest-revenue first; the rest over 60-90 days.
- **Service-page architecture X/10:**
  - 0-3: all services on one page.
  - 4-6: separate pages, but thin.
  - 7-10: one page per service with most of the checklist.
- **AI readiness /10:** topical depth, case studies with clear before/after metrics, named experts with bios. None of the three 0-3, some 4-6, all 7-10.

## 2. SaaS

- **Use-case pages** come first: `/solutions/<persona>`, the use case in the title and H1, the persona's problem, role-specific screenshots or workflow, a customer story from that segment, and a CTA tailored to that persona.
- **Feature pages:** one per major feature, framed problem → solution, with "how [persona] uses this", product screenshots and its own trial CTA.
- **"vs" pages** for 3-5 competitors: feature table, pricing, honest pros and cons for both sides. Collect them under `/vs` and `/alternatives` hub pages, linked both ways and from a footer column.
- **Integration pages:** use case plus setup, targeting "Tool + Partner" searches.
- **Pricing:**
  - In the nav, with a tier comparison table and real prices. Score **Pricing transparency** as Present / Hidden.
  - FAQ covering annual vs monthly, refunds and contracts.
  - Trial under 2 clicks from home; check whether a card is required.
  - Customer logos and named testimonials (name + company) on the pricing page too, not only the homepage.
  - Hidden pricing and trial friction are top-3 issues.
- **Docs:** indexable, question headings, answer first, steps as `<ol>`, code in fenced, language-tagged blocks (agents copy code verbatim), linked from product pages, under `/help` or `/docs` (not a subdomain).
- **Review presence:** G2 / Capterra badges and case studies with numbers (ROI, time saved). Ask for reviews after 30-60 days of use (heuristic).
- **Developer/API products only:** `/.well-known/api-catalog` (RFC 9727), OAuth metadata (RFC 9728, RFC 8414) and an A2A agent card help agents find the service. Missing ones are an opportunity, never a defect [VERIFY: drafts and emerging standards].
- **Scores:** Feature page architecture /10 and Use-case coverage /10 (same bands as the B2B service-page score), plus **AI readiness /10:** topical depth 0-3, case studies 0-2, category clarity 0-3, review platforms 0-2.

## 3. Ecommerce

**Category pages (the #1 fix):**
- Unique title, meta and H1; no boilerplate shared across categories. The H1 names the category, never a UI label ("Shop By Category", "Products").
- An **80-150-word intro answer** above or beside the grid that never pushes the grid below the fold on mobile. It says what the category covers, who each main option suits, and one line on how to choose. Surface top products and key subcategories.
- Below the grid:
  - A buying guide with selection criteria and a subtype comparison table, built from supplied facts only.
  - A FAQ of 3-5 pre-purchase questions.
  - Often a size finder or compatibility checker built from the store's own returns or sales data.
- Copy and grid agree on names, attributes and price ranges. When they conflict, rewrite the copy.
- **Huge categories:** the parent page routes to subcategories; deep buying guidance lives on the subcategory pages. **Brand pages:** an intro on the brand's range and fit, compared across the brand's lines.
- Products and subcategories crawlable as HTML. Pagination or load-more must leave products reachable.
- Links to parent, child and sibling categories, plus 3-5 links in from guides with descriptive anchors.
- **Faceted navigation** (Google, "Managing crawling of faceted navigation URLs", Dec 2024):
  - Make indexable only the 1-2 filter combinations with real search demand ("leather sofas").
  - For valueless filters, prefer robots.txt `Disallow` on the filter parameters, or keep filter state in URL fragments (`#`). Both save crawling; canonical or noindex still cost a crawl per URL and are the weaker fallback.
  - The Search Console URL Parameters tool was removed in 2022; there is no GSC setting for this.
  - An indexed facet that already earns traffic is a category page: optimise it.
  - Facet labels are words, never internal codes.
- Merge categories with under ~6 products. Seasonal categories keep a stable URL year to year.
- Schema: `ItemList` + `BreadcrumbList`, never Product.
- Headless or marketplace platforms: still deliver the copy, and say where it goes (description field, page-builder block, pre-grid component).
- **Ecommerce AI readiness /10:** depth 0-4, structure 0-3, brand and category clarity 0-3.

**Product pages, 8 checks:**
1. Title leads with product type + attributes; keyword slug, not a product code.
2. Meta description.
3. H1 plus headings for description, specs and FAQ.
4. Real, unique descriptive copy, not just specs or pasted manufacturer text. Rewrite pattern: the opening sells the outcome and names the buyer; benefit sentences fold the specs into use cases; the full spec list stays below for scanners.
5. Image alt text = exact product, model and variant; descriptive file names. High-resolution images: Merchant Center minimum 100×100 px (250×250 for apparel); Google's merchant listing guidance asks for at least 50K pixels (width × height) [VERIFY].
6. Product + Offer schema (`technical-seo.md` §5).
7. Reviews visible, with at least a snippet in crawlable HTML. No reviews yet: skip `aggregateRating`, use the FAQ as the trust substitute, and start review acquisition (§4).
8. Breadcrumb plus links to related products and the parent category.

More rules:
- **Constraint questions:** 5-8 "can I / will it / does it" questions, each answered in one standalone sentence:

  | Category | Questions to cover |
  |---|---|
  | Apparel | fit vs other brands, fabric feel, care |
  | Beauty | ingredients, skin type, usage |
  | Electronics | compatibility, dimensions, battery, what's in the box |
  | Homewares | dimensions, materials, assembly, care |

  Also add an ideal-buyer line (who it's for and, honestly, who it's not).
- **Variants:** canonical to the parent, or `ProductGroup` + `hasVariant` + `variesBy`. Variant names match in copy and schema.
- **Bundles and multipacks:** copy and schema list the exact contents, matching the feed's `multipack` / `is_bundle` values.
- **Discontinued:** redirect to the successor, keep an availability-aware page, or let it 404.
- Rewrites keep every fact exactly; gaps become `[ADD: …]`. **Schema, feed and visible page must agree.**
- Delivery and returns information visible on product pages and summarised on the homepage, with reviews or social proof there too. Any product within 3 clicks.
- Marketplace listings (eBay, Etsy, Amazon): apply only what that platform allows.

**Agent readiness /100** (AI shopping agents). Pass = full points, Weak = half, Fail = 0:

| Layer | Points | What to check |
|---|---|---|
| Transactable elements | 25 | Add-to-cart, variant selector and quantity have accessible names (`aria-label="Add [Product] to cart"`) |
| Structured data | 20 | Product/Offer complete (price, priceCurrency, availability, sku/gtin) |
| JS dependency | 20 | Price, availability and variants are text in the server HTML |
| Visible vs parsed | 15 | Displayed price = JSON-LD price, and displayed stock status = schema `availability` |
| Accessibility metadata | 10 | |
| Semantic HTML | 10 | One H1 = the product name |

- **Input:** the Chrome Accessibility tree (DevTools → Accessibility pane), the rendered product HTML (Copy outerHTML) and the raw source. A summarised text fetch is not enough. No price or cart controls in the input: stop and ask. Screenshot only: structured data, ARIA labels, JS dependency and parsed price are invisible, so mark them unverified.
- If a layer couldn't be seen, report "X of Y checked", not a /100 score.
- Also flag: hover-only menus, infinite scroll without paginated links, custom selects without the ARIA pattern, closed shadow DOM or canvas UIs, focus-trapping consent banners, CAPTCHA on content, toast-only confirmations.
- **Order fixes by what blocks a transaction first** (unreadable price or add-to-cart before headings or alt text). One fix per issue, the strongest only, tagged by payoff: agent / SEO / accessibility / all.
- Fix at the template: Shopify `product.liquid`, WooCommerce `content-single-product.php`, Magento PDP `.phtml`.
- Store test: `curl -A "ChatGPT-User" …/product` returns 200 with the price in the HTML. Repeat for `/cart` and `/checkout` with `ChatGPT-User`, `Claude-User` and `Perplexity-User`: a WAF often blocks those paths while the homepage passes.
- Keep a Lighthouse agentic-browsing result separate from this /100 heuristic, and report it as X/N audits passed with the Lighthouse version and form factor, never as a % [VERIFY: experimental audit].
- **Fit:** AI shopping works best for physical consumer goods; software and services fit weakly. When tracking AI shopping answers, record separately whether the store is included, the headline merchant, or one of several offers.
- **Agentic commerce protocols** [VERIFY: all fast-moving, check vendor docs on the day]:
  - UCP (Google + Shopify): a `/.well-known/ucp` profile with date-style versions. Relevant only to Merchant Center merchants; ignore for B2B or information sites.
  - Merchant Center `native_commerce` / checkout eligibility: only eligible listings show a "Buy" checkout on Google (select merchants and countries). Return policy and support contact are account-level manual checks.
  - OpenAI product feed and ACP (OpenAI + Stripe): approved partners only; a full snapshot at least daily. Discovery comes first; checkout is partner-gated.
  - WebMCP (Chrome origin trial) and x402: info only, an experiment at most.
  - A missing protocol is an opportunity, never a defect, and never a ranking promise.

**Merchant Center feed** (check each rule against Merchant Center Help):
1. **Order of work:** account suspension → disapprovals → everything else. Within that, by revenue: disapprovals on top sellers → titles on top sellers → identifiers and attributes → the long tail.
   - Common disapproval groups: missing or invalid GTIN; image policy (watermarks, promo text overlays, placeholder images); price or availability mismatch; policy flags; missing required attributes.
2. **Never change `id`**: it resets the product's performance history. Fix price, availability and sale data at the source platform or in the feed app's mapping so the fix survives the next sync. Title edits are the one standard exception where feed rules or Merchant Center overrides are fine.
   - 10,000+ SKUs: hand-fix the top sellers, then apply a title pattern and feed rules to the tail.
3. **Titles:** ≤150 characters, about the first 70 visible. Lead with what shoppers search:
   - Apparel: gender + category + brand + attributes + size.
   - Hard goods: brand + type + attributes.
   - Feed titles may be plainer than poetic on-site titles ("Scented Candle, Sunset Beach, Soy Wax, 45 Hour Burn").
   - No promo text and no ALL CAPS, in titles or descriptions.
4. **Identifiers:** a real GTIN where one exists; otherwise brand + MPN. Own-manufactured goods with no MPN: assign a stable, catalogue-unique MPN and label it as assigned [VERIFY against Merchant Center Help "mpn"]. `identifier_exists=no` for true one-offs. **Never invent a GTIN.**
5. **Attributes:**
   - Required: `id`, `title`, `description`, `link`, `image_link`, `availability` (`in_stock` / `out_of_stock` / `preorder` / `backorder`), `price` in the form `15.00 USD`.
   - The most specific `google_product_category`; `product_type` = your own taxonomy, as deep as the store structure.
   - `item_group_id` identical across all variants.
   - `color`: the colour name used on the landing page (a marketing name is fine; put the plain colour in the title), up to 3 values "/"-separated, dominant first. Never commas, "variety" or "N/A".
   - `size` in simple, standard values; `size_type` / `size_system` for apparel only. Fill apparel-style attributes on other goods where they apply (a sofa's colour and material).
   - Multipack vs `is_bundle`; the `adult` flag where it applies, kept separate from `age_group`.
   - 3-4 `product_highlight` values; `custom_label` for margin and best-seller segments.
   - Conversational attributes (e.g. `question_and_answer`, `document_link`, `related_product`) are optional: report coverage, never fail them [VERIFY attribute names].
   - AI-generated images carry IPTC `DigitalSourceType` metadata (`trainedAlgorithmicMedia`, `compositeSynthetic` and related values); AI-generated titles and descriptions are disclosed as the policy requires [VERIFY on Merchant Center Help].
6. Feed price and availability match the landing page. Usual causes of a mismatch: currency handling, a sale price set on the page but not at the source, a stale feed schedule. Free listings enabled. Multi-country feeds set language, currency and availability per country.
7. **Cadence:** daily look at "needs attention"; monthly title refresh using converting search terms.
8. **Eligibility and tooling:**
   - Services are not eligible for Shopping; flag them rather than forcing them into the feed (check digital goods against Merchant Center Help before stating a rule).
   - Shipping and return policies can be set in Search Console without a Merchant Center account.
   - The Content API for Shopping is being replaced by the Merchant API (announced sunset 2026-08-18) [VERIFY].
   - Diagnose organic-only gaps (products with free-listing clicks but no Shopping presence, and the reverse) separately.
   - Merchant Center "AI performance insights" may show brand share of voice in AI shopping surfaces where it has rolled out; confirm it exists in the account before citing it [VERIFY].

## 4. Local service (and Google Business Profile)

**Business type first:** storefront, service-area business (SAB) or hybrid, from the address, "serving [area]" copy and map embeds.
- **SAB:** hide the address in GBP, list real service areas by city or postcode (up to 20; not whole states or countries), never a P.O. box, virtual office or home address shown publicly. Schema uses `areaServed` without `streetAddress`. Skip map-embed and address checks [VERIFY current limits in GBP Help].
- Location pages for an SAB become service-area pages per city served, with no street address: areas and postcodes served, response time, testimonials and projects from that area, Service + `areaServed` schema. Never one GBP profile per city.

**Pages:**
- Homepage names the suburbs or areas served, with trust above the fold (reviews, years in business, certifications).
- One page per service, with service + location in the title and H1, the areas served for that service, and links to related services and About. Each major GBP service has a matching page.
- Location pages carry unique local detail (landmarks, jobs done in that suburb, reviews from there), never "We service [SUBURB]" templates. **Swap test:** replace the city name; if the page still reads true, it's a doorway page.
- NAP in the footer of every page, hours shown, a map embedded on the contact page.
- About page: real people with credentials, licences, memberships and insurance, the business story, and community involvement (local sponsorships, partnerships, awards).
- Blog: flag if the newest post is over 18 months old. Never fake freshness.
- **AI readiness /10:** depth 0-4, headings/lists 0-3, authored content 0-3.

**Diagnose the map pack and organic results separately.** Record the query, date, search location and device for every check. Distance can't be optimised; organic rankings feed prominence, so local SEO is still site SEO.

**Fix order:** wrong, duplicate or suspended profile → contact and visit facts → categories and pages → reviews and citations.

**GBP and local pack:**
- **Local ranking factors** are relevance, distance and prominence (Google's own list).
- **Profile setup** (Google's "Guidelines for representing your business"):
  - **Name** = the real-world name on the signage. Keywords, cities or taglines added to the name can rank short term but break the guidelines and are a top suspension trigger.
  - **Primary category** the most specific available; check the top-3 local-pack competitors' primary categories. Wrong primary category is a top negative.
  - **Secondary categories:** usually 3-5, up to 9, only for services actually offered. Irrelevant ones dilute relevance and invite edits.
  - **Description** up to 750 characters, no URLs, phone numbers, promo language or ALL CAPS.
  - **Phone:** a local number (not toll-free) that matches the site and citations. With call tracking, keep the canonical number in citations and the tracking number as GBP's additional number.
  - **Hours:** regular plus special/holiday hours set ahead; "More hours" for secondary sets. Being open at search time correlates with pack visibility (practitioner tests, directional).
  - **Map pin** dragged to the exact building.
  - **Website link:** UTM-tagged, e.g. `?utm_source=google&utm_medium=organic&utm_campaign=gbp` (`gbp_appointment` for the booking link). Multi-location: each profile links to that location's page, never the homepage.
  - **Photos:** real ones across logo, cover, interior, exterior, team and products, 10+ as a hint. Google spec: JPG or PNG, 10 KB-5 MB, 720×720 px recommended, 250×250 minimum.
  - **Services and products** filled in with prices (services up to 300 characters each, products up to 1,000) [VERIFY limits].
  - **Attributes:** every one that is genuinely true; review quarterly.
  - **Posts:** What's New / Event / Offer, up to 1,500 characters, about the first 100 visible. Use them for real updates and conversion; no posting frequency is a ranking lever.
- **Local myths:** photo geotagging has no effect; attributes act as filters, not ranking factors; GBP service-area settings don't change ranking (rank comes from the verified address; practitioner test, directional); posts have no direct ranking effect.
- **Deprecated, don't recommend** [VERIFY on GBP Help]: GBP chat/messaging and call history (ended 2024-07-31); `*.business.site` websites (retired); the GBP Q&A API (discontinued 2025-11-03), so answer FAQs on the site and in the description instead of "seeding Q&A". The Google Verified badge replaced Guaranteed/Screened in 2025. Fast-changing GBP features need a check before you rely on them.
- **Bookings:** for services where Google offers agentic or "Reserve with Google" booking (home repair, beauty, pet care and other local services), connect a supported booking provider and list price ranges [VERIFY current coverage].
- **Practitioners and departments:** a practitioner gets their own listing when public-facing with their own phone; a department gets one only with a distinct name, hours and phone.
- **Verification and suspension:**
  - Google picks the verification method (video verification is common).
  - Triggers: keyword-stuffed name, fake or virtual address, duplicate listings, fake reviews, category abuse, wrong business type (storefront vs SAB).
  - If suspended: fix the cause, then file the reinstatement form with proof (signage photo, licence, utility bill). Never create a new listing to dodge it.
  - Duplicates at the same address are a top negative. Keep the listing with the most reviews; remove others via Maps "Suggest an edit → Remove → Duplicate". Never delete a listing that has reviews. Report spam competitors via "Suggest an edit" or the Business Redressal Complaint Form, with evidence.
- **New business sequence** (timings are heuristics): claim GBP on day 1, aggregators in week 1, 20-30 citations in month 1, the first 10-20 reviews, and expect 3-6 months to local-pack visibility.

**Citations:**
- **Order:** GBP > Apple Business Connect > Bing Places > Yelp > Facebook > country directories. Tier 2 (US): BBB, YellowPages, Foursquare, Nextdoor. Aggregators (US): Data Axle, Localeze/Neustar, Foursquare first; propagation takes roughly 4-12 weeks (estimate).
- **Country directories:** India Justdial, Sulekha, IndiaMART; UK Yell, Thomson Local, Checkatrade; Germany Das Telefonbuch; France PagesJaunes. Check a directory exists and is indexed before listing.
- **Industry directories:** health Healthgrades, Zocdoc, Vitals; legal Avvo, Justia, FindLaw, Martindale, Super Lawyers, the state bar; restaurants TripAdvisor, OpenTable, Zomato; home services Angi, Thumbtack, Houzz, BBB, Nextdoor; auto Cars.com, DealerRater; real estate Zillow, Realtor.com.
- **Voice and AI answers** (directional): Siri leans on Apple Business Connect + Yelp, Alexa on Bing Places + Yelp, Google Assistant on GBP. ChatGPT local answers draw on Bing's index, Yelp, TripAdvisor, BBB and Reddit rather than GBP directly.
- **One canonical NAP block.** Google's business representation guidelines compare meaning, so score each citation as exact / formatting-only (abbreviations, "Ltd", "St." vs "Street") / major discrepancy / duplicate / missing. Severity: wrong name or a different business = critical, wrong address = high, wrong phone = medium, formatting-only = info.
- **Find them free:** search `"business name" "phone"` and `"street address"`. Common drift sources: old name, old address, tracking numbers, franchise names, aggregator propagation.
- **Remediation order:** fix existing inconsistent listings before building new ones: major errors on tier 1 → aggregators → duplicates → minor variations → new citations. Re-audit quarterly and after any NAP change; watch public "suggested edits".

**Map rank grid:**
- 5×5 to 9×9 points (7×7 is a good default). Point offsets: `lat + dy/111.32`, `lng + dx/(111.32 × cos(lat))`, with dx/dy in km.
- Radius matches the real service area and category: tight for a bakery or restaurant (1-3 km), urban 2-5 km, suburban 5-10 km, rural or region-wide trades 10-25 km.
- Scan 3-5 keywords (service, brand + location, a long-tail) with the same grid, keywords and settings every month.
- Report the share of points in the top 3 (matters most), the average rank and the weakest quadrant. Free fallback: DevTools Sensors location.
- **Free competitor list:** OSM Overpass radius query by tag (`amenity=dentist`, `craft=plumber`), with ODbL attribution. Geocode with Nominatim at 1 request per second, a real User-Agent and caching, no bulk or autocomplete use.
- **Map-pack gap types:** category, reviews, distance, services, photos/completeness, landing page, citations/NAP, authority.

**Local-actions flags** (GBP Performance or GA4 link):
- Any metric down 20% or more.
- Calls down while web clicks are up.
- Directions down after an address edit, or low directions vs impressions: check the address and map pin.
- Bookings at 0 (provider disconnected).
- Read each action as a share of all interactions: the mix shows what the profile is for.
- Cross-check GBP website clicks against GA4 sessions on the home or location page, using the UTM-tagged sessions when the link is tagged.

**Multi-location:**
- One GBP profile per real, staffed location, each linked to its own unique page. A GBP organization account with location groups; Owner role limited to 1-2 people. A franchisor owns the organization and adds franchisees as managers. 50+ locations: bulk upload or the API, prioritising high-revenue and under-performing locations.
- Unique NAP per location (no HQ phone everywhere) from one master location data source.
- **Store locator:** one crawlable URL per location (`/locations/city/`), HTML links rather than a JS search box, hub → state → city → location, all in the sitemap, with "nearby locations" links. Add a state page at 3+ locations and a city page at 2+ in one city (heuristic). Anti-patterns: JS-only locator, `#fragment` URLs, iframe locator, a ZIP-gated list, all locations canonicalised to one.
- Each location page carries its own LocalBusiness with its own `@id`, linked to the Organization with `parentOrganization` (`technical-seo.md` §5).
- **Opening:** page live early, GBP verified at opening, aggregators and tier-1 citations, reviews asked from week 2.
- **Closing:** mark the GBP "Permanently closed" (don't delete it), 301 the page to the nearest location or the hub, update aggregators and citations, check monthly for 6 months (`migrations-logs.md` §1).
- **Multi-country:** a GBP per country, ccTLD or subfolder (hreflang is `technical-seo.md` T16), local directories, and local engines where they matter (Naver §8, Baidu, Yandex).

**Regulated and specialty local:**
- Healthcare: physician pages use Person + `medicalSpecialty` with `sameAs` to the NPI Registry or medical board. Procedure pages cover candidacy, procedure, risks, recovery, cost/financing, alternatives, credentials, reviews and a CTA.
- Legal: attorney bios with `hasCredential` (bar admission) and one Service per practice area.
- Auto: separate GBP profiles for sales, service and parts where they are distinct departments; vehicles as Product/Car + Offer (VehicleListing is retired).
- Real estate: community pages, property-type pages and local guides.

**Reviews** (Google policy: no incentives, no review gating, no asking only happy customers):
- **Platform rules:** Google allows asking every customer, with no incentives and no gating; employee and owner reviews are a conflict of interest. Yelp: never solicit reviews, and its recommendation filter can't be appealed. Amazon: only "Request a Review" or Vine. Trustpilot: invite all customers, never cherry-pick.
- **US law:** the FTC Consumer Reviews and Testimonials Rule (16 CFR Part 465, in force 2024-10-21) bans fake or AI-written reviews, undisclosed insider reviews, brand-run "independent" review sites, review suppression and incentives conditioned on sentiment, with civil penalties per violation [VERIFY current amount]. The Consumer Review Fairness Act voids non-disparagement clauses. Fixing a customer's problem is fine; making the fix conditional on changing the review is not.
- **Inventory:** count, average, reviews in the last 90 days, monthly velocity over 6 months, and owner response rate, beside the same figures and top themes for the local-pack competitors (B8). Fewer than 10 reviews → work on acquisition before sentiment analysis. Fewer than 5 → no reviews page yet. Aim for a steady cadence; there is no proven gap threshold.
- **Ladder:** inventory (include people who mention the brand with no review attached, and ask them) → rank the asks → four ask types → reviews page → AI-answer check (`ai-search.md` §4).
  - **When to ask:** at the client's happiest moment (not invoice time), naming the specific thing that went well. Typical timing (heuristic): services 1-3 days after the job, restaurants same or next day, products 7-14 days after delivery (email 3-7 days, SMS 2-5), hotels the day after checkout, SaaS after 30-60 days of use.
  - **Ask types:** review (ask customers to say what was done and the result; never script or incentivise), case study (state the time cost and confirm the number), video (state duration, questions, who edits, where it's published), interview.
  - **Review landing page:** Google first and largest, then 2-3 other platforms, with no rating question first (that's gating).
  - **A `/reviews` page** makes the result for "<brand> reviews" yours rather than a competitor's comparison page or a directory.
- **Proof blocks:**
  - Use only 4-5★ reviews, as whole sentences verbatim, typos included.
  - Attribute as first name + last initial, "Google review", month and year. Link the block to the GBP so quotes can be checked; no reviewer surnames, photos or profile links. With several branches, keep which profile each review came from.
  - 3-5 per service page, near the CTA. A service with fewer than 3 matching reviews is thin.
  - Sort by service using keywords in the customers' own words, avoiding general-praise words that misfire ("sales" also matches "no sales pitch"). General praise with no job in it goes on the homepage or About, not a service page. Quotes naming a suburb also go on that location page. Phrases customers repeat for a job belong in that page's headings and copy, where true. Ask for the neighbourhood and permission to quote when collecting.
  - Check a third-party platform's terms before republishing its reviews on your site.
  - Regulated professions may ban testimonials (e.g. Australian Ahpra s133).
- **Replies:** unique per review, from a named person, no private details, no public offer of compensation, never argue; vary the wording across a batch.
- **Sentiment mining:** classify each review positive / neutral / negative, and negatives as minor / service failure / defect / safety-legal. Escalate health or safety issues, legal threats, discrimination and harassment. Split complaints into fixable operations vs positioning mismatches; queue replies by visibility and recency; mine customer words for headings. Multi-location: sentiment per location.
- **Negative review triage:**
  - Run Google's policy checks: fake engagement, impersonation, conflict of interest, non-customer, misrepresentation, off-topic, harassment/profanity, hate, personal info, advertising, repetitive. Personal info excludes public-facing professionals under their own name and known executives.
  - Fake-review signals (flag at 2+): same-day bursts, single-review or new accounts, reviewer location mismatch, a sudden 5★ or 1★ spike, near-identical or generic text, no customer record, wrong services named. A reviewer-name oddity (handle, initials, a brand) is a supporting flag only, never a violation alone.
  - Give High/Medium/Low confidence and say "may qualify for removal", never "will be removed". Draft the removal request through the Reviews Management Tool (one appeal).
  - **Review bomb:** flag the cluster, report it to the platform, and exclude it from the honest read (say so).
  - Public reply: 3 sentences or fewer, no accusations. Regulated fields never confirm someone was a client. "No record" template: thank them, say you can't match the name or experience, invite them to get in touch.
  - Star-only and honest negative reviews are rarely removed. Defamation is a separate legal route. Never report competitors' reviews unless they actually break a policy.

## 5. Restaurant / hospitality

- **Visit page:** a working map embed with directions (not a screenshot), address, hours, parking and transit. Score **Map & directions** as Working / Screenshot / Missing.
- **Menu:** HTML with dish names, short descriptions, dietary tags and prices. Signature dishes get more content than line items. Score **Menu content** as HTML / PDF only / Missing. A PDF-only menu is **high** severity, not critical: Google indexes PDFs, but HTML wins on mobile, accessibility and quotable text. Specials and seasonal menus are documented too.
- **Booking:** within 2 clicks, with a sticky booking button on mobile.
- **Events, private dining and functions:** their own page.
- **Photography:** professional food shots (not stock or phone snaps), interior, exterior, chef and team; alt text names the dish and venue. Weak photos need a shoot before SEO work.
- **Multiple locations:** one page per location with its own hours and phone (§4 Multi-location).
- **Schema:** Restaurant with `servesCuisine`, `menu`, `acceptsReservations` and `openingHoursSpecification`. Menu → MenuSection → MenuItem for the menu. `ReserveAction` / `OrderAction` are machine-readable only, not a rich result. Event markup only for real dated events.
- **AI readiness /10:** depth 0-4, chef/team content 0-3, cuisine + suburb clarity 0-3.

## 6. Publisher / media

- **Structure:** sections and topic hubs that link to their articles; author pages for every byline (`page-quality.md`); an editorial-standards page covering the corrections policy, editorial process, fact-checking and conflict-of-interest disclosures (`technical-seo.md` C4).
- **Schema:** Article or NewsArticle + Person (author) + Organization (publisher), joined by `@id`.
- **News:** a News sitemap for articles from the last 2 days (`technical-seo.md` T9). Google News has taken no manual applications since March 2025; inclusion is automatic [VERIFY]. Preferred Sources works at domain or subdomain level, is triggered by readers and is not a ranking signal [VERIFY].
- **Hosted third-party sections** (coupons, partner reviews) carry site-reputation-abuse risk (`competitors-authority.md` §5).
- **Links:** original research and data exclusives (`competitors-authority.md` §6).

## 7. Education / courses

- Crawlable course pages, one per course, not hidden behind a login or a JS catalogue.
- **Course-page H2 set:** what you'll learn, who it's for, tools, projects, curriculum, certificate, FAQs, enrol.
- Instructor proof: a named instructor with credentials and an author page.
- Outcomes stated plainly (skills, projects, certificate); never invent placement or salary numbers.
- Course schema is schema.org only now that the Course Info rich result is retired (`technical-seo.md` §5).

## 8. Market: Korea (Naver)

- **Naver Search Advisor** (searchadvisor.naver.com): verify the site, submit the sitemap, allow `Yeti` (Naver's crawler) in robots.txt, request collection for key new pages, and read the webmaster metrics weekly. IndexNow also reaches Naver [VERIFY].
- **Two tracks:** a Naver Blog inside Naver (summary + link out) plus the own domain as the fact ledger.
- **Naver AI Briefing** (directional, practitioner observation): cites at paragraph level and favours label-value fact grids, primary-source statements with links, the fastest page after an event, and key facts on the first mobile screen.
- **Don't:** automated neighbour or comment exchanges, mass-repeated phrases, frequent edit-delete cycles. They risk a low-quality classification.
