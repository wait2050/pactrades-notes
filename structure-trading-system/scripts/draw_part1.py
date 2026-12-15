#!/usr/bin/env python3
"""绘制序篇与第一卷（第 00–03 章）的全部 12 幅原创矢量图解。"""

from svg_kit import Diagram, COLORS


def draw_00_01() -> None:
    d = Diagram("d0001", "双向拍卖与订单失衡：大资金如何在图表留下脚印", "导论 · 图 0-1", height=440)

    # Left panel: Order book auction
    d.panel(24, 66, 300, 350, "① 盘口撮合：主动吃单打破平衡", "neutral")
    # Ask side (passive sells)
    asks = [
        (114, "卖四档  100.40", 78, "180 手"),
        (140, "卖三档  100.30", 64, "120 手"),
        (166, "卖二档  100.20", 54, "95 手"),
        (192, "卖一档  100.10", 46, "80 手"),
    ]
    for y, lbl, bw, qty in asks:
        d.box(150, y, bw, 20, "bear", rx=3, stroke_w=0.9)
        d.text(38, y + 14, lbl, size=11, kind="soft", mono=True)
        d.text(156 + bw, y + 14, qty, size=10.5, kind="bear", weight=700)

    # Mid spread divider
    d.line(38, 224, 308, 224, kind="gold", width=1.4, dashed="4 3")
    d.pill(174, 224, "主动买单 10,000 手一口气扫穿卖档", "bull", font_size=10.5)

    # Bid side (passive buys + unfilled)
    bids = [
        (246, "买一档  100.00", 110, "剩余买单"),
        (272, "买二档   99.90", 132, "未成交托单"),
        (298, "买三档   99.80", 96, "机构成本带"),
    ]
    for y, lbl, bw, qty in bids:
        d.box(150, y, bw, 20, "bull", rx=3, stroke_w=0.9)
        d.text(38, y + 14, lbl, size=11, kind="soft", mono=True)
        d.text(156, y + 14, qty, size=10.2, kind="bull", weight=700)

    # Big upward arrow showing sweep
    d.line(306, 212, 306, 118, kind="bull", width=2.8, arrow="bull")
    d.text(174, 344, "上涨并非买家“人数多”，而是主动单", size=11.5, kind="ink", weight=600, anchor="middle")
    d.text(174, 364, "瞬间吞噬上方薄弱被动挂单引发失衡", size=11.5, kind="ink", weight=600, anchor="middle")
    d.text(174, 392, "大单拉升太快 → 成本带残留大量未成交限价单", size=10.8, kind="bull", weight=700, anchor="middle")

    # Connector arrow
    d.line(330, 240, 358, 240, kind="accent", width=2.4, arrow="accent")

    # Right panel: 4-step chart footprint
    d.panel(366, 66, 570, 350, "② 投射到 K 线图：永恒重复的四步市场呼吸", "neutral")

    # Zone band extending across
    d.zone(390, 286, 480, 56, kind="bull", label="未成交订单成本带（后续防守墙）", align="right")

    # Step 1: Consolidation candles
    c1 = [
        (410, 314, 296, 330, 304),
        (428, 304, 298, 326, 320),
        (446, 320, 302, 334, 308),
        (464, 308, 300, 328, 322),
    ]
    for cx, o, h, l, c in c1:
        d.candle(cx, o, h, l, c, w=11)

    # Step 2: Imbalance expansion
    c2 = [
        (488, 320, 248, 326, 256),
        (510, 256, 176, 262, 184),
        (532, 184, 146, 194, 154),
    ]
    for cx, o, h, l, c in c2:
        d.candle(cx, o, h, l, c, w=12)

    # Step 3: Pullback mitigation
    c3 = [
        (560, 156, 150, 196, 188),
        (582, 188, 176, 224, 214),
        (604, 214, 206, 252, 242),
        (626, 242, 232, 276, 266),
        (648, 266, 258, 308, 296),
        (670, 296, 276, 314, 280),
    ]
    for cx, o, h, l, c in c3:
        d.candle(cx, o, h, l, c, w=11)

    # Step 4: Continuation
    c4 = [
        (696, 280, 226, 288, 234),
        (718, 234, 182, 242, 190),
        (740, 190, 134, 196, 142),
        (762, 142, 108, 150, 118),
    ]
    for cx, o, h, l, c in c4:
        d.candle(cx, o, h, l, c, w=12)

    # Phase callout pills
    d.pill(437, 368, "1. 平衡蓄力", "accent", 11)
    d.pill(512, 118, "2. 失衡爆发（别追高）", "bull", 11)
    d.pill(652, 368, "3. 回踩消化余单（黄金介入）", "gold", 11)
    d.pill(836, 130, "4. 顺势再扩张", "bull", 11)

    d.line(772, 132, 816, 112, kind="bull", width=2.2, arrow="bull")
    d.text(650, 400, "散户在步骤 2 情绪追涨，成熟交易者耐心在步骤 3 站在大资金同侧搭便车", size=11.5, kind="soft", weight=600, anchor="middle")
    d.save("00-01-auction-imbalance.svg")


