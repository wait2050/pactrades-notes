#!/usr/bin/env python3
"""绘制第二卷、第三卷与附录（第 04–09 章）的全部 16 幅原创矢量图解。"""

from svg_kit import Diagram, COLORS


def draw_04_01() -> None:
    d = Diagram("d0401", "动态三态演进：回调永远趋向延续，直至延续失败方成反转", "第二卷 · 图 4-1", height=440)

    # Left panel: Pullback -> Successful Continuation
    d.panel(24, 66, 444, 352, "场景一 · 正常回调 → 墙内翻转 → 成功延续", "bull")
    d.zone(46, 266, 398, 48, kind="bull", label="高周期未消耗买墙", align="right")
    d.level(46, 444, 140, "前高靶点（延续任务目标）", kind="accent", dashed="5 3", label_side="right", dy=-6)
    d.level(46, 444, 326, "受保护防线", kind="bull", dashed="4 3", label_side="left", dy=14)

    # Big bull leg up, internal pullback down into zone, flip up & break high
    d.polyline([(64, 324), (154, 140)], kind="accent", width=3.0)
    d.polyline([(154, 140), (190, 206), (212, 180), (254, 286)], kind="bear", width=2.2)
    d.polyline([(254, 286), (284, 250), (304, 268), (398, 96)], kind="bull", width=2.8, arrow="bull")
    d.dot(254, 286, 5, "bull")
    d.pill(200, 232, "① 回调（高多低空）", "bear", 10.2)
    d.pill(354, 224, "② 墙内翻转重启延续", "bull", 10.5)
    d.text(246, 386, "只要大防线未破且低周期重新翻多，默认继续攻击新高", size=11, kind="ink", weight=600, anchor="middle")

    # Right panel: Pullback -> Continuation FAILS -> Reversal!
    d.panel(492, 66, 444, 352, "场景二 · 延续尝试失败 → 再度反向翻转 → 正式反转", "bear")
    d.zone(514, 266, 398, 48, kind="bull", label="原买墙（此次托举失败）", align="left", dashed=True)
    d.level(514, 912, 140, "前高（未能突破！）", kind="bear", dashed="5 3", label_side="right", dy=-6)

    d.polyline([(532, 324), (618, 140)], kind="accent", width=2.8)
    d.polyline([(618, 140), (656, 208), (674, 186), (712, 284)], kind="bear", width=2.2)
    d.polyline([(712, 284), (766, 178)], kind="gold", width=2.5)
    d.polyline([(766, 178), (802, 226), (820, 204), (888, 368)], kind="bear", width=2.8, arrow="bear")
    d.dot(766, 178, 5.5, "bear")
    d.pill(796, 166, "✘ 延续失败（未创新高先翻空）", "bear", 10.2)
    d.level(680, 912, 284, "", kind="bear", dashed="3 3")
    d.text(906, 334, "未完成任务的低点被反手扫穿", size=10.6, kind="bear", weight=700, anchor="end")
    d.text(714, 386, "起涨低点未完成创高任务 → 预期立刻切换为反转砸穿该低点", size=11, kind="bear", weight=700, anchor="middle")

    d.save("04-01-pullback-cont-rev.svg")


def draw_04_02() -> None:
    d = Diagram("d0402", "逼近高周期关键极值的三种高频脚本（预判接下来的两步）", "第二卷 · 图 4-2", height=450)

    # 3 Columns
    # Script 1 (~70%)
    d.panel(20, 66, 298, 362, "脚本一 · 提前深折返（约 70%）", "accent")
    d.level(38, 300, 128, "高周期目标前高", kind="accent", dashed="5 3", label_side="right", dy=-6)
    d.zone(38, 266, 260, 42, kind="bull", label="下方新鲜买墙", align="right")
    d.polyline([(48, 310), (102, 128), (138, 212), (174, 150), (218, 282), (286, 98)], kind="ink", width=2.4)
    d.polyline([(174, 150), (218, 282)], kind="gold", width=2.6)
    d.polyline([(218, 282), (286, 98)], kind="bull", width=2.7, arrow="bull")
    d.dot(174, 150, 5, "gold")
    d.text(174, 140, "差一点未碰先退!", size=10.2, kind="gold", weight=700, anchor="middle")
    d.box(34, 332, 270, 82, "neutral", rx=6)
    d.text(169, 356, "顺势单在极值前提前停手", size=11.5, kind="accent", weight=700, anchor="middle")
    d.text(169, 378, "不追最后一棒；待回踩买墙", size=10.5, kind="soft", anchor="middle")
    d.text(169, 398, "再接力博弈真正突破新高", size=10.5, kind="soft", anchor="middle")

    # Script 2 (~15%)
    d.panel(331, 66, 298, 362, "脚本二 · 影线刺破收回（约 15%）", "bear")
    d.level(349, 611, 146, "高周期前高", kind="accent", dashed="5 3", label_side="left", dy=-6)
    # Draw actual candle piercing with wick and closing below
    d.polyline([(360, 296), (424, 146), (464, 232), (504, 156)], kind="ink", width=2.3)
    d.candle(516, 156, 114, 198, 188, w=12)  # Long upper wick sweep & bear close!
    d.polyline([(524, 188), (552, 246), (572, 224), (602, 310)], kind="bear", width=2.6, arrow="bear")
    d.dot(516, 114, 5, "gold")
    d.text(566, 122, "仅影线刺破", size=10.2, kind="bear", weight=700)
    d.text(566, 138, "实体收回下方", size=10.2, kind="soft")
    d.box(345, 332, 270, 82, "neutral", rx=6)
    d.text(480, 356, "事实上的双顶拒绝", size=11.5, kind="bear", weight=700, anchor="middle")
    d.text(480, 378, "预期直接向下反向折返", size=10.5, kind="soft", anchor="middle")
    d.text(480, 398, "目标直指区间内部低点", size=10.5, kind="soft", anchor="middle")

    # Script 3 (~15%)
    d.panel(642, 66, 298, 362, "脚本三 · 实体突破回补（约 15%）", "bull")
    d.level(660, 922, 168, "实体强势收破前高", kind="bull", dashed="5 3", label_side="left", dy=-6)
    d.zone(660, 246, 260, 42, kind="bull", label="身后未回补发力区", align="right")
    d.polyline([(670, 294), (722, 168), (756, 264)], kind="ink", width=2.3)
    d.candle(784, 212, 116, 218, 126, w=12)  # Big bull body close above!
    d.polyline([(792, 126), (826, 262), (898, 106)], kind="bull", width=2.5, arrow="bull")
    d.dot(826, 262, 5, "gold")
    d.text(850, 198, "先回补再走", size=10.4, kind="gold", weight=700, anchor="middle")
    d.box(656, 332, 270, 82, "neutral", rx=6)
    d.text(791, 356, "三大脚本惊人共性：", size=11.5, kind="bull", weight=700, anchor="middle")
    d.text(791, 378, "抵达极值门口大概率都先折返！", size=10.6, kind="ink", weight=600, anchor="middle")
    d.text(791, 398, "拒绝追破位，等回补再优雅上车", size=10.5, kind="soft", anchor="middle")

    d.save("04-02-three-extreme-scripts.svg")


