---
id: "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
topic_code: "KSL-SC-203"
track_id: "qsl-superconductor"
title: "Solvable Quartet Bilayer & Vorticity"
subtitle: "$\\mathrm{Cl}(6) \\cong \\mathfrak{su}(4)$ multipole splitting, conserved static bond fluxes, odd-frequency triplet pairing, static see-saw ultra-locality, and gauge-invariant vorticity measures"
order: 80
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-research-deep-dives"
sequence_title: "Bilayer Probes & Solvable Quartet Models"
sequence_index: 3
sequence_total: 4
evidence_status: "expository-synthesis"
revised_at: "2026-12-09"
prerequisites: "qsl-sc-bilayer-with-vortices"
conventions: "Natural units $\\hbar = k_B = 1$. Quartet site $\\mathrm{Cl}(6)$ Majoranas $(\\eta_j^x,\\eta_j^y,\\eta_j^z;\\theta_j^x,\\theta_j^y,\\theta_j^z)$ with $D_j = +\\mathrm{i}\\eta_j^x\\eta_j^y\\eta_j^z\\theta_j^x\\theta_j^y\\theta_j^z = +1$, bond fluxes $\\hat{u}_{\\langle jl\\rangle_\\gamma} = -\\mathrm{i}\\eta_j^\\gamma\\eta_l^\\gamma$ (opposite $A\\to B$ sign to spin-$1/2$ $\\hat{u}_{\\langle ij\\rangle_a} = +\\mathrm{i}\\gamma_i^a\\gamma_j^a$), local Kondo stitch $\\hat{v}_j(\\varphi_j) = -\\mathrm{i}\\tilde{\\zeta}_j(\\varphi_j)\\theta_j^z$, and operator/BdG/literature energy dictionary $e_n = \\frac{1}{2}\\varepsilon_n = 2e_n^{\\mathrm{lit}}$."
tags:
  - "quadrupolar-spin-liquid"
  - "octupolar-kondo"
  - "odd-frequency-pairing"
  - "vorticity"
  - "seminar-course"
keywords:
  - "Cl(6) Majorana algebra"
  - "exact conserved flux"
  - "odd-frequency superconductivity"
  - "see-saw ultra-locality"
  - "Yang ODLRO 2-RDM"
related_modules:
  - "qsl-sc-bilayer-with-vortices"
  - "qsl-sc-course-part5-electron-detection-and-host-parity"
  - "spin-three-halves-integrability-and-qsl"
source_links:
  - label: "de Farias, de Carvalho, Miranda & Pereira, Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Natori, Andrade & Pereira, Phys. Rev. B 98, 195113 (2018)"
    url: "https://arxiv.org/abs/1802.00044"
  - label: "Natori, Daghofer & Pereira, Phys. Rev. B 96, 125109 (2017)"
    url: "https://arxiv.org/abs/1704.06134"
  - label: "Yang, Rev. Mod. Phys. 34, 694 (1962)"
    url: "https://doi.org/10.1103/RevModPhys.34.694"
figures:
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig12b-single-site.svg"
    alt: "Single-site Majorana role decomposition separating the six quartet Majoranas and four electron Majoranas in the integrable bilayer."
    caption: "Single-site Majorana roles in the integrable $j_{\\mathrm{eff}} = 3/2$ bilayer: (a) on each quartet site, $\\eta_j^{x,y,z}$ form static bond dimers untouched by superconductivity while $\\theta_j^{y,x,z}$ provide the itinerant band, local bridge, and static stitch $\\hat{v}_j$; (b) on each SC site, $(\\zeta_j^1,\\zeta_j^2)$ rotate by $\\varphi_j$ into $\\tilde{\\zeta}_j$ and $\\zeta_{\\perp,j}$, while $(\\zeta_j^3,\\zeta_j^4)$ gap out."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig12-quartet-graph.svg"
    alt: "Ten-Majorana coupling graph for the solvable quartet bilayer showing decoupled static bond dimers."
    caption: "Ten-Majorana coupling graph preserving exact static $\\mathbb{Z}_2$ fluxes at finite Kondo coupling: bond Majoranas $\\eta_j^{x,y,z}$ isolate into static honeycomb dimers $\\hat{u}_{\\langle jl\\rangle_\\gamma} = -\\mathrm{i}\\eta_j^\\gamma\\eta_l^\\gamma$, while the superconducting Kondo term couples only to the disjoint $\\theta$-matter sector."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig22-vorticity.svg"
    alt: "Four primary gauge-invariant numerical vorticity diagnostics (Z2 plaquette flux, Peierls link winding, fixed-gauge Jacobian, and Yang ODLRO 2-RDM) accompanied by the fifth guarded-shell azimuthal harmonic filter P_m."
    caption: "Four primary gauge-invariant vorticity diagnostics—$\\mathbb{Z}_2$ plaquette fluxes, lattice Peierls link windings ($L > 2|m_v|$), fixed-gauge Jacobians, and guarded-shell Yang ODLRO conjugate winding $\\phi_0^*$—paired with the fifth fixed-gauge azimuthal harmonic filter $P_m$ separating bulk $s$-wave ($m=+1$) from core odd-frequency triplet ($m=0$) pairing."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Shows how replacing a dipolar spin-1/2 Kitaev layer with a six-Majorana spin-3/2 quartet restores exact static flux conservation at finite Kondo coupling, generating odd-frequency spin-triplet pairing, static see-saw ultra-locality, and unambiguous vorticity diagnostics."
