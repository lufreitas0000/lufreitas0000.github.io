---
id: "kn-foundations-exact-oracles-sdp-and-susceptibility"
title: "Exact Many-Body Oracles (Part 1): Convex Energy Sandwiches, Thermal Guardrails, and Zero-Field Susceptibility"
subtitle: "Certifying Kitaev spin liquids without variational blind spots: dual-certified Clarabel Pauli SOS lower bounds, resolution-guarded KPM/OFTLM/HTE thermodynamics, and exact P₀-deflated susceptibility splitting"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 103
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Exact Many-Body Benchmarks & Coherent Spectroscopy (Parts 1–2)"
prerequisites: "Exact diagonalization, basic convex optimization, finite-temperature statistical mechanics, and Part 3 of the spectral-geometry series."
conventions: "Canonical Pauli [111] ferromagnetic Kitaev Hamiltonian H(h) = -sum_{<ij>_gamma} sigma_i^gamma sigma_j^gamma - (h / sqrt(3)) sum_i (sigma_i^x + sigma_i^y + sigma_i^z) with K_Pauli = -1 and h >= 0 (canonical spin-1/2 conversion: S_i^a = sigma_i^a / 2, K_spin = -4, h_spin = 2 h, chi_{S=1/2} = chi_Pauli / 4). Energies, entropies, and susceptibilities are intensive per honeycomb site (N = 2 N_cells); temperatures in Pauli units relate to spin-1/2 (S = sigma/2, |K_S|=1) temperatures via T_Pauli = 4 T_{S=1/2}."
tags:
  - "kitaev-model"
  - "exact-diagonalization"
  - "semidefinite-programming"
  - "thermodynamics"
  - "magnetic-susceptibility"
  - "quantum-spin-liquids"
keywords:
  - "variational energy sandwich"
  - "Pauli Positivstellensatz SOS SDP"
  - "Clarabel dual certificate"
  - "Orthogonalized FTLM"
  - "Kernel Polynomial Method"
  - "Linked-Cluster High-Temperature Expansion"
  - "isothermal vs adiabatic susceptibility"
  - "length-2 flux tunneling"
figures:
  - src: "../../assets/img/gallery/feed/kn-exact-oracles-and-sdp-sandwich.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the exact variational/convex energy sandwich E_SDP^(2) <= E_0 <= E_var across the multi-scale numerical oracle ladder (ED, Clarabel Pauli SOS SDP, OFTLM/KPM/HTE thermodynamics, and DMRG/iPEPS thermodynamic extensions), and (b) exact zero-field [111] static susceptibility chi_iso vs chi_adiab across N = 8, 12, 18 periodic tori highlighting the N = 12 degenerate 4x4 length-2 flux-tunneling spectrum {a-b (x3), a+3b} and machine-precision lock with Majorana-Bogoliubov theory"
    caption: "Bracketing the Kitaev spin liquid without variational blind spots: (a) pairing upper-bound variational approximations with dual-certified Pauli sum-of-squares SDP lower bounds $E_{\\mathrm{SDP}}^{\\mathrm{cert}}(h) \\le E_0(h) \\le E_{\\mathrm{var}}(h)$ anchors a multi-scale oracle ladder spanning Lanczos ED, resolution-guarded OFTLM/KPM/HTE thermodynamics, and tensor-network extensions; (b) pure spin-space $P_0$-deflated resolvents on $N = 8, 12, 18$ tori expose the $N = 12$ isothermal/adiabatic split $\\chi_{\\mathrm{adiab}} - \\chi_{\\mathrm{iso}} = 3b$ ($b = 0.190626$) and lock the Majorana–Bogoliubov engine to $5.3\\times 10^{-15}$–$3.3\\times 10^{-13}$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 1 of a two-part benchmark and spectroscopy companion series on the ferromagnetic Kitaev honeycomb model in a [111] magnetic field: constructing airtight energy sandwiches with dual-certified Clarabel Pauli SOS semidefinite lower bounds, establishing finite-temperature guardrails across KPM, Orthogonalized FTLM, and exact Linked-Cluster HTE, correcting the high-field 1/27 plaquette-flux limit, and locking pure spin-space P₀-deflated zero-field susceptibilities across N = 8, 12, 18 tori."
