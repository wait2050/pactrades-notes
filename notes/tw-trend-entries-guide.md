---
num: "2M"
slug: "tw-trend-entries-guide"
group: "个人交易系统"
title: "Thomas Wade 纯趋势 2M 入场执行手册：零幻觉原典提炼 × XAUUSD 1.8R 跨市场适配"
en_title: "Thomas Wade Pure-Trend 2M Entry Execution Guide · Ground-Truth Doctrine & XAUUSD × Maven Adaptation"
channel: "Price Action 个人实战系统 · 模块 5 专册"
video_id: ""
duration: "28 期原片实证 · 含 7 幅矢量图解 & 盲测校准表"
summary: "基于 14 期站内 Thomas Wade 基础核心课（L47–L60）与 14 期纯趋势实战新片（V01–V14）的零幻觉逐字稿提炼，作为个人交易系统 SOP 模块 5（2M 入场扳机）的专属执行手册。全文严格执行三层溯源标定（TW 原片实证 / SOP v1.0 既有锁定 / 跨市场适配·待盲测验证），剔除震荡区间逆势战术，完整涵盖三要素过滤、21 EMA 四态与短趋势线、机械数腿、纯趋势入场结构图谱、信号 K 线与内包线跨课边界、高频陷阱对照、真实盈亏案例与 50 笔盲测校准参数表。"
---

## 一、定位声明、三层溯源标签与纯趋势边界

本手册是 [个人交易系统执行手册（SOP）](trading-system-sop.html) **模块 5（2M 入场扳机）**的专属执行专册，全部价格行为原典均严格提炼自 Thomas Wade 本人的 **28 期一手英文原始逐字稿**（站内 14 期基础核心课 L47–L60 + 14 期纯趋势专项实战视频 V01–V14，新片合计约 3.68 小时）。每一条引用的原片规则均附带逐字稿精确起始行时间戳直链，杜绝任何插值时间戳、跨品种偷换参数与未经实测的臆造数字。

### 1. 三层溯源标定规约（全文刚性执行）

为彻底隔离 Thomas Wade 的期货剥头皮原典、本系统已锁定的 SOP 框架与尚待盲测验证的黄金工程桥接，全文所有章节、核心规则与表格行均显式标明以下三类标签之一：

| 溯源标签 | 严格定义与证据边界 | 使用红线 |
| :--- | :--- | :--- |
| **【TW原片实证】** | Thomas Wade 在 28 期原始逐字稿中亲口教授的原典规则、筛选逻辑、陷阱与案例，逐条锚定原片精确时间戳（t=XXs）。 | 完整保留原片标普 ES 2000-Tick 剥头皮语境、限价单习惯、视觉专属标注与新手/进阶者区分；绝不篡改原意或隐藏跨课分歧。 |
| **【SOP v1.0既有锁定】** | 直接承接 [个人交易系统执行手册（SOP）](trading-system-sop.html) 已锁定的模块 1–4、模块 6 与 Maven 2-Step OMO 硬红线。 | 4H 宏观硬墙、15M 顺势与 Pac 50%/70% 区域生死、70% 主仓 1.7R–1.8R 止盈与 1.7R–1.8R 干净空间、Funded 持仓 ≥ 150 秒、0.5% 固定风险与双向熔断均为不可变约束。 |
| **【跨市场适配·待盲测验证】** | 将 TW 的 ES 2000-Tick 剥头皮体系桥接至 XAUUSD 2M + 1.8R + Maven 150 秒环境时的工程适配原则与待校准变量。 | 绝不归因于 Thomas Wade，绝不编造未经实测的美元、ATR 比例或百分比常数；所有待定数值统一留空至第八章「50 笔盲测校准参数表」，按 TW 第 60 讲校准法由实盘回放样本实测得出。 |

### 2. 纯趋势适用范围与震荡战术显式排除

- **【SOP v1.0既有锁定】排除动因**：SOP 模块 3 规定 15M 区域经 50%–70% 深回踩而未创新极值即判定转入震荡并弃用顺势结构；模块 4 红线一明确禁止在震荡箱体中轴附近开新仓。因此模块 5 仅服务于 **15M 顺势纯趋势及其 2M 拐点反转与中继延续**。
- **【TW原片实证】显式排除的震荡专属内容**：
  - 排除 V09 [01:15](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=75s) 的第三类基础形态——即在中小型盘整/震荡区间边缘反向淡出假突破（fade breakouts）。TW 自己在同一视频 [11:17](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=677s)–[12:06](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=726s) 与 [18:20](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=1100s) 亦明确划定纯趋势边界：一旦震荡区间大到内部形成真正的单边趋势（原片示例为 60.5 点至 100 点下跌），必须停止淡出假突破、坚决顺从大趋势。
  - 排除 [第 55 讲（L55）](55-tw-trading-ranges-step-by-step.html)、[第 48 讲（L48）](48-tw-five-price-action-rules.html) 与 [第 57 讲（L57）](57-tw-spot-traps.html) 中专属于窄幅震荡区间的“低买高卖”及上下沿逆势淡出战术（L57 原片实为一场震荡日实盘录屏，仅提取其通用规则）。