def draw_04_03() -> None:
    d = Diagram("d0403", "在震荡诞生的第一秒立刻识别区间：四步精准划界与脱离标准", "第二卷 · 图 4-3", height=450)

    # Horizontal range corridor
    d.zone(248, 134, 536, 32, kind="bear", label="区间上轨（失败回落前最后推高 K 线）", align="right")
    d.zone(248, 304, 536, 32, kind="bull", label="区间下轨（本轮推动起始防线）", align="right")
    d.box(248, 184, 536, 102, "gold", rx=4, stroke_w=1, dashed=True)
    d.text(516, 239, "50% 中轴空白禁手区 · 严禁在此开任何新仓", size=12, kind="gold", weight=700, anchor="middle")

    # Step 1: Prior downtrend flipped bullish (BOS up)
    d.level(44, 210, 240, "前期结构破位切换", kind="muted", dashed="4 3", label_side="left", dy=-6)
    d.polyline([(48, 224), (88, 294), (118, 240), (146, 328), (222, 138)], kind="accent", width=2.6)
    d.pill(116, 368, "① 结构切换/延续完成", "accent", 10.8)

    # Step 2: Pullback + First Failure (fails to break 138!)
    d.polyline([(222, 138), (264, 228), (308, 160), (366, 314)], kind="ink", width=2.4)
    d.dot(308, 160, 5.5, "gold")
    d.pill(318, 96, "② 首次推进失败 = 第一秒预警！", "gold", 11)
    d.line(318, 110, 310, 152, kind="gold", width=1.4, arrow="gold")

    # Step 3: Holds origin & bounces -> 100% Confirmed Range!
    d.dot(366, 314, 5.5, "bull")
    d.pill(390, 372, "③ 回踩下轨不破并折返 = 100% 锁定区间", "bull", 10.8)
    d.line(384, 358, 370, 324, kind="bull", width=1.4, arrow="bull")

    # Inside range swings + fake wick above top
    d.polyline([(366, 314), (446, 152), (512, 312), (584, 150), (634, 308), (702, 156), (748, 210)], kind="ink", width=2.2)
    # Fake wick above top at x=584
    d.line(584, 150, 584, 108, kind="bear", width=1.8)
    d.text(584, 98, "影线刺破不算脱离!", size=10.4, kind="bear", weight=700, anchor="middle")

    # Step 4: True body close breakout outside top boundary!
    d.candle(816, 158, 96, 164, 106, w=13)
    d.polyline([(748, 210), (792, 156), (808, 158)], kind="ink", width=2.2)
    d.polyline([(824, 106), (856, 136), (924, 78)], kind="bull", width=2.8, arrow="bull")
    d.pill(836, 372, "④ 实体收盘出轨方算真脱离", "bull", 10.8)
    d.line(836, 358, 818, 170, kind="bull", width=1.3, dashed="3 3", arrow="bull")

    d.text(480, 424, "震荡市只在上下轨边缘按规则轻快博弈；一旦区间首单吃损，立即执行 30 分钟冷却", size=11.2, kind="soft", weight=600, anchor="middle")
    d.save("04-03-first-second-range.svg")


def draw_05_01() -> None:
    d = Diagram("d0501", "扫取流动性后的三张底牌：等市场先亮牌，绝不盲目挂单赌运气", "第二卷 · 图 5-1", height=450)

    # Panel 1: Sharp Immediate Turn
    d.panel(20, 66, 298, 362, "底牌一 · 立刻强势急转", "bull")
    d.zone(38, 108, 260, 36, kind="bear", label="高周期新鲜卖墙", align="right")
    d.level(38, 210, 148, "待扫前高流动性", kind="gold", dashed="4 3", label_side="left", dy=14)
    d.polyline([(48, 248), (94, 148), (124, 210), (156, 122)], kind="ink", width=2.2)
    d.dot(156, 122, 5, "gold")
    # Big aggressive displacement down + pullback into FVG/zone + drop
    d.candle(176, 126, 120, 218, 212, w=11)
    d.candle(196, 212, 206, 252, 246, w=11)
    d.polyline([(202, 246), (232, 184), (290, 314)], kind="bear", width=2.7, arrow="bear")
    d.zone(170, 168, 92, 26, kind="bear", label="回踩切入", align="right")
    d.box(34, 336, 270, 78, "neutral", rx=6)
    d.text(169, 360, "大声喊出你的名字", size=11.5, kind="bull", weight=700, anchor="middle")
    d.text(169, 382, "扫点后立刻强位移破结构", size=10.5, kind="soft", anchor="middle")
    d.text(169, 400, "等回踩新发力区顺势出击", size=10.5, kind="soft", anchor="middle")

    # Panel 2: Accumulation -> Final Manipulation -> Distribution (Best!)
    d.panel(331, 66, 298, 362, "底牌二 · 蓄势后再刺最后一刀", "gold")
    d.zone(349, 106, 260, 36, kind="bear", label="左侧深层卖墙", align="right")
    d.level(349, 456, 152, "首次扫高点", kind="gold", dashed="4 3", label_side="left", dy=14)
    # Sweep -> sideways accumulation -> final stab into POI -> crash through acc lows!
    d.polyline([(358, 244), (392, 152), (414, 198), (434, 148)], kind="ink", width=2.1)
    d.box(436, 148, 86, 52, "gold", rx=5, dashed=True)
    d.polyline([(434, 148), (452, 194), (470, 156), (488, 196), (506, 154)], kind="gold", width=2.0)
    d.text(476, 234, "横盘蓄势诱捕早盘空头", size=10, kind="gold", weight=700, anchor="middle")
    # Final manipulation stab up into POI then drop hard
    d.polyline([(506, 154), (534, 118), (598, 314)], kind="bear", width=2.8, arrow="bear")
    d.dot(534, 118, 5.5, "bear")
    d.text(548, 102, "终极一刺!", size=10.5, kind="bear", weight=700)
    d.level(436, 610, 202, "", kind="bear", dashed="3 3")
    d.text(516, 272, "必打穿蓄势区低点", size=10.2, kind="bear", weight=700, anchor="middle")
    d.box(345, 336, 270, 78, "neutral", rx=6)
    d.text(480, 360, "胜率最高的黄金猎杀剧本", size=11.5, kind="gold", weight=700, anchor="middle")
    d.text(480, 382, "扫后不立刻跌 = 正在造饵蓄势", size=10.5, kind="soft", anchor="middle")
    d.text(480, 400, "忍住不早进，等终极一刺后收割", size=10.5, kind="soft", anchor="middle")

    # Panel 3: Spooling / Liquidity Run (DO NOT CATCH KNIFE!)
    d.panel(642, 66, 298, 362, "底牌三 · 强动能直冲奔跑", "bear")
    d.zone(660, 194, 260, 34, kind="bear", label="沿途小卖墙（被碾碎）", align="right", dashed=True)
    d.level(660, 920, 112, "更远端大周期目标墙", kind="accent", dashed="5 3", label_side="right", dy=-5)
    # Huge consecutive bull candles running straight through!
    cs = [
        (692, 304, 266, 312, 272),
        (718, 272, 232, 278, 238),
        (744, 238, 194, 244, 200),
        (770, 200, 154, 206, 162),
        (796, 162, 118, 168, 126),
    ]
    for cx, o, h, l, c in cs:
        d.candle(cx, o, h, l, c, w=14)
    d.line(816, 184, 868, 124, kind="bull", width=2.8, arrow="bull")
    d.text(858, 174, "连续大实体", size=10.5, kind="bull", weight=700, anchor="middle")
    d.text(858, 190, "丝毫不回头", size=10.2, kind="soft", anchor="middle")
    d.box(656, 336, 270, 78, "neutral", rx=6)
    d.text(791, 360, "✘ 严禁徒手接飞刀！", size=11.5, kind="bear", weight=700, anchor="middle")
    d.text(791, 382, "立刻撤掉沿途一切逆势挂单", size=10.5, kind="soft", anchor="middle")
    d.text(791, 400, "目送至远端大目标，或顺跟浅回踩", size=10.5, kind="soft", anchor="middle")

    d.save("05-01-three-post-sweep-cards.svg")


