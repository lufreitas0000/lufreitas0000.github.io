---
id: "z2-vison-flux-and-wilson-loops"
title: "Z2 Vison Flux and Wilson Loops"
subtitle: "Gauge-invariant plaquette fluxes that organize the Kitaev honeycomb spectrum, select the zero-flux ground state, and bind non-Abelian Majorana zero modes"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 215
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "vison"
  - "vortices"
  - "kitaev-model"
  - "quantum-spin-liquids"
keywords:
  - "Z2 vison"
  - "plaquette flux"
  - "Wilson loop"
  - "Lieb theorem"
  - "Kitaev honeycomb model"
summary: "Closed products of bond gauge variables around honeycomb plaquettes define gauge-invariant Z2 magnetic fluxes called visons; in the pure Kitaev limit they are exact conserved integrals of motion whose ground state is flux-free by Lieb's theorem."
---

In a $\mathbb{Z}_2$ quantum spin liquid, individual link variables $\hat{u}_{ij} = \mathrm{i} b_i^{\alpha_{ij}} b_j^{\alpha_{ij}}$ change sign under a local gauge transformation $D_i$, so they are not physical observables on their own. Multiplying six link operators around a closed hexagonal plaquette $p$, however, cancels every vertex sign twice and yields a strictly gauge-invariant observable $W_p = \pm 1$: a **$\mathbb{Z}_2$ Wilson loop**. A plaquette carrying $W_p = -1$ hosts a localized $\pi$-flux excitation known as a **vison**.

Think of a lattice of tiny magnetic Aharonov–Bohm solenoids threaded through the centers of the hexagons. An itinerant Majorana fermion walking around an empty hexagon ($W_p = +1$) returns with no extra sign, whereas walking around a vison hexagon ($W_p = -1$) multiplies its wavefunction by $-1$—mutual semionic/$\pi$-flux statistics between matter fermions and gauge vortices.

## Plaquette Wilson loops and Lieb's flux theorem {#wilson-loops}

For a hexagonal plaquette $p = (1, 2, 3, 4, 5, 6)$ on the bipartite honeycomb lattice (using Kitaev's $(b^a, c) \equiv (\gamma^a, \gamma^0)$ Majoranas), the physical spin-space plaquette operator $W_p$ equals the product of **bipartite-oriented** ($i \in A \to j \in B$) $\mathbb{Z}_2$ link variables around $\partial p$ on the projected subspace $D_j = +1$ (**[Theorem / E1]**; cyclic orientation around $\partial p$ flips three $B \to A$ bonds and yields $-W_p$):

$$
\begin{aligned}
W_p &= \sigma_1^x \sigma_2^y \sigma_3^z \sigma_4^x \sigma_5^y \sigma_6^z
  = \prod_{\langle i,j \rangle \in \partial p,\; i \in A,\, j \in B} \hat{u}_{ij}, \\
W_p^\dagger &= W_p, \qquad W_p^2 = \mathbf{1},
  \qquad [W_p, W_{p'}] = [H_0, W_p] = 0.
\end{aligned}
$$

- **Exact sector decomposition:** Because every $W_p$ commutes with the pure Kitaev Hamiltonian $H_0 = -\sum_{\langle ij\rangle_\alpha} K_\alpha \sigma_i^\alpha \sigma_j^\alpha$ and with every other $W_{p'}$, the Hilbert space splits into $2^{N_p - 1}$ independent flux sectors (subject to $\prod_p W_p = \mathbf{1}$ on a torus).
- **Lieb's theorem (1994):** For reflection-symmetric bipartite honeycomb couplings, the ground state lies in the **flux-free sector** $W_p = +1$ for every plaquette (**[Theorem / E1]**). Creating an adjacent pair of visons costs a finite two-vison gap $\Delta_{2v} \approx 0.2633\,|K|$ at the isotropic point (with single-vison cost $\Delta_v \approx 0.1536\,|K|$; exact thermodynamic Green's-function phase-shift calculation in Panigrahi–Coleman–Tsvelik 2023 and finite-lattice benchmarks **[Numerical / E2]**).
- **Non-Abelian zero modes:** When a weak time-reversal-breaking term opens a bulk Majorana Chern gap ($\nu = \pm 1$), each isolated $W_p = -1$ vison traps an exponentially localized unpaired Majorana zero mode, promoting the vison to an Ising anyon $\sigma$ (**[Theorem / E1]**).

## Breakdown boundary: mobile visons beyond pure Kitaev {#boundary}

As soon as non-Kitaev perturbations—such as a Zeeman field $\mathbf{h}\cdot\boldsymbol{\sigma}_i$, Heisenberg exchange $J$, or symmetric off-diagonal $\Gamma$ exchange—are turned on, $[H, W_p] \neq 0$ and visons cease to be static (**[Boundary / E3]**). Perturbatively, $\mathbf{h}$ and $\Gamma$ endow visons with kinetic hopping and pair-creation amplitudes; if the vison gap closes, visons proliferate and condense, driving a Higgs/confinement transition out of the deconfined $\mathbb{Z}_2$ spin liquid into a conventional magnetically ordered or polarized phase (**[Numerical / E2]**).

---

**Where this appears across the site:** [Pure Kitaev Static Benchmarks (`KSL-102`)](../../seminars/pure-kitaev-layer/pure-kitaev-static-numerical-benchmarks.html) · [Vortex Properties, LDOS & Interactions (`KMF-107`)](../../seminars/non-integrable-kitaev-layer/vortex-properties-ldos-and-interactions.html) · [Vortex Dynamics, Mobility & Scattering (`KMF-108`)](../../seminars/non-integrable-kitaev-layer/vortex-dynamics-mobility-and-scattering.html) · [Exact Sum Rules & Topological Constraints (`KMF-109`)](../../seminars/non-integrable-kitaev-layer/exact-sum-rules-and-topological-constraints.html).

**Related concepts:** [Majorana Fermions and Clifford Algebras](majorana-fermions-and-clifford-algebras.html) · [Gutzwiller Projection and Local Gauge Redundancy](gutzwiller-projection-and-gauge-redundancy.html) · [Majorana Zero Modes and CdGM Vortex Cores](majorana-zero-modes-and-cdgm-vortex-cores.html) · [Projective Symmetry Groups (PSG)](projective-symmetry-groups.html).

**Verified references:**

- E. H. Lieb, *Flux phase of the half-filled band*, Phys. Rev. Lett. **73**, 2158–2161 (1994), [arXiv:cond-mat/9410025](https://arxiv.org/abs/cond-mat/9410025).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- A. Panigrahi, P. Coleman, and A. Tsvelik, *Analytic calculation of the vison gap in the Kitaev spin liquid*, Phys. Rev. B **108**, 045151 (2023), [arXiv:2303.00093](https://arxiv.org/abs/2303.00093).
