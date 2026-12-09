---
id: "scmft-part3-kkt-constraints-and-models"
topic_code: "KMF-103"
track_id: "non-integrable-kitaev-layer"
title: "Constraint Geometry & Lift Selection"
subtitle: "The Bloch–gauge hypersphere, unprojected vs. projected magnetization, $T = 0$ KKT saddles and gap-closing kinks, pure-Majorana $\\mathbb{Z}_2$ pairing, Plücker bivectors, and Whitney's line-graph geometry"
revised_at: "2026-12-08"
order: 30
module_mode: "sequence"
sequence_group: "majorana-scmft-foundations"
sequence_title: "Majorana Mean-Field Foundations"
sequence_index: 3
sequence_total: 4
legacy_redirect_from: "notes/feed/scmft-part3-kkt-constraints-and-models.html"
related_modules:
  - "algebraic-projective-and-field-foundations"
  - "fixed-point-dynamics-and-basins"
visible: true
evidence_status: "expository-synthesis"
prerequisites: ""
conventions: "Zero-temperature ($T = 0$) spin-$1/2$ units ($K_{\\mathrm{spin}} = 1$ unless noted); gauge-constraint coupling $H_\\lambda$ includes $+\\boldsymbol{\\lambda}_i \\cdot \\hat{\\mathbf{R}}_i$; unprojected magnetization $m_i^a = \\langle\\hat{L}_i^a\\rangle = \\frac{1}{4}\\langle L^a, V_i\\rangle$ and gauge residual $g_i^a = \\langle\\hat{R}_i^a\\rangle = \\frac{1}{4}\\langle R^a, V_i\\rangle$."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "kkt-conditions"
  - "gauge-constraints"
  - "frustration-graphs"
keywords:
  - "KKT min-max saddle"
  - "Bloch-gauge sphere bound"
  - "unprojected magnetization"
  - "Danskin superdifferential"
  - "Z2 Majorana link pairing"
  - "flat-band gauge neutrality"
  - "Plucker simple bivector"
  - "Whitney line graph theorem"
  - "Elitzur theorem"
source_links:
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Wen (2002), Phys. Rev. B 65, 165113"
    url: "https://arxiv.org/abs/cond-mat/0107071"
  - label: "Pedrocchi, Chesi & Loss (2011), Phys. Rev. B 84, 165414"
    url: "https://arxiv.org/abs/1105.4573"
  - label: "Borwein et al. (2012), Canad. J. Math. 64, 961"
    url: "https://arxiv.org/abs/1103.2995"
  - label: "Zschocke & Vojta (2015), Phys. Rev. B 92, 014403"
    url: "https://arxiv.org/abs/1502.03063"
  - label: "Chapman & Flammia (2020), Quantum 4, 278"
    url: "https://arxiv.org/abs/2003.05465"
figures:
  - src: "../../assets/img/gallery/feed/scmft-whitney-eta-geometry.svg"
    alt: "Whitney K_3 triangle versus K_{1,3} star frustration-graph dichotomy for common-basis monomial triples separating SO(3) (eta = +1) from Kitaev (eta = -1), paired with the non-expansive eta in [-1, +1] Kitaev matter-link Fock factor (1-eta)^2/4 and flat single-site lifted norm 2||O||_op = max(1, |eta|) = 1"
    caption: "Why lift selection matters: (a) for common-basis monomial triples, Whitney's $K_3$ vs. $K_{1,3}$ graph exception separates the three-Majorana $\\mathrm{SO}(3)$ triangle from Kitaev's four-Majorana star (which maps honeycomb vertices to isolated dimers); (b) along the non-expansive interval $\\eta \\in [-1, +1]$, the Kitaev matter-link Fock factor $(1-\\eta)^2/4$ drops from $1$ at $\\eta = -1$ to $1/4$ at $\\eta = 0$ and $0$ at $\\eta = +1$, while the flat upper reference line shows the normalized single-site lifted operator norm $2\\|\\hat{\\mathcal{O}}(\\mathsf{L}^a + \\eta\\mathsf{R}^a)\\|_{\\mathrm{op}} = \\max(1, |\\eta|) = 1$ on $[-1, +1]$ (distinct from the full unit-Kitaev bond Fock superoperator spectral radius $(1+|\\eta|)^2/4$)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/gallery/feed/scmft-kkt-minmax-geometry.svg"
    alt: "Single-spin physical feasibility disks |lambda - eta h| < |h| for eta = -1, 0, +1 alongside the T=0 KKT min-max saddle geometry distinguishing the global concave dual d(lambda) from the frozen quadratic dual d_quad"
    caption: "Zero-temperature constraint geometry: (a) every multiplier in the open ball $|\\boldsymbol{\\lambda} - \\eta\\mathbf{h}| < |\\mathbf{h}|$ selects the same physical single-spin ground state, with ball center $-\\mathbf{h}$ (for Kitaev's lift) as a distinguished symmetric choice rather than a unique multiplier; (b) on an interacting lattice, the global concave dual $d(\\boldsymbol{\\lambda})$ can kink at zero-mode closings or gapped branch crossings while the frozen-background quadratic dual $d_{\\mathrm{quad}}$ has curvature $-\\mathbf{H}_{\\lambda\\lambda} \\preceq 0$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "How gauge constraints shape zero-temperature Majorana mean-field landscapes: proving the Bloch–gauge hypersphere bound, separating unprojected from Gutzwiller-projected magnetization, analyzing $T = 0$ min–max saddles and gap-closing kinks, deriving exact Kitaev solvability via $\\mathbb{Z}_2$ link pairing, and explaining lift selection through Plücker bivectors and Whitney's $K_3$ vs. $K_{1,3}$ theorem."
