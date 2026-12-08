---
id: "fixed-point-dynamics-and-basins"
sequence_total: 5
sequence_index: 1
sequence_title: "Phases, Visons & Exact Bounds"
sequence_group: "kitaev-phase-dynamics-and-visons"
topic_code: "KMF-105"
track_id: "non-integrable-kitaev-layer"
title: "Fixed-Point Relaxation & Fractal Basins"
subtitle: "How self-consistent Majorana iterations navigate parameter space: exact two-parameter reduction, Picard sloshing and saddle-escape stability proofs, Newton-type fractal basins, relaxation movies, and the weak $[111]$-field bifurcation"
order: 50
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Unified spin-$1/2$ units ($S_j^a = \\sigma_j^a / 2$, $\\mathbf{S}_j^2 = \\frac{3}{4}\\mathbf{1}$), four Hermitian Majoranas per site $\\{\\gamma_j^\\mu, \\gamma_k^\\nu\\} = 2\\delta_{jk}\\delta^{\\mu\\nu}\\mathbf{1}$ ($\\mu \\in \\{0, x, y, z\\}$), Kitaev single-pair lift $\\hat{\\mathcal{O}}_j^a = \\hat{L}_j^a - \\hat{R}_j^a = (i/2)\\gamma_j^a\\gamma_j^0$, ferromagnetic coupling $K = -|K| < 0$, and real skew static correlation matrix $\\Omega_{pq} = i\\langle\\gamma^p\\gamma^q - \\delta_{pq}\\mathbf{1}\\rangle$."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "fixed-point-dynamics"
  - "fractal-basins"
  - "nonlinear-dynamics"
keywords:
  - "pure Kitaev fixed-point map"
  - "bipartite sloshing 2-cycle"
  - "damped Picard stability"
  - "DIIS Anderson acceleration"
  - "Good Broyden Newton fractal"
  - "Lagrange multiplier nonuniqueness"
  - "mountain-pass barrier saddle"
related_modules:
  - "algebraic-projective-and-field-foundations"
  - "scmft-part1-so4-spin-representations"
  - "scmft-part2-hs-and-grassmannian"
  - "scmft-part3-kkt-constraints-and-models"
  - "scmft-part4-solvers-and-certificates"
  - "bulk-phases-projection-and-rpa"
  - "vortex-properties-ldos-and-interactions"
  - "vortex-dynamics-mobility-and-scattering"
  - "exact-sum-rules-and-topological-constraints"
source_links:
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Wimmer (2012), ACM Trans. Math. Softw. 38, 30"
    url: "https://arxiv.org/abs/1102.3440"
  - label: "Borwein et al. (2012), Canad. J. Math. 64, 961"
    url: "https://arxiv.org/abs/1103.2995"
  - label: "Saheli, Lin, Hu & Krüger (2024), Phys. Rev. B 109, 014407"
    url: "https://arxiv.org/abs/2310.10230"
videos:
  - src: "../../assets/video/scmft_relaxation_smooth_beta10_24fps.mp4"
    poster: "../../assets/video/scmft_relaxation_smooth_beta10_poster.png"
    alt: "Animation showing 1,000 initial seeds relaxing across four solvers at smooth T = 0.1|K| (beta = 10) over pixel-exact fractal basin maps"
    caption: "Smooth finite-temperature relaxation ($T = 0.1|K|$, $\\beta|K| = 10$): $1{,}000$ moving seeds ($4$ steps/s) racing over the zero-interpolation $115{,}200$-seed exact basin maps. Plain Picard locks Quadrant I in a period-2 ping-pong; Damped Picard ($\\eta_{\\mathrm{mix}} = 0.5$) peels every seed smoothly into $\\mathrm{QSL}_\\pm$ with $0\\%$ saddle capture; DIIS and Good Broyden converge $\\approx 4\\times$ faster yet pull amber fractal petals directly onto the unstable trivial saddle $(0, 0)$."
    width: 1280
    height: 840
  - src: "../../assets/video/scmft_relaxation_exact_t0_24fps.mp4"
    poster: "../../assets/video/scmft_relaxation_exact_t0_poster.png"
    alt: "Animation showing 1,000 initial seeds relaxing at exact zero temperature T = 0 over discontinuous basin maps"
    caption: "Discontinuous exact zero-temperature relaxation ($T = 0$): $1{,}000$ seeds racing over the exact $T = 0$ projector map. Damped Picard ($\\eta_{\\mathrm{mix}} = 0.5$) traps the analytical horizontal rectangle $(0, 1) \\times (0, \\bar{u}_0)$ onto the shrunken cycle $\\pm\\frac{1}{3}(1, \\bar{u}_0)$ while seeds above $\\bar{u}_0$ jump to $\\mathrm{QSL}_-$ on step 1; Good Broyden carves self-similar sawtooth triangles escaping $80.2\\%$ of Quadrant I."
    width: 1280
    height: 840
  - src: "../../assets/video/scmft_narrative_explainer_24fps.mp4"
    poster: "../../assets/video/scmft_narrative_explainer_poster.png"
    alt: "Four-act narrative explainer tracing the 60-to-2 reduction, bipartite sloshing, smooth saddle repulsion, and 12-step Damped Picard warmup into Good Broyden polish"
    caption: "Four-act visual synthesis ($\\beta|K| = 10$, $21\\,\\mathrm{s}$): compressing $60$ mean-field parameters onto the hyperbolic saddle surface $E_{\\mathrm{var}}/N = \\frac{3}{8}|K|\\chi_b\\chi_0$, diagnosing Theorem 1 sloshing vs. Theorem 2 saddle repulsion, and illustrating the hybrid $12$-step Damped Picard warm-up into Good Broyden polishing."
    width: 1280
    height: 720
  - src: "../../assets/video/scmft_broyden_newton_flower_zoom_24fps.mp4"
    poster: "../../assets/video/scmft_broyden_newton_flower_zoom_poster.png"
    alt: "Fractal magnification zoom up to 20x into the Good Broyden Newton-flower boundary centered at (0.818, 0.545) at smooth T = 0.1|K|"
    caption: "Good Broyden Newton-flower fractal zoom ($\\beta|K| = 10$, $1\\times \\to 20\\times$ around $(\\chi_b, \\chi_0) = (0.818, 0.545)$): magnifying the zero-interpolation basin boundary exposes self-similar amber unstable-saddle petals woven between $\\mathrm{QSL}_+$ and $\\mathrm{QSL}_-$ domains."
    width: 1280
    height: 720
