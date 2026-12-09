(function () {
  'use strict';

  function initializeNavigation() {
    var nav = document.getElementById('floating-navigation');
    var toggle = document.getElementById('quick-menu-toggle');
    var panel = document.getElementById('quick-menu-panel');
    var topButton = document.getElementById('back-to-top');
    if (!nav || !toggle || !panel || !topButton) return;
    document.documentElement.classList.add('js-nav-ready');

    function closeMenu(restoreFocus) {
      panel.hidden = true;
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Open navigation menu');
      if (restoreFocus) toggle.focus();
    }
    function updateVisibility() {
      var mobile = window.matchMedia('(max-width: 720px)').matches;
      nav.hidden = !mobile && window.scrollY < 240;
      topButton.hidden = window.scrollY < 450;
      if (nav.hidden) closeMenu(false);
    }

    toggle.addEventListener('click', function () {
      var open = panel.hidden;
      panel.hidden = !open;
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close navigation menu' : 'Open navigation menu');
      if (open) {
        var firstLink = panel.querySelector('a');
        if (firstLink) firstLink.focus();
      }
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && !panel.hidden) {
        if (typeof event.preventDefault === 'function') event.preventDefault();
        if (typeof event.stopImmediatePropagation === 'function') event.stopImmediatePropagation();
        closeMenu(true);
      }
    });
    document.addEventListener('pointerdown', function (event) {
      if (!panel.hidden && !nav.contains(event.target)) closeMenu(false);
    });
    topButton.addEventListener('click', function () {
      var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      window.scrollTo({ top: 0, behavior: reduced ? 'auto' : 'smooth' });
    });
    window.addEventListener('scroll', updateVisibility, { passive: true });
    window.addEventListener('resize', updateVisibility);
    updateVisibility();
  }

  function initializeTufteSidenotes() {
    if (typeof document.querySelectorAll !== 'function') return;
    var notes = document.querySelectorAll('details.tufte-sidenote');
    if (!notes || !notes.length) return;
    for (var i = 0; i < notes.length; i++) {
      (function (note) {
        note.addEventListener('toggle', function () {
          if (note.open && window.MathJax && typeof window.MathJax.typesetPromise === 'function') {
            window.MathJax.typesetPromise([note]).catch(function () {});
          }
        });
      })(notes[i]);
    }
    document.addEventListener('keydown', function (event) {
      if (event.key !== 'Escape') return;
      for (var j = 0; j < notes.length; j++) {
        if (notes[j].open) {
          notes[j].open = false;
          var summary = notes[j].querySelector ? notes[j].querySelector('summary') : null;
          if (summary && typeof summary.focus === 'function') summary.focus();
        }
      }
    });
  }

  function bootstrap() {
    initializeNavigation();
    initializeTufteSidenotes();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', bootstrap);
  } else {
    bootstrap();
  }
})();