glossary_terms:
  - "kkt-kinks"
  - "gutzwiller-projection"
  - "gaussian-wick"
  - "majorana-clifford"
  - "plucker-whitney-graphs"
  - "z2-vison"
  - "projective-symmetry-group"
  - "kitaev-honeycomb-model"
  - "pauli-sos-sdp-bounds"
---

Enforcing the local physical-space constraint $D_i = +1$ (equivalently $\hat{\mathbf{R}}_i = \mathbf{0}$) on every lattice site is the central geometric tension of parton mean-field theory. Any Gaussian wavefunction with nontrivial inter-site hopping anticommutes with $D_i$ and leaks into $D_i = -1$, so $T = 0$ sc-MFT replaces the local projector by a Karush–Kuhn–Tucker (KKT) saddle over Lagrange multipliers $\boldsymbol{\lambda}_i$ enforcing $\mathbf{g}_i \equiv \langle\hat{\mathbf{R}}_i\rangle_\Omega = \mathbf{0}$—shaping the admissible spin radius, causing non-differentiable kinks at gap closings, and separating genuine spin liquids from unphysical lifts.

## 1. The Bloch–gauge hypersphere, unprojected magnetization, and the single-spin ball {#bloch-gauge-bound}

Because $\{\mathsf{L}^a, \mathsf{R}^a\}$ is an orthonormal basis of $\mathfrak{so}(4)$ under $\langle\mathsf{A},\mathsf{B}\rangle = \operatorname{Tr}(\mathsf{A}^T\mathsf{B})$, every real skew vertex $0$-cochain $\mathsf{V}_i \in \mathfrak{so}(4)$ expands uniquely into two real three-vectors: $\mathbf{m}_i$ (local **magnetic** spin polarization on $\mathsf{L}$) and $\mathbf{g}_i$ (local **gauge** residual on $\mathsf{R}$):

$$
\mathsf{V}_i = 4\sum_{a\in\{x,y,z\}}\bigl(m_i^a\,\mathsf{L}^a + g_i^a\,\mathsf{R}^a\bigr),
\quad
m_i^a \equiv \langle\hat{L}_i^a\rangle_\Omega = \frac{1}{4}\langle\mathsf{L}^a, \mathsf{V}_i\rangle,
\quad
g_i^a \equiv \langle\hat{R}_i^a\rangle_\Omega = \frac{1}{4}\langle\mathsf{R}^a, \mathsf{V}_i\rangle.
$$

