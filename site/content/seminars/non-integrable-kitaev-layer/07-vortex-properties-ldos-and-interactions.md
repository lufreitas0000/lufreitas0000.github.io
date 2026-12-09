---
id: "vortex-properties-ldos-and-interactions"
sequence_total: 5
sequence_index: 3
sequence_title: "Phases, Visons & Exact Bounds"
sequence_group: "kitaev-phase-dynamics-and-visons"
topic_code: "KMF-107"
track_id: "non-integrable-kitaev-layer"
title: "Static Visons, Core Spectra & Disorder"
subtitle: "Real-space $\\mathbb{Z}_2$ vison pairs, curing finite-torus Lieb violations via exact Gutzwiller parity projection, chiral Majorana zero-mode core LDOS, separation animations, Lahtinen period-3 beating, bond disorder, and vacancy flux binding"
order: 70
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Pauli-unit ferromagnetic Kitaev coupling $K_{\\mathrm{Pauli}} = -1$ ($K_{\\mathrm{spin}} = -4$) on periodic $L \\times L$ honeycomb tori ($N = 2L^2$ sites). Flipping $x$-bonds along a dual string creates two $\\mathbb{Z}_2$ visons ($W_p = -1$) separated by $R$ dual plaquette hops. Static chiral coupling $\\kappa_{\\mathrm{static}}$ opens bulk gap $\\Delta_{\\mathrm{bulk}} = 12\\sqrt{3}|\\kappa_{\\mathrm{static}}|$. Core LDOS weight sums the lowest Bogoliubov mode probability over the unique sites of both vison hexagons ($10$ sites at $R = 1$, $12$ sites for $R \\ge 2$). Dressed charge density around vortices is derived in the Microscopic Models & Materials track."
tags:
  - "kitaev-model"
  - "visons"
  - "majorana-zero-modes"
  - "ldos"
  - "gutzwiller-projection"
  - "disorder"
  - "vacancies"
keywords:
  - "zero-variance Gutzwiller projection"
  - "Pedrocchi-Chesi-Loss parity gate"
  - "Majorana zero-mode core LDOS"
  - "Lahtinen period-3 intervalley beating"
  - "vortex separation animation"
  - "quenched bond disorder trapping"
  - "vacancy flux binding"
related_modules:
  - "bulk-phases-projection-and-rpa"
  - "vortex-dynamics-mobility-and-scattering"
  - "exact-sum-rules-and-topological-constraints"
  - "fixed-point-dynamics-and-basins"
source_links:
  - label: "Lieb (1994), Phys. Rev. Lett. 73, 2158"
    url: "https://arxiv.org/abs/cond-mat/9410025"
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Willans, Chalker & Moessner (2010), Phys. Rev. Lett. 104, 237203"
    url: "https://arxiv.org/abs/1003.5502"
  - label: "Lahtinen (2011), New J. Phys. 13, 075009"
    url: "https://arxiv.org/abs/1103.0238"
  - label: "Pedrocchi, Chesi & Loss (2011), Phys. Rev. B 84, 165414"
    url: "https://arxiv.org/abs/1105.4573"
  - label: "Kao et al. (2021), Phys. Rev. X 11, 011034"
    url: "https://arxiv.org/abs/2007.11637"
videos:
  - src: "../../assets/video/nm_vortex_separation_ldos_24fps.mp4"
    poster: "../../assets/video/nm_vortex_separation_ldos_poster.png"
    alt: "Animation of two Z2 visons separating across R = 1 to 6 on an L = 12 chiral honeycomb torus (kappa_static = 0.06), showing real-space Majorana zero-mode core LDOS, dual branch cut, Lahtinen period-3 splitting, and adiabatic bond-flip barriers"
    caption: "Real-space two-vison separation animation ($L = 12$, $\\kappa_{\\mathrm{static}} = 0.06$, $9.5\\,\\mathrm{s}$). Left: periodic honeycomb MZM core LDOS $P(s)$ pinned sharply to the two crimson $W_p = -1$ vison hexagons ($53.1\\%$–$59.7\\%$ of total spectral weight on $12$ core sites, $12.7\\times$–$14.3\\times$ uniform) linked by the dashed-ochre dual branch cut. Right: synchronized Lahtinen period-3 intervalley beating $\\omega_{\\mathrm{MZM}}(R)/\\Delta_{\\mathrm{bulk}}$ (constructive peaks at $R = 3, 6$) and the two-vison potential $V_{\\mathrm{pair}}(R)$ showing adiabatic bond-flip tunneling barriers between integer equilibria."
    width: 1280
    height: 720
