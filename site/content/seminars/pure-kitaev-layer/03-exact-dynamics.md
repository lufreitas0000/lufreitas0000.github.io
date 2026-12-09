---
id: "pure-kitaev-exact-dynamics"
sequence_total: 4
sequence_index: 3
sequence_title: "Spin-1/2 Kitaev Honeycomb Layer"
sequence_group: "integrable-kitaev-layer"
topic_code: "KSL-103"
track_id: "pure-kitaev-layer"
title: "Exact Quenches & Nonlinear Spectroscopy"
subtitle: "Baskaran–Mandal–Shankar ultra-short-range spin dynamics, real-time two-vison quench animation, branch-free $\\mathcal{O}(N^3)$ Majorana Pfaffians against exact spin diagonalization, elliptic $(K, E)$ 2DCS spectra, and the virtual two-vison gap bridge"
order: 30
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$; pure ferromagnetic Kitaev honeycomb Hamiltonian $H_0 = -\\sum_{\\langle ij\\rangle_a} J_a\\sigma_i^a\\sigma_j^a$ (isotropic $J_a = J = 1$, matching $K_{\\mathrm{Pauli}} = -J = -1$ in Modules 2 and 4; same-Hamiltonian spin-$1/2$ $K_{\\mathrm{spin}} = -4J$). Kitaev's four-Majorana operators $\\sigma_j^\\alpha = \\mathrm{i} b_j^\\alpha c_j$ map directly to the sitewide notation $(\\gamma_j^0, \\gamma_j^x, \\gamma_j^y, \\gamma_j^z) \\equiv (c_j, b_j^x, b_j^y, b_j^z)$. Impulsive Kubo susceptibilities $\\chi^{(n, \\mathcal{O})}$ use total Pauli magnetization drives $M^a = \\sum_i \\sigma_i^a = 2M_S^a$ normalized per unit cell $N_{\\mathrm{cells}} = N_{\\mathrm{sites}}/2$. Dimensionless pair-continuum frequency $r = \\omega_3/(4J) \\in (0, 3)$; unified chiral bridge $\\kappa_{\\mathrm{Pauli}} = \\kappa_{\\mathrm{NNN}}/2 = \\kappa_{\\mathrm{spin}}/8$."
related_modules:
  - "pure-kitaev-kinematics-walks-and-dos"
  - "pure-kitaev-static-numerical-benchmarks"
  - "pure-kitaev-numerical-dynamics"
  - "fixed-point-dynamics-and-basins"
source_links:
  - label: "Bravyi (2005), Quantum Inf. Comput. 5, 216"
    url: "https://arxiv.org/abs/quant-ph/0404180"
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Baskaran, Mandal & Shankar (2007), Phys. Rev. Lett. 98, 247201"
    url: "https://arxiv.org/abs/cond-mat/0611547"
  - label: "Pedrocchi, Chesi & Loss (2011), Phys. Rev. B 84, 165414"
    url: "https://arxiv.org/abs/1105.4573"
  - label: "Knolle et al. (2014), Phys. Rev. Lett. 112, 207203"
    url: "https://arxiv.org/abs/1308.4336"
  - label: "Wan & Armitage (2019), Phys. Rev. Lett. 122, 257401"
    url: "https://arxiv.org/abs/1905.11420"
  - label: "Choi, Lee & Kim (2020), Phys. Rev. Lett. 124, 117205"
    url: "https://arxiv.org/abs/1911.07138"
  - label: "Qiang et al. (2024), Phys. Rev. Lett. 133, 126505"
    url: "https://arxiv.org/abs/2301.11243"
  - label: "Watanabe, Trebst & Hickey (2024), Phys. Rev. B 110, 134443"
    url: "https://arxiv.org/abs/2401.17266"
tags:
  - "pure-kitaev"
  - "exact-dynamics"
  - "quantum-quench"
  - "pfaffians"
  - "2d-coherent-spectroscopy"
  - "x-ray-edge"
keywords:
  - "Baskaran-Mandal-Shankar ultra-short-range theorem"
  - "two-vison local quantum quench"
  - "branch-free Majorana Pfaffian"
  - "D2 pulse-count parity theorem"
  - "Pearson elliptic spectral density"
  - "Wick enhancement law"
  - "rank-1 bond-flip T-matrix quasi-resonance"
  - "Pedrocchi-Chesi-Loss parity"
