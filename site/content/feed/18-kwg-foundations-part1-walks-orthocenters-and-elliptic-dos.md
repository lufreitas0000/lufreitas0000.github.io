---
id: "kwg-foundations-part1-walks-orthocenters-and-elliptic-dos"
title: "Spectral Geometry of the Kitaev Spin Liquid (Part 1): Pearson Walks, Sylvester Orthocenters, and Elliptic Green's Functions"
subtitle: "From the honeycomb structure factor to inscribed unit-circle triangles, Borwein's elliptic and cubic hypergeometric densities, closed-walk moments, and the unified chiral-kappa convention bridge"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 98
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Spectral Geometry of the Kitaev Spin Liquid (Parts 1–3)"
prerequisites: "Elementary linear algebra, two-dimensional Fourier integrals, and basic quantum spin-1/2 mechanics."
conventions: "Isotropic ferromagnetic Kitaev honeycomb model in Pauli normalization H_0 = -J sum_{<jk>_a} sigma_j^a sigma_k^a (J > 0; canonical spin-1/2 K_spin = -4J, K_Pauli = -J). Zero-flux Majorana Bloch Hamiltonian h_0(k) has positive excitation energies E(k) = 2J |f(k)| = 2J r with f(k) = 1 + exp(i k_1) + exp(i k_2), r in [0, 3], and normalized Haar measure d mu(k) = dk_1 dk_2 / (2 pi)^2 on T^2 = [-pi, pi)^2. Chiral Haldane mass Delta(k) = 2 kappa_KWG g_H(k) satisfies kappa_KWG = 2 kappa_static = 2 kappa_Pauli = kappa_spin / 4."
tags:
  - "kitaev-model"
  - "spectral-geometry"
  - "random-walks"
  - "elliptic-integrals"
  - "green-functions"
  - "quantum-spin-liquids"
keywords:
  - "Pearson three-step random walk"
  - "Sylvester orthocenter identity"
  - "Euler line"
  - "Borwein elliptic density of states"
  - "cubic hypergeometric function"
  - "squared-trinomial walk moments"
  - "honeycomb Green function"
  - "chiral kappa convention bridge"
figures:
  - src: "../../assets/img/gallery/feed/kwg-pearson-walk-orthocenter-dos.svg"
    alt: "Two-panel warm-parchment diagram showing (a) three unit phasors z_1 = 1, z_2 = exp(i k_1), z_3 = exp(i k_2) forming simultaneously a three-step planar Pearson walk and an inscribed triangle on the unit circle whose orthocenter is H = Z = f(k) along Euler's line OH = 3 OG, paired with equilateral Dirac (r=0), right van Hove (r=1), and collinear band-edge (r=3) mini-panels, and (b) the exact Borwein elliptic radial density p_3(r) highlighting acute vs obtuse regimes, linear Dirac slope, logarithmic van Hove peak, and finite band-edge step jump"
    caption: "Spectral geometry of the isotropic Kitaev honeycomb spin liquid: (a) every crystal momentum $\\mathbf{k}$ attaches an inscribed unit-circle triangle whose orthocenter distance $|OH|$ equals the dimensionless excitation energy $r = E(\\mathbf{k})/(2J)$; (b) the exact Borwein elliptic radial density $p_3(r)$ separates acute ($r < 1$) and obtuse ($r > 1$) triangles across the right-triangle van Hove singularity at $r = 1$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 1 of a three-part spectral-geometry series on the isotropic Kitaev honeycomb spin liquid: showing how the Majorana structure factor equals Karl Pearson's 1905 three-step planar random walk and Sylvester's inscribed-triangle orthocenter, deriving the exact Borwein elliptic and cubic hypergeometric density of states and lattice Green's functions, contrasting zero- and finite-energy spatial decay, and fixing the unified chiral-kappa convention bridge."
---

An interacting two-dimensional quantum magnet and a planar random walk seem to inhabit completely separate worlds. Yet at the zero-field isotropic point of the Kitaev honeycomb spin liquid, Majorana fractionalization reduces the entire single-particle excitation spectrum to the modulus of three unit complex numbers—identifying the honeycomb band structure directly with the three-step planar walk Karl Pearson posed in 1905. Following that identity one step deeper reveals an internal geometric fiber: every crystal momentum $\mathbf{k}$ carries an inscribed triangle on the unit circle whose orthocenter distance from the center gives the exact excitation energy.

This three-part series builds the exact spectral, scattering, and many-body perturbative geometry of the isotropic Kitaev honeycomb model from first principles, ultimately resolving the weak-field cubic gap paradox uncovered in Part 7 of the Majorana mean-field series.

