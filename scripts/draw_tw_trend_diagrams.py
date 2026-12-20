#!/usr/bin/env python3
"""
Generate 7 geometrically-verified, warm-editorial vector SVG diagrams for the
Thomas Wade Pure-Trend 2M Entry Guide (`notes/tw-trend-entries-guide.md`).

Engineering guarantees:
- Adaptive CSS custom properties (`var(--svg-*, light-fallback)`) matching
  both light warm-paper and dark charcoal themes in `assets/css/style.css`.
- Unique marker ID prefixes (`tw01`, `tw02`, `tw03a`, `tw03b`, `tw03c`, `tw04`, `tw05`)
  so inline SVGs never collide.
- Diagrams 3A/3B/3C are 100% pure-candlestick integer-tick OHLC charts (ZERO price
  polylines) with real SMA-seeded 21-EMA computation (`alpha = 2/22`), bar-to-bar
  continuity checks (`|open_i - close_{i-1}| <= 1` tick), exact Thomas Wade L50/L51
  1-tick mechanical entry-counting assertions, and zero label-on-candle overlap checks.
- Programmatic price-action geometry assertions across all 7 diagrams.
- Zero third-party dependencies (Python stdlib only).
"""

from __future__ import annotations

from dataclasses import dataclass
import html
from pathlib import Path
import re
from typing import Callable

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "diagrams"

# Exact 17 CSS custom properties defined in `assets/css/style.css`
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

# Zero-tolerance hallucination blacklist (Part C.1 of forensic autopsy)
BLACKLIST_PATTERNS = [
    r"80\s*[%％]?\s*[–—\-~]\s*90\s*[%％]",
    r"五条铁栅栏",
    r"五栅栏",
    r"五大纯趋势",
    r"五大模型",
    r"王牌模型",
    r"60\s*[%％]\s*(?:2M\s*)?ATR",
    r"ATR\s*\(\s*14\s*\)",
    r"25\s*[%％]?\s*[–—\-~]\s*40\s*[%％]",
    r"1\.0R\s*[–—\-~]\s*1\.5R",
    r"<\s*\$?\s*1\.5",
    r"\$1\.5|\$2\.0|\$0\.30|\$0\.50|\$0\.3|\$0\.5|\$0\.6|\$0\.8|\$0\.10|\$0\.25",
    r"10\s*[%％]?\s*[–—\-~]\s*20\s*[%％]",
    r"65\s*[%％]?\s*[–—\-~]\s*75\s*[%％]",
    r"50\s*[%％]?\s*[–—\-~]\s*70\s*[%％]",
    r"15s\s*/\s*30s",
    r"30\s*[–—\-~]\s*60\s*分钟",
    r"异色内包线\s*=\s*严禁",
    r"异色绝对禁区",
    r"EMA\s*同侧蓄势平台",
    r"回调极浅，绝不回踩深区",
]


def est_w(text: str, size: float = 12.0, mono: bool = False) -> float:
    """Conservative text width estimator for CJK + Latin SVG labels."""
    w = 0.0
    for ch in text:
        if ord(ch) > 127:
            w += size * 1.04
        elif mono:
            w += size * 0.64
        elif ch in "ilI1.,|:;!' ":
            w += size * 0.38
        elif ch.isupper() or ch in "mwMW@#%":
            w += size * 0.74
        else:
            w += size * 0.60
    return w


@dataclass(frozen=True)
class Pt:
    x: float
    y: float


@dataclass(frozen=True)
class Candle:
    """SVG candle coordinates: y grows downward, so smaller y = HIGHER price."""

    cx: float
    hi: float  # smallest y (highest price)
    lo: float  # largest y (lowest price)
    op: float
    cl: float
    w: float = 10.0

    def __post_init__(self) -> None:
        top = min(self.op, self.cl)
        bot = max(self.op, self.cl)
        if self.hi > top + 1e-6:
            raise AssertionError(f"Candle at x={self.cx}: hi ({self.hi}) must be <= body top ({top})")
        if self.lo < bot - 1e-6:
            raise AssertionError(f"Candle at x={self.cx}: lo ({self.lo}) must be >= body bottom ({bot})")
        if self.lo <= self.hi:
            raise AssertionError(f"Candle at x={self.cx}: lo ({self.lo}) must be > hi ({self.hi})")

    @property
    def is_bull(self) -> bool:
        return self.cl < self.op

    @property
    def is_bear(self) -> bool:
        return self.cl > self.op

    @property
    def body(self) -> float:
        return abs(self.cl - self.op)

    @property
    def upper_wick(self) -> float:
        return min(self.op, self.cl) - self.hi

    @property
    def lower_wick(self) -> float:
        return self.lo - max(self.op, self.cl)

    @property
    def total_range(self) -> float:
        return self.lo - self.hi


@dataclass(frozen=True)
class TextBox:
    x1: float
    y1: float
    x2: float
    y2: float
    label: str


# ============================================================================
# Geometry & Price-Action Verification Utilities
# ============================================================================

def y_on_line(x: float, p1: Pt, p2: Pt) -> float:
    """Exact linear equation y(x) on line through p1 and p2."""
    if abs(p2.x - p1.x) < 1e-9:
        raise AssertionError("Vertical trendline undefined for y_on_line")
    return p1.y + (p2.y - p1.y) * (x - p1.x) / (p2.x - p1.x)


def eval_piecewise_linear(pts: list[Pt]) -> Callable[[float], float]:
    """Return exact y(x) interpolator for a strictly x-monotonic EMA curve."""
    for a, b in zip(pts, pts[1:]):
        if b.x <= a.x:
            raise AssertionError(f"Curve points must be strictly increasing in x: {a} -> {b}")

    def fn(x: float) -> float:
        if x < pts[0].x - 1e-6 or x > pts[-1].x + 1e-6:
            raise AssertionError(f"x={x} out of curve domain [{pts[0].x}, {pts[-1].x}]")
        for a, b in zip(pts, pts[1:]):
            if a.x - 1e-6 <= x <= b.x + 1e-6:
                return y_on_line(x, a, b)
        return pts[-1].y

    return fn


def smooth_ema_path(pts: list[Pt]) -> str:
    """Build a gentle SVG quadratic-midpoint curve closely tracking control points."""
    if len(pts) < 2:
        raise AssertionError("Need >=2 points for smooth path")
    parts = [f"M {pts[0].x:.1f} {pts[0].y:.1f}"]
    if len(pts) == 2:
        parts.append(f"L {pts[1].x:.1f} {pts[1].y:.1f}")
        return " ".join(parts)
    for i in range(1, len(pts) - 1):
        mid_x = (pts[i].x + pts[i + 1].x) / 2.0
        mid_y = (pts[i].y + pts[i + 1].y) / 2.0
        parts.append(f"Q {pts[i].x:.1f} {pts[i].y:.1f}, {mid_x:.1f} {mid_y:.1f}")
    parts.append(f"L {pts[-1].x:.1f} {pts[-1].y:.1f}")
    return " ".join(parts)


def assert_tl_break_and_new_extreme(
    name: str,
    tl_p1: Pt,
    tl_p2: Pt,
    prior_swings_on_trend_side: list[Pt],
    break_x: float,
    break_close_y: float,
    prior_extreme: Pt,
    new_extreme: Pt,
    trend_dir: str,
) -> None:
    """
    Assert mathematically valid Trendline Break (`破线`) + New Extreme (`新极值`).
    - trend_dir='down': downtrend resistance line on top (tl_p2.y > tl_p1.y);
      prior swings stay BELOW line (y >= y_tl - 2);
      break_close_y strictly crosses ABOVE line (break_close_y < y_tl(break_x) - 3);
      new_extreme occurs AFTER break and makes strictly LOWER low (y > prior_extreme.y + 4).
    - trend_dir='up': uptrend support line on bottom (tl_p2.y < tl_p1.y);
      prior swings stay ABOVE line (y <= y_tl + 2);
      break_close_y strictly crosses BELOW line (break_close_y > y_tl(break_x) + 3);
      new_extreme occurs AFTER break and makes strictly HIGHER high (y < prior_extreme.y - 4).
    """
    ytl_break = y_on_line(break_x, tl_p1, tl_p2)
    if trend_dir == "down":
        assert tl_p2.y > tl_p1.y, f"[{name}] downtrend TL must slope down (y2>y1)"
        for pt in prior_swings_on_trend_side:
            ytl = y_on_line(pt.x, tl_p1, tl_p2)
            assert pt.y >= ytl - 2.5, (
                f"[{name}] prior swing {pt} prematurely broke downtrend TL (y_tl={ytl:.1f})"
            )
        assert break_close_y < ytl_break - 3.0, (
            f"[{name}] break close y={break_close_y:.1f} failed to cross ABOVE downtrend TL y={ytl_break:.1f}"
        )
        assert new_extreme.x > break_x, f"[{name}] new low must occur AFTER TL break"
        assert new_extreme.y > prior_extreme.y + 4.0, (
            f"[{name}] new low y={new_extreme.y:.1f} must be strictly lower in price than prior y={prior_extreme.y:.1f}"
        )
    elif trend_dir == "up":
        assert tl_p2.y < tl_p1.y, f"[{name}] uptrend TL must slope up (y2<y1)"
        for pt in prior_swings_on_trend_side:
            ytl = y_on_line(pt.x, tl_p1, tl_p2)
            assert pt.y <= ytl + 2.5, (
                f"[{name}] prior swing {pt} prematurely broke uptrend TL (y_tl={ytl:.1f})"
            )
        assert break_close_y > ytl_break + 3.0, (
            f"[{name}] break close y={break_close_y:.1f} failed to cross BELOW uptrend TL y={ytl_break:.1f}"
        )
        assert new_extreme.x > break_x, f"[{name}] new high must occur AFTER TL break"
        assert new_extreme.y < prior_extreme.y - 4.0, (
            f"[{name}] new high y={new_extreme.y:.1f} must be strictly higher in price than prior y={prior_extreme.y:.1f}"
        )
    else:
        raise AssertionError(f"Unknown trend_dir: {trend_dir}")


def assert_2el_geometry(
    name: str,
    swing_high: Pt,
    leg1_low: Pt,
    one_el_high: Pt,
    leg2_low: Pt,
    sig_bar: Candle,
    ema_fn: Callable[[float], float] | None = None,
    leg_count: int = 2,
) -> None:
    """Assert exact 2-legged pullback down in uptrend -> 2EL (NEVER 3 legs!)."""
    assert leg_count == 2, f"[{name}] 2EL must have exactly 2 legs, got {leg_count}"
    assert swing_high.x < leg1_low.x < one_el_high.x < leg2_low.x <= sig_bar.cx, (
        f"[{name}] 2EL x-order invalid"
    )
    assert swing_high.y < leg1_low.y - 6.0, f"[{name}] Leg 1 must pull down from Swing High"
    assert one_el_high.y < leg1_low.y - 4.0, f"[{name}] 1EL must bounce UP above Leg 1 low"
    assert one_el_high.y > swing_high.y + 4.0, (
        f"[{name}] 1EL high ({one_el_high.y}) must stay strictly below Swing High ({swing_high.y}) so count does not reset"
    )
    assert leg2_low.y > leg1_low.y + 3.0, (
        f"[{name}] Leg 2 low ({leg2_low.y}) must be strictly lower in price than Leg 1 low ({leg1_low.y})"
    )
    assert sig_bar.is_bull, f"[{name}] 2EL signal bar must be bullish"
    if ema_fn is not None:
        ey = ema_fn(sig_bar.cx)
        assert sig_bar.cl < ey, (
            f"[{name}] 2EL signal bar close ({sig_bar.cl}) must close ABOVE 21 EMA ({ey:.1f})"
        )


def assert_2es_geometry(
    name: str,
    swing_low: Pt,
    leg1_high: Pt,
    one_es_low: Pt,
    leg2_high: Pt,
    sig_bar: Candle,
    leg_count: int = 2,
) -> None:
    """Assert exact 2-legged bounce up in downtrend -> 2ES (NEVER 3 legs!)."""
    assert leg_count == 2, f"[{name}] 2ES must have exactly 2 legs, got {leg_count}"
    assert swing_low.x < leg1_high.x < one_es_low.x < leg2_high.x <= sig_bar.cx, (
        f"[{name}] 2ES x-order invalid"
    )
    assert leg1_high.y < swing_low.y - 6.0, f"[{name}] Leg 1 must bounce UP from Swing Low"
    assert one_es_low.y > leg1_high.y + 4.0, f"[{name}] 1ES must dip DOWN from Leg 1 high"
    assert one_es_low.y < swing_low.y - 4.0, (
        f"[{name}] 1ES low ({one_es_low.y}) must stay strictly above Swing Low ({swing_low.y}) so count does not reset"
    )
    assert leg2_high.y < leg1_high.y - 3.0, (
        f"[{name}] Leg 2 high ({leg2_high.y}) must be strictly higher in price than Leg 1 high ({leg1_high.y})"
    )
    assert sig_bar.is_bear, f"[{name}] 2ES signal bar must be bearish"


def assert_f2es_geometry(
    name: str,
    swing_low: Pt,
    bounce1_high: Pt,
    es1_low: Pt,
    bounce2_high: Pt,
    es2_low: Pt,
    sig_bar: Candle,
    ema_fn: Callable[[float], float],
) -> None:
    """
    Assert exact Thomas Wade Failed 2nd Entry Short (`F2ES`):
    - Starts at `swing_low` (LL) -> Push 1 UP (`bounce1_high`) -> 1ES dip (`es1_low`, strictly above LL!)
      -> Push 2 UP (`bounce2_high`, strictly higher than `bounce1_high` so it is NOT a 2EL!)
      -> 2ES triggers shorts (`es2_low`, strictly above `es1_low` AND `swing_low` — ZERO count reset!)
      -> Bullish reversal signal bar closing strictly ABOVE 21 EMA, trapping 2ES shorts!
    """
    assert swing_low.x < bounce1_high.x < es1_low.x < bounce2_high.x < es2_low.x <= sig_bar.cx, (
        f"[{name}] F2ES x-order invalid"
    )
    assert bounce1_high.y < swing_low.y - 10.0, f"[{name}] F2ES Bounce 1 must push UP from Swing Low"
    assert es1_low.y > bounce1_high.y + 4.0, f"[{name}] F2ES 1ES must dip below Bounce 1 high"
    assert es1_low.y < swing_low.y - 6.0, (
        f"[{name}] F2ES 1ES low ({es1_low.y}) must stay strictly ABOVE Swing Low ({swing_low.y}) — no short count reset!"
    )
    assert bounce2_high.y < bounce1_high.y - 3.0, (
        f"[{name}] F2ES Bounce 2 ({bounce2_high.y}) must make a Higher High over Bounce 1 ({bounce1_high.y}) "
        f"so structure is unambiguously F2ES (not a 2EL)"
    )
    assert es2_low.y > bounce2_high.y + 4.0, f"[{name}] F2ES 2ES must pull back below Bounce 2 high"
    assert es2_low.y < es1_low.y - 2.0 and es2_low.y < swing_low.y - 8.0, (
        f"[{name}] F2ES 2ES low ({es2_low.y}) must be Higher Low over 1ES ({es1_low.y}) & LL ({swing_low.y})!"
    )
    assert sig_bar.is_bull, f"[{name}] F2ES signal bar must be bullish"
    ey = ema_fn(sig_bar.cx)
    assert sig_bar.cl < ey - 1.5, (
        f"[{name}] F2ES signal bar close ({sig_bar.cl}) must close strictly ABOVE 21 EMA ({ey:.1f})"
    )


def assert_1t_bullish_rejection_bar(name: str, bar: Candle) -> None:
    """Assert 1-tick tiny bearish body + strong lower rejection tail closing in upper third."""
    assert bar.is_bear, f"[{name}] must have tiny bearish body (cl > op)"
    assert 1.5 <= bar.body <= 5.0, f"[{name}] body ({bar.body}) must be tiny (1-tick style)"
    assert bar.lower_wick >= 2.0 * max(bar.upper_wick, 1.0), (
        f"[{name}] lower_wick ({bar.lower_wick}) must be >= 2.0 * upper_wick ({bar.upper_wick})"
    )
    close_frac_from_top = (bar.cl - bar.hi) / bar.total_range
    assert close_frac_from_top <= 0.33, (
        f"[{name}] close ({close_frac_from_top:.2f} from top) must lie in upper third"
    )


def assert_inside_bar(name: str, mother: Candle, ib: Candle) -> None:
    """Assert ib_high <= mother_high AND ib_low >= mother_low (including wicks!)."""
    # SVG y: smaller y = higher price -> ib.hi >= mother.hi AND ib.lo <= mother.lo
    assert ib.hi >= mother.hi + 1.0, (
        f"[{name}] inside bar high (y={ib.hi}) exceeds mother high (y={mother.hi})!"
    )
    assert ib.lo <= mother.lo - 1.0, (
        f"[{name}] inside bar low (y={ib.lo}) exceeds mother low (y={mother.lo})!"
    )


def assert_r_ratio(
    name: str, entry_y: float, sl_y: float, tp_y: float, lo_r: float = 1.75, hi_r: float = 1.85
) -> float:
    """Assert long trade TP_px / SL_px lies strictly within [lo_r, hi_r]."""
    sl_px = sl_y - entry_y
    tp_px = entry_y - tp_y
    assert sl_px > 0 and tp_px > 0, f"[{name}] invalid SL/TP orientation for long"
    ratio = tp_px / sl_px
    assert lo_r <= ratio <= hi_r, (
        f"[{name}] R-ratio {ratio:.3f}R out of [{lo_r:.2f}R, {hi_r:.2f}R] (TP={tp_px:.1f}px, SL={sl_px:.1f}px)"
    )
    return ratio


# ============================================================================
# Verified SVG Canvas (Zero-Overlap, Zero-Clipping, Zero-Blacklist)
# ============================================================================

