# Page Quality Graders: Quality Rater "OUR", Helpful Content 32, Website Score, Trust Check, Leak Diagnostic

Use these when asked to grade a page or site the way Google judges quality, or when an audit needs a content-quality verdict. Each grader feeds the C-checks and can cap a pillar (`report.md` §1).

Rules for every grader:
- **Diagnose, don't write.** Graders never produce copy; hand rewrites to `content.md`.
- **Judge the page, not the brand.** Never call an average page fine, and never invent criteria beyond the source document.
- **Leak and patent material** (the May 2024 Content Warehouse API leak: 14,014 attributes in 2,596 modules, authenticity confirmed by Google on 29 May 2024) shows what Google can store, not confirmed ranking factors or weights. Never quote unpublished thresholds.

## 1. Quality Rater "OUR" rating

Based on Google's Search Quality Rater General Guidelines (version of 11 Sep 2025). Check it is still current before citing.

**Before rating:**
1. **Intent.** Classify the query as Know, Know Simple, Do, Website or Visit-in-person, and state the dominant interpretation in one sentence.
2. **Calibrate.** Read the top 3-5 results before any relevance rating. If you can't search, label Relevance "uncalibrated".
3. **YMYL?** Health, finance, safety, legal, major life decisions, and (since the Sep 2025 version) civic topics such as elections and democratic processes. YMYL raises the bar on every letter.
4. **Score the main content.** Judge E-E-A-T on the boilerplate-stripped main text, not the nav or footer.

**The three letters:**
- **O (Offsite reputation):** run the B9 reputation research and rate PASS / THIN / AT RISK. Little information on a small site is not by itself low quality.
- **U (Uniqueness):** ORIGINAL SOURCE / SOME UNIQUE INPUT / REWRITE. Effort includes functionality, so actually use the calculator and try add-to-cart.
- **R (Needs Met):** Fully Meets (only for a single clear target) / Highly / Moderately / Slightly / Fails to Meet.

**Trust is judged first.** The guidelines call it "the most important member" of E-E-A-T. Anonymity is fine when there is a legitimate reason and the page doesn't need trust in a named person.

**Low triggers** (a Low trigger = high-severity fail):
- Effort, originality, talent or skill inadequate for the page's purpose.
- Slightly misleading or exaggerated title.
- Ads or supplementary content that distract from the main content.
- Unsatisfying information about the site or creator, for what the page does.

**Lowest triggers** (any one is logged as a failed critical check in the matching pillar, which caps that pillar at 4.0; `report.md` §1):
- Fails its purpose, or adds no value compared with similar pages.
- Gibberish, hacked, defaced or spammed.
- Extremely misleading title.
- Main content deliberately obstructed by ads or interstitials.
- Deceptive purpose, information or design.
- Nobody identifiable as responsible on a YMYL or trust-requiring page.
- Very negative or malicious reputation; highly untrustworthy.

Ad share above the fold is only an observation until it meets a trigger.

**Calibration examples:**
- A thorough monstera care guide → Highly Meets.
- A vendor-compiled CRM roundup → Moderately Meets / REWRITE.
- A national plumbing-tips article for "emergency plumber brisbane" → Fails to Meet + a Low trigger.

**Output:** an OUR scorecard with one specific fix per letter, then the triggers found.

## 2. Helpful-content grade (32 questions)

Based on Google's "Creating helpful, reliable, people-first content" self-assessment. The helpful content system was folded into core ranking in the March 2024 core update, so these questions describe core ranking, not a separate classifier. Google's wording is authoritative; never invent or drop a question.

**Groups and weights:**

| Group | Questions | Default weight | YMYL weight |
|---|---|---|---|
| Content & quality | 1-12 | 40 | 30 |
| Expertise | 13-16 | 30 | 40 |
| People-first | 17-21 | 20 | 20 |
| Search-engine-first (reverse-scored) | 22-32 | 10 | 10 |

An EQUAL mode (every question the same weight) runs only on request.

**The 32 questions** (paraphrased; S = site-level):
- Content & quality: 1 original information, reporting, research or analysis; 2 substantial, complete description of the topic; 3 insightful analysis beyond the obvious; 4 adds substantial value over the sources it draws on, not a rewrite; 5 descriptive, helpful title / heading; 6 title not exaggerated or shocking; 7 worth bookmarking, sharing or recommending; 8 would appear in a printed magazine, encyclopedia or book; 9 substantial value compared with other pages in results; 10 free of spelling and style problems; 11 produced with care, not sloppy or hasty; 12 (S) not mass-produced by or spread across many creators or sites.
- Expertise: 13 presented so you'd trust it (clear sourcing, author or site background); 14 (S) the site would be recognised as an authority on the topic; 15 written or reviewed by someone who demonstrably knows the topic; 16 free of easily verified factual errors.
- People-first: 17 (S) an existing or intended audience that would find it useful if they came directly; 18 shows first-hand expertise and depth of knowledge; 19 (S) the site has a primary purpose or focus the content fits; 20 the reader learns enough to achieve their goal; 21 the reader leaves satisfied.
- Search-engine-first warning signs (the sign being **absent** is a pass): 22 made primarily to attract search visits; 23 (S) lots of content on many topics hoping some ranks; 24 (S) extensive automation to produce content across many topics; 25 mainly summarizing others without adding value; 26 writing about trends outside the audience's interests; 27 readers need to search again for better information; 28 writing to a word count Google supposedly prefers; 29 entering a niche without real expertise, mainly for traffic; 30 promising an answer to a question that has none (e.g. an unconfirmed release date); 31 (S) changing dates to seem fresh when content hasn't changed; 32 (S) adding or removing lots of content mainly to seem fresh.

