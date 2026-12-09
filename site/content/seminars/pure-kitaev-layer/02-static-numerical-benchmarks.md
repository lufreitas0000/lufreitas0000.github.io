---
id: "pure-kitaev-static-numerical-benchmarks"
sequence_total: 4
sequence_index: 2
sequence_title: "Spin-1/2 Kitaev Honeycomb Layer"
sequence_group: "integrable-kitaev-layer"
topic_code: "KSL-102"
track_id: "pure-kitaev-layer"
title: "Static Bounds & Two-Scale Thermodynamics"
subtitle: "Variational and convex semidefinite energy sandwiches, finite-torus geometry traps, the exact $1/27$ high-field flux limit, finite-cluster flux tunneling in $\\chi_0$, and five-decade thermal fractionalization across ED, OFTLM, KPM, and linked-cluster HTE"
order: 20
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$; canonical ferromagnetic Pauli $[111]$ Kitaev Hamiltonian $H(h) = -J\\sum_{\\langle ij\\rangle_\\gamma}\\sigma_i^\\gamma\\sigma_j^\\gamma - (h/\\sqrt{3})\\sum_i (\\sigma_i^x + \\sigma_i^y + \\sigma_i^z)$ with isotropic unit exchange $J = 1$ ($K_{\\mathrm{Pauli}} = -J = -1$, bridging directly to Modules 1 and 3) and $h \\ge 0$. Same-Hamiltonian spin-$1/2$ conversion ($S_i^a = \\sigma_i^a/2$): $K_{\\mathrm{spin}} = -4$, $T_{\\mathrm{spin}} = T_{\\mathrm{Pauli}}$, $h_{\\mathrm{spin}} = 2h_{\\mathrm{Pauli}}$, and $\\chi_{\\mathrm{spin}} = \\chi_{\\mathrm{Pauli}}/4$; rescaled unit-exchange spin-$1/2$ ($|K_S| = 1$) scales $T_{\\mathrm{Pauli}} = 4T_{S=1/2}$ and $h_{\\mathrm{Pauli}} = 2h_{S=1/2}$. Intensive energies $e_0$, entropies $s$, specific heats $C_v$, and susceptibilities $\\chi$ are per honeycomb site ($N = 2N_{\\mathrm{cells}}$)."
related_modules:
  - "pure-kitaev-kinematics-walks-and-dos"
  - "pure-kitaev-exact-dynamics"
  - "pure-kitaev-numerical-dynamics"
  - "scmft-part3-kkt-constraints-and-models"
source_links:
  - label: "Lieb (1994), Phys. Rev. Lett. 73, 2158"
    url: "https://arxiv.org/abs/cond-mat/9410025"
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Weiße et al. (2006), Rev. Mod. Phys. 78, 275"
    url: "https://arxiv.org/abs/cond-mat/0504627"
  - label: "Nasu, Udagawa & Motome (2015), Phys. Rev. B 92, 115122"
    url: "https://arxiv.org/abs/1504.01259"
  - label: "Singh & Oitmaa (2017), Phys. Rev. B 96, 144414"
    url: "https://arxiv.org/abs/1707.01126"
  - label: "Gohlke, Moessner & Pollmann (2018), Phys. Rev. B 98, 014418"
    url: "https://arxiv.org/abs/1804.06811"
  - label: "Oitmaa, Koga & Singh (2018), Phys. Rev. B 98, 214404"
    url: "https://arxiv.org/abs/1809.10112"
  - label: "Morita & Tohyama (2020), Phys. Rev. Research 2, 013205"
    url: "https://arxiv.org/abs/1911.09266"
  - label: "Goulart & Chen (2024), Clarabel"
    url: "https://arxiv.org/abs/2405.12762"
tags:
  - "pure-kitaev"
  - "exact-diagonalization"
  - "semidefinite-programming"
  - "thermodynamics"
  - "high-temperature-expansion"
  - "magnetic-susceptibility"
