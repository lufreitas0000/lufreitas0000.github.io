import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import vm from "node:vm";

const JS_DIR = path.resolve(import.meta.dirname, "../../site/assets/js");

function makeNode(tag, attrs = {}) {
  const listeners = new Map();
  const attrMap = new Map(Object.entries(attrs));
  const children = [];
  return {
    tagName: tag.toUpperCase(),
    id: attrs.id || "",
    className: "",
    type: attrs.type || "",
    hidden: Boolean(attrs.hidden),
    textContent: "",
    innerHTML: "",
    value: "",
    children,
    setAttribute(k, v) { attrMap.set(k, String(v)); if (k === "id") this.id = String(v); },
    getAttribute(k) { return attrMap.has(k) ? attrMap.get(k) : null; },
    appendChild(c) { children.push(c); return c; },
    remove() {},
    focus() { this._focused = true; },
    closest() { return null; },
    querySelector(sel) {
      if (sel.includes("img")) return this._img || null;
      if (sel.includes("caption")) return this._cap || null;
      if (sel.includes("close")) return this._close || null;
      return null;
    },
    addEventListener(t, fn) {
      if (!listeners.has(t)) listeners.set(t, []);
      listeners.get(t).push(fn);
    },
    dispatch(t, ev = {}) {
      for (const fn of listeners.get(t) || []) fn(ev);
    },
  };
}

function loadPwaHub(options = {}) {
  const store = new Map(Object.entries(options.localStorageInit || {}));
  const docListeners = new Map();
  const winListeners = new Map();
  const appended = [];
  const body = makeNode("body", {
    "data-root-prefix": options.rootPrefix || "../../",
    "data-node-id": options.nodeId || "feed-kitaev-mf",
  });
  body.appendChild = (el) => { appended.push(el); return el; };

  let badgeCalls = [];
  let swRegistered = null;
  const sandbox = {
    globalThis: null,
    URL: { createObjectURL: () => "blob:test", revokeObjectURL() {} },
    Blob: class {},
    Promise,
    setTimeout,
    document: {
      readyState: "complete",
      body,
      documentElement: { scrollHeight: 2000 },
      createElement: (tag) => {
        const n = makeNode(tag);
        if (tag === "div") {
          n._img = makeNode("img");
          n._cap = makeNode("p");
          n._close = makeNode("button");
        }
        return n;
      },
      getElementById: (id) => (id === "main-content" ? body : null),
      querySelectorAll: () => options.queryImgs || [],
      addEventListener(t, fn) {
        if (!docListeners.has(t)) docListeners.set(t, []);
        docListeners.get(t).push(fn);
      },
    },
    window: {
      innerHeight: 900,
      scrollY: 0,
      location: {
        protocol: options.protocol || "https:",
        hostname: "lufreitas0000.github.io",
        search: options.search || "",
      },
      localStorage: {
        getItem: (k) => (store.has(k) ? store.get(k) : null),
        setItem: (k, v) => store.set(k, String(v)),
        removeItem: (k) => store.delete(k),
      },
      matchMedia: (q) => ({
        matches: Boolean(options.standalone && q.includes("display-mode: standalone")),
      }),
      navigator: {
        standalone: Boolean(options.iosStandalone),
        setAppBadge: (n) => badgeCalls.push(["set", n]),
        clearAppBadge: () => badgeCalls.push(["clear", 0]),
        serviceWorker: {
          register: (url) => { swRegistered = url; return Promise.resolve(); },
        },
        storage: { persist: () => Promise.resolve(true) },
      },
      scrollTo() {},
      addEventListener(t, fn) {
        if (!winListeners.has(t)) winListeners.set(t, []);
        winListeners.get(t).push(fn);
      },
    },
    fetch: () => Promise.resolve({ ok: true, json: () => Promise.resolve({ items: options.items || [] }) }),
  };
  sandbox.window.document = sandbox.document;
  sandbox.globalThis = sandbox;

  const code = fs.readFileSync(path.join(JS_DIR, "pwa_hub.js"), "utf8");
  vm.runInNewContext(code, sandbox);
  return { api: sandbox.__LU_PWA_HUB__, appended, store, badgeCalls, swRegistered, docListeners };
}

test("pwa_hub.js stays 100% inert in normal browser mode and registers sw on https", () => {
  const env = loadPwaHub({ standalone: false, search: "" });
  assert.equal(env.appended.length, 0, "Public browser must render zero hub DOM elements");
  assert.equal(env.swRegistered, "../../sw.js");
});

