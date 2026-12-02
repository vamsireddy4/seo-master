# Vertical Audit Modes: B2B, SaaS, Ecommerce, Local, Restaurant

Pick the mode from the business type at intake. Fetch the vertical's starter pages first, and say which URLs you picked before fetching.

| Vertical | Starter pages |
|---|---|
| B2B services | home, services page, 1 case study or About |
| SaaS | home, /pricing, 1 use-case page (prefer it over a feature page) |
| Ecommerce | home, biggest category, 1 product |
| Local service | home, About, top service page |
| Restaurant | home, menu, visit/contact page |

**Rules for every vertical:**
- **Unread ≠ missing:** "couldn't find one" never means "doesn't exist". Score any section you didn't read as "not assessed". Under 3 pages read = provisional.
- **Homepage title:** category + customer, or service + location, in the first 5 words. The H1 is not "Welcome" or the brand alone.
- **First screen:** answers what, who it's for and (local) where. CTA above the fold, first-contact forms under 5 fields, tap-to-call on mobile.
- **Third-party case-study numbers:** quote them only if you read them this session; never round or combine them.

## 1. B2B services

- **The #1 lever is one page per service.** Each service page carries problem framing, who it's for, process/timeline, price ranges or "from" pricing, FAQs, on-page proof and a lead form.
- Content covers all four buyer stages: Unaware / Consideration / Decision / After-service.
- Case studies give client context, challenge, approach, numbers and timeframe, and are linked from the service pages.
- Industry pages carry unique copy, not templates.
- Hidden pricing is flagged as a conversion killer.
- **Service-page architecture X/10:**
  - 0-3: all services on one page.
  - 4-6: separate pages, but thin.
  - 7-10: one page per service with most of the checklist.

## 2. SaaS

- **Use-case pages** (persona + problem, `/solutions/<persona>`) come first.
- One page per major feature, framed problem → solution.
- **"vs" pages** for 3-5 competitors: feature table, pricing, honest pros and cons for both sides.
- **Integration pages:** use case plus setup, targeting "Tool + Partner" searches.
- **Pricing:**
  - In the nav, with a tier comparison table and real prices.
  - FAQ covering annual vs monthly, refunds and contracts.
  - Trial under 2 clicks from home; check whether a card is required.
  - Hidden pricing and trial friction are top-3 issues.
- **Docs:** indexable, question headings, answer first, steps as `<ol>`, linked from product pages, under `/help` or `/docs` (not a subdomain).
- **Review presence:** G2 / Capterra.
- **AI readiness /10:** topical depth 0-3, case studies 0-2, category clarity 0-3, review platforms 0-2.

## 3. Ecommerce

