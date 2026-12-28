#!/usr/bin/env python3
"""
Static site generator for Price Action 交易系统与知识库.

Compiles `notes/*.md` into `index.html` and `pages/*.html` using only Python
standard library modules. Enforces the editorial design spec:
- Clean warm-paper light/dark typography with theme-adaptive inline SVG diagrams
- No pill/badge/card-grid clutter on index reading list
- No inline <code> elements inside prose (<p>, <li>, <td>)
- Three-line academic tables, clean blockquotes, full-width figures with lightbox hooks
"""

from __future__ import annotations

import html
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES_DIR = ROOT / "notes"
PAGES_DIR = ROOT / "pages"
REPO_URL = "https://github.com/wait2050/pactrades-notes"
SITE_TITLE = "Price Action"
SITE_SUBTITLE = "个人交易系统 · 市场结构 · 供需区域 · 价格行为"
SITE_INTRO = (
    "以最新置顶的个人三周期实战交易系统（4H/15M 结构、Zone 30%/50%/70% 生命周期、15M 波段计数、四大价格预期体系与 2M 双模型入场）为核心，"
    "配套历史 SOP / 2M 入场专册、独立结构交易专著，以及 PacTRADES、Stoic Trader、DTFX、HigherLowsTrader、Photon Trading、Strange Labs、"
    "Thomas Wade 与 MonsterLab（Dexter）共 69 部价格行为与市场结构课程精讲，构建从底层原理到机械执行的统一知识库。"
)

GROUP_DISPLAY_MAP: dict[str, str] = {
    "个人交易系统": "个人交易系统 · 核心总纲（最新置顶）与配套手册",
    "体系总览": "体系总览",
    "PacTRADES 核心课": "PacTRADES 核心九讲",
    "完整策略串联": "Stoic Trader 完整策略与 SBS 模型",
    "PacTRADES NQ 实战复盘": "PacTRADES NQ 实战复盘（15 集）",
    "PacTRADES CYOE 数据与系统构建": "PacTRADES CYOE 数据与系统构建（2 集）",
    "HigherLowsTrader 配套基础课": "HigherLowsTrader 配套基础课（8 集）",
    "Photon Trading 配套基础课": "Photon Trading 配套基础课（8 集）",
    "Strange Labs 拓展模型": "Strange Labs · DTFX 衍生策略",
    "Thomas Wade 第一阶段：核心框架与底层规则": "Thomas Wade 第一阶段 · 核心框架与底层规则（3 讲）",
    "Thomas Wade 第二阶段：“数腿”与核心入场模型": "Thomas Wade 第二阶段 · “数腿”与核心入场模型（3 讲）",
    "Thomas Wade 第三阶段：市场结构专项": "Thomas Wade 第三阶段 · 市场结构专项：趋势线、震荡与反转（4 讲）",
    "Thomas Wade 第四阶段：陷阱、资金管理与全套串联": "Thomas Wade 第四阶段 · 陷阱识别、资金管理与全套规则串联（3 讲）",
    "Thomas Wade 补充：图表与周期选择": "Thomas Wade 补充 · 图表与周期选择（1 讲）",
    "MonsterLab（Dexter）拓展模型": "MonsterLab（Dexter）· ICT 标准差与三段论系列（通读总纲 + 9 集精讲）",
}

THEME_INIT_SCRIPT = (
    "<script>(function(){try{var d=document.documentElement;"
    "var t=localStorage.getItem('pactrades-theme');"
    "if(!t){t=window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}"
    "d.setAttribute('data-theme',t);"
    "if(localStorage.getItem('pactrades-sidebar-collapsed')==='1'){d.setAttribute('data-sidebar','collapsed');}"
    "var w=localStorage.getItem('pactrades-width');"
    "if(w){d.style.setProperty('--content-width',w);}"
    "}catch(e){}})();</script>"
)