videos:
  - src: "../../assets/video/pk_two_vison_quench_wavepacket_24fps.mp4"
    poster: "../../assets/video/pk_two_vison_quench_wavepacket_poster.png"
    alt: "Animation of the exact pure-Kitaev local bond-flip quantum quench showing an itinerant Majorana wavepacket spreading ballistically inside the Dirac light cone v_F t = sqrt(3) J t while the two crimson Z_2 vison plaquettes remain strictly pinned on the flipped central z-bond, alongside synchronized exact many-body Pfaffian traces of |L(t)| approaching 0.775, |S^zz_00(t)|, and |S^zz_01(t)|"
    caption: "Exact real-time local quench after an impulsive spin flip $\\sigma_0^z = \\mathrm{i} b_0^z c_0$ at $t = 0$ ($20\\times 20$ honeycomb torus). Left: the two $\\mathbb{Z}_2$ vison plaquettes ($W_p = -1$, crimson) stay strictly immobile on the flipped central $z$-bond while the itinerant Majorana wavepacket $|\\psi_j(t)|^2$ spreads ballistically inside the exact Dirac light cone $v_F t = \\sqrt{3}\\,Jt$. Top right: exact many-body Loschmidt overlap $|L(t)|$ (saturating near $|\\langle\\varnothing_1|\\Psi_0\\rangle|^2 \\approx 0.775$—no orthogonality catastrophe) and dynamical correlators $|S^{zz}_{00}(t)|$, $|S^{zz}_{01}(t)|$ computed via branch-free Majorana Pfaffians. Bottom right: RMS wavepacket radius $R_{\\mathrm{rms}}(t)$ measured from the flipped-bond midpoint versus $v_F t$ and the frozen vison separation $R_v(t) \\equiv 1a$; $R_{\\mathrm{rms}}(0) \\approx 0.28\\,a &gt; 0$ reflects the half-bond offset $|\\boldsymbol{\\delta}_z|/2 = a/(2\\sqrt{3}) \\approx 0.289\\,a$ of the initial site $c_0$ from the bond center."
    width: 1280
    height: 720
figures:
  - src: "../../assets/img/seminars/cover-ksl-dynamics-and-quenches.svg"
    alt: "Minimalist warm-vellum triptych showing a flipped crimson honeycomb bond creating two adjacent vison plaquettes with concentric ripples, a sky-blue light-cone quench fan, and a gapped two-vison dynamical continuum."
    caption: "Exact two-vison quench dynamics: at left, flipping a single vertical bond (dashed crimson link) creates a pair of adjacent $\\mathbb{Z}_2$ vison plaquettes (sky and ochre shaded hexagons) emitting dashed concentric Majorana ripples across the honeycomb; at center, a crimson spin-flip impulse (bottom dot and dashed vertical arrow) launches curved sky-blue wavefronts inside a causal light-cone wedge; at right, the dashed crimson threshold line marks the two-vison energy gap $\\Delta_2$ preceding the sky-shaded Majorana continuum."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/pk-m3-pfaffian-vs-ed-and-elliptic-2dcs.png"
    alt: "Three-panel exact dynamics and 2DCS atlas showing (a) time-domain three-point kernel C_zyx comparing the O(N^3) branch-free Majorana Pfaffian directly against 4,096-state exact spin diagonalization with crimson disks for Re C_zyx and orange diamonds for Im C_zyx (max error 3.05e-12 across the six plotted delays; 9.55e-13 at tau_2 = 1.19), (b) exact pure-K,E Pearson elliptic spectral densities A_chir(r) and A_Rxy(r) over r = omega_3 / (4J) exhibiting finite 2:1 van Hove cusps 12/pi^2 and 6/pi^2, and (c) Protocol III tau_3-independent vison-number plateau locked to 4,096-state spin ED alongside the simultaneous [111] null theorem"
    caption: "Exact multi-pulse coherent spectroscopy at $h = 0$: (a) untruncated $\\mathcal{O}(N^3)$ Majorana Pfaffian vs. $2^{12} = 4{,}096$-state spin ED on an anisotropic $2\\times 3$ torus with antiperiodic $(-1,-1)$ Majorana BCs—crimson disks mark exact spin-ED $\\operatorname{Re} C_{zyx}$ along the solid navy Pfaffian curve, and orange diamonds mark exact spin-ED $\\operatorname{Im} C_{zyx}$ along the dashed teal Pfaffian curve (max residual $3.05\\times 10^{-12}$ across all six plotted delays; $9.55\\times 10^{-13}$ at $\\tau_2 = 1.19$); (b) closed-form pure-$K(m), E(m)$ Pearson elliptic continua $\\mathcal{A}_{\\mathrm{chir}}(r)$ and $\\mathcal{A}_{\\mathcal{R}_{xy}}(r)$ whose $(1-r)$ factors annihilate the van Hove log pole into finite $2:1$ cusps $12/\\pi^2$ and $6/\\pi^2$; (c) exact $\\tau_3$-flat vison-number plateau and simultaneous $[111]$ null theorem."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/pk-m3-two-vison-resolvent-gap-bridge.png"
    alt: "Two-panel plot of virtual two-vison scattering dynamics showing (a) the exact rank-1 bond-flip scattering factor |D_flip(i omega)| = |det(I - V_2 g_0(i omega))|^{1/2} approaching the static C_3 limit +1/3 > 0 as omega -> 0 (forbidding an Anderson orthogonality catastrophe) while its inverse amplification grows monotonically toward 3.0 across the low-energy crossover knee omega_* ~ 0.18 J, and (b) a logarithmic comparison bar chart of third-order weak-field cubic Dirac gap predictions from KKT sc-MFT (10.64) through nearest-NNN (74.37), free matter (207.73), static triad (346.19), triad plus Y-star (527.89), up to the full-Q two-vison L = 16 bracket (1477-3430, central bridge estimate 1921)"
    caption: "Virtual two-vison scattering and the weak-field cubic gap bridge: (a) exact $C_3$ symmetry pins the bond-flip scattering factor $|D_{\\mathrm{flip}}(\\mathrm{i}\\omega)| = |\\det(\\mathbf{1} - V_2 g_0(\\mathrm{i}\\omega))|^{1/2} \\to +1/3 &gt; 0$ as $\\omega \\to 0$, preventing an orthogonality catastrophe while driving a low-energy T-matrix quasi-resonance crossover around $\\omega_* \\approx 0.18\\,J$; (b) quantitative ladder of third-order cubic Dirac gap coefficients $\\Delta_K / h^3$, showing how virtual two-vison scattering drives the $L = 16$ physical gap bracket $[1477.1, 3430.3]\\,h^3$ (with the bar endpoint marking the central bridge estimate $1921\\,h^3$ between fixed-$\\Delta_{\\mathrm{eff}}$ and on-shell denominators) $140\\times\\text{–}320\\times$ above auxiliary KKT sc-MFT."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Why a single spin flip in the zero-field Kitaev spin liquid fractures instantly into an immobile vison pair and a ballistic Majorana wavepacket: proving ultra-short-range spin selection rules, visualizing the local quench in real time, evaluating untruncated multi-quench Majorana Pfaffians, deriving exact elliptic 2D coherent spectroscopy lineshapes, and linking bond-flip resonances to the weak-field cubic Dirac gap."
