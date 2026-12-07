---
id: "qsl-sc-seminar-04-microscopic-hubbard-and-kondo"
title: "From Multi-Orbital Hubbard Ions to Spin-1/2, Spin-3/2, and Interfacial Kondo Exchange"
subtitle: "How edge-sharing superexchange, dressed charge density, quadrupolar multipoles, and interfacial symmetry filters bridge crystal lattices and QSL--SC models"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 124
visible: true
kind: "note"
domain: "qsl"
evidence_status: "verified-note"
prerequisites: "Multi-orbital Hubbard-Kanamori interactions, spin-orbit coupling, and Schrieffer-Wolff perturbation theory."
conventions: "Natural units $\hbar = k_B = 1$ (with atomic scales in $\mathrm{eV}$/$\mathrm{meV}$); spin-$1/2$ bond matrix $\mathbf{J}_\gamma = 4\mathbf{J}_\gamma^{\mathrm{Pauli}}$ and canonical site Majoranas $\gamma_i^\mu$."
tags:
  - "schrieffer-wolff"
  - "kitaev-model"
  - "kondo-coupling"
  - "heterostructures"
  - "materials"
keywords:
  - "Jackeli-Khaliullin"
  - "Hubbard-Kanamori multiplets"
  - "dressed charge density"
  - "spin-3/2 quadrupoles"
  - "interfacial Schrieffer-Wolff"
summary: "Microscopic derivations from multi-orbital $t_{2g}^5$ and $t_{2g}^1$ Hubbard-Kanamori ions to bond-selective exchange, dressed vison charge shadows, and three symmetry/amplitude filters for interfacial QSL-SC Kondo couplings."
---
## Executive Summary and Epistemic Scope

Strong-coupling Mott physics provides the microscopic bridge between real transition-metal crystals and the effective spin and heterostructure Hamiltonians studied in Kitaev spin-liquid (QSL) and superconductor (SC) platforms. Moving from an atomic $t_{2g}$ shell to a lattice spin model is a controlled sequence of Hilbert-space projections, each changing the retained degrees of freedom and requiring explicit operator matching.

This self-contained preparation document establishes four pillars and marks every claim with explicit epistemic tags (`[PROVED]`, `[EXACT ORACLE]`, `[EXACT ED]`, `[PERTURBATIVE O(J_K^2)]` / `[PERTURBATIVE]`, `[VARIATIONAL-BOUND]`, `[UNPROJECTED-MF]`, `[LITERATURE]`, and `[OPEN / CONJECTURE]`):