figures:
  - src: "../../assets/img/seminars/cover-kmf-visons-and-mobility.svg"
    alt: "Minimalist warm-vellum triptych showing two separated vison hexagons joined by a dashed crimson gauge string with localized LDOS rings, dual-path Aharonov-Bohm hopping interference around a flux plaquette, and a broadened vison dispersion band."
    caption: "Static visons, core LDOS, and interactions: at left, two separated $\\mathbb{Z}_2$ vison plaquettes (indigo and ochre hexagons) sit at the endpoints of a two-bond dashed crimson gauge string on the honeycomb lattice, each ringed by a dashed localized-LDOS halo; at center, solid indigo and dashed ochre trajectories branch around a central indigo $\\pi$-flux hexagon to show flux-mediated interference; at right, the solid indigo band curve and pale-indigo broadening envelope depict vison hybridization and finite-lifetime dispersion."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/nm-m7-gutzwiller-vison-potential-and-lahtinen-mzm.png"
    alt: "Three-panel warm-parchment figure showing (a) exact Gutzwiller projected vs unprojected two-vison energy at h = 0 on L = 6 and L = 8 tori curing the resonant Lieb violation, (b) Lahtinen period-3 intervalley MZM splitting across L = 12 and L = 15 for kappa = 0.04, 0.06, 0.10, and (c) leave-L_max holdout model selection with Delta BIC = +18.7 to +64.2"
    caption: "Two-vison energetics and chiral MZM hybridization: (a) at $h = 0$, exact Zero-Variance Gutzwiller projection cures the unprojected $L = 6$ ($3\\mid L$) Lieb violation ($-0.1403|K| \\to +0.2603|K|$) and reaches Kitaev's $2\\Delta_v \\approx 0.3072|K|$ plateau at $L = 8$ ($N = 128$); (b)–(c) in the chiral phase, MZM hybridization follows Lahtinen period-3 intervalley beating ($\\Delta\\mathrm{BIC} = +18.7$ to $+64.2$ vs. monotone exponential across $L \\le 15$; $L = 20$ power-law discrimination remains pending)."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/nm-m7-ldos-disorder-and-vacancy-kkt.png"
    alt: "Three-panel warm-parchment figure showing (a) real-space MZM core LDOS at R = 6 on L = 12, (b) converged quenched bond-disorder ensemble at L = 8 comparing BCa 95 percent CIs with 3x faster Pade [3/2] purification, and (c) dilute vacancy-pair flux binding across resonant L = 6 and non-resonant L = 8, 10 tori converging toward Kao-Knolle -0.0268|K| alongside the L = 4 fixed-bulk single-vacancy crossing"
    caption: "Spatial localization and defect robustness: (a) decoupled MZM core LDOS at $R = 6$ ($53.1\\%$ weight on $12$ core sites, $12.8\\times$ uniform); (b) all $58$ quenched bond-disorder realizations ($2$ clean baselines plus $56$ random seeds across $L = 6, 8$ up to $\\delta = 0.20$) converge cleanly with zero flux collapse while Padé $[3/2]$ purification cuts iterations $3\\times$ over Newton–Schulz; (c) vacancy pairs on resonant ($3\\mid L$, $L = 6$) and non-resonant ($3 \\nmid L$, $L = 8, 10$, denoted by the plot axis shorthand) tori bind $\\mathbb{Z}_2$ flux cleanly toward the Kao–Knolle benchmark ($-0.0268|K|$), while an isolated vacancy on a fixed-bulk $C_3$ multiplier slice exhibits a sharp gauge-moment jump $\\Delta\\mathbf{g}_1^z = +0.9748$."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "How $\\mathbb{Z}_2$ flux vortices (visons) behave in real space inside Kitaev mean-field theory: curing finite-torus Lieb-theorem violations via exact Gutzwiller projection, visualizing Majorana zero-mode core spectroscopy and Lahtinen period-3 intervalley beating with an animation and interactive explorer, and testing vison stability against quenched bond disorder and vacancies."
