---
id: "scmft-part3-kkt-constraints-and-models"
title: "Majorana Mean-Field Theory (Part 3): KKT Geometry, Exact Kitaev Solvability, Extended Magnets, and Lift Selection"
subtitle: "The Bloch–gauge hypersphere, unprojected vs. projected magnetization, T=0 KKT saddles and kinks, pure-Majorana Z_2 pairing, Plücker simple bivectors, and Whitney's line-graph geometry"
date: "2026-12"
revised_at: "2026-12"
order: 93
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–4)"
prerequisites: "Parts 1–2: Universal (L^a, R^a) ideals, Kitaev's single-pair lift Lhat^a - Rhat^a, and T=0 closed-form mean-field assembly."
conventions: "Zero-temperature (T=0) focus; spin-1/2 units; H_lambda includes +lambda_i . Rhat_i; unprojected magnetization m_i^a = <Lhat_i^a> = (1/4)<L^a, V_i>, gauge residual g_i^a = <Rhat_i^a> = (1/4)<R^a, V_i>."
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
figures:
  - src: "../../assets/img/gallery/feed/scmft-kkt-minmax-geometry.svg"
    alt: "Single-spin physical feasibility disks |lambda - eta h| < |h| for eta = -1, 0, +1 alongside the T=0 KKT min-max saddle geometry illustrating concavity in lambda and gap-closing kinks"
    caption: "Zero-temperature constraint geometry: (a) shifting the lift parameter eta translates the single-spin feasibility ball in multiplier space (centered at lambda = -h for Kitaev's lift); (b) on an interacting lattice, dual concavity turns every constrained solution into a primal–dual min–max saddle."
    kind: "labeled-svg"
    max_width: "100%"
  - src: "../../assets/img/gallery/feed/scmft-whitney-eta-geometry.svg"
    alt: "Whitney K_3 triangle versus K_{1,3} star frustration-graph dichotomy separating SO(3) (eta = +1) from Kitaev (eta = -1), paired with the non-expansive eta in [-1, +1] Fock-weight curve explaining why fixing eta = -1 anchors the variational phase diagram"
    caption: "Why lift selection matters: (a) Whitney's K_3 vs. K_{1,3} graph exception separates the three-Majorana SO(3) triangle from Kitaev's four-Majorana star (which maps honeycomb vertices to isolated dimers); (b) the non-expansive interval eta in [-1, +1] shows how eta = 0 suppresses Kitaev bond weight by 4x relative to eta = -1."
    kind: "labeled-svg"
    max_width: "100%"
summary: "Part 3 of a self-contained four-part theoretical review of zero-temperature Majorana sc-MFT: proving the Bloch–gauge hypersphere bound, clarifying unprojected vs. Gutzwiller-projected magnetization, analyzing T=0 KKT min–max saddles and gap-closing kinks, deriving exact Kitaev solvability via pure-Majorana Z_2 link pairing and the extended honeycomb polarized stability law, and explaining lift selection via Plücker simple bivectors and Whitney's K_3 vs. K_{1,3} line-graph theorem."
---

Enforcing the local physical-space constraint $D_i = +1$ (equivalently $\hat{\mathbf{R}}_i = \mathbf{0}$) on every site is the central subtlety of parton mean-field theory. Any Gaussian wavefunction with nontrivial inter-site hopping anticommutes with $D_i$ and mixes $D_i = +1$ with $D_i = -1$, so $T = 0$ sc-MFT relaxes the operator identity to the site-resolved average constraint $\mathbf{g}_i \equiv \langle\hat{\mathbf{R}}_i\rangle_\Omega = \mathbf{0}$ via Lagrange multipliers $\boldsymbol{\lambda}_i$. Below we trace how these constraints shape $T = 0$ saddle geometry, why the pure Kitaev honeycomb model solves itself with zero projection gap, how non-Kitaev perturbations reshape stability, and why representation geometry singles out Kitaev's fixed lift.

## 1. The Bloch–gauge hypersphere, unprojected magnetization, and the single-spin ball {#bloch-gauge-bound}

