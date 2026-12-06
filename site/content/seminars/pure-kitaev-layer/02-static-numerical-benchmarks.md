---
id: "pure-kitaev-static-numerical-benchmarks"
track_id: "pure-kitaev-layer"
title: "Static Numerical Benchmarks: Exact Diagonalization, SDP Bounds, and Two-Scale Thermodynamics"
subtitle: "Airtight variational/convex energy sandwiches, finite-torus geometry traps, the exact $1/27$ high-field flux limit, $N=12$ length-2 flux tunneling in $\\chi_0$, and five-decade thermal fractionalization across ED, OFTLM, KPM, and infinite-2D Linked-Cluster HTE"
order: 20
visible: true
module_mode: "standalone"
evidence_status: "verified-note"
revised_at: "2026-12"
prerequisites: "Exact diagonalization, basic convex semidefinite programming, and canonical finite-temperature statistical mechanics."
conventions: "Canonical ferromagnetic Pauli [111] Kitaev Hamiltonian H(h) = -sum_{<ij>_gamma} sigma_i^gamma sigma_j^gamma - (h / sqrt(3)) sum_i (sigma_i^x + sigma_i^y + sigma_i^z) with K_Pauli = -1 and h >= 0. Conversions to spin-1/2 (S_i^a = sigma_i^a / 2): (i) same physical Hamiltonian H_spin = H_Pauli has K_spin = -4, T_spin = T_Pauli, h_spin = 2 h_Pauli, and chi_spin = chi_Pauli / 4 (used in the susceptibility table); (ii) rescaled unit-exchange spin-1/2 (|K_S| = 1, H_Pauli = 4 H_{S=1/2}) has T_Pauli = 4 T_{S=1/2}, h_Pauli = 2 h_{S=1/2}, and chi_{S=1/2}^{|K_S|=1} = chi_Pauli. Nasu-Udagawa-Motome (2015, J_x+J_y+J_z = 1) has H_Pauli = 3 H_Nasu and T_Pauli = 3 T_Nasu. Energies e_0, entropies s, specific heats C_v, and susceptibilities chi are intensive per honeycomb site (N = 2 N_cells)."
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
related_modules:
  - "pure-kitaev-kinematics-walks-and-dos"
  - "pure-kitaev-exact-dynamics"
  - "pure-kitaev-numerical-dynamics"
  - "scmft-part3-kkt-constraints-and-models"