def draw_05_02() -> None:
    d = Diagram("d0502", "主观标尺一 · 抵达方式与势能对比（努力 vs 结果）", "第二卷 · 图 5-2", height=430)

    # Left: Healthy Exhausted Arrival
    d.panel(24, 66, 444, 344, "✔ 高胜算抵达：减速收敛 · 步履蹒跚 · 拒绝影线", "bull")
    d.zone(44, 274, 404, 52, kind="bull", label="大中周期新鲜买墙", align="right")

    # Decreasing candle bodies approaching the zone, overlapping, long lower wicks
    cs_l = [
        (78, 132, 126, 192, 184),
        (106, 184, 178, 224, 216),
        (134, 216, 200, 240, 232),
        (162, 232, 214, 254, 248),
        (190, 248, 234, 266, 260),
        (218, 260, 248, 282, 272),
        (246, 272, 264, 314, 280),  # Long lower rejection wick inside zone!
        (274, 280, 228, 286, 234),  # Strong bull engulfing response
        (302, 234, 168, 240, 176),
    ]
    for cx, o, h, l, c in cs_l:
        d.candle(cx, o, h, l, c, w=13)

    d.path("M 78 196 Q 168 278 242 292", kind="gold", width=1.8, dashed="4 3")
    d.text(136, 268, "下跌实体递减、K 线重叠", size=10.6, kind="gold", weight=700, anchor="middle")
    d.dot(246, 312, 5, "bull")
    d.pill(372, 210, "空头力竭 → 一触即弹", "bull", 10.8)
    d.text(246, 376, "同样的买墙，对手盘走得越费力，墙体反击越轻松干脆", size=11, kind="ink", weight=600, anchor="middle")

    # Right: Dangerous Bulldozer Arrival
    d.panel(492, 66, 444, 344, "✘ 高危抵达：推土机式连续大实体直撞（撤单！）", "bear")
    d.zone(512, 250, 404, 52, kind="bull", label="同样画得漂亮的买墙", align="right", dashed=True)

    # Accelerating huge bear candles smashing straight through
    cs_r = [
        (556, 118, 114, 146, 140),
        (586, 140, 136, 182, 176),
        (616, 176, 172, 230, 224),
        (646, 224, 220, 288, 280),  # Smashes deep into zone with full body!
        (676, 280, 272, 342, 334),  # Crushes right through the bottom!
        (706, 334, 326, 366, 356),
    ]
    for cx, o, h, l, c in cs_r:
        d.candle(cx, o, h, l, c, w=14)

    d.line(556, 166, 686, 352, kind="bear", width=2.4, arrow="bear")
    d.pill(814, 176, "实体越跌越大 · 连留缺口", "bear", 10.8)
    d.pill(814, 212, "✘ 立即取消限价挂单！", "bear", 10.8)
    d.text(714, 384, "规则只看“碰没碰线”，主观判断看“是以什么力道撞进来”", size=11, kind="bear", weight=700, anchor="middle")

    d.save("05-02-arrival-energy.svg")


def draw_05_03() -> None:
    d = Diagram("d0503", "主观标尺三 · 高低阻力预判浅深回调（守浅区 vs 跳过浅区等深区）", "第二卷 · 图 5-3", height=440)

    # Left: Low Resistance Shallow Pullback (Trade shallow zone!)
    d.panel(24, 66, 444, 352, "① 浅回调剧本：底部无强扫荡 + 拖沓留密低点", "accent")
    d.zone(46, 110, 398, 34, kind="bear", label="70% 深区起源卖墙", align="right", dashed=True)
    d.zone(46, 198, 398, 36, kind="bear", label="30%–50% 浅层发力卖墙（此处压制！）", align="right")
    # Down impulse, no big sweep at bottom, choppy corrective bounce leaving neat lows
    d.polyline([(64, 124), (144, 326)], kind="bear", width=2.6)
    d.polyline([(144, 326), (174, 294), (190, 308), (222, 266), (238, 280), (270, 236), (286, 250), (318, 212)], kind="gold", width=2.1)
    d.polyline([(318, 212), (424, 368)], kind="bear", width=2.8, arrow="bear")
    # Highlight domino lows
    for px, py in [(190, 308), (238, 280), (286, 250)]:
        d.dot(px, py, 3.8, "gold")
    d.line(182, 320, 300, 254, kind="gold", width=1.4, dashed="4 3")
    d.text(260, 328, "一排低阻力多米诺低点", size=10.5, kind="gold", weight=700, anchor="middle")
    d.text(104, 346, "底部未扫重要大低点", size=10.2, kind="soft", anchor="middle")
    d.text(246, 392, "缺乏推动深反弹的买盘燃料 → 浅区扫清小高点即一举横扫下方低点", size=10.6, kind="ink", weight=600, anchor="middle")

    # Right: Strong Bottom Sweep -> Deep Pullback (Skip shallow zone!)
    d.panel(492, 66, 444, 352, "② 深回调剧本：底部强扫大低点 → 跳过浅区等深区", "bear")
    d.zone(514, 110, 398, 36, kind="bear", label="70% 溢价深区起源卖墙（真战场！）", align="right")
    d.zone(514, 214, 398, 34, kind="bear", label="浅层卖墙（沦为向上爆破燃料！）", align="right", dashed=True)
    d.level(514, 700, 324, "高周期重要低点被强扫！", kind="bull", dashed="5 3", label_side="left", dy=15)

    d.polyline([(534, 126), (598, 324), (626, 286), (654, 346)], kind="bear", width=2.4)
    d.dot(654, 346, 5.5, "bull")
    # Strong impulsive bounce smashing straight through shallow zone up to deep origin!
    d.polyline([(654, 346), (722, 232), (746, 250), (802, 126), (894, 336)], kind="ink", width=2.4)
    d.polyline([(654, 346), (802, 126)], kind="bull", width=2.6)
    d.polyline([(802, 126), (894, 336)], kind="bear", width=2.7, arrow="bear")
    d.dot(764, 224, 5.5, "bear")
    d.pill(748, 186, "浅墙被强动能直接穿透", "bear", 10.2)
    d.text(714, 392, "底部吃足卖方止损燃料 → 警惕浅区变陷阱，耐心在上方深区起源狙击", size=10.6, kind="bear", weight=700, anchor="middle")

    d.save("05-03-shallow-vs-deep-pullback.svg")