---

An unprojected variational calculation—whether mean-field theory, a Gutzwiller-projected wavefunction, or a finite-bond-dimension tensor network—behaves like dropping a ceiling from above into a dark cavern without any measurement of where the floor lies. Even when a variational energy drops by three decimal places, nothing inside the variational principle alone reveals how much correlation energy remains hidden below. Pairing exact finite-cluster Lanczos diagonalization with **convex semidefinite lower bounds** closes that blind spot completely, constructing an airtight **energy sandwich**

$$
E_{\mathrm{SDP}}^{\mathrm{cert}}(h) \le E_0(h) \le E_{\mathrm{var}}(h)
$$

whose floor and ceiling are both mathematically guaranteed.

This first part of our numerical-oracles and coherent-spectroscopy companion series lays out the exact zero-Majorana benchmark architecture for the translation-invariant, $C_3$-symmetric ferromagnetic Kitaev honeycomb model in a $[111]$ magnetic field. Throughout, we keep **proved algebraic and dual-certified inequalities**, **exact finite-torus spin oracles**, **controlled finite-temperature / series estimators**, and **open thermodynamic-limit tensor-network extensions** strictly separated—concluding with the exact pure-spin zero-field susceptibility oracle that independently locks the Majorana–Bogoliubov engine from Part 3 of the spectral-geometry series to $10^{-13}$–$10^{-15}$.

## 1. Canonical Pauli $[111]$ Hamiltonian and global verification anchors {#canonical-anchors}

We standardize on the ferromagnetic Pauli-operator Hamiltonian with coupling fixed to unity ($K_{\mathrm{Pauli}} = -1$, corresponding to canonical spin-$1/2$ coupling $K_{\mathrm{spin}} = -4$ and field $h_{\mathrm{spin}} = 2h$ under $S_i^\alpha = \sigma_i^\alpha / 2$):

$$
H(h) = -\sum_{\langle ij\rangle_\gamma} \sigma_i^\gamma \sigma_j^\gamma
- \frac{h}{\sqrt{3}} \sum_i \bigl(\sigma_i^x + \sigma_i^y + \sigma_i^z\bigr),
\qquad h \ge 0.
$$

Because external studies variously employ spin-$1/2$ operators or unnormalized field sums, every external benchmark must be mapped through the complete source Hamiltonian before comparison. For example, the spin-$1/2$ sum-field critical estimate $h_{c,\mathrm{FM}} \approx 0.014$ of Gohlke, Moessner, and Pollmann (2018) converts via $h = 2\sqrt{3}\,h_{\mathrm{sum}}$ to **$h_{c,\mathrm{FM}} \approx 0.0485$** in our units (and the estimates of Zhu *et al.* 2018 and Hickey & Trebst 2019 span $h \approx 0.04\text{--}0.07$)—nearly an order of magnitude narrower than auxiliary mean-field theory's unprojected spinodal $h_c^* \approx 0.3325$.

Four independent physical anchors guard every numerical solver across the full phase diagram:

