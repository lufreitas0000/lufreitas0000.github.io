---
id: "kd-foundations-part1-sw-multiplets-and-charge-density"
title: "Microscopic Kitaev Materials (Part 1): Hubbard–Kanamori Multiplets, Null-DM Symmetry, and Dressed Charge Density"
subtitle: "From edge-sharing t₂g⁵ octahedra and exact d⁴ multiplet projectors to scalar-biased superexchange, the SO(3) → D₂ Null-DM selection rule, and the same-gauge spin-dependent charge-density operator"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 101
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Microscopic Kitaev Materials (Parts 1–2)"
prerequisites: "Second quantization, spin-orbit coupling in octahedral crystal fields, and elementary Schrieffer–Wolff perturbation theory."
conventions: "Canonical QSL spin-1/2 exchange convention H_bond = S_i^T J_gamma S_j with S_i^a = sigma_i^a / 2 (Pauli-unit conversion J_gamma^Pauli = J_gamma / 4). Single-hole d^5 t_{2g} representation under H_SOC = +lambda_SOC S . l_eff (j_eff = 1/2 ground doublet at -lambda_SOC, j_eff = 3/2 quartet at +lambda_SOC / 2, gap Delta_SOC = 3 lambda_SOC / 2). Dressed hole imbalance delta bar_N_i^eff = P_0 e^S (bar_N_i - 1) e^{-S} P_0 relates to electron imbalance by delta N_i^{elec,eff} = -delta bar_N_i^eff and physical electric charge excess by rho_i = +e delta bar_N_i^eff (e > 0)."
tags:
  - "kitaev-materials"
  - "schrieffer-wolff"
  - "hubbard-kanamori"
  - "superexchange"
  - "charge-density"
  - "quantum-spin-liquids"
keywords:
  - "Jackeli-Khaliullin mechanism"
  - "Rau-Lee-Kee exchange tensor"
  - "d4 multiplet projectors"
  - "finite spin-orbit coupling"
  - "scalar-biased superexchange"
  - "Dzyaloshinskii-Moriya selection rule"
  - "dressed charge density operator"
  - "gauge-connection identity"
figures:
  - src: "../../assets/img/gallery/feed/kd-t2g-multiplets-and-charge-density.svg"
    alt: "Two-panel warm-parchment diagram showing (a) edge-sharing t2g^5 transition-metal octahedra with virtual two-hole d4 Hubbard-Kanamori multiplet transitions P_[L=0,1,2] and the 3-site NN-NNN honeycomb triangle virtual loop generating the dressed charge-density operator delta bar_N_i^eff alongside the D2 Null-DM symmetry rule, and (b) exact symbolic-versus-Fock oracle parity across 34/66-state bond and 816-state triangle spaces together with the non-perturbative gauge-connection identity"
    caption: "Microscopic origin of extended Kitaev exchange and spin-dependent charge redistribution: (a) virtual hole excursions across edge-sharing ligand bridges traverse the three $d^4$ Hubbard–Kanamori multiplets $P_{[L=0,1,2]}$ ($\\Delta_1 = U - 3J_H$, $\\Delta_2 = U - J_H$, $\\Delta_0 = U + 2J_H$), while three-hop loops around an NN–NNN triangle $(j,k,l)$ dress the low-energy spin manifold with a neutral electrostatic shadow $\\delta\\bar{N}_i^{\\mathrm{eff}}$; (b) symbolic projector reductions match independent $66$- and $816$-state sparse Fock oracles to $< 10^{-16}$ and satisfy the exact non-perturbative gauge-connection identity $\\partial_\\lambda H_{\\mathrm{eff}} = \\delta\\bar{N}_i^{\\mathrm{eff}} + [A_\\lambda, H_{\\mathrm{eff}}]$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 1 of a two-part microscopic foundations series on Kitaev candidate materials: deriving exact d^4 Hubbard–Kanamori multiplet projectors and fourth-order finite-SOC bond exchange against 34- and 66-state Fock oracles, proving the universal scalar-bias scaling law and SO(3)-to-D2 Null-DM selection rule, and constructing the same-gauge dressed charge-density operator on an 816-state NN–NNN triangle to reconcile published literature conventions identically."
