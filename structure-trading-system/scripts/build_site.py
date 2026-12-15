#!/usr/bin/env python3
"""
零第三方依赖静态书籍构建器
将 docs/*.md 与 assets/diagrams/*.svg 编译为：
  - index.html（书籍首页 + 全文搜索）
  - pages/<slug>.html（各章独立阅读页，内联自适应 SVG、TOC 与灯箱）
  - full-book.html（全书单页合订本，支持浏览器直接打印导出 PDF）
"""

from __future__ import annotations

import html
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
PAGES_DIR = ROOT / "pages"
DIAGRAMS_DIR = ROOT / "assets" / "diagrams"

PART_ORDER = [
    ("导论", "回到市场物理本质，确立“客观框架 × 主观判断”双引擎与全书极简概念"),
    ("第一卷 · 客观骨架", "建立零歧义的盘面坐标系：结构防线、波段寿命、真墙定位与流动性燃料"),
    ("第二卷 · 动态演进与主观判断", "从机械识图跃迁到动态读盘：三态切换、第一秒识区间与六维主观判断术"),
    ("第三卷 · 临盘执行与系统修炼", "入场收敛、出场与风险数学，以及面向主观判断的 90 天刻意进阶路径"),
    ("附录 · 实战落地", "开盘照做的一页式红线决策卡、六维主观读盘交互体检表与复盘模板"),
]

INTERACTIVE_SCORECARD_HTML = """
<div class="scorecard-app" id="liveScorecard">
  <div class="sc-head">
    <h3>交互式盘中体检卡：客观红线 × 六维主观成色</h3>
    <button type="button" class="sc-reset-btn" id="scResetBtn">清空重评（下一笔）</button>
  </div>
  <div class="sc-body">
    <div class="sc-section-title">第一关 · 四条客观框架底线（全部勾选才具入场资格）</div>
    <div class="sc-grid">
      <label class="sc-check"><input type="checkbox" id="sc-obj-1" data-group="obj"><span class="sc-check-text"><strong>1. 方向与象限清晰</strong>大中周期实体受保护防线明确，处于顺大顺小，或空间足够 ≥ 3R 的顺内回调。</span></label>
      <label class="sc-check"><input type="checkbox" id="sc-obj-2" data-group="obj"><span class="sc-check-text"><strong>2. 已入有效新鲜墙</strong>价格已进入未过 50% 的破位发力区 / 起源区 / 共振边界，且处于折价买、溢价卖一侧。</span></label>
      <label class="sc-check"><input type="checkbox" id="sc-obj-3" data-group="obj"><span class="sc-check-text"><strong>3. 已完成清扫或诱捕</strong>入墙前后存在清晰流动性扫荡或蓄势诱饵，不是真空半空中硬接。</span></label>
      <label class="sc-check"><input type="checkbox" id="sc-obj-4" data-group="obj"><span class="sc-check-text"><strong>4. 失效位与 1R 算清</strong>逻辑失效硬止损位置明确，到第一有效阻力空间合理，手数已按固定 1R 核定。</span></label>
    </div>

    <div class="sc-section-title veto-title">第二关 · 五条一票否决红线（命中任意一条立即空仓）</div>
    <div class="sc-grid">
      <label class="sc-check veto-item"><input type="checkbox" id="sc-veto-1" data-group="veto"><span class="sc-check-text"><strong>卡在 50% 中轴空白区</strong>价格正处于区间中部或两面墙之间的半空中。</span></label>
      <label class="sc-check veto-item"><input type="checkbox" id="sc-veto-2" data-group="veto"><span class="sc-check-text"><strong>双逆势或已过第 3 浪</strong>既逆大周期又逆中周期，或创历史新高摸顶，或顺势已走完第 3 波段。</span></label>
      <label class="sc-check veto-item"><input type="checkbox" id="sc-veto-3" data-group="veto"><span class="sc-check-text"><strong>处于双向洗盘噪音框内</strong>重大数据前后或开盘无序双向长插针尚未实体走出包含区间。</span></label>
      <label class="sc-check veto-item"><input type="checkbox" id="sc-veto-4" data-group="veto"><span class="sc-check-text"><strong>边缘清算区或失效旧墙</strong>该区紧贴旧极值最外沿，或此前已踩过 50% 却未创出新高/新低。</span></label>
      <label class="sc-check veto-item"><input type="checkbox" id="sc-veto-5" data-group="veto"><span class="sc-check-text"><strong>情绪或风控熔断已触发</strong>刚吃止损不足 30 分钟、刚察觉自己在切小周期硬找单，或已达当日上限。</span></label>
    </div>

    <div class="sc-section-title sub-title">第三关 · 六维主观读盘成色打分（每一项真实成立才勾选）</div>
    <div class="sc-grid">
      <label class="sc-check sub-item"><input type="checkbox" id="sc-sub-1" data-group="sub"><span class="sc-check-text"><strong>① 抵达力道健康</strong>并非连续真空大实体推土机直撞，而是伴随减速、实体收敛或影线受阻。</span></label>
      <label class="sc-check sub-item"><input type="checkbox" id="sc-sub-2" data-group="sub"><span class="sc-check-text"><strong>② 墙体燃料充沛</strong>墙诞生时扫过旧止损，且前方左侧或右侧存在明确诱饵池为其供能。</span></label>
      <label class="sc-check sub-item"><input type="checkbox" id="sc-sub-3" data-group="sub"><span class="sc-check-text"><strong>③ 浅深位置匹配阻力</strong>浅回调有低阻力支撑，或遇到墙外双顶/双底及强扫回调时已主动改等深区起源。</span></label>
      <label class="sc-check sub-item"><input type="checkbox" id="sc-sub-4" data-group="sub"><span class="sc-check-text"><strong>④ 扫后底牌清晰已亮</strong>明确走出了“立刻急转”或“横盘蓄势后再刺一刀”的高胜率剧本，排除首次毛刺假转。</span></label>
      <label class="sc-check sub-item"><input type="checkbox" id="sc-sub-5" data-group="sub"><span class="sc-check-text"><strong>⑤ 叙事与路径干净</strong>一句就能说清从哪来、奔向哪，前方去往目标的路上没有重重套牢阻挡。</span></label>
      <label class="sc-check sub-item"><input type="checkbox" id="sc-sub-6" data-group="sub"><span class="sc-check-text"><strong>⑥ 一眼清晰无须硬凑</strong>不用反复放大缩小或切小周期找借口，这张图如果明天复盘我会毫不犹豫再做一次。</span></label>
    </div>

    <div class="sc-verdict" id="scVerdict">
      <div>
        <div class="sc-verdict-badge" id="scVerdictBadge">等待评估…</div>
        <div class="sc-verdict-desc" id="scVerdictDesc">按顺序勾选客观底线、排查否决红线，再对六维主观成色诚实打分。</div>
      </div>
      <div class="sc-verdict-metrics" id="scVerdictMetrics">客观红线：0 / 4 | 一票否决：0 | 主观成色：0 / 6</div>
    </div>
  </div>
</div>
""".strip()


def parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if not m:
        return {}, raw
    meta: dict[str, str] = {}
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line or ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, m.group(2)


def slugify_heading(text: str, used: dict[str, int]) -> str:
    clean = re.sub(r"<[^>]+>", "", text).strip()
    base = re.sub(r"[^\w\u4e00-\u9fff]+", "-", clean).strip("-").lower()
    if not base:
        base = "sec"
    n = used.get(base, 0)
    used[base] = n + 1
    return base if n == 0 else f"{base}-{n}"


def render_inline(text: str, page_prefix: str = "") -> str:
    # Protect inline code first
    code_tokens: list[str] = []

    def _stash_code(m: re.Match[str]) -> str:
        code_tokens.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(code_tokens)-1}\x00"

    text = re.sub(r"`([^`]+)`", _stash_code, text)
    text = html.escape(text)

    # Links [label](href)
    def _link(m: re.Match[str]) -> str:
        label = m.group(1)
        href = m.group(2)
        if href.endswith(".md"):
            href = page_prefix + href[:-3] + ".html"
        return f'<a href="{href}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link, text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)

    for idx, tok in enumerate(code_tokens):
        text = text.replace(f"\x00CODE{idx}\x00", tok)
    return text


def load_inline_svg(img_path: str, caption: str, id_prefix: str = "") -> str:
    fname = Path(img_path).name
    svg_file = DIAGRAMS_DIR / fname
    if not svg_file.exists():
        return f'<div class="callout callout-warning"><div class="callout-title">缺失图解</div><p>未找到矢量图解文件：<code>{html.escape(fname)}</code></p></div>'
    svg_code = svg_file.read_text(encoding="utf-8").strip()
    if id_prefix:
        # Namespace SVG ids when combining multiple chapters in full-book.html
        ids = set(re.findall(r'\bid="([^"]+)"', svg_code))
        for old_id in ids:
            new_id = f"{id_prefix}-{old_id}"
            svg_code = svg_code.replace(f'id="{old_id}"', f'id="{new_id}"')
            svg_code = svg_code.replace(f"url(#{old_id})", f"url(#{new_id})")
            svg_code = svg_code.replace(f'href="#{old_id}"', f'href="#{new_id}"')
    return (
        '<figure class="diagram-plate">'
        f'<div class="diagram-stage">{svg_code}</div>'
        '<figcaption class="diagram-footer">'
        f'<span class="diagram-caption">{render_inline(caption)}</span>'
        '<button type="button" class="diagram-zoom-btn">放大查看</button>'
        '</figcaption></figure>'
    )