figures:
  - src: "../../assets/img/seminars/pk-m2-ed-sdp-and-susceptibility.png"
    alt: "Three-panel static benchmark atlas showing (a) dual-certified Clarabel Pauli SOS SDP lower bounds bracketing exact Lanczos ED across N = 8, 12, 18 tori and exact thermodynamic energy e_0 = -W_3(1)/2, (b) plaquette flux <W_p(h)> showing the N = 8 pi-flux ground state (W_p = -1) at h = 0 and exact convergence to 1/27 at high fields, and (c) zero-field [111] static susceptibility across sc-MFT, free matter, N = 8, 12, 18 tori, and L -> infinity highlighting the N = 12 length-2 flux-tunneling split chi_adiab - chi_iso = 3b"
    caption: "Static ground-state and susceptibility oracles of the Kitaev honeycomb layer: (a) unconditional Pauli SOS SDP lower bounds $E_{\\mathrm{SDP}}^{\\mathrm{cert}}(h) \\le E_0^{\\mathrm{ED}}(h)$ saturating $-\\sqrt{3}/2$ on $N = 8$ to $8.5\\times 10^{-9}$; (b) plaquette flux $\\langle W_p(h)\\rangle$ exposing the small-torus $N = 8$ $\\pi$-flux reversal and exact high-field saturation at $(1/\\sqrt{3})^6 = 1/27$; (c) exact zero-field susceptibility $\\chi_0^{[111]}$ ($5.45\\times$ above auxiliary sc-MFT) with the $N = 12$ length-2 wrap-around tunneling split $+3b = +0.572$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/pk-m2-two-scale-thermodynamics-hte.png"
    alt: "Three-panel finite-temperature benchmark atlas at h = 0 showing (a) five-decade specific heat C_v(T) comparing exact N = 12 Full-ED, Orthogonalized FTLM with BCa confidence intervals, Jackson KPM with its sub-resolution Nernst-violating cutoff T < 3 sigma_E shaded, bare order-12 HTE blowup, and pole-guarded infinite-2D Pade HTE across T_L and T_H = 1.53, (b) cumulative entropy s(T)/ln 2 showing the half-entropy plateau, N = 12 residual s_0 = (ln 4)/12, and KPM negative entropy dip, and (c) exact infinite-2D LCE cumulants versus finite tori exposing exact agreement through beta^7 and non-contractible 4-cycle shifts (+864 on N = 8, +288 on N = 12) at beta^8"
    caption: "Thermal fractionalization and finite-temperature solver guardrails at $h = 0$ (Pauli units, $T_{\\mathrm{Pauli}} = 4 T_{S=1/2} = 3 T_{\\mathrm{Nasu}}$): (a) five-decade specific heat $C_v(T)$ separating low-$T$ $\\mathbb{Z}_2$ flux proliferation ($T_L$) from high-$T$ Majorana bonding ($T_H \\approx 1.53$), exposing both the KPM resolution floor $3\\sigma_E$ and bare-HTE divergence; (b) $\\ln 2$ entropy sum rule closed to $\\le 6.1\\times 10^{-7}$ by ED and OFTLM; (c) exact infinite-2D honeycomb Linked-Cluster Expansion matching finite tori identically through $\\beta^7$ before non-contractible 4-cycles enter sharply at $\\mathcal{O}(\\beta^8)$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "A self-contained seminar on certifying static ground-state and finite-temperature observables directly in the spin-1/2 Hilbert space without Majorana approximations: dual-certified Pauli SOS semidefinite lower bounds, finite-torus geometry stratification, the exact 1/27 high-field flux limit, isothermal vs. adiabatic susceptibility splitting on N = 12, and five-decade two-scale thermodynamics across Full-ED, KPM, Orthogonalized FTLM, and exact infinite-2D Linked-Cluster HTE."
---

Even though the zero-field Kitaev honeycomb model is exactly solvable in Majorana variables, **pure spin-space numerical benchmarks** remain indispensable for two reasons. First, every variational ansatz—whether Majorana mean-field theory, Gutzwiller projection, or a finite-bond-dimension tensor network—only approaches the ground state from above; without an independent floor and exact finite-volume spin oracles, hidden correlation energy stays invisible. Second, the moment thermal fluctuations ($T > 0$) populate all $2^{N/2}$ $\mathbb{Z}_2$ flux sectors simultaneously—or a weak $[111]$ field begins probing the zero-field susceptibility—exact diagonalization, convex semidefinite programming, stochastic Krylov methods, and linked-cluster high-temperature expansions provide a **convention-locked benchmark ladder** whose failure modes are every bit as instructive as their successes.

This self-contained module presents our verified static numerical architecture directly in the $2^N$-dimensional spin-$1/2$ Hilbert space, documenting exact ground-state energy sandwiches, subtle finite-torus anomalies, and five-decade finite-temperature fractionalization together with the concrete Lakatosian falsifiers that bound each algorithm.

## 1. Canonical Pauli $[111]$ model and finite-torus geometry traps {#torus-geometry}