def draw_00_02() -> None:
    d = Diagram("d0002", "双引擎架构：不可妥协的客观铁轨 × 六维主观方向盘", "导论 · 图 0-2", height=450)

    # Left Column: Objective Framework
    d.panel(24, 68, 406, 296, "底盘 · 客观框架（铁轨与保命红线）", "accent")
    obj_items = [
        ("1. 结构与时空秩序", "实体收盘定受保护防线 · 锁死三周期 · 剔除双逆势"),
        ("2. 波段寿命红线", "4–6 浪生命周期 · 第 3 浪后停止机械顺势追单"),
        ("3. 真墙与 30/50/70 尺", "只留破位发力区与起源区 · 过 50% 废墙删除 · 中轴禁手"),
        ("4. 震荡第一秒锁定", "首次推进失败预警 · 守起点确认 · 实体出轨方脱离"),
        ("5. 硬止损与风险数学", "逻辑失效位定止损 · 单笔恒定 1R · 严守日内熔断"),
    ]
    for idx, (t, desc) in enumerate(obj_items):
        y = 104 + idx * 50
        d.box(40, y, 374, 42, "neutral", rx=6, stroke_w=1)
        d.text(52, y + 17, t, size=12, kind="accent", weight=700)
        d.text(52, y + 34, desc, size=10.6, kind="soft")

    # Right Column: Subjective Judgment
    d.panel(530, 68, 406, 296, "方向盘 · 主观判断（六维可观测读盘术）", "gold")
    sub_items = [
        ("① 抵达方式与势能", "减速衰竭健康入墙 vs 推土机连续缺口直撞（禁接飞刀）"),
        ("② 扫后三张底牌", "辨认立刻急转 / 蓄势再刺一刀 / 强动能直冲奔跑"),
        ("③ 浅深回调阻力", "低阻力守浅区 vs 底部强扫/墙外双顶底跳过 30% 等深区"),
        ("④ 假起步与换手节奏", "过滤首次毛刺假转 · 尊重高周期墙 2–3 根 K 线换手"),
        ("⑤ 叙事与双向剧本", "一句话看清从哪来到哪去 · 冲突期按风格裁决权重"),
        ("⑥ 盘面分级与主动空仓", "把局分出 A+ / B / C · 主动放弃 70% 平庸模糊局"),
    ]
    for idx, (t, desc) in enumerate(sub_items):
        y = 102 + idx * 42
        d.box(546, y, 374, 36, "neutral", rx=6, stroke_w=1)
        d.text(558, y + 15, t, size=11.5, kind="gold", weight=700)
        d.text(558, y + 30, desc, size=10.2, kind="soft")

    # Center bridge
    d.box(442, 166, 76, 102, "bull", rx=8, stroke_w=1.4)
    d.text(480, 198, "双引擎", size=12.5, kind="bull", weight=700, anchor="middle")
    d.text(480, 218, "协同", size=12.5, kind="bull", weight=700, anchor="middle")
    d.text(480, 240, "缺一不可", size=10.5, kind="soft", weight=600, anchor="middle")
    d.line(430, 217, 442, 217, kind="accent", width=2)
    d.line(518, 217, 530, 217, kind="gold", width=2)

    # Bottom synthesis strip
    d.box(24, 380, 912, 50, "neutral", rx=8, stroke_w=1.2)
    d.pill(116, 405, "无铁轨的主观 = 情绪赌博", "bear", 11)
    d.pill(358, 405, "无方向盘的机械 = 死板挨打", "gold", 11)
    d.pill(700, 405, "客观划底线 × 主观挑成色 = 长期稳定复利", "bull", 11.5)
    d.save("00-02-dual-engine-map.svg")


def draw_01_01() -> None:
    d = Diagram("d0101", "实体收盘定真结构 vs 影线刺破仅算流动性清扫", "第一卷 · 图 1-1", height=440)

    # Left panel: Valid High/Low & Protected Low
    d.panel(24, 66, 446, 352, "✔ 真结构确立：必须以 K 线实体收盘确认", "bull")

    # Impulse up -> valid high -> pullback -> body break up -> Protected Low
    candles_l = [
        (68, 336, 290, 346, 296),
        (92, 296, 246, 304, 254),
        (116, 254, 198, 260, 206),   # Highest bull candle
        (140, 206, 196, 268, 262),   # Bear body closes below bull low -> Valid High confirmed!
        (164, 262, 252, 314, 304),   # Pullback low candle
        (188, 304, 244, 310, 250),   # Bull body closes above bear high -> Valid Low confirmed!
        (212, 250, 206, 258, 214),
        (236, 214, 148, 220, 158),   # Body closes ABOVE Valid High!
        (260, 158, 128, 168, 138),
    ]
    for cx, o, h, l, c in candles_l:
        d.candle(cx, o, h, l, c, w=13)

    # Valid High level
    d.level(44, 250, 198, "", kind="accent", label_side="left", dy=-6)
    d.text(48, 174, "有效高点", size=11, kind="accent", weight=700)
    d.text(48, 190, "(阴线实体收破确立)", size=9.8, kind="soft")
    # Protected Low level
    d.level(150, 448, 314, "受保护低点（强防线：不收破就不改看涨）", kind="bull", dashed="6 3", label_side="right", dy=16)

    # Highlight body break circle
    d.dot(236, 178, r=14, kind="bull", hollow=True)
    d.text(366, 162, "实体收上有效高点", size=11.5, kind="bull", weight=700, anchor="middle")
    d.text(366, 180, "→ 结构向上正式确认", size=11, kind="soft", anchor="middle")
    d.line(252, 174, 302, 170, kind="bull", width=1.6)

    # Bottom note
    d.pill(247, 384, "只有实体收盘打破受保护防线，大周期趋势才正式翻转", "accent", 11)

    # Right panel: Wick Sweep Trap
    d.panel(490, 66, 446, 352, "✘ 经典假反转陷阱：影线刺破 ≠ 破结构", "bear")

    # Protected low horizontal line
    d.level(514, 916, 286, "受保护防线（强低点）", kind="bull", dashed="6 3", label_side="left", dy=-7)

    candles_r = [
        (542, 260, 224, 286, 232),
        (568, 232, 180, 240, 188),
        (594, 188, 180, 230, 222),
        (620, 222, 214, 266, 258),
        (646, 258, 250, 336, 268),   # Long wick sweep below 286, closes ABOVE!
        (672, 268, 210, 276, 218),
        (698, 218, 164, 224, 172),
        (724, 172, 166, 220, 212),
        (750, 212, 206, 324, 250),   # Second wick sweep!
        (776, 250, 170, 256, 178),
        (802, 178, 120, 184, 128),
    ]
    for cx, o, h, l, c in candles_r:
        d.candle(cx, o, h, l, c, w=13)

    # Mark two wick sweeps
    d.dot(646, 334, r=10, kind="gold", hollow=True)
    d.dot(750, 322, r=10, kind="gold", hollow=True)
    d.text(698, 356, "两次长下影线刺破防线，但实体全收在上方", size=11.2, kind="gold", weight=700, anchor="middle")
    d.text(698, 376, "本质只是清扫多头止损并顺势接筹，趋势丝毫未变！", size=11, kind="soft", anchor="middle")

    d.pill(850, 132, "顺势暴涨新高", "bull", 11)
    d.save("01-01-body-vs-wick.svg")


