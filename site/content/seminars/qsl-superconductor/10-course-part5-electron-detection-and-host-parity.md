---
id: "qsl-sc-course-part5-electron-detection-and-host-parity"
topic_code: "KSL-SC-204"
track_id: "qsl-superconductor"
title: "Vortex Detection & Host Parity"
subtitle: "Cylindrical continuum $(1, \\pm 1)$ branch-cut cancellation, $r^{-1/2}$-cusp overlap, three-mode matrix $A$ Lehmann bound, and class-D $\\mathbb{Z}_2$ superconductor host selection"
order: 90
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-research-deep-dives"
sequence_title: "Bilayer Probes & Solvable Quartet Models"
sequence_index: 4
sequence_total: 4
evidence_status: "expository-synthesis"
revised_at: "2026-12-09"
prerequisites: "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
conventions: "Natural units $\\hbar = k_B = 1$. Bare $s$-wave CdGM minigap $E_c \\equiv |E_{\\pm 1/2}^{\\mathrm{CdGM}}| > 0$; complex lowest-level overlap $g = a + \\mathrm{i}b \\in \\mathbb{C}$ ($|g|=\\sqrt{a^2+b^2}$); BdG single-particle matrix $\\mathcal{H} = \\mathrm{i}A$ versus many-body Hamiltonian $H = \\frac{\\mathrm{i}}{4}\\Gamma^T A\\Gamma$. Physical observables require gauge projection $\\mathcal{P} = \\prod_j (\\mathbf{1}+D_j)/2$."
tags:
  - "majorana-zero-modes"
  - "stm-spectroscopy"
  - "continuum-eft"
  - "topological-classification"
  - "seminar-course"
keywords:
  - "three-mode matrix A"
  - "cylindrical continuum EFT"
  - "half-electron Lehmann bound"
  - "superconductor host parity"
  - "CdGM vortex core"
related_modules:
  - "qsl-sc-course-part4-quartet-solvable-model-and-vorticity"
  - "qsl-sc-bilayer-with-vortices"
  - "qsl-sc-course-part2-superconducting-vortices-and-proximity"
source_links:
  - label: "Jackiw & Rossi, Nucl. Phys. B 190, 681 (1981)"
    url: "https://doi.org/10.1016/0550-3213(81)90044-4"
  - label: "Altland & Zirnbauer, Phys. Rev. B 55, 1142 (1997)"
    url: "https://arxiv.org/abs/cond-mat/9602137"
  - label: "Fu & Kane, Phys. Rev. Lett. 100, 096407 (2008)"
    url: "https://arxiv.org/abs/0707.1692"
  - label: "Law, Lee & Ng, Phys. Rev. Lett. 103, 237001 (2009)"
    url: "https://arxiv.org/abs/0907.1909"
  - label: "Teo & Kane, Phys. Rev. B 82, 115120 (2010)"
    url: "https://arxiv.org/abs/1006.0690"
  - label: "Liu & Baranger, Phys. Rev. B 84, 201308 (2011)"
    url: "https://arxiv.org/abs/1107.4338"