All benchmarks in this module standardize on the ferromagnetic Pauli-operator Kitaev Hamiltonian with unit exchange ($K_{\mathrm{Pauli}} = -1$, corresponding to same-Hamiltonian canonical spin-$\tfrac{1}{2}$ exchange $K_{\mathrm{spin}} = -4$ and field $h_{\mathrm{spin}} = 2h$, or to Gohlke, Moessner & Pollmann 2018's rescaled unit-exchange spin-$\tfrac{1}{2}$ sum-field convention via $H_{\mathrm{Pauli}} = 4 H_{\mathrm{Gohlke}}$ and $h_{\mathrm{canon}} = 2\sqrt{3}\,h_{\mathrm{sum}}$, mapping $h_{c,\mathrm{FM}} \approx 0.014 \mapsto 0.0485$):

$$
H(h) = -\sum_{\langle ij\rangle_\gamma} \sigma_i^\gamma \sigma_j^\gamma
- \frac{h}{\sqrt{3}}\sum_i \bigl(\sigma_i^x + \sigma_i^y + \sigma_i^z\bigr),
\qquad h \ge 0.
$$

At the integrable zero-field limit ($h = 0$), the thermodynamic ground state lives in the zero-flux sector ($\langle W_p\rangle = +1$) with energy per spin $e_0^\infty = -\frac{1}{2}W_3(1) = -0.78729862$ and nearest-neighbor bond correlator $\langle\sigma_i^\gamma\sigma_j^\gamma\rangle_\gamma = \frac{1}{3}W_3(1) = 0.52486575$. On small periodic $L_1 \times L_2$ tori ($N = 2 L_1 L_2$ spins), however, **four finite-volume and high-field anchors** immediately catch unguarded numerics:

1. **Tiny-torus $\pi$-flux reversal ($N = 8$, $2\times 2$):** On the smallest $2\times 2$ periodic torus, the exact ground state is *not* flux-free—it is a unique **full $\pi$-flux state** ($W_p = -1$, degeneracy $g_0 = 1$, $e_0 = -\sqrt{3}/2 = -0.86602540$, Figure 1b). Enforcing Lieb's thermodynamic $W_p = +1$ expectation blindly on $N = 8$ misses the true ground state!
2. **Mixed-flux degeneracy ($N = 12$, $2\times 3$):** Because $3 \nmid L_1$, the $2\times 3$ torus misses the Dirac points $\pm\mathbf{K}$ and develops a fourfold degenerate ground manifold ($g_0 = 4$, $e_0 = -0.81669023$) mixing $1$ flux-free state with $3$ degenerate $4$-vison stripe sectors—creating a large finite-volume residual entropy $s_0 = (\ln 4)/12 = 0.115525$ (`16.7%` of $\ln 2$!).
3. **Dirac-sampling pure zero-flux cluster ($N = 18$, $3\times 3$):** Because $3 \mid L_1, L_2$, the $3\times 3$ torus samples $\pm\mathbf{K}$ directly and restores a pure zero-flux ground manifold ($W_p = +1$, $g_0 = 3$, $e_0 = -0.79397237$, flux gap $\Delta_{\mathrm{flux}} = +0.2169$).
4. **Exact high-field plaquette flux limit ($1/27$, not $0$):** In the $[111]$-polarized product state $|\!\uparrow_{111}\rangle^{\otimes N}$ ($h \to \infty$), every spin satisfies $\langle\sigma_i^\alpha\rangle = 1/\sqrt{3}$, so the six-Pauli hexagon operator saturates strictly at

$$
\langle W_p\rangle_{\mathrm{pol}} = \left(\frac{1}{\sqrt{3}}\right)^6 = \frac{1}{27} \approx 0.037037,
$$

correcting the casual claim $\langle W_p\rangle \to 0$ (which holds only at infinite temperature $T \to \infty$, where $\operatorname{Tr}(W_p)/2^N = 0$). Exact Lanczos sweeps confirm $\mathcal{O}(1/h)$ convergence straight to $1/27$ (Figure 1b).

## 2. Dual-certified Pauli SOS semidefinite lower bounds {#sdp-sandwich}

Pairing upper-bound variational methods with convex **Pauli Positivstellensatz / Lasserre–NPA sum-of-squares (SOS) semidefinite programs** constructs an unconditional **energy sandwich**

$$
E_{\mathrm{SDP}}^{\mathrm{cert}}(h) \le E_0(h) \le E_{\mathrm{var}}(h).
$$

If the shifted Hamiltonian decomposes as $H - E\,\mathbf{1} = \sum_k O_k^\dagger O_k \succeq 0$ over local Pauli-word polynomials $O_k$, then $E \le E_0(h)$ holds in *every* quantum state—with zero variational bias and no wavefunction ansatz. Because spin-$1/2$ operators on distinct sites commute rather than anticommute, pure spin lower bounds operate directly on translation- and $C_3$-invariant Pauli moment matrices (`Clarabel`, Goulart & Chen 2024).

Two rigorous guardrails prevent spurious bounds:

- **Operator basis sufficiency:** Minimizing over unconstrained nearest-neighbor $2$-RDM marginals collapses trivially to $-1.5$ per spin at $h = 0$ (each bond ignoring frustration at shared vertices). Lifting to a $35$-operator complex-Hermitian basis combining local star, bond, and hexagon $W_p$ words (`166`–`175` symmetry orbits) tightens the bound dramatically.
- **Unconditional dual certification:** Interior-point solvers routinely return `AlmostSolved` near redundant linear constraints; an uncertified primal objective is *never* a mathematical bound. Extracting dual variables $(z, Z)$ and explicitly penalizing any negative-eigenvalue slack and equality residual yields an airtight lower bound at any finite solver tolerance:

$$
E_{\mathrm{cert}}(h) = c_0 - b^T z - 2M\max\bigl(0, -\lambda_{\min}(Z)\bigr) - \|q + A^T z\|_1 \le E_0(h).
$$

Across $N = 8, 12, 18$, this certificate achieves **zero violations (`max_violation = 0.0`)**, saturates the exact Anderson star bound $-\sqrt{3}/2$ on $N = 8$ at $h = 0$ to `8.5e-9`, and brackets $N = 18$ Lanczos ED cleanly across all fields (Figure 1a):

| Field $h$ (Pauli $[111]$) | $N = 8$ Certified SDP / ED | $N = 12$ Certified SDP / ED | $N = 18$ Certified SDP / ED | $N = 18$ Gap $(E_{\mathrm{ED}} - E_{\mathrm{SDP}})$ |
| :---: | :---: | :---: | :---: | :---: |
| `0.0000` | `-0.86602541` / `-0.86602540` | `-0.86602540` / `-0.81669023` | `-0.86602540` / `-0.79397237` | `0.07205` (`9.08%`) |
| `0.0485` | `-0.89538940` / `-0.86855966` | `-0.89598934` / `-0.82082400` | `-0.89721174` / `-0.79921536` | `0.09800` (`12.26%`) |
| `0.2500` | `-1.02692749` / `-0.93524776` | `-1.03102849` / `-0.93405505` | `-1.03759218` / `-0.93305903` | `0.10453` (`11.20%`) |
| `0.5000` | `-1.21081353` / `-1.14369455` | `-1.22051950` / `-1.14290003` | `-1.23174482` / `-1.14250998` | `0.08923` (`7.81%`) |
| `2.0000` | `-2.57852920` / `-2.56258309` | `-2.58933250` / `-2.56245546` | `-2.59959528` / `-2.56239253` | `0.03720` (`1.45%`) |

## 3. Zero-field static susceptibility and $N = 12$ length-2 flux tunneling {#zero-field-susceptibility}

Computing the exact zero-field static susceptibility $\chi_0^{[111]}$ purely in spin space exposes a subtle degeneracy distinction whenever $g_0 > 1$. Let $P_0 = \sum_{m=1}^{g_0} |0_m\rangle\langle 0_m|$ project onto the exact ground manifold ($Q_0 = \mathbf{1} - P_0$). Because $[H_0, W_p] = 0$ and every spin operator flips adjacent plaquettes, first-order magnetization vanishes identically inside $P_0$. Solving $(H_0 - E_0)|x_m^b\rangle = Q_0 M^b|0_m\rangle$ via double-pass DGKS Lanczos conjugate gradients builds the exact $g_0 \times g_0$ second-order susceptibility matrix $W_{mm'}^{ab} = \frac{2}{N}\langle 0_m|M^a(H_0 - E_0)^{-1}Q_0 M^b|0_{m'}\rangle$ ($M^a = \sum_i \sigma_i^a$), defining two distinct physical limits:

$$
\chi_{\mathrm{iso}}(\hat{\mathbf{n}}) = \frac{1}{g_0}\operatorname{Tr}\bigl[W(\hat{\mathbf{n}})\bigr],
\qquad
\chi_{\mathrm{adiab}}(\hat{\mathbf{n}}) = \lambda_{\max}\bigl[W(\hat{\mathbf{n}})\bigr] = -\left.\frac{\partial^2 e_0(h\hat{\mathbf{n}})}{\partial h^2}\right|_{h=0}.
$$

| Periodic Torus ($N$) | Ground Manifold ($g_0$, Flux) | $\chi_{\mathrm{iso}}^{[111]}$ (Pauli) | $\chi_{\mathrm{adiab}}^{[111]}$ (Pauli) | $\chi_{\mathrm{iso}}^{[111]}$ (same-$H$, $K_{\mathrm{spin}}=-4$) | Spin-ED vs. Majorana Lock |
| :--- | :--- | :---: | :---: | :---: | :---: |
| $2\times 2$ ($N = 8$) | $g_0 = 1$, full $\pi$-flux ($W_p = -1$) | `2.154700538` | `2.154700538` | `0.538675` | `5.33e-15` |
| $2\times 3$ ($N = 12$) | $g_0 = 4$ ($1\times$ zero-flux $+ 3\times$ $4$-vison) | `2.885769132` | `3.457647640` | `0.721442` | `7.99e-15` |
| $3\times 3$ ($N = 18$) | $g_0 = 3$, pure zero-flux ($W_p = +1$) | `3.343038701` | `3.343038701` | `0.835760` | `3.32e-13` |
| Thermodynamic ($L \to \infty$) | Pure zero-flux ($3\mid L$ & $3\nmid L$ scaling) | `4.11 ± 0.02` | `4.11 ± 0.02` | `1.028 ± 0.005` | `5.45×` above sc-MFT (`0.7536`) |

Why do $\chi_{\mathrm{iso}}^{[111]}$ and $\chi_{\mathrm{adiab}}^{[111]}$ split exclusively on $N = 12$ ($2\times 3$)—with $(\chi_{\mathrm{adiab}} - \chi_{\mathrm{iso}})/\chi_{\mathrm{adiab}} = 16.54\%$, or $+19.82\%$ above $\chi_{\mathrm{iso}}$? Along the short $L_1 = 2$ circumference, two spin flips form a **length-2 non-contractible wrap-around loop** that tunnels directly between the zero-flux sector and the three $4$-vison stripes at second order! Thus $W^{[111]}_{N=12}$ has uniform diagonal $a = 2.885769$ and uniform off-diagonal tunneling $b = 0.190626$, diagonalizing to $\{a - b\,(\times 3),\; a + 3b = 3.457648\}$ (Figure 1c). For every torus with $L_1, L_2 \ge 3$, length-2 wrap-around tunneling vanishes identically.

## 4. Two-scale thermodynamics: Full-ED, KPM, OFTLM, and exact Linked-Cluster HTE {#two-scale-thermodynamics}

At finite temperature $T > 0$, thermal fractionalization releases $\ln 2$ entropy per spin across two cleanly separated crossovers—a low-$T$ localized $\mathbb{Z}_2$ flux proliferation scale $T_L \approx 0.048$ and a high-$T$ itinerant Majorana bonding scale $T_H \approx 1.50\text{--}1.53$ in canonical Pauli units (mapping Nasu, Udagawa & Motome 2015's $T_H^{\mathrm{Nasu}} \approx 0.511 \mapsto 1.533$ via $T_{\mathrm{Pauli}} = 3 T_{\mathrm{Nasu}}$, and Oitmaa, Koga & Singh 2018's $T_L^S \approx 0.012, T_H^S \approx 0.375 \mapsto 0.048, 1.50$ via $T_{\mathrm{Pauli}} = 4 T_{S=1/2}$).

Spanning five temperature decades ($T \in [5\times 10^{-4}, 100]$) reliably requires combining four complementary static solvers—each governed by an explicit non-LLM falsifier benchmarked against exact $N = 8, 12$ full-ED thermal oracles (which close the finite-volume entropy sum rule $s_0 + \int_{T_{\min}}^{T_{\max}} C_v(T)\,\mathrm{d}(\ln T) + \frac{3/2 + h^2}{2 T_{\max}^2} = \ln 2$ to $\le 5.80 \times 10^{-7}$):

<div class="seminar-callout callout-ochre">
<p><strong>Three Lakatosian falsifiers of finite-temperature solvers (Figure 2):</strong></p>
<ul>
<li><strong>KPM Nernst-law violation below $3\sigma_E$:</strong> Jackson-damped Chebyshev KPM (Weiße et al. 2006) accurately captures intermediate-to-high-$T$ thermodynamics ($\max|\Delta C_v| \le 9.2\times 10^{-3}$ for $T \ge 3\sigma_E = 3\pi a / M$). Below $\sigma_E$, continuous kernel broadening smears the discrete ground-state delta peak, breaking Nernst's third law and driving $s^{\mathrm{KPM}}(0^+) &lt; 0$ (Figure 2b)—while Lorentz Cauchy wings inflate $C_v$ error by $26.4\times$. KPM must therefore gate strictly on $T \ge 3\sigma_E$.</li>
<li><strong>OFTLM exact low-energy deflation:</strong> Orthogonalized FTLM (Morita &amp; Tohyama 2020) projects out the exact lowest $N_{\mathrm{ex}} = 16 &gt; g_0$ eigenstates before drawing Haar-random probes on $\mathcal{V}^\perp$ with double-pass DGKS reorthogonalization and $\mathrm{BC}_a$ 95% confidence intervals—closing all 5.3 decades to $\max|\Delta C_v| \le 1.75\times 10^{-3}$ ($N = 12$) and $\ln 2$ sum-rule error $\le 6.13 \times 10^{-7}$. Omitting DGKS leaks ghost weight back into $E_0$.</li>
<li><strong>Infinite-2D Linked-Cluster HTE &amp; the $\mathcal{O}(\beta^8)$ 4-cycle falsifier:</strong> Enumerating all $48$ $S_3$-isomorphism classes ($439$ clusters, $b \le 6$ bonds) yields exact rational thermodynamic-limit cumulants $\kappa_2 = \frac{3}{2}$, $\kappa_4 = -15$, $\kappa_6 = 696$, $\kappa_8 = -73{,}848$ through $\beta^{14}$ at $h = 0$ and $\beta^{12}$ for all $h \ge 0$ (Singh &amp; Oitmaa 2017; Oitmaa, Koga &amp; Singh 2018). Comparing directly against exact $N = 8, 12$ ED gives exact agreement through $\beta^7$, followed at $\mathcal{O}(\beta^8)$ by exact <strong>non-contractible 4-cycle shifts</strong> ($+864$ on $N = 8$, $+288$ on $N = 12$, i.e. $+1{,}152$ per 4-cycle per spin; Figure 2c). Pole- and Froissart-doublet-guarded Padé ensembles reject spurious real-axis defects (such as the $h = 0$ order-14 $[3/3](\beta^2)$ doublet at $\beta^2 \approx 0.686$) and resolve $T_H \approx 1.53$ cleanly to $|\Delta C_v| \le 5.9\times 10^{-4}$ ($T \ge 1.5$), while honestly flagging $T_L \approx 0.048$ as beyond HTE reach.</li>
</ul>
</div>

## 5. References {#references}

- Weiße, A., Wellein, G., Alvermann, A., and Fehske, H. (2006), *The kernel polynomial method*, Rev. Mod. Phys. **78**, 275–306.
- Nasu, J., Udagawa, M., and Motome, Y. (2015), *Thermal fractionalization of quantum spins in a Kitaev model: Temperature-linear specific heat and coherent transport of Majorana fermions*, Phys. Rev. B **92**, 115122.
- Singh, R. R. P., and Oitmaa, J. (2017), *High-temperature thermodynamics of the honeycomb-lattice Kitaev–Heisenberg model*, Phys. Rev. B **96**, 144414.
- Gohlke, M., Moessner, R., and Pollmann, F. (2018), *Dynamical and topological properties of the Kitaev model in a $[111]$ magnetic field*, Phys. Rev. B **98**, 014418.
- Oitmaa, J., Koga, A., and Singh, R. R. P. (2018), *Incipient and well-developed entropy plateaus in spin-$S$ Kitaev models*, Phys. Rev. B **98**, 214404.
- Morita, K., and Tohyama, T. (2020), *Finite-temperature properties of the Kitaev–Heisenberg models on kagome and triangular lattices studied by improved finite-temperature Lanczos methods*, Phys. Rev. Research **2**, 013205.
- Goulart, P. J., and Chen, Y. (2024), *Clarabel: An interior-point solver for conic programs with quadratic objectives*, arXiv:2405.12762.
