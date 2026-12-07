# iPhone & iPad Progressive Web App (PWA) and Personal Research Hub Specification (`PWA_AND_PERSONAL_HUB_SPEC.md`)

**Status:** Owner-approved technical & UX blueprint (December 6, 2026), linked to [GitHub Issue #26](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/26) and [Issue #24](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/24).

**Design Goal:** Turn `lufreitas0000.github.io` into a **zero-framework, ultra-fast, offline-capable iPhone & iPad Progressive Web App (PWA)** that serves two strictly separated roles without compromising either:
1. **For public web visitors (standard desktop/mobile browser):** A calm, distraction-free, archival warm-parchment academic website—**zero personal tracker UI, zero badges, zero popups**.
2. **For the owner in standalone Home-Screen PWA mode (`display-mode: standalone`):** A personal pocket research hub with **in-app "What's New / Updated Courses" change detection**, **on-device reading progress & queue tracking**, **offline reading (including MathJax)**, and **optional private `ntfy` deploy alerts**.

---

## 1. Visual Palette: Refined Warm Parchment (Strictly No Dark Mode)

The owner explicitly rejected dark mode in favor of **perfecting a single, restful warm-parchment palette** comfortable in both daylight and evening OLED reading on iPhone and iPad.

Current inspection of `site/styles/custom.css` shows two concrete flaws: `--bg-paper: #FAF6EE` has high relative luminance (~0.93, creating slight OLED glare in dim rooms), and `--ink-quiet: #7A756D` drops to ~`4.1:1` contrast (below WCAG AA `4.5:1` for small text). The refined archival vellum tokens below preserve the exact Kitaev RGB and LaTeX PDF accent identity while lowering glare and lifting every text token cleanly above WCAG AA+:

| CSS Token | Previous | Refined Warm Vellum | Role & Contrast vs. `#F4EFE3` |
| :--- | :--- | :--- | :--- |
| `--bg-paper` | `#FAF6EE` | **`#F4EFE3`** | Primary reading canvas + iOS `theme-color` / PWA `background_color` (gentle archival cream, zero white glare) |
| `--bg-subtle` | `#F3EDE0` | **`#ECE4D3`** | Interactive card hover tint, subtle callout wash, mobile bottom bar & PWA drawer surface |
| `--ink-primary` | `#2B2B2B` | **`#26231F`** | Warm espresso-charcoal body prose (`> 13:1` WCAG AAA) |
| `--ink-secondary` | `#484848` | **`#433E38`** | Subtitles, captions, lead prose (`> 8.5:1` WCAG AAA) |
| `--ink-muted` | `#6E6A63` | **`#5C554C`** | Card dates, metadata, secondary labels (`> 6.0:1` WCAG AA+) |
| `--ink-quiet` | `#7A756D` | **`#5C554C`** | Unified with `--ink-muted` so no small caption ever drops below WCAG AA |
| `--bond-z-blue` | `#00639A` | **`#005A8D`** | Hyperlinks & focus rings (`> 6.3:1` WCAG AA+) |
| `--rule-stone` | `#D5CBB9` | **`#CFC4AE`** | Crisp `1px` warm stone hairlines |
| `--rule-soft` | `#E5DECFE6` | **`#DFD6C3`** | Subtle card dividers |

*Keep existing Kitaev RGB accents (`--bond-x-red`, `--bond-y-green`) and LaTeX PDF accents (`--pdf-navy`, `--pdf-teal`, `--pdf-ochre`, `--pdf-crimson`) intact, auditing pill text contrast on `#F4EFE3` / `#ECE4D3`.*

---

## 2. iOS / iPadOS Standalone PWA Shell & Responsive Screen-Space Contract

### 2.1 Manifest, Meta Tags, and Safe Areas (`site/templates/base.html`)
Add static PWA assets (emitted by `build_site.py` at site root):
- `manifest.webmanifest`:
  ```json
  {
    "name": "Lu Freitas — Physics Research & Notes",
    "short_name": "Lu Physics",
    "start_url": "/notes/index.html",
    "scope": "/",
    "display": "standalone",
    "background_color": "#F4EFE3",
    "theme_color": "#F4EFE3",
    "icons": [
      { "src": "/assets/img/icons/icon-192.png", "sizes": "192x192", "type": "image/png" },
      { "src": "/assets/img/icons/icon-512.png", "sizes": "512x512", "type": "image/png" },
      { "src": "/assets/img/icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
    ]
  }
  ```
- `<head>` additions in `base.html`:
  - `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`
  - `<meta name="theme-color" content="#F4EFE3">`
  - `<meta name="apple-mobile-web-app-capable" content="yes">`
  - `<meta name="apple-mobile-web-app-status-bar-style" content="default">`
  - `<meta name="apple-mobile-web-app-title" content="Lu Physics">`
  - `<link rel="manifest" href="{{ROOT_REL_PREFIX}}manifest.webmanifest">`
  - `<link rel="apple-touch-icon" sizes="180x180" href="{{ROOT_REL_PREFIX}}assets/img/icons/apple-touch-icon-180.png">`
- **Safe-area CSS (`env(safe-area-inset-*)`):** Apply `padding-top: env(safe-area-inset-top)` on top header, `padding-bottom: max(0.5rem, env(safe-area-inset-bottom))` on bottom tab bar / footer, and offset floating controls (`#back-to-top`, PWA hub pill) cleanly above the iOS home indicator.

### 2.2 Reclaiming Screen Space Across iPhone, iPad, and Split View
Replace the current coarse two-breakpoint CSS (`860px` / `720px`) with explicit, touch-friendly responsive tiers:

1. **iPhone Portrait (`375px–430px`) & iPad Slide Over (`320px–507px`):**
   - Tighten horizontal page gutters from fixed `1.5rem` (48px total waste) to `padding-inline: clamp(0.85rem, 3.5vw, 1.5rem)`.
   - Fluid body typography: `font-size: clamp(1rem, 0.96rem + 0.25vw, 1.08rem)` with comfortable `line-height: 1.62`.
   - Enforce **`min-height: 44px`** (Apple HIG minimum touch target) on filter pills, card actions, `<summary>` disclosure headers, and interactive canvas buttons.
   - **Compact mobile navigation:** Collapse the multi-line desktop header cleanly on narrow viewports (`<= 640px`) and provide a slim, parchment-toned sticky bottom tab bar (`Home · Research · Seminars · Feed · About`) with `env(safe-area-inset-bottom)` padding so one-handed thumb navigation works seamlessly in standalone PWA mode.
2. **iPad Portrait (`768px–834px`):**
   - Center the reading column at an optimal `max-width: 68ch` (~`43rem`) with full-width figures and inline collapsible sidenotes—maximizing readable text without wide empty strips.
3. **iPad Landscape (`1024px–1194px`) & Desktop (`>= 1200px`):**
   - Pair the `65–70ch` main reading column cleanly with collapsible Tufte marginal sidenotes ([Issue #24 §3](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/24)), never wasting half the viewport on static empty margins.
4. **Directional Navigation (Fixes Redundant Breadcrumbs + Missing iOS Back Button):**
   - Remove redundant `Home / Feed` top breadcrumbs (already visible in top/bottom nav).
   - Add a clean top **`← Back to Feed`** (or **`← Back to Seminars`**) return arrow at the top of every article/module—essential on iPhone/iPad standalone PWA where Safari hides its native Back button.
   - Add bottom **`← Previous` / `Next →`** links on every Feed post (chronological within kind/thread) and Seminar module (sequence order).
   - Ensure external links carry `rel="noopener noreferrer"` (and cleanly open outside the standalone shell so the reader never gets trapped off-site).
5. **Full-Width + Tap-to-Zoom Figures:**
   - Render scientific SVG/PNG diagrams at full reading-column width by default (eliminating cramped narrow margin figures).
   - Attach a minimal (~30-line vanilla JS, zero-dependency, keyboard-accessible `Escape` close) **tap-to-zoom lightbox** to `.labeled-svg img` and seminar diagrams so dense phase portraits and Feynman/Majorana diagrams can be inspected with two-finger pinch-zoom on iPhone/iPad without distorting page layout.

---

## 3. PWA-Only Personal Research Hub (Zero Impact on Public Web View)

### 3.1 Strict Standalone Activation Gate
All personal tracking and update-hub UI lives in a single progressive-enhancement script (`site/assets/js/pwa_hub.js`) that exits immediately unless:
```js
const isStandalonePWA =
  window.matchMedia('(display-mode: standalone)').matches ||
  window.navigator.standalone === true ||
  localStorage.getItem('lu_pwa_hub_optin') === '1';
```
- **Default public web visitors** see **zero** reading trackers, **zero** update pills, and **zero** extra chrome.
- **Installed iPhone/iPad PWA sessions** activate the hub automatically.
- **Hidden desktop opt-in:** Visiting `?hub=1` once saves `lu_pwa_hub_optin = '1'` (and `?hub=0` clears it), letting the owner test or use the same hub in desktop Safari/Chrome without exposing any visible toggle to public visitors.

### 3.2 Build-Generated Change Manifest (`updates.json`)
`seo_and_feeds.py` / `build_site.py` emits a compact static `updates.json` at the site root on every public build (strictly public pages only—never hidden drafts or private vault content!):

```json
{
  "schema_version": 1,
  "generated_at": "2026-12-06T21:00:00Z",
  "items": [
    {
      "id": "fixed-point-dynamics-and-basins",
      "section": "seminar",
      "track_id": "non-integrable-kitaev-layer",
      "kind": "standalone",
      "title": "Pure-Kitaev Fixed-Point Dynamics, Fractal Basins, and Weak-Field Bifurcation",
      "url": "seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html",
      "date": "2026-12-06",
      "revised_at": "2026-12-06",
      "content_sha256": "<sha256-of-rendered-article-main-html>"
    }
  ]
}
```

Because `content_sha256` hashes only the rendered `<main>` article content (ignoring navigation/footer template changes), **only genuine content edits** trigger an *"Updated since last read"* indicator!

### 3.3 On-Device Reading Tracker (`IndexedDB`) + iPhone↔iPad Transfer
Inside standalone PWA mode, `pwa_hub.js` opens an on-device `IndexedDB` database (`lu_research_hub_v1`) and requests `navigator.storage.persist()` (to reduce iOS Safari's 7-day script-storage eviction risk).

**Object Stores:**
- `reading_state` (keyed by `id`): `{ id, status: "unread"|"in_progress"|"read", last_read_sha, scroll_ratio, last_opened_at, completed_at }`
- `reading_queue` (keyed by `id`): `{ id, added_at, priority, device_note }` (*"Read next on iPad"*)
- `study_notes` (keyed by `id`): `{ id, text, updated_at }` (short personal marginal reminder)

**In-PWA UX (quiet, parchment-styled):**
1. **Hub Drawer ("Updates & Reading"):** Accessible from a subtle corner pill or bottom-bar icon with an unread-updates counter (e.g., `Hub · 2 updated`):
   - **Updated Courses & Posts tab:** Lists every Seminar module or Feed/Concept post whose `updates.json` `content_sha256` is new or differs from `last_read_sha`, with one-tap jump or **"Mark seen"**.
   - **Continue Reading / Queue tab:** Shows `in_progress` articles (jumping back to saved `scroll_ratio`) and bookmarked queue items.
   - **Backup / Transfer controls:** **Export JSON** (downloads or opens iOS Share Sheet to save `lu-reading-state.json` to iCloud Drive) and **Import JSON** (merges by newest `last_opened_at` / `updated_at` timestamp)—cleanly bridging iOS Safari's per-device storage isolation between iPhone and iPad with zero backend or credentials.
2. **Per-Page Compact Footer Bar (PWA-only):** Lets you mark the current Seminar/Feed note `Read`, add/remove from `Reading Queue`, or see a subtle *"Updated since you last read this"* notice when `content_sha256 !== last_read_sha`.

### 3.4 Offline Reading Service Worker (`site/sw.js`)
A minimal (~50-line vanilla JS) Service Worker registered only on `https:` (or `localhost` dev):
- **Static & Content Cache (`lu-site-v1`):** **Stale-While-Revalidate** for HTML pages, `custom.css`, local JS, SVGs, `updates.json`, and web fonts so visited Seminars and Concept wiki pages load instantaneously offline (flights, transit, climbing trips) and refresh silently in the background when back online.
- **MathJax Runtime Cache (`lu-mathjax-v1`):** Cache-first for `cdn.jsdelivr.net/npm/mathjax@3/...` scripts and CHTML fonts once fetched on first visit, so equations render cleanly offline.
- **Safety invariant:** Never cache `/__review/` or private preview paths; include a clean cache-version bump key (`BUILD_ID`) injected at build time so deploys never serve stale HTML indefinitely.

---

## 4. Optional Private `ntfy` Course-Update Alerts (Zero Secrets in Public Repo)

To receive one quiet `ntfy` notification whenever a **Seminars & Courses** module or public **Feed** post is added or updated on `main`, without ever exposing a private `ntfy` URL in public code:

- **Primary Route A — Opt-in GitHub Actions post-deploy step (`.github/workflows/deploy_pages.yml`):**
  - Runs only after `deploy` succeeds on `main`, and only if the owner has configured an encrypted repository secret `NTFY_WEBSITE_URL` (no-op if unset—fail-safe and zero-leak!).
  - Computes `git diff --name-status HEAD~1 HEAD -- site/content/seminars/ site/content/feed/` filtered strictly to files with `visible: true`.
  - If one or more visible Seminar modules or Feed posts were added or modified, sends **one** concise `ntfy` notification matching the Federation legend (`🌐 Personal Website · 🟢 Done`), listing up to 4 updated titles and setting the `Click` header to `https://lufreitas0000.github.io/seminars/index.html` (or `/notes/index.html`).
- **Secondary Route B — Local post-push/promotion hook:**
  - Invokes the existing workspace utility `scripts/notify.py --type done --project personal-website --what "..."` (using the already-registered `personal-website = { emoji = "🌐", label = "Personal Website" }` entry in `notify_registry.toml`) whenever publishing from WSL—zero GitHub Secrets required.

> **Governance Gate (Rule 01):** Enabling a live external notification secret (`NTFY_WEBSITE_URL`) is a PI-privileged action. Implementing agents add the guarded workflow step and test it strictly offline/dry-run; only the PI adds the secret to GitHub Settings when ready to activate live pings.

---

## 5. Verification Checklist for Downstream Implementing Agents

1. **Automated unit/integration/E2E tests (`make verify`):**
   - Validate `manifest.webmanifest` JSON schema, icon files exist, `<link rel="manifest">` and `apple-touch-icon` present on every page, and `theme-color` equals `--bg-paper` (`#F4EFE3`).
   - Validate `updates.json` includes strictly `visible: true` public pages (zero hidden drafts, zero private-vault posts, deterministic `content_sha256`).
   - Validate WCAG contrast ratios for all refined warm-parchment tokens (`>= 4.5:1` for muted/links, `>= 7:1` for body).
   - Validate offline/mocked `ntfy` diff formatter without ever sending live network pings during tests (Rule 02 §5).
2. **Real-surface multi-viewport E2E checks:**
   - Test across **iPhone (390×844)**, **iPad Portrait (820×1180)**, **iPad Landscape (1180×820)**, **iPad Split View (375×1024)**, and **Desktop (1440×900)**: zero horizontal page overflow, `>= 44px` touch targets, working tap-to-zoom lightbox, working directional `← Back` and `← Prev / Next →` controls, and verified **zero hub chrome** in standard browser mode vs. working hub drawer when `display-mode: standalone` / `?hub=1` is active.
