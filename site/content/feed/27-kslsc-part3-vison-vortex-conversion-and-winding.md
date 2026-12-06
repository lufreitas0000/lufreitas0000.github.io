---
id: "kslsc-part3-vison-vortex-conversion-and-winding"
title: "Kitaev–Superconductor Bilayers (Part 3): Vison–Vortex Conversion, Discrete Topological Winding, and Flux Probes"
subtitle: "Monodromy cancellation, projective C₃ selection rules, equilibrium trapping versus spontaneous nucleation, gauge-invariant discrete topological winding, flux probes, and the physical Lehmann spectroscopy gate"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 107
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Kitaev–Superconductor Bilayers (Parts 1–4)"
prerequisites: "Parts 1–2: eight-Majorana SO(4)_K × SO(4)_SC kinematics, the strict pairing triad (Omega, F_i, Delta_i), Type A/B/Mixed pairing models, and the physical D_j = +1 Gutzwiller projection gate."
conventions: "AA-stacked honeycomb bilayer in Pauli exchange units K_0 = |K_Pauli| = |K|/4 = 1 (canonical spin-1/2 K = -4), hopping t = 1, zero external Zeeman field (h = 0), zero Rashba coupling, and chiral three-spin coupling kappa_Pauli = 0.15 (single-particle KSL gap Delta_sp = 6 sqrt(3) |kappa_Pauli|). Electromagnetic Peierls hopping H_hop = -t sum_{<ij>,sigma} (e^{+i A_{ij}} f_{i,sigma}^dag f_{j,sigma} + H.c.) with A_{ji} = -A_{ij}; local anomalous correlator F_i = <f_{i,dn} f_{i,up}> transforming as F_j -> e^{+2 i chi_j} F_j under f_{j,sigma} -> e^{+i chi_j} f_{j,sigma}; Yang pair 2-RDM C_{ij} = <f_{i,up}^dag f_{i,dn}^dag f_{j,dn} f_{j,up}>."
tags:
  - "kitaev-model"
  - "vison-vortex-conversion"
  - "topological-winding"
  - "flux-probes"
  - "majorana-zero-modes"
  - "quantum-spin-liquids"
keywords:
  - "vison-vortex conversion"
  - "SO(4) monodromy cancellation"
  - "discrete topological winding number"
  - "Peierls flux lift"
  - "Yang ODLRO pair winding"
  - "Bargmann loop invariant"
  - "six-site superconducting plaquette"
  - "physical Lehmann spectroscopy"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-vison-vortex-winding-and-probes.svg"
    alt: "Two-panel warm-parchment diagram showing (a) a real-space honeycomb bilayer around a central Kitaev vison plaquette W_{p_0} = -1 shaded light pink whose gauge branch cut cancels an m_v = +1 superconducting vortex phase winding along an oriented contour C, accompanied by the zero-field and general Peierls-phase discrete winding formulas m_top(C), the Jacobi-Anger m_top versus m_harm counterexample, and the L=20 to 33 binding-versus-creation verdict, and (b) the four-tier flux-probe hierarchy from flux-blind equal-time loops through exact Regime I symmetry obstructions and state-only Yang 2-RDM winding to Regime II Schur MZM poles, above a core LDOS plot contrasting gapped (0,0), twin CdGM (0,1), and zero-bias (1,1) peaks alongside the open D_j = +1 physical projection gate"
    caption: "Real-space vison–vortex conversion and flux diagnostics: (a) a central $\\mathbb{Z}_2$ vison ($W_{p_0} = -1$) paired with an $m_{\\mathrm{top}} = +1$ superconducting vortex cancels the shared branch cut via $(-1)^{n_v + m_v} = +1$; the discrete gauge-invariant winding $m_{\\mathrm{top}}(C)$ with seam-consistent Peierls flux lift $\\Phi_C$ remains strictly distinct from the dominant angular harmonic $m_{\\mathrm{harm}}$, while $L = 20\\text{–}33$ $8N$ scans separate strong vison trapping ($E_{\\mathrm{bind}} < 0$) from positive equilibrium creation cost ($\\Delta E_{\\mathrm{create}}|_{\\mathrm{vortex}} > 0$); (b) four-tier flux-probe hierarchy and sub-gap core tunneling spectrum contrasting auxiliary mean-field zero-bias weight $w_e$ against the open physical $D_j = +1$ Lehmann spectroscopy gate."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 3 of the Kitaev–superconductor bilayer series: developing SO(4) vison–vortex monodromy cancellation, projective C3 and chiral selection rules, and binding-versus-nucleation energetics; adopting the discrete gauge-invariant topological winding number m_top(C) with seam-consistent Peierls flux lifts; synthesizing 1D Aharonov–Bohm ring, 2D honeycomb, and 6-site vison-plaquette flux probes alongside state-only Yang ODLRO winding; and framing physical D_j = +1 electronic visibility as an open thermodynamic spectroscopy gate."
