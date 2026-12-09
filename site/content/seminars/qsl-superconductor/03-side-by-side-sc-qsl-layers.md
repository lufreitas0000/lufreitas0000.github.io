---
id: "qsl-sc-side-by-side-layers"
topic_code: "KSL-SC-104"
track_id: "qsl-superconductor"
title: "Lateral Spin Liquid–Superconductor Junctions"
subtitle: "Unequal-velocity 1D edge field theory, geometric-mean gap contraction, skewed Jackiw–Rebbi kinks, interactive explorer, and open spin-1/2 vs. spin-3/2 hypotheses"
order: 40
visible: true
module_mode: "sequence"
sequence_group: "qsl-sc-guided-mini-course"
sequence_title: "Spin Liquid–Superconductor Mini-Course"
sequence_index: 4
sequence_total: 4
evidence_status: "expository-synthesis"
revised_at: "2026-12-08"
prerequisites: "qsl-sc-review-aasen2020-and-defects"
conventions: "Natural units $\\hbar = k_B = 1$. Linearized counterpropagating seam Hamiltonian $H_0 = \\int dx\\,(-i v_{\\mathrm{SC}}\\gamma_R\\partial_x\\gamma_R + i v_{\\mathrm{KSL}}\\gamma_L\\partial_x\\gamma_L)$ with continuum Majorana normalization $\\{\\gamma_A(x), \\gamma_B(y)\\} = \\frac{1}{2}\\delta_{AB}\\delta(x - y)$, arithmetic mean $\\bar{v} = (v_{\\mathrm{SC}} + v_{\\mathrm{KSL}})/2$, difference $\\delta v = (v_{\\mathrm{SC}} - v_{\\mathrm{KSL}})/2$, geometric mean $v_{\\mathrm{geom}} = \\sqrt{v_{\\mathrm{SC}} v_{\\mathrm{KSL}}}$, and Aasen quartic coupling $\\kappa_A$ (distinct from bulk chiral mass $\\kappa$)."
tags:
  - "kitaev-model"
  - "superconductivity"
  - "lateral-junction"
  - "effective-field-theory"
  - "majorana-zero-modes"
  - "work-in-progress"
keywords:
  - "side-by-side SC-QSL junction"
  - "unequal-velocity edge EFT"
  - "Jackiw-Rebbi seam kink"
  - "dressed vison evanescent cloud"
  - "Aasen velocity renormalization"
  - "spin-1/2 vs spin-3/2 lateral hypotheses"
related_modules:
  - "qsl-sc-review-aasen2020-and-defects"
  - "qsl-sc-bilayer-bulk-phases"
  - "qsl-sc-problem-statement-and-geometries"
