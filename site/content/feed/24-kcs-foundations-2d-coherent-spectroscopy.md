---
id: "kcs-foundations-2d-coherent-spectroscopy"
title: "Two-Dimensional Coherent Spectroscopy (Part 2): Multi-Quench Pfaffians, Elliptic Pearson Spectra, and Dynamical Visons"
subtitle: "Cutting through fractionalized spin-liquid continua with three-pulse THz interferometry: D₂ parity rules, exact branch-free Majorana Pfaffians, zero-Pi elliptic lineshapes, and open non-integrable frontiers"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 104
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Exact Many-Body Benchmarks & Coherent Spectroscopy (Parts 1–2)"
prerequisites: "Part 1 (exact finite-torus oracles) and Part 1 of the spectral-geometry series (Pearson three-step random walk and honeycomb Majorana bands)."
conventions: "Pure ferromagnetic Kitaev honeycomb Hamiltonian in Pauli units H_0 = -sum_{<ij>_a} J_a sigma_i^a sigma_j^a (isotropic J_a = J = 1; canonical spin-1/2 K_spin = -4J, K_Pauli = -J). Impulsive Kubo susceptibilities chi^(n,O) use Pauli total magnetization drives M^a = sum_i sigma_i^a = 2 M_S^a normalized per two-site unit cell N = N_cells = N_sites / 2 (spin-1/2 drives scale by 2^-n for fixed O, or 2^-(n+1) for magnetization readout; per-site normalization adds a factor 1/2). Dimensionless pair-continuum frequency r = omega_3 / (4J) in (0, 3); unified chiral bridge kappa_KCS = kappa_Pauli = kappa_KWG / 2 = kappa_spin / 8."
tags:
  - "kitaev-model"
  - "2d-coherent-spectroscopy"
  - "nonlinear-response"
  - "pfaffians"
  - "elliptic-integrals"
  - "quantum-spin-liquids"
keywords:
  - "two-dimensional coherent spectroscopy"
  - "three-pulse Kubo susceptibility"
  - "rephasing spinon echo"
  - "D2 pulse-count parity rule"
  - "branch-free Majorana Pfaffian"
  - "Pearson elliptic spectral density"
  - "Wick enhancement theorem"
  - "dynamical vison hopping"
figures:
  - src: "../../assets/img/gallery/feed/kcs-three-pulse-2dcs-response.svg"
    alt: "Two-panel warm-parchment diagram showing (a) three-pulse impulsive 2DCS time delays (tau_1, tau_2, tau_3) driving a single honeycomb vertex through static two-vison intermediate quenches H_x and H_z before returning cleanly to the 0-flux sector alongside rephasing/non-rephasing Liouville paths and the 4096-state spin-ED Pfaffian lock, and (b) schematic 2D frequency map (omega_1, omega_3) contrasting the sharp anti-diagonal rephasing ridge against non-rephasing continua together with the exact closed-form Pearson elliptic lineshapes A_chir(r) and A_Rxy(r)"
    caption: "Resolving fractionalized Kitaev excitations with three-pulse 2D coherent spectroscopy: (a) impulsive $(B_x, B_y, B_z)$ pulses spaced by $(\\tau_1, \\tau_2, \\tau_3)$ create, rotate, and annihilate a single-vertex $\\mathbb{Z}_2$ vison pair while launching a Majorana wavepacket, evaluated untruncated via branch-free Pfaffians matching $2^{12}$-state spin ED to $\\le 3.1\\times 10^{-12}$; (b) the 2D $(\\omega_1, \\omega_3)$ map separates sharp rephasing echoes from broad non-rephasing continua, while $0$-flux chiral and Raman spectra $\\mathcal{A}_{\\mathrm{chir}}(r)$ and $\\mathcal{A}_{\\mathcal{R}_{xy}}(r)$ ($r = \\omega_3/(4J)$) collapse to pure complete elliptic integrals $K, E$ with finite $2:1$ van Hove cusps."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 2 of the exact-oracles and spectroscopy series: developing the exact impulsive multi-pulse 2DCS theory of the Kitaev honeycomb spin liquid at h = 0—from D₂ parity rules, vertex-star algebra, and branch-free Majorana Pfaffians locked to 4096-state spin ED to closed-form Pearson elliptic spectral densities A_chir(r) and A_Rxy(r), the Wick (1 + E_bond) enhancement law, four integrable protocols, and the open non-integrable frontiers under weak [111] fields."