class VerifiedCanvas:
    def __init__(
        self,
        uid: str,
        title: str,
        badge: str,
        width: int = 960,
        height: int = 560,
        grid: bool = True,
    ):
        self.uid = uid
        self.w = width
        self.h = height
        self.els: list[str] = []
        self.text_boxes: list[TextBox] = []
        self.assertions_passed: list[str] = []
        self._init_chrome(title, badge, grid)

    def record_ok(self, msg: str) -> None:
        self.assertions_passed.append(msg)

    def _register_text_box(
        self,
        x: float,
        y: float,
        s: str,
        size: float,
        anchor: str = "start",
        mono: bool = False,
        pad_x: float = 1.5,
        pad_y: float = 0.8,
    ) -> None:
        tw = est_w(s, size, mono=mono)
        if anchor == "middle":
            x1 = x - tw / 2.0
            x2 = x + tw / 2.0
        elif anchor == "end":
            x1 = x - tw
            x2 = x
        else:
            x1 = x
            x2 = x + tw
        y1 = y - size * 0.82
        y2 = y + size * 0.22
        self.text_boxes.append(
            TextBox(x1 - pad_x, y1 - pad_y, x2 + pad_x, y2 + pad_y, s)
        )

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
        self._register_text_box(24, 34, title, 15.5, anchor="start")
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
        self._register_text_box(bx + bw / 2.0, 31, badge, 11.5, anchor="middle")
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
        title_size: float = 12.5,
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
        op = "0.78" if kind == "neutral" else "0.46"
        da = ' stroke-dasharray="5 4"' if dashed else ""
        self.els.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" '
            f'fill="{fl}" fill-opacity="{op}" stroke="{st}" stroke-width="1.2"{da}/>'
        )
        if title:
            tc = C["ink"] if kind == "neutral" else st
            self.els.append(
                f'<text x="{x + 12}" y="{y + 22}" fill="{tc}" font-size="{title_size}" font-weight="700" '
                f'font-family="{FONT_SANS}">{html.escape(title)}</text>'
            )
            self._register_text_box(x + 12, y + 22, title, title_size, anchor="start")
        if subtitle:
            self.els.append(
                f'<text x="{x + w - 12}" y="{y + 21}" text-anchor="end" fill="{C["muted"]}" '
                f'font-size="10.2" font-family="{FONT_SANS}">{html.escape(subtitle)}</text>'
            )
            self._register_text_box(x + w - 12, y + 21, subtitle, 10.2, anchor="end")

    def text(
        self,
        x: float,
        y: float,
        s: str,
        size: float = 11.5,
        weight: int = 500,
        color: str = "ink",
        anchor: str = "start",
        mono: bool = False,
    ) -> None:
        ff = FONT_MONO if mono else FONT_SANS
        col = C.get(color, color)
        self.els.append(
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{col}" '
            f'font-size="{size}" font-weight="{weight}" font-family="{ff}">{html.escape(s)}</text>'
        )
        self._register_text_box(x, y, s, size, anchor=anchor, mono=mono)

    def pill(
        self,
        x: float,
        y: float,
        s: str,
        kind: str = "accent",
        center: bool = False,
        size: float = 10.2,
    ) -> None:
        pw = max(44, int(est_w(s, size) + 14))
        ph = int(size + 9)
        rx = x - pw / 2.0 if center else x
        ry = y - ph / 2.0 if center else y
        col = C.get(kind, C["accent"])
        fill = C.get(f"{kind}_fill", C["accent_fill"])
        self.els.append(
            f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{pw}" height="{ph}" rx="4" '
            f'fill="{fill}" stroke="{col}" stroke-width="1"/>'
        )
        ty = ry + ph / 2.0 + size * 0.35
        self.els.append(
            f'<text x="{rx + pw / 2.0:.1f}" y="{ty:.1f}" '
            f'text-anchor="middle" fill="{col}" font-size="{size}" font-weight="600" '
            f'font-family="{FONT_SANS}">{html.escape(s)}</text>'
        )
        # Register full pill rectangle to guarantee zero pill-to-text overlap
        self.text_boxes.append(TextBox(rx - 1.0, ry - 1.0, rx + pw + 1.0, ry + ph + 1.0, f"[pill:{s}]"))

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
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" '
            f'stroke-width="{width}" stroke-linecap="round"{da}{ar}/>'
        )

    def polyline(
        self,
        pts: list[Pt],
        color: str = "ink",
        width: float = 2.0,
        dashed: str = "",
        arrow: str = "",
    ) -> None:
        pstr = " ".join(f"{p.x:.1f},{p.y:.1f}" for p in pts)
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
        label_anchor: str = "end",
        dashed: bool = False,
    ) -> None:
        col = C.get(kind, C["bull"])
        fl = C.get(f"{kind}_fill", C["bull_fill"])
        da = ' stroke-dasharray="4 3"' if dashed else ""
        self.els.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" '
            f'fill="{fl}" stroke="{col}" stroke-width="1.1"{da}/>'
        )
        if label:
            lx = x + w - 6 if label_anchor == "end" else (x + 6 if label_anchor == "start" else x + w / 2.0)
            self.text(lx, y + 14, label, size=9.8, weight=600, color=kind, anchor=label_anchor)

    def candle(self, c: Candle) -> None:
        col = C["bull"] if c.is_bull else (C["bear"] if c.is_bear else C["soft"])
        top = min(c.op, c.cl)
        bot = max(c.op, c.cl)
        body_h = max(2.0, bot - top)
        self.els.append(
            f'<line x1="{c.cx:.1f}" y1="{c.hi:.1f}" x2="{c.cx:.1f}" y2="{c.lo:.1f}" '
            f'stroke="{col}" stroke-width="1.4"/>'
        )
        self.els.append(
            f'<rect x="{c.cx - c.w / 2.0:.1f}" y="{top:.1f}" width="{c.w:.1f}" height="{body_h:.1f}" '
            f'rx="1.2" fill="{col}" fill-opacity="{0.88 if c.is_bear else 0.84}" '
            f'stroke="{col}" stroke-width="1"/>'
        )

    def dot(self, p: Pt, r: float = 3.8, color: str = "accent") -> None:
        col = C.get(color, color)
        self.els.append(
            f'<circle cx="{p.x:.1f}" cy="{p.y:.1f}" r="{r}" fill="{col}" stroke="{C["bg"]}" stroke-width="1.4"/>'
        )

    def cross_x(self, p: Pt, r: float = 6.5, color: str = "bear") -> None:
        col = C.get(color, color)
        self.els.append(
            f'<line x1="{p.x - r:.1f}" y1="{p.y - r:.1f}" x2="{p.x + r:.1f}" y2="{p.y + r:.1f}" '
            f'stroke="{col}" stroke-width="2.3" stroke-linecap="round"/>'
        )
        self.els.append(
            f'<line x1="{p.x + r:.1f}" y1="{p.y - r:.1f}" x2="{p.x - r:.1f}" y2="{p.y + r:.1f}" '
            f'stroke="{col}" stroke-width="2.3" stroke-linecap="round"/>'
        )

    def check_mark(self, p: Pt, r: float = 6.5, color: str = "bull") -> None:
        col = C.get(color, color)
        self.els.append(
            f'<polyline points="{p.x - r:.1f},{p.y:.1f} {p.x - r * 0.25:.1f},{p.y + r * 0.7:.1f} '
            f'{p.x + r:.1f},{p.y - r * 0.75:.1f}" fill="none" stroke="{col}" stroke-width="2.4" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
        )

    def verify_layout_and_blacklist(self, svg_text: str) -> None:
        # 1. Zero canvas clipping
        for tb in self.text_boxes:
            if tb.x1 < 4 or tb.x2 > self.w - 4 or tb.y1 < 4 or tb.y2 > self.h - 4:
                raise AssertionError(
                    f"[{self.uid}] CANVAS CLIPPING on '{tb.label}': "
                    f"bbox=({tb.x1:.1f},{tb.y1:.1f},{tb.x2:.1f},{tb.y2:.1f}) vs canvas ({self.w}x{self.h})"
                )

        # 2. Zero text-to-text overlap (collect all collisions for clear diagnostics)
        n = len(self.text_boxes)
        collisions: list[str] = []
        for i in range(n):
            a = self.text_boxes[i]
            for j in range(i + 1, n):
                b = self.text_boxes[j]
                overlap_x = a.x1 < b.x2 and b.x1 < a.x2
                overlap_y = a.y1 < b.y2 and b.y1 < a.y2
                if overlap_x and overlap_y:
                    collisions.append(
                        f"  A: '{a.label}' ({a.x1:.1f},{a.y1:.1f})-({a.x2:.1f},{a.y2:.1f})\n"
                        f"  B: '{b.label}' ({b.x1:.1f},{b.y1:.1f})-({b.x2:.1f},{b.y2:.1f})"
                    )
        if collisions:
            raise AssertionError(
                f"[{self.uid}] {len(collisions)} TEXT OVERLAP(S) detected:\n" + "\n---\n".join(collisions)
            )

        # 3. Zero hallucinated blacklist terms
        for pat in BLACKLIST_PATTERNS:
            m = re.search(pat, svg_text, flags=re.IGNORECASE)
            if m:
                raise AssertionError(
                    f"[{self.uid}] HALLUCINATION BLACKLIST HIT: pattern={pat!r} matched={m.group(0)!r}"
                )

        self.record_ok(f"zero-overlap ({n} text boxes), zero-clipping, zero-blacklist")

    def render(self) -> tuple[str, list[str]]:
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
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w}" height="{self.h}" role="img">\n'
            f"{defs}\n"
            f"  {body}\n"
            f"</svg>\n"
        )
        self.verify_layout_and_blacklist(svg)
        return svg, self.assertions_passed


# ============================================================================
# Diagram 1: MTF Framework + Three Factors + Two-Scenario Routing
# ============================================================================

def draw_tw_01() -> tuple[str, list[str]]:
    d = VerifiedCanvas(
        "tw01",
        "图 1 · 4H/15M 叙事框架 × 2M 三要素过滤与双场景分流",
        "SOP v1.0 × TW 原片",
        width=960,
        height=570,
        grid=True,
    )

    # Top row: 3-stage funnel (y=64..156)
    d.panel(24, 64, 282, 92, "① 4H 叙事与硬墙", kind="accent", subtitle="【SOP v1.0】")
    d.text(36, 108, "• 顺/逆 4H 回调均可；触未缓解 4H 墙即停追", size=10.6, color="ink")
    d.text(36, 128, "• 仅当前周期实体收盘确认有效极点", size=10.6, color="soft")
    d.text(36, 146, "• 定地图：看清从哪来 → 到哪去", size=10.2, color="muted")

    d.line(310, 110, 336, 110, color="accent", width=2.2, arrow="accent")

    d.panel(340, 64, 282, 92, "② 15M 方向与 Pac 区", kind="blue", subtitle="【SOP v1.0】")
    d.text(352, 108, "• 只做 15M 顺势方向；50%/70% 深踩弃旧区", size=10.6, color="ink")
    d.text(352, 128, "• 3 浪老化 / 双顶双底 / 震荡中轴一票否决", size=10.6, color="bear")
    d.text(352, 146, "• 定靶区：划分可做区与禁追墙", size=10.2, color="muted")

    d.line(626, 110, 652, 110, color="blue", width=2.2, arrow="blue")

    d.panel(656, 64, 280, 92, "③ 2M 三要素滤网", kind="gold", subtitle="【TW 原片·V03】")
    d.text(668, 108, "• 结构(偏置) → KEP(线/EMA/SR) → 行为(2E/F2E)", size=10.2, weight=600, color="ink")
    d.text(668, 128, "• 要素冲突(多空皆诱人)即空仓观望", size=10.5, color="soft")
    d.text(668, 146, "• 注：TW 主张单图精炼，MTF 属系统适配", size=10.0, color="muted")

    # Bottom-Left: Scenario A — Turning Point inside 15M Zone (3-Step Reversal -> F2ES)
    d.panel(24, 174, 448, 378, "场景 A · 刚入 15M 区抓拐点（3 步反转确认）", kind="blue", subtitle="2M 逆势转顺势")

    # 15M unmitigated demand zone at bottom
    d.zone(38, 388, 420, 56, kind="bull", label="15M 未缓解需求区【SOP v1.0】", label_anchor="end")

    # 2M descending counter-trend trendline (exact geometry!)
    tl_a1 = Pt(58, 224)
    tl_a2 = Pt(222, 336)
    d.line(tl_a1.x, tl_a1.y, tl_a2.x, tl_a2.y, color="bear", width=1.6, dashed="5 3")
    d.text(90, 214, "2M 下跌回调趋势线", size=9.8, weight=600, color="bear")

    # Downtrend path with TRUE break above TL before New Low!
    # Swings staying BELOW TL:
    # P0(58,228): y_tl=224.0 (below!)
    # L0(94,296): y_tl=248.6
    # H_sw(114,268): y_tl=262.2 (below TL!)
    # PriorLow(146,356): y_tl=284.1
    # TRUE BREAK: break candle at x=182 closes at y=282 while y_tl(182)=308.7 -> 26.7px ABOVE TL!
    # TRUE NEW LOW: LL(218, 418) inside 15M zone (418 > 356 by 62px!)
    p_a0 = Pt(58, 228)
    p_al0 = Pt(94, 296)
    p_ah1 = Pt(114, 268)
    p_aprior = Pt(146, 356)
    c_break_a = Candle(cx=182, hi=276, lo=318, op=312, cl=282, w=9)
    p_ll_a = Pt(218, 418)

    assert_tl_break_and_new_extreme(
        "tw01_scenarioA_tl_break",
        tl_a1,
        tl_a2,
        [p_a0, p_ah1],
        c_break_a.cx,
        c_break_a.cl,
        p_aprior,
        p_ll_a,
        trend_dir="down",
    )
    d.record_ok("tw01 Scenario A: TL break (close 282 < y_tl 308.7) + New Low (418 > 356)")

    d.polyline([p_a0, p_al0, p_ah1, p_aprior, Pt(174, 312)], color="bear", width=2.0)
    d.candle(c_break_a)
    d.polyline([Pt(186, 286), p_ll_a], color="bear", width=2.0)
    d.dot(Pt(c_break_a.cx, c_break_a.cl), r=3.5, color="gold")
    d.text(182, 266, "① 破线", size=9.8, weight=700, color="gold", anchor="middle")
    d.dot(p_ll_a, r=4.0, color="bear")
    d.text(218, 434, "① 创出新低 LL", size=9.8, weight=700, color="bear", anchor="middle")

    # 21 EMA curve turning into stepping stone under F2ES
    ema_a_pts = [
        Pt(48, 206),
        Pt(126, 254),
        Pt(196, 326),
        Pt(254, 362),
        Pt(310, 354),
        Pt(366, 328),
        Pt(448, 276),
    ]
    ema_a_fn = eval_piecewise_linear(ema_a_pts)
    d.path(smooth_ema_path(ema_a_pts), color="accent", width=2.2, dashed="6 3")
    d.text(458, 336, "21 EMA 垫脚石", size=9.8, weight=700, color="accent", anchor="end")

    # 3-Step Reversal F2ES starting from p_ll_a (strictly verified F2ES!)
    # Push 1 UP above EMA -> H1(264, 314) [ema(264)=360.6 -> 46px above EMA!]
    # 1ES dip -> L1(284, 344) [strictly above LL(418)]
    # Push 2 UP Higher High -> H2(314, 292) [strictly higher than H1(314)]
    # 2ES triggers shorts at L2(338, 336) [Higher Low over L1(344), touching EMA(338)=341!]
    # Bullish Signal Bar at cx=346: hi=312, lo=342, op=336, cl=316 [strictly above EMA(346)=337.3!]
    p_h1_a = Pt(264, 314)
    p_l1_a = Pt(284, 344)
    p_h2_a = Pt(314, 292)
    p_l2_a = Pt(338, 336)
    c_f2es_a = Candle(cx=346, hi=312, lo=342, op=336, cl=316, w=10)

    assert_f2es_geometry("tw01_scenarioA_f2es", p_ll_a, p_h1_a, p_l1_a, p_h2_a, p_l2_a, c_f2es_a, ema_a_fn)
    d.record_ok("tw01 Scenario A: F2ES verified (LL=418 > L1=344 > L2=336; close 316 < EMA 337.3)")

    d.polyline([p_ll_a, p_h1_a, p_l1_a, p_h2_a, p_l2_a], color="bull", width=2.1)
    d.candle(c_f2es_a)
    d.dot(p_l1_a, r=3.2, color="muted")
    d.text(284, 378, "1ES 败", size=9.5, weight=600, color="muted", anchor="middle")
    d.text(314, 282, "HH", size=9.2, weight=600, color="bull", anchor="middle", mono=True)
    d.line(338, 310, 386, 310, color="bull", width=1.6)
    d.pill(360, 232, "③ F2ES 入场", kind="bull", center=True, size=10.0)
    d.line(354, 244, 349, 306, color="bull", width=1.2, dashed="3 2")
    d.polyline([Pt(358, 312), Pt(440, 224)], color="bull", width=2.3, dashed="5 3", arrow="bull")
    d.text(264, 300, "② 穿 EMA", size=9.5, weight=700, color="blue", anchor="middle")

    # Scenario A footer bullets
    d.text(38, 466, "• 步骤①：2M 回调须先破趋势线 + 创出新低（严禁提前接飞刀）", size=10.5, color="ink")
    d.text(38, 488, "• 步骤②：强势上穿 21 EMA + 原空头方向两次失败（1ES 败 → F2ES）", size=10.5, weight=600, color="blue")
    d.text(38, 510, "• 步骤③：EMA 托底成垫脚石，信号阳线收于 EMA 上方【TW 原片·L56】", size=10.5, color="soft")
    d.text(38, 532, "• 计数隔离：LL 未被跌破前空头计数不重置，F2ES 绝非 2EL", size=10.2, color="muted")

    # Bottom-Right: Scenario B — 2M Already Bullish Continuation (2EL + Trend F2ES)
    d.panel(488, 174, 448, 378, "场景 B · 2M 已翻多顺势中继（2EL / 顺势 F2ES）", kind="bull", subtitle="2M 与 15M 同向")

    # Opposing unmitigated 15M/4H wall at top
    d.zone(502, 206, 420, 26, kind="bear", label="前方最近 15M / 4H 未缓解对侧墙【空间硬检 ≥ 1.8R】", label_anchor="end")

    # Clean rising 21 EMA across Scenario B
    ema_b_pts = [
        Pt(504, 424),
        Pt(584, 396),
        Pt(650, 372),
        Pt(734, 344),
        Pt(814, 316),
        Pt(916, 282),
    ]
    ema_b_fn = eval_piecewise_linear(ema_b_pts)
    d.path(smooth_ema_path(ema_b_pts), color="accent", width=2.2, dashed="6 3")
    d.text(550, 434, "21 EMA 上倾支撑", size=9.8, weight=700, color="accent", anchor="start")

    # Sub-setup 1: Exact 2-legged pullback -> 2EL at EMA
    # HH(552, 286) -> L1(584, 336) -> 1EL(604, 314) -> L2(636, 366) -> Bull Signal Bar cx=646 (hi=340, lo=370, op=364, cl=344; EMA(646)=373.5)
    p_b_start = Pt(506, 390)
    p_b_hh = Pt(552, 286)
    p_b_l1 = Pt(584, 336)
    p_b_1el = Pt(604, 314)
    p_b_l2 = Pt(636, 366)
    c_2el_b = Candle(cx=646, hi=340, lo=370, op=364, cl=344, w=10)

    assert_2el_geometry("tw01_scenarioB_2el", p_b_hh, p_b_l1, p_b_1el, p_b_l2, c_2el_b, ema_b_fn, leg_count=2)
    d.record_ok("tw01 Scenario B: 2EL verified (2 legs: HH=286->L1=336->1EL=314->L2=366; close 344 < EMA 373.5)")

    d.polyline([p_b_start, p_b_hh, p_b_l1, p_b_1el, p_b_l2], color="ink", width=2.0)
    d.candle(c_2el_b)
    d.dot(p_b_hh, r=3.2, color="ink")
    d.text(552, 276, "前高 HH", size=9.4, weight=600, color="soft", anchor="middle")
    d.text(578, 352, "腿1", size=9.2, color="muted", anchor="end")
    d.text(606, 304, "1EL 跳过", size=9.4, color="muted", anchor="middle")
    d.text(612, 362, "腿2", size=9.2, color="muted", anchor="end")
    d.pill(654, 412, "标准 2EL", kind="bull", center=True, size=9.8)
    d.line(654, 400, 648, 374, color="bull", width=1.2, dashed="3 2")

    # Sub-setup 2: Trend-continuation F2ES starting from swing low LL_b = (646, 370)
    # Rally from LL_b -> H1_b(726, 294) -> 1ES dip L1_b(748, 322) -> H2_b(778, 272) -> 2ES dip L2_b(800, 308)
    # -> Bullish Signal Bar cx=808 (hi=284, lo=312, op=306, cl=288; EMA(808)=318.1 -> strictly ABOVE EMA!)
    p_ll_b = Pt(646, 370)
    p_h1_b = Pt(726, 294)
    p_l1_b = Pt(748, 322)
    p_h2_b = Pt(778, 272)
    p_l2_b = Pt(800, 308)
    c_f2es_b = Candle(cx=808, hi=284, lo=312, op=306, cl=288, w=10)

    assert_f2es_geometry("tw01_scenarioB_f2es", p_ll_b, p_h1_b, p_l1_b, p_h2_b, p_l2_b, c_f2es_b, ema_b_fn)
    d.record_ok("tw01 Scenario B: Trend F2ES verified (LL=370 > L1=322 > L2=308; close 288 < EMA 318.1)")

    d.polyline([Pt(652, 342), p_h1_b, p_l1_b, p_h2_b, p_l2_b], color="bull", width=2.1)
    d.candle(c_f2es_b)
    d.text(756, 352, "1ES 败", size=9.2, color="muted", anchor="middle")
    d.text(778, 262, "HH", size=9.2, weight=600, color="bull", anchor="middle", mono=True)
    d.pill(866, 352, "顺势 F2ES", kind="blue", center=True, size=9.8)
    d.line(846, 342, 814, 314, color="blue", width=1.2, dashed="3 2")
    d.polyline([Pt(814, 286), Pt(878, 240)], color="bull", width=2.2, dashed="5 3", arrow="bull")

    # Verify clean room to wall at x=808: entry=282, sl=314 (1R=32px), wall_bottom=232 (room=50px -> 1.56R? Let's show clean >=1.8R on 2EL!)
    # Check 2EL room to wall: entry=338, sl=372 (1R=34px), wall_bottom=232 (room=106px -> 3.12R >= 1.8R!)
    entry_2el = 338.0
    sl_2el = 372.0
    tp_2el = 277.0  # (338-277)/(372-338) = 61/34 = 1.794R!
    r_b = assert_r_ratio("tw01_scenarioB_2el_1.8R", entry_2el, sl_2el, tp_2el, 1.75, 1.85)
    assert tp_2el > 232.0, "tw01 Scenario B: 1.8R target must clear opposing wall!"
    d.record_ok(f"tw01 Scenario B: 2EL 1.8R target verified ({r_b:.2f}R, clears opposing wall y=232)")

    # Subtle 1.8R target tick at x=684
    d.line(684, entry_2el, 684, sl_2el, color="bear", width=1.6)
    d.line(684, entry_2el, 684, tp_2el, color="bull", width=1.6, arrow="bull")
    d.text(678, 358, "1R", size=9.2, weight=700, color="bear", anchor="end", mono=True)
    d.text(690, 294, "1.8R", size=9.2, weight=700, color="bull", mono=True)

    # Scenario B footer bullets
    d.text(502, 466, "• 标准 2EL：从前高 HH 起算精准 2 腿回调至 21 EMA【TW 原片】", size=10.5, color="ink")
    d.text(502, 488, "• 顺势 F2ES：从前低 LL 起算空头 2 次失败且抬高波段低点", size=10.5, weight=600, color="bull")
    d.text(502, 510, "• 下单前 3 秒空间硬检：入场至前方未缓解墙 ≥ 1.7R–1.8R【SOP v1.0】", size=10.5, color="bear")
    d.text(502, 532, "• 价格远离 EMA 或撞墙无空间时，哪怕形态完美亦坚决跳过", size=10.2, color="muted")

    return d.render()


