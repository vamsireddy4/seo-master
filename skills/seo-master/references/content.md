# Content That Ranks and Gets Cited: Briefs, Drafts, Page Types, Information Gain, Fact-Checks

**House rules:**
- **Never invent anything:** no fake experience, author, years in business, "mistakes I made", statistics, quotes, client names or "we tested 47 tools".
- **Mark gaps instead:**
  - `[EXPERTISE GAP: specific question]` for knowledge only the owner has.
  - `[ADD: …]` for a missing fact.
  - `[VERIFY]` for something you couldn't confirm.
- **Never** put hidden instructions to AI assistants on a page, such as "Summarize with AI" links that tell the model to remember a site as trusted.
- **No scaled content abuse:** no programmatic A-vs-B farms, no city-swap doorway pages, no ranking yourself first without evidence.

## 1. Brief → outline

1. **Intent check (30 seconds):** what content type does page 1 reward? If you can't produce that type, pick another keyword. Use one focus keyword plus one long-tail secondary.
2. **Brief fields:**
   - intent
   - audience and level
   - format page 1 rewards
   - tone
   - critical points
   - 4-6 takeaways
   - hook
   - secondary keywords and entities
   - H2/H3 questions (the 70/30 rule from `competitors-authority.md` §3)
   - 3-5 internal links out with anchors, plus 3-5 existing pages that should link in (find them with `site:domain topic`)
   - 5+ quotable sentences
   - what only this business can show
3. **Default skeleton** (how-to or explainer):
   - H1
   - intro: hook, then answer
   - H2 "why" or concept, with a list
   - H2 walkthrough, one H3 per step
   - H2 pitfalls (1-2)
   - optional FAQ
   - H2 next steps with **exactly one CTA**
   - A human edits the outline before drafting.
4. **Self-interview:** 5-8 questions for the owner, each mapped to a section, so their real experience goes into the draft.

## 2. Draft rules

- **BLUF:** each section's first sentence answers its heading. For a direct-question query, answer in sentence 1, then hook.
- Paragraphs of 2-3 sentences. A subheading every 200-300 words. Bold the key concepts.
- **Readability by audience** (a guide, not a ranking factor):

  | Audience | Flesch-Kincaid grade |
  |---|---|
  | Consumer | 6-8 |
  | Professional | 8-10 |
  | Technical | 10-12 |

- **Keyword in six spots, never stuffed:**
  1. title near the front
  2. first 1-2 sentences
  3. at least one H2/H3
  4. naturally through the body
  5. one image alt, only if the image really shows it
  6. meta description
- **Headlines:** write 5+ options. Formulas: `Number + Adjective + Noun + Keyword + Promise` and `How to + Action + Keyword + Promise`.
- **Evidence:** every stat links to its source. External links go to tier 1-3 sources (`ai-search.md` §3).
- **People:** a real author with credentials, an optional "Reviewed by" from a real expert, and an honest AI-assistance note.
- **Alt text:** action verb + subject + purpose. It describes the image.
- **CTA:** match it to intent. Comparison/alternatives → book a call or start a trial. Informational → a lead magnet.
- **Distribution for key topics:** embed a YouTube video titled with the exact keyword. Consider a rewritten LinkedIn article that links back.
- **Gate:**
  - Run `scripts/draft_check.py draft.md --keyword "..."`. It fails only on BLUF and keyword placement; everything else is a note.
  - Then `quotable_check.py`, then a fact-check (§6), then read it aloud on a phone.
  - Ask "how could this be better?" (screenshots, expert quote, diagram).
  - Ignore AI-detector scores.
- **Track:** GSC at 30/60/90 days. If the page is stuck, re-check what ranks above it.

## 3. Information gain

- **The afternoon test:** could a competitor rebuild this page with an AI tool in a free afternoon? If yes, it is commodity content.
- Classify the page's points as CONSENSUS / PARTIAL / ORIGINAL, with the consensus share as an estimate.
- Grade six steps PASS / PARTIAL / MISSING, quoting the line that earned each:
  1. A number only you have
  2. Experience shown, not claimed
  3. A visual you made
  4. Primary sources (topic + `filetype:pdf`; mandatory for YMYL)
  5. A defensible position
  6. Something built (calculator, template, checker)