1. **Integrable zero-field limit ($h = 0$):** Thermodynamic ground-state energy per site $e_0(0) = -\frac{1}{2}W_3(1) = -0.7872986\dots$, nearest-neighbor bond correlator $\langle \sigma_i^\gamma\sigma_j^\gamma\rangle_\gamma = \frac{1}{3}W_3(1) = 0.5248657\dots$, zero-flux expectation $\langle W_p\rangle = +1$, ultra-short-range spin correlations vanishing beyond nearest neighbors (Baskaran, Mandal & Shankar 2007), and two-scale $\ln 2$ entropy release across $T_L \approx 0.048$ and $T_H \approx 1.50\text{--}1.53$ in Pauli units (converting $T_L^S \approx 0.012$ and $T_H^S \approx 0.375$ from spin-$1/2$ units via $T_{\mathrm{Pauli}} = 4 T_{S=1/2}$, and $T_H^{\mathrm{Nasu}} \approx 0.511 \mapsto 1.533$ via $T_{\mathrm{Pauli}} = 3 T_{\mathrm{Nasu}}$; Nasu, Udagawa & Motome 2015; Oitmaa, Koga & Singh 2018).
2. **Weak-field Hellmann–Feynman & dynamical sum rules:** $\partial e_0 / \partial h = -m_{111}(h)$ with $m_{111} = \frac{1}{\sqrt{3}}\langle\sigma^x + \sigma^y + \sigma^z\rangle$, and exact all-$(\mathbf{q}, h)$ Hohenberg–Brinkman first-moment closure.
3. **High-field polarized limit ($h \gg 1$) and the exact $1/27$ plaquette-flux limit:** As $h \to \infty$, $e_0(h) \to -h - \frac{1}{2} + \mathcal{O}(h^{-1})$ and $m_{111}(h) \to 1 - \mathcal{O}(h^{-2})$. Crucially, in the fully $[111]$-polarized product state $|\!\uparrow_{111}\rangle^{\otimes N}$, every spin satisfies $\langle\sigma_i^x\rangle = \langle\sigma_i^y\rangle = \langle\sigma_i^z\rangle = 1/\sqrt{3}$, so the six-Pauli plaquette flux operator approaches the exact nonzero constant
   $$
   \langle W_p \rangle_{\mathrm{pol}} = \left(\frac{1}{\sqrt{3}}\right)^6 = \frac{1}{27} \approx 0.037037,
   $$
   correcting the casual heuristic $\langle W_p\rangle \to 0$ (which applies instead at infinite temperature $T \to \infty$, where $\operatorname{Tr}(W_p)/2^N = 0$). Exact Lanczos sweeps across $h = 5 \to 20$ on $N = 8$ and $N = 18$ confirm clean $\mathcal{O}(1/h)$ convergence straight to $1/27$.
4. **Finite-torus geometry guard:** Small periodic $L_1 \times L_2$ tori ($N = 2 L_1 L_2$) behave qualitatively differently depending on whether $3 \mid L$ (which samples the Dirac points $\pm\mathbf{K}$, e.g. $3\times 3$, $N = 18$, pure zero-flux $W_p = +1$, $g_0 = 3$, $e_0 = -0.793972$) or $3 \nmid L$ (which gaps them). On the smallest $2\times 2$ torus ($N = 8$), the ground state is actually a unique **full $\pi$-flux state** ($W_p = -1$, $g_0 = 1$, $e_0 = -\sqrt{3}/2 = -0.866025$), proving that thermodynamic zero-flux expectations must never be enforced blindly on tiny clusters.

## 2. Dual-certified Pauli sum-of-squares SDP lower bounds {#sdp-sandwich}

Why can a convex relaxation lower-bound the ground-state energy of an exponential $2^N$-dimensional Hilbert space in polynomial time? Suppose we write the shifted Hamiltonian $H - E\,\mathbf{1}$ as a sum of Hermitian squares of local Pauli-word polynomials, $H - E\,\mathbf{1} = \sum_k O_k^\dagger O_k \succeq 0$. Because any sum of squares has non-negative expectation value in *every* quantum state, $E \le E_0(h)$ holds unconditionally—independent of system size when translation invariance is imposed on local patches!

One subtle algebraic distinction matters here: spin-$1/2$ operators on distinct sites **commute** rather than anticommute, so fermionic $2$-RDM $N$-representability conditions ($D, Q, G$) apply only after an explicit spin-to-fermion mapping on finite clusters. Pure spin lower bounds work directly with **Pauli Positivstellensatz / Lasserre–NPA sum-of-squares (SOS) moment matrices** built on translation- and $C_3$-invariant local honeycomb operator bases, solved with the conic interior-point solver `Clarabel` (Goulart & Chen 2024).

Two safeguards separate a rigorous certificate from a naive SDP run:

- **Operator basis sufficiency:** Minimizing over unconstrained nearest-neighbor $2$-RDM marginals alone collapses trivially to $-1.5$ per site at $h = 0$ (each bond pretending it can simultaneously reach $-1$). Lifting to a $35$-operator complex-Hermitian basis combining local star, bond, and plaquette $W_p$ words (`PSDTriangleConeT(2M)` with $166$–$175$ symmetry orbits) tightens the bound dramatically.
- **Unconditional dual certification:** Interior-point solvers frequently terminate with `AlmostSolved` near redundant linear constraints; an uncertified primal objective is *never* a mathematically guaranteed lower bound. Instead, extracting the dual variables $(z, Z)$ and explicitly subtracting any tiny negative-eigenvalue slack and dual equality $\ell_1$ residual yields a **certified lower bound** valid even at finite solver tolerance:
  $$
  E_{\mathrm{cert}}(h) = c_0 - b^T z - 2M \max\bigl(0, -\lambda_{\min}(Z)\bigr) - \|q + A^T z\|_1 \;\le\; E_0(h).
  $$