glossary_terms:
  - "kitaev-honeycomb-model"
  - "majorana-clifford"
  - "z2-vison"
  - "gaussian-wick"
  - "gutzwiller-projection"
  - "low-energy-projection"
  - "kkt-kinks"
  - "schrieffer-wolff"
  - "2d-coherent-spectroscopy"
  - "dynamical-structure-factor-sum-rules"
  - "feshbach-schur-resolvent"
---

Because every spin flip in the zero-field Kitaev honeycomb model splits into a **static pair of $\mathbb{Z}_2$ visons** and an **itinerant Majorana matter fermion**, the exact dynamics of the pure Kitaev layer reduce to a sequence of **sudden local quantum quenches** on an otherwise quadratic fermion system. Unlike a generic interacting magnet where time evolution explores an intractable exponential Hilbert space, every single- and multi-pulse correlation function at $h = 0$ can be evaluated **exactly in polynomial $\mathcal{O}(N^3)$ time**—exposing real-time fractionalization, X-ray-edge scattering resonances, and nonlinear spinon echoes with zero truncation error.

## 1. Ultra-short-range spin dynamics and the local two-vison quench {#bms-quench}

Consider the pure ferromagnetic Kitaev Hamiltonian in Pauli normalization ($H_0 = -\sum_{\langle ij\rangle_\alpha} J_\alpha \sigma_i^\alpha\sigma_j^\alpha$, isotropic $J_\alpha = J = 1$, matching $K_{\mathrm{Pauli}} = -J = -1$ in Modules 2 and 4). Writing $\sigma_j^\alpha = \mathrm{i} b_j^\alpha c_j$—equivalent to the sitewide four-Majorana convention $(\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z) \equiv (c_j, b_j^x, b_j^y, b_j^z)$—applying $\sigma_j^\alpha$ to the zero-flux ground state $|0\rangle$ flips the single link operator $\hat{u}_{jk}^\alpha = \mathrm{i} b_j^\alpha b_k^\alpha$ from $+1$ to $-1$, creating an adjacent pair of $\mathbb{Z}_2$ visons ($W_p = -1$) on the two hexagons sharing bond $\langle jk\rangle_\alpha$ (KSL-103-F01), while simultaneously injecting a localized matter Majorana $c_j$.

Because all plaquette fluxes commute strictly with $H_0$ ($[H_0, W_p] = 0$), the vison pair **cannot move** during free time evolution $e^{-\mathrm{i}H_0 t}$. To return to the zero-flux ground state and produce a nonzero overlap, a second spin operator $\sigma_l^\beta(t)$ must flip the exact same $\alpha$-bond back to $+1$. This yields the **Baskaran–Mandal–Shankar (2007) ultra-short-range theorem**:

$$
\begin{aligned}
S^{\alpha\beta}_{jk}(t)
&\equiv \langle 0 | \sigma_j^\alpha(t)\,\sigma_k^\beta(0) | 0 \rangle = 0 \\
&\text{unless } \alpha = \beta \text{ and }
  (j = k \text{ or } \langle j, k\rangle_\alpha \text{ is an } \alpha\text{-bond}).
\end{aligned}
$$

In momentum space, the entire dynamical spin structure factor collapses to just two real-space functions per flavor—the on-site correlator $S_0^\alpha(\omega)$ and the nearest-neighbor bond correlator $S_1^\alpha(\omega)$:

$$
\begin{aligned}
S^{\alpha\beta}(\mathbf{q}, \omega)
&= \delta_{\alpha\beta}\Bigl[S_0^\alpha(\omega) \\
&\quad + \cos(\mathbf{q}\cdot\boldsymbol{\delta}_\alpha)\,S_1^\alpha(\omega)\Bigr].
\end{aligned}
$$