def draw_05_04() -> None:
    d = Diagram("d0504", "双向“如果—那么”条件剧本：绝不嫁给预测，只对客观价格做反应", "第二卷 · 图 5-4", height=440)

    # Top starting box: Pre-market anchor
    d.box(240, 68, 480, 62, "accent", rx=9, stroke_w=1.5)
    d.text(480, 93, "盘前一句话叙事（双向锚定，不赌单边）", size=13, kind="accent", weight=700, anchor="middle")
    d.text(480, 116, "“价格刚从 4H 弱高点回落，正在奔向 15M 折价买墙 A”", size=11.5, kind="ink", weight=600, anchor="middle")

    # Central decision gate
    d.line(480, 130, 480, 160, kind="accent", width=2, arrow="accent")
    d.pill(480, 174, "价格抵达买墙 A 后，市场亮出哪一种客观反应？", "gold", 11.5)

    # 3 Branch arrows
    d.polyline([(480, 188), (480, 210), (170, 210), (170, 232)], kind="bull", width=2, arrow="bull")
    d.line(480, 188, 480, 232, kind="gold", width=2, arrow="gold")
    d.polyline([(480, 188), (480, 210), (790, 210), (790, 232)], kind="bear", width=2, arrow="bear")

    # Branch A: Bullish alignment
    d.panel(24, 238, 292, 178, "分支 A · 认同剧本（三者共振）", "bull")
    d.text(40, 278, "如果：墙内完成扫荡 + 亮出底牌一/二", size=11, kind="ink", weight=600)
    d.text(40, 300, "且六维主观读盘评分 ≥ 5 分", size=11, kind="bull", weight=700)
    d.line(40, 316, 300, 316, kind="border", width=1)
    d.text(40, 340, "那么：果断按标准 1R 顺大势做多", size=11.5, kind="bull", weight=700)
    d.text(40, 362, "止损锁在墙外，目标瞄准 4H 弱高点", size=10.8, kind="soft")
    d.text(40, 392, "✔ 叙事 + 当下价格 + 扳机完全对齐", size=10.5, kind="bull", weight=700)

    # Branch B: Ambiguous / Chop
    d.panel(334, 238, 292, 178, "分支 B · 模糊纠缠（拒绝猜谜）", "gold")
    d.text(350, 278, "如果：入墙后迟迟不走位移，或反复", size=11, kind="ink", weight=600)
    d.text(350, 300, "拉毛刺上下洗盘、高低周期互相打架", size=11, kind="ink", weight=600)
    d.line(350, 316, 610, 316, kind="border", width=1)
    d.text(350, 340, "那么：立刻管住手，记录“继续观望”", size=11.5, kind="gold", weight=700)
    d.text(350, 362, "绝不切 1 分钟硬凑理由说服自己", size=10.8, kind="soft")
    d.text(350, 392, "⚠ 看不清流动性时，你就是流动性", size=10.5, kind="gold", weight=700)

    # Branch C: Invalidation / Flip
    d.panel(644, 238, 292, 178, "分支 C · 叙事证伪（秒弃执念）", "bear")
    d.text(660, 278, "如果：价格带连续大实体直接砸穿买墙 A", size=11, kind="ink", weight=600)
    d.text(660, 300, "并实体收破下沿防线（底牌三推土机）", size=11, kind="bear", weight=700)
    d.line(660, 316, 920, 316, kind="border", width=1)
    d.text(660, 340, "那么：多头剧本瞬间作废！禁止抄底", size=11.5, kind="bear", weight=700)
    d.text(660, 362, "转为观望等更深起源墙，或反抽看空", size=10.8, kind="soft")
    d.text(660, 392, "✔ 放弃证明自己正确，只站在市场一边", size=10.5, kind="bear", weight=700)

    d.save("05-04-if-then-narrative.svg")


def draw_06_01() -> None:
    d = Diagram("d0601", "两大核心入场主动作：结构转向回踩 vs 二次洗盘六步狙击", "第三卷 · 图 6-1", height=450)

    # Left panel: Action 1 - Micro Structure Shift + Pullback
    d.panel(24, 66, 444, 362, "主动作一 · 结构转向回踩（日常稳健主力）", "accent")
    d.zone(44, 266, 404, 62, kind="bull", label="中周期新鲜折价买墙", align="right")
    # Downward approach sweeping local low inside zone
    pts1 = [
        (62, 134),
        (114, 232),
        (138, 198),
        (178, 286),   # Local low inside zone
        (204, 250),   # Micro LH to be broken!
        (232, 314),   # Sweep local low inside zone!
        (280, 210),   # Breaks ABOVE 250 -> Micro structure shift!
        (316, 276),   # Pullback to micro zone / 50% -> ENTRY!
        (416, 108),   # Target expansion
    ]
    d.polyline(pts1[:6], kind="bear", width=2.2)
    d.polyline(pts1[5:], kind="bull", width=2.7, arrow="bull")
    d.level(194, 304, 250, "打破微观前高（确认转向）", kind="accent", dashed="4 3", label_side="right", dy=-5)
    d.dot(232, 314, 4.5, "gold")
    d.text(168, 318, "扫局部低点", size=10.2, kind="gold", weight=700)
    d.zone(262, 262, 74, 26, kind="accent", label="", align="left")
    d.dot(316, 276, 5.5, "bull")
    d.pill(364, 276, "回踩介入点", "bull", 10.5)
    d.level(210, 442, 336, "硬止损放扫荡极值外侧", kind="bear", dashed="5 3", label_side="right", dy=14)
    d.text(246, 396, "严排：延续下跌 K 线不算转向；废墙后续信号一律作废", size=10.5, kind="soft", weight=600, anchor="middle")

    # Right panel: Action 2 - 6-Step Double Sweep Sniper
    d.panel(492, 66, 444, 362, "主动作二 · 二次洗盘六步狙击（精准收割假动作）", "gold")
    d.zone(512, 276, 404, 48, kind="bull", label="大/中周期新鲜起源墙", align="right")
    d.level(512, 652, 212, "① 破旧结构确立新向", kind="muted", dashed="4 3", label_side="left", dy=-6)

    pts2 = [
        (524, 286),
        (586, 186),   # 1 Breakout
        (618, 240),   # 2 First stop (inducement!)
        (670, 140),   # 3 New high (traps late buyers!)
        (722, 302),   # 4 Liquidates #2 into POI!
        (756, 258),   # Bounce
        (778, 290),   # Double bottom / micro shift confirmation
        (806, 252),   # 5 Trigger entry!
        (896, 148),   # 6 Target just inside #3!
    ]
    d.polyline(pts2[:4], kind="accent", width=2.3)
    d.polyline(pts2[3:5], kind="bear", width=2.4)
    d.polyline(pts2[4:], kind="bull", width=2.7, arrow="bull")

    # Number badges 1..6
    nums = [
        (586, 170, "①", "accent"),
        (618, 258, "② 首停支点", "gold"),
        (670, 124, "③ 诱盘新高", "accent"),
        (672, 342, "④ 清算②入墙", "bear"),
        (838, 252, "⑤ 确认入场", "bull"),
        (884, 130, "⑥ ③正内侧止盈", "bull"),
    ]
    for nx, ny, nt, nk in nums:
        d.pill(nx, ny, nt, nk, 10)
    d.line(702, 330, 720, 308, kind="bear", width=1.2)

    d.level(614, 744, 240, "", kind="gold", dashed="3 3")
    d.level(714, 916, 344, "硬止损锁在 ④ 号极值外", kind="bear", dashed="5 3", label_side="right", dy=14)
    d.text(714, 396, "切忌在 ④ 徒手接飞刀！等 ⑤ 双底或微观翻转向外突破切入", size=10.5, kind="ink", weight=600, anchor="middle")

    d.save("06-01-two-core-entries.svg")


