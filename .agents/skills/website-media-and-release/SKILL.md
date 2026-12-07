---
name: website-media-and-release
description: Guides source-first media generation, interactive SVG/canvas token audits, Feed/Seminar parity checks, headless CDP visual QA, and clean Git integration for the personal website repository. Use when adding or modifying website illustrations, plots, videos, Seminar tracks, or Feed posts, or when preparing a PR merge to main.
---

# Website Media & Release Playbook

## 1. Source-First Visual Workflow

1. Check `site/assets/MEDIA_MANIFEST.yaml` (if present) or `meta/visual-studio/scenes/` before editing any figure, plot, or video.
2. For `visual-studio`-backed assets:
   - Edit `scenes/<scene_id>/scene.yaml`, `ingredients/`, or the `.py`/`.typ` generator—never paint over rendered PNG/MP4 files.
   - Verify no `#FCF9F2` corner drift on rasters (must be `#FAF6EE` / RGB `(250, 246, 238)`), zero hardcoded `Georgia, serif`, and zero `⊠` (`U+22A0`) glyphs in SVGs.
   - Stage with `vs stage --dry-run` before copying into `admin/personal-website/site/assets/`.
3. For legacy hand-crafted SVGs or interactive `.mjs` canvases being modified:
   - Either migrate the figure into a `visual-studio` scene bundle (preferred for technical diagrams/plots) or document its design decisions and parameters in a companion spec before editing.
   - Grep updated SVG `<text>` nodes for forbidden private tokens or private repo slugs.

## 2. Content & Math Checks

1. Edit `site/content/**` sources rather than generated `.qmd` targets.
2. In raw HTML `<figcaption>` tags, wrap every inline TeX symbol in `$...$` delimiters (never rely on bare `_` or `^` rendering outside Markdown paragraphs).
3. Keep `Feed` scoped to *Context of Discovery* (`YYYY-MM-DD` entries) and `Seminars & Courses` to *Context of Justification*; resolve any `order` collisions across posts before building.

## 3. Verification & Real-Surface Visual QA

1. Run `make verify` (or the repository's build + Python/Node test suite) on the exact candidate commit.
2. Serve the built site locally and inspect modified pages over Chrome DevTools Protocol (CDP) at both desktop and mobile viewports:
   - Use `scrollIntoView` to inspect hash-anchored figures cleanly rather than relying solely on CLI `--screenshot` with URL fragments.
   - Assert `document.documentElement.scrollWidth <= window.innerWidth` (zero horizontal overflow), confirmed MathJax rendering inside `<figcaption>`, crisp vector typography, and video playback readiness.

## 4. Clean Branch & PR Hygiene

1. Rebase or sync with `origin/main` before final verification to catch cross-branch path/CSS/order drift early.
2. After `⭐ PI` authorizes integration into `main`, verify CI workflow completion (`gh run list` / `gh run view`) and close any superseded open PRs cleanly with a pointer to the merged commit.
