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
