---
id: "kitaev-derivation-jl"
title: "kitaev-derivation: Symbolic Schrieffer–Wolff derivations"
subtitle: ""
date: "2026-11"
revised_at: "2026-11"
order: 60
visible: true
kind: "project"
evidence_status: "expository-synthesis"
external_url: "https://github.com/lufreitas0000/kitaev-derivation"
tags:
  - "hubbard-kanamori"
  - "kitaev-heisenberg"
  - "symbolic-computation"
  - "python"
  - "lean4"
keywords:
  - "Python"
  - "SymPy"
  - "Schrieffer-Wolff"
  - "fermionic CAR"
  - "Fock oracle"
  - "ring exchange"
  - "computer algebra"
  - "formal verification"
  - "KitaevDerivation.jl"
summary: "A pure-Python SymPy Schrieffer–Wolff projector CAS and 66-state sparse Fock oracle superseding the archived Julia prototype KitaevDerivation.jl, with formal Lean 4 algebraic proofs routed to finite-QMB."
---

This project derives effective Kitaev and extended Kitaev–Heisenberg ($J, K, \Gamma, \Gamma'$) spin interactions from multiorbital $t_{2g}^5$ Hubbard–Kanamori Hamiltonians while keeping fermionic canonical anticommutation relations (CAR), local $d^4$ multiplet projectors, and perturbative transformations explicit rather than relying on uncontrolled dense expansions. It began as the Julia prototype `KitaevDerivation.jl`. **The legacy Julia repository is now archived and replaced by the pure-Python successor `kitaev-derivation`.**

In `kitaev-derivation`, symbolic CAR normal-ordering and exact $d^4$ multiplet projectors ($P_{[L=0,1,2]}$) in `SymPy` reproduce the Jackeli–Khaliullin pure-bond cancellation and Rau–Lee–Kee $C_2/C_3$ bond symmetries, cross-checked to machine precision (`< 1e-13`) against an independent 66-state two-hole sparse Fock-space oracle (`scipy.sparse`) across $x$, $y$, and $z$ bonds (`M2.1`). At fourth order (`M2.2`), channel-decomposed Bravyi–DiVincenzo–Loss (BDL) / Takahashi bond exchanges—separating infinite-SOC (34-state) and finite-SOC (66-state, $j=3/2$) intermediate channels—match non-perturbative Richardson-extrapolated BDL rotation to $\le 7.41 \times 10^{-10}$, and a 6-site 924-state Kramers-doublet hexagon calculation extracts Peierls $\pi$-flux ring exchange to $\le 7.31 \times 10^{-7}$.

To keep symbolic/numerical computer algebra cleanly separated from machine-checked theorem proving, formal Lean 4 algebraic proofs were routed to the companion repository `finite-QMB` (module `FiniteQMB.Models.KitaevKanamoriSW`, merged as PR `#52`), verifying the `CARSystem` hopping commutator, orthogonal excited-multiplet projectors, reduced resolvent identities, and second-order Schrieffer–Wolff multiplet expansion with an explicit non-vacuity matrix witness. These results certify finite-cluster strong-coupling expansions under explicit $t_{2g}$ idealizations; lattice-scale mean-field and dynamical modeling remain separate layers in `kitaev-mf` and sibling repositories.

[Active Python repository (kitaev-derivation)](https://github.com/lufreitas0000/kitaev-derivation) · [Archived Julia prototype (KitaevDerivation.jl)](https://github.com/lufreitas0000/KitaevDerivation.jl)
