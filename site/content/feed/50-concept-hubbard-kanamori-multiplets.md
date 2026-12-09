---
id: "hubbard-kanamori-multiplets"
title: "Hubbard–Kanamori Charge Multiplets"
subtitle: "How on-site Coulomb repulsion and Hund exchange split two-hole and two-electron intermediate virtual states to control Kitaev and Heisenberg superexchange"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 221
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "microscopic"
  - "superexchange"
  - "mott-insulators"
keywords:
  - "Hubbard-Kanamori Hamiltonian"
  - "Hund coupling"
  - "virtual charge multiplets"
  - "Jackeli-Khaliullin superexchange"
  - "t2g orbitals"
summary: "In multi-orbital transition-metal Mott insulators, the rotationally invariant Hubbard-Kanamori interaction splits virtual two-hole or two-electron states into distinct Hund multiplets whose energy denominators set the ratio of Kitaev to Heisenberg exchange."
---

In a single-band Hubbard model, every virtual double occupancy costs the same energy $U$. In $t_{2g}$ transition-metal oxides and halides, however, an electron hopping onto a neighboring ion can enter three distinct orbitals ($d_{yz}, d_{zx}, d_{xy}$) with parallel or antiparallel spin. The **Hubbard–Kanamori interaction** splits these virtual $d^4$/$d^6$ (or $d^0$/$d^2$) charge excitations into distinct **multiplet energy levels**—and it is precisely the Hund splitting $J_H > 0$ between those multiplets that unlocks bond-directional Kitaev exchange.

Think of a virtual charge excursion as paying a toll to borrow a room with two guests: placing two guests in different beds with aligned spins ($^3P$, cost $U - 3J_H$) is cheaper than pairing them in different beds with opposite spins ($^1D$, cost $U - J_H$) or crowding both into the same bed ($^1S$, cost $U + 2J_H$). That price difference breaks the cancellation between parallel and antiparallel hopping paths across an edge-sharing ligand bridge.

## Rotationally invariant Kanamori Hamiltonian and multiplet spectrum {#kanamori-spectrum}

For the three $t_{2g}$ orbitals on site $i$ with intra-orbital repulsion $U$, inter-orbital repulsion $U' = U - 2J_H$, and Hund exchange/pair-hopping $J_H$, the local Kanamori interaction reads (**[Theorem / E1]**):

$$
\begin{aligned}
H_{\mathrm{HK}} &= U \sum_\alpha n_{\alpha\uparrow} n_{\alpha\downarrow}
  + U' \sum_{\alpha < \beta} n_\alpha n_\beta
  - J_H \sum_{\alpha \neq \beta}
    \Bigl(\mathbf{S}_\alpha \cdot \mathbf{S}_\beta
    + \frac{1}{4} n_\alpha n_\beta\Bigr) \\
&\quad + J_H \sum_{\alpha \neq \beta}
    d_{\alpha\uparrow}^\dagger d_{\alpha\downarrow}^\dagger
    d_{\beta\downarrow} d_{\beta\uparrow}.
\end{aligned}
$$

Within the two-hole ($t_{2g}^4$) or two-electron ($t_{2g}^2$) virtual sector of dimension $\binom{6}{2} = 15$, $H_{\mathrm{HK}}$ diagonalizes exactly into three $\mathrm{SO}(3)_{\mathrm{orb}} \times \mathrm{SU}(2)_{\mathrm{spin}}$ multiplets (**[Theorem / E1]**):

$$
\begin{aligned}
\Delta_{^3 P} &= U - 3J_H \;\;(9\text{-fold}), \qquad
\Delta_{^1 D} = U - J_H \;\;(5\text{-fold}), \\
\Delta_{^1 S} &= U + 2J_H \;\;(1\text{-fold}), \qquad
\frac{J_H}{U} < \frac{1}{3} \;\; (\Delta_{^3 P} > 0).
\end{aligned}
$$

- **Why $J_H > 0$ creates Kitaev exchange:** In the Jackeli–Khaliullin edge-sharing geometry, ligand-mediated $t_2$ hopping between $j_{\mathrm{eff}} = 1/2$ doublets yields a pure Kitaev coupling $K \propto -\frac{8}{3} t_2^2 J_H / \bigl[(U - 3J_H)(U - J_H)\bigr]$ that vanishes identically when $J_H = 0$ and the $^3P$ and $^1D$ denominators collapse onto $U$ (**[Theorem / E1]**; verified against exact 66-state Fock-space Schrieffer–Wolff benchmarks **[Numerical / E2]**).

## Breakdown boundary: spin–orbit mixing and crystal-field distortion {#boundary}

Exact $U' = U - 2J_H$ rotational invariance assumes ideal cubic $t_{2g}$ orbitals and neglects $e_g$ hybridization and ligand-hole charge-transfer states (**[Boundary / E3]**). When spin–orbit coupling $\lambda_{\mathrm{SOC}}$ is comparable to $J_H$ (as in $5d$ iridates), the intermediate $d^4$ multiplets further split by $\lambda_{\mathrm{SOC}}$, shifting the effective denominators and renormalizing the balance among $K$, $J$, and $\Gamma$ (**[Numerical / E2]**).

---

**Where this appears across the site:** [Spin-1/2 Superexchange from Orbitals (`MIC-101`)](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html) · [Dressed Charge & Ring Exchange (`MIC-102`)](../../seminars/microscopic-derivations/microscopic-charge-density-validity-and-ring-exchange.html) · [Spin-3/2 Quartets & Double Perovskites (`MIC-103`)](../../seminars/microscopic-derivations/microscopic-spin-three-halves-quartets-and-materials.html).

**Related concepts:** [T-P Isomorphism and t2g Spin-Orbit Coupling](tp-isomorphism-spin-orbit.html) · [Mott Insulators and Local Spin Algebras](mott-insulators-local-moments.html) · [Schrieffer–Wolff Perturbation Theory and Effective Spin Models](schrieffer-wolff-perturbation-theory.html) · [Kitaev Honeycomb Spin-1/2 Model](kitaev-honeycomb-model.html).

**Verified references:**

- G. Jackeli and G. Khaliullin, *Mott insulators in the strong spin-orbit coupling limit: From Heisenberg to a quantum compass and Kitaev models*, Phys. Rev. Lett. **102**, 017205 (2009), [arXiv:0809.4658](https://arxiv.org/abs/0809.4658).
- J. G. Rau, E. K.-H. Lee, and H.-Y. Kee, *Generic spin model for the honeycomb iridates beyond the Kitaev limit*, Phys. Rev. Lett. **112**, 077204 (2014), [arXiv:1310.7940](https://arxiv.org/abs/1310.7940).
- S. M. Winter, Y. Li, H. O. Jeschke, and R. Valentí, *Challenges in design of Kitaev materials: Magnetic interactions from competing energy scales*, Phys. Rev. B **93**, 214431 (2016), [arXiv:1603.02548](https://arxiv.org/abs/1603.02548).
