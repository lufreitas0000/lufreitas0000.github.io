/* Strictly local-only Whitespace & Palette Tuner (active ONLY on localhost/127.0.0.1 with ?tune=1).
 * Zero DOM footprint and zero visual impact on public GitHub Pages builds.
 */
(function () {
  'use strict';

  var host = (window.location && window.location.hostname) || '';
  if (host !== '127.0.0.1' && host !== 'localhost') return;

  var STORAGE_KEY = 'lu_local_tuner_v2';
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
    { key: '--measure-page', label: 'Page max width', unit: 'rem', min: 56, max: 76, step: 1, def: 62 },
    { key: '--measure-prose', label: 'Prose width', unit: 'rem', min: 36, max: 52, step: 0.5, def: 41 },
    { key: '--space-track-y', label: 'Between tracks', unit: 'rem', min: 1.2, max: 3.6, step: 0.1, def: 1.9 },
    { key: '--space-card-pad-y', label: 'Sequence padding Y', unit: 'rem', min: 0.35, max: 1.5, step: 0.05, def: 0.65 },
    { key: '--space-card-gap', label: 'Between sequences', unit: 'rem', min: 0.2, max: 1.8, step: 0.05, def: 0.55 },
    { key: '--space-row-y', label: 'Part row height', unit: 'rem', min: 0.22, max: 0.8, step: 0.02, def: 0.36 },
    { key: '--space-section-y', label: 'Tufte section Y', unit: 'rem', min: 0.55, max: 2.0, step: 0.05, def: 0.85 },
    { key: '--leading-body', label: 'Body line-height', unit: '', min: 1.35, max: 1.8, step: 0.02, def: 1.45 },
    { key: '--accent-bar-width', label: 'Side rule width', unit: 'px', min: 1, max: 5, step: 0.5, def: 2.5 },
    { key: '--accent-chroma', label: 'Bar vibrancy %', unit: '%', min: 20, max: 100, step: 5, def: 78 }
  ];

  var COLOR_SLOTS = [
    { id: 'sage', label: 'FND (Sage)', barKey: '--hue-sage-bar', inkKey: '--hue-sage-ink', ruleKey: '--hue-sage-rule' },
    { id: 'sky', label: 'KSL (Sky)', barKey: '--hue-sky-bar', inkKey: '--hue-sky-ink', ruleKey: '--hue-sky-rule' },
    { id: 'indigo', label: 'KMF (Indigo)', barKey: '--hue-indigo-bar', inkKey: '--hue-indigo-ink', ruleKey: '--hue-indigo-rule' },
    { id: 'ochre', label: 'KSL-SC (Plum/Alt)', barKey: '--hue-ochre-bar', inkKey: '--hue-ochre-ink', ruleKey: '--hue-ochre-rule' },
    { id: 'rose', label: 'MIC (Rose)', barKey: '--hue-rose-bar', inkKey: '--hue-rose-ink', ruleKey: '--hue-rose-rule' }
  ];

  var PALETTES = {
    watercolor: {
      name: 'Watercolor',
      bars: { sage: '#5E9E8F', sky: '#549EC8', indigo: '#6E88B5', ochre: '#9B78AB', rose: '#CF7D91' },
      inks: { sage: '#266153', sky: '#0E5E8C', indigo: '#35507D', ochre: '#6B467A', rose: '#9A3B54' }
    },
    pastel: {
      name: 'Pastel (About Me)',
      bars: { sage: '#7AB8A8', sky: '#6EC1EB', indigo: '#89A4D4', ochre: '#B596C9', rose: '#E69FB1' },
      inks: { sage: '#2C6355', sky: '#145D85', indigo: '#3A5380', ochre: '#69497A', rose: '#963F56' }
    },
    coral: {
      name: 'Sky + Coral',
      bars: { sage: '#5B9A8B', sky: '#4E99C7', indigo: '#637AA6', ochre: '#D68A6E', rose: '#CC748B' },
      inks: { sage: '#245F51', sky: '#0E5C8A', indigo: '#324A75', ochre: '#8F462C', rose: '#94354F' }
    },
    cool: {
      name: 'Cool Slate-Rose',
      bars: { sage: '#5A9499', sky: '#5399C6', indigo: '#5F739C', ochre: '#8874A8', rose: '#C7778C' },
      inks: { sage: '#235B61', sky: '#0F5A8A', indigo: '#2F436E', ochre: '#584478', rose: '#913850' }
    }
  };

  var SPACE_PRESETS = {
    compact: {
      '--measure-page': 62, '--measure-prose': 41, '--space-track-y': 1.9,
      '--space-card-pad-y': 0.65, '--space-card-gap': 0.55, '--space-row-y': 0.36,
      '--space-section-y': 0.85, '--leading-body': 1.45, '--accent-bar-width': 2.5, '--accent-chroma': 78
    },
    editorial: {
      '--measure-page': 66, '--measure-prose': 43.5, '--space-track-y': 2.5,
      '--space-card-pad-y': 0.9, '--space-card-gap': 0.85, '--space-row-y': 0.48,
      '--space-section-y': 1.1, '--leading-body': 1.56, '--accent-bar-width': 2.5, '--accent-chroma': 78
    },
    airy: {
      '--measure-page': 68, '--measure-prose': 45, '--space-track-y': 3.1,
      '--space-card-pad-y': 1.2, '--space-card-gap': 1.2, '--space-row-y': 0.58,
      '--space-section-y': 1.4, '--leading-body': 1.64, '--accent-bar-width': 2, '--accent-chroma': 65
    }
  };

  function hexToRgb(hex) {
    var raw = hex.replace('#', '');
    return [parseInt(raw.slice(0, 2), 16), parseInt(raw.slice(2, 4), 16), parseInt(raw.slice(4, 6), 16)];
  }

  function mixWithPaper(hex, pct) {
    var rgb = hexToRgb(hex);
    var paper = [0xF4, 0xEF, 0xE3];
    var w = Math.max(0, Math.min(1, pct / 100));
    var out = rgb.map(function (c, i) {
      return Math.round(c * w + paper[i] * (1 - w));
    });
    return '#' + out.map(function (v) { return v.toString(16).padStart(2, '0'); }).join('');
  }

  function darkenForInk(hex) {
    var rgb = hexToRgb(hex);
    var out = rgb.map(function (c) { return Math.max(0, Math.round(c * 0.56)); });
    return '#' + out.map(function (v) { return v.toString(16).padStart(2, '0'); }).join('');
  }

  function defaultState() {
    var out = { bars: Object.assign({}, PALETTES.watercolor.bars), inks: Object.assign({}, PALETTES.watercolor.inks) };
    TOKENS.forEach(function (t) { out[t.key] = t.def; });
    return out;
  }

  function loadState() {
    var out = defaultState();
    try {
      var saved = JSON.parse(window.localStorage.getItem(STORAGE_KEY) || '{}');
      TOKENS.forEach(function (t) {
        if (typeof saved[t.key] === 'number' && !isNaN(saved[t.key])) out[t.key] = saved[t.key];
      });
      if (saved.bars) Object.assign(out.bars, saved.bars);
      if (saved.inks) Object.assign(out.inks, saved.inks);
    } catch (_) {}
    return out;
  }

  function applyState(state) {
    var root = document.documentElement;
    TOKENS.forEach(function (t) {
      root.style.setProperty(t.key, String(state[t.key]) + t.unit);
    });
    var pct = state['--accent-chroma'];
    COLOR_SLOTS.forEach(function (slot) {
      var barHex = state.bars[slot.id];
      var inkHex = state.inks[slot.id];
      root.style.setProperty(slot.barKey, barHex);
      root.style.setProperty(slot.inkKey, inkHex);
      // Direct explicit hex ensures instant visual update in every browser when dragging Bar vibrancy %
      root.style.setProperty(slot.ruleKey, mixWithPaper(barHex, pct));
    });
    try { window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (_) {}
  }

  function formatCssBlock(state) {
    var lines = [':root {'];
    TOKENS.forEach(function (t) {
      lines.push('  ' + t.key + ': ' + state[t.key] + t.unit + ';');
    });
    COLOR_SLOTS.forEach(function (slot) {
      lines.push('  ' + slot.inkKey + ': ' + state.inks[slot.id] + ';');
      lines.push('  ' + slot.barKey + ': ' + state.bars[slot.id] + ';');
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
      'width:19.5rem', 'max-height:85vh', 'overflow-y:auto',
      'background:#F4EFE3', 'color:#26231F', 'border:1px solid #CFC4AE',
      'border-radius:4px', 'padding:0.75rem 0.85rem',
      'box-shadow:0 6px 24px rgba(38,35,31,0.16)',
      'font-family:var(--font-body)', 'font-size:0.81rem', 'line-height:1.35'
    ].join(';');

    var header = document.createElement('div');
    header.style.cssText = 'display:flex;justify-content:space-between;align-items:center;margin-bottom:0.5rem;border-bottom:1px solid #DFD6C3;padding-bottom:0.35rem;';
    header.innerHTML = '<strong>Local Visual Tuner</strong>';
    var closeBtn = document.createElement('button');
    closeBtn.type = 'button';
    closeBtn.textContent = 'Close (?tune=0)';
    closeBtn.style.cssText = 'font:inherit;font-size:0.73rem;padding:0.15rem 0.4rem;border:1px solid #CFC4AE;background:transparent;cursor:pointer;border-radius:3px;';
    closeBtn.addEventListener('click', function () {
      try {
        window.localStorage.removeItem(ACTIVE_KEY);
        window.localStorage.removeItem(STORAGE_KEY);
      } catch (_) {}
      TOKENS.forEach(function (t) { document.documentElement.style.removeProperty(t.key); });
      COLOR_SLOTS.forEach(function (s) {
        document.documentElement.style.removeProperty(s.barKey);
        document.documentElement.style.removeProperty(s.inkKey);
        document.documentElement.style.removeProperty(s.ruleKey);
      });
      panel.remove();
    });
    header.appendChild(closeBtn);
    panel.appendChild(header);

    // 1) Color Palette Presets
    var palLabel = document.createElement('div');
    palLabel.style.cssText = 'font-weight:700;font-size:0.76rem;color:#5C554C;margin:0.2rem 0 0.25rem;';
    palLabel.textContent = 'Color Palette (click to preview)';
    panel.appendChild(palLabel);

    var palRow = document.createElement('div');
    palRow.style.cssText = 'display:grid;grid-template-columns:1fr 1fr;gap:0.3rem;margin-bottom:0.45rem;';
    Object.keys(PALETTES).forEach(function (pid) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.textContent = PALETTES[pid].name;
      btn.style.cssText = 'font:inherit;font-size:0.74rem;padding:0.22rem 0.35rem;border:1px solid #CFC4AE;background:#ECE4D3;cursor:pointer;border-radius:3px;';
      btn.addEventListener('click', function () {
        state.bars = Object.assign({}, PALETTES[pid].bars);
        state.inks = Object.assign({}, PALETTES[pid].inks);
        applyState(state);
        syncInputs();
      });
      palRow.appendChild(btn);
    });
    panel.appendChild(palRow);

    // Individual color pickers
    var swatchRow = document.createElement('div');
    swatchRow.style.cssText = 'display:grid;grid-template-columns:repeat(5,1fr);gap:0.25rem;margin-bottom:0.6rem;padding-bottom:0.5rem;border-bottom:1px solid #DFD6C3;';
    var colorInputs = {};
    COLOR_SLOTS.forEach(function (slot) {
      var wrap = document.createElement('label');
      wrap.style.cssText = 'display:flex;flex-direction:column;align-items:center;gap:0.15rem;font-size:0.68rem;color:#433E38;cursor:pointer;';
      var inp = document.createElement('input');
      inp.type = 'color';
      inp.value = state.bars[slot.id];
      inp.style.cssText = 'width:100%;height:1.5rem;padding:0;border:1px solid #CFC4AE;background:none;cursor:pointer;';
      inp.addEventListener('input', function () {
        state.bars[slot.id] = inp.value;
        state.inks[slot.id] = darkenForInk(inp.value);
        applyState(state);
      });
      var cap = document.createElement('span');
      cap.textContent = slot.label.split(' ')[0];
      wrap.appendChild(inp);
      wrap.appendChild(cap);
      swatchRow.appendChild(wrap);
      colorInputs[slot.id] = inp;
    });
    panel.appendChild(swatchRow);

    // 2) Spacing Presets
    var presetRow = document.createElement('div');
    presetRow.style.cssText = 'display:flex;gap:0.35rem;flex-wrap:wrap;margin-bottom:0.45rem;';
    [['compact', 'Compact'], ['editorial', 'Editorial'], ['airy', 'Airy']].forEach(function (pair) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.textContent = pair[1];
      btn.style.cssText = 'flex:1;font:inherit;font-size:0.75rem;padding:0.2rem 0.35rem;border:1px solid #CFC4AE;background:#ECE4D3;cursor:pointer;border-radius:3px;';
      btn.addEventListener('click', function () {
        Object.assign(state, SPACE_PRESETS[pair[0]]);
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
      row.style.cssText = 'display:block;margin:0.32rem 0;';
      var top = document.createElement('div');
      top.style.cssText = 'display:flex;justify-content:space-between;align-items:baseline;';
      var nameEl = document.createElement('span');
      nameEl.textContent = t.label;
      var valEl = document.createElement('code');
      valEl.style.cssText = 'font-size:0.74rem;color:#5C554C;';
      valEl.textContent = state[t.key] + t.unit;
      top.appendChild(nameEl);
      top.appendChild(valEl);

      var inp = document.createElement('input');
      inp.type = 'range';
      inp.min = String(t.min);
      inp.max = String(t.max);
      inp.step = String(t.step);
      inp.value = String(state[t.key]);
      inp.style.cssText = 'width:100%;margin:0.12rem 0 0;accent-color:#0E5E8C;';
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
      COLOR_SLOTS.forEach(function (slot) {
        colorInputs[slot.id].value = state.bars[slot.id];
      });
    }

    var actions = document.createElement('div');
    actions.style.cssText = 'display:flex;gap:0.4rem;margin-top:0.55rem;padding-top:0.45rem;border-top:1px solid #DFD6C3;';
    var copyBtn = document.createElement('button');
    copyBtn.type = 'button';
    copyBtn.textContent = 'Copy CSS Tokens';
    copyBtn.style.cssText = 'flex:1;font:inherit;font-weight:700;padding:0.3rem 0.5rem;border:1px solid #0E5E8C;background:#0E5E8C;color:#FFFFFF;cursor:pointer;border-radius:3px;';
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
      state = defaultState();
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
