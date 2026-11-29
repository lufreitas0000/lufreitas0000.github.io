---
id: "github-projects"
title: "Scientific Software"
order: 25
visible: true
margin_notes:
  - pill: "GitHub profile"
    tone: "blue"
    body: "Public repositories and scientific computing tools on <a href=\"https://github.com/lufreitas0000\">GitHub (@lufreitas0000)</a>."
---

I develop scientific software, formalization libraries, and reproducible calculations, with public repositories hosted on [GitHub](https://github.com/lufreitas0000):

- **Kitaev Spin Liquids & Pure-Python Computational Suite (`kitaev-mf`, `kitaev-derivation`):** `kitaev-mf` implements 4-Majorana Gaussian self-consistent mean-field theory (`scMFT`) on the orthogonal Grassmannian with DIIS, L-Broyden, matrix-sign purification, real-space torus/vortex solvers, and a published Living Lab Book. `kitaev-derivation`—superseding the archived Julia prototype `KitaevDerivation.jl`—provides a pure-Python `SymPy` CAR and multiplet-projector Schrieffer–Wolff CAS cross-checked against a 66-state sparse Fock oracle, fourth-order exchange, and 924-state hexagon ring-exchange benchmarks. Companion QSL repositories (`kitaev-numerics`, `kitaev-walk-geometry`, `ksl-sc-bilayer`) isolate exact finite-cluster spin benchmarks, lattice walk/resolvent geometry, and bilayer couplings under unified verification contracts.
- **Constructive Quantum Many-Body Formalization in Lean 4 (`bosonize-lean` & companion QMB tracks):** `bosonize-lean` is a public standalone Version 1 Lean 4 formalization of finite-lattice 1+1D bosonization (`44` frozen V1 Core modules intact on `main`, expanded to `54` lock-verified Core modules on the `QMB-P1B-04b` coupled-wire consolidation branch via `10` Mathlib4-pinned $(2+1)\mathrm{D}$ coupled-wire duality modules totaling `3,303` LOC, `214` public theorems/lemmas, and `100` definitions/structures plus a quarantined `BosonizeLab/` witness suite, zero `sorry`s, Phase B spinful-model staging modules, and a CI-compiled LaTeX monograph) that keeps finite CAR, polynomial CCR, and formal-series carriers distinct. Companion finite-volume QMB repositories (`finite-QMB`, `gaussian-qmb`, `xxz-benchmark`, `qmb-qft-cft`, `lattice-rg-1d`) consolidate machine-checked Mathlib4 finite-lattice CAR, spin, and spectral theorems—including a Lean 4 multiplet Schrieffer–Wolff bridge connected to `kitaev-derivation`—paired with independent Python numerical cross-checks.
- **Scientific Methodology & Research Governance (Abstract Governance & `project-governance`):** Stack-agnostic repository workflows separating exploratory notes, living lab books, and clean manuscripts (Three-Front R&D), paired with pre-registered hypothesis contracts, five-column discovery/pivot logs, and separated author/referee verification gates. Detailed project hubs and matured research-log entries appear in the [Feed](notes/index.html) section.