---

Linear spectroscopic probes—inelastic neutron scattering, Raman scattering, and linear magnetic susceptibility—face a notorious diagnostic bottleneck in quantum spin liquids. Because every single spin flip fractionalizes into a pair (or multiplet) of emergent quasiparticles that share the external momentum continuously, linear spectra smear sharp quasiparticle dispersion lines into a featureless continuum that looks frustratingly similar to ordinary magnetic disorder or inhomogeneous broadening. **Two-dimensional coherent spectroscopy (2DCS)** breaks that degeneracy cleanly (Wan & Armitage 2019). By striking the magnet with a phase-locked sequence of impulsive terahertz pulses separated by controlled delays $(\tau_1, \tau_2, \tau_3)$, the nonlinear third-order response $\chi^{(3)}$ acts like a fractionalized spin echo: phase accumulated during $\tau_1$ runs backward during $\tau_3$, collapsing an entire two-particle continuum along the **rephasing anti-diagonal** into a razor-thin ridge whose transverse linewidth separates intrinsic quasiparticle lifetimes directly from static disorder.

Inside the zero-field Kitaev honeycomb spin liquid, this pulse sequence acquires a remarkably transparent microscopic picture. Each impulsive magnetic kick $\sigma_i^\alpha = \mathrm{i} b_i^\alpha c_i$ instantaneously flips a single $\mathbb{Z}_2$ link variable $u_{ij}^\alpha$—creating a static vison pair—while launching a localized Majorana matter wavepacket $c_i$. Because the $\mathbb{Z}_2$ fluxes stay strictly frozen during every free evolution interval at $h = 0$, a three-pulse sequence $(B_x, B_y, B_z)$ acting around one honeycomb vertex creates, rotates, and annihilates its *own* vison pair, returning cleanly to the zero-flux ground sector. Measuring the chiral readout $\mathcal{O}_{\mathrm{chir}}$ then probes the signed area of Pearson's three-step random-walk triangle directly across the entire zero-flux-gap Dirac continuum $\omega_3 \in (0, 12J)$.

This closing post consolidates the proved zero-field integrable multi-pulse theory, its machine-precision verification against $2^{12} = 4{,}096$-state exact spin diagonalization, its closed-form Pearson elliptic spectral densities, and the sharply demarcated open frontiers where weak magnetic fields mobilize the $\mathbb{Z}_2$ visons.

## 1. Impulsive Kubo susceptibilities, $D_2$ parity rules, and vertex-star algebra {#kubo-selection-rules}

Consider the pure ferromagnetic Kitaev honeycomb Hamiltonian on a torus of $N$ two-site unit cells ($2N$ spins) in Pauli units ($J_\alpha > 0$, $K_{\mathrm{Pauli}} = -J_\alpha$, canonical spin-$1/2$ $K_{\mathrm{spin}} = -4J_\alpha$):

$$
H_0 = -\sum_{\langle ij\rangle_\alpha} J_\alpha\,\sigma_i^\alpha \sigma_j^\alpha
= \frac{\mathrm{i}}{2}\sum_{p,q} A_{pq}\,c_p c_q,
\qquad A_{ij} = +J_\alpha u_{ij}^\alpha \;\;(i \in A,\, j \in B).
$$

At isotropy ($J_\alpha = J$), the single-particle zero-flux Majorana dispersion $E(\mathbf{k}) = 2J|f(\mathbf{k})|$ spans $[0, 6J]$, so the $\mathbf{q} = \mathbf{0}$ two-Majorana pair continuum $2E(\mathbf{k}) = 4J|f(\mathbf{k})|$ spans $[0, 12J]$. Under impulsive $\delta$-function magnetic pulses $H(t) = H_0 - \sum_{r=1}^n B_r M^{\alpha_r}\delta(t - t_r)$ with total Pauli magnetization $M^\alpha = \sum_i \sigma_i^\alpha = 2 M_S^\alpha$, the $n$-th order Kubo susceptibility for an observable $\mathcal{O}$ normalized per two-site unit cell reads

$$
\chi^{(n,\mathcal{O})}_{\alpha_n \cdots \alpha_1}(\tau_n, \dots, \tau_1)
= \frac{\mathrm{i}^n}{N}\prod_{r=1}^n \Theta(\tau_r)\,
\bigl\langle 0 \bigl|\,[\cdots[[\mathcal{O}_I(t_{\mathrm{obs}}), M_I^{\alpha_n}(t_n)], \dots], M_I^{\alpha_1}(0)]\,\bigr| 0 \bigr\rangle,
$$