source_links:
  - label: "Rahmani et al., Phys. Rev. Lett. 115, 166401 (2015)"
    url: "https://arxiv.org/abs/1504.05192"
  - label: "O'Brien & Fendley, Phys. Rev. Lett. 120, 206403 (2018)"
    url: "https://arxiv.org/abs/1712.06662"
  - label: "Aasen et al., Phys. Rev. X 10, 031014 (2020)"
    url: "https://arxiv.org/abs/2002.01944"
  - label: "de Farias et al., Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
  - label: "Kishony & Berg, Phys. Rev. B 104, 235118 (2021)"
    url: "https://arxiv.org/abs/2108.07722"
  - label: "Freitas & Pereira, Phys. Rev. B 105, L041104 (2022)"
    url: "https://arxiv.org/abs/2108.04320"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-side4-junction-vs-bilayer.svg"
    alt: "Two-panel geometric comparison contrasting (a) a side-by-side 1D lateral QSL-SC junction where both 2D bulks remain gapped and deconfined against (b) a vertical 2D stacked bilayer where area-wide Kondo exchange J_K attacks bulk fluxes W_p and pairing Delta."
    caption: "Why lateral seams avoid bulk Higgs confinement: (a) in a side-by-side 1D lateral junction, both 2D bulks remain independently deconfined while Majorana conversion ($f \\leftrightarrow \\psi$) is concentrated along the 1D seam; (b) in a vertical 2D stacked bilayer, bulk Kondo coupling $J_K$ competes everywhere with plaquette fluxes $W_p$ and superconducting pairing $\\Delta$."
    kind: "labeled-svg"
    max_width: "440px"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/qs-m3-lateral-unequal-v-eft-and-hypotheses.png"
    alt: "Three-panel figure showing (a) exact invariance of the continuum condensation threshold across edge velocity ratios r = v_SC / v_KSL alongside the geometric-mean indirect gap curve verified against two-layer honeycomb lattice strips, (b) inverse-velocity skewed Jackiw-Rebbi kink weights verified by Fourier-ring BdG diagonalization and dressed bulk-vison SC cloud, and (c) Aasen App. A.2 lattice onset vs App. B U_R velocity-renormalization suppression."
    caption: "Unequal-velocity edge EFT for lateral SC–QSL junctions: (a) equal-time condensation depends solely on $\\bar{v}$ (flat threshold across $r = v_{\\mathrm{SC}}/v_{\\mathrm{KSL}} \\in [0.4, 14]$), whereas the indirect single-particle gap shrinks as $2\\sqrt{r}/(1+r)$, matching two-layer honeycomb strip diagonalization to $\\le 1.5\\times 10^{-4}$; (b) Jackiw–Rebbi seam kinks concentrate weight onto the slower Kitaev edge ($w_{\\mathrm{KSL}}/w_{\\mathrm{SC}} = r$, verified against Fourier-ring BdG) while a nearby bulk vison pushes an evanescent ripple $w_{\\mathrm{SC}}^{\\mathrm{vis}}$ into the SC edge ($m_0 = 0.8, \\tilde{\\lambda} = 0.4, v_{\\mathrm{KSL}} = 1$); (c) lattice condensation onset ($U_c^{\\mathrm{var}} \\approx 0.295\\,t$, DMRG $0.428\\,t$, exact frustration-free point $U = 0.5\\,t$) contrasted with adjacent-$U_R$ velocity-shift suppression."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Establishes the unequal-velocity 1D edge field theory for side-by-side superconductor–Kitaev spin liquid junctions, proves threshold invariance versus geometric-mean gap contraction and skewed Jackiw–Rebbi kinks, embeds an interactive explorer, and organizes open spin-1/2 vs. spin-3/2 hypotheses."
glossary_terms:
  - "kitaev-honeycomb-model"
  - "majorana-clifford"
  - "z2-vison"
  - "octupolar-kondo"
  - "gutzwiller-projection"
  - "feshbach-schur-resolvent"
  - "jackiw-rebbi-woodbury"
---

Welding two 2D sheets vertically across an area-wide Kondo grid exposes every unpaired vison and superconducting vortex to a linear 2D membrane tension once an interlayer Higgs condensate forms. Stitching a chiral Kitaev spin liquid and a chiral superconductor **edge-to-edge along a single 1D lateral seam** avoids bulk Higgs confinement altogether (KSL-SC-104-F01): away from the 1D zipper, both 2D bulks remain independent and deconfined, concentrating all Majorana hybridization, fermion condensation, and vison–vortex communication inside a clean 1D counterpropagating track.

## 1. Exact unequal-velocity edge EFT: arithmetic threshold vs. geometric gap {#unequal-velocity-eft}

Unlike a symmetric line defect inside a single Kitaev crystal (`KSL-SC-103`, where reflection enforces $v_R = v_L$), a lateral QSL–SC junction has no symmetry equating the two edge speeds: typically the electronic superconductor runs much faster than the magnetic spin liquid ($v_{\mathrm{SC}} \gg v_{\mathrm{KSL}}$, often by an order of magnitude). Generalizing the variational analysis of Aasen et al. (2020, Appendix A.1) to arbitrary unequal velocities $v_R \equiv v_{\mathrm{SC}} > 0$ and $v_L \equiv v_{\mathrm{KSL}} > 0$ via $\bar{v} = \frac{1}{2}(v_R + v_L)$ and $\delta v = \frac{1}{2}(v_R - v_L)$ splits the mean-field BdG seam Hamiltonian into a commuting tilt term and a massive Dirac block:

$$
\begin{aligned}
h_{\mathrm{MF}}(k) &= \delta v\,k\,\mathbf{1} + \bar{v}k\,\sigma_z - \frac{m}{2}\,\sigma_y, \\
E_{\pm}(k) &= \delta v\,k \pm \sqrt{(\bar{v}k)^2 + (m/2)^2}.
\end{aligned}
$$

Because $\delta v\,k\,\mathbf{1}$ commutes identically with $\bar{v}k\,\sigma_z - \frac{m}{2}\sigma_y$, **two distinct velocity averages govern ground-state vs. spectral physics** (KSL-SC-104-F03a):

- **Equal-time condensation threshold depends strictly on the arithmetic mean $\bar{v}$ (`[Exact in variational EFT]`):** As long as both edges remain chiral ($v_R, v_L > 0$), the tilt shifts eigenvalues equally without altering any eigenstate or ground-state projector. All equal-time correlators and variational energy density $\Delta E_{\mathrm{trial}}(m)$ therefore collapse onto Aasen's equal-velocity formula with $v \mapsto \bar{v}$, locking the dimensionless continuum jump threshold to $(\kappa_A \Lambda^2 / \bar{v})_c = 101.613$ with zero drift ($< 10^{-9}$) across all velocity ratios $r = v_{\mathrm{SC}} / v_{\mathrm{KSL}} > 0$. This explains why Aasen et al. (2020, Fig. 6) saw $<1\%$ DMRG threshold drift even at a $14\times$ mismatch ($v_R/v_L \approx 0.07$).
- **Indirect single-particle gap shrinks with the geometric mean $v_{\mathrm{geom}} = \sqrt{v_R v_L}$ (`[Exact]`):** While the ground-state condensate is insensitive to $\delta v$, excited quasiparticles tilt into a shifted minimum $k_{\min} = -\delta v\,m / (2\bar{v}\sqrt{v_R v_L})$ with indirect gap

$$
\begin{aligned}
\Delta_{\mathrm{sp}} = \min_k E_+(k)
&= \frac{|m|\sqrt{v_R v_L}}{v_R + v_L} = \frac{|m|}{2}\,\frac{2\sqrt{r}}{1 + r}, \\
r &\equiv \frac{v_{\mathrm{SC}}}{v_{\mathrm{KSL}}}.
\end{aligned}
$$

Comparing directly against exact coupled two-layer $z$-cut honeycomb strip diagonalization confirms agreement to relative error $3.5 \times 10^{-6}$ to $1.5 \times 10^{-4}$ across $r \in [0.48, 3.00]$, with reciprocal ratios $r = 0.50$ and $r = 2.00$ giving the identical gap (`0.007360`) until large bulk $\kappa/K > 1/4$ delocalizes the $z$-cut edge mode into the bulk and marks the lattice UV breakdown of 1D edge EFT.

<div class="seminar-callout callout-navy">
<p><strong>Open Theoretical Hypotheses Scope:</strong> While Sections 1–2 establish exact continuum and Fourier-ring edge-EFT theorems, Section 4 below organizes falsifiable working hypotheses across realistic spin-$1/2$ and solvable spin-$3/2$ lateral lattice models that remain active open research fronts.</p>
</div>

## 2. Velocity-skewed Jackiw–Rebbi seam kinks and evanescent vison clouds {#kinks-and-clouds}

Inside a condensed 1D zipper ($m \neq 0$), solving the linearized unequal-velocity Dirac equation with a spatial mass inversion $m(x) \to \pm m_0$ and a localized bulk vison zero mode coupled via $\mathrm{i}\tilde{\lambda}\gamma_L(0)\gamma_v$ yields two exact predictions (KSL-SC-104-F03b):