figures:
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig24-continuum-eft.svg"
    alt: "Cylindrical continuum two-layer effective theory illustrating branch-cut cancellation, azimuthal channel selection, and spherical glued-edge geometry."
    caption: "Cylindrical continuum collapse to one lowest CdGM doublet and single-flux spherical geometry: (a–b) co-centered $(1,\\pm 1)$ vortices cancel their antiperiodic $-1$ gauge cuts identically, enforcing $\\delta_{\\mu,\\pm 1/2}$ selection; (c) gluing boundary edges into a sphere $S^2$ eliminates gapless perimeter modes, isolating single-flux core hybridization."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig14-three-mode.svg"
    alt: "Three-mode vortex-core hybridization triangle and spectrum showing exact zero-mode protection versus chiral p+ip splitting."
    caption: "Universal level repulsion and spectral borrowing behind zero-bias tunneling signals in $s$-wave ($N_{\\mathrm{SC}} = 0$) vs. spinless chiral $p+\\mathrm{i}p$ ($N_{\\mathrm{SC}} = 1$) cores: (a) pairing $\\gamma_v$ with the lowest CdGM mode $d_{\\mathrm{core}} = \\frac{1}{2}(\\eta_1+\\mathrm{i}\\eta_2)$ repels $\\pm E_c$ to $\\pm\\Omega$ while pinning one exact zero mode $\\tilde{\\gamma}_0$ with weight $Z_{\\mathrm{tot},d}(0) = \\frac{1}{2}w_{\\mathrm{core}} \\le \\frac{1}{2}$; (b) in chiral $p+\\mathrm{i}p$ ($N_{\\mathrm{SC}} = 1$), even composite parity splits two zero modes to $\\pm|g_{00}|$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Derives how an electrically neutral vison Majorana borrows electronic tunneling weight from a superconducting vortex core via cylindrical continuum EFT and a minimal three-mode matrix, explaining why s-wave and chiral d+id hosts outperform spinless chiral p+ip hosts."
glossary_terms:
  - "mzm-cdgm"
  - "z2-vison"
  - "majorana-clifford"
  - "gutzwiller-projection"
  - "low-energy-projection"
  - "feshbach-schur-resolvent"
  - "jackiw-rebbi-woodbury"
  - "chern-topology-sixteenfold-way"
---

If a chiral Kitaev spin liquid binds a neutral Majorana zero mode $\gamma_v$ to a $\mathbb{Z}_2$ vison behind a Mott charge gap, how does a co-centered $(1,\pm 1)$ superconducting vortex transfer measurable zero-bias tunneling weight onto an ordinary scanning tunneling microscopy ($\mathrm{STM}$) tip? Solving this spectroscopic mechanism connects cylindrical continuum effective field theory, a minimal $3\times 3$ matrix $A$ enforcing the half-electron Lehmann bound, and a sharp class-D $\mathbb{Z}_2$ selection rule governing which superconducting host protects a single zero mode.

<div class="seminar-callout callout-navy">
<p><strong>Visual Companion Deck:</strong> <a href="../../assets/decks/qsl-sc-projector/index.html">Open the 21-slide Visual &amp; Supporting Material Projector Deck</a> for cylindrical continuum $(1,\pm 1)$ branch-cut cancellation, Equation Sheet 4, host-parity tables, and the interactive Matrix $A$ Host-Parity Explorer.</p>
</div>

## 1. Literature context and why a protected zero mode matters {#lit-and-protection}

Isolated Mott visons carry zero electric charge and sit behind the Hubbard gap $U$. Prior literature splits into two streams:

1. **Nanowire–quantum-dot hybridization and Andreev bounds:** Classic class-D works showed that a Majorana zero mode inside a topological nanowire "leaks" into an attached fermionic quantum dot (Flensberg 2010; Liu and Baranger 2011; Vernek et al. 2014), saturating the dot zero-bias spectral weight at half a complex fermion ($Z_{\mathrm{tot},d}(0) \le \frac{1}{2}$), alongside Law, Lee, and Ng's resonant Andreev conductance ($2e^2/h$).
2. **Kitaev electrical probes:** Spin-flip cotunneling and vacancy Kondo probes on bare Kitaev sheets (Pereira and Egger 2020; Udagawa, Takayoshi and Oka 2021; Bauer et al. 2023) access two-vison thresholds or local spinons, while 1D coherent interfaces convert fractionalized modes at edges (Aasen et al. 2020; Kishony and Berg 2021; Freitas and Pereira 2022).

In a stacked 2D QSL–SC vortex composite, generating an exact $E = 0$ parity-protected composite state matters physically for four reasons:

- **Sharp contrast against the bare CdGM minigap:** An isolated $s$-wave vortex satisfies $|E_\mu| \ge E_c = \frac{1}{2}\omega_0 > 0$, leaving zero weight at $\omega = 0$.
- **Non-Abelian Ising braiding and nonlocal encoding:** Unpaired Majoranas obey $\sigma \times \sigma = \mathbf{1} + \psi$ and braid unitarily via $U_{ij} = \exp(\frac{\pi}{4}\gamma_i\gamma_j)$.
- **Elastic subgap Andreev peak:** The zero-bias pole sits strictly below the bulk pairing gap $|\omega| < \Delta_0$.
- **Immunity to parameter drift:** Odd class-D parity cannot split continuously over an open parameter region.

## 2. Cylindrical continuum EFT: branch-cut cancellation and $r^{-1/2}$-cusp protection {#cylindrical-eft}

Why does a two-dimensional bilayer containing infinitely many lattice states collapse cleanly onto one lowest-level matrix problem? Modeling a chiral Kitaev Dirac cone ($\mathcal{H}_D = -\mathrm{i}v_K(\tau^x\partial_x + \tau^y\partial_y) + m_K\tau^z$, with $v_K = \sqrt{3}|K|a$ and $m_K = 6\sqrt{3}\kappa$) carrying an isolated $\pi$-flux vison in singular branch-cut gauge ($\chi(r,\theta+2\pi) = -\chi(r,\theta)$) isolates the unique $l = -\frac{1}{2}$ Jackiw–Rossi zero mode (KSL-SC-204-F01; Jackiw and Rossi 1981, `[Exact continuum Dirac EFT]`):

$$
\begin{aligned}
\Phi_0^{\mathrm{KSL}}(r,\theta) &= \frac{1}{\sqrt{2\pi\xi_K r}}\,e^{-r/\xi_K}
  \begin{pmatrix}
    e^{-\mathrm{i}\theta/2} \\
    \mathrm{i}\operatorname{sgn}(m_K)\,e^{+\mathrm{i}\theta/2}
  \end{pmatrix}, \\
\xi_K &= \frac{v_K}{|m_K|}.
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-kslsc204-jr" markdown="1">
<summary>Wiki · Jackiw–Rebbi defect modes &amp; Woodbury $T$-matrix</summary>

The $r^{-1/2}$ Dirac vortex cusp of $\Phi_0^{\mathrm{KSL}}$ is the 2D Jackiw–Rossi counterpart of 1D Jackiw–Rebbi seam kinks, protecting radial overlap decay as $k_F^{-3/2}$ instead of $k_F^{-3}$. <span class="glossary-wiki-planned" data-glossary-term="jackiw-rebbi-woodbury" data-wiki-slug="jackiw-rebbi-and-woodbury-defect-modes">Concept Wiki note planned</span>

</details>

In the adjacent $s$-wave layer, the singular half-phase gauge $\Phi = e^{\mathrm{i}m_v\theta\rho^z/2}\tilde{\Phi}$ imposes the identical $-1$ cut for odd $m_v = \pm 1$, carrying CdGM eigenstates $\tilde{\Phi}_\mu^{\mathrm{SC}}(r,\theta) = e^{\mathrm{i}\mu\theta}(\tilde{u}_\mu(r),\tilde{v}_\mu(r))^T$ ($\mu\in\mathbb{Z}+\frac{1}{2}$). For a co-centered $(1,\pm 1)$ composite, both $-1$ cuts cancel identically ($\sigma_{\mathrm{str}} = 0$), leaving a single-valued radial vertex $\widetilde{\mathcal{M}}(r)$ whose azimuthal integral enforces an **exact selection rule** (`[Exact]`):

$$
\begin{aligned}
\int_0^{2\pi}\frac{\mathrm{d}\theta}{2\pi}\,e^{-\mathrm{i}\mu\theta}\,e^{\mp\mathrm{i}\theta/2}
  &= \delta_{\mu,\,\mp 1/2} \\
  &\Longrightarrow\quad
  M_\mu \equiv 0 \quad \forall\; |\mu| \ge \frac{3}{2}.
\end{aligned}
$$