- **【TW原片实证】保留的趋势 vs. 震荡客观判别边界**：
  - **震荡区间的盘面判据**：21 EMA 走平、价格反复上下穿越 21 EMA（[L55 · 10:07](https://www.youtube.com/watch?v=WtUpUCvbB4s&t=607s)、[L57 · 00:00](https://www.youtube.com/watch?v=Mnh7y9aQuZ0&t=0s)），且缺乏连续同色趋势 K 线、阴阳棒数量相近、双侧影线密集（[L49 · 16:28](https://www.youtube.com/watch?v=sat588vKgJw&t=988s)）。摸顶抄底仅在震荡区间内有效，严禁用于趋势（[L56 · 19:44](https://www.youtube.com/watch?v=6MQeh50nW5s&t=1184s)）。
  - **震荡转纯趋势的失衡预警**：健康震荡会在上下沿间完整往返；一旦价格连续两次推进均无法触及对侧关键边界（卡在中轴或留出大缺口），表明对手方失控、震荡即将破裂并倾向朝进入区间前的方向演化，须立即放弃震荡逆势思路、全面转向顺势（[V13 · 03:45](https://www.youtube.com/watch?v=2jA4ACcDviE&t=225s)、[L55 · 17:57](https://www.youtube.com/watch?v=WtUpUCvbB4s&t=1077s)）。

### 3. 核心坦诚声明：ES 剥头皮胜率绝不等同于 XAUUSD 1.8R 胜率

> **关键防误导警示**：【TW原片实证】全部 28 期视频中，Thomas Wade 实战演示的核心品种均为 **标普 500 迷你期货（ES）2000-Tick 图**（仅在 L47/L60 跨品种教学时附带演示黄金期货 GC 500-Tick、原油 CL 500-Tick、纳指 NQ 1500-Tick 及外盘日/周线，全程从未提及 XAUUSD、2M 周期、Pac 区域或 Maven 150 秒规则），其主仓目标是 **8–10 ticks（2–2.5 点，略低于或接近 1:1 盈亏比）** 的快速剥头皮，并常配合限价单压缩止损（[V02 · 10:01](https://www.youtube.com/watch?v=aEYG2Kptufk&t=601s)、[V04 · 13:31](https://www.youtube.com/watch?v=d0aud04jpag&t=811s)、[L58 · 14:10](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=850s)、[L60 · 13:31](https://www.youtube.com/watch?v=JGULPdDOWbw&t=811s)）。

因此，阅读手册中引用 TW 原片口述的任何胜率数字时，必须严格绑定其 **ES ~1:1 剥头皮语境**：

| 来源与原片口述数值 | 溯源属性 | TW 原片真实语境 | 与本系统 XAUUSD 1.8R 的数学边界 |
| :--- | :--- | :--- | :--- |
| 盲做全部顺势 2E 约 **70%**（[V09 · 20:02](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=1202s)、[V09 · 22:55](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=1375s)、[L59 · 29:08](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=1748s)） | 【TW原片实证】 | ES 2000-Tick 快速剥头皮（~1:1），TW 强调 70% 盲做并不够好，真正技能在于读懂背景过滤。 | 【跨市场适配·待盲测验证】绝不可直接推算为 XAUUSD 1.8R 胜率。 |
| 严守 KEP 两段式回调目标 **80%+**（[L53 · 05:49](https://www.youtube.com/watch?v=1Qwvef5z3RQ&t=349s)） | 【TW原片实证】 | ES 2000-Tick 剥头皮纪律目标；同时 [L58 · 00:50](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=50s) 明确警告 90%–95%+ 胜率极罕见，新手切忌不切实际的幻想。 | 【跨市场适配·待盲测验证】目标盈亏比由 ~1:1 拉长至 1.7R–1.8R 时，数学上胜率必然显著下移。 |
| 多重 KEP + 2EL 共振突破回踩口述 **80%–90% 概率**（[V08 · 09:13](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=553s)） | 【TW原片实证】 | ES 快速剥头皮随口估测，且该笔信号 K 线不理想，TW 明确改用**限价单**进场。 | 【SOP v1.0既有锁定】本系统主仓锁定 **1.7R–1.8R**，健康胜率目标为 **52%–58%**（50 笔盲测准入线 ≥ 50%），一切以实测为准。 |

### 4. 28 期一手原始逐字稿证据总索引

以下 14 期纯趋势实战新片（V01–V14）与站内 14 期基础核心课（[L47](47-tw-beginners-guide.html) 至 [L60](60-tw-best-chart-for-trading.html)）共同构成零幻觉证据底座：

| 编号 | 视频 ID 与原片直链 | 核心纯趋势主题 | 原始逐字稿完整性与画面/语境备忘 |
| :---: | :--- | :--- | :--- |
| V01 | [v5HqLD8kcRc](https://www.youtube.com/watch?v=v5HqLD8kcRc) | 顺势趋势线过滤与破线后三大法则 | 完整（27:55）；包含大 100 点下跌通道与三步过滤；16:15–23:20 含震荡段已剥离。 |
| V02 | [aEYG2Kptufk](https://www.youtube.com/watch?v=aEYG2Kptufk) | 多周期辅助过滤（5M × 2000T）与实盘亏单 | 旁白至 11:16 结束，11:16–15:35 为无旁白实盘录屏（画面专属）；结尾明确警示新手先练精单图。 |
| V03 | [RpdD-Tifcok](https://www.youtube.com/watch?v=RpdD-Tifcok) | 三要素过滤（结构 → KEP → 行为）实盘逐棒演练 | 完整（20:28）；展示 15:30–15:45 两笔实盘空单与多处冲突观望示范。 |
| V04 | [d0aud04jpag](https://www.youtube.com/watch?v=d0aud04jpag) | 21 EMA + 趋势线动态读取市场背景 | 完整（20:51）；含 1t 微阴长下影反转棒及 2 点（8 ticks）仅余 2 ticks 险胜自曝。 |
| V05 | [DVNSeqUS3Lc](https://www.youtube.com/watch?v=DVNSeqUS3Lc) | 健康 45° 上升趋势高概率单、深回调与实盘亏单 | 完整（15:50）；含三次强调买深回调、多触点 1E/HL 及回调未出新低抢跑被止损案例。 |
| V06 | [lgIrZDR6uxs](https://www.youtube.com/watch?v=lgIrZDR6uxs) | 21 EMA 四大核心用法（趋势/磁铁/拥挤禁区/踏脚石） | 完整（10:00）；幻灯片案例属画面专属；已剥离利用磁铁逆势抄顶及拥挤区淡出战术。 |
| V07 | [3xmV5IJIlTg](https://www.youtube.com/watch?v=3xmV5IJIlTg) | 短期趋势线画法、1段 vs 2段新极值、过冲亏单 | 完整（14:14）；原片全天偏震荡日背景，重点提取短趋势线规则、无“失败三入”及过冲陷阱亏单。 |
| V08 | [vHaDDLX9lOc](https://www.youtube.com/watch?v=vHaDDLX9lOc) | 等距测量辅助定位与共振突破回踩严格门槛 | 完整（10:02）；明确等距测量不可单用、漏画水平关键位为头号大罪、孤立突破回踩仅 50/50。 |
| V09 | [ObLZtYJ_sAg](https://www.youtube.com/watch?v=ObLZtYJ_sAg) | 三大基础形态与大趋势中禁做假突破边界 | 完整（24:36，经 en.vtt 交叉核验修复 depletion 等词）；明确 60–100 点大跌中停做假突破。 |
| V10 | [_YuPbI4FE2M](https://www.youtube.com/watch?v=_YuPbI4FE2M) | 隐蔽二次入场（Hidden 2E）稀有性与缓爬强趋势 | 完整（11:40）；95%–98% 应做标准 2E；05:03 原始 ASR 漏否定词已按 04:10/04:39 上下文还原。 |
| V11 | [aJ7EMrUG_zk](https://www.youtube.com/watch?v=aJ7EMrUG_zk) | 内包 K 线（Inside Bar）色向规则与省跳机制 | 完整（12:31）；未口述止损放内包棒还是母棒外（画面专属），须与 L49/L51 跨课对照。 |
| V12 | [dMkdZVtU-9o](https://www.youtube.com/watch?v=dMkdZVtU-9o) | 第一号反转形态（MTR）与破线新低后 2ES 陷阱 | 完整（12:05）；明确标准反转必须收于 EMA 新侧，破线新低后双 KEP 2ES 属陷阱。 |
| V13 | [2jA4ACcDviE](https://www.youtube.com/watch?v=2jA4ACcDviE) | 日线偏向、震荡转趋势失衡信号与收市前 1 小时禁区 | 完整（13:20）；剥离前半段区间高空战术，保留两度未触下沿转向纯多及差信号棒拒入规则。 |
| V14 | [to_I1-GmrMQ](https://www.youtube.com/watch?v=to_I1-GmrMQ) | 纯上升趋势实盘：开盘避震、空间检、4 棒回调与计数重置 | 完整（08:46）；2026 年实盘录屏，含两笔 2EL 收手纪律、8.25 点超大棒过滤与近似双顶重置坑。 |

---

## 二、三周期叙事协同（4H/15M → 2M）与 Thomas Wade 三要素过滤

### 1. Thomas Wade 对多周期分析（MTF）的真实立场：先警告、后用法

**【TW原片实证】** 在引入我们的 4H/15M → 2M 三周期框架前，必须如实还原 Thomas Wade 本人对多周期的谨慎立场，绝不将其扭曲为鼓励复杂多图共振：

- **新手首要警告（先精修一张图）**：在专门讲解多周期的 V02 结尾，TW 明确告诫切忌被多周期搞晕，尤其新手应只选一张主图、一个周期彻底练精；TW 本人将全部下单与核心分析均放在单一 2000-Tick 主图上完成，5 分钟图仅作为锦上添花的辅助工具（[V02 · 10:25](https://www.youtube.com/watch?v=aEYG2Kptufk&t=625s)、[V02 · 10:51](https://www.youtube.com/watch?v=aEYG2Kptufk&t=651s)）。另在 V13 中，TW 亦参考日线图前几根 K 线判断当日方向偏向（[V13 · 01:18](https://www.youtube.com/watch?v=2jA4ACcDviE&t=78s)）。
- **TW 实际演示的两项 MTF 纯趋势过滤**：
  1. **大周期趋势耗尽 → 撤销主图追单**：当 5 分钟辅助图上的急推通道已完成破线并走出清晰一段（两段等距）新极值、大级别上涨耗尽时，TW 立即撤销了 2000-Tick 主图在日高附近的做多限价单（[V02 · 02:56](https://www.youtube.com/watch?v=aEYG2Kptufk&t=176s)–[03:21](https://www.youtube.com/watch?v=aEYG2Kptufk&t=201s)）。
  2. **大周期趋势线确认（含 ES 8–10 tick 剥头皮限定）**：在强下跌趋势中，主图出现贴近 21 EMA 的 2ES 且 5 分钟图同步出现贴趋势线的看跌 K 线时，即便价格略微远离 5 分钟 EMA，TW 仍予采纳——但原文紧接明确限定理由：“我只求 8 到 10 ticks 的快速剥头皮，快进快出”（[V02 · 09:35](https://www.youtube.com/watch?v=aEYG2Kptufk&t=575s)、[V02 · 10:01](https://www.youtube.com/watch?v=aEYG2Kptufk&t=601s)）。**【跨市场适配·待盲测验证】因此绝不可将此条款曲解为“15M 顺风就能放任 2M 远离 EMA 追 1.8R 突破单”！**
- **时间图 vs. Tick 图的天然差异**：TW 指出 2000-Tick 图能把低成交量横盘压缩为 1–3 根 K 线，而时间周期图（如 5 分钟图）每个固定间隔强制画出一根 K 线，因此更容易出现漫长的横向整理段（[V02 · 00:00](https://www.youtube.com/watch?v=aEYG2Kptufk&t=0s)–[00:52](https://www.youtube.com/watch?v=aEYG2Kptufk&t=52s)）。**【跨市场适配·待盲测验证】** 我们的 2M 属时间周期图，在欧盘过渡期横盘拥挤会比 Tick 图更明显，故必须更严格执行拥挤区过滤。

### 2. 4H / 15M 叙事框架 × 2M 双场景分流契约

**【SOP v1.0既有锁定】+【跨市场适配·待盲测验证】** 本系统将 4H/15M 的宏观方向与 Pac 区域生命周期直接锁死为 2M 的上级边界（注意：此三周期桥接属于本系统架构设计，并非 TW 原片原生多周期体系）：

| 运行场景 | 4H / 15M 上级许可状态（SOP 既有锁定） | 2M 盘面当前状态 | 2M 允许执行的 TW 纯趋势结构（模块 5 契约 ①） | 严禁动作 |
| :--- | :--- | :--- | :--- | :--- |
| **场景 A · 拐点反转启动** | 15M 方向明确，价格回踩进入有效未缓解 15M Pac 区域（未触及 4H/15M 对侧硬墙，未触发 3 浪老化/Dave 双顶底/震荡中轴）。 | 2M 仍处于顺应 15M 回调方向的**逆向急通道**，价格尚在 21 EMA 错侧。 | 仅允许等待 TW **三步反转确认**：原 2M 逆向通道破线+新极值 → 逆向 F2E（F2ES 做多 / F2EL 做空）→ 有效穿透并收于 21 EMA 新侧（或错过首波后等 HL/LH 二次确认）。 | 严禁在 2M 逆向通道内对着 15M 区域盲接裸 2EL/2ES 飞刀，亦严禁在 2M 首次破线时抢跑抄底摸顶。 |
| **场景 B · 顺势中继接力** | 15M 方向明确，区域反应已确立，且前方至最近未缓解 15M/4H 硬墙留有 **≥ 1.7R–1.8R** 干净空间。 | 2M 已打破前逆向极值，21 EMA 朝 15M 方向倾斜，价格稳居 EMA 正确一侧。 | 全面切换至 TW **顺势中继过滤体系**：优先执行 KEP 处的**顺势 2EL/2ES**、**顺势 F2ES/F2EL**、**多重 KEP 共振 BOPB**（本质为 2E 共振子集）。 | 严禁远离 EMA 在通道中部“无人区”追单，严禁在 2M 主通道刚完成破线+新极值后不加确认继续追 2E。 |

### 3. Thomas Wade 三要素过滤漏斗（Structure → KEP → Behavior）

**【TW原片实证】** 进入 2M 图表后，每一笔潜在开仓必须按固定先后顺序通过 TW 的三大核心过滤要素（[V03 · 00:00](https://www.youtube.com/watch?v=RpdD-Tifcok&t=0s)、[V13 · 02:31](https://www.youtube.com/watch?v=2jA4ACcDviE&t=151s)）：

1. **第一要素：Market Structure（市场结构与偏向）**
   - 优先判断当前 2M 的主通道方向、21 EMA 倾斜方向及大级别形态。**大级别形态永远优先于小级别反抽**（约 8–9/10 次如此，[V03 · 05:51](https://www.youtube.com/watch?v=RpdD-Tifcok&t=351s)、[L53 · 06:51](https://www.youtube.com/watch?v=1Qwvef5z3RQ&t=411s)）。
   - **冲突结构一律管住手（Sit on Your Hands）**：当两种结构判断相互打架时（例如整体看跌但价格站上 EMA、阻力位出现 2ES 但原上升通道尚待破线新高，或强阻力与多头结构同时诱人），严禁强行站队，必须空仓等待结构明朗（[V03 · 01:15](https://www.youtube.com/watch?v=RpdD-Tifcok&t=75s)、[V03 · 18:22](https://www.youtube.com/watch?v=RpdD-Tifcok&t=1102s)、[V04 · 17:59](https://www.youtube.com/watch?v=d0aud04jpag&t=1079s)）。
2. **第二要素：Key Entry Point（关键入场点 KEP）**
   - KEP 严格限定为三类位置：**趋势线（Trendline）、21 EMA、水平支撑/阻力位（S&R）**（[V01 · 06:41](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=401s)、[V09 · 00:53](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=53s)）。
   - **双重 KEP 共振优先**：同时命中两类及以上 KEP（如趋势线 + 21 EMA，或阻力转支撑 + 趋势线 + 21 EMA）为高置信度核心位置（[V09 · 10:51](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=651s)、[V03 · 10:26](https://www.youtube.com/watch?v=RpdD-Tifcok&t=626s)）。
   - **不在 KEP 一律跳过 & 必画水平关键位**：通道中部既远离趋势线又远离 EMA 的“无人区（no man's land）”无条件跳过（[V05 · 07:56](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=476s)、[V09 · 19:36](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=1176s)）；开盘前须标出当日高低点及显著多重顶底水平位，TW 称“只靠趋势线而漏画水平关键位”是实盘头号大罪（[V02 · 05:00](https://www.youtube.com/watch?v=aEYG2Kptufk&t=300s)、[V08 · 03:47](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=227s)、[V08 · 07:31](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=451s)）。
3. **第三要素：Behavior（关键位价格行为确认）**
   - 价格逼近趋势线或 KEP 时，**绝不盲目挂限价单逆着当前回调硬接**——盲挂限价单不可靠、仅偶尔有效；必须等待价格行为（顺势 2E 或逆势 F2E）确认大资金与我们意图一致（[V01 · 00:25](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=25s)、[V01 · 00:52](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=52s)）。

![图 1 · 4H/15M 叙事框架 × 2M Thomas Wade 三要素过滤与双场景分流（3 步反转确认 vs 顺势中继 2E/F2E）](../assets/diagrams/tw-trend-01-mtf-and-three-factors.svg)

---

## 三、21 EMA 纯趋势四态交互、趋势线画法与通道过冲

### 1. 21 EMA 在纯趋势中的四大核心交互状态

**【TW原片实证】** Thomas Wade 明确强调 21 根 K 线指数移动平均线（21 EMA）只是减少滞后的**辅助读盘工具**，绝不可脱离价格行为单独依赖指标做单（[V01 · 10:01](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=601s)、[V06 · 00:00](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=0s)、[V06 · 09:35](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=575s)）。结合 V06 专题课与全系列实盘，纯趋势环境须精确辨识 21 EMA 的四种状态：

| EMA 交互状态 | 溯源属性 | 盘面客观特征 | 纯趋势执行指令与严谨边界 |
| :--- | :--- | :--- | :--- |
| **态 1 · 趋势导向与回踩恢复** | 【TW原片实证】 | EMA 清晰向上倾斜且价格运行于上方（看多），或向下倾斜且运行于下方（看空）；每次回踩触及 EMA 高概率预示回调结束、趋势重启（[V06 · 00:25](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=25s)、[V06 · 01:15](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=75s)、[V06 · 02:30](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=150s)）。强单边 45° 趋势价格常回不到大趋势线，21 EMA 成为最佳主 KEP（[L53 · 28:30](https://www.youtube.com/watch?v=1Qwvef5z3RQ&t=1710s)）。 | **触碰精度**：优先要求信号 K 线**实体触及或紧贴 EMA**；若与 EMA 仍有明显空隙、甚至连影线都未触碰，或实体远离 EMA，需高度警惕甚至跳过（[V04 · 11:16](https://www.youtube.com/watch?v=d0aud04jpag&t=676s)、[V14 · 04:35](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=275s)）。 |
| **态 2 · 磁铁回吸警示（防追单）** | 【TW原片实证】+【跨市场适配·待盲测验证】 | 价格大幅偏离 EMA（尤其 90° 极陡急冲）时，EMA 像磁铁一样将价格拉近，未必完全打回 EMA 但至少引发一定程度回调（[V06 · 03:20](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=200s)、[V06 · 04:10](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=250s)、[V02 · 06:15](https://www.youtube.com/watch?v=aEYG2Kptufk&t=375s)、[V03 · 06:42](https://www.youtube.com/watch?v=RpdD-Tifcok&t=402s)）。 | **纯趋势只保留“远离 EMA 不追单”警示**（排除用磁铁逆势摸顶抄底的震荡用法，且 TW 明确告诫新手绝不可摸顶抄底，[V06 · 05:01](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=301s)）。注：TW 在 [V01 · 26:40](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=1600s)–[27:05](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=1625s) 展示过一例连续 3 根巨幅大跌棒后远离 EMA 的 2ES 例外（强调 1E 绝不做），但属 ES 剥头皮语境，本系统 XAUUSD 1.8R 盲测期仍原则上坚持等待价格贴近 KEP。 |
| **态 3 · 走平横穿拥挤区（禁区）** | 【TW原片实证】+【SOP v1.0既有锁定】 | 多根 K 线横向并排堆叠，**21 EMA 走平并穿行在 K 线实体中部**（[V06 · 05:52](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=352s)、[V06 · 06:42](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=402s)、[V03 · 08:45](https://www.youtube.com/watch?v=RpdD-Tifcok&t=525s)、[V09 · 14:12](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=852s)、[L47 · 10:11](https://www.youtube.com/watch?v=4w-gpvgjE2A&t=611s)）。 | **强制禁区（No-Trade Zone）**，入场必被来回打损。溯源区分：SOP v1.0 锁定的“**3+ 根**横向重叠跳过”源自【SOP v1.0既有锁定】，而非 V06 原片口述数字。另如实补充一处细微观察：TW 在 [V14 · 05:26](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=326s) 提到若小横盘大多数 K 线仍位于 EMA 单侧且 EMA 未穿入 K 线内部，拥挤危害相对较小（原片仍称之为 congestion，切勿将其拔高为独立形态）。 |
| **态 4 · 反转“踏脚石”（Stepping Stone）** | 【TW原片实证】 | 原趋势完成破线+新极值后，价格强势刺穿 21 EMA（理想如“热刀切黄油”），随后回踩时 EMA 转为新方向的支撑/阻力“踏脚石”（[V06 · 07:30](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=450s)–[08:22](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=502s)、[L56 · 03:59](https://www.youtube.com/watch?v=6MQeh50nW5s&t=239s)、[L56 · 08:32](https://www.youtube.com/watch?v=6MQeh50nW5s&t=512s)、[V07 · 07:06](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=426s)）。 | 构成趋势反转三步确认的最后一道核心闭环；若价格跌破/涨破后又迅速倒穿回 EMA 原侧，反转预期即刻作废（[V12 · 02:05](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=125s)）。 |

### 2. 趋势斜率健康度与“深回调更安全”原典法则

**【TW原片实证】** 务必严格区分健康持续趋势与脆弱急冲，绝不可颠倒 Thomas Wade 对回调深度的核心教导：

- **45° 健康稳步趋势 vs. 90° 不可持续急冲**：K 线相对较小、保持约 **45 度角**稳步推进的趋势是健康可持续的趋势；接近 **90 度角**的极陡直走势并不健康、难以持久，一旦出现在破线后往往迅速遇阻甚至 V 型反转（[V05 · 12:32](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=752s)–[12:57](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=777s)、[L59 · 27:07](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=1627s)）。
- **缓爬强趋势的真实盘面形态**：TW 在 [V10 · 07:33](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=453s) 描述极强缓爬趋势时，点明盘面往往由**大量微小阳线、十字星与影线**缓慢向上推升构成（并非全是大实体光头阳线），这类走势极少给标准 2E，且在 [V14 · 07:56](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=476s) 指出当它看起来“早该反转”时往往恰恰会继续磨高。
- **“回调越深越安全”原典铁律（绝不可反置为“强趋势必浅回踩”）**：
  - 在 V05 中，TW 反复强调：**“回调越深、你买得越低，交易就越安全、胜率越高”**（*"the deeper the pullback is the lower you buy the safer it is"*，[V05 · 03:20](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=200s)），并在实盘强 45° 趋势尾段连说三次 **“必须买这些深度回调（deep pullbacks）”**（[V05 · 13:20](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=800s)）。
  - 在 V09 下跌趋势中同样强调：“要等别人获利了结，回调越深越好，卖在高位而非低位”（[V09 · 12:31](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=751s)）；在 V10 中进一步指出：“趋势天生会让逆势反转显得肥美诱人，而让顺势回调显得有点悬——必须强迫自己买深回调，越深越好，等到市场完全证明趋势恢复时再买已经太晚”（[V10 · 09:13](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=553s)–[09:37](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=577s)）。
  - **【SOP v1.0既有锁定】层级隔离说明**：SOP 模块 3 中“急通道通常回踩较浅、宽通道深踩至 50%/起源区”的动态预期仅作用于 **15M Pac 区域框选择**；一旦落入 **2M 入场执行层**，无论大趋势多强，依然遵循 TW 原典——不在波段极值追高杀低，坚持等 2M 局部回调充分到位（触及 EMA 或趋势线 KEP）后再介入。

### 3. 主趋势通道、短周期回调趋势线与破线新极值法则

**【TW原片实证】**

1. **主通道画法（三触确认 + 对侧找线 + 动态拉宽）**：
   - 前两个摆动点定出初步斜率，**第三个摆动触点正式确认趋势线有效**，随即平行复制到通道对侧校验双侧贴合度（[V03 · 00:50](https://www.youtube.com/watch?v=RpdD-Tifcok&t=50s)、[V05 · 05:00](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=300s)、[L54 · 00:55](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=55s)、[L56 · 14:09](https://www.youtube.com/watch?v=6MQeh50nW5s&t=849s)）。
   - **对侧找线与动态调整**：画通道时可先从对侧（如上升趋势的顶部）连线再平行拖至主趋势侧（[L53 · 03:50](https://www.youtube.com/watch?v=1Qwvef5z3RQ&t=230s)）；实盘中必须随新价格动态微调趋势线（[L53 · 26:47](https://www.youtube.com/watch?v=1Qwvef5z3RQ&t=1607s)）。当走势幅度扩大，或旧通道破线创新极值后持续不断再创新极值时，说明存在更宽的大级别通道（含急推通道 Spike & Channel，可将通道线复制至急推起涨点），须及时拉宽（[V03 · 04:11](https://www.youtube.com/watch?v=RpdD-Tifcok&t=251s)、[V03 · 07:30](https://www.youtube.com/watch?v=RpdD-Tifcok&t=450s)、[V09 · 10:03](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=603s)、[V14 · 00:26](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=26s)、[L53 · 09:52](https://www.youtube.com/watch?v=1Qwvef5z3RQ&t=592s)）。但严禁人为画出过宽扁平假通道，否则等价格回踩下轨时回调本身已成独立反向趋势（[L57 · 07:14](https://www.youtube.com/watch?v=Mnh7y9aQuZ0&t=434s)、[L47 · 23:45](https://www.youtube.com/watch?v=4w-gpvgjE2A&t=1425s)）。
2. **短周期回调趋势线（Short-Term Trendlines）画紧铁律**：
   - 大趋势内部的逆势回调本质上是微型小趋势，趋势线规则同样适用（[V01 · 02:06](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=126s)、[V05 · 05:50](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=350s)、[L51 · 11:47](https://www.youtube.com/watch?v=GrRbOItgLgc&t=707s)）。
   - 与大通道允许略微误差不同，**逆势回调的短期趋势线必须画得极紧、紧密贴合 K 线上下轨**（[L53 · 06:19](https://www.youtube.com/watch?v=1Qwvef5z3RQ&t=379s)、[V04 · 01:17](https://www.youtube.com/watch?v=d0aud04jpag&t=77s)、[V07 · 01:43](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=103s)）；一旦回调演化为真正反转形态，再把趋势线拉宽延伸（[V04 · 06:15](https://www.youtube.com/watch?v=d0aud04jpag&t=375s)）。
3. **趋势线规则（破线 → 创新极值 → 回调或反转）及三大细则**：
   - **定义与概率**：K 线收盘于趋势线外侧即为破线（[L48 · 01:21](https://www.youtube.com/watch?v=TegF3yYjnng&t=81s)）；破线后约 **90%**（或十有八九）会回测并尝试创出新极值，之后进入回调或直接反转（[L59 · 09:17](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=557s)、[V08 · 03:20](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=200s)）。
   - **新极值成立门槛与“尝试（Attempt）”等效**：突破前极值哪怕仅 **1 tick** 即构成新极值（[V01 · 12:05](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=725s)）；而在强劲 KEP 阻挡下，双顶/双底或清晰的**“尝试创新极值（Attempt）”**往往已足够视作回调走完（[V02 · 09:11](https://www.youtube.com/watch?v=aEYG2Kptufk&t=551s)、[V04 · 02:05](https://www.youtube.com/watch?v=d0aud04jpag&t=125s)、[L48 · 05:08](https://www.youtube.com/watch?v=TegF3yYjnng&t=308s)、[L59 · 19:49](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=1189s)）。
   - **1 段 vs. 2 段创新极值**：趋势线突破后若只走出 1 段较陡推动创新极值，可能仍有剩余动能走出第 2 段；一旦走出**两段（2 legs）**创新极值，几乎必然进入回调或反转，须立即停止顺原方向追单（[V07 · 01:15](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=75s)、[V07 · 03:47](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=227s)）。
   - **顺势过滤三顺序（V01 核心）**：面对逆势回调时，优先满足以下之一：① 等待回调短趋势线**破线 + 新极值**（[V01 · 02:30](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=150s)）；② 或在 KEP 出现**顺势 2E**（① 与 ② 兼备最理想，[V01 · 04:11](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=251s)）；③ 当主通道已破线待测新极值，而前两条均未出现时，改等**逆势方向的失败二次入场 F2E**（[V01 · 13:20](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=800s)）。

### 4. 通道过冲（Overshoot）警示与操作禁令

**【TW原片实证】** 破线（Break）是价格朝**逆势方向**击穿趋势线，而**过冲（Overshoot）**是价格朝**顺势方向**击穿对侧通道线（上升破上轨、下跌破下轨，[L54 · 01:27](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=87s)）：

- **市场后果**：过冲代表反常的过度超买/超卖，常触发猛烈反向动量，不仅极易引发趋势线被击穿（[V03 · 00:50](https://www.youtube.com/watch?v=RpdD-Tifcok&t=50s)、[V08 · 03:20](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=200s)），且反侧突破幅度常与过冲幅度呈等距关系（[L55 · 08:36](https://www.youtube.com/watch?v=WtUpUCvbB4s&t=516s)），更是“破线必测新极值”规则的主要例外——**过冲之后价格大概率直接向另一侧反转，且很可能不再回测新极值**（[V07 · 02:32](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=152s)、[V07 · 10:01](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=601s)、[L54 · 01:27](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=87s)）。注：TW 在原片中仅说明过冲偶尔也可能演化出新趋势（*"sometimes and this not so common"*，[L54 · 02:09](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=129s)），从未给出具体百分比概率。
- **操作禁令**：通道过冲后**严禁立刻在顺势 KEP 接普通 2E**；至少必须等待 **HL / LH 二次确认**，且即便等到了二次确认，在过冲后顺原方向进场依然属于“玩火”（[L54 · 13:26](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=806s)、[L54 · 15:24](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=924s)）。此外，当价格已运行至通道外轨附近毫无空间时，绝不可对着外轨顺势硬开单导致人为过冲（[V03 · 19:10](https://www.youtube.com/watch?v=RpdD-Tifcok&t=1150s)）。

![图 2 · 21 EMA 纯趋势四态交互 + 短周期回调趋势线、破线新极值与通道过冲警示](../assets/diagrams/tw-trend-02-ema-and-short-tl.svg)

---

## 四、机械数腿算法（1E / 2E / F2E）与计数重置铁律

**【TW原片实证】** 二次入场之所以在全品种全周期有效，根源于 Al Brooks 揭示的人类行为心理学：当交易者朝某一方向尝试一次失败后，会稍作停顿并尝试第二次；若第二次尝试再度失败，约有 **90%** 的概率会彻底放弃原方向决定并倒戈顺应主流（[L50 · 00:08](https://www.youtube.com/watch?v=NNzCegosXu8&t=8s)、[L59 · 03:32](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=212s)–[03:48](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=228s)、[V07 · 06:16](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=376s)）。

### 1. 五步机械数腿与计数重置规则

1. **确定计数起点**：始终立足于**最近一波趋势启动后的最新价格行为**——上升趋势数做多从当前波段最高点（Highest High）起算，下降趋势数做空从当前波段最低点（Lowest Low）起算（[L50 · 01:23](https://www.youtube.com/watch?v=NNzCegosXu8&t=83s)、[L50 · 08:06](https://www.youtube.com/watch?v=NNzCegosXu8&t=486s)、[L51 · 02:31](https://www.youtube.com/watch?v=GrRbOItgLgc&t=151s)）。
2. **确立摆动极点（Pivot / Swing）**：高点摆动成立的机械条件是后续 K 线**至少向下跌破前一根 K 线低点 1 tick**；只要价格持续推高未曾破前棒低点 1 tick，就不构成摆动点，也就尚未开始回调计数；低点摆动完全镜像（[L50 · 04:55](https://www.youtube.com/watch?v=NNzCegosXu8&t=295s)、[L50 · 08:39](https://www.youtube.com/watch?v=NNzCegosXu8&t=519s)）。
3. **单腿（Leg）延续与 1-Tick 机械触发**：
   - 一条多头腿或空头腿可由多根 K 线组成，也可**仅由 1 根 K 线**组成（[L51 · 02:14](https://www.youtube.com/watch?v=GrRbOItgLgc&t=134s)）。
   - **颜色无关铁律**：回调腿内部即便夹杂相反颜色的 K 线，只要后续 K 线**没有反向突破前一根 K 线极值 1 tick**，该腿便未中断、不计入入场触发（[L50 · 02:48](https://www.youtube.com/watch?v=NNzCegosXu8&t=168s)、[L51 · 07:55](https://www.youtube.com/watch?v=GrRbOItgLgc&t=475s)）。
   - **机械触发 vs. 实战下单分层**：技术计数上，突破前棒极值 1 tick 即构成一次入场计数（哪怕前棒是极差信号棒，[L50 · 01:38](https://www.youtube.com/watch?v=NNzCegosXu8&t=98s)、[L59 · 17:09](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=1029s)）；但是否实际下单，仍须接受第六章信号 K 线质量过滤。
4. **两大计数清零重置铁律**：
   - **规则 A（创新极值重置）**：一旦价格突破前一个摆动极值（哪怕仅高出或低出 **1 tick**），旧计数立刻清零，从新极值重新数 1E、2E（[L50 · 02:19](https://www.youtube.com/watch?v=NNzCegosXu8&t=139s)、[L51 · 05:28](https://www.youtube.com/watch?v=GrRbOItgLgc&t=328s)、[V12 · 03:46](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=226s)）。
   - **规则 B（双顶/双底重置）**：形成精确到 tick 的**双顶/双底**、**微双顶/微双底**（乃至实盘中非常接近双顶后深度回落），均重置计数从第二极值重新起算（[L50 · 05:35](https://www.youtube.com/watch?v=NNzCegosXu8&t=335s)、[L48 · 29:12](https://www.youtube.com/watch?v=TegF3yYjnng&t=1752s)、[V14 · 06:16](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=376s)）。
5. **只在预期 KEP 处数顺势腿 & 绝无“失败第三次入场”**：
   - 不在全图漫无目的地到处数腿，仅在预期价格回调至 KEP 时聚焦测量回调腿（[L52 · 04:49](https://www.youtube.com/watch?v=Q4UFvxWB0AU&t=289s)）。
   - **不存在“失败第三次入场（failed 3rd entry）”**：错过失败二次入场就跳过，第三次失败不具备可靠统计优势（[V07 · 09:35](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=575s)，注：该行原始 ASR 漏掉否定词 not，紧邻前后文 *"that's really not a thing"* 与 *"not a big fan"* 明确证实其为不可靠设置）。

### 2. 2E 与 F2E 方向分界、微缩 2E 与等距测量定位

- **顺势 2E 与逆势 F2E 方向对照**（[L59 · 04:20](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=260s)、[L50 · 14:18](https://www.youtube.com/watch?v=NNzCegosXu8&t=858s)、[V05 · 01:16](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=76s)）：
  - **上升趋势**：寻找顺势 **2EL**（两段向下回调后做多）与逆势失败 **F2ES**（空头两次尝试失败被套后做多）。
  - **下降趋势**：寻找顺势 **2ES**（两段向上反弹后做空）与逆势失败 **F2EL**（多头两次尝试失败被套后做空）。
  - 同一波段常兼具顺势 2E 与逆势 F2E 双重共振（例如下跌后两段反抽形成 2ES，同时困住两度抄底多头形成 F2EL，[L48 · 16:41](https://www.youtube.com/watch?v=TegF3yYjnng&t=1001s)、[L54 · 16:35](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=995s)）。
- **微缩两段回调（Micro 2E）**：1EL 触发后立即被打损，而扫掉 1EL 止损的**同一根 K 线**随即掉头向上突破，在同一棒结构上极速完成 2EL（[L51 · 09:41](https://www.youtube.com/watch?v=GrRbOItgLgc&t=581s)）。
- **嵌套分形与等距测量（Measured Moves）的真实定位**：大两段回调中可嵌套小两段回调（[V01 · 05:50](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=350s)、[V08 · 01:16](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=76s)、[L52 · 05:31](https://www.youtube.com/watch?v=Q4UFvxWB0AU&t=331s)）；两段腿是否严格等距并非必要条件（[L52 · 06:06](https://www.youtube.com/watch?v=Q4UFvxWB0AU&t=366s)）。TW 在 V08 明确将等距测量定性为**仅作辅助的参考工具**（用于预判第二段可能落点与管理 Runner），绝不可脱离价格行为单独用来开仓（[V08 · 02:32](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=152s)、[V08 · 09:35](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=575s)）。

---

## 五、Thomas Wade 纯趋势入场结构图谱（忠实原典层级）

**【TW原片实证】** Thomas Wade 在 V09 中明确将全部价格行为交易归约为**三大基础形态**：① 顺势 KEP 处的二次入场（2E）；② 逆势方向的失败二次入场（F2E）；③ 震荡/盘整区的假突破淡出（[V09 · 00:25](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=25s)–[01:15](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=75s)）。剥离震荡专属的形态 ③ 后，本手册严格按 TW 原典层级梳理纯趋势入场图谱——绝不臆造并列的伪分类体系，而是清晰划分为**两大核心主战行为**、**三类有条件次级/共振结构**以及**一类进阶禁用补充**：

| 层级与结构名称 | 溯源属性 | TW 原片成立硬条件 | 盲测期定位与 SOP 适配边界 |
| :--- | :--- | :--- | :--- |
| **核心主战① · 顺势二次入场（With-Trend 2EL / 2ES at KEP）** | 【TW原片实证】+【SOP v1.0既有锁定】 | 主趋势清晰 + 位于 KEP（21 EMA / 趋势线 / 关键水平位，双重 KEP 更佳，[V09 · 10:51](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=651s)）+ 规范两段回调 + 回调短通道已破线出新极值（或强 KEP 处的 Attempt 等效）+ 收于 EMA 正确一侧（[V12 · 10:25](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=625s)、[L48 · 27:35](https://www.youtube.com/watch?v=TegF3yYjnng&t=1655s)）+ 合格信号棒。 | **主战核心（场景 B 首选）**。主趋势刚完成破线+新极值后暂缓直接接 2E（[V09 · 13:22](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=802s)、[V12 · 05:26](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=326s)）；回调通道内无规范两腿的 2E 跳过（[V14 · 07:33](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=453s)）。 |
| **核心主战② · 逆势失败二次入场（Counter-Trend F2ES / F2EL）** | 【TW原片实证】+【SOP v1.0既有锁定】 | 利用过早逆势者在主趋势中两次尝试失败的陷阱（[V05 · 01:16](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=76s)、[V01 · 13:20](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=800s)）。必须**紧贴 EMA 且收于 EMA 正确一侧**，前方至前波段极值有足够空间（[V09 · 03:46](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=226s)、[V09 · 05:50](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=350s)、[V08 · 05:00](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=300s)）；在较长或较强回调（如 4 棒回调）后，TW 更偏好等 F2ES 胜过早期 HL（[V14 · 04:35](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=275s)–[05:50](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=350s)）。 | **主战核心（双场景通用）**。远离 EMA 追入反转形态时，TW 指出几乎 90% 会先经历回撤（虽有时仍能成，但位置太差应优先贴近 EMA，[V01 · 20:25](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=1225s)）。两腿过宽散或未强势破 EMA 的伪 F2E 跳过（[L57 · 06:10](https://www.youtube.com/watch?v=Mnh7y9aQuZ0&t=370s)）。 |
| **条件结构① · 三步反转确认（Break+New Extreme → F2E → EMA 垫脚石 / HL-LH）** | 【TW原片实证】+【SOP v1.0既有锁定】 | 缺一不可：① 原逆向通道完成**破线 + 新极值**（叠双底/双顶燃料更足，[V12 · 07:07](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=427s)）；② 强势刺穿 21 EMA 并出现原方向**两次失败尝试（F2E）**；③ **21 EMA 转为垫脚石且标准反转棒收于 EMA 新侧**（[L56 · 00:56](https://www.youtube.com/watch?v=6MQeh50nW5s&t=56s)、[V12 · 01:15](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=75s)–[01:42](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=102s)、[V12 · 06:17](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=377s)、[V04 · 05:26](https://www.youtube.com/watch?v=d0aud04jpag&t=326s)）。若首波 F2E 远离 EMA 错过，仍确认背景翻转，随后拉宽通道等 **HL / LH**（确认形态要求强信号棒，[L48 · 29:38](https://www.youtube.com/watch?v=TegF3yYjnng&t=1778s)、[L54 · 07:38](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=458s)）。 | **场景 A（刚入 15M Pac 区域）唯一合法入口**。诚实注记：TW 在 [V12 · 06:42](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=402s) 与 [V03 · 16:41](https://www.youtube.com/watch?v=RpdD-Tifcok&t=1001s) 指出资深者背景极明时或可激进做略收于 EMA 错侧的 F2E，但定性为“非标准反转”；【跨市场适配·待盲测验证】**本系统盲测期一律强制要求收盘在 EMA 正确一侧**。 |
| **条件结构② · 共振突破回踩（Breakout Pullback，属 2E 共振子集）** | 【TW原片实证】+【跨市场适配·待盲测验证】 | TW 明确表态**平时不标记突破回踩，因为孤立的“阻力转支撑”仅约 50/50 胜率**；**唯一成立条件**是同时叠合**多重 KEP（趋势线 + 21 EMA + 水平位转换）且本身是二次入场（2E）**（[V08 · 08:21](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=501s)–[09:13](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=553s)；缓爬强趋势小盘整双重 KEP 回踩见 [V10 · 07:56](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=476s)；不追突破瞬间等回踩见 [L48 · 08:42](https://www.youtube.com/watch?v=TegF3yYjnng&t=522s)）。 | **仅作为 2E 的加分共振形态，绝非独立模型**。再次警示：TW 在 V08 [09:13](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=553s) 口述的 80%–90% 概率对应 ES 限价单小剥头皮（且该笔信号棒不理想），XAUUSD 1.8R 胜率待 50 笔盲测实证。 |
| **条件结构③ · 极强趋势 / 多触点趋势线顺势 1E 或 HL/LH** | 【TW原片实证】+【跨市场适配·待盲测验证】 | 常规下 1E 接近 50/50 应跳过（[L51 · 09:16](https://www.youtube.com/watch?v=GrRbOItgLgc&t=556s)、[V09 · 21:18](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=1278s)、[V13 · 07:06](https://www.youtube.com/watch?v=2jA4ACcDviE&t=426s)）。仅在趋势线获多次验证（如第 4 次弹起 + EMA 托底 + HL/LH + 漂亮反转棒），或极强 45° 趋势出现**深度回踩 KEP** 时，TW 才破例采纳（[V05 · 07:07](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=427s)、[V05 · 13:20](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=800s)、[V12 · 02:57](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=177s)、[V07 · 12:09](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=729s)）。 | **盲测期严控为 B 级观察类（默认仍等 2E/F2E）**。若 50 笔盲测中记录此类多触点深踩 HL/LH，须单独记账验证其 1.8R 胜率，严禁与主战 2E/F2E 混淆。 |
| **进阶禁用警示 · 隐蔽二次入场（Hidden 2E）** | 【TW原片实证】+【跨市场适配·待盲测验证】 | 主图机械计数仅属 1E（因中间停顿棒未触发 1 tick 或双顶底刚重置），但视觉呈现两段结构（[V10 · 01:45](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=105s)–[02:06](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=126s)、[L50 · 10:12](https://www.youtube.com/watch?v=NNzCegosXu8&t=612s)）。TW 明确实证：**95%–98%** 交易都是标准技术 2E，**隐蔽波动仅占 2%–5%**；明确告诫**新手不要纠结**，仅适合具备多年经验者在“所有策略要素 100% 齐备”时作补充，且**严禁切去更小周期**寻找（[V10 · 02:30](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=150s)、[V10 · 02:55](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=175s)、[V10 · 04:10](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=250s)–[04:39](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=279s)、[V10 · 11:40](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=700s)）。 | **【跨市场适配·待盲测验证】50 笔盲测期默认全面禁用**！只做 95%–98% 干净清晰的标准技术 2E/F2E，彻底杜绝借“隐蔽 2E”名义主观放宽规则。 |

![图 3A · 两大核心主战纯 K 线结构（左：核心主战① 顺势标准 2EL｜右：核心主战② 逆势失败 F2ES）](../assets/diagrams/tw-trend-03a-core-2e-f2e.svg)

![图 3B · 条件结构① & ② 纯 K 线结构（左：三步反转确认 Break+新低 → F2ES → EMA 垫脚石/HL｜右：三重 KEP 共振突破回踩 BOPB）](../assets/diagrams/tw-trend-03b-reversal-and-bopb.svg)

![图 3C · 条件结构③ & 进阶禁用警示纯 K 线结构（左：极强 45° 多触点深度回调 HL/1EL·B 级观察｜右：隐蔽二次入场 Hidden 2E·50 笔盲测期严格禁用）](../assets/diagrams/tw-trend-03c-strong-1e-and-hidden-2e.svg)

---

## 六、信号 K 线质量分级、特殊 K 线辨析与内包线跨课边界

### 1. 信号 K 线基础铁律与 L49 四级分级

**【TW原片实证】** 信号 K 线是入场前最后一道确认（市场结构 → 关键入场点 → 价格行为形态 → 信号 K 线，[L49 · 06:16](https://www.youtube.com/watch?v=sat588vKgJw&t=376s)）：做多只买在看涨 K 线上方，做空只卖在看跌 K 线下方（[L48 · 17:27](https://www.youtube.com/watch?v=TegF3yYjnng&t=1047s)、[V03 · 05:27](https://www.youtube.com/watch?v=RpdD-Tifcok&t=327s)）；**必须等待 K 线倒计时结束收盘定型，绝不抢跑**（[L59 · 08:02](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=482s)）；尺寸适中才显动能，过度庞大违背风控则属不可入场（unenterable），过小中性则缺乏推力（[L49 · 07:18](https://www.youtube.com/watch?v=sat588vKgJw&t=438s)、[V02 · 07:55](https://www.youtube.com/watch?v=aEYG2Kptufk&t=475s)、[V10 · 06:40](https://www.youtube.com/watch?v=_YuPbI4FE2M&t=400s)）。

忠实依据 [第 49 讲（L49）](49-tw-master-candlestick-patterns.html) 原始分级（[L49 · 10:24](https://www.youtube.com/watch?v=sat588vKgJw&t=624s)–[12:27](https://www.youtube.com/watch?v=sat588vKgJw&t=747s)）：

| 分级（L49 原典） | 溯源属性 | 形态特征（以做多为例，做空完全镜像） | 实战执行标准 |
| :--- | :--- | :--- | :--- |
| **Tier 1（理想）** | 【TW原片实证】 | 强劲看涨实体、明显看涨下影线、几乎无上影线，收盘贴近最高点。 | 最佳确认，直接配合主战设置执行。 |
| **Tier 2（稳健）** | 【TW原片实证】 | 整体仍显强劲买压，仅相对 Tier 1 有轻微减弱。 | 稳健合格，适合直接入场（SOP 契约 ② 主力采用 Tier 1 / Tier 2）。 |
| **Tier 3（弱势边缘）** | 【TW原片实证】 | 实体偏弱、下影线偏弱、开始出现**明显看跌上影线**甚至略带微弱阴体（显露动能衰减）。 | **原则慎用**；仅在背景极度清晰、多重 KEP 共振且无冲突变量时才可斟酌（[L49 · 11:16](https://www.youtube.com/watch?v=sat588vKgJw&t=676s)、[L49 · 28:31](https://www.youtube.com/watch?v=sat588vKgJw&t=1711s)）。 |
| **Tier 4（中性十字星）** | 【TW原片实证】 | 双侧影线、无实体或极小实体（1–2 tick，[L49 · 08:55](https://www.youtube.com/watch?v=sat588vKgJw&t=535s)），代表多空犹豫、缺乏动能。 | **原则直接跳过回避**（[L49 · 12:04](https://www.youtube.com/watch?v=sat588vKgJw&t=724s)–[12:18](https://www.youtube.com/watch?v=sat588vKgJw&t=738s)、[L48 · 31:01](https://www.youtube.com/watch?v=TegF3yYjnng&t=1861s)、[V09 · 20:54](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=1254s)、[V05 · 09:35](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=575s)）。 |

### 2. 特殊强收盘 K 线精确辨析：1-Tick 反向微实体 + 极长顺向拒绝影线

**【TW原片实证】** 切忌机械看颜色而误判强反转 K 线！在 V05 与 V04 中，Thomas Wade 两次高度肯定一种特殊反转棒：**盘中剧烈下探失败，收盘前强力拉升至最高点附近，虽最终实体呈 1-tick 微小阴线，但拖出极长看涨下影线**：

- [V05 · 06:41](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=401s)：TW 明确指出即便带 1-tick 微阴实体，它本质上仍是**强看涨反转 K 线**（*"even though there is a one tick bearish body it's still a bullish bar because look at the tail... buying power happening at the very close, this is what I want to see"*）。
- [V04 · 12:32](https://www.youtube.com/watch?v=d0aud04jpag&t=752s)–[12:57](https://www.youtube.com/watch?v=d0aud04jpag&t=777s)：TW 称其展现**极度强劲的收盘买盘压力**（*"tiny one tick bearish body. This is extremely bullish pressure"*）并据此在大通道下轨实盘入场。
- **分类辨析**：此类 K 线体现的是强劲收盘推力（与长下影强拒、几乎无上影对应），**绝不应归入 L49 定义的“缺乏动能、带明显反向影线”的弱势 Tier 3**！反之，若做空信号 K 线底部拖出很长下影线，说明收盘时买盘涌入，必须远离（[V03 · 12:57](https://www.youtube.com/watch?v=RpdD-Tifcok&t=777s)）。
- **权重辩证**：背景清晰 + 多重 KEP 共振 + 失败二次入场（F2E）陷阱中，TW 可容忍非完美但仍体面的信号棒（[L49 · 28:31](https://www.youtube.com/watch?v=sat588vKgJw&t=1711s)、[L47 · 07:48](https://www.youtube.com/watch?v=4w-gpvgjE2A&t=468s)、[V07 · 04:39](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=279s)）；而背景存疑、HL/LH 确认形态或激进逆势早期反转时，必须严格要求 Tier 1 级强信号棒（[L49 · 31:17](https://www.youtube.com/watch?v=sat588vKgJw&t=1877s)、[L48 · 29:38](https://www.youtube.com/watch?v=TegF3yYjnng&t=1778s)）。

### 3. 内包 K 线（Inside Bar）跨课张力全透明对照与本系统裁决

**【TW原片实证】** 内包 K 线定义为第二根 K 线的最高点与最低点（**包含上下影线 wicks/tails**）完全包含在前一根 K 线高低点之内（[L49 · 32:20](https://www.youtube.com/watch?v=sat588vKgJw&t=1940s)、[V11 · 00:00](https://www.youtube.com/watch?v=aJ7EMrUG_zk&t=0s)）。Thomas Wade 在三期不同课程中对内包线给出了明显存在张力的实务口径，本手册**绝不粉饰统一，三源原话透明并列**：

| 一手原片来源 | 溯源属性 | TW 原始口径（绝不隐瞒） | 关键边界与局限说明 |
| :--- | :--- | :--- | :--- |
| **[L49 · 35:26](https://www.youtube.com/watch?v=sat588vKgJw&t=2126s)–[35:58](https://www.youtube.com/watch?v=sat588vKgJw&t=2158s)**（核心 K 线课） | 【TW原片实证】 | 指出内包线既未突破诱单反转也未延续破位，代表推力微弱，**明确建议回避内包线入场，尤其是新手交易者**（*"I recommend avoiding inside bar entries, especially if you're a novice trader"*，[L49 · 35:50](https://www.youtube.com/watch?v=sat588vKgJw&t=2150s)）。 | 代表最保守的新手默认过滤立场。 |
| **[L51 · 10:45](https://www.youtube.com/watch?v=GrRbOItgLgc&t=645s)**（核心形态课） | 【TW原片实证】 | 在 KEP 处的 2EL 案例中实际采纳了内包线触发，并给出明确止损法则：**只要以内包线入场，止损必须放在整个回调波段极值之外 1 tick**（*"stop loss goes one tick below the entire swing in this case because this is a inside bar"*）。 | 适用于一般内包线（并非仅限极小内包线），防止窄止损被轻易扫出。 |
| **[V11 · 02:31](https://www.youtube.com/watch?v=aJ7EMrUG_zk&t=151s)、[04:35](https://www.youtube.com/watch?v=aJ7EMrUG_zk&t=275s)、[09:10](https://www.youtube.com/watch?v=aJ7EMrUG_zk&t=550s)–[11:15](https://www.youtube.com/watch?v=aJ7EMrUG_zk&t=675s)**（内包线专题课） | 【TW原片实证】 | 认为当趋势、KEP、2E 等全部要素齐备时不应一刀切回避内包线，在内包线外侧 1 tick 触发可节省 1–3+ ticks 并缩小止损；要求内包线实体须与交易方向一致（做空需阴体，做多需阳体——且 [V11 · 10:06](https://www.youtube.com/watch?v=aJ7EMrUG_zk&t=606s) 明确允许 **bullish doji** 做多），但反对明显反向实体（如上升趋势中 heavily bearish 内包线），此时应改等突破原母 K 线并可回退挂限价单（[V11 · 10:28](https://www.youtube.com/watch?v=aJ7EMrUG_zk&t=628s)）。 | **关键局限**：V11 全片**未口述**止损究竟放在内包棒外还是母棒外（属原片画面专属，绝不凭空臆断）；且其对 bullish doji 的宽松口径与 L49 的 Tier 4 十字星回避立场存在张力。 |

**【SOP v1.0既有锁定】+【跨市场适配·待盲测验证】本系统 XAUUSD 2M × Maven 150 秒执行裁决**：

- **默认执行（遵循 L49 + SOP 契约 ②）**：50 笔盲测期遇到内包 K 线**默认跳过**，从源头杜绝过窄止损引发黄金点差秒扫或不足 150 秒打完 1.8R 触发 Maven Funded 违规。
- **唯一可选特例（遵循 L51 + V11 严格交集）**：仅当趋势、KEP、2E 等全部要素 100% 齐备且内包 K 线实体清晰同向（剔除反向实体，且盲测期按 L49 原则亦剔除十字星内包线）时，方可按 **L51 法则将止损强制外扩至整个 2M 回调波段极值外侧**，并以**外扩后的 1R**重新核算前方干净空间是否仍满足 ≥ 1.7R–1.8R；若外扩后空间不足则无条件放弃。

### 4. 吞没 K 线与双 K 线入场法（Double Bar Entry）

**【TW原片实证】**

- **吞没 K 线（Engulfing）**：后一根 K 线必须**同时突破前棒高点与低点**才构成真正吞没（单端突破不算，[L49 · 36:24](https://www.youtube.com/watch?v=sat588vKgJw&t=2184s)、[L49 · 37:50](https://www.youtube.com/watch?v=sat588vKgJw&t=2270s)）。新手必须等吞没棒收盘定型；仅资深交易者在明确 F2E 陷阱中才会提前 1 tick 进场（[L49 · 40:10](https://www.youtube.com/watch?v=sat588vKgJw&t=2410s)）——【跨市场适配·待盲测验证】本系统盲测期一律等收盘定型。
- **双 K 线入场法（Double Bar Entry）**：仅限**背景极其清晰**但技术 2E 初始信号棒（Bar 1）评级极差时使用：跳过 Bar 1，等紧邻且幅度不大的顺向 Bar 2 触发（若 Bar 2 过大则空间已耗尽），**止损必须放在 Bar 1（初始摆动极值）外侧 1 tick，严禁只放在 Bar 2 外侧**（[L49 · 40:53](https://www.youtube.com/watch?v=sat588vKgJw&t=2453s)、[L49 · 43:33](https://www.youtube.com/watch?v=sat588vKgJw&t=2613s)–[44:44](https://www.youtube.com/watch?v=sat588vKgJw&t=2684s)）。

![图 4 · 信号 K 线质量分级（L49 四级 + 1t 微阴长下影辨析）与内包线跨课边界（L49 / L51 / Video 11）](../assets/diagrams/tw-trend-04-signal-bars-and-inside-bar.svg)

---

## 七、纯趋势高频陷阱对照与 1.7R–1.8R 空间防火墙

下表汇集 Thomas Wade 原片反复示警（含亲身亏单）的纯趋势高频死穴，并与 SOP v1.0 硬墙空间检查合并为下单前的刚性否决滤网：

| 陷阱编号与类型 | 溯源属性 | 典型诱惑盘面 | 背后杀伤机制与强制应对 |
| :--- | :--- | :--- | :--- |
| **陷阱 1 · 通道过冲后盲接裸 2E** | 【TW原片实证】 | 下跌/上涨通道先出现顺势过冲，随后回到 EMA + 趋势线处给出极其漂亮的 2E 甚至双顶反转针棒。 | 过冲破坏“破线回测新极值”常规，反向动量极易直接拉穿反转（TW 在 [V07 · 10:01](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=601s)–[11:40](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=700s) 亲身中招止损）。**应对**：过冲后严禁接裸 2E，至少等 HL/LH 确认且保持高度戒备（[L54 · 13:26](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=806s)）。 |
| **陷阱 2 · EMA 错侧伪 F2E / 反转** | 【TW原片实证】 | 下跌通道中出现两次做空失败看似 F2ES，但信号 K 线收盘仍在 21 EMA 下方、未获 EMA 托底。 | 未见 EMA 角色转换与大资金买盘支撑，极易被原趋势顺势二次击杀（TW 在 [V02 · 04:10](https://www.youtube.com/watch?v=aEYG2Kptufk&t=250s)–[05:00](https://www.youtube.com/watch?v=aEYG2Kptufk&t=300s) 实盘止损；另见 [V01 · 22:06](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=1326s)、[V12 · 06:17](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=377s)、[L54 · 16:05](https://www.youtube.com/watch?v=mS1920Y-o3Q&t=965s)）。**应对**：标准反转必须收盘在 EMA 正确一侧。 |
| **陷阱 3 · 回调短通道未走完抢跑 / 首次破线逆势接飞刀** | 【TW原片实证】 | 逆势回调小通道尚在运行未破线出新极值，便在 1E 急于顺原大趋势进场；或大通道刚被 3–4 根大反向棒首次突破就盲目抄底摸顶。 | 逆势小趋势仍需完成破线+新极值（TW 在 [V05 · 10:25](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=625s) 亲身止损），大趋势首次破线后同样大概率先回测新极值套杀早鸟（[V01 · 05:01](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=301s)、[V01 · 11:16](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=676s)、[V04 · 00:55](https://www.youtube.com/watch?v=d0aud04jpag&t=55s)、[V12 · 00:28](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=28s)）。**应对**：严格等待短通道走完或完整三步反转。 |
| **陷阱 4 · 主趋势已完结（破线+新极值）仍追双 KEP 2E** | 【TW原片实证】 | 显而易见的 4 触趋势通道已完成破线并创出新极值，随后在 EMA + 趋势线双重 KEP 给出极诱人的 2E。 | 趋势已经走完，此时连新手都看得清该通道，双重 KEP 2E 极易成为诱空/诱多陷阱（[V12 · 05:26](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=326s)–[05:51](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=351s)、[V09 · 13:22](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=802s)、[V03 · 08:20](https://www.youtube.com/watch?v=RpdD-Tifcok&t=500s)、[V08 · 06:15](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=375s)）。**应对**：破线创新极值后立刻暂停追单，等待新结构或 HL/LH 确认。 |
| **陷阱 5 · 21 EMA 走平横穿拥挤区** | 【TW原片实证】+【SOP v1.0既有锁定】 | K 线横向并排重叠、多十字星、21 EMA 走平穿行在 K 线中部（或消息后大棒停滞横盘）。 | 双向拉锯高频扫损（[V06 · 05:52](https://www.youtube.com/watch?v=lgIrZDR6uxs&t=352s)、[V03 · 08:45](https://www.youtube.com/watch?v=RpdD-Tifcok&t=525s)、[L57 · 00:50](https://www.youtube.com/watch?v=Mnh7y9aQuZ0&t=50s)）。**应对**：遇走平横穿或 SOP 规定的 3+ 根横向重叠区，无条件停止开仓。 |
| **陷阱 6 · 无人区追单 & 撞墙无空间（1.7R–1.8R 硬墙红线）** | 【TW原片实证】+【SOP v1.0既有锁定】 | 远离 EMA 与趋势线在通道中部下单，或正对着关键阻力/支撑、日内高低点、通道外轨及未缓解 15M/4H 区域开仓。 | TW 反复强调不得对着阻力做多、不得对着支撑或通道下轨做空、下单前须缩小图表核验止盈空间（[V01 · 17:31](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=1051s)、[V03 · 19:10](https://www.youtube.com/watch?v=RpdD-Tifcok&t=1150s)、[V09 · 08:22](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=502s)、[V14 · 02:55](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=175s)–[03:47](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=227s)）。**SOP 契约 ③ 硬检**：挂单前 3 秒测量入场价至前方最近未缓解 15M/4H 硬墙，**必须 ≥ 1.7R–1.8R 干净空间**，不够一律放弃！ |
| **陷阱 7 · 逆势打“多/空陷阱”与计数重置误判** | 【TW原片实证】 | 在上升趋势中看出某处是多头陷阱而忍不住逆势做空；或把近似双顶/创新低引发的计数重置误当作两段回调提前入场。 | 只要主趋势仍在生效，严禁逆势去打对手陷阱（[L48 · 07:28](https://www.youtube.com/watch?v=TegF3yYjnng&t=448s)）；双顶/双底及新极值重置计数后须重新等完整两腿（[V14 · 06:16](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=376s)–[06:42](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=402s)）。 |

![图 5 · 纯趋势高频陷阱对照（过冲后裸 2E / EMA 错侧伪 F2E / 回调未走完接飞刀 / EMA 横穿拥挤区 & 1.7R–1.8R 硬墙空间检）](../assets/diagrams/tw-trend-05-traps-and-overshoot.svg)

---

## 八、订单执行、止损纪律与 XAUUSD × Maven 跨市场适配校准

### 1. Thomas Wade 原片订单、止损与资金纪律

**【TW原片实证】** 以下六条纪律源自 L58、L59、L60 与实战新片，属于跨品种通用的底层执行原则：

1. **刚性 1-Tick 止损位**：全品种全周期统一，做多止损置于信号 K 线最低点外侧 1 tick，做空置于最高点外侧 1 tick（内包线与双 K 线入场放整个回调波段/Bar 1 外侧 1 tick）；**既不准向外拉宽扛单，也不准向内缩进 K 线中部被正常噪音扫出**（[L59 · 06:23](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=383s)、[L58 · 09:11](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=551s)、[L60 · 14:44](https://www.youtube.com/watch?v=JGULPdDOWbw&t=884s)）。
2. **超大信号 K 线四级处置（完整保留 L58 原序）**：当信号 K 线过大导致止损金额超标时，严禁违反上述 1-tick 规则缩窄止损，而是依次考虑：① **缩减合约手数**至舒适风险内；② 采用**限价单**向信号 K 线内部回退（L58 原话仅称 *"further back into a bar"*，[L58 · 09:46](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=586s)；L49 双 K 线入场原话称 *"few ticks back"*，[L49 · 43:48](https://www.youtube.com/watch?v=sat588vKgJw&t=2628s)，TW 全系列从未规定固定百分比，且须先等 1-tick 触发确认，[L58 · 18:49](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=1129s)）；③ 降级交易微型合约（ES → MES）；④ 直接**跳过该单**但在图上标注复盘（[L58 · 09:38](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=578s)）。
3. **止损单（Stop Order）vs. 限价单（Limit Order）权衡**：止损单永不踏空，但止损幅度偏大且可能滑点；先等 1-tick 触发再挂回撤限价单可压缩止损、提升达标率且无滑点，代价是容易踏空（如 [V08 · 07:08](https://www.youtube.com/watch?v=vHaDDLX9lOc&t=428s) 价格一跳未回踩导致限价单踏空，而止损单迅速成交止盈）。两者皆合法，依个人性格选定后须保持一致（[L58 · 18:40](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=1120s)）。
4. **踏空跑完目标立即撤单**：挂限价单未成交，一旦价格未接你上车便已走完原定剥头皮目标幅度（ES 原片示例为 10 ticks），必须**立刻撤单**，严禁留单等待后续回抽接盘（[L59 · 07:22](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=442s)）。
5. **提前离场的新手/进阶分界**：**新手严禁提前离场**，必须让单子完整触及止盈或止损以积累真实统计；仅进阶交易者在行情陷入盘整停滞 **1 小时（one hour）**仍无清晰方向时，才可在保本附近离场规避随机双向突破（[L58 · 10:19](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=619s)、[L58 · 10:58](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=658s)）。
6. **时段过滤、双向熔断与跨品种校准法**：
   - 避开开盘最初几分钟的波动尖刺（[V14 · 00:00](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=0s)）与收盘前最后 1 小时异动（[V13 · 11:17](https://www.youtube.com/watch?v=2jA4ACcDviE&t=677s)）；连亏 2 笔强制休息 15 分钟、当日第 3 笔亏损立即停盘、连胜 2–3 笔见好就收（[L58 · 06:14](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=374s)、[L58 · 07:02](https://www.youtube.com/watch?v=zOhx-tuXR4k&t=422s)）——与本系统 SOP 模块 1/2 高度一致。
   - **跨品种校准铁律（L60）**：价格行为规则在所有品种与周期上**无需做任何修改**，但绝对禁止交易低于 1 分钟的图表（[L60 · 03:35](https://www.youtube.com/watch?v=JGULPdDOWbw&t=215s)、[L60 · 10:52](https://www.youtube.com/watch?v=JGULPdDOWbw&t=652s)）；跨品种必须跨多日（或统计约 **100 笔**样本，[L59 · 05:49](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=349s)）测算高概率形态的平均信号 K 线尺寸（可辅以 ATR 指标），再据此校准止盈与风控（[L60 · 11:50](https://www.youtube.com/watch?v=JGULPdDOWbw&t=710s)）。同时强调错过标准高概率形态不下单本身也是交易错误，会破坏统计大数（[V09 · 22:55](https://www.youtube.com/watch?v=ObLZtYJ_sAg&t=1375s)）。

### 2. XAUUSD 2M × Maven 2-Step OMO 四大结构性适配原则

**【SOP v1.0既有锁定】+【跨市场适配·待盲测验证】** 将上述 TW 原典迁移至黄金现货 2M × Maven 环境时，必须正视四处本质差异，绝不照搬 ES 参数，也不臆造未经验证的阈值：

1. **固定手数 → 固定 0.5% 风险动态算手数**：TW 期货按固定张数下单导致超大棒风险暴增；本系统【SOP v1.0既有锁定】每笔风险严格固定为初始本金的 **0.5%（1R）**，故手数随止损距离自动反比缩放。因此超大 2M 信号 K 线的真正危害不是单笔亏损超标，而是**压缩前方至 15M/4H 硬墙的 R 倍数空间**——若测算后干净空间不足 **1.7R–1.8R**（SOP 契约 ③），直接放弃。
2. **期货 1 Tick → 黄金 Bid/Ask 浮动点差意识**：现货 XAUUSD 不存在固定 1 tick 跳动价位，且存在浮动点差与 Maven 贵金属 **$6/手**双边手续费。做多突破挂单（Ask 触发）、做空止损（Ask 触发）均须把点差纳入真实止损/入场距离，具体缓冲值依实测经纪商点差记录，**绝不编造固定美元常数**。
3. **~1:1 剥头皮 → 70% 1.7R–1.8R + 30% DTFX 21 EMA 实体追踪**：本系统不采用 TW 的 ~1:1 剥头皮与逐波段移损，而严格执行【SOP v1.0既有锁定】模块 6 的分仓出场与 21:00 强制清仓。这意味着过滤门槛必须**严于** TW 的 8-tick 剥头皮标准——宁可漏掉边际模糊单，也不把“只够跑 0.8R 的勉强单”放进 1.8R 系统。
4. **Maven Funded ≥ 150 秒持仓红线**：【SOP v1.0既有锁定】Funded 阶段每笔交易必须持仓满 **150 秒（2.5 分钟）**（考核期亦禁止超过 50% 交易持仓低于 60 秒）。在欧盘启动波动中，若 2M 信号 K 线极度狭窄，一方面容易被点差毛刺秒扫，另一方面极易在 150 秒内瞬间打完 1.8R 导致盈利作废。严格执行 SOP 契约 ② 定性法则：**遇极小信号 K 线或合格内包线，将止损外扩至整个 2M 回调波段外侧，或直接跳过**；具体最小 1R 警戒数值由下方盲测校准表实测定标。

### 3. 50 笔盲测校准参数表（待实测填入 · 严格遵循 L60 实证法）

**【跨市场适配·待盲测验证】** 依据 Thomas Wade 在 [L60 · 11:50](https://www.youtube.com/watch?v=JGULPdDOWbw&t=710s) 与 [L59 · 05:49](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=349s) 教授的跨品种多日/大样本信号棒统计方法论，以下 XAUUSD 2M 工程参数在正式接入 Maven 实盘前**严禁主观拍脑袋填写**，必须在 TradingView 遮挡右侧回放完成 50 笔纯合规盲测后，凭真实记录数据统计填入：

| 校准项 | 需在 50 笔盲测中记录的原始数据 | 校准目的与合规依据 | 校准后锁定值 |
| :--- | :--- | :--- | :--- |
| **1. XAUUSD 2M 合格信号棒均值** | 分时段（13:00–17:00 与 19:00–21:00）逐笔记录所有合规 2E/F2E 信号棒高-低幅度及对应 2M ATR 读数。 | 复刻 L60 信号棒均值/ATR 基准法，建立黄金 2M 正常波动标尺。 | **待 50 笔盲测实测填入** |
| **2. 极小信号棒最小 1R 下限** | 统计每笔从成交到触及 1.7R–1.8R 主仓止盈的实际持仓秒数，找出所有 < 150 秒完结样本的 1R 尺寸分布。 | 保障 Maven Funded ≥ 150 秒合规率接近 100%，并减少点差毛刺秒扫（SOP 契约 ②）。 | **待 50 笔盲测实测填入** |
| **3. 超大信号棒处置阈值** | 统计因信号棒过大导致前方硬墙空间 < 1.7R–1.8R 被否决的案例比例，对比直接跳过 vs. 1-tick 触发后限价回撤的表现。 | 实证确认 XAUUSD 2M 上突破止损单与触发后回撤限价单的期望差异（对齐 L58 权衡）。 | **待 50 笔盲测实测填入** |
| **4. 经纪商 Bid/Ask 点差外扩值** | 实录 Maven 模拟/实盘环境在 13:00–17:00 与 19:00–21:00 非新闻时段的 XAUUSD 常态点差与滑点。 | 精确替换期货 1-tick 外扩，确保回测与实盘期望一致。 | **待 50 笔盲测实测填入** |
| **5. 未成交限价单撤单距离** | 若盲测决定启用限价单，记录未成交后价格朝目标推进至何处再回抽时胜率显著恶化。 | 对应 [L59 · 07:22](https://www.youtube.com/watch?v=LCm3VvhkQxI&t=442s)“走完剥头皮目标即撤单”原则的 XAUUSD 实证版本。 | **待 50 笔盲测实测填入** |
| **6. 分结构 1.8R 实测胜率与期望** | 按盘前标签分别统计：顺势 2E、顺势 F2E、3 步反转 F2E/HL-LH、共振 BOPB、多触点 HL/LH（B 级）各自的 70% TP1 胜率与净 R。 | 实测验证本系统是否达标 SOP v1.0 准入门槛（总胜率 ≥ 50%、净期望 ≥ +0.25R/笔、最大连亏 ≤ 6 笔），并淘汰拖后腿子结构。 | **待 50 笔盲测实测填入** |

---

## 九、Thomas Wade 14 期纯趋势原片真实案例复盘（正反面与亏单全透明）

**【TW原片实证】** 以下 9 组案例全部精选自 14 期纯趋势实战新片（V01–V14），涵盖教科书胜单、3 组 TW 亲口自曝的实盘亏单，以及 1 组专门用于警醒 XAUUSD 1.8R 系统的“ES 险胜压力测试”。所有非口述图表视觉细节均不臆造，每一笔结果 100% 忠实于原片陈述：

| 案例编号与性质 | 原片与精确时间戳 | 盘面结构与 TW 实盘处理（原片画面示例） | 真实结果与给 2M XAUUSD 系统的核心启示 |
| :--- | :--- | :--- | :--- |
| **案例 01 · 正面对照**（顺势三滤网） | V01 [02:30](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=150s)–[05:25](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=325s) | 约 100 点大下跌通道内，对比三笔位置：① 等看涨逆势小通道破线+新高后做空（[02:55](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=175s)）；② 逆势通道内顺势 2ES 确认趋势线（[04:11](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=251s)）；③ 逆势通道未走完强抢 1ES（[05:01](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=301s)）。 | ①② 为高概率顺势胜单；③ 虽勉强未亏但被 TW 判定为低概率违规单。**启示**：宁等回调走完或标准 2E，绝不抢回调中的 1E。 |
| **案例 02 · 正面补位**（规则三 F2EL） | V01 [12:56](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=776s)–[15:01](https://www.youtube.com/watch?v=v5HqLD8kcRc&t=901s) | 下跌通道破线后预期测试新低，但反弹通道既未先完成破线+新高，也未给出顺势 2ES。TW 跳过 1E，等待并执行规则三：在 EMA 下方做逆势失败二次做多（F2EL）。 | 顺利测试新低并大幅续跌。**启示**：主通道破线待测新极值时，若无规则一与规则二，EMA 同侧的 F2E 是极强顺势补位武器。 |
| **案例 03 · 正面否决 + MTF 警告** | V02 [02:31](https://www.youtube.com/watch?v=aEYG2Kptufk&t=151s)–[03:45](https://www.youtube.com/watch?v=aEYG2Kptufk&t=225s) 与 [10:25](https://www.youtube.com/watch?v=aEYG2Kptufk&t=625s) | 2000T 主图原计划在日高挂限价做多，但切看 5M 图发现急推通道已完成破线+清晰两段新极值耗尽，立刻撤单；随后主图大阴跌破 EMA，在 EMA 处做 2ES 突破回踩空单。 | 空单快速完成剥头皮（Runner 被扫）。**双重启示**：大周期耗尽果断弃追，同时牢记本片结尾 [10:25](https://www.youtube.com/watch?v=aEYG2Kptufk&t=625s) 警告——大周期仅作滤网，切忌多图自我干扰。 |
| **案例 04 · 反面实盘亏单**（EMA 错侧 F2ES） | V02 [04:10](https://www.youtube.com/watch?v=aEYG2Kptufk&t=250s)–[05:00](https://www.youtube.com/watch?v=aEYG2Kptufk&t=300s) | TW 坦承连胜后产生“所向无敌”心态，在下跌通道刚破线仍预期新低、价格收在 EMA 下方且未获 EMA 托底时，顶着趋势线强行把形态当 F2ES 做多。 | **实盘止损被套**。**启示**：完美印证 SOP 契约 ① 与模块 2 双向熔断——连胜后最易手痒逆势，收盘在 EMA 错侧绝不碰反转多单。 |
| **案例 05 · 反面实盘亏单 + 纠错再入** | V05 [10:25](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=625s)–[11:17](https://www.youtube.com/watch?v=DVNSeqUS3Lc&t=677s) | 健康上升通道中，TW 明知短期下跌回调仍需创出新低，却提前赌强势不回趋势线而进场 2EL；被打损后迅速稳住心态，待价格真正触及主趋势线并完成新低尝试后重新入场。 | 第一笔**实盘止损**，第二笔触线合规单挽回获利。**启示**：哪怕大趋势很强，也必须尊重短期回调趋势线的破线+新低节奏。 |
| **案例 06 · 反面实盘亏单**（过冲后完美 2ES） | V07 [10:01](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=601s)–[11:40](https://www.youtube.com/watch?v=3xmV5IJIlTg&t=700s) | 下跌短通道已先发生向下过冲，TW 心里明知过冲大概率直接反转不再测新低，但随后价格回踩 EMA + 趋势线收出极度诱人的双顶看跌针棒 2ES，仍败给心理诱惑进场做空。 | **当日实盘亏单**，被专业资金直接拉爆。**启示**：形态再漂亮也抵不过结构否决——通道过冲后远离裸 2E。 |
| **案例 07 · 跨市场压力测试**（ES 险胜 ≠ 1.8R 胜单） | V04 [11:16](https://www.youtube.com/watch?v=d0aud04jpag&t=676s)–[13:47](https://www.youtube.com/watch?v=d0aud04jpag&t=827s) | 先跳过未触及 EMA 的十字星（[11:16](https://www.youtube.com/watch?v=d0aud04jpag&t=676s)），随后在更大通道下轨凭“1-tick 微阴实体 + 极长下影强买压”反转棒进多（[12:32](https://www.youtube.com/watch?v=d0aud04jpag&t=752s)–[12:57](https://www.youtube.com/watch?v=d0aud04jpag&t=777s)）。 | **如实还原结局**：TW 亲口承认仅以 **2 点（8 ticks）险险离场、仅多出 2 ticks 富余**（*"I barely managed to get out... two ticks left to spare... even though you can read it a little bit wrong"*，[12:57](https://www.youtube.com/watch?v=d0aud04jpag&t=777s)–[13:31](https://www.youtube.com/watch?v=d0aud04jpag&t=811s)）。**启示**：【跨市场适配·待盲测验证】此类 ES 勉强摸到 8 ticks 的微偏单，若放进 XAUUSD **1.8R** 系统几乎必成完整止损，绝不可因原片小赚而美化为稳健模板！ |
| **案例 08 · 教科书 MTR 反转 vs. 完结趋势陷阱** | V12 [05:26](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=326s)–[08:21](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=501s) | 4 触下跌大通道完成破线+新低后，先识别双重 KEP 2ES 为诱空陷阱（[05:51](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=351s)）；再指出收于 EMA 下方的 F2ES 非标准反转（[06:17](https://www.youtube.com/watch?v=dMkdZVtU-9o&t=377s)）；最终等双底二次测试新低 + 3 根大阳穿 EMA + 站稳 EMA 上方 F2ES 入场。 | 教科书级大级别趋势反转（MTR），留仓 Runner 一路持有至当日收盘。**启示**：本案例是 SOP 场景 A（刚入 15M 买区）最标准的 2M 反转执行样板。 |
| **案例 09 · 纯多头日实盘纪律与避坑全流程** | V14 [00:00](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=0s)–[06:42](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=402s) | 避开开盘尖刺后，两笔顺势 EMA 2EL 均完成剥头皮、Runner 保本后两单收工（其中第二笔 [02:55](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=175s)–[03:47](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=227s) 先缩小图表核验至前高空间充足）；盘后对比展示过滤实体离 EMA 过远（[04:35](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=275s)）、8.25 点超大棒（[05:01](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=301s)）、EMA 未穿入内部的多头上方 F2ES（[05:26](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=326s)）、4 棒回调后优选 F2ES（[05:50](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=350s)）及近似双顶计数重置坑（[06:16](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=376s)–[06:42](https://www.youtube.com/watch?v=to_I1-GmrMQ&t=402s)）。 | 两笔实盘全胜收工，完美展现“空间先检、大棒必弃、连胜停手”。**启示**：纪律性跳过不合格单与拿满两胜收手，正是保持长期正期望的核心。 |

---

## 十、2M 下单前防呆自检清单与站内核心课索引

### 1. 2M 实盘 / 盲测开仓前 8 项刚性自检（支持浏览器本地勾选保存）

- [ ] **上级权限放行（SOP 既有锁定）**：处于 13:00–17:00 或 19:00–21:00 窗口、无 ±15 分钟红标美元数据、未触发日内熔断、4H/15M 未撞未缓解硬墙、未处 3 浪老化/Dave 双顶底/震荡中轴。
- [ ] **双场景准确归类（SOP 契约 ①）**：明确当前属场景 A（刚入 15M 区域 → 只做三步反转 F2E / HL-LH，禁接逆向通道飞刀）或场景 B（2M 已顺 15M 站稳 EMA 同侧 → 主战 2E / F2E）。
- [ ] **三要素齐备无冲突（TW 原片实证）**：大结构方向一致无冲突；位于明确 KEP（21 EMA / 主趋势线 / 水平关键位）；非通道过冲后裸 2E，非主通道破线创新极值后追单，非走平横穿拥挤区。
- [ ] **回调与计数精确合规（TW 原片实证）**：逆势回调短通道已完成破线+新极值（或强 KEP 处的 Attempt 等效）；已核查是否存在新高/新低/双顶底计数重置；绝不做 1E 赌博与禁用的 Hidden 2E。
- [ ] **信号 K 线收盘定型且质量达标（TW 原片实证）**：已等 K 线倒计时走完收盘；符合 L49 Tier 1 / Tier 2（或 1t 微反向实体+极长顺向拒绝影线强反转棒），收盘在 21 EMA 正确一侧，剔除十字星与方向相反内包线。
- [ ] **止损安全与 Maven 150 秒防呆（SOP 契约 ②）**：常规单放信号棒外侧（含合理点差意识）；若遇极小棒或特例同向内包线，已按 L51 外扩至整个 2M 回调波段外侧或直接跳过，确保不轻易秒扫且兼容 ≥ 150 秒持仓。
- [ ] **挂单前 3 秒干净空间硬检（SOP 契约 ③）**：实测入场价至前方最近未缓解 15M / 4H 对侧墙，**净距离 ≥ 1.7R–1.8R**；不足即无条件放弃。
- [ ] **风控与盲测记录同步（SOP 既有锁定）**：按初始本金 **0.5%**（回撤达 -4% 则 0.25%）精准算手数，同步挂好硬止损与 70% 主仓 1.7R–1.8R 止盈；盲测期须在走 K 线前完成盘前记录与 A/B 分级。

### 2. 站内关联阅读与 Thomas Wade 精读路线

- **上级总纲**：[个人交易系统执行手册（SOP）](trading-system-sop.html) — 模块 1–4、模块 6 与 50 笔盲测协议唯一权威版本。
- **核心速通五讲（保留 v1.0 经典路径）**：
  1. [第 50 讲：如何精准“数入场”（一入、二入与重置铁律）](50-tw-how-to-count-entries.html)
  2. [第 51 讲：交易者唯一需要掌握的核心价格行为模型](51-tw-only-price-action-setup.html)
  3. [第 52 讲：两段式回调王牌入场模型精讲](52-tw-two-legged-pullback-master.html)
  4. [第 56 讲：如何精准交易趋势反转](56-tw-how-to-trade-reversals.html)
  5. [第 49 讲：精通 K 线形态与信号 K 线评级](49-tw-master-candlestick-patterns.html)
- **进阶纯趋势补强七讲**：[第 47 讲：新手总纲](47-tw-beginners-guide.html)、[第 48 讲：五大价格行为铁律](48-tw-five-price-action-rules.html)、[第 53 讲：趋势线画法与 45° 回归 EMA](53-tw-how-to-find-trendlines.html)、[第 54 讲：趋势线动量变化与过冲](54-tw-trendline-momentum-change.html)、[第 58 讲：剥头皮资金管理与风控](58-tw-scalping-money-management.html)、[第 59 讲：市场规则全景复盘](59-tw-market-rules-full-review.html)、[第 60 讲：跨品种图表与目标校准法](60-tw-best-chart-for-trading.html)。
- **震荡边界参考（仅读边界定义，不采纳震荡逆势战术）**：[第 55 讲：震荡区间步步精讲](55-tw-trading-ranges-step-by-step.html)、[第 57 讲：识别陷阱实战](57-tw-spot-traps.html)。
