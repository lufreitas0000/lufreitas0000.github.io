---
id: "kslsc-phenomenology-eft-and-projection-foundation"
title: "Kitaev–Superconductor Bilayers: Phenomenology, Spin-Bundle EFT, and the Physical Projection Foundation"
subtitle: "Two four-state rooms, three universality regimes, the spin-bundle-twisted ℤ₂ gauge EFT on M \\ L, exact Gutzwiller projection and Jastrow sign repair, anticommuting C₂ₓ/C₂ᵧ Lehmann doublets, and momentum-resolved RPA stability"
date: "2026-12"
revised_at: "2026-12"
order: 95
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
prerequisites: "Second quantization, BCS superconductivity, the Kitaev honeycomb spin liquid, and the four-Majorana SO(4) parton representation."
conventions: "Natural units hbar = k_B = 1; AA-stacked honeycomb bilayer with canonical spin-1/2 operators S_j^a = sigma_j^a / 2 and electron spins s_j^a = (1/2) f_j^dag tau^a f_j. Kitaev exchange K_spin = 4 K_Pauli (ferromagnetic K_Pauli = -1 corresponds to K_spin = -4; positive Pauli exchange unit K_0 = |K_Pauli| = |K_spin| / 4, milli-exchange mK_0 = 10^{-3} K_0, hopping t = K_0 = 1). Chiral three-spin coupling obeys kappa_spin = 8 kappa_Pauli = -8 kappa_solver for the same counterclockwise oriented corner (single-particle Dirac gap Delta_sp(K) = 6 sqrt(3) |kappa_Pauli| = (3 sqrt(3)/4) |kappa_spin|). Interlayer antiferromagnetic Kondo exchange H_K = +2 J_K sum_j S_j . s_j = +J_K sum_j sigma_j . s_j carries identical J_K > 0 in spin-1/2 and Pauli normalizations. Strict pairing triad separates dimensionless 8N covariance Omega, dimensionless anomalous correlator F_j = <f_{j,dn} f_{j,up}>, and energy-valued pairing potential Delta_j in H_Delta = -sum_j (Delta_j f_{j,up}^dag f_{j,dn}^dag + H.c.)."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "superconductivity"
  - "effective-field-theory"
  - "gutzwiller-projection"
  - "quantum-spin-liquids"
keywords:
  - "Kitaev-superconductor bilayer"
  - "spin-bundle-twisted Z2 gauge EFT"
  - "meridional holonomy"
  - "anyon condensation"
  - "Gutzwiller projection"
  - "Jastrow variation after projection"
  - "wrong-sign Kitaev bond"
  - "non-Gaussian Yang 2-RDM"
  - "anticommuting joint pi-spin rotations"
  - "physical Lehmann spectroscopy"
  - "momentum-resolved RPA"
  - "canted Kondo-SDW stripe"
  - "Klein-four symmetry breaking"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-foundation-phase-eft-map.svg"
    alt: "Two-panel synthesis diagram showing (a) the local SO(4)_K x SO(4)_SC four-state rooms and three physical regimes across Kondo coupling and chemical potential, and (b) the spin-bundle-twisted Z2 gauge EFT on the vison-excised spacetime M \\ L with meridional holonomy -1, UV framing vs odd-Chern MZM separation, and anyon condensation hypotheses."
    caption: "Phenomenological and infrared structure of the Kitaev–superconductor bilayer: (a) local $\\mathrm{SO}(4)_K \\times \\mathrm{SO}(4)_{\\mathrm{SC}}$ kinematics separating the exact physical electron room from the gauge-redundant Kitaev spinon room, organizing three sharply distinct regimes across $(J_K, \\mu)$; (b) the spin-bundle-twisted $\\mathbb{Z}_2$ gauge EFT on $M \\setminus L$, showing why Abelian Chern–Simons–Higgs descriptions fail for non-Abelian Ising anyons and which microscopic hypotheses govern anyon condensation."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/feed/kslsc-foundation-projection-and-spectroscopy.svg"
    alt: "Two-panel synthesis diagram showing (a) the four-level exact D_j = +1 Gutzwiller projection ladder from 50% Gaussian parity leakage through PAV reversals and VAP wrong-sign Kitaev bonds to two-parameter physical Jastrow repair and Kondo-Mott Yang 2-RDM Wick failure, and (b) anticommuting C_2x, C_2y odd-parity doublets resolved by symmetry-closed Block Excitation-Krylov spectroscopy on N = 2, 4, 6 clusters."
    caption: "Exact physical Hilbert-space diagnostics beyond mean-field theory: (a) the $D_j = +1$ projection ladder revealing the universal wrong-sign (antiferromagnetic) Kitaev bond of Gaussian VAP, its complete repair by a two-parameter physical exponential Jastrow factor, and the $550\\%\\text{–}9{,}826\\%$ Kondo–Mott breakdown of Gaussian Wick factorization in the physical Yang pair 2-RDM; (b) why anticommuting joint $\\pi$-spin rotations $C_{2x}, C_{2y}$ protect exact odd-parity doublets even when $\\kappa \\neq 0$ breaks $\\mathcal{T}$, and how symmetry-closed Block Excitation-Krylov clears physical Lehmann spectroscopy within $0.08\\%\\text{–}0.10\\%$ of the six-site Hilbert space."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "An in-depth phenomenological, effective-field-theoretic, and exact-projection foundation for two-dimensional Kitaev–superconductor bilayers: building intuition from two four-state SO(4) rooms and three universality regimes, formulating the spin-bundle-twisted Z2 gauge EFT on vison-excised spacetime M \\ L, deriving perturbative symmetry obstructions, auditing Gutzwiller projection, Jastrow sign repair, and Kondo–Mott Wick breakdown, resolving anticommuting C_2x/C_2y physical Lehmann doublets, and scoping momentum-resolved RPA instabilities cleanly by epistemic status."
---

Before launching large-scale simulations of a strongly correlated heterostructure, it is worth pausing to ask a deceptively simple question: *what do we actually understand well enough to predict from physical intuition and effective field theory, and where does our current understanding remain only a conditional mean-field hypothesis?* In hybrid bilayers coupling a chiral Kitaev quantum spin liquid (KSL) to a conventional $s$-wave superconductor (SC) via local antiferromagnetic Kondo exchange, that distinction is unusually sharp—because exact operator theorems, continuum topological field theory, exact finite-cluster diagonalization, and auxiliary-Majorana mean-field theory all meet on the same lattice and do not always tell the same story.

This note consolidates our working foundation for the $AA$-stacked honeycomb Kitaev–superconductor bilayer into a single predictive framework. Every statement is explicitly separated into one of four epistemic categories: **proved exact operator or symmetry theorems**, **exact finite-cluster diagonalization and variational bounds**, **conditional unprojected mean-field diagnostics**, and **open thermodynamic conjectures**. The goal is not merely to catalog calculations, but to provide a clear physical mental image—how the degrees of freedom lock together, what topological field theory fixes universally, what exact Gutzwiller projection preserves or overturns, and which quantitative rules of thumb survive rigorous adversarial testing.

## 1. The Physical Mental Image: Two Four-State Rooms and Three Universality Regimes {#mental-image}

Picture every site $j$ of the $AA$-stacked honeycomb lattice as **two four-state rooms stacked vertically on top of one another**, coupled by an antiferromagnetic Kondo rung $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j$ $= +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$ ($J_K > 0$):