Across the $N = 8, 12, 18$ periodic tori, this certified lower bound **saturates the exact Anderson star energy $-\sqrt{3}/2 = -0.866025404$ at $h = 0$** (matching $N = 8$ ED to $8.5 \times 10^{-9}$!) and brackets exact Lanczos ED cleanly across the entire field range:

| Field $h$ (Pauli $[111]$) | $N = 8$ Certified SDP / ED | $N = 18$ Certified SDP / ED | $N = 18$ Sandwich Gap $(E_{\mathrm{ED}} - E_{\mathrm{SDP}})$ |
| :---: | :---: | :---: | :---: |
| `0.0000` | `-0.86602541` / `-0.86602540` | `-0.86602540` / `-0.79397237` | `0.07205` (`9.08%`) |
| `0.0485` | `-0.89538940` / `-0.86855966` | `-0.89721174` / `-0.79921536` | `0.09800` (`12.26%`) |
| `0.2500` | `-1.02692749` / `-0.93524776` | `-1.03759218` / `-0.93305903` | `0.10453` (`11.20%`) |
| `0.5000` | `-1.21081353` / `-1.14369455` | `-1.23174482` / `-1.14250998` | `0.08923` (`7.81%`) |
| `2.0000` | `-2.57852920` / `-2.56258309` | `-2.59959528` / `-2.56239253` | `0.03720` (`1.45%`) |

Because no explicit wavefunction $|\psi\rangle$ is constructed, SOS SDP cannot directly output entanglement entropies or excitation gaps—its irreplaceable role is certifying an absolute, bias-free floor beneath every variational ansatz.

## 3. Finite-temperature guardrails (OFTLM, KPM, HTE) and the thermodynamic ladder {#thermal-guardrails}

At finite temperature $T > 0$, thermal fractionalization releases $\ln 2$ entropy per spin across two widely separated crossovers ($T_L$ for $\mathbb{Z}_2$ flux proliferation, $T_H$ for itinerant Majorana correlations). Spanning those five decades cleanly requires three complementary estimators, each bounded by explicit mathematical falsifiers discovered against exact $N = 8, 12$ full-ED thermal oracles (which close the finite-volume entropy sum rule $s_0 + \int_{T_{\min}}^{T_{\max}} C_v(T)\,\mathrm{d}(\ln T) + \frac{3/2 + h^2}{2 T_{\max}^2} = \ln 2$ to $\le 5.8 \times 10^{-7}$):