WIDTH_CONTROL_HTML = """<div class="width-control">
        <button type="button" class="width-toggle" data-width-toggle aria-label="调整阅读宽度" aria-expanded="false" title="调整阅读宽度">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7l-5 5 5 5"/><path d="M16 7l5 5-5 5"/><path d="M3 12h18"/></svg>
          <span>宽度</span>
        </button>
        <div class="width-popover" hidden>
          <div class="width-popover-head">
            <span>阅读宽度</span>
            <span class="width-value">740px</span>
          </div>
          <input type="range" class="width-slider" min="560" max="1400" step="20" value="740" aria-label="阅读宽度滑块">
          <div class="width-presets">
            <button type="button" class="width-preset-btn" data-width-preset="640px">窄</button>
            <button type="button" class="width-preset-btn" data-width-preset="740px">默认</button>
            <button type="button" class="width-preset-btn" data-width-preset="960px">宽</button>
            <button type="button" class="width-preset-btn" data-width-preset="100%">铺满</button>
          </div>
        </div>
      </div>"""


@dataclass
class Note:
    num: str
    slug: str
    group: str
    title: str
    en_title: str
    channel: str
    video_id: str
    duration: str
    summary: str
    body_md: str
    search_blob: str


def parse_frontmatter(raw_text: str, fallback_slug: str) -> tuple[dict[str, str], str]:
    """Parse simple YAML frontmatter block and return (metadata, body)."""
    text = raw_text.replace("\r\n", "\n").lstrip("\ufeff")
    meta: dict[str, str] = {}
    body = text

    if text.startswith("---\n"):
        end_idx = text.find("\n---\n", 4)
        if end_idx != -1:
            fm_block = text[4:end_idx]
            body = text[end_idx + 5 :]
            for line in fm_block.splitlines():
                line = line.strip()
                if not line or line.startswith("#") or ":" not in line:
                    continue
                key, val = line.split(":", 1)
                key = key.strip()
                val = val.strip()
                if (val.startswith('"') and val.endswith('"')) or (
                    val.startswith("'") and val.endswith("'")
                ):
                    val = val[1:-1]
                val = val.replace('\\"', '"')
                meta[key] = val

    meta.setdefault("slug", fallback_slug)
    meta.setdefault("num", fallback_slug.split("-", 1)[0])
    meta.setdefault("group", "")
    meta.setdefault("title", fallback_slug)
    meta.setdefault("en_title", "")
    meta.setdefault("channel", "PacTRADES")
    meta.setdefault("video_id", "")
    meta.setdefault("duration", "")
    meta.setdefault("summary", "")
    return meta, body.strip()


def mmss_to_seconds(mmss: str) -> int | None:
    """Convert MM:SS or H:MM:SS string into total seconds."""
    parts = mmss.strip().split(":")
    if not all(p.isdigit() for p in parts):
        return None
    if len(parts) == 2:
        return int(parts[0]) * 60 + int(parts[1])
    if len(parts) == 3:
        return int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
    return None


def strip_inline_backticks(text: str) -> str:
    """Strip inline backticks so prose never emits <code> tags."""
    return re.sub(r"`([^`]+)`", r"\1", text)


def format_inline(text: str) -> str:
    """Convert inline Markdown (links, bold, italic, strikethrough) to safe HTML."""
    text = strip_inline_backticks(text)

    # Protect markdown links before escaping & applying emphasis
    placeholders: list[str] = []

    def _link_repl(match: re.Match[str]) -> str:
        label = format_inline_no_links(match.group(1))
        url = match.group(2).strip()
        safe_url = html.escape(url, quote=True)
        attrs = (
            ' target="_blank" rel="noopener noreferrer"'
            if url.startswith(("http://", "https://"))
            else ""
        )
        token = f"\x00LINK{len(placeholders)}\x00"
        placeholders.append(f'<a href="{safe_url}"{attrs}>{label}</a>')
        return token

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _link_repl, text)
    rendered = format_inline_no_links(text)
    for idx, anchor_html in enumerate(placeholders):
        rendered = rendered.replace(f"\x00LINK{idx}\x00", anchor_html)
    return rendered


def format_inline_no_links(text: str) -> str:
    """Escape HTML and format emphasis (**bold**, *italic*, ~~strike~~)."""
    escaped = html.escape(text, quote=False)
    escaped = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", escaped)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", escaped)
    escaped = re.sub(r"~~(.+?)~~", r"<del>\1</del>", escaped)
    return escaped


