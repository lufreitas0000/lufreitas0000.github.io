# Seminars & Courses Roadmap — Context of Justification Architecture

**Updated:** 2026-12-06  
**Tracking Issues:** [`#18`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/18) · [`#19`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/19) · [`#20`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/20) · [`#26`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/26)

---

## 1. Epistemic Split & Source-of-Truth Sovereignty

`lufreitas0000.github.io` enforces a clean separation between chronological research discovery and evergreen justified synthesis:

- **`Feed` (*Context of Discovery*):** Short chronological dispatches, milestones, release announcements, project cards, and embargo-cleared `daily-log` entries showing how understanding evolved.
- **`Research` & `Seminars & Courses` (*Context of Justification*):** Evergreen, continuously updated public synthesis and well-narrated storytelling of delivered results.
- **Data Sovereignty:** Local research repositories (`kitaev-mf`, `kitaev-walk-geometry`, `kitaev-numerics`, `kitaev-derivation`, `ksl-sc-bilayer`, `quadrupolar-ksl-sc`, etc.), backed up to private GitHub and private Google Drive, remain the authoritative single source of truth holding full 68-page treatises, open problems, failed pivots, and private WIP. The public website publishes the curated, self-contained **gist and narrative**—never an automatic mirror of private working notes.

## 2. Physics-First Modular Taxonomy (Not Tool-Based, Not Forced Linear Chapters)

Modules are aggregated by **underlying physical system**, defaulting to **`Self-contained`** standalone modules and tagging **`Sequence (k of N)`** only where genuine mathematical prerequisites require sequential reading:

| Track (`site/data/seminars_tracks.yml`) | Public Status | Live Modules (`30` total across 5 Tracks) | Notes & Interactive Assets |
| :--- | :--- | :--- | :--- |
| **0. Algebraic & Representation-Theoretic Foundations** | `LIVE` *(complete 2-module foundational track + Companion PDFs)* | `majorana-spin-representation-theory` (`Self-contained`, 2 bespoke SVGs, 2 appendix drawers, `v1.6` 7-chapter physics-first synthesis + public `Companion PDF`); `algebraic-projective-and-field-foundations` (`Self-contained`, 2 bespoke SVGs, 4 appendix drawers + public `Companion PDF`) | Cross-cutting mathematical foundations ($\mathrm{Cl}_{M,0}$ spin representations, $O_h$ multipoles, PSG, Gutzwiller projection, and 2PI actions) shared across all four downstream physics tracks |
| **1. Generic Non-Integrable Kitaev Layer** | `LIVE` *(complete 9-module track)* | `fixed-point-dynamics-and-basins` (`Self-contained`, 4× 24 fps MP4s, `fig07`–`fig10` + `#kmf-relaxation`); `scmft-part1`..`part4` (`Sequence 1–4 of 4`); `bulk-phases-projection-and-rpa`; `vortex-properties-ldos-and-interactions` (`1` 24 fps MP4 + `#kmf-vortex-explorer`); `vortex-dynamics-mobility-and-scattering`; `exact-sum-rules-and-topological-constraints` | Covers sc-MFT, fixed-point relaxation, bulk RPA & projection, mobile visons, and exact sum rules for perturbed $K\text{–}J\text{–}\Gamma\text{–}\Gamma'\text{–}\mathbf{h}$ layers |
| **2. Pure Kitaev Layer** | `LIVE` *(complete 4-module track)* | `pure-kitaev-kinematics-walks-and-dos` (`#kwg-orthocenter`); `pure-kitaev-static-numerical-benchmarks`; `pure-kitaev-exact-dynamics` (`1` 24 fps quench MP4); `pure-kitaev-numerical-dynamics` | Exact single-particle walk geometry, Borwein elliptic DOS, certified spin-space static benchmarks, quench 2DCS, and numerical DSF |
| **3. Kitaev QSL + Superconductor (`QSL + SC`)** | `LIVE` *(5 research + 5 course + Visual Deck)* | `qsl-sc-problem-statement-and-geometries`; `qsl-sc-review-aasen2020-and-defects`; `qsl-sc-side-by-side-layers` (`#kslsc-lateral-explorer`, active WIP); `qsl-sc-bilayer-bulk-phases`; `qsl-sc-bilayer-with-vortices`; `qsl-sc-course-part1`..`part5` (`Sequence 1–5 of 5`, `11` TikZ SVGs); plus `qsl-sc-projector-deck` (`21`-slide interactive visual deck) | Heterostructure geometries, lateral unequal-velocity EFT, bilayer RPA/projection, the 5-part Guided Mini-Course, and the 21-slide Visual Projector Deck (4 equation sheets, 3 MP4s, 2 SVG sandboxes) |
| **4. Microscopic Derivations & Candidate Materials** | `LIVE` *(complete 4-module track)* | `microscopic-spin-half-derivation` (`#kd-sw-explorer`); `microscopic-charge-density-validity-and-ring-exchange`; `microscopic-spin-three-halves-quartets-and-materials` (active WIP); `microscopic-qsl-sc-kondo-coupling` | Spin-$1/2$ $t_{2g}^5$ Schrieffer–Wolff superexchange, dressed charge-density & ring-exchange validity audits, $t_{2g}^1$ quartets, and QSL–SC interlayer Kondo coupling (28-state Fock SW derivations) |

## 3. Extensibility Contract

- **Optional Public PDFs (`pdf_url`):** All internal/group LaTeX PDFs stay private in local repos + Google Drive by default; setting `pdf_url` to a public GitHub Release URL adds a clean `Companion PDF` button without bloating `personal-website` Git history.
- **Future Per-Repo MyST Sub-Sites (`external_url`):** Setting `external_url` on any module allows a heavy 50+ page executable MyST Markdown book deployed from a research repo's GitHub Pages to appear natively inside the same physics track catalogue.
- **Hidden-Asset Isolation:** `compute_hidden_only_asset_relpaths` scans `SeminarModule.figures`, `SeminarModule.videos` (`.mp4` + poster `.png`), and body Markdown so assets used only by `visible: false` tracks or modules never enter public `build/_site`.
- **Triad Provenance & Drift Check (`doc/CONTENT_PROVENANCE.yaml`):** Maps synced public Seminar modules and projector assets back to their authoritative `research/qsl` Git commits without leaking internal repo names or hashes into public HTML (`make check-triad-sync`). Enforced fail-closed by `require_public_release_url_only` so private Google Drive or private repository URLs never enter public pages.
