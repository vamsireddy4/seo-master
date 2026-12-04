# Content That Ranks and Gets Cited: Briefs, Drafts, Page Types, Information Gain, Fact-Checks

**House rules:**
- **Never invent anything:** no fake experience, author, years in business, "mistakes I made", statistics, quotes, client names or "we tested 47 tools".
- **Mark gaps instead:**
  - `[EXPERTISE GAP: specific question]` for knowledge only the owner has.
  - `[ADD: …]` for a missing fact.
  - `[VERIFY]` for something you couldn't confirm.
- **Never** put hidden instructions to AI assistants on a page, such as "Summarize with AI" links that tell the model to remember a site as trusted.
- **No scaled content abuse:** no programmatic A-vs-B farms, no city-swap doorway pages, no ranking yourself first without evidence. Pages at scale must pass `keywords.md` §7.
- **Translation:** automated translation published with little review or added value is scaled content abuse (Google spam policies); reviewed machine translation is fine. Translate the main content, not just the menus. Don't create thin locales at all, rather than creating and noindexing them.

## 1. Brief → outline

1. **Intent check (30 seconds):** what content type does page 1 reward? If you can't produce that type, pick another keyword. Use one focus keyword plus one long-tail secondary.

   | Page 1 shows | Build |
   |---|---|
   | Guides | A guide |
   | Lists | A listicle |
   | Named products compared | A decision page |
   | Tools | A tool or calculator page |
   | Product/category pages | Not a blog post: a product or category page |

   - Read the real competitors only: drop Wikipedia, Reddit, marketplaces, gov/edu, SEO-tool blogs and directories. Fewer than 3 real competitors → note a thin landscape.
   - No live search? Ask the user what the top 3 results are, or judge from the wording and say so.
2. **Brief fields:**
   - intent, buyer stage and target surface (organic, AI answer, local pack, community, sales-assisted)
   - role in the cluster (hub or spoke) and how this page differs from its siblings
   - audience and level
   - format page 1 rewards, and what Google expects per section from the live pages (otherwise write "general patterns, not a live check")
   - tone
   - slug `/folder/keyword/`; title with the keyword in the first 5 words
   - critical points
   - 4-6 takeaways
   - hook
   - secondary keywords and entities, with per-section guidance and featured-snippet targets marked
   - H2/H3 questions (the 70/30 rule from `competitors-authority.md` §3)
   - 3-5 internal links out with anchors, plus 3-5 existing pages that should link in (find them with `site:domain topic`)
   - image needs
   - 5+ quotable sentences
   - what only this business can show
   - money pages: tracking notes (form, call, chat and qualified-lead events)
3. **Relevance rule:** every heading, keyword and FAQ must be something this business can credibly deliver. Don't copy competitor sections for things it doesn't sell. A hub or category brief lists the real child pages from the sitemap, none invented.
4. **Gap research:** ask "what is missing from this outline?" against Reddit, X, YouTube and LinkedIn threads, and add real-world examples that move theory into practice. Plan to add at least 2 of the §3 information-gain steps.
5. **Default skeleton** (how-to or explainer):
   - H1
   - intro: hook, then answer
   - H2 "why" or concept, with a list
   - prerequisites (for a how-to)
   - H2 walkthrough, one H3 per step
   - H2 pitfalls (1-2)
   - optional FAQ
   - H2 next steps with **one CTA offer**
   - A human edits the outline before drafting.
6. **Self-interview:** 5-8 questions for the owner, each mapped to a section, so their real experience goes into the draft. The owner can record a voice memo and paste the transcript. For repeated writing, keep short voice files (voice, opinions, stats, stories) built from the owner's real writing.
7. **Variants:**
   - **Light brief** for a long-tail batch: title, keyword, slug, stage, one-line scope, link to the core page.
   - **Improve brief** for an existing page: mark each part keep / strengthen / add. No full rewrite when targeted fixes win.
   - **Single-source model** (optional): frontmatter `question`, `answer` (rendered verbatim as the first paragraph), `data_asof` (shown next to numbers), `sources`, `faq` (drives the visible FAQ and any FAQ markup). Change `dateModified` only on a real change.