where $\tau_r = t_{r+1} - t_r$ ($t_{n+1} \equiv t_{\mathrm{obs}}$). Converting to spin-$1/2$ drives $M_S^\alpha = \sum_i S_i^\alpha$ scales $\chi^{(n,\mathcal{O})}$ by $2^{-n}$ for a fixed readout $\mathcal{O}$ (or $2^{-(n+1)}$ when $\mathcal{O}$ is itself a magnetization), and normalizing per honeycomb site divides by an additional factor of $2$.

Because every free interval evolves under integrable $H_0$ with $[H_0, W_p] = 0$, global $D₂ = \{\mathbf{1}, U_x, U_y, U_z\}$ spin-flip symmetry and $\mathbb{Z}_2$ dual-lattice flux homology enforce an exact **pulse-count parity theorem**:

$$
N_x \equiv N_y \equiv N_z \pmod{2}.
$$

This single selection rule organizes the entire zero-field nonlinear response landscape:

- The purely magnetic three-axis susceptibility $\chi^{(3),z}_{zyx}$ **vanishes identically** at $h = 0$ (three odd counts plus a fourth odd readout $M^z$ breaks $D_2$ parity).
- Conversely, three-axis magnetic drives $(B_x, B_y, B_z)$ paired with any $D_2$-even zero-flux readout $\mathcal{O}$—specifically the chiral three-spin operator $\mathcal{O}_{\mathrm{chir}}$, the linear Raman bond difference $\mathcal{R}_{xy} = H_x - H_y$, the vison-number operator $\hat{N}_v$, or the Hamiltonian $H_0$—are strictly symmetry-allowed, as are two-axis crossed magnetic channels such as $\chi^{(3),z}_{xzx}$ (extending the collinear $\chi^{(3),z}_{zzz}$ and crossed $\chi^{(2),y}_{zx}$ channels studied by Choi, Lee & Kim 2020 and Qiang, Quito, Trevisan & Orth 2024).

At any single honeycomb vertex $0$, exact Pauli reduction yields the eight-term **vertex-star identity** and the global bond-circulation relation defining the dynamical Kitaev-$\kappa$ chiral readout ($\kappa_{\mathrm{KCS}} = \kappa_{\mathrm{Pauli}} = \kappa_{\mathrm{KWG}}/2 = \kappa_{\mathrm{spin}}/8$):

$$
\begin{aligned}
Z_0 Y_0 X_0 &= -\mathrm{i}\mathbf{1} - \mathrm{i}\bigl(H_x^{(0)} - H_y^{(0)} + H_z^{(0)}\bigr) + \mathcal{O}_{\mathrm{chir}}^{(0)} + \mathcal{O}_{\mathrm{ystar}}^{(0)}, \\[4pt]
\sum_{\pi \in S_3} \pi(Z_0 Y_0 X_0) &= 6\bigl(\mathcal{O}_{\mathrm{chir}}^{(0)} + \mathcal{O}_{\mathrm{ystar}}^{(0)}\bigr),
\qquad
\mathrm{i}\bigl([H_x, H_y] + [H_y, H_z] + [H_z, H_x]\bigr) = -2\,\mathcal{O}_{\mathrm{chir}}.
\end{aligned}
$$

## 2. Exact branch-free multi-quench Majorana Pfaffians and $4{,}096$-state ED lock {#pfaffian-ed-lock}

Previous analytical studies of Kitaev linear and nonlinear spectroscopy often truncated intermediate quench states to the single-matter-fermion subspace (Knolle *et al.* 2014; Choi, Lee & Kim 2020; Qiang *et al.* 2024). Yet at $h = 0$, every intermediate interval evolves under a *strictly quadratic* Majorana Hamiltonian $H_x$ or $H_z$ with a single flipped bond—meaning the **entire untruncated multi-fermion quench amplitude is exactly computable in $\mathcal{O}(N^3)$ time**!

Fixing the link-flip gauge around vertex $0$ (neighbors $1, 2, 3$) yields the exact zero-flux projected three-pulse matter ket:

