# Changelog (Units of Work) — personal-website

All notable changes and conceptual evolutions are recorded here per Unit of Work (`PG-10` + Rule 06).

## [Unreleased]

## [0.3.0] - 2026-12-06

### Added
- **Four-track `Seminars & Courses` curriculum (`22` live modules):** Introduced the fifth primary tab (`Home | Research | Seminars & Courses | About Me | Feed`) separating evergreen justified lectures from the chronological `Feed`, spanning:
  - *Generic Non-Integrable Kitaev Layer* (`10` modules: algebraic/projective foundations, fixed-point relaxation & basins, grouped 4-part *Majorana sc-MFT Foundations* course sequence, bulk phases & projection, real-space vison LDOS, mobile visons, and exact sum rules),
  - *Pure Kitaev Honeycomb Spin Liquid* (`4` modules: walk geometry & orthocenters, certified spin-space static benchmarks, exact quench/2DCS dynamics, and numerical dynamical structure factors),
  - *Kitaev Spin Liquids Coupled to Superconductors* (`5` modules: heterostructure geometries, chiral edge & line-defect review extending Aasen et al. 2020, side-by-side edge EFT, bilayer bulk phases, and bilayer vortices),
  - *Microscopic Derivations & Candidate Materials* (`3` live modules + `1` staged: spin-$1/2$ $t_{2g}^5$ superexchange, dressed charge density & ring exchange, spin-$3/2$ $t_{2g}^1$ quartets, and staged microscopic interlayer QSL–SC Kondo derivation).
- **Interactive browser widgets & animations:** Shipped five self-contained ES-module HTML5 canvases (`#kmf-relaxation`, `#kmf-vortex-explorer`, `#kwg-orthocenter`, `#kslsc-lateral-explorer`, `#kd-sw-explorer`) with accessible static SVG fallbacks and deterministic Node.js unit suites (`32` tests), plus six 24 fps H.264 relaxation/quench/vortex animations with Warm Parchment posters.
- **Short-form `Feed` daily logs & atomic Concept wiki:** Integrated chronological short-form research logs, complete ISO dates across all 28 published Feed entries, nine atomic Concept wiki reference notes, and fragment-preserving redirects at `/notes/feed/scmft-part1..4.html`.
- **Media provenance, visual-identity & privacy regression gates:** Added `site/assets/MEDIA_MANIFEST.yaml`, automated media provenance linting (`scripts/check_media_provenance.py`), CDP visual QA (`scripts/qa_visual_cdp.py`), Warm Parchment palette enforcement across CSS, canvases, SVGs, and PNG/poster corners (`test_visual_identity_consistency.py`), hidden-asset isolation, and global private-repository hygiene checks.
- **Editorial & PWA architectural specifications:** Added `doc/EDITORIAL_PHILOSOPHY_AND_STYLE.md` and `doc/PWA_AND_PERSONAL_HUB_SPEC.md` governing upcoming Feed editorial refinement and standalone iPhone/iPad PWA capabilities.

### Changed
- **Seminars catalogue UX & physics-first metadata polish:** Grouped multi-part sequence modules (*Majorana sc-MFT Foundations*, Parts 1–4) into a single unified course-collection card with clickable part rows, added explicit interactive card borders and `Open module →` affordances, removed generic prose prerequisites and run-count clutter from catalogue cards, and compiled all YAML metadata math cleanly with MathJax.
- **Draft curation:** Archived superseded overlapping QSL Feed drafts (`18`–`28`) out of `site/content/feed/` into `doc/archive/superseded_feed_drafts/` following graduation into `Seminars & Courses`.

### Fixed
- **Mobile MathJax horizontal overflow:** Contained bare display equations, wide inline equations inside `.tufte-main` prose/lists, and `mjx-assistive-mml` below `720px` viewports, achieving `0 px` horizontal overflow on mobile (`390×844`) across all live modules.
- **SVG glyph & border parity:** Fixed missing Deligne product glyphs in published SVGs and normalized seminar PNG outer corners to canonical Warm Parchment (`#FAF6EE`).

### Historical Pre-Release Planning Units (Prior to `0.3.0`)

### [2026-11-26] [Planning] — Register evidence-gated spectral geometry digest series
#### Ideas & Contracts Evolved
- Recorded the owner-requested editorial series as future work, with independent scientific review, explicit disclosure clearance, and the existing publication gate. No changes to the current scientific sprint.

#### Code & Artifacts Changed
- Updated `doc/NOTE_BACKLOG.md` and `HORIZON.md` to reference Issue #13. No website content, engine, or deployment changes.

### [2026-11-19] [M3.4-U1] [Actor: Antigravity] — Reconcile CURRENT_SPRINT/HORIZON/README with M3.4 and /home/lu/Projects Federation cutover
#### Ideas & Contracts Evolved
- Aligned sprint and horizon records with authoritative `M3.4` (`waiting-on-scientific-specification`) and `doc/FEED_KITAEV_MF_SERIES.md` / `doc/NOTE_BACKLOG.md` without modifying site code, content, or scientific thresholds.

#### Code & Artifacts Changed
- Updated `CURRENT_SPRINT.md`, `HORIZON.md`, `README.md`, `BACKLOG.md`, `CHANGELOG.md`, and synced `.agents/` rules/skills for `/home/lu/Projects`.

### [2026-11-18] [M2.0-U1] [Actor: Antigravity] — Ff main to origin/main, prune merged PR #1 branch, and add HORIZON.md + UoW CHANGELOG + README headers
#### Ideas & Contracts Evolved
- Preserved existing M2.0 PROJECT_STATE.yaml and verified quarantine gates before public deployment.

#### Code & Artifacts Changed
- Added CURRENT_SPRINT.md, HORIZON.md, BACKLOG.md, CHANGELOG.md; updated README.md; synced .agents/; deleted merged origin/feat/concise-content-navigation-20261113.