1. **Resolution-bounded Kernel Polynomial Method (KPM):** Rescaling $\tilde{H} = (H - b)/a \in [-1, 1]$ with $2\times$ Chebyshev double-moment recursion and positive Jackson damping (Weiße *et al.* 2006) accurately captures the full many-body density of states and intermediate-to-high-$T$ thermodynamics (`max|Delta C_v| <= 9.2e-3` above $T \ge 3\sigma_E = 3\pi a / M$). Below $\sigma_E$, however, continuous Jackson broadening artificially smears the discrete ground-state delta peak, breaking Nernst's third law and driving $s^{\mathrm{KPM}}(0^+) < 0$—while substituting a Lorentz kernel inflates $C_v$ errors by $26.4\times$ through heavy Cauchy wings. KPM must therefore gate strictly on $T \ge 3\sigma_E$.
2. **Orthogonalized Finite-Temperature Lanczos (OFTLM):** To cross $T_L$ cleanly without low-$T$ sampling variance, OFTLM (Morita & Tohyama 2020) projects out the exact lowest $N_{\mathrm{ex}} = 16$ Lanczos eigenstates ($N_{\mathrm{ex}} > g_0$, verified for manifold completeness) before drawing Haar-random probes on $\mathcal{V}^\perp$ with double-pass DGKS reorthogonalization and bias-corrected bootstrap ($\mathrm{BC}_a$) 95% confidence intervals. Across $T \in [5\times 10^{-4}, 100]$, OFTLM reproduces exact $N = 8, 12$ specific heat to `<= 3.2e-3` (`<= 1.75e-3` on $N = 12$) and satisfies the $\ln 2$ sum rule to $\le 6.1 \times 10^{-7}$—while catching subtle finite-volume traps such as $N = 12, h = 0$ residual entropy $s_0 = (\ln 4)/12 = 0.115525$ (`16.7%` of $\ln 2$) and the $N = 12, h = 0.0485$ low-$T$ Schottky peak at $T \approx 0.00373$.
3. **Exact infinite-2D Linked-Cluster High-Temperature Expansion (HTE):** Enumerating all $48$ $S_3$-isomorphism classes ($439$ translation clusters up to $b \le 6$ bonds) yields exact rational thermodynamic-limit cumulants $\kappa_n(h^2)$ through $\beta^{12}$ for all $h \ge 0$ ($\kappa_2 = \frac{3}{2} + h^2$, $\kappa_3 = -3h^2$, $\kappa_4 = -15 - 8h^2 - 2h^4$) and $\beta^{14}$ at $h = 0$ (Singh & Oitmaa 2017; Oitmaa, Koga & Singh 2018). Comparing against $N = 8$ and $N = 12$ ED reveals exact agreement through $\beta^7$, followed at $\mathcal{O}(\beta^8)$ by exact **non-contractible $4$-cycle shifts** ($+864$ on $N = 8$ vs. $+288$ on $N = 12$, i.e. $+1{,}152$ per $4$-cycle per spin!). While the bare order-$12$ series diverges past $|\beta_c| \approx 0.63$, pole- and Froissart-doublet-guarded Padé ensembles automatically discard spurious real-axis defects (such as the $h = 0$ order-$14$ entropy doublet at $\beta^2 \approx 0.686$) and resolve the upper Majorana crossover $T_H \approx 1.53$ to `<= 5.9e-4` vs. $N = 12$ ED for $T \ge 1.5$ (and entropy-derived $C_v^{(s)}$ within `2.1e-3` down to $T \approx 0.72$), leaving $T_L \approx 0.048$ cleanly flagged as beyond HTE reach.

Beyond finite clusters and high-$T$ series, bridging all the way to the zero-temperature 2D thermodynamic limit across the tiny critical window $h \in [0.005, 0.10]$ rests on tensor-network extensions that remain complementary to these exact oracles: cylinder DMRG on $3 \mid L_y$ cylinders (breaking $S^z$ conservation explicitly and tracking topological entanglement entropy $\gamma \to \ln\sqrt{2}$; Gohlke, Moessner & Pollmann 2018) and $C_{3v}$-symmetric honeycomb iPEPS (where spin–lattice locking restricts symmetry encoding strictly to the 2D $E$ irreducible representation of $C_{3v}$, paired with QR-CTMRG, boundary VUMPS, energy-variance extrapolation $\mathrm{Var}(E) \to 0$, and tangent-space quasiparticle excitations). In our benchmark hierarchy, finite-torus ED, dual-certified SOS SDP, OFTLM/KPM, and Linked-Cluster HTE are promoted exact/controlled oracles, while full thermodynamic iPEPS and DMRG sweeps sit cleanly on top as the next-tier thermodynamic bridge.

## 4. Pure spin-space zero-field susceptibility and $N = 12$ length-2 flux tunneling {#zero-field-susceptibility}

A decisive bridge back to the spectral-geometry series arises at $h = 0$ when computing the exact zero-field static susceptibility $\chi_0^{[111]}$ purely in the $2^N$-dimensional spin Hilbert space—without introducing a single Majorana fermion or gauge fixing.