def draw_06_02() -> None:
    d = Diagram("d0602", "顺势中继三周期协同：大周期健康浪 × 中周期新鲜墙 × 小周期假破直入", "第三卷 · 图 6-2", height=440)

    # 3 connected panels left -> mid -> right
    # Left: HTF Context (A)
    d.panel(20, 66, 260, 352, "大周期（背景与空间）", "accent")
    d.zone(38, 304, 224, 36, kind="bull", label="大周期起源买墙", align="right")
    d.level(38, 262, 118, "大周期弱高点目标", kind="accent", dashed="5 3", label_side="right", dy=-5)
    d.polyline([(56, 322), (118, 212), (144, 242), (218, 128)], kind="bull", width=2.8, arrow="bull")
    d.box(106, 210, 68, 48, "gold", rx=6, dashed=True)
    d.text(140, 276, "第 2 浪中途", size=10.5, kind="gold", weight=700, anchor="middle")
    d.text(150, 372, "✔ 未超第 3 浪", size=10.8, kind="bull", weight=700, anchor="middle")
    d.text(150, 394, "✔ 前方空间充沛", size=10.8, kind="bull", weight=700, anchor="middle")

    d.line(284, 240, 308, 240, kind="accent", width=2.2, arrow="accent")

    # Mid: MTF Fresh Zone (B)
    d.panel(312, 66, 268, 352, "中周期（锁定新鲜发力墙）", "bull")
    d.zone(332, 250, 228, 44, kind="bull", label="未消耗中周期买墙", align="right")
    d.zone(332, 126, 228, 30, kind="bear", label="反向首道墙（第一目标）", align="right", dashed=True)
    d.polyline([(346, 328), (402, 232), (422, 266), (484, 144), (528, 262)], kind="ink", width=2.3)
    d.box(492, 226, 70, 74, "gold", rx=6, dashed=True)
    d.text(446, 362, "等待有效回调抵达新鲜买墙", size=10.8, kind="ink", weight=600, anchor="middle")
    d.text(446, 386, "放大金色框观察小周期点火 →", size=10.5, kind="gold", weight=700, anchor="middle")

    d.line(584, 240, 608, 240, kind="gold", width=2.2, arrow="gold")

    # Right: LTF PO3 Accumulation + Fake Breakdown Sweep into MTF Zone (C)
    d.panel(612, 66, 324, 352, "小周期（墙前蓄势假破直入墙）", "gold")
    d.zone(630, 266, 288, 52, kind="bull", label="中周期新鲜买墙", align="right")
    d.zone(630, 114, 288, 26, kind="bear", label="第一止盈：反向首道墙（保 1:1+）", align="right", dashed=True)

    # Sideways build right above zone -> fake breakdown sweeping into zone -> strong rally!
    d.box(656, 212, 100, 42, "gold", rx=5, dashed=True)
    d.polyline([(636, 178), (664, 246), (686, 218), (706, 248), (728, 220), (748, 248)], kind="ink", width=2.1)
    d.text(706, 200, "墙前横盘堆积诱饵", size=10.4, kind="gold", weight=700, anchor="middle")

    # Fake breakdown sweep into MTF zone then immediate reversal up
    d.polyline([(748, 248), (778, 294), (812, 228), (830, 246), (898, 124)], kind="bull", width=2.8, arrow="bull")
    d.dot(778, 294, 5.5, "bear")
    d.pill(778, 344, "假破扫损直扎入墙", "bear", 10.2)
    d.dot(812, 228, 5, "bull")
    d.pill(872, 218, "顺势介入!", "bull", 10.5)
    d.text(774, 392, "专门收割苦等大反转期间错失的顺势主浪中继", size=10.6, kind="ink", weight=600, anchor="middle")

    d.save("06-02-trend-continuation-snipe.svg")


def draw_06_03() -> None:
    d = Diagram("d0603", "三类入场手势的永恒权衡：确认度 · 盈亏比 · 踏空率", "第三卷 · 图 6-3", height=440)

    # Top spectrum bar
    d.box(36, 70, 888, 52, "neutral", rx=8)
    d.text(74, 100, "◀ 激进左侧（不踏空 · 盈亏比极高 · 需扛无确认风险）", size=11.5, kind="gold", weight=700)
    d.text(886, 100, "稳健右侧（确认度最高 · 防接飞刀 · 接受合理踏空）▶", size=11.5, kind="accent", weight=700, anchor="end")

    # 3 Cards comparing Limit / Reversal Bar / Micro Structure Shift
    cards = [
        (
            24, 142, 292, 276, "手势一 · 直接限价挂单", "gold",
            [("确认度", 25, "bear"), ("盈亏比潜力", 95, "bull"), ("成交率（不踏空）", 95, "bull")],
            "适用语境：仅限 A++ 强共振墙",
            "（扫荡 + 诱饵 + 健康减速全满）",
            "风险：遇底牌三推土机正面吃损",
        ),
        (
            334, 142, 292, 276, "手势二 · 墙内强反转 / 孕线突破", "bull",
            [("确认度", 65, "gold"), ("盈亏比潜力", 70, "bull"), ("成交率（不踏空）", 75, "accent")],
            "适用语境：看盘少、不盯极小周期",
            "（1H / 5M 扫荡强吞没或孕线突破）",
            "注意：单 K 过长须核对空间是否够",
        ),
        (
            644, 142, 292, 276, "手势三 · 微观结构转向回踩", "accent",
            [("确认度", 92, "bull"), ("盈亏比潜力", 82, "bull"), ("成交率（不踏空）", 52, "gold")],
            "适用语境：日常最推荐的默认主力",
            "（入墙扫损 → 小周期破结构回踩）",
            "心态：微笑接纳 V 型直拉的踏空",
        ),
    ]

    for x, y, w, h, title, kind, bars, s1, s2, warn in cards:
        d.panel(x, y, w, h, title, kind)
        for idx, (blbl, pct, bk) in enumerate(bars):
            by = y + 52 + idx * 44
            d.text(x + 16, by, blbl, size=11, kind="ink", weight=600)
            d.text(x + w - 16, by, f"{pct}%", size=10.5, kind=bk, weight=700, anchor="end", mono=True)
            d.box(x + 16, by + 7, w - 32, 11, "neutral", rx=5, stroke_w=0.8)
            bw = (w - 32) * (pct / 100.0)
            d.raw(f'<rect x="{x + 16}" y="{by + 7}" width="{bw:.1f}" height="11" rx="5" fill="{COLORS[bk]}"/>')
        d.line(x + 14, y + 186, x + w - 14, y + 186, kind="border", width=1)
        d.text(x + 16, y + 208, s1, size=11, kind="ink", weight=700)
        d.text(x + 16, y + 228, s2, size=10.4, kind="soft")
        d.text(x + 16, y + 254, warn, size=10.4, kind=kind, weight=700)

    d.save("06-03-entry-tradeoff-triangle.svg")


