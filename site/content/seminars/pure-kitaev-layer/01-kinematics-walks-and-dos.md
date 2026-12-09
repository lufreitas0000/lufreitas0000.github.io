---
id: "pure-kitaev-kinematics-walks-and-dos"
sequence_total: 4
sequence_index: 1
sequence_title: "Spin-1/2 Kitaev Honeycomb Layer"
sequence_group: "integrable-kitaev-layer"
topic_code: "KSL-101"
track_id: "pure-kitaev-layer"
title: "Lattice Walks, Orthocenters & Spectra"
subtitle: "From honeycomb Majorana fractionalization to Karl Pearson's three-step planar walk, Sylvester's inscribed-triangle orthocenter, Borwein elliptic densities, lattice resolvents, chiral vison bound states, and zigzag edge modes"
order: 10
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Natural units $\\hbar = k_B = 1$; Pauli normalization $H_0 = -\\sum_{\\langle jk\\rangle_a} J_a\\sigma_j^a\\sigma_k^a$ (isotropic ferromagnetic $J_a = J = 1$, matching $K_{\\mathrm{Pauli}} = -J = -1$ in Modules 2 and 4; same-Hamiltonian spin-$1/2$ conversion $S_j^a = \\sigma_j^a / 2$ gives $K_{\\mathrm{spin}} = -4J$). Kitaev's four-Majorana embedding $\\sigma_j^\\alpha = \\mathrm{i} b_j^\\alpha c_j$ maps directly to the sitewide notation $(\\gamma_j^0, \\gamma_j^x, \\gamma_j^y, \\gamma_j^z) \\equiv (c_j, b_j^x, b_j^y, b_j^z)$. Zero-flux Bloch kernel $h_0(\\mathbf{k})$ has excitation energies $E(\\mathbf{k}) = 2J|f(\\mathbf{k})| = 2Jr$ with $f(\\mathbf{k}) = 1 + e^{ik_1} + e^{ik_2}$, $r \\in [0, 3]$, Dirac velocity $v_F = \\sqrt{3}J$, and Haar measure $d\\mu(\\mathbf{k}) = dk_1\\,dk_2/(2\\pi)^2$. Chiral next-nearest-neighbor mass $\\Delta(\\mathbf{k}) = 2\\kappa_{\\mathrm{NNN}} g_H(\\mathbf{k})$ satisfies $\\kappa_{\\mathrm{NNN}} = 2\\kappa_{\\mathrm{Pauli}} = \\kappa_{\\mathrm{spin}}/4$ with full gap $\\Delta_K = 6\\sqrt{3}|\\kappa_{\\mathrm{NNN}}|$."
related_modules:
  - "pure-kitaev-static-numerical-benchmarks"
  - "pure-kitaev-exact-dynamics"
  - "pure-kitaev-numerical-dynamics"
  - "fixed-point-dynamics-and-basins"
source_links:
  - label: "Lieb (1994), Phys. Rev. Lett. 73, 2158"
    url: "https://arxiv.org/abs/cond-mat/9410025"
  - label: "Fukui, Hatsugai & Suzuki (2005), J. Phys. Soc. Jpn. 74, 1674"
    url: "https://arxiv.org/abs/cond-mat/0503172"
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Lahtinen (2011), New J. Phys. 13, 075009"
    url: "https://arxiv.org/abs/1103.0238"
  - label: "Borwein et al. (2012), Canad. J. Math. 64, 961"
    url: "https://arxiv.org/abs/1103.2995"
  - label: "Knolle et al. (2014), Phys. Rev. Lett. 113, 187201"
    url: "https://arxiv.org/abs/1406.3944"
  - label: "Panigrahi, Coleman & Tsvelik (2023), Phys. Rev. B 108, 045151"
    url: "https://arxiv.org/abs/2303.00093"
tags:
  - "pure-kitaev"
  - "walk-geometry"
  - "orthocenter"
  - "elliptic-dos"
  - "green-functions"
  - "visons"
  - "chern-topology"
keywords:
  - "Pearson three-step random walk"
  - "Sylvester orthocenter identity"
  - "Euler line"
  - "Borwein elliptic density of states"
  - "OEIS A002893 squared-trinomial moments"
  - "honeycomb retarded Green function"
  - "Lahtinen period-3 vison oscillation"
  - "Unimodular Symbol Theorem"
  - "Fukui-Hatsugai-Suzuki Chern number"