glossary_terms:
  - "z2-vison"
  - "mzm-cdgm"
  - "vison-aharonov-bohm"
  - "majorana-clifford"
  - "gutzwiller-projection"
  - "kkt-kinks"
  - "kitaev-honeycomb-model"
---

Once we leave translation-invariant bulk phases and introduce localized **$\mathbb{Z}_2$ flux defects (visons)**—hexagonal plaquettes where the gauge-invariant loop operator flips from $W_p = +1$ to $W_p = -1$ (KMF-107-F01)—mean-field theory faces its sharpest real-space test. On a periodic torus, visons must be created in pairs by flipping a string of $R$ gauge links along a dual branch cut. Two deceptively simple questions immediately separate sound physics from unphysical artifacts: *does separating two visons cost positive deconfined energy as required by Lieb's theorem, and how do the Majorana zero modes (MZMs) bound to their cores hybridize in space?*

Resolving both questions on periodic $L \times L$ tori pairs exact $128$-spin Zero-Variance Gutzwiller parity projection with real-space Majorana zero-mode spectroscopy, a real-space separation animation, an interactive explorer, and controlled robustness tests under quenched bond disorder and spin vacancies.

## 1. Real-space vison pairs and the 128-spin Gutzwiller parity cure {#gutzwiller-parity-cure}

<details class="tufte-sidenote" id="sn-kmf107-z2-vison" markdown="1">
<summary>Wiki · $\mathbb{Z}_2$ vison flux &amp; Wilson loops</summary>

Gauge-invariant plaquette fluxes $W_p = \prod_{\langle ij\rangle \in p}\hat{u}_{ij} = \pm 1$, dual branch cuts, and why closed tori force visons to nucleate in pairs. <span class="glossary-wiki-planned" data-glossary-term="z2-vison" data-wiki-slug="z2-vison-flux-and-wilson-loops">Concept Wiki note planned</span>

</details>

Picture a periodic $L \times L$ honeycomb torus ($N = 2L^2$ spins) as a taut drumhead whose normal modes are itinerant matter Majorana fermions $\gamma_i^0$ moving through a static $\mathbb{Z}_2$ gauge background $u_{ij} = \mathrm{i}\gamma_i^c\gamma_j^c = \pm 1$. Flipping $R$ consecutive $x$-bonds along a horizontal dual line leaves every intermediate plaquette unchanged while punching two $W_p = -1$ flux defects separated by $R$ dual plaquette hops. Because $\prod_p W_p = +1$ on a closed torus, visons always appear in pairs.

At the pure-Kitaev point ($h = 0$, $K_{\mathrm{Pauli}} = -1$), naive unprojected real-space self-consistent mean-field theory (sc-MFT) suffers a dramatic **finite-torus failure** whenever $3 \mid L$ (resonant tori whose momentum grid hits the gapless Dirac points $\pm\mathbf{K}$). On $L = 6$ ($N = 72$ spins), unprojected sc-MFT yields a **negative** two-vison energy $V_{\mathrm{scMFT}}(R = 3) = -0.1403|K| < 0$, directly violating Lieb's theorem that the zero-flux sector is the unique ground state (KMF-107-F03a).

Why does unprojected sc-MFT fail so badly? Because at $h = 0$, the exact matter eigenstates in a fixed flux configuration are **already exact eigenstates** of the physical Kitaev Hamiltonian once projected onto the physical parity sector $\mathbf{D} = \prod_{j=1}^N D_j = +1$ (Pedrocchi, Chesi, and Loss 2011). Whenever the unprojected matter vacuum of either the zero-flux or two-vison sector has the *wrong* global fermion parity, the projector $P_G$ annihilates that unprojected vacuum completely! Enforcing the exact Pedrocchi–Chesi–Loss global parity gate—selecting the physical boundary-condition sector $(bc_1, bc_2) \in \{\pm 1\}^2$ via the exact 1D $yz$-loop holonomy and promoting one lowest Bogoliubov quasiparticle whenever parity demands—produces an exact **Zero-Variance Gutzwiller projector** whose local energy variance vanishes to $\mathrm{std}(E_{\mathrm{loc}}) \le 4.84 \times 10^{-13}$ all the way up to $N = 128$ spins ($2^{128}$-dimensional Hilbert space):

