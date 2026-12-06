---
id: "open-followups-kitaev-defects-and-vortices"
title: "Open follow-up questions on line defects, operator realizability, and vortex dynamics"
subtitle: "Unpublished questions and exploratory calculations extending published work in Kitaev spin liquids"
date: "2026-11-13"
revised_at: "2026-12-06"
order: 10
visible: false
kind: "note"
domain: "qsl"
evidence_status: "exploratory-draft"
tags:
  - "kitaev-model"
  - "line-defects"
  - "bcft"
  - "vortices"
  - "operator-realizability"
keywords:
  - "operator realizability"
  - "low-energy projection"
  - "Kitaev line defects"
  - "boundary conformal field theory"
  - "dynamical vortex control"
summary: "Three open questions connecting Kitaev spin-liquid theory to real experiments: why symmetry-allowed continuum mass terms fail to arise from local lattice spins along line defects, whether finite crystal faults preserve or gap out Majorana channels seen in spectroscopy, and whether electrically lowering a static vortex energy barrier actually permits clean dynamical preparation without unwanted excitations."
---

These three unpublished questions extend my published work on Kitaev quantum spin liquids—a class of frustrated two-dimensional magnets whose spin excitations fractionalize into mobile Majorana fermions and static $\mathbb{Z}_2$ gauge fluxes (visons). Each question targets a gap between clean idealized models and real candidate materials such as $\alpha\text{-RuCl}_3$.

## 1. Operator realizability versus formal power counting {#operator-realizability}

When passing from a microscopic lattice spin model to a continuum effective field theory, we project onto a low-energy subspace using a projector $P_{\text{low}}$. Because projection is not an algebra homomorphism—it does not preserve operator products—an interaction allowed by symmetry and renormalization-group power counting in the continuum theory is not automatically realizable by strictly local spin perturbations on the lattice:

$$
(P_{\text{low}} O P_{\text{low}})(P_{\text{low}} Q P_{\text{low}}) = P_{\text{low}} O P_{\text{low}} Q P_{\text{low}} \neq P_{\text{low}} O Q P_{\text{low}}.
$$

**Why this matters—the line-defect example (Freitas & Pereira, *Phys. Rev. B* 2022):** Consider a one-dimensional seam of weakened bonds cutting across a gapped non-Abelian Kitaev spin liquid in a magnetic field. The upper half-plane carries a right-moving chiral Majorana edge mode $\gamma_R(x)$ along the cut, and the lower half-plane carries a left-moving mode $\gamma_L(x)$. In naive continuum power counting, the bilinear mass term $i m\,\gamma_R(x)\gamma_L(x)$ has scaling dimension $\Delta = 1$ (strongly relevant) and should gap out the defect immediately at any tiny coupling across the seam.

Yet microscopic projection tells a different story. Because $\gamma_R(x)^2$ is a constant rather than a nontrivial local operator, the lowest-dimension spin-carrying operator supported on a single edge requires a spatial derivative, $S_R^z(x) \sim i s\,\gamma_R(x)\partial_x\gamma_R(x)$ ($\Delta = 2$, which also yields the predicted $1/T_1 \propto T^3$ nuclear spin-lattice relaxation rate). Coupling the two edges by a strictly local spin–spin interaction $K_d S_R^z(x) S_L^z(x)$ across the seam therefore projects onto the four-Majorana operator

$$
\mathcal{O}_g(x) = \big[i\gamma_R(x)\partial_x\gamma_R(x)\big]\,\big[i\gamma_L(x)\partial_x\gamma_L(x)\big],
\qquad
\Delta_g = 4,
\quad
y_g = 2 - \Delta_g = -2.
$$

Because $y_g = -2 < 0$, $\mathcal{O}_g(x)$ is irrelevant at weak coupling: the counterpropagating Majorana modes stay gapless up to a finite critical defect coupling instead of opening a gap immediately. Conversely, the absence of a gap within a restricted mean-field ansatz does not by itself prove nonperturbative protection. The broader open question is structural: *given a candidate effective field theory in a prescribed topological sector, which continuum perturbations actually arise from strictly local microscopic spin operators?*

## 2. Finite-length line defects, endpoint boundary conditions, and scattering {#finite-line-defects}

**Why care about finite seams?** Real Kitaev candidate crystals such as $\alpha\text{-RuCl}_3$ never host infinitely long, isolated line defects; structural stacking faults and bond-altered seams have finite length $L$ or meet at $120^\circ$ junctions. Whether gapless defect Majorana modes survive as experimentally observable low-energy channels—showing up in thermal conductivity, nuclear magnetic resonance ($1/T_1$), or scanning tunneling spectroscopy—or instead hybridize and gap out through their endpoints depends directly on finite-length physics.

When the infinite-seam Majorana theory is truncated to a finite segment of $N_d$ altered bonds, three linked questions arise: (i) which microscopic endpoint perturbations realize consistent boundary conformal field theory (BCFT) conditions, (ii) how the scattering $T$-matrix governs bulk Majorana and vison scattering off the finite segment, and (iii) what happens when a finite spatial density $\rho_{\text{def}}$ of such seams hybridizes across the bulk?

## 3. Dynamical vortex preparation versus matter and flux leakage {#vortex-dynamics}

**Why care about static energetics versus dynamics?** Earlier static Majorana mean-field calculations (Freitas *et al.*, *npj Quantum Materials* 2024) showed that in extended Kitaev magnets, a $\mathbb{Z}_2$ vortex binds an electric quadrupole moment, so a biased scanning probe tip can locally lower the vortex energy—pointing toward purely electrical trapping or nucleation of Ising anyons without local magnetic coils.

However, lowering a static energy barrier does not guarantee clean real-time creation or braiding. Turning on a time-dependent local tip bias $V_0(t)$ in the presence of potential-induced Dzyaloshinskii–Moriya couplings can drive non-adiabatic transitions across competing flux sectors. Quantifying the dynamical trade-off between selective single-vortex nucleation and unwanted leakage into itinerant matter fermions or stray vison pairs remains an open time-dependent many-body problem.

---

**Related concept notes & published sources:** [Low-Energy Projection and Operator Realizability](low-energy-projection-and-operator-realizability.html) · Freitas & Pereira, *Phys. Rev. B* **105**, L041104 (2022), [DOI: 10.1103/PhysRevB.105.L041104](https://doi.org/10.1103/PhysRevB.105.L041104) · Freitas *et al.*, *npj Quantum Materials* **9**, 33 (2024), [DOI: 10.1038/s41535-024-00643-5](https://doi.org/10.1038/s41535-024-00643-5).