figures:
  - src: "../../assets/img/seminars/cover-ksl-walks-and-spectra.svg"
    alt: "Minimalist warm-vellum triptych linking a bond-colored Kitaev honeycomb plaquette to Pearson's three-step planar walk with Sylvester's orthocenter and Euler line on the unit circle, and the exact Majorana dispersion silhouette."
    caption: "Planar geometry of the zero-flux Kitaev spectrum: at left, a honeycomb patch with $x$ (red), $y$ (green), and $z$ (blue) bonds highlights a sky-shaded zero-flux plaquette ($W_p = +1$); at center, three unit-length bond-colored radii inside the sky unit circle form an inscribed triangle whose dashed sky altitudes meet at the sky-blue orthocenter $H = f(\\mathbf{k})$ aligned with the charcoal circumcenter $O$ and ochre centroid $G$ along the solid ochre Euler line; at right, the sky-filled $|f(\\mathbf{k})|$ dispersion profile crosses the dashed van Hove line ($|f| = 1$) and vanishes at the crimson Dirac cusp."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/pk-m1-walk-orthocenter-dos-green.png"
    alt: "Three-panel warm-parchment plot showing (a) exact Borwein elliptic density p_3(r) separating acute (r < 1) and obtuse (r > 1) inscribed triangles across the logarithmic van Hove peak at r = 1 and band-edge step jump sqrt(3)/(2 pi) at r = 3, (b) exact on-site retarded Green function Re G_AA^R(E) and spectral density rho_A(E) highlighting the exact +3/(8J) step jump at E = 2J and log pole at E = 6J, and (c) off-site spatial decay |G_AB(m, m; E)| contrasting m^-1 Dirac decay at E = 0 against m^-1/2 decay at E = 1.5J and exponential localization at E = 6.5J"
    caption: "Exact single-particle kinematics and lattice resolvents of the isotropic zero-flux Kitaev honeycomb model: (a) Borwein's elliptic radial density $p_3(r)$ matching ${}_2F_1(\\tfrac{1}{3},\\tfrac{2}{3};1;z(r))$ to $2.22\\times 10^{-16}$; (b) exact Hilbert-transform on-site resolvent $\\mathrm{Re}\\,G^R_{AA}(E)$ displaying the analytic $+\\frac{3}{8J}$ step discontinuity across $|E| = 2J$ ($-\\frac{1}{4J} \\to +\\frac{1}{8J}$); (c) symmetric-diagonal off-site decay separating $E = 0$ Dirac $m^{-1}$ tails from regular $m^{-1/2}$ stationary-phase decay and out-of-band exponential localization."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
  - src: "../../assets/img/seminars/pk-m1-chiral-vison-ldos-edge.png"
    alt: "Three-panel plot of chiral Kitaev vison bound states and edge topology showing (a) adjacent-vison (R = 1) subgap bound-state ratio E_0/E_th versus chiral next-nearest-neighbor mass kappa_NNN/J comparing gauge-covariant versus pure-NN bond flips on an L = 18 torus, (b) separated two-vison parallel-string hybridization splitting E_0(R)/J for R = 1..9 at kappa_NNN = 0.1J demonstrating the Lahtinen period-3 rebound E_0(3) > E_0(2), and (c) zigzag ribbon spectrum (N_y = 20, kappa_NNN = 0.1J) showing counter-propagating chiral edge modes crossing E = 0 at k_1 = pi"
    caption: "Chiral vison scattering and band topology in the fixed-$\\kappa_{\\mathrm{NNN}}$ quadratic Kitaev layer: (a) gauge-covariant ($-4\\mathrm{i}J$ plus four flipped Haldane wedges) vs. pure-NN adjacent-vison bound states on an $L = 18$ periodic torus versus the chiral Haldane mass $\\kappa_{\\mathrm{NNN}}/J$ (printed with a shorthand subscript on the plot axis, where $\\kappa_{\\mathrm{NNN}} = 2\\kappa_{\\mathrm{Pauli}}$; $E_0/E_{\\mathrm{th}} = 0.7084$ at $\\kappa_{\\mathrm{NNN}} = 0.05J$, Fredholm vs. torus ED residual $6.38\\times 10^{-16}$; the slight downturn below $\\kappa_{\\mathrm{NNN}} = 0.04J$ is a finite-$L$ effect); (b) separated parallel-string Majorana hybridization splitting $E_0(R)/J$ at $\\kappa_{\\mathrm{NNN}} = 0.1J$ ($L = 24$ for $R \\le 6$, $L = 27$ for $R = 7\\text{–}9$) exhibiting the Lahtinen period-3 intervalley rebound $E_0(3) = 0.1588 > E_0(2) = 0.0891$ (the panel plots only the endpoint splitting $E_0(R)/J$; strictly zero bulk string tension is established analytically in Section 4.2); (c) open zigzag ribbon ($N_y = 20$, Fukui Chern number $\\nu = +1$) hosting chiral edge modes across $|E| < 3\\sqrt{3}\\kappa_{\\mathrm{NNN}}$."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "Why the zero-flux Kitaev Majorana spectrum reduces to classical planar geometry: identifying the honeycomb dispersion with Pearson's three-step random walk and Sylvester's orthocenter, deriving exact Borwein elliptic densities and lattice Green's functions, exploring the geometry live, and resolving chiral vison bound states and edge topology."
glossary_terms:
  - "kitaev-honeycomb-model"
  - "majorana-clifford"
  - "z2-vison"
  - "gutzwiller-projection"
  - "mzm-cdgm"
  - "low-energy-projection"
  - "chern-topology-sixteenfold-way"
  - "vison-aharonov-bohm"
---

In the zero-flux ground sector of the honeycomb Kitaev model, static $\mathbb{Z}_2$ gauge fractionalization reduces the entire excitation spectrum to the complex Bloch structure factor $f(\mathbf{k}) = 1 + e^{\mathrm{i}k_1} + e^{\mathrm{i}k_2}$ on $\mathbb{T}^2$. Writing $f(\mathbf{k}) = z_1 + z_2 + z_3$ with $z_1 = 1$, $z_2 = e^{\mathrm{i}k_1}$, $z_3 = e^{\mathrm{i}k_2}$ identifies the honeycomb dispersion identically with **Karl Pearson's (1905) three-step planar random walk** and with **Sylvester's orthocenter** of an inscribed triangle on the unit circle—unifying Dirac cones, van Hove singularities, Borwein elliptic densities, lattice resolvents, and gauge-covariant vison bound states into planar Euclidean geometry.