def draw_07_01() -> None:
    d = Diagram("d0701", "持仓生命周期：拒绝“秒推保本”陷阱，突破压制前高后方移至保本", "第三卷 · 图 7-1", height=440)

    # Demand zone & breathing room
    d.zone(48, 286, 864, 58, kind="bull", label="高周期新鲜买墙（通常需 2–3 根大 K 线完成换手脱离）", align="right")
    d.level(48, 912, 366, "原始硬止损（逻辑失效位外侧 · 固定 1R 风险）", kind="bear", dashed="6 3", label_side="left", dy=16)

    # Price path: drops into zone -> initial bounce -> re-test inside zone (kills early BE!) -> breaks prior high -> rallies to 3R
    pts = [
        (74, 152),
        (146, 250),   # Prior high that created the entry low!
        (206, 332),   # Entry low inside zone
        (256, 276),   # Initial small bounce (+0.8R)
        (308, 316),   # Normal 2nd re-test inside zone!
        (366, 224),   # BREAKS above 250! -> NOW safe to move BE!
        (414, 260),   # Healthy higher pullback
        (542, 134),
        (610, 172),
        (788, 86),    # Target 3R
    ]
    d.polyline(pts[:3], kind="bear", width=2.2)
    d.polyline(pts[2:], kind="bull", width=2.8, arrow="bull")

    # Entry level line
    d.level(200, 520, 304, "开仓成本线（入场价）", kind="accent", dashed="4 3", label_side="right", dy=-5)
    d.dot(224, 304, 5, "accent")

    # Mark the trap at x=308
    d.dot(308, 316, 6, "bear")
    d.pill(308, 396, "✘ 刚浮盈秒推保本者在此被精准洗掉！", "bear", 10.8)
    d.line(308, 382, 308, 324, kind="bear", width=1.5, arrow="bear")

    # Prior high that must be broken before BE
    d.level(136, 468, 250, "“制造出入场低点”的压制前高", kind="gold", dashed="5 3", label_side="left", dy=-7)
    d.dot(354, 250, 5.5, "bull")
    d.pill(460, 194, "✔ 正式突破此高 → 此刻方可安全推保本！", "bull", 11)
    d.line(412, 206, 362, 244, kind="bull", width=1.5, arrow="bull")

    # Target badge
    d.pill(836, 98, "稳稳拿到 3R 主升", "bull", 11)

    d.save("07-01-sl-and-be-lifecycle.svg")


def draw_07_02() -> None:
    d = Diagram("d0702", "三种出场哲学对照：下单前锁死一套，持仓中途严禁来回摇摆", "第三卷 · 图 7-2", height=440)

    # Shared rally shape in 3 panels
    rally = [(40, 290), (96, 210), (118, 240), (176, 160), (200, 194), (258, 108), (284, 152)]

    # Panel 1: Fixed R (Set & Forget)
    d.panel(20, 66, 298, 354, "方案一 · 固定盈亏比（如 1:3）", "accent")
    d.level(38, 300, 148, "固定 3R 自动全平", kind="bull", dashed="5 3", label_side="right", dy=-5)
    d.level(38, 300, 296, "入场成本", kind="muted", dashed="3 3", label_side="left", dy=-5)
    d.level(38, 300, 326, "硬止损 (-1R)", kind="bear", dashed="4 3", label_side="left", dy=14)
    p1 = [(x + 14, y + 6) for x, y in rally]
    d.polyline(p1[:4], kind="bull", width=2.6)
    d.polyline(p1[3:], kind="muted", width=1.8, dashed="4 3")
    d.dot(190, 166, 5.5, "bull")
    d.pill(169, 368, "✔ 筑基期首选：彻底消灭盘中内耗", "accent", 10.4)
    d.text(169, 398, "每日限 3 单，3 胜 1 即净赚 +1R", size=10.4, kind="soft", anchor="middle")

    # Panel 2: Partials + Runner
    d.panel(331, 66, 298, 354, "方案二 · 分批落袋 + 保本尾仓", "gold")
    d.level(349, 611, 214, "目标一 (1:1 / 中轴) 平 70%", kind="gold", dashed="4 3", label_side="left", dy=-5)
    d.level(349, 611, 118, "目标二 远端弱靶点平 30%", kind="bull", dashed="5 3", label_side="left", dy=-5)
    d.level(349, 611, 296, "目标一后尾仓推保本", kind="accent", dashed="3 3", label_side="left", dy=14)
    p2 = [(x + 325, y + 6) for x, y in rally]
    d.polyline(p2[:6], kind="bull", width=2.6)
    d.dot(421, 216, 5, "gold")
    d.dot(583, 114, 5.5, "bull")
    d.pill(480, 368, "✔ 震荡/日内极佳：落袋兼顾弹性", "gold", 10.4)
    d.text(480, 398, "绝不让丰厚浮盈倒亏回去", size=10.4, kind="soft", anchor="middle")

    # Panel 3: Dynamic Trail
    d.panel(642, 66, 298, 354, "方案三 · 动态追踪（吃大波段）", "bull")
    p3 = [(x + 636, y + 6) for x, y in rally]
    d.polyline(p3, kind="bull", width=2.6)
    # Stepped trailing stop line underneath
    trail = [(676, 326), (754, 326), (754, 256), (836, 256), (836, 208), (920, 208)]
    d.polyline(trail, kind="bear", width=2.0, dashed="5 3")
    d.text(850, 224, "阶梯上移止损", size=10.2, kind="bear", weight=700, anchor="middle")
    d.dot(920, 158, 5, "bull")
    d.pill(791, 368, "✔ 趋势进阶：单笔拿 5R–10R+ 大肉", "bull", 10.4)
    d.text(791, 398, "需能平静扛过中途正常回调回吐", size=10.4, kind="soft", anchor="middle")

    d.save("07-02-three-exit-philosophies.svg")


def draw_07_03() -> None:
    d = Diagram("d0703", "两种零歧义动态移损：21 EMA 两步实体确认与滞后一区追踪", "第三卷 · 图 7-3", height=450)

    # Left: 21 EMA Two-Step Trailing
    d.panel(24, 66, 514, 362, "方法 A · 21 EMA 两步实体确认移损（绝非碰线即移）", "accent")
    # Smooth 21 EMA curve
    d.path("M 48 334 C 150 296, 250 250, 344 196 C 414 156, 466 130, 520 112", kind="accent", width=2.2)
    d.text(512, 102, "21 EMA", size=10.8, kind="accent", weight=700, anchor="end", mono=True)

    # Price path: rally -> pullback closing BELOW 21 EMA (Step 1) -> rallies & breaks prior high (Step 2) -> move SL! -> Wave 3-4 candle-by-candle!
    pts_a = [
        (56, 344),
        (132, 232),   # H1
        (182, 294),   # Step 1: Body closes BELOW 21 EMA!
        (274, 174),   # Step 2: Reclaims & breaks H1!
        (318, 226),   # Second close below EMA
        (404, 128),   # Breaks H2 (Wave 3)
        (434, 146),
        (468, 98),    # Wave 4 -> tighten candle-by-candle!
        (492, 134),   # Stopped out cleanly near top!
    ]
    d.polyline(pts_a[:8], kind="bull", width=2.6)
    d.polyline(pts_a[7:], kind="bear", width=2.2)

    d.dot(182, 294, 5, "gold")
    d.pill(182, 336, "步骤 ① 实体收破均线", "gold", 10.2)
    d.level(124, 286, 232, "步骤 ② 回归破前高", kind="bull", dashed="4 3", label_side="right", dy=-5)
    d.dot(246, 232, 4.8, "bull")

    # Moved SL line at 294+margin
    d.level(176, 386, 306, "→ 此时才将止损移至此处外侧", kind="bear", dashed="5 3", label_side="right", dy=14)
    # Wave 3-4 tight candle-by-candle zone
    d.box(418, 90, 96, 74, "gold", rx=6, dashed=True)
    d.text(466, 184, "第 3–4 浪切逐根 K 线", size=10.2, kind="gold", weight=700, anchor="middle")
    d.text(466, 200, "贴身收割高位利润", size=10, kind="soft", anchor="middle")
    d.text(281, 404, "定位边界：21 EMA 只管入场后的持仓移动，绝不拿来找方向或开仓", size=10.6, kind="soft", weight=600, anchor="middle")

    # Right: Lag-One-Structure Trailing
    d.panel(556, 66, 380, 362, "方法 B · 滞后一道结构防线追踪", "bull")
    pts_b = [
        (582, 344),
        (648, 250),
        (676, 284),   # Protected Low 1
        (744, 184),   # BOS 1
        (774, 218),   # Protected Low 2
        (842, 124),   # BOS 2 -> Now move SL to PL1 (lag one)!
        (870, 162),   # Protected Low 3
        (916, 100),   # Running
    ]
    d.polyline(pts_b, kind="bull", width=2.6, arrow="bull")
    d.dot(676, 284, 4.5, "accent")
    d.dot(774, 218, 4.5, "accent")
    d.dot(870, 162, 4.5, "accent")

    d.level(664, 916, 294, "当前止损藏在【前一道】防线外", kind="bear", dashed="5 3", label_side="right", dy=14)
    d.text(774, 236, "最新防线 2（暂不贴靠）", size=10, kind="accent", weight=700, anchor="middle")
    d.text(676, 266, "防线 1", size=10, kind="accent", weight=700, anchor="middle")
    d.pill(746, 356, "永远滞后一区 · 给主浪留足呼吸", "bull", 10.6)
    d.text(746, 396, "避免在正常深回调里被提前扫下车", size=10.5, kind="soft", anchor="middle")

    d.save("07-03-two-step-trailing.svg")