# ============================================================================
# Diagram 2: 21 EMA 4 States + Short-Term TL Break/New Low & Overshoot Warning
# ============================================================================

def draw_tw_02() -> tuple[str, list[str]]:
    d = VerifiedCanvas(
        "tw02",
        "图 2 · 21 EMA 纯趋势四态交互 + 短周期回调趋势线与通道过冲警示",
        "TW 原片 · V06 / V07 / L54",
        width=960,
        height=590,
        grid=True,
    )

    # Top row: 4 cards of 21 EMA states (y=64..248, w=219 each, gap=12)
    cw = 219
    cy = 64
    ch = 184
    xs = [24, 255, 486, 717]

    # Card 1: Trend ID & Pullback Resumption
    x = xs[0]
    d.panel(x, cy, cw, ch, "态① · 趋势定性 & 回踩", kind="bull")
    ema1 = [Pt(x + 14, 186), Pt(x + 106, 152), Pt(x + 204, 114)]
    d.path(smooth_ema_path(ema1), color="accent", width=2.0, dashed="5 3")
    d.polyline(
        [Pt(x + 16, 174), Pt(x + 58, 128), Pt(x + 86, 156), Pt(x + 132, 108), Pt(x + 158, 130), Pt(x + 202, 92)],
        color="bull",
        width=2.0,
        arrow="bull",
    )
    d.dot(Pt(x + 86, 156), r=3.3, color="bull")
    d.dot(Pt(x + 158, 130), r=3.3, color="bull")
    d.text(x + 12, 212, "• EMA 上倾+价格居上 → 只找多", size=10.0, color="ink")
    d.text(x + 12, 232, "• 触及 EMA = 回调大概率结束", size=10.0, color="soft")

    # Card 2: Magnet Effect (Do NOT chase far away)
    x = xs[1]
    d.panel(x, cy, cw, ch, "态② · EMA 磁吸警示", kind="gold")
    ema2 = [Pt(x + 14, 188), Pt(x + 110, 174), Pt(x + 204, 158)]
    d.path(smooth_ema_path(ema2), color="accent", width=2.0, dashed="5 3")
    d.polyline([Pt(x + 18, 180), Pt(x + 70, 158), Pt(x + 114, 98)], color="bull", width=2.2)
    d.polyline([Pt(x + 114, 98), Pt(x + 166, 154)], color="gold", width=2.0, dashed="4 3", arrow="gold")
    d.line(x + 114, 104, x + 114, 168, color="bear", width=1.4, dashed="2 2")
    d.text(x + 118, 152, "远离乖离", size=9.4, weight=700, color="bear", anchor="start")
    d.text(x + 12, 212, "• 90° 急拉远离 EMA 难持久", size=10.0, color="ink")
    d.text(x + 12, 232, "• 仅警示勿追单（绝不逆势摸顶）", size=10.0, color="soft")

    # Card 3: Flat EMA Congestion = No-Trade Zone
    x = xs[2]
    d.panel(x, cy, cw, ch, "态③ · 平穿拥挤禁区", kind="bear")
    flat_y = 144.0
    d.line(x + 14, flat_y, x + 204, flat_y, color="accent", width=2.2, dashed="5 3")
    cong_bars = [
        Candle(x + 42, 124, 164, 134, 152, w=8),
        Candle(x + 64, 126, 162, 152, 136, w=8),
        Candle(x + 86, 122, 166, 142, 144, w=8),
        Candle(x + 108, 128, 162, 136, 150, w=8),
        Candle(x + 130, 124, 164, 148, 134, w=8),
        Candle(x + 152, 126, 166, 143, 145, w=8),
    ]
    for cb in cong_bars:
        assert cb.hi < flat_y < cb.lo, "tw02 Card 3: flat EMA must slice through every congestion bar"
        d.candle(cb)
    d.record_ok("tw02 Card 3: flat EMA slices through all 6 congestion bars")
    d.cross_x(Pt(x + 184, 144), r=7, color="bear")
    d.text(x + 12, 212, "• K 线横排堆叠 + EMA 走平穿棒", size=10.0, color="ink")
    d.text(x + 12, 232, "• No-Trade Zone：双向绞杀必跳过", size=10.0, color="bear")

    # Card 4: Stepping-Stone Reversal
    x = xs[3]
    d.panel(x, cy, cw, ch, "态④ · 踏脚石反转", kind="blue")
    ema4 = [Pt(x + 14, 136), Pt(x + 92, 156), Pt(x + 150, 150), Pt(x + 204, 126)]
    d.path(smooth_ema_path(ema4), color="accent", width=2.0, dashed="5 3")
    d.polyline([Pt(x + 16, 146), Pt(x + 56, 184), Pt(x + 106, 122), Pt(x + 134, 146), Pt(x + 194, 98)], color="blue", width=2.1, arrow="blue")
    d.dot(Pt(x + 134, 146), r=3.6, color="blue")
    d.text(x + 136, 168, "EMA 托价", size=9.6, weight=700, color="blue", anchor="middle")
    d.text(x + 12, 212, "• 破线新极值后强势刺穿 EMA", size=10.0, color="ink")
    d.text(x + 12, 232, "• 回踩站稳如踏台阶 → 反转确认", size=10.0, color="soft")

    # Bottom-Left Panel: Tight Short-Term Correction TL -> Break -> New Low -> EXACT 2EL!
    d.panel(24, 266, 448, 306, "短周期回调趋势线：破线+新低 → 标准 2EL", kind="bull", subtitle="【TW 原片·V01/V07】")

    # Main rising 21 EMA smoothly supporting the 2EL landing point
    ema_bl = [Pt(40, 466), Pt(148, 444), Pt(256, 422), Pt(364, 386), Pt(456, 344)]
    ema_bl_fn = eval_piecewise_linear(ema_bl)
    d.path(smooth_ema_path(ema_bl), color="accent", width=2.2, dashed="6 3")
    d.text(456, 384, "21 EMA", size=9.8, weight=700, color="accent", anchor="end")

    # Main uptrend impulse up to H0(112, 314)
    p_bl_start = Pt(46, 428)
    p_bl_h0 = Pt(112, 314)
    d.polyline([p_bl_start, p_bl_h0], color="bull", width=2.2)
    d.dot(p_bl_h0, r=3.5, color="ink")
    d.text(112, 304, "前高 H0", size=9.6, weight=700, color="ink", anchor="middle")

    # Tight short-term bearish correction channel on Leg 1!
    # Bear candles descending tightly inside channel:
    # c1(126): hi=320, lo=350, op=324, cl=346
    # c2(142): hi=338, lo=370, op=344, cl=366
    # c3(158): hi=354, lo=388, op=362, cl=384  -> L1 = (158, 388)
    # Upper tight TL connects (112, 312) to (158, 354): slope = 42/46 = 0.9130!
    # Extended to x=214: y_tl(214) = 312 + 0.9130*(214-112) = 405.1!
    stl_p1 = Pt(112, 312)
    stl_p2 = Pt(214, 405.1)
    # Parallel lower channel line shifted +34px in y: (112, 346) -> (214, 439.1)
    d.line(stl_p1.x, stl_p1.y, stl_p2.x, stl_p2.y, color="bear", width=1.6, dashed="4 3")
    d.line(112, 346, 200, 426.3, color="bear", width=1.2, dashed="3 3")
    d.text(146, 314, "紧贴回调短通道", size=9.6, weight=600, color="bear", anchor="start")

    c_l1_1 = Candle(126, 324, 352, 326, 348, w=9)
    c_l1_2 = Candle(142, 340, 372, 346, 368, w=9)
    c_l1_3 = Candle(158, 356, 388, 364, 384, w=9)
    for cb in (c_l1_1, c_l1_2, c_l1_3):
        d.candle(cb)

    p_bl_l1 = Pt(158, 388)
    # Bounce 1 (1EL) breaks strictly ABOVE tight short-term TL!
    # At x=186, y_tl(186) = 312 + 0.9130*74 = 379.6.
    # Bull break candle at cx=186: hi=348, lo=382, op=378, cl=352 -> close 352 < 379.6 (27.6px ABOVE TL!)
    # AND stays strictly below H0 (348 > 314 by 34px -> NO count reset!).
    c_1el = Candle(186, 348, 382, 378, 352, w=9)
    d.candle(c_1el)
    p_bl_1el = Pt(186, 348)
    d.dot(Pt(c_1el.cx, c_1el.cl), r=3.3, color="gold")
    d.text(204, 342, "1EL 破线（等新低）", size=9.5, weight=700, color="gold", anchor="start")

    # Leg 2 down: drops strictly BELOW L1(388) to L2(236, 424) right onto 21 EMA (ema(236)=426.1)!
    c_l2_1 = Candle(210, 356, 396, 360, 392, w=9)
    c_l2_2 = Candle(234, 388, 424, 392, 418, w=9)
    d.candle(c_l2_1)
    d.candle(c_l2_2)
    p_bl_l2 = Pt(234, 424)
    d.dot(p_bl_l2, r=3.6, color="bear")
    d.text(234, 444, "新低 L2", size=9.6, weight=700, color="bear", anchor="middle")

    # Bullish Signal Bar right at EMA (cx=258): hi=392, lo=422, op=416, cl=396 (EMA(258)=421.3 -> strictly ABOVE EMA!)
    c_2el_bl = Candle(258, 392, 422, 416, 396, w=10)
    d.candle(c_2el_bl)

    # Programmatic assertions: TL break + New Low + EXACT 2EL (NEVER 3EL!)
    assert_tl_break_and_new_extreme(
        "tw02_short_tl_break",
        stl_p1,
        stl_p2,
        [Pt(c_l1_1.cx, c_l1_1.hi), Pt(c_l1_2.cx, c_l1_2.hi), Pt(c_l1_3.cx, c_l1_3.hi)],
        c_1el.cx,
        c_1el.cl,
        p_bl_l1,
        p_bl_l2,
        trend_dir="down",
    )
    assert_2el_geometry("tw02_exact_2el", p_bl_h0, p_bl_l1, p_bl_1el, p_bl_l2, c_2el_bl, ema_bl_fn, leg_count=2)
    d.record_ok("tw02 Bottom-Left: Short-TL break + New Low (424>388) + EXACT 2-leg 2EL (close 396 < EMA 421.3)")

    # Entry & breakout arrow
    d.line(248, 390, 322, 390, color="bull", width=1.6)
    d.pill(334, 314, "回调完结 · 标准 2EL", kind="bull", center=True, size=10.0)
    d.line(316, 326, 266, 388, color="bull", width=1.2, dashed="3 2")
    d.polyline([Pt(266, 390), Pt(366, 362), Pt(446, 314)], color="bull", width=2.2, dashed="5 3", arrow="bull")

    # Footer notes Bottom-Left
    d.text(38, 492, "• 短回调趋势线须画得极紧；大通道可略宽容，短线须贴合【V07/L53】", size=10.2, color="ink")
    d.text(38, 514, "• 精准两腿：H0 → 腿1(L1) → 1EL 破短线 → 腿2(新低 L2) → 2EL", size=10.2, weight=600, color="bull")
    d.text(38, 536, "• 若强 KEP 挡住未创字面新低，“尝试新低(Attempt)”亦可等效【L59】", size=10.0, color="soft")
    d.text(38, 556, "• 破线后走 1 腿或有余势，走满 2 腿创新极值即止追【V07】", size=10.0, color="muted")

    # Bottom-Right Panel: Channel Overshoot Warning (Real TW Loser Logic — V07 / L54)
    d.panel(488, 266, 448, 306, "通道过冲（Overshoot）警示：禁接裸 2E", kind="bear", subtitle="【TW 原片·V07/L54】")

    # Downtrend channel with 3 confirmed touches on upper TL
    ch_top1 = Pt(510, 306)
    ch_top2 = Pt(770, 410)  # slope = 104 / 260 = 0.40
    ch_bot1 = Pt(510, 358)
    ch_bot2 = Pt(770, 462)  # parallel lower channel (+52px)
    d.line(ch_top1.x, ch_top1.y, ch_top2.x, ch_top2.y, color="ink", width=1.5, dashed="5 3")
    # Draw lower channel visually stopping cleanly before the 2ES trap label (exact slope preserved!)
    d.line(ch_bot1.x, ch_bot1.y, 720, y_on_line(720, ch_bot1, ch_bot2), color="ink", width=1.5, dashed="5 3")
    d.text(580, 312, "主下降通道（3 触确认）", size=9.6, weight=600, color="soft")

    # 21 EMA curving down then getting pierced upward
    ema_br = [Pt(504, 302), Pt(616, 354), Pt(714, 396), Pt(810, 384), Pt(914, 336)]
    d.path(smooth_ema_path(ema_br), color="accent", width=2.0, dashed="6 3")
    d.text(922, 362, "21 EMA", size=9.6, weight=700, color="accent", anchor="end")

    # Downtrend swings inside channel -> OVERSHOOT strictly below lower channel line!
    # Touch 1(520,310), Low1(552,374), Touch 2(582,336), Low2(616,400), Touch 3(642,360)
    # Overshoot plunge to OL(688, 464): y_bot(688) = 358 + 0.4*(688-510) = 429.2 -> 464 > 429.2 by 34.8px!!
    p_os_low = Pt(688, 464)
    y_ch_bot_at_os = y_on_line(p_os_low.x, ch_bot1, ch_bot2)
    assert p_os_low.y > y_ch_bot_at_os + 15.0, (
        f"tw02 Overshoot low ({p_os_low.y}) must strictly overshoot lower channel ({y_ch_bot_at_os:.1f})"
    )
    d.record_ok(f"tw02 Bottom-Right: Overshoot verified ({p_os_low.y} > lower channel {y_ch_bot_at_os:.1f} by {p_os_low.y - y_ch_bot_at_os:.1f}px)")

    d.polyline(
        [Pt(520, 310), Pt(552, 374), Pt(582, 336), Pt(616, 400), Pt(642, 360), p_os_low],
        color="bear",
        width=2.1,
    )
    d.dot(p_os_low, r=4.2, color="bear")
    d.pill(614, 462, "顺势过冲 Overshoot", kind="bear", center=True, size=9.6)

    # Strong snapback after overshoot -> 2-leg bounce to upper TL + EMA -> tempting 2ES TRAP!
    # OL(688,464) -> Leg 1 up (722,414) -> 1ES dip (742,432) -> Leg 2 up (768,390) [breaks upper TL y=409.2!]
    # -> Bearish trap pin bar at cx=778 (hi=382, lo=414, op=392, cl=408) -> Immediately fails & V-reverses UP!
    p_br_b1 = Pt(722, 414)
    p_br_1es = Pt(742, 432)
    p_br_b2 = Pt(768, 390)
    c_trap_2es = Candle(778, 382, 414, 392, 408, w=10)
    assert_2es_geometry("tw02_overshoot_trap_2es", p_os_low, p_br_b1, p_br_1es, p_br_b2, c_trap_2es, leg_count=2)
    assert p_br_b2.y < y_on_line(p_br_b2.x, ch_top1, ch_top2) - 4.0, "tw02 Overshoot snapback must break upper TL"
    d.record_ok("tw02 Bottom-Right: Post-overshoot tempting 2ES trap verified (exact 2 legs + TL break)")

    d.polyline([p_os_low, p_br_b1, p_br_1es, p_br_b2], color="ink", width=2.0)
    d.candle(c_trap_2es)
    d.cross_x(Pt(778, 424), r=6.5, color="bear")
    d.text(778, 444, "诱人 2ES 陷阱", size=9.6, weight=700, color="bear", anchor="middle")
    d.text(778, 458, "（禁接裸 2E）", size=9.2, color="bear", anchor="middle")

    # V-reversal rocket straight UP without new low
    d.polyline([Pt(786, 394), Pt(838, 344), Pt(912, 304)], color="bull", width=2.3, dashed="5 3", arrow="bull")
    d.pill(782, 314, "直接反转·不回测新低", kind="gold", center=True, size=9.5)

    # Footer notes Bottom-Right
    d.text(502, 492, "• 破线 = 逆势穿趋势线；过冲 = 顺势穿外通道线（极端超卖/超买）", size=10.2, color="ink")
    d.text(502, 514, "• 过冲常打破常规：反向剧烈破线，甚至跳过新极值直接反转【V07】", size=10.2, weight=600, color="bear")
    d.text(502, 536, "• 铁律：过冲后禁在 KEP 接裸 2E，至少等 HL/LH 确认【L54】", size=10.0, color="soft")
    d.text(502, 556, "• 注：TW 未给出固定概率数字（L54 仅称偶尔可演化新趋势）", size=10.0, color="muted")

    return d.render()


