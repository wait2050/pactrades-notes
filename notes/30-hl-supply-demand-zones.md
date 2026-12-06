---
num: "30"
slug: "30-hl-supply-demand-zones"
group: "HigherLowsTrader 配套基础课"
title: "供需区域基础入门：订单簿逻辑、有效高低点与核心区定位"
en_title: "Introduction to Supply and Demand Zones"
channel: "HigherLowsTrader"
video_id: "sW7vg9IRuKw"
duration: "12:04"
summary: "HigherLowsTrader 基础系列第一讲：从盘口深度（DOM）的撮合拍卖机制出发，定义有效高点与有效低点（Valid High / Low），并聚焦能打破结构的负责任供需区（SND）与行情起点（Move Origin），阐明机构遗留订单如何驱动回踩反应。"
---

## 一、本课导读

本集是 HigherLowsTrader（Paul）《日内交易基础（Foundations for Day Trading）》系列的第一讲，专门解答新手最常忽略的底层问题：**价格究竟为什么会涨跌，以及如何在满屏 K 线中精准划定真正有价值的供需区域（Supply and Demand Zones）**。全片从比特币订单簿（DOM）的买卖挂单撮合讲起，将微观流动性吸收映射到 1 分钟纳斯达克（NQ）K 线图上，给出一套极其机械的“有效高点/有效低点”画区标准，并教你过滤掉满屏噪音、只锁定能引发结构突破或大级别趋势启动的**关键供需区**与**行情起点（Move Origin）**。

## 二、核心逻辑精讲

### 1. 价格运行的本质：订单簿（DOM）与拍卖撮合机制

许多交易者盯着 K 线交易多年，却并不真正理解是什么推动了价格上下波动（[00:22](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=22s)）。作者借助**盘口深度（Depth of Market，简称 DOM）**订单簿做了最直观的演示：盘口两侧分别是买方出价（Bid）与卖方要价（Ask），背后站着持有库存的做市商、大型机构与大额买卖盘（[00:42](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=42s)–[01:24](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=84s)）。

- **买单吃穿卖盘的推升过程**：以比特币盘口为例，假设在 18,727 至 18,745 美元区间内共挂有 **145.06 枚**比特币卖单；当一名大买方突然进场想要买入 **200 枚**比特币时，他会瞬间吃光这 145.06 枚流动性，而剩余未成交的 54.94 枚买单将迫使价格继续向上搜寻更高价位的卖盘库存，直至全部成交（[01:02](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=62s)–[02:04](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=124s)）。
- **市场如同拍卖行**：价格本质上是持续寻找对手方流动性的拍卖机制——买盘耗尽当前卖盘就向上推高，卖盘耗尽当前买盘就向下砸穿，直到找到足够承接的对手盘为止（[02:04](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=124s)）。

![图 1：盘口深度（DOM）买卖挂单与大额订单吃穿流动性推升价格的机制示意|01:15](../assets/frames/sW7vg9IRuKw/f1.jpg)

### 2. 从 K 线读懂多空博弈：有效高点与有效低点的机械定义

在 1 分钟纳斯达克（NQ）K 线图上，每一段急跌都代表卖方压倒并吞噬了所有买盘；随后卖方库存耗尽、买方入场接管并推高价格（[02:46](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=166s)–[03:27](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=207s)）。为了客观界定买卖双方真正发生过激烈交锋并分出胜负的供需区间，作者引入了全系列最核心的机械标尺（[03:47](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=227s)–[04:29](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=269s)）：

- **有效高点（Valid High）**：一段上涨波段中，出现**最后一根阳线（Bullish Candle）的实体收盘价**后，紧接着被一根阴线以**实体收盘跌破**该阳线收盘位。这是空头开始压过并接管多头的第一个客观信号（[04:09](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=249s)–[04:29](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=269s)）。
- **有效低点（Valid Low）**：与有效高点完全镜像——一段下跌波段中，**最后一根阴线（Bearish Candle）的实体收盘价**被随后的阳线以**实体收盘突破**，表明买方重新压制了空头动能（[04:09](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=249s)）。
- **供需区的成型条件**：当图上同时出现一组**有效高点与有效低点**（代表买卖双方在此充分博弈），并且最终有一方以强劲动能胜出离开该区间，这一带便构成一个标准的**供需区域（Supply and Demand Zone）**（[04:50](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=290s)–[05:31](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=331s)）。

![图 2：1 分钟 NQ 图表中有效高点（Valid High）与有效低点（Valid Low）的实体收盘判定|04:18](../assets/frames/sW7vg9IRuKw/f2.jpg)

### 3. 去伪存真：如何筛选“负责任的供需区”与行情起点

图表上几乎处处都有买卖博弈形成的供需区，但如果把所有小区域全部画出来，只会让盘面变成一团乱麻（[05:51](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=351s)–[06:32](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=392s)）。实战中只应标注具备**明确结构功绩（Responsible）**的关键兴趣点（POI）（[06:32](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=392s)–[07:33](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=453s)）：