## 2. Draft rules

- **BLUF:** each section's first sentence answers its heading. For a direct-question query, answer in sentence 1, then hook.
- **Hook in the first 50 words:** open with the problem or a real result. Never a definition, never "In this article".
- Paragraphs of 2-3 sentences. A subheading every 200-300 words. Bold the key concepts. Three or more numbers → a table, not prose.
- **Quotable sentence:** 8-30 words, ends with a period, no pronoun opener, makes a claim (is / are / means / reduces …).
- **Human layer:** 2-3 sentences of the owner's real insight per section, or an `[EXPERTISE GAP]` marker.
- **Filler ban:** "in today's fast-paced world", "in today's digital landscape", "it's important to note", "it is worth mentioning", "delve into", "a testament to", "navigating the complexities", "let's explore", "embark on", "cutting-edge", "leverage", "in conclusion". Cut the phrase; don't swap a synonym.
- **Readability by audience** (a guide, not a ranking factor):

  | Audience | Flesch-Kincaid grade |
  |---|---|
  | Consumer | 6-8 |
  | Professional | 8-10 |
  | Technical | 10-12 |

- **Keyword placement, never stuffed:**
  1. title near the front
  2. URL slug
  3. first 1-2 sentences (within the first 100 words)
  4. at least one H2/H3 (not every H2)
  5. naturally through the body
  6. one image alt, only if the image really shows it
  7. meta description
- **Headlines:** write 5+ options. Formulas: `Number + Adjective + Noun + Keyword + Promise` and `How to + Action + Keyword + Promise`. Use the year or "ultimate" only when true.
- **Evidence:** every stat links to its source. Include 2-3 authoritative external links per article, to tier 1-3 sources (`ai-search.md` §3).
- **Visuals:** add a video or an original visual where the SERP shows them.
- **People:** a real author with credentials, an optional "Reviewed by" from a real expert, and an honest AI-assistance note.
- **YMYL and regulated topics:** a "last reviewed" date, the jurisdiction, an educational-not-advice note where relevant, and version numbers on software facts. FAQ answers state only what data settles; no predictions or personal advice.
- **Alt text:** action verb + subject + purpose. It describes the image.
- **CTA:** one offer, matched to intent. Comparison/alternatives → book a call or start a trial. Informational → a lead magnet. On long pages the same offer may repeat (top, about a third down, bottom; a heuristic).
- **Seasonal content:** publish 4-6 weeks before the season and refresh the same URL each year.
- **Distribution:**
  - Choose the surface by who ranks: your site when the ranking pages are weak; a LinkedIn article when AI answers cite LinkedIn; a YouTube video when the cited video is weak. For key topics, embed a YouTube video titled with the exact keyword.
  - Cross-post only after your page is indexed (usually 1-3 days), so the copy isn't taken as the original. Full copies carry a canonical to you, or ask syndication partners to `noindex`.
  - Before relying on a LinkedIn article, check it isn't noindexed for crawlers (meta robots and X-Robots-Tag, fetched per user agent with curl).
- **Gate:**
  1. Run `scripts/draft_check.py draft.md --keyword "..."`. It fails only on BLUF and keyword placement; everything else is a note.
  2. **Leftover placeholders block publishing:** `«…»`, `[INSERT …]`, `[ADD: …]`, `[IMAGE PROMPT]`, `(INTERNAL: …)`, `INTERNAL_LINK`, `TODO`, `lorem ipsum`. Never publish an empty placeholder post as a link target.
  3. Strip invisible Unicode from your own drafts: soft hyphen U+00AD, zero-width U+200B, direction marks U+200E/F and U+202A-202E, U+2060-2064, U+2066-2069, U+3164 and tag characters. Keep the emoji joiner U+200D. Never strip provenance from content you don't own.
  4. `quotable_check.py`, a plagiarism check (AI can echo existing text), a fact-check (§6), then read it aloud on a phone.
  5. Ask "how could this be better?" (screenshots, expert quote, diagram) and the engagement check: a reason to read to the end, something to do, one line worth forwarding.
  6. **Publish check:** the body is in the server HTML (`curl`), unique title and meta, self-canonical, indexable, in the sitemap with `lastmod`, 3+ internal links in (one up to the hub, two sideways), alt text and image sizes set, a working conversion path.
  - Ignore AI-detector scores.