$$
\bigl(P_0 Z_0 e^{-\mathrm{i}H_0 \tau_2} Y_0 e^{-\mathrm{i}H_0 \tau_1} X_0 |0\rangle\bigr)_{\mathrm{matter}}
= (\mathrm{i} c_0 - c_3)\,e^{-\mathrm{i}H_z \tau_2}\,(\mathrm{i} + c_0 c_2)\,e^{-\mathrm{i}H_x \tau_1}\,(\mathrm{i} c_0 + c_1)\,|M_0\rangle.
$$

Factoring out the extensive ground-state phase $e^{+\mathrm{i} E_0 t}$ eliminates $\mathcal{O}(N)$ phase winding and evaluates the overlap without $\sqrt{\det}$ branch-cut ambiguities through

$$
\tilde{Z}_W^2 = \det\!\Bigl(\operatorname{diag}\bigl(e^{-\mathrm{i}\boldsymbol{\varepsilon}_0 t}\bigr)\,U_b^\dagger\Bigr),
$$

followed by exact generalized Wick Pfaffian contraction $G_W$.

Two deterministic benchmarks certify both the exactness of the Pfaffian engine and the quantitative size of multi-fermion processes omitted by single-fermion Lehmann approximations:

1. **Exact $2\times 3$ ($2^{12} = 4{,}096$-state) anisotropic spin-ED oracle lock:** Setting $(J_x, J_y, J_z) = (1.0, 0.83, 1.17)$, antiperiodic $(-1, -1)$ boundary conditions, and generic delays $(\tau_1, \tau_2, \tau_3) = (0.73, 1.19, 0.57)$, the $\mathcal{O}(N^3)$ Majorana Pfaffian reproduces full $4{,}096$-state spin exact diagonalization to floating-point precision across all five channels:

| Nonlinear Channel ($2\times 3$, $4{,}096$-State Torus) | Majorana Pfaffian $(\operatorname{Re}, \operatorname{Im})$ | Exact Spin ED $(\operatorname{Re}, \operatorname{Im})$ | Max $|\text{Pfaffian} - \text{ED}|$ |
| --- | :---: | :---: | :---: |
| Three-point kernel $C_{zyx}$ | `(-41.74154206, +4.17483262)` | `(-41.74154206, +4.17483262)` | `4.85e-13` |
| Vison-number plateau $\chi^{(3,\hat{N}_v)}_{zyx}$ | `(-16.69933048, +0.00000000)` | `(-16.69933048, +1.78e-14)` | `9.59e-13` |
| Chiral zero-flux readout $R^{(0\text{-flux})}_{\mathcal{O}_{\mathrm{chir}}}$ | `(+14.50250207, +60.87322894)` | `(+14.50250207, +60.87322894)` | `3.14e-12` |
| Linear Raman readout $R^{(0\text{-flux})}_{\mathcal{R}_{xy}}$ | `(-102.96728251, +9.32141058)` | `(-102.96728251, +9.32141058)` | `2.89e-12` |
| Crossed H-motif rhombus ($\chi^{(3),z}_{xzx}$) | `(+0.25539728, +0.22334970)` | `(+0.25539728, +0.22334970)` | `1.18e-14` |

2. **Quantifying the $3$-fermion+ Lehmann truncation remainder ($10\times 10$ PBC torus):** At isotropy ($E_{\mathrm{bond}} = 0.525120$, two-vison gap $\Delta E_{2v} = 0.274511\,J$, single-fermion weight fraction `0.986332`), comparing the untruncated Pfaffian $C_{zyx}(\tau_1 + \tau_2, \tau_1, 0)$ against the one-fermion truncation across $(\tau_1, \tau_2) \in [0, 3]^2 / J$ reveals a non-monotonic multi-fermion remainder ranging from **`0.562%`** at $(0.73, 1.19)$ up to **`3.561%`** at $(0.25, 0.35)$ (`3.268%` at $\tau_1 = \tau_2 = 0$). Exact Pfaffian evaluation therefore removes multi-percent systematic errors at negligible computational cost.

## 3. Closed-form Pearson elliptic spectra and the four integrable protocols {#elliptic-protocols}

Directly bridging back to Part 1 of the spectral-geometry series, define the dimensionless two-Majorana pair frequency $r \equiv \omega_3 / (4J) \in (0, 3)$, the cubic denominator $d(r) = (3 - r)(1 + r)^3$, and Pearson's three-step planar walk modulus $m(r) = 16r / d(r)$ ($\tilde{m}(r) = 1 / m(r)$) with cancellation-free complementary parameter