test("pwa_hub.js activates via ?hub=1 / standalone and clears cleanly via ?hub=0", () => {
  const onEnv = loadPwaHub({ search: "?hub=1", items: [] });
  assert.equal(onEnv.store.get("lu_pwa_hub_optin"), "1");
  assert.equal(onEnv.appended.some((el) => el.id === "pwa-hub-pill"), true);
  assert.equal(onEnv.appended.some((el) => el.id === "pwa-hub-drawer"), true);

  const offEnv = loadPwaHub({ search: "?hub=0", localStorageInit: { lu_pwa_hub_optin: "1" } });
  assert.equal(offEnv.store.has("lu_pwa_hub_optin"), false);
  assert.equal(offEnv.appended.length, 0);
});

test("diffUpdates, mergeHubExport, and applyAppBadge work accurately", () => {
  const { api } = loadPwaHub();
  const items = [
    { id: "a", content_sha256: "sha-new" },
    { id: "b", content_sha256: "sha-v2" },
    { id: "c", content_sha256: "sha-v1" },
  ];
  const diff = api.diffUpdates(items, {
    b: { id: "b", last_read_sha: "sha-v1", seen_sha: "sha-v1" },
    c: { id: "c", last_read_sha: "sha-v1", seen_sha: "sha-v1" },
  });
  assert.equal(diff.fresh.map((i) => i.id).join(","), "a");
  assert.equal(diff.updated.map((i) => i.id).join(","), "b");
  assert.equal(diff.current.map((i) => i.id).join(","), "c");
  assert.equal(diff.badgeCount, 1);

  const merged = api.mergeHubExport(
    {
      reading_state: { x: { id: "x", status: "in_progress", last_opened_at: "2026-12-06T10:00:00Z" } },
      reading_queue: { q1: { id: "q1", added_at: "2026-12-06T09:00:00Z" } },
      study_notes: {},
    },
    {
      reading_state: { x: { id: "x", status: "read", last_opened_at: "2026-12-06T12:00:00Z" } },
      reading_queue: {},
      study_notes: { x: { id: "x", text: "Check Eq. 12", updated_at: "2026-12-06T12:05:00Z" } },
    },
  );
  assert.equal(merged.reading_state.x.status, "read");
  assert.equal(merged.reading_queue.q1.id, "q1");
  assert.equal(merged.study_notes.x.text, "Check Eq. 12");

  const calls = [];
  const nav = { setAppBadge: (n) => calls.push(["set", n]), clearAppBadge: () => calls.push(["clear", 0]) };
  assert.equal(api.applyAppBadge(nav, 3), true);
  assert.equal(api.applyAppBadge(nav, 0), true);
  assert.deepEqual(calls, [["set", 3], ["clear", 0]]);
  assert.equal(api.applyAppBadge({}, 3), false);

  const sampleItems = [
    { id: "fixed-point-dynamics-and-basins", section: "seminar" },
    { id: "feed-kitaev-mf", section: "feed" },
  ];
  const semDoc = { body: makeNode("body", { "data-node-id": "seminar-fixed-point-dynamics-and-basins" }) };
  const feedDoc = { body: makeNode("body", { "data-node-id": "feed-kitaev-mf" }) };
  assert.equal(api.currentPageItem(semDoc, sampleItems)?.id, "fixed-point-dynamics-and-basins");
  assert.equal(api.currentPageItem(feedDoc, sampleItems)?.id, "feed-kitaev-mf");
});

test("lightbox.js opens on click and closes on Escape restoring focus", () => {
  const img = makeNode("img", { src: "fig.svg", alt: "Phase diagram" });
  let dialogEl = null;
  const docListeners = new Map();
  const sandbox = {
    globalThis: null,
    document: {
      readyState: "complete",
      body: { appendChild: (el) => { dialogEl = el; return el; } },
      createElement: (tag) => {
        const n = makeNode(tag);
        if (tag === "div") {
          const zImg = makeNode("img");
          const cap = makeNode("p");
          const cBtn = makeNode("button");
          n.querySelector = (sel) => {
            if (sel.includes("img")) return zImg;
            if (sel.includes("caption")) return cap;
            if (sel.includes("close")) return cBtn;
            return null;
          };
        }
        return n;
      },
      querySelectorAll: () => [img],
      addEventListener(t, fn) {
        if (!docListeners.has(t)) docListeners.set(t, []);
        docListeners.get(t).push(fn);
      },
    },
  };
  sandbox.globalThis = sandbox;
  const code = fs.readFileSync(path.join(JS_DIR, "lightbox.js"), "utf8");
  vm.runInNewContext(code, sandbox);

  img.dispatch("click");
  assert.ok(dialogEl);
  assert.equal(dialogEl.hidden, false);
  for (const fn of docListeners.get("keydown") || []) fn({ key: "Escape" });
  assert.equal(dialogEl.hidden, true);
  assert.equal(img._focused, true);
});
