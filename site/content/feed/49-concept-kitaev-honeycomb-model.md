---
id: "kitaev-honeycomb-model"
title: "Kitaev Honeycomb Spin-1/2 Model"
subtitle: "An exactly solvable bond-directional honeycomb spin model whose static Z2 plaquette fluxes fractionalize spins into itinerant Majorana fermions and localized visons"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 220
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "pure-kitaev"
  - "kitaev-model"
  - "quantum-spin-liquids"
keywords:
  - "Kitaev honeycomb model"
  - "exact fractionalization"
  - "bond-directional exchange"
  - "Majorana Dirac cones"
  - "phase diagram"
summary: "The Kitaev honeycomb model pairs spin-1/2 moments through bond-dependent Ising exchanges along three lattice directions; rewriting each spin in four Majorana operators yields static Z2 plaquette fluxes and free itinerant Majorana bands."
---

Ordinary magnetic frustration comes from competing triangles of isotropic Heisenberg bonds. Alexei Kitaev introduced a radically different source of frustration on the bipartite, triangle-free honeycomb lattice: **exchange frustration**, where each site tries simultaneously to satisfy three mutually non-commuting Ising axes ($\sigma^x\sigma^x$, $\sigma^y\sigma^y$, $\sigma^z\sigma^z$) along its three outgoing bonds. Remarkably, this strongly interacting quantum spin model is **exactly solvable** in two dimensions.

Think of a traffic intersection where north–south cars want every compass needle pointing along $x$, east–west cars want it along $y$, and diagonal cars want it along $z$: no classical spin configuration can please all three bonds at once, so the spins melt into a quantum fluid of itinerant Majorana matter moving through a static checkerboard of $\mathbb{Z}_2$ magnetic fluxes.

## Exact Majorana solution and phase diagram {#exact-solution}

Using Kitaev's four-Majorana representation $\sigma_j^\alpha = \mathrm{i} b_j^\alpha c_j$ ($(b^a, c) \equiv (\gamma^a, \gamma^0)$) with local parity constraint $D_j = b_j^x b_j^y b_j^z c_j = +1$, the honeycomb Hamiltonian reduces in every fixed $\mathbb{Z}_2$ link sector $u_{ij} = \mathrm{i} b_i^{\alpha_{ij}} b_j^{\alpha_{ij}} = \pm 1$ ($i \in A \to j \in B$) to a quadratic Hamiltonian of itinerant $c$-Majoranas (**[Theorem / E1]**):

$$
\begin{aligned}
H_0 &= -\sum_{\langle i,j \rangle_\alpha} K_\alpha \sigma_i^\alpha \sigma_j^\alpha
  = \mathrm{i} \sum_{\langle i,j \rangle_\alpha,\, i \in A,\, j \in B}
    K_\alpha \hat{u}_{ij} c_i c_j, \\
f(\mathbf{k}) &= K_x e^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_1}
  + K_y e^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_2} + K_z,
  \qquad E(\mathbf{k}) = 2|f(\mathbf{k})|.
\end{aligned}
$$

- **Gapless $B$ phase:** Whenever the triangle inequalities $|K_x| \le |K_y| + |K_z|$ (and cyclic permutations) hold, the flux-free ($W_p = +1$) Majorana spectrum has two gapless Dirac cones inside the Brillouin zone. Adding a weak time-reversal-breaking three-spin term $\kappa \sigma_i^x \sigma_j^y \sigma_k^z$ gaps the Dirac cones into a chiral topological phase with Chern number $\nu = \pm 1$ and Ising anyon visons (**[Theorem / E1]**).
- **Gapped $A_x, A_y, A_z$ phases:** When one bond coupling dominates (e.g., $|K_z| > |K_x| + |K_y|$), the itinerant Majorana band is gapped ($\nu = 0$) and the low-energy effective theory maps to the Abelian $\mathbb{Z}_2$ toric code with $e$, $m$, and $\varepsilon$ anyons (**[Theorem / E1]**).
- **Ultra-short-range spin correlations:** Because a single spin flip $\sigma_i^\alpha$ flips the two plaquettes sharing bond $\langle ij\rangle_\alpha$, static spin–spin correlations $\langle \sigma_i^\alpha \sigma_j^\beta \rangle$ vanish identically beyond nearest neighbors (**[Theorem / E1]**).

## Breakdown boundary: real Kitaev materials {#boundary}

In real $d^5$ honeycomb magnets such as $\alpha\text{-}\mathrm{RuCl}_3$ and $\mathrm{Na}_2\mathrm{IrO}_3$, additional Heisenberg ($J$), symmetric off-diagonal ($\Gamma, \Gamma'$), and further-neighbor exchanges break the exact $[H, W_p] = 0$ conservation law (**[Boundary / E3]**). Most real materials develop zigzag antiferromagnetic order at low temperature, though the proximate Kitaev spin liquid still governs high-energy continua and field-induced regimes studied via exact diagonalization, DMRG, and `sc-MFT` (**[Numerical / E2]**).

---

**Where this appears across the site:** [Lattice Walks, Orthocenters & Spectra (`KSL-101`)](../../seminars/pure-kitaev-layer/pure-kitaev-kinematics-walks-and-dos.html) · [Static Bounds & Two-Scale Thermodynamics (`KSL-102`)](../../seminars/pure-kitaev-layer/pure-kitaev-static-numerical-benchmarks.html) · [Spin-1/2 Superexchange from Orbitals (`MIC-101`)](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html) · [Spin-1/2 Fractionalization & Gauge Symmetry (`KMF-101`)](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html).

**Related concepts:** [Majorana Fermions and Clifford Algebras](majorana-fermions-and-clifford-algebras.html) · [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Majorana Chern Topology and the Kitaev 16-Fold Way](chern-topology-sixteenfold-way.html) · [Two-Scale Thermal Fractionalization](thermal-fractionalization.html).

**Verified references:**

- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- G. Baskaran, S. Mandal, and R. Shankar, *Exact Results for Spin Dynamics and Fractionalization in the Kitaev Model*, Phys. Rev. Lett. **98**, 247201 (2007), [arXiv:cond-mat/0611547](https://arxiv.org/abs/cond-mat/0611547).
- G. Jackeli and G. Khaliullin, *Mott insulators in the strong spin-orbit coupling limit: From Heisenberg to a quantum compass and Kitaev models*, Phys. Rev. Lett. **102**, 017205 (2009), [arXiv:0809.4658](https://arxiv.org/abs/0809.4658).
