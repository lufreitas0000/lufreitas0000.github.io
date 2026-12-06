---
id: "kitaev-derivation-jl"
title: "kitaev-derivation: Symbolic Schrieffer–Wolff derivations"
subtitle: ""
date: "2026-11-13"
revised_at: "2026-12-06"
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
summary: "How real electrons hopping inside spin-orbit-coupled insulators produce effective Kitaev spin couplings and electric charge textures: a pure-Python symbolic algebra and sparse exact-diagonalization audit suite superseding the archived Julia prototype KitaevDerivation.jl."
---

Why would real electrons moving inside a crystal obey an exotic directional spin interaction like the Kitaev honeycomb model? In Mott insulators such as $\alpha\text{-RuCl}_3$ and $\mathrm{Na}_2\mathrm{IrO}_3$, strong Coulomb repulsion prevents electrons from hopping freely from site to site, leaving one effective spin-$1/2$ magnetic moment ($j_{\mathrm{eff}} = 1/2$, arising from five electrons in three $t_{2g}$ orbitals under strong spin–orbit coupling) on each atom. Even though real charge motion is frozen, brief *virtual* hops to neighboring atoms and back mediate effective spin–spin couplings ($J, K, \Gamma, \Gamma'$) and tiny spin-dependent shifts in the local electric charge density.

The systematic mathematical tool for integrating out those high-energy virtual hops is the **Schrieffer–Wolff transformation**—a unitary rotation $H_{\mathrm{eff}} = P_0 e^S H e^{-S} P_0$ that projects a multiorbital electron model (the Hubbard–Kanamori Hamiltonian) onto the low-energy spin manifold $P_0$. Doing these expansions by hand beyond second order is notoriously error-prone because dozens of intermediate electronic multiplets cancel delicately against one another.

[**kitaev-derivation**](https://github.com/lufreitas0000/kitaev-derivation) automates these derivations in pure Python (`SymPy`) while keeping fermionic canonical anticommutation relations (CAR), local excited-multiplet projectors, and perturbative transformations completely explicit rather than relying on opaque dense matrix expansions. The project began as the Julia prototype `KitaevDerivation.jl`; **the legacy Julia repository is now archived and replaced by the pure-Python successor `kitaev-derivation`.**

## Symbolic multiplet projectors and second-/fourth-order exchange {#exchange}

Instead of trusting symbolic algebra on its own, every analytic formula produced by `kitaev-derivation` is cross-checked against an independent numerical **Fock-space oracle**—a sparse exact matrix representation (`scipy.sparse`) of the full multiorbital electron cluster with zero perturbative approximations:

- **Second-order superexchange on a single bond ($66$-state oracle):** Symbolic CAR normal-ordering with exact two-hole ($d^4$) multiplet projectors ($P_{[L=0,1,2]}$) reproduces the famous Jackeli–Khaliullin cancellation—where ordinary isotropic Heisenberg exchange vanishes and leaves a pure Kitaev coupling $K = -\frac{8 J_H t_2^2}{3(U - 3J_H)(U - J_H)}$ ($J = \Gamma = \Gamma' = 0$)—as well as the Rau–Lee–Kee $C_2/C_3$ bond symmetries, agreeing with the $66$-state two-site sparse oracle to machine precision ($< 10^{-16}$) across $x$, $y$, and $z$ bonds.
- **Fourth-order bond exchange and six-site ring exchange ($924$-state oracle):** Using the Bravyi–DiVincenzo–Loss (BDL) / Takahashi expansion, the code separates an idealized infinite spin–orbit coupling ($34$-state) subspace from the full finite spin–orbit coupling ($66$-state, $j_{\mathrm{eff}} = 3/2$) manifold and matches non-perturbative Richardson-extrapolated BDL rotation to $\le 7.80 \times 10^{-10}$. On a six-site hexagon ($924$-state Kramers-doublet model), it extracts sixth-order Peierls $\pi$-flux ring exchange to $\le 7.31 \times 10^{-7}$ and shows that the commuting plaquette flux operator $W_p = \sigma_0^y \sigma_1^z \sigma_2^x \sigma_3^y \sigma_4^z \sigma_5^x$ accounts for only $0.0123\%$ to $0.0019\%$ of the Frobenius weight across $2{,}080$ generated Pauli strings.

## Electrically responsive superexchange and the dressed charge-density operator {#charge-density}

Even in an electrical insulator, virtual electron hops give magnetic textures a tiny electric fingerprint—the microscopic mechanism behind electrical detection and trapping of $\mathbb{Z}_2$ vortices. `kitaev-derivation` audits two electrical questions directly:

- **Why a uniform bond bias produces no Dzyaloshinskii–Moriya twist:** Adding a scalar electrostatic bias $H_E = \frac{\delta}{2}(\bar{N}_i - \bar{N}_j)$ rescales all anisotropic bond exchanges by the shared factor $(1 + \xi_1\xi_2)/((1 - \xi_1^2)(1 - \xi_2^2))$ ($\xi_L = \delta/\Delta_L$). Because any real symmetric hopping matrix $\mathbf{T}_{ij} = \mathbf{T}_{ij}^T$ can be diagonalized by a single $\mathrm{SO}(3)$ rotation into a $D_2$-symmetric frame, an exact **Null-Dzyaloshinskii–Moriya selection rule** forces the antisymmetric DM vector $\mathbf{D}(\delta) \equiv \mathbf{0}$ on every channel (verified to $< 10^{-14}$ against the $66$-state oracle). Nonzero DM terms require asymmetric hopping or non-commuting local crystal fields.
- **Same-gauge charge redistribution on a triangle ($816$-state oracle):** To compute the effective local charge density $\delta\bar{N}_i^{\mathrm{eff}} = P_0 e^S (\bar{N}_i - \mathbf{1}) e^{-S} P_0$ consistently, the observable must undergo the *exact same* unitary rotation $e^S$ as the Hamiltonian. On a three-site triangle ($816$ states, $8$-dimensional low-energy spin subspace), the derived $O(t^2)$ and $O(t_a t_b t_2')$ operators satisfy exact total charge neutrality ($\sum_i \delta\bar{N}_i^{\mathrm{eff}} = 0$) and the exact gauge-connection identity $\partial_\lambda H_{\mathrm{eff}} = \delta\bar{N}_i^{\mathrm{eff}} + [A_\lambda, H_{\mathrm{eff}}]$ (verified to $5.7 \times 10^{-11}$). A unified $12$-path Baker–Campbell–Hausdorff contraction matches the $816$-state oracle to $6.94 \times 10^{-18}$ and reconciles Pereira–Egger (2020) with Freitas *et al.* (2024) identically.

## Physical-hopping validity and companion projects {#validity-and-lean}

A classic trap in perturbation theory is mistaking **exact Taylor coefficients** (as a formal scaling factor $g \to 0$) for **accurate predictions at physical hopping ($g = 1$)**. `kitaev-derivation` therefore tracks adiabatic paths $H(g) = H_0 + gV$ from $g = 0$ to $g = 1$, monitoring both the excitation gap and the projector overlap $\sigma_{\min}(P_0 P(g))$ to flag when high-energy $j_{\mathrm{eff}} = 3/2$ "intruder" levels cross down into the low-energy manifold. On finite-SOC reference bonds, whole-matrix errors fall from $21.58\%$ ($\alpha\text{-RuCl}_3$) and $17.99\%$ ($\mathrm{Na}_2\mathrm{IrO}_3$) at second order to $2.04\%$ and $2.17\%$ at fourth order, while small cancelling couplings can still shift substantially; on isolated $816$-state triangles, third-order charge-density truncation errors reach $27.9\%$–$34.7\%$ (projected) and $96.0\%$ (finite SOC), versus $5.51\%$ on second-order-dominated biased triangles.

To keep each layer cleanly testable, `kitaev-derivation` hands off two adjacent tasks to dedicated companion repositories:

- **Machine-checked algebraic proofs (`finite-QMB`):** My Lean 4 formalization library for finite-volume quantum many-body physics (`FiniteQMB.Models.KitaevKanamoriSW`) independently proves the fermionic CAR hopping commutator, orthogonal excited-multiplet projector identities, reduced resolvent identities, and the second-order Schrieffer–Wolff multiplet expansion with an explicit non-vacuity matrix witness.
- **Lattice-scale mean-field and dynamical modeling ([kitaev-mf](kitaev-mf.html)):** Once microscopic spin couplings $(J, K, \Gamma, \Gamma')$ are certified on small clusters here, large-lattice phase diagrams, vortices, and self-consistent Majorana solvers live in `kitaev-mf`.

---

**Further reading:** [Active Python repository (kitaev-derivation)](https://github.com/lufreitas0000/kitaev-derivation) · [WIP research notes & compiled drafts](https://github.com/lufreitas0000/kitaev-derivation/releases/tag/wip-notes) · [Archived Julia prototype (KitaevDerivation.jl)](https://github.com/lufreitas0000/KitaevDerivation.jl).

**Related concept notes:** [Schrieffer–Wolff Perturbation Theory and Effective Spin Models](schrieffer-wolff-perturbation-theory.html) · [Low-Energy Projection and Operator Realizability](low-energy-projection-and-operator-realizability.html) · [kitaev-mf: Majorana mean-field theory](kitaev-mf.html).