keywords:
  - "Pauli Positivstellensatz SOS SDP"
  - "Clarabel dual lower-bound certificate"
  - "finite-torus pi-flux ground state"
  - "1/27 polarized plaquette flux limit"
  - "Orthogonalized FTLM"
  - "Kernel Polynomial Method Nernst cutoff"
  - "Linked-Cluster High-Temperature Expansion"
  - "isothermal vs adiabatic susceptibility"
figures:
  - src: "../../assets/img/seminars/cover-ksl-walks-and-spectra.svg"
    alt: "Minimalist warm-vellum triptych linking a bond-colored Kitaev honeycomb cluster to the complex unit-circle Bloch walk and the exact Majorana dispersion silhouette."
    caption: "Static benchmarks of the integrable Kitaev layer: at left, the finite honeycomb cluster with red ($x$), green ($y$), and blue ($z$) Ising links and a sky-shaded zero-flux plaquette sets the static gauge background; at center, the unit-circle triangle, dashed altitudes, and ochre Euler line represent the exact zero-flux Bloch structure factor $f(\\mathbf{k})$; at right, the sky-shaded dispersion envelope, dashed van Hove threshold, and crimson Dirac-point marker anchor the exact ground-state energy and two-scale thermodynamics."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/pk-m2-ed-sdp-and-susceptibility.png"
    alt: "Three-panel static benchmark atlas showing (a) dual-certified Clarabel Pauli SOS SDP lower bounds across N = 8, 12, 18 tori bracketing exact Lanczos ED and exact thermodynamic energy e_0 = -W_3(1)/2, (b) plaquette flux <W_p(h)> showing the N = 8 pi-flux ground state (W_p = -1) at h = 0 and exact convergence to 1/27 at high fields, and (c) zero-field [111] static susceptibility across sc-MFT, free matter, N = 8, 12, 18 tori, and L -> infinity highlighting the N = 12 length-2 flux-tunneling split chi_adiab - chi_iso = 3b"
    caption: "Static ground-state and susceptibility oracles of the Kitaev honeycomb layer: (a) unconditional Pauli SOS SDP lower bounds $E_{\\mathrm{SDP}}^{\\mathrm{cert}}(h) \\le E_0^{\\mathrm{ED}}(h)$ showing all three color-matched dashed SDP curves for $N = 8$ (amber), $N = 12$ (teal), and $N = 18$ (navy; representative legend entry) beneath the solid Lanczos ED curves, saturating $-\\sqrt{3}/2$ on $N = 8$ to $8.5\\times 10^{-9}$; (b) plaquette flux $\\langle W_p(h)\\rangle$ exposing the small-torus $N = 8$ $\\pi$-flux reversal and exact high-field saturation at $(1/\\sqrt{3})^6 = 1/27$; (c) exact zero-field susceptibility $\\chi_0^{[111]}$ ($5.45\\times$ above auxiliary sc-MFT) with the $N = 12$ length-2 wrap-around tunneling split $+3b = +0.572$."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/pk-m2-two-scale-thermodynamics-hte.png"
    alt: "Three-panel finite-temperature benchmark atlas at h = 0 showing (a) five-decade specific heat C_v(T) comparing exact N = 12 Full-ED (low-T flux peak shifted to T ~ 0.21), Orthogonalized FTLM with BCa confidence intervals, Jackson KPM with its sub-resolution Nernst-violating cutoff T < 3 sigma_E shaded and peak clipped off-frame, bare order-12 HTE truncated near T ~ 2.1 before its blowup below T ~ 1.6, and pole-guarded infinite-2D Pade HTE across T_H = 1.53, (b) cumulative entropy s(T)/ln 2 showing the half-entropy plateau, N = 12 residual s_0 = (ln 4)/12, and KPM negative entropy dip, and (c) exact infinite-2D LCE cumulants versus finite tori exposing exact agreement through beta^7 and non-contractible 4-cycle shifts (+864 on N = 8, +288 on N = 12) at beta^8"
    caption: "Thermal fractionalization and finite-temperature solver guardrails at $h = 0$ (Pauli units, $T_{\\mathrm{Pauli}} = 4 T_{S=1/2} = 3 T_{\\mathrm{Nasu}}$): (a) five-decade specific heat $C_v(T)$ separating low-$T$ $\\mathbb{Z}_2$ flux proliferation from high-$T$ Majorana bonding ($T_H \\approx 1.53$); on the plotted $N = 12$ ($2\\times 3$) torus, the larger finite-volume flux gap shifts the Full-ED low-$T$ peak to $T \\approx 0.21$ (above thermodynamic $T_L \\approx 0.048$), the dotted Jackson KPM peak clips off-frame inside the shaded sub-resolution zone $T < 3\\sigma_E$, and the bare order-$12$ HTE curve terminates near $T \\approx 2.1$ as it bends sharply downward toward divergence below $T \\approx 1.6$; (b) $\\ln 2$ entropy sum rule closed to $\\le 6.1\\times 10^{-7}$ by ED and OFTLM; (c) exact infinite-2D honeycomb Linked-Cluster Expansion matching finite tori identically through $\\beta^7$ before non-contractible 4-cycles enter sharply at $\\mathcal{O}(\\beta^8)$."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "How to certify ground-state and finite-temperature Kitaev observables directly in the spin-$1/2$ Hilbert space without Majorana approximations: dual semidefinite lower bounds, finite-torus geometry stratification, the exact $1/27$ high-field flux limit, isothermal versus adiabatic susceptibility splitting, and two-scale thermal fractionalization across five decades of temperature."