---

Place an electrically neutral $\mathbb{Z}_2$ vison ($W_{p_0} = -1$) inside the insulating Kitaev spin liquid directly beneath a conventional $s$-wave superconductor. Because a vison threads a half-flux ($\pi$) branch cut through the emergent Majorana fermions, it behaves like a hidden magnetic half-flux pin buried under the superconducting sheet. In a hybridized core, pairing that $\mathbb{Z}_2$ vison with an $hc/2e$ superconducting vortex ($m_v = \pm 1$) cancels the branch-cut discontinuity identically and binds a hybridized electron–Majorana mode—offering a conceptual bridge from electrically invisible fractionalized excitations to local tunneling spectroscopy (Pereira and Egger 2020; Aasen et al. 2020; Kishony and Berg 2021; Lin 2024).

Turning that compelling physical picture into rigorous theory demands three disciplines that reinforce one another: separating exact kinematic selection rules from equilibrium nucleation energetics, measuring lattice vorticity through a strictly gauge-invariant discrete topological winding number rather than fragile angular Fourier fits, and holding every auxiliary zero-bias tunneling peak accountable to the exact physical $D_j = +1$ projection gate established in Part 2.

## 1. Exact $\mathrm{SO}(4)$ monodromy cancellation, selection rules, and binding versus nucleation {#monodromy-and-selection}

Why do a Kitaev vison ($n_v = 1$) and an $s$-wave superconducting vortex ($m_v = \pm 1$) cancel each other's topological frustration? The mechanism is exact at the operator level on any two-dimensional cluster centered on plaquette $p_0$. Under a local electronic $\mathrm{U}(1)$ phase rotation $f_{j\sigma} \mapsto e^{+\mathrm{i}\phi_j} f_{j\sigma}$, the four-Majorana superconducting spinor transforms by an exact real orthogonal matrix $R_{\mathrm{U}(1)}(\phi_j) \in \mathrm{SO}(4)$. Choosing the half-angle gauge $\phi_j = \frac{1}{2}m_v\theta_j$ flattens a vortex pairing profile $\Delta_j = |\Delta_j|e^{+\mathrm{i}m_v\theta_j}$ back to real $|\Delta_j|$ while introducing a sign discontinuity $R_{\mathrm{U}(1)}(+\frac{1}{2}m_v\pi) = (-1)^{m_v}R_{\mathrm{U}(1)}(-\frac{1}{2}m_v\pi)$ along the polar branch cut. Aligning that ray with the Kitaev vison gauge string ($u_{ij} = (-1)^{n_v}$ across the ray) fixes the exact double-cover loop holonomy:

$$
\mathcal{H}_{\mathcal{C}}(n_v, m_v) = (-1)^{n_v + m_v}\,\mathbf{1}_4.
$$

Isolated defects $(1,0)$ or $(0,1)$ radiate an uncancelled $\mathbb{Z}_2$ branch cut into a condensed bilayer, whereas the co-centered $(1,1)$ composite cancels the cut identically. Parity matching alone, however, treats $(1,1)$, $(1,-1)$, $(0,2)$, and $(2,0)$ identically; microscopic selection rules and energetics decide which composite actually hybridizes at zero Zeeman field ($h = 0$, zero Rashba coupling) and finite chiral coupling $\kappa_{\mathrm{Pauli}} = 0.15$:

- **Projective $C_3$ selection rule and Caroli–de Gennes–Matricon (CdGM) crossing:** On a hexagon-centered $C_6$-symmetric disk, the localized Kitaev vison Majorana zero mode ($\langle r\rangle_K = 0.808\,a$, $98.8\%$ weight inside $r < 3a$) obeys $(C_{3,\mathrm{proj}}^{\mathrm{KSL}})^3 = (-1)^{n_v}\mathbf{1}$ with unique real eigenvalue $\lambda_{C_3}^{\mathrm{KSL}} = -1$. Co-centered core overlap $M_\nu(\mathbf{0}) = \langle\phi_{\mathrm{SC},\nu}|V_{\mathrm{hyb}}[\mathbf{Z}]|\chi_K\rangle$ therefore vanishes to machine precision ($\le 2.15\times 10^{-15}$) unless the CdGM vortex bound state (Caroli, de Gennes, and Matricon 1964) also carries $\lambda_{C_3}^{\mathrm{SC}} = -1$ ($|M_{\mathrm{allow}}(\infty)| = 0.11720 \pm 0.00003$). Tuning the chemical potential across $\mu_c \approx -1.28\,t$ causes a $C_3$ level crossing among CdGM states that switches the lowest-energy overlap identically to zero!
- **Chiral triad rule $\kappa\mu m_v < 0$:** Combining modified time-reversal reciprocity $E(-\kappa, -m_v, \mu) = E(\kappa, m_v, \mu)$ with bipartite particle–hole symmetry $E(\kappa, m_v, \mu) = E(\kappa, -m_v, -\mu)$ selects the relative vortex chirality $\kappa\mu m_v < 0$, producing a $34.6\times$ binding enhancement between aligned ($N_\Phi = +2$) and anti-aligned ($N_\Phi = -2$) self-consistent Abrikosov vortices at $J_K = 2.80\,K_0$.
- **Vison traps, not equilibrium spontaneous vison factories (unprojected $8N$ FSS across $L = 20\text{–}33$):** Comparing matched four-sector energies $\{E_{00}, E_{10}, E_{01}, E_{11}\}$ separates defect attraction from spontaneous vison nucleation cleanly:
  $$
  \begin{aligned}
  E_{\mathrm{bind}} &\equiv E_{11} - E_{10} - E_{01} + E_{00}, \\
  \Delta E_{\mathrm{create}}\big|_{\mathrm{vortex}} &\equiv E_{11} - E_{01} = \Delta E_{\mathrm{vison}}^{\mathrm{bare}} + E_{\mathrm{bind}}.
  \end{aligned}
  $$
  Across all $39/39$ converged stratified periodic tori ($L = 20\text{–}33$, both Type A and topologically protected Landau-gauge Abrikosov $N_\Phi = +2$ Type B, which prevents zero-field vortex–antivortex pair annihilation), vortices **strongly bind pre-existing visons** ($E_{\mathrm{bind}}(\infty) = -0.0846\text{ to }-0.0334\,K_0$, $\Delta\mathrm{BIC}_{\mathrm{zero}} = +62\text{ to }+89$) into exponentially localized five-decade core droplets ($\xi_\zeta = 0.338\text{–}0.376\,a \ll d/2$, intact distant flux $\langle W_p^{\mathrm{far}}\rangle \ge +0.99999946$, auxiliary single-particle electronic MZM weight $w_e = w_{\mathrm{SC}}/2 = 0.297\text{–}0.487$, robust across $N = 50$ disorder realizations). Yet across *every* converged deconfined-bulk point, $\Delta E_{\mathrm{create}}|_{\mathrm{vortex}} = +0.339\text{ to }+0.632\,K_0 > 0$ remains strictly positive: within this subcritical regime, vortices **trap pre-existing visons** rather than nucleating them spontaneously in equilibrium.

## 2. Discrete gauge-invariant topological winding $m_{\mathrm{top}}(C)$ and Peierls flux lifts {#topological-winding}