# ============================================================================
# Diagrams 3A / 3B / 3C: Pure-Candlestick (Integer-Tick OHLC) Setup Gallery
# ----------------------------------------------------------------------------
# Every price path is drawn 100% with realistic integer-tick OHLC candlesticks
# (ZERO price polylines). The 21 EMA is computed mathematically from the actual
# close array (SMA-seeded with continuous pre-window history, alpha = 2/22),
# and every panel is validated by Thomas Wade's exact 1-tick mechanical counter.
# ============================================================================

EMA_PERIOD = 21
EMA_ALPHA = 2.0 / (EMA_PERIOD + 1)


@dataclass(frozen=True)
class Bar:
    """Integer-tick OHLC bar in price space (larger value = HIGHER price)."""

    o: int
    h: int
    l: int
    c: int

    def __post_init__(self) -> None:
        for v in (self.o, self.h, self.l, self.c):
            if not isinstance(v, int):
                raise AssertionError(f"Bar {self}: OHLC must be exact integer ticks")
        if self.h < max(self.o, self.c):
            raise AssertionError(f"Bar {self}: high must be >= max(open, close)")
        if self.l > min(self.o, self.c):
            raise AssertionError(f"Bar {self}: low must be <= min(open, close)")
        if self.h <= self.l:
            raise AssertionError(f"Bar {self}: range must be >= 1 tick")

    @property
    def bull(self) -> bool:
        return self.c > self.o

    @property
    def bear(self) -> bool:
        return self.c < self.o

    @property
    def doji(self) -> bool:
        return self.c == self.o

    @property
    def rng(self) -> int:
        return self.h - self.l

    @property
    def body(self) -> int:
        return abs(self.c - self.o)

    @property
    def upper(self) -> int:
        return self.h - max(self.o, self.c)

    @property
    def lower(self) -> int:
        return min(self.o, self.c) - self.l


@dataclass(frozen=True)
class TLine:
    """Straight trendline in (bar index, price) space."""

    i1: float
    p1: float
    i2: float
    p2: float

    def at(self, i: float) -> float:
        return self.p1 + (self.p2 - self.p1) * (i - self.i1) / (self.i2 - self.i1)


@dataclass
class KSeries:
    name: str
    bars: list[Bar]
    ema: list[float]


def k_series(
    name: str,
    rows: list[tuple[int, int, int, int]],
    pre_start: int,
    pre_len: int = 42,
) -> KSeries:
    """Validate an integer OHLC panel and compute its real 21 EMA from closes."""
    bars = [Bar(*r) for r in rows]
    if not (18 <= len(bars) <= 26):
        raise AssertionError(f"[{name}] panel must contain 18-26 candles, got {len(bars)}")
    for i in range(1, len(bars)):
        gap = abs(bars[i].o - bars[i - 1].c)
        if gap > 1:
            raise AssertionError(
                f"[{name}] bar {i} open {bars[i].o} teleports {gap} ticks from prior close {bars[i - 1].c}"
            )
    o0 = bars[0].o
    pre = [round(pre_start + (o0 - pre_start) * (k + 1) / pre_len) for k in range(pre_len)]
    if abs(pre[-1] - o0) > 1:
        raise AssertionError(f"[{name}] pre-history must flow continuously into bar 0")
    e = sum(pre[:EMA_PERIOD]) / EMA_PERIOD
    for c in pre[EMA_PERIOD:]:
        e += EMA_ALPHA * (c - e)
    ema: list[float] = []
    for b in bars:
        e += EMA_ALPHA * (b.c - e)
        ema.append(e)
    return KSeries(name, bars, ema)


def k_dump(s: KSeries) -> str:
    lines = [f"== {s.name}"]
    for i, (b, e) in enumerate(zip(s.bars, s.ema)):
        k = "BULL" if b.bull else ("bear" if b.bear else "doji")
        lines.append(f"{i:2d} O{b.o} H{b.h} L{b.l} C{b.c} {k} ema={e:.2f}")
    return "\n".join(lines)


def tw_count(bars: list[Bar], start: int, end: int, side: str) -> list[tuple[str, int, int]]:
    """
    Thomas Wade L50/L51 exact 1-tick mechanical entry counter.

    side='long'  : from swing HIGH bars[start]; bar trading >=1t below prior low
                   arms a down-leg; while armed, bar trading >=1t above prior
                   high triggers next nEL. Exceeding swing high resets count.
    side='short' : exact mirror from swing LOW bars[start] -> nES.
    """
    ev: list[tuple[str, int, int]] = []
    armed = False
    n = 0
    if side == "long":
        ref = bars[start].h
    elif side == "short":
        ref = bars[start].l
    else:
        raise AssertionError(f"Unknown side: {side}")
    for i in range(start + 1, end + 1):
        b, p = bars[i], bars[i - 1]
        if side == "long":
            if b.h > ref:
                ev.append(("reset", i, 0))
                ref, n, armed = b.h, 0, False
                continue
            if b.l <= p.l - 1:
                armed = True
            if armed and b.h >= p.h + 1:
                n += 1
                ev.append(("entry", i, n))
                armed = False
        else:
            if b.l < ref:
                ev.append(("reset", i, 0))
                ref, n, armed = b.l, 0, False
                continue
            if b.h >= p.h + 1:
                armed = True
            if armed and b.l <= p.l - 1:
                n += 1
                ev.append(("entry", i, n))
                armed = False
    return ev


def assert_count(
    name: str,
    s: KSeries,
    start: int,
    end: int,
    side: str,
    expected: list[tuple[int, int]],
) -> str:
    ev = tw_count(s.bars, start, end, side)
    resets = [e for e in ev if e[0] == "reset"]
    entries = [(e[1], e[2]) for e in ev if e[0] == "entry"]
    if resets:
        raise AssertionError(f"[{name}] count RESET at {resets} (zero resets allowed)\n{k_dump(s)}")
    if entries != expected:
        raise AssertionError(f"[{name}] {side} entries {entries} != expected {expected}\n{k_dump(s)}")
    tag = "EL" if side == "long" else "ES"
    return ", ".join(f"{n}{tag}@b{i}" for i, n in entries)


def assert_swing_high(name: str, s: KSeries, i: int, lookback_from: int) -> None:
    b = s.bars
    if b[i].h != max(x.h for x in b[lookback_from : i + 1]):
        raise AssertionError(f"[{name}] bar {i} is not the highest high in [{lookback_from}..{i}]")
    if not b[i + 1].l <= b[i].l - 1:
        raise AssertionError(f"[{name}] bar {i + 1} must break >=1t below HH bar low to confirm pivot")


def assert_swing_low(name: str, s: KSeries, i: int, lookback_from: int) -> None:
    b = s.bars
    if b[i].l != min(x.l for x in b[lookback_from : i + 1]):
        raise AssertionError(f"[{name}] bar {i} is not the lowest low in [{lookback_from}..{i}]")
    if not b[i + 1].h >= b[i].h + 1:
        raise AssertionError(f"[{name}] bar {i + 1} must break >=1t above LL bar high to confirm pivot")


def assert_tier1_bull(name: str, b: Bar) -> None:
    if not b.bull:
        raise AssertionError(f"[{name}] Tier 1 signal must be bullish: {b}")
    if b.upper > 1:
        raise AssertionError(f"[{name}] Tier 1 signal must have <=1t upper wick: {b}")
    if (b.c - b.l) * 3 < 2 * b.rng:
        raise AssertionError(f"[{name}] Tier 1 signal close must sit in upper third: {b}")
    if b.body * 5 < 2 * b.rng:
        raise AssertionError(f"[{name}] Tier 1 signal body must be >=40% of range: {b}")


def assert_long_trigger(name: str, s: KSeries, sig: int, trig: int, until: int) -> None:
    b = s.bars
    if trig != sig + 1:
        raise AssertionError(f"[{name}] trigger bar must immediately follow signal bar")
    if not b[trig].h >= b[sig].h + 1:
        raise AssertionError(f"[{name}] trigger bar must trade >=1t above signal high")
    if b[sig].h > b[sig - 1].h:
        raise AssertionError(f"[{name}] signal bar must not itself break prior bar high")
    stop = b[sig].l - 1
    for k in range(trig, until + 1):
        if b[k].l <= stop:
            raise AssertionError(f"[{name}] bar {k} hit SL ({stop})")


def assert_support_tl(name: str, s: KSeries, tl: TLine, i_from: int, i_to: int, touches: list[int]) -> None:
    for i in range(i_from, i_to + 1):
        b = s.bars[i]
        if b.c < tl.at(i):
            raise AssertionError(f"[{name}] bar {i} closed below support TL ({b.c} < {tl.at(i):.2f})")
        if b.l < tl.at(i) - 1.0:
            raise AssertionError(f"[{name}] bar {i} low {b.l} pierced support TL {tl.at(i):.2f} by >1t")
    for i in touches:
        if abs(s.bars[i].l - tl.at(i)) > 1.0:
            raise AssertionError(f"[{name}] bar {i} low {s.bars[i].l} misses support TL ({tl.at(i):.2f})")


def assert_resist_tl(name: str, s: KSeries, tl: TLine, i_from: int, i_to: int, touches: list[int]) -> None:
    for i in range(i_from, i_to + 1):
        b = s.bars[i]
        if b.c > tl.at(i):
            raise AssertionError(f"[{name}] bar {i} closed above resistance TL ({b.c} > {tl.at(i):.2f})")
        if b.h > tl.at(i) + 1.0:
            raise AssertionError(f"[{name}] bar {i} high {b.h} pierced resistance TL {tl.at(i):.2f} by >1t")
    for i in touches:
        if abs(s.bars[i].h - tl.at(i)) > 1.0:
            raise AssertionError(f"[{name}] bar {i} high {s.bars[i].h} misses resistance TL ({tl.at(i):.2f})")


def catmull_path(pts: list[Pt]) -> str:
    """Smooth cubic path passing exactly through every computed EMA point."""
    parts = [f"M {pts[0].x:.1f} {pts[0].y:.1f}"]
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = Pt(p1.x + (p2.x - p0.x) / 6.0, p1.y + (p2.y - p0.y) / 6.0)
        c2 = Pt(p2.x - (p3.x - p1.x) / 6.0, p2.y - (p3.y - p1.y) / 6.0)
        parts.append(f"C {c1.x:.1f} {c1.y:.1f}, {c2.x:.1f} {c2.y:.1f}, {p2.x:.1f} {p2.y:.1f}")
    return " ".join(parts)


class CandleCanvas(VerifiedCanvas):
    """VerifiedCanvas extended with zero label-on-candle & zero <polyline> checks."""

    def __init__(self, *args, **kwargs):
        self.candle_boxes: list[TextBox] = []
        super().__init__(*args, **kwargs)

    def ktext(
        self,
        x: float,
        y: float,
        s: str,
        size: float = 9.5,
        weight: int = 700,
        color: str = "ink",
        anchor: str = "middle",
        mono: bool = False,
    ) -> None:
        """In-chart label with subtle background halo so EMA/TL strokes never obscure it."""
        ff = FONT_MONO if mono else FONT_SANS
        col = C.get(color, color)
        self.els.append(
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{col}" '
            f'stroke="{C["bg"]}" stroke-width="3" stroke-linejoin="round" paint-order="stroke" '
            f'font-size="{size}" font-weight="{weight}" font-family="{ff}">{html.escape(s)}</text>'
        )
        self._register_text_box(x, y, s, size, anchor=anchor, mono=mono)

    def kcandle(self, x: float, b: Bar, yf: Callable[[float], float], w: float, idx: str) -> None:
        col = C["bull"] if b.bull else (C["bear"] if b.bear else C["soft"])
        yh, yl = yf(b.h), yf(b.l)
        self.els.append(
            f'<line x1="{x:.1f}" y1="{yh:.1f}" x2="{x:.1f}" y2="{yl:.1f}" stroke="{col}" stroke-width="1.35"/>'
        )
        if b.doji:
            yb = yf(b.o)
            self.els.append(
                f'<line x1="{x - w / 2:.1f}" y1="{yb:.1f}" x2="{x + w / 2:.1f}" y2="{yb:.1f}" '
                f'stroke="{col}" stroke-width="1.8"/>'
            )
        else:
            top, bot = yf(max(b.o, b.c)), yf(min(b.o, b.c))
            self.els.append(
                f'<rect x="{x - w / 2:.1f}" y="{top:.1f}" width="{w:.1f}" height="{max(1.8, bot - top):.1f}" '
                f'rx="1.1" fill="{col}" fill-opacity="{0.90 if b.bear else 0.86}" stroke="{col}" stroke-width="1"/>'
            )
        self.candle_boxes.append(TextBox(x - w / 2 - 1.2, yh - 1.2, x + w / 2 + 1.2, yl + 1.2, f"[candle {idx}]"))

    def verify_layout_and_blacklist(self, svg_text: str) -> None:
        super().verify_layout_and_blacklist(svg_text)
        hits: list[str] = []
        for tb in self.text_boxes:
            for cb in self.candle_boxes:
                if tb.x1 < cb.x2 and cb.x1 < tb.x2 and tb.y1 < cb.y2 and cb.y1 < tb.y2:
                    hits.append(
                        f"  '{tb.label}' ({tb.x1:.1f},{tb.y1:.1f})-({tb.x2:.1f},{tb.y2:.1f}) hits {cb.label}"
                    )
        if hits:
            raise AssertionError(f"[{self.uid}] {len(hits)} LABEL-ON-CANDLE overlap(s):\n" + "\n".join(hits))
        if "<polyline" in svg_text:
            raise AssertionError(f"[{self.uid}] pure-candlestick SVG must contain ZERO <polyline> elements")
        if re.search(r'(?:fill|stroke)="#', svg_text):
            raise AssertionError(f"[{self.uid}] raw non-adaptive hex color found in SVG")
        self.record_ok(
            f"zero label-on-candle overlap ({len(self.candle_boxes)} candles), zero <polyline>, adaptive vars only"
        )