glossary_terms:
  - "gamma8-quartet"
  - "spin-three-halves-clifford-dynkin"
  - "octupolar-kondo"
  - "z2-vison"
  - "majorana-clifford"
  - "schrieffer-wolff"
  - "gutzwiller-projection"
  - "kitaev-honeycomb-model"
---

Because dipolar Kondo exchange flips Kitaev plaquette fluxes dynamically (`KSL-SC-102`), disentangling intrinsic topological mechanisms from flux-melting mean-field approximations requires an **exactly solvable reference bilayer**. Replacing the four-Majorana spin-$1/2$ layer with a six-Majorana $j_{\mathrm{eff}} = 3/2$ quadrupolar–octupolar quartet splits $\mathrm{Cl}(6) \cong \mathfrak{so}(6) \cong \mathfrak{su}(4)$ into disjoint bond and Kondo sectors, preserving exact static $\mathbb{Z}_2$ fluxes at finite $J_K$ while enabling unambiguous numerical vorticity benchmarks.

<div class="seminar-callout callout-navy">
<p><strong>Visual Companion Deck:</strong> <a href="../../assets/decks/qsl-sc-projector/index.html">Open the 21-slide Visual &amp; Supporting Material Projector Deck</a> for single-site roles, the 10-Majorana coupling graph, $6N \times 6N$ block diagonalization schematics, odd-frequency Bloch bands, Equation Sheet 3, and five vorticity diagnostics.</p>
</div>

## 1. $\mathrm{Cl}(6) \cong \mathfrak{so}(6) \cong \mathfrak{su}(4)$: decoupling bonds from Kondo matter {#cl6-algebra}

Six anticommuting Majoranas per site ($\eta_j^{x,y,z}$ and $\theta_j^{x,y,z}$) generate the $2^3 = 8$-dimensional irreducible spinor module ($\mathbf{8}$) of $\mathrm{Cl}(6)$, and their $\binom{6}{2} = 15$ quadratic bilinears close into $\mathfrak{so}(6) \cong \mathfrak{su}(4)$ ($\mathbf{15} = 3_{\text{dipole}} \oplus 5_{\text{quadrupole}} \oplus 7_{\text{octupole}}$ in $\mathrm{SU}(2)$ multipole rank). Imposing the chiral parity constraint $D_j = +\mathrm{i}\eta_j^x\eta_j^y\eta_j^z\theta_j^x\theta_j^y\theta_j^z = +1$ splits $\mathbf{8} = \mathbf{4} \oplus \bar{\mathbf{4}}$ and projects out the exact $4$-dimensional quartet $\mathbf{4}$, restricting $\mathfrak{so}(6)$ to the block-diagonal subgroup $\mathfrak{so}(3)_\eta \oplus \mathfrak{so}(3)_\theta$:

$$
\begin{aligned}
\mathbf{15} &= (\mathbf{3},\mathbf{1})_{\eta\eta}
  \oplus (\mathbf{1},\mathbf{3})_{\theta\theta}
  \oplus (\mathbf{3},\mathbf{3})_{\eta\theta}.
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-kslsc203-clifford" markdown="1">
<summary>Wiki · Spin-$3/2$ $\mathrm{Cl}(5,0)$ quadrupoles &amp; integrability box</summary>

