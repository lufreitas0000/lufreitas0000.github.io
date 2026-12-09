---
id: "chern-topology-sixteenfold-way"
title: "Majorana Chern Topology and the Kitaev 16-Fold Way"
subtitle: "How the bulk Chern number of a gapped Z2-gauged Majorana fluid determines chiral thermal Hall conductance, vison topological spin, and Abelian vs. non-Abelian anyons"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 223
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "chern-topology"
  - "anyons"
  - "quantum-spin-liquids"
keywords:
  - "Kitaev 16-fold way"
  - "Majorana Chern number"
  - "chiral central charge"
  - "Ising anyons"
  - "thermal Hall conductance"
summary: "Coupling a two-dimensional gapped Majorana fluid of Chern number nu to a dynamical Z2 gauge field yields exactly sixteen distinct topological orders modulo 16, separating Abelian phases at even nu from non-Abelian Ising-type phases at odd nu."
---

When a two-dimensional superconductor or Kitaev spin liquid opens a full time-reversal-breaking bulk gap, its free Majorana quasiparticles are classified by an integer spectral **Chern number** $\nu \in \mathbb{Z}$. Once those Majorana fermions are coupled to a $\mathbb{Z}_2$ gauge field (vortices in a superconductor, or visons in a Kitaev spin liquid), the resulting topological order depends only on $\nu \bmod 16$—Kitaev's celebrated **16-fold way**.

Think of a clock with 16 hours where every tick adds one chiral Majorana edge lane ($c_- = \nu/2$) and rotates the self-statistics of a $\pi$-flux vortex by an eighth of a half-turn ($e^{\mathrm{i}\pi/8}$): every odd hour traps an unpaired Majorana zero mode inside a vortex (non-Abelian Ising anyon), while every even hour pairs up the core modes into Abelian fluxes.

## Bulk invariants, chiral edge charge, and anyon statistics {#sixteenfold-invariants}

For a gapped two-dimensional $\mathbb{Z}_2$-gauged Majorana system with bulk Chern number $\nu \in \mathbb{Z}$, the universal topological data obey (**[Theorem / E1]**):

$$
\begin{aligned}
c_- &= \frac{\nu}{2}, \qquad
  \frac{\kappa_{xy}}{T} = \frac{\pi k_B^2}{6\hbar}\, c_-
  = \nu\,\frac{\pi k_B^2}{12\hbar}, \\
\theta_\varepsilon &= -1, \qquad
  \theta_\sigma = e^{\mathrm{i}\pi\nu / 8}
  \quad (\nu\;\text{odd}), \\
\sigma \times \sigma &= 1 + \varepsilon, \qquad
  d_\sigma = \sqrt{2} \quad (\nu\;\text{odd}).
\end{aligned}
$$

- **Odd $\nu$ (non-Abelian Ising family, $\nu = 1, 3, \dots, 15 \bmod 16$):** Each vison/vortex binds an odd number of Majorana zero modes, leaving one robust unpaired zero mode with quantum dimension $d_\sigma = \sqrt{2}$ and non-Abelian braiding. The chiral Kitaev honeycomb model in a $[111]$ field sits at $\nu = \pm 1$ ($c_- = \pm 1/2$, half-quantized thermal Hall plateau).
- **Even $\nu$ (Abelian families, $\nu = 0, 2, \dots, 14 \bmod 16$):** Vortex core modes pair up and gap out, splitting the vortex sector into two Abelian species ($e, m$ or $a, \bar{a}$) with $d = 1$. At $\nu = 0$ one recovers the $\mathbb{Z}_2$ toric code ($\theta_e = \theta_m = +1$), at $\nu = 2$ the Abelian $\mathbb{Z}_4$ / $U(1)_4$ order, at $\nu = 4$ the semionic Abelian $\mathrm{SO}(4)_1$ order ($\theta_e = \theta_m = \mathrm{i}$), and at $\nu = 8$ the three-fermion $\mathrm{SO}(8)_1$ state ($\theta_e = \theta_m = \theta_\varepsilon = -1$).
- **Discretized computation:** On finite momentum meshes, $\nu$ is computed gauge-invariantly via the Fukui–Hatsugai–Suzuki plaquette Berry curvature (**[Numerical / E2]**).

## Breakdown boundary: interactions, phonons, and disorder {#boundary}

While the quantized bulk topological order is robust against any perturbation that preserves the bulk Majorana and vison gaps, real thermal Hall measurements at finite temperature couple chiral Majorana edge modes to acoustic phonons, which can blur or renormalize the half-integer plateau (**[Boundary / E3]**). Strong non-Kitaev interactions that close either the Majorana gap or the vison gap drive transitions out of the $\nu \bmod 16$ class (**[Numerical / E2]**).

---

**Where this appears across the site:** [Exact Sum Rules & Topological Constraints (`KMF-109`)](../../seminars/non-integrable-kitaev-layer/exact-sum-rules-and-topological-constraints.html) · [Mobile Visons, Bands & Lifetimes (`KMF-108`)](../../seminars/non-integrable-kitaev-layer/vortex-dynamics-mobility-and-scattering.html) · [Chiral Edges, Interferometry & Line Defects (`KSL-SC-103`)](../../seminars/qsl-superconductor/qsl-sc-review-aasen2020-and-defects.html).

**Related concepts:** [Kitaev Honeycomb Spin-1/2 Model](kitaev-honeycomb-model.html) · [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Majorana Zero Modes and CdGM Vortex Cores](majorana-zero-modes-and-cdgm-vortex-cores.html).

**Verified references:**

- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- T. Fukui, Y. Hatsugai, and H. Suzuki, *Chern numbers in discretized Brillouin zone: Efficient method of computing (spin) Hall conductances*, J. Phys. Soc. Jpn. **74**, 1674–1677 (2005), [arXiv:cond-mat/0503172](https://arxiv.org/abs/cond-mat/0503172).
- D. A. Ivanov, *Non-Abelian statistics of half-quantum vortices in $p$-wave superconductors*, Phys. Rev. Lett. **86**, 268–271 (2001), [arXiv:cond-mat/0005069](https://arxiv.org/abs/cond-mat/0005069).
