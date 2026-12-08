# Seminars & Courses Roadmap — Context of Justification Architecture

**Updated:** 2026-12-08  
**Tracking Issues:** [`#18`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/18) · [`#19`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/19) · [`#20`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/20) · [`#26`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/26) · [`#41`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/41)

---

## 1. Epistemic Split & Source-of-Truth Sovereignty

`lufreitas0000.github.io` enforces a clean separation between chronological research discovery and evergreen justified synthesis:

- **`Feed` (*Context of Discovery*):** Short chronological dispatches, milestones, release announcements, project cards, atomic `concept` Wiki cards, and embargo-cleared `daily-log` entries showing how understanding evolved.
- **`Research` & `Seminars & Courses` (*Context of Justification*):** Evergreen, continuously updated public synthesis and well-narrated storytelling of delivered results.
- **Data Sovereignty:** Local research repositories (`kitaev-mf`, `kitaev-walk-geometry`, `kitaev-numerics`, `kitaev-derivation`, `ksl-sc-bilayer`, `quadrupolar-ksl-sc`, etc.), backed up to private GitHub and private Google Drive, remain the authoritative single source of truth holding full 68-page treatises, open problems, failed pivots, and private WIP. The public website publishes the curated, self-contained **gist and narrative**—never an automatic mirror of private working notes.

## 2. Physics-First Modular Taxonomy & Single Recommended Sequence Flows

Modules are aggregated by **underlying physical system** into **5 tracks** with standardized **Topic Codes** (`FND`, `KSL`, `KMF`, `KSL-SC`, `MIC`). On `/seminars/index.html`, each track presents a concise **single recommended reading order** grouped into multi-part sequence cards (`7` sequence cards covering all `30` modules + `KSL-SC-100` visual deck CTA), while every individual module remains readable on its own and shares a centralized **Glossary & Conventions** drawer (`site/data/glossary.yml`) linked to atomic `/notes/feed/` Wiki concept posts (hover-card preview roadmap tracked in `#41`):

| Track (`site/data/seminars_tracks.yml`) | Prefix | Sequence Cards & Topic Codes (`30` modules) | Notes & Interactive Assets |
| :--- | :--- | :--- | :--- |
| **1. Parton & Spin-Representation Foundations** | `FND` | **Parton & Spin-Representation Foundations** (`FND-101`–`FND-102`, 2 parts) | Text-free cover art SVG + AQFT physical motivation on `FND-101`; Clifford $\mathrm{Cl}_{M,0}$, $O_h$ multipoles, PSG, Gutzwiller projection, 2PI actions + public `Companion PDFs` |
| **2. Integrable Kitaev Honeycomb Model** | `KSL` | **Integrable Kitaev Layer** (`KSL-101`–`KSL-104`, 4 parts) | Exact walk geometry (`#kwg-orthocenter`), Borwein elliptic DOS, certified static spin benchmarks, exact real-time quench 2DCS (`1` 24 fps MP4), and numerical DSF |
| **3. Perturbed Kitaev Layers & Majorana sc-MFT** | `KMF` | **Majorana sc-MFT Foundations** (`KMF-101`–`KMF-104`, 4 parts) + **Relaxation, Bulk Phases, Visons & Sum Rules** (`KMF-105`–`KMF-109`, 5 parts) | $\mathrm{SO}(4)$ sc-MFT, Grassmannian 2PI, KKT certificates, fixed-point basins (`4` 24 fps MP4s + `#kmf-relaxation`), bulk RPA, real-space/mobile visons (`1` MP4 + `#kmf-vortex-explorer`), and exact sum rules |
| **4. QSL–Superconductor Heterostructures** | `KSL-SC` | **QSL–SC Guided Mini-Course** (`KSL-SC-101`–`KSL-SC-105`, 5 parts + `KSL-SC-100` 21-slide Visual Deck CTA) + **QSL–SC Research Deep-Dives** (`KSL-SC-201`–`KSL-SC-205`, 5 parts) | 5-part seminar course (`11` TikZ SVGs) + 21-slide projector deck (4 eq sheets, 3 MP4s, 2 SVG sandboxes) + 5 research modules (`#kslsc-lateral-explorer`, lateral junction EFT, bilayer bulk & vortex probes) |
| **5. Microscopic Spin Models & Materials** | `MIC` | **Microscopic Spin Models & Materials** (`MIC-101`–`MIC-104`, 4 parts) | Spin-$1/2$ $t_{2g}^5$ superexchange (`#kd-sw-explorer`), dressed charge density & ring exchange, $t_{2g}^1$ quartets & double perovskites, and QSL–SC interlayer Kondo coupling |

## 3. Extensibility Contract

- **Optional Public PDFs (`pdf_url`):** All internal/group LaTeX PDFs stay private in local repos + Google Drive by default; setting `pdf_url` to a public GitHub Release URL adds a clean `Companion PDF` button without bloating `personal-website` Git history.
- **Future Per-Repo MyST Sub-Sites (`external_url`):** Setting `external_url` on any module allows a heavy 50+ page executable MyST Markdown book deployed from a research repo's GitHub Pages to appear natively inside the same physics track catalogue.
- **Hidden-Asset Isolation:** `compute_hidden_only_asset_relpaths` scans `SeminarModule.figures`, `SeminarModule.videos` (`.mp4` + poster `.png`), and body Markdown so assets used only by `visible: false` tracks or modules never enter public `build/_site`.
- **Triad Provenance & Drift Check (`doc/CONTENT_PROVENANCE.yaml`):** Maps synced public Seminar modules and projector assets back to their authoritative `research/qsl` Git commits without leaking internal repo names or hashes into public HTML (`make check-triad-sync`). Enforced fail-closed by `require_public_release_url_only` so private Google Drive or private repository URLs never enter public pages.
