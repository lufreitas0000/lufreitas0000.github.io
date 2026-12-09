---
id: "octupolar-kondo-and-odd-frequency-pairing"
title: "Octupolar Kondo Coupling and Odd-Frequency Pairing"
subtitle: "How a time-reversal-odd rank-3 multipolar exchange between a quadrupolar spin liquid and itinerant electrons generates odd-frequency superconducting correlations"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 218
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "qsl-superconductor"
  - "kondo"
  - "odd-frequency"
  - "spin-3-2-kitaev"
keywords:
  - "octupolar Kondo coupling"
  - "odd-frequency pairing"
  - "quadrupolar spin liquid"
  - "Schur complement self-energy"
  - "Berezinskii symmetry"
summary: "In a spin-3/2 quadrupolar spin liquid coupled to conduction electrons, the A2g octupolar Kondo interaction preserves the static Z2 flux background and induces odd-frequency superconducting correlations via a frequency-odd self-energy."
---

In conventional BCS superconductivity, two electrons form an equal-time pair whose anomalous Green's function $F(\mathrm{i}\omega_n)$ is even in Matsubara frequency. When itinerant electrons hybridize with a fractionalized quantum spin liquid, however, pairing can become **dynamically retarded**—vanishing at equal times ($\tau = 0$) yet remaining nonzero at finite frequency with $F(\mathrm{i}\omega_n) = -F(-\mathrm{i}\omega_n)$. In the spin-$3/2$ quadrupolar spin liquid of de Farias *et al.*, the exact **octupolar Kondo coupling** provides a clean, flux-preserving mechanism for this **odd-frequency pairing**.

Think of two dancers sharing a stage where they are forbidden to occupy the same spot at the exact same instant (zero equal-time pair amplitude), yet every step taken by the first dancer is answered half a beat later by the second through a hidden resonator underneath the floor—the itinerant Majorana bath of the spin liquid.

## Flux-preserving octupolar exchange and Schur-complement self-energy {#octupolar-schur}

In the six-Majorana representation of a $\Gamma_8^+$ quartet, the cubic-singlet ($A_{2g}$) magnetic octupole $T_j^{xyz} \propto \mathrm{i}\theta_j^x\theta_j^z$ commutes with all three bond-diagonal gauge operators $\eta_j^a$ and therefore commutes with every plaquette flux $W_p$ (**[Theorem / E1]**). Coupling $T_j^{xyz}$ to the local charge/pairing-channel Majorana bilinear of conduction electrons yields an exactly quadratic bilayer problem in a fixed $\mathbb{Z}_2$ flux sector:

$$
\begin{aligned}
H_K &= J_K \sum_j \hat{v}_j(\phi_j)\,(\mathrm{i}\tilde{\zeta}_j^\perp \theta_j^x),
  \qquad [H_K, W_p] = 0, \\
\Sigma_c(\mathrm{i}\omega_n, \mathbf{k})
  &= V\bigl(\mathrm{i}\omega_n \mathbf{1}_4 - \mathcal{H}_s(\mathbf{k})\bigr)^{-1} V^\dagger, \\
F_{\mathrm{intra}}(\mathrm{i}\omega_n, \mathbf{k})
  &= -F_{\mathrm{intra}}(-\mathrm{i}\omega_n, \mathbf{k}).
\end{aligned}
$$

- **Exact Schur complement:** Integrating out the $4$-band itinerant Majorana block $\mathcal{H}_s(\mathbf{k})$ of the quadrupolar spin liquid produces the exact $2 \times 2$ sublattice Schur-complement self-energy $\Sigma_c(\mathrm{i}\omega_n, \mathbf{k})$ (`FND-103`, `KSL-SC-301`) (**[Theorem / E1]**). Its diagonal intra-sublattice propagator is strictly **odd in Matsubara frequency** ($G_{\theta,\mathrm{intra}}(\mathrm{i}\omega_n, \mathbf{k}) = -G_{\theta,\mathrm{intra}}(-\mathrm{i}\omega_n, \mathbf{k})$), whereas the off-diagonal inter-sublattice block carries an **even-frequency** contribution proportional to $\lambda^2 g(\mathbf{k})$ whenever $\lambda \neq 0$.
- **SPOT symmetry classification:** By Fermi–Dirac statistics, the anomalous pair amplitude satisfies $S \cdot P \cdot O \cdot T = -1$ (Spin, Parity, Orbital, Time/Frequency). Odd frequency ($T = -1$) therefore allows **even-parity ($s$-wave), spin-triplet** (or orbital-triplet) pairing without violating the Pauli exclusion principle.
- **Fine-tuned vs. generic SC coupling:** Notice the strict distinction established in `FND-103`: generic $s$-wave BCS pairing mixes all four electronic Majoranas, whereas the exactly solvable decoupling above requires the specific octupolar channel alignment that preserves $[H_K, W_p] = 0$ (**[Theorem / E1]**).

## Breakdown boundary: dipolar perturbations and stability {#boundary}

Real $j_{\mathrm{eff}} = 3/2$ interfaces generically include ordinary dipolar Kondo exchange $J_D\,\mathbf{s}_j \cdot \mathbf{J}_j$ alongside octupolar $J_K$ (**[Boundary / E3]**). Dipolar exchange does not commute with $W_p$, introduces vison dynamics, and competes with odd-frequency pairing against heavy-Fermi-liquid formation or magnetic order; moreover, whether a purely odd-frequency bulk condensate exhibits a diamagnetic or paramagnetic Meissner response depends sensitively on the microscopic vertex structure and cannot be inferred from the self-energy pole alone (**[Numerical / E2]**).

---

**Where this appears across the site:** [Interlayer QSL–SC Kondo Coupling (`MIC-104`)](../../seminars/microscopic-derivations/microscopic-qsl-sc-kondo-coupling.html) · [Spin-3/2 Integrability & Quadrupolar QSL (`FND-103`)](../../seminars/algebraic-foundations/spin-three-halves-integrability-and-qsl.html) · [Bilayer Bulk Phases Without Vortices (`KSL-SC-201`)](../../seminars/qsl-superconductor/qsl-sc-bilayer-bulk-phases.html) · [Quadrupolar Course Part 1 (`KSL-SC-301`)](../../seminars/qsl-superconductor/quadrupolar-course-part1-cl6-projection-and-pairing.html).

**Related concepts:** [Octahedral Gamma-8 Quartets and Multipoles](octahedral-gamma8-quartets-and-multipoles.html) · [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Majorana Zero Modes and CdGM Vortex Cores](majorana-zero-modes-and-cdgm-vortex-cores.html) · [Schrieffer–Wolff Perturbation Theory and Effective Spin Models](schrieffer-wolff-perturbation-theory.html).

**Verified references:**

- P. Coleman, E. Miranda, and A. Tsvelik, *Odd-frequency pairing in the Kondo lattice*, Phys. Rev. B **49**, 8955–8982 (1994), [arXiv:cond-mat/9305017](https://arxiv.org/abs/cond-mat/9305017).
- U. F. P. Seifert, T. Meng, and M. Vojta, *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118 (2018), [arXiv:1710.09381](https://arxiv.org/abs/1710.09381).
- C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