def draw_01_02() -> None:
    d = Diagram("d0102", "三层时空秩序：摆动定战场 · 内部滤假转 · 执行扣扳机", "第一卷 · 图 1-2", height=450)

    # Outer Swing Structure (Thick Blue/Accent)
    d.zone(56, 322, 856, 56, kind="bull", label="大周期未消耗买墙（4H / 日线）", align="right")
    d.level(56, 912, 378, "大周期受保护强低点（不收破，大势恒多）", kind="bull", dashed="6 3", label_side="left", dy=16)
    d.level(246, 912, 108, "大周期弱高点（顺势最终止盈靶子）", kind="accent", dashed="5 4", label_side="right", dy=-6)

    # Big swing impulse leg (left)
    d.polyline([(84, 374), (274, 108)], kind="accent", width=3.4)
    d.dot(84, 374, 5, "bull")
    d.dot(274, 108, 5, "accent")
    d.pill(148, 224, "摆动层（大）单边推动腿", "accent", 11)

    # Internal pullback structure (Middle tier: 15M)
    internal_pts = [
        (274, 108),
        (320, 178),
        (352, 146),   # First micro turn / trap
        (414, 232),   # Internal BOS down confirms real pullback!
        (456, 196),
        (536, 300),
        (568, 272),
        (618, 344),   # Enters HTF Demand Zone!
    ]
    d.polyline(internal_pts, kind="bear", width=2.2)

    # Mark Fake First Turn vs Real Internal BOS
    d.level(308, 434, 178, "内部破位确认回调", kind="bear", dashed="3 3", label_side="right", dy=-5)
    d.dot(320, 178, 4, "gold")
    d.text(394, 134, "首次微转仅作预警", size=10.5, kind="gold", weight=700, anchor="middle")
    d.line(352, 146, 382, 138, kind="gold", width=1.2)

    d.pill(488, 240, "内部层（中）：15M 回调下跌趋势", "bear", 10.8)

    # Zoom-in callout box for Execution tier (2M/5M) at the bottom zone
    d.box(588, 294, 140, 82, "gold", rx=8, stroke_w=1.5, dashed=True)
    exec_pts = [(600, 326), (618, 356), (636, 336), (650, 362), (674, 316), (688, 336), (718, 286)]
    d.polyline(exec_pts, kind="bull", width=2.0)
    d.dot(650, 362, 3.8, "gold")
    d.pill(658, 412, "执行层（小）：入墙扫损 + 微观翻转扣扳机", "gold", 10.8)
    d.line(658, 398, 658, 376, kind="gold", width=1.4, arrow="gold")

    # Continuation swing up to Weak High
    cont_pts = [(718, 286), (766, 206), (792, 236), (886, 86)]
    d.polyline(cont_pts, kind="bull", width=3.2, arrow="bull")
    d.pill(830, 198, "重归大顺小顺 · 攻破弱高点", "bull", 11)

    d.save("01-02-three-tier-structure.svg")