Inside the matter sector, the flipped bond acts as a localized rank-2 scattering potential $H_\alpha = H_0 + V_\alpha$ with $(V_\alpha)_{jk} = -4\mathrm{i}J_\alpha$ on the flipped bond (Knolle, Kovrizhin, Chalker & Moessner 2014, 2015). Because $b_{j_B}^\alpha b_{j_A}^\alpha = -b_{j_A}^\alpha b_{j_B}^\alpha = +\mathrm{i}\hat{u}_{j_A j_B}^\alpha$, computing $S^{\alpha\alpha}_{jk}(t)$ maps identically onto a **transient X-ray-edge quantum quench**:

$$
\begin{aligned}
S^{\alpha\alpha}_{j_A j_A}(t)
&= e^{\mathrm{i} E_0 t}\,
   \langle M_0 | c_{j_A}\,e^{-\mathrm{i} H_\alpha t}\,c_{j_A} | M_0 \rangle, \\
S^{\alpha\alpha}_{j_B j_A}(t)
&= +\mathrm{i} u_{j_A j_B}\,e^{\mathrm{i} E_0 t} \\
&\quad \times \langle M_0 | c_{j_B}\,e^{-\mathrm{i} H_\alpha t}\,c_{j_A} | M_0 \rangle.
\end{aligned}
$$

In the thermodynamic limit, the exact dynamical spectrum opens above the **two-flux creation gap** $\Delta_2^\infty \approx 0.262\,J$ and spans the bounded continuum $[\Delta_2^\infty, \Delta_2^\infty + 6J]$. Crucially—as visualized in the real-time quench simulation above (KSL-103-V01) and proved in Section 4—exact $C_3$ honeycomb symmetry forbids an Anderson orthogonality catastrophe, so the Loschmidt overlap $|L(t)| = |\langle M_0|e^{\mathrm{i}H_0 t}e^{-\mathrm{i}H_\alpha t}|M_0\rangle|$ saturates near $|\langle\varnothing_1|\Psi_0\rangle|^2 \approx 0.775$ while the itinerant Majorana wavepacket races outward at the exact Dirac light-cone velocity $v_F = \sqrt{3}\,J$!

## 2. Multi-pulse 2D coherent spectroscopy and branch-free Majorana Pfaffians {#2dcs-pfaffians}

Linear probes ($S^{\alpha\alpha}(\mathbf{q}, \omega)$) integrate continuously over fractionalized Majorana pairs, making it notoriously difficult to separate intrinsic spin-liquid continua from ordinary disorder broadening. **Two-dimensional coherent spectroscopy (2DCS)** breaks that degeneracy (Wan & Armitage 2019): a phase-locked sequence of impulsive terahertz pulses $H(t) = H_0 - \sum_{r=1}^n B_r M^{\alpha_r}\delta(t - t_r)$ ($M^\alpha = \sum_i \sigma_i^\alpha$) drives the $n$-th order Kubo susceptibility normalized per unit cell $N_{\mathrm{cells}}$:

$$
\begin{aligned}
\chi^{(n,\mathcal{O})}_{\alpha_n \cdots \alpha_1}(\tau_n, \dots, \tau_1)
&= \frac{\mathrm{i}^n}{N_{\mathrm{cells}}}\prod_{r=1}^n \Theta(\tau_r) \\
&\quad \times \bigl\langle 0 \bigl|\,[\cdots[[\mathcal{O}_I(t_{\mathrm{obs}}),
   M_I^{\alpha_n}(t_n)], \dots], \\
&\qquad\quad M_I^{\alpha_1}(0)]\,\bigr| 0 \bigr\rangle.
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-ksl103-2dcs" markdown="1">
<summary>Concept Wiki · 2D coherent spectroscopy (2DCS)</summary>

Phase-locked multi-pulse nonlinear Kubo responses separate intrinsic fractionalized Majorana continua, vison-number plateaus, and spin-flip parity channels from inhomogeneous disorder broadening. <span class="glossary-wiki-planned" data-glossary-term="2d-coherent-spectroscopy" data-wiki-slug="2d-coherent-spectroscopy">Concept Wiki note planned</span>

</details>

At $h = 0$, global $D_2 = \{\mathbf{1}, U_x, U_y, U_z\}$ spin-flip symmetry and $\mathbb{Z}_2$ flux conservation enforce an exact **pulse-count parity theorem** (**[Theorem]**):

$$
N_x \equiv N_y \equiv N_z \pmod{2}.
$$

Consequently, the purely magnetic three-axis response $\chi^{(3),z}_{zyx}$ **vanishes identically** at $h = 0$. By contrast, let central site $0$ have nearest neighbors $1, 2, 3$ along the $x, y, z$ bonds (with matter Majoranas $c_0, c_1, c_2, c_3$), and define the local bond-pair spin sums $X_0 = \sigma_0^x + \sigma_1^x$, $Y_0 = \sigma_0^y + \sigma_2^y$, $Z_0 = \sigma_0^z + \sigma_3^z$ alongside local bond energies $H_\alpha^{(0)} = \sigma_0^\alpha \sigma_\alpha^\alpha$, chiral three-spin vertex $\mathcal{O}_{\mathrm{chir}}^{(0)}$, and four-spin $Y$-star product $\mathcal{O}_{\mathrm{ystar}}^{(0)}$. Three orthogonal kicks $(B_x, B_y, B_z)$ acting around vertex $0$ create, rotate, and annihilate their *own* vison pair—returning cleanly to the $0$-flux sector where any $D_2$-even readout $\mathcal{O}$ ($\mathcal{O}_{\mathrm{chir}}$, linear Raman $\mathcal{R}_{xy} = H_x - H_y$, vison number $\hat{N}_v$, or $H_0$) is symmetry-allowed via the exact vertex-star identity (extending the collinear $\chi^{(3),z}_{zzz}$ and crossed $\chi^{(2),y}_{zx}$ channels of Choi, Lee & Kim 2020 and Qiang, Quito, Trevisan & Orth 2024):