figures:
  - src: "../../assets/img/gallery/feed/kmf-fixed-point-map-anatomy.svg"
    alt: "Two-panel diagram showing (a) the four deterministic stages of the fixed-point map Phi and (b) the complex Jacobian eigenvalue plane distinguishing Ostrowski contraction, damped Picard stability discs, the non-hyperbolic boundary, and unstabilizable saddle modes with Re(lambda) > 1"
    caption: "Anatomy of the Majorana sc-MFT fixed-point map $\\Phi$: (a) four-stage deterministic evaluation with orthogonal skew retraction and rebuilt Grassmannian tangency check; (b) complex Jacobian spectrum showing why linear mixing $\\eta_{\\mathrm{mix}}$ stabilizes oscillatory modes with $\\operatorname{Re}\\lambda < 1$ while leaving unstable saddle modes with $\\operatorname{Re}\\lambda > 1$ permanently repelling."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/scmft-basins-smooth-beta10-115k.png"
    alt: "Four-panel zero-interpolation basin atlas at smooth T = 0.1|K| comparing Plain Picard, Damped Picard, DIIS vortex fractals, and Good Broyden multi-petaled Newton flowers"
    caption: "Zero-interpolation pixel-exact basin atlas at smooth $\\beta|K| = 10$ ($240 \\times 480 = 115{,}200$ exact trajectories per solver, zero contour smoothing). Even inside negative-energy Quadrant IV ($\\chi_0\\chi_b < 0$), DIIS ($4.3\\%$) and Good Broyden ($3.0\\%$) pull small-amplitude seeds near $(0, 0)$ into amber unstable-saddle petals, whereas Damped Picard ($\\eta_{\\mathrm{mix}} = 0.5$) achieves $100\\%$ $\\mathrm{QSL}_\\pm$ convergence."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/scmft-basins-exact-t0-115k.png"
    alt: "Four-panel zero-interpolation basin atlas at exact T = 0 showing Plain Picard full Q1 trapping, Damped Picard exact horizontal rectangle (0, 1) x (0, ubar_0), DIIS polygons, and Good Broyden sawtooth fractals"
    caption: "Discontinuous exact $T = 0$ basin atlas ($240 \\times 480 = 115{,}200$ exact trajectories per solver). On Quadrant IV, piecewise-constant $\\Phi_{T=0}$ gives $100.0\\%$ $\\mathrm{QSL}_+$ across all four solvers; on Quadrant I, Damped Picard ($\\eta_{\\mathrm{mix}} = 0.5$) reproduces the exact analytical trapping rectangle $\\chi_0 < \\bar{u}_0$ ($52.3\\%$), while Good Broyden carves self-similar sawtooth triangles."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/scmft-weak-field-h012-bifurcation.png"
    alt: "Three-panel weak [111] magnetic field h = 0.12|K| bifurcation diagram over 209 full-Bloch seeds comparing Damped Picard, DIIS mountain-pass barrier capture (25.4%), and converged magnetization versus Lagrange multiplier magnitude"
    caption: "Breaking integrability with a weak uniform $[111]$ field ($h = 0.12|K|$, $209$ full-Bloch seeds, uniform $\\boldsymbol{\\lambda}_0 = \\mathbf{0}, \\mathbf{m}_0 = \\mathbf{0}$). (a)–(b) Initial-seed fate maps (open black circles mark the converged $\\mathrm{POL}$, $\\mathrm{QSL}_+$, and $\\mathrm{Saddle}_+$ fixed points): Damped Picard avoids the newly bifurcated mountain-pass barrier completely ($0/209$), whereas DIIS captures $53/209$ ($25.4\\%$) onto $\\mathrm{Saddle}_\\pm$. (c) Converged $(|\\mathbf{m}^*|, |\\boldsymbol{\\lambda}^*|)$ readout contrasting unique $\\mathrm{QSL}_\\pm$ ($|\\boldsymbol{\\lambda}^*| = 0.2066$) and $\\mathrm{Saddle}_\\pm$ ($0.3534$) plateaus against the open nonunique polarized feasibility ball $|\\boldsymbol{\\lambda}^*| \\in (0, 0.3534)$ whose closed boundary endpoints at $0$ and $0.3534$ (where physical and unphysical polarized states become degenerate) are marked by purple diamonds."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Why self-consistent Majorana mean-field solvers converge, oscillate, or jump between competing phases: reducing the pure-Kitaev map to two exact order parameters, proving when Picard iteration sloshes or escapes unstable saddles, mapping Newton-type fractal basins of attraction, and tracking the weak $[111]$-field bifurcation into a polarized manifold."
glossary_terms:
  - "picard-mixing"
  - "diis-anderson"
  - "good-broyden"
  - "newton-basins"
  - "kkt-kinks"
  - "gaussian-wick"
  - "orthogonal-grassmannian"
  - "two-pi-luttinger-ward"
  - "majorana-clifford"
  - "z2-vison"
  - "kitaev-honeycomb-model"
---

Even at the exactly solvable isotropic pure-Kitaev point ($\mathbf{h} = \mathbf{0}$, $\boldsymbol{\lambda} = \mathbf{0}$), where the entire 60-parameter honeycomb mean-field problem collapses to **two real bond static correlations (covariances)**, iterative solvers behave dramatically differently. Unmixed Picard iteration locks half the seed plane into a nonlinearly stable period-2 limit cycle; damped Picard avoids unstable saddles completely yet converges slowly; and fast quasi-Newton accelerators (DIIS and Good Broyden) sprint roughly $4\times$ faster yet blindly capture unstable high-energy saddles behind genuine Newton-type fractal boundaries.

Formulating the exact two-parameter map $\Phi_\beta(\chi_b, \chi_0)$ (whose deterministic evaluation stages and complex Jacobian stability plane are summarized in KMF-105-F01) establishes stability theorems for fixed-point relaxation, maps pixel-exact fractal basins without contour interpolation, and tracks how a weak $[111]$ magnetic field nucleates a metastable polarized phase and mountain-pass saddle barriers.

## 1. Exact reduction from 60 parameters to a 2D saddle landscape {#exact-reduction}

<details class="tufte-sidenote" id="sn-kmf105-gaussian-wick" markdown="1">
<summary>Wiki · Gaussian Wick energy &amp; Grassmannian manifold</summary>

Evaluating $\widehat{H}_K$ in a quasi-free state $\omega_\Omega$ on the orthogonal Grassmannian $\mathrm{OGr}(2N, 4N)$ generates Direct Hartree, Parallel Fock, and Crossed Fock contractions automatically with exact unit weight. <a class="glossary-wiki-link" data-glossary-term="gaussian-wick" href="../../notes/feed/gaussian-wick-energy.html">Read Wiki note →</a> · <span class="glossary-wiki-planned" data-glossary-term="orthogonal-grassmannian" data-wiki-slug="orthogonal-grassmannian-variational-manifold">Concept Wiki note planned</span>

</details>

Start from the isotropic ferromagnetic pure-Kitaev honeycomb Hamiltonian in unified spin-$\tfrac{1}{2}$ units ($K_x = K_y = K_z = -|K| < 0$):