def draw_01_03() -> None:
    d = Diagram("d0103", "四象限顺逆势胜率定位：只打高胜算战场，彻底拉黑双逆禁区", "第一卷 · 图 1-3", height=450)

    # 2x2 Quadrant Grid
    quads = [
        (28, 68, 444, 174, "第一象限 · 双顺共振（A+ 级主力战场）", "bull", "大周期摆动：顺势  ×  中周期内部：顺势", "目标直指大周期弱靶点，胜率与盈亏比双双最高"),
        (488, 68, 444, 174, "第二象限 · 顺内回调（B 级条件参与）", "gold", "大周期摆动：回调  ×  中周期内部：顺势", "必须先量够 ≥ 3R 干净空间，触及大周期墙立刻收手"),
        (28, 256, 444, 174, "第三象限 · 顺大待转（C 级右侧准备）", "accent", "大周期摆动：顺势  ×  中周期内部：逆势", "价格正冲向大买墙，禁止半空硬接，等入墙清晰反转"),
        (488, 256, 444, 174, "第四象限 · 双逆禁区（彻底拉黑不做）", "bear", "大周期摆动：逆势  ×  中周期内部：逆势", "既逆大势又逆当下动能（历史新高摸顶重灾区）"),
    ]
    for x, y, w, h, title, kind, sub, note in quads:
        d.panel(x, y, w, h, title, kind)
        d.text(x + 14, y + 44, sub, size=11, kind="soft", weight=600)
        d.text(x + 14, y + h - 14, note, size=11, kind=kind, weight=700)

    # Mini schematic Q1 (bull + bull)
    d.polyline([(66, 200), (144, 134), (178, 166), (268, 122)], kind="accent", width=2.4)
    d.polyline([(178, 166), (206, 146), (222, 158), (274, 118)], kind="bull", width=2.6, arrow="bull")
    d.pill(368, 158, "重点重拳出击", "bull", 11)

    # Mini schematic Q2 (bull swing pulling back, short internal with 3R space)
    d.polyline([(526, 204), (602, 120)], kind="accent", width=2.4)
    d.zone(518, 186, 240, 20, kind="bull", label="大买墙", align="right")
    d.polyline([(602, 120), (636, 148), (656, 134), (710, 180)], kind="gold", width=2.5, arrow="gold")
    d.text(792, 150, "量够 ≥ 3R 空间", size=11, kind="gold", weight=700)
    d.text(792, 168, "到墙即止盈", size=10.5, kind="soft")

    # Mini schematic Q3 (waiting at HTF zone for turn)
    d.zone(52, 370, 260, 24, kind="bull", label="大周期新鲜买墙", align="right")
    d.polyline([(82, 314), (148, 378)], kind="bear", width=2.2)
    d.polyline([(148, 378), (174, 354), (190, 366), (242, 324)], kind="accent", width=2.4, dashed="4 3", arrow="accent")
    d.pill(372, 348, "等墙内翻转确认", "accent", 11)

    # Mini schematic Q4 (double counter-trend trap)
    d.polyline([(526, 392), (618, 344), (642, 358), (744, 304)], kind="bull", width=2.6, arrow="bull")
    d.line(666, 336, 696, 372, kind="bear", width=2.2, dashed="3 3", arrow="bear")
    d.pill(816, 344, "✘ 一票否决禁手", "bear", 11.5)
    d.text(704, 386, "逆势摸顶被碾压", size=10.5, kind="bear", weight=700, anchor="middle")

    d.save("01-03-four-quadrants.svg")


def draw_02_01() -> None:
    d = Diagram("d0201", "单向推动腿的 4–6 波段寿命：黄金第 2 浪与第 3 浪停手红线", "第一卷 · 图 2-1", height=440)

    # Shaded exhaustion danger zone on the right
    d.box(616, 66, 318, 350, "bear", rx=9, stroke_w=1.2, dashed=True)
    d.text(775, 92, "第 4–6 波段 · 衰竭与猎杀高危区", size=13, kind="bear", weight=700, anchor="middle")
    d.text(775, 112, "走完第 3 浪即关闭机械顺势追单！", size=11, kind="soft", anchor="middle")

    # Vertical stop-line after Wave 3
    d.line(616, 66, 616, 416, kind="bear", width=2.0, dashed="6 4")

    # Old structure broken by Wave 1
    d.level(44, 210, 314, "打破左侧旧高点", kind="muted", label_side="left", dy=-6)

    # Price path: Wave 1 -> 2 -> 3 -> 4 -> 5 -> reversal crash
    pts = [
        (68, 384),   # Origin start
        (178, 286),  # End Wave 1
        (228, 326),  # PB 1
        (366, 206),  # End Wave 2 (Golden)
        (414, 248),  # PB 2
        (548, 146),  # End Wave 3 (Last safe)
        (590, 178),  # PB 3
        (676, 126),  # Wave 4 (shorter!)
        (712, 152),  # PB 4
        (764, 118),  # Wave 5 (tiny push / rounding)
        (816, 214),  # Reversal breakdown
        (884, 294),
    ]
    d.polyline(pts[:7], kind="bull", width=3.0)
    d.polyline(pts[6:10], kind="gold", width=2.6)
    d.polyline(pts[9:], kind="bear", width=2.8, arrow="bear")

    # Highlight Wave 2 golden band
    d.box(218, 202, 162, 134, "bull", rx=8, stroke_w=1.2, dashed=True)

    # Wave labels
    d.pill(128, 356, "第 1 浪 · 起源破位", "accent", 11)
    d.text(128, 380, "易二次回测洗保本", size=10.2, kind="soft", anchor="middle")

    d.pill(298, 184, "第 2 浪 · 黄金主攻浪", "bull", 11.5)
    d.text(298, 352, "资金意图最纯粹 · 性价比最高", size=10.5, kind="bull", weight=700, anchor="middle")

    d.pill(484, 126, "第 3 浪 · 最后安全窗", "gold", 11)
    d.text(496, 282, "趋势已人尽皆知，保持警觉", size=10.5, kind="gold", weight=600, anchor="middle")

    d.dot(676, 126, 4, "bear")
    d.dot(764, 118, 4, "bear")
    d.text(722, 178, "净推进距离明显衰减", size=10.8, kind="bear", weight=700, anchor="middle")
    d.pill(830, 326, "后知后觉追多者沦为出货对手盘", "bear", 10.5)

    d.save("02-01-wave-lifespan.svg")


