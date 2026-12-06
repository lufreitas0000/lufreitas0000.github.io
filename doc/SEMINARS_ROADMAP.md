# Seminars & Courses Roadmap — Context of Justification Architecture

**Updated:** 2026-12-06  
**Tracking Issues:** [`lufreitas0000.github.io#18`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/18) · [`lufreitas0000.github.io#19`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/19)

---

## 1. Epistemic Split & Source-of-Truth Sovereignty

`lufreitas0000.github.io` enforces a clean separation between chronological research discovery and evergreen justified synthesis:

- **`Feed` (*Context of Discovery*):** Short chronological dispatches, milestones, release announcements, project cards, and embargo-cleared `daily-log` entries showing how understanding evolved.
- **`Research` & `Seminars & Courses` (*Context of Justification*):** Evergreen, continuously updated public synthesis and well-narrated storytelling of delivered results.
- **Data Sovereignty:** Local research repositories (`kitaev-mf`, `kitaev-walk-geometry`, `kitaev-numerics`, `kitaev-derivation`, `ksl-sc-bilayer`, `quadrupolar-ksl-sc`, etc.), backed up to private GitHub and private Google Drive, remain the authoritative single source of truth holding full 68-page treatises, open problems, failed pivots, and private WIP. The public website publishes the curated, self-contained **gist and narrative**—never an automatic mirror of private working notes.

## 2. Physics-First Modular Taxonomy (Not Tool-Based, Not Forced Linear Chapters)

Modules are aggregated by **underlying physical system**, defaulting to **`Self-contained`** standalone modules and tagging **`Sequence (k of N)`** only where genuine mathematical prerequisites require sequential reading:

| Track (`site/data/seminars_tracks.yml`) | Phase-1 Public Status | Live Modules | Staged Roadmap Modules (`visible: false`, previewable in `fixtures_site`) |
| :--- | :--- | :--- | :--- |
| **1. Generic Non-Integrable Kitaev Layer** | `LIVE` *(mean-field scope)* | `fixed-point-dynamics-and-basins` (`Self-contained`, 24 fps MP4s + 115k basins + `#kmf-relaxation`); `scmft-part1`..`part4` (`Sequence 1–4 of 4`) | Bulk phases & RPA / projection (Parts 5–7); Vortex properties, LDOS & vortex–vortex animations; Vortex dynamics, lifetime, mobility & Majorana scattering; Analytical sum rules & topological constraints |
| **2. Pure Kitaev Layer** | `staged` | — | Exact kinematics, graph/walk geometry & DOS/LDOS; Static numerical benchmarks; Exact dynamics; Numerical dynamics |
| **3. Kitaev QSL + Superconductor (`QSL + SC`)** | `staged` | — | Problem statement & geometry options; QHE / SC / QSL review extending Aasen et al. (2020) & MSc defect-mode bridge; Side-by-side SC–QSL layers ($S=1/2$ & $S=3/2$, WIP hypotheses); Bilayer bulk phases (no vortices); Bilayer with vortices |
| **4. Microscopic Derivations & Materials** | `staged` | — | Spin-$1/2$ microscopic derivation (`kitaev-derivation`); Spin-$3/2$ & higher-order / charge-density extensions |

## 3. Extensibility Contract

- **Optional Public PDFs (`pdf_url`):** All internal/group LaTeX PDFs stay private in local repos + Google Drive by default; setting `pdf_url` to a public GitHub Release URL adds a clean `Companion PDF` button without bloating `personal-website` Git history.
- **Future Per-Repo MyST Sub-Sites (`external_url`):** Setting `external_url` on any module allows a heavy 50+ page executable MyST Markdown book deployed from a research repo's GitHub Pages to appear natively inside the same physics track catalogue.
- **Hidden-Asset Isolation:** `compute_hidden_only_asset_relpaths` scans `SeminarModule.figures`, `SeminarModule.videos` (`.mp4` + poster `.png`), and body Markdown so assets used only by `visible: false` tracks or modules never enter public `build/_site`.
