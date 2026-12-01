---
id: "scmft-part1-so4-spin-representations"
title: "Majorana Mean-Field Theory (Part 1): Spin-1/2 Fractionalization and Unified SO(4) Algebra"
subtitle: "From Abrikosov complex spinons and the SU(2) matrix F to the exhaustive M^(eta) classification of Majorana spin representations"
date: "2026-12"
revised_at: "2026-12"
order: 91
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–4)"
prerequisites: "Standard quantum spin-1/2 algebra and canonical fermionic anticommutation relations."
conventions: "conventions-v2.0: spin-1/2 units S_i = sigma_i/2, gamma_i = (c_i, b_i^x, b_i^y, b_i^z)^T, D_i = b_i^x b_i^y b_i^z c_i = +1, universal SO(4) generators (L^alpha, R^alpha)."
external_url: "https://github.com/lufreitas0000/kitaev-mf"
source_links:
  - label: "kitaev-mf repository"
    url: "https://github.com/lufreitas0000/kitaev-mf"
  - label: "ksl-sc-bilayer repository"
    url: "https://github.com/lufreitas0000/ksl-sc-bilayer"
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "parton-theory"
  - "lie-algebra"
  - "quantum-spin-liquids"
keywords:
  - "SO(4) fractionalization"
  - "Abrikosov fermions"
  - "Kitaev representation"
  - "Majorana partons"
  - "Hodge duality"
  - "conventions-v2.0"
figures:
  - src: "../../assets/img/gallery/feed/kitaev-mf-so4-spin-representations.svg"
    alt: "Four-dimensional local Majorana Fock space split into physical spin and unphysical gauge sectors, alongside the isotropic one-parameter family M^(eta) = L + eta R unifying Kitaev, chiral SO(4), and SO(3) representations"
    caption: "Unified SO(4) parton geometry in conventions-v2.0: the local four-state room splits cleanly under Hodge duality into physical spin (D = +1) and gauge (D = -1), while the same (L^alpha, R^alpha) matrices describe spinful electrons without redundancy."
    kind: "labeled-svg"
    max_width: "100%"
summary: "Part 1 of a four-part theoretical review of self-consistent Majorana mean-field theory: how embedding a spin-1/2 in four Majoranas yields the universal so(4) = su(2)_L + su(2)_R algebra, an exhaustive classification of all quadratic Majorana spin representations, and a single symbol bridge across spin models and spin-fermion bilayers."
---

Why do two physicists studying the same spin-$1/2$ Hamiltonian with Majorana mean-field theory sometimes obtain completely different phase diagrams, even though both start from algebraically exact spin representations? The answer begins with a simple geometric picture.

A single spin-$1/2$ lives in a two-dimensional Hilbert space $\mathcal{H}_{\mathrm{phys}} \cong \mathbb{C}^2$ that is too small to factor a spin flip into independent emergent quasiparticles. Introducing four Hermitian Majorana fermions (equivalently, two complex Abrikosov fermions) doubles that room to a four-dimensional local Fock space $\mathcal{F} \cong \mathbb{C}^4 = \mathcal{F}_+ \oplus \mathcal{F}_-$. One half ($\mathcal{F}_+$, parity $D = +1$) is the physical spin-$1/2$ doublet; the other half ($\mathcal{F}_-$, parity $D = -1$) is an unphysical mirror doublet governed by an independent $\mathrm{SU}(2)$ gauge algebra $\mathbf{G}$. Every local Majorana spin representation acts identically inside $\mathcal{F}_+$, differing only by how much of the mirror operator $\mathbf{G}$ it mixes into $\mathcal{F}_-$. Once we restrict many-body states to Gaussian wavefunctions, that mirror admixture ceases to be harmless: it selects which mean-field phases exist and controls gauge leakage.

