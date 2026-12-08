# Long-Term `Notes` Master Taxonomy & Internal Placeholder Catalog

**Updated:** 2026-12-08  
**Status:** Internal planning authority (never renders empty "coming soon" cards on public `build/_site/`).  
**URL Stability Invariant:** Existing `track_id` directory slugs (`algebraic-foundations`, `pure-kitaev-layer`, `non-integrable-kitaev-layer`, `qsl-superconductor`, `microscopic-derivations`) remain permanent so zero public bookmarks or external links break as titles broaden.

---

## 1. Design Principles

1. **Zero Tag Clutter on Cards:** Keep only the short category code badge on each main category heading (`[FND]`, `[KSL]`, `[KMF]`, `[KSL-SC]`, `[MIC]`) and individual Topic Codes on numbered part rows (`FND-101`, `KSL-101`, ...). Never display card-top pill rows or range boxes (`Recommended sequence`, `Companion PDFs`, `4 videos`, `Interactive canvas`, or card-top `FND-101–103` eyebrows).
2. **Short General Titles, Single-Responsibility Parts:** Keep sequence and part titles concise and general; place specific model details in subtitles/summaries. Each part owns one coherent topic and reproducibility purpose.
3. **No Single-Module Dead-End Categories:** Every live top-level pillar is anchored to multi-year Federation repositories (`research/qsl/`, `research/qmb/`, `study/`, `meta/abstract-governance`) with explicit reserved Topic Codes for upcoming sequences.
4. **Broadened `[KSL]` Scope:** `[KSL]` is **not** restricted to integrable spin-$1/2$ models—it encompasses bare Kitaev and multipolar spin liquids across both **integrable and non-integrable** regimes (walk geometry, spin-space ED/KPM/SDP/iPEPS numerics, coherent 2DCS/3DCS spectroscopy, and bare spin-$3/2$ / quadrupolar / Yao–Lee models).

---

## 2. Live Pillars & Reserved Internal Placeholders (Option A — 5 Live Pillars + Hidden Future Horizons)

### `[FND]` Spin & Parton Foundations *(URL slug: `algebraic-foundations`)*
| Topic Code Range | Sequence Title | Status | Authoritative Federation Source(s) |
| :--- | :--- | :--- | :--- |
| `FND-101`–`FND-103` | **Representation Theory of Spins & Majoranas** | **LIVE** *(3 parts + Companion PDF)* | `study/seminars-and-courses` (`majorana-spin-representation-course`), `kitaev-derivation-spin32` |
| `FND-201`–`FND-203` | **Parton Gauge Theory & Effective Actions** | **LIVE** *(3 parts + Companion PDF)* | `study/seminars-and-courses` (`QSL-Algebraic-Projective-Foundations`), `kitaev-mf` |
| `FND-301`–`FND-30N` | **Thouless–Bogoliubov Gaussian Manifolds & Pfaffian Kinematics** | *Internal placeholder* | `research/qmb/Thouless-Bogoliubov`, `research/qmb/gaussian-qmb` |
| `FND-401`–`FND-40N` | **Finite-Volume CAR Algebras, Rigorous Lattice Proofs & Bosonization** | *Internal placeholder* | `research/qmb/finite-QMB`, `research/qmb/infinite-QMB`, `research/qmb/bosonize-lean` |
| `FND-501`–`FND-50N` | **Lattice Dualities, Non-Invertible Gauging & Categorical AQFT** | *Parked long-term placeholder* | Frozen Tier-3 `research/qft/{jw-and-gauge-field,Cat-AQFT}`, `study/learning-lean` |

### `[KSL]` Kitaev & Multipolar Spin Liquids *(URL slug: `pure-kitaev-layer`)*
| Topic Code Range | Sequence Title | Status | Authoritative Federation Source(s) |
| :--- | :--- | :--- | :--- |
| `KSL-101`–`KSL-104` | **Spin-$1/2$ Kitaev Layer: Walks, Benchmarks & Dynamics** | **LIVE** *(4 parts; future split of `KSL-200s` when numerics expands)* | `research/qsl/kitaev-walk-geometry`, `research/qsl/kitaev-numerics` |
| `KSL-201`–`KSL-20N` | **Spin-Space Numerics: Non-Integrable ED, Finite-$T$ KPM, SDP & iPEPS** | *Internal placeholder* | `research/qsl/kitaev-numerics` (`Wave 2–3B`: Lanczos ED, OFTLM, Pauli-SOS SDP, AD-iPEPS/CTMRG) |
| `KSL-301`–`KSL-30N` | **Coherent Nonlinear Spectroscopy (2DCS/3DCS) & Floquet Engineering** | *Internal placeholder* | `research/qsl/kitaev-coherent-spectroscopy` (`IDEA-KCS-01..08`) |
| `KSL-401`–`KSL-40N` | **Bare Spin-$3/2$, Quadrupolar & Yao–Lee Spin Liquids** | *Internal placeholder* | Bare spin-$3/2$ / multipolar sector of `quadrupolar-ksl-sc`, `kitaev-derivation-spin32` ($\Gamma_8$, $\mathrm{SU}(4)$ $\pi$-flux, Yao–Lee, Coleman hyperoctagon, strain perturbations) |

