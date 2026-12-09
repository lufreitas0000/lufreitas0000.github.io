---
id: "spherical-tensor-multipoles"
title: "Spherical Tensor Multipoles and Operator Algebras"
subtitle: "How single-site ket–bra outer products $V_S \\otimes \\overline{V_S}$ decompose all $(2S+1)^2 - 1$ traceless observables into integer-rank multipoles with alternating time-reversal parity $(-1)^k$"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 212
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "representation-theory"
  - "multipolar"
  - "spin-3-2-kitaev"
keywords:
  - "spherical tensor multipoles"
  - "ket-bra outer product"
  - "Clebsch-Gordan operator decomposition"
  - "time-reversal parity"
  - "quadrupoles and octupoles"
summary: "Writing single-site operators as ket–bra outer products decomposes all traceless Hermitian observables on a spin-S site into integer-rank spherical tensor multipoles (from rank 1 up to 2S) whose time-reversal parity alternates between magnetic odd ranks and electric even ranks."
---

Every observable on a spin-$S$ site is a $(2S+1)\times(2S+1)$ Hermitian matrix. For $S = 1/2$, the three Pauli matrices exhaust all traceless observables—so magnetic dipoles are the whole story. Once $S \ge 1$, the operator space grows quadratically as $(2S+1)^2 - 1$, opening up **higher-rank spherical tensor multipoles** (electric quadrupoles, magnetic octupoles, and beyond) that govern crystal-field splittings, hidden-order phases, and multipolar quantum spin liquids.

Think of a single-site observable as a **shape painted on the Bloch sphere**: rank $k = 0$ is a uniform sphere (the identity), rank $k = 1$ is a directional arrow (magnetic dipole), rank $k = 2$ is an elongated or flattened ellipsoid with no arrowhead (electric quadrupole, invariant under reversing time), and rank $k = 3$ is a three-lobed magnetic octupole that flips sign when time runs backward.

## Why single-site operators form $V_S \otimes \overline{V_S}$ {#outer-product-decomposition}

Expanding any single-site matrix in the $|S, m\rangle$ eigenbasis of $J^z$,

$$
\mathcal{O} = \sum_{m,m'=-S}^{S} \mathcal{O}_{mm'}\,|S, m\rangle\langle S, m'|,
$$

shows that each elementary rank-$1$ block $|S, m\rangle\langle S, m'|$ is the tensor product of one ket in $V_S$ (transforming via $U$) and one bra in the dual space $V_S^* \cong \overline{V_S}$ (transforming via $U^*$). Because every $\mathrm{SU}(2)$ representation is **self-dual** ($\overline{V_S} \cong V_S$, intertwined explicitly by the time-reversal unitary $\mathrm{e}^{-\mathrm{i}\pi J^y}$), ordinary Clebsch–Gordan angular-momentum addition decomposes the entire single-site operator algebra from $k = 0$ to $k = 2S$ (**[Theorem / E1]**):

$$
\begin{aligned}
\operatorname{End}(V_S)
  &\cong V_S \otimes \overline{V_S}
   \cong V_S \otimes V_S
   = \bigoplus_{k=0}^{2S} V_k, \\
\dim\bigl[\mathrm{i}\mathfrak{su}(2S+1)\bigr]
  &= \sum_{k=1}^{2S} (2k+1) = (2S+1)^2 - 1.
\end{aligned}
$$

Keep one pedagogical boundary sharp: $V_S \otimes \overline{V_S}$ classifies **operators on a single site** (ket $\otimes$ bra), *not* states of two spins (which live in $V_S \otimes V_S$ as two kets). Two-body bond Hamiltonians sit one layer up inside $\operatorname{End}(V_S \otimes V_S) \cong (V_S \otimes \overline{V_S})_u \otimes (V_S \otimes \overline{V_S})_v$.

## Time-reversal parity and the jump from $S = 1/2$ to $S = 3/2$ {#time-reversal-and-spin32}

Under antiunitary time reversal $\mathcal{T} = \exp(-\mathrm{i}\pi J^y)\mathcal{K}$ ($\mathcal{T}\mathbf{J}\mathcal{T}^{-1} = -\mathbf{J}$), any Hermitian rank-$k$ multipole is a real homogeneous degree-$k$ polynomial in $(J^x, J^y, J^z)$ and therefore obeys $\mathcal{T}\mathcal{O}^{(k)}\mathcal{T}^{-1} = (-1)^k \mathcal{O}^{(k)}$ (**[Theorem / E1]**):