This four-part series develops the theoretical foundations of self-consistent Majorana mean-field theory (sc-MFT) in the unified `conventions-v2.0` notation shared by [kitaev-mf](https://github.com/lufreitas0000/kitaev-mf) and [ksl-sc-bilayer](https://github.com/lufreitas0000/ksl-sc-bilayer), focusing strictly on exact algebra, variational structure, and algorithmic methodology—without numerical phase diagrams.

## 1. From Abrikosov spinons and the matrix $\mathsf{F}$ to $\mathrm{SU}(2)$ gauge redundancy {#abrikosov}

Omitting site indices while all relations are strictly local, introduce two canonical complex fermions (*Abrikosov spinons*) $f = (f_\uparrow, f_\downarrow)^T$ satisfying $\{f_\sigma, f_{\sigma'}^\dagger\} = \delta_{\sigma\sigma'}\mathbf{1}$ and $\{f_\sigma, f_{\sigma'}\} = 0$. The four-dimensional local Fock space splits by total fermion occupation $n_\uparrow + n_\downarrow$ into the singly occupied physical spin doublet $\mathcal{F}_+ = \mathrm{span}\{f_\uparrow^\dagger|0\rangle, f_\downarrow^\dagger|0\rangle\}$ and the unphysical even-occupation doublet $\mathcal{F}_- = \mathrm{span}\{|0\rangle, f_\uparrow^\dagger f_\downarrow^\dagger|0\rangle\}$.

Collecting particles and holes into the $2\times 2$ matrix operator (Affleck–Zou–Hsu–Anderson 1988; Hermele 2007; You–Kimchi–Vishwanath 2012)

$$
\mathsf{F} \equiv \begin{pmatrix} f_\uparrow & -f_\downarrow^\dagger \\ f_\downarrow & f_\uparrow^\dagger \end{pmatrix},
$$

makes the two independent $\mathrm{SU}(2)$ actions manifest: left multiplication $\mathsf{F} \mapsto u^\dagger \mathsf{F}$ rotates physical spin, while right multiplication $\mathsf{F} \mapsto \mathsf{F} g$ performs local $\mathrm{SU}(2)$ particle–hole gauge rotations leaving every physical spin operator invariant. Taking traces against Pauli matrices $\sigma^\alpha$ ($\alpha \in \{x,y,z\}$) defines the physical spin $\mathbf{S}$ and the commuting gauge generator $\mathbf{G}$:

$$
S^\alpha \equiv \frac{1}{4}\operatorname{tr}\bigl(\mathsf{F}^\dagger \sigma^\alpha \mathsf{F}\bigr) = \frac{1}{2}f^\dagger \sigma^\alpha f,
\qquad
G^\alpha \equiv \frac{1}{4}\operatorname{tr}\bigl(\mathsf{F} \sigma^\alpha \mathsf{F}^\dagger\bigr).
$$

Explicitly, $G^x + \mathrm{i} G^y = f_\downarrow f_\uparrow$, $G^x - \mathrm{i} G^y = f_\uparrow^\dagger f_\downarrow^\dagger$, and $G^z = \frac{1}{2}(\mathbf{1} - n_\uparrow - n_\downarrow)$. They obey two mutually commuting $\mathfrak{su}(2)$ algebras, $[S^\alpha, S^\beta] = \mathrm{i}\epsilon_{\alpha\beta\gamma}S^\gamma$, $[G^\alpha, G^\beta] = \mathrm{i}\epsilon_{\alpha\beta\gamma}G^\gamma$, and $[S^\alpha, G^\beta] = 0$. Physical states are selected equivalently by single occupancy, vanishing gauge generators, or the spin-$1/2$ Casimir:

$$
|\Psi\rangle \in \mathcal{F}_+
\iff (n_\uparrow + n_\downarrow)|\Psi\rangle = |\Psi\rangle
\iff G^\alpha|\Psi\rangle = 0\;(\forall\alpha)
\iff \mathbf{G}^2|\Psi\rangle = 0
\iff \mathbf{S}^2|\Psi\rangle = \frac{3}{4}|\Psi\rangle.
$$

## 2. Four real Majoranas and the universal $(\mathsf{L}^\alpha, \mathsf{R}^\alpha)$ basis {#universal-lr}

To work in strictly real algebra, decompose $(f_\uparrow, f_\downarrow)$ into four Hermitian Majorana operators $\gamma = (c, b^x, b^y, b^z)^T \equiv (\gamma_0, \gamma_x, \gamma_y, \gamma_z)^T$ via the Coleman–Miranda–Tsvelik bijection locked in `conventions-v2.0`:

$$
\begin{aligned}
c &= -(f_\uparrow + f_\uparrow^\dagger), & b^z &= -\mathrm{i}(f_\uparrow - f_\uparrow^\dagger), \\
b^y &= -(f_\downarrow + f_\downarrow^\dagger), & b^x &= -\mathrm{i}(f_\downarrow - f_\downarrow^\dagger),
\end{aligned}
\qquad
\{\gamma_\mu, \gamma_\nu\} = 2\delta_{\mu\nu}\mathbf{1}.
$$

In these variables, $\mathsf{F} = -\frac{1}{2}\bigl(c\,\mathbf{1}_2 - \mathrm{i}\sum_\alpha b^\alpha \sigma^\alpha\bigr)$ is literally a quaternion, and Kitaev's local parity operator matches minus the fermion parity identically:

$$
D \equiv b^x b^y b^z c = -(-1)^{n_\uparrow + n_\downarrow},
\qquad
D^2 = \mathbf{1},
\qquad
P_\pm \equiv \frac{\mathbf{1} \pm D}{2}.
$$

Every real skew-symmetric $4\times 4$ matrix $\mathsf{X} \in \mathfrak{so}(4)$ ($\mathsf{X}^T = -\mathsf{X}$) quantizes to a parity-even Hermitian bilinear $\hat{\mathcal{O}}_{\mathsf{X}}(\gamma) \equiv \frac{\mathrm{i}}{4}\gamma^T\mathsf{X}\gamma$, preserving Lie brackets ($[\hat{\mathcal{O}}_{\mathsf{X}}, \hat{\mathcal{O}}_{\mathsf{Y}}] = \mathrm{i}\hat{\mathcal{O}}_{[\mathsf{X},\mathsf{Y}]}$) and obeying an exact **Hodge–parity duality** under $(\star\mathsf{X})_{\mu\nu} \equiv \frac{1}{2}\epsilon_{\mu\nu\rho\sigma}\mathsf{X}_{\rho\sigma}$ ($\epsilon_{0xyz}=+1$):

$$
D\,\hat{\mathcal{O}}_{\mathsf{X}}(\gamma) = +\hat{\mathcal{O}}_{\star\mathsf{X}}(\gamma).
$$

Because $\star^2 = +\mathrm{id}$, $\mathfrak{so}(4)$ splits orthogonally under the Frobenius inner product $\langle\mathsf{X},\mathsf{Y}\rangle_F \equiv \operatorname{Tr}(\mathsf{X}^T\mathsf{Y})$ into self-dual ($\star\mathsf{L}^\alpha = +\mathsf{L}^\alpha$) and anti-self-dual ($\star\mathsf{R}^\alpha = -\mathsf{R}^\alpha$) generators:

$$
\begin{aligned}
(\mathsf{L}^\alpha)_{0,\alpha} &= -\frac{1}{2}, & (\mathsf{L}^\alpha)_{\alpha,0} &= +\frac{1}{2}, & (\mathsf{L}^\alpha)_{\beta,\gamma} &= -\frac{1}{2}\epsilon_{\alpha\beta\gamma}, \\
(\mathsf{R}^\alpha)_{0,\alpha} &= +\frac{1}{2}, & (\mathsf{R}^\alpha)_{\alpha,0} &= -\frac{1}{2}, & (\mathsf{R}^\alpha)_{\beta,\gamma} &= -\frac{1}{2}\epsilon_{\alpha\beta\gamma}.
\end{aligned}
$$

These six matrices form an orthonormal basis of $\mathfrak{so}(4)$ satisfying $[\mathsf{L}^\alpha,\mathsf{L}^\beta] = \epsilon_{\alpha\beta\gamma}\mathsf{L}^\gamma$, $[\mathsf{R}^\alpha,\mathsf{R}^\beta] = \epsilon_{\alpha\beta\gamma}\mathsf{R}^\gamma$, $[\mathsf{L}^\alpha,\mathsf{R}^\beta] = 0$, and $(2\mathsf{L}^\alpha)^2 = (2\mathsf{R}^\alpha)^2 = -\mathbf{1}_4$. Quantizing them yields directly

$$
S^\alpha = \frac{\mathrm{i}}{4}\gamma^T \mathsf{L}^\alpha \gamma = P_+\frac{\mathrm{i} b^\alpha c}{2}P_+,
\qquad
G^\alpha = \frac{\mathrm{i}}{4}\gamma^T \mathsf{R}^\alpha \gamma = -P_-\frac{\mathrm{i} b^\alpha c}{2}P_-,
$$

with exact single-generator and Casimir identities $(S^\alpha)^2 = \frac{1}{4}P_+$, $(G^\alpha)^2 = \frac{1}{4}P_-$, $\mathbf{S}^2 = \frac{3}{4}P_+$, and $\mathbf{G}^2 = \frac{3}{4}P_-$.

## 3. Exhaustive classification of quadratic Majorana spin-1/2 representations {#classification}

Because $\{\mathsf{L}^\alpha, \mathsf{R}^\beta\}$ spans all of $\mathfrak{so}(4)$ and $P_+ G^\beta P_+ = 0$, **every** quadratic Majorana operator $\hat{S}^\alpha = \frac{\mathrm{i}}{4}\gamma^T \mathsf{M}^\alpha \gamma$ that restricts to the physical spin-$1/2$ operator on $D = +1$ ($P_+ \hat{S}^\alpha P_+ = S^\alpha$) is uniquely classified by a real $3\times 3$ gauge-admixture tensor $C^{\alpha\beta}$:

$$
\mathsf{M}^\alpha = \mathsf{L}^\alpha + \sum_{\beta\in\{x,y,z\}} C^{\alpha\beta}\,\mathsf{R}^\beta
\qquad\Longleftrightarrow\qquad
\hat{S}^\alpha = S^\alpha + \sum_{\beta\in\{x,y,z\}} C^{\alpha\beta}\,G^\beta.
$$

Restricting to the isotropic one-parameter family $C^{\alpha\beta} = \eta\,\delta_{\alpha\beta}$ ($\mathsf{M}^{(\eta)\alpha} = \mathsf{L}^\alpha + \eta\,\mathsf{R}^\alpha$, $\hat{\mathbf{S}}^{(\eta)} = \mathbf{S} + \eta\,\mathbf{G}$) yields the exact unprojected commutator and Casimir laws:

$$
\bigl[\hat{S}^{(\eta)\alpha}, \hat{S}^{(\eta)\beta}\bigr] = \mathrm{i}\epsilon_{\alpha\beta\gamma}\Bigl(\hat{S}^{(\eta)\gamma} + \eta(\eta - 1)G^\gamma\Bigr),
\qquad
\bigl(\hat{\mathbf{S}}^{(\eta)}\bigr)^2 = \frac{3}{8}(1+\eta^2)\mathbf{1} + \frac{3}{8}(1-\eta^2)D.
$$

Notice the factor $\eta(\eta-1)$! Across the entire real line, **only two values** ($\eta = 0$ and $\eta = +1$) close the exact $\mathfrak{su}(2)$ spin algebra on all four states of $\mathcal{F}$ without invoking the constraint $G^\gamma = 0$:

1. **Chiral $\mathrm{SO}(4)$ / projected spin ($\eta = 0$, $\mathsf{M}^{(0)\alpha} = \mathsf{L}^\alpha$):** $\hat{S}^{(0)\alpha} = S^\alpha$. Strictly zero coupling to the unphysical $D = -1$ mirror sector. Ideal for spin–electron Kondo vertices where unprojected mirror interactions would trigger spurious condensation (Part 3).
2. **Kitaev single-pair representation ($\eta = -1$, $\mathsf{N}^\alpha \equiv \mathsf{L}^\alpha - \mathsf{R}^\alpha$):** $\hat{S}^{(-1)\alpha} = \frac{\mathrm{i}}{2} b^\alpha c$. Closes $\mathfrak{su}(2)$ only modulo $+2\mathbf{G}$, yet collapses a Kitaev bond $-K\sigma_i^\alpha\sigma_j^\alpha$ to a single quartic product $+K(\mathrm{i} b_i^\alpha b_j^\alpha)(\mathrm{i} c_i c_j)$, making the pure Kitaev spin liquid an exact Gaussian saddle point.
3. **$\mathrm{SO}(3)$ three-Majorana representation ($\eta = +1$, $\mathsf{L}^\alpha + \mathsf{R}^\alpha$):** $\hat{S}^{(+1)\alpha} = -\frac{\mathrm{i}}{4}\epsilon_{\alpha\beta\gamma}b^\beta b^\gamma$ (Fu–Knolle–Perkins 2018). Closes $\mathfrak{su}(2)$ globally on $\mathcal{F}$ while decoupling the fourth Majorana $c$ completely as a local constant of motion.

## 4. Many-site locality and cross-repository symbol bridge {#bridge}

On an $N$-site lattice $\Lambda$, every spin operator $\hat{S}_i^\alpha$ is parity-even (quadratic in local Majoranas), so $[\hat{S}_i^\alpha, \hat{S}_j^\beta] = 0$ holds automatically for all $i \neq j$ without Jordan–Wigner string operators. On the global physical subspace selected by the Gutzwiller projector $P_G = \prod_i \frac{\mathbf{1} + D_i}{2}$, every representation $\mathsf{M}_i^\alpha$ is algebraically exact.

Because our research repositories share both pure spin models and Kitaev–superconductor bilayers, the table below records the exact operator bridge between `conventions-v2.0`, legacy Phase-1 `kitaev-mf` (which orders $c_i^{\mathrm{leg}} = P_0 \gamma_i = (-c_i, b_i^x, b_i^y, b_i^z)^T$ with $P_0 = \operatorname{diag}(-1,1,1,1)$ and uses Pauli spins $\boldsymbol{\sigma}_i = 2\mathbf{S}_i$), and `ksl-sc-bilayer`:

| Quantity | `conventions-v2.0` (this series) | Legacy `kitaev-mf` / `ksl-sc-bilayer` |
| --- | --- | --- |
| Spin quartet & parity | $\gamma_i = (c_i, b_i^x, b_i^y, b_i^z)^T$, $D_i = b_i^x b_i^y b_i^z c_i$ | Legacy: $c_i^{\mathrm{leg}} = P_0\gamma_i$, $\mathcal{D}_i = +c_i^0 c_i^1 c_i^2 c_i^3 \equiv D_i$ |
| $\mathfrak{so}(4)$ generators | $\mathsf{L}^\alpha$ (self-dual), $\mathsf{R}^\alpha$ (anti-self-dual) | $P_0^T M_{\mathrm{leg}}^\alpha P_0 = +2\mathsf{L}^\alpha$, $P_0^T G_{\mathrm{leg}}^\alpha P_0 = -2\mathsf{R}^\alpha$, $P_0^T N_{\mathrm{leg}}^\alpha P_0 = \mathsf{L}^\alpha - \mathsf{R}^\alpha$ |
| Gauge generator | $G_i^\alpha = \frac{\mathrm{i}}{4}\gamma_i^T\mathsf{R}^\alpha\gamma_i$ | Legacy: $\tau_i^\alpha = -2 G_i^\alpha$ |
| Covariance blocks | $\Omega_{ab} = \mathrm{i}\langle\gamma_a\gamma_b - \delta_{ab}\mathbf{1}\rangle$; $\mathsf{V}_i = \Omega_{ii}$, $\mathsf{U}_{ij} = \Omega_{ij}$ | Legacy: $V_i^{\mathrm{leg}} = P_0\mathsf{V}_i P_0$, $U_{ij}^{\mathrm{leg}} = P_0\mathsf{U}_{ij} P_0$ |
| Coupling normalization | Spin-$1/2$: $\mathbf{J}_{ij}, \mathbf{h}_i$ | Pauli ($\boldsymbol{\sigma}_i = 2\mathbf{S}_i$): $\mathbf{J}_{ij} = 4\mathbf{J}_{ij}^{\mathrm{Pauli}}$, $\mathbf{h}_i = 2\mathbf{h}_i^{\mathrm{Pauli}}$ |
| Electron quartet (`ksl-sc`) | $d_j = (d_j^0, d_j^x, d_j^y, d_j^z)^T$ (zero redundancy) | Same $(\mathsf{L}^\alpha, \mathsf{R}^\alpha)$ yield electron spin $\mathbf{s}_j$ and Anderson isospin $\mathbf{I}_j$ |

---

**Series navigation:** **Part 1 (this post)** · [Part 2: Hubbard–Stratonovich vs. the Variational Grassmannian](./scmft-part2-hs-and-grassmannian.html) · [Part 3: Local Gauge Constraints, KKT Geometry, and Analytical Models](./scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers and Convergence Certificates](./scmft-part4-solvers-and-certificates.html).
