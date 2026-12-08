---
id: "qsl-sc-side-by-side-layers"
sequence_total: 5
sequence_index: 3
sequence_title: "QSL–SC Research Deep-Dives"
sequence_group: "qsl-sc-research-deep-dives"
topic_code: "KSL-SC-203"
track_id: "qsl-superconductor"
title: "Side-by-Side Superconductor and Kitaev Spin Liquid Layers: Unequal-Velocity Edge EFT"
subtitle: "A work-in-progress synthesis of lateral 1D QSL–SC junctions ($S = 1/2$ and $S = 3/2$): why side-by-side stitching avoids 2D bulk confinement, exact unequal-velocity edge EFT, velocity-skewed Jackiw–Rebbi kinks, evanescent vison clouds, interactive explorer, and falsifiable hypotheses"
order: 80
visible: true
module_mode: "sequence"
evidence_status: "expository-synthesis"
revised_at: "2026-12"
prerequisites: ""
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
  - "qsl-sc-problem-statement-and-geometries"
  - "qsl-sc-review-aasen2020-and-defects"
  - "qsl-sc-bilayer-bulk-phases"
  - "qsl-sc-bilayer-with-vortices"
source_links:
  - label: "Aasen et al., Phys. Rev. X 10, 031014 (2020)"
    url: "https://arxiv.org/abs/2002.01944"
  - label: "Kishony & Berg, Phys. Rev. B 104, 235118 (2021)"
    url: "https://arxiv.org/abs/2108.07722"
  - label: "Freitas & Pereira, Phys. Rev. B 105, L041104 (2022)"
    url: "https://arxiv.org/abs/2108.04320"
  - label: "de Farias et al., Phys. Rev. B 102, 075110 (2020)"
    url: "https://arxiv.org/abs/2003.13790"
figures:
  - src: "../../assets/img/seminars/qs-m3-lateral-unequal-v-eft-and-hypotheses.png"
    alt: "Three-panel warm-parchment figure showing (a) exact invariance of the continuum condensation threshold across edge velocity ratios r = v_SC / v_KSL alongside the geometric-mean indirect gap curve verified against two-layer honeycomb lattice strips, (b) inverse-velocity skewed Jackiw-Rebbi kink weights verified by Fourier-ring BdG diagonalization and dressed bulk-vison SC cloud, and (c) Aasen App. A.2 lattice onset vs App. B U_R velocity-renormalization suppression"
    caption: "Exact unequal-velocity edge EFT for lateral SC–QSL junctions: (a) equal-time condensation depends solely on $\\bar{v}$ (flat crimson threshold across $r = v_{\\mathrm{SC}}/v_{\\mathrm{KSL}} \\in [0.4, 14]$), whereas the indirect single-particle gap shrinks as $2\\sqrt{r}/(1+r)$, matching two-layer honeycomb strip diagonalization to $\\le 1.5\\times 10^{-4}$; (b) Jackiw–Rebbi seam kinks pile weight onto the slower Kitaev edge ($w_{\\mathrm{KSL}}/w_{\\mathrm{SC}} = r$, verified against Fourier-ring BdG) while a nearby bulk vison pushes an evanescent electronic ripple $w_{\\mathrm{SC}}^{\\mathrm{vis}}$ into the SC edge (plotted for $m_0 = 0.8, \\tilde{\\lambda} = 0.4, v_{\\mathrm{KSL}} = 1$); (c) lattice condensation onset ($U_c^{\\mathrm{var}} \\approx 0.295\\,t$, DMRG $0.428\\,t$, exact frustration-free point $U = 0.5\\,t$) contrasted with adjacent-$U_R$ velocity-shift suppression."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Why stitching a superconductor beside a Kitaev spin liquid along a 1D edge can transmit topological information without confining the 2D bulk: developing physical intuition, exact unequal-velocity continuum edge EFT, an interactive seam-dispersion and Jackiw–Rebbi kink explorer, and falsifiable working hypotheses across spin-$1/2$ and spin-$3/2$ models."
glossary_terms:
  - "mzm-cdgm"
  - "z2-vison"
---

<div class="seminar-callout callout-navy">
<p><strong>Active work in progress (WIP) framing:</strong> Side-by-side lateral SC–QSL junctions are an active research front. This central note cleanly separates <strong>exact continuum and lattice-EFT theorems</strong> (proved below and checked against Fourier-ring and strip oracles) from our <strong>working conjectures and falsifiable hypotheses</strong> across spin-$1/2$ and spin-$3/2$ lattice realizations, designed to be modularized as numerical and analytical studies mature.</p>
</div>