The unique six-Majorana embedding of a $j_{\mathrm{eff}} = 3/2$ quartet splits its $15$ multipole generators into bond-diagonal commutants, matter bilinears, and mixed terms without sacrificing exact static flux conservation. <span class="glossary-wiki-planned" data-glossary-term="spin-three-halves-clifford-dynkin" data-wiki-slug="spin-three-halves-clifford-and-dynkin">Concept Wiki note planned</span>

</details>

<details class="tufte-sidenote" id="sn-kslsc203-gamma8" markdown="1">
<summary>Wiki · Octahedral $\Gamma_8^+$ quartets &amp; multipoles</summary>

In $t_{2g}^1$ octahedral ions, spin and orbital dipoles cancel inside the fourfold $\Gamma_8^+$ ground quartet, leaving active electric quadrupoles and magnetic octupoles. <span class="glossary-wiki-planned" data-glossary-term="gamma8-quartet" data-wiki-slug="octahedral-gamma8-quartets-and-multipoles">Concept Wiki note planned</span>

</details>

That branching places the Kramers pseudospin $\mathbf{s}_j$ and the physical plaquette flux strictly inside the $(\mathbf{3},\mathbf{1})_{\eta\eta}$ bond sector,

$$
\begin{aligned}
W_p &\equiv \prod_{\langle jl\rangle_\gamma\in\partial p}(-\mathrm{i}\eta_j^\gamma\eta_l^\gamma) \\
    &= +2^6\,s_1^z s_2^y s_3^x s_4^z s_5^y s_6^x = (-1)^{m_p} \in \{+1,-1\},
\end{aligned}
$$

for bond edges $(1,2)_x,(3,2)_z,(3,4)_y,(5,4)_x,(5,6)_z,(1,6)_y$, while keeping the cubic crystal-field quadrupole $O_j^{3z^2-r^2}$ and octupolar Kondo moment $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$ purely inside the disjoint $(\mathbf{1},\mathbf{3})_{\theta\theta}$ matter ideal!

Pairing the quartet with four superconducting Majoranas ($\psi_{j\uparrow} = \frac{1}{2}(\zeta_j^1 + \mathrm{i}\zeta_j^3)$, $\psi_{j\downarrow} = \frac{1}{2}(\zeta_j^2 + \mathrm{i}\zeta_j^4)$) in $\Psi_{q,j}$ yields the ten-Majorana integrable bilayer (KSL-SC-203-F01, KSL-SC-203-F02; de Farias et al. 2020, `[Exact solvable benchmark]`):

$$
\begin{aligned}
H_s &= \mathrm{i}\sum_{\langle jl\rangle_\gamma} K_\gamma\,\hat{u}_{\langle jl\rangle_\gamma}\,\theta_j^y\theta_l^y
  + \mathrm{i}\lambda\sum_j \theta_j^x\theta_j^y, \\
H_K &= J_K\sum_j \bigl(-\mathrm{i}\zeta_j^1\zeta_j^2\bigr)T_j^{xyz}
  = \mathrm{i}J_K\sum_j \hat{v}_j(\varphi_j)\,\zeta_{\perp,j}(\varphi_j)\,\theta_j^x.
\end{aligned}
$$

Because $T_j^{xyz}$ never touches $\eta_j^\gamma$, every static bond variable $\hat{u}_{\langle jl\rangle_\gamma} = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$ (note the minus-sign convention relative to spin-$1/2$ $\hat{u}_{\langle ij\rangle_a} = +\mathrm{i}\gamma_i^a\gamma_j^a$ in `KSL-SC-101`–`102`) commutes identically with $H_{\mathrm{tot}}$ for arbitrary vortex textures, while the local stitch $\hat{v}_j(\varphi_j) = -\mathrm{i}\tilde{\zeta}_j(\varphi_j)\theta_j^z$ obeys $\{D_j, \hat{v}_j\} = 0$ and satisfies the **Isometric Projection Theorem** $Q_{u,v}\mathcal{P}Q_{u,v} = 2^{-2N}Q_{u,v}$ (zero projection loss). Microscopic $d^1$ superexchange analyses—separating fcc double-perovskite $j_{\mathrm{eff}} = 3/2$ spin liquids (Natori, Daghofer, and Pereira 2017) from tricoordinated edge-sharing $d^1$ spin–orbital liquids (Natori, Andrade, and Pereira 2018)—caution that normal multipole couplings enter at $\mathcal{O}(v_0^2/\Delta_{\mathrm{ct}})$ while the pure $-\rho^y$ anomalous Kondo vertex is higher-order (`MIC-103`–`MIC-104`), anchoring this model strictly as an exact theoretical benchmark.

