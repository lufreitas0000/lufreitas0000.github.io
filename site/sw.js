const BUILD_ID = "__BUILD_ID__";
const STATIC_CACHE = "lu-site-" + BUILD_ID;
const MATHJAX_CACHE = "lu-mathjax-v1";
const CORE_SHELL = [
  "./",
  "index.html",
  "research.html",
  "about.html",
  "notes/index.html",
  "seminars/index.html",
  "styles/custom.css",
  "assets/js/site_navigation.js",
  "assets/js/feed_filter.js",
  "assets/js/glossary_hovercard.js",
  "assets/js/lightbox.js",
  "assets/js/pwa_hub.js",
  "glossary-index.json",
  "updates.json",
  "manifest.webmanifest"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(STATIC_CACHE).then((cache) => cache.addAll(CORE_SHELL)).catch(() => undefined)
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((k) => k.startsWith("lu-site-") && k !== STATIC_CACHE)
          .map((k) => caches.delete(k))
      )
    )
  );
  self.clients.claim();
});

function isBypassedPath(url) {
  return (
    url.pathname.includes("/__review/") ||
    url.pathname.includes("/fixtures_site/") ||
    url.pathname.includes("/_preview_vault/")
  );
}

function isHtmlNavigationRequest(req) {
  if (req.mode === "navigate") return true;
  const accept = req.headers.get("accept") || "";
  return accept.includes("text/html");
}

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.protocol !== "http:" && url.protocol !== "https:") return;

  if (url.origin === "https://cdn.jsdelivr.net" && url.pathname.startsWith("/npm/mathjax@3/")) {
    event.respondWith(
      caches.open(MATHJAX_CACHE).then(async (cache) => {
        const hit = await cache.match(req);
        if (hit) return hit;
        const fresh = await fetch(req);
        if (fresh && fresh.ok) cache.put(req, fresh.clone());
        return fresh;
      })
    );
    return;
  }

  if (url.origin !== self.location.origin || isBypassedPath(url)) return;

  if (isHtmlNavigationRequest(req) || url.pathname.endsWith("/updates.json")) {
    event.respondWith(
      caches.open(STATIC_CACHE).then(async (cache) => {
        try {
          const fresh = await fetch(req);
          if (fresh && fresh.ok) {
            cache.put(req, fresh.clone());
            return fresh;
          }
          if (fresh && fresh.status < 500) {
            return fresh;
          }
          const cached = await cache.match(req);
          return cached || fresh;
        } catch (_err) {
          const cached = await cache.match(req);
          return cached || new Response("Offline", { status: 503, statusText: "Offline" });
        }
      })
    );
    return;
  }

  event.respondWith(
    caches.open(STATIC_CACHE).then(async (cache) => {
      const cached = await cache.match(req);
      if (cached) return cached;
      try {
        const fresh = await fetch(req);
        if (fresh && fresh.ok) cache.put(req, fresh.clone());
        return fresh;
      } catch (_err) {
        return new Response("Offline", { status: 503, statusText: "Offline" });
      }
    })
  );
});
