#!/usr/bin/env python3
"""
自动化红线与完整性审计脚本：
1. 红线零泄露：零导师/流派/前人名、零截图引用、零繁杂英文黑话缩写
2. 全部 SVG XML 合法性、唯一 ID 隔离与引用一一对应校验
3. 全书内部链接与合订本无重复 ID 校验
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
PAGES_DIR = ROOT / "pages"
DIAGRAMS_DIR = ROOT / "assets" / "diagrams"

FORBIDDEN_NAMES = [
    r"\bDave\b", r"\bDTFX\b", r"\bPac\b", r"\bPacTRADES\b", r"\bStoic\b",
    r"\bPhoton\b", r"\bHigherLows\b", r"\bHigherLowsTrader\b", r"\bStrange\s+Labs\b",
    r"\bPaul\b", r"\bMatt\b", r"\bICT\b", r"\bSMC\b", r"\bWyckoff\b", r"\bMSNR\b",
    r"\bElliott\b", r"\bGann\b", r"\bDexter\b", r"\bCardak\b", r"\bAurelius\b",
    r"\bSeneca\b", r"\bEpictetus\b", r"威科夫", r"斯多葛", r"艾略特", r"江恩",
    r"厕纸党", r"笨蛋盒", r"犹大摆动", r"后翼弃兵", r"独角兽", r"大师班",
]

FORBIDDEN_JARGON = [
    r"\bSNDR\b", r"\biBOS\b", r"\bCHoCH\b", r"\bMSS\b", r"\bCSD\b", r"\bPOI\b",
    r"\bFVG\b", r"\bIFVG\b", r"\bAMD\b", r"\bPO3\b", r"\bSBS\b", r"\bZIL\b",
    r"\bSCE\b", r"\bTBR\b", r"\bPTB\b", r"\bCYOE\b", r"\bFE%\b", r"\bAE%\b",
    r"\bHRL\b", r"\bLRL\b", r"\bIdiot\s+Box\b", r"\bID8\b", r"\bPDH\b",
    r"\bPDL\b", r"\bPDC\b", r"\bPhase\s+[ABCD]\b", r"\bBOS\b", r"\bBSL\b",
    r"\bSSL\b", r"\bEQH\b", r"\bEQL\b", r"\bHTF\b", r"\bLTF\b", r"\bSFP\b",
    r"\bTP1\b", r"\bTP2\b", r"\bDOM\b", r"\bChart\s+Shopping\b", r"\bFOMO\b",
]

FORBIDDEN_SCREENSHOTS = [
    r"\.jpg\b", r"\.jpeg\b", r"\.png\b", r"\.webp\b", r"assets/frames",
]


def scan_patterns(files: list[Path], patterns: list[str], label: str) -> list[str]:
    issues: list[str] = []
    compiled = [(p, re.compile(p, re.I)) for p in patterns]
    for path in files:
        txt = path.read_text(encoding="utf-8")
        for pat_str, rx in compiled:
            for m in rx.finditer(txt):
                line_no = txt.count("\n", 0, m.start()) + 1
                issues.append(f"[{label}] {path.relative_to(ROOT)}:{line_no} matched `{m.group(0)}` (rule {pat_str})")
    return issues


def main() -> int:
    errors: list[str] = []

    md_files = sorted(DOCS_DIR.glob("*.md"))
    svg_files = sorted(DIAGRAMS_DIR.glob("*.svg"))
    html_files = [ROOT / "index.html", ROOT / "full-book.html"] + sorted(PAGES_DIR.glob("*.html"))

    print(f"Found: {len(md_files)} docs, {len(svg_files)} SVG diagrams, {len(html_files)} HTML pages")

    # 1. Zero-leak scans across docs, SVGs, and built HTML
    all_content = md_files + svg_files + html_files
    errors.extend(scan_patterns(all_content, FORBIDDEN_NAMES, "NAME-LEAK"))
    errors.extend(scan_patterns(all_content, FORBIDDEN_JARGON, "JARGON-LEAK"))
    errors.extend(scan_patterns(all_content, FORBIDDEN_SCREENSHOTS, "SCREENSHOT-LEAK"))

    # 2. SVG XML parsing & reference match
    referenced_svgs: set[str] = set()
    for md in md_files:
        txt = md.read_text(encoding="utf-8")
        for m in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", txt):
            fname = Path(m.group(1)).name
            referenced_svgs.add(fname)
            if not (DIAGRAMS_DIR / fname).exists():
                errors.append(f"[MISSING-SVG] {md.name} references missing diagram {fname}")

    actual_svgs = {p.name for p in svg_files}
    unused = actual_svgs - referenced_svgs
    for u in sorted(unused):
        errors.append(f"[UNUSED-SVG] {u} is not referenced in any chapter")

    for svg in svg_files:
        try:
            tree = ET.parse(svg)
            root = tree.getroot()
            if "viewBox" not in root.attrib:
                errors.append(f"[SVG-VIEWBOX] {svg.name} missing viewBox")
        except ET.ParseError as e:
            errors.append(f"[SVG-XML] {svg.name}: {e}")

    # 3. Duplicate ID check inside full-book.html and every page
    for hf in html_files:
        txt = hf.read_text(encoding="utf-8")
        ids = re.findall(r'\bid="([^"]+)"', txt)
        seen: set[str] = set()
        dups: set[str] = set()
        for i in ids:
            if i in seen:
                dups.add(i)
            seen.add(i)
        if dups:
            errors.append(f"[DUP-ID] {hf.relative_to(ROOT)} has duplicate IDs: {sorted(dups)[:10]}")

    # 4. Internal href check
    for hf in html_files:
        txt = hf.read_text(encoding="utf-8")
        for m in re.finditer(r'href="([^"#]+)"', txt):
            href = m.group(1)
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            target = (hf.parent / href).resolve()
            if not target.exists():
                errors.append(f"[BROKEN-LINK] {hf.relative_to(ROOT)} -> {href}")

    if errors:
        print(f"\nFAILED with {len(errors)} issue(s):")
        for e in errors:
            print("  -", e)
        return 1

    print("\nALL AUTOMATED AUDITS PASSED WITH ZERO ISSUES!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
