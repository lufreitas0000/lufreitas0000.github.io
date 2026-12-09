---
id: "pure-kitaev-numerical-dynamics"
sequence_total: 4
sequence_index: 4
sequence_title: "Spin-1/2 Kitaev Honeycomb Layer"
sequence_group: "integrable-kitaev-layer"
topic_code: "KSL-104"
track_id: "pure-kitaev-layer"
title: "Dynamical Structure Factors & Solvers"
subtitle: "Computing $S^{\\alpha\\beta}(\\mathbf{q}, \\omega)$ directly in spin space beyond integrability: canonical manifold averaging, extended-BZ sum rules, mandatory $S_1^z(\\omega)$ sign reversal, four numerical failure modes, and the weak-$[111]$-field flux-mobility crossover"
order: 40
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$; canonical ferromagnetic Pauli $[111]$ Kitaev Hamiltonian $H(h) = -J\\sum_{\\langle ij\\rangle_\\gamma}\\sigma_i^\\gamma\\sigma_j^\\gamma - (h/\\sqrt{3})\\sum_i (\\sigma_i^x + \\sigma_i^y + \\sigma_i^z)$ with isotropic unit exchange $J = 1$ ($K_{\\mathrm{Pauli}} = -J = -1$, bridging directly to Modules 1–3) and $h \\ge 0$. Dynamical spin structure factor $S^{\\alpha\\beta}(\\mathbf{q}, \\omega) = \\frac{1}{N}\\sum_{ij} e^{-\\mathrm{i}\\mathbf{q}\\cdot(\\mathbf{r}_i - \\mathbf{r}_j)}\\int \\mathrm{d}t\\,e^{\\mathrm{i}\\omega t}\\langle\\sigma_i^\\alpha(t)\\sigma_j^\\beta(0)\\rangle$ obeys $\\int \\frac{\\mathrm{d}\\omega}{2\\pi} S^{\\alpha\\beta}(\\mathbf{q}, \\omega) = \\langle\\sigma_{-\\mathbf{q}}^\\alpha\\sigma_{\\mathbf{q}}^\\beta\\rangle$. Primitive vectors $\\mathbf{a}_1 = (1,0)$, $\\mathbf{a}_2 = (1/2, \\sqrt{3}/2)$ and reciprocal vectors $\\mathbf{b}_1, \\mathbf{b}_2$ ($\\mathbf{a}_i\\cdot\\mathbf{b}_j = 2\\pi\\delta_{ij}$); conversion to Gohlke–Moessner–Pollmann (2018): $H_{\\mathrm{Pauli}} = 4H_{\\mathrm{Gohlke}}$ and $h_{\\mathrm{canon}} = 2\\sqrt{3}h_{\\mathrm{sum}}$."
related_modules:
  - "pure-kitaev-kinematics-walks-and-dos"
  - "pure-kitaev-static-numerical-benchmarks"
  - "pure-kitaev-exact-dynamics"
  - "fixed-point-dynamics-and-basins"
source_links:
  - label: "Weiße et al. (2006), Rev. Mod. Phys. 78, 275"
    url: "https://arxiv.org/abs/cond-mat/0504627"
  - label: "Baskaran, Mandal & Shankar (2007), Phys. Rev. Lett. 98, 247201"
    url: "https://arxiv.org/abs/cond-mat/0611547"
  - label: "Knolle et al. (2014), Phys. Rev. Lett. 112, 207203"
    url: "https://arxiv.org/abs/1308.4336"
  - label: "Gohlke, Moessner & Pollmann (2018), Phys. Rev. B 98, 014418"
    url: "https://arxiv.org/abs/1804.06811"
  - label: "Hickey & Trebst (2019), Nat. Commun. 10, 530"
    url: "https://arxiv.org/abs/1805.05953"
tags:
  - "pure-kitaev"
  - "numerical-dynamics"
  - "dynamical-structure-factor"
  - "lanczos"
  - "kpm"
  - "sum-rules"
keywords:
  - "dynamical spin structure factor"
  - "P0-deflated DGKS Lanczos continued fraction"
  - "Chebyshev KPM Jackson vs Lorentz kernel"
  - "Hohenberg-Brinkman f-sum rule"
  - "extended Brillouin zone"
  - "mandatory nearest-neighbor sign reversal"
  - "Kramers-Kronig 3x3 susceptibility bridge"
  - "selective Gamma/Gamma-prime gap softening"