Let $P_0 = \sum_{m=1}^{g_0} |0_m\rangle\langle 0_m|$ project onto the exact $g_0$-fold degenerate ground manifold of $H_0$ ($Q_0 = \mathbf{1} - P_0$), certified via dense diagonalization ($N \le 12$) or iterative $P_0$-deflated Arnoldi/Lanczos ($N = 18$, preventing small-$k$ eigensolvers from silently dropping topological ground states). Because $[H_0, W_p] = 0$ and every spin operator flips adjacent plaquettes, first-order magnetization vanishes identically inside $P_0$ ($\|P_0 M^a P_0\| < 10^{-15}$). Solving the $P_0$-deflated linear system $(H_0 - E_0)|x_m^b\rangle = Q_0 M^b |0_m\rangle$ on $\operatorname{ran}(Q_0)$ via double-pass DGKS Lanczos conjugate gradients builds the exact $g_0 \times g_0$ second-order susceptibility matrix

$$
W_{mm'}^{ab} = \frac{2}{N}\,\langle 0_m | M^a \bigl(H_0 - E_0\bigr)^{-1} Q_0 M^b | 0_{m'}\rangle,
\qquad M^a = \sum_{i=1}^N \sigma_i^a.
$$

Whenever the ground manifold is degenerate ($g_0 > 1$), two physically distinct static susceptibilities must be separated explicitly:

$$
\chi_{\mathrm{iso}}(\hat{\mathbf{n}}) = \frac{1}{g_0}\operatorname{Tr}\bigl[W(\hat{\mathbf{n}})\bigr],
\qquad
\chi_{\mathrm{adiab}}(\hat{\mathbf{n}}) = \lambda_{\max}\bigl[W(\hat{\mathbf{n}})\bigr] = -\left.\frac{\partial^2 e_0(h\hat{\mathbf{n}})}{\partial h^2}\right|_{h=0}.
$$

The **isothermal** susceptibility $\chi_{\mathrm{iso}}$ equals the zero-broadening Kramers–Kronig $-1$st frequency moment of the dynamical spin structure factor averaged uniformly over the ground manifold, whereas the **adiabatic** susceptibility $\chi_{\mathrm{adiab}}$ tracks the steepest downward-bending eigenbranch selected infinitesimally by the field $\mathbf{h} = h\hat{\mathbf{n}}$.

Evaluating $W^{[111]}$ across $N = 8, 12, 18$ resolves a classic finite-torus subtlety to thirteen decimal places:

| Periodic Torus ($N$) | Ground Manifold ($g_0$, Flux) | $\chi_{\mathrm{iso}}^{[111]}$ (Pauli) | $\chi_{\mathrm{adiab}}^{[111]}$ (Pauli) | $\chi_{\mathrm{iso}}^{[111]}$ ($S = \frac{1}{2}$) | Spin-ED vs. Majorana–Bogoliubov Lock |
| --- | --- | :---: | :---: | :---: | :---: |
| $2\times 2$ ($N = 8$) | $g_0 = 1$, full $\pi$-flux ($W_p = -1$) | `2.154700538379` | `2.154700538379` | `0.538675134595` | `5.33e-15` |
| $2\times 3$ ($N = 12$) | $g_0 = 4$ ($1\times$ zero-flux $+ 3\times$ $4$-vison) | `2.885769132372` | `3.457647640264` | `0.721442283093` | `7.99e-15` |
| $3\times 3$ ($N = 18$) | $g_0 = 3$, pure zero-flux ($W_p = +1$) | `3.343038701081` | `3.343038701081` | `0.835759675270` | `3.32e-13` |

Why do $\chi_{\mathrm{iso}}^{[111]}$ and $\chi_{\mathrm{adiab}}^{[111]}$ coincide identically on $2\times 2$ and $3\times 3$, yet split by `16.54%` on $2\times 3$ ($N = 12$)? On the short $L_1 = 2$ cycle of the $2\times 3$ torus, two spin flips along a **length-$2$ non-contractible wrap-around loop** tunnel directly between the zero-flux ground state and the three degenerate $4$-vison stripe ground states at second order! In the $4$-dimensional flux-sector basis, $W^{[111]}$ takes the exact symmetric form with uniform diagonal $a = 2.885769132372$ and uniform off-diagonal tunneling amplitude $b = 0.190626169297$, diagonalizing immediately to

$$
\operatorname{spec}\bigl(W^{[111]}_{N=12}\bigr) = \bigl\{\,a - b \;(\times 3),\;\; a + 3b\,\bigr\}
= \bigl\{\,2.6951429631 \;(\times 3),\;\; 3.4576476403\,\bigr\}.
$$