**Is $\mathbf{m}_i$ truly the physical magnetization?** On any strictly physical state ($D_i = +1$), the **single-site** canonical embedding $\hat{\mathbf{L}}_i = \pi_{+,i}(\mathbf{S}_i)$ acts faithfully as $\mathbf{S}_i$, so $\mathbf{m}_i$ is exact local spin polarization (magnetic moment $g_L\mu_B\mathbf{m}_i$). On an *unprojected* Gaussian state, however, site $i$ occupies $D_i = +1$ with local probability $p_{+,i} = \langle P_{+,i}\rangle_\Omega = \frac{1}{2}(1 + \operatorname{Pf}(\mathsf{V}_i))$, so $\mathbf{m}_i = p_{+,i}\,\langle\mathbf{S}_i\rangle_{D_i=+1}$ is the *unprojected mean-field magnetization*—conditioned strictly on the **local** sector $D_i = +1$ (distinct from the **global** Gutzwiller-projected expectation $\langle P_G \hat{\mathbf{L}}_i P_G\rangle / \langle P_G\rangle$ across all $N$ sites!), while Kitaev's lifted expectation $\langle\hat{\mathbf{L}}_i - \hat{\mathbf{R}}_i\rangle_\Omega = \mathbf{m}_i - \mathbf{g}_i$ coincides with $\mathbf{m}_i$ once $\mathbf{g}_i = \mathbf{0}$ is enforced.

Quantum admissibility ($\mathbf{1}_4 + \mathrm{i}\mathsf{V}_i \succeq 0$) bounds the eigenvalues of $\mathrm{i}\mathsf{V}_i$ inside $[-1, +1]$, yielding $\|\mathsf{V}_i\|_F^2 = 16(\|\mathbf{m}_i\|_2^2 + \|\mathbf{g}_i\|_2^2) \le 4$, and hence the exact **Bloch–gauge hypersphere bound**:

$$
\|2\mathbf{m}_i\|_2^2 + \|2\mathbf{g}_i\|_2^2 \le 1.
$$

On a gauge-neutral site ($\mathbf{g}_i = \mathbf{0}$), this recovers the physical spin-$1/2$ Bloch ball $\|2\mathbf{m}_i\|_2 \le 1$; any unphysical leakage $\mathbf{g}_i \neq \mathbf{0}$ strictly shrinks the admissible spin radius.

For a single isolated spin in a Zeeman field $H = -\mathbf{h}\cdot\mathbf{S}$, Kitaev's lift yields $\widehat{H}_\lambda = -\mathbf{h}\cdot\hat{\mathbf{L}} + (\boldsymbol{\lambda} + \mathbf{h})\cdot\hat{\mathbf{R}}$ with exact levels $E_+ = \pm\frac{1}{2}|\mathbf{h}|$ ($D = +1$) and $E_- = \pm\frac{1}{2}|\boldsymbol{\lambda} + \mathbf{h}|$ ($D = -1$). Every multiplier inside the open feasibility ball

$$
|\boldsymbol{\lambda} + \mathbf{h}| < |\mathbf{h}|
$$

selects the *exact same* physical ground state with $\mathbf{g} = \mathbf{0}$—demonstrating explicit **multiplier nonuniqueness** (KMF-103-F02a)! The ball center $\boldsymbol{\lambda} = -\mathbf{h}$ is therefore a distinguished symmetric choice that maximizes the gap to the unphysical sector (quenching the unphysical splitting), rather than a unique multiplier. Notice also what happens on the boundary $|\boldsymbol{\lambda} + \mathbf{h}| = |\mathbf{h}|$ (for instance $\boldsymbol{\lambda} = \mathbf{0}$): the physical and unphysical ground states become degenerate, so $\mathbf{0} \in \partial d_{\mathrm{quad}}$ holds via the physical ground state, yet the symmetric equal-weight half-filled average ($\Omega|_{\ker\mathbf{A}} = \mathbf{0}$) has nonzero gauge residual $g_\parallel = -\frac{1}{4} \neq 0$! (Replacing $\boldsymbol{\lambda}\cdot\hat{\mathbf{R}}$ by a scalar penalty $+\mu_G\hat{\mathbf{R}}^2 = \frac{3}{8}\mu_G(\mathbf{1} - D)$ works for one spin, but $\hat{\mathbf{R}}_i^2$ is *quartic* in Majoranas and would require Wick decoupling on a lattice.)

## 2. Zero-temperature KKT min–max saddles, kinks, and epistemic boundaries {#kkt-and-beyond}

<details class="tufte-sidenote" id="sn-kmf103-degenerate-projectors" markdown="1">
<summary>Wiki · Degenerate $T = 0$ projectors &amp; KKT kinks</summary>

Zero-mode faces $\mathrm{OGr}(m, 2m)$, Danskin superdifferentials $\partial d_{\mathrm{quad}}(\boldsymbol{\lambda}_0)$, and why $\mathbf{0} \in \partial d_{\mathrm{quad}}$ does not force every pure minimizer to be gauge-neutral. <a class="glossary-wiki-link" data-glossary-term="kkt-kinks" href="../../notes/feed/degenerate-zero-temperature-projectors.html">Read Wiki note →</a>