- **The bottom room (Kitaev spin liquid):** Physically, each localized magnetic moment is only a two-state spin-$\tfrac{1}{2}$ ($\mathcal{H}_{\mathrm{spin},j} \cong \mathbb{C}^2$). Representing spin fractionalization with four Hermitian Majorana operators $\gamma_j = (\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z)^T$ $\equiv (c_j, b_j^x, b_j^y, b_j^z)^T$ doubles the local space to four dimensions, $\mathcal{F}_j^K = \mathcal{F}_{+,j}^K \oplus \mathcal{F}_{-,j}^K$. The even-parity half ($D_j = b_j^x b_j^y b_j^z c_j = +1$) is the exact physical spin doublet generated by $\hat{\mathbf{L}}_j$; the odd-parity half ($D_j = -1$) is an unphysical mirror doublet governed by an independent $\mathrm{SU}(2)_R$ parton gauge algebra $\hat{\mathbf{R}}_j$.
- **The top room (superconducting electrons):** Directly above sits a spinful conduction electron site $f_{j\sigma}$ ($\sigma \in \{\uparrow, \downarrow\}$). Its physical Fock space $\mathcal{F}_j^{\mathrm{SC}} \cong \mathbb{C}^4$ is *already* four-dimensional: its odd-occupancy half ($n_j = 1$) carries the physical electron spin $\mathbf{s}_j$, while its even-occupancy half ($n_j \in \{0, 2\}$) carries physical charge and Cooper-pair fluctuations—with **zero unphysical states**.

Using the exact Coleman–Miranda–Tsvelik bijection (Coleman–Miranda–Tsvelik 1994) to pack $(f_{j\uparrow}, f_{j\downarrow})$ into four Hermitian electron Majoranas $d_j = (d_j^0, d_j^x, d_j^y, d_j^z)^T$ combines both layers into an eight-Majorana local spinor $\Gamma_j = (\gamma_j \mid d_j)^T$ obeying $\{\Gamma_i^\mu, \Gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$. Remarkably, **both layers are organized by the exact same six universal $\mathfrak{so}(4)$ generator matrices** $(\mathsf{L}^a, \mathsf{R}^a)$ `[Exact theorem]`: the left ideal generates physical spin in both rooms ($\hat{L}_j^a$ in the KSL, $\hat{s}_j^a$ in the SC), while the right ideal generates the unphysical $\mathrm{SU}(2)_R$ gauge algebra in the KSL and physical charge/Anderson pseudospin $\hat{I}_j^a$ in the SC.

### Microscopic Hamiltonian, Pairing Ensembles, and FM vs. AFM Inequivalence

Working in natural units $\hbar = k_B = 1$ with bulk energies intensive per honeycomb site ($e = E/N$), the exact physical Hamiltonian acting on $\mathcal{H}_{\mathrm{phys}} = \mathcal{H}_{\mathrm{spin}} \otimes \mathcal{F}^{\mathrm{SC}}$ reads

$$
\begin{aligned}
H_{\mathrm{phys}} &= H_{\mathrm{KSL}} + H_{\mathrm{SC}} + H_K, \\
H_{\mathrm{KSL}} &= K_{\mathrm{spin}} \sum_{\langle ij\rangle_a} S_i^a S_j^a
  - \kappa_{\mathrm{spin}} \sum_{\langle ijk\rangle_{\mathrm{cyc}}} S_i^a S_j^c S_k^b \\
  &= K_{\mathrm{Pauli}} \sum_{\langle ij\rangle_a} \sigma_i^a \sigma_j^a
  - \kappa_{\mathrm{Pauli}} \sum_{\langle ijk\rangle_{\mathrm{cyc}}} \sigma_i^a \sigma_j^c \sigma_k^b, \\
H_K &= +2 J_K \sum_{j} \mathbf{S}_j \cdot \mathbf{s}_j
  = +J_K \sum_{j} \boldsymbol{\sigma}_j \cdot \mathbf{s}_j,
\end{aligned}
$$

with exact spin-$\tfrac{1}{2}$-to-Pauli bridges $K_{\mathrm{spin}} = 4 K_{\mathrm{Pauli}}$ and $\kappa_{\mathrm{spin}} = 8 \kappa_{\mathrm{Pauli}}$ (`[Exact]`). Throughout numerical comparisons we adopt the ferromagnetic Pauli exchange unit $K_0 = |K_{\mathrm{Pauli}}| = -K_{\mathrm{Pauli}} = 1$ ($K_{\mathrm{spin}} = -4$), electron hopping $t = 1$, and milli-exchange units $\mathrm{m}K_0 = 10^{-3} K_0$. In the chiral term, care with the sign convention is essential because gap magnitudes $\Delta_{\mathrm{sp}}(\mathbf{K}) = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$ $= \frac{3\sqrt{3}}{4}|\kappa_{\mathrm{spin}}|$ are blind to chirality: when a lattice solver defines $H_\kappa = +\kappa_{\mathrm{solver}} \sum_{\mathrm{CCW}} \sigma_i^a \sigma_j^c \sigma_k^b$ on the same counterclockwise oriented corner, exact operator equality enforces the signed bridge

$$
\begin{aligned}
\kappa_{\mathrm{Pauli}} &= -\kappa_{\mathrm{solver}}, \\
\kappa_{\mathrm{spin}} &= 8 \kappa_{\mathrm{Pauli}} = -8 \kappa_{\mathrm{solver}},
\end{aligned}
$$

so a baseline solver input $\kappa_{\mathrm{solver}} = +0.15$ corresponds to $\kappa_{\mathrm{Pauli}} = -0.15$ and $\kappa_{\mathrm{spin}} = -1.20$.

Two structural distinctions govern the microscopic physics before any approximation is made:

1. **Strict pairing triad and Type-A vs. Type-B superconductivity (`[Exact]`):** We separate the dimensionless $8N\times 8N$ Majorana covariance $\Omega$, the dimensionless local $s$-wave anomalous expectation $F_j \equiv \langle f_{j\downarrow} f_{j\uparrow}\rangle$ ($|F_j| \le \frac{1}{2}$), and the energy-valued pairing potential $\Delta_j$ in $H_\Delta = -\sum_j(\Delta_j f_{j\uparrow}^\dagger f_{j\downarrow}^\dagger + \mathrm{H.c.})$. Physically, a **Type-A (proximity-induced)** superconductor fixes $\Delta_j = \Delta_0$ externally, explicitly breaking $U(1)_{\mathrm{EM}} \to \mathbb{Z}_2^F$ and doing source work $\partial e^{(A)}/\partial\Delta_0 = -2\operatorname{Re} F_j$. By contrast, a **Type-B (intrinsic attractive-Hubbard)** monolayer $H_{\mathrm{SC}}^{(B)} = H_0^{\mathrm{SC}}(\mu_B)$ $- U_{\mathrm{SC}}\sum_j n_{j\uparrow} n_{j\downarrow}$ ($U_{\mathrm{SC}} > 0$) preserves $U(1)_{\mathrm{EM}}$ microscopically, possesses an exact staggered $\mathrm{SU}(2)_\eta$ pseudospin degeneracy between $s$-wave pairing and sublattice charge order at half filling $\tilde{\mu} = \mu_B + \frac{1}{2}U_{\mathrm{SC}} = 0$, and requires $U_{\mathrm{SC}} > U_c^{\mathrm{Dirac}} \approx 2.237\,t$ to open a BCS gap at the neutral Dirac point.
2. **Ferromagnetic vs. antiferromagnetic Kitaev bilayers are physically distinct (`[Exact]`):** For the pure honeycomb Kitaev model ($J_K = 0$), Kitaev's four-cell Klein-four $\pi$-rotation $U_{\mathrm{K4}} = \bigotimes_j \sigma_j^{g_j}$ maps ferromagnetic ($K_{\mathrm{Pauli}} < 0$) onto antiferromagnetic ($K_{\mathrm{Pauli}} > 0$) exchange *at fixed chiral coupling* $\kappa_{\mathrm{Pauli}} \mapsto +\kappa_{\mathrm{Pauli}}$ (whereas a naive full spin inversion on one sublattice violates local $\mathfrak{su}(2)$ commutators). Once $J_K, t \neq 0$, this equivalence breaks: rotating only local spins renders $H_K$ site- and axis-anisotropic, while rotating both layers jointly turns uniform hopping into bond-dependent $\mathrm{SU}(2)$ spin-orbit hopping. At second order in $J_K$, integrating out the KSL generates a repulsive onsite Hubbard shift $+3 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{loc}}(0) n_{j\uparrow} n_{j\downarrow}$ alongside a nearest-neighbor compass exchange $-4 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{NN}}(0) \sum_{\langle ij\rangle_a} s_i^a s_j^a$ whose sign flips cleanly between ferromagnetic and antiferromagnetic Kitaev hosts.

### Three Universality Regimes

From these exact kinematics, three physically distinct regimes organize the bilayer phase diagram across Kondo coupling $J_K$ and chemical potential $\mu$:

1. **Weak Kondo ($J_K \ll \Delta_{2v}, \Delta_{\mathrm{SC}}$) — Deconfined Intact-Flux Bilayer (`Ising` $\boxtimes$ `sVec`):** Because every single Kitaev spin $\sigma_j^\alpha$ anticommutes with the two adjacent plaquettes and creates a gapped two-vison pair ($\Delta_{2v} \approx 0.26\,K_0$), the layers remain adiabatically decoupled at weak $J_K$ with intact bulk flux ($\langle W_p\rangle \to +1$), topological entanglement entropy $\gamma_{\mathrm{TEE}} = \ln 2$, and chiral central charge $c_- = \frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{solver}})$ (`[Exact perturbative stability]`).
2. **Strong Kondo ($J_K \gg K_0, t, \Delta_0$) near half filling — Flux-Melted Kondo-Singlet Insulator (`sVec`, $c_- = 0$):** Local antiferromagnetic singlets bind with exact atomic energy $-\frac{3}{2} J_K$ per site (`[Exact]`), pin one electron per site ($n_j \to 1$), suppress double occupancy and Cooper-pair off-diagonal long-range order ($\lambda_0^{\mathrm{Yang}} \to 0$), melt plaquette flux ($\langle W_p\rangle \to 0$) via exact $+J_K/2$ inter-flux mixing, and open a large singlet-breaking parity gap $\Delta E_{\mathrm{phys}} \sim 2 J_K$.
3. **Strong Kondo + Heavy Hole Doping (Type B, $\mu \lesssim -1.43\,K_0$, $J_K = 3.2\,K_0$) — Heavy-Fermi-Liquid Metal & $M_1$-Stripe Instability:** Pulling electrons away from half filling melts the self-consistent $s$-wave gap ($\Delta_{\mathrm{SC}} \to 0$) and produces a heavy-Fermi-liquid Fermi surface—resembling the fractionalized-Fermi-liquid to heavy-fermion competition studied in Kitaev–Kondo lattices (Seifert–Meng–Vojta 2018)—that nests at $\mathbf{q}^* = M_1, M_2$ in unprojected mean-field theory, driving a period-2 canted Kondo–SDW stripe carrying a weak secondary staggered pair-density-wave modulation (`[Conditional MF]`; survival under exact $D_j = +1$ projection remains an `[Open conjecture]`).