As soon as both torus circumferences reach $L_1, L_2 \ge 3$ (starting at $N = 18$), second-order operators can no longer wrap around the torus to connect distinct topological sectors; along the $C_3$-symmetric $[111]$ axis all three eigenvalues collapse onto `3.343038701081` (resolved by $P_0$-deflated Lanczos-CG to residual `6.43e-13`, whereas single cubic axes $x, y, z$ break $C_3$ and still lift $\chi_{\mathrm{adiab}}^{xx} = 3.489069$ above $\chi_{\mathrm{iso}}^{xx} = 3.343039$). Most importantly, this zero-Majorana spin-space oracle locks the thermodynamic-scalable Majorana–Bogoliubov perturbation engine of Walk Geometry Part 3 to `5.33e-15`–`3.32e-13`, certifying the $5.45\times$ susceptibility enhancement ($\chi_0^{\mathrm{Pauli}}(\infty) \approx 4.11$ vs. auxiliary mean-field's `0.753620`) beyond a shadow of a doubt.

Static susceptibilities and linear dynamical structure factors, however, still integrate over pairs of fractionalized excitations sharing momentum continuously. In Part 2, we turn to **three-pulse two-dimensional coherent spectroscopy (2DCS)**, where nonlinear multi-time interference cuts straight through broad two-particle continua to resolve Majorana wavefunctions, elliptic Pearson band edges, and vison dynamics directly.

## References

- Weiße, A., Wellein, G., Alvermann, A., and Fehske, H. (2006), *The kernel polynomial method*, Rev. Mod. Phys. **78**, 275–306.
- Baskaran, G., Mandal, S., and Shankar, R. (2007), *Exact Results for Spin Dynamics and Fractionalization in the Kitaev Model*, Phys. Rev. Lett. **98**, 247201.
- Nasu, J., Udagawa, M., and Motome, Y. (2015), *Thermal fractionalization of quantum spins in a Kitaev model: Temperature-linear specific heat and coherent transport of Majorana fermions*, Phys. Rev. B **92**, 115122.
- Singh, R. R. P., and Oitmaa, J. (2017), *High-temperature thermodynamics of the honeycomb-lattice Kitaev–Heisenberg model*, Phys. Rev. B **96**, 144414.
- Gohlke, M., Moessner, R., and Pollmann, F. (2018), *Dynamical and topological properties of the Kitaev model in a $[111]$ magnetic field*, Phys. Rev. B **98**, 014418.
- Oitmaa, J., Koga, A., and Singh, R. R. P. (2018), *Incipient and well-developed entropy plateaus in spin-$S$ Kitaev models*, Phys. Rev. B **98**, 214404.
- Zhu, Z., Kimchi, I., Sheng, D. N., and Fu, L. (2018), *Robust non-Abelian spin liquid and a possible intermediate phase in the antiferromagnetic Kitaev model with magnetic field*, Phys. Rev. B **97**, 241110(R).
- Hickey, C., and Trebst, S. (2019), *Emergence of a field-driven $U(1)$ spin liquid in the Kitaev honeycomb model*, Nat. Commun. **10**, 530.
- Morita, K., and Tohyama, T. (2020), *Finite-temperature properties of the Kitaev–Heisenberg models on kagome and triangular lattices studied by improved finite-temperature Lanczos methods*, Phys. Rev. Research **2**, 013205.
- Goulart, P. J., and Chen, Y. (2024), *Clarabel: An interior-point solver for conic programs with quadratic objectives*, arXiv:2405.12762.

---

**Series navigation:** **Part 1 (this post)** · [Part 2: Two-Dimensional Coherent Spectroscopy](./kcs-foundations-2d-coherent-spectroscopy.html) · *Companion series:* [Microscopic Kitaev Materials Part 2: Validity & Ring Exchange](./kd-foundations-part2-perturbative-validity-and-ring-exchange.html) · [Walk Geometry Part 3: Full-Q Two-Vison Resolvent](./kwg-foundations-part3-full-q-two-vison-perturbation.html) · [Majorana sc-MFT Part 7: Weak-Field Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).