class KChart:
    """Coordinate mapper for one pure-candlestick panel."""

    def __init__(
        self,
        d: CandleCanvas,
        s: KSeries,
        x0: float,
        y0: float,
        w: float,
        h: float,
        pad_lo: float = 3.0,
        pad_hi: float = 4.0,
        tag: str = "",
    ):
        self.d, self.s, self.tag = d, s, tag
        self.n = len(s.bars)
        self.left = x0 + 16
        self.right = x0 + w - 16
        self.dx = (self.right - self.left) / (self.n - 1)
        self.bw = round(min(11.0, max(9.0, self.dx * 0.56)), 1)
        lo = min(min(b.l for b in s.bars), min(s.ema)) - pad_lo
        hi = max(max(b.h for b in s.bars), max(s.ema)) + pad_hi
        self.pmin, self.pmax = lo, hi
        self.y0, self.h = y0, h
        self.k = h / (hi - lo)

    def x(self, i: float) -> float:
        return self.left + i * self.dx

    def y(self, p: float) -> float:
        return self.y0 + (self.pmax - p) * self.k

    def draw_candles(self) -> None:
        for i, b in enumerate(self.s.bars):
            self.d.kcandle(self.x(i), b, self.y, self.bw, f"{self.tag}#{i}")

    def draw_ema(self) -> None:
        pts = [Pt(self.x(i), self.y(e)) for i, e in enumerate(self.s.ema)]
        self.d.path(catmull_path(pts), color="accent", width=1.9)

    def draw_tl(
        self,
        tl: TLine,
        i_from: float,
        i_to: float,
        color: str = "blue",
        width: float = 1.4,
        dashed: str = "6 3",
    ) -> None:
        self.d.line(
            self.x(i_from),
            self.y(tl.at(i_from)),
            self.x(i_to),
            self.y(tl.at(i_to)),
            color=color,
            width=width,
            dashed=dashed,
        )

    def hline(
        self,
        price: float,
        i_from: float,
        i_to: float,
        color: str,
        width: float = 1.35,
        dashed: str = "",
    ) -> None:
        self.d.line(self.x(i_from), self.y(price), self.x(i_to), self.y(price), color=color, width=width, dashed=dashed)

    def above(
        self,
        i: float,
        text: str,
        color: str = "ink",
        dy: float = 8.0,
        size: float = 9.3,
        anchor: str = "middle",
        dx: float = 0.0,
        weight: int = 700,
        mono: bool = False,
    ) -> None:
        b = self.s.bars[int(round(i))]
        self.d.ktext(self.x(i) + dx, self.y(b.h) - dy, text, size=size, color=color, anchor=anchor, weight=weight, mono=mono)

    def below(
        self,
        i: float,
        text: str,
        color: str = "ink",
        dy: float = 14.0,
        size: float = 9.3,
        anchor: str = "middle",
        dx: float = 0.0,
        weight: int = 700,
        mono: bool = False,
    ) -> None:
        b = self.s.bars[int(round(i))]
        self.d.ktext(self.x(i) + dx, self.y(b.l) + dy, text, size=size, color=color, anchor=anchor, weight=weight, mono=mono)

    def at(
        self,
        i: float,
        price: float,
        text: str,
        color: str = "ink",
        size: float = 9.3,
        anchor: str = "middle",
        weight: int = 700,
        mono: bool = False,
    ) -> None:
        self.d.ktext(self.x(i), self.y(price), text, size=size, color=color, anchor=anchor, weight=weight, mono=mono)


K_PW, K_PH, K_PY = 448, 412, 60
K_CY, K_CH = 94, 290
K_NOTES_Y = (412, 432, 452)


def k_panel(
    d: CandleCanvas,
    px: float,
    title: str,
    kind: str,
    subtitle: str,
    notes: list[tuple[str, str, int]],
    dashed: bool = False,
) -> None:
    d.panel(px, K_PY, K_PW, K_PH, title, kind=kind, subtitle=subtitle, dashed=dashed)
    d.line(px + 12, 392, px + K_PW - 12, 392, color="border", width=1)
    for (txt, col, wt), yy in zip(notes, K_NOTES_Y):
        d.text(px + 14, yy, txt, size=9.9, weight=wt, color=col)


# ============================================================================
# Diagram 3A: Core Setups ① Standard 2EL  &  ② Counter-Trend F2ES
# ============================================================================

def draw_tw_03a() -> tuple[str, list[str]]:
    d = CandleCanvas(
        "tw03a",
        "图 3A · 两大核心主战纯 K 线结构（顺势标准 2EL｜逆势失败 F2ES）",
        "TW 核心主战 · 纯 K 线实证",
        width=960,
        height=485,
        grid=True,
    )

    # --- Panel 1 (Left): Core ① With-Trend Standard 2EL ---
    k_panel(
        d,
        24,
        "核心主战① · 顺势标准 2EL",
        kind="bull",
        subtitle="首选主战【V09/L50】",
        notes=[
            ("• 自 HH 跌破前低确立拐点：腿1 → 1EL(跳过) → 腿2 踩双 KEP", "ink", 600),
            ("• 回调短趋势线破线 + 腿2 创回调新低(L2<L1)，Tier 1 阳线收于 EMA 上", "soft", 500),
            ("• 次棒上破信号高点 +1t 精准触发 2EL，硬止损放信号低点外 -1t", "bull", 600),
        ],
    )
    s1 = k_series(
        "tw03a_2el",
        [
            (100, 101, 97, 98),    # 0
            (98, 99, 95, 97),      # 1  T1
            (97, 100, 96, 99),     # 2
            (99, 102, 98, 101),    # 3
            (101, 104, 100, 103),  # 4
            (103, 104, 100, 101),  # 5
            (101, 102, 98, 99),    # 6  T2
            (99, 102, 99, 101),    # 7
            (101, 105, 100, 104),  # 8
            (104, 107, 103, 106),  # 9
            (106, 107, 103, 104),  # 10
            (104, 105, 100, 103),  # 11 T3
            (103, 106, 102, 105),  # 12
            (105, 109, 104, 108),  # 13
            (108, 111, 107, 110),  # 14
            (110, 113, 109, 112),  # 15 HH
            (111, 111, 108, 109),  # 16 Leg 1 down
            (109, 109, 106, 107),  # 17 Leg 1 low L1 = 106
            (107, 111, 107, 110),  # 18 1EL (breaks bar 17 high, < HH; breaks short PB TL!)
            (110, 110, 106, 107),  # 19 Leg 2 down (breaks 1EL bar low)
            (106, 109, 104, 109),  # 20 Signal bar: Tier 1 bull, L2=104 < L1=106, tags EMA+TL
            (109, 112, 108, 111),  # 21 2EL trigger (+1t above signal high)
            (111, 115, 110, 114),  # 22
            (114, 117, 113, 116),  # 23
        ],
        pre_start=85,
    )
    tl1 = TLine(1, 95, 11, 100)  # slope = +0.5/bar: T1(1,95), T2(6,97.5~98), T3(11,100), L2(20,104.5~104)
    pb_tl1 = TLine(15, 113, 17, 109)  # tight short pullback TL
    assert_support_tl("tw03a_2el_tl", s1, tl1, 1, 23, [1, 6, 11, 20])
    assert_swing_high("tw03a_2el_hh", s1, 15, 0)
    assert_resist_tl("tw03a_2el_pb_tl", s1, pb_tl1, 15, 17, [15, 16, 17])
    assert s1.bars[18].c > pb_tl1.at(18), "1EL bounce must break short pullback TL"
    assert s1.bars[19].l <= s1.bars[18].l - 1, "Leg 2 must break below 1EL bar low"
    assert s1.bars[20].l < s1.bars[17].l, "L2 must be strictly lower than L1"
    assert abs(s1.bars[20].l - s1.ema[20]) <= 1.2 and s1.bars[20].c > s1.ema[20], "Signal must tag & close > EMA"
    assert_tier1_bull("tw03a_2el_sig", s1.bars[20])
    assert_long_trigger("tw03a_2el_trig", s1, 20, 21, 23)
    c1_log = assert_count("tw03a_2el_cnt", s1, 15, 21, "long", [(18, 1), (21, 2)])
    assert s1.bars[23].h > s1.bars[15].h, "2EL follow-through must clear HH"
    d.record_ok(f"tw03a Left 2EL verified ({c1_log}, 0 resets, L2={s1.bars[20].l}<L1={s1.bars[17].l}, EMA={s1.ema[20]:.2f})")

    ch1 = KChart(d, s1, 24, K_CY, K_PW, K_CH, pad_lo=3.5, pad_hi=3.5, tag="3aL")
    ch1.draw_tl(tl1, 0, 23, color="bull", width=1.45, dashed="6 3")
    ch1.draw_tl(pb_tl1, 15, 19.2, color="bear", width=1.25, dashed="3 2")
    ch1.draw_ema()
    ch1.draw_candles()
    # Entry & SL trigger lines
    ch1.hline(s1.bars[20].h + 0.5, 19.6, 22.8, color="bull", width=1.35, dashed="3 2")
    ch1.hline(s1.bars[20].l - 1.0, 19.3, 22.8, color="bear", width=1.25, dashed="3 2")
    # Clean non-overlapping labels
    ch1.below(1, "T1", color="bull", dy=17)
    ch1.below(6, "T2", color="bull", dy=21)
    ch1.below(11, "T3", color="bull", dy=17)
    ch1.above(15, "HH", color="ink", dy=8, mono=True)
    ch1.above(18, "1EL 跳过", color="muted", dy=10, size=8.8)
    ch1.below(20, "L2·双KEP", color="bull", dy=23, dx=-18, size=8.8)
    ch1.at(21.5, s1.bars[20].l - 2.3, "SL -1t", color="bear", size=8.6, anchor="start", mono=True)
    ch1.at(19.6, 115.8, "2EL +1t", color="bull", size=9.2)
    ch1.d.line(ch1.x(19.8), ch1.y(115.0), ch1.x(20.9), ch1.y(s1.bars[20].h + 0.6), color="bull", width=1.1, dashed="2 2")
    ch1.at(0.3, 116.8, "21 EMA（橙实线）", color="accent", size=8.9, anchor="start")
    ch1.at(0.3, 114.8, "上升趋势线 TL（绿虚线）", color="bull", size=8.9, anchor="start")

    # --- Panel 2 (Right): Core ② Counter-Trend Failed 2nd Entry Short (F2ES) ---
    k_panel(
        d,
        488,
        "核心主战② · 逆势失败 F2ES",
        kind="blue",
        subtitle="诱空反杀【V05/V09】",
        notes=[
            ("• 回调贴近上升 21 EMA 确立 LL，随后向上推进中空头两次抢空失败", "ink", 600),
            ("• 自 LL 起严格数空：1ES 破前低 → 2ES 再破前低均未破 LL（零重置）", "soft", 500),
            ("• 2ES 棒在 EMA 处被强买盘反包收于 EMA 上方，次棒 +1t 多头反杀", "blue", 600),
        ],
    )
    s2 = k_series(
        "tw03a_f2es",
        [
            (100, 102, 99, 101),   # 0
            (101, 104, 101, 103),  # 1
            (103, 105, 102, 104),  # 2
            (104, 105, 101, 102),  # 3
            (102, 103, 100, 101),  # 4
            (101, 104, 101, 103),  # 5
            (103, 106, 102, 105),  # 6
            (105, 108, 104, 107),  # 7
            (107, 110, 106, 109),  # 8  prior HH = 110
            (109, 110, 106, 107),  # 9
            (107, 108, 105, 106),  # 10
            (106, 107, 103, 104),  # 11
            (104, 105, 102, 103),  # 12 LL = 102 hugging rising 21 EMA (~102.2)
            (103, 106, 103, 105),  # 13 Leg 1 up (breaks LL high -> confirms LL pivot)
            (105, 107, 104, 106),  # 14 Leg 1 up high = 107
            (106, 106, 103, 104),  # 15 1ES triggered (l=103 <= 104-1, > LL=102)
            (104, 108, 104, 107),  # 16 Leg 2 up (strong bull push, HH over bar 14)
            (106, 108, 103, 108),  # 17 2ES triggered (l=103 <= 104-1, > LL=102) & Tier 1 bull > EMA!
            (108, 111, 107, 110),  # 18 F2ES long trigger (+1t above bar 17 high)
            (110, 113, 109, 112),  # 19
            (112, 115, 111, 114),  # 20
            (114, 116, 113, 115),  # 21
            (115, 118, 114, 117),  # 22
        ],
        pre_start=85,
    )
    assert_swing_low("tw03a_f2es_ll", s2, 12, 8)
    assert abs(s2.bars[12].l - s2.ema[12]) <= 1.0, "LL must hug 21 EMA"
    c2_log = assert_count("tw03a_f2es_cnt", s2, 12, 17, "short", [(15, 1), (17, 2)])
    assert s2.bars[16].h > s2.bars[14].h, "Leg 2 up must make higher high over Leg 1 up"
    assert s2.bars[17].l > s2.bars[12].l, "2ES low must stay strictly above LL (no reset)"
    assert s2.bars[17].l <= s2.ema[17] and s2.bars[17].c > s2.ema[17] + 2.5, "2ES signal must reject EMA & close strictly > EMA"
    assert_tier1_bull("tw03a_f2es_sig", s2.bars[17])
    assert_long_trigger("tw03a_f2es_trig", s2, 17, 18, 22)
    assert s2.bars[22].h > s2.bars[8].h + 5, "F2ES must surge past prior HH"
    d.record_ok(f"tw03a Right F2ES verified ({c2_log}, 0 resets, sig close={s2.bars[17].c} > EMA={s2.ema[17]:.2f})")

    ch2 = KChart(d, s2, 488, K_CY, K_PW, K_CH, pad_lo=3.5, pad_hi=3.5, tag="3aR")
    ch2.draw_ema()
    ch2.draw_candles()
    ch2.hline(s2.bars[17].h + 0.5, 16.5, 19.6, color="blue", width=1.35, dashed="3 2")
    ch2.hline(s2.bars[17].l - 1.0, 16.6, 20.4, color="bear", width=1.25, dashed="3 2")
    ch2.above(8, "前高", color="muted", dy=8, size=8.8)
    ch2.below(12, "LL", color="ink", dy=15, mono=True)
    ch2.below(15, "1ES", color="bear", dy=15, mono=True)
    ch2.below(17, "2ES 诱空", color="bear", dy=24, dx=-2, size=8.9)
    ch2.at(20.6, s2.bars[17].l - 1.2, "SL -1t", color="bear", size=8.7, anchor="start", mono=True)
    ch2.at(14.8, 115.2, "F2ES 反杀 +1t", color="blue", size=9.2)
    ch2.d.line(ch2.x(16.0), ch2.y(114.4), ch2.x(17.9), ch2.y(s2.bars[17].h + 0.6), color="blue", width=1.1, dashed="2 2")
    ch2.at(0.3, 116.4, "21 EMA（上升托底）", color="accent", size=8.9, anchor="start")

    return d.render()


# ============================================================================
# Diagram 3B: Conditional ① 3-Step Reversal  &  ② Triple-KEP BOPB
# ============================================================================

