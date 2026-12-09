---
id: "spin-three-halves-clifford-and-dynkin"
title: "Spin-3/2 Cl(5,0) Quadrupoles and the Integrability Box"
subtitle: "Why S = 3/2 is the unique higher-spin multiplet admitting a minimal six-Majorana Clifford embedding—and how its 15 multipoles partition into the 3 + 9 + 3 Master Box"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 234
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "spin-3-2-kitaev"
  - "clifford-algebras"
  - "multipolar"
  - "quartet"
keywords:
  - "Cl(5,0) Clifford algebra"
  - "Dynkin embedding"
  - "Master Box 3+9+3"
  - "spin-3/2 Kitaev model"
  - "SO(5) quadrupoles"
summary: "For spin-3/2, the five electric quadrupoles generate Cl(5,0) and their ten commutators form so(5); lifting to six Majoranas splits all fifteen local multipoles into a 3 + 9 + 3 Master Box that completely classifies which spin-3/2 honeycomb models are exactly solvable."
---

Why is $S = 3/2$ special among all higher spins $S > 1/2$? Because $\dim V_{3/2} = 4 = 2^2$ is a power of two whose traceless operator space $\mathrm{i}\mathfrak{su}(4)$ ($15$-dimensional) splits cleanly into **five** mutually anticommuting electric quadrupoles generating $\mathrm{Cl}_{5,0}(\mathbb{R})$ plus **ten** commutators generating $\mathfrak{so}(5) \supset \mathfrak{su}(2)$. Lifting $\mathrm{Cl}_{5,0}$ to six Majoranas $(\eta^x, \eta^y, \eta^z, \theta^x, \theta^y, \theta^z)$ organizes all $15$ multipoles into the **$3 + 9 + 3$ Master Box** governing exact integrability.

Think of a $6$-wire switchboard divided into three **bond wires** $(\eta^x, \eta^y, \eta^z)$ and three **itinerant wires** $(\theta^x, \theta^y, \theta^z)$: every one of the $15$ local multipoles is a single pair of wires, and a bond Hamiltonian stays free-fermion solvable if and only if each bond uses matching $\eta^a$ wires to lock a static $\mathbb{Z}_2$ link variable $\hat{u}_{ij}^a = -\mathrm{i}\eta_i^a\eta_j^a$ ($i \in A \to j \in B$, opposite in sign convention to spin-$1/2$ $\hat{u}_{ij}^a = +\mathrm{i}\gamma_i^a\gamma_j^a$).

## Dynkin uniqueness and the $3 + 9 + 3$ Master Box {#master-box}

For an irreducible integer-rank vector block $V_j \subset \mathbb{R}^{2j+2}$ ($j \ge 1$, $M = 2j + 2$ Majoranas), matching the chiral spinor dimension $2^j$ to the highest-spin multiplet $2S_{\max} + 1 = \frac{j(j+1)}{2} + 1$ (so $S = \frac{j(j+1)}{4}$) via Dynkin's classification of $\mathfrak{su}(2) \hookrightarrow \mathfrak{so}(M)$ embeddings yields (**[Theorem / E1]**):

$$
\begin{aligned}
2^{j+1} &= j^2 + j + 2 \iff j \in \{1, 2\}
  \qquad \Bigl(S = \frac{j(j+1)}{4} \in \{1/2, 3/2\}\Bigr), \\
\binom{6}{2} &= \underbrace{3}_{\mathrm{i}\eta^a\eta^b}
  + \underbrace{9}_{\mathrm{i}\eta^a\theta^b}
  + \underbrace{3}_{\mathrm{i}\theta^a\theta^b}
  = 15 \qquad (\text{Master Box}).
\end{aligned}
$$

- **The $3$ $\eta\eta$ bilinears ($R^a = -\frac{\mathrm{i}}{2}\epsilon_{abc}\eta^b\eta^c$):** Pure gauge-sector bilinears that flip two bond variables at once; they do not commute with $W_p$ individually, yet their product around a plaquette constructs the exact physical flux operator.
- **The $9$ $\eta\theta$ bilinears ($\mathrm{i}\eta^a\theta^b$):** The exact **integrability engine**. Coupling $\mathrm{i}\eta_i^a\theta_i^b$ to $\mathrm{i}\eta_j^a\theta_j^{b'}$ on an $a$-bond factors into $+\hat{u}_{ij}^a (\mathrm{i}\theta_i^b \theta_j^{b'})$ with $\hat{u}_{ij}^a \equiv -\mathrm{i}\eta_i^a\eta_j^a$, leaving every $\hat{u}_{ij}^a$ strictly conserved and the $\theta$ Majoranas free (**[Theorem / E1]**).
- **The $3$ $\theta\theta$ bilinears ($\mathrm{i}\theta^a\theta^b$):** Pure matter-sector bilinears—including the $E_g$ quadrupoles and the $A_{2g}$ octupole $T^{xyz}$—that commute with **every** $\hat{u}_{ij}^a$ and therefore preserve all $\mathbb{Z}_2$ fluxes even as on-site fields or interlayer Kondo couplings (**[Theorem / E1]**).

## Breakdown boundary: generic $S = 3/2$ dipolar Kitaev model {#boundary}

Crucially, the pure dipolar spin-$3/2$ Kitaev interaction $J_i^a J_j^a$ mixes $\eta\theta$ and $\eta\eta$ bilinears (since $J^a$ has both $s^a$-like and $\tau$-like pieces in the $3+9+3$ box), so the dipolar $S = 3/2$ Kitaev model is **not** free-fermion integrable despite possessing an exact conserved $\mathbb{Z}_2$ gauge structure (Ma 2023) (**[Theorem / E1]** / **[Boundary / E3]**). Exact free-fermion solvability requires quadrupolar/octupolar bond couplings built strictly from the $9$ $\eta\theta$ bilinears (de Farias *et al.* 2020), whose 8-state Clifford Fock ladder and flux-free ground-state selection are directly corroborated by finite-cluster exact diagonalization (**[Theorem / E1]** / **[Numerical / E2]**).

---

**Where this appears across the site:** [Clifford Algebras & Majorana Embeddings (`FND-102`)](../../seminars/algebraic-foundations/clifford-algebras-and-majorana-embeddings.html) · [Spin-3/2 Integrability & Quadrupolar Liquids (`FND-103`)](../../seminars/algebraic-foundations/spin-three-halves-integrability-and-qsl.html) · [Clifford Projection & Odd-Frequency Pairing (`KSL-SC-301`)](../../seminars/qsl-superconductor/quadrupolar-course-part1-cl6-projection-and-pairing.html).

**Related concepts:** [Majorana Fermions and Clifford Algebras](majorana-fermions-and-clifford-algebras.html) · [Octahedral Gamma-8 Quartets and Multipoles](octahedral-gamma8-quartets-and-multipoles.html) · [Octupolar Kondo Coupling and Odd-Frequency Pairing](octupolar-kondo-and-odd-frequency-pairing.html).

**Verified references:**

- Y. Schaden and J. Reuther, *Bilinear Majorana representations for spin operators with spin magnitudes $S > 1/2$*, Phys. Rev. Research **5**, 023067 (2023), [arXiv:2212.07837](https://arxiv.org/abs/2212.07837).
- C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
- H. Ma, *$\mathbb{Z}_2$ spin liquids in the higher spin-$S$ Kitaev honeycomb model: An exact deconfined $\mathbb{Z}_2$ gauge structure in a nonintegrable model*, Phys. Rev. Lett. **130**, 156701 (2023), [arXiv:2212.00053](https://arxiv.org/abs/2212.00053).