$$
H_K = -|K| \sum_{\langle i,j\rangle_c} S_i^c S_j^c,
\qquad
\widehat{H}_K = -|K| \sum_{\langle i,j\rangle_c} \hat{O}_i^c \hat{O}_j^c
= \frac{|K|}{4} \sum_{\langle i,j\rangle_c} \gamma_i^c \gamma_i^0 \gamma_j^c \gamma_j^0,
$$

where each directed bond $\langle i, j\rangle_c$ ($i \in A$, $j \in B$, $c \in \{x, y, z\}$) connects sublattice $A$ to sublattice $B$. Evaluating $\widehat{H}_K$ in any quasi-free (Gaussian) state $\omega_\Omega$ with on-site blocks $\mathsf{V}_i^{\mu\nu} = \mathrm{i}\langle\gamma_i^\mu\gamma_i^\nu - \delta^{\mu\nu}\mathbf{1}\rangle$ and directed bond blocks $\mathsf{U}_{ij}^{\mu\nu} = \mathrm{i}\langle\gamma_i^\mu\gamma_j^\nu\rangle$ generates all three Wick contractions per bond (Direct Hartree, Parallel Fock, and Crossed Fock) with exact unit weight in the $2\mathrm{PI}$ Luttinger–Ward functional:

$$
\omega_\Omega(\widehat{H}_K)
= \frac{|K|}{4} \sum_{\langle i,j\rangle_c}
\Bigl[
-\mathsf{V}_i^{c0}\mathsf{V}_j^{c0}
+ \mathsf{U}_{ij}^{cc}\mathsf{U}_{ij}^{00}
- \mathsf{U}_{ij}^{c0}\mathsf{U}_{ij}^{0c}
\Bigr].
$$

On a primitive $2$-site honeycomb cell ($N_{\mathrm{uc}} = N/2$ unit cells, $3N/2$ bonds total), symmetry compresses the search space step by step:

1. **Unrestricted translation-invariant ansatz:** $3 \times 16 = 48$ bond entries plus $2 \times 6 = 12$ on-site entries yield $60$ real covariance variables and $6$ Lagrange multipliers $(\boldsymbol{\lambda}_A, \boldsymbol{\lambda}_B)$.
2. **$C_3$ spin–bond symmetry with uniform sublattices ($\mathbf{h} \parallel [111]$):** Only $5\text{--}6$ mean-field parameters plus $1$ scalar multiplier survive: bond gauge pairing $\chi_b \equiv \mathsf{U}_c^{cc}$, matter hopping $\chi_0 \equiv \mathsf{U}_c^{00}$, cross-hybridization $(\chi_{0b}, \chi_{b0})$, magnetization and gauge residual $(m, g)$, and $\lambda$.
3. **Zero-field unhybridized slice ($\mathbf{h} = \mathbf{0}$, $m = \chi_{0b} = \chi_{b0} = 0$):** Only $(\chi_b, \chi_0;\,\lambda)$ remain, and the exact variational energy per site collapses to a **hyperbolic saddle surface**:

$$
\frac{E_{\mathrm{var}}(\chi_b, \chi_0)}{N} = +\frac{3}{8}|K|\,\chi_b\chi_0.
$$

Negative energy ($E_{\mathrm{var}} < 0$) lives strictly in **Quadrant IV** ($\chi_b > 0, \chi_0 < 0$) and **Quadrant II** ($\chi_b < 0, \chi_0 > 0$), whereas positive energy lives in **Quadrant I** ($\chi_b > 0, \chi_0 > 0$) and **Quadrant III** ($\chi_b < 0, \chi_0 < 0$).

### Exact $8 \times 8 \to 4 \times (2 \times 2)$ Bloch decoupling and closed-form map $\Phi$

Differentiating $\mathcal{E}$ via $\mathbf{A} = 4\nabla_\Omega\mathcal{E}_\lambda$ gives purely inter-sublattice hopping $(\mathbf{A}_{ij})_{00} = +\frac{|K|}{2}\chi_b$ and $(\mathbf{A}_{ij})_{cc} = +\frac{|K|}{2}\chi_0$ with zero on-site blocks at $\lambda = 0$. In crystal momentum $\mathbf{k}$ with structure factor $f(\mathbf{k}) \equiv 1 + \mathrm{e}^{-\mathrm{i}\mathbf{k}\cdot\mathbf{a}_1} + \mathrm{e}^{-\mathrm{i}\mathbf{k}\cdot\mathbf{a}_2}$, the $8 \times 8$ Hermitian Bogoliubov–de Gennes matrix decouples into **one itinerant Dirac matter block** and **three completely flat gauge-dimer blocks**:

$$
\varepsilon_0(\mathbf{k}) = \frac{|K|}{2}|\chi_b|\,|f(\mathbf{k})|,
\qquad
\varepsilon_c(\mathbf{k}) = \frac{|K|}{2}|\chi_0| \quad (c = x, y, z).
$$

Using the exact single-pair thermal expectation $\langle\mathrm{i}\gamma_A\gamma_B\rangle_\beta = -\tanh(\beta\varepsilon/2)$ and the $C_3$ bond average

$$
\frac{1}{3}\sum_c \frac{\mathrm{e}^{\mathrm{i}\mathbf{k}\cdot\boldsymbol{\delta}_c} f(\mathbf{k})}{|f(\mathbf{k})|}
= \frac{|f(\mathbf{k})|}{3}
$$

yields the **exact closed-form self-consistency map** $\mathbf{x} = (\chi_b, \chi_0)^T \mapsto \Phi_\beta(\mathbf{x})$:

$$
\begin{aligned}
\Phi_{\beta, b}(\chi_b, \chi_0)
  &= -\tanh\!\left(\frac{\beta|K|\chi_0}{4}\right)
  \xrightarrow{\beta \to \infty} -\operatorname{sgn}(\chi_0), \\[4pt]
\Phi_{\beta, 0}(\chi_b, \chi_0)
  &= -\frac{A_{\mathrm{uc}}}{3}\int_{\mathrm{BZ}}\frac{\mathrm{d}^2 k}{(2\pi)^2}\,
     |f(\mathbf{k})|\,\tanh\!\left(\frac{\beta|K|\chi_b|f(\mathbf{k})|}{4}\right) \\
  &\xrightarrow{\beta \to \infty} -\bar{u}_0\,\operatorname{sgn}(\chi_b),
\end{aligned}
$$

where $A_{\mathrm{uc}} = \frac{\sqrt{3}}{2}$ normalizes the Brillouin-zone measure and $\bar{u}_0 \equiv \frac{1}{3}W_3(1) \approx 0.5248657458506$ is Borwein's $3$-step uniform random-walk moment. Because $\mathcal{H}(\mathbf{k})$ at $\lambda = 0$ is purely bipartite, every on-site covariance block vanishes identically ($\mathsf{V}_A = \mathsf{V}_B \equiv \mathbf{0} \implies \mathbf{g} \equiv \mathbf{0}$), enforcing **Flat-Band Gauge Neutrality** ($\lambda^* = 0$ uniquely maximizes the concave quadratic dual dome $d_{\mathrm{quad}}(\lambda)$), as illustrated in KMF-105-F02.