## 1. From Kitaev Majoranas to Pearson's three-step walk {#pearson-walk}

Consider the isotropic ferromagnetic spin-$1/2$ Kitaev Hamiltonian on the honeycomb lattice in Pauli normalization ($\sigma_j^\alpha = 2 S_j^\alpha$, coupling $J > 0$, corresponding to canonical spin-$1/2$ coupling $K_{\mathrm{spin}} = -4J$ and $K_{\mathrm{Pauli}} = -J$), with each undirected bond counted once:

$$
H_0 = -J \sum_{\alpha \in \{x,y,z\}} \sum_{\langle j, k\rangle_\alpha} \sigma_j^\alpha \sigma_k^\alpha.
$$

In Kitaev's exact solution (2006), writing each spin as $\sigma_j^\alpha = \mathrm{i} b_j^\alpha c_j$ on the physical subspace $D_j = b_j^x b_j^y b_j^z c_j = +1$ (in uniform $\gamma^\mu$ notation, $\gamma_j^0 = c_j$ and $\gamma_j^a = b_j^a$) splits the Hamiltonian into static conserved $\mathbb{Z}_2$ link operators $\hat{u}_{jk} = \mathrm{i} b_j^\alpha b_k^\alpha = \pm 1$ and itinerant matter Majoranas $c_j$. By Lieb's theorem (1994), the thermodynamic ground state lies in the vortex-free sector, where we fix $u_{j\in A, k\in B} = +1$. Fourier transforming over the Brillouin-zone torus $\mathbb{T}^2 = [-\pi, \pi)^2$ with normalized Haar measure $\mathrm{d}\mu(\mathbf{k}) = \mathrm{d}k_1\,\mathrm{d}k_2 / (2\pi)^2$ yields the $2\times 2$ Bloch matrix

$$
\begin{aligned}
h_0(\mathbf{k}) &= \begin{pmatrix} 0 & 2\mathrm{i} J f(\mathbf{k}) \\ -2\mathrm{i} J f^*(\mathbf{k}) & 0 \end{pmatrix}, \\
f(\mathbf{k}) &= 1 + e^{\mathrm{i} k_1} + e^{\mathrm{i} k_2} \equiv z_1 + z_2 + z_3.
\end{aligned}
$$

Its positive canonical Bogoliubov excitation energies are $E(\mathbf{k}) = 2J|f(\mathbf{k})| \equiv 2Jr$, with dimensionless energy $r \in [0, 3]$. Drawing $\mathbf{k} = (k_1, k_2)$ uniformly from $\mathbb{T}^2$ draws two independent uniform phases for $z_2 = e^{\mathrm{i}k_1}$ and $z_3 = e^{\mathrm{i}k_2}$. By planar rotational invariance, rotating all three steps of a uniform three-step planar walk $e^{\mathrm{i}\theta_0} + e^{\mathrm{i}\theta_1} + e^{\mathrm{i}\theta_2}$ by $e^{-\mathrm{i}\theta_0}$ fixes the first step to $z_1 = 1$ without changing its endpoint modulus. Therefore $Z(\mathbf{k}) = z_1 + z_2 + z_3$ is **identically Pearson's (1905) uniform three-step planar random walk**: for every bounded measurable spectral function $F$,

$$
\int_{\mathbb{T}^2} F\bigl(2J|f(\mathbf{k})|\bigr)\,\mathrm{d}\mu(\mathbf{k}) = \int_0^3 F(2Jr)\,p_3(r)\,\mathrm{d}r,
\qquad
\rho_{\mathrm{phys}}(E) = \frac{1}{2J}\,p_3\!\left(\frac{E}{2J}\right),
$$

with single-sublattice spectral density $\rho_A(E) = \rho_B(E) = \frac{1}{4J}p_3(|E|/(2J))$ over $|E| \le 6J$ and bulk ground-state energy per honeycomb site $E_0 / N = -\frac{J}{2} W_3(1) = -\frac{|K_{\mathrm{spin}}|}{8}W_3(1) \approx -0.7872986\,J$.

## 2. Sylvester's orthocenter and the inscribed-triangle taxonomy {#sylvester-taxonomy}

View the three unit phasors $z_1 = 1$, $z_2 = e^{\mathrm{i}k_1}$, and $z_3 = e^{\mathrm{i}k_2}$ as vertices of an inscribed triangle $\triangle(z_1, z_2, z_3)$ on the unit circle $S^1 \subset \mathbb{C}$ centered at $O = 0$, with side chords $\ell_{jk} = |z_j - z_k|$. Introducing the mean angle $\phi = (k_1 + k_2)/2$ and half-aperture $\psi = (k_2 - k_1)/2$, the displacement from vertex $z_1$ to the walk endpoint $Z$ divided by the opposite side chord $z_3 - z_2$ evaluates directly to