def split_table_row(line: str) -> list[str]:
    """Split a Markdown table row into stripped cell strings."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    cells = re.split(r"(?<!\\)\|", stripped)
    return [c.replace("\\|", "|").strip() for c in cells]


def is_table_separator(line: str) -> bool:
    """Return True if line is a Markdown table separator row."""
    cells = split_table_row(line)
    if not cells:
        return False
    return all(bool(re.fullmatch(r":?-{3,}:?", c)) for c in cells)


def parse_table_alignments(sep_line: str) -> list[str]:
    """Extract CSS text-align values from a table separator row."""
    aligns: list[str] = []
    for c in split_table_row(sep_line):
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    return aligns


def render_figure(alt_raw: str, src: str, video_id: str) -> str:
    """Render a full-width figure with minimal caption + optional YouTube timestamp link."""
    alt_clean = strip_inline_backticks(alt_raw).strip()
    caption_text = alt_clean
    mmss = ""
    if "|" in alt_clean:
        parts = alt_clean.rsplit("|", 1)
        caption_text = parts[0].strip()
        mmss = parts[1].strip()

    safe_src = html.escape(src.strip(), quote=True)
    safe_caption = html.escape(caption_text, quote=True)

    sec = mmss_to_seconds(mmss) if mmss else None
    video_url = ""
    if video_id and sec is not None:
        video_url = f"https://www.youtube.com/watch?v={video_id}&t={sec}s"

    data_attrs = f' data-caption="{safe_caption}"'
    if video_url:
        safe_vurl = html.escape(video_url, quote=True)
        safe_mmss = html.escape(mmss, quote=True)
        data_attrs += f' data-video-url="{safe_vurl}" data-mmss="{safe_mmss}"'
        figcaption_html = (
            f"{safe_caption} · "
            f'<a href="{safe_vurl}" target="_blank" rel="noopener noreferrer">'
            f"▶ 跳转原片 {safe_mmss}</a>"
        )
    else:
        figcaption_html = safe_caption

    # Inline local SVG diagrams so they automatically adapt to light/dark CSS themes
    if src.strip().lower().endswith(".svg") and not src.strip().startswith(("http://", "https://")):
        svg_path = (PAGES_DIR / src.strip()).resolve()
        if svg_path.exists():
            svg_markup = svg_path.read_text(encoding="utf-8").strip()
            return (
                f'<figure class="article-figure article-figure--svg">\n'
                f'  <div class="svg-stage" role="button" tabindex="0" '
                f'aria-label="放大查看示意图：{safe_caption}"{data_attrs}>\n'
                f"{svg_markup}\n"
                f"  </div>\n"
                f"  <figcaption>{figcaption_html}（点击图解可全屏放大）</figcaption>\n"
                f"</figure>"
            )

    return (
        f'<figure class="article-figure">\n'
        f'  <img src="{safe_src}" alt="{safe_caption}" loading="lazy"{data_attrs}>\n'
        f"  <figcaption>{figcaption_html}</figcaption>\n"
        f"</figure>"
    )


IMAGE_LINE_RE = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+)\)\s*$")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
ORDERED_RE = re.compile(r"^(\s*)\d+\.\s+(.+)$")
UNORDERED_RE = re.compile(r"^(\s*)[-*+]\s+(.+)$")
TASK_RE = re.compile(r"^\[( |x|X)\]\s+(.+)$")


def render_markdown(md_text: str, video_id: str) -> tuple[str, list[tuple[str, str]]]:
    """Render Markdown document to HTML and return (html_str, h2_toc_items)."""
    lines = md_text.replace("\r\n", "\n").splitlines()
    blocks: list[str] = []
    toc: list[tuple[str, str]] = []
    h2_count = 0
    h3_count = 0

    i = 0
    n = len(lines)

    def is_block_start(idx: int) -> bool:
        ln = lines[idx]
        s = ln.strip()
        if not s:
            return True
        if HEADING_RE.match(ln) or IMAGE_LINE_RE.match(s):
            return True
        if s.startswith(">") or re.fullmatch(r"[-*_]{3,}", s):
            return True
        if UNORDERED_RE.match(ln) or ORDERED_RE.match(ln):
            return True
        if idx + 1 < n and "|" in ln and is_table_separator(lines[idx + 1]):
            return True
        return False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.fullmatch(r"[-*_]{3,}", stripped):
            blocks.append("<hr>")
            i += 1
            continue

        # Standalone image -> Figure
        img_match = IMAGE_LINE_RE.match(stripped)
        if img_match:
            blocks.append(render_figure(img_match.group(1), img_match.group(2), video_id))
            i += 1
            continue

        # Headings
        hd_match = HEADING_RE.match(line)
        if hd_match:
            level = len(hd_match.group(1))
            raw_title = hd_match.group(2).strip()
            clean_title = strip_inline_backticks(raw_title)
            if level == 2:
                h2_count += 1
                hid = f"sec-{h2_count}"
                toc.append((hid, re.sub(r"\*\*([^*]+)\*\*", r"\1", clean_title)))
                blocks.append(f'<h2 id="{hid}">{format_inline(raw_title)}</h2>')
            elif level == 3:
                h3_count += 1
                hid = f"sub-{h3_count}"
                blocks.append(f'<h3 id="{hid}">{format_inline(raw_title)}</h3>')
            else:
                blocks.append(f"<h{level}>{format_inline(raw_title)}</h{level}>")
            i += 1
            continue

        # Table (academic three-line table)
        if i + 1 < n and "|" in line and is_table_separator(lines[i + 1]):
            headers = split_table_row(line)
            aligns = parse_table_alignments(lines[i + 1])
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1

            th_html = "".join(
                f'<th style="text-align:{aligns[idx] if idx < len(aligns) else "left"}">'
                f"{format_inline(cell)}</th>"
                for idx, cell in enumerate(headers)
            )
            tr_html_list: list[str] = []
            for row in rows:
                tds = "".join(
                    f'<td style="text-align:{aligns[idx] if idx < len(aligns) else "left"}">'
                    f"{format_inline(row[idx] if idx < len(row) else '')}</td>"
                    for idx in range(len(headers))
                )
                tr_html_list.append(f"<tr>{tds}</tr>")
            blocks.append(
                '<div class="table-wrap">\n'
                "<table>\n"
                f"  <thead><tr>{th_html}</tr></thead>\n"
                f"  <tbody>\n    {''.join(tr_html_list)}\n  </tbody>\n"
                "</table>\n"
                "</div>"
            )
            continue

        # Blockquote
        if stripped.startswith(">"):
            quote_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                q_line = re.sub(r"^>\s?", "", lines[i].strip())
                quote_lines.append(q_line)
                i += 1
            # Render inner paragraphs separated by empty lines inside quote
            inner_parts: list[str] = []
            cur_para: list[str] = []
            for ql in quote_lines:
                if not ql:
                    if cur_para:
                        inner_parts.append(f"<p>{format_inline(' '.join(cur_para))}</p>")
                        cur_para = []
                else:
                    cur_para.append(ql)
            if cur_para:
                inner_parts.append(f"<p>{format_inline(' '.join(cur_para))}</p>")
            blocks.append(f"<blockquote>{''.join(inner_parts)}</blockquote>")
            continue

        # Lists (unordered, ordered, checklist)
        if UNORDERED_RE.match(line) or ORDERED_RE.match(line):
            list_html, i = parse_list_block(lines, i)
            blocks.append(list_html)
            continue

        # Paragraph
        para_lines: list[str] = [stripped]
        i += 1
        while i < n and not is_block_start(i):
            para_lines.append(lines[i].strip())
            i += 1
        blocks.append(f"<p>{format_inline(' '.join(para_lines))}</p>")

    return "\n".join(blocks), toc


def parse_list_block(lines: list[str], start: int) -> tuple[str, int]:
    """Parse top-level and one-level nested ordered/unordered/task lists."""
    n = len(lines)
    first_line = lines[start]
    is_ordered = bool(ORDERED_RE.match(first_line))
    base_indent = len(first_line) - len(first_line.lstrip(" "))

    items: list[tuple[bool, bool, str, list[str]]] = []
    has_tasks = False
    i = start

    while i < n:
        ln = lines[i]
        if not ln.strip():
            # Look ahead: if next non-empty line is same list item level, keep going?
            # Standard tight lists break on blank lines unless indented; stop on blank line.
            break

        indent = len(ln) - len(ln.lstrip(" "))
        m_ul = UNORDERED_RE.match(ln)
        m_ol = ORDERED_RE.match(ln)

        if indent < base_indent:
            break

        if indent == base_indent:
            if is_ordered and m_ol:
                item_text = m_ol.group(2).strip()
            elif not is_ordered and m_ul:
                item_text = m_ul.group(2).strip()
            else:
                break

            task_m = TASK_RE.match(item_text)
            if task_m:
                has_tasks = True
                checked = task_m.group(1).lower() == "x"
                items.append((True, checked, task_m.group(2).strip(), []))
            else:
                items.append((False, False, item_text, []))
            i += 1
        elif indent > base_indent and (m_ul or m_ol):
            if not items:
                break
            sub_html, i = parse_list_block(lines, i)
            items[-1][3].append(sub_html)
        else:
            # Continuation line for previous list item
            if items and ln.strip():
                is_t, chk, txt, subs = items[-1]
                items[-1] = (is_t, chk, f"{txt} {ln.strip()}", subs)
                i += 1
            else:
                break

    tag = "ol" if is_ordered else "ul"
    cls = ' class="checklist"' if (not is_ordered and has_tasks) else ""
    li_parts: list[str] = []
    for is_task, checked, text, sub_lists in items:
        inline = format_inline(text)
        sub_str = "".join(sub_lists)
        if is_task:
            chk_attr = " checked" if checked else ""
            li_parts.append(
                f'<li><label class="check-label">'
                f'<input type="checkbox" class="check-input"{chk_attr}>'
                f"<span>{inline}</span></label>{sub_str}</li>"
            )
        else:
            li_parts.append(f"<li>{inline}{sub_str}</li>")

    return f"<{tag}{cls}>\n" + "\n".join(li_parts) + f"\n</{tag}>", i


def render_lesson_page(
    note: Note,
    prev_note: Note | None,
    next_note: Note | None,
) -> str:
    """Render a complete standalone HTML lesson page."""
    body_html, toc_items = render_markdown(note.body_md, note.video_id)

    if note.num == "SYS":
        kicker = "个人交易系统 · 最新置顶总纲"
    elif note.num == "SOP":
        kicker = "个人交易系统 · SOP"
    elif note.num == "2M":
        kicker = "个人交易系统 · 2M 入场专册"
    elif note.num == "ML":
        kicker = "MonsterLab（Dexter）· 九讲通读总纲"
    elif note.num == "00":
        kicker = "总览"
    else:
        kicker = f"第 {note.num} 讲"

    is_system_doc = note.num in {"SYS", "SOP", "2M", "ML"}
    meta_parts: list[str] = []
    if note.en_title:
        if is_system_doc:
            meta_parts.append(html.escape(note.en_title))
        else:
            meta_parts.append(f"原片：{html.escape(note.en_title)}")
    if note.channel:
        meta_parts.append(html.escape(note.channel))
    if note.duration:
        if is_system_doc:
            meta_parts.append(html.escape(note.duration))
        else:
            meta_parts.append(f"时长 {html.escape(note.duration)}")
    if note.video_id:
        yt_url = f"https://www.youtube.com/watch?v={html.escape(note.video_id, quote=True)}"
        meta_parts.append(
            f'<a href="{yt_url}" target="_blank" rel="noopener noreferrer">▶ 在 YouTube 观看</a>'
        )
    meta_html = " · ".join(meta_parts)

    toc_links_html = "\n".join(
        f'        <li class="toc-item"><a class="toc-link" href="#{html.escape(hid)}">'
        f"{html.escape(label)}</a></li>"
        for hid, label in toc_items
    )

    def _nav_label(n: Note) -> str:
        if n.num == "SYS":
            return "个人交易系统总纲"
        if n.num == "SOP":
            return "交易系统 SOP"
        if n.num == "2M":
            return "2M 入场专册"
        if n.num == "ML":
            return "MonsterLab 通读总纲"
        if n.num == "00":
            return "总览"
        return f"第 {n.num} 讲"

    prev_html = ""
    if prev_note is not None:
        p_label = _nav_label(prev_note)
        prev_html = (
            f'      <div class="page-nav-item page-nav-item--prev">\n'
            f'        <a href="{html.escape(prev_note.slug, quote=True)}.html">\n'
            f'          <span class="page-nav-label">← 上一篇 · {html.escape(p_label)}</span>\n'
            f'          <span class="page-nav-title">{html.escape(prev_note.title)}</span>\n'
            f"        </a>\n"
            f"      </div>"
        )

    next_html = ""
    if next_note is not None:
        n_label = _nav_label(next_note)
        next_html = (
            f'      <div class="page-nav-item page-nav-item--next">\n'
            f'        <a href="{html.escape(next_note.slug, quote=True)}.html">\n'
            f'          <span class="page-nav-label">下一篇 · {html.escape(n_label)} →</span>\n'
            f'          <span class="page-nav-title">{html.escape(next_note.title)}</span>\n'
            f"        </a>\n"
            f"      </div>"
        )

    page_title = f"{kicker} · {note.title} — {SITE_TITLE}"

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(page_title)}</title>
  <meta name="description" content="{html.escape(note.summary or note.title, quote=True)}">
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">
  {THEME_INIT_SCRIPT}
  <link rel="stylesheet" href="../assets/css/style.css">
</head>
<body data-slug="{html.escape(note.slug, quote=True)}">
  <header class="mobile-bar">
    <button type="button" class="mobile-menu-btn" id="mobile-menu-btn" aria-label="打开目录" aria-expanded="false">☰ 目录</button>
    <a class="mobile-bar-title" href="../index.html">{html.escape(SITE_TITLE)}</a>
    <button type="button" class="theme-toggle" data-theme-toggle aria-label="切换主题">深色</button>
  </header>

  <div class="sidebar-backdrop" id="sidebar-backdrop"></div>

  <aside class="sidebar" id="sidebar">
    <div class="sidebar-brand">
      <a class="sidebar-title" href="../index.html">{html.escape(SITE_TITLE)}</a>
      <p class="sidebar-subtitle">{html.escape(SITE_SUBTITLE)}</p>
    </div>

    <div class="sidebar-actions">
      <a class="back-link" href="../index.html">← 返回目录</a>
      <div class="sidebar-action-btns">
        <button type="button" class="theme-toggle" data-theme-toggle aria-label="切换主题">深色</button>
        <button type="button" class="sidebar-collapse-btn" data-sidebar-toggle aria-label="收起侧边栏" aria-expanded="true" title="收起侧边栏 (快捷键 [)">« 收起</button>
      </div>
    </div>

    <nav class="toc" aria-label="本讲目录">
      <p class="toc-heading">本讲目录</p>
      <ul class="toc-list">
{toc_links_html}
      </ul>
    </nav>
  </aside>

  <button type="button" class="sidebar-expand-btn" data-sidebar-toggle aria-label="展开侧边栏" aria-expanded="false" title="展开侧边栏 (快捷键 [)">☰ 目录</button>

  <div class="reader-controls">
    {WIDTH_CONTROL_HTML}
    <button type="button" class="theme-toggle reader-theme-toggle" data-theme-toggle aria-label="切换主题">深色</button>
  </div>

  <main class="main-content">
    <article class="article-container">
      <header class="article-header">
        <p class="article-kicker">{html.escape(kicker)}</p>
        <h1 class="article-title">{html.escape(note.title)}</h1>
        <p class="article-meta">{meta_html}</p>
      </header>

      <div class="prose">
{body_html}
      </div>

      <nav class="page-nav" aria-label="章节导航">
{prev_html}
{next_html}
      </nav>
    </article>
  </main>

  <div class="lightbox" id="lightbox" hidden aria-hidden="true" role="dialog" aria-modal="true" aria-label="查看大图">
    <button type="button" class="lightbox-close" aria-label="关闭大图">×</button>
    <img class="lightbox-img" src="" alt="">
    <div class="lightbox-svg" hidden></div>
    <p class="lightbox-caption"></p>
  </div>

  <script src="../assets/js/app.js"></script>
</body>
</html>
"""


