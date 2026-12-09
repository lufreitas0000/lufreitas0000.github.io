(function () {
  'use strict';

  var HIDE_DELAY_MS = 180;
  var VIEWPORT_MARGIN = 12;
  var TRIGGER_GAP = 8;

  var glossaryData = null;
  var loadPromise = null;
  var cardEl = null;
  var activeLink = null;
  var pendingLink = null;
  var suppressedFocusLink = null;
  var hideTimer = null;
  var lastPointerType = 'mouse';

  function getIndexUrl() {
    var prefix = '';
    if (document.body && typeof document.body.getAttribute === 'function') {
      prefix = document.body.getAttribute('data-root-prefix') || '';
    }
    return prefix + 'glossary-index.json';
  }

  function loadGlossaryIndex() {
    if (glossaryData) return Promise.resolve(glossaryData);
    if (loadPromise) return loadPromise;
    if (typeof fetch !== 'function') return Promise.resolve(null);
    loadPromise = fetch(getIndexUrl(), { credentials: 'same-origin' })
      .then(function (resp) {
        if (!resp || !resp.ok) return null;
        return resp.json();
      })
      .then(function (data) {
        if (data && data.terms && typeof data.terms === 'object') {
          glossaryData = data;
          return glossaryData;
        }
        return null;
      })
      .catch(function () {
        return null;
      });
    return loadPromise;
  }

  function findGlossaryLink(node) {
    if (!node || typeof node.closest !== 'function') return null;
    return node.closest('a.glossary-wiki-link');
  }

  function extractSlugFromHref(href) {
    if (!href) return '';
    var match = String(href).match(/notes\/feed\/([^/?#]+)\.html(?:[?#]|$)/);
    return match ? match[1] : '';
  }

  function resolveEntry(link, data) {
    if (!link || !data || !data.terms) return null;
    var termId = link.getAttribute('data-glossary-term') || '';
    if (termId && data.terms[termId]) {
      return data.terms[termId];
    }
    var slug = extractSlugFromHref(link.getAttribute('href') || '');
    if (slug && data.by_slug && data.by_slug[slug]) {
      return data.terms[data.by_slug[slug]] || null;
    }
    return null;
  }

  function cancelHide() {
    if (hideTimer !== null) {
      window.clearTimeout(hideTimer);
      hideTimer = null;
    }
  }

  function isOpen() {
    return Boolean(cardEl && !cardEl.hidden);
  }

  function hideCard(restoreFocus) {
    cancelHide();
    pendingLink = null;
    var previousLink = activeLink;
    if (previousLink && typeof previousLink.removeAttribute === 'function') {
      previousLink.removeAttribute('aria-describedby');
    }
    activeLink = null;
    if (cardEl) {
      var focusInsideCard = Boolean(document.activeElement && cardEl.contains(document.activeElement));
      cardEl.hidden = true;
      cardEl.removeAttribute('data-term-id');
      if (restoreFocus && focusInsideCard && previousLink && typeof previousLink.focus === 'function') {
        suppressedFocusLink = previousLink;
        window.setTimeout(function () {
          if (suppressedFocusLink === previousLink) {
            suppressedFocusLink = null;
          }
        }, 0);
        previousLink.focus();
      }
    }
  }

  function scheduleHide() {
    cancelHide();
    hideTimer = window.setTimeout(function () {
      hideCard(false);
    }, HIDE_DELAY_MS);
  }

  function ensureCard() {
    if (cardEl && cardEl.parentNode === document.body) return cardEl;
    cardEl = document.createElement('aside');
    cardEl.id = 'glossary-hovercard';
    cardEl.className = 'glossary-hovercard';
    cardEl.setAttribute('role', 'note');
    cardEl.setAttribute('aria-label', 'Glossary term preview');
    cardEl.hidden = true;

    cardEl.addEventListener('mouseenter', function () {
      cancelHide();
    });
    cardEl.addEventListener('mouseleave', function (event) {
      if (activeLink && event.relatedTarget && activeLink.contains(event.relatedTarget)) {
        return;
      }
      scheduleHide();
    });
    cardEl.addEventListener('focusin', function () {
      cancelHide();
    });
    cardEl.addEventListener('focusout', function (event) {
      var next = event.relatedTarget;
      if (next && (cardEl.contains(next) || (activeLink && activeLink.contains(next)))) {
        return;
      }
      scheduleHide();
    });

    document.body.appendChild(cardEl);
    return cardEl;
  }

  function positionCard(link) {
    if (!cardEl || cardEl.hidden || !link) return;
    var rect = link.getBoundingClientRect();
    if (!rect || (rect.width === 0 && rect.height === 0)) {
      hideCard(false);
      return;
    }

    var vw = window.innerWidth || document.documentElement.clientWidth || 1024;
    var vh = window.innerHeight || document.documentElement.clientHeight || 768;

    cardEl.style.visibility = 'hidden';
    cardEl.style.left = '0px';
    cardEl.style.top = '0px';

    var cardRect = cardEl.getBoundingClientRect();
    var cw = cardRect.width;
    var ch = cardRect.height;

    var horizPlacement = 'left';
    var left = rect.left;
    if (left + cw + VIEWPORT_MARGIN > vw) {
      horizPlacement = 'right';
      left = rect.right - cw;
    }
    var maxLeft = Math.max(VIEWPORT_MARGIN, vw - cw - VIEWPORT_MARGIN);
    left = Math.max(VIEWPORT_MARGIN, Math.min(left, maxLeft));

    var vertPlacement = 'bottom';
    var top = rect.bottom + TRIGGER_GAP;
    if (top + ch + VIEWPORT_MARGIN > vh && rect.top - TRIGGER_GAP - ch >= VIEWPORT_MARGIN) {
      vertPlacement = 'top';
      top = rect.top - TRIGGER_GAP - ch;
    }
    var maxTop = Math.max(VIEWPORT_MARGIN, vh - ch - VIEWPORT_MARGIN);
    top = Math.max(VIEWPORT_MARGIN, Math.min(top, maxTop));

    cardEl.setAttribute('data-placement', vertPlacement + '-' + horizPlacement);
    cardEl.style.left = Math.round(left) + 'px';
    cardEl.style.top = Math.round(top) + 'px';
    cardEl.style.visibility = 'visible';
  }

  function renderCardContent(card, entry, href) {
    while (card.firstChild) {
      card.removeChild(card.firstChild);
    }

    var kicker = document.createElement('div');
    kicker.className = 'glossary-hovercard-kicker';
    kicker.textContent = 'Glossary preview';
    card.appendChild(kicker);

    var title = document.createElement('div');
    title.className = 'glossary-hovercard-term';
    if (typeof entry.term_html === 'string' && entry.term_html) {
      title.innerHTML = entry.term_html;
    } else {
      title.textContent = entry.term || '';
    }
    card.appendChild(title);

    if ((typeof entry.symbol_html === 'string' && entry.symbol_html) || entry.symbol) {
      var sym = document.createElement('div');
      sym.className = 'glossary-hovercard-symbol';
      if (typeof entry.symbol_html === 'string' && entry.symbol_html) {
        sym.innerHTML = entry.symbol_html;
      } else {
        sym.textContent = entry.symbol || '';
      }
      card.appendChild(sym);
    }

    var def = document.createElement('p');
    def.className = 'glossary-hovercard-def';
    if (typeof entry.definition_html === 'string' && entry.definition_html) {
      def.innerHTML = entry.definition_html;
    } else {
      def.textContent = entry.definition || '';
    }
    card.appendChild(def);

    if (href) {
      var footer = document.createElement('div');
      footer.className = 'glossary-hovercard-footer';
      var cta = document.createElement('a');
      cta.className = 'glossary-hovercard-link';
      cta.setAttribute('href', href);
      cta.textContent = 'Open Concept Wiki \u2192';
      footer.appendChild(cta);
      card.appendChild(footer);
    }
  }

  function openForLink(link) {
    if (!link) return;
    cancelHide();
    pendingLink = link;

    loadGlossaryIndex().then(function (data) {
      if (pendingLink !== link) return;
      var entry = resolveEntry(link, data);
      if (!entry) return;

      var card = ensureCard();
      if (activeLink && activeLink !== link && typeof activeLink.removeAttribute === 'function') {
        activeLink.removeAttribute('aria-describedby');
      }
      activeLink = link;
      link.setAttribute('aria-describedby', card.id);

      var href = link.getAttribute('href') || '';
      if (card.getAttribute('data-term-id') !== entry.id || card.hidden) {
        renderCardContent(card, entry, href);
        card.setAttribute('data-term-id', entry.id);
      }

      card.hidden = false;
      positionCard(link);

      if (window.MathJax && typeof window.MathJax.typesetPromise === 'function') {
        window.MathJax.typesetPromise([card])
          .then(function () {
            if (activeLink === link && isOpen()) {
              positionCard(link);
            }
          })
          .catch(function () {});
      }
    });
  }

  function onMouseOver(event) {
    if (lastPointerType === 'touch') return;
    var link = findGlossaryLink(event.target);
    if (!link) return;
    if (link === activeLink && isOpen()) {
      cancelHide();
      return;
    }
    openForLink(link);
  }

  function onMouseOut(event) {
    var link = findGlossaryLink(event.target);
    if (!link) return;
    var related = event.relatedTarget;
    if (related && (link.contains(related) || (cardEl && cardEl.contains(related)))) {
      return;
    }
    if (pendingLink === link) pendingLink = null;
    if (activeLink === link) {
      scheduleHide();
    }
  }

  function onFocusIn(event) {
    var link = findGlossaryLink(event.target);
    if (link) {
      if (suppressedFocusLink === link) {
        suppressedFocusLink = null;
        return;
      }
      openForLink(link);
      return;
    }
    if (cardEl && cardEl.contains(event.target)) {
      cancelHide();
    }
  }

  function onFocusOut(event) {
    var link = findGlossaryLink(event.target);
    if (!link) return;
    var related = event.relatedTarget;
    if (related && (link.contains(related) || (cardEl && cardEl.contains(related)))) {
      return;
    }
    if (pendingLink === link) pendingLink = null;
    if (activeLink === link) {
      scheduleHide();
    }
  }

  function onKeyDownCapture(event) {
    if (event.key !== 'Escape') return;
    if (!isOpen()) return;
    event.preventDefault();
    event.stopPropagation();
    if (typeof event.stopImmediatePropagation === 'function') {
      event.stopImmediatePropagation();
    }
    hideCard(true);
  }

  function onPointerDown(event) {
    if (event.pointerType) {
      lastPointerType = event.pointerType;
    }
    if (!isOpen()) return;
    var target = event.target;
    if ((cardEl && cardEl.contains(target)) || (activeLink && activeLink.contains(target))) {
      return;
    }
    hideCard(false);
  }

  function onPointerMove(event) {
    if (event.pointerType) {
      lastPointerType = event.pointerType;
    }
  }

  function onDetailsToggleCapture(event) {
    if (!isOpen() || !activeLink) return;
    var target = event.target;
    if (target && target.tagName === 'DETAILS' && !target.open && target.contains(activeLink)) {
      hideCard(false);
    }
  }

  function onViewportChange() {
    if (!isOpen() || !activeLink) return;
    positionCard(activeLink);
  }

  function initializeGlossaryHovercards() {
    if (!document.body || typeof document.addEventListener !== 'function') return;
    if (document.querySelector && document.querySelector('a.glossary-wiki-link')) {
      loadGlossaryIndex();
    }
    document.addEventListener('pointerdown', onPointerDown, true);
    document.addEventListener('pointermove', onPointerMove, { passive: true });
    document.addEventListener('mouseover', onMouseOver);
    document.addEventListener('mouseout', onMouseOut);
    document.addEventListener('focusin', onFocusIn);
    document.addEventListener('focusout', onFocusOut);
    document.addEventListener('keydown', onKeyDownCapture, true);
    document.addEventListener('toggle', onDetailsToggleCapture, true);
    window.addEventListener('scroll', onViewportChange, { passive: true });
    window.addEventListener('resize', onViewportChange);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeGlossaryHovercards);
  } else {
    initializeGlossaryHovercards();
  }
})();