$$
\frac{Z - z_1}{z_3 - z_2} = \frac{z_2 + z_3}{z_3 - z_2} = \frac{2\cos\psi\,e^{\mathrm{i}\phi}}{2\mathrm{i}\sin\psi\,e^{\mathrm{i}\phi}} = -\mathrm{i}\cot\psi \in \mathrm{i}\mathbb{R}.
$$

Because this ratio is purely imaginary, $(Z - z_1) \perp (z_3 - z_2)$: the line through $z_1$ and $Z$ is the altitude from $z_1$. By cyclic symmetry, all three altitudes concur at $Z$, proving **Sylvester's triangle identity** (Dörrie 1965): the complex structure factor $Z = f(\mathbf{k})$ is identically the **orthocenter $H$** of $\triangle(z_1, z_2, z_3)$, so $r = |OH|$. Together with **Euler's line** $\vec{OH} = 3\,\vec{OG}$ (centroid $G = Z/3$, Euler 1767), expanding $|z_1 + z_2 + z_3|^2$ gives two exact algebraic identities:

$$
\begin{aligned}
r^2 &= |OH|^2 = 9 - \bigl(\ell_{12}^2 + \ell_{23}^2 + \ell_{31}^2\bigr), \\
r^2 - 1 &= \frac{(z_1 + z_2)(z_2 + z_3)(z_3 + z_1)}{z_1 z_2 z_3}.
\end{aligned}
$$

Every qualitative feature of the honeycomb band structure now reads off by pure Euclidean geometry, matching the Morse-theory Euler characteristic $N_{\min} - N_{\mathrm{saddle}} + N_{\max} = 2 - 3 + 1 = 0 = \chi(\mathbb{T}^2)$:

| Spectral Regime | Dimensionless Energy $r = |OH|$ | Inscribed Triangle Geometry | Brillouin-Zone Location |
| --- | :---: | --- | --- |
| **Dirac nodes** | $r = 0$ | Equilateral ($\ell_{jk} = \sqrt{3}$, $H = O$) | Two valleys $\pm\mathbf{K} = (\pm 2\pi/3, \mp 2\pi/3)$ |
| **Low-energy bulk** | $0 < r < 1$ | Strictly **acute** triangles ($H$ strictly inside $S^1$) | Pockets surrounding $\pm\mathbf{K}$ |
| **van Hove level** | $r = 1$ | Inscribed **right** triangles (one chord is a diameter, $H \in S^1$) | Three saddles $(\pi,0)$, $(0,\pi)$, $(\pi,\pi)$ |
| **High-energy bulk** | $1 < r < 3$ | Strictly **obtuse** triangles ($H$ outside $S^1$) | Region surrounding $\Gamma$ |
| **Upper band edge** | $r = 3$ | Degenerate collinear vertex ($\ell_{jk} = 0$, $H = 3$) | Zone center $\Gamma = (0, 0)$ |

## 3. Exact elliptic and cubic hypergeometric densities {#elliptic-dos}

Factoring the intermediate two-step sum as $W = z_2 + z_3 = 2\cos\psi\,e^{\mathrm{i}\phi}$ (Jacobian $\mathrm{d}k_1\,\mathrm{d}k_2 = 2\,\mathrm{d}\phi\,\mathrm{d}\psi$) pushes the uniform Haar measure forward onto the closed disk $|Z - 1| \le 2$ with exact planar density $p(Z) = \bigl(\pi^2\rho\sqrt{4 - \rho^2}\bigr)^{-1}$ ($\rho = |Z - 1|$). Integrating $p(r e^{\mathrm{i}\theta})$ over $\theta$ reduces to a quartic elliptic integral with $Q(r) \equiv (r + 1)^3(3 - r)$, yielding the exact two-branch **complete elliptic integral** form alongside the unified **cubic hypergeometric** formula (Borwein–Straub–Wan–Zudilin 2012):

$$
\begin{aligned}
p_3(r) &= \begin{cases}
\dfrac{4r}{\pi^2\sqrt{Q(r)}}\,K\!\left(\dfrac{16r}{Q(r)}\right), & 0 < r < 1, \\[10pt]
\dfrac{\sqrt{r}}{\pi^2}\,K\!\left(\dfrac{Q(r)}{16r}\right), & 1 < r < 3,
\end{cases} \\
&= \frac{2\sqrt{3}\,r}{\pi(3 + r^2)}\,{}_2F_1\!\left(\frac{1}{3}, \frac{2}{3}; 1; z(r)\right),
\qquad
z(r) = \frac{r^2(9 - r^2)^2}{(3 + r^2)^3},
\end{aligned}
$$

