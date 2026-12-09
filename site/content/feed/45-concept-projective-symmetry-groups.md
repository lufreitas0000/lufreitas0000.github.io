---
id: "projective-symmetry-groups"
title: "Projective Symmetry Groups (PSG)"
subtitle: "How fractionalized partons realize lattice translations, rotations, and time reversal modulo local gauge transformations to classify symmetric spin liquids"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 216
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "projective-symmetry-groups"
  - "representation-theory"
  - "category-theory"
  - "quantum-spin-liquids"
keywords:
  - "Projective Symmetry Group"
  - "PSG"
  - "invariant gauge group"
  - "symmetry fractionalization"
  - "group cohomology"
summary: "A Projective Symmetry Group is a group extension of the microscopic symmetry group by the invariant gauge group of a mean-field ansatz, classifying distinct symmetric quantum spin liquids with identical unbroken symmetries."
---

Two symmetric quantum spin liquids can preserve the exact same crystal space group and time-reversal symmetry—zero magnetic order, zero dimerization—and yet belong to distinct quantum phases separated by a phase transition. Because physical spin operators are gauge-invariant bilinears of partons, a lattice symmetry $g \in G_{\mathrm{sym}}$ need only leave a parton mean-field Hamiltonian invariant *up to a compensating local gauge transformation* $W_g$. The set of all combined operations $(W_g, g)$ that leave the mean-field ansatz invariant is Wen's **Projective Symmetry Group (PSG)**.

Think of watching a spinning kaleidoscope through tinted glasses that flip colors at each mirror reflection: a physical observer sees the same pattern after two reflections, while an individual parton remembers whether it came back with a plus sign or a minus sign—a measurable phase fingerprint called **symmetry fractionalization**.

## Group extension and the Invariant Gauge Group (IGG) {#psg-extension}

For a parton mean-field ansatz $u_{ij}$ with microscopic symmetry group $G_{\mathrm{sym}}$ and **Invariant Gauge Group** $\mathcal{G}_{\mathrm{IGG}}$ (the subgroup of pure gauge transformations leaving $u_{ij}$ strictly unchanged, e.g., $\mathbb{Z}_2$, $\mathrm{U}(1)$, or $\mathrm{SU}(2)$), the PSG sits in a short exact sequence (**[Theorem / E1]**):

$$
\begin{aligned}
1 \longrightarrow \mathcal{G}_{\mathrm{IGG}}
  &\longrightarrow \mathrm{PSG}
  \longrightarrow G_{\mathrm{sym}}
  \longrightarrow 1, \\
(W_{g_1} g_1)(W_{g_2} g_2)
  &= \omega(g_1, g_2)\, W_{g_1 g_2}\, g_1 g_2,
  \qquad \omega(g_1, g_2) \in \mathcal{G}_{\mathrm{IGG}}.
\end{aligned}
$$

- **Algebraic PSG & cohomology:** When $G_{\mathrm{sym}}$ acts trivially on $\mathcal{G}_{\mathrm{IGG}} = \mathbb{Z}_2$ (automatic since $\operatorname{Aut}(\mathbb{Z}_2) = \{1\}$), gauge-inequivalent projective representations are classified by the second group cohomology $H^2(G_{\mathrm{sym}}, \mathbb{Z}_2)$. A classic physical signature is **translation fractionalization**: $T_1 T_2 T_1^{-1} T_2^{-1} = -1$ on partons signifies a $\pi$-flux per unit cell, doubling the magnetic Brillouin zone even when physical spins remain translation-invariant.
- **Kitaev honeycomb example:** In the isotropic spin-$1/2$ Kitaev spin liquid (with Kitaev's $(b^a, c) \equiv (\gamma^a, \gamma^0)$ Majoranas), the zero-flux ansatz has $\mathcal{G}_{\mathrm{IGG}} = \mathbb{Z}_2$ and trivial translation algebra ($T_1 T_2 = +T_2 T_1$), whereas $C_6$ rotations and time reversal act projectively on $(b^x, b^y, b^z, c)$ to enforce Dirac cones at $\mathbf{K}, \mathbf{K}'$ (**[Theorem / E1]**).
- **Mean-field ansatz selection:** Fixing a PSG restricts which Majorana hopping and pairing channels $u_{ij}$ are symmetry-allowed inside self-consistent mean-field theory (`sc-MFT`), sharply pruning the variational manifold (**[Theorem / E1]**).

## Breakdown boundary: beyond mean-field PSG classification {#boundary}

The PSG classifies *parton mean-field ansätze* rather than guaranteeing that a given microscopic spin Hamiltonian realizes the corresponding deconfined phase as its true ground state (**[Boundary / E3]**). Strong gauge fluctuations beyond mean-field theory can destabilize a candidate PSG via vison condensation, chiral symmetry breaking, or anomaly inflow (where a mean-field PSG cannot be realized in a strictly two-dimensional local lattice model without a three-dimensional bulk). Establishing which PSG wins for a concrete Hamiltonian requires projected variational energetics or exact finite-cluster numerics (**[Numerical / E2]**).

---

**Where this appears across the site:** [Algebraic, Projective & Field Foundations (`FND-201`)](../../seminars/algebraic-foundations/algebraic-projective-and-field-foundations.html) · [Majorana Representations & $\mathrm{SO}(4)$ Gauge Structure (`KMF-101`)](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html) · [Bulk Phases, Projection & RPA (`KMF-106`)](../../seminars/non-integrable-kitaev-layer/bulk-phases-projection-and-rpa.html).

**Related concepts:** [Gutzwiller Projection and Local Gauge Redundancy](gutzwiller-projection-and-gauge-redundancy.html) · [Majorana Fermions and Clifford Algebras](majorana-fermions-and-clifford-algebras.html) · [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [SU(2) Spin-S Irreps and Adjoint SO(3) Operators](su2-so3-representations.html).

**Verified references:**

- X.-G. Wen, *Quantum orders and symmetric spin liquids*, Phys. Rev. B **65**, 165113 (2002), [arXiv:cond-mat/0107071](https://arxiv.org/abs/cond-mat/0107071).
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Y.-Z. You, I. Kimchi, and A. Vishwanath, *Doping a spin-orbit Mott insulator: Topological superconductivity from the Kitaev–Heisenberg model and possible application to $(\mathrm{Na}_2/\mathrm{Li}_2)\mathrm{IrO}_3$*, Phys. Rev. B **86**, 085145 (2012), [arXiv:1109.4155](https://arxiv.org/abs/1109.4155).