glossary_terms:
  - "kitaev-honeycomb-model"
  - "z2-vison"
  - "gutzwiller-projection"
  - "low-energy-projection"
  - "majorana-clifford"
  - "gaussian-wick"
  - "pauli-sos-sdp-bounds"
  - "thermal-fractionalization"
  - "krylov-kpm-ftlm"
---

On the smallest periodic $2\times 2$ ($N = 8$) honeycomb torus, Lieb's thermodynamic flux-free rule fails: the exact ground state reverses into a full $\pi$-flux phase ($W_p = -1$, $e_0 = -\sqrt{3}/2$), while in the $[111]$-polarized limit ($h \to \infty$) the plaquette expectation value saturates at $(1/\sqrt{3})^6 = 1/27$ rather than $0$. Meanwhile, every variational ansatz—Majorana mean-field theory, Gutzwiller projection, or finite-bond tensor networks—bounds the true energy only from above, and nonzero temperature populates all $2^{N/2}$ $\mathbb{Z}_2$ flux sectors at once. Certifying static ground-state energies, zero-field susceptibilities, and five-decade thermal fractionalization therefore requires an unconditional spin-space benchmark ladder directly in the $2^N$-dimensional Hilbert space.

## 1. Canonical Pauli $[111]$ model and finite-torus geometry traps {#torus-geometry}

All benchmarks in this module standardize on the ferromagnetic Pauli-operator Kitaev Hamiltonian with isotropic unit exchange $J = 1$ ($K_{\mathrm{Pauli}} = -J = -1$, directly continuing Module 1's $H_0 = -\sum_{\langle jk\rangle_\alpha} J_\alpha \sigma_j^\alpha\sigma_k^\alpha$ and corresponding to same-Hamiltonian canonical spin-$\tfrac{1}{2}$ exchange $K_{\mathrm{spin}} = -4$ and field $h_{\mathrm{spin}} = 2h$, or to Gohlke, Moessner & Pollmann 2018's rescaled unit-exchange spin-$\tfrac{1}{2}$ sum-field convention via $H_{\mathrm{Pauli}} = 4 H_{\mathrm{Gohlke}}$ and $h_{\mathrm{canon}} = 2\sqrt{3}\,h_{\mathrm{sum}}$, mapping $h_{c,\mathrm{FM}} \approx 0.014 \mapsto 0.0485$):

$$
H(h) = -\sum_{\langle ij\rangle_\gamma} \sigma_i^\gamma \sigma_j^\gamma
- \frac{h}{\sqrt{3}}\sum_i \bigl(\sigma_i^x + \sigma_i^y + \sigma_i^z\bigr),
\qquad h \ge 0.
$$