**Verdicts per question:**
- PASS = full credit; PARTIAL = half credit (mixed evidence, never diplomatic).
- Each verdict carries a one-line justification: a quote, a missing element or a passage.
- A page-level positive question with no evidence = FAIL.
- N/A redistributes weight within its group.
- Site-level questions (S: 12, 14, 17, 19, 23, 24, 31, 32) are UNVERIFIED unless there is evidence. Score them like N/A and list them under "not checked" with the one fact that would settle each.

**Grades:** A 90+, B 80-89, C 70-79, D 60-69, F under 60. Show per-group subtotals. Report Who / How / Why notes but don't score them: WHO is the author self-evident and bylined; HOW is automation or AI disclosed where a reader would expect it; WHY does the page exist to help people or to attract search visits.

**Rules:**
- AI-assisted writing is never an automatic fail (#24 fails automation across many topics, not AI help).
- Writing to a word count is itself a failure (#28; Google says it has no preferred word count). A page under ~200 words is not an automatic fail.
- Homepages and category pages: N/A where questions don't fit; the rubric fits articles best.
- Grading a competitor's page: write fixes as "what they would need to do".
- Revise a verdict only if the content supports the dispute.
- **Output:** scorecard, group tables, then the 3-5 fixes that raise the score most, ordered by impact.

## 3. ICP fit

See `content.md` §5. The ship gate: every persona scores 70+ and at most 1 arrival question is missing.

## 4. Website strategic score /25 (directional)

Five factors shared by winning sites, from Cyrus Shepard's analysis of 400+ sites (Zyppy, April 2026; Spearman correlations, directional). The 1-5 scale, bands and fixes are a heuristic, so never present the result as a Google score.

Read the homepage, product / service / pricing pages, About, any tools or calculators, and 2-3 content pieces. Scale: 1 absent or hurting, 2 weak, 3 partial, 4 strong, 5 an elite, defensible moat. Most real sites land at 2-3; a 5 needs overwhelming evidence.

| Factor (correlation) | 5 | 3 | 1 |
|---|---|---|---|
| Offers a product or service (0.391) | clear offering, visible pricing, obvious path | buried or loosely tied | pure content / affiliate / display ads |
| Task completion on-site (0.381) | calculators, configurators, booking, filters, interactive databases, downloadable tools | one basic interactive element, or a walkthrough without completion | read-only |
| Proprietary assets (0.357) | original research, first-party data, UGC, proprietary databases, named-outcome case studies | some original perspective | anything an LLM could write from training data |
| Tight topical focus (0.250) | one subject treated like an obsession | core + 2-3 tangents | five+ unrelated subjects |
| Strong brand (0.206) | recognized, searched by name | interchangeable | nobody searches by name |

- Brand is an estimate unless GSC branded clicks are pasted; say so.
- Bands: At Risk 5-10 / Vulnerable 11-15 / Competitive 16-20 / Winning 21-25.
- Every factor at 3 or below gets one specific 30-day fix for this business (productize the offer, name the exact tool or dataset, which 2-3 subjects to drop, one brand move). Then the top 3 actions this week.

## 5. Trust check (4 RAG scores, beginner owners)

For "what does Google see on my site?". Read the homepage, About, 2-3 key service pages, the main nav and `/sitemap.xml` (page count), or a pasted set.

| Score | GREEN | AMBER | RED |
|---|---|---|---|
| Topic coverage | 15+ pages covering different aspects | 5-14 with some variety | under 5, or all say the same thing |
| Content depth | most pages fully cover the visitor's need with specifics | some substance, many generic | mostly boilerplate, or missing what the visitor needs |
| Site structure | logical groups + clear hierarchy | some internal links, no clusters | isolated pages |
| Trust signals | named team, credentials, reviews, detailed About with history | generic (stock photos, no names, vague About) | none |

- Depth means the page does its job, not length; a portfolio or quick-answer page can pass.
- Never GREEN on assumption. A missing About page defers the Trust score. Trust signals overlap C4; reuse its evidence.
- **Output:** WHAT GOOGLE SEES (2-3 sentences) → WHAT'S MISSING → the 4 scores with reasons → BIGGEST GAP → FIX THIS WEEK (1-3) → BOTTOM LINE (one sentence) → WHAT THIS DID NOT CHECK. Owner voice, fixes doable today.

## 6. Leak diagnostic (Desk / Shelves / Basement)

For "what's my website missing?" across Google and AI search as one problem. **Desk** = handed to everyone who asks; **Shelves** = findable if someone looks; **Basement** = in the building, nobody hears about you. Read the money page or stop. Checks 1 and 4 need web search; without it, give the exact searches and mark them Unrated.

1. **Links:** judge the linking page, not domain metrics (`competitors-authority.md`).
2. **Effort /5:** a tool, calculator, template or interactive element; images made for the page; video; information found nowhere else; deeper than the ranking pages. Test: "Could a competitor reproduce this in five minutes with an AI assistant open?" (Overlaps `content.md` §3.)
3. **Engagement, never AI detection:** Finish (a reason to read to the end), Interact (tool, checklist, download), Share (a line or number worth sending). All three "no" is a problem rewriting can't fix.
4. **Mentions:** `"Brand" -site:domain`; does the web describe them the way the homepage does? (`ai-search.md` §4.)
5. **Fan-out:** the money page's 8-12 sub-questions answered (`ai-search.md` A7).

**Output:** a five-line verdict (each check: Desk / Shelves / Basement / Unrated + reason), THE GRADE, and **THE ONE THING**: a single fix, because "if you name three, they will do none". Then WHAT I COULD NOT CHECK.