## 1. Majorana fractionalization, Pearson's walk, and Sylvester's orthocenter {#pearson-orthocenter}

Start from the spin-$\tfrac{1}{2}$ Kitaev honeycomb Hamiltonian in Pauli normalization ($\sigma_j^\alpha = 2 S_j^\alpha$, ferromagnetic couplings $J_\alpha > 0$, so isotropic unit exchange $J_\alpha = J = 1$ matches the sitewide Pauli coupling $K_{\mathrm{Pauli}} = -J = -1$ used in Modules 2 and 4, while same-Hamiltonian spin-$\tfrac{1}{2}$ exchange is $K_{\mathrm{spin},\alpha} = -4 J_\alpha$):

$$
H_0 = -\sum_{\alpha \in \{x,y,z\}} J_\alpha \sum_{\langle j, k\rangle_\alpha} \sigma_j^\alpha \sigma_k^\alpha.
$$

<details class="tufte-sidenote" id="sn-ksl101-kitaev-model" markdown="1">
<summary>Concept Wiki · Kitaev honeycomb model</summary>

The bond-directional spin-$1/2$ Kitaev honeycomb Hamiltonian couples $x$, $y$, and $z$ spin components along the three inequivalent honeycomb links (KSL-101-F01), yielding an exact $\mathbb{Z}_2$ gauge theory with Pauli coupling $K_{\mathrm{Pauli}} = -J$. <span class="glossary-wiki-planned" data-glossary-term="kitaev-honeycomb-model" data-wiki-slug="kitaev-honeycomb-model">Concept Wiki note planned</span>

</details>

Following Kitaev (2006), represent each spin by four Hermitian Majorana operators $\sigma_j^\alpha = \mathrm{i} b_j^\alpha c_j$ ($\{c_j, c_k\} = 2\delta_{jk}$) on the physical gauge subspace $D_j = b_j^x b_j^y b_j^z c_j = +1$; across the wider Notes tracks this coincides with the unified four-Majorana convention $(\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z) \equiv (c_j, b_j^x, b_j^y, b_j^z)$. Because each bond operator $\hat{u}_{jk} = \mathrm{i} b_j^\alpha b_k^\alpha = \pm 1$ commutes with $H_0$ and with every other link, fixing a static $\mathbb{Z}_2$ flux sector leaves a strictly quadratic Hamiltonian $H_0 = \frac{\mathrm{i}}{4}\sum_{j,k} A_{jk} c_j c_k$ ($A_{jk} = 2 J_\alpha u_{jk}$ for $j\in A, k\in B$). By Lieb's theorem (1994), the thermodynamic ground state lies in the flux-free sector ($W_p = \prod_{\langle jk\rangle \in \partial p} u_{jk} = +1$ on every hexagon, KSL-101-F01), where we set $u_{j\in A, k\in B} = +1$.

<details class="tufte-sidenote" id="sn-ksl101-z2-vison" markdown="1">
<summary>Concept Wiki · $\mathbb{Z}_2$ visons &amp; Wilson loops</summary>

Plaquette operators $W_p = \pm 1$ form a complete commuting set of static $\mathbb{Z}_2$ flux invariants in the pure Kitaev layer, supplemented on periodic tori by two non-contractible Wilson loops $W^{(1)}, W^{(2)}$. <span class="glossary-wiki-planned" data-glossary-term="z2-vison" data-wiki-slug="z2-vison-flux-and-wilson-loops">Concept Wiki note planned</span>

</details>

Transforming sublattice Majoranas via $c_{A/B}(\mathbf{k}) = N_{\mathrm{cells}}^{-1/2}\sum_{\mathbf{R}} e^{-\mathrm{i}\mathbf{k}\cdot\mathbf{R}} c_{A/B,\mathbf{R}}$ ($\{c_s(\mathbf{k}), c_{s'}(-\mathbf{k}')\} = 2\delta_{ss'}\delta_{\mathbf{k},\mathbf{k}'}$) in crystal momentum $\mathbf{k} = (k_1, k_2) \in \mathbb{T}^2 = [-\pi, \pi)^2$ with primitive lattice vectors $\mathbf{a}_1 = (1, 0)$, $\mathbf{a}_2 = (\frac{1}{2}, \frac{\sqrt{3}}{2})$ and Haar measure $\mathrm{d}\mu(\mathbf{k}) = \mathrm{d}k_1\,\mathrm{d}k_2/(2\pi)^2$, the $\frac{\mathrm{i}}{4}$ normalization produces the isotropic ($J_\alpha = J$) zero-flux Bloch matrix

$$
\begin{aligned}
h_0(\mathbf{k}) &= \begin{pmatrix}
  0 & 2\mathrm{i}J f(\mathbf{k}) \\
  -2\mathrm{i}J f^*(\mathbf{k}) & 0
\end{pmatrix}, \\
f(\mathbf{k}) &= 1 + e^{\mathrm{i}k_1} + e^{\mathrm{i}k_2} \equiv z_1 + z_2 + z_3,
\end{aligned}
$$

whose positive quasiparticle dispersion is $E(\mathbf{k}) = 2J|f(\mathbf{k})| \equiv 2Jr$ with dimensionless energy $r \in [0, 3]$ and Dirac Fermi velocity $v_F = \sqrt{3}\,J$ (**[Theorem]**).