def render_lesson_item(note: Note) -> str:
    """Render a single numbered lesson list item."""
    en_line = (
        f'\n            <p class="lesson-en">{html.escape(note.en_title)}</p>'
        if note.num != "00" and note.en_title
        else ""
    )
    duration_span = (
        f'<span class="lesson-duration">{html.escape(note.duration)}</span>'
        if note.duration
        else ""
    )
    summary_line = (
        f'\n            <p class="lesson-summary">{html.escape(note.summary)}</p>'
        if note.summary
        else ""
    )
    return (
        f'          <li class="lesson-item" data-search="{html.escape(note.search_blob, quote=True)}">\n'
        f'            <span class="lesson-num">{html.escape(note.num)}</span>\n'
        f'            <div class="lesson-body">\n'
        f'              <div class="lesson-head">\n'
        f'                <a class="lesson-link" href="pages/{html.escape(note.slug, quote=True)}.html">{html.escape(note.title)}</a>\n'
        f"                {duration_span}\n"
        f"              </div>{en_line}{summary_line}\n"
        f"            </div>\n"
        f"          </li>"
    )


def render_index_page(notes: list[Note]) -> str:
    """Render the clean editorial index.html page with Personal Trading System first."""
    system_notes = [n for n in notes if n.group == "个人交易系统"]
    other_notes = [n for n in notes if n.group != "个人交易系统"]

    def _build_groups_html(items: list[Note]) -> str:
        groups: list[tuple[str, list[Note]]] = []
        for note in items:
            label = GROUP_DISPLAY_MAP.get(note.group, note.group or "其他")
            if not groups or groups[-1][0] != label:
                groups.append((label, [note]))
            else:
                groups[-1][1].append(note)

        parts: list[str] = []
        for label, group_notes in groups:
            items_str = "\n".join(render_lesson_item(n) for n in group_notes)
            parts.append(
                f'      <section class="lesson-group">\n'
                f'        <h2 class="group-heading">{html.escape(label)}</h2>\n'
                f'        <ol class="lesson-list">\n'
                f"{items_str}\n"
                f"        </ol>\n"
                f"      </section>"
            )
        return "\n".join(parts)

    system_body = _build_groups_html(system_notes)
    groups_body = _build_groups_html(other_notes)
    empty_hidden = " hidden" if notes else ""

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(SITE_TITLE)}</title>
  <meta name="description" content="{html.escape(SITE_INTRO, quote=True)}">
  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
  {THEME_INIT_SCRIPT}
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
  <div class="index-shell">
    <div class="index-topbar">
      <a class="index-repo-link" href="{REPO_URL}" target="_blank" rel="noopener noreferrer">GitHub 仓库 ↗</a>
      <div class="topbar-actions">
        {WIDTH_CONTROL_HTML}
        <button type="button" class="theme-toggle" data-theme-toggle aria-label="切换主题">深色</button>
      </div>
    </div>

    <header class="index-header">
      <h1 class="index-title">{html.escape(SITE_TITLE)}</h1>
      <p class="index-intro">{html.escape(SITE_INTRO)}</p>
      <div class="search-wrap">
        <input
          type="search"
          id="lesson-search"
          class="search-input"
          placeholder="搜索系统、课程或关键词（例如：SOP、2M、黄金、Maven、供需区、21 EMA）…"
          aria-label="搜索课程与交易系统"
          autocomplete="off"
        >
      </div>
      <p class="search-status" id="search-status" aria-live="polite"></p>
    </header>

    <main>
      <div id="lesson-groups">
{system_body}
      <section class="lesson-group">
        <h2 class="group-heading">独立专著 · 完整结构交易体系</h2>
        <ol class="lesson-list">
          <li class="lesson-item" data-search="市场结构的秩序与判断 结构交易体系 客观框架 主观判断 六维读盘术 实盘体检卡 90天跃迁 structure-trading-system">
            <span class="lesson-num">★</span>
            <div class="lesson-body">
              <div class="lesson-head">
                <a class="lesson-link" href="structure-trading-system/index.html">《市场结构的秩序与判断》完整结构交易知识体系（10 篇专著 + 28 幅矢量图解）</a>
                <span class="lesson-duration">独立站 · 含全书合订 &amp; 实盘体检卡</span>
              </div>
              <p class="lesson-summary">从市场拍卖与订单失衡第一性原理出发，以「客观框架为铁轨 × 六维主观判断为方向盘」构建统一自洽的结构交易体系。<a href="structure-trading-system/pages/00-preface.html">从第 00 篇序言开始 →</a> · <a href="structure-trading-system/full-book.html">全书单页合订本 →</a> · <a href="structure-trading-system/pages/09-live-playbook.html">实盘体检卡 →</a></p>
            </div>
          </li>
        </ol>
      </section>
{groups_body}
      </div>
      <p class="empty-search" id="empty-search"{empty_hidden}>未找到匹配的课程笔记。</p>
    </main>

    <footer class="site-footer">
      <span>{html.escape(SITE_TITLE)} · MIT License © 2026 wait2050</span>
      <a href="{REPO_URL}" target="_blank" rel="noopener noreferrer">GitHub 仓库 ↗</a>
    </footer>
  </div>

  <script src="assets/js/app.js"></script>
