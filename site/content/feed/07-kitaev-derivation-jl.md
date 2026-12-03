---
id: "kitaev-derivation-jl"
title: "kitaev-derivation: Symbolic Schrieffer–Wolff derivations"
subtitle: ""
date: "2026-11"
revised_at: "2026-12"
order: 60
visible: true
kind: "project"
evidence_status: "expository-synthesis"
external_url: "https://github.com/lufreitas0000/kitaev-derivation"
tags:
  - "hubbard-kanamori"
  - "kitaev-heisenberg"
  - "symbolic-computation"
  - "charge-density"
  - "python"
  - "lean4"
keywords:
  - "Python"
  - "SymPy"
  - "Schrieffer-Wolff"
  - "fermionic CAR"
  - "Fock oracle"
  - "dressed charge density"
  - "perturbative validity"
  - "ring exchange"
  - "computer algebra"
  - "formal verification"
  - "KitaevDerivation.jl"
figures:
  - src: "../../assets/img/gallery/feed/kd-sw-oracle-pipeline.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the symbolic SymPy CAR and d4 multiplet-projector pipeline cross-checked against 66-state, 816-state, and 924-state sparse Fock oracles, and (b) machine-precision asymptotic locks contrasted with finite-hopping g=1 truncation errors"
    caption: "Verification architecture of kitaev-derivation: (a) symbolic $d^4$ multiplet-projector derivations are cross-checked independently against $66$-state bond, $816$-state triangle, and $924$-state hexagon sparse Fock oracles; (b) machine-precision coefficient parity as $g \\to 0$ is kept strictly separate from finite-hopping ($g = 1$) truncation accuracy and $j_{\\mathrm{eff}} = 3/2$ intruder detection."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "A pure-Python SymPy Schrieffer–Wolff projector CAS paired with 66-state bond and 816-state triangle sparse Fock oracles covering fourth-order exchange, the dressed third-order charge-density operator, and physical-hopping validity audits, superseding the archived Julia prototype KitaevDerivation.jl."
---