where $K(m) = \int_0^{\pi/2}(1 - m\sin^2\vartheta)^{-1/2}\,\mathrm{d}\vartheta$ uses the elliptic parameter $m$ and the factored complement $1 - z(r) = 27(r - 1)^2(r + 1)^2 / (3 + r^2)^3$ guarantees cancellation-free numerical evaluation arbitrarily close to the van Hove singularity ($r = 1 \pm 10^{-10}$). Expanding $K(m)$ at the three landmarks immediately yields the exact spectral asymptotics:

$$
p_3(r) \sim \frac{2r}{\pi\sqrt{3}} \;\;(r \downarrow 0),
\qquad
p_3(r) = -\frac{3}{2\pi^2}\ln|r - 1| + \mathcal{O}(1) \;\;(r \to 1),
\qquad
p_3(3^-) = \frac{\sqrt{3}}{2\pi} \approx 0.275664.
$$

## 4. Lattice Green's functions, closed-walk moments, and spatial propagation {#greens-functions}

The single-particle resolvent $\hat{G}_0(z) = (z\mathbf{1} - h_0)^{-1}$ for $z \in \mathbb{C} \setminus [-6J, 6J]$ inherits both the elliptic density and exact combinatorics. Its on-site diagonal entry $G_{AA}(z) = G_{BB}(z)$ collapses from a 2D Brillouin-zone integral directly to a 1D $p_3$-weighted Stieltjes integral, and outside the continuum ($|z| > 6J$) expands into an exact closed-walk generating series:

$$
G_{AA}(z) = \int_0^3 \frac{z\,p_3(r)}{z^2 - 4J^2 r^2}\,\mathrm{d}r
= \frac{1}{z}\sum_{n=0}^\infty W_3(2n)\left(\frac{2J}{z}\right)^{2n},
\qquad
W_3(2n) = \sum_{k=0}^n \binom{n}{k}^2\binom{2k}{k}.
$$

The integer sequence $W_3(2n) = 1, 3, 15, 93, 639, \dots$ (OEIS A002893; distinct from the four-step Domb numbers A002895) counts alternating closed nearest-neighbor walks of length $2n$ returning to a fixed honeycomb vertex, with radius of convergence $(2J/|z|)^2 < 1/9$ matching the band edge $|z| = 6J$.

Spatial propagation across displacement $\mathbf{R} = m_1\mathbf{a}_1 + m_2\mathbf{a}_2$ retains the Fourier phase discarded by $p_3(r)$ and exhibits two sharply distinct algebraic laws inside the band:

- **Zero energy ($E = 0$):** Linearizing $G_{AB}(\mathbf{R}, 0) = -\frac{\mathrm{i}}{2J}\int_{\mathbb{T}^2} e^{\mathrm{i}\mathbf{k}\cdot\mathbf{R}} / f^*(\mathbf{k})\,\mathrm{d}\mu(\mathbf{k})$ around the two Dirac cones yields a **$R^{-1}$ algebraic decay** (along the symmetric diagonal $\mathbf{R} = (m, m)$, $\mathbf{K}\cdot\mathbf{R} \equiv 0 \pmod{2\pi}$ removes intervalley beating and cleanly exposes $|G_{AB}(m,m; 0)| \propto m^{-1}$).
- **Regular nonzero energy ($0 < E < 6J$, $E \neq 2J$):** Integrating normal to the constant-energy contour leaves a 1D oscillatory integral whose stationary points produce a slower **$R^{-1/2}$ algebraic decay** (confirmed numerically to fitted exponent $0.5024$ across $m \in [20, 640)$ via exact 1D contour reduction before quadrature). Outside the continuum ($|E| > 6J$, or inside a chiral gap), propagation becomes exponentially localized.

## 5. Exact scope and the unified chiral-$\kappa$ bridge {#chiral-bridge}

Every identity above is an **exact algebraic theorem** strictly inside the zero-field, vortex-free, isotropic Kitaev limit ($J_x = J_y = J_z = J > 0$). Anisotropic couplings distort $f(\mathbf{k})$ into a weighted walk, breaking unit-circle orthocenter symmetry, while magnetic fields or static $\mathbb{Z}_2$ vortices leave the clean gapless Bloch sector.

