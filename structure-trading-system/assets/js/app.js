(function () {
  'use strict';

  var THEME_KEY = 'sts-theme-v1';
  var SIDEBAR_KEY = 'sts-sidebar-collapsed-v1';
  var WIDE_KEY = 'sts-wide-reading-v1';
  var SCORECARD_KEY = 'sts-scorecard-state-v1';

  /* ---------- Theme Toggle ---------- */
  function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    var btn = document.getElementById('themeToggle');
    if (btn) {
      btn.textContent = theme === 'dark' ? '☀ 浅色纸面' : '☾ 深色夜读';
      btn.setAttribute('aria-label', theme === 'dark' ? '切换浅色主题' : '切换深色主题');
    }
  }

  var savedTheme = null;
  try { savedTheme = localStorage.getItem(THEME_KEY); } catch (e) {}
  applyTheme(savedTheme === 'dark' ? 'dark' : 'light');

  var themeBtn = document.getElementById('themeToggle');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      applyTheme(next);
      try { localStorage.setItem(THEME_KEY, next); } catch (e) {}
    });
  }

  /* ---------- Sidebar & Reading Width ---------- */
  var navBtn = document.getElementById('navToggle');
  if (navBtn) {
    try {
      if (window.innerWidth > 880 && localStorage.getItem(SIDEBAR_KEY) === '1') {
        document.body.classList.add('sidebar-collapsed');
      }
    } catch (e) {}

    navBtn.addEventListener('click', function () {
      if (window.innerWidth <= 880) {
        document.body.classList.toggle('mobile-nav-open');
      } else {
        document.body.classList.toggle('sidebar-collapsed');
        try {
          localStorage.setItem(SIDEBAR_KEY, document.body.classList.contains('sidebar-collapsed') ? '1' : '0');
        } catch (e) {}
      }
    });
  }

  var wideBtn = document.getElementById('wideToggle');
  if (wideBtn) {
    try {
      if (localStorage.getItem(WIDE_KEY) === '1') {
        document.body.classList.add('wide-reading');
        wideBtn.textContent = '标准栏宽';
      }
    } catch (e) {}

    wideBtn.addEventListener('click', function () {
      var isWide = document.body.classList.toggle('wide-reading');
      wideBtn.textContent = isWide ? '标准栏宽' : '宽屏阅读';
      try { localStorage.setItem(WIDE_KEY, isWide ? '1' : '0'); } catch (e) {}
    });
  }

  /* ---------- Reading Progress & Active TOC ---------- */
  var progressBar = document.getElementById('progressBar');
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.page-toc-list a'));
  var headings = tocLinks.map(function (a) {
    var id = a.getAttribute('href').replace(/^#/, '');
    return document.getElementById(id);
  }).filter(Boolean);

  function updateScrollState() {
    if (progressBar) {
      var docH = document.documentElement.scrollHeight - window.innerHeight;
      var pct = docH > 0 ? Math.min(100, Math.max(0, (window.scrollY / docH) * 100)) : 0;
      progressBar.style.width = pct.toFixed(1) + '%';
    }
    if (headings.length) {
      var activeIdx = 0;
      var offset = 110;
      for (var i = 0; i < headings.length; i++) {
        if (headings[i].getBoundingClientRect().top <= offset) {
          activeIdx = i;
        }
      }
      tocLinks.forEach(function (a, idx) {
        a.classList.toggle('active', idx === activeIdx);
      });
    }
  }

  window.addEventListener('scroll', updateScrollState, { passive: true });
  updateScrollState();

  /* ---------- SVG Diagram Lightbox ---------- */
  var lightbox = document.getElementById('diagramLightbox');
  var lbTitle = document.getElementById('lightboxTitle');
  var lbBody = document.getElementById('lightboxBody');
  var lbClose = document.getElementById('lightboxClose');

  function openLightbox(plate) {
    if (!lightbox || !lbBody) return;
    var svg = plate.querySelector('.diagram-stage svg');
    var cap = plate.querySelector('.diagram-caption');
    if (!svg) return;
    lbBody.innerHTML = '';
    lbBody.appendChild(svg.cloneNode(true));
    if (lbTitle) lbTitle.textContent = cap ? cap.textContent : '矢量图解放大查看';
    lightbox.classList.add('open');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    if (!lightbox) return;
    lightbox.classList.remove('open');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('.diagram-plate').forEach(function (plate) {
    var stage = plate.querySelector('.diagram-stage');
    var zbtn = plate.querySelector('.diagram-zoom-btn');
    if (stage) stage.addEventListener('click', function () { openLightbox(plate); });
    if (zbtn) zbtn.addEventListener('click', function () { openLightbox(plate); });
  });

  if (lbClose) lbClose.addEventListener('click', closeLightbox);
  if (lightbox) {
    lightbox.addEventListener('click', function (e) {
      if (e.target === lightbox) closeLightbox();
    });
  }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeLightbox();
  });

  /* ---------- Persistent Markdown Task Checkboxes ---------- */
  var pageSlug = document.body.getAttribute('data-slug') || 'page';
  document.querySelectorAll('.task-item input[type="checkbox"]').forEach(function (cb, idx) {
    var key = 'sts-task-' + pageSlug + '-' + idx;
    try {
      if (localStorage.getItem(key) === '1') {
        cb.checked = true;
        cb.closest('.task-item').classList.add('checked');
      }
    } catch (e) {}
    cb.addEventListener('change', function () {
      cb.closest('.task-item').classList.toggle('checked', cb.checked);
      try { localStorage.setItem(key, cb.checked ? '1' : '0'); } catch (e) {}
    });
  });

  /* ---------- Home Full-Text Search ---------- */
  var searchInput = document.getElementById('siteSearch');
  var searchResults = document.getElementById('searchResults');
  if (searchInput && searchResults && Array.isArray(window.STS_SEARCH_INDEX)) {
    function escapeHtml(s) {
      return s.replace(/[&<>"']/g, function (c) {
        return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c];
      });
    }
    searchInput.addEventListener('input', function () {
      var q = searchInput.value.trim().toLowerCase();
      if (!q) {
        searchResults.innerHTML = '';
        searchResults.classList.remove('visible');
        return;
      }
      var hits = [];
      window.STS_SEARCH_INDEX.forEach(function (item) {
        var hay = (item.title + ' ' + item.subtitle + ' ' + item.text).toLowerCase();
        var pos = hay.indexOf(q);
        if (pos !== -1) {
          var textPos = item.text.toLowerCase().indexOf(q);
          var start = Math.max(0, textPos - 42);
          var raw = textPos !== -1 ? item.text.slice(start, start + 135) : item.subtitle;
          var esc = escapeHtml(raw);
          var re = new RegExp('(' + q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig');
          var snippet = (start > 0 ? '…' : '') + esc.replace(re, '<mark>$1</mark>') + '…';
          hits.push({ url: item.url, num: item.num, title: item.title, snippet: snippet });
        }
      });

      if (!hits.length) {
        searchResults.innerHTML = '<div class="search-hit"><div class="search-hit-title">未找到匹配内容</div><div class="search-hit-snippet">试试搜索：实体收盘、受保护防线、30、50、70、波段寿命、诱饵、扫后三底牌、主观判断、保本、固定盈亏比</div></div>';
      } else {
        searchResults.innerHTML = hits.slice(0, 8).map(function (h) {
          return '<a class="search-hit" href="' + h.url + '">' +
            '<div class="search-hit-title">' + h.num + ' · ' + escapeHtml(h.title) + '</div>' +
            '<div class="search-hit-snippet">' + h.snippet + '</div>' +
            '</a>';
        }).join('');
      }
      searchResults.classList.add('visible');
    });
  }

  /* ---------- Interactive Live Scorecard (Chapter 09) ---------- */
  var scRoot = document.getElementById('liveScorecard');
  if (scRoot) {
    var objBoxes = Array.prototype.slice.call(scRoot.querySelectorAll('input[data-group="obj"]'));
    var vetoBoxes = Array.prototype.slice.call(scRoot.querySelectorAll('input[data-group="veto"]'));
    var subBoxes = Array.prototype.slice.call(scRoot.querySelectorAll('input[data-group="sub"]'));
    var verdictBox = document.getElementById('scVerdict');
    var verdictBadge = document.getElementById('scVerdictBadge');
    var verdictDesc = document.getElementById('scVerdictDesc');
    var verdictMetrics = document.getElementById('scVerdictMetrics');
    var resetBtn = document.getElementById('scResetBtn');

    function saveScorecard() {
      var state = {};
      scRoot.querySelectorAll('input[type="checkbox"]').forEach(function (cb) {
        state[cb.id] = cb.checked;
      });
      try { localStorage.setItem(SCORECARD_KEY, JSON.stringify(state)); } catch (e) {}
    }

    function loadScorecard() {
      try {
        var raw = localStorage.getItem(SCORECARD_KEY);
        if (!raw) return;
        var state = JSON.parse(raw);
        Object.keys(state).forEach(function (id) {
          var el = document.getElementById(id);
          if (el) el.checked = !!state[id];
        });
      } catch (e) {}
    }

    function evaluateScorecard() {
      var objCount = objBoxes.filter(function (b) { return b.checked; }).length;
      var vetoCount = vetoBoxes.filter(function (b) { return b.checked; }).length;
      var subCount = subBoxes.filter(function (b) { return b.checked; }).length;

      verdictBox.className = 'sc-verdict';
      verdictMetrics.innerHTML =
        '客观红线：' + objCount + ' / ' + objBoxes.length +
        ' &nbsp;|&nbsp; 一票否决：' + vetoCount +
        ' &nbsp;|&nbsp; 主观成色：' + subCount + ' / ' + subBoxes.length;

      if (vetoCount > 0) {
        verdictBox.classList.add('grade-no');
        verdictBadge.textContent = '红灯 · 立即空仓放弃（触发一票否决）';
        verdictDesc.textContent = '盘面已命中高危否决红线，此时任何小周期信号都大概率是诱捕噪音。移开鼠标，保存情绪与本金。';
      } else if (objCount < objBoxes.length) {
        verdictBox.classList.add('grade-no');
        verdictBadge.textContent = '黄灯 · 客观框架未就绪（继续等待）';
        verdictDesc.textContent = '四条客观前提缺一不可。客观铁轨还没对齐前，不要用主观感觉替市场提前找理由。';
      } else if (subCount >= 5) {
        verdictBox.classList.add('grade-aplus');
        verdictBadge.textContent = 'A+ 级优选机会 · 按标准 1R 果断执行';
        verdictDesc.textContent = '客观框架完全成立，且主观六维读盘成色极高（≥ 5 分）。锁定硬止损与预设出场，下单后启动 15 分钟离屏防微操。';
      } else if (subCount >= 3) {
        verdictBox.classList.add('grade-b');
        verdictBadge.textContent = 'B 级中等成色 · 要求更强确认或轻仓/降目标';
        verdictDesc.textContent = '框架合格但盘面略有瑕疵（3–4 分）。拒绝直接限价挂单，强制等待小周期二次确认，或仅瞄准第一安全目标落袋。';
      } else {
        verdictBox.classList.add('grade-no');
        verdictBadge.textContent = 'C 级低质局 · 主动过滤空仓';
        verdictDesc.textContent = '虽然勉强擦边客观框架，但主观成色不足（≤ 2 分）。把子弹留给一眼看清的局，主动放弃就是职业优势。';
      }
    }

    loadScorecard();
    evaluateScorecard();

    scRoot.querySelectorAll('input[type="checkbox"]').forEach(function (cb) {
      cb.addEventListener('change', function () {
        saveScorecard();
        evaluateScorecard();
      });
    });

    if (resetBtn) {
      resetBtn.addEventListener('click', function () {
        scRoot.querySelectorAll('input[type="checkbox"]').forEach(function (cb) { cb.checked = false; });
        saveScorecard();
        evaluateScorecard();
      });
    }
  }
})();