Because $\{\mathsf{L}^a, \mathsf{R}^a\}$ is an orthonormal basis of $\mathfrak{so}(4)$ under $\langle\mathsf{A},\mathsf{B}\rangle = \operatorname{Tr}(\mathsf{A}^T\mathsf{B})$, every real skew vertex $0$-cochain $\mathsf{V}_i \in \mathfrak{so}(4)$ expands uniquely into two real three-vectors: $\mathbf{m}_i$ (local **magnetic** spin polarization on $\mathsf{L}$) and $\mathbf{g}_i$ (local **gauge** residual on $\mathsf{R}$):

$$
\mathsf{V}_i = 4\sum_{a\in\{x,y,z\}}\bigl(m_i^a\,\mathsf{L}^a + g_i^a\,\mathsf{R}^a\bigr),
\quad
m_i^a \equiv \langle\hat{L}_i^a\rangle_\Omega = \frac{1}{4}\langle\mathsf{L}^a, \mathsf{V}_i\rangle,
\quad
g_i^a \equiv \langle\hat{R}_i^a\rangle_\Omega = \frac{1}{4}\langle\mathsf{R}^a, \mathsf{V}_i\rangle.
$$

**Is $\mathbf{m}_i$ truly the physical magnetization?** On any strictly physical state ($D_i = +1$), $\hat{\mathbf{L}}_i = \pi_+(\mathbf{S}_i)$ acts faithfully as $\mathbf{S}_i$, so $\mathbf{m}_i$ is exact local spin polarization (magnetic moment $g_L\mu_B\mathbf{m}_i$). On an *unprojected* Gaussian state, however, site $i$ occupies $D_i = +1$ with probability $p_{+,i} = \langle P_{+,i}\rangle_\Omega = \frac{1}{2}(1 + \operatorname{Pf}(\mathsf{V}_i))$, so $\mathbf{m}_i = p_{+,i}\,\langle\mathbf{S}_i\rangle_{\text{cond on }D_i=+1}$ is strictly the *unprojected mean-field magnetization*—diluted by $p_{+,i}$ whenever site $i$ is entangled with neighbors, while Kitaev's lifted expectation $\langle\hat{\mathbf{L}}_i - \hat{\mathbf{R}}_i\rangle_\Omega = \mathbf{m}_i - \mathbf{g}_i$ coincides with $\mathbf{m}_i$ once $\mathbf{g}_i = \mathbf{0}$ is enforced.

Quantum admissibility ($\mathbf{1}_4 + \mathrm{i}\mathsf{V}_i \succeq 0$) bounds the eigenvalues of $\mathrm{i}\mathsf{V}_i$ inside $[-1, +1]$, yielding $\|\mathsf{V}_i\|_F^2 = 16(\|\mathbf{m}_i\|_2^2 + \|\mathbf{g}_i\|_2^2) \le 4$, and hence the exact **Bloch–gauge hypersphere bound**:

$$
\|2\mathbf{m}_i\|_2^2 + \|2\mathbf{g}_i\|_2^2 \le 1.
$$

On a gauge-neutral site ($\mathbf{g}_i = \mathbf{0}$), this recovers the physical spin-$1/2$ Bloch ball $\|2\mathbf{m}_i\|_2 \le 1$; any unphysical leakage $\mathbf{g}_i \neq \mathbf{0}$ strictly shrinks the admissible spin radius.

For a single isolated spin in a Zeeman field $H = -\mathbf{h}\cdot\mathbf{S}$, Kitaev's lift yields $\widehat{H}_\lambda = -\mathbf{h}\cdot\hat{\mathbf{L}} + (\boldsymbol{\lambda} + \mathbf{h})\cdot\hat{\mathbf{R}}$ with exact levels $E_+ = \pm\frac{1}{2}|\mathbf{h}|$ ($D = +1$) and $E_- = \pm\frac{1}{2}|\boldsymbol{\lambda} + \mathbf{h}|$ ($D = -1$), selecting the unique physical ground state iff $\boldsymbol{\lambda}$ sits inside the open feasibility ball

$$
|\boldsymbol{\lambda} + \mathbf{h}| < |\mathbf{h}|.
$$