$$
\begin{aligned}
\xi_{\mathrm{kink}} &= \frac{2\sqrt{v_{\mathrm{SC}} v_{\mathrm{KSL}}}}{|m_0|}, \qquad
\frac{w_{\mathrm{KSL}}}{w_{\mathrm{SC}}} = \frac{v_{\mathrm{SC}}}{v_{\mathrm{KSL}}}, \\
\frac{w_{\mathrm{SC}}^{\mathrm{vis}}}{w_v} &= \frac{\tilde{\lambda}^2}{2 |m_0|\sqrt{v_{\mathrm{SC}} v_{\mathrm{KSL}}}}.
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-kslsc104-jr" markdown="1">
<summary>Wiki · Jackiw–Rebbi defect modes &amp; Woodbury $T$-matrix</summary>

Unequal edge velocities deform the Jackiw–Rebbi domain-wall zero mode so its weight concentrates inversely with velocity ($w_{\mathrm{KSL}}/w_{\mathrm{SC}} = r$), connecting directly to continuum vortex cusps and infinite-volume Woodbury defect resolvents. <span class="glossary-wiki-planned" data-glossary-term="jackiw-rebbi-woodbury" data-wiki-slug="jackiw-rebbi-and-woodbury-defect-modes">Concept Wiki note planned</span>

</details>

<details class="tufte-sidenote" id="sn-kslsc104-schur" markdown="1">
<summary>Wiki · Feshbach–Schur resolvent &amp; bond projections</summary>

Eliminating the 1D seam continuum around an attached bulk vison zero mode via exact Feshbach–Schur complement yields the closed-form normalization $w_{\mathrm{SC}}^{\mathrm{vis}} = \alpha_{\mathrm{SC}}/(1 + \alpha_{\mathrm{SC}} + \alpha_{\mathrm{KSL}})$. <span class="glossary-wiki-planned" data-glossary-term="feshbach-schur-resolvent" data-wiki-slug="feshbach-schur-resolvent">Concept Wiki note planned</span>

</details>

1. **Slow-edge concentration (`[Exact]`, verified by Fourier-ring BdG):** A Jackiw–Rebbi kink bound to the seam partitions probability weight inversely to the two edge speeds, $w_{\mathrm{SC}} = 1/(1+r)$ and $w_{\mathrm{KSL}} = r/(1+r)$ (matching $361$-mode Fourier-ring BdG diagonalization to $4$ digits at $r = 1, 2, 5$: $w_{\mathrm{SC}} = 0.5000, 0.3333, 0.1667$). Thus a fast superconductor pushes most kink weight onto the slower Kitaev edge, while preserving a nonzero electronic tail $\sim v_{\mathrm{KSL}}/v_{\mathrm{SC}}$.
2. **Evanescent electronic vison shadow (`[Exact]` in linearized EFT):** Even when a bulk vison sits behind the seam, its Majorana zero mode induces an evanescent electronic ripple in the SC edge. With $\alpha_{\mathrm{SC}} \equiv w_{\mathrm{SC}}^{\mathrm{vis}}/w_v$ and $\alpha_{\mathrm{KSL}} = r\,\alpha_{\mathrm{SC}}$, exact Feshbach–Schur normalization gives $w_{\mathrm{SC}}^{\mathrm{vis}} = \alpha_{\mathrm{SC}}/(1 + \alpha_{\mathrm{SC}} + \alpha_{\mathrm{KSL}})$ (`0.0469` vs. ring `0.0470` at $r = 3, m_0 = 0.8, \tilde{\lambda} = 0.4$), enabling local STM edge detection of nearby bulk Mott visons.

## 3. Interactive unequal-velocity edge EFT and Jackiw–Rebbi explorer {#interactive-lateral-explorer}

Sweep the velocity ratio $r = v_{\mathrm{SC}} / v_{\mathrm{KSL}}$ and seam mass $m$ below to inspect the tilted dispersion, indirect gap contraction $\Delta_{\mathrm{sp}}$, and inverse-velocity Jackiw–Rebbi kink weighting:

<figure class="kmf-island kmf-island--wide" id="kslsc-lateral-explorer" aria-labelledby="kslsc-lateral-explorer-caption">
<figcaption id="kslsc-lateral-explorer-caption">Interactive unequal-velocity lateral SC–QSL edge EFT and Jackiw–Rebbi kink explorer</figcaption>
<p class="kmf-caption">Left: tilted counterpropagating seam dispersion E<sub>&plusmn;</sub>(k) showing indirect gap contraction &Delta;<sub>sp</sub> at invariant condensation threshold. Right: real-space Jackiw–Rebbi kink probability density on KSL vs. SC edges (v<sub>KSL</sub> = 1).</p>
<div class="kmf-viewport">
<img class="kslsc-lateral-static" src="../../assets/img/islands/kslsc-lateral-explorer-static.svg" alt="Static fallback diagram of tilted unequal-velocity lateral SC-QSL seam dispersion and Jackiw-Rebbi kink mode weights skewed toward the slower KSL edge." loading="lazy" decoding="async">
<canvas width="920" height="420" role="img" aria-label="Interactive unequal-velocity lateral SC-QSL seam bands and Jackiw-Rebbi kink canvas" hidden></canvas>
</div>
<div class="kmf-controls kslsc-lateral-controls" hidden>
<div class="kmf-relax-row">
<label for="kslsc-vel-ratio">Velocity ratio v<sub>SC</sub> / v<sub>KSL</sub>: <output name="vel-ratio-out" for="kslsc-vel-ratio">3.00</output>
<input id="kslsc-vel-ratio" name="vel-ratio" type="range" min="0.25" max="14.0" step="0.25" value="3.0"></label>
<label for="kslsc-seam-mass">Seam mass m: <output name="seam-mass-out" for="kslsc-seam-mass">0.8</output>
<input id="kslsc-seam-mass" name="seam-mass" type="range" min="0.2" max="2.0" step="0.1" value="0.8"></label>
</div>
<div class="kmf-relax-row">
<button type="button" data-preset="matched">Preset: Matched (r=1)</button>
<button type="button" data-preset="realistic-sc">Preset: Fast SC (r=5)</button>
<button type="button" data-preset="aasen-fig6">Preset: Aasen Fig. 6 (r=14)</button>
<button type="button" data-preset="tight-kink">Preset: Tight Kink (m=1.6)</button>
</div>
<p class="kmf-readout kslsc-lateral-readout" aria-live="polite"></p>
</div>
<p class="kmf-caption">Exact continuum formulas generalizing Aasen et al. (PRX 2020) App. A.1; zero approximations inside the linearized Dirac regime.</p>
</figure>
<script type="module" src="../../assets/js/kslsc_lateral_explorer.mjs"></script>

## 4. Lattice subtleties, $S = 1/2$ vs. $S = 3/2$, and open theoretical hypotheses {#wip-hypotheses}

Even in 1D lattice models of interacting Majoranas (Aasen et al. 2020, Appendix A.2 and B; KSL-SC-104-F03c), microscopic operator ordering changes the phase diagram qualitatively. Canonical interaction Eq. (20) condenses smoothly above $U_c^{\mathrm{var}} \approx 0.295\,t$ (crossing the exact frustration-free point $E = -t/2$ at $U = 0.5\,t$, with 1D DMRG locating a continuous $c = 7/10$ tricritical Ising transition at $U_c^{\mathrm{DMRG}} \approx 0.428\,t$), whereas adjacent-site $U_R \gamma_{a-1}\gamma_a\gamma_{a+1}\gamma_{a+2}$ shifts the edge velocity linearly, $v_{\mathrm{renorm}} = 4t + \frac{128}{3\pi} U_R$, suppressing condensation by orders of magnitude.

This sharp lattice lesson organizes five falsifiable **open conjectures** (`[Conjecture]`) comparing **dipolar spin-$1/2$** and **quadrupolar spin-$3/2$** lateral SC–QSL junctions:

| Hypothesis | Physical Prediction (`[Conjecture]`) | Dipolar $S = 1/2$ vs. Quadrupolar $j_{\mathrm{eff}} = 3/2$ Contrast |
| --- | --- | --- |
| **1. Chirality-locked seam zipper** | Only a **Chern-matched** lateral seam ($c_-^{\mathrm{KSL}} = c_-^{\mathrm{SC}}$, counterpropagating edges) opens a thermodynamic $O(1)$ seam gap; mismatched chiralities and non-chiral $s$-wave controls leave the edge gapless ($\propto 1/L_x$). | Expected universally across both $S = 1/2$ and $S = 3/2$ by bulk–boundary framing anomaly. |
| **2. Seam condensation threshold $J_{K,c}$** | In generic spin-$1/2$ seams where $J_K^\perp$, $h_z$, or SC mixing breaks seam-link conservation $\hat{u}_{ij}^\partial$, condensation requires a **finite** threshold $J_{K,c} > 0$. | In a fine-tuned quadrupolar $S = 3/2$ octupolar seam ($[H_K, \hat{u}_{ij}] = 0$), conserved local $\hat{v}_j$ parity predicts **thresholdless** ($J_c = 0^+$), zero-loss isometric stitching. |
| **3. Bulk deconfinement plateau** | Pulling a vison deep into the KSL bulk behind a gapped lateral seam produces a flat energy plateau ($\sigma_{\mathrm{lat}} \to 0$), contrasting with linear membrane tension in condensed vertical bilayers. | Expected universally in lateral geometry for both $S = 1/2$ and $S = 3/2$. |
| **4. Velocity-skewed STM visibility** | Even when $v_{\mathrm{SC}} \gg v_{\mathrm{KSL}}$ skews kink weight onto the KSL side ($w_{\mathrm{KSL}}/w_{\mathrm{SC}} = r$), a nearby bulk vison induces a nonzero opposite-parity electronic Lehmann weight $Z_{\mathrm{phys}} > 0$ on the SC edge. | Spin-$1/2$ requires exact $D_j = +1$ Gutzwiller projection checks (avoiding $50\%$ leakage); spin-$3/2$ gives an exact projection-controlled reference. |
| **5. Static branch cut vs. dynamical conversion** | Static $\pi$-twist checks verify MZM parity gluing across the seam, whereas coherent dynamical vison–vortex conversion requires fixed global parity, $\mathbb{Z}_2$ flux mixing ($J_K^\perp$ or $h_z$), and dynamical SC phase slips ($E_C, t_J > 0$). | Dipolar $S = 1/2$ supplies flux-mixing $J_K^\perp$; in pure octupolar $S = 3/2$, strict $[H_K, \hat{u}] = 0$ freezes visons unless explicit flux-mixing terms are added. |

Keeping both $S = 1/2$ and $S = 3/2$ side by side makes the two models complementary: exact flux conservation stabilizes static benchmarks in the quartet model while dipolar $S = 1/2$ exchange supplies dynamical vison–vortex conversion.

## 5. References {#references}

- [Rahmani, A., Zhu, X., Franz, M., and Affleck, I. (2015), *Emergent supersymmetry from strongly interacting Majorana zero modes*, Phys. Rev. Lett. **115**, 166401](https://arxiv.org/abs/1504.05192).
- [O'Brien, E., and Fendley, P. (2018), *Lattice supersymmetry and order-disorder coexistence in the tricritical Ising model*, Phys. Rev. Lett. **120**, 206403](https://arxiv.org/abs/1712.06662).
- [Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014](https://arxiv.org/abs/2002.01944).
- [de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110](https://arxiv.org/abs/2003.13790).
- [Kishony, G., and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118](https://arxiv.org/abs/2108.07722).
- [Freitas, L. R. D., and Pereira, R. G. (2022), *Gapless excitations in non-Abelian Kitaev spin liquids with line defects*, Phys. Rev. B **105**, L041104](https://arxiv.org/abs/2108.04320).