To classify vortices reliably on arbitrary lattices, distorted cores, and periodic tori with magnetic flux, we adopt the **discrete gauge-invariant topological winding number $m_{\mathrm{top}}(C)$** on oriented closed lattice contours $C$ as the primary vortex diagnostic (following Rayat and Chern 2026), strictly separated from the dominant angular Fourier harmonic $m_{\mathrm{harm}} = \arg\max_l |a_l|$.

Why is $m_{\mathrm{harm}}$ fundamentally unreliable as a topological invariant? Consider the smooth, nodeless distorted vortex $F(\theta) = \exp[\mathrm{i}(\theta + 2\sin\theta)]$. Its exact topological winding is $m_{\mathrm{top}} = +1$, yet by the Jacobi–Anger expansion $e^{\mathrm{i}(\theta + 2\sin\theta)} = \sum_{n\in\mathbb{Z}} J_n(2)\,e^{\mathrm{i}(n+1)\theta}$ its $l = 1$ harmonic amplitude is $|a_1| = |J_0(2)| \approx 0.2239$, completely overshadowed by $|a_0| = |a_2| = |J_{\pm 1}(2)| \approx 0.5767$, so $m_{\mathrm{harm}} \neq 1$.

By contrast, recall the exact local $\mathrm{U}(1)_{\mathrm{EM}}$ gauge transformation for Peierls hopping $H_{\mathrm{hop}} = -t\sum_{\langle ij\rangle,\sigma}(e^{+\mathrm{i}A_{ij}} f_{i\sigma}^\dagger f_{j\sigma} + \mathrm{H.c.})$ ($A_{ji} = -A_{ij}$): sending $f_{j\sigma} \mapsto e^{+\mathrm{i}\chi_j} f_{j\sigma}$ transforms the anomalous correlator as $F_j \mapsto e^{+2\mathrm{i}\chi_j} F_j$ and the link phase as $A_{ij} \mapsto A_{ij} + \chi_i - \chi_j$. Every oriented covariant link product $U_{ij} = F_i^* F_j e^{+2\mathrm{i}A_{ij}}$ is therefore **identically gauge invariant**. Writing $F_i = |F_i|e^{\mathrm{i}\phi_i}$ and taking the principal link increment $\delta\theta_{ij} = \operatorname{Arg}(U_{ij}) \in (-\pi, \pi]$, the single-valued site phases telescope around any closed contour $C$ ($\sum_C (\phi_j - \phi_i) = 0$). In zero magnetic field ($A_{ij} = 0$) and in general Peierls fields, subtracting twice the enclosed physical flux $\Phi_C$ yields an exact quantized integer:

$$
\begin{aligned}
m_{\mathrm{top}}(C)\big|_{A = 0} &= \frac{1}{2\pi} \sum_{(i \to j) \in C} \operatorname{Arg}\!\bigl(F_i^* F_j\bigr) \in \mathbb{Z}, \\
m_{\mathrm{top}}(C) &= \frac{1}{2\pi}\!\left[\sum_{(i \to j) \in C} \operatorname{Arg}\!\bigl(F_i^* F_j e^{2\mathrm{i}A_{ij}}\bigr) - 2\Phi_C\right] \in \mathbb{Z}.
\end{aligned}
$$

Four lattice subtleties must be enforced explicitly in any production implementation:

1. **Seam-consistent physical flux lift:** On a periodic Landau-gauge torus, raw $\sum_{\partial p} A_{ij}$ jumps by $2\pi N_{\mathrm{el}}$ on the corner seam plaquette, shifting $m_{\mathrm{top}}$ falsely by $-2$. Using the gauge- and seam-invariant elementary plaquette lift $\Phi_p^{\mathrm{phys}} = \operatorname{Arg}(\exp(\mathrm{i}\sum_{(i\to j)\in\partial p} A_{ij})) \in (-\pi, \pi]$ and the additive lift $\Phi_{\partial S}^{\mathrm{phys}} = \sum_{p\in S} \Phi_p^{\mathrm{phys}}$ for any simply-connected region $S$ guarantees exact integer quantization on every plaquette and exact Stokes additivity $m_{\mathrm{top}}(\partial S) = \sum_{p\in S} m_{\mathrm{top}}(p)$ even when $|\Phi_{\partial S}^{\mathrm{phys}}| > \pi$. Noncontractible torus cycles bound no 2-cell and must be diagnosed separately from contractible contours.
2. **Flux sum rule versus localized vortices:** Summing over all $L^2$ torus plaquettes cancels every interior link in opposite pairs, forcing $\sum_p m_{\mathrm{top}}(p) = -\frac{1}{\pi}\sum_p \Phi_p^{\mathrm{phys}} = n_{\mathrm{sc}}$ even for a spatially uniform constant field $F_i \equiv 1$ with zero vortex cores! Total torus winding is a topological flux constraint, never standalone proof of localized vortices.
3. **Aliasing and invalid contours:** Exact integer quantization does not certify continuum phase resolution: on a six-site hexagon, a continuum $m = +4$ phase steps by $4\pi/3 \equiv -2\pi/3 \pmod{2\pi}$ per bond and aliases to exact integer $m_{\mathrm{top}} = -2$ with zero quantization residual! Contours with $|\delta\theta_{ij}| > \pi/2$ require an explicit aliasing warning, and contours hitting vanishing $|F_i|$ or the $\pm\pi$ branch cut must return an invalid flag rather than silent `0`.
4. **Constrained free-energy landscape (AVP):** Adapting Rayat and Chern's (2026) static adiabatic variational principle constructs a globally convex dual Legendre functional $\mathcal{F}[q]$ enforcing $F_i = q_i$ with exact envelope derivative $\partial\mathcal{F}/\partial q_i^* = \lambda_i$, cleanly separating *imposed* (Type A/Mixed), *flux-stabilized*, *constraint-supported* ($\lambda_i \neq 0$, annihilating upon release), and *spontaneously metastable* ($\lambda_i = 0$, positive Hessian orthogonal to the $\mathrm{U}(1)$ Goldstone mode) vortex regimes.

## 3. Single-plaquette vison obstructions, honeycomb and ring flux probes, and Yang ODLRO {#plaquette-and-flux-probes}

Can a microscopic equilibrium observable inspect a quantum state $|\Psi\rangle$ around a closed loop $C$ and detect an enclosed magnetic flux or a buried Kitaev vison without prior knowledge of $A_{ij}$? Synthesizing exact one-dimensional Aharonov–Bohm rings (Byers and Yang 1961; Oshikawa 2000), two-dimensional honeycomb superconductors, and a minimal six-site superconducting hexagon placed atop an isolated Kitaev vison ($W_{p_0} = -1$) yields a sharp, unified hierarchy:

- **Why naive equal-time hopping loops fail (proved exact operator identity):** Grouping adjacent interior operators on any simple closed loop $C = (i_0, \dots, i_{M-1})$ collapses both single-fermion and Cooper-pair products into strictly real, flux-blind occupation projectors:
  $$
  \hat{\mathcal{O}}_C \equiv \prod_{s=0}^{M-1} c_{i_s}^\dagger c_{i_{s+1}} = \hat{n}_{i_0}\prod_{s=1}^{M-1}(1 - \hat{n}_{i_s}).
  $$
  Inside Wick's $M!$ contractions, *one* cyclic contraction $T_1 = \prod_s \langle c_{i_s}^\dagger c_{i_{s+1}}\rangle$ retains the geometric phase—defining the degree-$M$ nonlinear **Bargmann loop invariant** $\mathcal{B}_C^{\mathrm{bare}}[\rho]$ (Bargmann 1964)—while its reversed partner $T_2 = T_1^*$ and density cross-contractions cancel $\operatorname{Im} T_1$ identically.