## 2. The Spin-Bundle-Twisted $\mathbb{Z}_2$ Gauge EFT on $M \setminus L$ {#spin-bundle-eft}

To predict universal topological properties—flux statistics, edge thermal Hall response, Majorana zero modes, and anyon condensation—without leaning on fragile mean-field artifacts, we need the right infrared effective field theory (EFT).

A common pitfall in the literature is trying to model the chiral Kitaev layer coupled to a superconductor with a purely Abelian $K$-matrix Chern–Simons–Higgs theory (such as a bosonic $U(1)_2$ semion theory). **That description cannot capture the spin-$\tfrac{1}{2}$ chiral Kitaev spin liquid** (`[Exact TQFT obstruction]`):

- First, the chiral Kitaev phase carries non-Abelian Ising topological order $\mathcal{C}_{\mathrm{KSL}} = \{1, \psi, \sigma\}$ with quantum dimension $d_\sigma = \sqrt{2} \notin \mathbb{Z}$, fusion rule $\sigma \times \sigma = 1 + \psi$, and half-integer chiral central charge $c_- = \pm \frac{1}{2}$—none of which can arise from an Abelian $K$-matrix action.
- Second, a single real $(2+1)\mathrm{D}$ two-component Majorana fermion $\chi$ **cannot couple minimally to a $U(1)$ gauge field $a_\mu$ through a vector current**, because $C\gamma^\mu$ is symmetric and $\bar{\chi}\gamma^\mu\chi \equiv 0$ identically.

Instead, the dynamical $\mathbb{Z}_2$ gauge field $a$ couples to $\chi$ purely as a **discrete $\mathbb{Z}_2$ sign-twist of the real Majorana spin bundle**, shifting the background spin structure $\eta \mapsto \eta + a$. Without visons, $a \in H^1(M, \mathbb{Z}_2)$ is flat on spacetime $M$. Inserting a vison worldline $L \subset M$ via the dual Wilson line $\exp(\mathrm{i}\oint_L b)$ inside the level-2 BF sector $\frac{2}{2\pi} a \wedge \mathrm{d}b$ enforces a flat $\mathbb{Z}_2$ connection $a \in H^1(M \setminus L, \mathbb{Z}_2)$ on the **excised spacetime** $M \setminus L$ with prescribed meridional holonomy $\exp(\mathrm{i}\oint_{\mu_L} a) = -1$ (reversing Majorana parallel-transport sign across branch sheets ending on $L$, since $\mu_L$ would be contractible in $M$ without excising $L$):

$$
\begin{aligned}
Z_{\mathrm{EFT}}[M, L; \eta, g] &= \int \mathcal{D}a\,\mathcal{D}b\,\mathcal{D}\chi\;
  \exp\!\Bigl(\mathrm{i} S_{\mathrm{EFT}}[\chi, a, b, \omega; \eta] + \mathrm{i}\oint_L b\Bigr), \\
S_{\mathrm{EFT}} &= \int_M \left[
  \frac{\mathrm{i}}{2}\bar{\chi}\bigl(\gamma^\mu D_\mu^{(\eta+a)} + m_\chi\bigr)\chi
  + \frac{2}{2\pi} a \wedge \mathrm{d}b
  + \frac{c_-^{\mathrm{UV}}}{96\pi}\operatorname{Tr}\!\left(\omega \wedge \mathrm{d}\omega + \frac{2}{3}\omega^3\right)
\right],
\end{aligned}
$$

where $D_\mu^{(\eta+a)}$ is the spin-connection covariant derivative on sections of the $\mathbb{Z}_2$-twisted real spinor bundle $(\eta + a)$ over $M \setminus L$.

### Separating the Three Ultraviolet Lattice Inputs

Using this EFT predictively requires keeping three distinct ultraviolet (UV) lattice contributions cleanly separated (`[Exact EFT / TQFT framework]`):

1. **Continuum Dirac mass $m_\chi$:** Fixes only the *change* in topological response across a gap closing $m_\chi = 0$.
2. **Gravitational Chern–Simons framing $c_-^{\mathrm{UV}}$:** Encodes the absolute metric/framing contribution to the quantized thermal Hall conductance $c_- = \frac{1}{2}\nu_{\mathrm{BdG}}$ $= \frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{solver}})$ $= -\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$ (with zero background contribution from the conventional $s$-wave SC).
3. **Odd lattice Majorana Chern number ($\nu_{\mathrm{BdG}} \in \{\pm 1\}$):** The *unpaired* Majorana zero mode bound to the vison worldline $L$—which generates the non-Abelian $\sigma$ twist defect (Jackiw–Rossi 1981; Read–Green 2000; Kitaev 2006)—follows from the odd bulk Chern number of the $\mathbb{Z}_2$-gauge-charged lattice Majoranas rather than from the gravitational counterterm alone. Around a point vison, antiperiodic angular boundary conditions ($l = -1/2$) yield the exact continuum radial localization length $\xi_{\mathrm{MZM}} = v_F / m = |K_{\mathrm{Pauli}}| / (6|\kappa_{\mathrm{Pauli}}|)$ and core-regulated weight $u_{\mathrm{reg}}(r) \propto \mathrm{e}^{-r/\xi_{\mathrm{MZM}}}/(r^2 + r_c^2)^{1/4}$, matching open-disk diagonalization within $\sim 20\%$ once $\xi_{\mathrm{MZM}} \gtrsim a$.

### Anyon Condensation and Its Two Explicit Physical Hypotheses