def draw_02_02() -> None:
    d = Diagram("d0202", "数浪纠偏双法则：失效合并作废杂波 · 同尺寸视觉对齐", "第一卷 · 图 2-2", height=430)

    # Left panel: Invalidation & Merge
    d.panel(24, 66, 446, 344, "法则一 · 失效合并（消除内部伪波段）", "accent")
    pts_l = [
        (60, 124),
        (154, 214),  # mini low
        (194, 184),  # mini internal high (H_int)
        (224, 206),  # fails to break mini low
        (274, 164),  # breaks ABOVE H_int -> mini wave invalidated!
        (376, 324),  # continues down to true swing low
        (430, 282),
    ]
    d.polyline(pts_l, kind="bear", width=2.4)
    d.level(184, 314, 184, "内部小高点被突破", kind="gold", dashed="4 3", label_side="right", dy=-5)
    d.dot(274, 164, 5, "gold")

    # Curved dashed bracket merging whole leg into ONE single wave
    d.path("M 66 128 Q 220 260 368 328", kind="accent", width=2.4, dashed="6 4", arrow="accent")
    d.pill(184, 294, "整段合并计为【同 1 个大波段】", "accent", 11)
    d.text(247, 366, "内部小高点被反向突破后再创新低 → 原内部小波段作废", size=11, kind="soft", weight=600, anchor="middle")
    d.text(247, 388, "绝不把它拆成第 1、第 2 浪，避免提前把行情数老", size=11, kind="ink", weight=600, anchor="middle")

    # Right panel: Same Size alignment
    d.panel(490, 66, 446, 344, "法则二 · 同尺寸视觉对齐（别把锯齿当大浪）", "bull")
    # Big Wave 1 + tiny ripples inside + Big Wave 2
    pts_r = [
        (524, 338),
        (586, 256),  # Wave 1 top
        (618, 284),  # PB 1
        (650, 248),  # tiny ripple 1
        (664, 260),
        (686, 232),  # tiny ripple 2
        (700, 244),
        (756, 174),  # True Wave 2 top (same visual size as Wave 1)
        (792, 206),
        (878, 118),  # Wave 3
    ]
    d.polyline(pts_r, kind="bull", width=2.5)
    # Visual brackets for size comparison
    d.line(542, 336, 542, 256, kind="accent", width=1.8)
    d.text(552, 300, "体量 L", size=10.5, kind="accent", weight=700)
    d.line(744, 284, 744, 174, kind="accent", width=1.8)
    d.text(754, 232, "相近体量 L", size=10.5, kind="accent", weight=700)

    # Box around tiny ripples
    d.box(634, 224, 78, 48, "gold", rx=5, dashed=True)
    d.text(673, 294, "细碎小锯齿", size=10.5, kind="gold", weight=700, anchor="middle")
    d.text(673, 310, "不单独计浪", size=10.2, kind="soft", anchor="middle")

    d.pill(586, 232, "浪 1", "bull", 10.5)
    d.pill(756, 152, "浪 2", "bull", 10.5)
    d.pill(878, 100, "浪 3", "gold", 10.5)
    d.text(713, 376, "第 2、第 3 波段须在视觉振幅上与第 1 波段大致相称", size=11, kind="ink", weight=600, anchor="middle")

    d.save("02-02-invalidation-merge.svg")


