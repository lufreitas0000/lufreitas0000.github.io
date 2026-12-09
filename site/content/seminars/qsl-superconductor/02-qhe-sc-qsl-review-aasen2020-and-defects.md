---
id: "qsl-sc-review-aasen2020-and-defects"
topic_code: "KSL-SC-103"
track_id: "qsl-superconductor"
title: "Chiral Edges, Interferometry & Line Defects"
subtitle: "Quantum Hall, chiral $p+\\mathrm{i}p$, and Kitaev edge states; Aasen et al. (2020) electrical interferometry; and Freitas & Pereira (2022) gapless line-defect modes"
order: 30
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-guided-mini-course"
sequence_title: "Spin Liquid–Superconductor Mini-Course"
sequence_index: 3
sequence_total: 4
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: "qsl-sc-course-part2-superconducting-vortices-and-proximity"
conventions: "Natural units $\\hbar = k_B = 1$. Chiral central charge $c_-$ enters the quantized thermal Hall conductance $\\kappa_{xy}/T = c_-(\\pi^2 k_B^2 / 3h)$. For the Freitas & Pereira (PRB 2022) line-defect bridge on a honeycomb strip of width $L_y = 40$, $H_{\\mathrm{eff}} = -K\\sum\\sigma_i^a\\sigma_j^a - \\tilde{K}\\sum\\sigma_i^z\\sigma_j^z - h_z\\sum\\sigma_j^z + H_\\kappa$ with $K = -K_{\\mathrm{Pauli}} = +1$, field $\\mathbf{h} \\parallel [111]$, $|\\kappa_{\\mathrm{Freitas}}| = |h_x h_y h_z|/K^2 = 2|\\kappa_{\\mathrm{Pauli}}|$, and self-consistent bond amplitudes $(\\chi_b, \\chi_c)$."
tags:
  - "kitaev-model"
  - "quantum-hall"
  - "superconductivity"
  - "line-defects"
  - "interferometry"
  - "nmr"
keywords:
  - "chiral central charge ladder"
  - "Aasen 2020 electrical probes"
  - "Ising anyon tunneling envelope"
  - "tricritical Ising universality"
  - "line defect gapless Majorana modes"
  - "T^3 NMR spin-lattice relaxation"
related_modules:
  - "qsl-sc-course-part2-superconducting-vortices-and-proximity"
  - "qsl-sc-side-by-side-layers"
  - "qsl-sc-problem-statement-and-geometries"
source_links:
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Read & Green, Phys. Rev. B 61, 10267 (2000)"
    url: "https://arxiv.org/abs/cond-mat/9906453"
  - label: "Burnell, Annu. Rev. Condens. Matter Phys. 9, 307 (2018)"
    url: "https://arxiv.org/abs/1706.04940"
  - label: "Aasen et al., Phys. Rev. X 10, 031014 (2020)"
    url: "https://arxiv.org/abs/2002.01944"
  - label: "Kishony & Berg, Phys. Rev. B 104, 235118 (2021)"
    url: "https://arxiv.org/abs/2108.07722"
  - label: "Freitas & Pereira, Phys. Rev. B 105, L041104 (2022)"
    url: "https://arxiv.org/abs/2108.04320"
