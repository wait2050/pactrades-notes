(function () {
  "use strict";

  var THEME_KEY = "pactrades-theme";
  var root = document.documentElement;

  var SUN_ICON =
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>';
  var MOON_ICON =
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';

  function getTheme() {
    return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
  }

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    try {
      localStorage.setItem(THEME_KEY, theme);
    } catch (_) {}

    var buttons = document.querySelectorAll("[data-theme-toggle]");
    buttons.forEach(function (btn) {
      var isDark = theme === "dark";
      btn.setAttribute("aria-label", isDark ? "切换到浅色主题" : "切换到深色主题");
      btn.innerHTML =
        (isDark ? SUN_ICON : MOON_ICON) +
        "<span>" +
        (isDark ? "浅色" : "深色") +
        "</span>";
    });
  }

  function initTheme() {
    applyTheme(getTheme());
    document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        applyTheme(getTheme() === "dark" ? "light" : "dark");
      });
    });
  }

  /* ------------------------------------------------------------------------
     Mobile Sidebar Drawer
     ------------------------------------------------------------------------ */
  function initMobileDrawer() {
    var sidebar = document.getElementById("sidebar");
    var backdrop = document.getElementById("sidebar-backdrop");
    var toggleBtn = document.getElementById("mobile-menu-btn");
    if (!sidebar || !backdrop || !toggleBtn) return;

    function setOpen(open) {
      sidebar.classList.toggle("is-open", open);
      backdrop.classList.toggle("is-open", open);
      toggleBtn.setAttribute("aria-expanded", open ? "true" : "false");
    }

    toggleBtn.addEventListener("click", function () {
      setOpen(!sidebar.classList.contains("is-open"));
    });

    backdrop.addEventListener("click", function () {
      setOpen(false);
    });

    sidebar.querySelectorAll(".toc-link").forEach(function (link) {
      link.addEventListener("click", function () {
        if (window.innerWidth <= 900) {
          setOpen(false);
        }
      });
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && sidebar.classList.contains("is-open")) {
        setOpen(false);
      }
    });
  }

  /* ------------------------------------------------------------------------
     Scroll-Spy TOC for H2 Headings
     ------------------------------------------------------------------------ */
  function initScrollSpy() {
    var links = Array.prototype.slice.call(
      document.querySelectorAll(".toc-link")
    );
    if (!links.length) return;

    var sections = links
      .map(function (link) {
        var id = link.getAttribute("href").slice(1);
        return document.getElementById(id);
      })
      .filter(Boolean);

    if (!sections.length) return;

    function setActive(id) {
      links.forEach(function (link) {
        var match = link.getAttribute("href") === "#" + id;
        link.classList.toggle("is-active", match);
      });
    }

    function updateOnScroll() {
      var offset = window.innerWidth <= 900 ? 100 : 80;
      var current = sections[0];
      for (var i = 0; i < sections.length; i++) {
        var rect = sections[i].getBoundingClientRect();
        if (rect.top <= offset) {
          current = sections[i];
        } else {
          break;
        }
      }
      if (window.innerHeight + window.scrollY >= document.body.scrollHeight - 40) {
        current = sections[sections.length - 1];
      }
      if (current) {
        setActive(current.id);
      }
    }

    var ticking = false;
    window.addEventListener(
      "scroll",
      function () {
        if (!ticking) {
          window.requestAnimationFrame(function () {
            updateOnScroll();
            ticking = false;
          });
          ticking = true;
        }
      },
      { passive: true }
    );

    updateOnScroll();
  }

  /* ------------------------------------------------------------------------
     Image Lightbox (Click to open, ESC or click to close)
     ------------------------------------------------------------------------ */
  function initLightbox() {
    var figures = document.querySelectorAll(".article-figure img");
    var lightbox = document.getElementById("lightbox");
    if (!figures.length || !lightbox) return;

    var lbImg = lightbox.querySelector(".lightbox-img");
    var lbCaption = lightbox.querySelector(".lightbox-caption");
    var lbClose = lightbox.querySelector(".lightbox-close");

    function openLightbox(img) {
      lbImg.src = img.currentSrc || img.src;
      lbImg.alt = img.alt || "";

      var captionText = img.getAttribute("data-caption") || img.alt || "";
      var videoUrl = img.getAttribute("data-video-url");
      var mmss = img.getAttribute("data-mmss");

      lbCaption.textContent = "";
      if (captionText) {
        lbCaption.appendChild(document.createTextNode(captionText));
      }
      if (videoUrl && mmss) {
        lbCaption.appendChild(document.createTextNode(" · "));
        var a = document.createElement("a");
        a.href = videoUrl;
        a.target = "_blank";
        a.rel = "noopener noreferrer";
        a.textContent = "▶ 跳转原片 " + mmss;
        lbCaption.appendChild(a);
      }

      lightbox.hidden = false;
      lightbox.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
    }

    function closeLightbox() {
      if (lightbox.hidden) return;
      lightbox.hidden = true;
      lightbox.setAttribute("aria-hidden", "true");
      lbImg.src = "";
      document.body.style.overflow = "";
    }

    figures.forEach(function (img) {
      img.addEventListener("click", function () {
        openLightbox(img);
      });
    });

    lightbox.addEventListener("click", function (e) {
      if (e.target === lightbox || e.target === lbClose) {
        closeLightbox();
      }
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !lightbox.hidden) {
        closeLightbox();
      }
    });
  }

  /* ------------------------------------------------------------------------
     Index Page Live Search Filter
     ------------------------------------------------------------------------ */
  function initSearch() {
    var input = document.getElementById("lesson-search");
    var container = document.getElementById("lesson-groups") || document.getElementById("lesson-list");
    var status = document.getElementById("search-status");
    var emptyMsg = document.getElementById("empty-search");
    if (!input || !container) return;

    var groups = Array.prototype.slice.call(container.querySelectorAll(".lesson-group"));
    var items = Array.prototype.slice.call(container.querySelectorAll(".lesson-item"));
    var total = items.length;

    function filter() {
      var q = input.value.trim().toLowerCase();
      var visible = 0;

      items.forEach(function (item) {
        var hay = (item.getAttribute("data-search") || "").toLowerCase();
        var match = !q || hay.indexOf(q) !== -1;
        item.hidden = !match;
        if (match) visible++;
      });

      groups.forEach(function (group) {
        var groupItems = group.querySelectorAll(".lesson-item");
        var hasVisible = false;
        for (var i = 0; i < groupItems.length; i++) {
          if (!groupItems[i].hidden) {
            hasVisible = true;
            break;
          }
        }
        group.hidden = !hasVisible;
      });

      if (status) {
        status.textContent = q
          ? "匹配 " + visible + " / " + total + " 篇笔记"
          : "";
      }
      if (emptyMsg) {
        emptyMsg.hidden = visible > 0;
      }
    }

    input.addEventListener("input", filter);
  }

  /* ------------------------------------------------------------------------
     Checklist Persistence (per-page localStorage)
     ------------------------------------------------------------------------ */
  function initChecklists() {
    var slug = document.body.getAttribute("data-slug");
    var inputs = document.querySelectorAll(".check-input");
    if (!slug || !inputs.length) return;

    var key = "pactrades-check-" + slug;
    var saved = {};
    try {
      saved = JSON.parse(localStorage.getItem(key) || "{}") || {};
    } catch (_) {
      saved = {};
    }

    inputs.forEach(function (input, idx) {
      if (saved[idx]) {
        input.checked = true;
      }
      input.addEventListener("change", function () {
        saved[idx] = input.checked;
        try {
          localStorage.setItem(key, JSON.stringify(saved));
        } catch (_) {}
      });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initTheme();
    initMobileDrawer();
    initScrollSpy();
    initLightbox();
    initSearch();
    initChecklists();
  });
})();