def draw_02_03() -> None:
    d = Diagram("d0203", "防线未破先知寒：结构反转前的三大衰竭预警形态", "第一卷 · 图 2-3", height=450)

    # 3 equal panels
    # Panel 1: Rounding & Fake First Flip
    d.panel(20, 66, 298, 362, "① 圆弧减速与假首次破线", "gold")
    d.path("M 42 294 Q 108 122 216 146", kind="gold", width=1.6, dashed="5 3")
    pts1 = [(44, 304), (82, 212), (102, 234), (138, 154), (164, 198), (194, 144), (234, 172), (284, 292)]
    d.polyline(pts1[:5], kind="bull", width=2.2)
    d.polyline(pts1[4:6], kind="gold", width=2.2)
    d.polyline(pts1[5:], kind="bear", width=2.5, arrow="bear")
    # First steep trendline & fake break
    d.line(44, 304, 152, 134, kind="muted", width=1.3, dashed="3 3")
    d.dot(164, 198, 4.5, "bear")
    d.text(164, 220, "第一次破线常为假转换", size=10.2, kind="bear", weight=700, anchor="middle")
    d.dot(194, 144, 4.5, "gold")
    d.text(236, 136, "二次冲高洗盘", size=10.2, kind="gold", weight=700, anchor="middle")
    d.box(34, 344, 270, 70, "neutral", rx=6)
    d.text(169, 368, "圆弧中部绝对禁仓", size=11.5, kind="ink", weight=700, anchor="middle")
    d.text(169, 390, "等二次冲高再实体破位方介入", size=10.5, kind="soft", anchor="middle")

    # Panel 2: Equal Highs -> Sweep Both Lows
    d.panel(331, 66, 298, 362, "② 等高点压制 · 清算内外双低", "bear")
    d.level(350, 610, 144, "实体始终站不上左高", kind="bear", dashed="5 3", label_side="right", dy=-6)
    pts2 = [(356, 296), (424, 144), (464, 218), (512, 146), (558, 250), (598, 326)]
    d.polyline(pts2[:4], kind="accent", width=2.3)
    d.polyline(pts2[3:], kind="bear", width=2.6, arrow="bear")
    d.dot(424, 144, 4.2, "bear")
    d.dot(512, 146, 4.2, "bear")
    d.level(442, 578, 218, "内部低点（先穿）", kind="gold", dashed="3 3", label_side="right", dy=-5)
    d.level(350, 610, 296, "外部低点（再穿）", kind="bear", dashed="3 3", label_side="left", dy=-6)
    d.box(345, 344, 270, 70, "neutral", rx=6)
    d.text(480, 368, "高位等高双顶成型", size=11.5, kind="bear", weight=700, anchor="middle")
    d.text(480, 390, "严禁在内部低点做多（等低镜像）", size=10.5, kind="soft", anchor="middle")

    # Panel 3: Narrowing Channel / 3 Highs & Fast Track
    d.panel(642, 66, 298, 362, "③ 收敛三高减速与“快车道”", "accent")
    d.zone(660, 114, 260, 28, kind="bear", label="高周期硬卖墙", align="right")
    # Converging lines
    d.line(666, 240, 816, 126, kind="muted", width=1.2, dashed="4 3")
    d.line(680, 274, 822, 166, kind="muted", width=1.2, dashed="4 3")
    pts3 = [(666, 286), (714, 206), (734, 226), (766, 166), (780, 184), (808, 134), (836, 214), (848, 198), (906, 316)]
    d.polyline(pts3[:6], kind="bull", width=2.1)
    d.polyline(pts3[5:], kind="bear", width=2.7, arrow="bear")
    d.dot(714, 206, 3.6, "gold")
    d.dot(766, 166, 3.6, "gold")
    d.dot(808, 134, 3.6, "bear")
    d.text(728, 250, "倒数第 2 低", size=10, kind="accent", weight=700)
    d.pill(872, 264, "直穿 = 快车道", "bear", 10.2)
    d.box(656, 344, 270, 70, "neutral", rx=6)
    d.text(791, 368, "常规目标瞄准倒数第 2 极值", size=11.2, kind="ink", weight=700, anchor="middle")
    d.text(791, 390, "高速一脚直穿则切快车道浅回抽", size=10.5, kind="soft", anchor="middle")

    d.save("02-03-exhaustion-warnings.svg")


def draw_03_01() -> None:
    d = Diagram("d0301", "一段有效推动只留两面真墙：破位发力区与行情起源区", "第一卷 · 图 3-1", height=450)

    # Left old high being broken
    d.level(54, 480, 196, "被实体打破的旧摆动高点", kind="accent", dashed="5 4", label_side="left", dy=-7)

    # Price structure forming Origin -> mid pullback (SNDR) -> BOS -> top
    pts = [
        (80, 316),
        (140, 196),   # Old High
        (216, 368),   # Origin low
        (292, 246),   # Push up before break
        (332, 286),   # Last pullback BEFORE breaking old high -> SNDR!
        (434, 114),   # Strong BOS expansion to new high
    ]
    d.polyline(pts, kind="ink", width=2.7)

    # Two TRUE zones
    d.zone(306, 250, 560, 42, kind="accent", label="真墙 ①：破位发力区（破前极值前的最后反向蓄力 · 常对齐 30%–50%）", align="right")
    d.zone(194, 344, 672, 42, kind="bull", label="真墙 ②：行情起源区（整段推动波底层发源地 · 常对齐 70%–100%）", align="right")

    # Right side 0 / 30 / 50 / 70 / 100 ruler anchored from New High / Old High to Origin
    rx1, rx2 = 492, 872
    levels = [
        (114, "0%   波段新极值（止盈弱高点）", "muted"),
        (196, "30%  浅区边界参考", "soft"),
        (250, "50%  中轴 / 折溢价分界", "gold"),
        (320, "70%  深区起源前哨", "bull"),
        (386, "100% 受保护防线底边", "bull"),
    ]
    for y, lbl, k in levels:
        d.line(rx1, y, rx2, y, kind=k, width=1.1, dashed="3 3")
        d.text(rx2 + 8, y + 4, lbl.split()[0], size=10.5, kind=k, weight=700, mono=True)

    # Two valid pullback paths shown
    d.polyline([(434, 114), (528, 266), (620, 128)], kind="accent", width=2.2, dashed="5 3", arrow="accent")
    d.pill(538, 224, "浅回调踩发力区起飞", "accent", 10.5)

    d.polyline([(434, 114), (636, 362), (758, 124)], kind="bull", width=2.2, dashed="5 3", arrow="bull")
    d.pill(716, 326, "深回调踩起源区起飞", "bull", 10.5)

    # Fake mid-zone warning near old top
    d.box(384, 164, 52, 20, "bear", rx=4, dashed=True)
    d.text(444, 178, "✘ 边缘清算小区（拉黑）", size=10.2, kind="bear", weight=700)

    d.text(480, 424, "放弃满屏画五六个框：每条推动腿只锁定发力区与起源区，其余半空小停顿全部忽略", size=11.5, kind="soft", weight=600, anchor="middle")
    d.save("03-01-two-true-zones.svg")


