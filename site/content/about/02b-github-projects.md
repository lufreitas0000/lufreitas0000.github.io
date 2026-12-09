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

- **Kitaev Spin Liquids & Pure-Python Computational Suite (`kitaev-mf`, `kitaev-derivation`):** `kitaev-mf` implements 4-Majorana Gaussian self-consistent mean-field theory (`scMFT`) on the orthogonal Grassmannian with DIIS, L-Broyden, matrix-sign purification, multi-cell static RPA, exact finite-cluster Gutzwiller projection oracles, real-space torus/vortex solvers, and a published Living Lab Book. `kitaev-derivation`—superseding the archived Julia prototype `KitaevDerivation.jl`—provides a pure-Python `SymPy` CAR and multiplet-projector Schrieffer–Wolff CAS cross-checked against 66-state two-site and 816-state three-site sparse Fock oracles covering fourth-order exchange, the dressed $O(t^2) + O(t_a t_b t_2')$ charge-density operator, adiabatic physical-hopping validity audits, and 924-state hexagon ring-exchange benchmarks. Companion pure-Kitaev and bilayer QSL research tracks isolate exact finite-cluster spin/SDP benchmarks, lattice walk and two-vison resolvent geometry, nonlinear coherent spectroscopy, and superconductor–spin-liquid couplings under unified verification contracts.
- **Constructive Quantum Many-Body Formalization in Lean 4 (`bosonize-lean` & companion QMB tracks):** `bosonize-lean` is a public standalone Version 1 Lean 4 formalization of finite-lattice 1+1D bosonization holding `54` lock-verified Core modules on `main` (`44` frozen V1 Core modules plus `10` Mathlib4-pinned $(2+1)\mathrm{D}$ coupled-wire duality modules totaling `3,303` LOC, `214` public theorems/lemmas, and `100` definitions/structures) alongside `5` locked Chapter 21 spinful-model staging stubs (`59` files in `stub_locks.v2.json`), a quarantined `BosonizeLab/` witness suite, zero `sorry`s, and a CI-compiled LaTeX monograph that keeps finite CAR, polynomial CCR, and formal-series carriers distinct. Companion finite-volume QMB repositories (`finite-QMB`, `gaussian-qmb`, `xxz-benchmark`, `qmb-qft-cft`, `lattice-rg-1d`) consolidate machine-checked Mathlib4 finite-lattice CAR, spin, and spectral theorems with zero legacy zero-Mathlib islands remaining—including a modularized Core+Lab Lean 4 suite and a multiplet Schrieffer–Wolff bridge connected to `kitaev-derivation`—paired with independent Python numerical cross-checks.
- **Scientific Methodology & Research Governance (Abstract Governance & `project-governance`):** Stack-agnostic repository workflows separating exploratory notes, living lab books, and clean manuscripts (Three-Front R&D), paired with pre-registered hypothesis contracts, five-column discovery/pivot logs, and separated author/referee verification gates. Detailed project hubs and matured research-log entries appear in the [Feed](notes/index.html) section.