1. **负责打破前高/前低或引发结构突破（Break of Structure）的供需区**：该区域出发的动能足够强劲，不仅消化了当下对手盘，还一举击穿了左侧前期的卖盘/买盘防线，证明背后存在压倒性的主力资金介入（[06:52](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=412s)–[07:33](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=453s)）。
2. **启动大级别单边推动浪的行情起点（Move Origin）**：位于整段大波段最源头、开启整波趋势拉升或砸盘的初始区域，通常蕴含最核心的机构成本区（[07:12](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=432s)、[10:19](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=619s)）。

![图 3：筛选引发前高突破、结构转换与大波段启动的核心供需区（Responsible SND / Move Origin）|07:20](../assets/frames/sW7vg9IRuKw/f3.jpg)

### 4. 机构遗留订单与回踩反应：分形普适规律

为什么价格离开一个“负责任的供需区”后，再次回踩该区域时往往会立刻出现强烈反应？核心原因在于**机构大资金的成交限制**（[07:53](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=473s)–[09:19](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=559s)）：

- **大单无法在单点全部成交**：散户买几股或几手合约可以瞬间成交，但大型机构一次要建仓数百万美元或数十万股，在低点根本没有足够对手盘；他们在把价格一路买上去的过程中，会在最初发动进攻的价格带留下大量**未成交的遗留限价单（Leftover Orders）**（[07:53](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=473s)–[08:37](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=517s)）。
- **回踩的双重买盘支撑**：当价格回调触及这一区域时，一方面会触发残留的机构买单成交，另一方面原主力也会再次进场**捍卫自己的持仓成本区（Defend Their Position）**，从而推升价格延续趋势（[08:58](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=538s)–[09:41](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=581s)）。
- **逐级消耗与行情起点兜底**：高位的突破供需区在反复测试后买盘可能逐步耗尽，此时价格往往会进一步深探至最底层的**行情起点（Move Origin）**，触发最后一批强力遗留订单并重新推动趋势创出新高（[10:01](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=601s)–[10:39](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=639s)）。这一原理完全具有**跨周期分形特征**，在秒图、1 分钟、15 分钟乃至 1 小时图表上反复重演（[11:20](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=680s)–[11:40](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=700s)）。

![图 4：价格回踩负责任供需区与底层行情起点后触发遗留买单强烈反应的实盘走势|09:35](../assets/frames/sW7vg9IRuKw/f4.jpg)

## 三、关键规则对照

| 核心环节 | 机械判定标准 | 执行动作与风控细节 |
| :--- | :--- | :--- |
| 有效高点（Valid High） | 最后一根阳线收盘后，出现一根阴线以**实体收盘跌破**该阳线收盘位 | 确认空头局部接管，仅看实体收盘而不以单根影线作数 |
| 有效低点（Valid Low） | 最后一根阴线收盘后，出现一根阳线以**实体收盘突破**该阴线收盘位 | 确认多头局部接管，作为划定需求区与摆动低点的基础条件 |
| 有效供需区筛选 | 区域必须同时具备有效高/低点，且离开该区间的动能**负责打破前高/前低或结构** | 忽略未造成任何结构破坏的弱小区间，重点标注负责任区（Responsible SND） |
| 行情起点（Move Origin） | 启动整段大级别推动浪最底端/最顶端的原始供需区 | 当高位中间供需区买盘耗尽被跌穿时，重点观察行情起点处的深回调兜底反应 |
| 遗留订单与防卫预期 | 离开速度越快、打破对手防线越彻底，区内存留未成交订单的概率越高 | 将核心区标记为兴趣点（POI），等待回踩反应，切忌在逆主趋势的弱区盲目死扛 |

## 四、原片强调的常见误区

- **把图表上每一个微小盘整都画成供需区**：图上随处都有小规模买卖博弈，盲目全画会导致图表杂乱且信号冲突；只有真正负责打破结构或启动大波段的区域才具备机构遗留订单价值（[05:51](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=351s)–[06:52](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=412s)）。
- **忽视实体收盘规则，凭感觉乱标高低点**：如果下跌过程中阳线从未实体收盘站上阴线，或上涨过程中阴线从未实体收盘跌破阳线，就不构成有效高/低点，强行画区容易踩中无效点位（[03:47](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=227s)–[04:29](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=269s)）。
- **误以为任何供需区触碰都必然创出新高/新低**：前期多头买盘可能在高位逐步衰竭，仅产生短线反应后便被击穿；同样在强劲多头环境中，空头行情起点往往只能制造短暂回调，最终会被更强的多头吞没（[10:01](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=601s)、[10:39](https://www.youtube.com/watch?v=sW7vg9IRuKw&t=639s)）。

## 五、实操复盘清单

- [ ] 打开 NQ 或常用交易品种的 1 分钟与 15 分钟图表，严格按照“实体收盘覆盖”规则，手动标出 20 组**有效高点（Valid High）**与**有效低点（Valid Low）**。
- [ ] 在一段完整的单边趋势行情中，先圈出所有可见供需区，再运用“是否负责打破结构/前极值”与“是否为行情起点（Move Origin）”两条标准剔除弱区，仅保留最核心的 2–3 个兴趣点。
- [ ] 回测观察价格回踩核心供需区时的即时反应：区分“首测立刻创新高”与“高位区耗尽后深探行情起点再启动”两种走势节奏。
- [ ] 在 15 分钟、1 分钟与秒级图表上各找 3 组供需区回踩案例，验证机构遗留订单逻辑在不同时间框架下的分形一致性。