<figure class="tufte-fullwidth-figure labeled-svg data-plot">
  <img src="../../assets/img/seminars/scmft-fig07-bloch-modes-and-wick-channels.png" alt="Two-panel Warm Parchment diagram showing (a) the exact 8x8 -> 4x(2x2) Bloch-decoupled Majorana spectrum at beta|K|=10 and (b) the three 2PI Wick contractions separating inactive Direct Hartree and Crossed Fock channels from the active Parallel Fock term" loading="lazy" decoding="async">
  <figcaption>Exact $8 \times 8 \to 4 \times (2 \times 2)$ Bloch decoupling and active $2\mathrm{PI}$ Wick channels at $\beta|K| = 10$ ($h = 0$): (a) one dispersive Dirac matter branch $\varepsilon_0(\mathbf{k}) = \frac{|K|}{2}|\chi_b|\,|f(\mathbf{k})|$ pairs with three strictly flat gauge-dimer bands $\varepsilon_{x,y,z}(\mathbf{k}) = \frac{|K|}{2}|\chi_0|$; (b) on each directed bond, Direct Hartree and Crossed Fock vanish identically at $h = 0$, leaving only Parallel Fock to drive the hyperbolic saddle surface.</figcaption>
</figure>

## 2. Gauge twins $\mathrm{QSL}_\pm$ vs. energy sign, and Parseval's exact saddle spectrum {#gauge-and-linear-stability}