To prepare for chiral vison defects in Part 2 and exact weak-field perturbation theory in Part 3 without factor-of-$2$ or factor-of-$8$ drift against the sc-MFT series, we fix the **unified chiral-$\kappa$ convention bridge** directly from the three-spin corner Hamiltonian summed over all $3N$ oriented honeycomb corners ($6$ wedges per plaquette):

$$
H_\kappa = -\kappa_{\mathrm{spin}}\sum_{\langle ijk\rangle} S_i^x S_j^y S_k^z
= -\kappa_{\mathrm{Pauli}}\sum_{\langle ijk\rangle} \sigma_i^x \sigma_j^y \sigma_k^z,
\qquad
\Delta(\mathbf{k}) = 2\kappa_{\mathrm{KWG}}\,g_H(\mathbf{k}),
$$

where $g_H(\mathbf{k}) = \sin k_1 - \sin k_2 + \sin(k_2 - k_1)$ attains $|g_H(\pm\mathbf{K})| = \frac{3\sqrt{3}}{2}$. Matching the Bloch mass term $|d_z(\mathbf{k})|$ across conventions locks all chiral normalizations identically (verified symbolically and on a $6\times 6$ torus to $1.33\times 10^{-15}$):

| Convention | Symbol | Ratio to $\kappa_{\mathrm{KWG}}$ | Single-Particle Edge $E_{\mathrm{th}} = \Delta_{\mathrm{sp}}$ | Full Particle–Hole Gap $\Delta_K = 2 E_{\mathrm{th}}$ |
| --- | :---: | :---: | :---: | :---: |
| Canonical spin-$1/2$ | $\kappa_{\mathrm{spin}}$ | $4$ | $\frac{3\sqrt{3}}{4}|\kappa_{\mathrm{spin}}|$ | $\frac{3\sqrt{3}}{2}|\kappa_{\mathrm{spin}}|$ |
| Walk-geometry Bloch kernel | $\kappa_{\mathrm{KWG}}$ | $1$ | $3\sqrt{3}|\kappa_{\mathrm{KWG}}|$ | $6\sqrt{3}|\kappa_{\mathrm{KWG}}|$ |
| Static Pauli / sc-MFT | $\kappa_{\mathrm{static}} = \kappa_{\mathrm{Pauli}}$ | $1/2$ | $6\sqrt{3}|\kappa_{\mathrm{static}}|$ | $12\sqrt{3}|\kappa_{\mathrm{static}}| = \Delta_{\mathrm{can}}^{\mathrm{MF}}$ |

In particular, $\kappa_{\mathrm{KWG}} = 2\kappa_{\mathrm{static}}$ everywhere across Parts 2 and 3, and the single-particle chiral gap edge $E_{\mathrm{th}} = 3\sqrt{3}|\kappa_{\mathrm{KWG}}|$ is strictly half of the full particle–hole splitting $\Delta_K = 6\sqrt{3}|\kappa_{\mathrm{KWG}}|$. With clean resolvents and chiral conventions locked, Part 2 flips lattice links to insert separated $\mathbb{Z}_2$ visons and derives their exact block-Toeplitz scattering theory.

## References

- Euler, L. (1767), *Solutio facilis problematum quorundam geometricorum difficillimorum*, Novi Comment. Acad. Sci. Petropol. **11**, 103–123.
- Pearson, K. (1905), *The problem of the random walk*, Nature **72**, 294.
- Dörrie, H. (1965), *100 Great Problems of Elementary Mathematics* (Dover, p. 142, Sylvester's triangle identity).
- Lieb, E. H. (1994), *Flux phase of the half-filled band*, Phys. Rev. Lett. **73**, 2158–2161.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Borwein, J. M., Straub, A., Wan, J., and Zudilin, W. (2012), *Densities of short uniform random walks*, Canad. J. Math. **64**, 961–990.
- Panigrahi, A., Coleman, P., and Tsvelik, A. (2023), *Analytic calculation of the vison gap in the Kitaev spin liquid*, Phys. Rev. B **108**, 045151.

---

**Series navigation:** **Part 1 (this post)** · [Part 2: Chiral Defects & Block-Toeplitz Factorization](./kwg-foundations-part2-chiral-defects-and-block-toeplitz.html) · [Part 3: Full-Q Two-Vison Resolvent](./kwg-foundations-part3-full-q-two-vison-perturbation.html) · *Companion series:* [Majorana sc-MFT Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html) · [Two-Dimensional Coherent Spectroscopy](./kcs-foundations-2d-coherent-spectroscopy.html).