def draw_08_01() -> None:
    d = Diagram("d0801", "90 天三阶段跃迁路径：从“客观铁轨筑基”平滑走向“主观融合”", "第三卷 · 图 8-1", height=440)

    # 3 ascending stair cards showing clear evolution
    stages = [
        (
            28, 178, 282, 234, "第一阶段 · 第 1–30 天", "立铁轨：纯客观筑基", "accent",
            [
                "• 策略冻结：锁死唯一周期与主动作",
                "• 固定盈亏比出场 + 每日上限 3 单",
                "• 暂时封存临盘主观裁量权",
                "• 每日 10 分钟裸图“价格发现”",
                "✔ 过关：30 笔合规率 ≥ 90%",
            ],
        ),
        (
            339, 128, 282, 284, "第二阶段 · 第 31–60 天", "养盘感：影子主观打分", "gold",
            [
                "• 实盘仍严格按客观铁轨进出",
                "• 每笔下单前强制打 0–6 分主观分",
                "• 记录一句当下抵达力道/诱饵观察",
                "• 完成 150 笔“何时绝不做”回测",
                "• 统计 5–6 分 vs 0–2 分胜率落差",
                "✔ 过关：个人数据亲证标尺有效",
            ],
        ),
        (
            650, 76, 282, 336, "第三阶段 · 第 61–90 天", "融一体：框架 × 主观放权", "bull",
            [
                "• 客观铁轨与红线继续 100% 锁死",
                "• 主观正式获得“C 级局否决权”",
                "• 主动过滤弱势浅区与首次假毛刺",
                "• B 级局强制等二次确认或降目标",
                "• A+ 一眼清晰局搭配分批或动态追踪",
                "• 每周双标尺校准持续堵漏",
                "✔ 境界：有轨可循，游刃有余",
            ],
        ),
    ]

    for x, y, w, h, badge, title, kind, lines in stages:
        d.panel(x, y, w, h, "", kind)
        d.pill(x + w / 2, y + 24, badge, kind, 11)
        d.text(x + w / 2, y + 54, title, size=13.5, kind="ink", weight=700, anchor="middle")
        d.line(x + 16, y + 66, x + w - 16, y + 66, kind="border", width=1)
        for idx, line in enumerate(lines):
            ly = y + 90 + idx * 30
            lk = kind if line.startswith("✔") else "soft"
            lw = 700 if line.startswith("✔") else 500
            d.text(x + 16, ly, line, size=11, kind=lk, weight=lw)

    # Ascending progression arrows connecting stages
    d.polyline([(312, 236), (336, 210)], kind="gold", width=2.4, arrow="gold")
    d.polyline([(623, 186), (647, 160)], kind="bull", width=2.4, arrow="bull")

    # Top motivational line
    d.text(170, 104, "先打分、后放权：", size=13, kind="ink", weight=700, anchor="middle")
    d.text(170, 126, "让自己的真实统计结果", size=11.5, kind="soft", anchor="middle")
    d.text(170, 146, "给主观判断签发上岗证", size=11.5, kind="accent", weight=700, anchor="middle")

    d.save("08-01-90day-mastery-roadmap.svg")


def draw_08_02() -> None:
    d = Diagram("d0802", "职业执行闭环：好亏损 vs 坏盈利矩阵与三时段角色隔离", "第三卷 · 图 8-2", height=440)

    # Left: 2x2 Good Loss vs Bad Win Matrix
    d.panel(24, 66, 466, 354, "① 重塑评价标准：只以“执行合规”论输赢", "neutral")

    # Axis headers
    d.text(204, 114, "资金盈利", size=11.5, kind="bull", weight=700, anchor="middle")
    d.text(388, 114, "资金亏损", size=11.5, kind="bear", weight=700, anchor="middle")
    d.text(68, 184, "100%", size=11, kind="accent", weight=700, anchor="middle")
    d.text(68, 202, "守规", size=11, kind="accent", weight=700, anchor="middle")
    d.text(68, 314, "违纪", size=11, kind="bear", weight=700, anchor="middle")
    d.text(68, 332, "冲动", size=11, kind="bear", weight=700, anchor="middle")

    # 4 Cells
    d.box(114, 128, 176, 126, "bull", rx=8)
    d.text(202, 154, "✔ 好盈利", size=13, kind="bull", weight=700, anchor="middle")
    d.text(202, 180, "系统正常红利", size=11, kind="ink", weight=600, anchor="middle")
    d.text(202, 204, "平静接受，绝不膨胀", size=10.3, kind="soft", anchor="middle")
    d.text(202, 224, "保持原 1R 仓位继续", size=10.3, kind="soft", anchor="middle")

    d.box(300, 128, 176, 126, "accent", rx=8)
    d.text(388, 154, "✔ 好亏损（算胜利）", size=12.5, kind="accent", weight=700, anchor="middle")
    d.text(388, 180, "开赌场的正常概率成本", size=11, kind="ink", weight=600, anchor="middle")
    d.text(388, 204, "执行已满分，平静翻篇", size=10.3, kind="soft", anchor="middle")
    d.text(388, 224, "触发 30 分钟离屏冷却", size=10.3, kind="soft", anchor="middle")

    d.box(114, 266, 176, 134, "bear", rx=8, stroke_w=1.8)
    d.text(202, 292, "☠ 坏盈利（剧毒！）", size=12.5, kind="bear", weight=700, anchor="middle")
    d.text(202, 318, "最隐蔽的爆仓种子", size=11, kind="bear", weight=700, anchor="middle")
    d.text(202, 342, "奖励了坏习惯，标红警报", size=10.3, kind="soft", anchor="middle")
    d.text(202, 362, "视同重大违规严肃复盘", size=10.3, kind="soft", anchor="middle")

    d.box(300, 266, 176, 134, "gold", rx=8)
    d.text(388, 292, "⚠ 坏亏损（清醒警钟）", size=12.5, kind="gold", weight=700, anchor="middle")
    d.text(388, 318, "情绪接管大脑的学费", size=11, kind="ink", weight=600, anchor="middle")
    d.text(388, 342, "记入情绪恶魔日志", size=10.3, kind="soft", anchor="middle")
    d.text(388, 362, "定位诱因，绝不甩锅行情", size=10.3, kind="soft", anchor="middle")

    # Right: Daily Role Separation Loop
    d.panel(510, 66, 426, 354, "② 每日角色物理隔离闭环（防盘中脑热）", "neutral")

    steps = [
        (534, 114, 378, 76, "盘前 10 分钟 · 分析师模式（绝对冷静）", "accent",
         "定防线与四象限 · 留 1–2 面新鲜墙 · 写双向如果—那么剧本",
         "截带时间戳盘前图留档 → 设价位警报 → 关图等待"),
        (534, 214, 378, 76, "主力交易窗 · 执行官模式（只看证据）", "gold",
         "严禁临盘改地图！过四条客观底线 + 五条否决 + 六维打分",
         "下单即启 15m 防微操定时 · 单损冷 30m · 达 3 单即关机"),
        (534, 314, 378, 76, "盘后 3 分钟 · 科学家复盘（诚实归因）", "bull",
         "将盘前截图与收盘实盘并排对照，彻底杜绝事后诸葛亮",
         "标注好亏/坏赚 + 记录六维打分准确度 · 周末算理论 vs 实盘 R"),
    ]
    for x, y, w, h, title, kind, l1, l2 in steps:
        d.box(x, y, w, h, kind, rx=8, stroke_w=1.3)
        d.text(x + 14, y + 23, title, size=12, kind=kind, weight=700)
        d.text(x + 14, y + 45, l1, size=10.5, kind="ink", weight=500)
        d.text(x + 14, y + 64, l2, size=10.3, kind="soft")

    d.line(723, 190, 723, 210, kind="accent", width=2, arrow="accent")
    d.line(723, 290, 723, 310, kind="gold", width=2, arrow="gold")

    d.save("08-02-good-loss-bad-win-loop.svg")