### `[KMF]` Non-Integrable Kitaev Layers & Mean-Field Theory *(URL slug: `non-integrable-kitaev-layer`)*
*(Architectural note: If future growth favors a 4-pillar pure physical-layer index, `[KMF]` can fold cleanly under `[KSL]` as sub-sequences without breaking any `/seminars/non-integrable-kitaev-layer/` URLs.)*
| Topic Code Range | Sequence Title | Status | Authoritative Federation Source(s) |
| :--- | :--- | :--- | :--- |
| `KMF-101`–`KMF-105` | **Majorana Mean-Field Foundations & Fixed-Point Basins** | **LIVE** *(5 parts)* | `research/qsl/kitaev-mf` (`M2.1`–`M2.2`) |
| `KMF-201`–`KMF-204` *(currently `KMF-106`–`109`)* | **Bulk Phases, Vortices & Exact Constraints** | **LIVE** *(4 parts)* | `research/qsl/kitaev-mf` (`M2.2` Wave 2) |
| `KMF-301`–`KMF-30N` | **Finite-$T$ sc-MFT, Conserving TDHFB/RPA Dynamics & Extended $K\text{–}J\text{–}\Gamma\text{–}\Gamma'$** | *Internal placeholder* | `research/qsl/kitaev-mf` (`Horizon 4 / Wave 3`) |

### `[KSL-SC]` Spin Liquid–Superconductor Hybrids *(URL slug: `qsl-superconductor`)*
| Topic Code Range | Sequence Title | Status | Authoritative Federation Source(s) |
| :--- | :--- | :--- | :--- |
| `KSL-SC-100`–`104` | **Spin Liquid–Superconductor Mini-Course & Projector Deck** | **LIVE** *(4 parts + 21-slide Visual Deck)* | `study/seminars-and-courses`, `research/qsl` unified seminar course |
| `KSL-SC-201`–`204` | **Dipolar Bilayers, Lateral Junctions & Vortex Probes** | **LIVE** *(4 parts)* | `research/qsl/ksl-sc-bilayer`, `research/qsl/kitaev-lateral-junction` |
| `KSL-SC-301`–`304` | **Quadrupolar Spin-$3/2$ Bilayers & Continuum-SC Vortices** | **STAGING (`PR #47`)** *(Parts 1–2 public; Parts 3–4 embargoed vault)* | `research/qsl/quadrupolar-ksl-sc` (`v1.0.0` + future `M4+` Abrikosov lattices & braiding) |
| `KSL-SC-401`–`40N` | **Lateral Junctions, Open-$U(1)$ Conversion & Beyond-ED VMC** | *Internal placeholder (expansion from `KSL-SC-201`)* | `research/qsl/kitaev-lateral-junction` (`M3.0`–`M3.4`) |
| `KSL-SC-501`–`50N` | **Universality Classes & Experimental Detection Blueprint** | *Internal placeholder* | Cross-repo synthesis contrasting Class I (dipolar), Class II-A/B (quadrupolar/hybrid continuum-SC), and Lateral Junctions |

### `[MIC]` Microscopic Models & Materials *(URL slug: `microscopic-derivations`)*
| Topic Code Range | Sequence Title | Status | Authoritative Federation Source(s) |
| :--- | :--- | :--- | :--- |
| `MIC-101`–`MIC-104` | **Microscopic Spin Models & Interfacial Kondo Couplings** | **LIVE** *(4 parts)* | `research/qsl/kitaev-derivation`, `research/qsl/kitaev-derivation-spin32` |
| `MIC-201`–`MIC-20N` | **Double Perovskites ($\mathrm{Ba}_2\mathrm{MgReO}_6$, $\mathrm{Ba}_2\mathrm{NaOsO}_6$), $d^2$ Non-Kramers & $d^3$ Cr-Layers** | *Internal placeholder* | `research/qsl/qsl-microscopic-models`, `research/qsl/kitaev-derivation-spin32` |
| `MIC-301`–`MIC-30N` | **Explicit Metal–Ligand Clusters, Yao–Lee $e_g$ & Anderson-to-Octupolar Kondo** | *Internal placeholder* | `research/qsl/kitaev-derivation-spin32` (`Horizon #2, #5`) |

---

## 3. Hidden Future Federation Horizons *(Not Yet Exposed in `seminars_tracks.yml`)*

| Reserved Prefix | Planned Domain Title | Authoritative Source Repos | Activation Gate |
| :--- | :--- | :--- | :--- |
| `[QMB]` | **1D Many-Body Physics, Criticality & Lattice RG** | `xxz-benchmark`, `qmb-qft-cft`, `lattice-rg-1d` | Activate when first public `QMB-101` module passes `W5` review. |
| `[MTH]` | **Scientific Epistemology & Research Architecture** | `meta/abstract-governance` | Optional; remains chronological `Feed` essays until V1 manuscripts mature. |
