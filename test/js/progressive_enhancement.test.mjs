import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import vm from "node:vm";

const JS_DIR = path.resolve(import.meta.dirname, "../../site/assets/js");

function makeElement(id, attrs = {}) {
  const listeners = new Map();
  const classes = new Set();
  const attrMap = new Map(Object.entries(attrs));
  let focused = false;
  return {
    id,
    hidden: Boolean(attrs.hidden),
    value: attrs.value || "",
    textContent: "",
    focused: () => focused,
    focus() { focused = true; },
    addEventListener(type, fn) {
      if (!listeners.has(type)) listeners.set(type, []);
      listeners.get(type).push(fn);
    },
    dispatch(type, event = {}) {
      for (const fn of listeners.get(type) || []) fn(event);
    },
    getAttribute(name) { return attrMap.has(name) ? attrMap.get(name) : null; },
    setAttribute(name, val) { attrMap.set(name, String(val)); },
    classList: {
      add(c) { classes.add(c); },
      remove(c) { classes.delete(c); },
      toggle(c, force) { force ? classes.add(c) : classes.delete(c); },
      contains(c) { return classes.has(c); },
    },
    contains(target) { return target === this; },
    querySelector() { return null; },
  };
}

test("site_navigation.js activates js-nav-ready, mobile toggle, and Escape focus restore", () => {
  const nav = makeElement("floating-navigation", { hidden: true });
  const toggle = makeElement("quick-menu-toggle", { "aria-expanded": "false" });
  const panel = makeElement("quick-menu-panel", { hidden: true });
  const firstLink = makeElement("first-nav-link");
  panel.querySelector = (sel) => (sel === "a" ? firstLink : null);
  const topButton = makeElement("back-to-top", { hidden: true });
  const rootEl = makeElement("html");

  const docListeners = new Map();
  const winListeners = new Map();
  let mobileMatches = true;
  let scrollCalls = 0;

  const sandbox = {
    document: {
      readyState: "complete",
      documentElement: rootEl,
      getElementById: (id) => ({
        "floating-navigation": nav,
        "quick-menu-toggle": toggle,
        "quick-menu-panel": panel,
        "back-to-top": topButton,
      })[id] || null,
      addEventListener(type, fn) {
        if (!docListeners.has(type)) docListeners.set(type, []);
        docListeners.get(type).push(fn);
      },
    },
    window: {
      scrollY: 0,
      matchMedia(query) {
        if (query.includes("max-width: 720px")) return { matches: mobileMatches };
        if (query.includes("prefers-reduced-motion")) return { matches: true };
        return { matches: false };
      },
      scrollTo(opts) {
        scrollCalls += 1;
        assert.equal(opts.behavior, "auto");
      },
      addEventListener(type, fn) {
        if (!winListeners.has(type)) winListeners.set(type, []);
        winListeners.get(type).push(fn);
      },
    },
  };

  const code = fs.readFileSync(path.join(JS_DIR, "site_navigation.js"), "utf8");
  vm.runInNewContext(code, sandbox);

  assert.equal(rootEl.classList.contains("js-nav-ready"), true);
  assert.equal(nav.hidden, false, "Floating quick-menu must appear on mobile");
  assert.equal(topButton.hidden, true, "Back-to-top stays hidden at scrollY=0");

  toggle.dispatch("click");
  assert.equal(panel.hidden, false);
  assert.equal(toggle.getAttribute("aria-expanded"), "true");
  assert.equal(firstLink.focused(), true);

  for (const fn of docListeners.get("keydown") || []) fn({ key: "Escape" });
  assert.equal(panel.hidden, true);
  assert.equal(toggle.getAttribute("aria-expanded"), "false");
  assert.equal(toggle.focused(), true);

  topButton.dispatch("click");
  assert.equal(scrollCalls, 1);

  mobileMatches = false;
  for (const fn of winListeners.get("resize") || []) fn();
  assert.equal(nav.hidden, true, "Floating quick-menu hides at top of desktop");
});