figures:
  - src: "../../assets/img/seminars/cover-kslsc-heterostructure-vortices.svg"
    alt: "Minimalist warm-vellum triptych showing a honeycomb spin-liquid layer coupled via dashed plum tunneling lines to an upper superconducting slab, a plum Abrikosov vortex phase spiral over a crimson zero-mode core, and counterpropagating chiral edges bridged by a dashed line defect."
    caption: "Heterostructure interfaces, vortices, and line defects: at left, a bond-colored Kitaev honeycomb layer couples via vertical dashed plum tunneling links to a soft-plum superconducting slab above; at center, curved plum phase-winding arrows surround a crimson Majorana zero-mode core pinned over a honeycomb plaquette; at right, opposing cobalt and plum chiral edge streams meet across a dashed charcoal line-defect bridge anchored by an ochre scattering junction."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qs-m2-qhe-sc-qsl-and-line-defect-bridge.png"
    alt: "Three-panel figure showing (a) Aasen et al. (2020) exact Ising-anyon tunneling envelope g(u) and chiral edge ladder across QHE, p+ip SC, and Kitaev QSL, (b) Freitas and Pereira (2022) critical line-defect coupling magnitudes |K_c^+(h)| vs |K_c^-(h)| separating gapless counterpropagating modes from the gapped regime, and (c) exact quadrature verification of 1/T1 proportional to T^3 NMR relaxation."
    caption: "Chiral topological edges, Aasen et al. (2020) interferometry, and 1D line defects: (a) Aasen Ising-anyon tunneling envelope $g(u)$ matching small-$u$ ($\\frac{\\pi}{4}u$) and large-$u$ ($1 - \\cos(u)/u$) asymptotics alongside the chiral edge ladder ($c_- = 1, \\frac{1}{2}, \\frac{1}{2}$; swapping upper/lower half-planes reverses the lateral $\\gamma_L \\leftrightarrow \\gamma_R$ assignment, fixed here to $\\gamma_L$ on KSL and $\\gamma_R$ on SC to match KSL-SC-104); (b) magnitudes of the ferromagnetic ($\\tilde{K}_c^+ > 0$) and antiferromagnetic ($\\tilde{K}_c^- < 0$) critical defect couplings plotted on a shared unsigned axis along $[111]$ ($+0.151$ vs. $-0.173$ at $|\\mathbf{h}| = 0.8|K|$); (c) numerical quadrature confirming the Sommerfeld $1/T_1 \\propto T^3$ NMR law along the gapless defect to relative error $< 10^{-8}$."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Connects quantum Hall, chiral $p+\\mathrm{i}p$ superconductor, and Kitaev spin-liquid chiral edges via the thermal Hall ladder, reviews Aasen et al. (2020) electrical anyon interferometry and 1D fermion condensation, and establishes the gapless line-defect bridge with $1/T_1 \\propto T^3$ NMR relaxation."
glossary_terms:
  - "kitaev-honeycomb-model"
  - "majorana-clifford"
  - "z2-vison"
  - "low-energy-projection"
  - "chern-topology-sixteenfold-way"
---

Integer quantum Hall ($\mathrm{IQH}$) bars, chiral $p+\mathrm{i}p$ superconductors, and non-Abelian Kitaev spin liquids ($\mathrm{KSL}$) belong to entirely different microscopic families—semiconductor electron gases, paired Fermi liquids, and Mott insulators—yet all three support quantized thermal Hall transport $\kappa_{xy}/T = c_-\,\frac{\pi^2 k_B^2}{3 h}$ governed by the same $(1+1)\mathrm{D}$ chiral Majorana edge conformal field theory. Bridging these three edge platforms explains how Aasen et al. (2020) proposed electrical anyon interferometry and 1D fermion condensation, and connects directly to Freitas and Pereira (2022) on counterpropagating line-defect modes inside a single Kitaev crystal.

## 1. The chiral edge ladder: QHE, chiral superconductors, and Kitaev QSLs {#chiral-ladder}

Cutting a gapped 2D topological phase exposes gapless modes propagating unidirectionally around its perimeter, characterized by the topological **chiral central charge** $c_- = c_R - c_L \in \frac{1}{2}\mathbb{Z}$ (Read and Green 2000; Kitaev 2006) (KSL-SC-103-F02a):

| Topological Phase | Bulk Excitations | Chiral Edge Mode | Chiral Central Charge $c_-$ | Charge & Electrical Coupling |
| --- | --- | --- | --- | --- |
| **Integer QHE ($\nu = 1$)** | Gapped electrons | $1$ complex chiral Dirac fermion $= 2$ chiral Majoranas | $1$ | Carries charge $e$; couples directly to voltage and Hall bars |
| **Chiral $p+\mathrm{i}p$ Superconductor** | Bogoliubov quasiparticles + $hc/2e$ vortices (MZMs) | $1$ neutral chiral Bogoliubov–Majorana mode | $1/2$ | Electrically neutral quasiparticles inside a charged electron bath (Andreev / Josephson access) |
| **Non-Abelian Kitaev QSL** | Emergent Majorana $\psi$ + $\mathbb{Z}_2$ vison $\sigma$ (MZMs) | $1$ emergent chiral Majorana mode | $1/2$ | Strictly neutral Mott insulator; zero direct charge current |

