---
id: "feshbach-schur-resolvent"
title: "Feshbach–Schur Effective Hamiltonian and Bond Resolvent"
subtitle: "Exact energy-dependent block elimination that reduces infinite-lattice defect bound states and virtual vison scattering to finite-rank Fredholm determinants"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 230
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "green-functions"
  - "exact-dynamics"
  - "many-body-rigor"
keywords:
  - "Feshbach-Schur complement"
  - "resolvent"
  - "Fredholm determinant"
  - "T-matrix"
  - "bound states"
summary: "Partitioning a Hilbert space into a low-energy or local defect subspace P and its complement Q eliminates Q exactly via the Feshbach-Schur effective Hamiltonian, reducing infinite-volume bound-state and scattering problems to small finite-rank matrix determinants."
---

When a local defect—such as a pair of $\mathbb{Z}_2$ visons, a vacancy, or a local Kondo impurity—is embedded in an infinite two-dimensional lattice, solving the full tight-binding Hamiltonian directly requires diagonalizing an infinite matrix. The **Feshbach–Schur complement** eliminates the entire bulk complement $Q = \mathbf{1} - P$ **exactly** in favor of an energy-dependent effective Hamiltonian $H_{\mathrm{eff}}(z)$ acting only on the tiny defect subspace $P$, turning an infinite-volume spectral problem into a finite-rank determinant.

Think of finding the resonant frequencies of a single loose string attached to a giant piano soundboard: instead of modeling every wood fiber in the soundboard, you summarize the soundboard's exact push-back at frequency $z$ as a single impedance matrix $\Sigma(z)$ acting solely on the endpoints of the loose string.

## Exact Schur complement and bond-resolvent determinant {#schur-resolvent}

Decomposing $H = P H P + P H Q + Q H P + Q H Q$ with orthogonal projectors $P + Q = \mathbf{1}$, the exact projected Green's function $P(z - H)^{-1}P$ equals $\bigl(z - H_{\mathrm{eff}}(z)\bigr)^{-1}$ for every $z$ outside the spectrum of $Q H Q$, where (**[Theorem / E1]**):

$$
\begin{aligned}
H_{\mathrm{eff}}(z)
  &= P H P + P H Q \bigl(z - Q H Q\bigr)^{-1} Q H P, \\
G(z) &= G_0(z) + G_0(z) V \bigl(\mathbf{1} - G_0(z) V\bigr)^{-1} G_0(z), \\
\det\bigl(\mathbf{1}_r - G_0(E) V\bigr) &= 0
  \qquad (\text{rank-}r\text{ defect bound-state equation}).
\end{aligned}
$$

- **Exact thermodynamic vison & vacancy spectra:** Flipping one $\mathbb{Z}_2$ link variable $\hat{u}_{ij} \mapsto -\hat{u}_{ij}$ to create an adjacent vison pair is a rank-$2$ perturbation $V$ on the infinite honeycomb lattice. The resulting $2 \times 2$ Fredholm determinant $\det(\mathbf{1}_2 - G_0(E) V)$ yields the exact thermodynamic vison gap $\Delta_{2v} \approx 0.2633\,|K|$ via a one-dimensional phase-shift integral (Panigrahi–Coleman–Tsvelik 2023) (**[Theorem / E1]** / **[Numerical / E2]**).
- **Bridge to Schrieffer–Wolff & Kondo self-energy:** Expanding $H_{\mathrm{eff}}(z)$ around $z = E_0$ recovers Rayleigh–Schrödinger / Schrieffer–Wolff perturbation theory at finite order, while keeping the full $z = \mathrm{i}\omega_n$ frequency dependence gives the exact octupolar Kondo self-energy $\Sigma_c(\mathrm{i}\omega_n, \mathbf{k})$ of `FND-103` (**[Theorem / E1]**).

## Breakdown boundary: branch cuts and non-perturbative poles {#boundary}

The Feshbach–Schur formula is an exact algebraic identity, not an approximation, yet its self-energy $P H Q(z - Q H Q)^{-1} Q H P$ develops branch cuts wherever $z$ enters the continuous spectrum of $Q H Q$ (**[Boundary / E3]**). Inside a continuum (such as the gapless Kitaev $B$ phase), bound-state poles broaden into resonances on the second Riemann sheet, and replacing $H_{\mathrm{eff}}(z)$ by a static $z$-independent operator breaks down whenever the pole energy approaches the continuum edge (**[Numerical / E2]**).

---

**Where this appears across the site:** [Exact Quenches & Nonlinear Spectroscopy (`KSL-103`)](../../seminars/pure-kitaev-layer/pure-kitaev-exact-dynamics.html) · [Static Visons, Core Spectra & Disorder (`KMF-107`)](../../seminars/non-integrable-kitaev-layer/vortex-properties-ldos-and-interactions.html) · [Local SU(2) Symmetry, Woodbury & Higgs (`KSL-SC-302`)](../../seminars/qsl-superconductor/quadrupolar-course-part2-local-su2-woodbury-and-higgs.html).

**Related concepts:** [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Schrieffer–Wolff Perturbation Theory and Effective Spin Models](schrieffer-wolff-perturbation-theory.html) · [Octupolar Kondo Coupling and Odd-Frequency Pairing](octupolar-kondo-and-odd-frequency-pairing.html).

**Verified references:**

- A. Panigrahi, P. Coleman, and A. Tsvelik, *Analytic calculation of the vison gap in the Kitaev spin liquid*, Phys. Rev. B **108**, 045151 (2023), [arXiv:2303.00093](https://arxiv.org/abs/2303.00093).
- S. Bravyi, D. P. DiVincenzo, and D. Loss, *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826 (2011), [arXiv:1105.0675](https://arxiv.org/abs/1105.0675).
- W.-H. Kao, J. Knolle, G. B. Halász, R. Moessner, and N. B. Perkins, *Vacancy-induced low-energy density of states in the Kitaev spin liquid*, Phys. Rev. X **11**, 011034 (2021), [arXiv:2007.11637](https://arxiv.org/abs/2007.11637).