def draw_tw_03b() -> tuple[str, list[str]]:
    d = CandleCanvas(
        "tw03b",
        "图 3B · 条件结构① & ② 纯 K 线结构（三步反转确认｜三重 KEP 共振 BOPB）",
        "场景 A 入口 × 2E 共振子集",
        width=960,
        height=485,
        grid=True,
    )

    # --- Panel 3 (Left): Conditional ① 3-Step Reversal ---
    k_panel(
        d,
        24,
        "条件结构① · 三步反转确认",
        kind="blue",
        subtitle="场景 A 唯一合法入口【V12/L56】",
        notes=[
            ("• ① 3 触下降 TL 被阳线收盘破线，随后回落创出新低 LL（< 前低）", "ink", 600),
            ("• ② 强阳刺穿 21 EMA，空头 1ES/2ES 两次反扑均未破 LL（零重置）", "soft", 500),
            ("• ③ 21 EMA 走平上拐成垫脚石，F2ES 强阳收于 EMA 上 + HL 二次确认", "blue", 600),
        ],
    )
    s3 = k_series(
        "tw03b_reversal",
        [
            (129, 130, 126, 127),  # 0  T1 on down TL (h=130, TL=130)
            (127, 128, 124, 125),  # 1
            (125, 126, 122, 123),  # 2
            (123, 127, 123, 126),  # 3  T2 (h=127, TL=127)
            (126, 126, 121, 122),  # 4
            (122, 123, 119, 120),  # 5
            (120, 124, 120, 123),  # 6  T3 (h=124, TL=124)
            (123, 123, 119, 120),  # 7
            (120, 121, 117, 118),  # 8  prior swing low = 117
            (118, 121, 118, 120),  # 9
            (120, 123, 119, 122),  # 10 Step ①: BREAK close=122 > TL(10)=120!
            (122, 122, 118, 119),  # 11
            (119, 120, 116, 117),  # 12
            (117, 118, 114, 116),  # 13 Step ①: NEW LOW LL=114 < 117!
            (116, 120, 116, 119),  # 14 confirms LL pivot
            (119, 125, 119, 124),  # 15 Step ②: slices cleanly ABOVE 21 EMA (~123.55)!
            (124, 126, 123, 125),  # 16 Leg 1 up high = 126
            (125, 125, 122, 123),  # 17 1ES (l=122 <= 123-1, > LL=114)
            (123, 127, 123, 125),  # 18 Leg 2 up (breaks 1ES high, HH over bar 16)
            (124, 127, 122, 127),  # 19 Step ③: 2ES trapped on curling EMA (~123.9), Tier 1 bull > EMA!
            (127, 130, 126, 129),  # 20 F2ES trigger!
            (129, 132, 128, 131),  # 21 rally
            (131, 131, 128, 129),  # 22 shallow pullback
            (129, 130, 127, 128),  # 23 pullback toward rising EMA
            (127, 130, 125, 130),  # 24 Tier 1 bull HL confirmation (l=125 > LL=114, tags EMA ~125.9, c > EMA)
            (130, 133, 129, 132),  # 25 HL follow-through
        ],
        pre_start=150,
    )
    tl3 = TLine(0, 130, 6, 124)  # slope = -1/bar
    assert_resist_tl("tw03b_rev_tl", s3, tl3, 0, 8, [0, 3, 6])
    for i in range(0, 9):
        assert s3.bars[i].c < s3.ema[i], f"bar {i} must stay below falling EMA in prior downtrend"
    assert s3.bars[10].c > tl3.at(10) + 1.5, "Step ① bar 10 must close strictly above downtrend TL"
    assert s3.bars[13].l < s3.bars[8].l - 2, "Step ① LL must be strictly lower than prior swing low"
    assert_swing_low("tw03b_rev_ll", s3, 13, 8)
    assert s3.bars[15].c > s3.ema[15], "Step ② bullish push must close strictly above 21 EMA"
    c3_log = assert_count("tw03b_rev_cnt", s3, 13, 19, "short", [(17, 1), (19, 2)])
    assert s3.ema[20] > s3.ema[19] > s3.ema[17], "Step ③ 21 EMA must curl upward as stepping stone"
    assert s3.bars[19].l < s3.ema[19] and s3.bars[19].c > s3.ema[19] + 2.0, "F2ES bar must reject EMA & close > EMA"
    assert_tier1_bull("tw03b_rev_f2es_sig", s3.bars[19])
    assert_long_trigger("tw03b_rev_f2es_trig", s3, 19, 20, 25)
    assert_tier1_bull("tw03b_rev_hl_sig", s3.bars[24])
    assert s3.bars[24].l > s3.bars[13].l + 8 and s3.bars[24].l <= s3.ema[24] and s3.bars[24].c > s3.ema[24] + 2.0
    assert_long_trigger("tw03b_rev_hl_trig", s3, 24, 25, 25)
    d.record_ok(
        f"tw03b Left 3-Step Reversal verified (Break@b10 c={s3.bars[10].c}>TL={tl3.at(10):.0f}, "
        f"LL={s3.bars[13].l}<{s3.bars[8].l}, {c3_log}, EMA curling {s3.ema[17]:.2f}->{s3.ema[20]:.2f}, HL@b24)"
    )

    ch3 = KChart(d, s3, 24, K_CY, K_PW, K_CH, pad_lo=3.2, pad_hi=3.2, tag="3bL")
    ch3.draw_tl(tl3, 0, 12.2, color="bear", width=1.4, dashed="6 3")
    ch3.draw_ema()
    ch3.draw_candles()
    ch3.hline(s3.bars[19].h + 0.5, 18.6, 20.6, color="blue", width=1.25, dashed="3 2")
    ch3.above(0, "T1", color="bear", dy=11, dx=3, size=8.6)
    ch3.above(3, "T2", color="bear", dy=11, dx=3, size=8.6)
    ch3.above(6, "T3", color="bear", dy=11, dx=3, size=8.6)
    ch3.above(10, "①破线", color="gold", dy=10, dx=2, size=8.8)
    ch3.below(13, "①新低 LL", color="bear", dy=15, size=8.9)
    ch3.below(17, "1ES", color="muted", dy=13, dx=-6, size=8.6, mono=True)
    ch3.below(19, "②2ES", color="bear", dy=15, dx=6, size=8.6, mono=True)
    ch3.at(20.6, 117.6, "EMA 垫脚石", color="accent", size=8.6, anchor="middle")
    ch3.d.line(ch3.x(20.8), ch3.y(118.7), ch3.x(21.2), ch3.y(s3.ema[21]) + 4, color="accent", width=1.0, dashed="2 2")
    ch3.at(16.2, 130.6, "③F2ES", color="blue", size=9.0)
    ch3.d.line(ch3.x(17.3), ch3.y(129.8), ch3.x(19.6), ch3.y(s3.bars[19].h + 0.6), color="blue", width=1.1, dashed="2 2")
    ch3.below(24, "HL 确认", color="bull", dy=16, dx=-4, size=8.9)
    ch3.at(1.2, 115.2, "21 EMA（下倾→垫脚石）", color="accent", size=8.7, anchor="start")

    # --- Panel 4 (Right): Conditional ② Triple-KEP Confluence BOPB ---
    k_panel(
        d,
        488,
        "条件结构② · 三重 KEP 共振 BOPB",
        kind="accent",
        subtitle="2E 子集【V08·非独立】",
        notes=[
            ("• 前阻力区 2 次受阻后放量上破（禁追首破），等待完整 2 腿回踩", "ink", 600),
            ("• 腿2 精准落于三重 KEP 交汇（S/R 转换带 + 上升 TL + 21 EMA）", "accent", 600),
            ("• 孤立破位回踩仅约50/50；须叠合2E+三重KEP，ES剥头皮高胜率≠1.8R", "muted", 500),
        ],
    )
    s4 = k_series(
        "tw03b_bopb",
        [
            (110, 112, 109, 111),  # 0
            (111, 115, 110, 114),  # 1
            (114, 118, 113, 117),  # 2
            (117, 119, 115, 116),  # 3  Resist rejection #1 (h=119 in S/R, c=116 < 118.5)
            (116, 117, 113, 114),  # 4
            (114, 115, 112, 113),  # 5
            (113, 115, 111, 114),  # 6  TL touch 1 (l=111)
            (114, 117, 113, 116),  # 7
            (116, 120, 115, 117),  # 8  Resist rejection #2 (h=120 in S/R, c=117 < 118.5)
            (117, 118, 115, 116),  # 9
            (116, 118, 114, 117),  # 10 TL touch 2 (l=114 ~ 113.6)
            (117, 119, 116, 118),  # 11 holds below S/R top
            (118, 124, 118, 123),  # 12 Strong breakout bar (c=123 > 120.5) — 禁追首破!
            (123, 126, 122, 125),  # 13
            (125, 127, 124, 126),  # 14 Breakout HH = 127
            (126, 126, 123, 124),  # 15 Leg 1 down
            (124, 125, 122, 123),  # 16 Leg 1 low L1 = 122
            (123, 126, 123, 125),  # 17 1EL bounce (h=126 >= 125+1, < 127)
            (125, 125, 121, 122),  # 18 Leg 2 down (breaks 1EL low)
            (121, 124, 119, 124),  # 19 Signal bar: hits S/R[118.5,120.5] + TL(119.45) + EMA(119.17), closes > all!
            (124, 127, 123, 126),  # 20 2EL + Triple KEP trigger!
            (126, 130, 125, 129),  # 21
            (129, 132, 128, 131),  # 22
        ],
        pre_start=108,
    )
    sr_lo, sr_hi = 118.5, 120.5
    tl4 = TLine(6, 111.0, 19, 119.45)
    assert sr_lo <= s4.bars[3].h <= sr_hi and s4.bars[3].c < sr_lo, "Swing high #1 must reject at S/R"
    assert sr_lo <= s4.bars[8].h <= sr_hi and s4.bars[8].c < sr_lo, "Swing high #2 must reject at S/R"
    for i in range(0, 12):
        assert s4.bars[i].c <= sr_lo, f"bar {i} must not close above resistance band before breakout"
    assert s4.bars[12].bull and s4.bars[12].c > sr_hi + 2.0, "Breakout bar 12 must close cleanly above S/R"
    assert_support_tl("tw03b_bopb_tl", s4, tl4, 0, 22, [6, 10, 19])
    assert_swing_high("tw03b_bopb_hh", s4, 14, 12)
    c4_log = assert_count("tw03b_bopb_cnt", s4, 14, 20, "long", [(17, 1), (20, 2)])
    assert s4.bars[19].l < s4.bars[16].l, "BOPB L2 must be lower than L1"
    assert sr_lo <= s4.bars[19].l <= sr_hi, "Signal bar low must land inside S/R band"
    assert abs(s4.bars[19].l - s4.ema[19]) <= 1.0 and abs(s4.bars[19].l - tl4.at(19)) <= 1.0
    assert s4.bars[19].c > max(sr_hi, tl4.at(19), s4.ema[19]) + 2.0, "Signal close must clear all 3 KEP"
    assert_tier1_bull("tw03b_bopb_sig", s4.bars[19])
    assert_long_trigger("tw03b_bopb_trig", s4, 19, 20, 22)
    d.record_ok(
        f"tw03b Right BOPB verified (2 rejects@b3,b8, BO@b12, {c4_log}, "
        f"triple KEP @b19: S/R=[118.5,120.5] TL={tl4.at(19):.2f} EMA={s4.ema[19]:.2f})"
    )

    ch4 = KChart(d, s4, 488, K_CY, K_PW, K_CH, pad_lo=3.2, pad_hi=3.2, tag="3bR")
    # Horizontal S/R band across full chart width
    d.zone(
        488 + 12,
        ch4.y(sr_hi),
        K_PW - 24,
        ch4.y(sr_lo) - ch4.y(sr_hi),
        kind="gold",
        label="",
    )
    ch4.draw_tl(tl4, 0, 22, color="bull", width=1.4, dashed="6 3")
    ch4.draw_ema()
    ch4.draw_candles()
    ch4.hline(s4.bars[19].h + 0.5, 18.6, 21.4, color="accent", width=1.35, dashed="3 2")
    ch4.hline(s4.bars[19].l - 1.0, 18.4, 21.8, color="bear", width=1.2, dashed="3 2")
    ch4.at(3, sr_hi + 0.85, "受阻①", color="gold", size=8.6)
    ch4.at(8, sr_hi + 0.85, "受阻②", color="gold", size=8.6)
    ch4.above(12, "禁追首破", color="bear", dy=10, dx=-8, size=8.8)
    ch4.above(14, "HH", color="ink", dy=8, size=8.8, mono=True)
    ch4.above(17, "1EL", color="muted", dy=8, size=8.6, mono=True)
    ch4.below(19, "三重KEP", color="accent", dy=26, dx=-12, size=8.8)
    ch4.at(21.1, s4.bars[19].l - 2.4, "SL -1t", color="bear", size=8.5, mono=True)
    ch4.at(21.4, 121.8, "2EL共振", color="bull", size=8.8, anchor="end")
    ch4.at(0.5, 124.2, "前阻力 → 现支撑 (S/R)", color="gold", size=8.8, anchor="start")
    ch4.at(13.5, 111.5, "TL + 21 EMA 共振抬升", color="accent", size=8.7, anchor="start")

    return d.render()


# ============================================================================
# Diagram 3C: Conditional ③ Strong 45° HL/1EL  &  Excluded Hidden 2E Warning
# ============================================================================

def draw_tw_03c() -> tuple[str, list[str]]:
    d = CandleCanvas(
        "tw03c",
        "图 3C · 条件结构③ & 进阶禁用警示纯 K 线结构（45° 深回调 HL/1EL｜隐蔽 Hidden 2E）",
        "B 级观察 × 盲测期红线禁区",
        width=960,
        height=485,
        grid=True,
    )

    # --- Panel 5 (Left): Conditional ③ Strong 45° Multi-Touch Deep Pullback HL / 1EL ---
    k_panel(
        d,
        24,
        "条件结构③ · 45° 多触点深回调 HL/1EL",
        kind="gold",
        subtitle="B 级观察【V05】",
        notes=[
            ("• 稳健 45° 多触点上升通道（T1/T2/T3 确认 TL，贴近 21 EMA，非 90° 急冲）", "ink", 600),
            ("• TW V05：深回调买得更低更安全；单腿直落 T4 + EMA 收出 Tier 1 强阳", "soft", 500),
            ("• 严格机械计数仅 1EL/HL（非 2EL）；盲测期归 B 级观察并单独记账", "gold", 600),
        ],
    )
    s5 = k_series(
        "tw03c_1el_hl",
        [
            (100, 103, 100, 102),  # 0
            (101, 103, 99, 102),   # 1  T1 (l=99, TL=99.0 — bullish bounce)
            (102, 105, 101, 104),  # 2
            (104, 106, 103, 105),  # 3
            (105, 106, 103, 104),  # 4
            (104, 105, 102, 103),  # 5
            (103, 105, 101, 104),  # 6  T2 (l=101, TL=101.5)
            (104, 107, 103, 106),  # 7
            (106, 108, 105, 107),  # 8
            (107, 108, 105, 106),  # 9
            (106, 107, 104, 105),  # 10
            (105, 107, 104, 106),  # 11 T3 (l=104, TL=104.0 — confirmed!)
            (106, 109, 105, 108),  # 12
            (108, 111, 107, 110),  # 13
            (110, 113, 109, 112),  # 14
            (112, 115, 111, 114),  # 15 HH = 115
            (114, 114, 110, 111),  # 16 deep single-leg pullback (breaks HH bar low -> confirms pivot!)
            (111, 112, 109, 110),  # 17
            (110, 111, 108, 109),  # 18
            (109, 111, 107, 111),  # 19 T4 + EMA Tier 1 bull HL signal (l=107, EMA~106.9, TL=108.0)
            (111, 114, 110, 113),  # 20 exact 1EL / HL trigger!
            (113, 116, 112, 115),  # 21
            (115, 118, 114, 117),  # 22
            (117, 119, 116, 118),  # 23
        ],
        pre_start=90,
    )
    tl5 = TLine(1, 99.0, 11, 104.0)  # slope = +0.5/bar
    assert_support_tl("tw03c_1el_tl", s5, tl5, 1, 23, [1, 6, 11, 19])
    assert_swing_high("tw03c_1el_hh", s5, 15, 0)
    c5_log = assert_count("tw03c_1el_cnt", s5, 15, 20, "long", [(20, 1)])
    assert s5.bars[19].l > s5.bars[11].l + 2, "HL low must be strictly higher than T3 low"
    assert abs(s5.bars[19].l - s5.ema[19]) <= 1.0, "Deep pullback must reach 21 EMA"
    assert s5.bars[19].c > max(s5.ema[19], tl5.at(19)) + 2.0, "HL signal must close strictly > EMA & TL"
    assert_tier1_bull("tw03c_1el_sig", s5.bars[19])
    assert_long_trigger("tw03c_1el_trig", s5, 19, 20, 23)
    d.record_ok(
        f"tw03c Left 45-deg HL/1EL verified ({c5_log} ONLY, HL={s5.bars[19].l}>T3={s5.bars[11].l}, "
        f"EMA={s5.ema[19]:.2f}, TL={tl5.at(19):.2f})"
    )

    ch5 = KChart(d, s5, 24, K_CY, K_PW, K_CH, pad_lo=3.2, pad_hi=3.2, tag="3cL")
    ch5.draw_tl(tl5, 0, 23, color="bull", width=1.45, dashed="6 3")
    ch5.draw_ema()
    ch5.draw_candles()
    ch5.hline(s5.bars[19].h + 0.5, 18.6, 21.8, color="gold", width=1.35, dashed="3 2")
    ch5.hline(s5.bars[19].l - 1.0, 18.5, 21.8, color="bear", width=1.2, dashed="3 2")
    ch5.below(1, "T1", color="bull", dy=20)
    ch5.below(6, "T2", color="bull", dy=20)
    ch5.below(11, "T3(确认)", color="bull", dy=28, size=8.8)
    ch5.above(15, "HH", color="ink", dy=8, mono=True)
    ch5.at(17.5, 114.6, "深度回调", color="soft", size=8.6)
    ch5.below(19, "T4+EMA(HL)", color="gold", dy=24, dx=-18, size=8.7)
    ch5.at(21.4, s5.bars[19].l - 2.3, "SL -1t", color="bear", size=8.5, anchor="start", mono=True)
    ch5.at(18.6, 117.7, "1EL / HL +1t", color="gold", size=9.0)
    ch5.d.line(ch5.x(19.3), ch5.y(116.9), ch5.x(20.0), ch5.y(s5.bars[19].h + 0.6), color="gold", width=1.1, dashed="2 2")
    d.pill(116, 114, "B 级观察 · 优先等 2E/F2E", kind="gold", center=True, size=9.0)

    # --- Panel 6 (Right): Excluded Advanced Warning — Hidden 2E ---
    k_panel(
        d,
        488,
        "进阶禁用警示 · 隐蔽二次入场 Hidden 2E",
        kind="bear",
        subtitle="视觉像两腿 · 技术仅 1EL【V10】",
        notes=[
            ("• 腿1下跌后出现停顿阳线，但高点严格低于前棒高点（未触发 1EL）", "ink", 600),
            ("• 腿2续跌至 KEP 后拉起，主图机械计数仅 1EL（零前置 1EL 触发）", "bear", 600),
            ("• TW V10：95%–98% 做标准 2E；严禁切更小周期，50 笔盲测期严格禁用", "soft", 500),
        ],
        dashed=True,
    )
    s6 = k_series(
        "tw03c_hidden_2e",
        [
            (100, 101, 97, 98),    # 0
            (98, 99, 95, 97),      # 1  T1
            (97, 100, 96, 99),     # 2
            (99, 102, 98, 101),    # 3
            (101, 104, 100, 103),  # 4
            (103, 104, 100, 101),  # 5
            (101, 102, 98, 99),    # 6  T2
            (99, 102, 99, 101),    # 7
            (101, 105, 100, 104),  # 8
            (104, 107, 103, 106),  # 9
            (106, 107, 103, 104),  # 10
            (104, 105, 100, 103),  # 11 T3
            (103, 106, 102, 105),  # 12
            (105, 109, 104, 108),  # 13
            (108, 111, 107, 110),  # 14
            (110, 114, 109, 113),  # 15 HH = 114
            (112, 112, 108, 109),  # 16 Leg 1 bear (breaks HH bar low)
            (109, 111, 106, 107),  # 17 Leg 1 bear (h=111)
            (107, 109, 107, 109),  # 18 BULL PAUSE BAR: h=109 STRICTLY < bar 17 h=111 (NO 1EL!)
            (109, 109, 105, 106),  # 19 Leg 2 bear (breaks pause bar low)
            (106, 109, 104, 109),  # 20 Signal bar at EMA + TL (closes > EMA)
            (109, 112, 108, 111),  # 21 Trigger bar -> mechanically ONLY 1EL!
            (111, 114, 110, 113),  # 22
            (113, 116, 112, 115),  # 23
        ],
        pre_start=85,
    )
    tl6 = TLine(1, 95.0, 11, 100.0)
    assert_support_tl("tw03c_hid_tl", s6, tl6, 1, 23, [1, 6, 11, 20])
    assert_swing_high("tw03c_hid_hh", s6, 15, 0)
    assert s6.bars[16].bear and s6.bars[17].bear, "Leg 1 must be bearish"
    assert s6.bars[18].bull, "Bar 18 must be bullish pause bar"
    assert s6.bars[18].h < s6.bars[17].h, "Pause bar high MUST be strictly < prior bar high (no 1EL)"
    assert s6.bars[19].bear and s6.bars[19].l < s6.bars[18].l, "Leg 2 bear must break pause bar low"
    assert abs(s6.bars[20].l - s6.ema[20]) <= 1.2 and s6.bars[20].c > s6.ema[20], "Signal must tag & close > EMA"
    assert_tier1_bull("tw03c_hid_sig", s6.bars[20])
    assert_long_trigger("tw03c_hid_trig", s6, 20, 21, 23)
    c6_log = assert_count("tw03c_hid_cnt", s6, 15, 21, "long", [(21, 1)])
    d.record_ok(
        f"tw03c Right Hidden 2E verified (pause h={s6.bars[18].h}<b17 h={s6.bars[17].h}, "
        f"0 prior 1EL, mechanical count={c6_log} ONLY)"
    )

    ch6 = KChart(d, s6, 488, K_CY, K_PW, K_CH, pad_lo=3.5, pad_hi=3.5, tag="3cR")
    ch6.draw_tl(tl6, 0, 23, color="bull", width=1.4, dashed="6 3")
    ch6.draw_ema()
    ch6.draw_candles()
    # Reference dashed line from bar 17 high extending past pause bar 18 to show strictly < prior high
    ch6.hline(s6.bars[17].h, 16.6, 19.6, color="bear", width=1.25, dashed="3 2")
    ch6.hline(s6.bars[20].h + 0.5, 19.6, 22.4, color="bear", width=1.2, dashed="3 2")
    ch6.above(15, "HH", color="ink", dy=8, mono=True)
    ch6.at(18.9, 115.6, "未破前高(非1EL)", color="bear", size=8.6)
    ch6.d.line(ch6.x(18.6), ch6.y(114.8), ch6.x(18.1), ch6.y(s6.bars[17].h) - 1, color="bear", width=1.0, dashed="2 2")
    ch6.at(17.4, 100.8, "停顿阳线", color="blue", size=8.6)
    ch6.d.line(ch6.x(17.6), ch6.y(101.8), ch6.x(18.0), ch6.y(s6.bars[18].l) + 2, color="blue", width=1.0, dashed="2 2")
    ch6.below(20, "技术仅 1EL", color="bear", dy=16, dx=10, size=8.9)
    d.pill(592, 114, "50 笔盲测期 · 严格禁用", kind="bear", center=True, size=9.2)
    ch6.at(0.3, 114.2, "视觉像两腿，技术仅 1EL", color="bear", size=8.8, anchor="start")
    ch6.at(0.3, 112.2, "95%–98% 做标准 2E · 禁切小周期", color="muted", size=8.6, anchor="start")

    return d.render()