Notice that $\boldsymbol{\lambda} = \mathbf{0}$ sits on the degeneracy boundary, whereas $\boldsymbol{\lambda}^* = -\mathbf{h}$ centers the ball and quenches the unphysical splitting. (Replacing $\boldsymbol{\lambda}\cdot\hat{\mathbf{R}}$ by a scalar penalty $+\mu_G\hat{\mathbf{R}}^2 = \frac{3}{8}\mu_G(\mathbf{1} - D)$ works for one spin, but $\hat{\mathbf{R}}_i^2$ is *quartic* in Majoranas and would require Wick decoupling on a lattice.)

## 2. Zero-temperature KKT min–max saddles, kinks, and epistemic boundaries {#kkt-and-beyond}

While an isolated spin has $[\widehat{H}_\lambda, D] = 0$ and therefore a completely flat feasibility plateau across the open ball $|\boldsymbol{\lambda} + \mathbf{h}| < |\mathbf{h}|$, inter-site hopping $\mathbf{A}_{ij}(\mathsf{U}) \neq \mathbf{0}$ breaks $[H_{\mathrm{MF}}, D_i] = 0$ and tilts that plateau into a curved dome whose unique summit solves $\min_{\Omega\in\mathcal{M}_{\mathrm{QF}}} \max_{\boldsymbol{\lambda}\in\mathbb{R}^{3N}} \mathcal{L}(\Omega,\boldsymbol{\lambda})$, where $\mathcal{L}(\Omega,\boldsymbol{\lambda}) = \mathcal{E}(\Omega) + \sum_i \boldsymbol{\lambda}_i\cdot\mathbf{g}_i(\Omega)$. Physically, $\boldsymbol{\lambda}_i$ acts like a chemical potential coupled with a *plus* sign to $\hat{\mathbf{R}}_i$, pushing $g_i^a$ downward as $\lambda_i^a$ increases ($\partial g/\partial\lambda \le 0$). Mathematically, holding $(\mathsf{U},\mathsf{V})$ fixed makes the **fixed-background quadratic dual** $d_{\mathrm{quad}}(\boldsymbol{\lambda}) \equiv \inf_\Omega \omega_\Omega(\widehat{H}_{\mathrm{MF}}(\mathsf{U},\mathsf{V},\boldsymbol{\lambda})) = -\frac{1}{2}\sum_k \varepsilon_k(\boldsymbol{\lambda}) + E_{\mathrm{const}}$ (distinct from the full self-consistent interacting dual $d(\boldsymbol{\lambda})$ of Part 2) the pointwise infimum of affine functions of $\boldsymbol{\lambda}$—hence **globally concave** everywhere:

- **Smooth gapped dome ($\varepsilon_k > 0$):** $d_{\mathrm{quad}}(\boldsymbol{\lambda})$ is smooth with $\partial d_{\mathrm{quad}}/\partial\lambda_i^a = g_i^a(\boldsymbol{\lambda})$ and negative semidefinite curvature $\nabla_{\boldsymbol{\lambda}}^2 d_{\mathrm{quad}} = -\mathbf{H}_{\lambda\lambda} = (\partial\mathbf{g}/\partial\boldsymbol{\lambda})|_{\mathsf{U},\mathsf{V}} \preceq 0$ (the bare fixed-$\mathbf{A}$ static Lehmann susceptibility).
- **Gapless ridges and kinks ($\dim\ker\mathbf{A} = 2m > 0$):** $d_{\mathrm{quad}}(\boldsymbol{\lambda})$ remains concave but can crease into a **non-differentiable kink** governed by Danskin's superdifferential $\partial d_{\mathrm{quad}}(\boldsymbol{\lambda}_0) = \operatorname{conv}\{\mathbf{g}(\Omega) : \Omega \text{ minimizes }\widehat{H}_{\mathrm{MF}}(\boldsymbol{\lambda}_0)\}$. The KKT summit condition becomes $\mathbf{0} \in \partial d_{\mathrm{quad}}(\boldsymbol{\lambda}^*)$, where symmetric $\Omega|_{\ker\mathbf{A}} = \mathbf{0}$ (or infinitesimal $T \to 0^+$ smoothing) rounds the crease and prevents naive Newton steps from chattering across the ridge.

Because $\mathcal{L}$ is concave in $\boldsymbol{\lambda}$, every valid constrained solution sits at a **maximum along the $\mathbf{g} = \mathbf{0}$ ridge**: unconverged iterates off $\mathbf{g} = \mathbf{0}$ can drop artificially *below* the true constrained energy and must never be used to rank competing phases.