1. **Intralayer $t_{2g}^5$ spin-$1/2$ superexchange (`[PROVED]` + `[EXACT ORACLE]`):** Exact two-hole $d^4$ Hubbard-Kanamori multiplet projectors ($L = 1, 2, 0$) generate the full $(J, K, \Gamma, \Gamma')$ tensor, satisfy the universal scalar-bias scaling law and $\mathrm{SO}(3) \to D_2$ Null-Dzyaloshinskii-Moriya (DM) theorem, and receive large fourth-order $66$-state finite-spin-orbit corrections via neutral $j_{\mathrm{eff}} = 3/2$ intermediate states.
2. **Dressed charge density, physical-hopping ($g = 1$) bounds, and ring exchange (`[PROVED]` + `[EXACT ORACLE]`):** Same-gauge Schrieffer-Wolff transformation produces the spin-dependent charge-density shadow $\delta\bar{N}_i^{\mathrm{eff}}$ and $\mathbb{Z}_2$ vortex electric quadrupole, exposes $j_{\mathrm{eff}} = 3/2$ intruder crossings and open-wedge $\mathcal{O}(t_{\mathrm{NN}}^4)$ artifacts on $816$-state triangles, and separates the commuting outward plaquette flux $W_p^{\mathrm{true}}$ ($< 0.02\%$ of sixth-order winding weight on a $924$-state Kramers hexagon) from multiorbital $t_{2g}$ physics.
3. **Intralayer $t_{2g}^1$ spin-$3/2$ quartets and $\mathrm{Ba}_2\mathrm{MgReO}_6$ (`[PROVED]` + `[EXACT ORACLE]` + `[LITERATURE]` + `[OPEN / CONJECTURE]`):** In the isomorphic $66$-state Fock space, the $j_{\mathrm{eff}} = 3/2$ quartet cancels the bare magnetic dipole ($P(2\mathbf{S} - \mathbf{l})P = \mathbf{0}$) and activates $1 + 3 + 5 + 7$ multipoles. Ideal edge-sharing orbital-swap hopping produces a twisted $\mathrm{SU}(4)$ permutation where metal Hund coupling $0 < J_H < U/3$ leaves a rival channel stronger than the target de Farias quadrupole $O_i^{xy} O_j^{xy}$ by $10 J_H^2 t^2 / D$, while $\mathrm{Ba}_2\mathrm{MgReO}_6$ demonstrates experimentally how dynamic Jahn-Teller lattice modes compete with electronic multipolar exchange.
4. **Interlayer Mott-SC Kondo coupling (`[PROVED]` symmetry filters + `[OPEN / CONJECTURE]` microscopic derivation):** In contrast to the mature intralayer $d^5$ and $d^1$ derivations above, the **interlayer Mott-SC Schrieffer-Wolff derivation is currently an analytical symmetry and charge-elimination framework** rather than a completed material calculation. We formulate the three independent filters---symmetry permission, microscopic amplitude from $H_V$, and conserved-sector compatibility with Kitaev link operators---and separate dipolar $H_K = +2J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$ from fine-tuned octupolar $T_j^{xyz}$ channels.

---

## 1. Conventions and Canonical Notation

We work in natural units $\hbar = k_B = 1$ unless explicit electron-volt ($\mathrm{eV}$) or milli-electron-volt ($\mathrm{meV}$) scales are stated for microscopic parameters.

- **Microscopic bond convention vs. lattice Pauli units:** Intralayer microscopic superexchange is quoted in the canonical spin-$1/2$ bond Hamiltonian
  $$
  H_{\mathrm{bond}} = \mathbf{S}_i^T \mathbf{J}_\gamma \mathbf{S}_j, \qquad S_i^a = \frac{1}{2}\sigma_i^a \quad (a \in \{x,y,z\}).
  $$
  Converting to the lattice Pauli-unit convention $H_{\mathrm{KSL}} = \sum_{\langle ij\rangle_\gamma} \boldsymbol{\sigma}_i^T \mathbf{J}_\gamma^{\mathrm{Pauli}} \boldsymbol{\sigma}_j$ rescales every bilinear exchange matrix by $\mathbf{J}_\gamma^{\mathrm{Pauli}} = \mathbf{J}_\gamma / 4$. In the baseline ferromagnetic Kitaev lattice convention, $K_{\mathrm{Pauli}} = -1$ ($K_0 = |K_{\mathrm{Pauli}}| = 1$, so $K_{\mathrm{spin}} = 4 K_{\mathrm{Pauli}} = -4$), three-spin chiral coupling obeys $\kappa_{\mathrm{spin}} = 8 \kappa_{\mathrm{Pauli}}$, and the bulk single-particle chiral gap at the Dirac cone is $\Delta_{\mathrm{sp}} = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$.
- **Canonical Majorana partons:** When representing spin-$1/2$ operators on site $i$, we use the four Hermitian site Majoranas $\gamma_i^\mu$ ($\\mu \\in \{0, x, y, z\}$) obeying $\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$ (corresponding to Kitaev 2006's $(c_i, b_i^x, b_i^y, b_i^z)$, sometimes denoted $c_i^\mu$ in legacy drafts), with physical gauge projection $D_i = \gamma_i^x \gamma_i^y \gamma_i^z \gamma_i^0 = +1$ and $\sigma_i^a = \mathrm{i}\gamma_i^a \gamma_i^0$.
- **Interlayer Kondo convention:** For spin-$1/2$ layers coupled to conduction electrons $f_{j\sigma}$ with spin $\mathbf{s}_j = \frac{1}{2} f_j^\dagger \boldsymbol{\tau} f_j$ ($\tau^a$ Pauli matrices in electron spin space), the canonical antiferromagnetic ($J_K > 0$) Kondo exchange is
  $$
  H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j.
  $$
- **Internal classification labels:** Where comparisons contrast dipolar spin-$1/2$ bilayers against fine-tuned quadrupolar spin-$3/2$ bilayers, `Class I` ($S = 1/2$) and `Class II` ($j_{\mathrm{eff}} = 3/2$ quadrupolar) are flagged as internal program labels.

---

## 2. Intralayer $t_{2g}^5$ Spin-$1/2$: Hubbard-Kanamori to Kitaev-Heisenberg-Gamma

### 2.1 Octahedral $T$-$P$ Isomorphism and $d^4$ Multiplet Projectors (`[PROVED]`)

Inside an ideal edge-sharing ligand octahedron (relevant to $\alpha\text{-}\mathrm{RuCl}_3$ and $\mathrm{Na}_2\mathrm{IrO}_3$), the three $t_{2g}$ orbitals $(yz, xz, xy)$ form an effective $l_{\mathrm{eff}} = 1$ representation whose orbital angular momentum obeys the $T$-$P$ isomorphism $\mathbf{L}_{t_{2g}} = -\mathbf{l}_{\mathrm{eff}}$. In the single-hole representation of $d^5$ ($t_{2g}^5$), on-site spin-orbit coupling takes the positive sign
$$
H_{\mathrm{SOC}} = +\lambda_{\mathrm{SOC}}\,\mathbf{S} \cdot \mathbf{l}_{\mathrm{eff}} \qquad (\lambda_{\mathrm{SOC}} > 0),
$$
which stabilizes the $j_{\mathrm{eff}} = 1/2$ Kramers doublet at energy $-\lambda_{\mathrm{SOC}}$ below the $j_{\mathrm{eff}} = 3/2$ quartet at $+\lambda_{\mathrm{SOC}}/2$, separated by $\Delta_{\mathrm{SOC}} = \frac{3}{2}\lambda_{\mathrm{SOC}}$.

A virtual electron hop between neighboring sites $i$ and $j$ produces a two-hole $d^4$ intermediate state of dimension $\binom{6}{2} = 15$ on one ion. Under the rotationally invariant Hubbard-Kanamori interaction,
$$
V_{\mathrm{HK}} = \sum_i \left[\frac{U - 3J_H}{2}\bigl(\bar{N}_i - \mathbf{1}\bigr)^2 - 2J_H\,\mathbf{S}_i^2 - \frac{J_H}{2}\,\mathbf{L}_i^2\right],
$$
where $\bar{N}_i = \sum_{\alpha,\sigma} h_{i\alpha\sigma}^\dagger h_{i\alpha\sigma}$ counts $t_{2g}$ holes on site $i$, exact diagonalization partitions the $15$ two-hole states into three orthogonal multiplet projectors $P_{i,[L]}^{(2)}$ with exact excitation energies (`[PROVED]`):

- **$L = 1$ ($^3P$, $9$-fold Hund triplet):** $\Delta_1 = U - 3J_H$ (lowest charge-transfer intermediate).
- **$L = 2$ ($^1D$, $5$-fold singlet):** $\Delta_2 = U - J_H$.
- **$L = 0$ ($^1S$, $1$-fold singlet):** $\Delta_0 = U + 2J_H$.

### 2.2 Second-Order Multiplet Expansion and $(J, K, \Gamma, \Gamma')$ (`[PROVED]` + `[EXACT ORACLE]`)

Projecting virtual doublon-holon excursions onto the $j_{\mathrm{eff}} = 1/2$ manifold $P_0$ at second order in Schrieffer-Wolff perturbation theory yields
$$
H_{\mathrm{eff}}^{(2)} = -\sum_{\langle ij\rangle_\gamma}\sum_{L=0}^{2} \frac{1}{\Delta_L}\,P_0\,T_{-1}\Bigl(P_{i,[L]}^{(2)} + P_{j,[L]}^{(2)}\Bigr)T_1\,P_0.
$$
For a symmetry-allowed real symmetric $z$-bond hopping matrix parameterized by $(t_1, t_2, t_3, t_4)$---where $t_2$ is the $90^\circ$ ligand-mediated bridge, $t_1$ and $t_3$ are direct $d$-$d$ overlaps, and $t_4$ is trigonal distortion---exact symbolic contraction in `kitaev-derivation` (verified to $\le 1.04 \times 10^{-17}\text{ eV}$ against an independent $66$-state sparse Fock oracle) produces partial-fraction closed forms in terms of inverse multiplet gaps $R_L \equiv 1/\Delta_L$:
$$
\begin{aligned}
J &= \frac{4(2t_1 + t_3)^2}{27} R_0
  + \frac{4(2t_1^2 + 4t_1 t_3 - 3t_4^2)}{9} R_1
  + \frac{4(2t_1^2 - 4t_1 t_3 + 2t_3^2 + 9t_4^2)}{27} R_2, \\[4pt]
K &= \frac{4}{9}\Bigl((t_1 - t_3)^2 - 3t_2^2 + 3t_4^2\Bigr)\bigl(R_1 - R_2\bigr), \\[4pt]
\Gamma &= \frac{4}{9}\Bigl(2 t_2(t_1 - t_3) + 3t_4^2\Bigr)\bigl(R_1 - R_2\bigr),
\qquad
\Gamma' = \frac{4}{9}\,t_4\bigl(3t_2 - t_1 + t_3\bigr)\bigl(R_1 - R_2\bigr).
\end{aligned}
$$
In the ideal Jackeli-Khaliullin ligand-mediated limit ($t_1 = t_3 = t_4 = 0$), destructive interference cancels $J = \Gamma = \Gamma' = 0$ identically, leaving pure ferromagnetic Kitaev exchange driven by $R_1 - R_2 = 2J_H / [(U - 3J_H)(U - J_H)]$:
$$
K_{\mathrm{JK}} = -\frac{8 J_H t_2^2}{3(U - 3J_H)(U - J_H)} \qquad \Bigl(K_{\mathrm{JK}}^{\mathrm{Pauli}} = \frac{K_{\mathrm{JK}}}{4}\Bigr).
$$
Setting $J_H = 0$ collapses $R_1 = R_2$ and annihilates all three anisotropic couplings $(K, \Gamma, \Gamma')$ identically (`[PROVED]`, Jackeli and Khaliullin 2009; Rau, Lee, and Kee 2014).

### 2.3 Universal Scalar-Bias Law and $\mathrm{SO}(3) \to D_2$ Null-DM Theorem (`[PROVED]`)

Applying an electrostatic bond bias $H_E = \frac{\delta}{2}(\bar{N}_i - \bar{N}_j)$ ($\delta = \epsilon_i - \epsilon_j$, $|\delta| < \Delta_1$) shifts forward and backward intermediate excitation energies to $\Delta_L \pm \delta$, replacing $1/\Delta_L$ everywhere by the symmetrized denominator $R_L(\delta) = \Delta_L / (\Delta_L^2 - \delta^2)$. Because $K$, $\Gamma$, and $\Gamma'$ depend on the multiplet denominators **exclusively through the single difference $R_1(\delta) - R_2(\delta)$**, all three anisotropic exchanges obey the exact universal enhancement law (`[PROVED]`):
$$
\frac{K(\delta)}{K(0)} = \frac{\Gamma(\delta)}{\Gamma(0)} = \frac{\Gamma'(\delta)}{\Gamma'(0)}
= \frac{1 + \xi_1 \xi_2}{(1 - \xi_1^2)(1 - \xi_2^2)},
\qquad
\xi_L \equiv \frac{\delta}{\Delta_L}.
$$

Moreover, breaking bond inversion with $\delta \neq 0$ induces **strictly zero** antisymmetric Dzyaloshinskii-Moriya vector $\mathbf{D}(\delta) \cdot (\mathbf{S}_i \times \mathbf{S}_j)$ (`[PROVED]`, verified to $< 10^{-14}$ against the $66$-state Fock oracle):

- **$\mathrm{SO}(3) \to D_2$ Null-DM Selection Rule:** For any real symmetric orbital hopping matrix $\mathbf{T}_{ij} = \mathbf{T}_{ij}^T$ and arbitrary scalar bias $\delta$ with spherically symmetric Kanamori and SOC local terms, $\mathbf{D}(\delta) \equiv \mathbf{0}$ identically on every directed doublon channel.
- *Proof sketch:* Any real symmetric $\mathbf{T}_{ij}$ diagonalizes via a simultaneous $\mathrm{SO}(3)$ orbital-spin rotation $\mathbf{T}_{ij} = O \Lambda O^T$ leaving $V_{\mathrm{HK}}$ and $H_{\mathrm{SOC}}$ invariant. In that principal-axis frame, the dihedral $\pi$-rotations $C_{2x}, C_{2y}, C_{2z} \in D_2$ fix sites $i$ and $j$ (preserving $\delta$) while flipping off-diagonal spin bilinears $S_i^a S_j^b$ ($a \neq b$). Thus the exchange tensor is diagonal in the principal frame and strictly symmetric in the crystal frame; generating $\mathbf{D} \neq \mathbf{0}$ requires asymmetric hopping $\mathbf{T}_{ij} \neq \mathbf{T}_{ij}^T$ or non-commuting site crystal fields.

### 2.4 $34$-State Charge Projection vs. $66$-State Finite-SOC Fourth Order (`[EXACT ORACLE]`)

Textbook analytic formulas live inside a **$34$-state charge-denominator approximation** on a two-site bond: retaining the $4$-state $j_{\mathrm{eff}} = 1/2 \otimes 1/2$ ground manifold and $15 + 15$ doublon-holon states while neglecting SOC splittings inside $d^4$ and omitting the $32$ singly occupied neutral states involving $j_{\mathrm{eff}} = 3/2$ ($16$ in $\frac{1}{2} \otimes \frac{3}{2} \oplus \frac{3}{2} \otimes \frac{1}{2}$ and $16$ in $\frac{3}{2} \otimes \frac{3}{2}$). Validity of that truncation requires the scale window $t^2/U \ll \frac{3}{2}\lambda_{\mathrm{SOC}} \ll U - 3J_H$, not a literal $\lambda_{\mathrm{SOC}} \to \infty$ limit.

Retaining the full $\binom{12}{2} = 66$-state two-hole Fock space ($66 = 15 + 36 + 15$) with explicit $+\lambda_{\mathrm{SOC}} \mathbf{S}\cdot\mathbf{l}_{\mathrm{eff}}$ activates neutral $j_{\mathrm{eff}} = 3/2$ intermediates at fourth order in the Hermitian Bravyi-DiVincenzo-Loss (BDL) / Takahashi expansion (with $V_{PP} = 0$ on a two-site bond; Winter *et al.* 2016):
$$
H_{\mathrm{eff}}^{(4)} = -V_{PQ} R_Q V_{QQ} R_Q V_{QQ} R_Q V_{QP}
+ \frac{1}{2}\Bigl\{\bigl(V_{PQ} R_Q^2 V_{QP}\bigr),\,\bigl(V_{PQ} R_Q V_{QP}\bigr)\Bigr\},
$$
where $R_Q = Q(H_0 - E_0)^{-1} Q$ is the positive-definite reduced resolvent on $Q = \mathbf{1} - P_0$. Three-point Richardson extrapolation against non-perturbative BDL direct rotation confirms parity to $\le 7.80 \times 10^{-10}\text{ eV}$ (`[EXACT ORACLE]`):

| Parameter Set and Mode | $\lambda_{\mathrm{SOC}}$ ($\mathrm{eV}$) | $J_2$ ($\mathrm{meV}$) | $K_2$ ($\mathrm{meV}$) | $J_4$ ($\mathrm{meV}$) | $K_4$ ($\mathrm{meV}$) | Oracle Parity ($\mathrm{eV}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Pure $t_2 = 0.25$ ($U=4.0, J_H=0.6$, $34$-st) | -- | `0.0000` | `-13.3690` | -- | -- | `6.94e-18` (2nd) |
| Trigonal $t_4 = 0.04$ ($U=4.0, J_H=0.6$, $34$-st) | -- | `-1.8357` | `-10.1747` | -- | -- | `1.04e-17` (2nd) |
| $\alpha\text{-}\mathrm{RuCl}_3$ ref ($34$-st proj) | -- | `-2.4564` | `-1.9536` | `+0.1523` | `+0.1441` | `3.10e-11` (4th) |
| $\alpha\text{-}\mathrm{RuCl}_3$ ref ($66$-st finite SOC) | `0.15` | `-1.6988` | `-1.5881` | `-1.7968` | `+0.9718` | `7.80e-10` (4th) |
| $\mathrm{Na}_2\mathrm{IrO}_3$ ref ($34$-st proj) | -- | `-2.7211` | `-17.7825` | `+0.6860` | `+3.8582` | `3.15e-10` (4th) |
| $\mathrm{Na}_2\mathrm{IrO}_3$ ref ($66$-st finite SOC) | `0.40` | `+0.1397` | `-8.7021` | `-1.7869` | `-0.3449` | `9.14e-11` (4th) |

*(Parameters in $\mathrm{eV}$: `Trigonal t_4` uses $(t_1, t_2, t_3, t_4) = (0.05, 0.25, -0.15, 0.04)$; $\alpha\text{-}\mathrm{RuCl}_3$ ref uses $(U, J_H) = (3.0, 0.48)$ with $(0.05, 0.16, -0.19, -0.02)$; $\mathrm{Na}_2\mathrm{IrO}_3$ ref uses $(2.0, 0.30)$ with $(0.05, 0.25, -0.20, -0.01)$.)*

At $\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$ on $\alpha\text{-}\mathrm{RuCl}_3$, the fourth-order Heisenberg shift $J_4 = -1.7968\text{ meV}$ is driven almost entirely by the neutral $j_{\mathrm{eff}} = 3/2$ intermediate chain (`-1.8857 meV`) rather than folded wavefunction renormalization (`+0.0889 meV`), and $K_4 = +0.9718\text{ meV}$ splits into `+0.8811 meV` chain plus `+0.0907 meV` folded renormalization. On $\mathrm{Na}_2\mathrm{IrO}_3$ ($\lambda_{\mathrm{SOC}} = 0.40\text{ eV}$), this $j_{\mathrm{eff}} = 3/2$ chain reverses the sign of $J$ from `+0.1397 meV` at second order to `-1.6472 meV` at fourth order!

---

## 3. Dressed Charge Density, Physical-Hopping Validity, and Ring Exchange

### 3.1 Same-Gauge Dressed Charge Density and Vortex Electric Quadrupoles (`[PROVED]` + `[EXACT ORACLE]`)

Even inside a Mott insulator, virtual three-site hopping loops around a nearest-neighbor / next-nearest-neighbor (NN-NNN) triangle $(j, k, l)$---apex $l$, $x$-bond $(j, l)$, $y$-bond $(k, l)$, and NNN bridge $t_2'$ across $(j, k)$---induce a spin-dependent electrostatic charge shadow. Any low-energy observable must be dressed by the identical canonical Schrieffer-Wolff unitary $U_{\mathrm{eff}} = e^{-S} P_0$ used to block-diagonalize $H_{\mathrm{eff}} = U_{\mathrm{eff}}^\dagger H U_{\mathrm{eff}}$:
$$
\delta\bar{N}_i^{\mathrm{eff}} \equiv P_0 e^S \bigl(\bar{N}_i - \mathbf{1}\bigr) e^{-S} P_0,
\qquad
\delta N_i^{\mathrm{elec,eff}} = -\delta\bar{N}_i^{\mathrm{eff}},
\qquad
\rho_i = +e\,\delta\bar{N}_i^{\mathrm{eff}} \;\; (e > 0).
$$
On the three-site triangle, the fixed three-hole Fock space has exact dimension $\binom{18}{3} = 816 = 216 + 540 + 60$ with an $8$-dimensional $P_0$ subspace (omitting the $208$ neutral $j_{\mathrm{eff}} = 3/2$ states yields the $608$-state charge-denominator subspace). Differentiating $H(\lambda) = H + \lambda(\bar{N}_i - \mathbf{1})$ proves two exact non-perturbative operator theorems (`[PROVED]`):
$$
\sum_{i \in \{j,k,l\}} \delta\bar{N}_i^{\mathrm{eff}} = 0 \quad (\text{exact charge neutrality}),
\qquad
\frac{\partial H_{\mathrm{eff}}}{\partial \lambda} = \delta\bar{N}_i^{\mathrm{eff}} + \bigl[A_\lambda,\, H_{\mathrm{eff}}\bigr],
$$
where $A_\lambda \equiv (\partial_\lambda U_{\mathrm{eff}}^\dagger) U_{\mathrm{eff}}$. Because $H_{\mathrm{eff}}$ and $A_\lambda$ both start at $\mathcal{O}(t^2)$, their commutator $[A_\lambda, H_{\mathrm{eff}}]$ vanishes through $\mathcal{O}(t^3)$---explaining why third-order dressed charge contracts the exact same $12$ oriented three-hop paths as $H_{\mathrm{eff}}^{(3)}$, whereas at physical hopping $g = 1$ on the $816$-state non-perturbative BDL oracle $\|[A_{\epsilon_l}, H_{\mathrm{eff}}]\|_{\max} \approx 8.49 \times 10^{-6}$ becomes nonzero while the full identity holds to `5.7e-11`.

Unified $12$-path Baker-Campbell-Hausdorff contraction matches the $816$-state Fock oracle to `6.94e-18` and reconciles published formulas cleanly:
- **Pereira and Egger (2020):** On the unbiased pure-$t_2$ triangle ($U = 2.4\text{ eV}, J_H = 0.4\text{ eV}, t_2 = 0.16\text{ eV}, t_2' = +60\text{ meV}$), $\delta N_l^{\mathrm{elec},(3)}$ matches all nine spin-bilinear Pauli coefficients of Eqs. (5)-(6) to `2.57e-19`.
- **Freitas, Bauer, Egger, and Pereira (*npj Quantum Materials* 2024):** With direct hoppings $(t_1, t_2, t_3) = (13, 160, -33)\text{ meV}$ and $t_2' = -60\text{ meV}$ ($U = 2.6\text{ eV}, J_H = 0.3\text{ eV}$), the printed coefficients equal $+\frac{1}{2}\mathcal{C}^{\mathrm{elec}} = -\frac{1}{2}\mathcal{C}^{\mathrm{hole}}$ across every channel (factor $\frac{1}{2}$ from ordered-pair $\sum_{j\neq k}$ summation). Around an isolated $\mathbb{Z}_2$ vortex ($W_p = -1$) in an extended $J\text{-}K\text{-}\Gamma\text{-}\Gamma'$ lattice, charge neutrality plus plaquette-center spatial inversion kills both net monopole charge and net electric dipole ($\mathbf{P}_v = \mathbf{0}$), leaving the **electric quadrupole tensor $Q_{\alpha\beta}(\mathbf{h})$** as the leading electrostatic signature.

### 3.2 Complex-$g$ Convergence, $j_{\mathrm{eff}} = 3/2$ Intruders, and $g = 1$ Triangle Bounds (`[EXACT ORACLE]`)

Tracking the adiabatic path $H(g) = H_0 + gV$ from the atomic limit ($g = 0$) to physical hopping ($g = 1$) separates Taylor parity at $g \to 0$ from actual convergence and level crossings (`[PROVED]` / `[EXACT ORACLE]`):
- **Sufficient BDL disk vs. complex branch points:** For bare gap $\Delta$, Bravyi-DiVincenzo-Loss (2011) guarantees convergence inside $R_{\mathrm{BDL}} = \Delta / (16 \|V\|_2)$. On the exact two-site Hubbard dimer ($U = 4\text{ eV}, t = 0.2\text{ eV}$), exact branch points sit at $g = \pm \mathrm{i} U/(4|t|) = \pm 5\mathrm{i}$ ($R_{\mathrm{exact}} = 5.0 = 8 R_{\mathrm{BDL}}$), proving $R_{\mathrm{BDL}} < 1$ does not force divergence.
- **Fail-closed intruder detection:** Monitoring the excited gap $\Delta_{\mathrm{next}}(g)$, canonical subspace overlap $\sigma_{\min}(P_0 P(g))$, and step continuity catches intruder crossings that endpoint checks miss. Dialing $\lambda_{\mathrm{SOC}} = 0.02\text{ eV}$ ($\Delta_{\mathrm{SOC}} = 30\text{ meV}$) on the $66$-state $\alpha\text{-}\mathrm{RuCl}_3$ bond triggers a neutral $j_{\mathrm{eff}} = 3/2$ intruder crossing before $g = 0.75$: at $g = 1$, the lowest-four gap looks open (`2.2076 meV`), yet $\sigma_{\min}(P_0 P(1)) \approx 1.06 \times 10^{-14}$ collapses to numerical singularity.
- **Physical-hopping ($g = 1$) accuracy on bonds vs. $816$-state triangles:**

| Finite-Cluster Benchmark | $R_{\mathrm{BDL}}$ | $\sigma_{\min}$ | Leading Error | Higher / Odd-$t_2'$ Error | Exact BDL ($g = 1$) Anchor |
| :--- | :---: | :---: | :---: | :---: | :--- |
| $\alpha\text{-}\mathrm{RuCl}_3$ bond ($66$-st, $\lambda=0.15$) | `0.0332` | `0.9833` | `21.58%` ($\mathcal{O}(t^2)$) | `2.04%` ($\mathcal{O}(t^4)$) | $J = -3.610$, $K = -0.312\text{ meV}$ |
| $\mathrm{Na}_2\mathrm{IrO}_3$ bond ($66$-st, $\lambda=0.40$) | `0.0624` | `0.9773` | `17.99%` ($\mathcal{O}(t^2)$) | `2.17%` ($\mathcal{O}(t^4)$) | $J = -1.494$, $K = -8.894\text{ meV}$ |
| Biased $\alpha\text{-}\mathrm{RuCl}_3$ triangle ($608$-st) | `0.1703` | `0.9884` | `5.51%` (raw $\delta\bar{N}$) | `10.09%` (odd-$t_2'$) | $\|\delta\bar{N}_l^{\mathrm{ex}}\|_2 = 2.12 \times 10^{-3}$ |
| Pereira-Egger triangle ($608$-st) | `0.1358` | `0.9781` | `131.53%` (raw) | `34.70%` (odd-$t_2'$) | $\|\delta\bar{N}_l^{\mathrm{ex}}\|_2 = 4.67 \times 10^{-4}$ |
| Freitas *et al.* triangle ($608$-st) | `0.1901` | `0.9889` | `79.01%` (raw) | `27.93%` (odd-$t_2'$) | $\|\delta\bar{N}_l^{\mathrm{ex}}\|_2 = 2.11 \times 10^{-4}$ |
| Freitas *et al.* triangle ($816$-st, $\lambda=0.15$) | `0.0206` | `0.9877` | `100.19%` (raw) | `96.04%` (odd-$t_2'$) | $\|\delta\bar{N}_l^{\mathrm{ex}}\|_2 = 2.83 \times 10^{-4}$ |

Two vital lessons follow (`[EXACT ORACLE]`): (i) whole-matrix convergence (`2.04%`) can hide large relative shifts on cancelling couplings ($K_{2+4} = -0.616\text{ meV}$ shifts to $K_{\mathrm{exact}} = -0.312\text{ meV}$, a `97.3%` relative shift on $K$ alone); and (ii) on open three-site triangles, coordination asymmetry ($z_l = 2$ vs. $z_{j,k} = 1$) creates an $\mathcal{O}(t_{\mathrm{NN}}^4)$ even-in-$t_2'$ artifact inflating raw errors to `79.0%--131.5%`, while antisymmetrizing under $t_2' \mapsto -t_2'$ restores exact $g^5$ residual scaling and exposes a `96.0%` fifth-order $j_{\mathrm{eff}} = 3/2$ renormalization at $\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$.

### 3.3 Segregated $924$-State Kramers Hexagon Ring Exchange (`[EXACT ORACLE]`)

A full six-site multiorbital $t_{2g}$ plaquette requires a $\binom{36}{6} = 1{,}947{,}792$-state Fock space and remains `[OPEN / CONJECTURE]`. On a segregated phenomenological two-mode single-band Kramers hexagon ($\binom{12}{6} = 924$ states) with assumed bond hopping $T_\gamma = t_{\mathrm{iso}}\mathbf{1}_2 + \mathrm{i} t_K \sigma^\gamma$, isolating odd-winding sixth-order ring processes via $H_{\mathrm{ring}}^{(6)} = \frac{1}{2}(H_{\mathrm{loop}}^{(6)}(0) - H_{\mathrm{loop}}^{(6)}(\pi))$ establishes three sharp diagnostics:

- **Outward vs. edge-axis $W_p$ commutation (`[PROVED]`):** Labeling hexagon edges $(0,1),\dots,(5,0)$ cyclically with Kitaev bond types $(x, y, z, x, y, z)$, the **outward (missing)** axis at each vertex defines the commuting plaquette flux $W_p^{\mathrm{true}} = \sigma_0^y \sigma_1^z \sigma_2^x \sigma_3^y \sigma_4^z \sigma_5^x$ ($\|[W_p^{\mathrm{true}}, \sigma_e^{\gamma_e}\sigma_{e+1}^{\gamma_e}]\|_F = 0$), whereas the edge-shifted cyclic string $W_p^{\mathrm{wrong}} = \sigma_0^x \sigma_1^y \sigma_2^z \sigma_3^x \sigma_4^y \sigma_5^z$ strictly anticommutes with every bond.
- **Tiny $W_p$ weight (`[EXACT ORACLE]`):** Across all $4^6 = 4{,}096$ Pauli strings (`2,080` active), $W_p^{\mathrm{true}}$ carries only **`0.01230%`** ($\mathrm{RuCl}_3$-scale, $c(W_p) = -3.357 \times 10^{-6}\text{ eV}$) to **`0.00194%`** ($\mathrm{Na}_2\mathrm{IrO}_3$-scale, $c(W_p) = -2.361 \times 10^{-6}\text{ eV}$) of $\|H_{\mathrm{ring}}^{(6)}\|_F^2$.
- **Strict phenomenological segregation (`[PROVED]`):** Direct one-particle Kramers projection of real symmetric $t_{2g}$ hopping gives $B^\dagger(\mathbf{1}_2 \otimes \mathbf{T}_\gamma) B = \frac{2t_1 + t_3}{3}\mathbf{1}_2$ (purely scalar, zero $\mathrm{i} t_K \sigma^\gamma$), so phenomenological Kramers-hexagon parameters must never be mixed into multiorbital $t_{2g}$ tables.

---

## 4. Intralayer $t_{2g}^1$ Spin-$3/2$: Spin-Orbit Quartets, Multipoles, and $\mathrm{Ba}_2\mathrm{MgReO}_6$

### 4.1 Quartet Projection, Vanishing Bare Dipole, and $1 + 3 + 5 + 7$ Basis (`[PROVED]`)

Moving to the left end of the $t_{2g}$ shell ($d^1$, one electron) reverses the sign of spin-orbit coupling relative to the hole case: $H_{\mathrm{SOC}} = -\lambda_{\mathrm{SOC}}\,\mathbf{l}\cdot\mathbf{S}$ ($\lambda_{\mathrm{SOC}} > 0$, physical orbital moment $\mathbf{L} = -\mathbf{l}$). The ground manifold is now the **$4$-state $j_{\mathrm{eff}} = 3/2$ quartet**, lying $\Delta_{\mathrm{SOC}} = \frac{3}{2}\lambda_{\mathrm{SOC}}$ below the $j_{\mathrm{eff}} = 1/2$ doublet.

Projecting through the $6 \times 4$ Clebsch-Gordan isometry $W$ ($W^\dagger W = \mathbf{1}_4$) yields a foundational cancellation (Chen, Pereira, and Balents 2010):
$$
P\,\mathbf{S}\,P = \frac{1}{3}\,\mathbf{j},
\qquad
P\,\mathbf{l}\,P = \frac{2}{3}\,\mathbf{j},
\qquad
P\bigl(2\mathbf{S} - \mathbf{l}\bigr)P = \mathbf{0}.
$$
Because the ideal-ion bare magnetic dipole $\mathbf{M} \propto 2\mathbf{S} - \mathbf{l}$ vanishes identically inside the quartet (until covalency or excited-state mixing restores a small moment), higher-rank multipoles govern low-energy physics. The $15$ traceless Hermitian generators of $\mathfrak{su}(4)$ decompose under the rotation Casimir into **$3$ dipoles ($k=1$), $5$ quadrupoles ($k=2$), and $7$ octupoles ($k=3$)**. The five normalized Cartesian quadrupoles
$$
O^{xy} = \frac{\{j_x, j_y\}}{\sqrt{3}}, \quad
O^{yz} = \frac{\{j_y, j_z\}}{\sqrt{3}}, \quad
O^{zx} = \frac{\{j_z, j_x\}}{\sqrt{3}}, \quad
O^{x^2-y^2} = \frac{j_x^2 - j_y^2}{\sqrt{3}}, \quad
O^{3z^2-r^2} = j_z^2 - \frac{5}{4}\mathbf{1}_4
$$
square to $\mathbf{1}_4$ and anticommute pairwise, while the $\Gamma_2$ cubic octupole $T^{xyz}$ is proportional to the symmetrized product $j_x j_y j_z$. Crucially, the two-electron $d^2$ Fock space on a bond has the exact same dimension $\binom{12}{2} = 66$ and identical $1 + 9 + 5$ Kanamori multiplets ($^1S, {}^3P, {}^1D$ at $U+2J_H$, $U-3J_H$, $U-J_H$) as $d^5$!

### 4.2 Fcc Chen-Pereira-Balents vs. Edge-Sharing Twisted $\mathrm{SU}(4)$ and Finite-$J_H$ Obstruction (`[PROVED]` + `[EXACT ORACLE]`)

1. **Corner-sharing fcc $d^1$ bond (Chen, Pereira, and Balents 2010):** On an $XY$-plane bond where only $xy$ hops with amplitude $t$, quartet projection gives $\tilde{n}_{xy} = \frac{3}{4}\mathbf{1}_4 - \frac{1}{3}j_z^2$ (rank 2) and $\tilde{S}_{xy}^a = c_a j_a - \frac{1}{3} j_z j_a j_z$ ($c_{x,y} = \frac{1}{4}, c_z = \frac{3}{4}$; rank $1 \oplus 3$). Eliminating the full $66$-state Kanamori charge block gives (`[PROVED]`, checked in SymPy and $66$-state Fock ED):
   $$
   \frac{H_{\mathrm{fcc}}^{(2)}}{t^2} = 4\left[\frac{1}{3(U + 2J_H)} + \frac{2}{3(U - J_H)}\right] A
   - \frac{\frac{3}{4}M + X}{U - 3J_H} - \frac{\frac{1}{4}M - X}{U - J_H},
   $$
   where $A = \tilde{\mathbf{S}}_{i,xy}\cdot\tilde{\mathbf{S}}_{j,xy} - \frac{1}{4}\tilde{n}_i \tilde{n}_j$ is strictly rank 1 with nonzero eigenvalue $-4/9$, $M = \tilde{n}_i(1-\tilde{n}_j) + (1-\tilde{n}_i)\tilde{n}_j$, and $X = \tilde{\mathbf{S}}_{i,xy}\cdot(\tilde{\mathbf{S}}_j - \tilde{\mathbf{S}}_{j,xy}) + (i \leftrightarrow j)$. Even at $J_H = 0$, the full dimer yields $(4A - M)t^2/U$ because singly active $xy$ sites can still hop virtually onto inactive neighbor orbitals. (Similarly, the $d^2$ Chen-Balents 2011 $j = 2$ quintet projection provides a distinct $d^2$ multipolar control, where direct projection warns of printed $d^2$ preprint coefficient discrepancies prior to the published erratum.)
2. **Edge-sharing $d^1$ honeycomb bonds (`[PROVED]` + `[EXACT ORACLE]`):** On a $z$-bond where ideal ligand-assisted hopping swaps $yz \leftrightarrow xz$ with spin conservation, quartet projection gives $W^\dagger T_\gamma W = \frac{t}{\sqrt{3}} L_\gamma$ ($L_\gamma^2 = \mathbf{1}_4$). Around an $xyzxyz$ hexagon, $L_x L_y L_z L_x L_y L_z = -\mathbf{1}_4$ (central $\pi$-flux of projected electronic hopping; Yamada, Oshikawa, and Jackeli 2018; Natori 2018). At $J_H = 0$, superexchange produces the twisted $\mathrm{SU}(4)$ swap
   $$
   H_{\mathrm{edge,quartet}}^{(2)}\bigl|_{J_H = 0} = \frac{2t^2}{3U}\Bigl[(\mathbf{1}_4 \otimes L_z)\operatorname{Swap}(\mathbf{1}_4 \otimes L_z^\dagger) - \mathbf{1}_{16}\Bigr],
   $$
   plus a one-body correction $-\frac{t^2}{U}[(\frac{2}{3}\mathbf{1}_4 - \tilde{n}_{i,xy}) + (\frac{2}{3}\mathbf{1}_4 - \tilde{n}_{j,xy})]$ in the full $66$-state space. Comparing this microscopic bond directly against the exactly solvable quadrupolar Kitaev model of de Farias *et al.* (2020)---whose $z$-bond couples $O^{xy} = -4 s^z \tau^y = -\sigma_s^z \sigma_\tau^y$ (with $L_z = -O^{xy}$ identically in the same physical axes)---exposes a sharp obstruction (`[PROVED]`):
   - At $J_H = 0$, $O_i^{xy} O_j^{xy}$ has amplitude $+t^2/(6U)$, degenerate in magnitude with $14$ other Pauli-product channels!
   - Turning on metal Hund coupling $0 < J_H < U/3$ splits the degeneracy with $D \equiv 6(U + 2J_H)(U - J_H)(U - 3J_H)$:
     $$
     \frac{C_{O^{xy}, O^{xy}}}{t^2} = \frac{U^2 + 3U J_H - 3J_H^2}{D},
     \qquad
     \frac{C_{\sigma_s^z \sigma_\tau^z,\, \sigma_s^z \sigma_\tau^z}}{t^2} = -\frac{U^2 + 3U J_H + 7J_H^2}{D}.
     $$
     Because both operators share identical trace norm ($\operatorname{Tr} O^2 = 4$), **the rival channel strictly exceeds the target quadrupole by $10 J_H^2 t^2 / D > 0$ across the entire physical Hund window $0 < J_H < U/3$**. Furthermore, all three Chen $XY$-bond matrices have zero trace against the de Farias bond operator in the same axes. Thus stabilizing a dominant de Farias quadrupolar Kitaev interaction microscopically requires additional direct $d$-$d$ overlaps, explicit ligand charge-transfer paths, or lattice symmetry lowering (`[OPEN / CONJECTURE]`).

### 4.3 Material Testbed: $\mathrm{Ba}_2\mathrm{MgReO}_6$ ($5d^1$) (`[LITERATURE]` + `[OPEN / CONJECTURE]`)

The cubic $5d^1$ ($\mathrm{Re}^{6+}$) fcc double perovskite $\mathrm{Ba}_2\mathrm{MgReO}_6$ benchmarks when a quartet-only electronic model suffices and when vibronic lattice coupling is essential (`[LITERATURE]`):
- **Two separated ordering transitions:** Synchrotron diffraction and resonant elastic X-ray scattering resolve a cubic-to-tetragonal quadrupolar transition at **$T_q \approx 33\text{ K}$** (staggered $x^2 - y^2$ quadrupolar order at wavevector $[001]$ coexisting with uniform $3z^2 - r^2$ order) well above canted antiferromagnetic order at **$T_m \approx 18\text{ K}$** (Hirai *et al.* 2020; Soh, Merkel *et al.* 2024).
- **Dynamic Jahn-Teller RIXS coupling:** Re $L_3$-edge RIXS shows strongly asymmetric, temperature-dependent spin-orbit excitation lineshapes explained by a dynamic Jahn-Teller vibronic model (Frontini *et al.* 2024), while elastic modeling (Fiore Mosca *et al.* 2024) shows lattice coupling selects the staggered $x^2 - y^2$ channel over competing uniform electronic instabilities. (A separate 2026 preprint, Huang *et al.*, uses one fitted elastic scale factor to match $T_q$ and obtains $T_m = 19.3\text{ K}$.) Material modeling must therefore separate electronic exchange, static tetragonal distortion, and dynamic spin-orbit-lattice coupling explicitly (`[OPEN / CONJECTURE]`).

---

## 5. Interlayer Mott-SC Kondo Coupling: Symmetry and Charge-Elimination Framework

### 5.1 Honest Scope Status (`[OPEN / CONJECTURE]`)

While intralayer $t_{2g}^5$ ($d^5$) and $t_{2g}^1$ ($d^1$) superexchange derivations above are backed by closed symbolic formulas and $66$-state/$816$-state Fock oracles, **the interlayer Mott-SC Schrieffer-Wolff derivation is currently an analytical symmetry and charge-elimination framework**, not yet a completed material-specific numerical calculation. Effective QSL-SC bilayer and lateral-junction models begin from a phenomenological Kondo coupling ($H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j$ for spin-$1/2$ or octupolar $T_j^{xyz} B_j$ for spin-$3/2$). Bridging an Anderson-Hubbard interface Hamiltonian
$$
H_V = \sum_{j,\alpha,\sigma} \bigl(V_{\alpha\sigma}\, d_{j\alpha\sigma}^\dagger f_{j\sigma} + \mathrm{H.c.}\bigr)
$$
between localized $t_{2g}$ Mott orbitals $d_{j\alpha\sigma}$ and itinerant SC electrons $f_{j\sigma}$ requires applying **three strictly independent filters** (`[PROVED]` structural separation):

1. **Filter 1 -- Symmetry permission:** Is $Q_\alpha B_\beta$ invariant under the actual interface point group (e.g. $C_{3v}$ / $C_s$ at an exposed surface), lattice translations, Hermiticity, and unbroken antiunitary symmetries ($\mathcal{T}$)?
2. **Filter 2 -- Microscopic amplitude:** Does virtual charge elimination
   $$
   H_\perp^{(2)} = -P T_\perp Q\,(Q H_0 Q - E_0)^{-1} Q T_\perp P
   $$
   across distinct Mott-Hubbard and charge-transfer denominators generate a nonzero coefficient $g_{\alpha\beta}$, and which competing channels (potential scattering, interfacial DM, dipolar exchange, quadrupolar/octupolar terms) appear simultaneously?
3. **Filter 3 -- Conserved-sector compatibility:** Does the generated operator commute with the fluxes and local integrals of a solvable parent model?

A term can pass Filter 1 and fail Filter 2 (zero orbital overlap) or fail Filter 3 (breaking flux integrability). Calling a term "symmetry-allowed" never proves that an exactly solvable sector survives!

### 5.2 Normal vs. Anomalous Electronic Bilinears and Dipolar vs. Multipolar Channels (`[PROVED]` + `[OPEN / CONJECTURE]`)

For conduction electron spinor $\psi_j = (f_{j\uparrow}, f_{j\downarrow})^T$, normal charge-conserving bilinears are $n_j = \psi_j^\dagger \mathbf{1}_2 \psi_j$ ($\mathcal{T}$-even) and $\mathbf{s}_j = \frac{1}{2}\psi_j^\dagger \boldsymbol{\tau} \psi_j$ ($\mathcal{T}$-odd), whereas pair bilinears $\psi_j^T M \psi_j$ carry charge $2e$ (requiring $M = -M^T$ for identical on-site orbitals, or interorbital/intersite structure). In a Bogoliubov-de Gennes (BdG) Nambu basis $\Psi_j$ with particle-hole Pauli matrices $\rho^a$, a bilinear containing $\rho^y$ explicitly breaks $U(1)$ charge conservation and is physically allowed only in the superconducting state:

- **Spin-$1/2$ dipolar Kondo ($t_{2g}^5$):** Because the $j_{\mathrm{eff}} = 1/2$ Kramers doublet carries a $\mathcal{T}$-odd dipole $\mathbf{S}_j$ ($k = 1$), second-order interlayer Schrieffer-Wolff tunneling generates normal dipolar Kondo exchange $H_K = +J_K^{ab} S_j^a s_j^b$ (plus direct potential scattering and symmetry-allowed Rashba/DM terms when surface inversion is broken). Crucially, every component $\sigma_j^a = 2S_j^a$ anticommutes with two adjacent Kitaev link operators $\hat{u}_{jk}^b$ ($\max\|[\sigma_j^a, \hat{u}_{jk}^b]\| = 2$), **failing Filter 3** on a 2D Kitaev bulk and driving flux-flipping dynamics ($+J_K/2$ inter-flux matrix elements).
- **Spin-$3/2$ quadrupolar/octupolar Kondo ($t_{2g}^1$):** Because the ideal $j_{\mathrm{eff}} = 3/2$ quartet has vanishing bare magnetic dipole ($P(2\mathbf{S}-\mathbf{l})P = \mathbf{0}$) and carries $\mathcal{T}$-even quadrupoles plus $\mathcal{T}$-odd octupoles, a $\mathcal{T}$-invariant interface can couple the $\Gamma_2$ octupole $T_j^{xyz}$ to a $\mathcal{T}$-odd electron bilinear. Specifically, the solvable de Farias coupling (de Farias *et al.* 2020) uses $-\mathrm{i}\zeta_j^1 \zeta_j^2 = \frac{1}{2}\Psi_j^\dagger(\sigma^y - \rho^y)\Psi_j$, which is $\mathcal{T}$-odd and **already mixes normal spin density ($\sigma^y$) with charge-$2e$ anomalous pairing ($-\rho^y$)**. Because $T_j^{xyz} = -\Gamma_j^4 \Gamma_j^5$ commutes strictly with all bond links $\hat{u}_{ij}$ ($\|[T_j^{xyz}, \hat{u}_{ij}]\| = 0$), it passes Filter 3 on the $\mathbb{Z}_2$ flux sector---yet smooth $U(1)$ phase winding $\phi(\mathbf{r}) \notin \{0, \pi\}$ mixes the on-site parity $\hat{v}_j$, and whether realistic $H_V$ overlaps make octupolar exchange dominate over covalency-restored dipolar or quadrupolar channels remains an explicit `[OPEN / CONJECTURE]` target.

---

## 6. Authoritative Source Files and References


### Primary Literature
- Jackeli, G., and Khaliullin, G. (2009), *Phys. Rev. Lett.* **102**, 017205.
- Chen, G., Pereira, R., and Balents, L. (2010), *Phys. Rev. B* **82**, 174440; Chen, G., and Balents, L. (2011), *Phys. Rev. B* **84**, 094420.
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Ann. Phys.* **326**, 2793-2826.
- Rau, J. G., Lee, E. K.-H., and Kee, H.-Y. (2014), *Phys. Rev. Lett.* **112**, 077204.
- Winter, S. M., Li, Y., Jeschke, H. O., and Valenti, R. (2016), *Phys. Rev. B* **93**, 214431.
- Yamada, M. G., Oshikawa, M., and Jackeli, G. (2018), *Phys. Rev. Lett.* **121**, 097201; Natori, W. M. H. (2018), PhD thesis, USP.
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Phys. Rev. B* **102**, 075110.
- Pereira, R. G., and Egger, R. (2020), *Phys. Rev. Lett.* **125**, 227202; Freitas, L. R. D., Bauer, T., Egger, R., and Pereira, R. G. (2024), *npj Quantum Materials* **9**, 33.
- Hirai, D. *et al.* (2020), *Phys. Rev. Research* **2**, 022063(R); Soh, J.-R., Merkel, M. E. *et al.* (2024), *Nat. Commun.* **15**, 10383; Frontini, F. I. *et al.* (2024), *Phys. Rev. Lett.* **133**, 036501.

## Code and Further Reading

- Companion public course curriculum: [Kitaev QSL + Superconductor Track](../../seminars/qsl-superconductor/qsl-sc-problem-statement-and-geometries.html) and [Microscopic Derivations & Materials Track](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html).
- Related published bilayer essays: [Phenomenology, Spin-Bundle EFT, and Physical Projection](kslsc-phenomenology-eft-and-projection-foundation.html) and [Gutzwiller Projection, Jastrow Repair, and Lehmann Benchmarks](kslsc-projection-jastrow-and-wick-benchmarks.html).