When interlayer hybridization identifies the emergent KSL fermion $\psi$ with the transparent physical Bogoliubov quasiparticle $f$ through condensation of the composite boson $b_{\mathrm{comp}} = \psi \boxtimes f$ (topological spin $h = \frac{1}{2} + \frac{1}{2} \equiv 0 \pmod{1}$), the topological line content collapses from $\mathrm{Ising} \boxtimes \mathbf{sVec}$ to the trivial fermionic sector $\mathbf{sVec}$ (Fradkin–Shenker 1979; Burnell 2018; Aasen et al. 2020; Pereira–Egger 2020; Kishony–Berg 2021). Bare isolated visons $\sigma$ braid nontrivially with $b_{\mathrm{comp}}$ and confine ($\gamma_{\mathrm{TEE}}: \ln 2 \to 0$).

Two extra physical hypotheses are essential to avoid over-interpreting this condensation picture:

- **Line content alone does not determine $c_-$:** Reducing anyon lines to $\mathbf{sVec}$ leaves the invertible fermionic phase $c_- \in \frac{1}{2}\mathbb{Z}$ unfixed; it must be computed microscopically. In a bulk-gapped $\nu_{\mathrm{tot}} = \pm 1$ condensed window, Kitaev's framing-anomaly argument keeps $c_-^{\mathrm{tot}} = \pm\frac{1}{2}$ and enforces an odd Class-D parity of Ramond zero modes on an excised disk with odd flux; by contrast, the uniform strong-Kondo `I4` singlet insulator closes and reopens the bulk gap into the trivial phase $c_- = 0$.
- **Electromagnetic flux locking requires an active, finite-stiffness superconducting vortex sector:** Locking the $\mathbb{Z}_2$ gauge field to the superconducting phase ($a \leftrightarrow A^{\mathrm{EM}} \pmod{\mathbb{Z}_2}$, the transmutation mechanism proposed in Lin 2024) confines standalone superconducting $\pi$-vortices $(0,1)$ and standalone visons $(1,0)$ while deconfining co-centered $(1,1)$ vison–vortex composites whose double-cover spinor monodromy cancels, $\mathcal{H}_{\mathcal{C}}(n_v, m_v) = (-1)^{n_v + m_v}\mathbf{1}_4$. In an ungauged static BCS setting, an isolated finite-energy composite requires an extrinsic $\pi$-vortex; only when superconducting phase stiffness remains finite inside a gapped $\nu_{\mathrm{tot}} = \pm 1$ window can dynamical flux locking operate.