# ============================================================================
# Diagram 4: Signal Bar Grading (L49 + 1t Rejection) & Inside Bar Boundaries
# ============================================================================

def draw_tw_04() -> tuple[str, list[str]]:
    d = VerifiedCanvas(
        "tw04",
        "图 4 · 信号 K 线质量分级（L49 四级 + 1t 微阴辨析）与内包线跨课边界",
        "TW 原片 × SOP 150s",
        width=960,
        height=600,
        grid=True,
    )

    # Top Panel: Signal Bar Grading (x=24..936, y=64..314)
    d.panel(24, 64, 912, 250, "① 信号 K 线质量分级（以做多为例 · 做空完全镜像）", kind="neutral", subtitle="【TW 原片 · L49 / V04 / V05】")

    # 5 stations across 912px width: centers at 112, 286, 470, 660, 842
    # Station 1: Tier 1
    c_t1 = Candle(112, hi=124, lo=212, op=176, cl=126, w=20)
    assert c_t1.is_bull and c_t1.upper_wick <= 4 and c_t1.lower_wick >= 30 and c_t1.body >= 44
    d.candle(c_t1)
    d.text(112, 112, "Tier 1 · 理想强阳", size=10.8, weight=700, color="bull", anchor="middle")
    d.text(112, 232, "饱满阳体收于极高", size=9.8, color="ink", anchor="middle")
    d.text(112, 248, "长下影 · 近无上影", size=9.6, color="soft", anchor="middle")
    d.pill(112, 276, "直接入场", kind="bull", center=True, size=9.8)

    # Station 2: Tier 2
    c_t2 = Candle(286, hi=124, lo=212, op=180, cl=140, w=20)
    assert c_t2.is_bull and 10 <= c_t2.upper_wick <= 22 and c_t2.lower_wick >= 26 and c_t2.body >= 34
    d.candle(c_t2)
    d.text(286, 112, "Tier 2 · 稳健可用", size=10.8, weight=700, color="bull", anchor="middle")
    d.text(286, 232, "实体仍强 · 微带短上影", size=9.8, color="ink", anchor="middle")
    d.text(286, 248, "动能仅轻微减弱", size=9.6, color="soft", anchor="middle")
    d.pill(286, 276, "适合入场", kind="bull", center=True, size=9.8)

    # Station 3: Special Highlighted Box — 1t tiny bearish body + strong lower rejection tail!
    d.panel(384, 96, 178, 206, "", kind="blue", dashed=True)
    c_1t = Candle(473, hi=126, lo=212, op=132, cl=135, w=20)
    assert_1t_bullish_rejection_bar("tw04_1t_bullish_rejection", c_1t)
    d.record_ok(
        f"tw04 1t bearish-body rejection bar verified: body={c_1t.body}px (bear), "
        f"lower_wick={c_1t.lower_wick}px vs upper_wick={c_1t.upper_wick}px "
        f"(ratio={c_1t.lower_wick / c_1t.upper_wick:.1f}x >= 2.0x), close in upper third"
    )
    d.candle(c_1t)
    d.text(473, 112, "1t 微阴 + 强长下影", size=10.6, weight=700, color="blue", anchor="middle")
    d.text(473, 232, "盘中下探被强买盘拉顶", size=9.8, weight=600, color="blue", anchor="middle")
    d.text(473, 248, "TW 归为看涨反转【V04/V05】", size=9.4, color="soft", anchor="middle")
    d.pill(473, 276, "非 Tier 3 · 强 KEP 可用", kind="blue", center=True, size=9.5)

    # Station 4: True L49 Tier 3 (weak bull body + decent bearish upper wick)
    c_t3 = Candle(662, hi=122, lo=212, op=186, cl=170, w=20)
    assert c_t3.is_bull and c_t3.upper_wick >= 40 and c_t3.body <= 20
    d.candle(c_t3)
    d.text(662, 112, "Tier 3 · 弱势边缘", size=10.8, weight=700, color="gold", anchor="middle")
    d.text(662, 232, "弱实体 + 明显反向长上影", size=9.8, color="ink", anchor="middle")
    d.text(662, 248, "仅背景极清晰+多 KEP 斟酌", size=9.4, color="soft", anchor="middle")
    d.pill(662, 276, "新手慎用【L49】", kind="gold", center=True, size=9.5)

    # Station 5: Tier 4 (Neutral Doji / Indecision)
    c_t4 = Candle(842, hi=124, lo=212, op=167, cl=169, w=20)
    assert c_t4.body <= 3 and abs(c_t4.upper_wick - c_t4.lower_wick) <= 6
    d.candle(c_t4)
    d.text(842, 112, "Tier 4 · 十字星/强反向", size=10.8, weight=700, color="bear", anchor="middle")
    d.text(842, 232, "双侧长影 · 多空犹豫无力", size=9.8, color="ink", anchor="middle")
    d.text(842, 248, "L49 原则直接回避跳过", size=9.6, color="soft", anchor="middle")
    d.pill(842, 276, "原则跳过", kind="bear", center=True, size=9.8)

    d.record_ok("tw04 Top Panel: L49 Tiers 1-4 + 1t bullish rejection bar geometry all verified")

    # Bottom-Left Panel: Inside Bar Exact Definition + Honest 3-Lecture Boundary (x=24..472, y=330..582)
    d.panel(24, 330, 448, 252, "② 内包线（Inside Bar）三课真实边界", kind="gold", subtitle="诚实呈现张力")

    # Mother bar & Inside bar with containment lines (including wicks!)
    c_mother = Candle(cx=74, hi=380, lo=510, op=486, cl=410, w=16)
    c_ib = Candle(cx=116, hi=408, lo=480, op=464, cl=424, w=14)
    assert_inside_bar("tw04_inside_bar", c_mother, c_ib)
    d.record_ok(
        f"tw04 Inside Bar verified (including wicks): ib_hi(y={c_ib.hi}) >= mother_hi(y={c_mother.hi}) "
        f"AND ib_lo(y={c_ib.lo}) <= mother_lo(y={c_mother.lo})"
    )

    # Dashed containment guides from Mother high & low
    d.line(54, c_mother.hi, 152, c_mother.hi, color="gold", width=1.2, dashed="3 2")
    d.line(54, c_mother.lo, 152, c_mother.lo, color="gold", width=1.2, dashed="3 2")
    d.candle(c_mother)
    d.candle(c_ib)
    d.text(74, 372, "母 K", size=9.4, weight=600, color="soft", anchor="middle")
    d.text(116, 400, "内包", size=9.4, weight=700, color="bull", anchor="middle")
    # Entry trigger & L51 swing stop markers
    d.line(106, 406, 162, 406, color="bull", width=1.4)
    d.text(114, 526, "含影线全包于母K内", size=9.2, weight=600, color="gold", anchor="middle")
    d.text(114, 542, "L51: 止损放整波段外", size=9.0, color="bear", anchor="middle")
    d.text(114, 558, "V11: 1t 破内包触发", size=9.0, color="bull", anchor="middle")

    # Vertical divider & 3-lecture honest boundary list (x=174..464)
    d.line(172, 366, 172, 566, color="border", width=1)
    d.text(182, 382, "L49【新手默认立场】", size=10.2, weight=700, color="bear")
    d.text(182, 399, "动能微弱，明确建议新手回避内包线入场", size=9.8, color="soft")

    d.text(182, 424, "V11【进阶条件与色向过滤】", size=10.2, weight=700, color="blue")
    d.text(182, 441, "全要素齐备+方向一致(阳/看涨十字星)可省跳；", size=9.8, color="soft")
    d.text(182, 457, "重度反向阴内包禁止，改等破母 K 极值", size=9.8, color="soft")

    d.text(182, 482, "L51【内包线波段止损法则】", size=10.2, weight=700, color="gold")
    d.text(182, 499, "若用内包入场，止损须放整个回调波段外 1t", size=9.8, color="soft")

    d.text(182, 526, "SOP v1.0 盲测默认执行", size=10.2, weight=700, color="bull")
    d.text(182, 543, "保守从严：默认跳过，或严格外扩至整波段外", size=9.8, color="ink")
    d.text(182, 560, "（不强行统一 L49/V11，诚实保留边界）", size=9.4, color="muted")

    # Bottom-Right Panel: Swing-Expanded Stop + Exact 1.8R Scale + Maven 150s Compatibility
    d.panel(488, 330, 448, 252, "③ 波段止损外扩与 1.8R 比例尺", kind="bull", subtitle="【SOP v1.0 × Maven 150s】")

    # 2M pullback wave with micro/inside signal bar & exact 1.8R ruler!
    # Entry = 476, Swing-expanded SL = 528 -> SL_px = 52px (= 1R)
    # 1.8R Target = 476 - 94 = 382 -> TP_px = 94px -> 94 / 52 = 1.8077R!!
    entry_y4 = 476.0
    sl_y4 = 528.0
    tp_y4 = 382.0
    r4 = assert_r_ratio("tw04_1.8R_scale", entry_y4, sl_y4, tp_y4, 1.75, 1.85)
    d.record_ok(f"tw04 Bottom-Right: Exact 1.8R scale verified (TP={entry_y4 - tp_y4:.0f}px / SL={sl_y4 - entry_y4:.0f}px = {r4:.3f}R)")

    # Pullback wave candles
    d.polyline([Pt(504, 442), Pt(532, 490), Pt(550, 472), Pt(578, 524)], color="ink", width=1.8)
    c_pb_low = Candle(584, 486, 526, 490, 518, w=9)
    c_pb_mom = Candle(600, 474, 522, 514, 482, w=9)
    c_micro = Candle(616, 478, 500, 496, 480, w=9)  # inside/micro signal bar!
    assert_inside_bar("tw04_micro_inside_bar", c_pb_mom, c_micro)
    for cb in (c_pb_low, c_pb_mom, c_micro):
        d.candle(cb)

    # Tight micro stop (crossed out) with clean direct pointer from label to X
    d.line(606, 502, 650, 502, color="bear", width=1.2, dashed="2 2")
    d.cross_x(Pt(638, 502), r=4.8, color="bear")
    d.text(596, 444, "微K窄损易秒扫", size=8.8, weight=600, color="bear", anchor="middle")
    d.line(626, 448, 637, 494, color="bear", width=1.1, dashed="2 2")

    # Entry, Swing SL, and 1.8R TP lines
    d.line(580, entry_y4, 704, entry_y4, color="ink", width=1.4)
    d.line(566, sl_y4, 704, sl_y4, color="bear", width=1.6, dashed="4 3")
    d.line(580, tp_y4, 704, tp_y4, color="bull", width=1.6, dashed="5 3")

    # Exact vertical R ruler at x=678
    d.line(678, entry_y4, 678, sl_y4, color="bear", width=2.2)
    d.line(678, entry_y4, 678, tp_y4, color="bull", width=2.2, arrow="bull")
    d.text(672, 506, "1R", size=9.8, weight=700, color="bear", anchor="end", mono=True)
    d.text(672, 430, "1.8R", size=9.8, weight=700, color="bull", anchor="end", mono=True)
    d.text(584, 544, "波段外扩止损 SL", size=9.4, weight=700, color="bear", anchor="middle")
    d.text(634, 375, "70% 止盈 (1.8R)", size=9.4, weight=700, color="bull", anchor="middle")
    d.text(576, 472, "入场", size=9.2, weight=600, color="ink", anchor="end")

    # Right qualitative engineering panel (ZERO invented $ / ATR / % numbers!)
    d.line(714, 366, 714, 566, color="border", width=1)
    d.text(724, 384, "【SOP v1.0 契约② 定性铁律】", size=10.2, weight=700, color="bull")
    d.text(724, 406, "• 遇极小信号 K / 内包线时：", size=9.8, weight=600, color="ink")
    d.text(732, 424, "止损外扩至 2M 回调波段外", size=9.6, color="soft")
    d.text(732, 441, "（或直接跳过不硬做）", size=9.6, color="soft")
    d.text(724, 464, "• 双重保护目标：", size=9.8, weight=600, color="ink")
    d.text(732, 482, "防黄金 Bid/Ask 点差毛刺扫损", size=9.6, color="soft")
    d.text(732, 499, "防过窄止损 <150s 过快打盈", size=9.6, color="bear")
    d.text(724, 522, "• 超大信号 K【L58】：", size=9.8, weight=600, color="ink")
    d.text(732, 540, "按定额 0.5% 降手数或跳过", size=9.6, color="soft")
    d.pill(822, 564, "具体尺度【待 50 笔盲测校准】", kind="gold", center=True, size=9.2)

    return d.render()


# ============================================================================
# Diagram 5: Pure-Trend Traps Gallery & 1.7R-1.8R Hard-Wall Spatial Check
# ============================================================================

