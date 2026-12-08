/* Strictly local-only Whitespace & Palette Tuner (active ONLY on localhost/127.0.0.1 with ?tune=1).
 * Zero DOM footprint and zero visual impact on public GitHub Pages builds.
 */
(function () {
  'use strict';

  var host = (window.location && window.location.hostname) || '';
  if (host !== '127.0.0.1' && host !== 'localhost') return;

  var STORAGE_KEY = 'lu_local_tuner_v1';
  var ACTIVE_KEY = 'lu_local_tuner_active';
  var params = new URLSearchParams(window.location.search || '');
  if (params.get('tune') === '1') {
    try { window.localStorage.setItem(ACTIVE_KEY, '1'); } catch (_) {}
  } else if (params.get('tune') === '0') {
    try {
      window.localStorage.removeItem(ACTIVE_KEY);
      window.localStorage.removeItem(STORAGE_KEY);
    } catch (_) {}
    return;
  }

  var active = params.get('tune') === '1';
  if (!active) {
    try { active = window.localStorage.getItem(ACTIVE_KEY) === '1'; } catch (_) {}
  }
  if (!active) return;

  var TOKENS = [
    { key: '--measure-page', label: 'Page max width', unit: 'rem', min: 56, max: 76, step: 1, def: 66 },
    { key: '--measure-prose', label: 'Prose width', unit: 'rem', min: 36, max: 52, step: 0.5, def: 43.5 },
    { key: '--space-track-y', label: 'Between tracks', unit: 'rem', min: 1.4, max: 3.8, step: 0.1, def: 2.5 },
    { key: '--space-card-pad-y', label: 'Sequence padding Y', unit: 'rem', min: 0.4, max: 1.6, step: 0.05, def: 0.9 },
    { key: '--space-card-gap', label: 'Between sequences', unit: 'rem', min: 0.2, max: 2.0, step: 0.05, def: 0.85 },
    { key: '--space-row-y', label: 'Part row height', unit: 'rem', min: 0.25, max: 0.85, step: 0.03, def: 0.48 },
    { key: '--space-section-y', label: 'Tufte section Y', unit: 'rem', min: 0.6, max: 2.2, step: 0.05, def: 1.1 },
    { key: '--leading-body', label: 'Body line-height', unit: '', min: 1.45, max: 1.85, step: 0.02, def: 1.62 },
    { key: '--accent-bar-width', label: 'Side rule width', unit: 'px', min: 1, max: 4, step: 0.5, def: 2.5 },
    { key: '--accent-chroma', label: 'Accent intensity %', unit: '%', min: 35, max: 100, step: 5, def: 75 }
  ];

  var PRESETS = {
    compact: {
      '--measure-page': 62, '--measure-prose': 41, '--space-track-y': 1.9,
      '--space-card-pad-y': 0.65, '--space-card-gap': 0.55, '--space-row-y': 0.36,
      '--space-section-y': 0.85, '--leading-body': 1.56, '--accent-bar-width': 2, '--accent-chroma': 70
    },
    editorial: {
      '--measure-page': 66, '--measure-prose': 43.5, '--space-track-y': 2.5,
      '--space-card-pad-y': 0.9, '--space-card-gap': 0.85, '--space-row-y': 0.48,
      '--space-section-y': 1.1, '--leading-body': 1.62, '--accent-bar-width': 2.5, '--accent-chroma': 75
    },
    airy: {
      '--measure-page': 68, '--measure-prose': 45, '--space-track-y': 3.2,
      '--space-card-pad-y': 1.25, '--space-card-gap': 1.3, '--space-row-y': 0.6,
      '--space-section-y': 1.45, '--leading-body': 1.7, '--accent-bar-width': 2, '--accent-chroma': 60
    }
  };

  function loadState() {
    var out = {};
    TOKENS.forEach(function (t) { out[t.key] = t.def; });
    try {
      var saved = JSON.parse(window.localStorage.getItem(STORAGE_KEY) || '{}');
      TOKENS.forEach(function (t) {
        if (typeof saved[t.key] === 'number' && !isNaN(saved[t.key])) out[t.key] = saved[t.key];
      });
    } catch (_) {}
    return out;
  }

  function applyState(state) {
    var root = document.documentElement;
    TOKENS.forEach(function (t) {
      root.style.setProperty(t.key, String(state[t.key]) + t.unit);
    });
    try { window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (_) {}
  }

  function formatCssBlock(state) {
    var lines = [':root {'];
    TOKENS.forEach(function (t) {
      lines.push('  ' + t.key + ': ' + state[t.key] + t.unit + ';');
    });
    lines.push('}');
    return lines.join('\n');
  }

  function mount() {
    var state = loadState();
    applyState(state);

    var panel = document.createElement('aside');
    panel.id = 'local-whitespace-tuner';
    panel.setAttribute('aria-label', 'Local whitespace and palette tuner');
    panel.style.cssText = [
      'position:fixed', 'right:0.9rem', 'bottom:0.9rem', 'z-index:9999',
      'width:18.5rem', 'max-height:82vh', 'overflow-y:auto',
      'background:#F4EFE3', 'color:#26231F', 'border:1px solid #CFC4AE',
      'border-radius:4px', 'padding:0.75rem 0.85rem',
      'box-shadow:0 6px 24px rgba(38,35,31,0.16)',
      'font-family:var(--font-body)', 'font-size:0.82rem', 'line-height:1.35'
    ].join(';');

    var header = document.createElement('div');
    header.style.cssText = 'display:flex;justify-content:space-between;align-items:center;margin-bottom:0.5rem;border-bottom:1px solid #DFD6C3;padding-bottom:0.35rem;';
    header.innerHTML = '<strong>Local Visual Tuner</strong>';
    var closeBtn = document.createElement('button');
    closeBtn.type = 'button';
    closeBtn.textContent = 'Close (?tune=0)';
    closeBtn.style.cssText = 'font:inherit;font-size:0.74rem;padding:0.15rem 0.4rem;border:1px solid #CFC4AE;background:transparent;cursor:pointer;border-radius:3px;';
    closeBtn.addEventListener('click', function () {
      try {
        window.localStorage.removeItem(ACTIVE_KEY);
        window.localStorage.removeItem(STORAGE_KEY);
      } catch (_) {}
      TOKENS.forEach(function (t) { document.documentElement.style.removeProperty(t.key); });
      panel.remove();
    });
    header.appendChild(closeBtn);
    panel.appendChild(header);

    var presetRow = document.createElement('div');
    presetRow.style.cssText = 'display:flex;gap:0.35rem;flex-wrap:wrap;margin-bottom:0.55rem;';
    [['compact', 'Compact'], ['editorial', 'Editorial'], ['airy', 'Airy']].forEach(function (pair) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.textContent = pair[1];
      btn.style.cssText = 'flex:1;font:inherit;font-size:0.76rem;padding:0.2rem 0.35rem;border:1px solid #CFC4AE;background:#ECE4D3;cursor:pointer;border-radius:3px;';
      btn.addEventListener('click', function () {
        Object.assign(state, PRESETS[pair[0]]);
        applyState(state);
        syncInputs();
      });
      presetRow.appendChild(btn);
    });
    panel.appendChild(presetRow);

    var inputs = {};
    var readouts = {};
    TOKENS.forEach(function (t) {
      var row = document.createElement('label');
      row.style.cssText = 'display:block;margin:0.38rem 0;';
      var top = document.createElement('div');
      top.style.cssText = 'display:flex;justify-content:space-between;align-items:baseline;';
      var nameEl = document.createElement('span');
      nameEl.textContent = t.label;
      var valEl = document.createElement('code');
      valEl.style.cssText = 'font-size:0.75rem;color:#5C554C;';
      valEl.textContent = state[t.key] + t.unit;
      top.appendChild(nameEl);
      top.appendChild(valEl);

      var inp = document.createElement('input');
      inp.type = 'range';
      inp.min = String(t.min);
      inp.max = String(t.max);
      inp.step = String(t.step);
      inp.value = String(state[t.key]);
      inp.style.cssText = 'width:100%;margin:0.15rem 0 0;accent-color:#1A5476;';
      inp.addEventListener('input', function () {
        state[t.key] = parseFloat(inp.value);
        valEl.textContent = state[t.key] + t.unit;
        applyState(state);
      });
      inputs[t.key] = inp;
      readouts[t.key] = valEl;
      row.appendChild(top);
      row.appendChild(inp);
      panel.appendChild(row);
    });

    function syncInputs() {
      TOKENS.forEach(function (t) {
        inputs[t.key].value = String(state[t.key]);
        readouts[t.key].textContent = state[t.key] + t.unit;
      });
    }

    var actions = document.createElement('div');
    actions.style.cssText = 'display:flex;gap:0.4rem;margin-top:0.6rem;padding-top:0.45rem;border-top:1px solid #DFD6C3;';
    var copyBtn = document.createElement('button');
    copyBtn.type = 'button';
    copyBtn.textContent = 'Copy CSS Tokens';
    copyBtn.style.cssText = 'flex:1;font:inherit;font-weight:700;padding:0.3rem 0.5rem;border:1px solid #1A5476;background:#1A5476;color:#FFFFFF;cursor:pointer;border-radius:3px;';
    copyBtn.addEventListener('click', function () {
      var css = formatCssBlock(state);
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(css).then(function () {
          copyBtn.textContent = 'Copied!';
          setTimeout(function () { copyBtn.textContent = 'Copy CSS Tokens'; }, 1400);
        });
      } else {
        window.prompt('Copy CSS tokens:', css);
      }
    });
    var resetBtn = document.createElement('button');
    resetBtn.type = 'button';
    resetBtn.textContent = 'Reset';
    resetBtn.style.cssText = 'font:inherit;padding:0.3rem 0.55rem;border:1px solid #CFC4AE;background:transparent;cursor:pointer;border-radius:3px;';
    resetBtn.addEventListener('click', function () {
      Object.assign(state, PRESETS.editorial);
      applyState(state);
      syncInputs();
    });
    actions.appendChild(copyBtn);
    actions.appendChild(resetBtn);
    panel.appendChild(actions);

    document.body.appendChild(panel);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mount);
  } else {
    mount();
  }
})();