figures:
  - src: "../../assets/img/seminars/cover-ksl-dynamics-and-quenches.svg"
    alt: "Minimalist warm-vellum triptych showing a flipped honeycomb bond creating a vison pair, a Majorana light-cone propagation wedge, and a gapped dynamical structure factor continuum."
    caption: "Dynamical structure factors and solver benchmarks: at left, the dashed crimson flipped bond between sky and ochre vison hexagons illustrates the local spin-flip quench geometry; at center, the crimson impulse arrow and expanding dashed sky-blue wavefronts inside the causal wedge depict real-time Majorana propagation; at right, the crimson threshold marker and sky-shaded spectral continuum represent the gapped dynamical response $S(\\mathbf{q}, \\omega)$ above the two-vison edge."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/pk-m4-bms-sqw-and-sum-rules.png"
    alt: "Three-panel pure-Kitaev numerical dynamics audit showing (a) N = 18 h = 0 S^zz(Gamma, w) decomposed into on-site S_0^z(w) and nearest-neighbor S_1^z(w), exposing the sharp two-flux gap Delta_2 = 0.775 (peak ~16.3 clipped slightly at 15.6) and mandatory high-frequency sign reversal S_1^z(w) < 0 forced by M_1(S_1^z) = 0, (b) solver comparison on N = 12 at Gamma contrasting Exact Full-ED Lehmann and P_0-deflated Lanczos CF (broadening eta, peak ~12.6) against Jackson KPM (narrower kernel width sigma_E, peak ~30) and Lorentz KPM, and (c) finite-size convergence of the two-flux gap Delta_2(N) across N = 8, 12, 18 toward Knolle et al.'s thermodynamic limit 0.262"
    caption: "Certifying pure-spin dynamical solvers at the integrable point $h = 0$: (a) exact $N = 18$ decomposition $S_1^z(\\omega) = \\frac{2}{3}[S^{zz}(\\Gamma,\\omega) - S^{zz}(\\Gamma',\\omega)]$ revealing both the sharp two-flux threshold at $\\Delta_2 = 0.775$ (whose $S^{zz}(\\Gamma, \\Delta_2) \\approx 16.3$ peak extends slightly above the $y = 15.6$ frame cap so the smaller negative high-frequency lobe of $S_1^z(\\omega)$ forced by $M_1(S_1^z) \\equiv 0$ stays clearly visible); (b) $N = 12$ solver audit confirming $P_0$-deflated Lanczos CF matches Exact Full-ED Lehmann identically—Jackson KPM peaks taller ($\\sim 30$ vs. $\\sim 12.6$) solely because its compact-support Gaussian-like kernel width $\\sigma_E = \\pi a / M$ is narrower than the Lorentzian broadening $\\eta$ used in Full-ED/Lanczos while integrating to the same spectral weight and eliminating Lorentz Cauchy wings inside the gap; (c) finite-torus convergence $\\Delta_2 = 1.464 \\to 0.822 \\to 0.775$ toward thermodynamic $\\Delta_2^\\infty \\approx 0.262$."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/pk-m4-field-crossover-sqw.png"
    alt: "Four-panel evolution of the total dynamical spin structure factor trace S_tot(q, w) on the N = 18 periodic torus across [111] fields h = 0, 0.0485, 0.25, and 1.0 at high-symmetry momenta Gamma, K, and Gamma-prime, demonstrating selective Gamma/Gamma-prime gap softening at h = 0.0485 (Delta_Gamma = 0.022 vs Delta_K = 0.187) and the dominant omega = 0 elastic Bragg peak at Gamma and Gamma-prime towering above reopening dispersive single-magnon peaks at h = 0.25 and h = 1.0"
    caption: "Crossing out of the integrable pure-Kitaev layer on the $C_3$-symmetric $N = 18$ ($3\\times 3$) torus across $h \\in \\{0, 0.0485, 0.25, 1.0\\}$: (a) static-flux continuum above $\\Delta_2 = 0.775$ at $h = 0$; (b)–(d) total trace $S_{\\mathrm{tot}}(\\mathbf{q}, \\omega)$ including the broadened $\\omega = 0$ elastic Bragg peak at $\\Gamma$ and $\\Gamma'$, which grows rapidly to $\\sim 150\\text{–}215$ in a $4:1$ $\\Gamma:\\Gamma'$ ratio as uniform $[111]$ magnetization builds—at $h = 0.0485$ (b) field-induced flux mobility selectively collapses the finite-torus dynamical threshold at $\\Gamma$ ($0.0216$) and $\\Gamma'$ while leaving $K$ ($0.1869$) nearly an order of magnitude stiffer, and in the polarized panels (c)–(d) the dominant $\\omega = 0$ elastic Bragg spike towers visually above the reopening inelastic single-magnon peaks at finite $\\omega &gt; 0$ (near $\\omega \\approx 1.6\\text{–}2.6$ at $h = 0.25$ and $\\omega \\approx 1.6, 3.1, 6.2$ at $h = 1.0$)."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "How to compute dynamical spin structure factors $S^{\\alpha\\beta}(\\mathbf{q}, \\omega)$ reliably once a magnetic field breaks integrability: certifying exact diagonalization, deflated Lanczos continued fractions, and Chebyshev-KPM against exact ultra-short-range selection rules, extended-BZ sum rules, and Hohenberg–Brinkman $f$-sum identities—then tracking the selective $\\Gamma/\\Gamma'$ flux-mobility crossover under a $[111]$ field."