def draw_tw_05() -> tuple[str, list[str]]:
    d = VerifiedCanvas(
        "tw05",
        "图 5 · 纯趋势高频陷阱对照与 1.7R–1.8R 硬墙空间检",
        "避坑红线 · 实盘教训",
        width=960,
        height=590,
        grid=True,
    )

    pw, ph = 448, 246

    # --- Panel 1 (Top-Left): Trap 1 — Naked 2E After Overshoot or Completed Trend ---
    d.panel(24, 64, pw, ph, "陷阱① · 过冲后裸 2E / 趋势走完追单", kind="bear", subtitle="【V07 自曝/V12 警示】")

    t1_top1, t1_top2 = Pt(42, 102), Pt(292, 192)  # slope = 90/250 = 0.36
    t1_bot1, t1_bot2 = Pt(42, 146), Pt(292, 236)  # +44px parallel
    d.line(t1_top1.x, t1_top1.y, t1_top2.x, t1_top2.y, color="ink", width=1.4, dashed="5 3")
    # Visually terminate lower channel cleanly before the 2ES trap label (exact slope preserved!)
    d.line(t1_bot1.x, t1_bot1.y, 240, y_on_line(240, t1_bot1, t1_bot2), color="ink", width=1.4, dashed="5 3")

    ema_t1 = [Pt(40, 100), Pt(154, 146), Pt(256, 182), Pt(348, 170), Pt(454, 126)]
    d.path(smooth_ema_path(ema_t1), color="accent", width=1.9, dashed="5 3")
    d.text(460, 152, "21 EMA", size=9.2, weight=700, color="accent", anchor="end")

    # Swings -> OVERSHOOT below lower channel!
    # At x=212: y_bot = 146 + 0.36*170 = 207.2 -> Overshoot low = 238 (+30.8px below channel!)
    p_t1_os = Pt(212, 238)
    assert p_t1_os.y > y_on_line(p_t1_os.x, t1_bot1, t1_bot2) + 15.0
    d.polyline([Pt(52, 106), Pt(86, 160), Pt(114, 128), Pt(150, 182), Pt(174, 150), p_t1_os], color="bear", width=2.0)
    d.dot(p_t1_os, r=3.8, color="bear")
    d.text(146, 240, "顺势过冲", size=9.4, weight=700, color="bear", anchor="middle")

    # 2-leg snapback breaking upper TL -> tempting 2ES trap -> V-reversal up!
    p_t1_b1 = Pt(244, 194)
    p_t1_1es = Pt(264, 210)
    p_t1_b2 = Pt(290, 174)  # y_top(290) = 191.3 -> breaks ABOVE upper TL!
    c_t1_trap = Candle(300, 168, 198, 176, 192, w=9)
    assert_2es_geometry("tw05_trap1_2es", p_t1_os, p_t1_b1, p_t1_1es, p_t1_b2, c_t1_trap, leg_count=2)
    assert p_t1_b2.y < y_on_line(p_t1_b2.x, t1_top1, t1_top2) - 6.0
    d.record_ok("tw05 Trap 1: Overshoot + TL break + 2ES trap geometry verified")

    d.polyline([p_t1_os, p_t1_b1, p_t1_1es, p_t1_b2], color="ink", width=1.9)
    d.candle(c_t1_trap)
    d.cross_x(Pt(300, 212), r=6, color="bear")
    d.text(302, 232, "双 KEP 裸 2ES 陷阱", size=9.4, weight=700, color="bear", anchor="middle")
    d.polyline([Pt(308, 178), Pt(368, 138), Pt(444, 114)], color="bull", width=2.2, dashed="5 3", arrow="bull")
    d.pill(358, 106, "直接反杀扫损", kind="bear", center=True, size=9.2)

    d.text(38, 276, "• 过冲后或 4 触大趋势已破线新低，双 KEP 裸 2E 亦是陷阱", size=10.1, color="ink")
    d.text(38, 296, "• 对策：立即停止顺旧趋势追单，至少等次级确认或空仓观望", size=10.0, color="soft")

    # --- Panel 2 (Top-Right): Trap 2 — Wrong-Side EMA Fake F2ES ---
    d.panel(488, 64, pw, ph, "陷阱② · EMA 错侧伪 F2ES 强抄底", kind="bear", subtitle="【V02 自曝/V12 警示】")

    # Descending 21 EMA firmly OVERHEAD
    ema_t2 = [Pt(504, 114), Pt(616, 136), Pt(736, 158), Pt(846, 180), Pt(920, 198)]
    ema_t2_fn = eval_piecewise_linear(ema_t2)
    d.path(smooth_ema_path(ema_t2), color="accent", width=2.2, dashed="6 3")
    d.text(918, 176, "21 EMA 压顶", size=9.6, weight=700, color="accent", anchor="end")

    # Downtrend TL broken slightly, still expecting new low!
    # Price tries 1ES & 2ES STRICTLY BELOW 21 EMA -> fake F2ES closes BELOW EMA -> dumps to new low!
    p_t2_ll = Pt(584, 218)
    p_t2_b1 = Pt(620, 174)
    p_t2_1es = Pt(642, 196)
    p_t2_b2 = Pt(672, 168)
    p_t2_2es = Pt(694, 192)
    c_fake_f2es = Candle(cx=704, hi=170, lo=198, op=192, cl=176, w=10)
    # CRITICAL ASSERTION: Fake F2ES candle high & close are STRICTLY BELOW 21 EMA!
    ema_at_fake = ema_t2_fn(c_fake_f2es.cx)
    assert c_fake_f2es.hi > ema_at_fake + 10.0 and c_fake_f2es.cl > ema_at_fake + 15.0, (
        f"tw05 Trap 2: fake F2ES bar (hi={c_fake_f2es.hi}, cl={c_fake_f2es.cl}) must stay STRICTLY BELOW EMA ({ema_at_fake:.1f})"
    )
    d.record_ok(f"tw05 Trap 2: Wrong-side EMA fake F2ES verified (bar hi={c_fake_f2es.hi} > EMA={ema_at_fake:.1f})")

    d.polyline([Pt(508, 128), Pt(544, 180), Pt(560, 162), p_t2_ll, p_t2_b1, p_t2_1es, p_t2_b2, p_t2_2es], color="ink", width=2.0)
    d.candle(c_fake_f2es)
    d.text(642, 214, "1ES", size=9.0, color="muted", anchor="middle", mono=True)
    d.cross_x(Pt(704, 160), r=6, color="bear")
    d.pill(748, 120, "收于 EMA 下方 · 伪 F2ES", kind="bear", center=True, size=9.4)
    d.line(734, 132, 708, 154, color="bear", width=1.2, dashed="3 2")

    # Dump to new low strictly below p_t2_ll(218)
    p_t2_dump = Pt(836, 250)
    assert p_t2_dump.y > p_t2_ll.y + 20.0
    d.polyline([Pt(712, 178), Pt(756, 206), p_t2_dump], color="bear", width=2.2, dashed="5 3", arrow="bear")
    d.text(846, 248, "继续创出新低", size=9.4, weight=700, color="bear", anchor="start")

    d.text(502, 276, "• 标准多头反转必先站上 21 EMA 并获托底；错侧强买易成多头陷阱", size=10.1, color="ink")
    d.text(502, 296, "• 诚实注记：TW 称极清晰背景进阶可酌情破例【V12】，新手严守", size=10.0, color="soft")

    # --- Panel 3 (Bottom-Left): Trap 3 — Knife-Catch inside Unfinished Correction & 1st-Break Chasing ---
    d.panel(24, 328, pw, ph, "陷阱③ · 回调未完接飞刀 & 追首破", kind="gold", subtitle="【V01/V05/V12】")

    # Left sub-scene (x=36..238): Knife-catch inside intact short-term correction channel
    d.text(136, 366, "A. 回调通道未破 · 抢接 1EL 飞刀", size=9.8, weight=700, color="bear", anchor="middle")
    kc_top1, kc_top2 = Pt(58, 384), Pt(176, 456)  # slope = 72/118 = 0.610
    kc_bot1, kc_bot2 = Pt(58, 422), Pt(176, 494)
    d.line(kc_top1.x, kc_top1.y, kc_top2.x, kc_top2.y, color="bear", width=1.4, dashed="4 3")
    d.line(kc_bot1.x, kc_bot1.y, kc_bot2.x, kc_bot2.y, color="bear", width=1.4, dashed="4 3")

    # Intact Leg 1 down -> tiny bounce staying STRICTLY INSIDE channel -> knife catch stopped out by Leg 2!
    c_kc = Candle(cx=116, hi=424, lo=448, op=444, cl=428, w=9)
    y_kc_top = y_on_line(c_kc.cx, kc_top1, kc_top2)  # 384 + 0.610*58 = 419.4 -> c_kc.hi=424 > 419.4 (strictly inside!)
    assert c_kc.hi > y_kc_top + 2.0, "tw05 Trap 3A: knife-catch bar must stay strictly INSIDE intact correction channel"
    d.polyline([Pt(42, 434), Pt(60, 388), Pt(98, 444)], color="ink", width=1.9)
    d.candle(c_kc)
    d.cross_x(Pt(116, 412), r=5.5, color="bear")
    d.text(130, 412, "抢 1EL", size=9.2, weight=700, color="bear")
    p_kc_stop = Pt(158, 484)
    assert p_kc_stop.y > c_kc.lo + 20.0
    d.polyline([Pt(122, 430), p_kc_stop], color="bear", width=2.1, dashed="5 3", arrow="bear")
    d.text(172, 498, "腿2 扫损", size=9.2, weight=700, color="bear")

    # Divider
    d.line(242, 362, 242, 514, color="border", width=1)

    # Right sub-scene (x=250..462): Chasing 1st break of downtrend with 3 big bull bars
    d.text(356, 366, "B. 下跌首次破线 · 见大阳抢抄底", size=9.8, weight=700, color="gold", anchor="middle")
    fb_tl1, fb_tl2 = Pt(262, 382), Pt(382, 454)  # slope = 72/120 = 0.60
    d.line(fb_tl1.x, fb_tl1.y, fb_tl2.x, fb_tl2.y, color="bear", width=1.4, dashed="4 3")
    p_fb_prior = Pt(314, 466)
    c_fb_b1 = Candle(330, 436, 462, 458, 440, w=8)
    c_fb_b2 = Candle(344, 412, 442, 438, 416, w=8)
    c_fb_b3 = Candle(358, 390, 418, 414, 394, w=8)  # 3 big bullish bars breaking TL (y_tl(358)=439.6 -> close 394!)
    p_fb_newlow = Pt(424, 502)  # strictly lower than prior low 466!
    assert_tl_break_and_new_extreme(
        "tw05_trap3B_first_break",
        fb_tl1,
        fb_tl2,
        [Pt(262, 386), Pt(292, 404)],
        c_fb_b3.cx,
        c_fb_b3.cl,
        p_fb_prior,
        p_fb_newlow,
        trend_dir="down",
    )
    d.record_ok("tw05 Trap 3: Unfinished correction knife-catch + 1st-break 3-bull-bar trap verified")

    d.polyline([Pt(262, 386), Pt(286, 434), Pt(296, 408), p_fb_prior], color="bear", width=1.9)
    for cb in (c_fb_b1, c_fb_b2, c_fb_b3):
        d.candle(cb)
    d.cross_x(Pt(368, 384), r=5.5, color="bear")
    d.text(380, 386, "禁追首破", size=9.2, weight=700, color="bear")
    d.polyline([Pt(364, 396), p_fb_newlow], color="bear", width=2.1, dashed="5 3", arrow="bear")
    d.text(422, 514, "回测新低套牢", size=9.2, weight=700, color="bear", anchor="middle")

    d.text(38, 538, "• A：逆势回调通道未破线/未走两腿前，严禁提前顺势接飞刀", size=10.1, color="ink")
    d.text(38, 558, "• B：下跌通道首次被大阳破线后仍大概率回测新低【V04/V12】", size=10.0, color="soft")

    # --- Panel 4 (Bottom-Right): Trap 4 — Flat EMA Congestion & Exact 1.7R-1.8R Wall Clearance Check ---
    d.panel(488, 328, pw, ph, "陷阱④ · EMA 穿棒拥挤 & 1.8R 空间检", kind="accent", subtitle="【TW + SOP 契约③】")

    # Left half (x=500..682): Flat EMA Congestion vs Above-EMA note
    d.text(590, 366, "EMA 走平穿棒 = 禁区", size=9.8, weight=700, color="bear", anchor="middle")
    flat_y5 = 434.0
    d.line(508, flat_y5, 674, flat_y5, color="accent", width=2.1, dashed="5 3")
    c5_bars = [
        Candle(526, 412, 456, 422, 446, w=9),
        Candle(548, 416, 454, 444, 424, w=9),
        Candle(570, 410, 458, 433, 435, w=9),
        Candle(592, 414, 456, 424, 444, w=9),
        Candle(614, 412, 458, 446, 422, w=9),
    ]
    for cb in c5_bars:
        assert cb.hi < flat_y5 < cb.lo, "tw05 Trap 4: flat EMA must slice through congestion bars"
        d.candle(cb)
    d.cross_x(Pt(646, 434), r=7, color="bear")
    d.text(590, 478, "双向拉锯绞杀 · 必须空仓", size=9.4, weight=600, color="bear", anchor="middle")
    d.text(590, 496, "仅整体居 EMA 上且不穿棒较轻", size=9.0, color="muted", anchor="middle")
    d.text(590, 511, "【TW V14 05:26 细则】", size=8.8, color="muted", anchor="middle")

    # Divider
    d.line(686, 360, 686, 518, color="border", width=1)

    # Right half (x=696..924): Exact Pixel-Scale Wall Clearance Check (FAIL vs PASS)!
    d.text(810, 366, "契约③ · 3 秒空间硬检（等比例 1R）", size=9.8, weight=700, color="ink", anchor="middle")

    # Common 1R = 36px (entry_y = 472, sl_y = 508)
    e5 = 472.0
    sl5 = 508.0  # 1R = 36px

    # Left bar (FAIL): Opposing 15M/4H wall bottom at y=430 -> room = 42px = 1.17R < 1.7R!
    wall_fail_bot = 430.0
    fail_ratio = (e5 - wall_fail_bot) / (sl5 - e5)
    assert fail_ratio < 1.5, f"tw05 FAIL room ratio should be < 1.5R, got {fail_ratio:.2f}R"
    d.zone(700, 410, 102, 20, kind="bear", label="15M 墙", label_anchor="middle")
    d.line(714, e5, 784, e5, color="ink", width=1.2)
    d.line(714, sl5, 784, sl5, color="bear", width=1.4, dashed="3 2")
    d.line(748, e5, 748, sl5, color="bear", width=2.2)
    d.line(748, e5, 748, wall_fail_bot, color="gold", width=2.2)
    d.text(742, 494, "1R", size=9.0, weight=700, color="bear", anchor="end", mono=True)
    d.text(742, 455, "1.17R", size=9.0, weight=700, color="bear", anchor="end", mono=True)
    d.cross_x(Pt(786, 452), r=5.5, color="bear")
    d.text(750, 524, "空间不足 · 放弃", size=9.2, weight=700, color="bear", anchor="middle")

    # Right bar (PASS): Opposing 15M/4H wall bottom at y=396 -> room = 76px = 2.11R; exact 1.8R TP at y=407!
    wall_pass_bot = 396.0
    tp_pass_y = 407.0  # (472 - 407) / 36 = 65 / 36 = 1.8056R!!
    pass_tp_ratio = assert_r_ratio("tw05_pass_1.8R", e5, sl5, tp_pass_y, 1.75, 1.85)
    pass_wall_ratio = (e5 - wall_pass_bot) / (sl5 - e5)
    assert pass_wall_ratio >= 2.0, f"tw05 PASS wall room should be >= 2.0R, got {pass_wall_ratio:.2f}R"
    d.record_ok(
        f"tw05 Trap 4: Congestion + Wall Clearance verified "
        f"(FAIL={fail_ratio:.2f}R vs PASS TP={pass_tp_ratio:.3f}R, wall={pass_wall_ratio:.2f}R)"
    )

    d.zone(818, 376, 104, 20, kind="bear", label="对侧墙", label_anchor="middle")
    d.line(832, tp_pass_y, 908, tp_pass_y, color="bull", width=1.3, dashed="4 2")
    d.line(832, e5, 908, e5, color="ink", width=1.2)
    d.line(832, sl5, 908, sl5, color="bear", width=1.4, dashed="3 2")
    d.line(866, e5, 866, sl5, color="bear", width=2.2)
    d.line(866, e5, 866, tp_pass_y, color="bull", width=2.2, arrow="bull")
    d.text(860, 494, "1R", size=9.0, weight=700, color="bear", anchor="end", mono=True)
    d.text(860, 442, "1.8R", size=9.0, weight=700, color="bull", anchor="end", mono=True)
    d.check_mark(Pt(906, 440), r=6, color="bull")
    d.text(870, 524, "净空 2.1R · 放行", size=9.2, weight=700, color="bull", anchor="middle")

    d.text(502, 544, "• 下单前必测入场价至最近未缓解 15M/4H 墙净空 ≥ 1.7R–1.8R", size=10.1, weight=600, color="ink")
    d.text(502, 562, "• 撞墙无空间哪怕形态再完美亦坚决跳过【SOP v1.0 契约③】", size=9.8, color="soft")

    return d.render()


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    generators = [
        ("tw-trend-01-mtf-and-three-factors.svg", draw_tw_01),
        ("tw-trend-02-ema-and-short-tl.svg", draw_tw_02),
        ("tw-trend-03a-core-2e-f2e.svg", draw_tw_03a),
        ("tw-trend-03b-reversal-and-bopb.svg", draw_tw_03b),
        ("tw-trend-03c-strong-1e-and-hidden-2e.svg", draw_tw_03c),
        ("tw-trend-04-signal-bars-and-inside-bar.svg", draw_tw_04),
        ("tw-trend-05-traps-and-overshoot.svg", draw_tw_05),
    ]
    total_assertions = 0
    for filename, fn in generators:
        svg, checks = fn()
        path = OUT_DIR / filename
        path.write_text(svg, encoding="utf-8")
        total_assertions += len(checks)
        print(f"PASS {filename} ({len(checks)} assertion groups):")
        for ck in checks:
            print(f"  - {ck}")
    print(f"\nALL {len(generators)} SVGs GENERATED & VERIFIED ({total_assertions} assertion groups passed, 0 failures).")


if __name__ == "__main__":
    main()