</details>

While an isolated spin has $[\widehat{H}_\lambda, D] = 0$ and therefore a completely flat feasibility plateau across the open ball $|\boldsymbol{\lambda} + \mathbf{h}| < |\mathbf{h}|$, inter-site hopping $\mathbf{A}_{ij}(\mathsf{U}) \neq \mathbf{0}$ breaks $[H_{\mathrm{MF}}, D_i] = 0$ and curves that plateau into a saddle $\min_{\Omega\in\mathcal{M}_{\mathrm{QF}}} \max_{\boldsymbol{\lambda}\in\mathbb{R}^{3N}} \mathcal{L}(\Omega,\boldsymbol{\lambda})$ (KMF-103-F02b), where $\mathcal{L}(\Omega,\boldsymbol{\lambda}) = \mathcal{E}(\Omega) + \sum_i \boldsymbol{\lambda}_i\cdot\mathbf{g}_i(\Omega)$. Physically, $\boldsymbol{\lambda}_i$ acts like a chemical potential coupled with a *plus* sign to $\hat{\mathbf{R}}_i$, pushing $g_i^a$ downward as $\lambda_i^a$ increases ($\partial g/\partial\lambda \le 0$). As separated in Part 2, the **global interacting dual** $d(\boldsymbol{\lambda}) = \inf_{\Omega\in\mathcal{M}_{\mathrm{QF}}}\mathcal{L}(\Omega,\boldsymbol{\lambda})$ is globally concave everywhere and can kink at **either** zero-mode gap closings **or** gapped first-order branch crossings, whereas holding $(\mathsf{U},\mathsf{V})$ fixed defines the **frozen-background quadratic dual** $d_{\mathrm{quad}}(\boldsymbol{\lambda}) \equiv \inf_\Omega \omega_\Omega(\widehat{H}_{\mathrm{MF}}(\mathsf{U},\mathsf{V},\boldsymbol{\lambda})) = -\frac{1}{2}\sum_k \varepsilon_k(\boldsymbol{\lambda}) + E_{\mathrm{const}}$:

- **Smooth gapped dome ($\varepsilon_k > 0$):** $d_{\mathrm{quad}}(\boldsymbol{\lambda})$ is smooth with $\partial d_{\mathrm{quad}}/\partial\lambda_i^a = g_i^a(\boldsymbol{\lambda})$ and negative semidefinite curvature $\nabla_{\boldsymbol{\lambda}}^2 d_{\mathrm{quad}} = -\mathbf{H}_{\lambda\lambda} = (\partial\mathbf{g}/\partial\boldsymbol{\lambda})|_{\mathsf{U},\mathsf{V}} \preceq 0$ (the bare fixed-$\mathbf{A}$ static Lehmann susceptibility, distinct from the full self-consistent branch susceptibility $\chi^{\mathrm{branch}}$ of Part 2).
- **Gapless ridges and zero-mode faces ($\dim\ker\mathbf{A} = 2m > 0$):** $d_{\mathrm{quad}}(\boldsymbol{\lambda})$ remains concave but can crease into a **non-differentiable kink** governed by Danskin's superdifferential $\partial d_{\mathrm{quad}}(\boldsymbol{\lambda}_0) = \operatorname{conv}\{\mathbf{g}(\Omega) : \Omega \text{ minimizes }\widehat{H}_{\mathrm{MF}}(\boldsymbol{\lambda}_0)\}$. Crucially, $\mathbf{0} \in \partial d_{\mathrm{quad}}(\boldsymbol{\lambda}^*)$ guarantees the existence of a feasible *mixed* state (convex combination on the degenerate face), **not** that every pure minimizer or the symmetric midpoint $\Omega|_{\ker\mathbf{A}} = \mathbf{0}$ is automatically gauge-neutral (as the single-spin boundary above proves)—unless symmetry forces $\mathbf{g} \equiv \mathbf{0}$ identically across the entire zero-mode face (as in the symmetric Dirac-node phase, where $d_{\mathrm{quad}}$ stays smooth along $\boldsymbol{\lambda}$!).

Because $d(\boldsymbol{\lambda})$ is concave in $\boldsymbol{\lambda}$, every valid constrained solution sits at a **saddle** (maximum in $\boldsymbol{\lambda}$, minimum in $\Omega$): unconverged iterates off $\mathbf{g} = \mathbf{0}$ can drop artificially *below* the true constrained energy and must never be used to rank competing phases.

