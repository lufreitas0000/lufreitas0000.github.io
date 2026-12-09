(function (root) {
  'use strict';

  var FIGURE_SELECTOR =
    '.labeled-svg img, .tufte-fullwidth-figure img, .tufte-side-figure img, .seminar-figure img';

  function findCaptionText(img) {
    if (!img || typeof img.closest !== 'function') return img && img.alt ? img.alt : '';
    var fig = img.closest('figure, .margin-figure');
    if (fig && typeof fig.querySelector === 'function') {
      var cap = fig.querySelector('figcaption, .margin-figcaption, .tufte-side-figcaption, .tufte-fullwidth-figcaption');
      if (cap && cap.textContent) return cap.textContent.trim();
    }
    return img.alt || '';
  }

  function initializeLightbox(doc) {
    var d = doc || (typeof document !== 'undefined' ? document : null);
    if (!d || typeof d.querySelectorAll !== 'function' || !d.body) return null;
    var imgs = d.querySelectorAll(FIGURE_SELECTOR);
    if (!imgs || !imgs.length) return null;

    var lastTrigger = null;
    var overlay = null;

    function close() {
      if (!overlay) return;
      overlay.hidden = true;
      if (lastTrigger && typeof lastTrigger.focus === 'function') lastTrigger.focus();
      lastTrigger = null;
    }

    function ensureOverlay() {
      if (overlay) return overlay;
      overlay = d.createElement('div');
      overlay.id = 'figure-lightbox';
      overlay.className = 'figure-lightbox';
      overlay.setAttribute('role', 'dialog');
      overlay.setAttribute('aria-modal', 'true');
      overlay.setAttribute('aria-label', 'Zoomed figure view');
      overlay.hidden = true;

      var surface = d.createElement('div');
      surface.className = 'figure-lightbox-surface';

      var bar = d.createElement('div');
      bar.className = 'figure-lightbox-bar';
      var hint = d.createElement('span');
      hint.className = 'pwa-hub-item-meta';
      hint.textContent = 'Pinch or scroll to zoom · Press Esc to close';
      var closeBtn = d.createElement('button');
      closeBtn.type = 'button';
      closeBtn.className = 'figure-lightbox-close';
      closeBtn.textContent = 'Close';
      closeBtn.setAttribute('aria-label', 'Close figure zoom');
      closeBtn.addEventListener('click', close);
      bar.appendChild(hint);
      bar.appendChild(closeBtn);

      var scrollBox = d.createElement('div');
      scrollBox.className = 'figure-lightbox-scroll';
      var zoomImg = d.createElement('img');
      scrollBox.appendChild(zoomImg);

      var cap = d.createElement('p');
      cap.className = 'figure-lightbox-caption';

      surface.appendChild(bar);
      surface.appendChild(scrollBox);
      surface.appendChild(cap);
      overlay.appendChild(surface);

      overlay.addEventListener('click', function (ev) {
        if (ev.target === overlay) close();
      });
      d.body.appendChild(overlay);
      return overlay;
    }

    function open(img) {
      lastTrigger = img;
      var box = ensureOverlay();
      var zoomImg = box.querySelector('.figure-lightbox-scroll img');
      var cap = box.querySelector('.figure-lightbox-caption');
      var closeBtn = box.querySelector('.figure-lightbox-close');
      zoomImg.setAttribute('src', img.getAttribute('src') || img.src || '');
      zoomImg.setAttribute('alt', img.getAttribute('alt') || img.alt || '');
      cap.textContent = findCaptionText(img);
      box.hidden = false;
      if (closeBtn && typeof closeBtn.focus === 'function') closeBtn.focus();
    }

    for (var i = 0; i < imgs.length; i++) {
      (function (img) {
        if (typeof img.closest === 'function' && img.closest('.kmf-island')) return;
        img.setAttribute('tabindex', img.getAttribute('tabindex') || '0');
        img.addEventListener('click', function () {
          open(img);
        });
        img.addEventListener('keydown', function (ev) {
          if (ev.key === 'Enter' || ev.key === ' ') {
            if (typeof ev.preventDefault === 'function') ev.preventDefault();
            open(img);
          }
        });
      })(imgs[i]);
    }

    d.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && overlay && !overlay.hidden) {
        if (typeof ev.preventDefault === 'function') ev.preventDefault();
        if (typeof ev.stopImmediatePropagation === 'function') ev.stopImmediatePropagation();
        close();
      }
    }, true);
    return { open: open, close: close };
  }

  root.__LU_LIGHTBOX__ = {
    initializeLightbox: initializeLightbox,
    findCaptionText: findCaptionText
  };

  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', function () {
        initializeLightbox(document);
      });
    } else {
      initializeLightbox(document);
    }
  }
})(typeof globalThis !== 'undefined' ? globalThis : window);