Three structural theorems bound what unprojected Gaussian states can claim:

1. **Elitzur's theorem (1975) and Projective Symmetry Groups (Wen 2002):** Local gauge symmetries cannot break spontaneously on $\mathcal{H}_{\mathrm{spin}}$, so bond $1$-cochains $\mathsf{U}_{ij}$ are gauge-fixed saddle coordinates and physical lattice/spin symmetries act projectively—the lattice promotion of the projective tower from [Part 1](./scmft-part1-so4-spin-representations.html).
2. **Gutzwiller projection gap:** Because an unprojected Gaussian state $|\Psi_{\mathrm{G}}\rangle$ leaks into $D_i = -1$ sectors, unprojected $E_{\mathrm{MF}}$ is *not* an automatic variational upper bound on exact $E_0$; only the Gutzwiller-projected energy $E_{\mathrm{MF}}^{\mathrm{proj}} = \langle\Psi_{\mathrm{G}}|P_G H P_G|\Psi_{\mathrm{G}}\rangle / \langle\Psi_{\mathrm{G}}|P_G|\Psi_{\mathrm{G}}\rangle \ge E_0$ is strictly variational. (On an isolated 2-site dimer where all four modes pair across the bond, $D_1 D_2 = +1$ locks site parities to $50\%$ physical weight; on a trivalent Kitaev bond where $\langle D_1 D_2\rangle = 0$, the weight drops to $25\%$.)
3. **2-RDM SDP lower bounds:** Convex two-body reduced-density-matrix relaxations bracket the exact ground energy from below: $E_{\mathrm{SDP}}^{(2)} \le E_0 \le E_{\mathrm{MF}}^{\mathrm{proj}}$.

## 3. Exact Kitaev solvability via pure-Majorana $\mathbb{Z}_2$ pairing and the extended honeycomb magnet {#honeycomb}

Putting the microscopic pure-Kitaev honeycomb Hamiltonian $H$ and its Kitaev lift $\widehat{H}$ side by side displays the exact reordering minus sign:

$$
H = \sum_{\langle ij\rangle_c} K_c\, S_i^c S_j^c \in \mathcal{A}_{\mathrm{spin}},
\qquad
\widehat{H} = \sum_{\langle ij\rangle_c} K_c\,(\hat{L}_i^c - \hat{R}_i^c)(\hat{L}_j^c - \hat{R}_j^c) = -\frac{1}{4}\sum_{\langle ij\rangle_c} K_c\,(\mathrm{i}\gamma_i^c\gamma_j^c)(\mathrm{i}\gamma_i^0\gamma_j^0),
$$

with ferromagnetic coupling corresponding to $K_c < 0$. Why does this quartic model solve itself inside $T = 0$ sc-MFT using purely Majorana and $\mathbb{Z}_2$ gauge operators?