glossary_terms:
  - "kitaev-honeycomb-model"
  - "z2-vison"
  - "low-energy-projection"
  - "majorana-clifford"
  - "gutzwiller-projection"
  - "dynamical-structure-factor-sum-rules"
  - "krylov-kpm-ftlm"
---

Exact Majorana Pfaffians give us analytical perfection at $h = 0$, yet the moment we need to test a generic spin-space solver—or turn on even a tiny magnetic field or non-Kitaev exchange that mobilizes the $\mathbb{Z}_2$ visons—we must compute the **dynamical spin structure factor**

$$
\begin{aligned}
S^{\alpha\beta}(\mathbf{q}, \omega)
&= \frac{1}{N}\sum_{i,j=1}^N e^{-\mathrm{i}\mathbf{q}\cdot(\mathbf{r}_i - \mathbf{r}_j)} \\
&\quad \times \int_{-\infty}^{\infty} \mathrm{d}t\,e^{\mathrm{i}\omega t}\,
   \bigl\langle \sigma_i^\alpha(t)\,\sigma_j^\beta(0)\bigr\rangle
\end{aligned}
$$

directly inside the $2^N$-dimensional spin-$1/2$ Hilbert space. On a triangle-free honeycomb lattice at $h = 0$, the exact Hohenberg–Brinkman double commutator $[[\sigma_i^\alpha, H_0], \sigma_j^\alpha] \equiv 0$ forces the nearest-neighbor spectrum $S_1^\alpha(\omega)$ to reverse sign at high frequency—turning $h = 0$ exact sum rules into an unforgiving calibration bench for exact diagonalization, Krylov continued fractions, and Chebyshev-KPM before a $[111]$ magnetic field mobilizes the visons.

## 1. Exact sum rules, extended-BZ geometry, and mandatory $S_1^\alpha(\omega)$ sign reversal {#sum-rules-bms}

All benchmarks below use the ferromagnetic Pauli normalization with isotropic unit exchange $J = 1$ ($K_{\mathrm{Pauli}} = -J = -1$, matching Modules 1–3). On any periodic honeycomb torus with primitive vectors $\mathbf{a}_1 = (1, 0)$, $\mathbf{a}_2 = (1/2, \sqrt{3}/2)$ and reciprocal vectors $\mathbf{b}_1, \mathbf{b}_2$ ($\mathbf{a}_i \cdot \mathbf{b}_j = 2\pi \delta_{ij}$, KSL-104-F01), evaluating $S^{\alpha\beta}(\mathbf{q}, \omega)$ at $T \to 0^+$ requires averaging uniformly over the entire $g_0$-fold degenerate ground manifold $\rho_0 = \frac{1}{g_0}\sum_{m=1}^{g_0} |0_m\rangle\langle 0_m|$. Under $\rho_0$, four exact algebraic identities lock every numerical solver at $h = 0$ to machine precision (maximum residual $\le 9.24 \times 10^{-14}$ across $N = 8, 12, 18$, **[Exact theorem & finite-cluster ED]**):