Drawing $\mathbf{k}$ uniformly on $\mathbb{T}^2$ selects two independent uniform phases $z_2 = e^{\mathrm{i}k_1}, z_3 = e^{\mathrm{i}k_2}$ on the unit circle $S^1 \subset \mathbb{C}$. By planar rotational invariance, fixing the first unit step to $z_1 = 1$ does not alter the endpoint modulus $|z_1 + z_2 + z_3|$ of a uniform three-step planar walk. Therefore $Z(\mathbf{k}) = f(\mathbf{k})$ is **identically Pearson's (1905) uniform three-step random walk**—and viewing $(z_1, z_2, z_3)$ as vertices of an inscribed triangle $\triangle(z_1, z_2, z_3)$ on $S^1$ turns band geometry into pure Euclidean geometry.

<details class="seminar-proof-toggle">
<summary>Proof of Sylvester's orthocenter identity ($H = f(\mathbf{k})$) and Euler's line ($OH = 3\,OG$)</summary>

<p><strong>[Theorem]</strong> Introduce the mean phase $\phi = (k_1 + k_2)/2$ and half-aperture $\psi = (k_2 - k_1)/2$. Then the displacement from vertex $z_1 = 1$ to the walk endpoint $Z = z_1 + z_2 + z_3$ divided by the opposite side chord $z_3 - z_2$ equals</p>

$$
\begin{aligned}
\frac{Z - z_1}{z_3 - z_2}
&= \frac{e^{\mathrm{i}k_1} + e^{\mathrm{i}k_2}}{e^{\mathrm{i}k_2} - e^{\mathrm{i}k_1}} \\
&= \frac{2\cos\psi\,e^{\mathrm{i}\phi}}{2\mathrm{i}\sin\psi\,e^{\mathrm{i}\phi}}
= -\mathrm{i}\cot\psi \in \mathrm{i}\mathbb{R}.
\end{aligned}
$$

<p>Because this quotient is purely imaginary, $(Z - z_1) \perp (z_3 - z_2)$: the line connecting $z_1$ and $Z$ is the altitude from $z_1$. By cyclic symmetry across $(z_1, z_2, z_3)$, all three altitudes concur at $Z$, proving <strong>Sylvester's theorem</strong> (Dörrie 1965): the complex structure factor $f(\mathbf{k})$ is identically the <strong>orthocenter $H$</strong> of $\triangle(z_1, z_2, z_3)$, while the centroid is $G = (z_1 + z_2 + z_3)/3 = H/3$ (<strong>Euler's line</strong> $\vec{OH} = 3\,\vec{OG}$, Euler 1767). Expanding $|z_1 + z_2 + z_3|^2$ using $|z_j|^2 = 1$ and $\ell_{jk}^2 = |z_j - z_k|^2 = 2 - 2\operatorname{Re}(z_j z_k^*)$ yields</p>

$$
r^2 = |OH|^2 = 9 - \bigl(\ell_{12}^2 + \ell_{23}^2 + \ell_{31}^2\bigr),
\qquad
r^2 - 1 = \frac{(z_1 + z_2)(z_2 + z_3)(z_3 + z_1)}{z_1 z_2 z_3}.
$$

<p>Whenever one side chord is a diameter of $S^1$ ($z_j + z_k = 0$, an inscribed right triangle), the right-hand side vanishes identically and $r = 1$—placing the van Hove singularity strictly on the unit circle. Direct double-precision verification confirms altitude orthogonality across $\mathbb{T}^2$ to machine residual $3.33 \times 10^{-16}$.</p>

</details>

Every spectral landmark of the isotropic honeycomb band structure now reads off from triangle classification alone, satisfying the torus Morse identity $N_{\min} - N_{\mathrm{saddle}} + N_{\max} = 2 - 3 + 1 = 0 = \chi(\mathbb{T}^2)$:

| Spectral Regime | Dimensionless Energy $r = |OH|$ | Inscribed Triangle Geometry | Brillouin-Zone Location |
| :--- | :---: | :--- | :--- |
| **Dirac nodes** | $r = 0$ | Equilateral ($\ell_{jk} = \sqrt{3}$, $H = O$) | Two valleys $\pm\mathbf{K} = (\pm 2\pi/3, \mp 2\pi/3)$ |
| **Low-energy bulk** | $0 < r < 1$ | Strictly **acute** ($H$ strictly inside $S^1$) | Pockets surrounding $\pm\mathbf{K}$ |
| **van Hove level** | $r = 1$ | Inscribed **right** triangle ($H \in S^1$) | Three saddles $(\pi, 0)$, $(0, \pi)$, $(\pi, \pi)$ |
| **High-energy bulk** | $1 < r < 3$ | Strictly **obtuse** ($H$ outside $S^1$) | Region surrounding $\Gamma$ |
| **Upper band edge** | $r = 3$ | Degenerate collinear vertex ($\ell_{jk} = 0$, $H = 3$) | Zone center $\Gamma = (0, 0)$ |

