---
id: "majorana-fermions-and-clifford-algebras"
title: "Majorana Fermions and Clifford Algebras"
subtitle: "How real Hermitian fermion generators build local Clifford algebras that embed spin-$1/2$ and spin-$3/2$ operators into enlarged parton Fock spaces"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 213
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "representation-theory"
  - "clifford-algebras"
  - "majorana"
  - "majorana-mean-field"
keywords:
  - "Majorana fermions"
  - "Clifford algebra"
  - "Kitaev four-Majorana representation"
  - "six-Majorana representation"
  - "Schaden-Reuther theorem"
summary: "Hermitian real-fermion operators satisfy the canonical Clifford anticommutation relations on an enlarged local Fock space, enabling exact bilinear embeddings of spin-1/2 and spin-3/2 moments into Majorana partons."
---

A complex Dirac fermion mode $f$ can always be split into two self-adjoint real halves, $\gamma_1 = f + f^\dagger$ and $\gamma_2 = -\mathrm{i}(f - f^\dagger)$, much like splitting a complex wave into its cosine and sine quadratures. In Kitaev quantum spin liquids, these **Majorana fermion operators** are not merely a change of basis: they generate the local real **Clifford algebra** $\mathrm{Cl}_{M,0}(\mathbb{R})$ whose bilinear commutators realize spin-$1/2$ and spin-$3/2$ algebras exactly once unphysical gauge copies are projected out.

Think of a single complex fermion mode as a two-key lock whose two pins can be separated and re-paired across neighboring bonds of a lattice. Pairing one Majorana pin from site $i$ with a matching pin from site $j$ turns a static bond operator into a conserved $\mathbb{Z}_2$ link variable while leaving the remaining Majorana pins free to hop across the crystal.

## Canonical Clifford relations and local Fock dimension {#clifford-relations}

On a single lattice site equipped with $M$ Hermitian Majorana generators $\gamma_p = \gamma_p^\dagger$ ($p = 1, \dots, M$), the **real Clifford algebra** $\mathrm{Cl}_{M,0}(\mathbb{R})$ is defined by the anticommutation relations (**[Theorem / E1]**):

$$
\begin{aligned}
\{\gamma_p, \gamma_q\} &= 2\delta_{pq}\mathbf{1},
  \qquad \gamma_p^\dagger = \gamma_p, \\
\dim \mathcal{H}_{\mathrm{ext}} &= 2^{\lfloor M/2 \rfloor},
  \qquad L_{pq} = -\frac{\mathrm{i}}{2}\gamma_p\gamma_q \quad (p < q).
\end{aligned}
$$

The $\binom{M}{2}$ Hermitian bilinears $L_{pq}$ close under commutation to form the compact Lie algebra $\mathfrak{so}(M)$. When $M = 2m$ is even, $\mathrm{Cl}_{2m,0}(\mathbb{R})$ has a unique faithful irreducible complex representation of dimension $2^m$, and its chirality (fermion-parity) operator $D_{2m} = -\mathrm{i}^m \gamma_1 \gamma_2 \cdots \gamma_{2m}$ satisfies $D_{2m}^2 = \mathbf{1}$, anticommutes with every $\gamma_p$, and commutes with every bilinear $L_{pq}$.

## Exact spin-$1/2$ ($M = 4$) and spin-$3/2$ ($M = 6$) embeddings {#spin-embeddings}

Embedding a $(2S+1)$-dimensional spin-$S$ multiplet into bilinear Majorana operators requires matching the Lie-algebraic structure of $\operatorname{End}(V_S)$ inside $\mathfrak{so}(M)$ (**[Theorem / E1]**):

$$
\begin{aligned}
M = 4 \;\;(S = 1/2): \quad
  \sigma^a &= \mathrm{i} b^a c,
  \qquad D_4 = b^x b^y b^z c = +1, \\
M = 6 \;\;(S = 3/2): \quad
  \Gamma^a &= \mathrm{i}\xi_a \theta^y \;\; (a = 1, \dots, 5), \\
  \boldsymbol{\xi} &= (\eta^x, \eta^y, \eta^z, -\theta^x, \theta^z),
  \qquad D_6 = \mathrm{i}\eta^x\eta^y\eta^z\theta^x\theta^y\theta^z = +1.
\end{aligned}
$$

- **Spin-$1/2$ ($M = 4$, $\mathrm{Cl}_{4,0}$):** Kitaev's four Majoranas $(b^x, b^y, b^z, c)$ span a four-dimensional Fock space $\mathcal{H}_{\mathrm{ext}} \cong \mathbb{C}^4$. Projecting to $D_4 = +1$ removes one mirror doublet and leaves the exact physical $S = 1/2$ doublet, where $\mathfrak{so}(4) \cong \mathfrak{su}(2)_+ \oplus \mathfrak{su}(2)_-$.
- **Spin-$3/2$ ($M = 6$, $\mathrm{Cl}_{6,0}$):** Five mutually anticommuting $\Gamma$-matrices generate $\mathrm{Cl}_{5,0}(\mathbb{R})$ on $\mathbb{C}^4$ with bilinears spanning $\mathfrak{so}(5) \subset \mathfrak{su}(4)$; lifting to six Majoranas $(\eta^x, \eta^y, \eta^z, \theta^x, \theta^y, \theta^z)$ doubles the space to $\mathbb{C}^8$, and fixing $D_6 = +1$ recovers the physical quartet $V_{3/2}$.
- **Uniqueness ($M = 4$ and $M = 6$):** By the Schaden–Reuther classification, a pure-bilinear Majorana representation of $\mathfrak{su}(2)$ with a single parity constraint $D_{2m} = +1$ and minimal redundancy $2^m = 2(2S+1)$ exists **only** for $S = 1/2$ ($M = 4$) and $S = 3/2$ ($M = 6$).

## Breakdown boundary: higher spins and interacting quartics {#boundary}

For spins beyond $S = 3/2$, the local Hilbert-space dimension $2S+1$ no longer equals $2^{m-1}$, so pure-bilinear Majorana embeddings either require multiple non-commuting local constraints or introduce extra unphysical irreps in the centralizer (**[Boundary / E3]**). Moreover, rewriting a generic non-Kitaev exchange (such as Heisenberg or $\Gamma$ coupling) in Majorana variables produces quartic four-fermion interactions that are no longer exactly solvable and must be treated by variational self-consistent mean-field theory or exact finite-cluster numerics (**[Numerical / E2]**).

---

**Where this appears across the site:** [Clifford Algebras & Majorana Embeddings (`FND-102`)](../../seminars/algebraic-foundations/clifford-algebras-and-majorana-embeddings.html) · [Spin-3/2 Integrability & Quadrupolar QSL (`FND-103`)](../../seminars/algebraic-foundations/spin-three-halves-integrability-and-qsl.html) · [Majorana Representations & $\mathrm{SO}(4)$ Gauge Structure (`KMF-101`)](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html).

**Related concepts:** [Gutzwiller Projection and Local Gauge Redundancy](gutzwiller-projection-and-gauge-redundancy.html) · [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Octahedral Gamma-8 Quartets and Multipoles](octahedral-gamma8-quartets-and-multipoles.html) · [Gaussian States and Wick Energy](gaussian-wick-energy.html).

**Verified references:**

- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Y. Schaden and J. Reuther, *Bilinear Majorana representations for spin operators with spin magnitudes $S > 1/2$*, Phys. Rev. Research **5**, 023067 (2023), [arXiv:2212.07837](https://arxiv.org/abs/2212.07837).
- C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