At the integrable zero-field limit ($h = 0$), the thermodynamic ground state lives in the zero-flux sector ($\langle W_p\rangle = +1$) with exact energy per spin $e_0^\infty = -\frac{1}{2}W_3(1) = -0.78729862$ and nearest-neighbor bond correlator $\langle\sigma_i^\gamma\sigma_j^\gamma\rangle_\gamma = \frac{1}{3}W_3(1) = 0.52486575$ (**[Exact analytical]**). On small periodic $L_1 \times L_2$ tori ($N = 2 L_1 L_2$ spins, KSL-102-F01), however, four exact finite-volume and high-field anchors catch unguarded numerics (**[Exact finite-cluster ED / analytical]**):

1. **Tiny-torus $\pi$-flux reversal ($N = 8$, $2\times 2$):** On the smallest $2\times 2$ periodic torus, the exact ground state is *not* flux-free—it is a unique **full $\pi$-flux state** ($W_p = -1$, degeneracy $g_0 = 1$, $e_0 = -\sqrt{3}/2 = -0.86602540$, KSL-102-F02(b)). Enforcing Lieb's thermodynamic $W_p = +1$ expectation blindly on $N = 8$ misses the true ground state.
2. **Mixed-flux degeneracy ($N = 12$, $2\times 3$):** Because $3 \nmid L_1$, the $2\times 3$ torus misses the Dirac points $\pm\mathbf{K}$ and develops a fourfold degenerate ground manifold ($g_0 = 4$, $e_0 = -0.81669023$) mixing $1$ flux-free state with $3$ degenerate $4$-vison stripe sectors—creating a large finite-volume residual entropy $s_0 = (\ln 4)/12 = 0.115525$ ($16.7\%$ of $\ln 2$).
3. **Dirac-sampling pure zero-flux cluster ($N = 18$, $3\times 3$):** Because $3 \mid L_1, L_2$, the $3\times 3$ torus samples $\pm\mathbf{K}$ directly and restores a pure zero-flux ground manifold ($W_p = +1$, $g_0 = 3$, $e_0 = -0.79397237$, flux gap $\Delta_{\mathrm{flux}} = +0.2169$).
4. **Exact high-field plaquette flux limit ($1/27$, not $0$):** In the $[111]$-polarized product state $|\!\uparrow_{111}\rangle^{\otimes N}$ ($h \to \infty$), every spin satisfies $\langle\sigma_i^\alpha\rangle = 1/\sqrt{3}$, so the six-Pauli hexagon operator saturates strictly at

$$
\langle W_p\rangle_{\mathrm{pol}} = \left(\frac{1}{\sqrt{3}}\right)^6 = \frac{1}{27} \approx 0.037037,
$$

correcting the casual claim $\langle W_p\rangle \to 0$ (which holds only at infinite temperature $T \to \infty$, where $\operatorname{Tr}(W_p)/2^N = 0$). Exact Lanczos sweeps confirm $\mathcal{O}(1/h)$ convergence straight to $1/27$ (KSL-102-F02(b)).

## 2. Dual-certified Pauli SOS semidefinite lower bounds {#sdp-sandwich}

Pairing upper-bound variational methods with convex **Pauli Positivstellensatz / Lasserre–NPA sum-of-squares (SOS) semidefinite programs** constructs an unconditional **energy sandwich**

$$
E_{\mathrm{SDP}}^{\mathrm{cert}}(h) \le E_0(h) \le E_{\mathrm{var}}(h).
$$

<details class="tufte-sidenote" id="sn-ksl102-sdp" markdown="1">
<summary>Concept Wiki · Pauli SOS SDP lower bounds</summary>

Writing $H - E\mathbf{1} = \sum_k O_k^\dagger O_k \succeq 0$ over local Pauli-word bases produces wavefunction-free energy lower bounds certified strictly by dual slack variables rather than solver convergence heuristics. <span class="glossary-wiki-planned" data-glossary-term="pauli-sos-sdp-bounds" data-wiki-slug="pauli-sos-sdp-bounds">Concept Wiki note planned</span>

</details>