- **Odd ranks ($k = 1, 3, \dots$) are magnetic ($\mathcal{T}$-odd):** They require broken time-reversal symmetry to acquire a single-site expectation value, and can couple linearly to an external magnetic field or itinerant electron spin.
- **Even ranks ($k = 0, 2, \dots$) are electric ($\mathcal{T}$-even):** They couple directly to crystal-field strain without breaking time reversal.

For $S = 3/2$, the $4^2 - 1 = 15$ traceless Hermitian observables split into $3$ magnetic dipoles ($V_1$: $J^x, J^y, J^z$), $5$ electric quadrupoles ($V_2$: $O_{3z^2-r^2}, O_{x^2-y^2}, O_{yz}, O_{zx}, O_{xy}$), and $7$ magnetic octupoles ($V_3$: $T^{xyz}$, $T_{\Gamma_4}^a$, $T_{\Gamma_5}^a$). Remarkably, Kramers' theorem ($\mathcal{T}^2 = -\mathbf{1}_4$) forces the five normalized spin-$3/2$ quadrupoles to obey the Euclidean Clifford algebra $\{O_\mu, O_\nu\} = 2\delta_{\mu\nu}\mathbf{1}_4$ ($\mathrm{Cl}_{5,0}(\mathbb{R})$)—the direct algebraic seed of the unique six-Majorana representation of spin-$3/2$ (**[Theorem / E1]**).

## Consequence for many-body Hamiltonians {#many-body-consequence}

On a single $S = 3/2$ vertex, time-reversal invariance forbids all $10$ magnetic multipoles and leaves only the $5$ electric quadrupoles. On a two-site bond $\langle u, v\rangle$, the $15$ single-site multipoles span $15 \times 15 = 225$ possible two-body couplings (versus $3 \times 3 = 9$ for $S = 1/2$). Full $\mathrm{SO}(3)$ symmetry collapses those $225$ terms to just three invariants—$\mathbf{J}_u\cdot\mathbf{J}_v$, $(\mathbf{J}_u\cdot\mathbf{J}_v)^2$, and $(\mathbf{J}_u\cdot\mathbf{J}_v)^3$—whereas crystal fields and spin–orbit coupling unlock anisotropic quadrupolar exchange and dipole–octupole cross-couplings between irreps of matching cubic symmetry and $\mathcal{T}$-parity.

---

**Where this appears across the site:** [Spin Multipoles & Cubic Symmetry (`FND-101`)](../../seminars/algebraic-foundations/majorana-spin-representation-theory.html) · [Clifford Algebras & Majorana Embeddings (`FND-102`)](../../seminars/algebraic-foundations/clifford-algebras-and-majorana-embeddings.html) · [Spin-3/2 Integrability & Quadrupolar Liquids (`FND-103`)](../../seminars/algebraic-foundations/spin-three-halves-integrability-and-qsl.html) · [Spin-3/2 Quartets & Materials (`MIC-103`)](../../seminars/microscopic-derivations/microscopic-spin-three-halves-quartets-and-materials.html) · [Interlayer QSL–SC Kondo Coupling (`MIC-104`)](../../seminars/microscopic-derivations/microscopic-qsl-sc-kondo-coupling.html).

**Related concepts:** [Mott Insulators and Local Spin Algebras](mott-insulators-local-moments.html) · [SU(2) Spin-S Irreps and Adjoint SO(3) Operators](su2-so3-representations.html) · [Low-Energy Projection and Operator Realizability](low-energy-projection-and-operator-realizability.html).

**Verified references:**
- R. Shiina, H. Shiba, and P. Thalmeier, *Magnetic-field effects on quadrupolar ordering in a $\Gamma_8$-quartet system $\mathrm{CeB}_6$*, J. Phys. Soc. Jpn. **66**, 1741–1755 (1997), [doi:10.1143/JPSJ.66.1741](https://doi.org/10.1143/JPSJ.66.1741).
- C. Wu, J.-p. Hu, and S.-c. Zhang, *Exact $\mathrm{SO}(5)$ symmetry in the spin-$3/2$ fermionic system*, Phys. Rev. Lett. **91**, 186402 (2003), [arXiv:cond-mat/0302165](https://arxiv.org/abs/cond-mat/0302165).
- C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
