---
id: "octahedral-gamma8-quartets-and-multipoles"
title: "Octahedral Gamma-8 Quartets and Multipoles"
subtitle: "How strong spin–orbit coupling in octahedral $d^1$ ions creates a four-dimensional $j_{\\mathrm{eff}} = 3/2$ ground quartet carrying dipoles, quadrupoles, and octupoles"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 217
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "spin-3-2-kitaev"
  - "cubic-symmetry"
  - "multipolar"
  - "quartet"
keywords:
  - "Gamma-8 quartet"
  - "j_eff = 3/2"
  - "octahedral crystal field"
  - "quadrupolar moments"
  - "octupolar moments"
summary: "In an octahedral crystal field with strong spin-orbit coupling, a single t2g electron forms a four-dimensional Gamma-8+ quartet isomorphic to spin-3/2 whose fifteen traceless observables organize into cubic magnetic dipoles, electric quadrupoles, and magnetic octupoles."
---

While $t_{2g}^5$ iridates and $\alpha\text{-}\mathrm{RuCl}_3$ stabilize a $j_{\mathrm{eff}} = 1/2$ Kramers doublet, reversing the electron count to a single $t_{2g}^1$ electron (as in $4d^1$/$5d^1$ double perovskites and layered halides) inverts the spin–orbit level order and puts the four-dimensional **$j_{\mathrm{eff}} = 3/2$ ($\Gamma_8^+$) quartet** at the bottom. Unlike a spin-$1/2$ doublet, which carries only three magnetic dipoles, a $\Gamma_8^+$ quartet hosts **fifteen** independent local observables—making it the minimal local Hilbert space capable of hosting electric quadrupoles and magnetic octupoles.

Think of a spin-$1/2$ doublet as a compass needle that can only point in a direction, whereas a $\Gamma_8^+$ quartet is a sculpted crystal jewel that can also stretch into a cigar or pancake (electric quadrupole) and twist into a cubic cloverleaf of magnetic flux (magnetic octupole) even when its net magnetic dipole is strictly zero.

## Cubic splitting of the 15 multipoles {#cubic-multipoles}

Under the double octahedral point group $O_h^*$, the four-dimensional spin-$3/2$ representation remains irreducible ($V_{3/2}|_{O_h^*} \simeq \Gamma_8^+$), while the fifteen traceless Hermitian operators in $\mathrm{i}\mathfrak{su}(4)$ decompose first by $\mathrm{SO}(3)$ tensor rank $k \in \{1, 2, 3\}$ and then into irreducible cubic channels (**[Theorem / E1]**):

$$
\begin{aligned}
\operatorname{End}_0(\Gamma_8^+) &= V_1 \oplus V_2 \oplus V_3
  \qquad (15 = 3 + 5 + 7), \\
V_1|_{O_h} &= T_{1g} \;\;(3\;\text{dipoles}), \\
V_2|_{O_h} &= E_g \oplus T_{2g} \;\;(2 + 3\;\text{quadrupoles}), \\
V_3|_{O_h} &= A_{2g} \oplus T_{1g} \oplus T_{2g} \;\;(1 + 3 + 3\;\text{octupoles}).
\end{aligned}
$$

- **Time-reversal parity:** Rank-$1$ dipoles ($T_{1g}$) and rank-$3$ octupoles ($A_{2g}, T_{1g}, T_{2g}$) are **time-reversal odd** ($\mathcal{T} \mathcal{O} \mathcal{T}^{-1} = -\mathcal{O}$), whereas all five rank-$2$ electric quadrupoles ($E_g = \{O_{3z^2-r^2}, O_{x^2-y^2}\}$ and $T_{2g} = \{O_{yz}, O_{zx}, O_{xy}\}$) are **time-reversal even**.
- **Clifford $\mathrm{Cl}_{5,0}$ bridge:** The five electric quadrupoles form a set of five mutually anticommuting Hermitian $\Gamma$-matrices generating $\mathrm{Cl}_{5,0}(\mathbb{R})$, whose ten commutators $\mathrm{i}[\Gamma^a, \Gamma^b]$ span the ten time-reversal-odd dipoles and octupoles of $\mathfrak{so}(5)$.
- **Hidden multipolar order:** Because $A_{2g}$ octupoles ($T^{xyz} = \frac{4}{\sqrt{3}}\overline{J^x J^y J^z}$, where the overline denotes the permutation **average** $\overline{J^x J^y J^z} \equiv \frac{1}{6}\sum_{\pi\in S_3} J^{\pi(x)} J^{\pi(y)} J^{\pi(z)}$, identically equal to $\frac{2}{3\sqrt{3}}\sum_{\pi\in S_3} J^{\pi(x)} J^{\pi(y)} J^{\pi(z)} = 2\tau^y = -\mathrm{i}\theta^z\theta^x$ in the permutation-**sum** convention of de Farias *et al.* 2020 and `KSL-SC-301`) and $E_g/T_{2g}$ quadrupoles carry zero net magnetic dipole moment, they evade conventional dipolar neutron diffraction yet couple strongly to lattice strain and higher-rank Kondo exchange.

## Breakdown boundary: Jahn–Teller distortion and trigonal fields {#boundary}

Exact fourfold degeneracy of $\Gamma_8^+$ requires ideal cubic $O_h$ site symmetry (**[Boundary / E3]**). In real layered or distorted crystals, trigonal crystal fields $\Delta_{\mathrm{trig}}$, uniaxial strain, or cooperative Jahn–Teller coupling to $E_g$/$T_{2g}$ phonons split $\Gamma_8^+$ into two Kramers doublets. A quadrupolar spin liquid survives only when the multipolar superexchange scale exceeds or competes favorably with these symmetry-lowering splittings (**[Numerical / E2]**).

---

**Where this appears across the site:** [Spin Multipoles & Cubic Symmetry (`FND-101`)](../../seminars/algebraic-foundations/majorana-spin-representation-theory.html) · [Spin-3/2 Quartets & Materials (`MIC-103`)](../../seminars/microscopic-derivations/microscopic-spin-three-halves-quartets-and-materials.html) · [Spin-3/2 Integrability & Quadrupolar QSL (`FND-103`)](../../seminars/algebraic-foundations/spin-three-halves-integrability-and-qsl.html).

**Related concepts:** [Spherical Tensor Multipoles and Operator Algebras](spherical-tensor-multipoles.html) · [Majorana Fermions and Clifford Algebras](majorana-fermions-and-clifford-algebras.html) · [Octupolar Kondo Coupling and Odd-Frequency Pairing](octupolar-kondo-and-odd-frequency-pairing.html) · [Mott Insulators and Local Spin Algebras](mott-insulators-local-moments.html).

**Verified references:**

- G. Chen, R. Pereira, and L. Balents, *Exotic phases induced by strong spin-orbit coupling in ordered double perovskites*, Phys. Rev. B **82**, 174440 (2010), [arXiv:1009.5115](https://arxiv.org/abs/1009.5115).
- C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110 (2020), [arXiv:2003.13790](https://arxiv.org/abs/2003.13790).
- Y. Schaden and J. Reuther, *Bilinear Majorana representations for spin operators with spin magnitudes $S > 1/2$*, Phys. Rev. Research **5**, 023067 (2023), [arXiv:2212.07837](https://arxiv.org/abs/2212.07837).