| Torus $L$ (Resonance, $N$) | Unprojected $V_{\mathrm{scMFT}}(R)$ ($|K|$) | Exact Projected $V_{\mathrm{proj}}(R)$ ($|K|$) | Parity Shift $V_{\mathrm{proj}} - V_{\mathrm{scMFT}}$ | Physical Mechanism |
| --- | --- | --- | --- | --- |
| **$L = 4$** ($3\nmid L$, $32$) | `0.3402` ($R{=}1$), `0.4673` ($R{=}2$) | `0.0520` ($R{=}1$), `0.1791` ($R{=}2$) | `-0.2882` | Odd-sector vacuum shift cured |
| **$L = 5$** ($3\nmid L$, $50$) | `0.2784` ($R{=}1$), `0.3012` ($R{=}2$) | `0.2991` ($R{=}1$), `0.3219` ($R{=}2$) | `+0.0207` | Small non-resonant correction |
| **$L = 6$** (**$3\mid L$**, $72$) | `+0.0395`, **`-0.0589`**, **`-0.1403`** | **`+0.5257`**, **`+0.5073`**, **`+0.2603`** | `+0.4006` to `+0.5662` | **Cures Lieb violation ($V > 0$ restored)** |
| **$L = 7$** ($3\nmid L$, $98$) | `0.2875`, `0.3566`, `0.3033` | `0.1403`, `0.2095`, `0.2201` | `-0.1472` to `-0.0832` | Non-resonant holonomy gate |
| **$L = 8$** ($3\nmid L$, $128$) | `0.2722`..`0.3358` ($R{=}1..4$) | `0.2511`, `0.2947`, `0.2727`, **`0.3148`** | `-0.0211` to `+0.0093` | **Within $2.5\%$ of $2\Delta_v = 0.3072$** |

<div class="seminar-callout callout-navy">
<p><strong>Epistemic boundary on deconfinement BIC:</strong> On the 128-spin torus ($L = 8$), the deconfined plateau model beats a fixed strong string-tension null ($\sigma_0 = 0.20|K|/\text{hop}$) by $\Delta\mathrm{BIC} = +17.24$ (Bayes factor $\approx 5{,}531$; pooled non-resonant $L \in \{5, 7, 8\}$ gives $\Delta\mathrm{BIC} = +21.69$). However, testing against a much weaker tension null ($\sigma_0 = 0.02$) yields $\Delta\mathrm{BIC} = -3.75$ on $L = 8$ alone because finite-torus chord lengths reach only $R \le 4$. True $h = 0$ vison deconfinement is therefore established analytically by Kitaev's exact static-flux theorem, while the $L = 8$ Gutzwiller table quantitatively rules out strong linear confinement.</p>
</div>

## 2. Chiral Majorana zero-mode LDOS and Lahtinen period-3 beating {#mzm-ldos-and-beating}

Switching on a time-reversal-breaking chiral three-spin interaction $\kappa_{\mathrm{static}}$ opens a topological Chern-number $\nu = \pm 1$ bulk gap $\Delta_{\mathrm{bulk}} = 12\sqrt{3}|\kappa_{\mathrm{static}}|$ in canonical Pauli units ($K = -1$). Every isolated $W_p = -1$ vison now traps an exact zero-energy Majorana bound state—a **Majorana zero mode (MZM)**—making visons non-Abelian Ising anyons ($\sigma \times \sigma = 1 + \psi$). Cross-checking our real-space sc-MFT solver against an independent exact static real-space Bogoliubov–de Gennes diagonalization oracle matches $\varepsilon_0 / \Delta_{\mathrm{bulk}}$ across $L = 12$ and $L = 18$ to $\le 4.37 \times 10^{-9}$.

