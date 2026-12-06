---
num: "44"
slug: "44-photon-master-liquidity-concepts"
group: "Photon Trading 配套基础课"
title: "流动性机械战法全解析：诱导、扫荡区、三类入场模型与高低阻力循环"
en_title: "Master Liquidity Concepts (Mechanical Strategy)"
channel: "Photon Trading"
video_id: "YUUefUXeZwI"
duration: "25:27"
summary: "Photon 频道 150 万观看王牌流动性专讲：剥离事后画线的玄学噪音，从机构低滑点建仓刚需切入，系统构建“过去看扫荡区（Sweep Zones）+ 未来看 POI 前诱导（左/右诱导与无诱导陷阱）+ 三类机械入场模型 + 高低阻力流动性（HRL/LRL）”完整闭环。"
---

## 一、本课导读

流动性（Liquidity）是当下 SMC 领域最容易被过度神秘化、也最容易沦为“事后诸葛亮”的概念——无数视频在行情走完后满屏画满趋势线与美元符号，看似无所不能，实盘却根本无法复制。本课作为 Photon 体系“**市场结构定方向 + 供需区定位置 + 流动性定精准时机**”三大支柱的收官拼图，彻底剔除了主观画线噪音。Matt Donlevey 将流动性归结为“往后看扫荡区（验证机构曾介入）+ 往前看诱导池（预判机构将在哪里进场）”两条机械主线，详细拆解了 **POI 前左/右诱导校验法则、三大机械入场模型、高低阻力流动性（HRL/LRL）对回调深度的预判**，最终串联出可落地的全套流动性循环。

## 二、核心逻辑精讲

### 1. 策略铁三角与流动性的底层经济本质