If the shifted Hamiltonian decomposes as $H - E\,\mathbf{1} = \sum_k O_k^\dagger O_k \succeq 0$ over local Pauli-word polynomials $O_k$, then $E \le E_0(h)$ holds in *every* quantum state—with zero variational bias and no wavefunction ansatz (**[Exact theorem]**). Because spin-$1/2$ operators on distinct sites commute rather than anticommute, pure spin lower bounds operate directly on translation- and $C_3$-invariant Pauli moment matrices (`Clarabel`, Goulart & Chen 2024).

Two rigorous guardrails prevent spurious bounds:

- **Operator basis sufficiency:** Minimizing over unconstrained nearest-neighbor $2$-RDM marginals collapses trivially to $-1.5$ per spin at $h = 0$ (each bond ignoring frustration at shared vertices). Lifting to a $35$-operator complex-Hermitian basis combining local star, bond, and hexagon $W_p$ words ($166\text{–}175$ symmetry orbits) tightens the bound dramatically.
- **Unconditional dual certification:** Interior-point solvers routinely return near-optimal status (`AlmostSolved`) near redundant linear constraints; an uncertified primal objective is *never* a mathematical bound. Writing the primal moment program as minimizing $c_0 + q^T y$ subject to $A y = b$ and moment matrix $X(y) \succeq 0$ with trace upper bound $\operatorname{Tr}(X) \le M$, extracting dual variables $(z, Z)$ (where $z$ are the equality multipliers and $Z$ is the dual positive-semidefinite slack matrix) and explicitly penalizing any negative-eigenvalue slack and dual stationarity residual $\|q + A^T z\|_1$ yields an airtight lower bound at any finite solver tolerance (**[Exact dual certificate]**):

$$
E_{\mathrm{cert}}(h) = c_0 - b^T z - 2M\max\bigl(0, -\lambda_{\min}(Z)\bigr) - \|q + A^T z\|_1 \le E_0(h).
$$

Across $N = 8, 12, 18$, this certificate achieves **zero bound violations**, saturates the exact Anderson star bound $-\sqrt{3}/2$ on $N = 8$ at $h = 0$ to $8.5\times 10^{-9}$, and brackets $N = 18$ Lanczos ED cleanly across all fields (KSL-102-F02(a)):

| Field $h$ (Pauli $[111]$) | $N = 8$ Certified SDP / ED | $N = 12$ Certified SDP / ED | $N = 18$ Certified SDP / ED | $N = 18$ Gap $(E_{\mathrm{ED}} - E_{\mathrm{SDP}})$ |
| :---: | :---: | :---: | :---: | :---: |
| $0.0000$ | $-0.86602541$ / $-0.86602540$ | $-0.86602540$ / $-0.81669023$ | $-0.86602540$ / $-0.79397237$ | $0.07205$ ($9.08\%$) |
| $0.0485$ | $-0.89538940$ / $-0.86855966$ | $-0.89598934$ / $-0.82082400$ | $-0.89721174$ / $-0.79921536$ | $0.09800$ ($12.26\%$) |
| $0.2500$ | $-1.02692749$ / $-0.93524776$ | $-1.03102849$ / $-0.93405505$ | $-1.03759218$ / $-0.93305903$ | $0.10453$ ($11.20\%$) |
| $0.5000$ | $-1.21081353$ / $-1.14369455$ | $-1.22051950$ / $-1.14290003$ | $-1.23174482$ / $-1.14250998$ | $0.08923$ ($7.81\%$) |
| $2.0000$ | $-2.57852920$ / $-2.56258309$ | $-2.58933250$ / $-2.56245546$ | $-2.59959528$ / $-2.56239253$ | $0.03720$ ($1.45\%$) |

## 3. Zero-field static susceptibility and $N = 12$ length-2 flux tunneling {#zero-field-susceptibility}

Computing the exact zero-field static susceptibility $\chi_0^{[111]}$ purely in spin space exposes a subtle degeneracy distinction whenever $g_0 > 1$. Let $P_0 = \sum_{m=1}^{g_0} |0_m\rangle\langle 0_m|$ project onto the exact ground manifold ($Q_0 = \mathbf{1} - P_0$). Because $[H_0, W_p] = 0$ and every spin operator flips adjacent plaquettes, first-order magnetization vanishes identically inside $P_0$. Solving $(H_0 - E_0)|x_m^b\rangle = Q_0 M^b|0_m\rangle$ via double-pass DGKS Lanczos conjugate gradients builds the exact $g_0 \times g_0$ second-order susceptibility matrix $W_{mm'}^{ab} = \frac{2}{N}\langle 0_m|M^a(H_0 - E_0)^{-1}Q_0 M^b|0_{m'}\rangle$ ($M^a = \sum_i \sigma_i^a$), defining two distinct physical limits (**[Exact finite-cluster ED]** vs. **[Finite-size extrapolation]**):

