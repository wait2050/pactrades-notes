# PacTRADES 交易笔记

系统化整理 [PacTRADES](https://www.youtube.com/@PacTRADES) 核心交易课程（第 01–09 讲）与 [Stoic Trader](https://www.youtube.com/watch?v=fqdHO3_v0BU) 完整策略串联教程（第 10 讲）的中文静态知识库。

在线阅读：<https://wait2050.github.io/pactrades-notes/>

## 目录结构

```text
pactrades-notes/
├── index.html          # 目录首页（支持实时关键词检索与深浅色主题切换）
├── pages/              # 各讲独立阅读页（由 scripts/build_site.py 编译生成）
├── notes/              # Markdown 课程笔记源文件（00-overview + 01..10）
├── assets/
│   ├── css/style.css   # 书卷式双栏排版样式
│   ├── js/app.js       # 主题切换、目录滚动高亮、检索过滤与图片灯箱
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