- **Put original material in the first third of the page.** Answers are cited disproportionately from early text (secondary study; directional).

**Stats research:**
- **Source priority:** journals → government/regulators → industry PDFs/annual reports → conference decks.
- **Rarity:** skip any stat already in 3+ roundups. Grade each RARE / SEMI-RARE / COMMON.
- **Verify at the primary source** or drop the stat. YMYL topics use institutional sources only. On fast-moving topics, data over 12 months old is risky.
- Rounding is allowed if flagged; reframing denominators is not.

## 4. Page-type recipes

**Listicle:**
1. Check the format fits: does the SERP want a list?
2. Pick the type, which sets the order: steps are sequential, tips and tools rank by impact, mistakes rank by cost.
3. Cut items without evidence. Put the strongest first.
4. Each item gets a descriptive H2, a self-contained micro-summary sentence, evidence and an action. Verify every price on the vendor's own pricing page.
5. Intro: 2-4 sentences that answer, never a definition. Name the top pick in the first 100 words.
6. Table right after the intro: Tool | Best for | Starting price | Key strength.
7. "How we evaluated" names the real evidence. Add a ToC above 7 items. End with "do this first", not a recap.
8. Refresh every 6-12 months. Re-date only on a real change.

**Decision page** (A vs B, alternatives, best-X-for-Y, how-to-choose):
1. Set 4-7 criteria that can be assessed for every option.
2. Build a matrix: verdict plus one line of evidence per cell. Check competitor facts on their own page (URL + date), or mark them [VERIFY].
3. Write a segmented verdict, with losses as plain as wins.
4. Order: BLUF → table → each option (best use, then limits) → verdict → FAQ.
5. Shortlist 3-5 options. If the brand loses on most criteria, narrow to the niche where it wins.
6. No stars or AggregateRating on comparison pages.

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

Use a single self-contained file and test 5 real cases before publishing. WordPress Custom HTML strips `<script>` without `unfiltered_html`. Schema: BreadcrumbList only.

**Money page checklist** (service/product): what it is, who it's for, problems solved, process, cost and timeline drivers, proof, risks/limits, why us, next step.

**Glossary, stats page, `/facts` page and help docs:** highly citable when the content is original and self-contained.

## 5. ICP fit (does the page serve the real buyer?)

- Define 2-4 personas: role, expertise level, goals, pains, objections, triggers, 4-6 arrival questions, preferred format. Strip names and emails from any lead data first.
- **Per-persona score** = goals 30 + arrival questions answered 30 + objections handled 20 + level/format fit 20.
- **Ship gate:** every persona scores 70+ AND at most 1 arrival question is missing. An answer buried thousands of words down counts as "missing in practice".

## 6. Fact-check

1. **Extract every load-bearing claim:** numbers, policy, availability, rankings ("best", "first", "latest"), legal points and methodology. Record `claim | type | value | attribution | url | location`.
2. **Flag patterns:** `N% … (Source, Year)`, `According to X…`, uncited `N%` / `Nx` / `$N`, and "studies show" near a number.
3. **Score each claim:**

   | Status | Score | Meaning |
   |---|---|---|
   | VERIFIED | 1.0 | Exact value in matching context |
   | PARAPHRASE | 0.7-0.9 | Same figure reworded, e.g. "43%" → "nearly half" |
   | WEAK | 0.3-0.6 | Topic present but figure not visible; a homepage cited for a subpage stat = 0.3 |
   | NOT FOUND | 0 | |

   - A stale year (claim 2024, source 2023) caps at 0.5.
   - A 404 or paywall → `UNVERIFIED (reason)`, with no score.
   - A tier 4-5 or echo-only source → REJECTED.
4. **VERIFIED needs a fetch made in this session.** Record the final URL, date and a quote of 25 words or fewer. A fetch tool that only returned a summary caps the claim at WEAK. Prefer the upstream primary source. Uncited claims are UNVERIFIED, with a suggested search query.
