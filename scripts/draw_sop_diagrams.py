#!/usr/bin/env python3
"""
Generate 5 warm-editorial vector SVG diagrams for the Price Action personal
trading system SOP (`notes/trading-system-sop.md`).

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
        height: int = 470,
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
        op = "0.78" if kind == "neutral" else "0.52"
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
                f'font-size="11" font-family="{FONT_SANS}">{html.escape(subtitle)}</text>'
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

    def path(
        self,
        d: str,
        color: str = "accent",
        width: float = 2.0,
        dashed: str = "",
        arrow: str = "",
    ) -> None:
        col = C.get(color, color)
        da = f' stroke-dasharray="{dashed}"' if dashed else ""
        ar = f' marker-end="url(#{self.uid}-ar-{arrow})"' if arrow else ""
        self.els.append(
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{da}{ar}/>'
        )

    def zone(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        kind: str = "bull",
        label: str = "",
        dashed: bool = False,
    ) -> None:
        col = C.get(kind, C["bull"])
        fl = C.get(f"{kind}_fill", C["bull_fill"])
        da = ' stroke-dasharray="4 3"' if dashed else ""
        self.els.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" '
            f'fill="{fl}" stroke="{col}" stroke-width="1.1"{da}/>'
        )
        if label:
            self.text(x + w - 6, y + 14, label, size=10.5, weight=600, color=kind, anchor="end")

    def candle(
        self,
        cx: float,
        high: float,
        low: float,
        open_y: float,
        close_y: float,
        w: float = 10,
        bull: bool | None = None,
    ) -> None:
        # Remember SVG y grows downward: lower y = higher price!
        if bull is None:
            bull = close_y < open_y
        col = C["bull"] if bull else C["bear"]
        top = min(open_y, close_y)
        bot = max(open_y, close_y)
        body_h = max(2.0, bot - top)
        self.els.append(
            f'<line x1="{cx:.1f}" y1="{high:.1f}" x2="{cx:.1f}" y2="{low:.1f}" '
            f'stroke="{col}" stroke-width="1.4"/>'
        )
        self.els.append(
            f'<rect x="{cx - w / 2:.1f}" y="{top:.1f}" width="{w:.1f}" height="{body_h:.1f}" '
            f'rx="1.2" fill="{col}" fill-opacity="{0.88 if not bull else 0.84}" stroke="{col}" stroke-width="1"/>'
        )

    def dot(self, cx: float, cy: float, r: float = 4.2, color: str = "accent") -> None:
        col = C.get(color, color)
        self.els.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="{C["bg"]}" stroke-width="1.5"/>'
        )

    def cross_x(self, cx: float, cy: float, r: float = 7, color: str = "bear") -> None:
        col = C.get(color, color)
        self.els.append(
            f'<line x1="{cx - r:.1f}" y1="{cy - r:.1f}" x2="{cx + r:.1f}" y2="{cy + r:.1f}" '
            f'stroke="{col}" stroke-width="2.4" stroke-linecap="round"/>'
        )
        self.els.append(
            f'<line x1="{cx + r:.1f}" y1="{cy - r:.1f}" x2="{cx - r:.1f}" y2="{cy + r:.1f}" '
            f'stroke="{col}" stroke-width="2.4" stroke-linecap="round"/>'
        )

    def render(self) -> str:
        markers = []
        for name in ("ink", "accent", "bull", "bear", "gold", "blue", "muted"):
            col = C[name]
            markers.append(
                f'    <marker id="{self.uid}-ar-{name}" viewBox="0 0 10 10" refX="8.2" refY="5" '
                f'markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
                f'<path d="M1 1.5 L9 5 L1 8.5 Z" fill="{col}"/></marker>'
            )
        defs = "  <defs>\n" + "\n".join(markers) + "\n  </defs>"
        body = "\n  ".join(self.els)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w}" height="{self.h}" role="img">\n'
            f"{defs}\n"
            f"  {body}\n"
            f"</svg>\n"
        )


def draw_01_architecture_and_sessions() -> str:
    """Diagram 1: Three-tier timeframe hierarchy + Beijing session timeline & Maven risk guardrails."""
    d = Canvas(
        "sop01",
        "图 1 · XAUUSD × Maven 三周期权限分工与东八区日内作战窗口",
        "模块 1–3 · 全局架构",
        width=960,
        height=490,
        grid=True,
    )

    # Top row: 3-tier hierarchy
    d.panel(24, 68, 280, 178, "① 4H 周期 · 宏观叙事与硬墙", kind="accent", subtitle="定地图")
    d.text(38, 114, "• 唯一职责：看清“从哪来 → 到哪去”", size=12, color="ink")
    d.text(38, 138, "• 方向权限：顺 4H / 逆 4H 回调均可", size=12, color="ink")
    d.text(38, 162, "• 停手硬线：价格打入未缓解 4H 墙", size=12, weight=600, color="bear")
    d.text(48, 182, "→ 立刻停止顺原方向追单", size=11.5, color="bear")
    d.pill(38, 206, "当前周期实体收盘定极点", kind="accent", size=10.5)

    d.line(308, 157, 336, 157, color="accent", width=2.2, arrow="accent")

    d.panel(340, 68, 280, 178, "② 15M 周期 · 战术方向与靶区", kind="blue", subtitle="定方向")
    d.text(354, 114, "• 唯一职责：定结构、画 Pac 区域", size=12, color="ink")
    d.text(354, 138, "• 方向权限：只做 15M 顺势方向", size=12, weight=600, color="blue")
    d.text(354, 162, "• 生死过滤：50%/70% 回踩淘汰", size=12, color="ink")
    d.text(354, 186, "• 停手硬线：撞对侧 15M 墙 / 3 浪后", size=12, color="bear")
    d.pill(354, 206, "Pac 摆动点回调段 + 衰竭预警", kind="blue", size=10.5)

    d.line(624, 157, 652, 157, color="blue", width=2.2, arrow="blue")

    d.panel(656, 68, 280, 178, "③ 2M 周期 · 扳机与风控管理", kind="gold", dashed=True, subtitle="接口槽")
    d.text(670, 114, "• 唯一职责：精准入场 + 初始止损", size=12, color="ink")
    d.text(670, 138, "• 待接入：Thomas Wade 2E / F2E", size=12, weight=600, color="gold")
    d.text(670, 162, "• 空间硬检：至前方墙 ≥ 1.7R–1.8R", size=12, color="ink")
    d.text(670, 186, "• 合规防线：持仓自然 ≥ 150 秒", size=12, color="bull")
    d.pill(670, 206, "单笔 0.5% · 最多 1 仓", kind="gold", size=10.5)

    # Bottom panel: UTC+8 Intraday Timeline + Maven Risk Shield
    d.panel(24, 266, 912, 202, "东八区（UTC+8）黄金纯日内作战时间轴 × Maven 2-Step OMO 硬红线", kind="neutral")

    # Timeline axis x: 56 (08:00) -> 904 (次日 08:00), 24h => 35.33px per hour
    ax_y = 356
    x0 = 56.0
    hr_px = 35.33

    def hx(hour_from_8: float) -> float:
        return x0 + hour_from_8 * hr_px

    # Base bar
    d.raw(f'<rect x="{x0}" y="{ax_y - 12}" width="{24 * hr_px:.1f}" height="24" rx="4" fill="{C["grid"]}" stroke="{C["border"]}" stroke-width="1"/>')

    # Window 1: 13:00 - 17:00 (h=5 to 9)
    d.raw(
        f'<rect x="{hx(5):.1f}" y="{ax_y - 12}" width="{4 * hr_px:.1f}" height="24" rx="3" '
        f'fill="{C["bull_fill"]}" stroke="{C["bull"]}" stroke-width="1.5"/>'
    )
    d.text(hx(7), ax_y + 4, "窗口① 13:00–17:00", size=11, weight=700, color="bull", anchor="middle")
    d.text(hx(7), ax_y - 20, "亚尾 + 伦敦开盘主战场", size=11, weight=600, color="bull", anchor="middle")

    # Break: 17:00 - 19:00 (h=9 to 11)
    d.text(hx(10), ax_y + 4, "休整", size=10.5, color="muted", anchor="middle")

    # Window 2: 19:00 - 21:00 (h=11 to 13)
    d.raw(
        f'<rect x="{hx(11):.1f}" y="{ax_y - 12}" width="{2 * hr_px:.1f}" height="24" rx="3" '
        f'fill="{C["blue_fill"]}" stroke="{C["blue"]}" stroke-width="1.5"/>'
    )
    d.text(hx(12), ax_y + 4, "窗口② 19–21", size=10.5, weight=700, color="blue", anchor="middle")
    d.text(hx(12), ax_y - 20, "伦敦午盘 / 美盘前", size=11, weight=600, color="blue", anchor="middle")

    # 20:30 News Blackout marker (h=12.5) - start cleanly below bar so label inside bar stays crisp
    nx = hx(12.5)
    d.dot(nx, ax_y + 12, r=3.4, color="bear")
    d.line(nx, ax_y + 15, nx, ax_y + 30, color="bear", width=1.6, dashed="3 2")
    d.text(nx, ax_y + 44, "20:30 红标数据 ±15m 禁仓", size=10.5, weight=600, color="bear", anchor="middle")

    # 21:00 Force Flatten red wall (h=13)
    fx = hx(13)
    d.line(fx, ax_y - 36, fx, ax_y + 18, color="bear", width=2.4)
    d.pill(fx + 54, ax_y - 38, "21:00 强制清仓", kind="bear", center=True, size=10.5)

    # Overnight forbidden zone: 21:00 -> next 08:00 (h=13 to 24)
    d.raw(
        f'<rect x="{hx(13):.1f}" y="{ax_y - 12}" width="{11 * hr_px:.1f}" height="24" rx="3" '
        f'fill="{C["bear_fill"]}" stroke="{C["bear"]}" stroke-width="1" stroke-dasharray="4 3"/>'
    )
    d.text(hx(18.5), ax_y + 4, "绝不隔夜 · 彻底免疫美股扫盘、隔夜跳空 M2(2%) 熔断与次日早 8 点切日快照", size=10.5, weight=600, color="bear", anchor="middle")

    # Hour tick labels
    for h_offset, label in [(0, "08:00 切日"), (5, "13:00"), (7, "15:00 伦开"), (9, "17:00"), (11, "19:00"), (13, "21:00"), (16, "00:00"), (24, "次日 08:00")]:
        tx = hx(h_offset)
        d.line(tx, ax_y + 12, tx, ax_y + 17, color="muted", width=1.2)
        d.text(tx, ax_y + 29, label, size=10, color="muted", anchor="middle", mono=True)

    # Bottom risk metrics strip inside panel
    d.line(40, 420, 920, 420, color="border", width=1)
    metrics = [
        ("单笔固定风险", "0.5% (1R)", "ink"),
        ("在途最大风险", "≤ 0.5% (远低于 2% M2)", "bull"),
        ("单日熔断", "连亏2休15m · 亏3停盘 · 赢2收工", "bear"),
        ("回撤降档", "总回撤 -4% → 风险减半 0.25%", "gold"),
    ]
    xs = [42, 232, 472, 725]
    for (k, v, col), mx in zip(metrics, xs):
        d.text(mx, 439, k, size=10.5, color="muted")
        d.text(mx, 456, v, size=11.5, weight=700, color=col)

    return d.render()


def draw_02_pac_zone_mitigation() -> str:
    """Diagram 2: Pac Swing Point Zone definition & 50%/70% mitigation lifecycle (rules a & b)."""
    d = Canvas(
        "sop02",
        "图 2 · Pac 摆动点区域画法与 50% / 70% 回踩生死淘汰法则（以多头为例）",
        "模块 3 · 区域生死",
        width=960,
        height=465,
        grid=True,
    )

    # Panel 1: Zone Definition
    d.panel(22, 66, 294, 378, "① Pac 区域定义（实体收盘）", kind="neutral")
    # Uptrend leg -> pullback leg (boxed) -> BOS new high
    # Candles: impulse up, then pullback down (the zone), then breakout up
    d.polyline([(46, 330), (92, 222)], color="bull", width=2.2)
    # Valid High dot
    d.dot(92, 222, color="ink")
    d.text(92, 208, "有效高点（阴线实体收破）", size=10, weight=600, color="soft", anchor="middle")
    # Zone box from y=222 (0%) to y=322 (100%)
    d.zone(86, 222, 210, 100, kind="bull", label="")
    # 50% & 70% horizontal lines inside zone
    d.line(86, 272, 296, 272, color="accent", width=1.3, dashed="4 3")
    d.text(292, 267, "50% 生死线", size=10, weight=700, color="accent", anchor="end")
    d.line(86, 292, 296, 292, color="gold", width=1.2, dashed="3 3")
    d.text(292, 306, "70% / 起源深区", size=10, weight=600, color="gold", anchor="end")
    # Pullback candles inside box
    d.candle(104, 222, 260, 228, 254, w=9, bull=False)
    d.candle(120, 250, 294, 254, 288, w=9, bull=False)
    d.candle(136, 282, 322, 288, 316, w=9, bull=False)
    # Bullish body close confirms Protected Low
    d.candle(154, 266, 318, 312, 272, w=9, bull=True)
    d.dot(136, 322, color="bull")
    d.text(136, 340, "受保护低点（阳线实体确认）", size=10, weight=600, color="bull", anchor="middle")
    # Impulse breakout above Valid High -> BOS
    d.polyline([(154, 272), (186, 158)], color="bull", width=2.4, arrow="bull")
    d.line(92, 222, 224, 222, color="muted", width=1, dashed="3 3")
    d.pill(242, 168, "实体破高 BOS", kind="bull", center=True, size=10)
    # Explanatory footer
    d.text(36, 376, "• 多头标下跌回调段，空头标上涨反弹段", size=11, color="soft")
    d.text(36, 397, "• 50% / 70% 一律量在这个区域框本身", size=11, weight=600, color="ink")
    d.text(36, 418, "• 急通道多浅回，宽通道常深踩 50%/起源", size=11, color="muted")

    # Panel 2: Rule (a) Shallow pullback <50%
    d.panel(333, 66, 294, 378, "② 规则 (a) · 浅踩 < 50% 未破高", kind="gold")
    d.zone(352, 232, 256, 96, kind="bull")
    d.line(352, 280, 608, 280, color="accent", width=1.3, dashed="4 3")
    d.text(602, 275, "50%", size=10, weight=700, color="accent", anchor="end", mono=True)
    d.line(352, 300, 608, 300, color="gold", width=1.2, dashed="3 3")
    d.text(602, 314, "70% 起源区", size=10, weight=600, color="gold", anchor="end")
    # Initial high
    d.polyline([(360, 240), (392, 152)], color="bull", width=2.2)
    d.line(392, 152, 560, 152, color="muted", width=1, dashed="3 3")
    d.text(392, 140, "前高", size=10.5, weight=600, color="soft", anchor="middle")
    # Shallow dip (<50%) -> bounce fails to make new high
    d.polyline([(392, 152), (434, 256), (476, 180)], color="ink", width=2.2)
    d.dot(434, 256, color="gold")
    d.text(434, 272, "浅踩 <50%", size=10, weight=700, color="gold", anchor="middle")
    d.dot(476, 180, color="bear")
    d.text(478, 170, "确定极点·未破新高", size=10, weight=600, color="bear", anchor="middle")
    # Second return slices through shallow zone -> deep origin
    d.polyline([(476, 180), (534, 308), (590, 200)], color="accent", width=2.3, dashed="5 3", arrow="accent")
    d.cross_x(502, 256, r=6, color="bear")
    d.pill(538, 344, "跳过浅区 · 深探起源再反应", kind="gold", center=True, size=10.5)
    d.text(348, 380, "• 浅层订单已被第一次反弹消耗", size=11, color="soft")
    d.text(348, 401, "• 只要未创出新高，不再期待浅区/50%守住", size=11, weight=600, color="ink")
    d.text(348, 422, "• 耐心等回踩更深起源区再看 2M 确认", size=11, color="muted")

    # Panel 3: Rule (b) Deep pullback 50%-70% -> Discard
    d.panel(644, 66, 294, 378, "③ 规则 (b) · 深踩 50%–70% 弃用", kind="bear")
    d.zone(662, 232, 256, 96, kind="bear", dashed=True)
    d.line(662, 280, 918, 280, color="accent", width=1.3, dashed="4 3")
    d.text(914, 275, "50%", size=10, weight=700, color="accent", anchor="end", mono=True)
    d.line(662, 300, 918, 300, color="gold", width=1.2, dashed="3 3")
    d.text(914, 314, "70%", size=10, weight=600, color="gold", anchor="end", mono=True)
    # Initial high
    d.polyline([(670, 240), (704, 154)], color="bull", width=2.2)
    d.line(704, 154, 880, 154, color="muted", width=1, dashed="3 3")
    # Deep dip into 50-70%
    d.polyline([(704, 154), (754, 296)], color="ink", width=2.2)
    d.dot(754, 296, color="bear")
    d.text(754, 314, "深踩 50%–70%", size=10, weight=700, color="bear", anchor="middle")
    # Branch A: makes new high (green dashed) -> old zone retired
    d.polyline([(754, 296), (806, 126)], color="bull", width=2.0, dashed="4 3", arrow="bull")
    d.text(820, 124, "分支A：破新高", size=10, weight=700, color="bull", anchor="start")
    d.text(820, 139, "旧区功成身退·换新墙", size=9.5, color="bull", anchor="start")
    # Branch B: fails new high (red solid) -> Range / Abandon
    d.polyline([(754, 296), (812, 184), (878, 336)], color="bear", width=2.2, arrow="bear")
    d.dot(812, 184, color="bear")
    d.text(824, 188, "分支B：未破新高", size=10, weight=700, color="bear", anchor="start")
    d.cross_x(846, 296, r=7, color="bear")
    d.pill(790, 352, "旧区一律弃用 · 分支B 判震荡放弃", kind="bear", center=True, size=10.5)
    d.text(658, 384, "• 踩过 50%–70% 代表旧区订单已耗尽", size=11, color="soft")
    d.text(658, 405, "• 无论之后如何，绝不二次复用该旧区", size=11, weight=600, color="ink")
    d.text(658, 426, "• 未创极值 → 极高概率转震荡或击穿", size=11, color="bear")

    return d.render()


def draw_03_exhaustion_and_filters() -> str:
    """Diagram 3: 4 Exhaustion Alerts, Dave Equal Highs Run Both Lows, 3-Wave Stop & 3 Automatic-No Redlines."""
    d = Canvas(
        "sop03",
        "图 3 · 四大动能衰竭预警、Dave 双顶打双低、3 浪停手与三条否决红线",
        "模块 4 · 叙事与防火墙",
        width=960,
        height=500,
        grid=True,
    )

    # Top-Left: Wave Lifespan 3-Wave Stop + Shrinking Push
    d.panel(22, 66, 448, 200, "① 推进幅度急缩 + 第 3 浪老化硬停手", kind="gold", subtitle="波段寿命法则")
    # 4H supply wall at top
    d.zone(38, 102, 416, 26, kind="bear", label="4H 未缓解对侧区域（硬墙）")
    # Wave 1 big, Wave 2 healthy, Wave 3 short hitting 4H wall
    d.polyline(
        [(44, 246), (104, 180), (88, 208), (168, 146), (154, 170), (222, 120)],
        color="bull",
        width=2.3,
    )
    d.text(68, 194, "第1浪", size=10.5, weight=600, color="bull")
    d.text(124, 154, "第2浪", size=10.5, weight=600, color="bull")
    d.text(188, 148, "第3浪(急缩)", size=10, weight=700, color="gold", anchor="middle")
    d.dot(222, 120, color="bear")
    # Vertical stop gate
    d.line(238, 102, 238, 254, color="bear", width=1.8, dashed="4 3")
    d.pill(238, 242, "3 浪后停手", kind="bear", center=True, size=10)
    # Two decision boxes on right side of panel
    d.panel(282, 136, 174, 54, "", kind="bear")
    d.text(292, 155, "若 15M 逆 4H 撞 4H 墙：", size=10.2, weight=700, color="bear")
    d.text(292, 174, "停止追 15M，准备回归 4H", size=10.2, color="soft")
    d.panel(282, 198, 174, 54, "", kind="blue")
    d.text(292, 217, "若 15M 顺 4H 走完 3 浪：", size=10.2, weight=700, color="blue")
    d.text(292, 236, "停追单，等大回调踩区再顺", size=10.2, color="soft")

    # Top-Right: Dave Equal Highs Run Both Lows + Prominent Wick
    d.panel(490, 66, 448, 200, "② Dave 双顶打双低 + 猎杀左侧突出影线", kind="bear", subtitle="未破实体即预警")
    # Uptrend with prominent wick on left -> Top 1 -> Internal Low -> Top 2 (equal, no body close above)
    d.polyline([(514, 246), (558, 206), (570, 234), (582, 192), (636, 118), (684, 178), (736, 120)], color="ink", width=2.2)
    # Prominent wick highlight
    d.line(570, 212, 570, 246, color="gold", width=2.4)
    d.text(558, 258, "左侧突出影线", size=10, weight=700, color="gold", anchor="middle")
    # Equal high dashed line
    d.line(622, 118, 766, 118, color="bear", width=1.4, dashed="4 3")
    d.text(686, 108, "等高双顶（右高实体站不上左高）", size=10.5, weight=700, color="bear", anchor="middle")
    d.dot(636, 118, color="bear")
    d.dot(736, 120, color="bear")
    # Internal low marked forbidden for longs
    d.dot(684, 178, color="bear")
    d.cross_x(684, 194, r=6, color="bear")
    d.text(684, 212, "禁在内部低点做多", size=10, weight=700, color="bear", anchor="middle")
    # Sweep arrow down breaking internal low + external low / prominent wick
    d.polyline([(736, 120), (792, 186), (848, 248)], color="bear", width=2.4, dashed="5 3", arrow="bear")
    d.line(684, 178, 822, 178, color="muted", width=1, dashed="3 3")
    d.text(856, 178, "① 破内部低点", size=10.5, weight=600, color="bear")
    d.line(570, 244, 868, 244, color="gold", width=1, dashed="3 3")
    d.text(868, 258, "② 扫外部低/突出影线", size=10.5, weight=700, color="gold", anchor="end")

    # Bottom-Left: Rounding / Wedge + SBS Liquidation Narrative
    d.panel(22, 282, 448, 196, "③ 圆弧减速 / 楔形三推 + SBS 清算叙事", kind="blue", subtitle="不直接拉黑 · 看 K 线强弱")
    # Rounding arc
    d.path("M 48 412 Q 124 314 206 372", color="blue", width=1.8, dashed="4 3")
    d.polyline([(48, 426), (92, 368), (104, 382), (138, 342), (154, 356), (184, 336), (206, 392)], color="ink", width=2.0)
    d.text(128, 326, "三推减速 / 圆弧压缩", size=10.5, weight=700, color="blue", anchor="middle")
    d.text(128, 446, "仅动能变弱时不直接拉黑", size=10.2, color="soft", anchor="middle")
    d.text(128, 463, "继续观察衰竭周期 K 线强弱", size=10.2, color="muted", anchor="middle")
    # SBS mini schematic on right half
    d.line(236, 322, 236, 464, color="border", width=1)
    d.text(250, 330, "SBS 扫 2 号位清算叙事（辅助）：", size=11, weight=700, color="accent")
    d.polyline([(254, 418), (288, 372), (312, 394), (344, 354), (382, 416), (438, 360)], color="accent", width=2.1, arrow="accent")
    for (px, py, lbl, dy) in [
        (288, 372, "1破", -10),
        (312, 394, "2首停", 16),
        (344, 354, "3诱多新高", -10),
        (382, 416, "4清算2号位", 16),
    ]:
        d.dot(px, py, r=3.6, color="accent")
        d.text(px, py + dy, lbl, size=9.8, weight=600, color="accent", anchor="middle")
    d.line(312, 394, 396, 394, color="bear", width=1, dashed="3 2")
    d.text(352, 456, "仅作衰竭叙事，不与 2M 扳机打架", size=10.2, color="muted", anchor="middle")

    # Bottom-Right: 3 Automatic-No Redlines
    d.panel(490, 282, 448, 196, "④ 三条“一票否决”硬红线（命中即空仓）", kind="accent", subtitle="Automatic No")
    cards = [
        ("红线 1 · 震荡中轴禁手", "15M 双顶/双底或深踩未创极值转震荡后，箱体中轴附近一律严禁开新仓", "bear"),
        ("红线 2 · 红标美元数据 ±15 分钟禁仓", "夏令时 20:30 重磅数据前后 15m 禁开新单，防滑点与 Funded 0.5% 封顶", "gold"),
        ("红线 3 · 双向日内情绪熔断", "连亏 2 笔必休 15m · 亏满 3 笔 (-1.5%) 立刻关机 · 赢满 2 笔见好就收", "bull"),
    ]
    cy = 320
    for title, desc, kind in cards:
        d.panel(506, cy, 416, 46, "", kind=kind)
        d.text(518, cy + 18, title, size=11.5, weight=700, color=kind)
        d.text(518, cy + 36, desc, size=10.3, color="soft")
        cy += 52

    return d.render()


def draw_04_2m_interface_contract() -> str:
    """Diagram 4: Module 5 (2M Plug-in Interface) — F2E reversal vs 2E continuation & 150s/1.8R room check."""
    d = Canvas(
        "sop04",
        "图 4 · 模块 5（2M 入场接口槽）：拐点 F2E vs 中继 2E 与三条兼容契约",
        "模块 5 · 待接入接口",
        width=960,
        height=465,
        grid=True,
    )

    # Left panel: Turning Point inside 15M Demand Zone -> F2ES + 21 EMA
    d.panel(22, 66, 448, 378, "契约①-A · 刚入 15M 区抓拐点（只做 F2ES 反转）", kind="blue")
    d.zone(38, 268, 416, 72, kind="bull", label="")
    d.text(446, 330, "15M 未缓解需求区（大背景允许做多）", size=10.5, weight=600, color="bull", anchor="end")
    # 2M downtrend falling into zone
    d.polyline([(50, 126), (92, 198), (118, 174), (168, 266), (192, 242), (228, 318)], color="bear", width=2.2)
    # Downtrend line broken
    d.line(66, 124, 232, 260, color="muted", width=1.4, dashed="4 3")
    d.text(106, 144, "2M 回调趋势线", size=10, color="muted")
    # Forbidden knife-catch 2EL (clean pill clearly above lines)
    d.cross_x(192, 242, r=7, color="bear")
    d.pill(260, 152, "禁在 EMA 下方接 2EL 飞刀", kind="bear", center=True, size=10)
    d.line(232, 164, 196, 230, color="bear", width=1.2, dashed="3 2")
    # 21 EMA curve smoothly curving under price
    d.path("M 48 110 C 120 154, 188 232, 266 254 C 324 270, 386 244, 444 188", color="accent", width=2.2, dashed="6 3")
    d.text(446, 176, "21 EMA 垫脚石", size=10.5, weight=700, color="accent", anchor="end")
    # Reversal path: pierce EMA -> 1ES fails -> 2ES fails at EMA (F2ES) -> breakout up!
    d.polyline([(228, 318), (274, 246), (292, 268), (324, 214), (344, 244)], color="bull", width=2.3)
    d.text(292, 286, "1ES 败", size=9.8, weight=600, color="muted", anchor="middle")
    # Signal bar at F2ES
    d.candle(352, 224, 258, 250, 228, w=11, bull=True)
    d.line(342, 222, 396, 222, color="bull", width=1.6)
    d.text(398, 226, "突破单 (F2ES)", size=10.5, weight=700, color="bull")
    d.line(342, 260, 392, 260, color="bear", width=1.4, dashed="3 2")
    d.text(396, 264, "止损放信号K外", size=10, color="bear")
    d.polyline([(360, 224), (424, 134)], color="bull", width=2.5, arrow="bull")
    d.text(38, 368, "• 2M 必须先破回调趋势线 + 有效站上 21 EMA", size=11, color="soft")
    d.text(38, 390, "• 等空头两次尝试失败（F2ES）+ 饱满阳线信号 K 线", size=11, weight=600, color="ink")
    d.text(38, 412, "• 跳过 3+ 根横向重叠的拥挤区（Congestion）与十字星", size=11, color="muted")

    # Right panel: Continuation 2EL + Room Check + 150s Protection
    d.panel(490, 66, 448, 378, "契约①-B & ②③ · 2M 已翻多中继 + 空间/150s 硬检", kind="gold")
    # Next 15M/4H opposing wall at top
    d.zone(506, 102, 416, 30, kind="bear", label="前方最近 15M / 4H 未缓解对侧墙")
    # 21 EMA rising cleanly
    d.path("M 508 320 C 596 296, 692 266, 796 232 C 848 214, 888 196, 922 178", color="accent", width=2.2, dashed="6 3")
    d.text(536, 336, "21 EMA 支撑", size=10.5, weight=700, color="accent")
    # Bullish trend -> Leg 1 down -> 1EL -> Leg 2 down to EMA -> 2EL
    d.polyline([(518, 294), (586, 206), (620, 248), (642, 224), (676, 268)], color="ink", width=2.2)
    d.text(642, 214, "1EL(跳过)", size=9.8, color="muted", anchor="middle")
    # Inside/small signal bar vs Swing stop illustration
    d.candle(686, 248, 278, 272, 250, w=11, bull=True)
    d.line(676, 246, 774, 246, color="bull", width=1.6)
    d.text(778, 250, "2EL 突破单入场", size=10.5, weight=700, color="bull")
    # Stop line
    d.line(676, 286, 774, 286, color="bear", width=1.5, dashed="3 2")
    d.text(778, 290, "止损 (1R = 0.5%)", size=10.5, weight=600, color="bear")
    # Measure 1R vs >= 1.8R vertical ruler!
    d.line(748, 246, 748, 286, color="bear", width=2.0)
    d.text(738, 270, "1R", size=10.5, weight=700, color="bear", anchor="end", mono=True)
    d.line(748, 246, 748, 134, color="bull", width=2.0, arrow="bull")
    d.pill(834, 186, "空间硬检 ≥ 1.8R", kind="bull", center=True, size=10.5)
    # Continuation arrow
    d.polyline([(694, 246), (766, 152)], color="bull", width=2.4, dashed="5 3", arrow="bull")
    # Bottom contract notes
    d.text(506, 358, "• 契约② 避开 150 秒坑：遇极小信号 K 线/内包线，止损外扩至", size=11, weight=600, color="ink")
    d.text(516, 378, "整个 2M 回调波段外侧（或跳过），防黄金毛刺秒扫与过快打盈", size=11, color="soft")
    d.text(506, 402, "• 契约③ 3 秒空间硬检：入场价到前方未缓解墙必须 ≥ 1.7R–1.8R", size=11, weight=600, color="bear")
    d.text(516, 422, "空间不够哪怕形态再标准也坚决放弃", size=11, color="muted")

    return d.render()


def draw_05_exit_ema_trailing() -> str:
    """Diagram 5: 70% Fixed 1.8R TP + 30% DTFX 21 EMA Body-Closure Trailing Stop + 21:00 Flatten."""
    d = Canvas(
        "sop05",
        "图 5 · 70% 固定 1.8R 落袋 + 30% DTFX 21 EMA 实体阶梯追踪止损全过程",
        "模块 6 · 出场闭环",
        width=960,
        height=475,
        grid=True,
    )

    # Subtle horizontal reference levels
    entry_y = 352
    sl0_y = 398  # 1R = 46px
    tp1_y = 269  # 1.8R = 82.8px above entry

    d.line(42, sl0_y, 260, sl0_y, color="bear", width=1.6, dashed="4 3")
    d.text(46, sl0_y + 15, "初始止损 SL0（-1R = -0.5%）", size=10.5, weight=700, color="bear")

    d.line(42, entry_y, 440, entry_y, color="ink", width=1.3, dashed="3 3")
    d.text(440, entry_y + 15, "入场价 / 推保本位 BE（0R）", size=10.5, weight=600, color="soft", anchor="end")

    d.line(42, tp1_y, 926, tp1_y, color="bull", width=1.4, dashed="5 3")
    d.text(922, tp1_y - 7, "1.8R 主仓止盈线（70% 落袋 +0.63% → 一单过 Maven 0.5% 盈利日）", size=10.5, weight=700, color="bull", anchor="end")

    # 21 EMA smooth curve across entire chart
    d.path(
        "M 64 388 C 150 374, 224 334, 306 284 C 378 242, 434 248, 502 224 C 580 198, 652 162, 734 134 C 796 112, 852 126, 916 176",
        color="accent",
        width=2.3,
        dashed="6 3",
    )
    d.text(906, 198, "21 EMA (Close)", size=11, weight=700, color="accent", anchor="end")

    # Price trajectory
    # Entry -> Rally past 1.8R (TP1!) -> Shallow dip NOT closing below EMA (do not move SL)
    # -> Dip with BODY CLOSE below EMA -> Reclaim & break prior high -> Move Trail SL #1!
    # -> Wave 3-4 acceleration -> Bar-by-bar bullish low trail (SL #2, SL #3) -> Stopped at top!
    pts = [
        (76, 376),
        (114, 352),  # Entry
        (166, 294),
        (214, 269),  # Hits 1.8R TP1!
        (256, 232),  # Prior high 1
        (294, 266),  # Shallow dip above EMA (NO move!)
        (344, 212),  # New high 2
        (408, 262),  # Body close BELOW 21 EMA!
        (488, 178),  # Reclaim + Body close above prior high 2 -> Trail SL #1!
        (548, 196),
        (618, 146),  # Wave 3 push
        (666, 156),
        (728, 108),  # Wave 4 push (bar-by-bar trail)
        (772, 92),   # Peak
        (820, 148),  # Reversal hits Trail SL #3!
    ]
    d.polyline(pts, color="bull", width=2.4)

    # Entry marker
    d.dot(114, 352, r=5, color="ink")
    d.pill(114, 326, "入场 100%", kind="accent", center=True, size=10)

    # TP1 marker (pill cleanly to left of rising wave with leader line)
    d.dot(214, 269, r=5.5, color="bull")
    d.pill(144, 212, "70% 止盈 + 30% 推 BE", kind="bull", center=True, size=10.5)
    d.line(174, 224, 209, 263, color="bull", width=1.3, dashed="3 2")

    # Shallow pullback callout (positioned cleanly below EMA curve)
    d.dot(294, 266, r=4, color="muted")
    d.line(294, 272, 306, 304, color="muted", width=1.1, dashed="2 2")
    d.text(312, 318, "未实体收破 EMA", size=9.8, weight=600, color="muted", anchor="middle")
    d.text(312, 332, "严禁提前上移止损", size=9.8, color="muted", anchor="middle")

    # Body close below EMA candle at x=408
    d.candle(408, 240, 268, 244, 262, w=11, bull=False)
    d.dot(408, 268, r=4.5, color="gold")
    d.text(408, 292, "① 实体收盘跌破 21 EMA", size=10, weight=700, color="gold", anchor="middle")

    # Reclaim & break prior high line (y=212)
    d.line(344, 212, 514, 212, color="blue", width=1.2, dashed="3 3")
    d.dot(472, 200, r=4.5, color="blue")
    d.text(486, 158, "② 重回 EMA 上方并破前高", size=10.5, weight=700, color="blue", anchor="middle")

    # Trail SL #1 step line under x=408 low (y=272)
    d.line(408, 274, 650, 274, color="gold", width=2.0)
    d.pill(564, 292, "Trail SL #1（阶梯锁利）", kind="gold", center=True, size=10)

    # Wave 3-4 bar-by-bar bullish candles & tight trailing stop
    d.candle(688, 128, 158, 154, 132, w=10, bull=True)
    d.candle(712, 110, 140, 136, 114, w=10, bull=True)
    d.candle(736, 94, 122, 118, 98, w=10, bull=True)
    d.candle(764, 86, 114, 110, 92, w=10, bull=True)
    # Trailing SL steps #2 & #3 under bullish bars
    d.line(680, 160, 742, 160, color="accent", width=1.8)
    d.line(730, 124, 836, 124, color="bear", width=2.2)
    d.pill(718, 72, "第 3–4 波段：切逐根阳线低点收网", kind="accent", center=True, size=10.5)

    # Exit hit marker
    d.dot(804, 124, r=5.5, color="bear")
    d.pill(854, 108, "30% 追踪止盈离场", kind="bull", center=True, size=10.5)

    # Bottom summary strip
    d.panel(24, 418, 912, 42, "", kind="neutral")
    d.text(40, 444, "数学与合规闭环：即便 30% 底仓在 BE 离场，总收益仍为 +1.26R (+0.63%)；若 30% 跑出 3.5R–5R，总单跃升至 +2.3R~+2.8R · 21:00 前未触发则手动全平。", size=11.3, weight=600, color="ink")

    return d.render()


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    diagrams = {
        "sop-01-architecture-and-sessions.svg": draw_01_architecture_and_sessions(),
        "sop-02-pac-zone-mitigation.svg": draw_02_pac_zone_mitigation(),
        "sop-03-exhaustion-and-filters.svg": draw_03_exhaustion_and_filters(),
        "sop-04-2m-interface-contract.svg": draw_04_2m_interface_contract(),
        "sop-05-exit-ema-trailing.svg": draw_05_exit_ema_trailing(),
    }
    for filename, svg in diagrams.items():
        path = OUT_DIR / filename
        path.write_text(svg, encoding="utf-8")
        print(f"Generated {path}")


if __name__ == "__main__":
    main()