Only the lowest doublet $\mu = \pm\frac{1}{2}$ couples to $\gamma_v$ (relaxing on a $C_3$ honeycomb lattice to $\mu \equiv \pm\frac{1}{2}\pmod 3$). Moreover, integrating the vison's singular $r^{-1/2}$ Dirac cusp against the core-peaking $J_0(k_F r)$ Bessel envelope yields a closed-form hypergeometric radial overlap decaying algebraically as $I_0 \sim k_F^{-3/2}$ for $k_F\xi_{\mathrm{SC}} \gg 1$—orders of magnitude slower than the $k_F^{-3}$ decay of a smooth non-cusp core.

## 3. Why the three-mode matrix $A$ appears: borrowed weight and vacuum lowering {#three-mode-matrix}

Without superconducting phase winding, fermion-parity superselection forbids hybridizing an isolated Majorana $\gamma_v$ with the uniform superconductor vacuum. Once an odd vortex traps a finite-energy complex CdGM state $d_{\mathrm{core}} = \frac{1}{2}(\eta_1 + \mathrm{i}\eta_2)$ at minigap $E_c \equiv |E_{\pm 1/2}^{\mathrm{CdGM}}| > 0$, coupling $\gamma_v$ to $d_{\mathrm{core}}$ via complex overlap $g = a + \mathrm{i}b \in \mathbb{C}$ ($|g| = \sqrt{a^2+b^2}$) forms an **odd-dimensional ($3\times 3$)** real skew-symmetric matrix $A$ ($\det A = 0$ identically) on $\Gamma = (\gamma_v, \eta_1, \eta_2)^T$ with $H = \frac{\mathrm{i}}{4}\Gamma^T A\Gamma$ (KSL-SC-204-F02, `[Exact algebra]`):

$$
\begin{aligned}
A &= \begin{pmatrix} 0 & a & b \\ -a & 0 & E_c \\ -b & -E_c & 0 \end{pmatrix}, \qquad
\Omega = \sqrt{E_c^2 + |g|^2}, \\
\mathbf{z}_0 &= \frac{1}{\sqrt{E_c^2+|g|^2}}
  \begin{pmatrix} E_c \\ -b \\ a \end{pmatrix}.
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-kslsc204-cdgm" markdown="1">
<summary>Wiki · Majorana zero modes &amp; CdGM vortex cores</summary>

Skew-symmetric odd-rank algebra ($\det A_{2N_{\mathrm{core}}+1} = 0$) pins one hybridized zero mode $\tilde{\gamma}_0$ while borrowing at most half a complex electron's spectral weight ($Z_{\mathrm{tot},d}(0) \le \frac{1}{2}$) from the CdGM core doublet. <span class="glossary-wiki-planned" data-glossary-term="mzm-cdgm" data-wiki-slug="majorana-zero-modes-and-cdgm-vortex-cores">Concept Wiki note planned</span>

</details>

<details class="tufte-sidenote" id="sn-kslsc204-proj" markdown="1">
<summary>Wiki · Low-energy projection &amp; operator realizability</summary>

Physical STM tips measure projected electron operators $\mathcal{P}\psi_\sigma(\mathbf{r})\mathcal{P}$ inside the physical spin Hilbert space—so in dipolar spin-$1/2$ bilayers the borrowed weight $Z_{\mathrm{tot},d}(0)$ must be verified after $D_j = +1$ projection. <a class="glossary-wiki-link" data-glossary-term="low-energy-projection" href="../../notes/feed/low-energy-projection-and-operator-realizability.html">Read Wiki note →</a>

</details>

Three exact physical results follow immediately:

1. **Protected hybridized zero mode & level repulsion:** $\det(\lambda\mathbf{1}_3 - \mathrm{i}A) = \lambda(\lambda^2 - \Omega^2) = 0$ pins $\tilde{\gamma}_0 = \mathbf{z}_0^T\Gamma$ strictly at zero energy while repelling $\pm E_c \to \pm\Omega$ (lowering local core vacuum energy by $\delta E_{\mathrm{core}} = -\frac{1}{2}(\Omega - E_c) < 0$ inside a fixed parity sector).
2. **Half-electron spectral bound:** Projecting $\tilde{\gamma}_0$ onto $(\eta_1, \eta_2)$ transfers Majorana weight $w_{\mathrm{core}} = \frac{|g|^2}{E_c^2+|g|^2}$ and yields exact zero-bias Lehmann weight $Z_{\mathrm{tot},d}(0) = \frac{1}{2}w_{\mathrm{core}} \le \frac{1}{2}$. An STM tip measures physical electron operators $\psi_\sigma(\mathbf{r})$ weighted by $|\Phi_{\pm 1/2}^{\mathrm{SC}}(\mathbf{r})|^2$—in spin-$1/2$ bilayers, evaluated strictly after physical Gutzwiller projection $\mathcal{P}$.
3. **All-order radial scattering extension:** Including above-gap radial states $\{E_n > 0\}$ within $\mu = \pm\frac{1}{2}$ preserves $E = 0$ identically via Feshbach–Schur complement, $w_{\mathrm{core}} = \frac{S}{1+S}$ with $S = \sum_n \frac{|g_n|^2}{E_n^2}$.

## 4. Superconducting host parity: why $s$-wave and $d+\mathrm{i}d$ beat spinless $p+\mathrm{i}p$ {#host-parity}

With chiral Kitaev terms breaking time reversal and spin rotation symmetry, the bilayer sits in Altland–Zirnbauer class D (Altland and Zirnbauer 1997; Teo and Kane 2010). **Conditional on being inside the condensed $\psi \otimes c_e$ Higgs phase**, pairing $N_{\mathrm{KSL}} = 1$ vison zero mode with an elementary $m_v = \pm 1$ vortex carrying core defect index $N_{\mathrm{SC}}$ (equal to the bulk Majorana Chern parity $\nu_{\mathrm{SC}} \bmod 2$ in bulk-gapped 2D hosts) fixes the protected Majorana count by parity (`[Exact class-D index]`):

$$
N_{\mathrm{MZM}}^{\mathrm{protected}} = \bigl(1 + N_{\mathrm{SC}}\bigr) \bmod 2.
$$

<details class="tufte-sidenote" id="sn-kslsc204-chern" markdown="1">
<summary>Wiki · Majorana Chern topology &amp; 16-fold way</summary>

Class-D bulk–defect correspondence links the superconductor's bulk BdG Chern parity $N_{\mathrm{SC}} = \nu_{\mathrm{SC}} \bmod 2$ directly to the bare vortex zero-mode count, governing whether the composite $(1,\pm 1)$ core protects one Majorana or splits a pair. <span class="glossary-wiki-planned" data-glossary-term="chern-topology-sixteenfold-way" data-wiki-slug="chern-topology-sixteenfold-way">Concept Wiki note planned</span>

</details>

| Candidate SC Host | Core Parity $N_{\mathrm{SC}}$ | Protected Composite Count | Stacked Edge $c_-^{\mathrm{stack}}$ | Physical Consequence inside Condensed $(1,\pm 1)$ Core |
| --- | :---: | :---: | :---: | --- |
| **Conventional $s$-wave** ($\nu_{\mathrm{SC}} = 0$) | $0$ | $1$ | $\pm\frac{1}{2}$ (preserved) | Cleanest hard-gap control ($E_c > 0$ bare); odd $1+2=3$ core protects one permanent zero-bias MZM ($T \ll \Delta_0^2/E_F$) while keeping the universal chiral Majorana edge intact |
| **Spinless chiral $p+\mathrm{i}p$ / Fu–Kane surface** ($\nu_{\mathrm{SC}} = \pm 1$) | $1$ | $0$ | $0$ (gapped) or $\pm 1$ (doubled) | Bare vortex already carries a $\mu = 0$ MZM; even $1+1=2$ core generically splits to $\pm|g_{00}|$ (Fu and Kane 2008) while gapping or doubling the stacked edge |
| **Spinful chiral $d+\mathrm{i}d$** ($\nu_{\mathrm{SC}} = \pm 4$) | $0$ | $1$ | $\pm\frac{1}{2} \pm 2$ | Spin degeneracy yields even bulk Chern parity ($N_{\mathrm{SC}} = 0$), protecting one MZM while breaking $\mathcal{T}$ intrinsically |
| **Helical $p\pm\mathrm{i}p$ ($\mathrm{DIII} \to \mathrm{D}$, $\nu_{\mathrm{SC}} = 0$)** | $0$ | $1$ | $\pm\frac{1}{2}$ (preserved) | Chiral KSL breaks $\mathcal{T}$, lifting a Kramers pair and leaving one protected class-D MZM |
| **Nodal $d_{x^2-y^2}$** | — | Unprotected | Gapless bulk | Gapless bulk nodal quasiparticles hybridize and broaden core bound states into resonances |

