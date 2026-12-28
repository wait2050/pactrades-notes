#!/usr/bin/env python3
"""
Generate 5 warm-editorial vector SVG diagrams for the MonsterLab (Dexter)
9-Lecture Comprehensive Synthesis Guide (`notes/monsterlab-master-guide.md`).

Design rules:
- Adaptive CSS custom properties (`var(--svg-*, fallback)`) matching both the
  light warm-paper and dark charcoal themes of `assets/css/style.css`.
- Unique marker ID prefixes per diagram so inline SVGs never collide on a page.
- Zero third-party dependencies (Python stdlib only).
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "diagrams"

C = {
    "bg": "var(--svg-bg, #ffffff)",
    "panel": "var(--svg-panel, #f7f5ef)",
    "grid": "var(--svg-grid, #ece8df)",
    "border": "var(--svg-border, #d9d3c7)",
    "ink": "var(--svg-ink, #1c1b18)",
    "soft": "var(--svg-soft, #4a4740)",
    "muted": "var(--svg-muted, #767168)",
    "accent": "var(--svg-accent, #8f4622)",
    "accent_fill": "var(--svg-accent-fill, rgba(143, 70, 34, 0.11))",
    "bull": "var(--svg-bull, #1d6f57)",
    "bull_fill": "var(--svg-bull-fill, rgba(29, 111, 87, 0.13))",
    "bear": "var(--svg-bear, #b23b32)",
    "bear_fill": "var(--svg-bear-fill, rgba(178, 59, 50, 0.12))",
    "gold": "var(--svg-gold, #a56c19)",
    "gold_fill": "var(--svg-gold-fill, rgba(165, 108, 25, 0.14))",
    "blue": "var(--svg-blue, #2b5c8a)",
    "blue_fill": "var(--svg-blue-fill, rgba(43, 92, 138, 0.12))",
}

FONT_SANS = "'PingFang SC','Hiragino Sans GB','Noto Sans SC',-apple-system,BlinkMacSystemFont,sans-serif"
FONT_MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"


def est_w(text: str, size: float = 12.0) -> float:
    w = 0.0
    for ch in text:
        if ord(ch) > 127:
            w += size * 1.02
        elif ch in "ilI1.,|:;!' ":
            w += size * 0.38
        elif ch.isupper() or ch in "mwMW":
            w += size * 0.72
        else:
            w += size * 0.58
    return w


class Canvas:
    def __init__(
        self,
        uid: str,
        title: str,
        badge: str,
        width: int = 960,
        height: int = 500,
        grid: bool = True,
    ):
        self.uid = uid
        self.w = width
        self.h = height
        self.els: list[str] = []
        self._init_chrome(title, badge, grid)

    def _init_chrome(self, title: str, badge: str, grid: bool) -> None:
        self.els.append(
            f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{self.h - 1}" rx="10" '
            f'fill="{C["bg"]}" stroke="{C["border"]}" stroke-width="1"/>'
        )
        if grid:
            for x in range(48, self.w - 20, 48):
                self.els.append(
                    f'<line x1="{x}" y1="54" x2="{x}" y2="{self.h - 14}" '
                    f'stroke="{C["grid"]}" stroke-width="1"/>'
                )
            for y in range(78, self.h - 14, 44):
                self.els.append(
                    f'<line x1="18" y1="{y}" x2="{self.w - 18}" y2="{y}" '
                    f'stroke="{C["grid"]}" stroke-width="1"/>'
                )
        self.els.append(
            f'<text x="24" y="34" fill="{C["ink"]}" font-size="15.5" font-weight="700" '
            f'font-family="{FONT_SANS}">{html.escape(title)}</text>'
        )
        bw = max(96, int(est_w(badge, 11.5) + 22))
        bx = self.w - 24 - bw
        self.els.append(
            f'<rect x="{bx}" y="15" width="{bw}" height="24" rx="5" '
            f'fill="{C["accent_fill"]}" stroke="{C["border"]}" stroke-width="1"/>'
        )
        self.els.append(
            f'<text x="{bx + bw / 2:.1f}" y="31" text-anchor="middle" fill="{C["accent"]}" '
            f'font-size="11.5" font-weight="600" font-family="{FONT_SANS}">{html.escape(badge)}</text>'
        )
        self.els.append(
            f'<line x1="20" y1="50" x2="{self.w - 20}" y2="50" stroke="{C["border"]}" stroke-width="1"/>'
        )

    def raw(self, s: str) -> None:
        self.els.append(s)

    def panel(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str = "",
        kind: str = "neutral",
        dashed: bool = False,
        subtitle: str = "",
    ) -> None:
        st_map = {
            "neutral": C["border"],
            "accent": C["accent"],
            "bull": C["bull"],
            "bear": C["bear"],
            "gold": C["gold"],
            "blue": C["blue"],
        }
        fl_map = {
            "neutral": C["panel"],
            "accent": C["accent_fill"],
            "bull": C["bull_fill"],
            "bear": C["bear_fill"],
            "gold": C["gold_fill"],
            "blue": C["blue_fill"],
        }
        st = st_map.get(kind, C["border"])
        fl = fl_map.get(kind, C["panel"])
        op = "0.84" if kind == "neutral" else "0.52"
        da = ' stroke-dasharray="5 4"' if dashed else ""
        self.els.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" '
            f'fill="{fl}" fill-opacity="{op}" stroke="{st}" stroke-width="1.2"{da}/>'
        )
        if title:
            tc = C["ink"] if kind == "neutral" else st
            self.els.append(
                f'<text x="{x + 14}" y="{y + 23}" fill="{tc}" font-size="13" font-weight="700" '
                f'font-family="{FONT_SANS}">{html.escape(title)}</text>'
            )
        if subtitle:
            self.els.append(
                f'<text x="{x + w - 14}" y="{y + 22}" text-anchor="end" fill="{C["muted"]}" '
                f'font-size="10.8" font-family="{FONT_SANS}">{html.escape(subtitle)}</text>'
            )

    def text(
        self,
        x: float,
        y: float,
        s: str,
        size: float = 12,
        weight: int = 500,
        color: str = "ink",
        anchor: str = "start",
        mono: bool = False,
    ) -> None:
        ff = FONT_MONO if mono else FONT_SANS
        col = C.get(color, color)
        self.els.append(
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{col}" '
            f'font-size="{size}" font-weight="{weight}" font-family="{ff}">{html.escape(s)}</text>'
        )

    def pill(
        self,
        x: float,
        y: float,
        s: str,
        kind: str = "accent",
        center: bool = False,
        size: float = 11,
    ) -> None:
        pw = max(46, int(est_w(s, size) + 16))
        ph = int(size + 10)
        rx = x - pw / 2 if center else x
        ry = y - ph / 2 if center else y
        col = C.get(kind, C["accent"])
        fill = C.get(f"{kind}_fill", C["accent_fill"])
        self.els.append(
            f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{pw}" height="{ph}" rx="4" '
            f'fill="{fill}" stroke="{col}" stroke-width="1"/>'
        )
        self.els.append(
            f'<text x="{rx + pw / 2:.1f}" y="{ry + ph / 2 + size * 0.35:.1f}" '
            f'text-anchor="middle" fill="{col}" font-size="{size}" font-weight="600" '
            f'font-family="{FONT_SANS}">{html.escape(s)}</text>'
        )

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        color: str = "ink",
        width: float = 1.6,
        dashed: str = "",
        arrow: str = "",
    ) -> None:
        col = C.get(color, color)
        da = f' stroke-dasharray="{dashed}"' if dashed else ""
        ar = f' marker-end="url(#{self.uid}-ar-{arrow})"' if arrow else ""
        self.els.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" '
            f'stroke-width="{width}" stroke-linecap="round"{da}{ar}/>'
        )

    def polyline(
        self,
        pts: list[tuple[float, float]],
        color: str = "ink",
        width: float = 2.2,
        dashed: str = "",
        arrow: str = "",
    ) -> None:
        pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        col = C.get(color, color)
        da = f' stroke-dasharray="{dashed}"' if dashed else ""
        ar = f' marker-end="url(#{self.uid}-ar-{arrow})"' if arrow else ""
        self.els.append(
            f'<polyline points="{pstr}" fill="none" stroke="{col}" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round"{da}{ar}/>'
        )

    def zone(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        kind: str = "bull",
        label: str = "",
        label_pos: str = "right",
        dashed: bool = False,
    ) -> None:
        col = C.get(kind, C["bull"])
        fill = C.get(f"{kind}_fill", C["bull_fill"])
        da = ' stroke-dasharray="4 3"' if dashed else ""
        self.els.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" '
            f'fill="{fill}" stroke="{col}" stroke-width="1"{da}/>'
        )
        if label:
            if label_pos == "right":
                self.text(x + w - 6, y + h / 2 + 4, label, size=10.5, weight=600, color=kind, anchor="end")
            elif label_pos == "center":
                self.text(x + w / 2, y + h / 2 + 4, label, size=10.5, weight=600, color=kind, anchor="middle")
            else:
                self.text(x + 8, y + h / 2 + 4, label, size=10.5, weight=600, color=kind, anchor="start")

    def dot(self, x: float, y: float, color: str = "accent", r: float = 4.2) -> None:
        col = C.get(color, color)
        self.els.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{C["bg"]}" stroke-width="1.5"/>'
        )

    def candle(
        self,
        cx: float,
        o: float,
        c: float,
        hi: float,
        lo: float,
        w: float = 16.0,
        bull: bool = True,
    ) -> None:
        col = C["bull"] if bull else C["bear"]
        fill = C["bull_fill"] if bull else C["bear_fill"]
        top = min(o, c)
        bot = max(o, c)
        bh = max(4.0, bot - top)
        self.els.append(
            f'<line x1="{cx}" y1="{hi}" x2="{cx}" y2="{top}" stroke="{col}" stroke-width="1.8"/>'
        )
        self.els.append(
            f'<line x1="{cx}" y1="{bot}" x2="{cx}" y2="{lo}" stroke="{col}" stroke-width="1.8"/>'
        )
        self.els.append(
            f'<rect x="{cx - w / 2:.1f}" y="{top:.1f}" width="{w}" height="{bh:.1f}" rx="2" '
            f'fill="{fill}" stroke="{col}" stroke-width="1.6"/>'
        )

    def render(self) -> str:
        markers = []
        for name in ("ink", "accent", "bull", "bear", "gold", "blue", "muted"):
            markers.append(
                f'<marker id="{self.uid}-ar-{name}" viewBox="0 0 10 10" refX="8.5" refY="5" '
                f'markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
                f'<path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="{C[name]}"/></marker>'
            )
        defs = f"<defs>{''.join(markers)}</defs>"
        body = "\n  ".join(self.els)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="100%" role="img" aria-label="{self.uid}">\n'
            f"  {defs}\n  {body}\n</svg>\n"
        )


def draw_01_unified_architecture() -> str:
    """Diagram 1: MonsterLab 9-Lecture Unified Architecture (Context -> Engine -> Playbooks)."""
    cv = Canvas(
        "ml01",
        "MonsterLab（Dexter）九讲大一统引擎架构：语境优先 → 四位一体核心 → 四大战场模型",
        "总纲架构 · #61–#69",
        width=960,
        height=510,
        grid=False,
    )

    # Top Layer: Foundation / Context First (#62, #63, #65)
    cv.panel(24, 66, 912, 108, "第一层：高周期语境与三支柱锚定（Context First, Precision Second）", "blue", subtitle="#62 · #63 · #65")
    boxes_top = [
        (40, 102, 276, 58, "支柱一 · HTF PD Array 与订单流", "月/周/日定 IOF 与外→内 DOL；前 3 根 K 线窗口", "blue"),
        (342, 102, 276, 58, "支柱二 · LTF STDV 五级周期对齐", "按对齐表下切 LTF；Type 1/2/3 锚定扩张标尺", "accent"),
        (644, 102, 276, 58, "支柱三 · LTF Opening 时空相位", "1D = 6×4H + 17×1H；开盘落点定延续或反转", "gold"),
    ]
    for x, y, w, h, t1, t2, k in boxes_top:
        cv.panel(x, y, w, h, "", "neutral")
        cv.text(x + 12, y + 23, t1, size=12, weight=700, color=k)
        cv.text(x + 12, y + 43, t2, size=10.8, weight=500, color="soft")
    cv.line(316, 131, 340, 131, "blue", 1.8, arrow="blue")
    cv.line(618, 131, 642, 131, "accent", 1.8, arrow="accent")

    # Down arrow to Middle Layer
    cv.line(480, 174, 480, 198, "ink", 2.0, arrow="ink")

    # Middle Layer: Four Concepts, One Single Model (#61, #63, #64)
    cv.panel(24, 200, 912, 148, "第二层：四位一体量化引擎（Four Concepts, One Single Model）", "accent", subtitle="#61 · #63 · #64")
    quads = [
        (40, 236, 208, 96, "PO3 三段论", "A（吸筹）→ M（操纵影线）\n→ D（派发实体）→ R（回调）\n三阶段全同步投射（#61）", "bull"),
        (264, 236, 208, 96, "MMXM 做市商模型", "同级对立 HTF PD Array 闭环\nSMR → Low Risk → 银弹中点\n→ 未竟目标延伸至 -4 SD（#63）", "blue"),
        (488, 236, 208, 96, "STDV 标准差标尺", "0/-0.5 低风险 · -1/-1.5 银弹\n-2/-2.5 交付分岔口\n-3.5/-4/-5 极限扩张（#64）", "accent"),
        (712, 236, 208, 96, "SMT + 水平时间位", "极值 SMT / PD Array 级 SMT\n低周期海龟汤同构 · CISD 点火\nM.O./W.O. 时间+价格共振（#64）", "gold"),
    ]
    for x, y, w, h, title, desc, kind in quads:
        cv.panel(x, y, w, h, "", "neutral")
        cv.pill(x + 12, y + 10, title, kind=kind, size=10.8)
        for idx, line in enumerate(desc.splitlines()):
            cv.text(x + 12, y + 48 + idx * 17, line, size=10.6, weight=500, color="soft")
    for ax in (248, 472, 696):
        cv.line(ax + 1, 284, ax + 15, 284, "accent", 1.6, arrow="accent")

    # Down arrow to Bottom Layer
    cv.line(480, 348, 480, 372, "ink", 2.0, arrow="ink")

    # Bottom Layer: Four Battleground Playbooks (#66, #67, #68, #69)
    cv.panel(24, 374, 912, 118, "第三层：四大周期实战模型与风控闭环（From Bias to Candle-by-Candle Execution）", "bull", subtitle="#66 · #67 · #68 · #69")
    plays = [
        (40, 410, 208, 68, "战法一 · Daily PO3（#66）", "光脚无下影线 + 10 条低概率过滤", "10:00 收破直取亚洲低点即分批"),
        (264, 410, 208, 68, "战法二 · 4H PO3（#67）", "周二/四/五 10:00 AM 上影线操纵", "YM/NQ SMT + DXY → 三阶梯入场"),
        (488, 410, 208, 68, "战法三 · 反转轮廓（#68）", "周线 -3.5/-4 SD × 周四反转日", "10:30 单根 30m PO3 + 双维失效"),
        (712, 410, 208, 68, "战法四 · 逐根读盘（#69）", "方向错 vs 4H 十字星阶段错", "11:00 嵌套 PO3 + 15m IFVG 收工"),
    ]
    for x, y, w, h, t1, t2, t3 in plays:
        cv.panel(x, y, w, h, "", "neutral")
        cv.text(x + 10, y + 21, t1, size=11.3, weight=700, color="ink")
        cv.text(x + 10, y + 40, t2, size=10.3, weight=500, color="soft")
        cv.text(x + 10, y + 57, t3, size=10.3, weight=600, color="bull")

    return cv.render()


def draw_02_three_pillars_clock() -> str:
    """Diagram 2: Five-Tier Time Frame Alignment + Futures 1D/6x4H/17x1H Market Clock."""
    cv = Canvas(
        "ml02",
        "五级黄金周期对齐表 × 美股期货单日分形时钟（1D = 6×4H + 17×1H）",
        "秩序与时钟 · #62 · #65",
        width=960,
        height=495,
        grid=False,
    )

    # Left: Five-Tier Alignment Table
    cv.panel(24, 66, 456, 408, "五级黄金周期对齐表（严禁跨级乱配）", "blue", subtitle="#65 黄金标准")
    cv.text(44, 108, "HTF PD Array（起点→终点）", size=11.5, weight=700, color="muted")
    cv.text(266, 108, "唯一对应 LTF STDV 周期", size=11.5, weight=700, color="muted")
    cv.line(38, 117, 464, 117, "border", 1.2)

    rows = [
        ("Monthly（月线 PD Array）", "Daily / 12H", "月度主区间（HOM / LOM）", "accent"),
        ("Weekly（周线 PD Array）", "8H / 4H / 1H", "周主区间（HOW / LOW）", "blue"),
        ("Daily（日线 PD Array）", "1H / M30 / M15", "1H 交叉带须辨主/重叠区间", "bull"),
        ("4H（4 小时 PD Array）", "M15 / M5", "06:00 / 10:00 AM 影线投射", "gold"),
        ("1H（1 小时 PD Array）", "M1 / M2 / M3", "1H SIBI/BISI 分钟级狙击", "bear"),
    ]
    for i, (htf, ltf, note, kind) in enumerate(rows):
        ry = 132 + i * 64
        cv.panel(38, ry, 428, 54, "", "neutral")
        cv.pill(48, ry + 14, htf, kind=kind, size=10.5)
        cv.line(228, ry + 26, 256, ry + 26, kind, 1.8, arrow=kind)
        cv.text(266, ry + 24, ltf, size=12.5, weight=700, color=kind, mono=True)
        cv.text(266, ry + 43, note, size=10.3, weight=500, color="soft")

    # Right Top: Futures 23H Market Clock (6x4H + 17x1H)
    cv.panel(500, 66, 436, 246, "美股期货单日分形时钟（纽约时间 UTC-4）", "gold", subtitle="1D = 6×4H + 17×1H")
    cv.text(516, 106, "1 根日线（1D）：18:00 开盘 → 次日 17:00 收盘（23 小时）", size=11.5, weight=600, color="ink")

    # 6 x 4H blocks bar
    h4_times = [
        ("18:00", "亚盘启"),
        ("22:00", "亚盘中"),
        ("02:00", "伦敦开"),
        ("06:00", "纽前段"),
        ("10:00", "纽约主"),
        ("14:00", "尾盘段"),
    ]
    bx0 = 516
    bw = 64
    for idx, (tm, lb) in enumerate(h4_times):
        bx = bx0 + idx * 68
        hi_kind = "accent" if tm in ("02:00", "06:00", "10:00") else "neutral"
        cv.panel(bx, 120, bw, 58, "", hi_kind)
        cv.text(bx + bw / 2, 144, tm, size=11.5, weight=700, color="accent" if hi_kind == "accent" else "ink", anchor="middle", mono=True)
        cv.text(bx + bw / 2, 165, lb, size=10.2, weight=500, color="soft", anchor="middle")

    cv.text(516, 200, "6 个 4H 节点（最高级日内 PO3）：18:00 · 22:00 · 02:00 · 06:00 · 10:00 · 14:00", size=10.6, weight=600, color="accent")
    cv.text(516, 222, "17 个非 4H 对齐 1H 节点：19/20/21/23/00/01/03/04/05/07/08/09/11/12/13/15/16", size=10.2, weight=500, color="soft")
    cv.zone(516, 236, 404, 62, "gold", "", dashed=True)
    cv.text(526, 258, "铁律一：触达 HTF PD Array 瞬间，锁定当下最高级活跃 PO3 开盘", size=10.8, weight=700, color="gold")
    cv.text(526, 279, "铁律二：Macro 只管时间（When），HTF 才管方向（Where）· #69", size=10.8, weight=600, color="ink")

    # Right Bottom: Main Range vs Overlapping Range + HTF/LTF Law
    cv.panel(500, 326, 436, 148, "主区间 vs. 重叠区间 & 3 根 K 线数据窗口", "bull", subtitle="#62 · #63 · #65 · #67")
    cv.text(516, 366, "• 主区间（Main Range）：永远锚定周期极值 HOD/LOD、HOW/LOW、HOM/LOM", size=11, weight=600, color="ink")
    cv.text(516, 390, "• 重叠区间（Overlapping）：主区间内部的次级标准差，绝不可喧宾夺主", size=11, weight=500, color="soft")
    cv.text(516, 414, "• 3 根前序 K 线窗口：周线 PO3 只取前 3 周 PD Array；月线取前 3 月", size=11, weight=500, color="soft")
    cv.text(516, 438, "• HTF/LTF 铁血顺序：高周期订单流与 DOL 彻底明朗前，严禁切入低周期", size=11, weight=700, color="bull")

    return cv.render()


def draw_03_stdv_types_scale() -> str:
    """Diagram 3: Three Core STDV Range Types (Type 1/2/3) + Complete 1 to -5 SD Scale."""
    cv = Canvas(
        "ml03",
        "三大标准差区间锚定类型（Type 1 / 2 / 3）与全尺度刻度功能图谱（1 → -5.0 SD）",
        "标准差法典 · #61 · #63 · #65",
        width=960,
        height=530,
        grid=False,
    )

    # Left 3 stacked mini-charts for Type 1, Type 2, Type 3
    # Type 1
    cv.panel(24, 66, 474, 140, "Type 1 · 摆动对摆动操纵腿（Manipulation Leg）", "bull", subtitle="经典扫流动性")
    cv.zone(40, 158, 214, 24, "blue", "HTF PD Array（点 A）", label_pos="left")
    cv.polyline([(48, 138), (92, 120), (130, 174), (186, 114), (238, 102)], "ink", 2.0, arrow="bull")
    cv.dot(92, 120, "accent", 4.5)
    cv.dot(130, 174, "bear", 4.5)
    cv.text(92, 110, "0（扫前摆动高）", size=10.2, weight=700, color="accent", anchor="middle")
    cv.text(130, 196, "1（触达 HTF 低点）", size=10.2, weight=700, color="bear", anchor="middle")
    cv.text(268, 118, "• 事前画好 HTF PD Array", size=10.8, weight=600, color="ink")
    cv.text(268, 140, "• 价格清晰扫流动性打入关键位", size=10.6, weight=500, color="soft")
    cv.text(268, 162, "• 1 放极值，0 放扫前近端摆动", size=10.6, weight=500, color="soft")
    cv.text(268, 184, "• 最常用标准投射锚定", size=10.6, weight=600, color="bull")

    # Type 2
    cv.panel(24, 218, 474, 142, "Type 2 · 首段派发腿（First Distribution Leg）", "accent", subtitle="远高点替代 + -4 升级")
    cv.zone(40, 312, 214, 24, "blue", "HTF PD Array", label_pos="left")
    cv.line(48, 260, 90, 324, "muted", 1.5, dashed="4 3")
    cv.text(56, 272, "原高点太远", size=9.6, weight=500, color="muted")
    cv.polyline([(90, 324), (134, 286), (158, 304), (208, 266), (242, 256)], "ink", 2.0, arrow="accent")
    cv.dot(90, 324, "bear", 4.5)
    cv.dot(134, 286, "accent", 4.5)
    cv.text(90, 350, "1（反应低点）", size=10.1, weight=700, color="bear", anchor="middle")
    cv.text(146, 276, "0（首段反抽高）", size=10.1, weight=700, color="accent", anchor="middle")
    cv.text(268, 268, "• 原始操纵起跌/起涨极值过远时启用", size=10.6, weight=600, color="ink")
    cv.text(268, 290, "• 直接量触区后第一段反应波段", size=10.6, weight=500, color="soft")
    cv.text(268, 312, "• 升级铁律：唯有实体收盘破 -4 SD", size=10.6, weight=700, color="accent")
    cv.text(268, 334, "  且继续延展，才切回大操纵腿", size=10.6, weight=600, color="accent")

    # Type 3
    cv.panel(24, 372, 474, 140, "Type 3 · 高周期 PO3 影线/开盘测量法（Dexter 最爱）", "gold", subtitle="零结构摆动破局")
    cv.zone(40, 464, 214, 24, "blue", "HTF PD Array", label_pos="left")
    cv.line(40, 434, 224, 434, "gold", 1.6, dashed="5 3")
    cv.text(44, 424, "0 · 最高级 Time Opening（如 10:00）", size=9.8, weight=700, color="gold")
    cv.polyline([(48, 434), (80, 474), (132, 408)], "ink", 2.0, arrow="bull")
    cv.dot(80, 474, "bear", 4.5)
    cv.text(80, 502, "1（影线极值）", size=10.1, weight=700, color="bear", anchor="middle")
    # Equivalent HTF green PO3 candle cleanly below panel title
    cv.candle(204, 436, 412, 404, 474, w=16, bull=True)
    cv.text(204, 502, "等价高周期下影线", size=9.6, weight=600, color="bull", anchor="middle")
    cv.text(268, 422, "• 低周期找不到清晰摆动高低点时启用", size=10.6, weight=600, color="ink")
    cv.text(268, 444, "• 0 锚定活跃 Time Opening 虚线", size=10.6, weight=500, color="soft")
    cv.text(268, 466, "• 1 锚定触及 HTF PD Array 极值", size=10.6, weight=500, color="soft")
    cv.text(268, 488, "• 几何上 = 高周期整根影线投射", size=10.6, weight=700, color="gold")

    # Right: Full Vertical Standard Deviation Scale (1 -> -5.0 SD)
    cv.panel(514, 66, 422, 446, "TradingView 九级标准差刻度（看涨示例）", "neutral", subtitle="看跌镜像向下")

    levels = [
        (118, "-4.0/-5.0", "极限延伸 SMR / 高周期未竟目标", "bear", True),
        (168, "-3.5", "极端扩张终点 / 周线反转轮廓带", "bear", False),
        (220, "-2.5", "标准交付终结 & 双岔口枢纽", "gold", True),
        (260, "-2.0", "首要目标带（SMR 或再吸筹分岔）", "gold", False),
        (316, "-1.5", "Silver Bullet Zone（银弹中点上沿）", "bull", True),
        (352, "-1.0", "再吸筹/再派发核心区（绝不猜反转）", "bull", False),
        (404, "-0.5", "Low Risk Buy / Sell（低风险区）", "blue", False),
        (444, "0.0", "基准波段突破 / 开盘锚点（0）", "ink", False),
        (484, "1.0", "SMR 起点极值锚点（1）", "accent", False),
    ]
    # Shaded bands
    cv.zone(532, 102, 388, 78, "bear", "", dashed=False)
    cv.zone(532, 204, 388, 68, "gold", "", dashed=False)
    cv.zone(532, 300, 388, 64, "bull", "", dashed=False)
    cv.zone(532, 388, 388, 34, "blue", "", dashed=True)

    for y, num, desc, col, bold in levels:
        cv.line(536, y, 594, y, col, 1.8 if bold else 1.2)
        cv.text(602, y + 4, num, size=11.4, weight=700, color=col, mono=True)
        cv.text(694, y + 4, desc, size=11, weight=700 if bold else 500, color="ink" if bold else "soft")

    return cv.render()


def draw_04_po3_mmxm_smt_engine() -> str:
    """Diagram 4: PO3 3-Stage Sync x MMXM Buy/Sell Curve x SMT Ignition x STDV."""
    cv = Canvas(
        "ml04",
        "PO3 三阶段标准差同步 × MMXM 做市商闭环 × SMT 交付转变（CISD）总蓝图",
        "四位一体核心 · #61 · #63 · #64",
        width=960,
        height=515,
        grid=True,
    )

    # Top and bottom HTF PD Arrays (A -> B -> C)
    cv.zone(32, 68, 742, 28, "bear", "高周期对立 PD Array C（终点 / 未竟目标 · -4/-5 SD 或新 SMR）", label_pos="center")
    cv.zone(32, 416, 742, 28, "bull", "高周期对立 PD Array B（行动点 Action Point：阶段一 -2/-2.5 SD + SMT）", label_pos="center")

    # PO3 Opening horizontal line
    cv.line(32, 348, 774, 348, "gold", 1.8, dashed="6 4")
    cv.text(770, 340, "Opening PO3 / Time Level（水平时间开盘基准线 · M.O. / W.O. / 10:00）", size=10.5, weight=700, color="gold", anchor="end")

    # Equilibrium 0.5 line
    cv.line(32, 248, 774, 248, "muted", 1.3, dashed="3 3")
    cv.text(770, 240, "0.5 均衡位（EQ · 阶段三回调目标）", size=10.3, weight=600, color="muted", anchor="end")

    # Silver Bullet Zone (-1.0 to -1.5 SD) in Expansion
    cv.zone(298, 260, 224, 42, "bull", "", dashed=False)
    cv.text(306, 276, "阶段二 -1/-1.5 银弹再吸筹", size=10.3, weight=700, color="bull")
    cv.text(306, 294, "（FVG / OB / PD Array 级 SMT）", size=9.8, weight=500, color="soft")

    # Stage 2 -2/-2.5 SD band
    cv.zone(416, 150, 218, 42, "gold", "", dashed=False)
    cv.text(424, 166, "-2/-2.5 SD 分岔口", size=10.3, weight=700, color="gold")
    cv.text(424, 184, "（有未竟目标→冲 -4 SD）", size=9.8, weight=500, color="soft")

    # Price trajectory: Accumulation (A) -> Manipulation (M) -> Expansion (D) -> Retracement/Reversal (R)
    cv.zone(44, 322, 112, 48, "blue", "", dashed=True)
    cv.text(100, 314, "阶段一 A 吸筹", size=10.5, weight=700, color="blue", anchor="middle")
    pts_a = [(48, 348), (68, 332), (88, 358), (110, 328), (134, 360), (152, 342)]
    cv.polyline(pts_a, "blue", 2.0)

    # M (Manipulation down to PD Array B = -2/-2.5 SD of A)
    pts_m = [(152, 342), (182, 382), (200, 366), (232, 428)]
    cv.polyline(pts_m, "bear", 2.4)
    cv.dot(232, 428, "bear", 5.2)
    cv.pill(232, 472, "SMR + SMT 点火（CISD）", kind="bear", center=True, size=10.5)
    cv.line(232, 458, 232, 435, "bear", 1.5, arrow="bear")

    # Low Risk Buy (0 to -0.5 SD) -> SBZ (-1/-1.5) -> -2/-2.5 -> -4/-5 (PD Array C)
    pts_d = [
        (232, 428),
        (274, 362),
        (292, 382),  # Low Risk Buy (0 to -0.5)
        (362, 274),  # Hit -1/-1.5 SBZ
        (392, 294),  # Re-accumulation in SBZ
        (476, 168),  # Hit -2/-2.5
        (506, 194),  # Re-Acc (Unfinished business!)
        (586, 86),   # Hit -4/-5 SD + PD Array C
    ]
    cv.polyline(pts_d, "bull", 2.6)
    cv.dot(292, 382, "blue", 4.5)
    cv.text(302, 396, "0~-0.5 低风险买点 + SMT", size=10.2, weight=700, color="blue")
    cv.dot(392, 294, "bull", 4.5)
    cv.dot(586, 86, "bear", 5.2)
    cv.pill(586, 118, "顶部 SMR + SMT", kind="bear", center=True, size=10.2)

    # Stage 3: Expansion Top -> Retracement/Reversal back to 0.5 EQ (-2/-2.5 SD down)
    pts_r = [
        (586, 86),
        (632, 146),
        (652, 128),
        (690, 190),
        (710, 178),  # -1/-1.5 bearish SBZ
        (752, 250),  # -2/-2.5 SD aligns with 0.5 EQ
    ]
    cv.polyline(pts_r, "accent", 2.3, arrow="accent")
    cv.text(712, 166, "阶段三银弹再派发", size=10, weight=700, color="accent", anchor="middle")
    cv.text(730, 274, "精准回归 0.5 EQ", size=10.4, weight=700, color="accent", anchor="middle")

    # Right side: Resulting Single HTF Bullish PO3 Candle
    cv.panel(790, 68, 146, 416, "一根高周期 K 线", "neutral")
    # Candle shifted left inside panel so text annotations sit cleanly on the right
    cv.candle(826, 348, 250, 108, 428, w=28, bull=True)
    cv.text(850, 166, "上影线", size=10.6, weight=700, color="accent")
    cv.text(850, 182, "阶段三回调", size=9.8, weight=500, color="soft")
    cv.text(850, 296, "绿色实体", size=10.6, weight=700, color="bull")
    cv.text(850, 312, "扩张净幅", size=9.8, weight=500, color="soft")
    cv.text(850, 386, "下影线", size=10.6, weight=700, color="bear")
    cv.text(850, 402, "阶段一操纵", size=9.8, weight=500, color="soft")
    cv.text(863, 458, "One Candle Is All", size=10.5, weight=700, color="ink", anchor="middle", mono=True)

    return cv.render()


def draw_05_opening_context_decision() -> str:
    """Diagram 5: New Candle Opening SD Context & Devil's Mark Decision Flow."""
    cv = Canvas(
        "ml05",
        "新 K 线开盘时空落点决策树：银弹直冲 vs. 回调反转 vs. 魔鬼印记极速清算",
        "开盘密码与实战路由 · #63–#69",
        width=960,
        height=505,
        grid=False,
    )

    # Start Node
    cv.panel(220, 66, 520, 56, "", "accent")
    cv.text(480, 90, "前置检查：新周 / 新日 / 新 4H / 新 30m K 线开盘瞬间", size=12.6, weight=700, color="accent", anchor="middle")
    cv.text(480, 110, "先过 10 条低概率清单（#66）→ 核查新开盘价落在前组 STDV 哪一区？", size=10.8, weight=500, color="soft", anchor="middle")

    # 3 branches down
    cv.line(340, 122, 168, 162, "bull", 2.0, arrow="bull")
    cv.line(480, 122, 480, 162, "gold", 2.0, arrow="gold")
    cv.line(620, 122, 792, 162, "bear", 2.0, arrow="bear")

    # Branch 1: -0.5 / -1.0 / -1.5 SD
    cv.panel(24, 166, 290, 224, "分支 A · 开盘落于 -0.5~-1.5 SD", "bull")
    cv.pill(38, 198, "银弹顺势延续区", kind="bull", size=10.2)
    b1 = [
        ("市场已处派发中段，切勿苦等深操纵", "ink", 700),
        ("• 预期行为：极小回踩最近 FVG / NDOG", "soft", 500),
        ("  或微扫内部止损 + PD Array 级 SMT", "soft", 500),
        ("• 直接顺势飙向 -2.0 / -2.5 SD", "bull", 700),
        ("  （高周期有未竟目标直指 -3.5/-4 SD）", "soft", 500),
        ("• 实证：#65 13:00(-0.5) / 10:00(-1.0)", "muted", 500),
        ("  #64 06:00(-1.5) · #69 11:00 IFVG", "muted", 500),
    ]
    for i, (t, col, w) in enumerate(b1):
        cv.text(38, 236 + i * 22, t, size=10.6, weight=w, color=col)

    # Branch 2: -2.0 / -2.5 or -3.5 / -4.0 SD
    cv.panel(334, 166, 292, 224, "分支 B · 开盘落于 -2~-2.5 / -4 SD", "gold")
    cv.pill(348, 198, "回调 / 反转警戒区", kind="gold", size=10.2)
    b2 = [
        ("前段扩张已充分释放，严禁盲目追单", "ink", 700),
        ("• 若撞上同级对立 HTF PD Array /", "soft", 500),
        ("  周四时间轮廓 / M.O. & W.O. 时间位：", "soft", 500),
        ("• 立刻预期期初回调至 0.5 均衡位外侧", "gold", 700),
        ("  填补折价/溢价失衡或打印周/日大顶", "soft", 500),
        ("• 实证：#63 USD/JPY 新周开在 -2/-2.5", "muted", 500),
        ("  #68 周线 -3.5/-4 × 周四反转暴跌", "muted", 500),
    ]
    for i, (t, col, w) in enumerate(b2):
        cv.text(348, 236 + i * 22, t, size=10.6, weight=w, color=col)

    # Branch 3: Devil's Mark (No Wick)
    cv.panel(646, 166, 290, 224, "分支 C · 光脚无影线（魔鬼印记）", "bear")
    cv.pill(660, 198, "极速反杀清算陷阱", kind="bear", size=10.2)
    b3 = [
        ("开盘零影线暴力单边，视觉极具欺骗性", "ink", 700),
        ("• 底部/顶部欠着一根必须偿还的影线", "soft", 500),
        ("• 一旦顶入 -2/-2.5 SD + HTF PD Array", "soft", 500),
        ("  + SMT + 时间位，将爆发极高加速度", "bear", 700),
        ("  反向击穿开盘线补打缺失影线！", "bear", 700),
        ("• 实证：#64 06:00 魔鬼印记极速砸穿", "muted", 500),
        ("  #66 日线 15895 光脚 · #67 4H 缺上影", "muted", 500),
    ]
    for i, (t, col, w) in enumerate(b3):
        cv.text(660, 236 + i * 22, t, size=10.6, weight=w, color=col)

    # Bottom Execution Footer
    cv.line(168, 390, 168, 412, "bull", 1.8, arrow="bull")
    cv.line(480, 390, 480, 412, "gold", 1.8, arrow="gold")
    cv.line(792, 390, 792, 412, "bear", 1.8, arrow="bear")

    cv.panel(24, 414, 912, 74, "统一执行铁律与收工红线（All Branches Converge Here）", "blue")
    cv.text(40, 452, "① 双维失效防线：时间开盘线（如 10:00 / 10:30 / July Open）+ 价格关键位（PDL / -OB 4h / FVG）实体收破即止损或确认切换", size=10.9, weight=600, color="ink")
    cv.text(40, 474, "② 止盈纪律：扫除首要阶梯流动性立即 Partials + 保本；击中预设高周期 DOL / -3.5 至 -4.0 SD Pay the Trader 盈利区立即停手休息", size=10.9, weight=600, color="blue")

    return cv.render()


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    diagrams = {
        "ml-01-unified-architecture.svg": draw_01_unified_architecture(),
        "ml-02-three-pillars-clock.svg": draw_02_three_pillars_clock(),
        "ml-03-stdv-types-scale.svg": draw_03_stdv_types_scale(),
        "ml-04-po3-mmxm-smt-engine.svg": draw_04_po3_mmxm_smt_engine(),
        "ml-05-opening-context-decision.svg": draw_05_opening_context_decision(),
    }
    for fname, content in diagrams.items():
        path = OUT_DIR / fname
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