$$
\begin{aligned}
Z_0 Y_0 X_0
&= -\mathrm{i}\mathbf{1} - \mathrm{i}\bigl(H_x^{(0)} - H_y^{(0)} + H_z^{(0)}\bigr) \\
&\quad + \mathcal{O}_{\mathrm{chir}}^{(0)} + \mathcal{O}_{\mathrm{ystar}}^{(0)}, \\
\mathrm{i}\bigl([H_x, H_y] + [H_y, H_z] + [H_z, H_x]\bigr)
&= -2\,\mathcal{O}_{\mathrm{chir}}.
\end{aligned}
$$

Because every intermediate interval evolves under a strictly quadratic single-flipped-bond Hamiltonian ($H_x$ or $H_z$), the untruncated multi-fermion quench ket

$$
\begin{aligned}
&\bigl(P_0 Z_0 e^{-\mathrm{i}H_0\tau_2} Y_0 e^{-\mathrm{i}H_0\tau_1} X_0 |0\rangle\bigr)_{\mathrm{matter}} \\
&\quad = (\mathrm{i} c_0 - c_3)\,e^{-\mathrm{i}H_z\tau_2}\,(\mathrm{i} + c_0 c_2) \\
&\qquad \times e^{-\mathrm{i}H_x\tau_1}\,(\mathrm{i} c_0 + c_1)\,|M_0\rangle
\end{aligned}
$$

evaluates **exactly in $\mathcal{O}(N^3)$ time** (**[Exact theorem]**). Factoring out the ground-state phase $e^{\mathrm{i}E_0 t}$ avoids any $\sqrt{\det}$ sign-branch ambiguity: rewriting each unitary $e^{-\mathrm{i}H_\alpha\tau}$ as a Gaussian Bogoliubov operator on the single-particle Majorana covariance matrix $\Omega_0$ reduces the many-body overlap $\langle M_0|\cdots|M_0\rangle$ directly to a single generalized Wick Pfaffian $\mathrm{Pf}(\dots)$ (Bravyi 2005). Against an independent **$2^{12} = 4{,}096$-state anisotropic spin-ED oracle** ($(J_x, J_y, J_z) = (1.0, 0.83, 1.17)$, $2\times 3$ torus whose spin ground state maps to antiperiodic $(-1, -1)$ Majorana boundary conditions, evaluated at $(\tau_1, \tau_2, \tau_3) = (0.73, 1.19, 0.57)$), the $\mathcal{O}(N^3)$ Pfaffian locks every channel to floating-point precision (KSL-103-F02(a)):

<details class="tufte-sidenote" id="sn-ksl103-gaussian-wick" markdown="1">
<summary>Concept Wiki · Gaussian states &amp; Wick Pfaffians</summary>

Every pure Gaussian Majorana state is fixed uniquely by its antisymmetric static covariance $\Omega_0 \in \mathrm{OGr}(2N, 4N)$, allowing multi-quench overlaps and interaction energies to factorize exactly via Pfaffians. <a class="glossary-wiki-link" data-glossary-term="gaussian-wick" href="../../notes/feed/gaussian-wick-energy.html">Read Wiki note →</a>

</details>

| Nonlinear Channel ($2\times 3$, $4{,}096$-State Spin ED, $(-1,-1)$ BCs) | Majorana Pfaffian $(\operatorname{Re}, \operatorname{Im})$ | Exact Spin ED $(\operatorname{Re}, \operatorname{Im})$ | $|\text{Pfaffian} - \text{ED}|$ |
| :--- | :---: | :---: | :---: |
| Three-point kernel $C_{zyx}$ | `(-41.74154206, +4.17483262)` | `(-41.74154206, +4.17483262)` | `9.55e-13` |
| Vison-number plateau $\chi^{(3,\hat{N}_v)}_{zyx}$ | `(-16.69933048, 0.00000000)` | `(-16.69933048, +1.78e-14)` | `2.01e-12` |
| Chiral zero-flux readout $R^{(0\text{-flux})}_{\mathcal{O}_{\mathrm{chir}}}$ | `(+14.50250207, +60.87322894)` | `(+14.50250207, +60.87322894)` | `4.77e-12` |
| Crossed H-motif rhombus $\chi^{(3),z}_{xzx}$ | `(+0.25539728, +0.22334970)` | `(+0.25539728, +0.22334970)` | `1.18e-14` |