</body>
</html>
"""


def sort_key(note: Note) -> tuple[int, int, str]:
    """Order SYS first (pinned #1), then SOP, then 2M entry guide, then 00-overview, then 01..60, ML master guide, 61..69."""
    if note.num == "SYS":
        return (-3, 0, note.slug)
    if note.num == "SOP":
        return (-2, 0, note.slug)
    if note.num == "2M":
        return (-1, 0, note.slug)
    if note.num == "ML":
        return (60, 1, note.slug)
    try:
        return (int(note.num), 0, note.slug)
    except ValueError:
        return (999, 0, note.slug)


def load_notes() -> list[Note]:
    """Read and parse all Markdown notes from `notes/*.md`."""
    if not NOTES_DIR.exists():
        return []

    notes: list[Note] = []
    for path in sorted(NOTES_DIR.glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw, path.stem)
        plain_body = re.sub(r"[#*_`>\[\]()!|]", " ", body)
        plain_body = re.sub(r"\s+", " ", plain_body).strip()
        group_label = GROUP_DISPLAY_MAP.get(meta["group"], meta["group"])
        search_blob = " ".join(
            [
                meta["num"],
                group_label,
                meta["title"],
                meta["en_title"],
                meta["summary"],
                meta["channel"],
                plain_body[:1500],
            ]
        )
        notes.append(
            Note(
                num=meta["num"],
                slug=meta["slug"],
                group=meta["group"],
                title=meta["title"],
                en_title=meta["en_title"],
                channel=meta["channel"],
                video_id=meta["video_id"],
                duration=meta["duration"],
                summary=meta["summary"],
                body_md=body,
                search_blob=search_blob,
            )
        )

    notes.sort(key=sort_key)
    return notes


def build() -> None:
    """Build index.html and pages/*.html from notes/*.md."""
    PAGES_DIR.mkdir(parents=True, exist_ok=True)
    notes = load_notes()

    # Remove stale generated HTML files if a note was renamed/removed
    expected_files = {f"{n.slug}.html" for n in notes}
    for existing in PAGES_DIR.glob("*.html"):
        if existing.name not in expected_files:
            existing.unlink()

    for idx, note in enumerate(notes):
        prev_note = notes[idx - 1] if idx > 0 else None
        next_note = notes[idx + 1] if idx + 1 < len(notes) else None
        page_html = render_lesson_page(note, prev_note, next_note)
        (PAGES_DIR / f"{note.slug}.html").write_text(page_html, encoding="utf-8")

    index_html = render_index_page(notes)
    (ROOT / "index.html").write_text(index_html, encoding="utf-8")
    print(f"Built index.html and {len(notes)} page(s) in {PAGES_DIR}")


if __name__ == "__main__":
    build()