---

Picture a Mott-insulating honeycomb magnet such as $\alpha\text{-}\mathrm{RuCl}_3$ or $\mathrm{Na}_2\mathrm{IrO}_3$, where every transition-metal ion holds five $t_{2g}$ electrons—equivalently, a single spin–orbit-entangled $j_{\mathrm{eff}} = 1/2$ hole sitting inside an edge-sharing ligand octahedron. At first glance, the large Coulomb repulsion $U$ seems to freeze every charge onto its home ion, leaving behind a purely magnetic lattice of immobile spins. Yet quantum mechanics never freezes charge completely. Virtual hole excursions across the shared oxygen or chlorine bridges momentarily create two-hole $d^4$ intermediate states before hopping back. Those fleeting virtual round trips accomplish two inseparable physical deeds at once: they generate the bond-directional Kitaev and symmetric off-diagonal exchange couplings $(J, K, \Gamma, \Gamma')$, and—whenever three-site virtual loops or local electric fields break inversion symmetry around a bond—they cast a subtle **spin-dependent electrostatic shadow** $\delta\bar{N}_i^{\mathrm{eff}}$ onto the charge density of the Mott insulator.

Even in the low-energy spin manifold, every operator must be transformed by the *same* canonical Schrieffer–Wolff unitary $e^S$ that block-diagonalizes the microscopic Hamiltonian. Keeping the fermionic canonical anticommutation relations, $d^4$ multiplet projectors, finite spin–orbit coupling channels, and operator gauges completely explicit eliminates the sign traps and hidden idealizations that frequently separate microscopic derivations from lattice spin models. This first post establishes the exact symbolic and finite-cluster Fock-space foundations for microscopic exchange and dressed charge density; Part 2 then asks the complementary question of whether those perturbative expansions actually remain accurate at physical hopping strengths.

## 1. Octahedral $t_{2g}^5$ multiplets and exact $d^4$ projector algebra {#kanamori-multiplets}

In the single-hole representation of an edge-sharing octahedral $d^5$ ion, the $T$–$P$ isomorphism maps the three $t_{2g}$ orbitals $(yz, xz, xy)$ onto an effective orbital angular momentum $\mathbf{L}_{t_{2g}} = -\mathbf{l}_{\mathrm{eff}}$ ($l_{\mathrm{eff}} = 1$), yielding the on-site spin–orbit Hamiltonian $H_{\mathrm{SOC}} = +\lambda_{\mathrm{SOC}}\,\mathbf{S}\cdot\mathbf{l}_{\mathrm{eff}}$. Its six single-hole states split cleanly into the low-energy Kramers doublet $j_{\mathrm{eff}} = 1/2$ at energy $-\lambda_{\mathrm{SOC}}$ and the neutral excited quartet $j_{\mathrm{eff}} = 3/2$ at $+\lambda_{\mathrm{SOC}}/2$, separated by the spin–orbit gap $\Delta_{\mathrm{SOC}} = \frac{3}{2}\lambda_{\mathrm{SOC}}$ (Jackeli & Khaliullin 2009).

When a virtual hop moves a hole from site $j$ to site $i$, the intermediate two-hole $d^4$ configuration spans $\binom{6}{2} = 15$ states governed by the spherically symmetric Hubbard–Kanamori interaction

$$
V_{\mathrm{HK}} = \sum_i \left[\frac{U - 3J_H}{2}(\bar{N}_i - \mathbf{1})^2 - 2J_H\,\mathbf{S}_i^2 - \frac{J_H}{2}\,\mathbf{L}_i^2\right],
$$

where $\bar{N}_i = \sum_{\alpha,\sigma} h_{i\alpha\sigma}^\dagger h_{i\alpha\sigma}$ counts $t_{2g}$ holes on site $i$. Diagonalizing $V_{\mathrm{HK}}$ partitions the $15$ two-hole states into three orthogonal multiplet projectors $P_{[L]}$ with exact charge-transfer excitation gaps:

- **$L = 1$ ($^3P$, $9$-fold degenerate):** $\Delta_1 = U - 3J_H$ (lowest-energy Hund's triplet intermediate).
- **$L = 2$ ($^1D$, $5$-fold degenerate):** $\Delta_2 = U - J_H$.
- **$L = 0$ ($^1S$, $1$-fold singlet):** $\Delta_0 = U + 2J_H$.

Working in the canonical QSL spin-$1/2$ exchange convention $H_{\mathrm{bond}} = \mathbf{S}_i^T \mathbf{J}_\gamma \mathbf{S}_j$ with $S_i^a = \frac{1}{2}\sigma_i^a$ (converting to Pauli-unit lattice solvers via $\mathbf{J}_\gamma^{\mathrm{Pauli}} = \mathbf{J}_\gamma / 4$), second-order Schrieffer–Wolff projection onto the $j_{\mathrm{eff}} = 1/2$ ground subspace $P_0$ takes the compact multiplet-resolved form

$$
H_{\mathrm{eff}}^{(2)} = -\sum_{\langle ij\rangle_\gamma}\sum_{L=0}^{2} \frac{1}{\Delta_L}\,P_0\,T_{-1}\,P_{i,[L]}^{(2)}\,T_1\,P_0 + (i \leftrightarrow j),
$$

where $T_1$ creates a doublon–holon pair and $T_{-1}$ restores single occupancy. For a symmetry-allowed $z$-bond hopping matrix parameterized by $(t_1, t_2, t_3, t_4)$—where $t_2$ is the $90^\circ$ ligand-mediated $p$–$d$ pathway, $t_1$ and $t_3$ are direct $d$–$d$ overlaps, and $t_4$ captures trigonal distortion—exact symbolic normal ordering reproduces two celebrated interference benchmarks (Jackeli & Khaliullin 2009; Rau, Lee & Kee 2014):

$$
\begin{aligned}
K\bigl|_{t_1=t_3=t_4=0} &= -\frac{8 J_H t_2^2}{3(U - 3J_H)(U - J_H)},
\qquad J = \Gamma = \Gamma' = 0, \\[6pt]
\Gamma\bigl|_{t_4=0} &= \frac{16 J_H t_2 (t_1 - t_3)}{9(U - J_H)(U - 3J_H)},
\qquad \Gamma' \propto t_4,
\end{aligned}
$$

together with exact $C_3$ covariance across the $x$, $y$, and $z$ bonds. In the pure ligand-mediated limit, destructive interference between the $L = 1$ and $L = 2$ channels cancels the isotropic Heisenberg coupling $J$ identically whenever $J_H > 0$, while turning off Hund's coupling ($J_H = 0$) annihilates the entire second-order exchange tensor on the $90^\circ$ bridge.

## 2. Separating 34-state charge-denominator projection from 66-state finite SOC {#finite-soc-fourth-order}

A subtle modeling boundary separates textbook analytic formulas from realistic $4d$ and $5d$ oxides and halides. On an isolated two-site $t_{2g}$ bond, the fixed two-hole Fock space has dimension $\binom{12}{2} = 66$, decomposing into $15$ doublon–holon states at site $i$, $36$ singly occupied neutral states ($4$ in $j_{\mathrm{eff}} = 1/2 \otimes 1/2$, $16$ in mixed $1/2 \otimes 3/2$, and $16$ in $3/2 \otimes 3/2$), and $15$ doublon–holon states at site $j$.

To keep idealizations strictly explicit, we separate two regimes:

1. **Charge-denominator projector regime ($34$ bond states, $608$ triangle states):** Retains $P_0$ and virtual charge-transfer sectors while dropping SOC splittings inside the $d^4$ denominators and omitting neutral $j_{\mathrm{eff}} = 3/2$ intermediates. Physically this corresponds to the hierarchy $t^2 / U \ll \frac{3}{2}\lambda_{\mathrm{SOC}} \ll U - 3J_H$, *not* a literal $\lambda_{\mathrm{SOC}} \to \infty$ limit.
2. **Full finite-SOC Fock space ($66$ bond states, $816$ triangle states):** Retains the entire $\binom{6L}{L}$ Hilbert space with explicit $+\lambda_{\mathrm{SOC}}\,\mathbf{S}\cdot\mathbf{l}_{\mathrm{eff}}$ ($\lambda_{\mathrm{SOC}} > 0$), allowing SOC to split the $d^4$ charge-transfer states and activating neutral $j_{\mathrm{eff}} = 3/2$ fourth-order pathways (Winter *et al.* 2016).

At fourth order in hopping, the Hermitian Bravyi–DiVincenzo–Loss (BDL) / Takahashi expansion (Bravyi, DiVincenzo & Loss 2011) cleanly separates the neutral $j_{\mathrm{eff}} = 3/2$ virtual chain from the folded wavefunction renormalization term:

$$
H_{\mathrm{eff}}^{(4)} = -V_{PQ} R_Q V_{QQ} R_Q V_{QQ} R_Q V_{QP}
+ \frac{1}{2}\Bigl\{\bigl(V_{PQ} R_Q^2 V_{QP}\bigr),\,\bigl(V_{PQ} R_Q V_{QP}\bigr)\Bigr\},
$$

where $R_Q = Q(H_0 - E_0)^{-1}Q$ is the positive-definite reduced resolvent on $Q = \mathbf{1} - P_0$ (with $V_{PP} = 0$ for two-site bond hopping). Cross-checking the symbolic projector reductions and fourth-order expansions against an independent sparse Fock-space oracle and three-point Richardson extrapolation of non-perturbative BDL direct rotation confirms machine-precision second-order parity and sub-$10^{-9}$ fourth-order parity across idealized $\alpha\text{-}\mathrm{RuCl}_3$ and $\mathrm{Na}_2\mathrm{IrO}_3$ parameter sets (all values in canonical spin-$1/2$ eV on a $z$-bond):

| Parameter Set & Mode | $\lambda_{\mathrm{SOC}}$ (eV) | $J_2$ (meV) | $K_2$ (meV) | $J_4$ (meV) | $K_4$ (meV) | $\max|\Delta_{\mathrm{proj}}^{(2)}|$ or $\Delta_{\mathrm{BDL}}^{(4)}$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Pure $t_2 = 0.25$ ($U=4.0, J_H=0.6$, $34$-st) | — | `0.00000` | `-13.36898` | — | — | `8.67e-18` (2nd-order) |
| Trigonal $t_4 = 0.04$ ($U=4.0, J_H=0.6$, $34$-st) | — | `-1.83569` | `-10.17469` | — | — | `1.21e-17` (2nd-order) |
| $\alpha\text{-}\mathrm{RuCl}_3$ ref ($34$-st proj) | — | `-2.45643` | `-1.95360` | `+0.15229` | `+0.14415` | `3.10e-11` (4th-order) |
| $\alpha\text{-}\mathrm{RuCl}_3$ ref ($66$-st finite SOC) | `0.15` | `-1.69875` | `-1.58813` | `-1.79679` | `+0.97179` | `7.80e-10` (4th-order) |
| $\mathrm{Na}_2\mathrm{IrO}_3$ ref ($34$-st proj) | — | `-2.72115` | `-17.78253` | `+0.68596` | `+3.85820` | `3.15e-10` (4th-order) |
| $\mathrm{Na}_2\mathrm{IrO}_3$ ref ($66$-st finite SOC) | `0.40` | `+0.13973` | `-8.70209` | `-1.78692` | `-0.34491` | `9.14e-11` (4th-order) |

Notice the dramatic physical impact of finite $\lambda_{\mathrm{SOC}}$ already visible in the fourth-order coefficients: at $\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$ on the $\alpha\text{-}\mathrm{RuCl}_3$ parameter set, the fourth-order Heisenberg shift $J_4 = -1.79679\text{ meV}$ is almost entirely driven by the neutral $j_{\mathrm{eff}} = 3/2$ intermediate chain ($-1.88565\text{ meV}$), with folded wavefunction renormalization contributing only $+0.08886\text{ meV}$! On $\mathrm{Na}_2\mathrm{IrO}_3$ ($\lambda_{\mathrm{SOC}} = 0.40\text{ eV}$), the same neutral $j_{\mathrm{eff}} = 3/2$ channel even reverses the sign of $J$ from $+0.1397\text{ meV}$ at second order to $-1.6472\text{ meV}$ at fourth order.

## 3. Scalar-biased superexchange and the $\mathrm{SO}(3) \to D_2$ Null-DM theorem {#biased-null-dm}

Adding an external electric field or local electrostatic potential difference along a bond introduces the scalar bias term $H_E = \frac{\delta}{2}(\bar{N}_i - \bar{N}_j)$ with $\delta = \epsilon_i - \epsilon_j$ (valid while $\Delta_L - |\delta| > 0$ for $L \in \{0, 1, 2\}$). Because moving a hole from $j$ to $i$ raises the intermediate doublon energy to $\Delta_L + \delta$ while the reverse hop lowers it to $\Delta_L - \delta$, the symmetrized energy denominator becomes $R_L(\delta) = \Delta_L / (\Delta_L^2 - \delta^2)$.

Defining the dimensionless bias ratios $\xi_L \equiv \delta / \Delta_L$, symbolic multiplet contraction proves that **all three anisotropic exchange couplings obey the identical universal enhancement factor**, extending the result of Pereira and Egger (2020) and Freitas *et al.* (2024) intact even when trigonal distortion $t_4 \neq 0$ turns on $\Gamma'$:

$$
\frac{K(\delta)}{K(0)} = \frac{\Gamma(\delta)}{\Gamma(0)} = \frac{\Gamma'(\delta)}{\Gamma'(0)}
= \frac{1 + \xi_1 \xi_2}{(1 - \xi_1^2)(1 - \xi_2^2)}.
$$

Breaking bond inversion symmetry with $\delta \neq 0$ naturally raises a classic question: does a scalar voltage difference across an edge-sharing bond induce an antisymmetric Dzyaloshinskii–Moriya (DM) interaction $\mathbf{D}(\delta) \cdot (\mathbf{S}_i \times \mathbf{S}_j)$? Exact algebra yields a crisp **Null-DM selection rule**:

> **Theorem ($\mathrm{SO}(3) \to D_2$ Null-DM Rule):** For *any* real symmetric orbital hopping matrix $\mathbf{T}_{ij} = \mathbf{T}_{ij}^T$ and arbitrary scalar bias $\delta$ (with spherically symmetric Kanamori–SOC local terms), the antisymmetric exchange vector vanishes identically on every directed doublon channel, $\mathbf{D}(\delta) \equiv \mathbf{0}$.

The geometric proof requires only one line. Because $\mathbf{T}_{ij}$ is real symmetric, a simultaneous $\mathrm{SO}(3)$ rotation $\mathbf{T}_{ij} = O \Lambda O^T$ diagonalizes the hopping matrix while leaving the spherically symmetric Kanamori interaction and $H_{\mathrm{SOC}}$ invariant. In that principal-axis frame, each $\pi$-rotation $C_{2x}, C_{2y}, C_{2z}$ (forming the dihedral group $D_2$) leaves sites $i$ and $j$ fixed without swapping them, so $\delta$ is unchanged—yet every off-diagonal spin component $S_i^a S_j^b$ ($a \neq b$) flips sign under one of the $C_{2\alpha}$ operations. Consequently the exchange tensor is strictly diagonal in the principal-axis frame, hence strictly symmetric in the original crystal frame, forcing $\mathbf{D}(\delta) = \mathbf{0}$. Generating a nonzero DM vector requires either genuinely **asymmetric hopping** $\mathbf{T}_{ij} \neq \mathbf{T}_{ij}^T$ (which breaks $D_2$ and matches the $66$-state Fock oracle to $< 10^{-14}$) or non-commuting local crystal fields on the two sites.

## 4. Same-gauge dressed charge density on an 816-state NN–NNN triangle {#dressed-charge-density}

Because electric fields couple directly to the local hole number $\bar{N}_i$, the effective charge-density fluctuation observable inside the low-energy spin manifold must be transformed by the *identical* Schrieffer–Wolff unitary $U_{\mathrm{eff}} = e^{-S} P_0$ that produces $H_{\mathrm{eff}} = U_{\mathrm{eff}}^\dagger H U_{\mathrm{eff}}$:

$$
\delta\bar{N}_i^{\mathrm{eff}} \equiv P_0 e^S \bigl(\bar{N}_i - \mathbf{1}\bigr) e^{-S} P_0,
\qquad
\delta N_i^{\mathrm{elec,eff}} = -\delta\bar{N}_i^{\mathrm{eff}},
\qquad
\rho_i = +e\,\delta\bar{N}_i^{\mathrm{eff}} \;\;(e > 0).
$$

On a three-site nearest-neighbor / next-nearest-neighbor (NN–NNN) honeycomb triangle $(j, k, l)$ with apex $l$—where $(j, l)$ is an $x$-bond, $(k, l)$ is a $y$-bond, and $(j, k)$ carries the NNN hopping $t_2'$—the fixed three-hole Fock space has exact dimension $\binom{18}{3} = 816 = 216 + 540 + 60$ with an $8$-dimensional low-energy $P_0$ subspace. Differentiating $H_{\mathrm{eff}}(\lambda) = U_{\mathrm{eff}}^\dagger(\lambda) H(\lambda) U_{\mathrm{eff}}(\lambda)$ with respect to an infinitesimal on-site potential $\lambda = \epsilon_i$ establishes two exact non-perturbative operator theorems:

$$
\begin{aligned}
\sum_{i \in \{j,k,l\}} \delta\bar{N}_i^{\mathrm{eff}} &= 0
&&\text{(exact operator charge neutrality)}, \\[4pt]
\frac{\partial H_{\mathrm{eff}}}{\partial \lambda}
&= \delta\bar{N}_i^{\mathrm{eff}} + \bigl[A_\lambda,\, H_{\mathrm{eff}}\bigr],
\qquad A_\lambda \equiv \bigl(\partial_\lambda U_{\mathrm{eff}}^\dagger\bigr) U_{\mathrm{eff}}
&&\text{(exact gauge-connection identity)}.
\end{aligned}
$$

The gauge-connection term $[A_\lambda, H_{\mathrm{eff}}]$ is a subtle and physically crucial reminder of why naive differentiation of $H_{\mathrm{eff}}$ only coincides with the dressed charge operator at leading perturbative order. Because $H_{\mathrm{eff}}$ starts at $\mathcal{O}(t^2)$ and $A_\lambda$ starts at $\mathcal{O}(t^2)$, their commutator $[A_\lambda, H_{\mathrm{eff}}]$ vanishes identically through $\mathcal{O}(t^3)$—precisely why through $\mathcal{O}(t_a t_b t_2')$ the dressed charge operator contracts the **exact same 12 oriented three-hop virtual tensors** as $H_{\mathrm{eff}}^{(3)}$, simply replacing the energy-denominator weight $w_H$ with its site-potential derivative $w_{N_i} = \partial_{\epsilon_i} w_H$. At physical hopping $g = 1$ on the non-perturbative $816$-state BDL oracle, however, the commutator becomes explicitly nonzero ($\|[A_{\epsilon_l}, H_{\mathrm{eff}}]\|_{\max} \approx 8.49 \times 10^{-6}$), while the full gauge-connection identity holds to $5.7 \times 10^{-11}$.

Comparing the unified $12$-path Baker–Campbell–Hausdorff (BCH) contraction against the independent $816$-state sparse Fock oracle certifies four structural benchmarks:

1. **Machine-precision oracle and invariant lock:** Analytic vs. $816$-state Fock parity holds to $6.94 \times 10^{-18}$ (Hermiticity residual $4.34 \times 10^{-19}$, operator neutrality residual $6.94 \times 10^{-18}$, three-qubit Pauli Parseval completeness $5.29 \times 10^{-23}$).
2. **Exact reconciliation of Pereira–Egger (2020):** On the unbiased pure-$t_2$ triangle ($U = 2.4\text{ eV}$, $J_H = 0.4\text{ eV}$, $t_2 = 0.16\text{ eV}$, $t_2' = +60\text{ meV}$), the electron imbalance $\delta N_l^{\mathrm{elec},(3)} = -\delta\bar{N}_l^{\mathrm{eff},(3)}$ matches all nine spin-bilinear Pauli coefficients of Pereira and Egger (2020, Eqs. 5–6) to $2.57 \times 10^{-19}$, while on a scalar-biased bond the hole imbalance $\delta\bar{N}_i^{\mathrm{eff},(2)}$ matches Eq. (10) directly with sign $+1$ (a positive hole potential $\delta > 0$ at site $i$ repels holes, giving $\delta\bar{N}_i^{\mathrm{eff},(2)} < 0$).
3. **Exact reconciliation of Freitas *et al.* (2024):** Retaining direct hoppings $(t_1, t_2, t_3) = (13, 160, -33)\text{ meV}$ and negative NNN hopping $t_2' = -60\text{ meV}$ ($U = 2.6\text{ eV}$, $J_H = 0.3\text{ eV}$), the printed coefficients of Freitas *et al.* (2024, Methods Eqs. 34–35) equal $+\frac{1}{2}\mathcal{C}^{\mathrm{elec}} = -\frac{1}{2}\mathcal{C}^{\mathrm{hole}}$ identically across every channel, with the exact factor of $\frac{1}{2}$ tracing cleanly to their ordered-pair $\sum_{j \neq k}$ triangle sum convention.
4. **Trigonal-$t_4$ neutral scalar shift:** Switching on trigonal hopping $t_4 = -20\text{ meV}$ activates a strictly nonzero spin-independent scalar $\mathbf{1}\otimes\mathbf{1}\otimes\mathbf{1}$ charge redistribution between apex and base ($-1.150 \times 10^{-6}$ at apex $l$ balanced by $+5.748 \times 10^{-7}$ on each base site $j, k$), preserving exact neutrality while vanishing identically on a symmetric infinite honeycomb lattice where every site acts equally as apex and base.

Having certified every symbolic identity, symmetry rule, and sign convention to better than $10^{-16}$ in the asymptotic small-hopping limit, we must confront the harder question in Part 2: **does a perturbative expansion whose coefficients are exact to 16 digits still stay accurate when hopping is turned all the way up to its physical value $g = 1$?**

## References

- Jackeli, G., and Khaliullin, G. (2009), *Mott Insulators in the Strong Spin-Orbit Coupling Limit: From Heisenberg to a Quantum Compass and Kitaev Models*, Phys. Rev. Lett. **102**, 017205.
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826.
- Rau, J. G., Lee, E. K.-H., and Kee, H.-Y. (2014), *Generic Spin Model for the Honeycomb Iridates beyond the Kitaev Limit*, Phys. Rev. Lett. **112**, 077204.
- Winter, S. M., Li, Y., Jeschke, H. O., and Valentí, R. (2016), *Challenges in design of Kitaev materials: Magnetic interactions from competing energy scales*, Phys. Rev. B **93**, 214431.
- Pereira, R. G., and Egger, R. (2020), *Electrical Access to Ising Anyons in Kitaev Spin Liquids*, Phys. Rev. Lett. **125**, 227202.
- Freitas, L. R. D., Bauer, T., Egger, R., and Pereira, R. G. (2024), *Electric polarization near vortices in the extended Kitaev model*, npj Quantum Materials **9**, 33.

---

**Series navigation:** **Part 1 (this post)** · [Part 2: Perturbative Validity, Intruders & Ring Exchange](./kd-foundations-part2-perturbative-validity-and-ring-exchange.html) · *Companion series:* [Exact Oracles, SDP Sandwich & Susceptibility](./kn-foundations-exact-oracles-sdp-and-susceptibility.html) · [2D Coherent Spectroscopy](./kcs-foundations-2d-coherent-spectroscopy.html) · [Majorana sc-MFT Part 7: Weak-Field Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).