$$
m_1(r) = \begin{cases}
\dfrac{(1 - r)^3(3 + r)}{(3 - r)(1 + r)^3}, & 0 < r < 1, \\[10pt]
\dfrac{(r - 1)^3(3 + r)}{16r}, & 1 < r < 3,
\end{cases}
$$

which avoids cubic floating-point underflow arbitrarily close to the van Hove level $r = 1$ ($\omega_3 = 4J$).

In Protocol I, the chiral operator $\mathcal{O}_{\mathrm{chir}}$ weights every momentum $\mathbf{k}$ by the square of the Haldane form factor $g_H(\mathbf{k}) = -2\,\mathrm{Area}\bigl(\triangle(1, e^{\mathrm{i}k_1}, e^{\mathrm{i}k_2})\bigr)$—the signed area of the exact same inscribed unit-circle triangle whose orthocenter distance gave the band energy in Walk Geometry Part 1! Integrating over the Brillouin zone collapses both the **chiral spectral density** $\mathcal{A}_{\mathrm{chir}}(r)$ and the **linear Raman spectral density** $\mathcal{A}_{\mathcal{R}_{xy}}(r)$ strictly to complete elliptic integrals of the first and second kinds $K_1 \equiv K(1 - m_1)$ and $E(\cdot)$—with **zero third-kind elliptic integral $\Pi$**:

$$
\begin{aligned}
\mathcal{A}_{\mathrm{chir}}(r) &= \begin{cases}
\dfrac{r}{\pi^2}\!\left[\dfrac{2(1 - r)(1 + r)(3 - r)(3 + r)}{\sqrt{d}}\,K_1 + 3\sqrt{d}\,E(m)\right], & 0 < r < 1, \\[10pt]
\dfrac{\sqrt{r}}{\pi^2}\!\left[\dfrac{1}{4}(1 - r)(27 + 3r + r^2 + r^3)\,K_1 + 12r\,E(\tilde{m})\right], & 1 < r < 3,
\end{cases} \\[8pt]
\mathcal{A}_{\mathcal{R}_{xy}}(r) &= \begin{cases}
\dfrac{1}{2\pi^2 r}\!\left[-\dfrac{(1 - r)(1 + r)(3 - r)(3 + r)}{\sqrt{d}}\,K_1 + 3\sqrt{d}\,E(m)\right], & 0 < r < 1, \\[10pt]
\dfrac{1}{2\pi^2 \sqrt{r}}\!\left[(1 - r)(r - 2)(r + 3)\,K_1 + 12\,E(\tilde{m})\right], & 1 < r < 3.
\end{cases}
\end{aligned}
$$

A striking geometric cancellation occurs at the van Hove energy $r = 1$: the $(1 - r)$ prefactors multiply the logarithmic divergence of $K_1 \sim -\frac{3}{2}\ln|1 - r|$ and **annihilate the divergence identically**, leaving smooth finite cusps in an exact $2:1$ ratio!

| Analytic Feature ($r = \omega_3 / (4J)$) | Chiral Channel $\mathcal{A}_{\mathrm{chir}}(r)$ (Protocol I) | Linear Raman $\mathcal{A}_{\mathcal{R}_{xy}}(r)$ (Protocol II) |
| --- | --- | --- |
| Dirac onset ($r \to 0^+$) | $\frac{9\sqrt{3}}{2\pi}\,r - \frac{3\sqrt{3}}{2\pi}\,r^3 + \mathcal{O}(r^5)$ (`4.5×` steeper) | $\frac{\sqrt{3}}{\pi}\,r + 0\cdot r^3 + \mathcal{O}(r^5)$ |
| Van Hove cusp ($r = 1$, $\omega_3 = 4J$) | Finite cusp $12 / \pi^2 \approx 1.21585$ | Finite cusp $6 / \pi^2 \approx 0.60793$ |
| Global spectral peak | $r_{\mathrm{peak}} \approx 0.8278$ ($\omega_3 \approx 3.3110\,J$; `65.53%` $< 4J$) | $r_{\mathrm{peak}} \approx 1.2448$ ($\omega_3 \approx 4.9793\,J$; `76.05%` $> 4J$) |
| Upper band edge ($r = 3 - \varepsilon$) | Cubic vanishing $\frac{\sqrt{3}}{4\pi}\,\varepsilon^3$ | Linear vanishing $\frac{\sqrt{3}}{\pi}\,\varepsilon$ |
| Sum rule & $C_3$ symmetry | $\int_0^3 \mathcal{A}_{\mathrm{chir}}(r)\,\mathrm{d}r = 3/2$ ($A_2$ circular Raman) | Strictly $C_3$-orthogonal to $\mathcal{O}_{\mathrm{chir}}$ at isotropy |

