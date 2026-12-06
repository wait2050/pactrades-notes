# PacTRADES 交易笔记

系统化整理 [PacTRADES](https://www.youtube.com/@PacTRADES)、[Stoic Trader](https://www.youtube.com/@StoicTrader) 与 [HigherLowsTrader](https://www.youtube.com/@HigherLowsTrader) 共 29 部视频精讲及 1 篇全系列串通总览（全站共 30 页）的中文静态知识库：

- **体系总览（`00`）**：全系列 28 部视频路线图与系统串联
- **PacTRADES 核心九讲（`01`–`09`）**：市场结构、嵌套供需区、50% 回补法则、价格叙事、区间识别、入场模型与交易管理
- **Stoic Trader 完整策略与 SBS 模型（`10`–`11`）**：市场本质到分形执行完整策略串联，以及 Swing Breakout Sequence（SBS）交易模型深度拆解
- **PacTRADES NQ 实战复盘（`12`–`26`）**：15 集 NQ 期货日内复盘，涵盖 NFP、FOMC、Seek & Destroy、假 MSS 识别与历史新高日处理
- **PacTRADES CYOE 数据与系统构建（`27`–`28`）**：创建交易基线（Baseline）与统计数据解读

在线阅读：<https://wait2050.github.io/pactrades-notes/>

## 目录结构

```text
pactrades-notes/
├── index.html          # 分组目录首页（支持实时关键词检索、空分组自动隐藏与深浅色主题切换）
├── pages/              # 各讲独立阅读页（由 scripts/build_site.py 编译生成，共 29 页）
├── notes/              # Markdown 课程笔记源文件（00-overview + 01..28，共 29 篇）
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
