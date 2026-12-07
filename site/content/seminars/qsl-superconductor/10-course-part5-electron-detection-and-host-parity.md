---
id: "qsl-sc-course-part5-electron-detection-and-host-parity"
track_id: "qsl-superconductor"
title: "QSL–SC Seminar Course (Part 5): Continuum Vortex Coupling, Three-Mode Matrix A, and Host Parity"
subtitle: "Why protected zero modes matter, cylindrical continuum branch-cut cancellation and r^(-1/2)-cusp overlap, the three-mode matrix A, and the class-D Z2 host-parity law"
order: 100
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-guided-mini-course"
sequence_title: "Guided QSL–SC Seminar Mini-Course"
sequence_index: 5
sequence_total: 5
evidence_status: "expository-synthesis"
revised_at: "2026-12"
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
source_links:
  - label: "Jackiw & Rossi, Nucl. Phys. B 190, 681 (1981)"
    url: "https://doi.org/10.1016/0550-3213(81)90044-4"
  - label: "Teo & Kane, Phys. Rev. B 82, 115120 (2010)"
    url: "https://arxiv.org/abs/1006.0690"
  - label: "Liu & Baranger, Phys. Rev. B 84, 201308 (2011)"
    url: "https://arxiv.org/abs/1107.4338"
figures:
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig24-continuum-eft.svg"
    alt: "Cylindrical continuum two-layer effective theory illustrating branch-cut cancellation and azimuthal channel selection."
    caption: "Cylindrical continuum two-layer EFT: co-centered $(1,\\pm 1)$ vortices cancel their antiperiodic $-1$ gauge discontinuities identically, enforcing the exact selection rule $\\delta_{\\mu,\\pm 1/2}$ that maps the $s$-wave CdGM tower onto Chapter 6's lowest-level $3\\times 3$ problem versus first-order splitting in chiral $p+\\mathrm{i}p$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig14-three-mode.svg"
    alt: "Three-mode vortex-core hybridization triangle and spectrum showing exact zero-mode protection versus chiral p+ip splitting."
    caption: "Lowest-level three-mode vortex-core hybridization: coupling one neutral vison Majorana $\\gamma_v$ to the complex CdGM mode $d_{\\mathrm{core}} = \\frac{1}{2}(\\eta_1+\\mathrm{i}\\eta_2)$ at finite $E_c > 0$ leaves an exact zero mode $\\tilde{\\gamma}_0$ carrying borrowed weight $w_{\\mathrm{core}} = |g|^2/(E_c^2+|g|^2)$ and core vacuum lowering $\\delta E_{\\mathrm{core}} = -\\frac{1}{2}(\\Omega - E_c)$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/seminars/qsl-sc-course-fig23-host-parity.svg"
    alt: "Class-D Z2 parity classification comparing s-wave, chiral p+ip, spinful chiral d+id, helical, and nodal hosts."
    caption: "Class-D $\\mathbb{Z}_2$ parity law $N_{\\mathrm{MZM}}^{\\mathrm{protected}} = (1 + N_{\\mathrm{SC}}) \\bmod 2$ (conditional on $\\psi \\boxtimes c_e$ Higgs hybridization): why topologically trivial $s$-wave ($\\nu_{\\mathrm{SC}}=0$) and spinful chiral $d+\\mathrm{i}d$ ($\\nu_{\\mathrm{SC}}=\\pm 4$, $N_{\\mathrm{SC}} \\equiv \\nu_{\\mathrm{SC}} \\bmod 2 = 0$; per-spin $\\pm 2$) preserve a single protected zero mode at a $(1,1)$ composite, whereas odd-index hosts ($p+\\mathrm{i}p$, Fu–Kane) can split to $\\pm|g_{00}|$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Part 5 closes the seminar course by deriving how an electrically neutral vison Majorana borrows spectral weight from a superconducting vortex core, explaining why a topologically protected zero mode matters experimentally and why conventional s-wave or chiral d+id superconductors outperform spinless chiral p+ip hosts."
---

Everything in Parts 1–4 converges onto one decisive experimental question: **if a chiral Kitaev spin liquid carries a neutral Majorana zero mode $\gamma_v$ bound to a $\mathbb{Z}_2$ vison, what can an ordinary electron tunneling from an STM tip actually detect?** Part 5 answers this question constructively by linking cylindrical continuum effective field theory to a minimal three-mode matrix and a sharp superconductor host-selection theorem.