For $\beta|K| > 4$, the equation $\Phi_\beta(\mathbf{x}_*) = \mathbf{x}_*$ admits **exactly three fixed points**: the two ground-state minima $\mathrm{QSL}_+$ ($\chi_b^* > 0, \chi_0^* < 0$; at $T=0$, $\mathbf{x}_+^* = (+1, -\bar{u}_0)^T$ with $E_{\mathrm{MF}}/N = -\frac{|K|}{8}W_3(1) \approx -0.196825|K|$, matching Kitaev's exact energy density), its mirror $\mathrm{QSL}_-$ ($\mathbf{x}_-^* = -\mathbf{x}_+^*$), and the trivial high-energy saddle $(0, 0)$ at $E_{\mathrm{MF}} = 0$ (KMF-105-F03).

Flipping all four Majoranas on sublattice $A$ via $U_A : \gamma_{A,\mathbf{r}}^\mu \mapsto -\gamma_{A,\mathbf{r}}^\mu$, $\gamma_{B,\mathbf{r}}^\mu \mapsto +\gamma_{B,\mathbf{r}}^\mu$ leaves every local parity $D_j = \gamma_j^x\gamma_j^y\gamma_j^z\gamma_j^0$ invariant ($(-1)^4 = +1$) and every physical spin operator $\hat{O}_j^a$ invariant ($(-1)^2 = +1$)—even in an arbitrary magnetic field—while flipping $(\chi_b, \chi_0) \mapsto (-\chi_b, -\chi_0)$. Thus $\mathrm{QSL}_+$ and $\mathrm{QSL}_-$ are **gauge copies of the exact same physical spin liquid** (identical energy, plaquette flux $\mathcal{W}_p = (\pm 1)^6 = +1$, and Dirac spectrum). Crucially, restricting initial seeds to $\chi_b > 0$ mods out only this $\mathbb{Z}_2$ duplicate while retaining **both** the negative-energy attractive valley (Quadrant IV, $\chi_0 < 0$) and the positive-energy repulsive hill (Quadrant I, $\chi_0 > 0$)—essential as a realistic test because attractive signs are unknown beforehand in 54-parameter extended magnets.

Differentiating $\Phi_\beta$ at the trivial saddle $(0, 0)$ uses the exact Parseval identity

$$
\frac{A_{\mathrm{uc}}}{3}\int_{\mathrm{BZ}}\frac{\mathrm{d}^2 k}{(2\pi)^2}\,|f(\mathbf{k})|^2
= \frac{1}{3}(1^2 + 1^2 + 1^2) = 1,
$$

giving with zero approximation:

$$
\begin{aligned}
J_\Phi(0, 0) &= -\frac{\beta|K|}{4}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \\[4pt]
\operatorname{spec}\bigl(J_\Phi(0, 0)\bigr)
  &= \left\{\,\lambda_+ = +\frac{\beta|K|}{4},\;\; \lambda_- = -\frac{\beta|K|}{4}\,\right\}.
\end{aligned}
$$

At smooth $\beta|K| = 10$ ($T = 0.1|K|$), the saddle has one **repelling QSL eigenvector** $v_+ \propto (1, -1)^T$ with $\lambda_+ = +2.5 > +1$ and one **oscillatory sloshing eigenvector** $v_- \propto (1, +1)^T$ with $\lambda_- = -2.5 < -1$. At the $\mathrm{QSL}_\pm$ minima ($\mathbf{x}_+^* \approx (0.8605, -0.5181)^T$), the spectral radius drops to $\rho(J_\Phi(\mathbf{x}_+^*)) \approx 0.267 \ll 1$, making both minima strongly contracting.

<figure class="tufte-fullwidth-figure labeled-svg data-plot">
  <img src="../../assets/img/seminars/scmft-fig08-thermal-pitchfork-and-gauge-twins.png" alt="Two-panel figure showing (a) self-consistent order parameters |chi_b(T)|, |chi_0(T)|, and variational energy emerging continuously below T_c = 0.25|K|, and (b) the sublattice-A Z2 gauge transformation mapping QSL+ to QSL- while preserving parity, spin, flux, and energy" loading="lazy" decoding="async">
  <figcaption>Thermal pitchfork bifurcation and exact $\mathbb{Z}_2$ gauge twins: (a) continuous emergence of bond gauge pairing $|\chi_b^*(T)|$, matter hopping $|\chi_0^*(T)|$, and negative variational energy below $T_c = 0.25|K|$ ($\beta|K| = 4$); (b) sublattice-$A$ sign reversal $U_A$ exchanges $\mathrm{QSL}_+$ and $\mathrm{QSL}_-$ while leaving local parity $D_j$, physical spin operators $\hat{O}_j^a$, plaquette flux $\mathcal{W}_p = +1$, and Dirac eigenvalues identically invariant.</figcaption>
</figure>

## 3. Constructive stability theorems across four fixed-point solvers {#four-solvers}

<details class="tufte-sidenote" id="sn-kmf105-picard" markdown="1">
<summary>Wiki · Picard iteration &amp; linear mixing</summary>

Why unmixed Picard steps lock onto period-2 sloshing while linear mixing $\eta_{\mathrm{mix}}$ stabilizes oscillatory modes without ever capturing an unstable saddle. <a class="glossary-wiki-link" data-glossary-term="picard-mixing" href="../../notes/feed/picard-iteration-and-linear-mixing.html">Read Wiki note →</a>

</details>

Applying four standard iterative solvers to the exact same map $\Phi$ reveals why speed and basin fidelity trade off sharply.

<div class="seminar-callout callout-crimson">
<p><strong>Theorem 1 (Plain Picard Bipartite Sloshing 2-Cycle).</strong> For every $\beta|K| > 4$ (and at $T = 0$), Plain Picard $\mathbf{x}_{k+1} = \Phi(\mathbf{x}_k)$ leaves the positive-energy union $Q_{\mathrm{I}} \cup Q_{\mathrm{III}} = \{\chi_0\chi_b > 0\}$ strictly invariant: every seed in $Q_{\mathrm{I}}$ ping-pongs between $Q_{\mathrm{I}}$ and $Q_{\mathrm{III}}$ forever, converging monotonically to a <strong>nonlinearly stable period-2 limit cycle</strong> $\mathbf{x}_{\mathrm{trap}} \leftrightarrow -\mathbf{x}_{\mathrm{trap}}$ (two-step contraction $\mu_2 \approx 0.071$ at $\beta|K| = 10$, and $\mu_2 = 0$ at $T = 0$).</p>
</div>

<details class="seminar-proof-toggle">
<summary>Constructive proof of Theorem 1</summary>
<p>Because both $\tanh$ and the BZ integral $F_\beta(\chi_b)$ are odd and strictly increasing on $(0, \infty)$, any seed $(\chi_b, \chi_0) \in Q_{\mathrm{I}}$ maps strictly into $Q_{\mathrm{III}}$ on step 1 and back into $Q_{\mathrm{I}}$ on step 2, so no orbit can ever enter $Q_{\mathrm{II}}$ or $Q_{\mathrm{IV}}$. The two-step map $\Psi \equiv \Phi \circ \Phi$ on $Q_{\mathrm{I}}$ decouples the two coordinates completely:</p>

$$
\begin{aligned}
\Psi(\chi_b, \chi_0)
  = \Bigl(&\tanh\!\bigl(\tfrac{\beta|K|}{4} F_\beta(\chi_b)\bigr), \\
          &F_\beta\!\bigl(\tanh(\tfrac{\beta|K|}{4}\chi_0)\bigr)\Bigr).
\end{aligned}
$$

<p>Each 1D coordinate map is strictly increasing, concave on $(0, \infty)$, bounded above by $(1, \bar{u}_0)$, and has slope $(\beta|K|/4)^2 > 1$ at the origin. Hence each coordinate possesses a unique globally attracting fixed point in $(0, \infty)$, defining the attracting period-2 cycle $\mathbf{x}_{\mathrm{trap}} \leftrightarrow -\mathbf{x}_{\mathrm{trap}}$. Physically, this is universal Hartree–Fock / bipartite sublattice "sloshing": whenever two channels couple off-diagonally via an indefinite quadratic energy $+uv$, an unmixed step flips both signs simultaneously across zero.</p>
</details>

<div class="seminar-callout callout-teal">
<p><strong>Theorem 2 (Selective Damping with Exact Saddle Repulsion).</strong> Under Damped Picard $\Phi_{\eta_{\mathrm{mix}}}(\mathbf{x}) = (1 - \eta_{\mathrm{mix}})\mathbf{x} + \eta_{\mathrm{mix}}\Phi(\mathbf{x})$ with linear mixing parameter $\eta_{\mathrm{mix}} \in (0, 1)$ (denoted $\alpha$ in legacy solver APIs), every Jacobian eigenvalue maps linearly via $\mu(\lambda) = 1 - \eta_{\mathrm{mix}} + \eta_{\mathrm{mix}}\lambda$. Consequently: (1) any oscillatory mode $\operatorname{Re}\lambda < 1$ is stabilized ($|\mu| < 1$) for $0 < \eta_{\mathrm{mix}} < 2(1 - \operatorname{Re}\lambda)/|1 - \lambda|^2$; (2) <strong>no unstable saddle mode $\operatorname{Re}\lambda > 1$ can ever be stabilized</strong> ($\operatorname{Re}\mu = 1 + \eta_{\mathrm{mix}}(\operatorname{Re}\lambda - 1) > 1$).</p>
</div>

At smooth $\beta|K| = 10$, choosing $\eta_{\mathrm{mix}} = 0.5 < \frac{4}{7} \approx 0.5714$ maps $\lambda_- = -2.5 \mapsto \mu_- = -0.75$ (damping the sloshing mode cleanly) while keeping $\lambda_+ = +2.5 \mapsto \mu_+ = +1.75$ (strictly repelling every trajectory off the saddle, KMF-105-F01b and KMF-105-F04a). As a result, **$100\%$ of generic smooth seeds** reach $\mathrm{QSL}_\pm$ with $0\%$ saddle capture, separated only by a smooth 1D stable manifold inside $Q_{\mathrm{I}}$.

<div class="seminar-callout callout-navy">
<p><strong>Proposition 3 (Exact Analytical Trapping Rectangle at Discontinuous $T = 0$).</strong> At exact $T = 0$, Damped Picard ($\eta_{\mathrm{mix}} \in (0, 1)$) maps $(\chi_b, \chi_0) \in Q_{\mathrm{I}}$ into $Q_{\mathrm{III}}$ on step 1 if and only if $\chi_b < \frac{\eta_{\mathrm{mix}}}{1 - \eta_{\mathrm{mix}}}$ and $\chi_0 < \frac{\eta_{\mathrm{mix}}}{1 - \eta_{\mathrm{mix}}}\bar{u}_0$. Every seed inside that rectangle contracts at geometric rate $(1 - \eta_{\mathrm{mix}})^2$ onto a shrunken period-2 cycle $\mathbf{x}_{\mathrm{cycle},\eta_{\mathrm{mix}}} = \pm\frac{\eta_{\mathrm{mix}}}{2 - \eta_{\mathrm{mix}}}(1, \bar{u}_0)^T$. At $\eta_{\mathrm{mix}} = 0.5$, the exact trapping set inside $(0, 1]^2$ is the horizontal rectangle $(0, 1) \times (0, \bar{u}_0)$ (analytical area fraction $\bar{u}_0 = 52.49\%$), while every seed with $\chi_0 > \bar{u}_0$ jumps into $\mathrm{QSL}_-$ on step 1.</p>
</div>

<details class="seminar-proof-toggle">
<summary>Constructive verification of Proposition 3</summary>
<p>Because $\Phi_{T=0}(\chi_b, \chi_0) = (-\operatorname{sgn}\chi_0, -\bar{u}_0\operatorname{sgn}\chi_b)^T$ is locally constant inside $Q_{\mathrm{I}}$ and $Q_{\mathrm{III}}$, one damped step gives $(1-\eta_{\mathrm{mix}})\chi_b - \eta_{\mathrm{mix}}$ and $(1-\eta_{\mathrm{mix}})\chi_0 - \eta_{\mathrm{mix}}\bar{u}_0$. Both flip negative precisely on $\chi_b < \frac{\eta_{\mathrm{mix}}}{1-\eta_{\mathrm{mix}}}$ and $\chi_0 < \frac{\eta_{\mathrm{mix}}}{1-\eta_{\mathrm{mix}}}\bar{u}_0$. Setting $\Phi_{\eta_{\mathrm{mix}}}(+\mathbf{x}) = -\mathbf{x}$ solves $(2-\eta_{\mathrm{mix}})\mathbf{x} = \eta_{\mathrm{mix}}(1, \bar{u}_0)^T$, and the two-step map</p>

$$
\Phi_{\eta_{\mathrm{mix}}}^2(\mathbf{x})
= (1-\eta_{\mathrm{mix}})^2 \mathbf{x}
  + \eta_{\mathrm{mix}}(1-\eta_{\mathrm{mix}})(1, \bar{u}_0)^T
$$

<p>contracts linearly toward $\mathbf{x}_{\mathrm{cycle},\eta_{\mathrm{mix}}}$ while keeping every iterate inside the rectangle.</p>
</details>

<figure class="tufte-fullwidth-figure labeled-svg data-plot">
  <img src="../../assets/img/seminars/scmft-fig09-damping-stability-window-and-cobweb.png" alt="Two-panel plot showing (a) Theorem 2 stability window 0 < eta_mix < 4/7 against saddle multiplier mu_+ > 1 and Proposition 3 T=0 trapping fraction, and (b) Theorem 1 monotone 2-step cobweb attracting Q1 seeds to the period-2 cycle at chi_b,trap ~ 0.8605" loading="lazy" decoding="async">
  <figcaption>Selective damping window and undamped sloshing cobweb (plot horizontal axis uses the legacy code symbol $\alpha \equiv \eta_{\mathrm{mix}}$): (a) at $\beta|K| = 10$, linear mixing $\eta_{\mathrm{mix}} \in (0, 4/7)$ pulls the oscillatory eigenvalue $|\mu_-(\eta_{\mathrm{mix}})|$ below $1$ while keeping the saddle eigenvalue $\mu_+(\eta_{\mathrm{mix}}) > 1$ strictly repelling, contrasted against the discontinuous $T = 0$ trapping area fraction from Proposition 3; (b) at $\eta_{\mathrm{mix}} = 1$, the decoupled concave two-step map $\Psi_b$ pulls Quadrant I seeds monotonically onto the period-2 cycle $\chi_{b,\mathrm{trap}}^* \approx 0.8605$.</figcaption>
</figure>

### Why DIIS and Good Broyden are $4\times$ faster—yet energy-blind and fractal

<details class="tufte-sidenote" id="sn-kmf105-diis-broyden" markdown="1">
<summary>Wiki · DIIS / Anderson &amp; Good Broyden</summary>

Residual-history extrapolation and rank-1 secant inverse-Jacobian updates accelerate convergence near smooth roots but treat unstable saddles as equally valid fixed points. <a class="glossary-wiki-link" data-glossary-term="diis-anderson" href="../../notes/feed/diis-and-anderson-acceleration.html">DIIS &amp; Anderson →</a> · <a class="glossary-wiki-link" data-glossary-term="good-broyden" href="../../notes/feed/good-broyden-quasi-newton.html">Good Broyden →</a>

</details>

**DIIS / Anderson acceleration** solves the $m$-step regularized KKT Gram system minimizing $\|\sum_{j=1}^m c_j r_j\|_2^2$ subject to $\sum_j c_j = 1$ ($r_j \equiv \Phi(\mathbf{x}_j) - \mathbf{x}_j$), and **Good Broyden** updates an inverse-Jacobian approximation $H_k \approx [J_R(\mathbf{x}_k)]^{-1}$ by the minimum-Frobenius rank-1 secant formula:

$$
H_{k+1} = H_k + \frac{(s_k - H_k y_k)\,s_k^T H_k}{s_k^T H_k y_k},
\qquad
s_k = \mathbf{x}_k - \mathbf{x}_{k-1},\;\; y_k = r_k - r_{k-1}.
$$

Both cut median iterations by more than $4\times$ ($34 \to 8\text{--}9$ steps at $\beta|K| = 10$; $2$ steps at $T = 0$), yet share two profound dynamical hazards:

1. **Energy blindness:** Any quasi-Newton root-finder converges superlinearly to *every* root of $R(\mathbf{x}) = \mathbf{0}$ where $J_R(\mathbf{x}_*) = J_\Phi(\mathbf{x}_*) - \mathbf{1}$ is invertible. At the unstable high-energy saddle $(0, 0)$, $\operatorname{spec}(J_R(0,0)) = \{+1.5, -3.5\}$ has no zero eigenvalue—so DIIS and Broyden treat $(0, 0)$ as an equally valid attractor!
2. **Newton-type fractal folding:** Near collinear residual triples ($\det\Omega \to 0$ in DIIS) or vanishing secant denominators ($s_k^T H_k y_k \to 0$ in Broyden), nonlinear extrapolation weights fold trajectories across basin separatrices, generating swirling vortex filaments (DIIS) and multi-petaled Newton flowers (Broyden) that even invade negative-energy Quadrant IV near the origin.

## 4. Pixel-exact basin atlas and interactive phase portrait {#basins-and-canvas}

<details class="tufte-sidenote" id="sn-kmf105-newton-basins" markdown="1">
<summary>Wiki · Newton-type basins of attraction</summary>

Why fractal-like convergence maps diagnose properties of the nonlinear root-finding algorithm rather than physical time evolution or thermodynamic phase probabilities. <a class="glossary-wiki-link" data-glossary-term="newton-basins" href="../../notes/feed/newton-type-basins-of-attraction.html">Read Wiki note →</a>

</details>

Because quasi-Newton basin boundaries exhibit self-similar Newton-type fractal structure down to single-pixel grid spacing, interpolating contours from a coarse seed mesh imposes false continuity. Evaluating **every pixel of a fine uniform seed grid independently** yields an assumption-free basin atlas down to pixel resolution (KMF-105-F07 and KMF-105-F08):

| Regime | Solver | Quadrant IV ($\chi_0 < 0$) | Quadrant I ($\chi_0 > 0$) | Median Steps | Boundary Edges (Q4 / Q1) |
| --- | --- | --- | --- | --- | --- |
| **Smooth $\beta = 10$** | Plain Picard ($\eta_{\mathrm{mix}}=1.0$) | `100.0%` QSL$_+$ | `100.0%` period-2 trap | `10.0` | `0` / `0` |
| **Smooth $\beta = 10$** | Damped Picard ($\eta_{\mathrm{mix}}=0.5$) | `100.0%` QSL$_+$ | `32.5%` QSL$_+$, `67.5%` QSL$_-$, **`0%` saddle** | `34.0` | `0` / `385` (1D curve) |
| **Smooth $\beta = 10$** | DIIS ($m=3$, $\eta_{\mathrm{mix}}=0.5$) | `94.3%` QSL$_+$, **`4.3%` saddle**, `1.4%` QSL$_-$ | `15.4%` QSL$_+$, `17.7%` QSL$_-$, **`66.9%` saddle** | `8.0` | `975` / `5,587` (vortex fractal) |
| **Smooth $\beta = 10$** | Good Broyden ($\eta_{\mathrm{mix}}=0.5$) | `95.2%` QSL$_+$, **`3.0%` saddle**, `1.8%` QSL$_-$ | `20.6%` QSL$_+$, `41.2%` QSL$_-$, **`38.3%` saddle** | `9.0` | `928` / `5,316` (petal fractal) |
| **Exact $T = 0$** | Plain Picard ($\eta_{\mathrm{mix}}=1.0$) | `100.0%` QSL$_+$ | `100.0%` period-2 trap | `1.0` | `0` / `0` |
| **Exact $T = 0$** | Damped Picard ($\eta_{\mathrm{mix}}=0.5$) | `100.0%` QSL$_+$ | `0.2%` QSL$_+$, `47.5%` QSL$_-$, **`52.3%` rect. trap** | `27.0` | `0` / `366` ($\chi_0 = \bar{u}_0$) |
| **Exact $T = 0$** | DIIS ($m=3$, $\eta_{\mathrm{mix}}=0.5$) | `100.0%` QSL$_+$ | `7.3%` QSL$_+$, `57.2%` QSL$_-$, `35.5%` trap | `2.0` | `0` / `706` |
| **Exact $T = 0$** | Good Broyden ($\eta_{\mathrm{mix}}=0.5$) | `100.0%` QSL$_+$ | `16.1%` QSL$_+$, `64.1%` QSL$_-$, `19.8%` trap | `2.0` | `0` / `1,158` (sawtooth) |

Use the interactive canvas below (KMF-105-F05) to step through the synchronized multi-seed race, adjust the linear mixing parameter $\eta_{\mathrm{mix}}$, switch between smooth $\beta = 10$ and discontinuous $T = 0$, or select a single solver and click anywhere in the plane to drop your own test seed:

<figure class="kmf-island kmf-island--wide" id="kmf-relaxation" aria-labelledby="kmf-relaxation-caption">
<figcaption id="kmf-relaxation-caption">Interactive pure-Kitaev 2-parameter relaxation lab: Plain Picard vs. Damped Picard vs. DIIS vs. Good Broyden</figcaption>
<p class="kmf-caption">Exact 2-parameter pure-Kitaev map Φ(χ<sub>b</sub>, χ<sub>0</sub>) initialized from a uniform ensemble in χ<sub>b</sub> &gt; 0. Switch to a single-solver view and click anywhere on the canvas to probe fractal petals and trapping edges directly.</p>
<div class="kmf-viewport">
<img src="../../assets/img/islands/scmft-relaxation-static.svg" alt="Static 2x2 phase portrait at T = 0.1|K| showing Plain Picard period-2 trapping, Damped Picard 100% convergence to QSL±, and DIIS/Broyden fast convergence alongside unstable-saddle capture at (0, 0)." loading="lazy" decoding="async">
<canvas width="760" height="680" role="img" aria-label="Interactive pure-Kitaev 2-parameter mean-field relaxation phase portrait" hidden></canvas>
</div>
<div class="kmf-controls" hidden>
<div class="kmf-relax-row">
<button type="button" id="kmf-rel-play">Play</button>
<button type="button" id="kmf-rel-prev">Step −1</button>
<button type="button" id="kmf-rel-next">Step +1</button>
<button type="button" id="kmf-rel-reset">Reset</button>
<label for="kmf-rel-step">Step k: <output for="kmf-rel-step">0</output> <input id="kmf-rel-step" type="range" min="0" max="40" step="1" value="0"></label>
</div>
<div class="kmf-relax-row">
<label for="kmf-rel-regime">Regime:
<select id="kmf-rel-regime">
<option value="smooth" selected>Smooth T = 0.1|K| (β = 10, saddle at 0)</option>
<option value="t0">Exact T = 0 (discontinuous projector)</option>
</select></label>
<label for="kmf-rel-view">View:
<select id="kmf-rel-view">
<option value="race" selected>2×2 All-Solvers Race</option>
<option value="picard_plain">Single: Plain Picard (η<sub>mix</sub> = 1)</option>
<option value="picard_damped">Single: Damped Picard</option>
<option value="diis">Single: DIIS / Anderson (m = 3)</option>
<option value="broyden">Single: Good Broyden</option>
</select></label>
<label for="kmf-rel-alpha">Mixing η<sub>mix</sub>: <output for="kmf-rel-alpha">0.50</output> <input id="kmf-rel-alpha" type="range" min="0.10" max="1.00" step="0.05" value="0.50"></label>
<label><input id="kmf-rel-trails" type="checkbox" checked> Trails</label>
</div>
<p class="kmf-readout" id="kmf-relaxation-readout" aria-live="polite"></p>
</div>
<p class="kmf-caption">Operational recipe: pair multi-seed Damped Picard warm-up (to escape unstable saddles and barriers) with DIIS or Good Broyden polish (to reach 10<sup>−12</sup> precision rapidly), audited by energy ranking and Four-Gate certificates.</p>
</figure>
<script type="module" src="../../assets/js/kitaev_relaxation_flow.mjs"></script>

## 5. Breaking integrability: weak $[111]$ field bifurcation and visualization protocol {#weak-field-bifurcation}

<details class="tufte-sidenote" id="sn-kmf105-degenerate-projectors" markdown="1">
<summary>Wiki · Degenerate $T = 0$ projectors &amp; KKT kinks</summary>

How zero-temperature spectral discontinuities and nonunique multiplier feasibility balls produce Danskin kinks and sharp saddle-capture thresholds. <a class="glossary-wiki-link" data-glossary-term="kkt-kinks" href="../../notes/feed/degenerate-zero-temperature-projectors.html">Read Wiki note →</a>

</details>

Turn on a uniform Zeeman field $\mathbf{h} = h\,\hat{\mathbf{n}}_{[111]}$ ($h > 0$, spin-$\tfrac{1}{2}$ units) and relax the full coupled Bloch equations $(\chi_b, \chi_0, \chi_{0b}, \chi_{b0}, m, g;\,\lambda)$ starting from the same 2D initial-seed plane $(\chi_b, \chi_0)$ with uniform $\boldsymbol{\lambda}_0 = \mathbf{0}$ and $\mathbf{m}_0 = \mathbf{0}$. Three structural changes occur immediately:

1. **$\mathrm{QSL}_\pm$ keep exact $\mathbb{Z}_2$ gauge symmetry with a unique $|\boldsymbol{\lambda}_{\mathrm{QSL}}^*(h)|$:** Because the Zeeman and Lagrange terms are strictly on-site bilinears, $U_A$ commutes with $\widehat{H}_\lambda$. Both gauge twins share the exact same energy, magnetization, and unique Lagrange multiplier magnitude.
2. **The origin $(0, 0)$ bifurcates into a locally stable Polarized phase (`POL`) with nonunique $\boldsymbol{\lambda}$:** At $\chi_b = \chi_0 = 0$, every spin aligns with the field ($|\mathbf{m}| = \tfrac{1}{2}$, $E_{\mathrm{POL}}/N = -\tfrac{1}{8}|K| - \tfrac{1}{2}h$). By the single-spin feasibility-ball theorem, *every* multiplier inside the open ball $|\boldsymbol{\lambda} + \mathbf{h}_{\mathrm{eff}}| < |\mathbf{h}_{\mathrm{eff}}|$ selects the identical physical `POL` state with $\mathbf{g} = \mathbf{0}$.
3. **A $\mathbb{Z}_2$ pair of mountain-pass barrier saddles ($\mathrm{Saddle}_\pm$) emerges:** Because `POL` is now a local minimum surrounded by two deeper $\mathrm{QSL}_\pm$ minima (for $0 < h < h_c^{\mathrm{unproj}} \approx 0.166\,|K_{\mathrm{spin}}| = 0.332\,|K_{\mathrm{Pauli}}|$, using $h_{\mathrm{spin}} = 2h_{\mathrm{Pauli}}$ and $K_{\mathrm{spin}} = 4K_{\mathrm{Pauli}}$), Morse / Mountain-Pass geometry requires an unstable transition-state barrier between them.

Running the full coupled Bloch solver at $h = 0.12\,|K_{\mathrm{spin}}|$ across $209$ uniform seeds confirms all three features quantitatively (KMF-105-F06 and KMF-105-F09):

| Converged Fixed Point at $h = 0.12|K|$ | $(\chi_b^*, \chi_0^*)$ | $|\mathbf{m}^*|$ (spin-$\tfrac{1}{2}$) | $|\boldsymbol{\lambda}^*|$ (spin-$\tfrac{1}{2}$) | $E/N$ ($|K|$) | Damped Picard (`209`) | DIIS (`209`) |
| --- | --- | --- | --- | --- | --- | --- |
| **$\mathrm{QSL}_+$ / $\mathrm{QSL}_-$ (Global min.)** | $(\pm 0.965, \mp 0.514)$ | `0.0974` | **Unique `0.206583`** ($\pm 10^{-7}$) | `-0.20249` | `126` + `72` = **`198`** | `105` + `48` = **`153`** |
| **`POL` (Metastable min.)** | $(0, 0)$ | `0.5000` | **Open ball `(0, 0.3534)`** | `-0.18500` | `1` (exact origin) | `3` |
| **$\mathrm{Saddle}_\pm$ (Mountain-pass barrier)** | $(\pm 0.338, \mp 0.235)$ | `0.4486` | **Unique `0.353438`** ($\pm 10^{-7}$) | `-0.18425` | **`0`** (repelled) | **`53` (`25.4%`)** |
| **Unconverged (at $\chi_b = 0$ edge)** | — | — | — | — | `10` | `0` |

To visualize higher-dimensional non-integrable relaxation cleanly in 2D figures, fix a canonical initial slice (here $\boldsymbol{\lambda}_0 = \mathbf{0}, \mathbf{m}_0 = \mathbf{0}$, letting all $5\text{--}6 + 1$ parameters relax freely), color each seed by its gauge-invariant converged attractor, and pair the fate map with a side-by-side $(|\mathbf{m}^*|, |\boldsymbol{\lambda}^*|)$ readout exposing unique KKT plateaus versus nonunique feasibility balls.

<figure class="tufte-fullwidth-figure labeled-svg data-plot">
  <img src="../../assets/img/seminars/scmft-fig10-weak-field-morse-barrier-and-ball.png" alt="Two-panel figure showing (a) weak [111] field h=0.12|K| bifurcated Morse potential separating QSL- and QSL+ (-0.20249|K|) from metastable POL (-0.18500|K|) across Saddle± barriers (-0.18425|K|), and (b) the open POL feasibility ball |lambda + h_eff| < |h_eff| versus unique QSL± and Saddle± multiplier circles" loading="lazy" decoding="async">
  <figcaption>Weak $[111]$ field Morse landscape ($h = 0.12|K|$) and nonunique Lagrange multiplier ball: (a) schematic Morse profile anchored to exact fixed-point energy densities separating $\mathrm{QSL}_\pm$ ($-0.20249|K|$) from locally stabilized POL ($-0.18500|K|$) via $\mathrm{Saddle}_\pm$ barriers ($-0.18425|K|$, where DIIS captures $53/209 = 25.4\%$ of uniform seeds); (b) geometry of the interior POL feasibility ball $|\boldsymbol{\lambda} + \mathbf{h}_{\mathrm{eff}}| < |\mathbf{h}_{\mathrm{eff}}|$ (producing identical $\mathbf{g} = \mathbf{0}$ polarized states) inside the unique $|\boldsymbol{\lambda}^*| = 0.2066$ and $0.3534$ circles.</figcaption>
</figure>

## 6. References {#references}

- Broyden, C. G. (1965), *A class of methods for solving nonlinear simultaneous equations*, Math. Comp. **19**, 577–593.
- Pulay, P. (1980), *Convergence acceleration of iterative sequences: The case of SCF iteration*, Chem. Phys. Lett. **73**, 393–398.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Walker, H. F., and Ni, P. (2011), *Anderson acceleration for fixed-point iterations*, SIAM J. Numer. Anal. **49**, 1715–1735.
- Wimmer, M. (2012), *Algorithm 923: Efficient numerical computation of the Pfaffian for dense and banded skew-symmetric matrices*, ACM Trans. Math. Softw. **38**, 30, [arXiv:1102.3440](https://arxiv.org/abs/1102.3440).
- Borwein, J. M., Straub, A., Wan, J., and Zudilin, W. (2012), *Densities of short uniform random walks*, Canad. J. Math. **64**, 961–990, [arXiv:1103.2995](https://arxiv.org/abs/1103.2995).
- Saheli, S. G., Lin, J., Hu, H., and Krüger, F. (2024), *Majorana-fermion mean field theories of Kitaev quantum spin liquids*, Phys. Rev. B **109**, 014407, [arXiv:2310.10230](https://arxiv.org/abs/2310.10230).