This also clarifies the sharp dichotomy between **Class I (spin-$\tfrac{1}{2}$ dipolar Kitaev)** and **Class II ($j_{\mathrm{eff}} = 3/2$ quadrupolar)** QSL–SC bilayers (de Farias et al. 2020). In Class I, $\{\sigma_j^\gamma, \hat{u}_{jl}^{\gamma'}\} \neq 0$ ($\gamma \neq \gamma'$) forces Kondo coupling to flip $\mathbb{Z}_2$ fluxes, gapping out weak-$J_K$ hybridization ($J_c > 0$). In the fine-tuned Class II $\mathrm{Cl}(6)$ limit where octupolar moments commute with all gauge links and a local parity $\hat{v}_j$ is strictly conserved, hybridization activates thresholdlessly ($J_c \to 0$) and induces mixed odd-frequency/even-frequency triplet pairing—a mechanism strictly absent in dipolar spin-$\tfrac{1}{2}$ Kitaev bilayers unless gauge-commuting perturbations are engineered.

## 3. Perturbative Anatomy & Symmetry Obstructions: How a Superconductor Feels a Vison {#perturbative-vison}

Before invoking Higgs condensation at strong $J_K$, ask the cleanest controlled question: *place a minimal six-site $s$-wave superconducting hexagon ($\Phi_{\mathrm{ext}} = 0$, real hopping $t > 0$, gap $\Delta > 0$) directly on top of an isolated vison ($W_{p_0} = -1$) in an infinite 2D Kitaev spin liquid at $T = 0$. How does the SC feel the vison at weak $J_K \ll \Delta_{2v}$?*

Integrating out the gapped KSL ground state via exact Schrieffer–Wolff perturbation theory (Bravyi–DiVincenzo–Loss 2011) maps local KSL spin operators into gauge-invariant KSL spin correlators (`[Exact perturbative regime]`):

1. **$O(J_K^1)$ — Strictly zero:** Every $\sigma_m^\alpha$ creates two visons, so $\langle\sigma_m^\alpha\rangle_{\mathrm{KSL}} = 0$.
2. **$O(J_K^2)$ — Vison-modulated Kitaev spin–spin exchange:** Because the KSL dynamical spin correlator is strictly nearest-neighbor and bond-diagonal (Baskaran–Mandal–Shankar 2007), virtual two-vison pairs imprint a real, time-reversal-even Ising exchange directly onto the SC electron spins, $H_{\mathrm{eff}}^{(2)} =$ $-\sum_{\langle mn\rangle_\alpha \subset p_0} J_{\mathrm{eff},\alpha}(W_{p_0})\, s_m^\alpha s_n^\alpha$ $+ \delta\mu^{(2)}(W_{p_0})\sum_m \mathbf{s}_m^2$, with $J_{\mathrm{eff},\alpha}(-1) \neq J_{\mathrm{eff},\alpha}(+1)$ because the vison suppresses the local bond correlator ($\langle \sigma_i^\alpha\sigma_j^\alpha\rangle$ drops from $+0.52487$ to $+0.48387$ at $\kappa = 0$).
3. **$O(J_K^3)$ — Zero at $\kappa = 0$; chiral Haldane flux at $\kappa \neq 0$:** Three distinct spins return to the same flux sector only on a connected corner $(i \stackrel{\alpha}{-} j \stackrel{\beta}{-} k)$ with complementary middle spin $\gamma$. At $\kappa = 0$, time-reversal and bipartite symmetries kill this term identically; turning on $\kappa \neq 0$ activates $\langle \sigma_i^\alpha \sigma_j^\gamma \sigma_k^\beta\rangle \propto \kappa$ ($+0.11186$ flux-free vs. $+0.04121$ with a vison at $\kappa_{\mathrm{Pauli}} = +0.10$), imprinting an $O(J_K^3 \kappa)$ chiral flux.
4. **$O(J_K^6)$ — Direct six-spin ring coupling to $W_{p_0}$:** Selecting the outward spin component $(x,y,z,x,y,z)$ around the six perimeter sites reproduces literally $\sigma_0^x\sigma_1^y\sigma_2^z\sigma_3^x\sigma_4^y\sigma_5^z = W_{p_0}$, generating $H_{\mathrm{eff}}^{(6,\mathrm{ring})} = J_6 W_{p_0} s_0^x s_1^y s_2^z s_3^x s_4^y s_5^z$ ($J_6 \sim J_K^6/\Delta_{2v}^5$) whose sign flips directly between $W_{p_0} = +1$ and $-1$.

### The $\kappa = 0$ Zero-$\pi$-Flux Obstruction

Does weak Kondo coupling at $\kappa = 0$ ever imprint a Peierls $\pi$-flux onto the SC electrons? **No—strictly zero at every finite order in $J_K$** (`[Exact theorem]`):

- Every gauge-invariant KSL spin correlator depends solely on $\{W_p\}$ and is invisible to the KSL gauge string, preserving the spin–orbit six-fold rotation $C_6^{\mathrm{so}}$ around $p_0$.
- Combined with physical Kramers time reversal $\mathcal{T}_{\mathrm{phys}}$ ($\mathcal{T}_{\mathrm{phys}}^2 = -1$) and the bulk SC gap $\Delta > 0$, integrating out the vison bath produces a strictly real, bond-uniform static effective hopping $t_{m,m+1}^{\mathrm{eff}} = t + \delta t(J_K, W_{p_0}) \in \mathbb{R}$.
- Hence the loop product is strictly positive, $\prod_{m=0}^5 t_{m,m+1}^{\mathrm{eff}} = (t + \delta t)^6 > 0$, forcing $\Phi_{\mathrm{eff}} = 0 \pmod{2\pi}$ identically (confirmed to $< 10^{-12}$ in exact $2^{12} = 4{,}096$-state Fock diagonalization).

Bypassing this theorem in mean-field theory requires condensing a $\mathbb{Z}_2$-gauge-charged hybridization bilinear $\zeta \neq 0$, which drops the exact canonical quartic fluctuation operator

$$
\delta H_{K,m}^{\mathrm{fluct}} = \frac{J_K}{4}\sum_\sigma \bigl(\mathrm{i}\,\delta\hat{\mathcal{V}}_{m\sigma}^\dagger\,\delta\hat{\mathcal{Z}}_{m\sigma}^0 + \mathrm{H.c.}\bigr)
$$

and fixes the $\mathbb{Z}_2$ gauge prior to Gutzwiller projection. Once that saddle point is fixed, integrating out the infinite KSL plane via the Green's function Schur complement $\Sigma_{\mathrm{KSL}}(\omega) =$ $W_{\mathrm{hyb}} G_{\mathrm{KSL}}^{(p_0,p_0)}(\omega) W_{\mathrm{hyb}}^\dagger$ is exact for the quadratic model and transfers a genuine $\pi$-flux plus a $14.2\times$ zero-bias LDOS resonance at $\kappa \neq 0$ (`[Conditional MF]`)—making the physical projection test below indispensable.

### Why No Uniform Rescaling Maps Unprojected Mean Field onto Physical Thermodynamics

On a single isolated rung ($K = t = 0$, $N = 1$), exact $D = +1$ physics gives Kondo singlet energy $-\frac{3}{2} J_K$ and crossing $J_K^* = \frac{2}{3}\sqrt{\mu^2 + \Delta_0^2}$, whereas constrained Gaussian `HS+λ` mean-field theory yields $-\frac{3}{4} J_K$ and $J_K^{*,\mathrm{MF}} = \frac{4}{3}\sqrt{\mu^2 + \Delta_0^2}$—an exact factor of $2$ arising from $50\%$ local parity leakage (`[Exact]`). One might be tempted to predict physical lattice transitions by simply halving mean-field critical couplings. **Exact strong-Kondo asymptotics disprove any uniform rescaling** (`[Exact]`): once $t, K \neq 0$, exact-to-Gaussian ratios diverge by observable, taking values $(2, \frac{1}{2}, \infty, \frac{1}{8})$ across Kondo binding, hopping renormalization, virtual $O(K^2/J_K)$ Kitaev bond energy (completely absent in Gaussian theory), and higher-order correlations. Physical crossover thresholds must therefore be measured directly in $\mathcal{H}_{\mathrm{phys}}$.

## 4. Exact $D_j = +1$ Gutzwiller Projection, Jastrow Sign Repair, and Wick Breakdown {#projection-and-jastrow}

Five foundational projection theorems govern the passage from enlarged $8N$-Majorana Gaussian parents $|\Phi\rangle$ to physical states $P_G|\Phi\rangle = \bigl(\prod_j \frac{1+D_j}{2}\bigr)|\Phi\rangle$ (`[Exact theorems]`, cross-checked to $< 10^{-13}$ between independent Pfaffian subset-sum oracles, zero-Pfaffian enlarged-Fock Jordan–Wigner projectors, and full-flux sparse exact diagonalization on $N = 1, 2, 4, 6$):

1. **Positive-Casimir duality:** On every site, $\hat{\mathbf{G}}_j^2 = \hat{\mathbf{R}}_j^2 = \frac{3}{4} P_{-,j}$ and $\hat{\mathbf{S}}_j^2 = \hat{\mathbf{L}}_j^2 = \frac{3}{4} P_{+,j}$ hold identically. Enforcing $\langle \hat{\mathbf{G}}_j\rangle = \mathbf{0}$ only centers the unphysical shadow; a maximally mixed unphysical doublet has $\langle \hat{\mathbf{G}}_j\rangle = \mathbf{0}$ yet $100\%$ leakage ($\ell_j = 1$).
2. **Exact $50\%$ local Gaussian leakage:** For any Gaussian covariance, local parity leakage obeys $\ell_j = \frac{1}{2} - 2|\mathbf{m}_j|^2 + 2|\mathbf{q}_j|^2$ (with $\mathbf{m}_j = \langle \hat{\mathbf{L}}_j\rangle$, $\mathbf{q}_j = \langle \hat{\mathbf{R}}_j\rangle$), locking every unpolarized, gauge-neutral Gaussian parent to $\ell_j = \frac{1}{2}$ on every site and obeying the union bound $\max_j \ell_j \le 1 - w \le \min(1, \sum_j \ell_j)$.
3. **Elitzur's exact selection rule:** Because $\{\mathbf{Z}_j, D_j\} = 0$, bare hybridization vanishes identically in every physical state, $\langle \mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$ (Elitzur 1975).
4. **Zero-weight parity obstructions:** Nonzero local physical weight ($1 - \ell_j = \frac{1}{2}$) does not guarantee nonzero global projection weight $w = \langle \Phi | P_G | \Phi\rangle$. On a two-site dimer with intersite pairing $\chi = (-1,+1,+1,+1)$, on the Pedrocchi–Chesi–Loss uniform PBC four-site torus (Pedrocchi–Chesi–Loss 2011), and on half of the eight dangling-bond vacua of the six-site open hexagon, global parity interference drives $w \equiv 0$ identically—requiring explicit weight and subset-sum conditioning guards (`cond = w_abs / w`).
5. **Essential inter-flux mixing at finite $J_K$:** On the six-site open hexagon, $+J_K \sigma_0^z s_0^z$ couples exact $W_p = +1$ and $W_p = -1$ spin states with matrix element **$+J_K/2$** (`< 10^{-15}`). Freezing $W_p = +1$ in fixed-flux ED misses `+0.350 K_0/site` at $J_K = 1.5$ and **`+2.293 K_0/site`** at $J_K = 3.0$ while artificially pinning $\langle W_p\rangle = +1$.

### The Projection Ladder: PAV Inversions, Gaussian VAP, and the Universal Wrong-Sign Kitaev Bond

Evaluating exact physical observables across $N = 2$ (dimer) and $N = 4$ (2D APBC torus, $\dim = 2{,}048$/parity) for both Type-A and Type-B pairing exposes a remarkably clean hierarchy (`[Exact finite-N ED]` + `[Variational bound]`):

- **Fixed-parent PAV is neither optimal nor invariant:** Projecting unprojected mean-field saddles directly (`PAV`) sits far above exact full-flux ED across the crossover (`+1.546 K_0/site` error at $J_K = 3.0$ on $N = 4$ Type A) and reverses unprojected ordering dramatically—for example, on $N = 4$ Type B at $J_K = 3.0$, converged same-parity modulated parents that beat uniform `I4` unprojected by `264–344 mK_0/site` collapse under $P_G$ to near-zero fidelity (`0.0000` and `0.0509`) while `I4` wins projected by `597–932 mK_0/site`. Likewise, fixed-parent PAV favors `2Rz` over `I4`, yet re-optimizing the Gaussian parent *after* projection collapses that split.
- **Bounded multi-start Gaussian VAP exposes a universal sign obstruction:** Minimizing $E_{\mathrm{phys}} = \langle\Phi|P_G H_{\mathrm{phys}} P_G|\Phi\rangle / w$ over the 10-parameter symmetric-parent family strictly improves over all four PAV controls (`I4`/`2Rz`, Lagrange multipliers on/off) on `31/33` benchmark rows (tying on the two Type-A $J_K = 0$ rows) and narrows the `I4`/`2Rz` split to `<= 1.53e-4 K_0/site` on $N = 4$ Type A (`<= 3.38e-4` Type B) for $J_K \ge 3.0$. Yet **projected Gaussian VAP universally produces an unphysical negative (antiferromagnetic) Kitaev bond** $\langle\sigma_i^\alpha\sigma_j^\alpha\rangle < 0$ across the entire Kondo-singlet regime on both $N = 2$ and $N = 4$ (for instance, `-0.040` vs. exact ED `+0.115` at $N = 4$ Type A, $J_K = 3.0$). Physically, a projected fermionic Gaussian state builds strong onsite Kondo singlets out of pair-hopping fluctuations, leaving residual intersite spin correlations governed by fermionic Pauli antisymmetry—which always picks the antiferromagnetic sign.
- **Two-parameter physical exponential Jastrow repairs the sign everywhere:** Acting directly in $\mathcal{H}_{\mathrm{phys}}$ with a strictly monotone two-parameter spin-and-Kondo Jastrow factor (Capello et al. 2005),

$$
|\Psi_{\mathrm{VAP+J}}\rangle = \exp\bigl(\eta_K B_K + \eta_J B_{\mathrm{Kondo}}\bigr)\, P_G |\Phi_{\mathrm{VAP}}\rangle,
$$

where $B_K = \sum_{\langle ij\rangle_\alpha} \sigma_i^\alpha\sigma_j^\alpha$ and $B_{\mathrm{Kondo}} = \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$, introduces zero gauge leakage, stays strictly variational ($E_{\mathrm{VAP+J}} \le E_{\mathrm{VAP}}$ on `33/33` rows), **flips 100% of Kondo-regime Kitaev bonds back to the positive ferromagnetic ED sign** (`+0.107` vs. ED `+0.115` on $N = 4$ at $J_K = 3.0$), recovers **`98.9%–99.9%`** ($N = 2$) and **`84.6%–97.1%`** ($N = 4$) of the ED-to-VAP energy gap for $J_K \ge 2.5$, and at weak $J_K \in \{0.5, 1.0, 1.5\}$ on $N = 4$ Type A uses $\eta_J < 0$ to capture **`73.1%`, `72.9%`, and `79.3%`** of the exact second-order perturbation shift $-0.0314673\,J_K^2\,K_0/\text{site}$ (total $E_{\mathrm{VAP+J}} - E_0$ reaching `85.3%–96.7%`).

### Kondo–Mott Breakdown of Gaussian Wick Factorization and Type-B Particle-Number Obstruction

Two sharp non-Gaussian diagnostics emerge directly from the exact physical states (`[Exact finite-N]`):

1. **Exact physical Yang 2-RDM Wick failure (`550%–9,826%`):** Evaluate the physical pair reduced density matrix $C_{ij} = \langle f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger f_{j\downarrow} f_{j\uparrow}\rangle$ (Yang 1962) against its Gaussian Wick factorization $C_{\mathrm{Wick}}$. In Type A at $J_K = 0$, Gaussian Wick holds to $< 10^{-15}$. Once local Kondo singlets form ($J_K \ge 1.5$ on $N = 2$, $J_K \ge 2.5$ on $N = 4$), Kondo–Mott suppression of double occupancy ($\langle n_{j\uparrow} n_{j\downarrow}\rangle \to 0$) collapses the true physical Yang pair eigenvalue to $\lambda_0^{\mathrm{Yang}} = 0.0036\text{–}0.0383$, whereas $C_{\mathrm{Wick}}$ retains the uncorrelated $\langle n_\uparrow\rangle \langle n_\downarrow\rangle = \frac{1}{4}$ floor—failing by **`550%–9,826%`** in relative Frobenius norm!
2. **Type-B exact $U(1)$ charge-sector switching & Cooper-only Wick omission:** Under the bare attractive-Hubbard Hamiltonian $H_{\mathrm{SC}}^{(B)}$ ($[H_{\mathrm{phys}}^{(B)}, \hat{N}_e] = 0$), exact $N = 4$ ED sits in fixed electron number $N_e = 6$ for $J_K \le 2.0$ and switches to $N_e = 4$ by $J_K = 3.0$, leaving `0.075–0.101 K_0/site` of non-Gaussian doublon correlation energy beyond a grand-canonical BCS Gaussian parent at $J_K = 0$ (motivating a number-projected BCS plus doublon Jastrow ansatz $P_{N_e}\exp(\eta_U \sum_j n_{j\uparrow} n_{j\downarrow})$ as a concrete proposal for weak-$J_K$ Type-B VMC). Separately, auditing multi-channel unprojected competition solvers confirms that keeping only Cooper pairing contractions omits state-dependent Hartree and Fock interaction energies—accounting for **`89.8%–94.8%`** of exact quartic expectations on a weakly paired dimer benchmark (and `50%/50%` on a maximally paired half-filled onsite state).

## 5. Physical Tunneling Spectroscopy: Anticommuting $C_{2x}, C_{2y}$ Doublets and Vortex–Vison Defects {#lehmann-and-defects}

Scanning tunneling spectroscopy (cf. Bauer et al. 2023) measures physical single-electron transitions between opposite fermion-parity ground manifolds in $\mathcal{H}_{\mathrm{phys}}$, governed by the physical parity gap $\Delta E_{\mathrm{phys}} = E_0^{\mathrm{odd}} - E_0^{\mathrm{even}}$ and the spin-averaged Lehmann spectral weight

$$
Z_{\mathrm{phys}}(j) = \frac{1}{2\,d_{\mathrm{GS}}} \sum_{m \in \mathrm{GS}} \sum_{\sigma \in \{\uparrow,\downarrow\}} \sum_{n \in \mathrm{opp\,GS}} \left( \bigl|\langle n | f_{j\sigma}^\dagger | m \rangle\bigr|^2 + \bigl|\langle n | f_{j\sigma} | m \rangle\bigr|^2 \right).
$$

### Why Anticommuting Joint $\pi$-Spin Rotations Protect Odd-Parity Doublets Even at $\kappa \neq 0$

Although the chiral three-spin term $\kappa \neq 0$ breaks ordinary time-reversal symmetry $\mathcal{T}$, every even-$N$ bilayer Hamiltonian—even with $\kappa \neq 0$ and a complex superconducting vortex $\Delta_j = |\Delta_j|\mathrm{e}^{\mathrm{i} m_v \theta_j}$—commutes identically with **global joint $\pi$-spin rotations** $C_{2x}, C_{2y}$ acting simultaneously on all Kitaev spins and all SC electron spins (`[Exact symmetry theorem]`):

$$
\begin{aligned}
\bigl[C_{2\alpha}, H_{\mathrm{phys}}\bigr] &= 0 \qquad (\alpha \in \{x, y\}), \\
C_{2x} C_{2y} &= (-1)^{N + N_e}\, C_{2y} C_{2x}.
\end{aligned}
$$

On any even-$N$ cluster, $C_{2x}$ and $C_{2y}$ commute in the even-electron sector ($N_e$ even) yet **anticommute** in the odd-electron sector ($N_e$ odd), guaranteeing an exact Kramers-like odd-parity doublet ($d_{\mathrm{odd}} \ge 2$) with zero reliance on time-reversal symmetry!

This explains immediately why independent single-state even/odd `VAP + Jastrow` fails physical spectroscopy across all `17` finite-cluster benchmarks ($N = 2, 4, 6$): a single variational odd state locks onto one vector inside the degenerate doublet (or misaligns decoupled KSL spin sectors), incurring empirical single-state $Z_{\mathrm{phys}}$ errors of `44.1%–79.1%` across 15 of 17 rows (and `2.45%`/`74.6%` gap errors at $N = 2, J_K = 0.5, 1.0$). By contrast, closing a **Block Projected Excitation-Krylov** basis under $\{I, C_{2x}, C_{2y}, C_{2x} C_{2y}\}$ at seed orthonormalization and every accepted expansion step—and launching physical tunneling excitations $\{f_{j\sigma}^\dagger |m\rangle, f_{j\sigma} |m\rangle\}$ from the full refined ground manifold—clears every physical spectroscopy benchmark (`17/17` points across $N = 2, 4$ and a uniform strong-Kondo $J_K = 3.0$ anchor on $N = 6$, `[Exact symmetry]` + `[Variational bound]`):

- Captures exact `(even, odd)` multiplet degeneracies (`(2,4)`, `(2,2)`, `(1,2)`), joint-$\pi$ symmetry closure `<= 8.3e-14`, odd-doublet splitting `<= 7.2e-14 K_0`, retained excitation spectral weight `1.000000`, and canonical anticommutation sum rule `<= 1.6e-15`.
- Achieves worst-case errors of **`0.0336%`** on $\Delta E_{\mathrm{phys}}$ and **`0.0231%`** on $Z_{\mathrm{phys}}$ across all 17 rows—and on the $N = 6$ open hexagon ($\dim = 131{,}072$ per parity sector), reaches **`0.00024%`** gap error and **`0.00234%`** $Z_{\mathrm{phys}}$ error inside just **`108` / `132` basis states** (`0.082%` / `0.101%` of $\mathcal{H}_{\mathrm{phys}}$)!

### Vortex–Vison Binding vs. Spontaneous Creation: Finite-Cluster ED vs. Large-Torus MF

Putting our exact $N = 6$ full-flux sparse ED benchmarks side-by-side with large-torus ($L = 20\text{–}33$) conditional mean-field studies highlights both the promise and the exact finite-size boundary of vortex–vison physics:

- **Large-torus conditional mean-field (`L = 20..33`, `[Conditional MF]`):** Pre-existing visons bind attractively to superconducting vortices ($E_{\mathrm{bind}} < 0$, extrapolated to `-0.033` to `-0.085 K_0`), while **spontaneous vison creation at a vortex remains strictly endothermic** across both zero temperature and all `88` converged finite-temperature solutions ($\Delta F_{\mathrm{create}\mid\mathrm{vortex}} \ge +0.4058\,K_0 > 0$).
- **Exact $N = 6$ full-flux sparse ED (`[Exact finite-N ED]`):** At $J_K = 0.8$ ($h_W = 0$), the unbiased bulk even ground state maintains intact flux $\langle W_p\rangle = +0.9016$ with gap $+0.3853\,K_0$; adding one physical electron pulls the plaquette flux down ($\Delta\langle W_p\rangle = -0.662$, a microscopic vison–quasiparticle polaron), while threading an $m_v = +1$ SC vortex collapses $\Delta E_{\mathrm{phys}}$ by **$5.7\times$** ($+0.3853 \to +0.0677\,K_0$) and lowers $\langle W_p\rangle$ by `-0.468`. At $J_K = 1.0$ under opposite explicit plaquette pinning fields $h_W = \pm 0.3$ ($H(h_W) = H(0) - h_W W_p$), the pinned four-energy differences are negative in both parity sectors (`-0.15571 K_0` even, `-0.01002 K_0` odd) with `124x–493x` enhanced $Z_{\mathrm{phys}}$ over pinned `(0,0)`. Crucially, however, the `(1,1)` pinned state carries substantial flux mixing ($\langle W_p\rangle = -0.2395$), and subtracting the explicit pin-field energy $-h_W \langle W_p\rangle$ on those same pinned states leaves `-0.14507 K_0` in even parity while shifting odd parity to **`+0.01821 K_0`**.
- **Essential thermodynamic caveat (`[Open conjecture]`):** On a single six-site hexagon, all six vertices lie inside the vortex core and there is no distant far-field plaquette, so *both* `(1,1)` and the bare vortex `(0,1)` show small gaps and large $Z_{\mathrm{phys}}$. Certifying whether a macroscopic $(1,1)$ composite drives $\Delta E_{\mathrm{phys}} \to 0$ with $Z_{\mathrm{phys}}(\omega = 0) > 10^{-2}$ and intact distant flux ($\langle W_p^{\mathrm{far}}\rangle > +0.90$) while bare `(0,1)` stays gapped by Caroli–de Gennes–Matricon level spacing (Caroli–de Gennes–Matricon 1964) strictly requires scaling the symmetry-closed VAP+Jastrow+Krylov architecture to $L \ge 20$ defect tori.

## 6. Bulk Stability, Momentum-Resolved $\mathrm{RPA}(\mathbf{q})$, and the Doped $M_1$-Stripe {#bulk-rpa-and-supercells}

In unprojected `HS+λ` mean-field theory (`[Conditional MF]`), apparent discrepancies between critical Kondo couplings across papers and formulations collapse cleanly once all five control axes—Hamiltonian normalization, transition criterion (linear spinodal vs. first-order crossing vs. boundary wetting), symmetry sector (`I4`, `2Rz`, `2Ry`), pairing ensemble (Type A vs. Type B vs. Type B + Hartree), and projection status—are matched. At the baseline control point ($K_0 = t = 1$, $\mu = -0.60$, $\kappa_{\mathrm{solver}} = 0.15$, $\Delta_0 = 0.60$), the bulk unprojected thresholds obey the exact ordering

$$
J_K^{\mathrm{1st,B+H}}(2.7685)
< J_K^{\mathrm{1st,B}}(2.7882)
< J_K^{\mathrm{1st,B,2Rz}}(2.8627)
< J_K^{\mathrm{1st,A}}(2.9682)
< J_K^{\mathrm{1st,A,2Rz}}(3.0413)
< J_c^{\mathrm{bulk}}(3.5248),
$$

while open-boundary ribbons wet strictly earlier along dangling edges (`1.5837 K_0` bearded $z=1$ < `2.6976 K_0` zigzag $z=2$ < `3.5248 K_0` clean bulk).

Testing the entire bulk manifold with a 56-channel momentum-resolved static random-phase approximation $\mathrm{RPA}(\mathbf{q})$ (anchored against independent $\Gamma$ and $M_3$ finite-difference, $C_3$, inversion, and Hessian–Jacobian oracles to $\le 2.7 \times 10^{-9}$) paired with enlarged 4- and 8-site supercells yields a sharp regime split (`[Conditional MF]`):

1. **Baseline Kondo sweeps and $\kappa = 0$ equilibrium phases are strictly uniform with zero primary linear FFLO instability:** Neither the decoupled KSL+SC phase ($u = 1$) nor the uniform strong-Kondo `I4` singlet insulator ($u = 0$) softens at any finite wavevector $\mathbf{q} \neq 0$. Turning off $\kappa = 0$ produces only a tiny `-3.33 mK_0` (`-0.10%`) Dirac-cone nesting preemption at $\mathbf{q}^* \approx (\pi/4, 0)$ on the *metastable superheated* decoupled spinodal (`3.331 K_0` vs. `3.335 K_0`), far above the uniform first-order transition. Across all sampled Type-B equilibrium roots, the clamped pairing Stoner criterion stays strictly positive (`>= +0.242` decoupled, `>= +0.5656` condensed, archived minimum `0.5656994`), and the pairing-only RPA sector (excluding density fluctuations and gating out Type A where $\Delta_0$ is externally imposed) shows zero primary linear finite-$\mathbf{q}$ pairing instability.
2. **Doped Type-B `2Rz` heavy-Fermi-liquid metal ($\mu \in [-1.60, -1.43]$, $J_K = 3.2$) destabilizes at $M_1, M_2$ into a canted Kondo–SDW stripe with induced staggered PDW:** Once all 16 components of $\mathbf{Z}_j$ and complex pairing $\Delta_j$ are released beyond the restricted five-parameter `so4_5` subspace, uniform `2Rz` stays stable at $\Gamma$ and $M_3$ yet develops a mesh-converged ($L_k = 12, 18, 24$) instability at $M_1 = (\pi, 0)$ and $M_2 = (0, \pi)$. Full complex KKT solutions on 4-site and 8-site supercells converge to machine precision (`res <= 4.4e-16`) at `-1.942 mK_0/site` ($L_k = 12$) and `-1.988 mK_0/site` ($L_k = 18$) below uniform `2Rz`, exhibiting gauge-invariant period-2 alternating in-plane spins ($\langle S^y_j\rangle = \mp 0.0379$, $\langle s^y_j\rangle = \mp 0.0233$) with uniform out-of-plane canting plus an **induced sublattice- and stripe-staggered PDW modulation** (`(+1, -1, -1, +1)` site signs, $|\Delta_j| = 0.02232\,K_0$, zero uniform average). Because all four site phases differ strictly by $\pi$, a single global $U(1)$ charge rotation of $\Delta$ and $\mathbf{Z}$ makes all $\Delta_j$ purely real with unchanged free energy (`<= 8.9e-16 K_0/site`). Importantly, the spectral minima sampled on the self-consistency meshes (`0.03504 K_0` at $L_k = 12$ and `0.03770 K_0` at $L_k = 18$) overestimate continuous-BZ off-mesh minima of the same fixed stationary Hamiltonians (`0.00736 K_0` and `0.00665 K_0`), so certifying the thermodynamic bulk gap requires denser self-consistent meshes.
3. **Separating real translation breaking from local gauge artifacts:** Apparent period-2 checkerboard solutions at $M_3$ ($\mathbf{Z}_2 = -\mathbf{Z}_0$) and local quaternion copies in decoupled ($u = v = 0$) or single-axis isotropic dimer ($u_\alpha = v_\alpha$) states are pure local $\mathrm{SU}(2)_{\mathrm{gauge}}$ re-labelings of 2-site primitive states. Testing site-local quaternion recovery across all ranks `1..4` against the combined $4\times 4$ nearest-neighbor Kitaev+chiral bond and NNN wedge Hamiltonian matrices eliminates every gauge-artifact false positive cleanly (`[Exact algebraic filter]`). Nevertheless, because finite-cluster $D_j = +1$ projection strongly penalizes modulated unprojected parents, whether the doped $M_1$-stripe survives exact physical projection in the thermodynamic limit remains an open beyond-mean-field conjecture (`[Open conjecture]`).

## 7. Predictive Rules of Thumb & Epistemic Summary Ledger {#predictive-ledger}

Pulling all six sections together gives a compact intuition toolkit for predicting new perturbations, geometries, and parameter sweeps before computing:

| Physical Question | Predictive Rule of Thumb | Epistemic Status |
| --- | --- | --- |
| **Weak-$J_K$ vison imprint at $\kappa = 0$?** | Strictly zero Peierls $\pi$-flux to all finite orders ($C_6^{\mathrm{so}} + \mathcal{T}_{\mathrm{phys}}$); SC detects the vison via $O(J_K^2)$ Kitaev spin exchange, $O(J_K^3\kappa)$ chiral flux at $\kappa \neq 0$, and $O(J_K^6)$ direct $W_{p_0}$ ring exchange. | Proved exact theorem & $4{,}096$-state Fock ED |
| **Can bulk MF $J_c$ be rescaled by $1/2$?** | No. Isolated-rung $2\times$ ratio breaks down on the lattice into observable-dependent ratios $(2, \frac{1}{2}, \infty, \frac{1}{8})$ with $O(K^2/J_K)$ missing from Gaussian MF. | Proved exact asymptotics |
| **FM vs. AFM Kitaev bilayer?** | Physically distinct once $J_K, t \neq 0$ (Kitaev's $U_{\mathrm{K4}}$ breaks; $O(J_K^2)$ compass exchange reverses sign). | Proved exact symmetry theorem |
| **Universal topology & vison MZM?** | Described by spin-bundle-twisted $\mathbb{Z}_2$ gauge EFT on $M \setminus L$ (never Abelian CS-Higgs); $c_- = \frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{solver}}) = -\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$; $(1,1)$ deconfinement requires finite SC stiffness inside a gapped $\nu = \pm 1$ window. | Exact EFT / TQFT framework |
| **What happens under exact $D_j = +1$ projection?** | $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv 0$; PAV inversions collapse under VAP; Gaussian VAP universally gives wrong-sign (AFM) Kitaev bond; 2-parameter physical Jastrow restores FM sign (`85%–99.9%` gap recovery, `73%–79%` weak-$J_K$ PT); Kondo–Mott breaks Yang 2-RDM Wick by `550%–9,826%`. | Exact finite-$N$ ED ($N=1,2,4,6$) & strict variational bounds |
| **Physical STM/Lehmann odd doublets at $\kappa \neq 0$?** | Protected by anticommuting $C_{2x}, C_{2y}$; single-state ansätze fail by `44%–79%` in $Z_{\mathrm{phys}}$, while symmetry-closed Block Excitation-Krylov hits `<= 0.034%` error inside `0.08%–0.10%` of $N=6$ $\mathcal{H}_{\mathrm{phys}}$. | Exact symmetry theorem & `17/17` variational verification |
| **Uniform bulk stability & doped $M_1$-stripe?** | Baseline Kondo sweeps and $\kappa=0$ equilibrium are uniform with zero primary linear FFLO; doped Type-B `2Rz` metal forms a canted $M_1$-stripe Kondo–SDW + $\pi$-staggered PDW (off-mesh $E_{\min} \approx 0.0067\,K_0$). | Conditional unprojected MF (post-projection survival open) |
| **Vortex–vison binding vs. spontaneous creation?** | Vortices bind pre-existing visons in $L = 20\text{–}33$ MF while spontaneous creation stays endothermic ($\Delta F \ge +0.406\,K_0$); $N = 6$ ED shows $5.7\times$ vortex gap collapse & mixed-flux finite-field pinning response; macroscopic $(1,1)$ zero-bias separation from $(0,1)$ remains open. | Conditional MF ($L\ge 20$) + exact $N=6$ ED + open $L\ge 20$ projected conjecture |