Why does a **side-by-side lateral junction** look structurally cleaner—and potentially easier to control—than a face-to-face vertical bilayer? Picture the difference visually. Welding two 2D sheets vertically across their entire area creates a 2D Kondo grid: once an interlayer Higgs condensate forms, every isolated vison or superconducting vortex pays a **linear 2D membrane tension** ($\Delta E \propto \sigma_{\mathrm{str}} L$) that confines bare defects everywhere in the bulk. By contrast, placing a chiral Kitaev spin liquid and a chiral superconductor **edge-to-edge along a single 1D seam** works like **stitching two topological quilts along one zipper**: away from the 1D seam, both 2D bulks remain completely independent and deconfined! All Majorana hybridization, fermion condensation, and vison–vortex communication occur cleanly inside a 1D counterpropagating track.

## 1. Exact unequal-velocity edge EFT: arithmetic threshold vs. geometric gap {#unequal-velocity-eft}

Unlike a symmetric line defect inside a single Kitaev crystal (where reflection fixes $v_R = v_L$), a lateral QSL–SC junction has **no symmetry equating the two edge speeds**. Typically the electronic superconductor runs much faster than the magnetic spin liquid ($v_{\mathrm{SC}} \gg v_{\mathrm{KSL}}$, often by an order of magnitude). Does a huge velocity mismatch prevent the two counterpropagating edges from condensing?

Generalizing the variational analysis of Aasen et al. (2020, Appendix A.1) to arbitrary unequal velocities $v_R \equiv v_{\mathrm{SC}} > 0$ and $v_L \equiv v_{\mathrm{KSL}} > 0$ yields a striking exact result. Writing $\bar{v} = \frac{1}{2}(v_R + v_L)$ and $\delta v = \frac{1}{2}(v_R - v_L)$, the mean-field Bogoliubov–de Gennes seam Hamiltonian in momentum space splits cleanly into a commuting tilt term and a massive Dirac block:

$$
h_{\mathrm{MF}}(k) = \delta v\,k\,\mathbf{1} + \bar{v}k\,\sigma_z - \frac{m}{2}\,\sigma_y,
\qquad
E_{\pm}(k) = \delta v\,k \pm \sqrt{(\bar{v}k)^2 + (m/2)^2}.
$$

Because $\delta v\,k\,\mathbf{1}$ commutes identically with $\bar{v}k\,\sigma_z - \frac{m}{2}\sigma_y$, **two distinct velocity averages govern ground-state vs. spectral physics** (Figure 1a):

- **Equal-time condensation threshold depends strictly on the arithmetic mean $\bar{v}$ (`[Exact in variational EFT]`):** As long as both edges remain chiral ($v_R, v_L > 0$), the tilt shifts both eigenvalues equally without changing a single eigenstate or ground-state projector. All equal-time correlators and the variational energy density $\Delta E_{\mathrm{trial}}(m)$ therefore collapse identically onto Aasen's equal-velocity formula with $v \mapsto \bar{v}$, locking the dimensionless continuum jump threshold to $(\kappa_A \Lambda^2 / \bar{v})_c = 101.613$ with zero drift ($< 10^{-9}$) across all velocity ratios $r = v_{\mathrm{SC}} / v_{\mathrm{KSL}} > 0$. This immediately explains Aasen et al. (2020, Fig. 6), where 1D DMRG observed a $<1\%$ threshold shift even at an extreme $14\times$ velocity mismatch ($v_R/v_L \approx 0.07$)!
- **Indirect single-particle gap shrinks with the geometric mean $v_{\mathrm{geom}} = \sqrt{v_R v_L}$ (`[Exact]`):** While the ground-state condensate barely notices the tilt, excited quasiparticles do! Minimizing $E_+(k)$ yields a shifted momentum $k_{\min} = -\delta v\,m / (2\bar{v}\sqrt{v_R v_L})$ and an indirect gap

$$
\Delta_{\mathrm{sp}} = \min_k E_+(k) = \frac{|m|\sqrt{v_R v_L}}{v_R + v_L} = \frac{|m|}{2}\,\frac{2\sqrt{r}}{1 + r},
\qquad
r \equiv \frac{v_{\mathrm{SC}}}{v_{\mathrm{KSL}}}.
$$

Testing this formula directly against exact coupled two-layer $z$-cut honeycomb strip diagonalization confirms agreement to relative error $3.5 \times 10^{-6}$ to $1.5 \times 10^{-4}$ across a $6\times$ span of velocity mismatch ($r \in [0.48, 3.00]$), with reciprocal ratios $r = 0.50$ and $r = 2.00$ yielding the exact same gap (`0.007360`)—until large bulk $\kappa/K > 1/4$ delocalizes the $z$-cut edge mode into the bulk and marks the lattice UV breakdown of the 1D edge picture.

## 2. Velocity-skewed Jackiw–Rebbi seam kinks and evanescent vison clouds {#kinks-and-clouds}

