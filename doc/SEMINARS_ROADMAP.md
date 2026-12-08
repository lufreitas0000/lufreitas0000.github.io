# Notes Roadmap — Context of Justification Architecture

**Updated:** 2026-12-08  
**Governance & Taxonomy Authorities:** [`PUBLISHING_DESK_PROTOCOL.md`](PUBLISHING_DESK_PROTOCOL.md) · [`NOTES_MASTER_TAXONOMY.md`](NOTES_MASTER_TAXONOMY.md) · [`DESK_SESSION_PROMPT.md`](DESK_SESSION_PROMPT.md)  
**Tracking Issues:** [`#24`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/24) · [`#26`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/26) · [`#41`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/41) · [`#49`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/49) · [`#51`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/51)

---

## 1. Epistemic Split & Source-of-Truth Sovereignty

`lufreitas0000.github.io` enforces a clean separation between chronological research discovery and evergreen justified synthesis:

- **`Feed` (*Context of Discovery*):** Short chronological dispatches, milestones, release announcements, project cards, atomic `concept` Wiki cards, and embargo-cleared `daily-log` entries showing how understanding evolved.
- **`Research` & `Notes` (*Context of Justification*, served stably under `/seminars/`):** Evergreen, continuously updated public synthesis and physics-first storytelling of delivered results.
- **Data Sovereignty:** Local research repositories (`kitaev-mf`, `kitaev-walk-geometry`, `kitaev-numerics`, `kitaev-derivation`, `ksl-sc-bilayer`, `quadrupolar-ksl-sc`, etc.), backed up to private GitHub and private Google Drive, remain the authoritative single source of truth holding full technical treatises, open problems, failed pivots, and private WIP. The public website publishes curated, self-contained expositions rather than automatic mirrors of working notes.

## 2. Physics-First Modular Taxonomy & Single Recommended Sequence Flows

Modules are aggregated by **underlying physical system** into **5 tracks** with standardized **Topic Codes** (`FND`, `KSL`, `KMF`, `KSL-SC`, `MIC`). On `/seminars/index.html`, each track presents multi-part sequence cards (`8` sequence cards covering all `32` prose modules + `KSL-SC-100` 21-slide visual projector deck CTA), while each individual module remains readable on its own and shares a centralized **Glossary & Conventions** drawer (`site/data/glossary.yml`) linked to atomic `/notes/feed/` Wiki concept posts:

| Track (`site/data/seminars_tracks.yml`) | Prefix | Sequence Cards & Topic Codes (`32` modules + `1` deck CTA) | Notes & Interactive Assets |
| :--- | :--- | :--- | :--- |
| **1. Representation Theory of Spins & Partons** | `FND` | **Representation Theory of Spins & Majoranas** (`FND-101`–`FND-103`, 3 parts) + **Parton Gauge Theory & Effective Actions** (`FND-201`–`FND-203`, 3 parts) | Flagship cover art SVGs, $\mathrm{Cl}_{M,0}$ spinor embeddings, $O_h$ multipoles, PSG, Gutzwiller projection, 2PI actions, finite-torus benchmarks + public `Companion PDFs` |
| **2. Kitaev & Multipolar Spin Liquids** | `KSL` | **Spin-$1/2$ Kitaev Layer** (`KSL-101`–`KSL-104`, 4 parts; internal placeholders reserved for `KSL-200s` non-integrable spin-space numerics, `KSL-300s` 2DCS spectroscopy, and `KSL-400s` bare spin-$3/2$/Yao–Lee models) | Exact walk geometry (`#kwg-orthocenter`), Borwein elliptic DOS, certified static spin benchmarks, exact real-time quench 2DCS (`1` 24 fps MP4), and numerical DSF |
| **3. Perturbed Kitaev Layers & Mean-Field Theory** | `KMF` | **Majorana Mean-Field Foundations** (`KMF-101`–`KMF-105`, 5 parts) + **Bulk Phases, Vortices & Exact Constraints** (`KMF-106`–`KMF-109`, 4 parts) | $\mathrm{SO}(4)$ sc-MFT, Grassmannian 2PI, KKT certificates, fixed-point basins (`4` 24 fps MP4s + `#kmf-relaxation`), bulk RPA, real-space/mobile visons (`1` MP4 + `#kmf-vortex-explorer`), and exact sum rules |
| **4. Spin Liquid–Superconductor Hybrids** | `KSL-SC` | **Spin Liquid–Superconductor Mini-Course** (`KSL-SC-101`–`KSL-SC-104`, 4 parts + `KSL-SC-100` 21-slide Visual Deck CTA) + **Bilayer Probes & Solvable Quartet Models** (`KSL-SC-201`–`KSL-SC-204`, 4 parts) | Deduplicated 2×4 sequence (`#kslsc-lateral-explorer`, lateral junction EFT, bilayer bulk & vortex probes, solvable quartet bilayer, cylindrical EFT host parity) + 21-slide projector deck (4 eq sheets, 3 MP4s, 2 SVG sandboxes) |
| **5. Microscopic Derivations & Materials** | `MIC` | **Microscopic Derivations & Materials** (`MIC-101`–`MIC-104`, 4 parts) | Spin-$1/2$ $t_{2g}^5$ superexchange (`#kd-sw-explorer`), dressed charge density & ring exchange, $t_{2g}^1$ quartets & double perovskites, and QSL–SC interlayer Kondo coupling |

## 3. Extensibility Contract

- **Optional Public PDFs (`pdf_url`):** Internal LaTeX PDFs stay private by default; setting `pdf_url` to a public GitHub Release URL adds a clean `Companion PDF` button without bloating `personal-website` Git history.
- **Future Per-Repo MyST Sub-Sites (`external_url`):** Setting `external_url` on any module allows an external executable MyST Markdown book or standalone deck deployed under static assets/GitHub Pages to appear natively inside the physics track catalog.
- **Hidden-Asset Isolation:** `compute_hidden_only_asset_relpaths` scans `SeminarModule.figures`, `SeminarModule.videos` (`.mp4` + poster `.png`), and body Markdown so assets used only by `visible: false` tracks or modules never enter public `build/_site`.
- **Triad Provenance & Drift Check (`doc/CONTENT_PROVENANCE.yaml`):** Maps synced public Notes modules and projector assets back to their authoritative `research/qsl` Git commits without leaking internal repo names or hashes into public HTML (`make check-triad-sync`). Enforced fail-closed by `require_public_release_url_only` so private Google Drive or private repository URLs never enter public pages.