A complex IQH edge fermion splits algebraically into two real Majoranas, $\psi_{\mathrm{IQH}} = (\gamma_1 + \mathrm{i}\gamma_2)/\sqrt{2}$ ($c_- = \frac{1}{2} + \frac{1}{2} = 1$). Both a chiral $p + \mathrm{i}p$ superconductor and a non-Abelian Kitaev spin liquid realize a single half-integer chiral Majorana mode ($|c_-| = \frac{1}{2}$, with sign $c_- = \pm\frac{1}{2}\operatorname{sgn}(\kappa)$ fixed by the cyclic three-spin orientation)—the superconductor through paired electrons, and the spin liquid through fractionalized spins coupled to a dynamical $\mathbb{Z}_2$ gauge field.

<details class="tufte-sidenote" id="sn-kslsc103-chern" markdown="1">
<summary>Wiki · Majorana Chern topology &amp; 16-fold way</summary>

Each bulk Chern number $\nu \in \mathbb{Z}$ fixes $c_- = \nu/2$ and the chiral edge multiplicity; placing two matching $|c_-| = \frac{1}{2}$ sheets edge-to-edge pairs opposite chiralities $(\gamma_R, \gamma_L)$ along the 1D seam. <span class="glossary-wiki-planned" data-glossary-term="chern-topology-sixteenfold-way" data-wiki-slug="chern-topology-sixteenfold-way">Concept Wiki note planned</span>

</details>

## 2. Electrical probes of Ising anyons: Aasen et al. (PRX 2020) {#aasen-2020}

Aasen et al. (2020) introduced two complementary mechanisms converting neutral bulk visons inside a Kitaev magnet into measurable electrical signals (KSL-SC-103-F02a):

1. **Interferometry and the Ising-anyon tunneling envelope $g(u)$ (`[Exact CFT edge correlation]`):** Placing electrical contacts or superconducting/QH bridges across a Kitaev island builds a Fabry–Pérot interferometer whose conductance visibility tracks the bulk vison parity inside the loop. Defining the dimensionless scaling variable $u \equiv \frac{\pi T\,\Delta x}{\hbar v}$ (proportional to temperature $T$ and interferometer path difference $\Delta x$ divided by the chiral edge velocity $v$), integrating over finite-temperature edge correlators gives the universal envelope $g(u)$ (Aasen et al. 2020, Eq. 48):

$$
g(u) \;\simeq\;
\begin{cases}
\dfrac{\pi}{4}\,u, & u \ll 1, \\[8pt]
1 - \dfrac{\cos u}{u}, & u \gg 1.
\end{cases}
$$

2. **1D fermion condensation along a counterpropagating interface (`[Exact RG + DMRG literature]`):** Placing a chiral Kitaev edge ($\gamma_L$, velocity $v_L$) beside an oppositely propagating chiral superconductor edge ($\gamma_R$, velocity $v_R$) yields a 1D counterpropagating track (note that swapping which sheet occupies the upper vs. lower half-plane exchanges $\gamma_L \leftrightarrow \gamma_R$; assigning $\gamma_R$ to SC and $\gamma_L$ to KSL aligns verbatim with `KSL-SC-104`). Because the two bulks preserve separate $\mathbb{Z}_2$ parities at weak coupling, direct bilinear tunneling $\mathrm{i} m \gamma_R \gamma_L$ is forbidden below the bulk flux gap. The leading local coupling is therefore the **irrelevant dimension-$4$ four-Majorana operator** $\delta H = -\kappa_A \int \mathrm{d}x\,(\gamma_R \partial_x \gamma_R)(\gamma_L \partial_x \gamma_L)$ with scaling dimension $[\kappa_A] = -2$:

$$
\begin{aligned}
H_0 &= \int \mathrm{d}x\,\bigl(-\mathrm{i} v_R \gamma_R \partial_x \gamma_R
  + \mathrm{i} v_L \gamma_L \partial_x \gamma_L\bigr), \\