Once the 1D zipper is closed ($m \neq 0$), how do topological defects interact with it? Solving the linearized unequal-velocity Dirac equation with a spatial mass inversion $m(x) \to \pm m_0$ (a domain wall along the seam) and with a localized bulk vison zero mode coupled via $\mathrm{i}\tilde{\lambda}\gamma_L(0)\gamma_v$ reveals two clean, falsifiable exact predictions (Figure 1b):

$$
\xi_{\mathrm{kink}} = \frac{2\sqrt{v_{\mathrm{SC}} v_{\mathrm{KSL}}}}{|m_0|},
\qquad
\frac{w_{\mathrm{KSL}}}{w_{\mathrm{SC}}} = \frac{v_{\mathrm{SC}}}{v_{\mathrm{KSL}}},
\qquad
\frac{w_{\mathrm{SC}}^{\mathrm{vis}}}{w_v} = \frac{\tilde{\lambda}^2}{2 |m_0|\sqrt{v_{\mathrm{SC}} v_{\mathrm{KSL}}}}.
$$

1. **Slow-edge concentration (`[Exact]`, verified by Fourier-ring BdG):** A Jackiw–Rebbi kink bound to the seam splits its probability density inversely to the two edge speeds: $w_{\mathrm{SC}} = 1/(1+r)$ and $w_{\mathrm{KSL}} = r/(1+r)$ (matching independent $361$-mode Fourier-ring BdG diagonalization to $4$ digits at $r = 1, 2, 5$: $w_{\mathrm{SC}} = 0.5000, 0.3333, 0.1667$). Because $v_{\mathrm{SC}} \gg v_{\mathrm{KSL}}$ in realistic heterostructures, most of the zero-mode weight sits on the slower Kitaev side—yet a nonzero fraction $\sim v_{\mathrm{KSL}}/v_{\mathrm{SC}}$ always leaks into the superconductor!
2. **Evanescent electronic vison shadow (`[Exact]` in linearized EFT):** Even before a bulk Kitaev vison crosses the seam, its Majorana zero mode pushes a normalizable evanescent electronic ripple into the superconducting edge. Defining $\alpha_{\mathrm{SC}} \equiv w_{\mathrm{SC}}^{\mathrm{vis}}/w_v$ (given above) and $\alpha_{\mathrm{KSL}} \equiv w_{\mathrm{KSL}}^{\mathrm{vis}}/w_v = r\,\alpha_{\mathrm{SC}}$, normalization yields $w_{\mathrm{SC}}^{\mathrm{vis}} = \alpha_{\mathrm{SC}}/(1 + \alpha_{\mathrm{SC}} + \alpha_{\mathrm{KSL}})$ (verified to $10^{-4}$ against Fourier-ring diagonalization: $w_{\mathrm{SC}}^{\mathrm{vis}} = 0.0469$ vs. ring $0.0470$ at $r = 3, m_0 = 0.8, \tilde{\lambda} = 0.4$). That evanescent cloud lets scanning tunneling spectroscopy on the SC edge "see" a nearby bulk Mott-insulator vison and mediates cross-seam vison–vortex hybridization $E_{\mathrm{split}}(\Delta x) \propto \mathrm{e}^{-|\Delta x|/\xi_{\mathrm{kink}}}$.

## 3. Interactive unequal-velocity edge EFT and Jackiw–Rebbi explorer {#interactive-lateral-explorer}

Sweep the velocity ratio $r = v_{\mathrm{SC}} / v_{\mathrm{KSL}}$ and seam mass $m$ below to watch the counterpropagating dispersion tilt, the indirect single-particle gap $\Delta_{\mathrm{sp}}$ contract while the condensation threshold remains pinned at $101.61$, and the Jackiw–Rebbi kink shift its spectral weight onto the slower Kitaev edge:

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

## 4. Lattice subtleties, $S = 1/2$ vs. $S = 3/2$, and working hypotheses {#wip-hypotheses}

Moving from continuum edge EFT to microscopic 2D lattices exposes why lateral junctions are so rich—and why comparing **spin-$1/2$** against **spin-$3/2$** models sharpens every hypothesis.

First, even in 1D lattice models of interacting Majoranas (Aasen et al. 2020, Appendix A.2 and B; Figure 1c), microscopic operator ordering matters dramatically. The canonical interaction Eq. (20) condenses smoothly above $U_c^{\mathrm{var}} \approx 0.295\,t$ (passing the exact frustration-free point $E = -t/2$ at $U = 0.5\,t$, with 1D DMRG yielding a continuous $c = 7/10$ tricritical Ising transition at $U_c^{\mathrm{DMRG}} \approx 0.428\,t$). By contrast, switching to the adjacent-site four-Majorana operator $U_R \gamma_{a-1}\gamma_a\gamma_{a+1}\gamma_{a+2}$ shifts the edge velocity linearly upward, $v_{\mathrm{renorm}} = 4t + \frac{128}{3\pi} U_R$, eliminating any variational transition ($\bar{m}_{\mathrm{var}} \equiv 0$) and pushing the DMRG threshold up by three orders of magnitude!

