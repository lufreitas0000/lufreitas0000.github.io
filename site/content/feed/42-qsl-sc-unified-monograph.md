---
id: "qsl-sc-seminar-02-unified-monograph"
title: "From Quantum Information and Quantum Matter to Probing Kitaev--Superconductor Heterostructures"
subtitle: "A unified theoretical arc from local operator algebras and neutral Ising anyons to microscopic exchange, lateral seams, bilayer projection, and scanning tunneling controls"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 122
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
prerequisites: "Second quantization, BCS superconductivity, and the Kitaev honeycomb spin liquid."
conventions: "Natural units $\hbar = k_B = 1$, canonical site Majoranas $\gamma_i^\mu$ ($\mu \in \{0,x,y,z\}$), ferromagnetic Pauli exchange $K_{\mathrm{Pauli}} = -1$, and antiferromagnetic Kondo coupling $H_K = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$."
tags:
  - "kitaev-model"
  - "superconductivity"
  - "quantum-spin-liquids"
  - "heterostructures"
  - "effective-field-theory"
keywords:
  - "quantum information and quantum matter"
  - "Ising anyons"
  - "Majorana zero modes"
  - "QSL-SC monograph"
  - "hexagon ring sum"
  - "Lehmann spectroscopy"
summary: "Unified analytical monograph connecting nonlocally encoded quantum information in Kitaev spin liquids to microscopic Hubbard derivations, side-by-side vs. stacked heterostructures, physical projection, and electronic tunneling probes."
---
## Prologue: The Arc from QIQM to Electrical Transducers of Neutral Anyons

A central unifying question of **Quantum Information and Quantum Matter (QIQM)** is how **microscopic locality, operator algebras, symmetries, and low-energy Hilbert-space projections** organize long-distance quantum phases, boundary anomalies, and entanglement structures. In conventional ordered phases---such as ferromagnets or $s$-wave superconductors---broken symmetry leaves an immediate local imprint that couples directly to linear-response probes. By contrast, **topologically ordered quantum phases** encode degeneracies, braiding statistics, and fractionalized quasiparticles *nonlocally* across global cycles and well-separated defects, making them natural platforms for fault-tolerant quantum information precisely *because* local operators cannot easily read or corrupt them.

Specializing from that general QIQM principle to **experimentally realizable solid-state platforms** immediately confronts an acute physical bottleneck:

1. **Why Kitaev Quantum Spin Liquids (QSLs), Ising Anyons, and Majorana Zero Modes (MZMs)?** Kitaev's honeycomb spin-$1/2$ model provides an exact microscopic realization of a $\mathbb{Z}_2$ gauge theory coupled to gapless or chiral gapped matter Majorana fermions ($\gamma_j^0$). In a time-reversal-breaking chiral phase ($c_- = \pm 1/2$), each $\mathbb{Z}_2$ flux excitation (**vison**, $W_p = -1$) binds an unpaired **Majorana zero mode** ($\gamma_v$) realizing non-Abelian Ising anyon fusion rules ($\sigma \times \sigma = \mathbf{1} + \psi$, quantum dimension $d_\sigma = \sqrt{2}$).
2. **Why Electrical Probing Fails in Isolated Mott Insulators:** Candidate spin-orbit-coupled honeycomb magnets ($\alpha\text{-}\mathrm{RuCl}_3$, iridates, and multipolar $d^1$ double perovskites) are **Mott insulators** with large charge gaps $\Delta_{\mathrm{ch}} \sim U$. Electron charge motion is frozen below $\Delta_{\mathrm{ch}}$, so neutral spinons, visons, and MZMs carry **zero electric charge**. Thermal Hall transport ($\kappa_{xy}/T$) and inelastic neutron scattering offer indirect bulk evidence, but cannot independently isolate a single vison, control defect parity, or read out a fusion channel electrically.
3. **Why QSL--SC Heterostructures?** Wiring a Kitaev spin liquid to a **superconductor (SC)** turns Cooper-pair phase coherence, subgap Caroli--de Gennes--Matricon (CdGM) vortex states, and chiral boundary modes into a **controlled physical-electron transducer**. Yet coupling the two sheets raises three deep theoretical challenges that govern this entire monograph:
   - *Microscopic origin:* Which local multipoles and virtual charge-transfer processes generate bond-selective spin liquids and interfacial Kondo couplings?
   - *Gauge superselection & geometry:* How can an electrically neutral, $\mathbb{Z}_2$-gauge-charged vison Mode ($\gamma_v$) borrow spectral weight from physical electrons without violating fermion-parity or gauge superselection---and how do **1D side-by-side lateral junctions** avoid the **2D stacked bulk confinement** ($\sigma_{\mathrm{str}} L$) that plagues vertical bilayers?
   - *Separating universality from model artifacts:* Which signatures reflect genuine universal gauge--fermion parity locking ($\mathbb{Z}_2^{\mathrm{gauge}} \times \mathbb{Z}_2^F \to \mathbb{Z}_2^{\mathrm{diag}}$), and which come from unprojected mean-field leakage, non-orthogonal Wannier bases, or continuum-EFT idealizations?

### Canonical Notation and Epistemic Discipline

Throughout this monograph, we enforce **one unified notation (`conventions-v3.0`)**:

- **Natural units:** $\hbar = k_B = 1$ (using explicit $\mathrm{eV}$ / $\mathrm{meV}$ only in concrete transition-metal atomic estimates).
- **Spin-$1/2$ site Majoranas and Pauli normalization:** On KSL site $j$, four canonical Hermitian Majorana operators $\gamma_j^\mu$ ($\\mu \\in \{0, x, y, z\}$) obey $\{\gamma_j^\mu, \gamma_k^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$ (corresponding to Kitaev 2006's legacy notation $(c_j, b_j^x, b_j^y, b_j^z)$), with physical gauge constraint $D_j = \gamma_j^x \gamma_j^y \gamma_j^z \gamma_j^0 = +1$ and $\sigma_j^a = \mathrm{i}\gamma_j^a \gamma_j^0$. In ferromagnetic Pauli units, $K_{\mathrm{Pauli}} = -1$ ($K_0 = |K_{\mathrm{Pauli}}| = 1$, $K_{\mathrm{spin}} = 4 K_{\mathrm{Pauli}} = -4$), $\kappa_{\mathrm{spin}} = 8\kappa_{\mathrm{Pauli}}$, chiral gap $\Delta_{\mathrm{sp}} = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$, and isotropic antiferromagnetic Kondo coupling ($J_K > 0$) reads
  $$
  H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j.
  $$
- **Spin-$3/2$ quartet Majoranas:** Following de Farias *et al.* (PRB 102, 075110, 2020) under locked `conventions-v1.0`, the $j_{\mathrm{eff}} = 3/2$ ($\Gamma_8$) site uses $\mathrm{Cl}(6)$ Majoranas $(\eta_j^x, \eta_j^y, \eta_j^z, \theta_j^x, \theta_j^y, \theta_j^z)$ with $D_j \equiv +\mathrm{i}\eta_j^x\eta_j^y\eta_j^z\theta_j^x\theta_j^y\theta_j^z = +1$, bond fluxes $\hat{u}_{\langle jl\rangle_\gamma} = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$, and Balian--Werthamer SC Majoranas $\zeta_j^{1..4}$.
- **Internal taxonomy disclaimer:** We refer to dipolar spin-$1/2$ bilayers as `Class I`, static-$\hat{u}$ 3D Yao--Lee / continuum-SC quartic-Kondo models as `Class II-A`, and fine-tuned integrable spin-$3/2$ octupolar bilayers as `Class II-B` explicitly as **internal project labels**, never as published nomenclature.
- **Explicit epistemic tags:** Every result is stamped `[PROVED]` (exact algebra/theorem), `[EXACT ED]` / `[EXACT ORACLE]` (machine-precision finite-cluster or analytical-oracle verification), `[VARIATIONAL-BOUND]` (`VAP+Jastrow`, Block-Krylov, or converged SCF BdG), `[PERTURBATIVE O(J_K^2)]`, `[UNPROJECTED-MF]` (auxiliary $8N$ `HS+lambda` without $P_G$), `[LITERATURE]`, or `[OPEN / CONJECTURE]`.

---

## Chapter 1. Quantum Many-Body Phases, Universality, and Neutral Topological Matter

*How does the QIQM perspective organize phases of matter, and why do neutral topological excitations require a distinct experimental logic?*

## 1.1 Local Algebras, Energy Scales, and Universality `[LITERATURE]` / `[PROVED]`

A generic crystalline electronic Hamiltonian combines five qualitatively distinct pieces:
$$
H = H_{\mathrm{band}} + H_{\mathrm{local}} + H_{\mathrm{SOC}} + H_{\mathrm{lattice}} + H_{\mathrm{field}}.
$$
At weak coupling, $H_{\mathrm{band}}$ dominates over local Coulomb repulsion $U$, stabilizing Fermi-liquid quasiparticles and weak-coupling instabilities such as BCS superconductivity. When the local charge gap $\Delta_{\mathrm{ch}} \sim U$ exceeds hopping scales ($W \ll \Delta_{\mathrm{ch}}$), charge motion freezes and low-energy physics lives inside a **projected Mott subspace** $P\mathcal{H}$ governed by effective spin--orbital operators of scale $J_{\mathrm{ex}} \ll \Delta_{\mathrm{ch}}$, entangled with atomic spin--orbit coupling $\lambda_{\mathrm{SOC}}$.

From the QIQM standpoint, a **quantum phase** is an equivalence class of gapped or scale-invariant local Hamiltonians sharing invariant long-distance algebraic, entanglement, and defect-braiding structure under smooth local deformations that keep the relevant gap open. Crucially, **universality separates topological invariants from non-universal energetics**: while a bulk topological invariant (such as a Chern number $C$ or chiral central charge $c_-$) is rigid against weak local perturbations, **local defect energies, core bound-state spectra, and tunneling matrix elements remain sensitive to microscopic geometry, projection constraints, and interface couplings**.

## 1.2 Comparing Superconductors, Quantum Hall Fluids, and Kitaev Spin Liquids `[LITERATURE]`

| Feature / Diagnostic | Conventional $s$-Wave SC | Chiral $p+\mathrm{i}p$ SC | Integer / Fractional QHE | Kitaev Chiral QSL ($\kappa \neq 0$) |
| :--- | :--- | :--- | :--- | :--- |
| **Microscopic DOF** | Mobile electrons ($e$) | Mobile electrons ($e$) | 2D electrons in $\mathbf{B}$ | Localized spins ($\mathbf{S}_j$), charge gapped |
| **Broken / Emergent Symmetry** | $U(1)_{\mathrm{EM}} \to \mathbb{Z}_2^F$ | $U(1)_{\mathrm{EM}} \to \mathbb{Z}_2^F$, $\mathcal{T}$ | Magnetic translation, $\mathcal{T}$ | **No** SSB; emergent $\mathbb{Z}_2$ gauge ($W_p$) |
| **Bulk Gap & Edge $c_-$** | Gapped ($c_- = 0$) | Gapped ($c_- = \pm 1/2$ spinless) | Gapped ($c_- = C$ / rational) | Gapped ($c_- = \pm 1/2$) |
| **Boundary Modes** | None generic | Chiral Majorana | Chiral charged Fermi / Luttinger | **Neutral** chiral Majorana |
| **Point Defect & Core** | $\Phi_0 = h/(2e)$ vortex; gapped CdGM $E_\mu = \mu\omega_0$ | $h/(2e)$ vortex + 1 electronic MZM | $e/\nu$ Laughlin or Ising ($d_\sigma = \sqrt{2}$) anyon | **Neutral** $\mathbb{Z}_2$ vison ($W_p = -1$) + MZM $\gamma_v$ |
| **Direct Electrical Probe** | Josephson, STM CdGM ladder | Edge conductance, STM ZBP | $\sigma_{xy} = \nu e^2/h$, shot noise | **None directly** (thermal $\kappa_{xy}/T$ only) |

## 1.3 Separating Phase Diagnosis from Defect and Braiding Diagnosis

In the experimental search for non-Abelian anyons, four logically independent claims must never be conflated: (1) a candidate crystal sits in the bond-directional Kitaev parameter regime; (2) the bulk forms a gapped or gapless QSL rather than a canted magnet; (3) excitations are fractionalized spinons and visons; and (4) isolated defects obey non-Abelian Ising fusion and braiding rules. Broad neutron-scattering continua probe two-spinon kinematics (Level 2--3), quantized thermal Hall conductance $\kappa_{xy}/T = \pm \frac{1}{2}(\pi^2 k_B^2 / 3h)$ probes equilibrated chiral edge heat transport (Level 2), and **superconducting heterostructures target Level 4** by binding neutral defects to electrically addressable quasiparticles or phase-winding vortices.

---

## Chapter 2. Microscopic Origins: Hubbard--Kanamori Ions to QSL--SC Kondo Bridges

*Transition from Ch. 1:* Having seen *why* we need a bond-directional Mott insulator wired to a superconductor, we now derive **how** real $t_{2g}$ transition-metal ions generate Kitaev and multipolar exchanges---and what constraints govern the interfacial Kondo coupling across a QSL--SC boundary.

## 2.1 Intralayer $t_{2g}^5$ ($j_{\mathrm{eff}} = 1/2$) Superexchange, Scalar Bias, and Fourth-Order Corrections `[PROVED]` / `[EXACT ORACLE]`

In an octahedral $d^5$ Mott insulator ($\alpha\text{-}\mathrm{RuCl}_3$, $\mathrm{Na}_2\mathrm{IrO}_3$), $t_{2g}$ orbitals form an effective angular momentum $l_{\mathrm{eff}} = 1$ ($\mathbf{L}_{t_{2g}} = -\mathbf{l}_{\mathrm{eff}}$), so $H_{\mathrm{SOC}} = +\lambda_{\mathrm{SOC}}\mathbf{S}\cdot\mathbf{l}_{\mathrm{eff}}$ splits a low-energy $j_{\mathrm{eff}} = 1/2$ Kramers doublet from a $j_{\mathrm{eff}} = 3/2$ quartet by $\Delta_{\mathrm{SOC}} = \frac{3}{2}\lambda_{\mathrm{SOC}}$. Virtual $d^5\text{-}d^5 \to d^4\text{-}d^6$ hopping passes through the $15$ $d^4$ Hubbard--Kanamori two-hole multiplets with inverse gaps $R_L = 1/\Delta_L$:
$$
\Delta_1(L=1, {}^3P) = U - 3J_H, \qquad \Delta_2(L=2, {}^1D) = U - J_H, \qquad \Delta_0(L=0, {}^1S) = U + 2J_H.
$$
Evaluating second-order Schrieffer--Wolff projection $H_{\mathrm{eff}}^{(2)} = -P_0 T_{-1}(Q H_0 Q - E_0)^{-1} T_1 P_0$ on an edge-sharing $z$-bond with hopping integrals $(t_1, t_2, t_3, t_4)$ gives exact partial-fraction formulas (cross-checked to $\le 1.04 \times 10^{-17}\text{ eV}$ against a $66$-state two-site Fock oracle in `kitaev-derivation`):
$$
K = \frac{4}{9}\Bigl((t_1 - t_3)^2 - 3t_2^2 + 3t_4^2\Bigr)(R_1 - R_2),
\qquad
\Gamma = \frac{4}{9}\Bigl(2t_2(t_1 - t_3) + 3t_4^2\Bigr)(R_1 - R_2),
$$
with $J$ receiving symmetric $R_0, R_1, R_2$ weights and $\Gamma' = \frac{4}{9}t_4(3t_2 - t_1 + t_3)(R_1 - R_2)$. In the ideal ligand-assisted Jackeli--Khaliullin limit ($t_1 = t_3 = t_4 = 0$), destructive interference annihilates $J = \Gamma = \Gamma' = 0$, leaving pure ferromagnetic Kitaev coupling $K_{\mathrm{JK}} = -\frac{8 J_H t_2^2}{3(U - 3J_H)(U - J_H)}$ (`K_{\mathrm{JK}}^{\mathrm{Pauli}} = K_{\mathrm{JK}}/4`) [Jackeli & Khaliullin 2009].

Two exact structural theorems tighten how this $d^5$ mechanism behaves under perturbations (`[PROVED]`):

1. **Universal Scalar-Bias Enhancement and Null-DM Theorem:** Applying an electrostatic bond bias $\delta = \epsilon_i - \epsilon_j$ ($|\delta| < \Delta_1$) replaces every $1/\Delta_L$ by $R_L(\delta) = \Delta_L/(\Delta_L^2 - \delta^2)$. Because $(K, \Gamma, \Gamma')$ enter solely through $R_1 - R_2$, all three anisotropic exchanges scale universally by $(1 + \xi_1\xi_2)/[(1-\xi_1^2)(1-\xi_2^2)]$ ($\xi_L = \delta/\Delta_L$), while real symmetric hopping matrices $\mathbf{T}_{ij} = \mathbf{T}_{ij}^T$ guarantee $\mathrm{SO}(3) \to D_2$ symmetry that forbids any antisymmetric Dzyaloshinskii--Moriya vector ($\mathbf{D}(\delta) \equiv \mathbf{0}$ to $< 10^{-14}$).
2. **Breakdown of $34$-State Infinite-SOC Expansions (`[EXACT ORACLE]`):** Textbook formulas omit $32$ singly-occupied neutral intermediate states involving $j_{\mathrm{eff}} = 3/2$. Exact $66$-state fourth-order Brillouin--Wigner / Bloch downfolding ($\le 7.80 \times 10^{-10}\text{ eV}$ parity) reveals large fourth-order biquadratic-as-bilinear renormalizations---e.g., shifting $\alpha\text{-}\mathrm{RuCl}_3$ ($J_4 = -1.7968\text{ meV}$) and flipping $\mathrm{Na}_2\mathrm{IrO}_3$ isotropic $J$ from $+0.1397$ to $-1.6472\text{ meV}$.
3. **Dressed Charge Density, Physical-Hopping ($g=1$) Validity, and Ring Exchange:** In the *same* Schrieffer--Wolff gauge $e^{\mathrm{i}S}$, a $\mathbb{Z}_2$ flux acquires a spin-dependent charge-density shadow $\delta\bar{N}_i^{\mathrm{eff}}$ obeying an exact charge-neutrality and $\mathrm{U}(1)$ gauge-connection identity (verified on $816$-state three-site triangles). Meanwhile, $924$-state Kramers hexagon ED proves that $t_{2g}$ Kitaev magnets generate **physical** commuting plaquette fluxes $W_p^{\mathrm{true}}$ ($0.01230\%$ Frobenius weight at $\kappa$-scale, $0.00194\%$ for generic asymmetric bonds) distinct from naive single-orbital ring permutations.

## 2.2 Intralayer $t_{2g}^1$ ($j_{\mathrm{eff}} = 3/2$) Multipoles and the Material Caution `[PROVED]` / `[EXACT ORACLE]`

A $d^1$ octahedral ion retains a $4$-dimensional $j_{\mathrm{eff}} = 3/2$ ($\Gamma_8$) quartet whose $4^2 = 16$ local operators decompose under $\mathrm{SO}(3)$ into rank-$0$ scalar ($1$), rank-$1$ dipoles ($3$), rank-$2$ quadrupoles ($5$), and rank-$3$ octupoles ($7$):
$$
O^{xy} = \frac{\{J_x, J_y\}}{\sqrt{3}}, \quad O^{yz} = \frac{\{J_y, J_z\}}{\sqrt{3}}, \quad O^{zx} = \frac{\{J_z, J_x\}}{\sqrt{3}}, \quad O^{x^2-y^2} = \frac{J_x^2 - J_y^2}{\sqrt{3}}, \quad O^{3z^2-r^2} = J_z^2 - \frac{5}{4}\mathbf{1},
$$
plus the $\Gamma_2$ octupole $T^{xyz} = \frac{2}{3\sqrt{3}}\overline{J_x J_y J_z}$. Because $P(2\mathbf{S} - \mathbf{l})P = \mathbf{0}$ identically inside ideal $d^1$ $t_{2g}^1$ states, **the leading bare magnetic dipole vanishes**, elevating quadrupolar and octupolar moments to primary degrees of freedom [Chen, Pereira, & Balents 2010].

However, an exact $66$-state symbolic Fock calculation exposes an essential **microscopic realization caution (`[PROVED]` / `[EXACT ORACLE]`):** along an ideal edge-sharing $d^1$ honeycomb bond with orbital-swap hopping at $J_H = 0$, the projected two-site tensor realizes a twisted $\mathrm{SU}(4)$ permutation containing **fifteen equal-magnitude operator channels**. At physical $0 < J_H < U/3$, a rival channel (whose numerator is $-(U^2 + 3UJ_H + 7J_H^2)$) exceeds the target de Farias quadrupole $O_i^{xy} O_j^{xy}$ ($+(U^2 + 3UJ_H - 3J_H^2)$) by $10 J_H^2 t^2 / [6(U+2J_H)(U-J_H)(U-3J_H)]$. Moreover, double-perovskite $\mathrm{Ba_2MgReO_6}$ ($T_q \approx 33\text{ K}$, $T_m \approx 18\text{ K}$, fcc lattice rather than honeycomb) illustrates experimentally how strong dynamic Jahn--Teller vibronic coupling competes with purely electronic multipole exchange. Thus, the integrable spin-$3/2$ quartet bilayer of Chapter 5 serves as a **theoretically clean solvable benchmark**, not an established Hamiltonian for a known crystal.

## 2.3 Interfacial Mott--SC Schrieffer--Wolff Framework: Three Filters `[PROVED]` / `[OPEN / CONJECTURE]`

Unlike the mature intralayer derivations above, the **microscopic interlayer Mott--SC Schrieffer--Wolff derivation remains an analytical symmetry and charge-elimination framework** rather than a completed material calculation (`[OPEN / CONJECTURE]`). Writing interlayer electron hybridization $H_V = \sum_{j,\alpha,\sigma}(V_{\alpha\sigma} d_{j\alpha\sigma}^\dagger f_{j\sigma} + \mathrm{H.c.})$ across a charge-transfer gap $\Delta_{\mathrm{ct}}$, virtual charge elimination $H_\perp^{(2)} = -P H_V Q(Q H_0 Q - E_0)^{-1} Q H_V P$ produces normal spin/multipole exchanges and, in a superconducting state, possible anomalous bilinears. Any candidate interlayer coupling $g_{\alpha\beta} Q_j^\alpha B_j^\beta$ must pass **three independent filters (`[PROVED]`)**:

1. **Symmetry Permission:** $Q_j^\alpha B_j^\beta$ transforms trivially under the interface point group, translations, and antiunitary time reversal $\mathcal{T}$ (since both $S_j^a$ and $T_j^{xyz}$ are $\mathcal{T}$-odd, they couple to $\mathcal{T}$-odd electron bilinears such as $\mathbf{s}_j$ or $\frac{1}{2}\Psi_j^\dagger(\sigma^y - \rho^y)\Psi_j$).
2. **Microscopic Amplitude:** Retained orbital overlaps $V_{\alpha\sigma}$ and $d^{n\pm 1}$ multiplet denominators must yield a non-negligible $g_{\alpha\beta}$ over competing potential-scattering or Heisenberg channels.
3. **Conserved-Sector Compatibility:** Commutation with $\hat{u}_{\langle jl\rangle_\gamma}$ and local integrals. Spin-$1/2$ dipolar $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j$ fails Filter 3 (antiquating two adjacent $W_p$ plaquettes per spin flip), whereas pure octupolar $J_K B_j T_j^{xyz}$ passes Filter 3 identically ($[T_j^{xyz}, \hat{u}_{\langle jl\rangle_\gamma}] = 0$).

---

## Chapter 3. Heterostructure Geometries: Side-by-Side Lateral Junctions vs. Stacked Bilayers

*Transition from Ch. 2:* Once an interfacial exchange $H_K$ connects our QSL and SC layers, **how should the layers be arranged in real space?** Stacking two 2D sheets across an entire area forces every bulk unit cell across $H_K$; placing them side by side confines the interface to a 1D boundary.

## 3.1 The Stacked Confinement Problem and the Lateral Alternative `[PROVED]` / `[VARIATIONAL-BOUND]`

In a face-to-face ($AA$-stacked) 2D bilayer, once a bulk interlayer hybridization condensate forms ($J_K > J_c^{\mathrm{bulk}}$ or $J_c = 0^+$ in integrable limits), the emergent $\mathbb{Z}_2$ gauge field and electromagnetic condensate lock together ($\mathbb{Z}_2^{\mathrm{gauge}} \times \mathbb{Z}_2^F \to \mathbb{Z}_2^{\mathrm{diag}}$). Any isolated $(1,0)$ vison or $(0,1)$ $\pi$-vortex drags a gauge/phase mismatch domain wall whose energy grows **linearly** with separation $L$, $\Delta E(L) = \sigma_{\mathrm{str}} L$.

Placing a chiral QSL ($\nu_{\mathrm{KSL}} = +1$, $c_- = +1/2$) and a superconductor **side by side along a 1D $z$-cut zigzag seam** avoids bulk condensation altogether: both 2D bulks remain gapped and **deconfined**, confirmed on 2D APBC cylinders ($L_x = 24, n_y = 10$) using gauge-consistent L-cuts (`M3.1 Exp-P4`), where defect-pulling energy flattens cleanly ($\sigma_{\mathrm{lat}} = +2.81 \times 10^{-5}\,K/a$ Canonical; exponential saturation $\Delta\mathrm{BIC}_{\mathrm{sat/lin}} = +45.51$ in the Velocity-Matched `VM` window).

## 3.2 Unequal-Velocity Edge EFT and the `H12` Longitudinal Obstruction `[PROVED]` / `[EXACT ORACLE]`

Generalizing Aasen *et al.* (2020, App. A.1) along a lateral seam with unequal edge velocities $v_R = v_{\mathrm{SC}} \neq v_L = v_{\mathrm{KSL}}$ splits the linearized BdG matrix into a commuting tilt and a massive Dirac block ($\bar{v} = \frac{1}{2}(v_R + v_L)$, $\delta v = \frac{1}{2}(v_R - v_L)$):
$$
h_{\mathrm{MF}}(k) = \delta v\, k\,\mathbf{1} + \bar{v} k\,\sigma_z - \frac{m}{2}\sigma_y \quad \Longrightarrow \quad E_\pm(k) = \delta v\, k \pm \sqrt{(\bar{v}k)^2 + (m/2)^2}.
$$
This separation produces two exact scaling laws (`[PROVED]`):
- **Arithmetic mean $\bar{v}$ sets condensation:** Equal-time variational ground states ignore $\delta v\, k\,\mathbf{1}$, collapsing the 1D fermion-condensation threshold onto $(\kappa_A \Lambda^2 / \bar{v})_c = 101.613$ across all $r = v_{\mathrm{SC}}/v_{\mathrm{KSL}} > 0$ (explaining $< 1\%$ DMRG shifts at $14\times$ velocity mismatch; lattice regularization smooths the continuum jump to a $c = 7/10$ tricritical Ising transition at $U_c^{\mathrm{DMRG}} \approx 0.42799\,t$).
- **Geometric mean $\sqrt{v_R v_L}$ sets gap, kink length, and edge weight:**
  $$
  \Delta_{\mathrm{sp}} = \frac{|m|\sqrt{v_R v_L}}{v_R + v_L}, \qquad
  \xi_{\mathrm{kink}} = \frac{2\sqrt{v_R v_L}}{|m_0|}, \qquad
  \frac{w_{\mathrm{KSL}}}{w_{\mathrm{SC}}} = \frac{v_{\mathrm{SC}}}{v_{\mathrm{KSL}}}, \qquad
  \frac{w_{\mathrm{SC}}^{\mathrm{vis}}}{w_v} = \frac{\tilde{\lambda}^2}{2|m_0|\sqrt{v_{\mathrm{SC}} v_{\mathrm{KSL}}}}.
  $$
  Faster SC edges push Jackiw--Rebbi kink weight onto the slower Kitaev edge, while an isolated bulk vison behind a gapped seam still leaks a nonzero electronic tail $w_{\mathrm{SC}}^{\mathrm{vis}} > 0$ into the SC edge.

On a $z$-cut lateral seam, dangling $\gamma_i^z$ links commute with $S_0^x S_1^x$ and $S_0^y S_1^y$, giving $J_{K,c}^z = 0^+$ when decoupled from SC dispersion. However, **`H12` (`[PROVED]`, 64D Clifford algebra)** shows $\|[\mathrm{i}\gamma_0^z d_0^0, -K S_0^z S_1^z]\| = 0.500000$ whenever bulk $K_z \neq 0$, **falsifying** longitudinal conserved-link exactness in 2D spin-$1/2$ bilayers; dispersive $d_j^0$ likewise restores finite $J_{K,c} > 0$ on realistic lateral seams.

## 3.3 Chirality-Locked Seam Gapping, Complex-Bloch FSS, Seam Unzipping, and Dynamical Conversion (`M3.1` & `M3.2`) `[VARIATIONAL-BOUND]` / `[EXACT ED]` / `[EXACT ORACLE]`

Across 2D spin-$1/2$ lateral cylinders (the lateral junction model through `M3.1`/`M3.2`):
1. **Topological seam gapping:** Only **Chern-matched** counterpropagating $p - \mathrm{i}p$ pairing ($\chi_{\mathrm{SC}} = -1.0$) drops the total Calabrese--Cardy edge central charge by $\Delta(c_L + c_R) = -0.9880$ ($2.0012 \to 1.0132$, $L_x = 48, n_y = 12$, $\Delta\mathrm{BIC} = +62.60$), whereas $\chi_{\mathrm{SC}} = +1.0$ (`+0.0092`) and $s$-wave (`+0.0049`) stay gapless.
2. **Exact complex-Bloch pole FSS and $127\times$ protection:** Solving $\det(A_0 + A_{+1} z + A_{-1} z^{-1}) = 0$ predicts 2D cylinder MZM splittings to `-0.11%` (`VM`) and `+1.22%` (Canonical) with zero fit parameters. Pulling a defect into a self-consistent vortex under $\chi_{\mathrm{SC}} = -1.0$ preserves a deep excitation gap `gap_above = 0.02274` ($\Delta_\infty^{\mathrm{vort}} = +0.02477\,K$ in `VM`), **$127\times$** larger than $\chi_{\mathrm{SC}} = +1.0$ (`0.000178`).
3. **2D SCF vortex-induced seam unzipping:** Near threshold (`VM` $J_K/J_{K,c}^+ = 1.23$), an approaching vortex at $y_{\mathrm{SC}} = 1$ nucleates an intrinsic **3-column localized unzipped pocket** (`Z_vort/Z_eq = 0.383, 0.091, 0.383`) that immediately re-zips (`0.850`) when stepped to $y_{\mathrm{SC}} = 2$.
4. **Four-gate $U_{\mathrm{sec}} = 0$ conversion ratchet (`M3.2`):** Coupling closed KSL plaquettes to a symmetric open $U(1)$ quantum Josephson rotor ($N_c \le 6$, $\dim \le 34{,}816$) with zero artificial cross-layer $U_{\mathrm{sec}}$ proves four joint prerequisites for dynamical vison-to-vortex conversion: (i) physical parity conservation, (ii) non-commuting $J_K^\perp > 0$, (iii) quantum phase slips $E_C, t_J > 0$ tracking WKB rotor splitting $\Delta_{\mathrm{slip}}$ linearly ($R^2 = 0.990$, $\Delta\mathrm{BIC} = +33.59$), and (iv) breaking residual $Q_{\mathbb{Z}_2} = W_\square(-1)^{N_\downarrow}$ via $J_K^{xz}$ or $h_x$ (`11`-order-of-magnitude jump to $2|t_{\mathrm{conv}}| = 5.464\text{--}6.073\text{ mK}$).

## 3.4 Spin-$3/2$ Lateral Frontier `[OPEN / CONJECTURE]`

For **spin-$3/2$ lateral QSL--SC junctions**, **no standalone numerical calculation has been executed yet**. Structurally (`[PROVED]` at the operator level), replacing dipolar spin-$1/2$ Kondo coupling with fine-tuned octupolar $T_j^{xyz}$ preserves all bond variables $\hat{u}_{ij}$ and local $\hat{v}_j$ variables along the seam, predicting thresholdless $J_c = 0^+$ isometric stitching---yet simultaneously **freezing visons completely** unless explicit flux-flipping perturbations are added for dynamical conversion.

---

## Chapter 4. Spin-$1/2$ Stacked QSL--SC Bilayers: Gauge EFT, Mean-Field Quality, and Physical Projection

*Transition from Ch. 3:* Vertical bilayers remain the cleanest minimal platform for 2D vortex--vison core trapping ($s$-wave SC + KSL). Because large tori ($L = 20\text{--}33$) rely on auxiliary Hubbard--Stratonovich mean-field theory (`HS+lambda`), we must establish **exactly what `HS+lambda` gets right and where physical $D_j = +1$ projection overturns it**.

## 4.1 Two $\mathrm{SO}(4)$ Rooms, Exact $U_{\mathrm{K4}}$ Breaking, and Spin-Bundle $\mathbb{Z}_2$ Gauge EFT `[PROVED]`

Packing $\Gamma_j = (\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z \mid d_j^0, d_j^x, d_j^y, d_j^z)^T$ exposes the exact bilateral symmetry of a stacked spin-$1/2$ bilayer: both KSL and SC rooms generate identical $\mathfrak{so}(4) \cong \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$ algebras, $(\mathbf{S}_j, \mathbf{G}_j^{\mathrm{gauge}})$ and $(\mathbf{s}_j, \mathbf{I}_j^{\mathrm{charge/pair}})$, yet $D_j = +1$ eliminates the unphysical KSL gauge triplet $\mathbf{G}_j^{\mathrm{gauge}}$. At $J_K = 0$, the period-$(2,2)$ Klein-four unitary $U_{\mathrm{K4}}$ maps FM ($K_{\mathrm{Pauli}} < 0$) identically onto AFM ($K_{\mathrm{Pauli}} > 0$) Kitaev layers; at $J_K, t \neq 0$, **$U_{\mathrm{K4}}$ breaks identically**, making FM and AFM Kitaev bilayers physically distinct (reversing the sign of the $\mathcal{O}(J_K^2)$ induced compass term). Meanwhile, on an isolated rung and strong-$J_K$ 2D lattice, exact-to-Gaussian ratios take four incompatible values $(2, 1/2, \infty, 1/8)$, refuting any universal factor-of-two rescaling.

In the infrared of the gapped phase, because $d_\sigma = \sqrt{2}$ and $c_- = \pm 1/2$, the stacked bilayer flows not to an Abelian $K$-matrix Chern--Simons theory, but to a **spin-bundle-twisted $\mathbb{Z}_2$ gauge EFT** on excised spacetime $M \setminus L$ (`[PROVED]`):
$$
S_{\mathrm{EFT}} = \int_{M \setminus L}\mathrm{d}^3 x\,\frac{\mathrm{i}}{2}\bar{\chi}\bigl(\gamma^\mu D_\mu^{(\eta+a)} + m_\chi\bigr)\chi
+ \int_{M \setminus L}\left[\frac{2}{2\pi} a \wedge \mathrm{d}b + \frac{c_-^{\mathrm{UV}}}{96\pi}\operatorname{Tr}\!\left(\omega\wedge\mathrm{d}\omega + \frac{2}{3}\omega^3\right)\right],
$$
where double-cover core monodromy $\mathcal{H}_{\mathcal{C}}(n_v, m_v) = (-1)^{n_v + m_v}\mathbf{1}_4$ cancels identically for co-centered $(1,1)$ composites. Around an isolated vison beneath a $\kappa = 0$ $s$-wave SC hexagon (`4,096`-state Fock ED), exact $C_6^{\mathrm{so}}$ and $\{C_{2x}, C_{2y}\}$ gauge symmetry enforces the **$\kappa = 0$ zero-$\pi$-flux obstruction (`[PROVED]`)**: spin-orbit hopping vanishes to all finite orders ($\Phi_{\mathrm{eff}} \equiv 0 \pmod{2\pi}$), so the SC sees the vison only via $\mathcal{O}(J_K^2)$ bond shifts, $\mathcal{O}(J_K^3\kappa)$ Haldane corner flux, and $\mathcal{O}(J_K^6)$ ring exchange.

## 4.2 Where `HS+lambda` Succeeds vs. Fails Against Exact Projection Oracles `[UNPROJECTED-MF]` vs. `[EXACT]`

Unprojected `HS+lambda` sc-MFT proves indispensable when organized along **five explicit control axes** (normalization, transition criterion, sublattice $\mathrm{SU}(2)_R$ angle `I4` vs. `2Rz`, Type-A/B/B+H pairing ensemble, and projection status): it locates exact $J_K = 0$ limits, establishes zero primary linear FFLO in 56-channel static RPA, isolates doped Type-B $M_1$-stripe instabilities, classifies Cycle-2 SC hosts (**singlet exclusion** for `s_onsite` / `d+id` vs. **Majorana-glue triplet amplification** and $l=+2\equiv -1\pmod 3$ chiral splitting for `p+ip`), and maps real-space vortex--vison energetics on $L = 20\text{--}33$ tori (`39` converged rows: **attractive binding** $\Delta E_{\mathrm{int}} \in [-0.08540, -0.03283]\,K$ vs. **strictly endothermic creation** $\Delta E_{m|v} \in [+0.54705, +0.59960]\,K$, $\Delta F \ge +0.4058\,K_0$ across $88$ finite-$T$ runs).

Yet three independent exact oracles (Pfaffian subset-sum, enlarged-Fock Jordan--Wigner, and full-flux sparse ED on $N = 2, 4, 6$) expose **six structural failures of unprojected and fixed-parent mean-field theory** (the spin-$1/2$ bilayer model #37, #41`):

1. **$50\%$ leakage & zero-weight ghosts (`[PROVED]`):** Local unphysical occupancy obeys $\ell_j = \frac{1}{2} - 2\|\mathbf{m}_j\|_2^2 + 2\|\mathbf{q}_j\|_2^2$, pinning unpolarized KSL saddles at $50\%$ unphysical occupancy while product magnets sit at $0\%$. Decoupled odd-parity clusters (FM dimer, uniform $N=4$ torus, Kekule-O 6-site plaquette) vanish identically ($w = 0$) under $P_G$.
2. **$+30\text{--}40\%$ field-threshold shifts & weak-field cubic paradox:** Removing $50\%$ leakage pushes $h_c^{\mathrm{MF}} \approx 0.332 \to h_c^{\mathrm{proj}} \approx 0.45\text{--}0.50$, while auxiliary flat gauge dimers underestimate zero-field $\chi_0$ by $4.44\times\text{--}5.45\times$ and $\Delta_K/h^3$ by $140\times\text{--}320\times$ relative to full-$Q$ two-vison perturbation theory ($\Delta_{2v} \approx 0.2633\,K_0$).
3. **Missing $+J_K/2$ flux mixing, `V07` Hartree+Fock omissions (`89.8%--94.8%`), and universal `I4`/`2Rz` PAV inversion (`5/5` cases, up to `931.8 mK_0/site`).**
4. **Universal wrong-sign Kitaev bond in Gaussian VAP & $550\%\text{--}9{,}826\%$ Yang 2-RDM Wick failure.**
5. **Physical Jastrow & Gate P6 Block Excitation-Krylov Repair (`[VARIATIONAL-BOUND]`):** Two-parameter exponential Jastrow $\exp(\eta_K B_K + \eta_J B_{\mathrm{Kondo}}) P_G |\Phi_{\mathrm{VAP}}\rangle$ restores $100\%$ of ferromagnetic Kitaev bonds (`+0.107` vs. ED `+0.115`) and recovers `84.6%--99.9%` of the gap. For STM spectroscopy, anticommuting global $\pi$-spin rotations $\{C_{2x}, C_{2y}\} = 0$ in odd $N_e$ enforce exact odd-parity doublets; closing Block Excitation-Krylov under $\{I, C_{2x}, C_{2y}, C_{2x}C_{2y}\}$ clears `17/17` benchmarks (`0.00024%` gap and `0.00234%` $Z_{\mathrm{phys}}$ error on $N = 6$).
6. **Open $L \ge 20$ Projected Spectroscopy Frontier (`[OPEN / CONJECTURE]`):** On a single 6-site hexagon, all sites sit inside the core; scaling `VAP+Jastrow+Krylov` to $L \ge 20$ tori with intact $W_p^{\mathrm{far}} \to +1$ bulk remains open.

---

## Chapter 5. Spin-$3/2$ Quadrupolar--Octupolar Bilayers: Exact Integrability, See-Saw Ultra-Locality, and Continuum Vortex Wetting

*Transition from Ch. 4:* Having mapped where $D_j = +1$ projection and flux mixing complicate spin-$1/2$ bilayers, we now exploit the spin-$3/2$ quadrupolar--octupolar model (`Class II-B`) to **eliminate flux-flipping mean-field noise completely**, uncover exact bulk instabilities and Fano ultra-locality, and then reintroduce a realistic dispersive continuum superconductor (`M3.0`/`M3.1`).

## 5.1 Six-Majorana Integrability, Isometric Projection, and Bulk Stability `[PROVED]` / `[EXACT ORACLE]`

Using $\mathrm{Cl}(6)$ Majoranas $(\eta_j^\gamma, \theta_j^\gamma)$ and Balian--Werthamer Majoranas $(\zeta_j^{1..4})$ (with $(\zeta_j^3, \zeta_j^4)$ gapped at large $|t'|$), the de Farias *et al.* (2020) Hamiltonian pairs Kitaev-like quadrupolar exchange $H_s = \mathrm{i}\sum K_\gamma \hat{u}_{\langle jl\rangle_\gamma}\theta_j^y\theta_l^y + \mathrm{i}\lambda\sum_j\theta_j^x\theta_j^y$ with octupolar Kondo coupling $H_K = J_K \sum_j \zeta_j^1\zeta_j^2 \theta_j^x\theta_j^z$. Defining the rotated pair $\tilde{\zeta}_j(\varphi_j) = \cos\varphi_j\zeta_j^1 + \sin\varphi_j\zeta_j^2$ and $\chi_j^0(\varphi_j) = -\sin\varphi_j\zeta_j^1 + \cos\varphi_j\zeta_j^2$, the single-site stitch $\hat{v}_j(\varphi_j) = -\mathrm{i}\tilde{\zeta}_j(\varphi_j)\theta_j^z = \pm 1$ **commutes with the entire unperturbed Hamiltonian**, freezing all fluxes ($\hat{u}_{\langle jl\rangle_\gamma}$) and reducing the bilayer at $J_c = 0^+$ to an exact $6N$-Majorana quadratic block per sector (`F` uniform $\varphi_j \equiv 0$ or $\pi/2$ vs. `AF` staggered $\varphi_{j\in A}=0, \varphi_{j\in B}=\pi/2$).

Exact non-LLM audits establish four fundamental properties of the translationally invariant bulk:
- **Exact Isometric Projection (`[PROVED]`):** Fixing $\{\hat{u}\}$ and $\{\hat{v}_j\}$ satisfies $Q_{u,v}\mathcal{P}Q_{u,v} = 2^{-2N}Q_{u,v}$ (zero annihilated BdG states at $J_K \neq 0$, vs. $50\%$ at $J_K = 0$), while Kramers $\mathcal{T}\hat{v}_j(\varphi_j)\mathcal{T}^{-1} = \hat{v}_j(\varphi_j - \pi/2)$ spontaneously breaks $\mathcal{T}$ with **strictly zero local magnetic dipole** ($\langle\mathbf{J}_j\rangle \equiv \mathbf{0}$) and shifts composite vestigial order to inter-sublattice bonds.
- **Bulk Chern vs. Bogoliubov Fermi Surface Split (`[EXACT ORACLE]`):** Across $210$ exact fixed-sector points, all $168$ points with $\kappa > 0$ carry quantized $C = +1$ (Dirac nodes at $\kappa = 0$); under projected $\delta H_c$, all $36$ uniform `F` points stay gapped ($|C| = 1$, hosting **chiral Majorana edge states** `[LITERATURE]`) and realize odd-$\omega$ spin-triplet pairing in $\Sigma_{\mathrm{F}}(\mathbf{k}, \mathrm{i}\omega_n)$, whereas all $36$ staggered `AF` points inflate **Bogoliubov Fermi surfaces** coexisting with **antichiral edge states** (`[LITERATURE]`; standalone open-ribbon simulations in the quadrupolar spin-$3/2$ bilayer model remain `[OPEN / CONJECTURE]`).
- **Local $\mathrm{SU}(2)$ Factorization and $\hat{\tau}^z$-FM Ising Trap (`[PROVED]` / `[EXACT ED]` / `[PERTURBATIVE]`):** At $\delta H_c = 0$, $H_0$ commutes with a local $\mathrm{SU}(2)$ pseudospin ($E_v \equiv 0$). Across $1{,}080$ second-order Schrieffer--Wolff comparisons ($L = 8, 10, 14$), pure NNN $\delta w'$ drives an unhybridized $\hat{\tau}^z$-FM Ising condensate below $\lambda_c^{\mathrm{Ising}} \approx 1.46\text{--}1.60\,K$, requiring a finite NN $\delta w$ (fixing $\varphi = \pi/2$ chirality) to stabilize the chiral `F` phase.

## 5.2 Lattice Defects (`Regimes A, B, C`) and Matched-Gap Chirality Reversal `[PROVED]` / `[EXACT ORACLE]`

Because $T_j^{xyz}$ contains zero gauge Majoranas $\eta_j^\gamma$, **$[H_{\mathrm{tot}}, \hat{u}_{\langle jl\rangle_\gamma}] \equiv 0$ unconditionally** across all vortex protocols (`Regime A` discrete $\pi$-cuts, `Regime B` variational $\varphi_j$ textures, `Regime C` smooth $\mathrm{U}(1)$ winding $\Delta(\mathbf{r}) = |\Delta(r)|e^{\mathrm{i}\phi(\mathbf{r})}$, and Continuum-SC). Three sharp lattice lessons follow:
1. **Regime A Gauge Duality:** A simultaneous half-plane gauge transformation equates isolated string tensions $\sigma_{(1,0)} = \sigma_{(0,1)} > 0$ ($\approx 0.0130\,K/a$, $\Delta\mathrm{BIC} = +14.8$) while co-centered $(1,1)$ composites cancel $\sigma_{(1,1)} \equiv 0$ identically and erase the $2.70\times$ real-space waveguide bridge.
2. **Matched-Gap Chirality Reversal:** At fixed $L = 14$, fixed sampled gap (`0.13935 K` on $96\times 96$), and identical Chern number $C = +1$, reversing the electronic chirality sign flips $\Delta E_{\mathrm{int}}$ from `+0.01698 K` to `-0.004125 K` at $\varphi = 0$ (and flips sign roles to `-0.01583 K` vs. `+0.00643 K` at $\varphi = \pi/2$ and matched gap `0.180273 K`)---**proving by exact counterexample that $(C, \Delta_{\mathrm{gap}})$ alone never fixes defect interaction signs**.
3. **Regime B Contrast & Regime C Scale Control:** `Regime B` exhibits a transition near $\delta w'_c \approx 0.020\text{--}0.029\,K$ and a $27.1\times$ active zero-bias core STM contrast $Z_\chi$ invariant to $15\%$ disorder while $\langle\mathbf{J}_j\rangle \equiv \mathbf{0}$. In smooth `Regime C`, the $-\rho^y$ term inside $-\mathrm{i}\zeta_j^1\zeta_j^2$ breaks $[H, \hat{v}_j] = 0$, requiring the $\mathrm{U}(1)$-invariant physical coupling $\psi_j^\dagger \sigma^y \psi_j$ and smooth vortex core scale $\xi_0 \gg d_{\mathrm{NNN}}$ ($\propto \xi_0^{-3.29}$ decay, $8.4\%$ binding shift at $\xi_0 = 4.0$).

## 5.3 Exact See-Saw Ultra-Locality and Certified Track A v2 Continuum Vortex Wetting `[PROVED]` / `[PERTURBATIVE O(J_K^2)]`

Moving to a realistic dispersive 2D continuum SC (`M3.0`/`M3.1`, erasing the flat-band $J_c = 0^+$ artifact) uncovers a striking dynamical dichotomy anchored by the **Static See-Saw Ultra-Locality Theorem (`[PROVED]`)**: writing $\mathcal{H} = \left(\begin{smallmatrix} 0 & V \\ V^\dagger & H_{\mathrm{disp}} \end{smallmatrix}\right)$ in $(\theta^x, \theta^y)$ with $V = \lambda \mathbf{1}$ shifts the minimum gap from $\pm\mathbf{K}$ (gap $2\lambda$) to $\Gamma$ ($\varepsilon_\Gamma = \sqrt{g_0^2 + 4\lambda^2} - g_0$), yet exact block inversion at $\omega = 0$ yields
$$
\mathcal{G}(0) = -\mathcal{H}^{-1} = \begin{pmatrix} (V^\dagger)^{-1} H_{\mathrm{disp}} V^{-1} & -(V^\dagger)^{-1} \\ -V^{-1} & \mathbf{0} \end{pmatrix}.
$$
Hence $\mathcal{G}_{\theta^y\theta^y}(\mathrm{i}0) \equiv \mathbf{0}$ (an exact **Fano antiresonance**) and $\mathcal{G}_{\theta^x\theta^x}(\mathrm{i}0) = \lambda^{-2} H_y[\hat{u}]$ vanishes beyond nearest-neighbor bonds at $\kappa = 0$ ($< 10^{-13}$), keeping $\chi_{T^{xyz}}(j, l; \mathrm{i}\Omega_m) \propto \delta_{jl}$ strictly local! Consequently, **every extended spatial $\xi_{\mathrm{SC}}$ halo around a static vortex originates $100\%$ from the SC's CdGM states**, falsifying naive $\Gamma$-point Yukawa EFTs.

Benchmarking $n=1$ continuum vortices against matched $n=0$ collective uniform-bulk patches and Löwdin $S^{-1/2}$ orthogonalization (the quadrupolar spin-$3/2$ bilayer model, `main @ b7059e5`, `141` ACID points, `8/8` non-LLM oracles) yields our four Track A v2 discoveries (`[EXACT ORACLE]` / `[PERTURBATIVE O(J_K^2)]`):

1. **Two-Sided Selective Core-Kondo Wetting Window $r_0 \in [0.45, 0.75]\,a_{\mathrm{QSL}}$:** Below $r_0 \approx 0.425$, umklapp lets core Hartree magnetism undercut Fock Kondo; above $r_0 \gtrsim 0.80\text{--}0.85$, an apparent wide-$r_0$ "core odd-$\omega$ pairing" instability is proven to be a non-orthogonal Wannier band-bottom overlap artifact that **Löwdin $S^{-1/2}$ orthogonalization completely erases** (`100.0%` core localization restored). Inside $[0.45, 0.75]\,a_{\mathrm{QSL}}$, non-magnetic core Fock Kondo strictly wins over all bulk channels (`c/b_all` down to `0.691` at $r_0 = 0.55$).
2. **Inverse Ellipticity & Sub-Unit-Cell Centering Sensitivity:** Nearest-neighbor ultra-locality compresses `PLAQUETTE_CENTER` wetting horizontally as $r_z = K_z/K$ grows (`y/x = 0.855` vs. opposite $\Gamma$-EFT `1.302`), while shifting vortex registration jumps the aspect ratio from `1.022` (`PLAQUETTE`) to `1.783` (`BOND_X`) and `2.098` (`BOND_Z`).
3. **`36/36` Bare $\mathcal{O}(J_K^2)$ Repulsion & `EFT-3` BIC Victory:** Perturbative $\mathcal{O}(J_K^2)$ $U_{\mathrm{vort\text{-}vis}}^{(2)} > 0$ on `36/36` points, while `EFT-3` (`SeeSaw_Bond_Friedel_EFT`) beats `EFT-2` across all `36/36` BIC and leave-$R_{\max}$ holdouts (`1.24x--3.39x`).
4. **Open Non-Perturbative Track B Frontier (`[OPEN / CONJECTURE]`):** Whether $(1,1)$ attraction emerges self-consistently inside $r_0 \in [0.45, 0.75]\,a_{\mathrm{QSL}}$ belongs to the active non-perturbative Track B BdG solver (`the corresponding hypothesis check`).

---

## Chapter 6. Core Spectral Borrowing and Physical Electron Detection

*Transition from Ch. 5:* Bring together the spin-$1/2$ and spin-$3/2$ bilayers on the ultimate experimental question: **if a neutral Majorana sits on a vison in the middle of an empty honeycomb hexagon, how does an STM tip inject a physical electron into it?**

## 6.1 Universal Algebraic Core Mixing: Odd-Dimensional Matrix $A$ and Schur Complement `[PROVED]`

Coupling **one** isolated vison Majorana $\gamma_v$ to $N$ positive-energy $s$-wave CdGM core levels $d_n = \frac{1}{2}(\eta_{n,1} + \mathrm{i}\eta_{n,2})$ ($0 < \epsilon_0 < \epsilon_1 < \dots < \epsilon_{N-1}$) yields an **odd-dimensional** $(2N+1)\times(2N+1)$ real skew-symmetric matrix $A = -A^T$ ($H = \frac{\mathrm{i}}{4}\Gamma^T A \Gamma$):
$$
A = \begin{pmatrix} 0 & \mathbf{v}^T \\ -\mathbf{v} & A_{\mathrm{SC}} \end{pmatrix}, \qquad
\mathbf{v} = (a_0, b_0, \dots, a_{N-1}, b_{N-1})^T, \qquad
A_{\mathrm{SC}} = \bigoplus_{n=0}^{N-1} \begin{pmatrix} 0 & \epsilon_n \\ -\epsilon_n & 0 \end{pmatrix}.
$$
In the $3 \times 3$ truncation ($\epsilon = \epsilon_0, a = a_0, b = b_0$), $\det(\lambda \mathbf{1}_3 - \mathrm{i}A) = \lambda[\lambda^2 - (\epsilon^2 + a^2 + b^2)] = 0$, pinning one exact zero mode $\mathbf{z}_0 \propto (\epsilon, -b, a)^T$, repelling the core level to $\Omega = \sqrt{\epsilon^2 + a^2 + b^2}$, lowering the core vacuum energy by $\delta E_{\mathrm{core}} = -\frac{1}{2}(\Omega - \epsilon)$, and transferring core Majorana weight $w_{\mathrm{core}} = (a^2+b^2)/(\epsilon^2+a^2+b^2)$ with strictly equal particle and hole halves $w_p = w_h = \frac{1}{2}w_{\mathrm{core}}$.

To all orders in $N$ (`[PROVED]` via Jacobi's identity $\det A \equiv 0$ and Schur inversion $\mathbf{z}_{0,\mathrm{SC}} = z_{0,0}\,A_{\mathrm{SC}}^{-1}\mathbf{v}$, where $\mathbf{v}^T A_{\mathrm{SC}}^{-1}\mathbf{v} \equiv 0$ automatically by skew-symmetry):
$$
w_{\mathrm{core}}^{(N)} = \frac{\sum_{n=0}^{N-1} (a_n^2 + b_n^2)/\epsilon_n^2}{1 + \sum_{n=0}^{N-1} (a_n^2 + b_n^2)/\epsilon_n^2}.
$$
Because $\epsilon_n = (n + 1/2)\omega_0$, the $1/\epsilon_n^2$ series falls as $1, 1/9, 1/25, \dots$, so the lowest $n = 0$ CdGM mode captures $\sim 90\%$ of the weight! By contrast, a spinless chiral $p+\mathrm{i}p$ vortex brings its own MZM ($\nu_{\mathbb{Z}_2} = 1 + 1 \equiv 0 \pmod 2$), yielding an even $2\times 2$ block that splits both zero modes to $\pm|m|$ [Read & Green 2000].

## 6.2 Resolving the Hexagon-Center Puzzle and the Physical Lehmann Filter `[PROVED]`

1. **Double Superselection Barrier:** A bare $\mathrm{i}\gamma_v \eta_1$ term violates *both* electromagnetic fermion parity $(-1)^{N_e}$ and local $\mathbb{Z}_2$ gauge charge $D_j$. Generating $(a_n, b_n) \neq 0$ requires either Kondo Higgs condensation (`Class I`) or exact octupolar $\hat{v}_j = \pm 1$ locking (`Class II-B`).
2. **Hexagon Six-Vertex Ring Sum:** Although $W_{p_0} = -1$ sits at the empty hexagon center $\mathbf{R}_{p_0}$, $\gamma_v = \sum_j u_j^{\mathrm{MZM}}\gamma_j^0$ peaks on the **six perimeter honeycomb vertices** $|\mathbf{R}_j - \mathbf{R}_{p_0}| = a_{\mathrm{QSL}}$, right where the $l = -1/2$ annular CdGM core wave function peaks. Thus $(a, b)$ is a coherent discrete ring sum over the six vertices, whose $\pi$ vison monodromy cancels the superconducting half-flux phase winding $e^{\mathrm{i}\theta_j/2}$ around the co-centered $(1,1)$ composite.
3. **Physical Lehmann Spectroscopy & Experimental Controls:** Auxiliary $w_{\mathrm{core}}$ is not directly STM conductance; physical tunneling probes opposite-parity transitions in $P_G\mathcal{H}$:
   $$
   A_\sigma(\mathbf{r}, \omega) = \sum_n \Bigl[ |\langle n | \psi_\sigma^\dagger(\mathbf{r}) | 0 \rangle|^2 \delta(\omega - E_n + E_0) + |\langle n | \psi_\sigma(\mathbf{r}) | 0 \rangle|^2 \delta(\omega + E_n - E_0) \Bigr].
   $$
   Establishing electronic access experimentally therefore requires a **three-configuration differential control** comparing a **bare SC vortex $(0,1)$** (ordinary CdGM ladder), a **bare vison $(1,0)$**, and the **co-located $(1,1)$ composite**, tracked versus defect separation, parity, and bulk phase checks (`Level 1 -> Level 2 -> Level 3`).

---

## Chapter 7. Master Synthesis: Theorems, Numerics, and Open Frontiers

| Domain | Proved Theorems `[PROVED]` | Verified Numerics `[EXACT]` / `[VARIATIONAL]` / `[PERTURBATIVE]` | Unresolved / Open Frontiers `[OPEN / CONJECTURE]` |
| :--- | :--- | :--- | :--- |
| **Core Mechanism** | Odd $(2N+1)$ skew $\det A \equiv 0$; Schur complement $w_{\mathrm{core}}^{(N)}$; 6-vertex monodromy cancellation; double superselection barrier | Symbolic matrix-$A$ & Lehmann sum rules (`Gate P6`: `< 1.6e-15`) | Macroscopic $L \ge 20$ projected zero-bias $Z_{\mathrm{phys}}$ isolation from bare $(0,1)$ CdGM |
| **Microscopics** | Exact $d^4$ $(J, K, \Gamma, \Gamma')$; $\delta$-bias scaling & Null-DM; $\delta\bar{N}_i^{\mathrm{eff}}$ gauge identity; $d^1$ rival $> O^{xy}$ by $10J_H^2 t^2/D$ | $66$-state 4th-order BDL ($\le 7.8\times 10^{-10}\text{ eV}$); $816$-state triangle; $924$-state $W_p^{\mathrm{true}}$ (`<0.02%`) | Complete quantitative **interlayer Mott--SC Schrieffer--Wolff** tensor for concrete $4d/5d$ stacks |
| **Lateral Seam** | Arithmetic $\bar{v}$ threshold vs. geometric $\sqrt{v_R v_L}$ gap & $w_{\mathrm{KSL}}/w_{\mathrm{SC}} = v_{\mathrm{SC}}/v_{\mathrm{KSL}}$; `H12` spin-$1/2$ bilayer obstruction | `M3.1` CFT $\Delta(c_L+c_R)=-0.9880$, $127\times$ protection, `-0.11%` Bloch FSS, 3-col unzipping, `M3.2` 4-gate ratchet (`6.07 mK`) | **Spin-$3/2$ lateral junction numerics**; wider $(L_x \ge 16, n_y \ge 8)$ 2-plaquette conversion |
| **Spin-$1/2$ Bilayer** | $U_{\mathrm{K4}}$ breaking at $J_K, t \neq 0$; $50\%$ leakage parabola; $\kappa=0$ zero-$\pi$-flux obstruction; $\{C_{2x}, C_{2y}\}=0$ odd doublets | `39` tori static binding `-0.085..-0.033 K` vs. creation `+0.547..+0.600 K`; `VAP+Jastrow` + Block-Krylov `17/17` (`0.00024%` gap, $N\le 6$) | $L \ge 20$ projected spectroscopy (the projection verification gate Gate B); projected fate of doped $M_1$-stripe & `Cycle-2` hosts |
| **Spin-$3/2$ Quartet + Continuum SC** | Isometric projection $Q_{u,v}\mathcal{P}Q_{u,v} = 2^{-2N}Q_{u,v}$; $\langle\mathbf{J}_j\rangle \equiv 0$; **Static See-Saw Ultra-Locality** ($\mathcal{G}_{\theta^y}(0) \equiv 0$); Regime A duality | `168` exact $C=+1$ points; `1,080` SW $\hat{\tau}^z$-FM diagram; matched-gap chirality flip; Track A v2 **$r_0 \in [0.45, 0.75]a_{\mathrm{QSL}}$** + Löwdin $S^{-1/2}$, $y/x=0.855$, `36/36` `EFT-3` BIC & bare repulsion | **Track B non-perturbative $(1,1)$ continuum BdG**; **standalone open-boundary ribbon edge spectra** (currently `[LITERATURE]` only) |

---

## References and Repository Traceability

- Internal QSL program packs: `deliverables/seminar-2026-12-09/`, `deliverables/vison-vortex-mzm-guide/the core-coupling analysis`, and synchronized prep documents `01`, `03`--`09`.
- Published literature anchors: Kitaev (2006), Jackeli & Khaliullin (2009), Chen, Pereira, & Balents (2010), Read & Green (2000), Caroli, de Gennes, & Matricon (1964), Aasen *et al.* (2020), de Farias, de Carvalho, Miranda, & Pereira (2020), Kishony & Berg (2021), Freitas & Pereira (2022), Coleman, Panigrahi, & Tsvelik (2022--2026).

## Code and Further Reading

- Companion public course curriculum: [Kitaev QSL + Superconductor Track](../../seminars/qsl-superconductor/qsl-sc-problem-statement-and-geometries.html) and [Microscopic Derivations & Materials Track](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html).
- Related published bilayer essays: [Phenomenology, Spin-Bundle EFT, and Physical Projection](kslsc-phenomenology-eft-and-projection-foundation.html) and [Gutzwiller Projection, Jastrow Repair, and Lehmann Benchmarks](kslsc-projection-jastrow-and-wick-benchmarks.html).