<figure class="kmf-island kmf-island--wide" id="kwg-orthocenter">
  <figcaption>Interactive explorer: Three-step Pearson walk, Sylvester orthocenter, Euler line, and exact Borwein density $p_3(r)$</figcaption>
  <p class="kmf-caption">Drag $(k_1, k_2)$ across the Brillouin-zone torus or click a geometric preset to watch the inscribed triangle $\triangle(z_1, z_2, z_3)$, the three-step walk $0 \to z_1 \to z_1+z_2 \to H$, Euler's line $O\text{–}G\text{–}H$, and the exact Borwein elliptic density cursor $p_3(r)$ update together in real time. With JavaScript disabled, a static acute-triangle snapshot renders below.</p>
  <div class="kmf-viewport">
    <img src="../../assets/img/islands/kwg-walk-orthocenter-static.svg" alt="Static snapshot of an acute inscribed triangle on the unit circle with its three-step Pearson walk, Sylvester orthocenter H = f(k), Euler line O-G-H, and corresponding position on the Borwein elliptic density p_3(r)" width="920" height="420">
    <canvas width="920" height="420" hidden aria-label="Interactive Pearson walk, Sylvester orthocenter, and Borwein elliptic density explorer"></canvas>
  </div>
  <div class="kmf-controls kwg-controls" hidden>
    <div class="kmf-relax-row">
      <label>k₁: <input type="range" data-param="k1" min="-1" max="1" step="0.001" value="0.557"> <output data-for="k1">0.56π</output></label>
      <label>k₂: <input type="range" data-param="k2" min="-1" max="1" step="0.001" value="-0.653"> <output data-for="k2">-0.65π</output></label>
    </div>
    <div class="kmf-relax-row">
      <button type="button" data-preset="dirac">Dirac K (r = 0)</button>
      <button type="button" data-preset="acute">Acute (r &lt; 1)</button>
      <button type="button" data-preset="vanhove">van Hove M (r = 1)</button>
      <button type="button" data-preset="obtuse">Obtuse (r &gt; 1)</button>
      <button type="button" data-preset="edge">Band Edge Γ (r = 3)</button>
    </div>
    <p class="kmf-readout kwg-readout" aria-live="polite"></p>
  </div>
</figure>
<script type="module" src="../../assets/js/kitaev_walk_orthocenter.mjs"></script>

## 2. Exact Borwein elliptic DOS, closed-walk moments, and anisotropy {#elliptic-moments}

Pushing the uniform Haar measure $\mathrm{d}\mu(\mathbf{k})$ forward onto $r = |f(\mathbf{k})|$ collapses every isotropic spectral integral onto a 1D probability measure $p_3(r)\,\mathrm{d}r$ supported on $[0, 3]$ (with positive-energy physical DOS $\rho_{\mathrm{phys}}(E) = \frac{1}{2J} p_3(E/(2J))$ and single-sublattice DOS $\rho_A(E) = \rho_B(E) = \frac{1}{4J} p_3(|E|/(2J))$ on $[-6J, 6J]$). Writing $Q(r) \equiv (r + 1)^3(3 - r)$, Borwein, Straub, Wan, and Zudilin (2012) established both the two-branch complete elliptic integral form and the unified cubic hypergeometric duality:

$$
\begin{aligned}
p_3(r) &= \begin{cases}
\dfrac{4r}{\pi^2\sqrt{Q(r)}}\,K\!\left(\dfrac{16r}{Q(r)}\right), & 0 < r < 1, \\[10pt]
\dfrac{\sqrt{r}}{\pi^2}\,K\!\left(\dfrac{Q(r)}{16r}\right), & 1 < r < 3,
\end{cases} \\
&= \frac{2\sqrt{3}\,r}{\pi(3 + r^2)}\,
   {}_2F_1\!\left(\tfrac{1}{3}, \tfrac{2}{3}; 1;\,
   \frac{r^2(9 - r^2)^2}{(3 + r^2)^3}\right),
\end{aligned}
$$

where $K(m) = \int_0^{\pi/2}(1 - m\sin^2\vartheta)^{-1/2}\,\mathrm{d}\vartheta$ uses the elliptic parameter $m$. Evaluating $K(m)$ through the factored complementary parameter $1 - m = (1 - r)^3(3 + r)/Q(r)$ ($r < 1$) and $(r - 1)^3(3 + r)/(16r)$ ($1 < r < 3$) prevents catastrophic cancellation arbitrarily close to the van Hove saddle (matching ${}_2F_1$ to $2.22 \times 10^{-16}$ across acute and obtuse branches, KSL-101-F03(a)). Expanding at the three triangle landmarks yields the exact asymptotics:

$$
p_3(r) \sim \frac{2r}{\pi\sqrt{3}} \;\;(r \downarrow 0),
\qquad
p_3(r) = -\frac{3}{2\pi^2}\ln|r - 1| + \mathcal{O}(1) \;\;(r \to 1),
\qquad
p_3(3^-) = \frac{\sqrt{3}}{2\pi} \approx 0.275664.
$$

Integrating powers of $r$ against $p_3(r)$ connects band thermodynamics directly to **exact graph combinatorics**. The even moments $W_3(2n) = \int_0^3 r^{2n} p_3(r)\,\mathrm{d}r$ count closed nearest-neighbor walks of length $2n$ returning to a fixed vertex on the honeycomb lattice:

$$
W_3(2n) = \sum_{k=0}^n \binom{n}{k}^2 \binom{2k}{k}
= 1,\; 3,\; 15,\; 93,\; 639,\; 4653,\; 35169,\;\dots
$$

These are the **three-step squared-trinomial walk moments** (OEIS A002893, satisfying an Apéry-like three-term recurrence)—distinct from the four-step Domb numbers (OEIS A002895: $1, 4, 28, 256, 2716, \dots$). Meanwhile, the first moment $W_3(1) = \int_0^3 r\,p_3(r)\,\mathrm{d}r = 1.5745972376\dots$ and $S_3$ cyclic symmetry fix the isotropic nearest-neighbor bond correlator and bulk ground-state energy per spin exactly:

$$
S_\alpha \equiv \langle \sigma_i^\alpha \sigma_j^\alpha \rangle_\alpha = \frac{1}{3}\,W_3(1) = 0.52486575\dots,
\qquad
\frac{E_0}{N} = -\frac{3}{2}\,J S_\alpha = -\frac{1}{2}\,J W_3(1) = -0.78729862\,J.
$$

<div class="seminar-callout callout-teal">
<p><strong>Anisotropic triangle inequality &amp; Toric Code limit (Exact Theorem):</strong> Generalizing to unequal couplings $(J_x, J_y, J_z) &gt; 0$ weights the three walk steps as $f_{\mathrm{aniso}}(\mathbf{k}) = J_z + J_x e^{\mathrm{i}k_1} + J_y e^{\mathrm{i}k_2}$. Dirac nodes exist if and only if three segments of lengths $(J_x, J_y, J_z)$ can close into a triangle. Whenever one coupling dominates—say $J_z &gt; J_x + J_y$—closure becomes geometrically impossible, opening an exact single-particle Majorana gap $\Delta_{\mathrm{gap}} = 2(J_z - J_x - J_y)$ (full particle–hole splitting $4(J_z - J_x - J_y)$) into the Abelian gapped $A_z$ phase. Fourth-order degenerate perturbation theory in $J_x, J_y \ll J_z$ maps the low-energy dimer subspace directly onto Kitaev's Toric Code with effective plaquette coupling $J_{\mathrm{eff}} = J_x^2 J_y^2 / (16 J_z^3)$ (Kitaev 2006, Sec. 5).</p>
</div>

## 3. On-site and off-site lattice resolvents {#lattice-resolvents}

The single-particle resolvent $\hat{G}_0(z) = (z\mathbf{1} - h_0)^{-1}$ for $z \in \mathbb{C}\setminus[-6J, 6J]$ inherits both the elliptic density and the closed-walk generating function. Its on-site diagonal entry $G_{AA}(z) = G_{BB}(z)$ collapses to a 1D Stieltjes transform of $p_3(r)$, expanding outside the continuum ($|z| > 6J$) in the OEIS A002893 series:

$$
G_{AA}(z) = \int_0^3 \frac{z\,p_3(r)}{z^2 - 4J^2 r^2}\,\mathrm{d}r
= \frac{1}{z}\sum_{n=0}^\infty W_3(2n)\left(\frac{2J}{z}\right)^{2n},
\qquad |z| > 6J.
$$

Analytic continuation $z = E + \mathrm{i}0^+$ reveals a striking Hilbert-transform duality between the real and imaginary parts (KSL-101-F03(b)):

- **van Hove finite step discontinuity ($|E| = 2J$):** The logarithmic divergence of $\rho_A(E) = -\frac{1}{\pi}\operatorname{Im} G^R_{AA}(E)$ at $E = 2J$ transforms under Hilbert conjugation into an **exact finite step discontinuity** in the real part, jumping by $\Delta\operatorname{Re} G^R_{AA}(2J) = +\frac{3}{8J}$ from $-\frac{1}{4J}$ ($E \uparrow 2J$) to $+\frac{1}{8J}$ ($E \downarrow 2J$), with Cauchy principal-value midpoint $-\frac{1}{16J}$.
- **Band-edge logarithmic pole ($|E| = 6J$):** Conversely, the finite step jump of $\rho_A(E)$ at the band edge $E = 6J$ transforms into a logarithmic divergence $\operatorname{Re} G^R_{AA}(\pm 6J) = \pm\infty$.

For spatial displacement $\mathbf{R} = m_1\mathbf{a}_1 + m_2\mathbf{a}_2$, the off-site inter-sublattice resolvent $G_{AB}(\mathbf{R}, z) = \int_{\mathbb{T}^2} \frac{2\mathrm{i}J f(\mathbf{k})}{z^2 - 4J^2|f(\mathbf{k})|^2}\,e^{\mathrm{i}\mathbf{k}\cdot\mathbf{R}}\,\mathrm{d}\mu(\mathbf{k})$ carries dimension $1/J$ and exhibits three cleanly separated spatial regimes (KSL-101-F03(c)):

1. **Zero energy ($E = 0$, Dirac cones):** Along the symmetric diagonal $\mathbf{R} = (m, m)$, where $\mathbf{K}\cdot\mathbf{R} \equiv 0 \pmod{2\pi}$ eliminates intervalley beating, the linear Dirac dispersion yields an exact leading algebraic **$m^{-1}$ decay**.
2. **Regular in-band energy ($0 < |E| < 6J$, $|E| \neq 2J$):** Stationary points along the 1D constant-energy Fermi contour yield a leading stationary-phase asymptotic **$m^{-1/2}$ envelope** as $m \to \infty$ (finite-window log-log fit across $m \in [20, 640)$ gives exponent $0.5024$).
3. **Out-of-band or gapped energy ($|E| > 6J$, or $|E| < E_{\mathrm{th}}$ at $\kappa_{\mathrm{NNN}} \neq 0$):** Propagation decays strictly exponentially with distance.

## 4. Chiral vison defects, zero string tension, and band topology {#chiral-visons-topology}

