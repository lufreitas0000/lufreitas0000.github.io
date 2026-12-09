(function (root) {
  'use strict';

  var OPTIN_KEY = 'lu_pwa_hub_optin';
  var FALLBACK_STORE_KEY = 'lu_research_hub_fallback_v1';
  var DB_NAME = 'lu_research_hub_v1';
  var DB_VERSION = 1;
  var STORES = ['reading_state', 'reading_queue', 'study_notes'];

  function resolveHubActivation(win, searchStr) {
    var ls = win && win.localStorage ? win.localStorage : null;
    var query = typeof searchStr === 'string' ? searchStr : (win && win.location ? win.location.search : '');
    if (ls && typeof query === 'string') {
      if (/[?&]hub=1(?:&|$)/.test(query)) ls.setItem(OPTIN_KEY, '1');
      else if (/[?&]hub=0(?:&|$)/.test(query)) ls.removeItem(OPTIN_KEY);
    }
    var standaloneMedia = Boolean(
      win && typeof win.matchMedia === 'function' && win.matchMedia('(display-mode: standalone)').matches
    );
    var iosStandalone = Boolean(win && win.navigator && win.navigator.standalone === true);
    var optedIn = Boolean(ls && ls.getItem(OPTIN_KEY) === '1');
    return standaloneMedia || iosStandalone || optedIn;
  }

  function diffUpdates(items, readingStateMap) {
    var list = Array.isArray(items) ? items : [];
    var states = readingStateMap || {};
    var updated = [];
    var fresh = [];
    var current = [];
    for (var i = 0; i < list.length; i++) {
      var item = list[i];
      if (!item || !item.id) continue;
      var rec = states[item.id] || null;
      if (!rec) {
        fresh.push(item);
      } else if (
        rec.last_read_sha &&
        rec.last_read_sha !== item.content_sha256 &&
        rec.seen_sha !== item.content_sha256
      ) {
        updated.push(item);
      } else {
        current.push(item);
      }
    }
    return { updated: updated, fresh: fresh, current: current, badgeCount: updated.length };
  }

  function _recordTimestamp(rec) {
    if (!rec || typeof rec !== 'object') return '';
    return String(rec.updated_at || rec.completed_at || rec.last_opened_at || rec.added_at || '');
  }

  function mergeHubExport(localData, importedData) {
    var loc = localData || {};
    var imp = importedData || {};
    var out = { reading_state: {}, reading_queue: {}, study_notes: {} };
    for (var s = 0; s < STORES.length; s++) {
      var store = STORES[s];
      var a = loc[store] || {};
      var b = imp[store] || {};
      var keys = {};
      Object.keys(a).forEach(function (k) { keys[k] = true; });
      Object.keys(b).forEach(function (k) { keys[k] = true; });
      Object.keys(keys).forEach(function (id) {
        var ra = a[id];
        var rb = b[id];
        if (ra && !rb) out[store][id] = ra;
        else if (rb && !ra) out[store][id] = rb;
        else out[store][id] = _recordTimestamp(rb) > _recordTimestamp(ra) ? rb : ra;
      });
    }
    return out;
  }

  function applyAppBadge(nav, unreadCount) {
    if (!nav) return false;
    var count = Number(unreadCount) || 0;
    try {
      if (count > 0 && typeof nav.setAppBadge === 'function') {
        nav.setAppBadge(count);
        return true;
      }
      if (count <= 0 && typeof nav.clearAppBadge === 'function') {
        nav.clearAppBadge();
        return true;
      }
    } catch (_err) {
      return false;
    }
    return false;
  }

  function createStorageAdapter(win) {
    var emptySnapshot = { reading_state: {}, reading_queue: {}, study_notes: {} };

    function readFallback() {
      try {
        var raw = win.localStorage.getItem(FALLBACK_STORE_KEY);
        if (!raw) return JSON.parse(JSON.stringify(emptySnapshot));
        var parsed = JSON.parse(raw);
        return mergeHubExport(emptySnapshot, parsed);
      } catch (_err) {
        return JSON.parse(JSON.stringify(emptySnapshot));
      }
    }

    function writeFallback(snapshot) {
      try {
        win.localStorage.setItem(FALLBACK_STORE_KEY, JSON.stringify(snapshot));
      } catch (_err) {}
    }

    function openDb() {
      return new Promise(function (resolve, reject) {
        if (!win.indexedDB || typeof win.indexedDB.open !== 'function') {
          reject(new Error('IndexedDB unavailable'));
          return;
        }
        var req = win.indexedDB.open(DB_NAME, DB_VERSION);
        req.onupgradeneeded = function (ev) {
          var db = ev.target.result;
          for (var i = 0; i < STORES.length; i++) {
            if (!db.objectStoreNames.contains(STORES[i])) {
              db.createObjectStore(STORES[i], { keyPath: 'id' });
            }
          }
        };
        req.onsuccess = function () { resolve(req.result); };
        req.onerror = function () { reject(req.error || new Error('IndexedDB error')); };
      });
    }

    function readAll() {
      return openDb().then(function (db) {
        return new Promise(function (resolve, reject) {
          var tx = db.transaction(STORES, 'readonly');
          var result = { reading_state: {}, reading_queue: {}, study_notes: {} };
          STORES.forEach(function (name) {
            var req = tx.objectStore(name).getAll();
            req.onsuccess = function () {
              var rows = req.result || [];
              rows.forEach(function (r) { if (r && r.id) result[name][r.id] = r; });
            };
          });
          tx.oncomplete = function () { resolve(result); };
          tx.onerror = function () { reject(tx.error); };
        });
      }).catch(function () {
        return readFallback();
      });
    }

    function putRecord(storeName, record) {
      var snap = readFallback();
      snap[storeName][record.id] = record;
      writeFallback(snap);
      return openDb().then(function (db) {
        return new Promise(function (resolve, reject) {
          var tx = db.transaction([storeName], 'readwrite');
          tx.objectStore(storeName).put(record);
          tx.oncomplete = function () { resolve(record); };
          tx.onerror = function () { reject(tx.error); };
        });
      }).catch(function () { return record; });
    }

    function deleteRecord(storeName, id) {
      var snap = readFallback();
      delete snap[storeName][id];
      writeFallback(snap);
      return openDb().then(function (db) {
        return new Promise(function (resolve, reject) {
          var tx = db.transaction([storeName], 'readwrite');
          tx.objectStore(storeName).delete(id);
          tx.oncomplete = function () { resolve(); };
          tx.onerror = function () { reject(tx.error); };
        });
      }).catch(function () {});
    }

    function replaceSnapshot(merged) {
      writeFallback(merged);
      return openDb().then(function (db) {
        return new Promise(function (resolve, reject) {
          var tx = db.transaction(STORES, 'readwrite');
          STORES.forEach(function (name) {
            var os = tx.objectStore(name);
            os.clear();
            Object.keys(merged[name] || {}).forEach(function (id) {
              os.put(merged[name][id]);
            });
          });
          tx.oncomplete = function () { resolve(merged); };
          tx.onerror = function () { reject(tx.error); };
        });
      }).catch(function () { return merged; });
    }

    return { readAll: readAll, putRecord: putRecord, deleteRecord: deleteRecord, replaceSnapshot: replaceSnapshot };
  }

  function registerServiceWorker(win, doc) {
    if (!win || !win.navigator || !win.navigator.serviceWorker) return;
    var loc = win.location || {};
    var proto = String(loc.protocol || '');
    var host = String(loc.hostname || '');
    var allowed = proto === 'https:' || host === 'localhost' || host === '127.0.0.1';
    if (!allowed) return;
    var prefix = (doc && doc.body && doc.body.getAttribute('data-root-prefix')) || '';
    win.navigator.serviceWorker.register(prefix + 'sw.js').catch(function () {});
  }

  function nowIso() {
    return new Date().toISOString();
  }

  function currentPageItem(doc, items) {
    var nodeId = (doc.body && doc.body.getAttribute('data-node-id')) || '';
    var list = Array.isArray(items) ? items : [];
    for (var i = 0; i < list.length; i++) {
      var item = list[i];
      if (!item || !item.id) continue;
      if (item.id === nodeId || ('seminar-' + item.id) === nodeId || ('feed-' + item.id) === nodeId) {
        return item;
      }
    }
    return null;
  }

  function initializePwaHub(win, doc) {
    var w = win || (typeof window !== 'undefined' ? window : null);
    var d = doc || (typeof document !== 'undefined' ? document : null);
    if (!w || !d || !d.body) return null;

    registerServiceWorker(w, d);

    if (!resolveHubActivation(w, w.location ? w.location.search : '')) {
      return null;
    }

    if (w.navigator && w.navigator.storage && typeof w.navigator.storage.persist === 'function') {
      w.navigator.storage.persist().catch(function () {});
    }

    var prefix = d.body.getAttribute('data-root-prefix') || '';
    var storage = createStorageAdapter(w);
    var cachedItems = [];
    var cachedSnapshot = { reading_state: {}, reading_queue: {}, study_notes: {} };
    var activeTab = 'updates';

    var pill = d.createElement('button');
    pill.type = 'button';
    pill.id = 'pwa-hub-pill';
    pill.className = 'pwa-hub-pill';
    pill.textContent = 'Hub';
    pill.setAttribute('aria-haspopup', 'dialog');
    pill.setAttribute('aria-expanded', 'false');

    var drawer = d.createElement('div');
    drawer.id = 'pwa-hub-drawer';
    drawer.className = 'pwa-hub-drawer';
    drawer.setAttribute('role', 'dialog');
    drawer.setAttribute('aria-modal', 'true');
    drawer.setAttribute('aria-label', 'Personal Research Hub');
    drawer.hidden = true;

    var panel = d.createElement('div');
    panel.className = 'pwa-hub-panel';
    drawer.appendChild(panel);
    d.body.appendChild(pill);
    d.body.appendChild(drawer);

    function closeDrawer() {
      drawer.hidden = true;
      pill.setAttribute('aria-expanded', 'false');
      pill.focus();
    }

    drawer.addEventListener('click', function (ev) {
      if (ev.target === drawer) closeDrawer();
    });
    d.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && !drawer.hidden) {
        if (typeof ev.preventDefault === 'function') ev.preventDefault();
        if (typeof ev.stopImmediatePropagation === 'function') ev.stopImmediatePropagation();
        closeDrawer();
      }
    }, true);

    pill.addEventListener('click', function () {
      drawer.hidden = !drawer.hidden;
      pill.setAttribute('aria-expanded', String(!drawer.hidden));
      if (!drawer.hidden) {
        renderDrawer();
        var closeBtnEl = panel.querySelector ? panel.querySelector('.pwa-hub-close') : null;
        if (closeBtnEl && typeof closeBtnEl.focus === 'function') closeBtnEl.focus();
      }
    });

    function refreshStateAndRender() {
      return fetch(prefix + 'updates.json', { cache: 'no-cache' })
        .then(function (r) { return r.ok ? r.json() : { items: [] }; })
        .catch(function () { return { items: [] }; })
        .then(function (payload) {
          cachedItems = Array.isArray(payload.items) ? payload.items : [];
          return storage.readAll();
        })
        .then(function (snap) {
          cachedSnapshot = snap;
          var diff = diffUpdates(cachedItems, snap.reading_state);
          applyAppBadge(w.navigator, diff.badgeCount);
          pill.textContent = diff.badgeCount > 0 ? 'Hub · ' + diff.badgeCount + ' updated' : 'Hub';
          renderDrawer();
          renderPageBar();
          maybeRestoreScroll();
        });
    }

    function maybeRestoreScroll() {
      var q = w.location ? String(w.location.search || '') : '';
      if (!/[?&]resume=1(?:&|$)/.test(q)) return;
      var item = currentPageItem(d, cachedItems);
      if (!item) return;
      var st = cachedSnapshot.reading_state[item.id];
      if (!st || !st.scroll_ratio) return;
      var maxY = Math.max(0, d.documentElement.scrollHeight - w.innerHeight);
      if (maxY > 0) w.scrollTo({ top: Math.round(maxY * st.scroll_ratio), behavior: 'auto' });
    }

    function renderPageBar() {
      var item = currentPageItem(d, cachedItems);
      if (!item) return;
      var mainEl = d.getElementById('main-content');
      if (!mainEl) return;
      var bar = d.getElementById('pwa-page-bar');
      if (!bar) {
        bar = d.createElement('section');
        bar.id = 'pwa-page-bar';
        bar.className = 'pwa-page-bar';
        bar.setAttribute('aria-label', 'Personal reading controls');
        mainEl.appendChild(bar);
      }
      bar.innerHTML = '';
      var rec = cachedSnapshot.reading_state[item.id] || null;
      var qRec = cachedSnapshot.reading_queue[item.id] || null;
      var noteRec = cachedSnapshot.study_notes[item.id] || null;

      var row = d.createElement('div');
      row.className = 'pwa-page-bar-row';

      if (rec && rec.last_read_sha && rec.last_read_sha !== item.content_sha256) {
        var badge = d.createElement('span');
        badge.className = 'pwa-update-notice';
        badge.textContent = 'Updated since you last read this';
        row.appendChild(badge);
      }

      var readBtn = d.createElement('button');
      readBtn.type = 'button';
      readBtn.className = 'pwa-hub-btn';
      var isRead = Boolean(rec && rec.status === 'read' && rec.last_read_sha === item.content_sha256);
      readBtn.setAttribute('aria-pressed', String(isRead));
      readBtn.textContent = isRead ? 'Read ✓' : 'Mark Read';
      readBtn.addEventListener('click', function () {
        var nextRec = {
          id: item.id,
          status: isRead ? 'unread' : 'read',
          last_read_sha: item.content_sha256,
          seen_sha: item.content_sha256,
          scroll_ratio: 1.0,
          last_opened_at: (rec && rec.last_opened_at) || nowIso(),
          completed_at: isRead ? '' : nowIso()
        };
        storage.putRecord('reading_state', nextRec).then(function () {
          cachedSnapshot.reading_state[item.id] = nextRec;
          var diff = diffUpdates(cachedItems, cachedSnapshot.reading_state);
          applyAppBadge(w.navigator, diff.badgeCount);
          pill.textContent = diff.badgeCount > 0 ? 'Hub · ' + diff.badgeCount + ' updated' : 'Hub';
          renderPageBar();
          if (!drawer.hidden) renderDrawer();
        });
      });
      row.appendChild(readBtn);

      var queueBtn = d.createElement('button');
      queueBtn.type = 'button';
      queueBtn.className = 'pwa-hub-btn';
      queueBtn.setAttribute('aria-pressed', String(Boolean(qRec)));
      queueBtn.textContent = qRec ? 'In Queue ✓' : 'Add to Queue';
      queueBtn.addEventListener('click', function () {
        if (qRec) {
          storage.deleteRecord('reading_queue', item.id).then(function () {
            delete cachedSnapshot.reading_queue[item.id];
            renderPageBar();
            if (!drawer.hidden) renderDrawer();
          });
        } else {
          var nextQ = { id: item.id, added_at: nowIso(), priority: 1, device_note: '' };
          storage.putRecord('reading_queue', nextQ).then(function () {
            cachedSnapshot.reading_queue[item.id] = nextQ;
            renderPageBar();
            if (!drawer.hidden) renderDrawer();
          });
        }
      });
      row.appendChild(queueBtn);
      bar.appendChild(row);

      var details = d.createElement('details');
      var sum = d.createElement('summary');
      sum.textContent = noteRec && noteRec.text ? 'Personal study note (saved)' : 'Add personal study note';
      var ta = d.createElement('textarea');
      ta.className = 'pwa-study-note-input';
      ta.value = (noteRec && noteRec.text) || '';
      ta.placeholder = 'Marginal reminder stored strictly on your device...';
      var saveNoteBtn = d.createElement('button');
      saveNoteBtn.type = 'button';
      saveNoteBtn.className = 'pwa-hub-btn';
      saveNoteBtn.textContent = 'Save Note';
      saveNoteBtn.addEventListener('click', function () {
        var nextNote = { id: item.id, text: ta.value, updated_at: nowIso() };
        storage.putRecord('study_notes', nextNote).then(function () {
          cachedSnapshot.study_notes[item.id] = nextNote;
          sum.textContent = nextNote.text ? 'Personal study note (saved)' : 'Add personal study note';
        });
      });
      details.appendChild(sum);
      details.appendChild(ta);
      details.appendChild(saveNoteBtn);
      bar.appendChild(details);
    }

    function renderDrawer() {
      panel.innerHTML = '';
      var hdr = d.createElement('div');
      hdr.className = 'pwa-hub-header';
      var h2 = d.createElement('h2');
      h2.textContent = 'Updates & Reading Hub';
      var closeBtn = d.createElement('button');
      closeBtn.type = 'button';
      closeBtn.className = 'pwa-hub-btn pwa-hub-close';
      closeBtn.textContent = 'Close';
      closeBtn.addEventListener('click', closeDrawer);
      hdr.appendChild(h2);
      hdr.appendChild(closeBtn);
      panel.appendChild(hdr);

      var diff = diffUpdates(cachedItems, cachedSnapshot.reading_state);
      var tabs = d.createElement('div');
      tabs.className = 'pwa-hub-tabs';
      [
        ['updates', 'Updated (' + (diff.updated.length + diff.fresh.length) + ')'],
        ['queue', 'Continue & Queue']
      ].forEach(function (pair) {
        var b = d.createElement('button');
        b.type = 'button';
        b.className = 'pwa-hub-btn';
        b.setAttribute('aria-pressed', String(activeTab === pair[0]));
        b.textContent = pair[1];
        b.addEventListener('click', function () {
          activeTab = pair[0];
          renderDrawer();
        });
        tabs.appendChild(b);
      });
      panel.appendChild(tabs);

      var ul = d.createElement('ul');
      ul.className = 'pwa-hub-list';
      if (activeTab === 'updates') {
        if (diff.updated.length > 0) {
          var markAllBtn = d.createElement('button');
          markAllBtn.type = 'button';
          markAllBtn.className = 'pwa-hub-btn';
          markAllBtn.textContent = 'Mark all seen';
          markAllBtn.addEventListener('click', function () {
            var ops = diff.updated.map(function (it) {
              var prev = cachedSnapshot.reading_state[it.id] || { id: it.id, status: 'unread', scroll_ratio: 0 };
              var nextRec = Object.assign({}, prev, {
                seen_sha: it.content_sha256,
                last_read_sha: prev.last_read_sha || it.content_sha256,
                last_opened_at: nowIso()
              });
              cachedSnapshot.reading_state[it.id] = nextRec;
              return storage.putRecord('reading_state', nextRec);
            });
            Promise.all(ops).then(function () {
              applyAppBadge(w.navigator, 0);
              pill.textContent = 'Hub';
              renderDrawer();
              renderPageBar();
            });
          });
          panel.appendChild(markAllBtn);
        }
        var combined = diff.updated.map(function (it) { return { tag: 'Updated', item: it }; })
          .concat(diff.fresh.map(function (it) { return { tag: 'New / Unread', item: it }; }));
        if (!combined.length) {
          var emptyLi = d.createElement('li');
          emptyLi.className = 'pwa-hub-item-meta';
          emptyLi.textContent = 'Everything synced up to ' + (cachedItems.length) + ' public pages.';
          ul.appendChild(emptyLi);
        }
        combined.slice(0, 24).forEach(function (entry) {
          var li = d.createElement('li');
          li.className = 'pwa-hub-item';
          var a = d.createElement('a');
          a.href = prefix + entry.item.url;
          a.textContent = entry.item.title;
          var meta = d.createElement('div');
          meta.className = 'pwa-hub-item-meta';
          meta.textContent = entry.tag + ' · ' + entry.item.section + ' · ' + (entry.item.revised_at || entry.item.date);
          var seenBtn = d.createElement('button');
          seenBtn.type = 'button';
          seenBtn.className = 'pwa-hub-btn';
          seenBtn.textContent = 'Mark seen';
          seenBtn.addEventListener('click', function () {
            var prev = cachedSnapshot.reading_state[entry.item.id] || { id: entry.item.id, status: 'unread', scroll_ratio: 0 };
            var nextRec = Object.assign({}, prev, {
              seen_sha: entry.item.content_sha256,
              last_read_sha: prev.last_read_sha || entry.item.content_sha256,
              last_opened_at: nowIso()
            });
            storage.putRecord('reading_state', nextRec).then(function () {
              cachedSnapshot.reading_state[entry.item.id] = nextRec;
              var d2 = diffUpdates(cachedItems, cachedSnapshot.reading_state);
              applyAppBadge(w.navigator, d2.badgeCount);
              pill.textContent = d2.badgeCount > 0 ? 'Hub · ' + d2.badgeCount + ' updated' : 'Hub';
              renderDrawer();
            });
          });
          li.appendChild(a);
          li.appendChild(meta);
          li.appendChild(seenBtn);
          ul.appendChild(li);
        });
        if (combined.length > 24) {
          var truncLi = d.createElement('li');
          truncLi.className = 'pwa-hub-item-meta';
          truncLi.textContent = 'Showing 24 of ' + combined.length + ' items — mark items seen to reveal older entries.';
          ul.appendChild(truncLi);
        }
      } else {
        var itemMap = {};
        cachedItems.forEach(function (it) { itemMap[it.id] = it; });
        var queueIds = Object.keys(cachedSnapshot.reading_queue);
        var progIds = Object.keys(cachedSnapshot.reading_state).filter(function (id) {
          var st = cachedSnapshot.reading_state[id];
          return st && st.status === 'in_progress' && !cachedSnapshot.reading_queue[id];
        });
        var mergedIds = queueIds.concat(progIds);
        if (!mergedIds.length) {
          var noneLi = d.createElement('li');
          noneLi.className = 'pwa-hub-item-meta';
          noneLi.textContent = 'No queued or in-progress notes yet.';
          ul.appendChild(noneLi);
        }
        mergedIds.forEach(function (id) {
          var it = itemMap[id];
          if (!it) return;
          var li = d.createElement('li');
          li.className = 'pwa-hub-item';
          var a = d.createElement('a');
          a.href = prefix + it.url + '?resume=1';
          a.textContent = it.title;
          var st = cachedSnapshot.reading_state[id];
          var meta = d.createElement('div');
          meta.className = 'pwa-hub-item-meta';
          meta.textContent = (cachedSnapshot.reading_queue[id] ? 'Queued' : 'In progress') +
            (st && st.scroll_ratio ? ' · ' + Math.round(st.scroll_ratio * 100) + '%' : '');
          li.appendChild(a);
          li.appendChild(meta);
          ul.appendChild(li);
        });
      }
      panel.appendChild(ul);

      var transfer = d.createElement('div');
      transfer.className = 'pwa-hub-transfer';
      var tTitle = d.createElement('div');
      tTitle.className = 'pwa-hub-item-meta';
      tTitle.textContent = 'iPhone ↔ iPad On-Device JSON Transfer';
      var tRow = d.createElement('div');
      tRow.className = 'pwa-page-bar-row';

      var expBtn = d.createElement('button');
      expBtn.type = 'button';
      expBtn.className = 'pwa-hub-btn';
      expBtn.textContent = 'Export JSON';
      expBtn.addEventListener('click', function () {
        var blobText = JSON.stringify(cachedSnapshot, null, 2);
        var blob = new Blob([blobText], { type: 'application/json' });
        var file = typeof File === 'function' ? new File([blob], 'lu-reading-state.json', { type: 'application/json' }) : null;
        if (file && w.navigator && typeof w.navigator.canShare === 'function' && w.navigator.canShare({ files: [file] })) {
          w.navigator.share({ files: [file], title: 'Lu Physics Reading State' }).catch(function () {});
          return;
        }
        var url = URL.createObjectURL(blob);
        var link = d.createElement('a');
        link.href = url;
        link.download = 'lu-reading-state.json';
        d.body.appendChild(link);
        link.click();
        link.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
      });

      var impBtn = d.createElement('button');
      impBtn.type = 'button';
      impBtn.className = 'pwa-hub-btn';
      impBtn.textContent = 'Import JSON';
      var impInput = d.createElement('input');
      impInput.type = 'file';
      impInput.accept = 'application/json';
      impInput.hidden = true;
      impInput.setAttribute('aria-hidden', 'true');
      impBtn.addEventListener('click', function () {
        if (typeof impInput.click === 'function') impInput.click();
      });
      impInput.addEventListener('change', function () {
        var f = impInput.files && impInput.files[0];
        if (!f) return;
        f.text().then(function (txt) {
          var parsed = JSON.parse(txt);
          var merged = mergeHubExport(cachedSnapshot, parsed);
          return storage.replaceSnapshot(merged);
        }).then(function (merged) {
          cachedSnapshot = merged;
          renderDrawer();
          renderPageBar();
        }).catch(function () {});
      });

      tRow.appendChild(expBtn);
      tRow.appendChild(impBtn);
      tRow.appendChild(impInput);
      transfer.appendChild(tTitle);
      transfer.appendChild(tRow);
      panel.appendChild(transfer);
    }

    var scrollTimer = null;
    w.addEventListener('scroll', function () {
      if (scrollTimer) return;
      scrollTimer = setTimeout(function () {
        scrollTimer = null;
        var item = currentPageItem(d, cachedItems);
        if (!item) return;
        var maxY = Math.max(1, d.documentElement.scrollHeight - w.innerHeight);
        var ratio = Math.min(1, Math.max(0, w.scrollY / maxY));
        var prev = cachedSnapshot.reading_state[item.id] || {};
        var hasUnackedUpdate = Boolean(
          prev.last_read_sha &&
          prev.last_read_sha !== item.content_sha256 &&
          prev.seen_sha !== item.content_sha256
        );
        var nextRec = {
          id: item.id,
          status: prev.status === 'read' ? 'read' : 'in_progress',
          last_read_sha: prev.last_read_sha || item.content_sha256,
          seen_sha: hasUnackedUpdate ? (prev.seen_sha || prev.last_read_sha) : item.content_sha256,
          scroll_ratio: Math.round(ratio * 100) / 100,
          last_opened_at: nowIso(),
          completed_at: prev.completed_at || ''
        };
        cachedSnapshot.reading_state[item.id] = nextRec;
        storage.putRecord('reading_state', nextRec);
      }, 600);
    }, { passive: true });

    refreshStateAndRender();
    return { refreshStateAndRender: refreshStateAndRender };
  }

  root.__LU_PWA_HUB__ = {
    resolveHubActivation: resolveHubActivation,
    diffUpdates: diffUpdates,
    mergeHubExport: mergeHubExport,
    applyAppBadge: applyAppBadge,
    currentPageItem: currentPageItem,
    initializePwaHub: initializePwaHub
  };

  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', function () {
        initializePwaHub(window, document);
      });
    } else {
      initializePwaHub(window, document);
    }
  }
})(typeof globalThis !== 'undefined' ? globalThis : window);
