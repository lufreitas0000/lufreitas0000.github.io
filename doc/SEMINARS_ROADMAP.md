# Notes Roadmap — Context of Justification Architecture

**Updated:** 2026-12-08  
**Governance & Taxonomy Authorities:** [`PUBLISHING_DESK_PROTOCOL.md`](PUBLISHING_DESK_PROTOCOL.md) · [`NOTES_MASTER_TAXONOMY.md`](NOTES_MASTER_TAXONOMY.md) · [`DESK_SESSION_PROMPT.md`](DESK_SESSION_PROMPT.md)  
**Single-Source Track & Sequence Manifest:** [`site/data/seminars_tracks.yml`](../site/data/seminars_tracks.yml)  
**Tracking Issues:** [`#24`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/24) · [`#26`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/26) · [`#41`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/41) · [`#49`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/49) · [`#51`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/51) · [`#54`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/54)–[`#60`](https://github.com/lufreitas0000/lufreitas0000.github.io/issues/60)

---

## 1. Epistemic Split & Source-of-Truth Sovereignty

`lufreitas0000.github.io` enforces a clean separation between chronological research discovery and evergreen justified synthesis:

- **`Feed` (*Context of Discovery*):** Short chronological dispatches, milestones, release announcements, project cards, atomic `concept` Wiki cards, and embargo-cleared `daily-log` entries showing how understanding evolved.
- **`Research` & `Notes` (*Context of Justification*, served stably under `/seminars/`):** Evergreen, continuously updated public synthesis and physics-first storytelling of delivered results.
- **Data Sovereignty:** Local research repositories (`kitaev-mf`, `kitaev-walk-geometry`, `kitaev-numerics`, `kitaev-derivation`, `ksl-sc-bilayer`, `quadrupolar-ksl-sc`, etc.), backed up to private GitHub and private Google Drive, remain the authoritative single source of truth holding full technical treatises, open problems, failed pivots, and private WIP. The public website publishes curated, self-contained expositions rather than automatic mirrors of working notes.

## 2. Physics-First Modular Taxonomy & Single Recommended Sequence Flows

Modules are aggregated by **underlying physical system** into **5 tracks** with standardized **Topic Codes** (`FND`, `KSL`, `KMF`, `KSL-SC`, `MIC`) and a unified 4-hue mineral palette (`sage`, `sky`, `indigo`, `ochre`, `rose`). On `/seminars/index.html`, each track presents clean unboxed multi-part sequence blocks (**`9` sequence groups covering all `33` live public prose modules + `KSL-SC-100` 21-slide visual projector deck CTA**, with `KSL-SC-303–304` staged in the private embargo vault). Every module carries unique `<CODE>-F01/-V01` Figure/Video IDs, collapsible Tufte Wiki sidenotes (linking live Concept Wiki posts and auto-resolving future wikilink placeholders), and a centralized **Glossary & Conventions** drawer (`site/data/glossary.yml`):

| Track (`site/data/seminars_tracks.yml`) | Prefix & Hue | Sequence Groups & Topic Codes (`33` live prose modules + `1` deck CTA) | Notes & Interactive Assets |
| :--- | :--- | :--- | :--- |
| **1. Spin & Parton Foundations** | `FND` (`sage`) | **Representation Theory of Spins & Majoranas** (`FND-101`–`FND-103`, 3 parts) + **Parton Gauge Theory & Effective Actions** (`FND-201`–`FND-203`, 3 parts) | Physical $O_h$ & $\mathrm{Cl}_{M,0}$ cover art, $S=1/2,3/2$ multipoles, PSG, Gutzwiller projection, 2PI actions, finite-torus rigor + public `Companion PDFs` |
| **2. Kitaev & Multipolar Spin Liquids** | `KSL` (`sky`) | **Spin-1/2 Kitaev Honeycomb Layer** (`KSL-101`–`KSL-104`, 4 parts; internal placeholders reserved for `KSL-200s` non-integrable numerics, `KSL-300s` 2DCS spectroscopy, and `KSL-400s` bare spin-$3/2$/Yao–Lee models) | Exact walk geometry (`#kwg-orthocenter`), Borwein elliptic DOS, certified static spin benchmarks, exact real-time quench 2DCS (`KSL-103-V01`), and numerical DSF |
| **3. Non-Integrable Kitaev Layers** | `KMF` (`indigo`) | **Majorana Mean-Field Foundations** (`KMF-101`–`KMF-104`, 4 parts) + **Phases, Visons & Exact Bounds** (`KMF-105`–`KMF-109`, 5 parts) | $\mathrm{SO}(4)$ sc-MFT, Grassmannian 2PI, KKT certificates, fixed-point basins (`KMF-105-V01..V04` + `#kmf-relaxation`), bulk RPA, real-space/mobile visons (`KMF-107-V01` + `#kmf-vortex-explorer`), and exact sum rules |
| **4. Spin Liquid–Superconductor Hybrids** | `KSL-SC` (`ochre`) | **Spin Liquid–Superconductor Mini-Course** (`KSL-SC-101`–`KSL-SC-104`, 4 parts + `KSL-SC-100` 21-slide Visual Deck CTA) + **Bilayer Probes & Solvable Quartet Models** (`KSL-SC-201`–`KSL-SC-204`, 4 parts) + **Quadrupolar Spin-3/2 Bilayers** (`KSL-SC-301`–`KSL-SC-302` public; `303`–`304` vault) | Lateral junctions (`#kslsc-lateral-explorer`), dipolar & quadrupolar bilayers, odd-frequency pairing, local $\mathrm{SU}(2)$ & Woodbury $T$-matrices, and 21-slide projector deck |
| **5. Microscopic Models & Materials** | `MIC` (`rose`) | **From Correlated Electrons to Spins** (`MIC-101`–`MIC-104`, 4 parts) | Spin-$1/2$ $t_{2g}^5$ superexchange (`#kd-sw-explorer`), dressed charge density & ring exchange, $t_{2g}^1$ quartets & double perovskites, and QSL–SC interlayer Kondo coupling |

## 3. Extensibility Contract

- **Single-Source Sequence YAML:** Track and sequence group titles and summaries live canonically in [`site/data/seminars_tracks.yml`](../site/data/seminars_tracks.yml) (`tracks:` and `sequences:`), eliminating Python/frontmatter drift.
- **Auto-Resolving Future Wikilinks:** Tufte sidenote placeholders (`<span class="glossary-wiki-planned" data-wiki-slug="...">`) automatically resolve into live links the moment `site/content/feed/<slug>.md` is published.
- **Optional Public PDFs (`pdf_url`):** Internal LaTeX PDFs stay private by default; setting `pdf_url` to a public GitHub Release URL adds a clean `Companion PDF` link without bloating Git history.
- **Hidden-Asset Isolation:** `compute_hidden_only_asset_relpaths` scans `SeminarModule.figures`, `SeminarModule.videos`, and body Markdown so assets used only by hidden or embargoed content never enter public `build/_site`.
- **Triad Provenance & Drift Check (`doc/CONTENT_PROVENANCE.yaml`):** Maps synced public Notes modules and projector assets back to their authoritative `research/qsl` Git commits offline (`make check-triad-sync`), while `require_public_release_url_only` prevents private repo or Drive URLs from entering public pages.