def draw_09_01() -> None:
    d = Diagram("d0901", "一页式盘中全流程决策树：客观红线守底线 × 六维主观定成色", "附录 · 图 9-1", height=460)

    # Top row: Step 1 -> Step 2 -> Step 3
    d.box(24, 70, 206, 86, "accent", rx=8, stroke_w=1.4)
    d.text(127, 94, "① 警报触发入墙", size=12.5, kind="accent", weight=700, anchor="middle")
    d.text(127, 116, "价格抵达盘前锁定的", size=10.6, kind="soft", anchor="middle")
    d.text(127, 136, "新鲜发力区 / 起源区 / 边界", size=10.6, kind="ink", weight=600, anchor="middle")

    d.line(230, 113, 260, 113, kind="accent", width=2, arrow="accent")

    d.box(264, 70, 214, 86, "bear", rx=8, stroke_w=1.4)
    d.text(371, 94, "② 扫五条一票否决", size=12.5, kind="bear", weight=700, anchor="middle")
    d.text(371, 116, "50% 中轴 / 双逆势 / 超 3 浪", size=10.5, kind="soft", anchor="middle")
    d.text(371, 136, "洗盘框 / 废墙 / 冷却熔断", size=10.5, kind="soft", anchor="middle")

    d.line(478, 113, 514, 113, kind="bull", width=2, arrow="bull")
    d.text(496, 103, "全无", size=10, kind="bull", weight=700, anchor="middle")

    # Veto drop down to STOP box
    d.line(371, 156, 371, 198, kind="bear", width=2, arrow="bear")
    d.text(388, 182, "命中任一", size=10, kind="bear", weight=700)
    d.pill(371, 214, "✘ 立即空仓离屏（保护本金与情绪）", "bear", 11)

    d.box(518, 70, 208, 86, "accent", rx=8, stroke_w=1.4)
    d.text(622, 94, "③ 验四条客观底线", size=12.5, kind="accent", weight=700, anchor="middle")
    d.text(622, 116, "方向象限 + 新鲜折溢价墙", size=10.5, kind="soft", anchor="middle")
    d.text(622, 136, "+ 流动性清扫 + 1R 空间够", size=10.5, kind="soft", anchor="middle")

    d.line(726, 113, 756, 113, kind="gold", width=2, arrow="gold")
    d.text(741, 103, "全过", size=10, kind="bull", weight=700, anchor="middle")

    d.box(760, 70, 176, 86, "gold", rx=8, stroke_w=1.5)
    d.text(848, 94, "④ 六维主观打分", size=12.5, kind="gold", weight=700, anchor="middle")
    d.text(848, 116, "力道 · 燃料 · 浅深", size=10.6, kind="ink", weight=600, anchor="middle")
    d.text(848, 136, "底牌 · 叙事 · 清晰度", size=10.6, kind="ink", weight=600, anchor="middle")

    # Arrow from Step 4 down into 3 Rating Tiers
    d.polyline([(848, 156), (848, 250), (170, 250), (170, 272)], kind="bull", width=2, arrow="bull")
    d.polyline([(848, 250), (480, 250), (480, 272)], kind="gold", width=2, arrow="gold")
    d.polyline([(848, 250), (790, 250), (790, 272)], kind="bear", width=2, arrow="bear")

    # 3 Outcome Cards
    d.panel(24, 276, 292, 162, "5–6 分 · A+ 一眼清晰优选局", "bull")
    d.text(40, 318, "• 按标准 1R 果断执行锁定主动作", size=11, kind="ink", weight=600)
    d.text(40, 342, "• 硬止损锁在逻辑失效位外侧", size=11, kind="soft")
    d.text(40, 366, "• 下单即开 15 分钟离屏防微操定时", size=11, kind="soft")
    d.text(40, 392, "• 破压制前极值前严禁秒推保本", size=11, kind="bull", weight=700)
    d.text(40, 418, "→ 完整执行预设固定 R / 分批 / 追踪", size=10.8, kind="bull", weight=700)

    d.panel(334, 276, 292, 162, "3–4 分 · B 级有瑕疵谨慎局", "gold")
    d.text(350, 318, "• 严禁直接限价挂单赌反应", size=11, kind="ink", weight=600)
    d.text(350, 342, "• 强制等小周期扎实右侧二次确认", size=11, kind="soft")
    d.text(350, 366, "• 目标务实落袋至 1:1 / 50% 中轴", size=11, kind="soft")
    d.text(350, 392, "• 若筑基第 1 阶段，也可直接放弃", size=11, kind="gold", weight=700)
    d.text(350, 418, "→ 宁缺毋滥，绝不硬撑全垒打", size=10.8, kind="gold", weight=700)

    d.panel(644, 276, 292, 162, "0–2 分 · C 级模糊低质局", "bear")
    d.text(660, 318, "• 虽擦边客观规则，但势能/燃料差", size=11, kind="ink", weight=600)
    d.text(660, 342, "• 主动标注“C 级过滤”并保持空仓", size=11, kind="soft")
    d.text(660, 366, "• 绝不切小周期硬挤入场借口", size=11, kind="soft")
    d.text(660, 392, "• 主动放弃平庸局 = 顶级复利优势", size=11, kind="bear", weight=700)
    d.text(660, 418, "→ 保留满格专注力等真正 A+ 局", size=10.8, kind="bear", weight=700)

    d.save("09-01-live-decision-tree.svg")


def main() -> None:
    fns = [
        draw_04_01, draw_04_02, draw_04_03,
        draw_05_01, draw_05_02, draw_05_03, draw_05_04,
        draw_06_01, draw_06_02, draw_06_03,
        draw_07_01, draw_07_02, draw_07_03,
        draw_08_01, draw_08_02,
        draw_09_01,
    ]
    for fn in fns:
        fn()
    print(f"Generated {len(fns)} Part II diagrams.")


if __name__ == "__main__":
    main()