**Category pages (the #1 fix):**
- Unique title, meta and H1; no boilerplate shared across categories.
- An **80-150-word intro answer** above or beside the grid that never pushes the grid below the fold on mobile.
- Below the grid:
  - A buying guide with selection criteria and a subtype comparison table, built from supplied facts only.
  - A FAQ of 3-5 pre-purchase questions.
- Products and subcategories crawlable as HTML. Pagination or load-more must leave products reachable.
- Links to parent, child and sibling categories, plus 3-5 links in from guides with descriptive anchors.
- **Faceted navigation:**
  - Make indexable only the 1-2 filter combinations with real search demand ("leather sofas").
  - Keep the rest out with canonical or noindex, following the platform's convention.
  - An indexed facet that already earns traffic is a category page: optimise it.
  - Facet labels are words, never internal codes.
- Merge categories with under ~6 products. Seasonal categories keep a stable URL year to year.
- Schema: `ItemList` + `BreadcrumbList`, never Product.

**Product pages, 8 checks:**
1. Title leads with product type + attributes; keyword slug, not a product code.
2. Meta description.
3. H1 plus headings for description, specs and FAQ.
4. Real descriptive copy, not just specs.
5. Image alt text = exact product, model and variant; descriptive file names.
6. Product + Offer schema (`technical-seo.md` §5).
7. Reviews visible, with at least a snippet in crawlable HTML.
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
- **Discontinued:** redirect to the successor, keep an availability-aware page, or let it 404.
- Rewrites keep every fact exactly; gaps become `[ADD: …]`. **Schema, feed and visible page must agree.**
- Delivery and returns information visible. Any product within 3 clicks.

**Agent readiness /100** (AI shopping agents). Pass = full points, Weak = half, Fail = 0:

| Layer | Points | What to check |
|---|---|---|
| Transactable elements | 25 | Add-to-cart, variant selector and quantity have accessible names (`aria-label="Add [Product] to cart"`) |
| Structured data | 20 | Product/Offer complete (price, priceCurrency, availability, sku/gtin) |
| JS dependency | 20 | Price, availability and variants are text in the server HTML |
| Visible vs parsed | 15 | Displayed price = JSON-LD price |
| Accessibility metadata | 10 | |
| Semantic HTML | 10 | |

- If a layer couldn't be seen, report "X of Y checked", not a /100 score.
- Fix at the template: Shopify `product.liquid`, WooCommerce `content-single-product.php`, Magento PDP `.phtml`.
- Store test: `curl -A "ChatGPT-User" …/product` returns 200 with the price in the HTML.

**Merchant Center feed** (check each rule against Merchant Center Help):
1. **Order of work:** account suspension → disapprovals → everything else.
2. **Never change `id`**: it resets the product's performance history. Fix price, availability and sale data at the source platform, not with Merchant Center overrides.
3. **Titles:** ≤150 characters, about the first 70 visible. Lead with what shoppers search:
   - Apparel: gender + category + brand + attributes + size.
   - Hard goods: brand + type + attributes.
   - No promo text and no ALL CAPS, in titles or descriptions.
4. **Identifiers:** a real GTIN where one exists; otherwise brand + MPN. `identifier_exists=no` for true one-offs. **Never invent a GTIN.**
5. **Attributes:**
   - The most specific `google_product_category`.
   - `item_group_id` identical across all variants.
   - `color`: up to 3 values, "/"-separated, dominant first.
   - Multipack vs `is_bundle`; the `adult` flag where it applies.
   - 3-4 `product_highlight` values; `custom_label` for margin and best-seller segments.
6. Feed price and availability match the landing page. Free listings enabled. Multi-country feeds set language, currency and availability per country.
7. **Cadence:** daily look at "needs attention"; monthly title refresh using converting search terms.

## 4. Local service (and Google Business Profile)

**Pages:**
- One page per service, with service + location in the title and H1.
- Location pages carry unique local detail (landmarks, jobs done in that suburb, reviews from there), never "We service [SUBURB]" templates.
- NAP in the footer of every page, hours shown, a map embedded on the contact page.
- About page: real people with credentials, licences, memberships and insurance.
- Blog: flag if the newest post is over 18 months old. Never fake freshness.
- **AI readiness /10:** depth 0-4, headings/lists 0-3, authored content 0-3.

**GBP and local pack:**
- **Local ranking factors** are relevance, distance and prominence (Google's own list).
- **Profile setup:**
  - Primary category first, the most specific available.
  - Description up to 750 characters.
  - UTM-tag the website link.
  - Real photos.
  - Services and products filled in.
- **Citations:** GBP > Apple Business Connect > Bing Places > Yelp > country directories. One canonical NAP block, matched exactly (a missing "Ltd" counts as a mismatch).
- **Map rank grid:** 5×5 to 9×9 points; the share of points in the top 3 matters most. Free fallback: DevTools Sensors location.
- **Local-actions flags** (GBP Performance or GA4 link):
  - Any metric down 20% or more.
  - Calls down while web clicks are up.
  - Directions down after an address edit.
  - Bookings at 0 (provider disconnected).

**Reviews** (Google policy: no incentives, no review gating, no asking only happy customers):
- **Inventory:** count, average, and reviews in the last 90 days. Fewer than 10 reviews → work on acquisition before sentiment analysis. Fewer than 5 → no reviews page yet.
- **Ladder:** inventory → rank the asks → four ask types (review, case study, video, interview) → reviews page → AI-answer check (`ai-search.md` §4).
- **Proof blocks:**
  - Use only 4-5★ reviews, as whole sentences verbatim, typos included.
  - Attribute as first name + last initial, "Google review", month and year.
  - 3-5 per service page, near the CTA. A service with fewer than 3 matching reviews is thin.
  - Regulated professions may ban testimonials (e.g. Australian Ahpra s133).
- **Negative review triage:**
  - Run Google's policy checks: fake engagement, impersonation, conflict of interest, non-customer, misrepresentation, off-topic, harassment/profanity, hate, personal info, advertising, repetitive.
  - Give High/Medium/Low confidence. Draft the removal request through the Reviews Management Tool (one appeal).
  - Public reply: 3 sentences or fewer, no accusations. Regulated fields never confirm someone was a client.
  - Star-only and honest negative reviews are rarely removed. Defamation is a separate legal route.

## 5. Restaurant / hospitality

- **Visit page:** a working map embed with directions (not a screenshot), address, hours, parking and transit.
- **Menu:** HTML with dish names, short descriptions, dietary tags and prices. A PDF-only menu is **high** severity, not critical: Google indexes PDFs, but HTML wins on mobile, accessibility and quotable text.
- **Booking:** within 2 clicks, with a sticky booking button on mobile.
- **Multiple locations:** one page per location with its own hours and phone.
- **Schema:** Restaurant with `servesCuisine`, `menu`, `acceptsReservations` and `openingHours`. Event markup only for real dated events.
- **AI readiness /10:** depth 0-4, chef/team content 0-3, cuisine + suburb clarity 0-3.
