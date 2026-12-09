---
id: "microscopic-superexchange-and-electric-polarization"
title: "Microscopic $t_{2g}^5$ superexchange and electric polarization around $\\mathbb{Z}_2$ vortices"
subtitle: "Concise extract anchored to published derivations of spin-dependent charge redistribution and electric quadrupole moments in extended Kitaev magnets"
date: "2026-11-13"
revised_at: "2026-12-09"
order: 15
visible: false
kind: "expository-note"
tags:
  - "kitaev-model"
  - "superexchange"
  - "electric-polarization"
  - "z2-vortices"
  - "quadrupole"
figures:
  - src: "../../assets/img/gallery/home/kitaev-vortex-gauge-string.svg"
    alt: "Symmetric honeycomb cluster with central Z2 vortex and flipped gauge links"
    kind: "labeled-svg"
    caption: "Honeycomb cluster hosting a central $\\mathbb{Z}_2$ vortex ($W_p = -1$) and flipped gauge string."
summary: "In edge-sharing $d^5$ transition-metal compounds with a $t_{2g}^5$ ($j_{\\text{eff}} = 1/2$) configuration such as $\\alpha\\text{-RuCl}_3$, virtual electron hopping across ligand bridges dresses magnetic exchange with spin-dependent local charge redistribution $\\delta n_l$ and electric quadrupole moments $Q_{\\alpha\\beta}$ around $\\mathbb{Z}_2$ vortices."
---

In edge-sharing $d^5$ transition-metal compounds such as $\alpha\text{-RuCl}_3$, octahedral crystal-field splitting and strong spin–orbit coupling isolate a low-energy Kramers doublet $j_{\text{eff}} = 1/2$ in the $t_{2g}^5$ manifold. Even deep inside the Mott-insulating regime, virtual electron excursions between neighboring sites perturbatively dress the low-energy spin states with small local charge fluctuations.

Applying a Schrieffer–Wolff unitary projection $H_{\text{eff}} = P_0 e^S H e^{-S} P_0$ to the three-orbital Hubbard–Kanamori Hamiltonian yields the extended $JK\Gamma\Gamma'$ spin model at second order in hopping, while transforming the local electron number operator $\bar{N}_l$ in the **same gauge** ($\delta\bar{N}_l^{\text{eff}} = P_0 e^S (\bar{N}_l - \mathbf{1}) e^{-S} P_0$) generates a spin-dependent local charge redistribution operator at third order in virtual hopping around three-site paths (Pereira & Egger, *Phys. Rev. Lett.* **125**, 227202 (2020); Freitas *et al.*, *npj Quantum Materials* **9**, 33 (2024)):

$$
\delta n_l
= \sum_{\gamma \neq \gamma'} C_{\gamma\gamma'} \left( \mathbf{S}_l \cdot \mathbf{S}_{l+\boldsymbol{\delta}_\gamma} \right)
+ \text{anisotropic three-site virtual-hopping terms}.
$$

When an isolated $\mathbb{Z}_2$ vortex ($W_p = -1$) is present in the extended Kitaev model ($J, \Gamma \neq 0$), translation invariance is broken around the plaquette core while spatial inversion symmetry about the plaquette center is preserved. Together with global charge neutrality in the Mott insulator ($\sum_l \langle \delta n_l \rangle = 0$), inversion symmetry forces both the net monopole charge and the net electric dipole moment of an isolated vortex to vanish ($\mathbf{P}_v = \mathbf{0}$). Evaluating $\langle \delta n_l \rangle$ self-consistently in real space therefore yields an inhomogeneous radial charge redistribution whose leading nonvanishing electrostatic multipole is the field- and anisotropy-dependent electric quadrupole tensor $Q_{\alpha\beta}(\mathbf{h})$ (Freitas *et al.*, *npj Quantum Materials* **9**, 33 (2024), [DOI: 10.1038/s41535-024-00643-5](https://doi.org/10.1038/s41535-024-00643-5)).

For the machine-checked symbolic and sparse Fock-oracle derivation of these exact superexchange and same-gauge charge-density operators, see [Symbolic Schrieffer–Wolff derivations](kitaev-derivation-jl.html) and [Schrieffer–Wolff Perturbation Theory and Effective Spin Models](schrieffer-wolff-perturbation-theory.html).