Comparing this exact Pfaffian against the widely used single-matter-fermion Lehmann truncation on a $10\times 10$ periodic torus exposes a non-monotonic $3$-fermion+ shakeup remainder of **`0.562%`** to **`3.561%`** (`3.268%` at $\tau_1 = \tau_2 = 0$), proving that untruncated Pfaffian evaluation removes multi-percent systematic errors at negligible computational cost.

## 3. Pure-$K, E$ Pearson elliptic spectra and the four integrable protocols {#elliptic-2dcs}

In the zero-flux sector, the $\mathbf{q} = \mathbf{0}$ two-Majorana pair continuum spans $\omega_3 = 2E(\mathbf{k}) = 4J|f(\mathbf{k})| \in (0, 12J)$—with **zero vison gap**. Setting $r \equiv \omega_3/(4J) \in (0, 3)$, $d(r) = (3 - r)(1 + r)^3$, and $m(r) = 16r/d(r)$ ($\tilde{m} = 1/m$, stabilized via $K_1 \equiv K(1 - m_1)$), the chiral readout weights each momentum by $g_H(\mathbf{k})^2 = 4[\mathrm{Area}(\triangle(1, e^{\mathrm{i}k_1}, e^{\mathrm{i}k_2}))]^2$. Integrating over $\mathbb{T}^2$ collapses both $\mathcal{A}_{\mathrm{chir}}(r)$ and $\mathcal{A}_{\mathcal{R}_{xy}}(r)$ purely to complete elliptic integrals $K$ and $E$—with **zero third-kind integral $\Pi$** (KSL-103-F02(b)):

$$
\begin{aligned}
\mathcal{A}_{\mathrm{chir}}(r) &= \begin{cases}
\dfrac{r}{\pi^2}\!\left[\dfrac{2(1 - r)(1 + r)(9 - r^2)}{\sqrt{d}}\,K_1
  + 3\sqrt{d}\,E(m)\right], & 0 < r < 1, \\[10pt]
\dfrac{\sqrt{r}}{\pi^2}\!\left[\dfrac{1}{4}(1 - r)(27 + 3r + r^2 + r^3)\,K_1
  + 12r\,E(\tilde{m})\right], & 1 < r < 3,
\end{cases} \\[8pt]
\mathcal{A}_{\mathcal{R}_{xy}}(r) &= \begin{cases}
\dfrac{1}{2\pi^2 r}\!\left[-\dfrac{(1 - r)(1 + r)(9 - r^2)}{\sqrt{d}}\,K_1
  + 3\sqrt{d}\,E(m)\right], & 0 < r < 1, \\[10pt]
\dfrac{1}{2\pi^2\sqrt{r}}\!\left[(1 - r)(r - 2)(r + 3)\,K_1
  + 12\,E(\tilde{m})\right], & 1 < r < 3.
\end{cases}
\end{aligned}
$$

At the van Hove level $r = 1$ ($\omega_3 = 4J$), the explicit $(1 - r)$ factors multiply the logarithmic pole of $K_1 \sim -\frac{3}{2}\ln|1 - r|$ and **cancel it identically**, leaving finite cusps in an exact **$2:1$ ratio**: $\mathcal{A}_{\mathrm{chir}}(1) = 12/\pi^2 \approx 1.21585$ and $\mathcal{A}_{\mathcal{R}_{xy}}(1) = 6/\pi^2 \approx 0.60793$, with exact chiral sum rule $\int_0^3 \mathcal{A}_{\mathrm{chir}}(r)\,\mathrm{d}r = 3/2$.

Four complementary zero-field integrable protocols anchor nonlinear spectroscopy benchmarks:

1. **Protocol I (Chiral readout $\mathcal{O}_{\mathrm{chir}}$):** Recovers Kitaev's third-order chiral perturbation $H_{\mathrm{eff}}^{(3)}$ in the double-Laplace limit $\omega_1, \omega_2 \to 0$; as $\tau_1, \tau_2 \to 0^+$, Wick's theorem proves the exact **$(1 + E_{\mathrm{bond}})$ enhancement law**, where $E_{\mathrm{bond}} = \langle\sigma_0^\alpha\sigma_\alpha^\alpha\rangle = \frac{1}{3}W_3(1)$ is the nearest-neighbor bond correlator and $\frac{1}{N_{\mathrm{cells}}}R^{(0\text{-flux})}_{\mathcal{O}_{\mathrm{chir}}}(t_3, 0^+, 0^+) = (1 + E_{\mathrm{bond}})C_{\mathrm{chir}}(t_3)$ for the bare chiral three-point kernel $C_{\mathrm{chir}}(t_3)$ (verified to $4.41\times 10^{-14}$, **[Theorem]**).
2. **Protocol II (Linear Raman $\mathcal{R}_{xy} = H_x - H_y$):** Strictly $C_3$-orthogonal to $\mathcal{O}_{\mathrm{chir}}$ at isotropy, peaking at $\omega_3 \approx 4.979\,J$ ($r \approx 1.245$). Note that microscopic $q = 0$ Fleury–Loudon Raman scattering obeys $I_{A_{1g}} \equiv 0$ and linear onset $I_{E_g}(\omega) \propto \omega^1$ at $T = 0$ (Knolle, Chern, Kovrizhin, Moessner & Perkins 2014).
3. **Protocol III (Conserved readouts $\hat{N}_v$ and $H_0$):** Produces strictly **$\tau_3$-independent plateaus** (KSL-103-F02(c)) and obeys the exact **simultaneous-$[111]$-kick null theorem** at $\tau_1 = \tau_2 = 0$.
4. **Protocol IV (Crossed magnetic H-motif $\chi^{(3),z}_{xzx}$):** Four-distinct-bond crossed magnetic response collapses to one $2\times 2$ Majorana contraction propagating through a virtual $y$-vison pair ($1.18\times 10^{-14}$ ED match).

