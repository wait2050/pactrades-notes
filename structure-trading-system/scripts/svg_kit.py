#!/usr/bin/env python3
"""
金融专著矢量蓝图 SVG 绘制基础库
- 自适应深浅色（CSS 变量 + 浅色矿物纸面回退值，确保独立打开与网页内联皆清晰）
- 每张图独立 marker ID 前缀，避免合订本内联 ID 冲突
- 自动估算中英文混合宽度，防止标签与徽章文字溢出或重叠
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "diagrams"

COLORS = {
    "bg": "var(--svg-bg, #FFFFFF)",
    "panel": "var(--svg-panel, #F6F8FB)",
    "grid": "var(--svg-grid, #E4EBF2)",
    "border": "var(--svg-border, #CBD6E2)",
    "ink": "var(--svg-ink, #121A24)",
    "soft": "var(--svg-soft, #475569)",
    "muted": "var(--svg-muted, #6E7F91)",
    "accent": "var(--svg-accent, #1E4E79)",
    "accent_fill": "var(--svg-accent-fill, rgba(30,78,121,0.11))",
    "bull": "var(--svg-bull, #1C7C63)",
    "bull_fill": "var(--svg-bull-fill, rgba(28,124,99,0.14))",
    "bear": "var(--svg-bear, #B8423E)",
    "bear_fill": "var(--svg-bear-fill, rgba(184,66,62,0.13))",
    "gold": "var(--svg-gold, #A66E1F)",
    "gold_fill": "var(--svg-gold-fill, rgba(166,110,31,0.14))",
    "neutral_fill": "var(--svg-neutral-fill, rgba(100,116,139,0.10))",
}

FONT_SANS = "'PingFang SC','Hiragino Sans GB','Noto Sans SC',-apple-system,BlinkMacSystemFont,sans-serif"
FONT_MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"


def est_text_width(text: str, font_size: float = 12.0) -> float:
    w = 0.0
    for ch in text:
        if ord(ch) > 127:
            w += font_size * 1.02
        elif ch in "ilI1.,|:;!' ":
            w += font_size * 0.38
        elif ch.isupper() or ch in "mwMW":
            w += font_size * 0.72
        else:
            w += font_size * 0.58
    return w


class Diagram:
    def __init__(self, uid: str, title: str, badge: str, width: int = 960, height: int = 440, grid: bool = True):
        self.uid = uid
        self.title = title
        self.badge = badge
        self.w = width
        self.h = height
        self.els: list[str] = []
        self._init_chrome(grid=grid)

    def _init_chrome(self, grid: bool) -> None:
        self.els.append(f'<rect x="0" y="0" width="{self.w}" height="{self.h}" rx="10" fill="{COLORS["bg"]}"/>')
        if grid:
            # Quiet architectural drafting grid below header
            for x in range(48, self.w - 20, 48):
                self.els.append(
                    f'<line x1="{x}" y1="54" x2="{x}" y2="{self.h - 14}" stroke="{COLORS["grid"]}" stroke-width="1"/>'
                )
            for y in range(74, self.h - 14, 44):
                self.els.append(
                    f'<line x1="18" y1="{y}" x2="{self.w - 18}" y2="{y}" stroke="{COLORS["grid"]}" stroke-width="1"/>'
                )
        # Header divider & title
        self.els.append(
            f'<text x="24" y="33" fill="{COLORS["ink"]}" font-size="15.5" font-weight="700" font-family="{FONT_SANS}">'
            f'{html.escape(self.title)}</text>'
        )
        bw = max(92, int(est_text_width(self.badge, 11.5) + 22))
        bx = self.w - 24 - bw
        self.els.append(
            f'<rect x="{bx}" y="15" width="{bw}" height="24" rx="6" fill="{COLORS["accent_fill"]}" stroke="{COLORS["border"]}" stroke-width="1"/>'
        )
        self.els.append(
            f'<text x="{bx + bw/2:.1f}" y="31" text-anchor="middle" fill="{COLORS["accent"]}" font-size="11.5" font-weight="600" font-family="{FONT_SANS}">'
            f'{html.escape(self.badge)}</text>'
        )
        self.els.append(f'<line x1="20" y1="50" x2="{self.w - 20}" y2="50" stroke="{COLORS["border"]}" stroke-width="1"/>')

    def raw(self, snippet: str) -> None:
        self.els.append(snippet)

    def panel(self, x: float, y: float, w: float, h: float, title: str = "", kind: str = "neutral", dashed: bool = False) -> None:
        stroke_map = {
            "neutral": COLORS["border"],
            "accent": COLORS["accent"],
            "bull": COLORS["bull"],
            "bear": COLORS["bear"],
            "gold": COLORS["gold"],
        }
        fill_map = {
            "neutral": COLORS["panel"],
            "accent": COLORS["accent_fill"],
            "bull": COLORS["bull_fill"],
            "bear": COLORS["bear_fill"],
            "gold": COLORS["gold_fill"],
        }
        st = stroke_map.get(kind, COLORS["border"])
        fl = COLORS["panel"] if kind == "neutral" else fill_map.get(kind, COLORS["panel"])
        da = ' stroke-dasharray="5 4"' if dashed else ""
        self.els.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fl}" fill-opacity="{0.45 if kind != "neutral" else 0.72}" stroke="{st}" stroke-width="1.2"{da}/>'
        )
        if title:
            tc = COLORS["ink"] if kind == "neutral" else st
            self.els.append(
                f'<text x="{x + 14}" y="{y + 24}" fill="{tc}" font-size="13" font-weight="700" font-family="{FONT_SANS}">{html.escape(title)}</text>'
            )

    def box(self, x: float, y: float, w: float, h: float, kind: str = "neutral", rx: int = 7, stroke_w: float = 1.2, dashed: bool = False) -> None:
        stroke_map = {
            "neutral": COLORS["border"],
            "accent": COLORS["accent"],
            "bull": COLORS["bull"],
            "bear": COLORS["bear"],
            "gold": COLORS["gold"],
        }
        fill_map = {
            "neutral": COLORS["panel"],
            "accent": COLORS["accent_fill"],
            "bull": COLORS["bull_fill"],
            "bear": COLORS["bear_fill"],
            "gold": COLORS["gold_fill"],
        }
        da = ' stroke-dasharray="4 3"' if dashed else ""
        self.els.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill_map[kind]}" stroke="{stroke_map[kind]}" stroke-width="{stroke_w}"{da}/>'
        )

    def zone(self, x: float, y: float, w: float, h: float, kind: str = "bull", label: str = "", align: str = "right", dashed: bool = False) -> None:
        c = COLORS[kind]
        cf = COLORS[f"{kind}_fill"]
        da = ' stroke-dasharray="4 3"' if dashed else ""
        self.els.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{cf}" stroke="{c}" stroke-width="1.1"{da}/>'
        )
        self.els.append(f'<rect x="{x}" y="{y}" width="3.5" height="{h}" rx="1.5" fill="{c}"/>')
        if label:
            if align == "right":
                lx = x + w - 8
                anc = "end"
            elif align == "center":
                lx = x + w / 2
                anc = "middle"
            else:
                lx = x + 10
                anc = "start"
            self.els.append(
                f'<text x="{lx:.1f}" y="{y + h/2 + 4:.1f}" text-anchor="{anc}" fill="{c}" font-size="11.5" font-weight="700" font-family="{FONT_SANS}">{html.escape(label)}</text>'
            )

    def pill(self, cx: float, cy: float, text: str, kind: str = "accent", font_size: float = 11.0, min_w: float = 0) -> None:
        c = COLORS[kind] if kind in COLORS else COLORS["accent"]
        cf = COLORS.get(f"{kind}_fill", COLORS["neutral_fill"])
        pw = max(min_w, est_text_width(text, font_size) + 18)
        ph = font_size + 11
        self.els.append(
            f'<rect x="{cx - pw/2:.1f}" y="{cy - ph/2:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="5" fill="{COLORS["bg"]}" stroke="{c}" stroke-width="1.1"/>'
        )
        self.els.append(
            f'<rect x="{cx - pw/2:.1f}" y="{cy - ph/2:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="5" fill="{cf}"/>'
        )
        self.els.append(
            f'<text x="{cx:.1f}" y="{cy + font_size*0.35:.1f}" text-anchor="middle" fill="{c}" font-size="{font_size}" font-weight="700" font-family="{FONT_SANS}">{html.escape(text)}</text>'
        )

    def text(
        self,
        x: float,
        y: float,
        txt: str,
        size: float = 12.0,
        kind: str = "ink",
        weight: int = 500,
        anchor: str = "start",
        mono: bool = False,
    ) -> None:
        col = COLORS.get(kind, COLORS["ink"])
        ff = FONT_MONO if mono else FONT_SANS
        self.els.append(
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{col}" font-size="{size}" font-weight="{weight}" font-family="{ff}">{html.escape(txt)}</text>'
        )

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        kind: str = "muted",
        width: float = 1.5,
        dashed: str = "",
        arrow: str = "",
    ) -> None:
        col = COLORS.get(kind, COLORS["muted"])
        da = f' stroke-dasharray="{dashed}"' if dashed else ""
        mk = f' marker-end="url(#{self.uid}-arr-{arrow})"' if arrow else ""
        self.els.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{width}" stroke-linecap="round"{da}{mk}/>'
        )

    def level(self, x1: float, x2: float, y: float, label: str = "", kind: str = "muted", dashed: str = "5 4", label_side: str = "right", dy: float = -5) -> None:
        self.line(x1, y, x2, y, kind=kind, width=1.2, dashed=dashed)
        if label:
            if label_side == "right":
                self.text(x2 - 2, y + dy, label, size=11, kind=kind, weight=700, anchor="end")
            elif label_side == "outside_right":
                self.text(x2 + 6, y + 4, label, size=11, kind=kind, weight=700, anchor="start")
            elif label_side == "left":
                self.text(x1 + 2, y + dy, label, size=11, kind=kind, weight=700, anchor="start")
            else:
                self.text((x1 + x2) / 2, y + dy, label, size=11, kind=kind, weight=700, anchor="middle")

    def polyline(
        self,
        pts: list[tuple[float, float]],
        kind: str = "ink",
        width: float = 2.4,
        dashed: str = "",
        arrow: str = "",
    ) -> None:
        col = COLORS.get(kind, COLORS["ink"])
        pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        da = f' stroke-dasharray="{dashed}"' if dashed else ""
        mk = f' marker-end="url(#{self.uid}-arr-{arrow})"' if arrow else ""
        self.els.append(
            f'<polyline points="{pstr}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{da}{mk}/>'
        )

    def path(
        self,
        d: str,
        kind: str = "ink",
        width: float = 2.4,
        dashed: str = "",
        arrow: str = "",
        fill: str = "none",
    ) -> None:
        col = COLORS.get(kind, COLORS["ink"])
        da = f' stroke-dasharray="{dashed}"' if dashed else ""
        mk = f' marker-end="url(#{self.uid}-arr-{arrow})"' if arrow else ""
        self.els.append(
            f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{da}{mk}/>'
        )

    def dot(self, cx: float, cy: float, r: float = 4.2, kind: str = "accent", hollow: bool = False) -> None:
        col = COLORS.get(kind, COLORS["accent"])
        fl = COLORS["bg"] if hollow else col
        self.els.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fl}" stroke="{col}" stroke-width="2"/>'
        )

    def candle(self, cx: float, o: float, h: float, l: float, c: float, w: float = 11.0, muted: bool = False) -> None:
        """SVG 坐标系中 y 越小价格越高：h <= min(o,c) <= max(o,c) <= l"""
        is_bull = c <= o
        col = COLORS["muted"] if muted else (COLORS["bull"] if is_bull else COLORS["bear"])
        top = min(o, c)
        bot = max(o, c)
        bh = max(2.2, bot - top)
        self.els.append(
            f'<line x1="{cx:.1f}" y1="{h:.1f}" x2="{cx:.1f}" y2="{l:.1f}" stroke="{col}" stroke-width="1.6" stroke-linecap="round"/>'
        )
        self.els.append(
            f'<rect x="{cx - w/2:.1f}" y="{top:.1f}" width="{w:.1f}" height="{bh:.1f}" rx="1.6" fill="{col}" fill-opacity="{0.88 if not muted else 0.45}" stroke="{col}" stroke-width="1"/>'
        )

    def render(self) -> str:
        markers = []
        for k in ("ink", "soft", "muted", "accent", "bull", "bear", "gold"):
            markers.append(
                f'<marker id="{self.uid}-arr-{k}" viewBox="0 0 10 10" refX="8.2" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
                f'<path d="M1 1.5L9 5L1 8.5z" fill="{COLORS[k]}"/></marker>'
            )
        defs = f'<defs>{"".join(markers)}</defs>'
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{html.escape(self.title)}">\n'
            f'{defs}\n'
            + "\n".join(self.els)
            + "\n</svg>\n"
        )

    def save(self, filename: str) -> Path:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        out = OUT_DIR / filename
        out.write_text(self.render(), encoding="utf-8")
        return out