def render_markdown(md: str, page_prefix: str = "", svg_id_prefix: str = "") -> tuple[str, list[tuple[int, str, str]]]:
    lines = md.splitlines()
    out: list[str] = []
    toc: list[tuple[int, str, str]] = []
    used_ids: dict[str, int] = {}
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Interactive scorecard marker
        if stripped == "<!-- INTERACTIVE_SCORECARD -->":
            out.append(INTERACTIVE_SCORECARD_HTML)
            i += 1
            continue

        # Dual-lens signature block
        if stripped == ":::dual-lens":
            obj_lines: list[str] = []
            sub_lines: list[str] = []
            mode = None
            i += 1
            while i < n and lines[i].strip() != ":::":
                cur = lines[i].strip()
                if cur == ":::objective":
                    mode = "obj"
                elif cur == ":::subjective":
                    mode = "sub"
                elif mode == "obj" and cur:
                    obj_lines.append(re.sub(r"^[-*]\s+", "", cur))
                elif mode == "sub" and cur:
                    sub_lines.append(re.sub(r"^[-*]\s+", "", cur))
                i += 1
            i += 1  # skip closing :::
            obj_li = "".join(f"<li>{render_inline(x, page_prefix)}</li>" for x in obj_lines)
            sub_li = "".join(f"<li>{render_inline(x, page_prefix)}</li>" for x in sub_lines)
            out.append(
                '<section class="dual-lens">'
                '<div class="lens-card lens-obj">'
                '<div class="lens-header"><span class="lens-title">本章客观框架底线</span><span class="lens-tag">铁轨 · 不可妥协</span></div>'
                f'<ul>{obj_li}</ul></div>'
                '<div class="lens-card lens-sub">'
                '<div class="lens-header"><span class="lens-title">本章主观判断切入点</span><span class="lens-tag">方向盘 · 临场读盘</span></div>'
                f'<ul>{sub_li}</ul></div>'
                '</section>'
            )
            continue

        # Code block
        if stripped.startswith("```"):
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            out.append(f"<pre><code>{html.escape(chr(10).join(code_lines))}</code></pre>")
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$|^\*{3,}$", stripped):
            out.append("<hr>")
            i += 1
            continue

        # Headings
        hm = re.match(r"^(#{2,4})\s+(.*)$", stripped)
        if hm:
            lvl = len(hm.group(1))
            raw_title = hm.group(2).strip()
            hid = slugify_heading(raw_title, used_ids)
            if svg_id_prefix:
                hid = f"{svg_id_prefix}-{hid}"
            out.append(f'<h{lvl} id="{hid}">{render_inline(raw_title, page_prefix)}</h{lvl}>')
            if lvl in (2, 3):
                toc.append((lvl, hid, raw_title))
            i += 1
            continue

        # Standalone SVG / image line
        im = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if im:
            caption = im.group(1)
            src = im.group(2)
            out.append(load_inline_svg(src, caption, id_prefix=svg_id_prefix))
            i += 1
            continue

        # Blockquote or semantic callout (> [!OBJECTIVE] / [!SUBJECTIVE] / [!WARNING] / [!CORE])
        if stripped.startswith(">"):
            bq_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            first = bq_lines[0] if bq_lines else ""
            cm = re.match(r"^\[!(OBJECTIVE|SUBJECTIVE|WARNING|CORE)\]\s*(.*)$", first)
            if cm:
                kind = cm.group(1).lower()
                default_titles = {
                    "objective": "客观底线",
                    "subjective": "主观读盘",
                    "warning": "高危警示",
                    "core": "核心精要",
                }
                title = cm.group(2).strip() or default_titles[kind]
                body_md = "\n".join(bq_lines[1:]).strip()
                body_html, _ = render_markdown(body_md, page_prefix=page_prefix, svg_id_prefix=svg_id_prefix)
                out.append(
                    f'<div class="callout callout-{kind}">'
                    f'<div class="callout-title">{html.escape(title)}</div>'
                    f'{body_html}</div>'
                )
            else:
                body_md = "\n".join(bq_lines).strip()
                body_html, _ = render_markdown(body_md, page_prefix=page_prefix, svg_id_prefix=svg_id_prefix)
                out.append(f"<blockquote>{body_html}</blockquote>")
            continue

        # Markdown Table
        if "|" in stripped and i + 1 < n and re.match(r"^\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1].strip()):
            def split_row(r: str) -> list[str]:
                r = r.strip().strip("|")
                return [c.strip() for c in r.split("|")]

            headers = split_row(lines[i])
            i += 2
            rows: list[list[str]] = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(split_row(lines[i]))
                i += 1
            th_html = "".join(f"<th>{render_inline(h, page_prefix)}</th>" for h in headers)
            tr_html = "".join(
                "<tr>" + "".join(f"<td>{render_inline(c, page_prefix)}</td>" for c in r) + "</tr>"
                for r in rows
            )
            out.append(f'<div class="table-wrap"><table><thead><tr>{th_html}</tr></thead><tbody>{tr_html}</tbody></table></div>')
            continue

        # Task list (- [ ] ...)
        if re.match(r"^-\s+\[[ xX]\]\s+", stripped):
            items: list[str] = []
            while i < n and re.match(r"^-\s+\[[ xX]\]\s+", lines[i].strip()):
                m = re.match(r"^-\s+\[([ xX])\]\s+(.*)$", lines[i].strip())
                checked = " checked" if m.group(1).lower() == "x" else ""
                items.append(
                    f'<li class="task-item"><input type="checkbox"{checked}><span>{render_inline(m.group(2), page_prefix)}</span></li>'
                )
                i += 1
            out.append(f'<ul class="task-list">{"".join(items)}</ul>')
            continue

        # Unordered list
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                item_text = re.sub(r"^[-*]\s+", "", lines[i].strip())
                items.append(f"<li>{render_inline(item_text, page_prefix)}</li>")
                i += 1
            out.append(f"<ul>{''.join(items)}</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                item_text = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                items.append(f"<li>{render_inline(item_text, page_prefix)}</li>")
                i += 1
            out.append(f"<ol>{''.join(items)}</ol>")
            continue

        # Paragraph
        para_lines: list[str] = []
        while i < n:
            cur = lines[i].strip()
            if (
                not cur
                or cur.startswith("#")
                or cur.startswith(">")
                or cur.startswith("```")
                or cur.startswith(":::")
                or cur.startswith("<!--")
                or re.match(r"^!\[[^\]]*\]\([^)]+\)$", cur)
                or re.match(r"^[-*]\s+", cur)
                or re.match(r"^\d+\.\s+", cur)
                or re.match(r"^-{3,}$", cur)
            ):
                break
            para_lines.append(cur)
            i += 1
        out.append(f"<p>{render_inline(' '.join(para_lines), page_prefix)}</p>")

    return "\n".join(out), toc


def plain_text_from_md(md: str) -> str:
    txt = re.sub(r"```.*?```", " ", md, flags=re.S)
    txt = re.sub(r"!\[[^\]]*\]\([^)]+\)", " ", txt)
    txt = re.sub(r":::\w*", " ", txt)
    txt = re.sub(r"<!--.*?-->", " ", txt)
    txt = re.sub(r"[#>*`|_\-\[\]()]", " ", txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    return txt


def build_sidebar(chapters: list[dict], active_slug: str | None, link_prefix: str) -> str:
    groups: dict[str, list[dict]] = {}
    for ch in chapters:
        groups.setdefault(ch["part"], []).append(ch)
    blocks: list[str] = []
    for part_name, _ in PART_ORDER:
        items = groups.get(part_name, [])
        if not items:
            continue
        li_html = []
        for ch in items:
            cls = ' class="active"' if ch["slug"] == active_slug else ""
            li_html.append(
                f'<li><a href="{link_prefix}{ch["slug"]}.html"{cls}>'
                f'<span class="sidebar-num">{ch["num"]}</span>'
                f'<span>{html.escape(ch["short_title"])}</span></a></li>'
            )
        blocks.append(
            f'<div class="sidebar-group">'
            f'<div class="sidebar-group-title">{html.escape(part_name)}</div>'
            f'<ul class="sidebar-nav">{"".join(li_html)}</ul></div>'
        )
    return "\n".join(blocks)


def render_page_html(ch: dict, chapters: list[dict], idx: int) -> str:
    body_html, toc = render_markdown(ch["body"])
    sidebar_html = build_sidebar(chapters, ch["slug"], link_prefix="")
    toc_html = "".join(
        f'<li class="toc-h{lvl}"><a href="#{hid}">{html.escape(title)}</a></li>'
        for lvl, hid, title in toc
    )

    prev_html = "<div></div>"
    if idx > 0:
        p = chapters[idx - 1]
        prev_html = (
            f'<a class="pager-link pager-prev" href="{p["slug"]}.html">'
            f'<span class="pager-dir">← 上一篇 · {p["num"]}</span>'
            f'<span class="pager-title">{html.escape(p["short_title"])}</span></a>'
        )
    next_html = "<div></div>"
    if idx + 1 < len(chapters):
        nx = chapters[idx + 1]
        next_html = (
            f'<a class="pager-link pager-next" href="{nx["slug"]}.html">'
            f'<span class="pager-dir">下一篇 · {nx["num"]} →</span>'
            f'<span class="pager-title">{html.escape(nx["short_title"])}</span></a>'
        )

    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{ch["num"]} · {html.escape(ch["title"])} — 市场结构的秩序与判断</title>
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">
  <link rel="stylesheet" href="../assets/css/style.css">
  <script>try{{var t=localStorage.getItem('sts-theme-v1');if(t==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body data-slug="{ch["slug"]}">
  <div class="progress-bar" id="progressBar"></div>
  <header class="topbar">
    <div class="topbar-left">
      <button type="button" class="icon-btn nav-toggle-btn" id="navToggle" aria-label="切换目录">☰ 目录</button>
      <a class="brand-link" href="../index.html">
        <img class="brand-mark" src="../assets/favicon.svg" alt="">
        <span>市场结构的秩序与判断</span>
      </a>
      <span class="topbar-crumb">{html.escape(ch["part"])} · 第 {ch["num"]} 篇</span>
    </div>
    <div class="topbar-actions">
      <a class="icon-btn" href="../full-book.html">全书合订</a>
      <button type="button" class="icon-btn" id="wideToggle">宽屏阅读</button>
      <button type="button" class="icon-btn" id="themeToggle">☾ 深色夜读</button>
    </div>
  </header>

  <div class="book-shell">
    <aside class="sidebar" aria-label="全书章节导航">
      {sidebar_html}
    </aside>

    <main class="article-wrap">
      <article class="article-inner">
        <header class="chapter-header">
          <div class="chapter-eyebrow">
            <span class="chapter-badge">{html.escape(ch["part"])} · {ch["num"]}</span>
            <span>{html.escape(ch["reading_time"])}</span>
          </div>
          <h1 class="chapter-title">{html.escape(ch["title"])}</h1>
          <p class="chapter-subtitle">{html.escape(ch["subtitle"])}</p>
          <div class="thesis-box">
            <div class="thesis-label">本章核心命题</div>
            <p class="thesis-text">{html.escape(ch["thesis"])}</p>
          </div>
        </header>

        <div class="prose">
          {body_html}
        </div>

        <nav class="chapter-pager" aria-label="章节翻页">
          {prev_html}
          {next_html}
        </nav>
      </article>
    </main>

    <aside class="page-toc" aria-label="本页目录">
      <div class="page-toc-title">本页脉络</div>
      <ul class="page-toc-list">{toc_html}</ul>
    </aside>
  </div>

  <div class="lightbox" id="diagramLightbox" role="dialog" aria-modal="true" aria-label="图解放大视图">
    <div class="lightbox-dialog">
      <div class="lightbox-head">
        <span class="lightbox-title" id="lightboxTitle">矢量图解</span>
        <button type="button" class="lightbox-close" id="lightboxClose">关闭 (Esc)</button>
      </div>
      <div class="lightbox-body" id="lightboxBody"></div>
    </div>
  </div>

  <script src="../assets/js/app.js"></script>
</body>
</html>
"""


def render_index_html(chapters: list[dict]) -> str:
    hero_svg_path = DIAGRAMS_DIR / "00-02-dual-engine-map.svg"
    hero_svg = hero_svg_path.read_text(encoding="utf-8") if hero_svg_path.exists() else ""

    groups: dict[str, list[dict]] = {}
    for ch in chapters:
        groups.setdefault(ch["part"], []).append(ch)

    volume_sections: list[str] = []
    for part_name, part_desc in PART_ORDER:
        items = groups.get(part_name, [])
        if not items:
            continue
        cards = []
        for ch in items:
            cards.append(
                f'<a class="chapter-card" href="pages/{ch["slug"]}.html">'
                '<div class="chapter-card-top">'
                f'<span class="chapter-card-num">CHAPTER {ch["num"]}</span>'
                f'<span class="chapter-card-meta">{html.escape(ch["reading_time"])}</span>'
                '</div>'
                f'<div class="chapter-card-title">{html.escape(ch["title"])}</div>'
                f'<p class="chapter-card-desc">{html.escape(ch["subtitle"])}</p>'
                '</a>'
            )
        volume_sections.append(
            '<section class="volume-block">'
            '<div class="volume-head">'
            f'<h2 class="volume-title">{html.escape(part_name)}</h2>'
            f'<span class="volume-desc">{html.escape(part_desc)}</span>'
            '</div>'
            f'<div class="chapter-grid">{"".join(cards)}</div>'
            '</section>'
        )

    search_index = [
        {
            "num": ch["num"],
            "title": ch["title"],
            "subtitle": ch["subtitle"],
            "url": f'pages/{ch["slug"]}.html',
            "text": plain_text_from_md(ch["body"]),
        }
        for ch in chapters
    ]
    search_json = json.dumps(search_index, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>市场结构的秩序与判断 · 完整自洽的结构交易知识体系</title>
  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
  <link rel="stylesheet" href="assets/css/style.css">
  <script>try{{var t=localStorage.getItem('sts-theme-v1');if(t==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
  <header class="topbar">
    <div class="topbar-left">
      <a class="brand-link" href="index.html">
        <img class="brand-mark" src="assets/favicon.svg" alt="">
        <span>市场结构的秩序与判断</span>
      </a>
      <span class="topbar-crumb">客观框架 × 主观判断 · 完整统一知识体系</span>
    </div>
    <div class="topbar-actions">
      <a class="icon-btn" href="pages/09-live-playbook.html">实盘体检卡</a>
      <a class="icon-btn" href="full-book.html">全书合订 / 打印</a>
      <button type="button" class="icon-btn" id="themeToggle">☾ 深色夜读</button>
    </div>
  </header>

  <main class="home-container">
    <section class="hero-grid">
      <div>
        <div class="hero-eyebrow">UNIFIED STRUCTURE TRADING TREATISE</div>
        <h1 class="hero-title">市场结构的秩序与判断</h1>
        <p class="hero-lead">
          剥离繁杂黑话与门派之争，从双向拍卖与订单失衡的底层物理规律出发，构建一套完整、极简、统一自洽的结构交易体系。用<strong>不可妥协的客观框架</strong>铺好铁轨，用<strong>可观察、可练习的六维主观判断</strong>握住方向盘——帮已有基础的交易者完成从“背规则”到“读懂盘面”的关键跃迁。
        </p>
        <div class="hero-cta-row">
          <a class="btn-primary" href="pages/00-preface.html">从序篇开始精读 →</a>
          <a class="btn-secondary" href="pages/05-narrative-and-discretion.html">直奔核心：六维主观读盘术</a>
          <a class="btn-secondary" href="pages/09-live-playbook.html">打开交互式实盘体检卡</a>
        </div>
      </div>
      <div class="hero-plate">
        {hero_svg}
      </div>
    </section>

    <section class="search-section" aria-label="全文检索">
      <div class="search-box">
        <span class="search-icon">⌕</span>
        <input type="search" id="siteSearch" class="search-input" placeholder="全文检索概念、场景或卡点（如：实体收盘、波段寿命、扫后三底牌、主观判断、保本、震荡区间…）">
      </div>
      <div class="search-results" id="searchResults"></div>
    </section>

    {"".join(volume_sections)}
  </main>

  <script>window.STS_SEARCH_INDEX = {search_json};</script>
  <script src="assets/js/app.js"></script>
</body>
</html>
"""


def render_full_book_html(chapters: list[dict]) -> str:
    sections: list[str] = []
    for ch in chapters:
        body_html, _ = render_markdown(ch["body"], page_prefix="pages/", svg_id_prefix=f'fb{ch["num"]}')
        sections.append(
            f'<section class="fullbook-chapter" id="{ch["slug"]}">'
            '<header class="chapter-header">'
            f'<div class="chapter-eyebrow"><span class="chapter-badge">{html.escape(ch["part"])} · {ch["num"]}</span><span>{html.escape(ch["reading_time"])}</span></div>'
            f'<h1 class="chapter-title">{html.escape(ch["title"])}</h1>'
            f'<p class="chapter-subtitle">{html.escape(ch["subtitle"])}</p>'
            f'<div class="thesis-box"><div class="thesis-label">本章核心命题</div><p class="thesis-text">{html.escape(ch["thesis"])}</p></div>'
            '</header>'
            f'<div class="prose">{body_html}</div>'
            '</section>'
        )

    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>市场结构的秩序与判断 · 全书合订本</title>
  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
  <link rel="stylesheet" href="assets/css/style.css">
  <script>try{{var t=localStorage.getItem('sts-theme-v1');if(t==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}</script>
</head>
<body>
  <div class="progress-bar" id="progressBar"></div>
  <header class="topbar">
    <div class="topbar-left">
      <a class="brand-link" href="index.html">
        <img class="brand-mark" src="assets/favicon.svg" alt="">
        <span>市场结构的秩序与判断 · 全书合订本</span>
      </a>
    </div>
    <div class="topbar-actions">
      <a class="icon-btn" href="index.html">返回目录首页</a>
      <button type="button" class="icon-btn" onclick="window.print()">打印 / 导出 PDF</button>
      <button type="button" class="icon-btn" id="themeToggle">☾ 深色夜读</button>
    </div>
  </header>

  <main class="fullbook-wrap">
    {"".join(sections)}
  </main>

  <div class="lightbox" id="diagramLightbox" role="dialog" aria-modal="true">
    <div class="lightbox-dialog">
      <div class="lightbox-head">
        <span class="lightbox-title" id="lightboxTitle">矢量图解</span>
        <button type="button" class="lightbox-close" id="lightboxClose">关闭 (Esc)</button>
      </div>
      <div class="lightbox-body" id="lightboxBody"></div>
    </div>
  </div>
  <script src="assets/js/app.js"></script>
</body>
</html>
"""


def main() -> None:
    PAGES_DIR.mkdir(parents=True, exist_ok=True)
    md_files = sorted(DOCS_DIR.glob("*.md"))
    if not md_files:
        print("No markdown files found in docs/")
        return

    chapters: list[dict] = []
    for path in md_files:
        raw = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        slug = meta.get("slug") or path.stem
        chapters.append(
            {
                "num": meta.get("num", slug[:2]),
                "part": meta.get("part", "正文"),
                "slug": slug,
                "title": meta.get("title", slug),
                "short_title": meta.get("short_title", meta.get("title", slug)),
                "subtitle": meta.get("subtitle", ""),
                "reading_time": meta.get("reading_time", ""),
                "thesis": meta.get("thesis", ""),
                "body": body.strip(),
            }
        )

    for idx, ch in enumerate(chapters):
        out_path = PAGES_DIR / f'{ch["slug"]}.html'
        out_path.write_text(render_page_html(ch, chapters, idx), encoding="utf-8")

    (ROOT / "index.html").write_text(render_index_html(chapters), encoding="utf-8")
    (ROOT / "full-book.html").write_text(render_full_book_html(chapters), encoding="utf-8")
    print(f"Built {len(chapters)} chapters -> index.html, full-book.html, pages/*.html")


if __name__ == "__main__":
    main()