\delta H &= -\kappa_A \int \mathrm{d}x\,(\gamma_R \partial_x \gamma_R)(\gamma_L \partial_x \gamma_L).
\end{aligned}
$$

Because $\kappa_A$ is irrelevant at weak coupling, the seam remains gapless until $\kappa_A$ exceeds a **finite quantum critical threshold**, above which $\langle\mathrm{i}\gamma_R\gamma_L\rangle \neq 0$ condenses and identifies the emergent KSL Majorana $\psi$ with the physical SC Bogoliubov fermion $f$ (Burnell 2018; Kishony and Berg 2021). In 1D lattice quantum models (Rahmani et al. 2015; O'Brien and Fendley 2018; Aasen et al. 2020), this transition lies in the **supersymmetric tricritical Ising universality class $\mathcal{M}(5,4)$ with $c = 7/10$** ($\nu_{\mathrm{TCI}} = 5/4$, $\beta_{\mathrm{TCI}} = 1/4$). Realizing these interferometric and 1D condensation proposals experimentally remains an active materials frontier requiring clean chiral edge transport above $T \to 0$.

## 3. The line-defect bridge: Freitas and Pereira (PRB 2022) {#line-defect-bridge}

A single chiral Kitaev spin liquid contains an exact internal realization of this $(c_R, c_L) = (\frac{1}{2}, \frac{1}{2})$ kinematics with $v_R = v_L = v$: cutting the crystal along a 1D **structural line defect** of weakened $z$-bonds $\tilde{K}$ separating two halves of identical bulk chirality (KSL-SC-103-F01; Freitas and Pereira 2022). Independently solving the $L_y = 40$ honeycomb strip Hamiltonian verifies three exact and mean-field predictions (KSL-SC-103-F02b–c):

<details class="tufte-sidenote" id="sn-kslsc103-projection" markdown="1">
<summary>Wiki · Low-energy projection &amp; operator realizability</summary>

Projecting local lattice spin operators onto the low-energy chiral edge manifold yields $S_R^z \sim \frac{\mathrm{i}s}{2}\gamma_R\partial_x\gamma_R$ ($\Delta = 2$), showing why symmetry-allowed continuum mass terms fail to materialize microscopically in the weak-defect regime. <a class="glossary-wiki-link" data-glossary-term="low-energy-projection" href="../../notes/feed/low-energy-projection-and-operator-realizability.html">Read Wiki note →</a>

</details>

1. **Exact continuum edge parameters (`[Exact]`):** Along a $z$-cut boundary in a $[111]$ field $\mathbf{h}$ ($\kappa_{\mathrm{Freitas}} = h_x h_y h_z / K^2$), the chiral Majorana edge mode decays into the bulk with penetration length $\xi = 2/\ln 2 = 2.88539$ lattice steps, velocity $v = |\kappa_{\mathrm{Freitas}}| h_z^2 / (K^2 + h_z^2/3)$, and spin-projection amplitude $s = K^2 v / [|h_z|(K^2 + h_z^2/3)]$, mapping $S_R^z \sim \frac{\mathrm{i} s}{2}\gamma_R \partial_x \gamma_R$.
2. **Two-channel mean-field phase boundary $\tilde{K}_c^\pm(h)$ (`[Conditional MF]`):** Decoupling the quartic defect exchange $-\tilde{K}\sum_x \sigma_{x,a}^z \sigma_{x,b}^z$ across matter ($\chi_c$) and gauge ($\chi_b$) channels produces a $2\times 2$ susceptibility matrix $\Gamma$ with $\det\Gamma = \Gamma_{bb}^2 - \Gamma_{bc}\Gamma_{cb} < 0$. The linearized onset $\tilde{K}_c^2 \det\Gamma - \tilde{K}_c \operatorname{tr}\Gamma + 1 = 0$ yields asymmetric ferromagnetic ($\tilde{K}_c^+ > 0$) and antiferromagnetic ($\tilde{K}_c^- < 0$) thresholds because $-h_z(\sigma_{x,a}^z + \sigma_{x,b}^z)$ polarizes both edges in parallel (KSL-SC-103-F02b):

| $[111]$ Field $|\mathbf{h}| / |K|$ | Ferromagnetic Onset $\tilde{K}_c^+ / |K|$ | Antiferromagnetic Onset $\tilde{K}_c^- / |K|$ | Gapless Defect Window |
| --- | --- | --- | --- |
| `0.40` | `+0.0228` | `-0.0234` | $-0.0234 < \tilde{K} < +0.0228$ |
| `0.60` | `+0.0697` | `-0.0747` | $-0.0747 < \tilde{K} < +0.0697$ |
| `0.80` | `+0.1511` | `-0.1730` | $-0.1730 < \tilde{K} < +0.1511$ |
| `1.00` | `+0.2679` | `-0.3365` | $-0.3365 < \tilde{K} < +0.2679$ |

At $|\mathbf{h}| = 0.8|K|$, self-consistent $L_y = 40$ strip solutions remain gapless within finite-strip resolution ($< 10^{-6}|K|$) at $\tilde{K} = 0.08|K| < \tilde{K}_c^+$ and open a hybridized seam gap ($\Delta_{\mathrm{def}} = 0.04345|K|$) at $\tilde{K} = 0.30|K| > \tilde{K}_c^+$.

3. **NMR relaxation signature $1/T_1 \propto T^3$ (`[Exact edge-EFT scaling + quadrature]`):** Inside the gapless phase ($\tilde{K}_c^- < \tilde{K} < \tilde{K}_c^+$), the bulk remains exponentially gapped while defect spins $S_z \propto \gamma \partial_x \gamma$ (scaling dimension $\Delta = 2$) yield $1/T_1 \propto T^{2\Delta - 1} = T^3$ (Freitas and Pereira 2022, Eq. 61):

$$
\begin{aligned}
\frac{1}{T_1} \;\propto\; S(\omega_0, T)
&= \frac{s^2}{12\,v^4}\Bigl(\omega_0^2\,T + 4\pi^2 T^3\Bigr) \\
&\xrightarrow{T \gg \omega_0}\; \frac{\pi^2 s^2}{3\,v^4}\,T^3.
\end{aligned}
$$

Direct numerical quadrature across $T \in [5\times 10^{-4}, 8\times 10^{-3}]|K|$ matches this analytical Sommerfeld $T^3$ asymptote to relative error $8.80 \times 10^{-9}$ (KSL-SC-103-F02c).

<div class="seminar-callout callout-navy">
<p><strong>Continuation:</strong> Replacing one KSL half with a chiral superconductor preserves this exact 1D edge kinematics while introducing strong velocity mismatch ($v_{\mathrm{SC}} \gg v_{\mathrm{KSL}}$) and physical electronic readout in <a href="qsl-sc-side-by-side-layers.html">KSL-SC-104: Lateral Spin Liquid–Superconductor Junctions</a>.</p>
</div>

## 4. References {#references}

- [Read, N., and Green, D. (2000), *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B **61**, 10267–10297](https://arxiv.org/abs/cond-mat/9906453).
- [Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111](https://arxiv.org/abs/cond-mat/0506438).
- [Rahmani, A., Zhu, X., Franz, M., and Affleck, I. (2015), *Emergent supersymmetry from strongly interacting Majorana zero modes*, Phys. Rev. Lett. **115**, 166401](https://arxiv.org/abs/1504.05192).
- [O'Brien, E., and Fendley, P. (2018), *Lattice supersymmetry and order-disorder coexistence in the tricritical Ising model*, Phys. Rev. Lett. **120**, 206403](https://arxiv.org/abs/1712.06662).
- [Burnell, F. J. (2018), *Anyon condensation and its applications*, Annu. Rev. Condens. Matter Phys. **9**, 307–327](https://arxiv.org/abs/1706.04940).
- [Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014](https://arxiv.org/abs/2002.01944).
- [Kishony, G., and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118](https://arxiv.org/abs/2108.07722).
- [Freitas, L. R. D., and Pereira, R. G. (2022), *Gapless excitations in non-Abelian Kitaev spin liquids with line defects*, Phys. Rev. B **105**, L041104](https://arxiv.org/abs/2108.04320).