Three structural theorems bound what unprojected Gaussian states can claim:

1. **Elitzur's theorem (1975) and Projective Symmetry Groups (Wen 2002):** Local gauge symmetries cannot break spontaneously on $\mathcal{H}_{\mathrm{spin}}$, so bond $1$-cochains $\mathsf{U}_{ij}$ are gauge-fixed saddle coordinates and physical lattice/spin symmetries act projectively—the lattice promotion of the projective tower from Part 1.
2. **Gutzwiller projection gap and the zero-projection witness:** Because an unprojected pure Gaussian state $|\Phi(\Omega)\rangle$ leaks into $D_i = -1$ sectors, unprojected $E_{\mathrm{MF}}$ is *not* an automatic variational upper bound on exact $E_0$. **Only when the physical projection weight is strictly nonzero** ($\langle\Phi(\Omega)|P_G|\Phi(\Omega)\rangle > 0$) does the Gutzwiller-projected energy $E_{\mathrm{MF}}^{\mathrm{proj}} = \langle\Phi(\Omega)|P_G \widehat{H}_0 P_G|\Phi(\Omega)\rangle / \langle\Phi(\Omega)|P_G|\Phi(\Omega)\rangle \ge E_0$ (written on the lifted Hamiltonian $\widehat{H}_0$ acting on $\mathcal{F}_\Lambda$) give a strict upper bound! Crucially, exact average gauge neutrality ($\mathbf{g}_i = \mathbf{0}$) does **not** guarantee $P_G|\Phi(\Omega)\rangle \neq 0$: on the ferromagnetic Heisenberg dimer $H = -\mathbf{S}_1\cdot\mathbf{S}_2$ ($E_0 = -\frac{1}{4}$), the pure all-paired Gaussian state $\mathsf{U}_{12} = \operatorname{diag}(-1,+1,+1,+1)$, $\mathsf{V}_1 = \mathsf{V}_2 = \mathbf{0}$ satisfies $\mathbf{g}_1 = \mathbf{g}_2 = \mathbf{0}$ and attains Kitaev-lifted energy $-\frac{3}{4} < E_0$, yet has $\operatorname{Pf}(\Omega) = -1$ and hence **identically zero physical projection weight** ($\langle\Phi(\Omega)|P_G|\Phi(\Omega)\rangle = 0$)!
3. **2-RDM SDP lower bounds:** Convex two-body reduced-density-matrix relaxations bracket the exact ground energy from below: $E_{\mathrm{SDP}}^{(2)} \le E_0 \le E_{\mathrm{MF}}^{\mathrm{proj}}$ (whenever $P_G|\Phi(\Omega)\rangle \neq 0$).

## 3. Exact Kitaev solvability via pure-Majorana $\mathbb{Z}_2$ pairing and the extended honeycomb magnet {#honeycomb}

Putting the microscopic pure-Kitaev honeycomb Hamiltonian $H$ and its Kitaev lift $\widehat{H}$ side by side displays the exact reordering minus sign:

$$
\begin{aligned}
H &= \sum_{\langle ij\rangle_c} K_c\, S_i^c S_j^c \in \mathcal{A}_{\mathrm{spin}}, \\[4pt]
\widehat{H}
  &= \sum_{\langle ij\rangle_c} K_c\,(\hat{L}_i^c - \hat{R}_i^c)(\hat{L}_j^c - \hat{R}_j^c) \\
  &= -\frac{1}{4}\sum_{\langle ij\rangle_c}
     K_c\,(\mathrm{i}\gamma_i^c\gamma_j^c)(\mathrm{i}\gamma_i^0\gamma_j^0),
\end{aligned}
$$

with ferromagnetic coupling corresponding to $K_c < 0$. Why does this quartic model solve itself inside $T = 0$ sc-MFT using purely Majorana and $\mathbb{Z}_2$ gauge operators?