<details class="tufte-sidenote" id="sn-kslsc203-sw" markdown="1">
<summary>Wiki · Schrieffer–Wolff perturbation theory</summary>

Microscopic $d^1$ Schrieffer–Wolff projections show why the fine-tuned octupolar $-\rho^y$ Kondo vertex is a clean solvable reference rather than the leading order-$v_0^2/\Delta_{\mathrm{ct}}$ microscopic coupling. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

## 2. Exact block diagonalization, energy conventions, and see-saw ultra-locality {#diag-seesaw}

Fixing $\{\hat{u}_{jl}, \hat{v}_j(\varphi_j)\}$ and gapping $(\zeta_j^3,\zeta_j^4)$ collapses the $16^{2N}$-dimensional Hilbert space ($N$ unit cells) to a $6N \times 6N$ canonical skew-symmetric problem $H_{\mathrm{op}} = \frac{\mathrm{i}}{4}\Gamma^T A_{6N}\Gamma$, where single-particle and operator conventions relate via

$$
\begin{aligned}
e_n\bigl(\mathcal{H}_{6N} = \tfrac{\mathrm{i}}{2}A_{6N}\bigr)
  &= \frac{1}{2}\varepsilon_n(\mathrm{i}A_{6N}) = 2e_n^{\mathrm{lit}}, \\
E_0^{\mathrm{op}} &= -\frac{1}{2}\sum_{n=1}^{3N}\varepsilon_n.
\end{aligned}
$$

Inside each uniform chiral sector, eliminating the QSL modes $(\theta^x, \theta^y)$ via exact Schur complement generates **dynamical odd-frequency spin-triplet pairing** on sublattices $AA$,

$$
\begin{aligned}
\Delta_{AA}^{\mathrm{SC,F}}(\mathbf{k},\mathrm{i}\omega_n)
  &= +\frac{J_K^2}{2}\,
    \frac{\omega_n\bigl(\omega_n^2 + |g(\mathbf{k})|^2 + \lambda^2\bigr)}
      {(\omega_n^2+\lambda^2)^2 + |g(\mathbf{k})|^2\omega_n^2}\,\sigma^+,
\end{aligned}
$$

where $g(\mathbf{k}) = \sum_{\gamma\in\{x,y,z\}} K_\gamma e^{\mathrm{i}\mathbf{k}\cdot\boldsymbol{\delta}_\gamma}$ is the honeycomb nearest-neighbor Majorana structure factor ($\boldsymbol{\delta}_\gamma$ bond vectors) and $\sigma^+ = \frac{1}{2}(\sigma^x + \mathrm{i}\sigma^y)$ denotes the $S_z = +1$ spin-triplet pairing matrix in spin space. Meanwhile, inverting the static $\omega = 0$ Green's function exposes **static see-saw ultra-locality** (`[Exact theorem]`):

<details class="tufte-sidenote" id="sn-kslsc203-oddfreq" markdown="1">
<summary>Wiki · Octupolar Kondo &amp; odd-frequency pairing</summary>

The time-reversal-odd octupolar moment $T_j^{xyz}$ induces intra-sublattice odd-frequency spin-triplet pairing $F(-\mathrm{i}\omega_n) = -F(\mathrm{i}\omega_n)$ with strictly zero local magnetic dipole moment. <span class="glossary-wiki-planned" data-glossary-term="octupolar-kondo" data-wiki-slug="octupolar-kondo-and-odd-frequency-pairing">Concept Wiki note planned</span>

</details>

$$
\begin{aligned}
\mathcal{G}(0) &= -\begin{pmatrix} 0 & \lambda\mathbf{1} \\ \lambda\mathbf{1} & H_y[\hat{u}] \end{pmatrix}^{-1}
  = \begin{pmatrix} \lambda^{-2} H_y[\hat{u}] & -\lambda^{-1}\mathbf{1} \\ -\lambda^{-1}\mathbf{1} & \mathbf{0} \end{pmatrix} \\
