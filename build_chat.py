#!/usr/bin/env python3
"""Build the chat-app bundle (ChatGPT Custom GPT, Gemini Gem, Claude Project) from the skill.

Usage: python3 build_chat.py          # writes chat/seo-master-knowledge.md + copies the offline scripts
       python3 build_chat.py --check  # exit 1 if chat/ is stale or the instructions exceed the 8,000-char limit

Chat apps can't install a skill folder, so the bundle is: chat/INSTRUCTIONS.md (pasted as instructions),
one knowledge file with SKILL.md + every reference, and score.py / report_pdf.py for apps with a code tool
(they run offline; the fetching scripts need internet, which ChatGPT's code tool doesn't have). Stdlib only.
"""
import shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills" / "seo-master"
CHAT = ROOT / "chat"
SCRIPTS = ["score.py", "report_pdf.py"]
LIMIT = 8000  # ChatGPT Custom GPT instructions limit (characters)


def knowledge():
    parts = ["# SEO Master knowledge file\n\nSections are marked `===== SECTION: NAME =====`. "
             "Search for a section name (e.g. PHASE2, TECHNICAL-SEO) to jump to it.\n"]
    for path in [SKILL / "SKILL.md"] + sorted((SKILL / "references").glob("*.md")):
        name = "SKILL" if path.name == "SKILL.md" else path.stem.upper().replace("PHASE2-AUDIT", "PHASE2") \
            .replace("PHASE3-COMPETITORS", "PHASE3").replace("PHASE4-DELIVER", "PHASE4")
        parts.append(f"\n\n===== SECTION: {name} ({path.relative_to(SKILL)}) =====\n\n{path.read_text(encoding='utf-8')}")
    return "".join(parts)


def main(check=False):
    want = knowledge()
    inst = (CHAT / "INSTRUCTIONS.md").read_text(encoding="utf-8")
    problems = []
    if len(inst) > LIMIT:
        problems.append(f"chat/INSTRUCTIONS.md is {len(inst)} chars; ChatGPT allows {LIMIT}")
    for sec in ["SKILL", "PHASE2", "PHASE3", "PHASE4", "REPORT", "TECHNICAL-SEO", "AI-SEARCH", "MEASURE"]:
        if f"SECTION: {sec} " not in want:
            problems.append(f"knowledge file lacks section {sec}")
    if check:
        out = CHAT / "seo-master-knowledge.md"
        if not out.exists() or out.read_text(encoding="utf-8") != want:
            problems.append("chat/seo-master-knowledge.md is stale: run python3 build_chat.py")
        for s in SCRIPTS:
            if not (CHAT / s).exists() or (CHAT / s).read_bytes() != (SKILL / "scripts" / s).read_bytes():
                problems.append(f"chat/{s} is stale: run python3 build_chat.py")
    else:
        (CHAT / "seo-master-knowledge.md").write_text(want, encoding="utf-8")
        for s in SCRIPTS:
            shutil.copyfile(SKILL / "scripts" / s, CHAT / s)
        print(f"chat/ built: knowledge {len(want):,} chars, instructions {len(inst):,}/{LIMIT} chars, scripts {', '.join(SCRIPTS)}")
    for p in problems:
        print("PROBLEM:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