$$
\begin{aligned}
\chi_{\mathrm{iso}}(\hat{\mathbf{n}})
&= \frac{1}{g_0}\operatorname{Tr}\bigl[W(\hat{\mathbf{n}})\bigr], \\
\chi_{\mathrm{adiab}}(\hat{\mathbf{n}})
&= \lambda_{\max}\bigl[W(\hat{\mathbf{n}})\bigr] \\
&= -\left.\frac{\partial^2 e_0(h\hat{\mathbf{n}})}{\partial h^2}\right|_{h=0}.
\end{aligned}
$$

| Periodic Torus ($N$) | Ground Manifold ($g_0$, Flux) | $\chi_{\mathrm{iso}}^{[111]}$ (Pauli) | $\chi_{\mathrm{adiab}}^{[111]}$ (Pauli) | $\chi_{\mathrm{iso}}^{[111]}$ ($K_{\mathrm{spin}}=-4$) | Exact Majorana Residual / Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| $2\times 2$ ($N = 8$) | $g_0 = 1$, full $\pi$-flux ($W_p = -1$) | $2.154700538$ | $2.154700538$ | $0.538675$ | $5.33\times 10^{-15}$ (`[Exact ED]`) |
| $2\times 3$ ($N = 12$) | $g_0 = 4$ ($1\times$ zero-flux $+ 3\times$ $4$-vison) | $2.885769132$ | $3.457647640$ | $0.721442$ | $7.99\times 10^{-15}$ (`[Exact ED]`) |
| $3\times 3$ ($N = 18$) | $g_0 = 3$, pure zero-flux ($W_p = +1$) | $3.343038701$ | $3.343038701$ | $0.835760$ | $3.32\times 10^{-13}$ (`[Exact ED]`) |
| Thermodynamic ($L \to \infty$) | Pure zero-flux ($3\mid L$ & $3\nmid L$ scaling) | $4.11 \pm 0.02$ | $4.11 \pm 0.02$ | $1.028 \pm 0.005$ | `[Finite-size extrapolation]` ($5.45\times$ above sc-MFT $0.7536$) |

Why do $\chi_{\mathrm{iso}}^{[111]}$ and $\chi_{\mathrm{adiab}}^{[111]}$ split exclusively on $N = 12$ ($2\times 3$)—with $(\chi_{\mathrm{adiab}} - \chi_{\mathrm{iso}})/\chi_{\mathrm{adiab}} = 16.54\%$, or $+19.82\%$ above $\chi_{\mathrm{iso}}$? Along the short $L_1 = 2$ circumference, two spin flips form a **length-2 non-contractible wrap-around loop** that tunnels directly between the zero-flux sector and the three $4$-vison stripes at second order. Thus $W^{[111]}_{N=12}$ has uniform diagonal $a = 2.885769$ and uniform off-diagonal tunneling $b = 0.190626$, diagonalizing to $\{a - b\,(\times 3),\; a + 3b = 3.457648\}$ (KSL-102-F02(c)). For every torus with $L_1, L_2 \ge 3$, length-2 wrap-around tunneling vanishes identically.

## 4. Two-scale thermodynamics: Full-ED, KPM, OFTLM, and exact Linked-Cluster HTE {#two-scale-thermodynamics}