- **State-only quantized Yang ODLRO winding ($m_{\mathrm{ODLRO}} \in \mathbb{Z}$):** Given any physical many-body state $|\Psi\rangle$ (number-conserving ED/DMRG or particle-non-conserving BdG) with zero knowledge of $A_{ij}$, form the Hermitian positive-semidefinite onsite pair two-body reduced density matrix $C_{ij}[\Psi] = \langle\Psi|f_{i\uparrow}^\dagger f_{i\downarrow}^\dagger f_{j\downarrow} f_{j\uparrow}|\Psi\rangle$ (Yang 1962). Its conjugate leading eigenvector $\varphi_i = v_{0,i}^*$ transforms identically to $F_i$ under local $\mathrm{U}(1)_{\mathrm{EM}}$ gauge changes, so evaluating $m_{\mathrm{top}}(C)$ on $\varphi_i$ along an off-core closed shell ($r > \xi_0$, with isolated $\lambda_0 - \lambda_1 > 0$ and nodeless $|\varphi_i| > 0$) returns an **exact quantized integer** robust against disorder and interactions—whereas summing raw link phases $\operatorname{Arg}(C_{i,i+1})$ drifts off-integer due to normal Hartree–Fock contractions. (True thermodynamic ODLRO additionally requires extensive scaling $\lambda_0 / N \to c > 0$.)
- **Six-site superconducting hexagon over an isolated Kitaev vison ($W_{p_0} = -1$):**
  1. *Exact Regime I ($J_K \ll \Delta_{2v}$, $\kappa = 0$):* A three-line symmetry theorem proves that **no perturbative Peierls $\pi$-flux is ever imprinted at any finite order in $J_K$** ($\Phi_{\mathrm{eff}} = 0 \pmod{2\pi}$): gauge invariance hides the vison branch cut and restores combined spin–orbit rotation $C_6^{\mathrm{so}}$, which together with Kramers time reversal $\mathcal{T}_{\mathrm{phys}}$ locks all six dressed hoppings real and equal. Even so, the superconductor *does* feel the vison at $\mathcal{O}(J_K^2)$ via a vison-modulated Kitaev spin interaction and at $\mathcal{O}(J_K^6)$ via direct six-body ring exchange coupling to the exact plaquette operator $W_{p_0} = \sigma_0^x\sigma_1^y\sigma_2^z\sigma_3^x\sigma_4^y\sigma_5^z$ (labeling plaquette edges sequentially $(0,1)=z$, $(1,2)=x$, $(2,3)=y$ so every site carries its outward bond axis). Exact $2^{12} = 4{,}096$-state Fock ED confirms $\langle\hat{I}_{\mathrm{hex}}\rangle = 0$ to $< 10^{-12}$ and $m_{\mathrm{ODLRO}} = 0$, while the $\mathcal{T}$-even current variance $\langle\hat{I}_{\mathrm{hex}}^2\rangle$ detects $W_{p_0} = -1$ cleanly.
  2. *Exact Regime I ($\kappa \neq 0$):* Turning on $\kappa$ activates the flux-conserving three-spin corner identity $\sigma_0^z \sigma_1^y \sigma_2^x = +\mathrm{i}\hat{u}_{01}^z\hat{u}_{12}^x c_0 c_2$ and the purely imaginary electron Pauli product $\tau^z\tau^y\tau^x/8 = -\frac{\mathrm{i}}{8}\mathbf{1}_2$, generating a small, continuous $\mathcal{O}(J_K^3\kappa)$ Haldane next-nearest-neighbor chiral flux.
  3. *Unprojected Regime II ($\zeta \neq 0$, conditional MF):* Integrating out the infinite Kitaev plane outside $p_0$ via the exact Schur-complement self-energy $\Sigma_{\mathrm{KSL}}(\omega) = W_{\mathrm{hyb}} G_{\mathrm{KSL}}^{(p_0,p_0)}(\omega) W_{\mathrm{hyb}}^\dagger$ transmits a genuine $\pi$-flux already at $\kappa = 0$; at $\kappa \neq 0$, the localized vison MZM ($\xi_{\mathrm{MZM}} = K_0/(6|\kappa_{\mathrm{Pauli}}|)$, Jackiw and Rossi 1981; Read and Green 2000) contributes a singular zero-mode pole $|v_0(\kappa)|^2(\omega + \mathrm{i}0^+)^{-1}\mathbf{P}_{\mathrm{MZM}}$ that drives a sharp sub-gap zero-bias LDOS resonance and an odd equilibrium chiral supercurrent $I_{\mathrm{hex}}(-\kappa) = -I_{\mathrm{hex}}(\kappa)$.