- **Pure-Majorana $\mathbb{Z}_2$ link pairing and row-norm decoupling:** For any pair of distinct Majoranas $(\gamma^p, \gamma^q)$, the Hermitian bilinear $\hat{u}_{pq} \equiv \mathrm{i}\gamma^p\gamma^q$ obeys $\hat{u}_{pq}^2 = \mathbf{1}$ ($\operatorname{spec} = \{+1, -1\}$) with Gaussian expectation $\Omega_{pq} = \langle\hat{u}_{pq}\rangle_\Omega \in [-1, +1]$. On the trivalent honeycomb lattice, each bond Majorana $\gamma_i^c$ appears on *only one* $c$-bond, so every bond operator $\hat{u}_{ij}^c = \mathrm{i}\gamma_i^c\gamma_j^c$ commutes mutually and with $\widehat{H}$, locking into a static conserved $\mathbb{Z}_2$ gauge eigenvalue $u_{ij}^c = \pm 1$. Because every row of an admissible covariance matrix obeys $\sum_r \Omega_{pr}^2 \le 1$, saturating $|\mathsf{U}_{ij}^{cc}| = |\langle\hat{u}_{ij}^c\rangle_\Omega| = 1$ exhausts the entire row-norm budget and forces $\Omega_{pr} = \Omega_{qr} = 0$ for *every other mode $r$*—completely decoupling the frozen $\mathbb{Z}_2$ bond pairs from the itinerant matter modes $\gamma_i^0$!
- **Exact $8\times 8$ Bloch decoupling, Flat-Band Gauge Neutrality, and the finite-volume matter-parity rule:** Plugging $J_{\langle ij\rangle_c}^{ab} = K\delta_{ac}\delta_{bc}$ into the specialized assembly equations of `KMF-102` collapses $(\mathbf{A}_{ij})_{00} = -\frac{K}{2}\mathsf{U}_{ij}^{cc}$ and $(\mathbf{A}_{ij})_{cc} = -\frac{K}{2}\mathsf{U}_{ij}^{00}$, with zero on-site sublattice blocks $\mathbf{B}_A = \mathbf{B}_B = \mathbf{0}$. In the Lieb zero-flux ground state ($\mathsf{U}_c^{cc} = +1$), the itinerant $\gamma^0$ matter mode forms Dirac bands $\varepsilon_0(\mathbf{k}) = \pm\frac{|K|}{2}|f(\mathbf{k})|$ whose Brillouin-zone integral (normalized by the real-space unit-cell area $A_{\mathrm{uc}} = \frac{\sqrt{3}}{2}$) gives the exact Borwein integral $|\bar{u}_0| = \frac{A_{\mathrm{uc}}}{3}\int_{\mathrm{BZ}}\frac{\mathrm{d}^2 k}{(2\pi)^2}|f(\mathbf{k})| = \frac{1}{3}W_3(1) \approx 0.5248657$ alongside six flat gauge bands at $\pm\frac{|K|}{2}|\bar{u}_0|$. Because every frozen bond pair saturates its row norm, $\mathsf{V}_i \equiv \mathbf{0}$, enforcing **Flat-Band Gauge Neutrality** ($\boldsymbol{\lambda}_i^* \equiv \mathbf{0}$) automatically. Combining the band energy ($-\frac{3}{4}|K||\bar{u}_0|$) and Euler counterterm ($+\frac{3}{8}|K||\bar{u}_0|$) gives $E_{\mathrm{MF}}/N = -\frac{|K|}{8}W_3(1) \approx -0.19682465|K|$—matching Kitaev's exact thermodynamic ground-state energy density to all digits. On a **finite periodic torus**, however, one must respect the **global matter-parity selection rule** (Pedrocchi–Chesi–Loss 2011; Zschocke–Vojta 2015): flipping the three bonds at one vertex leaves plaquette fluxes and the enlarged matter spectrum invariant under $\gamma_i^0 \to -\gamma_i^0$, yet flips $\prod_j D_j$ and changes which matter occupations survive projection! On a periodic $2\times 2$ honeycomb torus ($N = 8$, canonical spin-$1/2$ units $K_{\mathrm{spin}} = 1$), exact spin-space diagonalization gives $E_0(\mathbf{d} = +\mathbf{1}) = -\sqrt{3} \approx -1.73205$ vs. $-1.57313$ with one flipped parity ($d_0 = -1$), and the uniform-link Gaussian vacuum has $\operatorname{Pf}(\Omega) = -1$ ($P_G|\Phi(\Omega)\rangle = 0$), requiring either the fixed-parity excitation of `KMF-102` (cost $+\varepsilon_{\min} = \mathcal{O}(1/L) \to 0$) or a physical boundary-twist sector. Whenever a finite-volume Gaussian eigenstate lies in the physical parity sector ($P_G|\Phi(\Omega)\rangle \neq 0$), it projects onto an exact physical eigenstate with **zero Gutzwiller shift**.
- **Perturbing away from integrability ($J\text{--}K\text{--}\Gamma\text{--}\Gamma'\text{--}D\text{--}\mathbf{h}$):** Turning on non-Kitaev couplings hybridizes $\gamma^c$ with $\gamma^0$, melting the frozen $\mathbb{Z}_2$ gauge bonds into dynamical visons and opening a finite Gutzwiller gap. In the analytical polarized limit ($\mathsf{U}_{ij} = \mathbf{0}$, summing $\mathbb{J} \equiv \sum_c \mathbf{J}_c$ with eigenvalues $3J+K-\Gamma$ twice and $3J+K+2\Gamma$), choosing the symmetric **center multiplier** $\boldsymbol{\lambda}_{\mathrm{pol}} = -\mathbf{h} + \mathbb{J}\mathbf{m} = -\mathbf{h}_{\mathrm{eff}}$ (one distinguished point inside the valid multiplier cone on the polarized polytope boundary $\mathbf{g} = \mathbf{0}$) versus eliminating $\boldsymbol{\lambda}^*(\mathbf{g}) = -\mathbf{h} + \mathbb{J}(\mathbf{m} - \mathbf{g})$ along the longitudinal HS profile yields two distinct quadratic forms:

$$
\begin{aligned}
f(\mathbf{m}, \mathbf{g}; \boldsymbol{\lambda}_{\mathrm{pol}})
  &= \frac{1}{2}\mathbf{m}^T\mathbb{J}\mathbf{m}
     - \mathbf{h}^T\mathbf{m}
     + \frac{1}{2}\mathbf{g}^T\mathbb{J}\mathbf{g}, \\[4pt]
f_{\mathrm{elim}}(\mathbf{m}, \mathbf{g})
  &= \frac{1}{2}\mathbf{m}^T\mathbb{J}\mathbf{m}
     - \mathbf{h}^T\mathbf{m}
     - \frac{1}{2}\mathbf{g}^T\mathbb{J}\mathbf{g}.
\end{aligned}
$$

Local gauge curvature along the **eliminated / HS profile** $f_{\mathrm{elim}}$ is strictly convex iff **$-\mathbb{J} \succ 0$** (all three eigenvalues of $\mathbb{J}$ negative—strictly stronger than $\det\mathbb{J} < 0$). On the physical Bloch-sphere boundary $\|\mathbf{m}\|_2 = \frac{1}{2}$, local stability of the polarized state must be tested over **admissible variations** obeying $\|2\mathbf{m}\|_2^2 + \|2\mathbf{g}\|_2^2 \le 1$, where the boundary constraint linearly stabilizes $\mathbf{g} = \mathbf{0}$ even in the fixed-$\boldsymbol{\lambda}_{\mathrm{pol}}$ primal energy whenever $\mathbf{h}_{\mathrm{eff}} \neq \mathbf{0}$.

## 4. Lift selection: Plücker simple bivectors, Whitney's $K_3$ vs. $K_{1,3}$, and fixing $\eta = -1$ {#lift-selection}

<details class="tufte-sidenote" id="sn-kmf103-plucker-whitney" markdown="1">
<summary>Wiki · Plücker simple bivectors &amp; Whitney graphs</summary>

How algebraic simplicity ($\omega \wedge \omega = 0$) and Whitney's unique $K_3 \leftrightarrow K_{1,3}$ line-graph exception canonically single out Kitaev's $\eta = -1$ lift. <span class="glossary-wiki-planned" data-glossary-term="plucker-whitney-graphs" data-wiki-slug="plucker-simple-bivectors-and-whitney-graphs">Concept Wiki note planned</span>

</details>

Replacing Kitaev's lift $\hat{L}_i^a - \hat{R}_i^a$ with a continuous gauge-admixture family $\mathsf{L}^a + \eta\mathsf{R}^a$ ($\eta \in \mathbb{R}$) alters the unphysical ideal $\mathcal{I}_{\mathrm{unphys}}$ and destroys a single variational baseline across extended phase diagrams. Four algebraic results—visualized in the opening plate KMF-103-F01—explain why fixing $\eta = -1$ is structurally canonical:

1. **Constructive reduction to $\eta \in [-1, +1]$:** Imposing $C C^T$-isotropy together with $\mathrm{SO}(3)_R$ gauge equivalence reduces $C \in \mathbb{R}^{3\times 3}$ in $\mathsf{L}^a + \sum_b C^{ab}\mathsf{R}^b$ to one scalar $\eta$ with singular values $\lambda_\pm = \frac{1}{2}|1 \mp \eta|$ and directional operator norm $\frac{1}{2}\max(1, |\eta|)$. Choosing $|\eta| > 1$ makes the unphysical $D = -1$ sector exceed the physical spin norm $\frac{1}{2}$, so directional non-expansiveness restricts physical lifts to **$\eta \in [-1, +1]$**.
2. **General-$M$ Plücker simple-bivector theorem:** A quadratic bilinear $2\hat{\mathcal{O}}(\mathsf{A})$ squares to $+\mathbf{1}$ iff $\mathsf{A}$ is a **rank-$2$ simple bivector** ($\mathsf{A}\wedge\mathsf{A} = 0$, which for $M = 4$ is simply $\operatorname{Pf}(\mathsf{A}) = 0$). Along $\mathsf{L}^a + \eta\mathsf{R}^a$, $\operatorname{Pf} = \frac{1}{4}(1 - \eta^2)$ vanishes uniquely at **$\eta = -1$** (Kitaev) and **$\eta = +1$** ($\mathrm{SO}(3)$ three-Majorana).
3. **Whitney's graph theorem ($K_3$ vs. $K_{1,3}$) and Chapman–Flammia (2020):** For three single-monomial quadratic lifts sharing a **common Majorana basis**, every Pauli-involution Hamiltonian defines an anticommutation *frustration graph* $\mathcal{G}$, solvable by free fermions iff $\mathcal{G}$ is a *line graph* $\mathcal{L}(\mathcal{R})$. Whitney's 1932 theorem states that a connected line graph determines its root graph $\mathcal{R}$ uniquely—with **one single exception in all of graph theory**: the triangle $K_3$ is the line graph of *both* $K_3$ (the 3-Majorana $\mathrm{SO}(3)$ triangle at $\eta = +1$) and the claw $K_{1,3}$ (Kitaev's 4-Majorana star at $\eta = -1$, whose three leaves pair cleanly across trivalent honeycomb bonds!).
4. **Why we fix $\eta = -1$ rather than sweeping $\eta$:** Along the isotropic slice, the **Kitaev matter-link Fock factor** scales as $(1 - \eta)^2/4$ (falling from $1$ at $\eta = -1$ to $1/4$ at $\eta = 0$, where an unbiased solver collapses into a $C_3$-broken dimer solid or ferromagnet, and $0$ at $\eta = +1$, where the full unit-Kitaev bond Fock superoperator spectral radius $\max\bigl(\frac{(1-\eta)^2}{4}, \frac{(1+\eta)^2}{4}\bigr) = \frac{(1+|\eta|)^2}{4}$ sits entirely in the gauge-only channel rather than the matter-link channel!). Moreover, varying $\eta$ changes $\widehat{H}_\perp \in \mathcal{I}_{\mathrm{unphys}}$ itself, so energies at different $\eta$ values belong to inequivalent extended Hamiltonians. Fixing **$\eta = -1$ globally** anchors the extended phase diagram to the exact zero-gap Kitaev limit inside one consistent variational functional.

## 5. References {#references}

- Whitney, H. (1932), *Congruent graphs and the connectivity of graphs*, Amer. J. Math. **54**, 150–168.
- Elitzur, S. (1975), *Impossibility of spontaneously breaking local symmetries*, Phys. Rev. D **12**, 3978.
- Wen, X.-G. (2002), *Quantum orders and symmetric spin liquids*, Phys. Rev. B **65**, 165113, [arXiv:cond-mat/0107071](https://arxiv.org/abs/cond-mat/0107071).
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414, [arXiv:1105.4573](https://arxiv.org/abs/1105.4573).
- Borwein, J. M., Straub, A., Wan, J., and Zudilin, W. (2012), *Densities of short uniform random walks*, Canad. J. Math. **64**, 961–990, [arXiv:1103.2995](https://arxiv.org/abs/1103.2995).
- Zschocke, F., and Vojta, M. (2015), *Physical states and finite-size effects in Kitaev's honeycomb model: Bond disorder, spin vacancies, and NMR line shape*, Phys. Rev. B **92**, 014403, [arXiv:1502.03063](https://arxiv.org/abs/1502.03063).
- Chapman, A., and Flammia, S. T. (2020), *Characterization of solvable spin models via graph invariants*, Quantum **4**, 278, [arXiv:2003.05465](https://arxiv.org/abs/2003.05465).