开篇 Matt 先把流动性放回 Photon 整体架构的正确坐标，避免孤立迷信单一工具（[01:22](https://www.youtube.com/watch?v=YUUefUXeZwI&t=82s)–[02:23](https://www.youtube.com/watch?v=YUUefUXeZwI&t=143s)）：

- **三位一体分工**：**市场结构**负责给方向偏见（高周期判顺势波还是回调波，中周期定日内方向）；**供需区（POI）**负责给高概率交易位置；**流动性**负责精炼区域并敲定最终扣扳机时机。
- **为什么大机构痴迷于对手盘流动性？** 流动性本质上是每个价位上挂着的买卖单深度。假设大资金要在薄弱盘口市价买入 70 万美元，但当前卖一仅有 50 万美元卖单，剩余仓位就会一路向上吃光高价卖档，造成剧烈的**滑点（Slippage）**。因此，**大型机构为了以极低滑点建仓和平仓，必须寻找海量反向挂单集中停泊的“流动性池”作为对手盘**（[03:21](https://www.youtube.com/watch?v=YUUefUXeZwI&t=201s)–[04:43](https://www.youtube.com/watch?v=YUUefUXeZwI&t=283s)）。

### 2. 机械识别流动性池与诱导（Inducement）生成机制

行情图表上趋势线、等高低点（EQH/EQL）、亚盘高低点、前日高低点随处可见，但如果缺乏机械边界，就会陷入“满图都是流动性、等于没有规则”的混乱。Matt 建议初学者直接把焦点锁定在**强高点与强低点**上（[05:03](https://www.youtube.com/watch?v=YUUefUXeZwI&t=303s)–[06:02](https://www.youtube.com/watch?v=YUUefUXeZwI&t=362s)）：

- **买方流动性（Buy-Side Liquidity，BSL）**：停泊在显著结构高点上方（空头止损买入单 + 突破派追多买单）。
- **卖方流动性（Sell-Side Liquidity，SSL）**：停泊在显著结构低点下方（多头止损卖出单 + 突破派追空卖单）。
- **什么是诱导（Inducement）？** 诱导是指市场通过经典图形（例如双底支撑、看似破位的新高/新低）**引诱散户提前进场并把止损整齐堆在结构极值外侧**的过程（[06:24](https://www.youtube.com/watch?v=YUUefUXeZwI&t=384s)–[07:42](https://www.youtube.com/watch?v=YUUefUXeZwI&t=462s)）。当一个高概率供给区前方刚好堆出结构高点（买方流动性）时，机构就有了现成的对手盘卖给买方、低滑点砸盘做空（[07:42](https://www.youtube.com/watch?v=YUUefUXeZwI&t=462s)–[08:02](https://www.youtube.com/watch?v=YUUefUXeZwI&t=482s)）。

![图 1：围绕强高低点机械标定买方流动性（BSL）与卖方流动性（SSL）池|06:00](../assets/frames/YUUefUXeZwI/f1.jpg)

### 3. 流动性的两大机械用法：往后看“扫荡区” + 往前看“POI 诱导”

Matt 将所有复杂的流动性分析精简为时间轴上的一后一前两大核心动作（[08:23](https://www.youtube.com/watch?v=YUUefUXeZwI&t=503s)–[15:43](https://www.youtube.com/watch?v=YUUefUXeZwI&t=943s)）：

#### 用法一（看过去）：流动性扫荡区（Sweep Zones）
如果某个供需区在诞生那一刻，**顺手向下刺破扫荡了前低止损（或向上扫荡了前高止损）**，就构成了高含金量的**扫荡区**——它强烈证明机构正是借着那波止损单完成了大额建仓。在多头趋势实盘中，绝大多数能够推动下一段主升浪的强低点，全都是通过扫荡左侧低点或等低点流动性催生出来的（[08:43](https://www.youtube.com/watch?v=YUUefUXeZwI&t=523s)–[11:06](https://www.youtube.com/watch?v=YUUefUXeZwI&t=666s)）。

![图 2：多头强低点反复通过扫荡左侧卖方流动性催生主升波段的扫荡区实盘|09:15](../assets/frames/YUUefUXeZwI/f2.jpg)

#### 用法二（看未来）：POI 前方诱导校验（避开流动性陷阱）
决定一个未来待回踩的 POI 究竟是“真支撑/真阻力”还是“被一穿到底的陷阱”，只需机械检查该 POI 前方是否存在可用诱导流动性（[11:27](https://www.youtube.com/watch?v=YUUefUXeZwI&t=687s)–[13:24](https://www.youtube.com/watch?v=YUUefUXeZwI&t=804s)）：

- **左侧腿内诱导（Liquidity to the Left）**：在推动波本身留有清晰的结构低点或高点停在 POI 前方。
- **右侧回调现造诱导（Built to the Right）**：即便左侧是一根直线暴涨/暴跌腿（毫无回调结构），只要价格在回踩接近 POI 的过程中，在右侧先走出等高/等低点或破小结构的高低点，同样能现造出充足诱导。
- **致命无诱导陷阱（Trap Rule）**：**如果左侧腿内既没有任何可用流动性，右侧回踩途中也没有构建出任何诱导结构，那么市场上唯一可用的流动性就只剩下这个 POI 自身的止损单！** 此时该 POI 本身就会沦为诱导诱饵被机构直接打穿，用来给它后方的极值区（Extreme POI）提供建仓燃料（[11:47](https://www.youtube.com/watch?v=YUUefUXeZwI&t=707s)–[12:28](https://www.youtube.com/watch?v=YUUefUXeZwI&t=748s)、[13:44](https://www.youtube.com/watch?v=YUUefUXeZwI&t=824s)–[15:24](https://www.youtube.com/watch?v=YUUefUXeZwI&t=924s)）。

![图 3：POI 前方左侧/右侧诱导校验规则与“无诱导即陷阱”实战对照|12:35](../assets/frames/YUUefUXeZwI/f3.jpg)

### 4. 三类机械流动性入场模型（Entry Models 1 / 2 / 3）

价格抵达中周期 POI 并完成强诱导清算（Strong Liquidation）后，切入低周期（如 M5/M1）共有三种主流机械入场方式，各有利弊，交易者须选定唯一契合自己心态的模式长期测试（[15:48](https://www.youtube.com/watch?v=YUUefUXeZwI&t=948s)–[18:03](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1083s)）：

1. **入场模型 1 — 扫荡后直接限价挂单（Limit Order）**：确认前方存在强结构低点诱导后，将 POI 精炼后直接在其后方挂限价单，待价格扫掉诱导精准点入。优点是不易踏空、盈亏比极佳；缺点是没有右侧结构转向确认，风险相对偏高（[16:05](https://www.youtube.com/watch?v=YUUefUXeZwI&t=965s)–[16:27](https://www.youtube.com/watch?v=YUUefUXeZwI&t=987s)）。
2. **入场模型 2 — 追踪 K 线触发单（Trailing Candles）**：不提前盲挂限价单，而是等强清算发生、价格开始顺势拐头时，逐根追踪 K 线高点（做多）或低点（做空）挂止损突破单进场。要求预先机械规定“清算点必须离 POI 多近”及失效条件（[16:48](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1008s)–[17:06](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1026s)）。
3. **入场模型 3 — 低周期结构转向后回踩（LTF Shift + Pullback）**：耐心等待价格扫完流动性并**明确完成低周期结构向上/向下翻转**后，在二次回踩极值需求区、斐波那契 61.8% 或失衡缺口（FVG）时切入。确认度最高，但代价是行情直接暴拉时踏空率最高（[17:26](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1046s)–[17:44](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1064s)）。

![图 4：强流动性清算后的三大机械入场模型（限价挂单、K线追踪与结构转向回踩）|17:30](../assets/frames/YUUefUXeZwI/f4.jpg)

### 5. 高低阻力流动性（HRL vs LRL）与完整流动性循环

视频后段引入了极具实战价值的**高低阻力流动性（High & Low Resistance Liquidity）**来预判回调深度（[18:05](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1085s)–[20:50](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1250s)）：

- **低阻力流动性（浅回调信号）**：空头急跌后如果底部**没有任何强流动性扫荡**，且反弹走得极其拖沓、一路留下层层密集的修正低点，说明机构根本没借到卖方止损来驱动深反弹——价格大概率只是**浅回调**，即使在偏折价的供给区遇到强清算，也完全可以大胆做空，轻松横扫下方这一串毫无抵抗力的低阻力流动性（[18:05](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1085s)–[18:47](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1127s)、[19:28](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1168s)）。
- **强扫荡催化深回调（警惕浅区陷阱）**：反之，如果底部**强力扫荡了重要摆动低点并叠加破前高结构低点清算**，表明大机构已经吃足卖方流动性准备推动**深度回调**；此时千万别在下方浅层供给区死扛做空，而应预期浅区成为陷阱、价格将一路拉回上方溢价区高价值供给区（[19:07](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1147s)–[19:28](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1168s)、[20:10](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1210s)–[20:50](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1250s)）。
- **全周期流动性循环**：在结尾综合示意图中，Matt 串联了全套博弈链条——无诱导中段供给区先引诱早盘空头入场并制造等高点 -> 扫掉该批买方流动性冲入极值供给区完成机构做空建仓 -> 随后向下击穿并收割下方不知高周期方向的抄底双底多头止损（[21:10](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1270s)–[23:46](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1426s)）。

![图 5：高低阻力流动性与完整机构扫荡—诱导—极值反杀流动性循环总图|22:25](../assets/frames/YUUefUXeZwI/f5.jpg)

## 三、关键规则对照

| 核心模块 | 机械识别特征 | 背后机构逻辑 | 实战执行决策 |
| :--- | :--- | :--- | :--- |
| 扫荡区（Sweep Zone） | 供需区创建时顺手刺破前低或前高极值 | 机构借助对手盘止损低滑点吃进大单 | 作为高优先级加分项，优选带有扫荡基因的 POI |
| 有效诱导 POI | POI 前方**左侧腿内**或**右侧回踩**存在清晰结构极值/等高低点 | 机构入场前具备现成的反向流动性燃料 | 满足流动性入场前置条件，等待扫荡诱导后执行模型 |
| 无诱导陷阱 POI | 直线推动腿（左侧无结构）+ 右侧无有效诱导 | 唯一可用流动性就在该 POI 自身止损后方 | **主动回避或预期被击穿**，耐心在后方极值 POI 等待 |
| 浅回调（低阻力 LRL） | 底部无强扫荡、反弹缓慢拖沓留下密集未扫低点 | 缺乏推动深度回调的机构买单燃料 | 可适当放宽估值限制，在浅层优质供给区顺势击穿下方低点 |
| 深回调（底部强扫荡） | 底部强力扫荡重要摆动低点后结构翻多 | 大资金已借卖方止损完成多单建仓 | 警惕低位供给区成为陷阱，仅做短反抽或等待价格回溢价区 |

## 四、原片强调的常见误区

- **把流动性当成“事后解释一切的万能贴纸”满屏乱画**：缺乏机械边界（何时看左、何时看右、离 POI 多近有效、何时失效），盘中随意用流动性给自己每一笔冲动交易找借口（[00:00](https://www.youtube.com/watch?v=YUUefUXeZwI&t=0s)–[00:39](https://www.youtube.com/watch?v=YUUefUXeZwI&t=39s)、[13:07](https://www.youtube.com/watch?v=YUUefUXeZwI&t=787s)–[13:24](https://www.youtube.com/watch?v=YUUefUXeZwI&t=804s)）。
- **去交易“左无结构、右无诱导”的直线腿中段 POI**：看到一根极其凌厉的大阳线或大阴线留下的孤立区域就迫不及待挂单，全然不知自己正站在唯一的止损流动性靶心上（[11:47](https://www.youtube.com/watch?v=YUUefUXeZwI&t=707s)–[12:28](https://www.youtube.com/watch?v=YUUefUXeZwI&t=748s)、[15:03](https://www.youtube.com/watch?v=YUUefUXeZwI&t=903s)）。
- **忽视市场结构与供需位置，孤立交易流动性扫荡**：仅仅看到某个小高点或双底被扫就盲目反向重仓，忘记了流动性必须服务于高/中周期结构方向与高价值 POI（[08:02](https://www.youtube.com/watch?v=YUUefUXeZwI&t=482s)、[15:43](https://www.youtube.com/watch?v=YUUefUXeZwI&t=943s)）。
- **不区分三种入场模型的心理适配度，来回反复摇摆**：用模型 3 踏空一次就气急败坏换成模型 1 盲挂吃损，吃损一次又改回模型 3，始终没有在单一模型上积累足够样本（[17:44](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1064s)–[18:03](https://www.youtube.com/watch?v=YUUefUXeZwI&t=1083s)）。

## 五、实操复盘清单

- [ ] 复盘你最近 20 笔在供需区被打止损的交易，逐一检查入场前该 POI 的左侧腿内和右侧回踩中是否存在明确诱导结构——统计“无诱导陷阱”占了总止损的百分比。
- [ ] 在 EURUSD 或主做品种 M15 图表上，找出 15 个引发大幅主升/主跌的强低点与强高点，核验其中有多少个是在诞生瞬间通过扫荡左侧流动性（Sweep Zone）形成的。
- [ ] 从“模型 1（限价挂单）、模型 2（K 线追踪）、模型 3（低周期结构转向回踩）”中选定唯一最契合自己性格的模式，写明精确失效条件并完成至少 30 笔历史回测。
- [ ] 刻意在图表上寻找 5 组“底部无扫荡的拖沓浅回调（LRL）”与 5 组“底部强扫荡引发的深回调”对比案例，训练根据底部扫荡质量动态评估浅区陷阱的能力。
- [ ] 在每日盘前检查单中加入硬性一栏：“我的目标 POI 前方是否已有清晰反向流动性（BSL/SSL）可供机构借力？若没有，等待扫穿后在后方极值区出手。”
