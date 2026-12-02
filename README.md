# SEO Master

One Agent Skill for a full website audit across **SEO** (technical, on-page, off-page), **AEO** (featured snippets, People Also Ask, voice) and **GEO** (getting cited by ChatGPT, Claude, Gemini, Perplexity, Copilot and Google AI Overviews).

Give it a URL. It returns:
1. **Executive Scorecard**: a weighted 0-10 score across Technical, On-Page/Content, Authority, AEO and GEO, with coverage and confidence shown
2. **Critical blockers**: indexation traps, blocked AI search crawlers, JS-only content, broken schema, failing Core Web Vitals
3. **Competitor benchmark and lagging matrix**: 3-5 competitors compared on keywords, links, content depth, AEO and GEO
4. **Copy-ready fixes**: rewritten titles and H1s, answer-first paragraphs, valid JSON-LD, internal-link targets
5. **30-60-90 day roadmap**: ranked by traffic and AI-citation return

It never invents traffic, backlink counts or AI citation rates. Every number is labelled Verified, Estimated or Not measured.

## Install

### Any agent (Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, Windsurf, OpenCode, Goose, Roo, Kilo and 40+ more)

```bash
npx skills add vamsireddy4/seo-master
```

Useful flags: `-g` installs for your user instead of the current project, `-a '*'` installs into every detected agent, `-y` skips the prompts.

```bash
npx skills add vamsireddy4/seo-master -g -a '*' -y
```

### Claude Code plugin

```
/plugin marketplace add vamsireddy4/seo-master
/plugin install seo-master@seo-master
```

### Gemini CLI extension

```bash
gemini extensions install https://github.com/vamsireddy4/seo-master
```

### Manual install

Copy `skills/seo-master/` into your agent's skills folder: `~/.claude/skills/` for Claude Code, `.cursor/skills/` for Cursor, `~/.codex/skills/` for Codex, or `.agents/skills/` for others.

### Chat apps without skill support (ChatGPT, Gemini web, claude.ai Projects)

Upload or paste `skills/seo-master/SKILL.md` and the four files in `references/` as project knowledge or custom instructions. Then type: "Audit https://example.com". With no code execution, the model runs the same checks by hand from the references.

## Use

```
Audit https://example.com for SEO, AEO and GEO. Competitors: a.com, b.com
```

It also triggers on requests like "why isn't my site cited by ChatGPT", "score my website" or "run a competitor gap analysis".

## Scripts

Every script is plain Python 3 using only the standard library, so there is nothing to install. Each one has a self-check:

```bash
cd skills/seo-master/scripts
for f in *.py; do python3 $f --selftest; done
```

## Sources

Synthesized from AgriciDaniel/claude-seo, leopard627/fire-your-seo-agency, indranilbanerjee/digital-marketing-pro, SNLabat/SEO-GEO-AEO-Skill, beyondtahir/beyondseo, mverab/eGEOagents, coreyhaines31/marketingskills (seo-audit, ai-seo, programmatic-seo), firecrawl/firecrawl-workflows (firecrawl-seo-audit), iannuttall/seo, addyosmani/web-quality-skills (seo) and resciencelab/opc-skills (seo-geo).

Where the sources disagreed, the rule backed by a primary source was kept: Google Search Central, vendor crawler docs, RFC 9309 or web.dev. For example:
- INP replaces FID.
- FAQ and HowTo rich results are not promised.
- llms.txt is reported but never scored.
- Training crawlers and AI search crawlers are judged separately.

MIT licensed.