These closed-form spectra anchor four complementary zero-field integrable protocols:

1. **Protocol I (Three-pulse $(B_x, B_y, B_z)$ + chiral readout $\mathcal{O}_{\mathrm{chir}}$):** Its double Laplace limit $\omega_1, \omega_2 \to 0$ recovers Kitaev's third-order chiral perturbation $H_{\mathrm{eff}}^{(3)}$ dynamically at $h_{\mathrm{dc}} = 0$ (Kitaev 2006). In the short-delay limit $\tau_1, \tau_2 \to 0^+$, Wick's theorem proves the exact **$(1 + E_{\mathrm{bond}})$ enhancement law**
   $$
   \frac{1}{N}\,R^{(0\text{-flux})}_{\mathcal{O}_{\mathrm{chir}}}(t_3, 0^+, 0^+) = (1 + E_{\mathrm{bond}})\,C_{\mathrm{chir}}(t_3),
   $$
   verified on $10\times 10$ PBC to relative residual `4.41e-14` ($\alpha_{\mathrm{eff}} = 1.525120$). Increasing delays $\tau_1, \tau_2$ from $0.15/J$ to $1.50/J$ lets the Majorana wavepacket propagate ballistically away from the flipped vertex, monotonically driving the lineshape dressing residual from `0.160` to `0.879` across the eight 3D Liouville frequency octants ($L_0$ vs. $L_1, L_2, L_3$).
2. **Protocol II (Linear Raman / exchange-striction readout $\mathcal{R}_{xy} = H_x - H_y$):** Strictly $C_3$-orthogonal to Protocol I at isotropy ($\langle\mathcal{R}_{xy}(t_3)\mathcal{O}_{\mathrm{chir}}(0)\rangle = 0$), isolating strain- or bond-anisotropy-activated channels peaking at $4.9793\,J$.
3. **Protocol III (Conserved readouts $\hat{N}_v$ and $H_0$):** Exact three-point collapse produces strictly **$\tau_3$-independent plateaus** $\chi^{(3,\hat{N}_v)}_{zyx} = \frac{4}{N}\operatorname{Im}(z_1 + z_2 + z_3)$ and $\chi^{(3,H_0)}_{zyx} = \frac{2}{N}\operatorname{Im}\sum_k (-\mathrm{i}\,\partial_{t_k} C_3)$, paired with the exact **simultaneous-$[111]$-kick null theorem** ($\mathcal{S}_3$-symmetrized response vanishes identically at $\tau_1 = \tau_2 = 0$).
4. **Protocol IV (Two-axis crossed $\chi^{(3),z}_{xzx}$ H-motif rhombus):** A four-distinct-bond crossed magnetic response collapses exactly to a single $2\times 2$ Majorana contraction propagating through a virtual $y$-vison pair:
   $$
   \langle 0 | \sigma_b^z(t_{123})\,\sigma_b^x(t_{12})\,\sigma_a^z(t_1)\,\sigma_a^x(0) | 0 \rangle
   = -\mathrm{i} e^{\mathrm{i} E_0 t_{123}}\,\langle M_0 | c_b\,e^{-\mathrm{i}H_{e_4} t_3}\,e^{-\mathrm{i}H_{y_0} t_2}\,e^{-\mathrm{i}H_{e_1} t_1}\,c_a | M_0 \rangle,
   $$
   locked to $4{,}096$-state spin ED to `1.18e-14`.

## 4. Epistemic boundary: integrable zero-flux channels vs. open interacting frontiers {#nonintegrable-frontiers}

