/* OpenStax Principles of Economics 3e (ZH) — Offline-capable Interactive Web Ebook JS */
(function () {
  'use strict';

  const STORAGE_THEME = 'econ3e_theme';
  const STORAGE_BILINGUAL = 'econ3e_bilingual';
  const STORAGE_FONTSIZE = 'econ3e_fontsize';
  const STORAGE_SIDEBAR = 'econ3e_sidebar';

  const htmlEl = document.documentElement;
  const bodyEl = document.body;

  // ==================== 1. Theme Toggle ====================
  function applyTheme(theme) {
    htmlEl.setAttribute('data-theme', theme);
    const btn = document.getElementById('btn-theme');
    if (btn) {
      btn.textContent = theme === 'dark' ? '☀ 浅色' : '☾ 深色';
      btn.setAttribute('aria-label', theme === 'dark' ? '切换浅色主题' : '切换深色主题');
    }
  }

  const savedTheme = localStorage.getItem(STORAGE_THEME);
  const initialTheme = savedTheme || (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  applyTheme(initialTheme);

  const themeBtn = document.getElementById('btn-theme');
  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const next = htmlEl.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      localStorage.setItem(STORAGE_THEME, next);
      applyTheme(next);
    });
  }

  // ==================== 2. Font Size Controls ====================
  let currentFontSize = parseFloat(localStorage.getItem(STORAGE_FONTSIZE) || '16.5');
  function applyFontSize(px) {
    currentFontSize = Math.max(13.5, Math.min(22, px));
    htmlEl.style.setProperty('--font-size-base', currentFontSize + 'px');
    localStorage.setItem(STORAGE_FONTSIZE, String(currentFontSize));
  }
  applyFontSize(currentFontSize);

  const fontDec = document.getElementById('btn-font-dec');
  const fontInc = document.getElementById('btn-font-inc');
  if (fontDec) fontDec.addEventListener('click', () => applyFontSize(currentFontSize - 1));
  if (fontInc) fontInc.addEventListener('click', () => applyFontSize(currentFontSize + 1));

  // ==================== 3. Sidebar Toggle ====================
  const sidebarBtn = document.getElementById('btn-sidebar');
  if (window.innerWidth > 960 && localStorage.getItem(STORAGE_SIDEBAR) === 'collapsed') {
    bodyEl.classList.add('sidebar-collapsed');
  }
  if (sidebarBtn) {
    sidebarBtn.addEventListener('click', () => {
      if (window.innerWidth <= 960) {
        bodyEl.classList.toggle('sidebar-open-mobile');
      } else {
        const collapsed = bodyEl.classList.toggle('sidebar-collapsed');
        localStorage.setItem(STORAGE_SIDEBAR, collapsed ? 'collapsed' : 'open');
      }
    });
  }

  // Scroll active TOC item into view smoothly
  const activeToc = document.querySelector('.toc-module-link.active');
  if (activeToc) {
    const details = activeToc.closest('details.toc-chapter');
    if (details) details.open = true;
    try {
      activeToc.scrollIntoView({ block: 'center', behavior: 'instant' });
    } catch (_) {}
  }

  // ==================== 4. Bilingual EN/ZH Switcher ====================
  const bilingualBtn = document.getElementById('btn-bilingual');
  function applyBilingual(enabled) {
    bodyEl.classList.toggle('mode-bilingual', enabled);
    if (bilingualBtn) {
      bilingualBtn.classList.toggle('active', enabled);
      bilingualBtn.textContent = enabled ? '中英对照 ✓' : '纯中文 / 对照';
      bilingualBtn.setAttribute('aria-pressed', String(enabled));
    }
  }
  const hasBilingualContent = Boolean(document.querySelector('.bilingual-row .col-en'));
  if (hasBilingualContent) {
    applyBilingual(localStorage.getItem(STORAGE_BILINGUAL) === '1');
  } else if (bilingualBtn) {
    bilingualBtn.style.display = 'none';
  }
  if (bilingualBtn) {
    bilingualBtn.addEventListener('click', () => {
      const next = !bodyEl.classList.contains('mode-bilingual');
      localStorage.setItem(STORAGE_BILINGUAL, next ? '1' : '0');
      applyBilingual(next);
    });
  }

  // ==================== 5. L2 Chinese SVG / Original EN Figure Toggle ====================
  document.addEventListener('click', (e) => {
    const btn = e.target.closest('.fig-toggle-btn');
    if (!btn) return;
    const figure = btn.closest('figure');
    if (!figure) return;
    const img = figure.querySelector('img[data-zh-src][data-en-src]');
    if (!img) return;
    const badge = figure.querySelector('.figure-badge');
    const curMode = btn.getAttribute('data-mode') || 'zh';
    if (curMode === 'zh') {
      img.src = img.getAttribute('data-en-src');
      img.setAttribute('data-fig-lang', 'en');
      btn.setAttribute('data-mode', 'en');
      btn.textContent = '切回中文矢量图';
      if (badge) badge.textContent = 'OpenStax 英文原图';
    } else {
      img.src = img.getAttribute('data-zh-src');
      img.setAttribute('data-fig-lang', 'zh');
      btn.setAttribute('data-mode', 'zh');
      btn.textContent = '切换英文原图';
      if (badge) badge.textContent = '中文矢量重绘图';
    }
  });

  // ==================== 6. Hover Glossary Tooltips ====================
  const glossaryMap = window.__ECON_GLOSSARY__ || {};
  const tooltip = document.createElement('div');
  tooltip.className = 'glossary-tooltip';
  tooltip.setAttribute('role', 'tooltip');
  document.body.appendChild(tooltip);

  const DOMAIN_LABELS = {
    micro: '微观经济学',
    macro: '宏观经济学',
    international: '国际经济学',
    general: '经济学基础',
    finance: '金融市场',
    public: '公共经济学',
  };

  function lookupTerm(rawKey) {
    if (!rawKey) return null;
    const key = rawKey.trim().toLowerCase();
    if (glossaryMap[key]) return glossaryMap[key];
    // Plural fallback
    if (key.endsWith('ies') && glossaryMap[key.slice(0, -3) + 'y']) return glossaryMap[key.slice(0, -3) + 'y'];
    if (key.endsWith('es') && glossaryMap[key.slice(0, -2)]) return glossaryMap[key.slice(0, -2)];
    if (key.endsWith('s') && glossaryMap[key.slice(0, -1)]) return glossaryMap[key.slice(0, -1)];
    return null;
  }

  let hideTimer = null;
  function showTooltipFor(el) {
    clearTimeout(hideTimer);
    const dataEn = el.getAttribute('data-en') || el.textContent || '';
    const entry = lookupTerm(dataEn);
    const zh = entry ? entry.zh : el.textContent.trim();
    const en = entry ? entry.en : dataEn;
    const def = entry && entry.def ? entry.def : '核心经济学概念（详见文末术语表或全书双语术语表）。';
    const domain = entry && entry.domain ? (DOMAIN_LABELS[entry.domain] || entry.domain) : '';

    tooltip.innerHTML =
      '<div class="gt-head">' +
        '<span class="gt-zh">' + escapeHtml(zh) + '</span>' +
        (domain ? '<span class="gt-domain">' + escapeHtml(domain) + '</span>' : '') +
      '</div>' +
      '<div class="gt-en">' + escapeHtml(en) + '</div>' +
      '<div class="gt-def">' + escapeHtml(def) + '</div>';

    tooltip.classList.add('visible');
    const rect = el.getBoundingClientRect();
    const tipRect = tooltip.getBoundingClientRect();
    let top = rect.bottom + 8;
    if (top + tipRect.height > window.innerHeight - 12) {
      top = Math.max(12, rect.top - tipRect.height - 8);
    }
    let left = rect.left;
    if (left + tipRect.width > window.innerWidth - 12) {
      left = Math.max(12, window.innerWidth - tipRect.width - 12);
    }
    tooltip.style.top = top + 'px';
    tooltip.style.left = left + 'px';
  }

  function scheduleHideTooltip() {
    clearTimeout(hideTimer);
    hideTimer = setTimeout(() => tooltip.classList.remove('visible'), 180);
  }

  document.querySelectorAll('.term[data-en]').forEach((el) => {
    el.setAttribute('tabindex', '0');
    el.addEventListener('mouseenter', () => showTooltipFor(el));
    el.addEventListener('focus', () => showTooltipFor(el));
    el.addEventListener('mouseleave', scheduleHideTooltip);
    el.addEventListener('blur', scheduleHideTooltip);
    el.addEventListener('click', (ev) => {
      ev.stopPropagation();
      showTooltipFor(el);
    });
  });

  tooltip.addEventListener('mouseenter', () => clearTimeout(hideTimer));
  tooltip.addEventListener('mouseleave', scheduleHideTooltip);
  document.addEventListener('click', (ev) => {
    if (!ev.target.closest('.glossary-tooltip') && !ev.target.closest('.term')) {
      tooltip.classList.remove('visible');
    }
  });

  // ==================== 7. Full-Text Client-Side Search Modal ====================
  const searchBtn = document.getElementById('btn-search');
  const searchBackdrop = document.getElementById('search-backdrop');
  const searchInput = document.getElementById('search-modal-input');
  const searchResults = document.getElementById('search-results');

  function openSearch() {
    if (!searchBackdrop) return;
    searchBackdrop.classList.add('open');
    if (searchInput) {
      searchInput.focus();
      searchInput.select();
      renderSearchResults(searchInput.value);
    }
  }

  function closeSearch() {
    if (!searchBackdrop) return;
    searchBackdrop.classList.remove('open');
  }

  if (searchBtn) searchBtn.addEventListener('click', openSearch);
  if (searchBackdrop) {
    searchBackdrop.addEventListener('click', (ev) => {
      if (ev.target === searchBackdrop) closeSearch();
    });
  }

  document.addEventListener('keydown', (ev) => {
    if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === 'k') {
      ev.preventDefault();
      openSearch();
    } else if (ev.key === '/' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
      ev.preventDefault();
      openSearch();
    } else if (ev.key === 'Escape') {
      closeSearch();
      tooltip.classList.remove('visible');
    }
  });

  function renderSearchResults(rawQuery) {
    if (!searchResults) return;
    const q = (rawQuery || '').trim();
    const index = window.__ECON_SEARCH_INDEX__ || [];
    if (!q) {
      searchResults.innerHTML = '<div class="search-empty">输入中文或英文关键词搜索全书章节、正文与术语（例如：弹性、opportunity cost、GDP、边际效用）</div>';
      return;
    }

    const qLower = q.toLowerCase();
    const tokens = qLower.split(/\s+/).filter(Boolean);
    const hits = [];

    // 1. Search modules
    for (const doc of index) {
      const titleCombo = ((doc.title_zh || '') + ' ' + (doc.title_en || '') + ' ' + (doc.chapter || '')).toLowerCase();
      const bodyCombo = ((doc.text_zh || '') + ' ' + (doc.text_en || '')).toLowerCase();
      let score = 0;
      let matchedAll = true;
      for (const t of tokens) {
        const inTitle = titleCombo.includes(t);
        const inBody = bodyCombo.includes(t);
        if (!inTitle && !inBody) {
          matchedAll = false;
          break;
        }
        if (inTitle) score += 20;
        if (inBody) score += 5;
      }
      if (!matchedAll) continue;
      if (titleCombo.includes(qLower)) score += 30;
      const snippetSource = (doc.text_zh && doc.text_zh.toLowerCase().includes(tokens[0])) ? doc.text_zh : (doc.text_en || doc.text_zh || '');
      hits.push({
        score,
        url: doc.url,
        title: doc.title_zh || doc.title_en,
        meta: doc.chapter + (doc.section ? ' §' + doc.section : ''),
        snippet: makeSnippet(snippetSource, tokens[0]),
      });
    }

    // 2. Search glossary entries too
    const glossaryHits = [];
    for (const key of Object.keys(glossaryMap)) {
      const g = glossaryMap[key];
      const hay = (g.en + ' ' + g.zh + ' ' + (g.def || '')).toLowerCase();
      if (tokens.every((t) => hay.includes(t))) {
        glossaryHits.push({
          score: (g.en.toLowerCase() === qLower || g.zh.toLowerCase() === qLower) ? 100 : 18,
          url: 'glossary.html?q=' + encodeURIComponent(g.en),
          title: g.zh + ' (' + g.en + ')',
          meta: '术语表',
          snippet: makeSnippet(g.def || '', tokens[0]),
        });
      }
    }

    const combined = hits.concat(glossaryHits.slice(0, 8)).sort((a, b) => b.score - a.score).slice(0, 25);
    if (!combined.length) {
      searchResults.innerHTML = '<div class="search-empty">未找到与 “' + escapeHtml(q) + '” 匹配的结果</div>';
      return;
    }

    searchResults.innerHTML = combined
      .map(
        (h) =>
          '<a class="search-result-item" href="' + escapeHtml(h.url) + '">' +
            '<div><span class="sr-title">' + highlightText(h.title, tokens) + '</span>' +
            '<span class="sr-meta">' + escapeHtml(h.meta) + '</span></div>' +
            (h.snippet ? '<div class="sr-snippet">' + highlightText(h.snippet, tokens) + '</div>' : '') +
          '</a>'
      )
      .join('');
  }

  if (searchInput) {
    searchInput.addEventListener('input', () => renderSearchResults(searchInput.value));
  }

  // ==================== 8. Interactive Glossary Page Filter ====================
  const gInput = document.getElementById('glossary-search-input');
  const gDomain = document.getElementById('glossary-domain-filter');
  const gCards = Array.from(document.querySelectorAll('.glossary-entry-card'));
  const gCount = document.getElementById('glossary-visible-count');
  let activeAlpha = 'ALL';

  function filterGlossaryPage() {
    if (!gCards.length) return;
    const q = (gInput ? gInput.value : '').trim().toLowerCase();
    const dom = gDomain ? gDomain.value : 'all';
    let shown = 0;
    for (const card of gCards) {
      const letter = card.getAttribute('data-letter') || '';
      const cdom = card.getAttribute('data-domain') || '';
      const hay = card.getAttribute('data-search') || '';
      const okAlpha = activeAlpha === 'ALL' || letter === activeAlpha;
      const okDom = dom === 'all' || cdom === dom;
      const okQ = !q || hay.includes(q);
      const vis = okAlpha && okDom && okQ;
      card.style.display = vis ? '' : 'none';
      if (vis) shown++;
    }
    if (gCount) gCount.textContent = String(shown);
  }

  if (gInput) {
    const params = new URLSearchParams(window.location.search);
    if (params.get('q')) {
      gInput.value = params.get('q');
    }
    gInput.addEventListener('input', filterGlossaryPage);
  }
  if (gDomain) gDomain.addEventListener('change', filterGlossaryPage);
  document.querySelectorAll('.alpha-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.alpha-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      activeAlpha = btn.getAttribute('data-alpha') || 'ALL';
      filterGlossaryPage();
    });
  });
  if (gCards.length) filterGlossaryPage();

  // ==================== Helpers ====================
  function escapeHtml(s) {
    return String(s || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function makeSnippet(text, needle) {
    if (!text) return '';
    const idx = needle ? text.toLowerCase().indexOf(needle.toLowerCase()) : -1;
    if (idx === -1) return text.slice(0, 140) + (text.length > 140 ? '…' : '');
    const start = Math.max(0, idx - 55);
    const end = Math.min(text.length, idx + 105);
    return (start > 0 ? '…' : '') + text.slice(start, end) + (end < text.length ? '…' : '');
  }

  function highlightText(text, tokens) {
    let safe = escapeHtml(text);
    for (const t of tokens) {
      if (!t) continue;
      const escReg = t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      safe = safe.replace(new RegExp('(' + escReg + ')', 'gi'), '<mark>$1</mark>');
    }
    return safe;
  }
})();