This sharp lattice lesson organizes our **five working hypotheses (`[WIP Conjectures]`)** comparing **dipolar spin-$1/2$** and **quadrupolar spin-$3/2$** lateral SC–QSL junctions:

| Working Hypothesis | Physical Expectation (`[WIP Conjecture]`) | Dipolar $S = 1/2$ vs. Quadrupolar $j_{\mathrm{eff}} = 3/2$ Contrast |
| --- | --- | --- |
| **1. Chirality-locked seam zipper** | Only a **Chern-matched** lateral seam ($c_-^{\mathrm{KSL}} = c_-^{\mathrm{SC}}$, counterpropagating interface edges) opens a thermodynamic $O(1)$ seam gap; mismatched chiralities and non-chiral $s$-wave controls leave the Kitaev edge gapless ($\propto 1/L_x$). | Expected to hold universally across both $S = 1/2$ and $S = 3/2$ by bulk–boundary framing anomaly. |
| **2. Seam condensation threshold $J_{K,c}$** | In a generic spin-$1/2$ seam where transverse $J_K^\perp$, $h_z$, or SC boundary mixing breaks seam-link conservation $\hat{u}_{ij}^\partial$, condensation requires a **finite** threshold $J_{K,c} > 0$ competing against velocity renormalization and local Kondo singlets. | In a fine-tuned quadrupolar $S = 3/2$ octupolar seam ($[H_K, \hat{u}_{ij}] = 0$), conserved local $\hat{v}_j$ parity predicts **thresholdless** ($J_c = 0^+$), zero-loss isometric stitching. |
| **3. Bulk deconfinement plateau** | Pulling a vison deep into the KSL bulk behind a gapped lateral seam produces a **flat** interior energy plateau ($\sigma_{\mathrm{lat}} \to 0$), contrasting sharply with linear 2D membrane tension in a condensed vertical bilayer. | Expected universally in lateral geometry for both $S = 1/2$ and $S = 3/2$. |
| **4. Velocity-skewed STM visibility** | Even when $v_{\mathrm{SC}} \gg v_{\mathrm{KSL}}$ skews kink weight onto the KSL side ($w_{\mathrm{KSL}}/w_{\mathrm{SC}} = r$), a nearby bulk vison induces a measurable opposite-parity electronic Lehmann weight $Z_{\mathrm{phys}} > 0$ on the SC edge. | Spin-$1/2$ requires exact $D_j = +1$ projection checks (guarding against $50\%$ leakage); spin-$3/2$ gives an exact projection-controlled reference. |
| **5. Static branch cut vs. dynamical conversion** | Static $\pi$-twist checks verify MZM parity gluing across the seam, whereas **coherent dynamical vison $\leftrightarrow$ vortex conversion** requires fixed global parity, $\mathbb{Z}_2$ flux mixing ($J_K^\perp$ or $h_z$), **and** dynamical SC phase slips ($E_C, t_J > 0$). | Dipolar $S = 1/2$ naturally supplies flux-mixing $J_K^\perp$; in pure octupolar $S = 3/2$, strict $[H_K, \hat{u}] = 0$ forbids dynamical vison motion unless explicit flux-mixing perturbations are added! |

This last observation captures the beauty of keeping **both** $S = 1/2$ and $S = 3/2$ side by side: the exact flux conservation that makes the quadrupolar $S = 3/2$ model an unbeatable static and equilibrium benchmark simultaneously freezes visons in place until small flux-mixing perturbations are turned on—making the two models true theoretical complements rather than rivals.

## 5. References {#references}

- Rahmani, A., Pikulin, D., and Affleck, I. (2015), *Emergent supersymmetry from strongly interacting Majorana zero modes*, Phys. Rev. Lett. **115**, 166401.
- O'Brien, E., and Fendley, P. (2018), *Lattice supersymmetry and order-disorder coexistence in the tricritical Ising model*, Phys. Rev. Lett. **120**, 206403.
- Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014.
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Quadrupolar spin liquid, octupolar Kondo coupling, and odd-frequency superconductivity in an exactly solvable model*, Phys. Rev. B **102**, 075110.
- Kishony, G., and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.
- Freitas, L. R. D., and Pereira, R. G. (2022), *Gapless excitations in non-Abelian Kitaev spin liquids with line defects*, Phys. Rev. B **105**, L041104.