def draw_03_02() -> None:
    d = Diagram("d0302", "30 / 50 / 70 区域生死判官：新鲜保留 · 浅触预警 · 过半淘汰", "第一卷 · 图 3-2", height=440)

    # 3 Columns
    # Col 1: Fresh
    d.panel(20, 66, 298, 354, "① 完全新鲜（未触 30%/50%）", "bull")
    d.zone(40, 236, 258, 86, kind="bull", label="新鲜买墙", align="left")
    d.level(40, 298, 279, "50% 生死线", kind="gold", dashed="4 3", label_side="right", dy=-5)
    d.polyline([(56, 314), (118, 134), (176, 178), (226, 248), (284, 118)], kind="bull", width=2.5, arrow="bull")
    d.dot(226, 248, 5, "bull")
    d.pill(169, 364, "✔ 首次回踩 · 剩余订单最充沛", "bull", 10.8)
    d.text(169, 396, "重点保留，正常等待入墙确认", size=10.5, kind="soft", anchor="middle")

    # Col 2: Shallow tap 30% -> fails to make new high -> dives to 70%
    d.panel(331, 66, 298, 354, "② 轻触 30% 未破新极值", "gold")
    d.zone(351, 224, 258, 44, kind="gold", label="30% 浅区（已耗）", align="left", dashed=True)
    d.zone(351, 290, 258, 46, kind="bull", label="70% 深区起源", align="left")
    d.polyline([(366, 326), (414, 132), (456, 238), (492, 162), (534, 310), (596, 120)], kind="ink", width=2.4)
    d.polyline([(534, 310), (596, 120)], kind="bull", width=2.6, arrow="bull")
    d.dot(456, 238, 4.5, "gold")
    d.text(494, 152, "未创新高!", size=10.2, kind="bear", weight=700, anchor="middle")
    d.dot(534, 310, 5, "bull")
    d.pill(480, 364, "⚠ 下次直接跳过 30% 等 70%", "gold", 10.8)
    d.text(480, 396, "浅层买盘耗尽，二次回探直穿深区", size=10.5, kind="soft", anchor="middle")

    # Col 3: Already tapped 50%+ and failed -> Dead zone!
    d.panel(642, 66, 298, 354, "③ 踩过 50% 仍未破新极值", "bear")
    d.zone(662, 226, 258, 86, kind="bear", label="已掏空废墙（删！）", align="left", dashed=True)
    d.level(662, 920, 269, "50% 生死线", kind="gold", dashed="4 3", label_side="right", dy=-5)
    d.polyline([(676, 304), (722, 136), (766, 282), (804, 174), (866, 350)], kind="bear", width=2.5, arrow="bear")
    d.dot(766, 282, 4.5, "bear")
    d.text(808, 162, "未能破前高", size=10.2, kind="bear", weight=700, anchor="middle")
    d.pill(791, 364, "✘ 立即删除 · 再碰必一脚穿", "bear", 10.8)
    d.text(791, 396, "废墙已沦为散户止损靶子", size=10.5, kind="soft", anchor="middle")

    d.save("03-02-mitigation-lifecycle.svg")


def draw_03_03() -> None:
    d = Diagram("d0303", "50% 折溢价贵贱标尺 × 高周期硬边界共振装甲", "第一卷 · 图 3-3", height=440)

    # Left half: Premium vs Discount pricing box
    d.panel(24, 66, 444, 352, "① 价格贵贱标尺：折价买 · 溢价卖 · 中轴禁手", "neutral")

    # Premium half (top)
    d.box(46, 108, 400, 118, "bear", rx=6, stroke_w=1)
    d.text(60, 130, "溢价区（50%–100% · 偏贵）", size=12, kind="bear", weight=700)
    d.text(60, 150, "空头首选出击区 / 多头严禁在此追高", size=10.6, kind="soft")

    # Discount half (bottom)
    d.box(46, 258, 400, 138, "bull", rx=6, stroke_w=1)
    d.text(60, 362, "折价区（0%–50% · 便宜）", size=12, kind="bull", weight=700)
    d.text(60, 382, "多头唯一高性价比买区（优选 50%–70%+）", size=10.6, kind="soft")

    # 50% No-Edge Middle Strip
    d.box(46, 226, 400, 32, "gold", rx=4, stroke_w=1.2)
    d.text(246, 246, "50% 公允中轴 · 无优势禁手区（只作第一止盈，不开新仓）", size=11, kind="gold", weight=700, anchor="middle")

    # Show a bad buy in premium vs good buy in discount
    d.polyline([(84, 376), (168, 126), (222, 184), (242, 168), (314, 316), (394, 122)], kind="ink", width=2.4)
    d.dot(222, 184, 5, "bear")
    d.pill(296, 184, "✘ 昂贵区假多信号", "bear", 10.2)
    d.dot(314, 316, 5, "bull")
    d.pill(352, 316, "✔ 折价买墙真启动", "bull", 10.5)

    # Right half: Multi-layer hard wall confluence
    d.panel(490, 66, 446, 352, "② 三层共振装甲：把普通墙升级为 A++ 硬墙", "accent")

    # Stacked confluence band
    d.zone(516, 260, 394, 78, kind="accent", label="", align="right")
    d.text(902, 276, "4 小时未消耗大买墙", size=11, kind="accent", weight=700, anchor="end")
    d.zone(546, 282, 210, 34, kind="bull", label="15 分钟新鲜起源区", align="left")
    d.level(510, 912, 326, "前日低点（日线级大止损边界）", kind="gold", dashed="6 3", label_side="right", dy=-5)
    d.level(510, 748, 268, "1H 实体激活的开盘箱体边界", kind="accent", dashed="3 3", label_side="left", dy=-6)

    # Price sweeping PDL into stacked zone & shooting up
    d.polyline([(534, 148), (602, 224), (636, 198), (702, 324), (748, 250), (776, 272), (868, 118)], kind="bull", width=2.7, arrow="bull")
    d.dot(702, 324, 5.5, "gold")
    d.pill(702, 366, "扫穿前日低点 + 刺入双重套娃买墙 = 全天最硬战场", "bull", 10.5)

    d.text(713, 400, "注：开盘箱体须等整点 1H 实体收出边界外才激活；缺口仅作共振加分不裸挂", size=10.3, kind="soft", anchor="middle")
    d.save("03-03-discount-confluence.svg")


