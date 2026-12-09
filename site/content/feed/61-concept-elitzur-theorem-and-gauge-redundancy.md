---
id: "elitzur-theorem-and-gauge-redundancy"
title: "Elitzur's Theorem and Local Gauge Redundancy"
subtitle: "Why a local gauge symmetry can never break spontaneously—and why non-zero mean-field gauge condensates signal variational projection artifacts rather than physical order"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 232
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "gauge-redundancy"
  - "gutzwiller"
  - "projection"
  - "scmft"
keywords:
  - "Elitzur theorem"
  - "local gauge symmetry"
  - "gauge redundancy"
  - "spontaneous symmetry breaking"
  - "parton mean-field"
summary: "Elitzur's theorem proves that local gauge symmetries cannot break spontaneously at any temperature; in Majorana and parton theories, non-vanishing gauge-dependent expectation values exist only in unprojected mean-field approximations."
---

In a global ferromagnet, an infinitesimal uniform field $h \to 0^+$ aligns all $N$ spins at once because flipping any finite region costs energy proportional to its perimeter, which diverges with region size. In a lattice gauge theory—including the $\mathbb{Z}_2$ or $\mathrm{SU}(2)$ local gauge structure of parton spin liquids—a local gauge transformation acts on a **single site** at strictly **zero energy cost**. **Elitzur's theorem (1975)** proves that this zero-cost local fluctuation destroys any spontaneous expectation value of a gauge-non-invariant local operator.

Think of trying to pin down the compass angle of a weathervane bolted to a freely spinning turret on every rooftop: even if you nudge all the weathervanes together, each rooftop turret can rotate independently for free, averaging every local gauge-dependent arrow strictly back to zero.

## Exact statement and contrast with global symmetry breaking {#elitzur-statement}

Let $G_{\mathrm{loc}} = \prod_j G_j$ be a compact local gauge group commuting with $H$, and let $\hat{\mathcal{O}}_j$ (such as a local gauge-variant spinor or gauge-charge vector $\hat{\mathbf{g}}_j$) be any local operator transforming non-trivially under $G_j$ (so $\int \mathrm{d}g_j\, U(g_j) \hat{\mathcal{O}}_j U(g_j)^\dagger = 0$). Adding a uniform symmetry-breaking probe $h \sum_i \hat{\mathcal{O}}_i$ and taking the thermodynamic limit $N \to \infty$ before $h \to 0$ still yields (**[Theorem / E1]**):

$$
\begin{aligned}
\lim_{h \to 0^+} \lim_{N \to \infty}
  \langle \hat{\mathcal{O}}_j \rangle_{h, N}
  &\equiv 0, \\
\langle \hat{\mathbf{g}}_j \rangle_{\mathrm{phys}} &= 0,
  \qquad D_j |\Psi_{\mathrm{phys}}\rangle = +|\Psi_{\mathrm{phys}}\rangle.
\end{aligned}
$$

- **Why mean-field theory seems to violate Elitzur's theorem:** In parton `sc-MFT`, fixing a gauge (e.g., $\langle \hat{u}_{ij} \rangle \neq 0$ or a nonzero hybridization $\langle c_j^\dagger f_j \rangle \neq 0$) explicitly breaks local gauge invariance in the quadratic trial Hamiltonian. That nonzero expectation value is a **variational parameter**, not a physical order parameter; only gauge-invariant observables—such as plaquette fluxes $W_p$, spin–spin correlations, and Wilson/Fredenhagen–Marcu ratios—survive Gutzwiller projection $P_G$ (**[Theorem / E1]**).
- **Consequence for QSL–SC bilayers:** A gauge-non-invariant interlayer hybridization cannot serve as a physical order parameter by itself; physical signatures must be diagnosed via gauge-invariant composite operators or Higgs confinement string tension (**[Theorem / E1]** / **[Numerical / E2]**).

## Breakdown boundary: infinite-range interactions and gauge fixing {#boundary}

Elitzur's theorem relies on finite-range interactions and a compact local gauge group (**[Boundary / E3]**). In mean-field limits with infinite-range all-to-all couplings, or after explicitly fixing a non-local gauge (such as Coulomb gauge), gauge-fixed correlators can exhibit algebraic or long-range behavior; however, physical phases are always distinguished by gauge-invariant topological order, Higgs–confinement continuity (Fradkin–Shenker 1979), or global symmetry breaking (**[Theorem / E1]**).

---

**Where this appears across the site:** [Gutzwiller Projection & Effective Actions (`FND-202`)](../../seminars/algebraic-foundations/gutzwiller-projection-and-2pi-actions.html) · [Bilayer Bulk Phases & Projection (`KSL-SC-201`)](../../seminars/qsl-superconductor/qsl-sc-bilayer-bulk-phases.html) · [Bulk Phases, Projection & Stability (`KMF-106`)](../../seminars/non-integrable-kitaev-layer/bulk-phases-projection-and-rpa.html).

**Related concepts:** [Gutzwiller Projection and Local Gauge Redundancy](gutzwiller-projection-and-gauge-redundancy.html) · [Anyon Condensation and Higgs Confinement](anyon-condensation-and-higgs-confinement.html) · [Projective Symmetry Groups (PSG)](projective-symmetry-groups.html).

**Verified references:**

- S. Elitzur, *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978–3982 (1975), [DOI: 10.1103/PhysRevD.12.3978](https://doi.org/10.1103/PhysRevD.12.3978).
- E. Fradkin and S. H. Shenker, *Phase diagrams of lattice gauge theories with Higgs fields*, Phys. Rev. D **19**, 3682–3697 (1979), [DOI: 10.1103/PhysRevD.19.3682](https://doi.org/10.1103/PhysRevD.19.3682).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