1. **Ultra-short-range momentum decomposition:** Static $\mathbb{Z}_2$ fluxes force $S^{\alpha\beta}(\mathbf{q}, \omega)$ to collapse onto $\delta_{\alpha\beta}\bigl[S_0^\alpha(\omega) + \cos(\mathbf{q}\cdot\boldsymbol{\delta}_\alpha)\,S_1^\alpha(\omega)\bigr]$, with strictly zero off-flavor weight ($\alpha \neq \beta$). Because the honeycomb $B$-sublattice offset along the $z$-bond is $\boldsymbol{\delta}_z = -(\mathbf{a}_1 + \mathbf{a}_2)/3$ (KSL-104-F01), the zone center $\Gamma = (0, 0)$ satisfies $\cos(\Gamma\cdot\boldsymbol{\delta}_z) = +1$ while the extended-zone point $\Gamma' = \mathbf{b}_1 + \mathbf{b}_2$ satisfies $\cos(\Gamma'\cdot\boldsymbol{\delta}_z) = \cos(-4\pi/3) = -\tfrac{1}{2}$, cleanly separating on-site and nearest-neighbor spectra via

$$
S_0^z(\omega) = \frac{1}{3}\Bigl[S^{zz}(\Gamma, \omega) + 2 S^{zz}(\Gamma', \omega)\Bigr],
\qquad
S_1^z(\omega) = \frac{2}{3}\Bigl[S^{zz}(\Gamma, \omega) - S^{zz}(\Gamma', \omega)\Bigr].
$$

2. **Exact 3-copy Extended Brillouin Zone ($\mathrm{EBZ}_3$) local sum rule:** Because $\frac{1}{3}\sum_{g=0}^2 e^{\mathrm{i}g\mathbf{b}_1\cdot\boldsymbol{\delta}_z} = 0$, averaging $S^{\alpha\alpha}(\mathbf{q}, \omega)$ over the **3-copy extended Brillouin zone** cancels all $i \neq j$ phases identically and recovers $\int \frac{\mathrm{d}\omega}{2\pi} S_{\mathrm{local}}^{\alpha\alpha}(\omega) = 1$. Averaging only over the 1st Brillouin zone leaves an uncancelled $A\leftrightarrow B$ phase residual ($> 0.25$). At the Dirac point $K$, the three bond cosines sum to zero, giving the exact equal-time identity $\frac{1}{3}\sum_\alpha S_{\mathrm{eq}}^{\alpha\alpha}(K) = 1$.
3. **Strictly $\mathbf{q}$-independent $f$-sum rule & mandatory sign reversal of $S_1^\alpha(\omega)$:** Computing the first frequency moment $M_1^{\alpha\alpha}(\mathbf{q}) = \int \frac{\mathrm{d}\omega}{2\pi}\,\omega\,S^{\alpha\alpha}(\mathbf{q}, \omega)$ from the Hohenberg–Brinkman (1974) double commutator $\frac{1}{2N}\langle[[\sigma_{-\mathbf{q}}^\alpha, H_0], \sigma_{\mathbf{q}}^\alpha]\rangle$ yields an exact geometric surprise: for a nearest-neighbor pair $\langle i, j\rangle_\alpha$ on the triangle-free honeycomb lattice, $[\sigma_i^\alpha, H_0]$ acts exclusively on site $i$ and its non-$\alpha$ neighbors $i_\beta, i_\gamma \neq j$, so the double commutator **$[[\sigma_i^\alpha, H_0], \sigma_j^\alpha] \equiv 0$ vanishes identically as an operator** (equivalently, $\sigma_i^\alpha[H_0, \sigma_j^\alpha]$ is a sum of anti-Hermitian three-spin products, forcing its real ground-state expectation to vanish). Letting $b_\gamma = \langle\sigma_i^\gamma\sigma_j^\gamma\rangle_\gamma$ denote the zero-field nearest-neighbor bond correlator,

$$
\begin{aligned}
M_1\bigl(S_1^\alpha\bigr)
&\equiv \int_0^\infty \frac{\mathrm{d}\omega}{2\pi}\,\omega\,S_1^\alpha(\omega) = 0, \\
M_1^{\alpha\alpha}(\mathbf{q})
&= 2\sum_{\gamma \neq \alpha} b_\gamma = -\frac{8}{3}\,e_0(0) \\
&\quad (\text{strictly independent of }\mathbf{q}\text{ on }C_3\text{ tori}).
\end{aligned}
$$

Because $S_1^z(\omega) > 0$ dominates the low-frequency ferromagnetic onset just above the two-flux gap $\Delta_2$ (matching the positive equal-time bond correlator $\int\frac{\mathrm{d}\omega}{2\pi} S_1^z(\omega) = b_z > 0$), $M_1(S_1^z) \equiv 0$ **forces $S_1^z(\omega)$ to cross zero and turn negative at higher frequency**—confirmed vividly on $N = 18$ in KSL-104-F02(a).

4. **Finite-size convergence of the two-flux gap ([Exact finite-cluster ED]):** Across $N = 8, 12, 18$ periodic tori, the exact dynamical threshold drops smoothly from $\Delta_2 = 1.4641$ ($N = 8$, $\pi$-flux ground state) through $0.8225$ ($N = 12$) to $0.7750$ ($N = 18$, pure zero-flux) on its approach to Knolle et al.'s (2014) thermodynamic gap $\Delta_2^\infty \approx 0.262$ (KSL-104-F02(c)).

<details class="tufte-sidenote" id="sn-ksl104-sum-rules" markdown="1">
<summary>Concept Wiki · Structure factor &amp; sum rules</summary>

Exact extended-zone ($\mathrm{EBZ}_3$) weight conservation and the vanishing triangle-free double commutator $M_1(S_1^\alpha) \equiv 0$ impose non-perturbative spectral constraints across both integrable and perturbed Kitaev magnets. <span class="glossary-wiki-planned" data-glossary-term="dynamical-structure-factor-sum-rules" data-wiki-slug="dynamical-structure-factor-sum-rules">Concept Wiki note planned</span>

</details>

## 2. Solver architecture and four numerical failure modes {#solver-falsifiers}

Three complementary spin-space dynamical solvers are cross-checked on $N = 8, 12, 18$ (zeroth-moment continued-fraction residual $\le 6.22\times 10^{-15}$, first-moment residual $\le 3.48\times 10^{-13}$, all-$(\mathbf{q}, h)$ Hohenberg–Brinkman $f$-sum closure $\le 1.34\times 10^{-13}$):

- **Exact Full-ED Lehmann ($N \le 12$, $T \ge 0$):** Dense symmetric eigendecomposition spectral sum serving as the ground-truth oracle, satisfying exact shifted-Gaussian finite-$T$ detailed balance $S(-\omega) = e^{-\beta\omega} S(\omega)$ to $< 10^{-12}$.
- **$P_0$-Deflated DGKS Lanczos Continued Fraction ($N \le 18$, $T = 0$):** Deflates the ground manifold $P_0$ analytically (separating elastic Bragg weight $W_{\mathrm{el}}$ from inelastic continuum), runs double-pass DGKS-reorthogonalized Lanczos, and uses a $4$-state polarization identity for off-diagonal $\alpha \neq \beta$ channels (matching Exact Full-ED Lehmann identically in KSL-104-F02(b)).
- **Chebyshev-KPM (Jackson vs. Lorentz $\sinh$ kernel, Weiße et al. 2006):** Positive compact-support **Jackson** damping ($\sigma_E = \pi a / M$, where $a$ is the spectral half-width and $M$ is the Chebyshev order) eliminates unphysical Lorentzian Cauchy tails inside the two-flux gap ($\omega < \Delta_2$, KSL-104-F02(b), where its sharper width $\sigma_E$ produces a taller peak than Lorentzian-broadened Full-ED/Lanczos at identical integrated weight), while carrying a known analytic first-moment kernel bias $-(1 - g_1) a \mu_1$, where $g_1$ is the first-order Jackson damping factor and $\mu_1$ is the first Chebyshev moment ($1.39\times 10^{-3}$ for Jackson vs. $0.271$ for Lorentz at $N = 8, h = 0.25, \Gamma, M = 240$) compared against exact undamped Chebyshev moments ($\le 3.5 \times 10^{-13}$).

<details class="tufte-sidenote" id="sn-ksl104-krylov-kpm" markdown="1">
<summary>Concept Wiki · Krylov, Jackson-KPM &amp; OFTLM</summary>

Pairing $P_0$-deflated DGKS Lanczos continued fractions with compact-support Jackson Chebyshev expansions separates elastic Bragg peaks from inelastic continua without spurious Cauchy leakage inside spectral gaps. <span class="glossary-wiki-planned" data-glossary-term="krylov-kpm-ftlm" data-wiki-slug="krylov-kpm-ftlm">Concept Wiki note planned</span>

</details>

<details class="tufte-sidenote" id="sn-ksl104-low-energy-proj" markdown="1">
<summary>Concept Wiki · Low-energy projection &amp; realizability</summary>

Auditing ground-manifold completeness ($P_0$), Hermitian positive semidefiniteness of the $3\times 3$ spin tensor, and exact operator compression prevents unphysical kernel artifacts in projected dynamical observables. <a class="glossary-wiki-link" data-glossary-term="low-energy-projection" href="../../notes/feed/low-energy-projection-and-operator-realizability.html">Read Wiki note →</a>

</details>

<div class="seminar-callout callout-crimson">
<p><strong>Four numerical failure modes caught by exact invariants:</strong></p>
<ul>
<li><strong>Degenerate flux-mixing breaks BMS ($N = 12, h = 0$):</strong> Evaluating $S^{zz}$ from a single arbitrary eigenvector inside the $g_0 = 4$ ground manifold (which mixes $1$ flux-free and $3$ stripe-flux states) severely violates ultra-short-range correlations ($\max_{j \notin \mathrm{NN}} |S_{ij}^{zz}| = 0.619$), whereas canonical manifold averaging $\rho_0$ restores BMS to $&lt; 10^{-13}$.</li>
<li><strong>Undeflated elastic Bragg ghosts ($h &gt; 0$):</strong> Running raw Lanczos CF on $\sigma_\Gamma^\alpha |0\rangle$ without analytic $P_0$ deflation leaks incomplete $\omega = 0$ elastic Bragg Ritz weight into spurious low-energy ghosts ($\Delta_{\mathrm{dyn}} \sim 3.6\times 10^{-5}$); explicit $W_{\mathrm{el}} + P_0$ deflation removes them identically.</li>
<li><strong>Under-converged polarization chains break $3\times 3$ PSD:</strong> Even when moments close to machine precision, severely truncated independent 4-state Lanczos chains ($2$ Krylov steps on $N = 8, h = 0.25, \Gamma$) violate Hermitian positive semidefiniteness of the $3\times 3$ spin tensor (minimum eigenvalue $\approx -16.32$ near $\omega \approx 0.651$); converged depth ($80$ steps) restores exact positive semidefiniteness.</li>
<li><strong>Small-$k$ Krylov-Schur ground-manifold omission ($N = 18, h = 0$):</strong> Requesting only $4$ lowest eigenvalues from iterative Arnoldi/Krylov-Schur eigensolvers on the $3\times 3$ torus can silently drop one of the three degenerate topological ground states ($g_0 = 2$ instead of exact $3$), corrupting $C_3$ rotational invariance until full manifold completeness is audited.</li>
</ul>
</div>

## 3. Crossing out of integrability: $[111]$ field flux mobility and magnons {#field-crossover}

Turning on a uniform $[111]$ magnetic field $h > 0$ breaks static flux conservation ($[H(h), W_p] \neq 0$) and connects the pure-Kitaev layer directly to the non-integrable spin-liquid phase diagram (KSL-104-F03, $N = 18$, $h \in \{0, 0.0485, 0.25, 1.0\}$, where $h = 0.0485$ maps Gohlke, Moessner & Pollmann 2018's finite-cylinder estimate $h_{c,\mathrm{FM}} \approx 0.014$ via $h_{\mathrm{canon}} = 2\sqrt{3}\,h_{\mathrm{sum}}$, **[Exact finite-cluster Krylov]**):

- **Selective $\Gamma/\Gamma'$ flux-gap softening ($h = 0.0485$):** As visons acquire field-induced mobility, the finite-torus dynamical threshold collapses nearly $36\times$ at the zone center ($\Delta_{\mathrm{dyn}}(\Gamma) = 0.0216$) and $\Gamma'$, while remaining nearly an order of magnitude stiffer at the Dirac point ($\Delta_{\mathrm{dyn}}(K) = 0.1869$, KSL-104-F03(b)).
- **Mandatory off-diagonal $3\times 3$ Kramers–Kronig susceptibility bridge:** For $h > 0$, off-diagonal components $S^{\alpha\beta}(\mathbf{q}, \omega)$ ($\alpha \neq \beta$) turn on strongly. Reconstructing the longitudinal static susceptibility $\chi_{111} = \frac{2}{3}\sum_{\alpha,\beta} M_{-1,\mathrm{conn}}^{\alpha\beta}(\Gamma)$ from the connected Kramers–Kronig integral $M_{-1,\mathrm{conn}}^{\alpha\beta}(\Gamma) = \int_0^\infty \frac{\mathrm{d}\omega}{\pi\omega} S_{\mathrm{conn}}^{\alpha\beta}(\Gamma, \omega)$ over the full $3\times 3$ tensor matches static finite differences to $2.77\times 10^{-5}$, whereas keeping only the diagonal $\alpha = \beta$ trace fails by a factor of **$20.3\times$**.
- **Elastic Bragg peak and polarized magnons ($h = 0.25 \to 1.0$):** Uniform $[111]$ magnetization builds a dominant $\omega = 0$ elastic Bragg spike in a $4:1$ $\Gamma:\Gamma'$ ratio (reflecting sublattice geometry), towering visually in KSL-104-F03(c)–(d) above the reopening inelastic dispersive single-magnon peaks at finite $\omega > 0$.

| Benchmark Regime ($N = 18$ Torus) | $h$ (Pauli $[111]$) | $\Delta_{\mathrm{dyn}}(\Gamma)$ | $\Delta_{\mathrm{dyn}}(K)$ | Dominant Dynamical Physics |
| :--- | :---: | :---: | :---: | :--- |
| **Pure Kitaev (integrable)** | $0.0000$ | $0.7750$ | $0.7750$ | Strictly immobile fluxes, BMS ultra-short range, $M_1(S_1^\alpha) \equiv 0$ |
| **Near critical benchmark** | $0.0485$ | $0.0216$ | $0.1869$ | Mobile fluxes, selective $\Gamma/\Gamma'$ softening, off-diagonal $S^{\alpha\beta}$ onset |
| **Polarized onset** | $0.2500$ | Reopened | Reopened | $4:1$ $\Gamma:\Gamma'$ elastic Bragg peak, emerging magnon branches |
| **High-field polarized** | $1.0000$ | Sharp gap | Sharp gap | Dispersive spin-wave magnons above $[111]$ ferromagnetic state |

<div class="seminar-callout callout-ochre">
<p><strong>Honest finite-size boundary:</strong> All $h &gt; 0$ dynamical spectra in this module are exact or converged Krylov results on finite periodic tori ($N \le 18$). Thermodynamic-limit extrapolation across the narrow critical window $h \in [0.005, 0.10]$—including whether an intermediate gapless $U(1)$ spin liquid separates the chiral phase from the polarized state (Hickey &amp; Trebst 2019)—and the thermodynamic distinction between isothermal and adiabatic susceptibilities remain active open frontiers beyond small-cluster ED.</p>
</div>

## 4. References {#references}

- Hohenberg, P. C., and Brinkman, W. F. (1974), *Sum rules for the frequency spectrum of linear magnetic chains*, Phys. Rev. B **10**, 128–131.
- Weiße, A., Wellein, G., Alvermann, A., and Fehske, H. (2006), *The kernel polynomial method*, Rev. Mod. Phys. **78**, 275–306, [arXiv:cond-mat/0504627](https://arxiv.org/abs/cond-mat/0504627).
- Baskaran, G., Mandal, S., and Shankar, R. (2007), *Exact Results for Spin Dynamics and Fractionalization in the Kitaev Model*, Phys. Rev. Lett. **98**, 247201, [arXiv:cond-mat/0611547](https://arxiv.org/abs/cond-mat/0611547).
- Knolle, J., Kovrizhin, D. L., Chalker, J. T., and Moessner, R. (2014), *Dynamics of a Two-Dimensional Quantum Spin Liquid: Signatures of Emergent Majorana Fermions and Fluxes*, Phys. Rev. Lett. **112**, 207203, [arXiv:1308.4336](https://arxiv.org/abs/1308.4336).
- Gohlke, M., Moessner, R., and Pollmann, F. (2018), *Dynamical and topological properties of the Kitaev model in a $[111]$ magnetic field*, Phys. Rev. B **98**, 014418, [arXiv:1804.06811](https://arxiv.org/abs/1804.06811).
- Hickey, C., and Trebst, S. (2019), *Emergence of a field-driven $U(1)$ spin liquid in the Kitaev honeycomb model*, Nat. Commun. **10**, 530, [arXiv:1805.05953](https://arxiv.org/abs/1805.05953).