<div class="seminar-callout">
  <strong>Option B companion deck:</strong> <a href="../../assets/decks/qsl-sc-projector/index.html">Open the 22-slide Visual &amp; Supporting Material Projector Deck</a> for Beats 5–6 (cylindrical continuum $(1,\pm 1)$ branch-cut cancellation, Eq. Sheet 4, host-parity table, and the interactive Matrix $A$ Host-Parity Explorer).
</div>

## 1. Literature context and why a protected zero mode matters {#lit-and-protection}

Isolated Mott visons carry zero electric charge and sit behind a large charge gap $U$. Prior literature splits into two distinct streams:
1. **Nanowire–quantum-dot hybridization & Andreev bounds:** Classic class-D works showed that a Majorana zero mode inside a topological nanowire ``leaks'' into an attached finite-energy fermionic quantum dot (Flensberg 2010; Liu & Baranger 2011; Vernek et al. 2014), saturating the dot zero-bias spectral weight at half a complex fermion ($Z_{\mathrm{tot},d}(0) \le \frac{1}{2}$), alongside Law, Lee, and Ng's resonant Andreev conductance theorem ($2e^2/h$).
2. **Kitaev electrical probes:** Spin-flip cotunneling and vacancy Kondo probes on bare Kitaev sheets (Pereira & Egger 2020; Udagawa et al. 2021; Bauer et al. 2023) access two-vison thresholds or local spinons, while 1D coherent interfaces convert fractionalized modes at edges (Aasen et al. 2020; Kishony & Berg 2021; Freitas & Pereira 2022).

In a stacked 2D QSL–SC vortex composite, however, $\gamma_v$ is a $\mathbb{Z}_2$-gauge-charged spinon in a Mott insulator. Generating an exact $E = 0$ parity-protected composite state matters physically for four reasons:
- **Sharp contrast against the bare CdGM minigap:** An isolated $s$-wave vortex has $|E_\mu| \ge E_c = \frac{1}{2}\omega_0 > 0$, leaving zero weight at $\omega = 0$.
- **Non-Abelian Ising braiding & nonlocal encoding:** Unpaired Majoranas obey Ising fusion $\sigma \times \sigma = \mathbf{1} + \psi$ and braid unitarily via $U_{ij} = \exp(\frac{\pi}{4}\gamma_i\gamma_j)$ (encoding one topological qubit inside a fixed total-parity sector across four well-separated composites).
- **Elastic subgap Andreev peak:** The zero-bias pole sits cleanly below the bulk pairing gap $|\omega| < \Delta_0$, separated from inelastic spin-flip thresholds.
- **Immunity to parameter drift:** Unlike fine-tuned Shiba resonances, odd class-D parity cannot lift continuously over an open parameter region.

## 2. Cylindrical continuum EFT: branch-cut cancellation and $r^{-1/2}$-cusp protection {#cylindrical-eft}

Why does a two-dimensional bilayer containing thousands of degrees of freedom reduce cleanly to a single lowest-level matrix problem? Modeling a chiral Kitaev Dirac cone ($\mathcal{H}_D = -\mathrm{i}v_K(\tau^x\partial_x + \tau^y\partial_y) + m_K\tau^z$, with $v_K = \sqrt{3}|K_{\mathrm{Pauli}}|a_{\mathrm{Brav}}$ and $m_K = 6\sqrt{3}\kappa_{\mathrm{Pauli}}$) with an isolated $\pi$-flux vison in the singular branch-cut gauge ($\chi(r,\theta+2\pi) = -\chi(r,\theta)$) isolates the unique $l = -\frac{1}{2}$ Jackiw–Rossi zero mode (Figure 1, Jackiw & Rossi 1981):

$$
\Phi_0^{\mathrm{KSL}}(r,\theta) = \frac{1}{\sqrt{2\pi\xi_K r}}\,e^{-r/\xi_K}\begin{pmatrix} e^{-\mathrm{i}\theta/2} \\ \mathrm{i}\sgn(m_K)\,e^{+\mathrm{i}\theta/2} \end{pmatrix},
\qquad
\xi_K = \frac{v_K}{|m_K|}.
$$

In the adjacent $s$-wave layer, the singular half-phase gauge $\Phi = e^{\mathrm{i}m_v\theta\rho^z/2}\tilde{\Phi}$ imposes the identical $-1$ discontinuity for odd $m_v = \pm 1$, carrying CdGM eigenstates $\tilde{\Phi}_\mu^{\mathrm{SC}}(r,\theta) = e^{\mathrm{i}\mu\theta}(\tilde{u}_\mu(r),\tilde{v}_\mu(r))^T$ ($\mu\in\mathbb{Z}+\frac{1}{2}$). For a co-centered $(1,\pm 1)$ composite, the two $-1$ cuts cancel identically ($\sigma_{\mathrm{str}} = 0$), yielding a single-valued radial vertex $\widetilde{\mathcal{M}}(r)$ whose azimuthal integral enforces an **exact selection rule**:

$$
\int_0^{2\pi}\frac{\mathrm{d}\theta}{2\pi}\,e^{-\mathrm{i}\mu\theta}\,e^{\mp\mathrm{i}\theta/2} = \delta_{\mu,\,\mp 1/2}
\qquad\Longrightarrow\qquad
M_\mu \equiv 0 \quad \forall\; |\mu| \ge \frac{3}{2}.
$$

Out of the entire infinite CdGM ladder, only the lowest doublet $\mu = \pm\frac{1}{2}$ couples to $\gamma_v$ (relaxing on a $C_3$ honeycomb lattice to $\mu \equiv \pm\frac{1}{2}\pmod 3$). Furthermore, integrating the vison's singular $r^{-1/2}$ Dirac cusp against the core-peaking $J_0(k_F r)$ Bessel envelope gives a closed-form hypergeometric radial integral decaying algebraically as $I_0 \sim k_F^{-3/2}$ at large $k_F\xi_{\mathrm{SC}} \gg 1$—orders of magnitude slower than the $k_F^{-3}$ decay of a smooth non-cusp core!

## 3. The three-mode matrix $A$, borrowed weight, and vacuum lowering {#three-mode-matrix}

In the **lowest-level truncation** keeping the single finite-gap $\mu = \pm\frac{1}{2}$ CdGM fermion $d_{\mathrm{core}} = \frac{1}{2}(\eta_1 + \mathrm{i}\eta_2)$ at fixed positive energy $E_c \equiv |E_{\pm 1/2}^{\mathrm{CdGM}}| > 0$ coupled via complex radial overlap $g = a + \mathrm{i}b \in \mathbb{C}$ ($|g| = \sqrt{a^2+b^2}$), $\Gamma = (\gamma_v, \eta_1, \eta_2)^T$ obeys $H = \frac{\mathrm{i}}{4}\Gamma^T A\Gamma$ (Figure 2):

$$
A = \begin{pmatrix} 0 & a & b \\ -a & 0 & E_c \\ -b & -E_c & 0 \end{pmatrix},
\qquad
\mathbf{z}_0 = \frac{1}{\sqrt{E_c^2+|g|^2}}\begin{pmatrix} E_c \\ -b \\ a \end{pmatrix},
\qquad
\Omega = \sqrt{E_c^2 + |g|^2}.
$$

Three exact physical results follow immediately:
1. **Protected hybridized zero mode & level repulsion:** $\det(\lambda\mathbf{1}_3 - \mathrm{i}A) = \lambda(\lambda^2 - \Omega^2) = 0$ leaves $\tilde{\gamma}_0 = \mathbf{z}_0^T\Gamma$ strictly pinned at zero energy while repelling the BdG core level from $\pm E_c$ to $\pm\Omega$ (lowering the local core vacuum energy by $\delta E_{\mathrm{core}} = -\frac{1}{2}(\Omega - E_c) < 0$, which tracks local hybridization inside a fixed sector rather than spontaneous vortex nucleation).
2. **Half-electron spectral bound:** Projecting $\tilde{\gamma}_0$ onto $(\eta_1, \eta_2)$ transfers Majorana weight $w_{\mathrm{core}} = \frac{|g|^2}{E_c^2+|g|^2}$ and yields exact electron-addition and hole-removal weights on $d_{\mathrm{core}}$: $Z_{\mathrm{tot},d}(0) = \frac{1}{2}w_{\mathrm{core}} \le \frac{1}{2}$. Notice that an actual STM tip measures the local electron operator $\psi_\sigma(\mathbf{r})$ weighted by the core spatial envelope $|\Phi_{\pm 1/2}^{\mathrm{SC}}(\mathbf{r})|^2$—and in non-integrable spin-$1/2$ bilayers, strictly after physical Gutzwiller projection $\mathcal{P}$ contrasting $(1,1)$ against the bare $(0,1)$ control.
3. **All-order radial scattering extension:** Including above-gap $e^{\mathrm{i}\ell\theta}$ radial states $\{E_n > 0\}$ within $\mu = \pm\frac{1}{2}$ preserves $E = 0$ identically via Schur complement, $w_{\mathrm{core}} = \frac{S}{1+S}$ with $S = \sum_n \frac{|g_n|^2}{E_n^2}$.