### 4.1 Chiral mass and band topology

Adding Kitaev's time-reversal-breaking three-spin interaction $H_\kappa = -\kappa_{\mathrm{Pauli}}\sum_{\langle ijk\rangle} \sigma_i^x\sigma_j^y\sigma_k^z$ introduces next-nearest-neighbor Haldane Majorana hopping $\Delta(\mathbf{k}) = 2\kappa_{\mathrm{NNN}}\,g_H(\mathbf{k})$, where

$$
\begin{aligned}
g_H(\mathbf{k})
&= \sin k_1 - \sin k_2 + \sin(k_2 - k_1) \\
&= +2\,\mathrm{Area}_{\mathrm{signed}}\bigl(\triangle(z_1, z_2, z_3)\bigr)
\end{aligned}
$$

is twice the signed Euclidean area of the oriented inscribed unit-circle triangle $(z_1, z_2, z_3) = (1, e^{\mathrm{i}k_1}, e^{\mathrm{i}k_2})$. Because $|g_H(\pm\mathbf{K})| = \frac{3\sqrt{3}}{2}$, the chiral mass opens a single-particle gap edge $E_{\mathrm{th}} = 3\sqrt{3}|\kappa_{\mathrm{NNN}}|$ and full particle–hole gap $\Delta_K = 6\sqrt{3}|\kappa_{\mathrm{NNN}}|$, with $\kappa_{\mathrm{NNN}} = 2\kappa_{\mathrm{Pauli}} = \kappa_{\mathrm{spin}}/4$ (**[Exact theorem]**). Discretized Fukui–Hatsugai–Suzuki $U(1)$ plaquette curvature (Fukui, Hatsugai & Suzuki 2005) certifies the topological Chern invariant $\nu = \operatorname{sgn}(\kappa_{\mathrm{NNN}}) = \pm 1$ whenever the Brillouin-zone mesh satisfies $\max_p |F_p| < \pi$ ($\max_p |F_p| = 0.206$ on a $30\times 30$ grid at $\kappa_{\mathrm{NNN}} = 0.1J$). On an open zigzag ribbon of width $N_y$, bulk–boundary correspondence produces counter-propagating chiral Majorana edge modes dispersing linearly across $|E| < E_{\mathrm{th}}$ for $k_1 \in (2\pi/3, 4\pi/3)$ and crossing $E = 0$ at the decoupled-dimer momentum $k_1 = \pi$ (KSL-101-F04(c)).

<details class="tufte-sidenote" id="sn-ksl101-chern-16fold" markdown="1">
<summary>Concept Wiki · Chern topology &amp; 16-fold way</summary>

Coupling a Chern-$\nu$ Majorana band to a dynamical $\mathbb{Z}_2$ gauge field organizes gapped phases into Kitaev's 16-fold way ($c_- = \nu/2$, topological spin $\theta_\sigma = e^{\mathrm{i}\pi\nu/8}$), where odd $\nu$ binds an unpaired Majorana zero mode to each vison. <span class="glossary-wiki-planned" data-glossary-term="chern-topology-sixteenfold-way" data-wiki-slug="chern-topology-sixteenfold-way">Concept Wiki note planned</span>

</details>

### 4.2 Fredholm vison bound states and zero string tension

Flipping a finite string $F$ of $\mathbb{Z}_2$ links ($u_e: +1 \to -1$) inserts static visons at the string endpoints and generates the exact finite-rank defect potential $V_F = H[u] - H[+1]$ (Panigrahi, Coleman & Tsvelik 2023):

$$
\begin{aligned}
(V_F)_{A,B} &= -4\mathrm{i}J \qquad (e \in F), \\
(V_F)_{s_1, s_2} &= \mathrm{i}\kappa_{\mathrm{NNN}}\bigl(u(e_1)u(e_2) - 1\bigr) \\
&\qquad (s_1 \xrightarrow{e_1} v \xrightarrow{e_2} s_2).
\end{aligned}
$$

By Sylvester's determinant identity, in-gap bound states ($|E| < E_{\mathrm{th}}$) are exact roots of the finite-support Fredholm determinant $D_F(z) = \det(\mathbf{1}_{|S|} - G_{0,SS}(z)V_{F,SS}) = 0$ (**[Theorem]**):

