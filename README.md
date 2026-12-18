# PacTRADES 交易笔记

系统化整理 [PacTRADES](https://www.youtube.com/@PacTRADES)、[Stoic Trader](https://www.youtube.com/@StoicTrader)、[HigherLowsTrader](https://www.youtube.com/@HigherLowsTrader)、[Photon Trading](https://www.youtube.com/@PhotonTrading)、[Strange Labs](https://www.youtube.com/@strangestoic) 与 [Thomas Wade](https://www.youtube.com/@ThomasWade) 共 60 部视频精讲及 1 篇全系列串通总览（全站共 61 页）的中文静态知识库：

- **体系总览（`00`）**：全系列 60 部视频路线图与系统串联
- **PacTRADES 核心九讲（`01`–`09`）**：市场结构、嵌套供需区、50% 回补法则、价格叙事、区间识别、入场模型与交易管理
- **Stoic Trader 完整策略与 SBS 模型（`10`–`11`、`29`）**：市场本质到分形执行完整策略串联、Swing Breakout Sequence（SBS）交易模型深度拆解，以及 DTFX 核心入场模型还原
- **PacTRADES NQ 实战复盘（`12`–`26`）**：15 集 NQ 期货日内复盘，涵盖 NFP、FOMC、Seek & Destroy、假 MSS 识别与历史新高日处理
- **PacTRADES CYOE 数据与系统构建（`27`–`28`）**：创建交易基线（Baseline）与统计数据解读
- **HigherLowsTrader 配套基础课（`30`–`37`）**：8 集从订单簿供需、有效高低点与多周期结构到盘面叙事、三大价格预期、追踪止损与 500 笔心智复盘日志
- **Photon Trading 配套基础课（`38`–`45`）**：8 集全机械化 SMC 框架，覆盖摆动/内部/分形三层结构与 iBOS、四象限评级、溢折价定价、机构供需八大标准、流动性诱导与固定 R 每日实战流程
- **Strange Labs · DTFX 衍生策略（`46`）**：加强版三段论（Power of Three）高胜率趋势延续模型、A/B/C 三周期协同与三大过滤条件
- **Thomas Wade 价格行为系统课核心精讲（`47`–`60`）**：精选官方 56 期新手合集中最核心的 14 期主干课程（逾 20.7 万中文字 + 125 张 1080p 原片图表截图），覆盖五大铁律、Tier I–IV 信号 K 线、机械数腿、两段式回调（2EL/2ES）、趋势线与通道过冲、震荡假突破、三大反转铁律、陷阱猎杀、1:1 + Runner 剥头皮资金管理、双交易日全盘复盘与 Tick 图五步校准法

在线阅读：<https://wait2050.github.io/pactrades-notes/>

## 目录结构

```text
pactrades-notes/
├── index.html          # 分组目录首页（支持实时关键词检索、空分组自动隐藏与深浅色主题切换）
├── pages/              # 各讲独立阅读页（由 scripts/build_site.py 编译生成，共 61 页）
├── notes/              # Markdown 课程笔记源文件（00-overview + 01..60，共 61 篇）
├── assets/
│   ├── css/style.css   # 书卷式双栏排版样式
│   ├── js/app.js       # 主题切换、目录滚动高亮、分组检索过滤与图片灯箱
│   ├── frames/         # 原片高清图表关键帧截图
│   └── favicon.svg
└── scripts/
    └── build_site.py   # 零第三方依赖的 Python 静态站点构建脚本
```

## 本地构建与预览

```bash
python3 scripts/build_site.py
python3 -m http.server 8000
```

随后在浏览器访问 `http://localhost:8000`。

## License

[MIT](LICENSE) © 2026 wait2050