## 4. Superconducting host parity: why $s$-wave and $d+\mathrm{i}d$ beat spinless $p+\mathrm{i}p$ {#host-parity}

Once the chiral Kitaev layer breaks time reversal and spin rotation symmetry, the bilayer falls into Altland–Zirnbauer class D (Teo & Kane 2010). **Conditional on being inside the condensed $\psi \boxtimes c_e$ Higgs phase** (either globally or locally inside a wetted vortex core; in the deconfined regime linear $\mathrm{i}\gamma_v \gamma_{\mathrm{SC}}$ hybridization is forbidden by $\mathbb{Z}_2^{\mathrm{gauge}} \times \mathbb{Z}_2^F$ superselection), pairing $N_{\mathrm{KSL}} = 1$ vison zero mode with an elementary $m_v = \pm 1$ superconducting vortex carrying core defect index $N_{\mathrm{SC}}$ (equal to $\nu_{\mathrm{SC}} \bmod 2$ in bulk-gapped 2D hosts) fixes the surviving protected Majorana count by parity (Figure 3):

$$
N_{\mathrm{MZM}}^{\mathrm{protected}} = \bigl(1 + N_{\mathrm{SC}}\bigr) \bmod 2.
$$

- **Conventional $s$-wave ($\nu_{\mathrm{SC}} = 0$, $N_{\mathrm{SC}} = 0$):** Cleanest baseline in the quantum limit ($T \ll \Delta_0^2/E_F$ so thermal broadening does not smear the CdGM minigap)—bare vortex has $E_c > 0$ (no ZBP), while $(1,1)$ yields $1 + 0 = 1$ protected MZM inside the hard gap once condensed.
- **Spinless chiral $p+\mathrm{i}p$ ($\nu_{\mathrm{SC}} = \pm 1$, $N_{\mathrm{SC}} = 1$) & Fu–Kane surface vortex ($N_{\mathrm{SC}} = 1$):** The isolated SC vortex already hosts a $\mu = 0$ MZM carrying the exact same $e^{\pm\mathrm{i}\theta/2}$ angular harmonics as $\Phi_0^{\mathrm{KSL}}$, so inside a Higgsed core generic first-order interlayer overlap $g_{00}$ gives $1 + 1 = 2$ (even parity) and **can split both zero modes to $\pm|g_{00}|$** whenever $|g_{00}| \neq 0$—reversing detection from appearance to splitting (whereas in the deconfined regime both modes remain superselection-protected)!
- **Spinful chiral $d+\mathrm{i}d$ ($\nu_{\mathrm{SC}} = \pm 4$, $N_{\mathrm{SC}} \equiv \nu_{\mathrm{SC}} \bmod 2 = 0$; per-spin Chern $\pm 2$ is also even):** Spin degeneracy forces even $N_{\mathrm{SC}} = 0$, keeping $N_{\mathrm{MZM}}^{\mathrm{protected}} = 1$ while breaking bulk time reversal intrinsically without an external Zeeman field.
- **Helical $p\pm\mathrm{i}p$ (DIII $\to$ D) & nodal $d_{x^2-y^2}$:** The chiral KSL breaks $\mathcal{T}$ in helical hosts, lifting two of the three modes and leaving one protected MZM; nodal cuprates couple core modes to gapless nodal quasiparticles, smearing exponential localization.

## 5. References {#references}

- Altland, A., & Zirnbauer, M. R. (1997), *Nonstandard symmetry classes in mesoscopic normal-superconducting hybrid structures*, Phys. Rev. B **55**, 1142.
- Fu, L., & Kane, C. L. (2008), *Superconducting proximity effect and Majorana fermions at the surface of a topological insulator*, Phys. Rev. Lett. **100**, 096407.
- Jackiw, R., & Rossi, P. (1981), *Zero modes of the vortex–fermion system*, Nucl. Phys. B **190**, 681–691.
- Law, K. T., Lee, P. A., & Ng, T. K. (2009), *Majorana fermion induced resonant Andreev reflection*, Phys. Rev. Lett. **103**, 237001.
- Liu, D. E., & Baranger, H. U. (2011), *Detecting a Majorana-fermion zero mode using a quantum dot*, Phys. Rev. B **84**, 201308(R).
- Teo, J. C. Y., & Kane, C. L. (2010), *Topological defects and gapless modes in insulators and superconductors*, Phys. Rev. B **82**, 115120.
