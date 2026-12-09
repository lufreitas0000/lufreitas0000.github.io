---
id: "tp-isomorphism-spin-orbit"
title: "T-P Isomorphism and t2g Spin-Orbit Coupling"
subtitle: "Why octahedral $t_{2g}$ orbitals behave like an effective orbital angular momentum $l_{\\mathrm{eff}} = 1$ with a minus sign, splitting $d^5$ doublets and $d^1$ quartets"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 222
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "microscopic"
  - "spin-3-2-kitaev"
  - "cubic-symmetry"
keywords:
  - "T-P isomorphism"
  - "effective orbital angular momentum"
  - "spin-orbit coupling"
  - "j_eff = 1/2 doublet"
  - "j_eff = 3/2 quartet"
summary: "Projecting the atomic orbital angular momentum onto the cubic t2g triplet reproduces an effective l_eff = 1 algebra with an overall minus sign, inverting the spin-orbit multiplet ordering between d5 Kramers doublets and d1 Gamma-8 quartets."
---

In a free transition-metal atom, the five $d$ orbitals carry orbital angular momentum $L = 2$. Inside an octahedral ligand cage, the cubic crystal field splits those five orbitals into a higher $e_g$ doublet and a lower $t_{2g} = \{d_{yz}, d_{zx}, d_{xy}\}$ triplet. Although the $e_g$ states are quenched, the remaining $t_{2g}$ triplet retains an unquenched angular momentum that obeys the exact algebra of a $p$-shell ($l_{\mathrm{eff}} = 1$)—with one crucial minus sign known as the **$T\text{–}P$ isomorphism**.

Think of viewing a spinning top through a mirror that reverses its sense of rotation: the angular-momentum commutation rules stay identical to a $p$ orbital, yet the sign flip reverses which total-angular-momentum multiplet ($j_{\mathrm{eff}} = 1/2$ vs. $j_{\mathrm{eff}} = 3/2$) sits at the bottom of the energy ladder.

## Exact projection and inverted spin–orbit level ordering {#tp-projection}

Writing the $t_{2g}$ basis as $|x\rangle \equiv |d_{yz}\rangle$, $|y\rangle \equiv |d_{zx}\rangle$, $|z\rangle \equiv |d_{xy}\rangle$, the matrix elements of the atomic orbital angular momentum $\mathbf{L}$ inside the $t_{2g}$ subspace satisfy (**[Theorem / E1]**):

$$
\begin{aligned}
\mathcal{P}_{t_{2g}} \mathbf{L} \mathcal{P}_{t_{2g}}
  &= -\mathbf{l}_{\mathrm{eff}},
  \qquad \langle a | l_{\mathrm{eff}}^b | c \rangle = -\mathrm{i}\epsilon_{abc}, \\
H_{\mathrm{SOC}} &= \lambda_{\mathrm{SOC}}\, \mathbf{L} \cdot \mathbf{S}
  \;\xrightarrow{\;t_{2g}\;}\;
  -\lambda_{\mathrm{SOC}}\, \mathbf{l}_{\mathrm{eff}} \cdot \mathbf{S},
  \qquad \mathbf{j}_{\mathrm{eff}} = \mathbf{l}_{\mathrm{eff}} + \mathbf{S}.
\end{aligned}
$$

- **One electron ($t_{2g}^1$, $d^1$ magnets):** Because $H_{\mathrm{SOC}} = -\frac{\lambda_{\mathrm{SOC}}}{2}\bigl(\mathbf{j}_{\mathrm{eff}}^2 - \mathbf{l}_{\mathrm{eff}}^2 - \mathbf{S}^2\bigr)$ has a minus sign with $\lambda_{\mathrm{SOC}} > 0$, the **$j_{\mathrm{eff}} = 3/2$ ($\Gamma_8^+$) quartet** lies *lower* at $-\frac{1}{2}\lambda_{\mathrm{SOC}}$, while the $j_{\mathrm{eff}} = 1/2$ doublet sits higher at $+\lambda_{\mathrm{SOC}}$ (**[Theorem / E1]**).
- **One hole ($t_{2g}^5$, $d^5$ iridates & $\alpha\text{-}\mathrm{RuCl}_3$):** Particle–hole conjugation flips the sign of $H_{\mathrm{SOC}}$ a second time, placing the **$j_{\mathrm{eff}} = 1/2$ Kramers doublet** at the bottom of the hole spectrum (separated from $j_{\mathrm{eff}} = 3/2$ by $\frac{3}{2}\lambda_{\mathrm{SOC}}$), where spin and orbital degrees of freedom are maximally entangled (**[Theorem / E1]**).

## Breakdown boundary: $e_g$ mixing and non-cubic crystal fields {#boundary}

The $T\text{–}P$ isomorphism is exact only within the isolated cubic $t_{2g}$ manifold ($10Dq \to \infty$, zero trigonal/tetragonal distortion) (**[Boundary / E3]**). Finite $10Dq$ allows spin–orbit coupling to mix $t_{2g}$ with $e_g$ states, while trigonal distortions $\Delta_{\mathrm{trig}}$ split the $t_{2g}$ triplet into $a_{1g} \oplus e_g'$, deforming the $j_{\mathrm{eff}} = 1/2$ wavefunctions and splitting the $j_{\mathrm{eff}} = 3/2$ quartet into two doublets (**[Numerical / E2]**).

---

**Where this appears across the site:** [Spin-1/2 Superexchange from Orbitals (`MIC-101`)](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html) · [Spin-3/2 Quartets & Double Perovskites (`MIC-103`)](../../seminars/microscopic-derivations/microscopic-spin-three-halves-quartets-and-materials.html) · [Spin Multipoles & Cubic Symmetry (`FND-101`)](../../seminars/algebraic-foundations/majorana-spin-representation-theory.html).

**Related concepts:** [Hubbard–Kanamori Charge Multiplets](hubbard-kanamori-multiplets.html) · [Octahedral Gamma-8 Quartets and Multipoles](octahedral-gamma8-quartets-and-multipoles.html) · [Mott Insulators and Local Spin Algebras](mott-insulators-local-moments.html) · [Kitaev Honeycomb Spin-1/2 Model](kitaev-honeycomb-model.html).

**Verified references:**

- G. Jackeli and G. Khaliullin, *Mott insulators in the strong spin-orbit coupling limit: From Heisenberg to a quantum compass and Kitaev models*, Phys. Rev. Lett. **102**, 017205 (2009), [arXiv:0809.4658](https://arxiv.org/abs/0809.4658).
- G. Chen, R. Pereira, and L. Balents, *Exotic phases induced by strong spin-orbit coupling in ordered double perovskites*, Phys. Rev. B **82**, 174440 (2010), [arXiv:1009.5115](https://arxiv.org/abs/1009.5115).
- S. M. Winter, Y. Li, H. O. Jeschke, and R. Valentí, *Challenges in design of Kitaev materials: Magnetic interactions from competing energy scales*, Phys. Rev. B **93**, 214431 (2016), [arXiv:1603.02548](https://arxiv.org/abs/1603.02548).