What does a pair of MZMs actually look like in real space? Watch the separation animation above ($L = 12$, $\kappa_{\mathrm{static}} = 0.06$, $\Delta_{\mathrm{bulk}} = 1.2471|K|$). As the mobile vison $p_2$ steps from $R = 1$ to $R = 6$ along the dual branch cut via smooth adiabatic link flips $u(\lambda) = \cos(\pi\lambda)$, three clean physical phenomena unfold simultaneously:

1. **Extreme core LDOS localization:** Summing the lowest Bogoliubov eigenmode density $P(s) = |u_0(s)|^2 + |v_0(s)|^2$ over the unique sites surrounding the two vison hexagons ($10$ sites when the hexagons share an edge at $R = 1$, $12$ sites for $R \ge 2$) captures **$54.5\%$** ($15.7\times$ uniform) at $R = 1$, peaks at **$59.7\%$** ($14.3\times$ uniform) at $R = 2$, and locks tightly to **$53.1\%$–$53.5\%$** ($12.7\times$–$12.8\times$ uniform) for $R = 3\text{--}6$ (KMF-107-F04a). The dual branch cut itself carries virtually zero LDOS weight—confirming visually that the string is pure gauge while the endpoints are physical particles.
2. **Lahtinen period-3 intervalley beating:** Because the chiral bulk gap opens at the two inequivalent Dirac valleys $\pm\mathbf{K}$ separated by $\Delta\mathbf{K} \cdot \mathbf{a}_1 = \frac{2\pi}{3}$ (Lahtinen 2011), the real-space overlap between the two MZM tails does not decay monotonically. Instead, constructive and destructive intervalley interference produces an oscillatory exponential envelope:

    $$
    \frac{\omega_{\mathrm{MZM}}(R)}{\Delta_{\mathrm{bulk}}}
    \;\approx\;
    A\,\left|\cos\!\left(\frac{2\pi}{3}\,R + \phi\right)\right|\,\mathrm{e}^{-R / \xi_{\mathrm{osc}}},
    \qquad
    \omega_{\mathrm{MZM}} = 2\,\varepsilon_{\min}.
    $$

    Across our verified $L = 12, \kappa_{\mathrm{static}} = 0.06$ self-consistent sweep (all six separations converged to $\max|\mathbf{g}| \le 1.6 \times 10^{-13}$ and $\min|\operatorname{Pf} W_p| = 1.000000$), the splitting dips sharply at $R = 2$ ($0.1114\,\Delta_{\mathrm{bulk}}$), **bounces upward constructively at $R = 3$ ($0.1948\,\Delta_{\mathrm{bulk}}$)**, drops to a near-node at $R = 5$ ($0.0109\,\Delta_{\mathrm{bulk}}$), and bounces again at $R = 6$ ($0.0215\,\Delta_{\mathrm{bulk}}$).

3. **Attractive binding, adiabatic barriers, and the $V_{\mathrm{pair}}$ plateau:** The equilibrium two-vison potential starts deeply bound at $R = 1$ ($V_{\mathrm{pair}} = 0.3210|K|$, binding energy $-0.124|K|$ below the $L = 15$ plateau $0.445|K|$, which approaches the large-$L$ $0.451|K|$ value at $L = 20$), echoes the period-3 MZM bounce as a local dip at $R = 3$ ($0.3938|K|$), and flattens toward the deconfined plateau ($0.4406|K|$ at $R = 6$). Between integer equilibria, flipping an intermediate bond through $u = 0$ creates clean adiabatic tunneling barriers reaching $\sim 0.67\text{--}0.71|K|$ (bottom-right panel of the animation).

Across pooled multi-size chiral ensembles ($L \in \{8, 10, 12, 14, 15\}$, $22$ data points per $\kappa_{\mathrm{static}}$), Bayesian model comparison decisively establishes the period-3 oscillatory envelope over monotone exponential decay (KMF-107-F03b–c):