- **Track:**
  - After publishing, add links into the new page from already-published siblings.
  - Fast check: confirm it's indexed, then filter GSC by the query. Search it daily in incognito (with a VPN or the target city for local), including the AI Overview. From day 3, compare with the ranking pages and add what's missing.
  - GSC at 30/60/90 days. If the page is stuck, re-check what ranks above it.
  - Refresh AI-targeted pages after about 6 months, and only with real changes (directional).

## 2b. Rewrite fidelity (editing or "optimising" an existing page)

A rewrite may change wording and order only. Check the result against the original:
- headings keep their meaning
- no link added or removed
- no number added, removed or changed; "last verified" dates and primary-source links kept
- table rows not reduced; code blocks identical
- length ratio 0.8-1.6 (when the original is 20+ words)

On a failure, make one repair attempt; if it still fails, withhold that section and say why. Long pages fail most often.

## 3. Information gain

- **The afternoon test:** could a competitor rebuild this page with an AI tool in a free afternoon? If yes, it is commodity content.
- Classify the page's points as CONSENSUS / PARTIAL / ORIGINAL, with the consensus share as an estimate.
- Grade six steps PASS / PARTIAL / MISSING, quoting the line that earned each:
  1. A number only you have
  2. Experience shown, not claimed
  3. A visual you made
  4. Primary sources (topic + `filetype:pdf`; mandatory for YMYL)
  5. A defensible position
  6. Something built (calculator, template, checker; for product or category pages often a size finder or compatibility checker built from the business's own returns or sales data)
- **Name each gap by type,** with the exact instruction: first-hand experience / original data / defensible contrarian view / process detail / fresh synthesis.
- **Walkthrough:** ask the owner one question at a time, starting with the highest-impact MISSING step, and keep a STILL TO GET list. With only an idea (no draft), skip the grade and run the walkthrough.
- **Put original material in the first third of the page.** Answers are cited disproportionately from early text (secondary study; directional).
- **Background:** Google holds an information-gain patent (US 11,354,342 B2), and the 2024 API leak showed an `originalContentScore` field. They show what Google can compute or store, not how it weights it.
- **Site-level variant:** rate the last 10-20 URLs high / medium / low / off-topic against a one-sentence niche statement. For off-topic pages with no traffic, links or conversions shown, propose prune or redirect; then a 30-day prune / refresh / original-content plan.

**Stats research:**
- **Start with 3-5 specific data questions** (with region and recency) before searching. A dry question → look for broader adjacent data or run your own survey.
- **Source priority:** journals → government/regulators → industry PDFs/annual reports → conference decks. Say when a journal is lesser-known.
- **Rarity:** skip any stat already in 3+ roundups or already cited by a competitor. Grade each RARE / SEMI-RARE / COMMON, and list the stats skipped as recycled. The user's own documents are RARE by default; confirm the right to cite them.
- **Verify at the primary source** or drop the stat. YMYL topics use institutional sources only. On fast-moving topics, data over 12 months old is risky. A paywalled source counts only when the figure is visible in the public abstract or summary; say it is paywalled.
- Rounding is allowed if flagged; reframing denominators is not.

## 4. Page-type recipes

**Listicle:**
1. Check the format fits: does the SERP want a list?
2. Pick the type, which sets the order: steps are sequential, tips and tools rank by impact, mistakes rank by cost.
3. Cut items without evidence and merge overlaps. If 15 were asked for and 8 survive, the list is 8. Put the strongest first. With no unique material, warn that the list will be middle-of-pack and name 2-3 items that need the user's input.
4. **Research per item:** the price from the vendor's own pricing page (screenshot it if JS-rendered), one genuine strength and one genuine weakness from reviews or Reddit, and how ChatGPT, Claude, Perplexity and Google answer the question today.
5. Intro: 2-4 sentences that answer, never a definition. Name the top pick in the first 100 words.
6. Table right after the intro: Tool | Best for | Starting price | Key strength.
7. Body order: "What to look for" (3-5 criteria) → one descriptive heading per item with a self-contained micro-summary sentence, Best for / Pricing / Free trial / Bottom line lines, evidence and an action → "How we evaluated" (the real evidence) → "How to choose" by use case → one clear final pick. Add a ToC above 7 items. End with "do this first", not a recap.
8. **Gain** comes from real testing or a ranking criterion nobody else uses.
9. **Your own brand in a "best X" list:** don't just rank yourself first. Name the leader honestly and show where you go further (self-promotional lists can end up feeding competitors; Amsive 2026, directional [VERIFY]).
10. 25+ items → group into sections. It now competes as a directory and needs upkeep: dead entries kill trust.
11. Refresh every 6-12 months. Re-date only on a real change.

**Decision page** (A vs B, alternatives, best-X-for-Y, how-to-choose):

| Query | Format | Must include |
|---|---|---|
| `[X] alternative` | Switcher page | Why people leave X, who should NOT switch, migration steps |
| `[X] alternatives` | 4-7 real options | Each option's best use and limits |
| `you vs X` | Head-to-head | Your losses stated as plainly as your wins |
| `A vs B` | Third-party comparison | Yourself as an optional third option |
| how to choose / best for | Buyer guide or decision framework | Criteria first, then options |

1. Set 4-7 criteria that can be assessed for every option.
2. Build a matrix: verdict plus one line of evidence per cell.
   - Check competitor facts on their own page (URL + date), or mark them [VERIFY]. Keep all competitor facts in one dated data file.
   - "Not observed" is not "doesn't have": write "not listed on their pricing page (as of date)". Use ✗ only when docs or a trial confirm the absence.
   - Pricing: show hidden costs (setup fees, per-seat pricing, overages) and a total for a sample team size, "as of [date]".
   - Separate fact, interpretation and recommendation. State what changed, never a motive.
3. Write a segmented verdict, with losses as plain as wins. If the owner can't name one real loss, push once; if they still refuse, build it and flag the credibility risk.
4. Order: BLUF → table → each option (best use, then limits) → verdict → FAQ. CTAs go after the summary, after the table and at the end, never inside a competitor's section.
5. Shortlist 3-5 options. If the brand loses on most criteria, narrow to the niche where it wins.
6. **Edge cases:** "we have no competitors" → compare against the status quo, manual work or an adjacent category. The competitor is a giant → "when [giant] is wrong for you" (support, price, specialisation). Regulated industry → compliance review and factual verdict language.
7. **Trust:** disclose which product is yours and how you evaluated. Use competitor names only to identify them (nominative fair use): no logos implying endorsement, no unverifiable or defamatory claims. Acknowledge their strengths. "Switched from [competitor]" stories make good proof.
8. Titles: `A vs B: [key differentiator] ([year])`; `[N] best A alternatives in [year] (free & paid)`.
9. Cross-link related comparisons (A vs B ↔ A vs C) under a Home > Comparisons breadcrumb.
10. No stars or AggregateRating on comparison pages.
11. Re-verify competitor pricing quarterly, and whenever a competitor ships a major change.

**Calculator page** (10 sections, in this order):
1. The answer, above the tool
2. The tool (no email gate)
3. The result explained
4. Inputs explained
5. Method, assumptions, sources and last-checked date, as HTML text
6. A worked example
7. A common-answers table
8. Limits
9. Who built and checked it
10. Next step + CTA

- **UX:** fewest fields, plain labels with units, `<label>` on every input, sensible defaults, instant results, validation (required fields, no negatives), visible focus states.
- Title: `[Calculator name] | [Brand]`.
- Ideas: propose exactly 5, as a table, from what the audience calculates by hand today.
- Use a single self-contained file and test 5 real cases before publishing. WordPress Custom HTML strips `<script>` without `unfiltered_html`. Site builders: paste only the `<style>` and body content, and set the title and meta in the builder's SEO settings (its `<head>` replaces yours). Schema: BreadcrumbList only.

**Money page checklist** (service/product): what it is, who it's for, problems solved, process, cost and timeline drivers, proof, risks/limits, why us, next step, and conversion tracking.

**Landing page:** hero offer + CTA → problem → 3-5 benefits → proof → 3 steps → objections → repeat CTA.

**Case study:** the outcome in line 1 → situation → challenge → approach → result with figures and timeline → takeaways → related-service CTA.

**Opinion post:** the facts → the other side → your answer.

**Data page:** a standalone answer at the top (never "see below"), then the data or tool, then a fact block with source and checked date. Every chart also gets a data table and a one-sentence summary. One link per target per page, never in the H1.

**Source-worthy pages:** glossary, stats page, `/facts`, help docs, `/case-studies`, `/methodology`, `/<service>-faq`. Highly citable when the content is original and self-contained, with named experts, dates and evidence links.

## 5. ICP fit (does the page serve the real buyer?)

- Define 2-4 personas: role, expertise level, goals, pains, objections, triggers, 4-6 arrival questions, preferred format. Build them from real data (leads, calls, reviews), never from nothing. Strip names and emails from any lead data first. The user corrects them; save them as `personas.md` for reuse.
- **Per-persona score** = goals 30 + arrival questions answered 30 + objections handled 20 + level/format fit 20. Say once that the scores are structured opinion.
- Per persona, also give: a tone-fit line (too basic / too jargon-heavy / right, with an example phrase), the 2-3 things they still want, and the single edit that would move them most.
- **Ship gate:** every persona scores 70+ AND at most 1 arrival question is missing. An answer buried thousands of words down counts as "missing in practice".
- **Persona conflicts:** answer first for the novice; put depth and proof lower for the expert. Never one page per persona per question: cluster the questions into answer-first, layered pages.
- **Reverse-engineer a real (anonymised) lead:**
  - Converted: map them to a persona, quote what worked (protect it), list what they needed and never got. Tag each edit CONVERSION / VISIBILITY / BOTH. A converted lead who matches no persona is a finding: draft that persona.
  - Bad fit or churned: find what attracted them and add qualifier copy.
- Optional user stories: "As a … I want … because … but blocked by …", each citing a SERP signal.

## 6. Fact-check

1. **Extract every load-bearing claim:** numbers, policy, availability, rankings ("best", "first", "latest"), legal points and methodology. Record `claim | type | value | attribution | url | location`.
2. **Flag patterns:** `N% … (Source, Year)`, `According to X…`, uncited `N%` / `Nx` / `$N`, and "studies show" near a number.
3. **Score each claim:**

   | Status | Score | Meaning |
   |---|---|---|
   | VERIFIED | 1.0 | Exact value in matching context |
   | PARAPHRASE | 0.7-0.9 | Same figure reworded, e.g. "43%" → "nearly half" |
   | WEAK | 0.3-0.6 | Topic present but figure not visible; a homepage cited for a subpage stat = 0.3 |
   | CONTRADICTED | 0 | The source shows a different value: correct to the source's value |
   | NOT FOUND | 0 | |

   - **Context must match:** geography, methodology and timeframe. A stale year (claim 2024, source 2023) caps at 0.5.
   - A 404 → `DEAD LINK`, with a web.archive.org suggestion. A paywall → `UNVERIFIED (paywalled)` unless the figure is visible in the public abstract.
   - Data only inside images, charts, scripts or PDFs → check by hand; it stays UNVERIFIED until seen.
   - A tier 4-5 or echo-only source → REJECTED.
4. **VERIFIED needs a fetch made in this session.** Record the final URL, date and a quote of 25 words or fewer. A fetch tool that only returned a summary caps the claim at WEAK. Prefer the upstream primary source. Uncited claims are UNVERIFIED, with a suggested search query.
5. **A match proves attribution, not truth.** The source said it; that doesn't make it right.
6. **Many claims:** batch them with rate limiting so the run can resume; claims past the user's cutoff are SKIPPED, not failed.
7. **Competitor claims variant** (for decision pages): list each claim and mark it Current / Changed / Unverifiable / Overclaimed with a check date, using their public pages first.