## 4. The open physical projection gate for zero-bias tunneling visibility {#open-projection-gate}

Connecting cleanly back to Part 2—and to the projection leakage framework of Part 5 in the companion Majorana mean-field series—every Regime II zero-bias peak ($w_e = 0.297\text{–}0.487$) and constrained AVP barrier inherits the $50\%$ local parity leakage of unprojected Gaussian states. Because $H_{\mathrm{phys}}$ commutes with total superconducting electron parity $P_F^{\mathrm{SC}}$, the physical electron creation operator $f_{j\sigma}^\dagger$ acts trivially on the Kitaev spin Hilbert space, and Elitzur's rule enforces $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$, a zero-dimensional defect core in a deconfined gapped bulk cannot automatically certify an elastic $\omega = 0$ scanning-tunneling peak from auxiliary BdG weights alone (unlike spin-flip cotunneling steps above threshold; Bauer et al. 2023).

Direct physical-space benchmarks on small clusters sharpen precisely what is already established versus what remains open:

- **Exact $N = 6$ full-flux ED four-defect spectroscopy:** In the intact-flux deconfined regime of the $N = 6$ open hexagon ($J_K = 0.8$ unbiased, $\langle W_p\rangle_{\mathrm{even}} = +0.9016$; $J_K = 1.0$ with weak flux bias $h_W = \pm 0.3$), **exact physical vison–vortex binding survives $D_j = +1$ projection and full flux mixing** ($E_{\mathrm{bind}}^{\mathrm{phys,even}} = -0.1557\,K_0 < 0$), the $(1,1)$ composite attains the smallest physical parity gap ($\Delta E(1,1) = +0.0731 < \Delta E(0,1) = +0.0973 < \Delta E(1,0) = +0.1646 < \Delta E(0,0) = +0.3344\,K_0$), and physical opposite-parity Lehmann weight $Z_{\mathrm{phys}}$ jumps $160\times\text{–}480\times$ above the pinned $(0,0)$ bulk ($0.00014 \to 0.02234$ for $(1,1)$ and $0.06777$ for $(0,1)$).
- **Scalable physical Lehmann spectroscopy engine:** Because single-state odd-parity variational trial wavefunctions break Kramers doublet symmetry and lose $40\%\text{–}100\%$ of the physical Lehmann weight, launching a **symmetry-preserving block projected excitation-Krylov subspace** seeded by $\{f_{j\sigma}^\dagger, f_{j\sigma}\}|\Psi_0^{\mathrm{VAP+J}}\rangle$ clears the physical Lehmann spectroscopy criterion across all $17/17$ benchmarks on $N = 2, 4, 6$ with worst-case error $0.155\%$ on $\Delta E_{\mathrm{phys}}$ and $0.148\%$ on $Z_{\mathrm{phys}}$ (CAR sum rule to $< 3.4\times 10^{-15}$), using only $0.021\%/0.092\%$ ($27/120$ of $131{,}072$ states) on $N = 6$.
- **The open thermodynamic question ($L \ge 20$):** On a six-site hexagon, all six vertices sit inside the vortex core, so *both* $(1,1)$ and the bare vortex $(0,1)$ show strongly suppressed parity gaps and enhanced $Z_{\mathrm{phys}}$. Certifying whether a macroscopic $(1,1)$ vison–vortex composite drives $\Delta E_{\mathrm{phys}} \to 0$ with $Z_{\mathrm{phys}}(\omega = 0) > 10^{-2}$ and intact distant topological order ($\langle W_p^{\mathrm{far}}\rangle > +0.90$) while bare $(0,1)$ stays gapped by $\Delta_{\mathrm{CdGM}}$ on $L \ge 20$ lattices remains the central open physical question of the Kitaev–superconductor bilayer program.