Every theorem, elliptic lineshape, and Pfaffian benchmark above is **exact strictly at the integrable zero-field point $h = 0$**, where static $\mathbb{Z}_2$ fluxes commute with $H_0$ during every delay interval. Turning on a weak static $[111]$ magnetic field—or adding non-Kitaev microscopic exchanges $(J, \Gamma, \Gamma')$ from Parts 1–2 of the microscopic series—breaks flux conservation and opens two genuinely non-integrable frontiers that remain active open research:

1. **Static-flux $H_{\mathrm{EK}}(\kappa)$ vs. true dynamical vison hopping at weak $[111]$ field:** In the static-flux chiral approximation $H_{\mathrm{EK}}(\kappa)$ (Negahdari & Langari 2023), fluxes remain immortal and Protocol III plateaus stay flat forever. Under the true microscopic Zeeman perturbation $H_0 - \mathbf{h}\cdot\mathbf{M}$ below the ferromagnetic critical field ($h_{\mathrm{comp},c}^{\mathrm{FM}} \approx 0.023\text{--}0.042\,J$ in component Pauli units, corresponding to Hickey & Trebst 2019), first-order $\mathcal{O}(h)$ vison hopping both erodes Protocol III's $\tau_3$-flat plateaus and activates the $D_2$-forbidden purely magnetic channel $\chi^{(3),z}_{zyx}$ linearly in $h$—providing a direct finite-cluster Krylov-ED testbed (Watanabe, Trebst & Hickey 2024) distinguishing static-flux phenomenology from genuine dynamical visons.
2. **Conserving 4-Majorana TDHFB / RPA vs. bare-bubble sc-MFT:** Just as unprojected static sc-MFT missed the weak-field cubic gap by two orders of magnitude (sc-MFT Part 7), frozen bare-bubble mean-field response violates Ward identities and misses dynamical gauge fluctuations. Using exact $h \to 0$ Protocols I–IV as an independent non-negotiable falsification oracle directly separates conserving Grassmannian $4$-Majorana time-dependent Hartree–Fock–Bogoliubov / RPA dynamics from uncontrolled static bubbles.

Taken together across all four companion notes—microscopic $t_{2g}^5$ multiplets and dressed charge density, fail-closed physical-$g$ validity and ring-exchange audits, dual-certified SDP sandwiches and zero-field susceptibility oracles, and multi-quench 2DCS Pfaffians—the analytical, numerical, and spectroscopic layers now lock together end to end under one explicit convention bridge.

## References

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Knolle, J., Kovrizhin, D. L., Chalker, J. T., and Moessner, R. (2014), *Dynamics of a Two-Dimensional Quantum Spin Liquid: Signatures of Emergent Majorana Fermions and Fluxes*, Phys. Rev. Lett. **112**, 207203; Phys. Rev. B **92**, 115127 (2015).
- Hickey, C., and Trebst, S. (2019), *Emergence of a field-driven $U(1)$ spin liquid in the Kitaev honeycomb model*, Nat. Commun. **10**, 530.
- Wan, Y., and Armitage, N. P. (2019), *Resolving Continua of Fractional Excitations by Spinon Echo in THz 2D Coherent Spectroscopy*, Phys. Rev. Lett. **122**, 257401.
- Choi, W., Lee, K. H., and Kim, Y. B. (2020), *Theory of Two-Dimensional Nonlinear Spectroscopy for the Kitaev Spin Liquid*, Phys. Rev. Lett. **124**, 117205.
- Negahdari, M. K., and Langari, A. (2023), *Nonlinear response of the Kitaev honeycomb lattice model in a weak magnetic field*, Phys. Rev. B **107**, 134404.
- Qiang, Y., Quito, V. L., Trevisan, T. V., and Orth, P. P. (2024), *Probing Majorana wavefunctions in Kitaev honeycomb spin liquids with second-order two-dimensional spectroscopy*, Phys. Rev. Lett. **133**, 126505.
- Watanabe, Y., Trebst, S., and Hickey, C. (2024), *Exploring two-dimensional coherent spectroscopy with exact diagonalization*, Phys. Rev. B **110**, 134443.

---

**Series navigation:** [Part 1: Exact Oracles, SDP Sandwich & Susceptibility](./kn-foundations-exact-oracles-sdp-and-susceptibility.html) · **Part 2 (this post)** · *Companion series:* [Walk Geometry Part 1: Pearson Walks & Orthocenters](./kwg-foundations-part1-walks-orthocenters-and-elliptic-dos.html) · [Microscopic Kitaev Materials Part 1: Multiplets & Charge Density](./kd-foundations-part1-sw-multiplets-and-charge-density.html) · [Majorana sc-MFT Part 7: Weak-Field Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).