At finite temperature $T > 0$, thermal fractionalization releases $\ln 2$ entropy per spin across two cleanly separated crossovers—a low-$T$ localized $\mathbb{Z}_2$ flux proliferation scale $T_L \approx 0.048$ (shifted upward to $T \approx 0.21$ on the finite $N = 12$ torus plotted in KSL-102-F03(a) because finite-cluster flux gaps exceed the thermodynamic limit) and a high-$T$ itinerant Majorana bonding scale $T_H \approx 1.50\text{--}1.53$ in canonical Pauli units (mapping Nasu, Udagawa & Motome 2015's unit-sum convention $J_x+J_y+J_z = 1$, i.e. $J = 1/3$, $T_H^{\mathrm{Nasu}} \approx 0.511 \mapsto 1.533$ via $T_{\mathrm{Pauli}} = 3 T_{\mathrm{Nasu}}$, and Oitmaa, Koga & Singh 2018's $T_L^S \approx 0.012, T_H^S \approx 0.375 \mapsto 0.048, 1.50$ via $T_{\mathrm{Pauli}} = 4 T_{S=1/2}$).

<details class="tufte-sidenote" id="sn-ksl102-thermal-frac" markdown="1">
<summary>Concept Wiki · Two-scale thermal fractionalization</summary>

In Kitaev spin liquids, the two decoupled degrees of freedom unlock across separated temperature scales ($T_L \ll T_H$), forming a $\frac{1}{2}\ln 2$ entropy plateau between Majorana kinetic freezing and $\mathbb{Z}_2$ flux ordering. <span class="glossary-wiki-planned" data-glossary-term="thermal-fractionalization" data-wiki-slug="thermal-fractionalization">Concept Wiki note planned</span>

</details>

Spanning five temperature decades ($T \in [5\times 10^{-4}, 100]$) reliably requires combining four complementary static solvers benchmarked directly against exact $N = 8, 12$ full-ED thermal oracles, which close the finite-volume entropy sum rule $s_0 + \int_{T_{\min}}^{T_{\max}} C_v(T)\,\mathrm{d}(\ln T) + \frac{3/2 + h^2}{2 T_{\max}^2} = \ln 2$ to $\le 5.80 \times 10^{-7}$ (**[Exact finite-cluster ED]**):

### 4.1 KPM Nernst-law cutoff below $3\sigma_E$

Jackson-damped Chebyshev KPM (Weiße et al. 2006) expands the spectral density over a rescaled energy window of half-width $a$ at Chebyshev order $M$ ($M = 240$ in KSL-102-F03(a)), accurately capturing intermediate-to-high-$T$ thermodynamics ($\max|\Delta C_v| \le 9.2\times 10^{-3}$ for $T \ge 3\sigma_E = 3\pi a / M$, **[Controlled spectral approximation]**). Below $\sigma_E$, continuous kernel broadening smears the discrete ground-state delta peak, driving a spurious specific-heat spike above the plot ceiling in KSL-102-F03(a), breaking Nernst's third law, and forcing $s^{\mathrm{KPM}}(0^+) < 0$ (KSL-102-F03(b)), while Lorentz Cauchy wings inflate $C_v$ error by $26.4\times$. KPM must therefore gate strictly on $T \ge 3\sigma_E$.

### 4.2 Orthogonalized FTLM with low-energy deflation

Orthogonalized FTLM (Morita & Tohyama 2020) projects out the exact lowest $N_{\mathrm{ex}} = 16 > g_0$ eigenstates before drawing $R$ Haar-random probes on $\mathcal{V}^\perp$ with double-pass DGKS reorthogonalization and non-parametric $\mathrm{BC}_a$ $95\%$ confidence intervals ($B \ge 1{,}000$ bootstrap resamples), closing all $5.3$ decades to $\max|\Delta C_v| \le 1.75\times 10^{-3}$ ($N = 12$) and $\ln 2$ sum-rule error $\le 6.13 \times 10^{-7}$ (**[Stochastic Krylov estimator]**). Omitting DGKS leaks ghost weight back into $E_0$.

<details class="tufte-sidenote" id="sn-ksl102-krylov-kpm" markdown="1">
<summary>Concept Wiki · Krylov, Jackson-KPM &amp; OFTLM</summary>