| Result | Epistemic Status | Verification Anchor |
| --- | --- | --- |
| $\mathrm{SO}(4)$ monodromy $(-1)^{n_v + m_v}\mathbf{1}_4$, equal-time loop collapse, discrete $m_{\mathrm{top}}(C)$ & flux-lift quantization, Regime I $\kappa = 0$ zero-flux theorem | Proved exact operator & lattice theorems | Exact algebraic proofs & $4{,}096$-state Fock ED ($< 10^{-12}$) |
| $N = 6$ full-flux physical binding ($-0.1557\,K_0$) & `17/17` Block Excitation-Krylov physical Lehmann spectroscopy ($< 0.16\%$ err) | Exact finite-cluster ED & variational bounds | Full-flux sparse ED ($\dim = 131{,}072$) & CAR sum rule ($< 3.4\times 10^{-15}$) |
| $L = 20\text{–}33$ subcritical vison trapping ($E_{\mathrm{bind}} < 0$, $\Delta E_{\mathrm{create}} > 0$), $\xi_\zeta \approx 0.34\text{–}0.38\,a$, chiral $34.6\times$ contrast, Regime II Schur ZBP | Conditional unprojected $8N$ sc-MFT | $39/39$ stratified FSS anchors ($\Delta\mathrm{BIC} > +62$), $N = 50$ disorder $\mathrm{BC}_a$ CIs |
| Thermodynamic ($L \ge 20$) physical $D_j = +1$ zero-bias electronic Lehmann peak of $(1,1)$ vs. gapped $(0,1)$ | Open physical conjecture | Gated on scalable projected VAP+Jastrow Block Excitation-Krylov |

## References

- Byers, N. and Yang, C. N. (1961), *Theoretical considerations concerning quantized magnetic flux in superconducting cylinders*, Phys. Rev. Lett. **7**, 46–49.
- Yang, C. N. (1962), *Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors*, Rev. Mod. Phys. **34**, 694–704.
- Caroli, C., de Gennes, P. G., and Matricon, J. (1964), *Bound fermion states on a vortex line in a type II superconductor*, Phys. Lett. **9**, 307–309.
- Bargmann, V. (1964), *Note on Wigner's theorem on symmetry operations*, J. Math. Phys. **5**, 862–868.
- Jackiw, R. and Rossi, P. (1981), *Zero modes of the vortex-fermion system*, Nucl. Phys. B **190**, 681–691.
- Oshikawa, M. (2000), *Commensurability, excitation gap, and topology in quantum many-particle systems on a periodic lattice*, Phys. Rev. Lett. **84**, 1535–1538.
- Read, N. and Green, D. (2000), *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297.
- Kitaev, A. (2001), *Unpaired Majorana fermions in quantum wires*, Phys.-Usp. **44**, 131–136.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014.
- Pereira, R. G. and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202.
- Kishony, G. and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.
- Bauer, T., Freitas, L. R. D., Pereira, R. G., and Egger, R. (2023), *Scanning tunneling spectroscopy of Majorana zero modes in a Kitaev spin liquid*, Phys. Rev. B **107**, 054432.
- Lin, S.-Z. (2024), *Kondo enabled transmutation between spinons and superconducting vortices: Origin of magnetic memory in 4Hb-TaS$_2$*, Phys. Rev. Research **6**, 023224 (arXiv:2210.06550).
- Rayat, A. and Chern, G.-W. (2026), *From fermions to vortices: Microscopic simulations of phase ordering in a $d$-wave superconductor*, arXiv:2611.32916.

---

**Series navigation:** [Part 1: Formalism, Pairing & Klein-Four](./kslsc-part1-kondo-bilayer-formalism-and-pairing.html) · [Part 2: Bulk s-Wave Phases, RPA & Projection](./kslsc-part2-bulk-swave-phases-rpa-and-projection.html) · **Part 3 (this post)** · [Part 4: Vison Trapping & Finite-T Thermodynamics](./kslsc-part4-vison-trapping-and-finite-temperature.html) · *Companion series:* [Majorana sc-MFT Part 5: Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html) · [Walk Geometry Part 2: Chiral Defects & Block-Toeplitz Factorization](./kwg-foundations-part2-chiral-defects-and-block-toeplitz.html).