- **Adjacent vison pair ($R = 1$):** At $\kappa_{\mathrm{NNN}} = 0$, a single flipped link produces only a pseudogap scattering resonance inside the continuum. For $\kappa_{\mathrm{NNN}} \neq 0$, a particle–hole bound pair $\pm E_0$ splits below $E_{\mathrm{th}}$ ($E_0 = 0.184044\,J$, $E_0 / E_{\mathrm{th}} = 0.7084$ on $L = 18$ at $\kappa_{\mathrm{NNN}} = 0.05J$, matching torus ED to $6.38 \times 10^{-16}$, KSL-101-F04(a)) with radial LDOS envelope $|\Delta\rho_j| \sim R_j^{-1}\exp(-2 R_j/\xi_{\mathrm{th}})$ where $\xi_{\mathrm{th}} = v_F / \sqrt{E_{\mathrm{th}}^2 - E_0^2}$.
- **Separated visons & Lahtinen period-3 oscillation:** Flipping $R$ parallel vertical links separates two visons by $R\mathbf{a}_1$. Because $\mathbf{K}\cdot\mathbf{a}_1 = 2\pi/3$, Majorana zero modes bound to each isolated vison hybridize with an oscillatory envelope $\propto \cos(2\pi R/3) e^{-R/\xi}$ (Lahtinen 2011): at $\kappa_{\mathrm{NNN}} = 0.1J$ ($L = 24$ for $R = 1\dots 6$, $L = 27$ for $R = 9$), $E_0(R)$ drops from $0.292130$ ($R=1$) to $0.089070$ ($R=2$), **rebounds upward** to $0.158774$ at $R = 3$, then decays through $0.066257$ ($R=4$), $0.044925$ ($R=6$), and $0.014297$ ($R=9$, KSL-101-F04(b)).
- **Unimodular Symbol Theorem (Zero Bulk String Tension):** Along a straight repeating string of arbitrary length $R$, the $(4R + n_{\mathrm{ov}})\times(4R + n_{\mathrm{ov}})$ determinant factors via bordered Woodbury–Schur reduction into $D_R(z) = \det(T_R[\mathcal{M}^{(\kappa)}])\,\det(S_{\mathrm{endpoint}}(z))$, where $S_{\mathrm{endpoint}}$ has constant dimension $4 \times 4$ (for a parallel vertical string) or $7 \times 7$ (for a zigzag string), independent of $R$. Because an infinite straight gauge string is unitarily equivalent to $H_0$ via upper-half-plane Majorana negation $U_{\mathrm{half}}$, its block-Toeplitz symbol satisfies $\det\mathcal{M}^{(\kappa)}(z, k_1) \equiv 1$ identically—proving strictly zero bulk Szegő string tension (**[Theorem]**).

<details class="tufte-sidenote" id="sn-ksl101-vison-ab" markdown="1">
<summary>Concept Wiki · Vison Aharonov–Bohm scattering</summary>

Each static $\mathbb{Z}_2$ vison acts as a $\pi$-flux scatterer for itinerant Majoranas; once non-Kitaev perturbations mobilize the visons, mutual $\pi$-statistics govern destructive two-path hopping interference and $(1 - \cos\theta)$ transport-lifetime suppression. <span class="glossary-wiki-planned" data-glossary-term="vison-aharonov-bohm" data-wiki-slug="vison-aharonov-bohm-scattering-and-hopping">Concept Wiki note planned</span>

</details>

<div class="seminar-callout callout-crimson">
<p><strong>Epistemic scope &amp; anti-conflation boundaries:</strong> (1) All results in this module are <strong>exact or controlled single-particle theorems strictly inside fixed static $\mathbb{Z}_2$ flux sectors</strong> of the pure (or fixed-$\kappa$ chiral) Kitaev model; dynamical vison hopping under physical Zeeman fields lies outside fixed-$\kappa$ quadratic theory. (2) Band Chern number $\nu = \pm 1$ and ribbon edge modes certify single-particle topology, <em>not</em> many-body non-Abelian Ising braiding statistics. (3) Simple two-DOS convolutions ($\propto \omega^3$ in $A_{1g}$) are phenomenological toys and must not be conflated with microscopic $q = 0$ Fleury–Loudon Raman scattering, where isotropic $I_{A_{1g}} \equiv 0$ and $I_{E_g}(\omega) \propto \omega^1$ at $T = 0$ (Knolle et al. 2014).</p>
</div>

## 5. References {#references}

- Euler, L. (1767), *Solutio facilis problematum quorundam geometricorum difficillimorum*, Novi Comment. Acad. Sci. Petropol. **11**, 103–123.
- Pearson, K. (1905), *The problem of the random walk*, Nature **72**, 294.
- Dörrie, H. (1965), *100 Great Problems of Elementary Mathematics* (Dover, p. 142, Sylvester's triangle identity).
- Lieb, E. H. (1994), *Flux phase of the half-filled band*, Phys. Rev. Lett. **73**, 2158–2161, [arXiv:cond-mat/9410025](https://arxiv.org/abs/cond-mat/9410025).
- Fukui, T., Hatsugai, Y., and Suzuki, H. (2005), *Chern numbers in discretized Brillouin zone: Efficient method of computing (spin) Hall conductances*, J. Phys. Soc. Jpn. **74**, 1674–1677, [arXiv:cond-mat/0503172](https://arxiv.org/abs/cond-mat/0503172).
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Lahtinen, V. (2011), *Interacting non-Abelian anyons as Majorana fermions in the honeycomb lattice model*, New J. Phys. **13**, 075009, [arXiv:1103.0238](https://arxiv.org/abs/1103.0238).
- Borwein, J. M., Straub, A., Wan, J., and Zudilin, W. (2012), *Densities of short uniform random walks*, Canad. J. Math. **64**(5), 961–990, [arXiv:1103.2995](https://arxiv.org/abs/1103.2995).
- Knolle, J., Chern, G.-W., Kovrizhin, D. L., Moessner, R., and Perkins, N. B. (2014), *Raman scattering signatures of Kitaev spin liquids in $A_2\mathrm{IrO}_3$ iridates with $A = \mathrm{Na}$ or $\mathrm{Li}$*, Phys. Rev. Lett. **113**, 187201, [arXiv:1406.3944](https://arxiv.org/abs/1406.3944).
- Panigrahi, A., Coleman, P., and Tsvelik, A. (2023), *Analytic calculation of the vison gap in the Kitaev spin liquid*, Phys. Rev. B **108**(4), 045151, [arXiv:2303.00093](https://arxiv.org/abs/2303.00093).