<details class="tufte-sidenote" id="sn-ksl103-sw" markdown="1">
<summary>Concept Wiki · Schrieffer–Wolff perturbation theory</summary>

The double-Laplace $\omega_1, \omega_2 \to 0$ limit of Protocol I connects directly to third-order Schrieffer–Wolff block diagonalization $H_{\mathrm{eff}} = e^S H e^{-S}$ onto the zero-flux subspace. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

## 4. Virtual two-vison scattering and the weak-field cubic gap bridge {#two-vison-bridge}

The exact same single-bond scattering potential $V_e = -4\mathrm{i}J$ governs virtual two-vison excursions in a weak static $[111]$ field—resolving why auxiliary Majorana mean-field theory ($10.6418\,h^3$) underestimates the true weak-field cubic Dirac gap by more than two orders of magnitude.

By exact $C_3$ symmetry of the clean zero-flux lattice, the local inverse hopping matrix satisfies $(M_0^{-1})_{0,0} = +\frac{1}{3}$ identically, fixing the static rank-1 determinant ratio

$$
\frac{\det M_1}{\det M_0} = 1 - 2\bigl(M_0^{-1}\bigr)_{0,0} \longrightarrow +\frac{1}{3} > 0.
$$

Because this determinant never crosses zero, the two-vison matter vacuum $|\varnothing_1\rangle$ retains the exact same **matter-vacuum parity** $\pi_M = \operatorname{sgn}(\det M)$ as $|\Psi_0\rangle$ (**[Theorem]**)—so flipping a single link negates $\mathcal{W}_{\mathrm{gauge}} = \prod_e u_e \to -\mathcal{W}_{\mathrm{gauge}}$ and reverses the total Pedrocchi–Chesi–Loss physical parity ($\mathbf{D} = (-1)^{N_1+N_2+N_1 N_2}\mathcal{W}_{\mathrm{gauge}}\pi_M = -1$, requiring an odd number of matter Majoranas such as $c_j$ to re-enter the physical $\mathbf{D} = +1$ subspace), while preserving a finite matter-sector thermodynamic overlap $|\langle\varnothing_1|\Psi_0\rangle|^2 \to 0.775 > 0$ that forbids an Anderson orthogonality catastrophe. Meanwhile, introducing the rank-2 bond-flip potential $V_2$ and the $2\times 2$ bond-projected Matsubara Green's function $g_0(\mathrm{i}\omega)$ of the clean zero-flux layer yields the frequency-dependent scattering factor $|D_{\mathrm{flip}}(\mathrm{i}\omega)| = |\det(\mathbf{1}_2 - V_2 g_0(\mathrm{i}\omega))|^{1/2}$, which drops smoothly toward $1/3$ across a **low-energy T-matrix quasi-resonance scale $\omega_* \approx 0.18\,J$** (correlation radius $\xi_* \approx 9.6$ cells, KSL-103-F03(a)).

<details class="tufte-sidenote" id="sn-ksl103-feshbach" markdown="1">
<summary>Concept Wiki · Feshbach–Schur resolvent</summary>

Energy-dependent Schur-complement projection $H_{\mathrm{eff}}(z) = P H P + P H Q(z - Q H Q)^{-1} Q H P$ packages both finite-rank bond-flip scattering determinants and virtual two-vison excursions cleanly into a single resolvent identity. <span class="glossary-wiki-planned" data-glossary-term="feshbach-schur-resolvent" data-wiki-slug="feshbach-schur-resolvent">Concept Wiki note planned</span>

</details>

Separating exact finite-cluster checks from perturbative brackets and breakdown estimates clarifies the third-order cubic gap discrepancy (**[Epistemic decomposition]**):