&\Longrightarrow\quad
  \mathcal{G}_{\theta^y\theta^y}(\mathrm{i}0) \equiv \mathbf{0}, \qquad
  \chi_{T^{xyz}}(j,l;\mathrm{i}\Omega_m) \propto \delta_{jl}.
\end{aligned}
$$

Thus, around a static vortex in a dispersive superconductor, the QSL mediates zero long-range static Yukawa tail at $\kappa = 0$: any spatial core halo on the scale of $\xi_{\mathrm{SC}}$ comes from the superconductor's own Caroli–de Gennes–Matricon states.

## 3. Four gauge-invariant vorticity measures and the harmonic filter $P_m$ {#vorticity-measures}

To extract superconducting and gauge vorticity unambiguously in lattice wavefunctions without branch-cut artifacts, four primary vorticity diagnostics (items 1–4) pair with a fifth fixed-gauge azimuthal harmonic filter $P_m$ (item 5) resolving competing pairing harmonics on a guarded shell (KSL-SC-203-F03, `[Exact numerical diagnostics]`):

1. **Kitaev $\mathbb{Z}_2$ plaquette flux:** $m_p = \frac{1}{2}(1 - W_p) \in \{0,1\}$ (or expectation $m_p^{\mathrm{eff}} = \frac{1}{2}(1 - \langle W_p\rangle)$ in flux-mixed states).
2. **Lattice Peierls link winding:** $m_v(\mathcal{C}) = \frac{1}{2\pi}\sum_{\mathcal{C}}\operatorname{Arg}(\Delta_{k_r}^* e^{-\mathrm{i}A_{k_r,k_{r+1}}}\Delta_{k_{r+1}}) + \frac{\Phi_{\mathcal{C}}}{\Phi_0} \in \mathbb{Z}$, exact for uniform zero-flux winding whenever loop perimeter $L > 2|m_v|$.
3. **Smooth continuum Jacobian:** In a fixed smooth gauge, $\omega_{\mathrm{vort}}(\mathbf{r}) = \frac{1}{\pi\Delta_0^2}(\partial_x\Delta_1\partial_y\Delta_2 - \partial_y\Delta_1\partial_x\Delta_2)$ integrates smoothly through the $\Delta(0)=0$ core to $m_v \in \mathbb{Z}$ with zero branch cuts.
4. **Many-body Yang ODLRO 2-RDM ($m_{\mathrm{ODLRO}}$):** Because single-particle hopping loops collapse to non-negative projector products, many-body pairing vorticity is extracted from the leading eigenvector $\phi_0(j)$ of $C_{\mathrm{pair}}(i,j) = \langle \psi_{i\uparrow}^\dagger \psi_{i\downarrow}^\dagger \psi_{j\downarrow}\psi_{j\uparrow}\rangle$ on a guarded shell $r > \xi_{\mathrm{SC}}$ ($L > 2|m|$) by winding its **conjugate** $\phi_0^*(j)$ plus $\Phi_{\mathcal{C}}/\Phi_0$ (Yang 1962).
5. **Azimuthal harmonic filter ($P_m$):** On a uniform fixed-gauge ring, $P_m[F] = \frac{|\sum_j e^{-\mathrm{i}m\theta_j}F_j|^2}{N_{\mathrm{shell}}\sum_j|F_j|^2}$ separates bulk $s$-wave singlet condensation ($m=+1$) from core-induced $m=0$ odd-frequency spin-triplet pairing.

## 4. References {#references}

- [Yang, C. N. (1962), *Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors*, Rev. Mod. Phys. **34**, 694–704](https://doi.org/10.1103/RevModPhys.34.694).
- [Natori, W. M. H., Daghofer, M., and Pereira, R. G. (2017), *Dynamics of a $j = 3/2$ quantum spin liquid* (fcc double perovskites), Phys. Rev. B **96**, 125109](https://arxiv.org/abs/1704.06134).
- [Natori, W. M. H., Andrade, E. C., and Pereira, R. G. (2018), *$\mathrm{SU}(4)$-symmetric spin-orbital liquids on the hyperhoneycomb lattice* (tricoordinated edge-sharing $d^1$ superexchange), Phys. Rev. B **98**, 195113](https://arxiv.org/abs/1802.00044).
- [de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110](https://arxiv.org/abs/2003.13790).