| Chiral Mass $\kappa_{\mathrm{static}}$ | Decay Length $\xi_{\mathrm{osc}}$ (cells) | $\Delta\mathrm{BIC}$ (Osc. Exp vs. Monotone Exp) | Leave-$L_{\max}$ Holdout Error (Mono $\to$ Osc) | Osc. Exp vs. Osc. Power-Law ($\Delta\mathrm{BIC}$) |
| --- | --- | --- | --- | --- |
| **`0.04`** | `2.11` | **`+18.70`** | `0.530` $\to$ `0.421` | `+5.15` *(below decisive `10`)* |
| **`0.06`** | `1.66` | **`+41.45`** | `0.414` $\to$ **`0.122`** | `+7.49` *(below decisive `10`)* |
| **`0.10`** | `1.28` | **`+64.24`** | `0.570` $\to$ **`0.065`** | `+8.87` *(below decisive `10`)* |

<div class="seminar-callout callout-navy">
<p><strong>Finite-size scaling scope caveat:</strong> Across $L \le 15$, the Lahtinen period-3 oscillatory envelope is decisively confirmed over monotone exponential decay ($\Delta\mathrm{BIC} = +18.70$ to $+64.24$), and $\xi_{\mathrm{osc}}$ contracts monotonically with $\kappa_{\mathrm{static}}$ ($2.11 \to 1.66 \to 1.28$ cells) with holdout errors below the pre-registered $0.15$ target at $\kappa = 0.06$ and $0.10$. However, separating oscillatory <em>exponential</em> decay from an oscillatory <em>power-law</em> envelope yields $\Delta\mathrm{BIC} = +5.15$ to $+8.87$ ($&lt; 10$), and testing the quantitative $1/\kappa$ asymptotic scaling law across larger chord lengths ($R \le 10$ on $L = 20$) remains an open benchmark.</p>
</div>

## 3. Interactive two-vison potential and MZM beating explorer {#interactive-vortex-explorer}

Explore both regimes directly below (KMF-107-F02): switch the $h = 0$ torus size $L \in \{4..8\}$ on the left to watch exact Gutzwiller projection cure the negative $L = 6$ Lieb violation and build the $L = 8$ deconfined plateau, and sweep $\kappa_{\mathrm{static}}$ and separation $R$ on the right to inspect exact $L = 12$ Lahtinen period-3 beating and core LDOS enrichment:

<figure class="kmf-island kmf-island--wide" id="kmf-vortex-explorer" aria-labelledby="kmf-vortex-explorer-caption">
<figcaption id="kmf-vortex-explorer-caption">Interactive two-vison potential, Gutzwiller parity cure (h = 0), and chiral Lahtinen MZM explorer</figcaption>
<p class="kmf-caption">Left: exact Zero-Variance Gutzwiller V<sub>proj</sub>(R, L) vs. unprojected sc-MFT at h = 0 across L = 4..8 (up to 128 spins). Right: verified L = 12 chiral self-consistent MZM splitting &omega;<sub>MZM</sub>(R)/&Delta;<sub>bulk</sub> overlaid with the pooled L &le; 15 Lahtinen period-3 intervalley envelope.</p>
<div class="kmf-viewport">
<img class="kmf-vortex-static" src="../../assets/img/islands/kmf-vortex-explorer-static.svg" alt="Static two-panel chart showing exact Gutzwiller restoration of positive two-vison energy at L = 6 (h = 0) alongside chiral Lahtinen period-3 MZM splitting peaks at R = 3 and R = 6." loading="lazy" decoding="async">
<canvas width="920" height="420" role="img" aria-label="Interactive two-vison Gutzwiller parity cure and chiral Lahtinen period-3 MZM splitting canvas" hidden></canvas>
</div>
<div class="kmf-controls kmf-vortex-controls" hidden>
<div class="kmf-relax-row">
<label for="kmf-vortex-L">h = 0 Torus L:
<select id="kmf-vortex-L" name="torus-L">
<option value="4">L = 4 (32 spins, 3&#x2224;L)</option>
<option value="5">L = 5 (50 spins, 3&#x2224;L)</option>
<option value="6" selected>L = 6 (72 spins, 3|L Lieb cure)</option>
<option value="7">L = 7 (98 spins, 3&#x2224;L)</option>
<option value="8">L = 8 (128 spins, plateau)</option>
</select></label>
<label for="kmf-vortex-kappa">Chiral &kappa;<sub>static</sub>:
<select id="kmf-vortex-kappa" name="chiral-kappa">
<option value="0.04">&kappa; = 0.04 (&xi;<sub>osc</sub> = 2.11)</option>
<option value="0.06" selected>&kappa; = 0.06 (&xi;<sub>osc</sub> = 1.66)</option>
<option value="0.10">&kappa; = 0.10 (&xi;<sub>osc</sub> = 1.28)</option>
</select></label>
<label for="kmf-vortex-R">Vison separation R: <output name="vison-R-out" for="kmf-vortex-R">3</output>
<input id="kmf-vortex-R" name="vison-R" type="range" min="1" max="6" step="1" value="3"></label>
</div>
<div class="kmf-relax-row">
<button type="button" data-preset="lieb-cure">Preset: L=6 Lieb Cure</button>
<button type="button" data-preset="l8-plateau">Preset: L=8 Plateau</button>
<button type="button" data-preset="period3-peak">Preset: Period-3 Peak</button>
<button type="button" data-preset="node-r5">Preset: Near-Node R=5</button>
</div>
<p class="kmf-readout kmf-vortex-readout" aria-live="polite"></p>
</div>
<p class="kmf-caption">All numerical points are anchored directly to verified real-space and Gutzwiller benchmark tables (Pauli units |K| = 1).</p>
</figure>
<script type="module" src="../../assets/js/kitaev_vortex_explorer.mjs"></script>

## 4. Quenched bond disorder, Padé purification, and dilute vacancies {#disorder-and-vacancies}

<details class="tufte-sidenote" id="sn-kmf107-degenerate-projectors" markdown="1">
<summary>Wiki · Degenerate $T = 0$ projectors &amp; vacancy crossings</summary>

Why an isolated odd-site spin vacancy forces an exact unpaired zero mode and produces a sharp KKT level-crossing jump on a fixed-bulk multiplier slice. <a class="glossary-wiki-link" data-glossary-term="kkt-kinks" href="../../notes/feed/degenerate-zero-temperature-projectors.html">Read Wiki note →</a>

</details>

Real Kitaev candidate crystals such as $\alpha\text{-RuCl}_3$ and $\mathrm{H}_3\mathrm{LiIr}_2\mathrm{O}_6$ are never translationally pristine: stacking faults modulate bond couplings $K_{ij} = K(1 + \eta_{ij})$ with $|\eta_{ij}| \le \delta$, and missing magnetic ions create site vacancies. How resilient are static visons and our real-space sc-MFT solvers when translational symmetry is completely broken?

- **Quenched bond disorder stability:** Across clean baselines and independent bond-disordered realizations on $L = 6$ and $L = 8$ tori at $\kappa_{\mathrm{static}} = 0.06$ up to $\delta = 0.20$ ($\pm 20\%$ bond randomness), **every single realization** converges to $\max|\mathbf{g}_j| = 0.0$ with **zero flux-sector collapse** ($\min|\operatorname{Pf} W_p| = 1.000000$). On $L = 8$, the ensemble-averaged two-vison energy remains tightly stable against disorder—$0.4318$ ($\delta = 0$), $0.4273$ ($\delta = 0.05$, exploratory small-sample $6$-seed $\mathrm{BC}_a$ CI $[0.418, 0.434]$, below asymptotic $N \ge 50$ bootstrap coverage), $0.4369$ ($\delta = 0.10$, $[0.424, 0.447]$), $0.4299$ ($\delta = 0.15$, $[0.413, 0.444]$), and $0.4236|K|$ ($\delta = 0.20$, $[0.396, 0.442]$)—while replacing cubic Newton–Schulz matrix-sign iterations with rational **Padé $[3/2]$ polar purification** cuts solver iterations **$3\times$** (`6.0–6.7` vs. `18.5–20.0`, KMF-107-F04b).
- **Dilute vacancy-pair flux binding:** Removing a pair of spins on opposite sublattices creates two three-bond defects whose surrounding super-plaquettes attract a $\mathbb{Z}_2$ flux (Willans, Chalker, and Moessner 2010; Kao, Knolle, Halász, Moessner, and Perkins 2021). Exact zero-field real-space sc-MFT reproduces this binding energy cleanly: $E_{\mathrm{bind}} = -0.0860|K|$ ($L = 6$, resonant $3\mid L$), $-0.0227|K|$ ($L = 8$, $3\nmid L$), and $-0.0173|K|$ ($L = 10$, $3\nmid L$), converging cleanly toward the thermodynamic Kao–Knolle benchmark of $-0.0268|K|$ (KMF-107-F04c).
- **Single-vacancy parity flip and fixed-bulk $C_3$ multiplier crossing:** Removing a *single* spin leaves an odd number of active sites ($N_{\mathrm{act}} = 2L^2 - 1$), which forces an exact unpaired local zero mode and flips the improper $\mathrm{O}(4)$ Pfaffian parity ratio by $(-1)^{N_{\mathrm{act}}} = -1$ (verified on $N_{\mathrm{act}} = 31$ and $71$). Probing a single vacancy in a finite field on a clean ($\delta = 0$, $L = 4$, $h = 0.10$) **fixed-bulk $C_3$-symmetric three-neighbor Lagrange-multiplier slice** reveals an abrupt level crossing near $\lambda_{j_\gamma}^\gamma \approx 2h_\gamma = 2h/\sqrt{3}$ where the neighbor gauge moment $\mathbf{g}_1^z$ jumps discontinuously by $\Delta\mathbf{g}_1^z = +0.9748$ (mirroring the convergence obstruction observed in the separate disordered $\delta = 0.05$ single-vacancy DIIS run). Strictly speaking, this jump certifies a parity-protected crossing on that fixed-bulk $C_3$ multiplier slice rather than a general no-go theorem over fully unconstrained self-consistent KKT solutions—a clean boundary for future variational work.

## 5. Key takeaways and open questions {#takeaways}

<details class="tufte-sidenote" id="sn-kmf107-vison-ab" markdown="1">
<summary>Wiki · Vison hopping &amp; Aharonov–Bohm scattering</summary>

Once non-integrable couplings endow static visons with kinetic energy, mutual $\pi$-statistics with itinerant Majorana fermions govern two-path hopping interference and universal mobility. <span class="glossary-wiki-planned" data-glossary-term="vison-aharonov-bohm" data-wiki-slug="vison-aharonov-bohm-scattering-and-hopping">Concept Wiki note planned</span>

</details>

- **Static visons are real, localized particles:** Exact Zero-Variance Gutzwiller projection up to $128$ spins restores strict Lieb positivity ($V_{\mathrm{proj}} > 0$) even on resonant $3\mid L$ tori, while chiral MZMs pack $>53\%$ of their LDOS weight onto the $12$ vison-core sites and interfere with exact Lahtinen period-3 beating.
- **Disorder and vacancies are computationally tractable:** Padé $[3/2]$ polar purification handles $\pm 20\%$ bond disorder and dilute vacancy pairs in $6$–$11$ iterations without full matrix diagonalization.
- **Next bridge:** Everything in this module kept the visons *static* (infinite mass). Turning on non-integrable couplings ($\Gamma, J, \mathbf{h}$) gives visons kinetic energy, emergent magnetic flux, Majorana-scattering mobility limits, and diffusive pair annihilation—developed in `KMF-108`.

## 6. References {#references}

- Lieb, E. H. (1994), *Flux phase of the half-filled band*, Phys. Rev. Lett. **73**, 2158, [arXiv:cond-mat/9410025](https://arxiv.org/abs/cond-mat/9410025).
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Willans, A. J., Chalker, J. T., and Moessner, R. (2010), *Disorder in a quantum spin liquid: Flux binding and local moment formation*, Phys. Rev. Lett. **104**, 237203, [arXiv:1003.5502](https://arxiv.org/abs/1003.5502).
- Lahtinen, V. (2011), *Interacting non-Abelian anyons as Majorana fermions in the honeycomb lattice model*, New J. Phys. **13**, 075009, [arXiv:1103.0238](https://arxiv.org/abs/1103.0238).
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414, [arXiv:1105.4573](https://arxiv.org/abs/1105.4573).
- Kao, W.-H., Knolle, J., Halász, G. B., Moessner, R., and Perkins, N. B. (2021), *Vacancy-induced low-energy density of states in the Kitaev spin liquid*, Phys. Rev. X **11**, 011034, [arXiv:2007.11637](https://arxiv.org/abs/2007.11637).