- **Pure-Majorana $\mathbb{Z}_2$ link pairing and row-norm decoupling:** For any pair of distinct Majoranas $(\gamma^p, \gamma^q)$, the Hermitian bilinear $\hat{u}_{pq} \equiv \mathrm{i}\gamma^p\gamma^q$ obeys $\hat{u}_{pq}^2 = \mathbf{1}$ ($\operatorname{spec} = \{+1, -1\}$) with Gaussian expectation $\Omega_{pq} = \langle\hat{u}_{pq}\rangle_\Omega \in [-1, +1]$. On the trivalent honeycomb lattice, each bond Majorana $\gamma_i^c$ appears on *only one* $c$-bond, so every bond operator $\hat{u}_{ij}^c = \mathrm{i}\gamma_i^c\gamma_j^c$ commutes mutually and with $\widehat{H}$, locking into a static conserved $\mathbb{Z}_2$ gauge eigenvalue $u_{ij}^c = \pm 1$. Because every row of an admissible covariance matrix obeys $\sum_r \Omega_{pr}^2 \le 1$, saturating $|\mathsf{U}_{ij}^{cc}| = |\langle\hat{u}_{ij}^c\rangle_\Omega| = 1$ exhausts the entire row-norm budget and forces $\Omega_{pr} = \Omega_{qr} = 0$ for *every other mode $r$*—completely decoupling the frozen $\mathbb{Z}_2$ bond pairs from the itinerant matter modes $\gamma_i^0$!
- **Exact $8\times 8$ Bloch decoupling & Flat-Band Gauge Neutrality:** Plugging $J_{\langle ij\rangle_c}^{ab} = K\delta_{ac}\delta_{bc}$ into the specialized assembly equations of [Part 2](./scmft-part2-hs-and-grassmannian.html) collapses $(\mathbf{A}_{ij})_{00} = -\frac{K}{2}\mathsf{U}_{ij}^{cc}$ and $(\mathbf{A}_{ij})_{cc} = -\frac{K}{2}\mathsf{U}_{ij}^{00}$, with zero on-site sublattice blocks $\mathbf{B}_A = \mathbf{B}_B = \mathbf{0}$. In the Lieb zero-flux ground state ($\mathsf{U}_c^{cc} = +1$), the itinerant $\gamma^0$ matter mode forms Dirac bands $\varepsilon_0(\mathbf{k}) = \pm\frac{|K|}{2}|f(\mathbf{k})|$ with exact Borwein integral $|\bar{u}_0| = \frac{1}{3}W_3(1) \approx 0.5248657$ and six flat gauge bands at $\pm\frac{|K|}{2}|\bar{u}_0|$. Because every frozen bond pair saturates its row norm, $\mathsf{V}_i \equiv \mathbf{0}$, enforcing **Flat-Band Gauge Neutrality** ($\boldsymbol{\lambda}_i^* \equiv \mathbf{0}$) automatically. Combining the band energy ($-\frac{3}{4}|K||\bar{u}_0|$) and Euler counterterm ($+\frac{3}{8}|K||\bar{u}_0|$) gives $E_{\mathrm{MF}}/N = -\frac{|K|}{8}W_3(1) \approx -0.19682465|K|$—matching Kitaev's exact physical energy with **zero Gutzwiller projection gap** because every $\widehat{H}_{\mathbf{d}}$ parity block is an exact spectral twin of $H$.
- **Perturbing away from integrability ($J\text{--}K\text{--}\Gamma\text{--}\Gamma'\text{--}D\text{--}\mathbf{h}$):** Turning on non-Kitaev couplings hybridizes $\gamma^c$ with $\gamma^0$, melting the frozen $\mathbb{Z}_2$ gauge bonds into dynamical visons and opening a finite Gutzwiller gap. In the analytical polarized limit ($\mathsf{U}_{ij} = \mathbf{0}$, summing $\mathbb{J} \equiv \sum_c \mathbf{J}_c$ with eigenvalues $3J+K-\Gamma$ twice and $3J+K+2\Gamma$), stationarity in $\mathbf{g}$ yields $\boldsymbol{\lambda}^* = -\mathbf{h} + \mathbb{J}\mathbf{m} = -\mathbf{h}_{\mathrm{eff}}$, giving two distinct quadratic profiles depending on whether $\boldsymbol{\lambda}^*$ is held fixed or eliminated along $\boldsymbol{\lambda}^*(\mathbf{g}) = -\mathbf{h} + \mathbb{J}(\mathbf{m} - \mathbf{g})$ (matching the longitudinal HS auxiliary-field profile):

$$
f(\mathbf{m}, \mathbf{g}; \boldsymbol{\lambda}^*) = \frac{1}{2}\mathbf{m}^T\mathbb{J}\mathbf{m} - \mathbf{h}^T\mathbf{m} + \frac{1}{2}\mathbf{g}^T\mathbb{J}\mathbf{g},
\qquad
f_{\mathrm{elim}}(\mathbf{m}, \mathbf{g}) = \frac{1}{2}\mathbf{m}^T\mathbb{J}\mathbf{m} - \mathbf{h}^T\mathbf{m} - \frac{1}{2}\mathbf{g}^T\mathbb{J}\mathbf{g}.
$$

Local gauge stability along the eliminated / HS profile $f_{\mathrm{elim}}$ requires **$-\mathbb{J} \succ 0$** (all three eigenvalues of $\mathbb{J}$ negative—strictly stronger than $\det\mathbb{J} < 0$), and whenever $\mathbb{J} \prec 0$, the physical curvature $+\mathbb{J}$ is negative definite so the minimum saturates onto the **Bloch-sphere boundary** $\|\mathbf{m}\|_2 = \frac{1}{2}$ (where $\|2\mathbf{m}\|_2 + \|2\mathbf{g}\|_2 \le 1$ linearly stabilizes $\mathbf{g} = \mathbf{0}$ even in the fixed-$\boldsymbol{\lambda}^*$ primal energy).

## 4. Lift selection: Plücker simple bivectors, Whitney's $K_3$ vs. $K_{1,3}$, and fixing $\eta = -1$ {#lift-selection}

Why did we fix Kitaev's lift $\hat{L}_i^a - \hat{R}_i^a$ instead of keeping a continuous gauge-admixture parameter $\mathsf{L}^a + \eta\mathsf{R}^a$ ($\eta \in \mathbb{R}$) inside the main equations? Four algebraic results close the question:

1. **Constructive reduction to $\eta \in [-1, +1]$:** Imposing local $\mathrm{SO}(3)$ isotropy reduces $C \in \mathbb{R}^{3\times 3}$ in $\mathsf{L}^a + \sum_b C^{ab}\mathsf{R}^b$ to one scalar $\eta$ with singular values $\lambda_\pm = \frac{1}{2}|1 \mp \eta|$ and operator norm $\frac{1}{2}\max(1, |\eta|)$. Choosing $|\eta| > 1$ makes the unphysical $D = -1$ sector exceed the physical spin norm $\frac{1}{2}$, so non-expansiveness restricts physical lifts to **$\eta \in [-1, +1]$**.
2. **General-$M$ Plücker simple-bivector theorem:** A quadratic bilinear $2\hat{\mathcal{O}}(\mathsf{A})$ squares to $+\mathbf{1}$ iff $\mathsf{A}$ is a **rank-$2$ simple bivector** ($\mathsf{A}\wedge\mathsf{A} = 0$, which for $M = 4$ is simply $\operatorname{Pf}(\mathsf{A}) = 0$). Along $\mathsf{L}^a + \eta\mathsf{R}^a$, $\operatorname{Pf} = \frac{1}{4}(1 - \eta^2)$ vanishes uniquely at **$\eta = -1$** (Kitaev) and **$\eta = +1$** ($\mathrm{SO}(3)$ three-Majorana).
3. **Whitney's graph theorem ($K_3$ vs. $K_{1,3}$) and Chapman–Flammia (2020):** Every Pauli-involution Hamiltonian defines an anticommutation *frustration graph* $\mathcal{G}$, solvable by free fermions iff $\mathcal{G}$ is a *line graph* $\mathcal{L}(\mathcal{R})$. Whitney's 1932 theorem states that a connected line graph determines its root graph $\mathcal{R}$ uniquely—with **one single exception in all of graph theory**: the triangle $K_3$ is the line graph of *both* $K_3$ (the 3-Majorana $\mathrm{SO}(3)$ triangle at $\eta = +1$) and the claw $K_{1,3}$ (Kitaev's 4-Majorana star at $\eta = -1$, whose three leaves pair cleanly across trivalent honeycomb bonds!).
4. **Why we fix $\eta = -1$ rather than sweeping $\eta$:** The Kitaev bond Fock superoperator spectral radius scales as $(1 - \eta)^2/4$ (falling from $1$ at $\eta = -1$ to $1/4$ at $\eta = 0$, where an unbiased solver collapses into a $C_3$-broken dimer solid or ferromagnet). Moreover, varying $\eta$ changes $\widehat{H}_\perp \in \mathcal{I}_{\mathrm{unphys}}$ itself, so energies at different $\eta$ values belong to inequivalent extended Hamiltonians. Fixing **$\eta = -1$ globally** anchors the extended phase diagram to the exact zero-gap Kitaev limit inside one consistent variational functional.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization, SO(4) Algebra, and Projective Groups](./scmft-part1-so4-spin-representations.html) · [Part 2: Gaussian Kinematics, Multi-Index Algebra, and 1PI vs. 2PI Structure](./scmft-part2-hs-and-grassmannian.html) · **Part 3 (this post)** · [Part 4: Solvers and Convergence Certificates](./scmft-part4-solvers-and-certificates.html).