test("feed_filter.js progressively reveals controls, filters cards, and updates aria-pressed", () => {
  const wrapper = makeElement("wrapper", { hidden: true });
  const toggle = makeElement("feed-search-toggle", { "aria-expanded": "false" });
  const input = makeElement("feed-search-input", { hidden: true });
  const status = makeElement("feed-count-status");
  const emptyNotice = makeElement("feed-empty-notice", { hidden: true });

  const btnAll = makeElement("b-all", { "data-filter": "all", "aria-pressed": "true" });
  const btnProj = makeElement("b-proj", { "data-filter": "project", "aria-pressed": "false" });
  const btnLog = makeElement("b-log", { "data-filter": "daily-log", "aria-pressed": "false" });

  const card1 = makeElement("c1", { "data-kind": "project", "data-search": "kitaev majorana mean-field" });
  const card2 = makeElement("c2", { "data-kind": "daily-log", "data-search": "rule 08 bayesian hypothesis" });

  const sandbox = {
    document: {
      readyState: "complete",
      getElementById: (id) => ({
        "feed-search-toggle": toggle,
        "feed-search-input": input,
        "feed-count-status": status,
        "feed-empty-notice": emptyNotice,
      })[id] || null,
      querySelector: (sel) => (sel === ".feed-controls-wrapper" ? wrapper : null),
      querySelectorAll: (sel) => {
        if (sel === ".feed-card") return [card1, card2];
        if (sel === ".feed-filter-btn") return [btnAll, btnProj, btnLog];
        return [];
      },
      addEventListener() {},
    },
    window: {},
  };

  const code = fs.readFileSync(path.join(JS_DIR, "feed_filter.js"), "utf8");
  vm.runInNewContext(code, sandbox);

  assert.equal(wrapper.hidden, false, "Feed controls must reveal when JS loads");
  assert.equal(status.textContent, "Showing 2 of 2 notes");

  sandbox.window.setFeedCategory("daily-log");
  assert.equal(card1.hidden, true);
  assert.equal(card2.hidden, false);
  assert.equal(btnLog.getAttribute("aria-pressed"), "true");
  assert.equal(btnAll.getAttribute("aria-pressed"), "false");
  assert.equal(status.textContent, "Showing 1 of 2 notes");

  input.value = "nonexistentterm";
  sandbox.window.applyFeedSearchAndFilters();
  assert.equal(card2.hidden, true);
  assert.equal(emptyNotice.hidden, false);

  sandbox.window.resetFeedSearchAndFilters();
  assert.equal(card1.hidden, false);
  assert.equal(card2.hidden, false);
  assert.equal(emptyNotice.hidden, true);
  assert.equal(btnAll.getAttribute("aria-pressed"), "true");
});

test("site_navigation.js handles Escape close and MathJax re-typeset on Tufte sidenotes", () => {
  const summary = makeElement("sn-summary");
  const note = makeElement("sn-1");
  note.open = false;
  note.querySelector = (sel) => (sel === "summary" ? summary : null);

  const docListeners = new Map();
  let typesetCalls = 0;
  const sandbox = {
    document: {
      readyState: "complete",
      documentElement: makeElement("html"),
      getElementById: () => null,
      querySelectorAll: (sel) => (sel === "details.tufte-sidenote" ? [note] : []),
      addEventListener(type, fn) {
        if (!docListeners.has(type)) docListeners.set(type, []);
        docListeners.get(type).push(fn);
      },
    },
    window: {
      MathJax: {
        typesetPromise(els) {
          typesetCalls += 1;
          assert.equal(els.length, 1);
          assert.equal(els[0], note);
          return Promise.resolve();
        },
      },
    },
  };

  const code = fs.readFileSync(path.join(JS_DIR, "site_navigation.js"), "utf8");
  vm.runInNewContext(code, sandbox);

  note.open = true;
  note.dispatch("toggle");
  assert.equal(typesetCalls, 1);

  for (const fn of docListeners.get("keydown") || []) fn({ key: "Escape" });
  assert.equal(note.open, false);
  assert.equal(summary.focused(), true);
});