Exact low-energy deflation ($P_0 + \mathcal{V}^\perp$), double-pass DGKS reorthogonalization, and compact-support Jackson Chebyshev damping ($T \ge 3\sigma_E$) form the core spin-space solver suite shared across static thermodynamics and dynamical structure factors. <span class="glossary-wiki-planned" data-glossary-term="krylov-kpm-ftlm" data-wiki-slug="krylov-kpm-ftlm">Concept Wiki note planned</span>

</details>

### 4.3 Infinite-2D Linked-Cluster HTE and the $\mathcal{O}(\beta^8)$ 4-cycle diagnostic

Expanding the dimensionless free energy per site as $-\beta f(\beta) = \ln 2 + \sum_{n\ge 2}\frac{\kappa_n}{n!}\beta^n$ over all $48$ $S_3$-isomorphism classes ($439$ clusters, $b \le 6$ bonds) yields exact rational thermodynamic-limit cumulants $\kappa_2 = \frac{3}{2}$, $\kappa_4 = -15$, $\kappa_6 = 696$, $\kappa_8 = -73{,}848$ through $\beta^{14}$ at $h = 0$ and $\beta^{12}$ for all $h \ge 0$ (Singh & Oitmaa 2017; Oitmaa, Koga & Singh 2018, **[Exact series]**). Comparing directly against exact $N = 8, 12$ ED gives exact agreement through $\beta^7$, followed at $\mathcal{O}(\beta^8)$ by exact **non-contractible 4-cycle shifts** ($+864$ on $N = 8$, $+288$ on $N = 12$, i.e. $+1{,}152$ per 4-cycle per spin; KSL-102-F03(c)). Pole- and Froissart-doublet-guarded Padé ensembles reject spurious real-axis defects (such as the $h = 0$ order-14 $[3/3](\beta^2)$ doublet at $\beta^2 \approx 0.686$) and resolve $T_H \approx 1.53$ to $|\Delta C_v| \le 5.9\times 10^{-4}$ ($T \ge 1.5$), while honestly flagging $T_L \approx 0.048$ as beyond HTE reach (**[Controlled analytic continuation]**).

## 5. References {#references}

- Lieb, E. H. (1994), *Flux phase of the half-filled band*, Phys. Rev. Lett. **73**, 2158–2161, [arXiv:cond-mat/9410025](https://arxiv.org/abs/cond-mat/9410025).
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Weiße, A., Wellein, G., Alvermann, A., and Fehske, H. (2006), *The kernel polynomial method*, Rev. Mod. Phys. **78**, 275–306, [arXiv:cond-mat/0504627](https://arxiv.org/abs/cond-mat/0504627).
- Nasu, J., Udagawa, M., and Motome, Y. (2015), *Thermal fractionalization of quantum spins in a Kitaev model: Temperature-linear specific heat and coherent transport of Majorana fermions*, Phys. Rev. B **92**, 115122, [arXiv:1504.01259](https://arxiv.org/abs/1504.01259).
- Singh, R. R. P., and Oitmaa, J. (2017), *High-temperature thermodynamics of the honeycomb-lattice Kitaev–Heisenberg model*, Phys. Rev. B **96**, 144414, [arXiv:1707.01126](https://arxiv.org/abs/1707.01126).
- Gohlke, M., Moessner, R., and Pollmann, F. (2018), *Dynamical and topological properties of the Kitaev model in a $[111]$ magnetic field*, Phys. Rev. B **98**, 014418, [arXiv:1804.06811](https://arxiv.org/abs/1804.06811).
- Oitmaa, J., Koga, A., and Singh, R. R. P. (2018), *Incipient and well-developed entropy plateaus in spin-$S$ Kitaev models*, Phys. Rev. B **98**, 214404, [arXiv:1809.10112](https://arxiv.org/abs/1809.10112).
- Morita, K., and Tohyama, T. (2020), *Finite-temperature properties of the Kitaev–Heisenberg models on kagome and triangular lattices studied by improved finite-temperature Lanczos methods*, Phys. Rev. Research **2**, 013205, [arXiv:1911.09266](https://arxiv.org/abs/1911.09266).
- Goulart, P. J., and Chen, Y. (2024), *Clarabel: An interior-point solver for conic programs with quadratic objectives*, [arXiv:2405.12762](https://arxiv.org/abs/2405.12762).
