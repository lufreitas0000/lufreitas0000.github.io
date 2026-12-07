# Research and engineering idea backlog — personal-website

**Authority:** Non-committal local exploration queue (`IDEA-NNN`), distinct from `HORIZON.md` and `CURRENT_SPRINT.md`. Cross-project proposals live in [`/home/lu/Projects/docs/NEXT_PROJECTS_INCUBATOR.md`](file:///home/lu/Projects/docs/NEXT_PROJECTS_INCUBATOR.md).

## IDEA-001 — Add JSON-LD schema metadata and publication BIB export to academic CV page
Status: inbox
Question and motivation: Does structured citation metadata improve search indexing while keeping zero external JS trackers?
First inexpensive falsification or feasibility check: Inspect primary artifacts and write bounded test/check.

## IDEA-002 — "Seminars & Courses" standalone interactive presentation mode & single-file HTML5 portfolio export
Status: inbox
Source: owner architecture discussion (2026-12-06); [Issue #18](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/18).
Question and motivation: Should deep multi-media theoretical physics modules (combining structured derivations, MathJax proofs, 24 fps MP4 `<video>`, interactive HTML5 canvases, zoomable SVGs, and PDF downloads—modeled on `topocondmat.org` and `MyST Markdown`) live under a dedicated **"Seminars & Courses"** tab as native `web_engine` presentations or as standalone per-repo MyST/Quarto sub-sites (`lufreitas0000.github.io/<subproject>/`), paired with a portable single-file HTML5 / Reveal.js export?
First inexpensive falsification or feasibility check: Prototype **one** flagship standalone presentation (*Majorana sc-MFT for Kitaev Magnets*) using already-verified Parts 1–4 text, 8 SVGs, 2 MP4 videos, and the `#kmf-relaxation` canvas, checking mobile/MathJax/privacy tests.

## IDEA-003 — Review and progressively promote staged QSL foundation notes (Parts 5–7 & companion series)
Status: inbox
Source: post-publication audit after Majorana sc-MFT Parts 1–4 went live (`main` @ `1348cda`); [Issue #19](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/19).
Question and motivation: Which of the 16 remaining `visible: false` QSL drafts (`kmf-foundations-part5`–`7`, `kwg`, `kd`, `kn`, `kcs`, `kslsc`) are mathematically aligned with `kitaev-mf` Track B consolidation (`#40`, `#41`, `#46`) and ready to promote with zero dead links?
First inexpensive falsification or feasibility check: Inspect fixture previews (`build/fixtures_site/notes/feed/`) of Parts 5–7 against `kitaev-mf` `v1.5` notes and Track B PRs, then promote Parts 5–7 first before companion series.

## IDEA-004 — Feed series: "Papers I Like" (close readings & personal takeaways)
Status: inbox
Source: owner preview review (2026-12-06); [Issue #26](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/26), [Issue #27](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/27).
Question and motivation: Replace the retired empty reading-series placeholder stub with genuine, self-contained Feed posts explaining foundational physics and philosophy-of-science papers—motivating puzzle, core mechanism, one clean derivation, and explicit assumptions—only once each essay is actually written.
First inexpensive falsification or feasibility check: Draft one complete 500–800 word reading note under `doc/EDITORIAL_PHILOSOPHY_AND_STYLE.md` without adding an unbuilt series announcement page.

## IDEA-005 — `@lu.scientist` short science-communication video companion notes
Status: inbox
Source: owner preview review (2026-12-06); [Issue #26](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/26), [Issue #27](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/27).
Question and motivation: Keep unpublished video script drafts out of `site/content/feed/` (tracked cleanly in the science-communication workspace until recorded and published), then publish concise companion Feed notes only alongside live videos.
First inexpensive falsification or feasibility check: Promote one companion note only after its corresponding video goes live, verifying title clarity for non-specialists.

## IDEA-006 — iPhone & iPad standalone PWA personal research hub (100% pure PWA, zero external push)
Status: approved-spec
Source: owner PWA & UX review (2026-12-06); `doc/PWA_AND_PERSONAL_HUB_SPEC.md`, [Issue #26](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/26), [Issue #29](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/29), [Issue #30](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/30).
Question and motivation: Turn `lufreitas0000.github.io` into a calm, warm-parchment (no dark mode) offline-capable iPhone/iPad PWA with standalone-only `updates.json` change tracking, on-device `IndexedDB` reading progress/queue + JSON backup, optional iOS `setAppBadge` count, directional navigation (`← Back`, `← Prev / Next →`), and tap-to-zoom figures—100% self-contained in the PWA with zero `ntfy`/push dependency and zero visual change to the public web browser view.
First inexpensive falsification or feasibility check: Implement PWA shell + refined warm-parchment tokens first, then verify zero public-view regression and standalone hub behavior across iPhone, iPad Portrait/Landscape/Split View, and Desktop viewports.