Together with the boundary anomaly rule $c_-^{\mathrm{stack}} = \frac{1}{2}(\nu_{\mathrm{KSL}} + \nu_{\mathrm{SC}})$ (`KSL-SC-101`), this closes the phenomenological EFT loop: an $s$-wave BCS partner wins simultaneously on bulk $(1,\pm 1)$ MZM protection (odd $3$-mode core against a gapped bare-vortex baseline) and universal single-mode chiral edge preservation ($c_- = \pm\frac{1}{2}$).

## 5. References {#references}

- [Jackiw, R., and Rossi, P. (1981), *Zero modes of the vortex–fermion system*, Nucl. Phys. B **190**, 681–691](https://doi.org/10.1016/0550-3213(81)90044-4).
- [Altland, A., and Zirnbauer, M. R. (1997), *Novel symmetry classes in mesoscopic normal-superconducting hybrid structures*, Phys. Rev. B **55**, 1142](https://arxiv.org/abs/cond-mat/9602137).
- [Fu, L., and Kane, C. L. (2008), *Superconducting proximity effect and Majorana fermions at the surface of a topological insulator*, Phys. Rev. Lett. **100**, 096407](https://arxiv.org/abs/0707.1692).
- [Law, K. T., Lee, P. A., and Ng, T. K. (2009), *Majorana fermion induced resonant Andreev reflection*, Phys. Rev. Lett. **103**, 237001](https://arxiv.org/abs/0907.1909).
- [Flensberg, K. (2010), *Tunneling characteristics of a chain of Majorana bound states*, Phys. Rev. B **82**, 180516(R)](https://arxiv.org/abs/1009.3533).
- [Teo, J. C. Y., and Kane, C. L. (2010), *Topological defects and gapless modes in insulators and superconductors*, Phys. Rev. B **82**, 115120](https://arxiv.org/abs/1006.0690).
- [Liu, D. E., and Baranger, H. U. (2011), *Detecting a Majorana-fermion zero mode using a quantum dot*, Phys. Rev. B **84**, 201308(R)](https://arxiv.org/abs/1107.4338).
- [Vernek, E., Penteado, P. H., Seridonio, A. C., and Egues, J. C. (2014), *Subtle leakage of a Majorana mode into a quantum dot*, Phys. Rev. B **89**, 165314](https://arxiv.org/abs/1308.0092).
- [Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014](https://arxiv.org/abs/2002.01944).
- [Pereira, R. G., and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202](https://arxiv.org/abs/2008.05334).
- [Udagawa, M., Takayoshi, S., and Oka, T. (2021), *Scanning tunneling microscopy as a single Majorana detector of Kitaev's chiral spin liquid*, Phys. Rev. Lett. **126**, 127201](https://arxiv.org/abs/2008.07399).
- [Kishony, G., and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118](https://arxiv.org/abs/2108.07722).
- [Freitas, L. R. D., and Pereira, R. G. (2022), *Gapless excitations in non-Abelian Kitaev spin liquids with line defects*, Phys. Rev. B **105**, L041104](https://arxiv.org/abs/2108.04320).
- [Bauer, T., Freitas, L. R. D., Pereira, R. G., and Egger, R. (2023), *Scanning tunneling spectroscopy of Majorana zero modes in a Kitaev spin liquid*, Phys. Rev. B **107**, 054432](https://arxiv.org/abs/2209.12930).