def draw_03_04() -> None:
    d = Diagram("d0304", "流动性前后双检：扫荡充能 · 前方有饵 vs 前后真空陷阱墙", "第一卷 · 图 3-4", height=440)

    # Panel 1: Past Sweep Zone
    d.panel(20, 66, 298, 354, "向后看 · 扫荡充能区（高含金量）", "bull")
    d.level(38, 178, 292, "", kind="gold", dashed="4 3")
    d.text(40, 282, "旧低止损池", size=10.2, kind="gold", weight=700)
    d.zone(106, 284, 192, 42, kind="bull", label="扫荡充能买墙", align="right")
    d.polyline([(46, 214), (82, 292), (110, 232), (140, 318), (208, 134), (246, 298), (294, 118)], kind="bull", width=2.4, arrow="bull")
    d.dot(140, 318, 5, "gold")
    d.text(169, 348, "诞生瞬间扫掉旧低点吃满筹码", size=10.4, kind="gold", weight=700, anchor="middle")
    d.pill(169, 386, "✔ 真实大资金留痕，防守极硬", "bull", 10.6)

    # Panel 2: Inducement in front of POI (Left or Right)
    d.panel(331, 66, 298, 354, "向前看 · 墙前有诱饵（燃料充沛）", "accent")
    d.zone(350, 288, 260, 44, kind="accent", label="目标买墙", align="right")
    d.polyline([(364, 326), (416, 224), (442, 250), (492, 126), (528, 224), (546, 200), (566, 304), (608, 122)], kind="ink", width=2.3)
    d.polyline([(566, 304), (608, 122)], kind="bull", width=2.6, arrow="bull")
    d.level(442, 560, 250, "", kind="gold", dashed="4 3")
    d.text(444, 268, "前方诱饵低点（燃料）", size=10.2, kind="gold", weight=700)
    d.dot(442, 250, 4.2, "gold")
    d.dot(528, 224, 4.2, "gold")
    d.text(480, 356, "先吃掉前方早盘多头止损 → 再精准踩墙起飞", size=10.3, kind="soft", weight=600, anchor="middle")
    d.pill(480, 386, "✔ 左侧腿内或右侧现造诱饵皆有效", "accent", 10.5)

    # Panel 3: No Inducement Trap!
    d.panel(642, 66, 298, 354, "高危警报 · 无诱饵孤立陷阱墙", "bear")
    d.zone(662, 228, 258, 38, kind="bear", label="中段孤立墙（无饵）", align="right", dashed=True)
    d.zone(662, 304, 258, 36, kind="bull", label="后方真正起源深墙", align="right")
    # Straight rocket leg up (no left structure), straight drop through mid-zone into origin
    d.polyline([(676, 332), (762, 118), (824, 318), (906, 128)], kind="ink", width=2.4)
    d.polyline([(762, 118), (824, 318)], kind="bear", width=2.6)
    d.polyline([(824, 318), (906, 128)], kind="bull", width=2.6, arrow="bull")
    d.dot(798, 246, 6, "bear")
    d.text(722, 186, "左侧光秃直拉", size=10.3, kind="bear", weight=700, anchor="middle")
    d.text(856, 206, "一脚踩穿!", size=10.5, kind="bear", weight=700, anchor="middle")
    d.text(791, 358, "前后皆无诱饵 → 你这面墙本身就是待吃的止损", size=10.2, kind="bear", weight=700, anchor="middle")
    d.pill(791, 386, "✘ 严禁盲挂，去等后方起源深墙", "bear", 10.5)

    d.save("03-04-liquidity-fuel-trap.svg")


def main() -> None:
    fns = [
        draw_00_01, draw_00_02,
        draw_01_01, draw_01_02, draw_01_03,
        draw_02_01, draw_02_02, draw_02_03,
        draw_03_01, draw_03_02, draw_03_03, draw_03_04,
    ]
    for fn in fns:
        fn()
    print(f"Generated {len(fns)} Part I diagrams.")


if __name__ == "__main__":
    main()