This project derives effective Kitaev and extended Kitaev–Heisenberg ($J, K, \Gamma, \Gamma'$) spin interactions—together with the same-gauge dressed electric charge-density operator—from multiorbital $t_{2g}^5$ Hubbard–Kanamori Hamiltonians while keeping fermionic canonical anticommutation relations (CAR), local $d^4$ multiplet projectors, and perturbative transformations explicit rather than relying on uncontrolled dense expansions. It began as the Julia prototype `KitaevDerivation.jl`. **The legacy Julia repository is now archived and replaced by the pure-Python successor `kitaev-derivation`.**

## Symbolic multiplet projectors and second-/fourth-order exchange {#exchange}

In `kitaev-derivation`, symbolic CAR normal-ordering and exact $d^4$ multiplet projectors ($P_{[L=0,1,2]}$) in `SymPy` reproduce the Jackeli–Khaliullin pure-bond cancellation ($K = -\frac{8 J_H t_2^2}{3(U - 3J_H)(U - J_H)}$, $J = \Gamma = \Gamma' = 0$) and Rau–Lee–Kee $C_2/C_3$ bond symmetries, cross-checked to machine precision ($< 10^{-16}$) against an independent $66$-state two-hole sparse Fock-space oracle (`scipy.sparse`) across $x$, $y$, and $z$ bonds.

At fourth order, channel-decomposed Bravyi–DiVincenzo–Loss (BDL) / Takahashi bond exchanges—explicitly separating the $34$-state charge-denominator projector approximation from the full $66$-state finite-SOC ($j_{\mathrm{eff}} = 3/2$) manifold—match non-perturbative Richardson-extrapolated BDL direct rotation to $\le 7.80 \times 10^{-10}$. Separately, a segregated phenomenological $924$-state two-mode Kramers-doublet hexagon model extracts Peierls $\pi$-flux ring exchange to $\le 7.31 \times 10^{-7}$ and demonstrates that the commuting outward flux operator $W_p = \sigma_0^y \sigma_1^z \sigma_2^x \sigma_3^y \sigma_4^z \sigma_5^x$ carries only $0.0123\%$ to $0.0019\%$ of $\|H_{\mathrm{ring}}^{(6)}\|_F^2$ across $2{,}080$ Pauli strings.

## Electrically responsive superexchange and the dressed charge-density operator {#charge-density}

Introducing a scalar electrostatic bias $H_E = \frac{\delta}{2}(\bar{N}_i - \bar{N}_j)$ scales all anisotropic bond exchanges identically by $(1 + \xi_1\xi_2)/((1 - \xi_1^2)(1 - \xi_2^2))$ ($\xi_L = \delta/\Delta_L$). Because any real symmetric hopping matrix $\mathbf{T}_{ij} = \mathbf{T}_{ij}^T$ diagonalizes under a simultaneous $\mathrm{SO}(3)$ rotation into a $D_2$-symmetric frame, an exact **Null-Dzyaloshinskii–Moriya selection rule** forces $\mathbf{D}(\delta) \equiv \mathbf{0}$ on every directed channel (verified to $< 10^{-14}$ against the $66$-state oracle); nonzero DM interactions require asymmetric hopping or non-commuting local crystal fields.

On a three-site NN–NNN triangle ($816$ states, $8$-dimensional $P_0$ ground manifold), evaluating the same-gauge dressed hole-density operator $\delta\bar{N}_i^{\mathrm{eff}} = P_0 e^S (\bar{N}_i - \mathbf{1}) e^{-S} P_0$ through $O(t^2)$ and $O(t_a t_b t_2')$ satisfies exact operator neutrality ($\sum_i \delta\bar{N}_i^{\mathrm{eff}} = 0$) and the non-perturbative gauge-connection identity $\partial_\lambda H_{\mathrm{eff}} = \delta\bar{N}_i^{\mathrm{eff}} + [A_\lambda, H_{\mathrm{eff}}]$ ($5.7 \times 10^{-11}$ on $816$-state BDL). Unified $12$-path Baker–Campbell–Hausdorff contraction matches the $816$-state oracle to $6.94 \times 10^{-18}$ and reconciles Pereira–Egger (2020) and Freitas *et al.* (2024) identically.

## Physical-hopping validity and the Lean 4 formal bridge {#validity-and-lean}

Machine-precision agreement as $g \to 0$ certifies Taylor coefficients, not truncation accuracy at physical hopping $g = 1$. Adiabatic $H(g) = H_0 + gV$ scans track both the excited-state gap and the minimum singular value $\sigma_{\min}(P_0 P(g))$ fail-closed against $j_{\mathrm{eff}} = 3/2$ intruder crossings. On finite-SOC reference bonds, whole-matrix errors drop from $21.58\%$ ($\alpha\text{-RuCl}_3$) and $17.99\%$ ($\mathrm{Na}_2\mathrm{IrO}_3$) at $O(t^2)$ to $2.04\%$ and $2.17\%$ at $O(t^4)$, even while small cancelling couplings still undergo large relative shifts; on isolated $816$-state triangles, odd-$t_2'$ charge-density truncation errors reach $27.9\%$–$34.7\%$ (projected) and $96.0\%$ (finite SOC), versus $5.51\%$ on $O(t^2)$-dominated biased triangles.

To keep symbolic and numerical computer algebra cleanly separated from machine-checked theorem proving, formal Lean 4 algebraic proofs were routed to the companion repository `finite-QMB` (module `FiniteQMB.Models.KitaevKanamoriSW`), verifying the `CARSystem` hopping commutator, orthogonal excited-multiplet projectors, reduced resolvent identities, and second-order Schrieffer–Wolff multiplet expansion with an explicit non-vacuity matrix witness. These results certify finite-cluster strong-coupling expansions under explicit $t_{2g}$ idealizations; lattice-scale mean-field and dynamical modeling remain separate layers in `kitaev-mf` and sibling repositories.

**Further reading:** [Active Python repository (kitaev-derivation)](https://github.com/lufreitas0000/kitaev-derivation) · [WIP research notes & compiled drafts](https://github.com/lufreitas0000/kitaev-derivation/releases/tag/wip-notes) · [Archived Julia prototype (KitaevDerivation.jl)](https://github.com/lufreitas0000/KitaevDerivation.jl)
