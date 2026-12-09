---
id: "klein-duality"
title: "Klein Four-Sublattice Duality"
subtitle: "An exact site-dependent spin-rotation duality that maps ferromagnetic and antiferromagnetic Kitaev–Heisenberg couplings across 8-site honeycomb supercells"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 229
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "many-body-rigor"
  - "klein-duality"
  - "kitaev-model"
keywords:
  - "Klein duality"
  - "four-sublattice rotation"
  - "Kitaev-Heisenberg model"
  - "hidden SU(2) point"
  - "stripy and zigzag order"
summary: "Applying site-dependent pi-rotations around the x, y, and z spin axes on a four-sublattice partition of the honeycomb lattice defines an exact unitary involution that maps Kitaev-Heisenberg couplings to dual parameters and reveals hidden SU(2)-symmetric points."
---

The phase diagram of the Kitaev–Heisenberg honeycomb model looks deceptively intricate, hosting Néel, ferromagnetic, stripy, and zigzag ordered phases alongside two Kitaev spin liquids. Remarkably, half of that phase diagram is an exact unitary mirror image of the other half: **Klein four-sublattice duality** rotates spins differently on four sublattices so that a non-trivial anisotropic Kitaev–Heisenberg point maps directly onto a simple isotropic Heisenberg magnet.

Think of four gears painted with different coordinate axes across a $2 \times 2$ honeycomb tile: turning each gear by $180^\circ$ around its assigned axis reverses the signs of two spin components while keeping the third fixed, transforming a complicated stripy antiferromagnet into a plain uniform ferromagnet without changing a single eigenvalue of the Hamiltonian.

## Four-sublattice unitary involution and coupling map {#klein-map}

Partition the honeycomb lattice into four sublattices $\Lambda_0, \Lambda_x, \Lambda_y, \Lambda_z$ (an $8$-site $2 \times 2$ supercell with homomorphism kernel $\ker\varphi = 2\mathcal{L}$). Define the site-dependent unitary operator $U_{\mathrm{K}} = \prod_{j} U_j$, where $U_j = \mathbf{1}$ on $\Lambda_0$ and $U_j = \exp(-\mathrm{i}\pi S_j^a)$ on $\Lambda_a$ ($a \in \{x, y, z\}$). Conjugating the Kitaev–Heisenberg Hamiltonian $H(J, K) = \sum_{\langle ij\rangle_\gamma}(J\,\mathbf{S}_i\cdot\mathbf{S}_j + K\,S_i^\gamma S_j^\gamma)$ gives the exact duality (**[Theorem / E1]**):

$$
\begin{aligned}
U_{\mathrm{K}} H(J, K) U_{\mathrm{K}}^\dagger &= H(\tilde{J}, \tilde{K}), \\
\tilde{J} &= -J, \qquad \tilde{K} = K + 2J,
  \qquad U_{\mathrm{K}}^2 = \mathbf{1}\;\text{(on spin operators)}.
\end{aligned}
$$

- **Hidden $\mathrm{SU}(2)$ points:** Setting $\tilde{K} = 0$ reveals the exact hidden $\mathrm{SU}(2)$-symmetric line **$K = -2J$**, where the anisotropic Kitaev–Heisenberg model is unitarily equivalent to a pure isotropic Heisenberg magnet ($\tilde{J} = -J, \tilde{K} = 0$). In particular, $(J > 0, K = -2J)$ maps to a pure ferromagnet, giving the exact stripy ground state; $(J < 0, K = -2J)$ maps to the Néel antiferromagnet, giving the exact zigzag regime (**[Theorem / E1]**).
- **Boundary-condition requirement:** Because the four-sublattice pattern repeats every $2 \times 2$ unit cells ($8$ sites), exact Klein duality on a finite torus requires both torus dimensions to be even multiples of the primitive lattice vectors ($\ker\varphi = 2\mathcal{L}$) (**[Theorem / E1]**).

## Breakdown boundary: $\Gamma$ exchange and uniform fields {#boundary}

While Klein duality is exact for arbitrary $(J, K)$, adding symmetric off-diagonal $\Gamma$ exchange or a uniform Zeeman field $\mathbf{h} \cdot \sum_i \mathbf{S}_i$ breaks the self-duality: $U_{\mathrm{K}}$ maps a uniform field into a staggered four-sublattice field and transforms $\Gamma$ into bond-dependent sign-alternating couplings (**[Boundary / E3]**). Thus, in extended $J$–$K$–$\Gamma$–$\Gamma'$ models, Klein duality serves as a rigorous calibration anchor on the $\Gamma = \Gamma' = 0$ slice rather than a global symmetry (**[Numerical / E2]**).

---

**Where this appears across the site:** [Finite-Lattice Rigor & Physical Predictions (`FND-203`)](../../seminars/algebraic-foundations/finite-lattice-rigor-and-benchmarks.html) · [Static Bounds & Two-Scale Thermodynamics (`KSL-102`)](../../seminars/pure-kitaev-layer/pure-kitaev-static-numerical-benchmarks.html) · [Bulk Phases, Projection & Stability (`KMF-106`)](../../seminars/non-integrable-kitaev-layer/bulk-phases-projection-and-rpa.html).

**Related concepts:** [Kitaev Honeycomb Spin-1/2 Model](kitaev-honeycomb-model.html) · [Hubbard–Kanamori Charge Multiplets](hubbard-kanamori-multiplets.html) · [Projective Symmetry Groups (PSG)](projective-symmetry-groups.html).

**Verified references:**

- I. Kimchi and A. Vishwanath, *Kitaev–Heisenberg models for iridates on the triangular, hyperhoneycomb, kagome, fcc, and pyrochlore lattices*, Phys. Rev. B **89**, 014414 (2014), [arXiv:1303.3290](https://arxiv.org/abs/1303.3290).
- J. G. Rau, E. K.-H. Lee, and H.-Y. Kee, *Generic spin model for the honeycomb iridates beyond the Kitaev limit*, Phys. Rev. Lett. **112**, 077204 (2014), [arXiv:1310.7940](https://arxiv.org/abs/1310.7940).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
