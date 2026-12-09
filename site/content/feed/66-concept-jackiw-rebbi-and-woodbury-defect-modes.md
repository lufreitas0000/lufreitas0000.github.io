---
id: "jackiw-rebbi-and-woodbury-defect-modes"
title: "Jackiw–Rebbi Defect Modes and Woodbury T-Matrix"
subtitle: "How continuum mass-domain-wall zero modes and the exact infinite-lattice Woodbury resolvent unify bound states at lateral QSL–SC junctions and vortex cores"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 237
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "qsl-superconductor"
  - "woodbury"
  - "lateral-junction"
  - "green-functions"
keywords:
  - "Jackiw-Rebbi zero mode"
  - "Woodbury matrix identity"
  - "T-matrix resolvent"
  - "unequal-velocity junction"
  - "defect bound states"
summary: "The Jackiw-Rebbi mechanism binds a topological zero mode wherever a Dirac mass changes sign across a junction, while the exact Woodbury T-matrix identity computes lattice defect bound states and local density of states directly in the infinite-volume thermodynamic limit."
---

Two complementary analytical tools anchor the study of localized subgap states in Kitaev spin-liquid–superconductor (`QSL–SC`) heterostructures: in the **continuum**, the **Jackiw–Rebbi** equation explains how a sign-changing Dirac mass across a lateral interface or vortex traps a chiral or zero-energy mode; on the **microscopic lattice**, the **Woodbury $T$-matrix identity** solves any finite-rank defect perturbation $V$ directly in the infinite-volume thermodynamic limit with zero finite-size boundary artifacts.

Think of two halves of a bridge built from cables with different wave speeds ($v_1 \neq v_2$) joined at $x = 0$: the Jackiw–Rebbi wavefunction shows how a standing wave decays exponentially into both sides at rates $m_1/v_1$ and $m_2/v_2$, while the Woodbury $T$-matrix lets you compute the exact vibration spectrum of the joint on an infinitely long lattice by inverting only a tiny matrix at the splice.

## Unequal-velocity Jackiw–Rebbi mode and Woodbury resolvent {#jr-woodbury}

For a one-dimensional Dirac junction with velocity $v(x)$ and mass $m(x)$ changing sign across $x = 0$, and for an infinite-lattice tight-binding system $H = H_0 + U C U^\dagger$ with finite-rank defect $V = U C U^\dagger$, the exact bound-state wavefunction and Green's function satisfy (**[Theorem / E1]**):

$$
\begin{aligned}
\psi_0(x) &\propto \frac{1}{\sqrt{v(x)}}
  \exp\biggl(-\int_0^x \frac{m(x')}{v(x')}\,\mathrm{d}x'\biggr) \chi_0, \\
G(z) &= G_0(z) + G_0(z) U \bigl(C^{-1} - U^\dagger G_0(z) U\bigr)^{-1}
  U^\dagger G_0(z), \\
\det\bigl(C^{-1} - U^\dagger G_0(E) U\bigr) &= 0
  \qquad (\text{exact lattice bound-state poles}).
\end{aligned}
$$

- **Unequal-velocity weight shift:** When the two sides of a lateral `QSL–SC` junction have different Fermi/Majorana velocities $r = v_{\mathrm{SC}}/v_{\mathrm{QSL}} \neq 1$, the $1/\sqrt{v(x)}$ flux-conservation factor concentrates the local interface density $|\psi_0(0^\pm)|^2 \propto 1/v(x)$ on the slower side, and in the coupled two-channel seam (`KSL-SC-104`) with common decay length $\xi_{\mathrm{kink}}$, the integrated channel weight ratio scales as $w_{\mathrm{KSL}}/w_{\mathrm{SC}} = v_{\mathrm{SC}}/v_{\mathrm{KSL}}$ (**[Theorem / E1]** / **[Numerical / E2]**).
- **Exact thermodynamic lattice resolution:** Because $G_0(z)$ is evaluated from the translation-invariant bulk Brillouin-zone integral, the Woodbury $T$-matrix resolves subgap bound states, vison–vortex hybridization, and local density of states on an infinite lattice without finite-size level discretization (**[Theorem / E1]** / **[Numerical / E2]**).

## Breakdown boundary: strong interactions and extended defects {#boundary}

Both the continuum Jackiw–Rebbi equation and the single-particle Woodbury $T$-matrix describe quadratic (non-interacting or mean-field) quasiparticles (**[Boundary / E3]**). When a defect extends over a macroscopic region (large rank $r$), the Woodbury matrix $C^{-1} - U^\dagger G_0 U$ grows as $r \times r$; and when quartic interactions beyond mean-field theory drive local Kondo screening or magnetic reconstruction, self-consistent or many-body methods are required (**[Numerical / E2]**).

---

**Where this appears across the site:** [Lateral Spin Liquid–Superconductor Junctions (`KSL-SC-104`)](../../seminars/qsl-superconductor/qsl-sc-side-by-side-layers.html) · [Local SU(2) Symmetry, Woodbury & Higgs (`KSL-SC-302`)](../../seminars/qsl-superconductor/quadrupolar-course-part2-local-su2-woodbury-and-higgs.html) · [Vortex Detection & Host Parity (`KSL-SC-204`)](../../seminars/qsl-superconductor/qsl-sc-course-part5-electron-detection-and-host-parity.html).

**Related concepts:** [Feshbach–Schur Effective Hamiltonian and Bond Resolvent](feshbach-schur-resolvent.html) · [Majorana Zero Modes and CdGM Vortex Cores](majorana-zero-modes-and-cdgm-vortex-cores.html) · [Anyon Condensation and Higgs Confinement](anyon-condensation-and-higgs-confinement.html).

**Verified references:**

- N. Read and D. Green, *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297 (2000), [arXiv:cond-mat/9906453](https://arxiv.org/abs/cond-mat/9906453).
- L. Fu and C. L. Kane, *Superconducting proximity effect and Majorana fermions at the surface of a topological insulator*, Phys. Rev. Lett. **100**, 096407 (2008), [arXiv:0707.1692](https://arxiv.org/abs/0707.1692).
- A. Panigrahi, P. Coleman, and A. Tsvelik, *Analytic calculation of the vison gap in the Kitaev spin liquid*, Phys. Rev. B **108**, 045151 (2023), [arXiv:2303.00093](https://arxiv.org/abs/2303.00093).