- **Exact $N = 12$ spin-ED weight decomposition:** Acting with the exact third-order Feshbach–Schur operator $H_{\mathrm{eff}}^{(3)}(E_0)|\Psi_0\rangle$ on the $N = 12$ ($2\times 3$) flux-free subspace (matched by Bravyi–Möbius Gaussian composition to $3.04 \times 10^{-11}$) places **$99.9822\%$** of the squared norm in the one-body two-quasiparticle chiral hopping channel, with only $0.0178\%$ entering four- and six-quasiparticle sectors.
- **Controlled $L = 16$ perturbative bracket & finite-size scaling:** Including the full orthogonal-complement intermediate space ($Q_0 = \mathbf{1} - P_0$, labeled Full-Q in KSL-103-F03(b), versus restricted triad and $Y$-star channels) across $L = 3\dots 16$ ($512$ sites) amplifies zero-field susceptibility $3.93\times$ over free matter (**[Finite-size extrapolation]** $\chi_0^{\mathrm{Pauli}}(\infty) \approx 4.11 \pm 0.02$) and yields a **[Controlled perturbative bracket]** of **$1477.1\text{–}3430.3\,h^3$** for the $L = 16$ full particle–hole cubic Dirac gap—with central bridge estimate **$1921\,h^3$** plotted as the bar endpoint in KSL-103-F03(b) between fixed-$\Delta_{\mathrm{eff}}$ and on-shell denominators, above the strict $E = E_0$ lower bound $603.7\,h^3$, and showing a slow logarithmic crossover since $\varepsilon_0(16) = 0.222\,J \approx \omega_*$ (already $140\times\text{–}320\times$ above auxiliary KKT sc-MFT).
- **Heuristic breakdown scale:** Strong softening of the Dirac velocity ($\delta v_F / v_F \sim -(600\text{--}1000)\,h^2$) indicates that weak-field perturbation theory breaks down already at $h_c^{\mathrm{FM}} \sim 0.04\text{--}0.07\,J$ (**[Breakdown estimate]**).

<details class="tufte-sidenote" id="sn-ksl103-deg-proj" markdown="1">
<summary>Concept Wiki · Degenerate $T=0$ projectors</summary>

Separating the zero-temperature ground manifold $P_0$ from its full orthogonal complement $Q_0 = \mathbf{1} - P_0$ avoids the zero-mode switching and KKT-constraint artifacts that flatten auxiliary mean-field gaps. <a class="glossary-wiki-link" data-glossary-term="kkt-kinks" href="../../notes/feed/degenerate-zero-temperature-projectors.html">Read Wiki note →</a>

</details>

<div class="seminar-callout callout-crimson">
<p><strong>Epistemic boundary (where exact zero-field dynamics end):</strong> Every Pfaffian overlap, pure-$K,E$ lineshape, and Protocol III $\tau_3$-flat plateau above is <strong>exact strictly at $h = 0$</strong>, where visons stay immobile during every free interval. Turning on a finite static $[111]$ field mobilizes the $\mathbb{Z}_2$ visons at $\mathcal{O}(h)$, simultaneously eroding Protocol III's $\tau_3$ plateaus and turning on the $D_2$-forbidden purely magnetic signal $\chi^{(3),z}_{zyx}$ linearly in $h$ (Watanabe, Trebst &amp; Hickey 2024)—entering the non-integrable numerical regime benchmarked in our companion modules.</p>
</div>

## 5. References {#references}

- Bravyi, S. (2005), *Lagrangian representation for fermionic linear optics*, Quantum Inf. Comput. **5**, 216–238, [arXiv:quant-ph/0404180](https://arxiv.org/abs/quant-ph/0404180).
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Baskaran, G., Mandal, S., and Shankar, R. (2007), *Exact Results for Spin Dynamics and Fractionalization in the Kitaev Model*, Phys. Rev. Lett. **98**, 247201, [arXiv:cond-mat/0611547](https://arxiv.org/abs/cond-mat/0611547).
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414, [arXiv:1105.4573](https://arxiv.org/abs/1105.4573).
- Knolle, J., Kovrizhin, D. L., Chalker, J. T., and Moessner, R. (2014), *Dynamics of a Two-Dimensional Quantum Spin Liquid: Signatures of Emergent Majorana Fermions and Fluxes*, Phys. Rev. Lett. **112**, 207203, [arXiv:1308.4336](https://arxiv.org/abs/1308.4336).
- Knolle, J., Chern, G.-W., Kovrizhin, D. L., Moessner, R., and Perkins, N. B. (2014), *Raman scattering signatures of Kitaev spin liquids in $A_2\mathrm{IrO}_3$ iridates with $A = \mathrm{Na}$ or $\mathrm{Li}$*, Phys. Rev. Lett. **113**, 187201, [arXiv:1406.3944](https://arxiv.org/abs/1406.3944).
- Wan, Y., and Armitage, N. P. (2019), *Resolving Continua of Fractional Excitations by Spinon Echo in THz 2D Coherent Spectroscopy*, Phys. Rev. Lett. **122**, 257401, [arXiv:1905.11420](https://arxiv.org/abs/1905.11420).
- Choi, W., Lee, K. H., and Kim, Y. B. (2020), *Theory of Two-Dimensional Nonlinear Spectroscopy for the Kitaev Spin Liquid*, Phys. Rev. Lett. **124**, 117205, [arXiv:1911.07138](https://arxiv.org/abs/1911.07138).
- Qiang, Y., Quito, V. L., Trevisan, T. V., and Orth, P. P. (2024), *Probing Majorana wavefunctions in Kitaev honeycomb spin liquids with second-order two-dimensional spectroscopy*, Phys. Rev. Lett. **133**, 126505, [arXiv:2301.11243](https://arxiv.org/abs/2301.11243).
- Watanabe, Y., Trebst, S., and Hickey, C. (2024), *Exploring two-dimensional coherent spectroscopy with exact diagonalization*, Phys. Rev. B **110**, 134443, [arXiv:2401.17266](https://arxiv.org/abs/2401.17266).