With this foundation locked—every convention signed, every exact theorem separated from conditional mean-field diagnostics, and every finite-cluster physical projection tool verified against exact diagonalization—two concrete, falsifiable next frontiers stand out cleanly: **(1)** scaling the symmetry-closed VAP+Jastrow+Block-Krylov solver onto $L \ge 20$ defect tori to test whether the physical $(1,1)$ vison–vortex composite truly produces a zero-bias electronic Lehmann pole inside an intact topological bulk while bare vortices stay gapped, and **(2)** testing whether the unprojected doped $M_1$-stripe Kondo–SDW + staggered PDW survives exact $D_j = +1$ projection in multi-leg DMRG or projected variational Monte Carlo.

## References

- Yang, C. N. (1962), *Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors*, Rev. Mod. Phys. **34**, 694–704.
- Caroli, C., de Gennes, P. G., and Matricon, J. (1964), *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309.
- Elitzur, S. (1975), *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978–3982.
- Fradkin, E. and Shenker, S. H. (1979), *Phase diagrams of lattice gauge theories with Higgs fields*, Phys. Rev. D **19**, 3682–3697.
- Jackiw, R. and Rossi, P. (1981), *Zero modes of the vortex-fermion system*, Nucl. Phys. B **190**, 681–691.
- Coleman, P., Miranda, E., and Tsvelik, A. M. (1994), *Odd-frequency pairing in the Kondo lattice*, Phys. Rev. B **49**, 8955–8982.
- Read, N. and Green, D. (2000), *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297.
- Capello, M., Becca, F., Fabrizio, M., Sorella, S., and Tosatti, E. (2005), *Variational description of Mott insulators*, Phys. Rev. Lett. **94**, 026406.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Baskaran, G., Mandal, S., and Shankar, R. (2007), *Exact results for spin dynamics and fractionalization in the Kitaev model*, Phys. Rev. Lett. **98**, 247201.
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826.
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414.
- Burnell, F. J. (2018), *Anyon condensation and its applications*, Annu. Rev. Condens. Matter Phys. **9**, 307–327.
- Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118.
- Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014.
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110.
- Pereira, R. G. and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202.
- Kishony, G. and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.
- Bauer, T., Freitas, L. R. D., Pereira, R. G., and Egger, R. (2023), *Scanning tunneling spectroscopy of Majorana zero modes in a Kitaev spin liquid*, Phys. Rev. B **107**, 054432.
- Lin, S.-Z. (2024), *Kondo enabled transmutation between spinons and superconducting vortices: Origin of magnetic memory in 4Hb-TaS$_2$*, Phys. Rev. Research **6**, 023224.

---

**Companion foundational reading:** [Majorana Mean-Field Theory (Part 1): Spin-1/2 Fractionalization, SO(4) Algebra, and Projective Groups](./scmft-part1-so4-spin-representations.html) · [Part 2: Gaussian Kinematics & 1PI vs. 2PI Structure](./scmft-part2-hs-and-grassmannian.html) · [Part 3: KKT Geometry & Exact Models](./scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers & Convergence Certificates](./scmft-part4-solvers-and-certificates.html).
