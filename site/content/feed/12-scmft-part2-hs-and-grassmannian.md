---
id: "scmft-part2-hs-and-grassmannian"
title: "Majorana Mean-Field Theory (Part 2): Hubbard–Stratonovich Decoupling and the Variational Grassmannian"
subtitle: "Why Wick factorization is a state property rather than an operator identity, and how functional integrals meet constrained Hartree–Fock–Bogoliubov geometry"
date: "2026-12"
revised_at: "2026-12"
order: 92
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–4)"
prerequisites: "Part 1: Spin-1/2 fractionalization and the universal SO(4) Majorana generators (L^alpha, R^alpha)."
conventions: "conventions-v2.0: spin-1/2 units, global real skew covariance Omega_{ab} = i<gamma_a gamma_b - delta_{ab} 1>, site blocks V_i = Omega_{ii}, directed bond blocks U_{ij} = Omega_{ij}."
external_url: "https://github.com/lufreitas0000/kitaev-mf"
source_links:
  - label: "kitaev-mf repository"
    url: "https://github.com/lufreitas0000/kitaev-mf"
  - label: "ksl-sc-bilayer repository"
    url: "https://github.com/lufreitas0000/ksl-sc-bilayer"
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "hubbard-stratonovich"
  - "grassmannian"
  - "variational-methods"
keywords:
  - "Hubbard-Stratonovich transformation"
  - "quasi-free states"
  - "real orthogonal Grassmannian"
  - "Bogoliubov-Feynman inequality"
  - "Wick theorem"
  - "double-counting subtraction"
figures:
  - src: "../../assets/img/gallery/feed/kitaev-mf-hs-grassmannian-duality.svg"
    alt: "Non-convex Gaussian manifold inside convex state space bracketed by the 2-RDM SDP relaxation, paired with the exact equivalence diagram between Grassmann Hubbard-Stratonovich saddles and Bogoliubov-Feynman HFB stationarity"
    caption: "Geometric and path-integral duality of Majorana sc-MFT: static Hubbard–Stratonovich saddles coincide term-by-term with tangent-plane Euler–Lagrange stationarity on the real orthogonal Grassmannian Gr(2N, 4N)."
    kind: "labeled-svg"
    max_width: "100%"
summary: "Part 2 of a four-part theoretical review of Majorana sc-MFT: starting from an exact two-spin singlet counterexample proving Wick decoupling is never an operator identity, we derive self-consistent mean-field theory independently via Grassmann Hubbard–Stratonovich path integrals and Grassmannian variational geometry, obtaining closed-form matrix assembly equations for arbitrary spin-1/2 exchange J_{ij} and representation M_i^alpha."
---

Mean-field decoupling is often introduced with the shorthand $ABCD \approx \langle AB\rangle CD + AB\langle CD\rangle - \dots$, as though a quartic operator could be approximated directly by a quadratic operator. That shorthand obscures both the physics and the mathematics. An exact two-spin counterexample reveals what is actually happening:

Take two spin-$1/2$ moments in the exact physical ($D_1 = D_2 = +1$) spin singlet $|\Psi_{\mathrm{singlet}}\rangle = \frac{1}{\sqrt{2}}(|\!\uparrow\downarrow\rangle - |\!\downarrow\uparrow\rangle)$. Any inter-site Majorana bilinear $\gamma_{1,\mu}\gamma_{2,\nu}$ anticommutes with $D_1$ and $D_2$, flipping $(+1,+1) \to (-1,-1)$ and therefore having zero expectation value; on-site bilinears decompose into $\mathbf{S}_i$ (zero by singlet invariance) and $\mathbf{G}_i$ (zero on $D_i = +1$). Thus **every single two-point Majorana covariance vanishes identically**, $\Omega_{ab} \equiv 0$, so Gaussian Wick factorization predicts $\langle\sigma_1^z\sigma_2^z\rangle_{\mathrm{Wick}} = 0$ whereas the exact singlet has $\langle\sigma_1^z\sigma_2^z\rangle = -1$ (fourth cumulant $\kappa_4 = -1$).

Wick's theorem is **never an identity on operators**; it is the defining property of *quasi-free (Gaussian) states*. Self-consistent mean-field theory (sc-MFT) admits two completely equivalent derivations—one from functional integrals, one from operator geometry—that meet at the exact same matrix equations.

## 1. General spin-1/2 lattice Hamiltonian {#general-hamiltonian}

On any finite graph $\Lambda = (\mathcal{V}, \mathcal{E})$ with $N$ sites, consider a completely general two-body plus Zeeman spin-$1/2$ Hamiltonian (with $J_{ii}^{\alpha\beta} = 0$ and transposition symmetry $\mathbf{J}_{ji} = \mathbf{J}_{ij}^T$, accommodating Heisenberg, Kitaev, $\Gamma, \Gamma'$, and antisymmetric Dzyaloshinskii–Moriya couplings):

$$
H = \frac{1}{2}\sum_{i,j\in\mathcal{V}}\sum_{\alpha,\beta} J_{ij}^{\alpha\beta}\,S_i^\alpha S_j^\beta - \sum_{i\in\mathcal{V}}\sum_\alpha h_i^\alpha S_i^\alpha \quad (+ H_3).
$$

Inserting any local Majorana spin representation $\hat{S}_i^\alpha = \frac{\mathrm{i}}{4}\gamma_i^T \mathsf{M}_i^\alpha \gamma_i$ with $\mathsf{M}_i^\alpha = \mathsf{L}^\alpha + \sum_\beta C_i^{\alpha\beta}\mathsf{R}^\beta$ from [Part 1](./scmft-part1-so4-spin-representations.html) and adding site-resolved gauge Lagrange multipliers $\boldsymbol{\lambda}_i \in \mathbb{R}^3$ gives the quartic extended Hamiltonian

$$
H_\lambda = -\frac{1}{32}\sum_{i,j,\alpha,\beta} J_{ij}^{\alpha\beta}(\gamma_i^T\mathsf{M}_i^\alpha\gamma_i)(\gamma_j^T\mathsf{M}_j^\beta\gamma_j) - \frac{\mathrm{i}}{4}\sum_{i,\alpha} h_i^\alpha \gamma_i^T\mathsf{M}_i^\alpha\gamma_i + \frac{\mathrm{i}}{4}\sum_{i,\alpha}\lambda_i^\alpha \gamma_i^T\mathsf{R}^\alpha\gamma_i.
$$

## 2. Derivation I: Exact Grassmann Hubbard–Stratonovich path integral {#hs-derivation}

Promote the $4N$ Hermitian Majoranas to antiperiodic Grassmann fields $\gamma_a(\tau)$ in the imaginary-time action $S[\gamma, \boldsymbol{\lambda}] = \int_0^\beta \mathrm{d}\tau\,[\frac{1}{4}\gamma^T\partial_\tau\gamma + H_\lambda(\gamma,\boldsymbol{\lambda})]$ (where the prefactor $\frac{1}{4}$ matches $\{\gamma_a,\gamma_b\} = 2\delta_{ab}\mathbf{1}$).

Any quartic product of commuting Hermitian Majorana bilinears $g\,\hat{X}\hat{Y}$ decouples **with zero approximation** at every time slice $\Delta\tau$ via a conjugate pair of auxiliary Hubbard–Stratonovich (HS) fields $(x(\tau), y(\tau))$ integrated along a convergent mixed contour ($x+y \in \mathbb{R}$, $x-y \in \mathrm{i}\mathbb{R}$ for $g > 0$):

$$
\exp\bigl(-\Delta\tau\,g\,X Y\bigr) = \mathcal{N}\iint \mathrm{d}x\,\mathrm{d}y\,\exp\Bigl(-\Delta\tau\,g\bigl[y X + x Y - x y\bigr]\Bigr).
$$

Completing the square $(x - X)(y - Y) = xy - yX - xY + XY$ verifies exactness immediately, while simultaneously explaining why the classical counterterm $-gxy$ must be present. For cubic three-bilinear terms such as the chiral Haldane three-spin interaction $\kappa\hat{X}\hat{Y}\hat{Z}$, introducing auxiliary fields $(x,y,z)$ enforced by multipliers $(\mu_x,\mu_y,\mu_z)$ gives the stationary saddle $\kappa(yz\hat{X} + xz\hat{Y} + xy\hat{Z} - 2xyz)$, where $(1+1+1-2)=+1$ prevents triple-counting.

Decoupling all active on-site (Hartree, $\mathsf{V}_i$) and inter-site (Fock, $\mathsf{U}_{ij}$) channels symmetrically avoids arbitrary Fierz-weighting ambiguity and renders the Grassmann action purely quadratic, $S_{\mathrm{HS}} = \int_0^\beta\mathrm{d}\tau\,[\frac{1}{4}\gamma^T(\partial_\tau + \mathrm{i}\mathbf{A}(\Phi,\boldsymbol{\lambda}))\gamma + E_{\mathrm{const}}(\Phi)]$. Integrating out the Grassmann fields produces an exact effective Pfaffian action,

$$
S_{\mathrm{eff}}[\Phi,\boldsymbol{\lambda}] = -\ln\operatorname{Pf}\bigl[\partial_\tau + \mathrm{i}\mathbf{A}(\Phi,\boldsymbol{\lambda})\bigr] + \int_0^\beta \mathrm{d}\tau\,E_{\mathrm{const}}(\Phi).
$$

Mean-field theory is the **static ($\tau$-independent) stationary-phase saddle** $\delta S_{\mathrm{eff}}/\delta\Phi = 0$, $\delta S_{\mathrm{eff}}/\delta\boldsymbol{\lambda} = 0$. Letting $\pm\varepsilon_k$ ($\varepsilon_k \ge 0$) be the eigenvalues of $\mathrm{i}\mathbf{A}$, Matsubara summation yields

$$
F_{\mathrm{MF}}(\Phi,\boldsymbol{\lambda}) = -\frac{1}{\beta}\sum_{k=1}^{2N}\ln\!\left[2\cosh\!\left(\frac{\beta\varepsilon_k}{2}\right)\right] + E_{\mathrm{const}}(\Phi),
\qquad
\Omega_T = \mathrm{i}\tanh\!\left(\frac{\beta}{2}\mathrm{i}\mathbf{A}\right),
$$

with zero-temperature limit $\Omega_0 = \mathrm{i}\operatorname{sgn}(\mathrm{i}\mathbf{A}) = -\mathbf{A}|\mathbf{A}|^{-1}$.

## 3. Derivation II: Quasi-free states and the real orthogonal Grassmannian {#grassmannian}

Working directly in the operator algebra $\mathcal{A}_{\mathrm{CAR}}(\mathbb{R}^{4N})$ (Araki 1970; Bach–Lieb–Solovej 1994), a **quasi-free (Gaussian) state** $\omega$ is determined completely by its real skew-symmetric covariance matrix $\Omega_{ab} \equiv \mathrm{i}\,\omega(\gamma_a\gamma_b - \delta_{ab}\mathbf{1}) \in \mathfrak{so}(4N)$ via the Pfaffian Wick law

$$
\omega(\gamma_{a_1}\cdots\gamma_{a_{2k}}) = (-\mathrm{i})^k \operatorname{Pf}\bigl[\Omega_{a_p a_q}\bigr]_{1\le p,q\le 2k}.
$$

In particular, for Kitaev's local parity $D_i = b_i^x b_i^y b_i^z c_i = -\gamma_{i,0}\gamma_{i,1}\gamma_{i,2}\gamma_{i,3}$, one immediately obtains $\omega_\Omega(D_i) = +\operatorname{Pf}(\mathsf{V}_i)$. Positivity $\omega(O^\dagger O) \ge 0$ holds if and only if $\mathbf{1} + \mathrm{i}\Omega \succeq 0 \iff \|\Omega\|_2 \le 1$; pure Gaussian states saturate $\Omega^2 = -\mathbf{1}$ and form the compact homogeneous space known as the **real orthogonal Grassmannian**,

$$
\mathrm{Gr}(2N, 4N) \cong \frac{\mathrm{O}(4N)}{\mathrm{U}(2N)},
\qquad
T_\Omega\mathrm{Gr}(2N, 4N) = \bigl\{X \in \mathfrak{so}(4N) : X\Omega + \Omega X = 0\bigr\},
$$

split into two topological components by the global fermion parity $\operatorname{Pf}(\Omega) = \pm 1$. Although the admissible covariance ball $\|\Omega\|_2 \le 1$ is convex, the manifold of Gaussian density matrices $\mathcal{M}_{\mathrm{QF}}$ is **non-convex** because the Pfaffian is nonlinear in $\Omega$.

Restricting the Bogoliubov–Feynman free energy $F_{\mathrm{var}}(\Omega,\boldsymbol{\lambda}) = \mathcal{E}_\lambda(\Omega) - T S[\rho_\Omega]$ to $\mathcal{M}_{\mathrm{QF}}$ defines the single-particle matrix $\mathbf{A}(\Omega,\boldsymbol{\lambda})$ as the skew functional gradient $\delta\mathcal{E}_\lambda = -\frac{1}{4}\operatorname{Tr}(\mathbf{A}\,\delta\Omega)$. Because the interaction energy $E_{\mathrm{int}}(\Omega)$ is homogeneous of degree $2$ in $\Omega$, Euler's homogeneous function theorem proves immediately that $\omega_\Omega(\frac{\mathrm{i}}{4}\gamma^T\mathbf{A}\gamma) = E_{\mathrm{quad}} + 2E_{\mathrm{int}}$, so subtracting $E_{\mathrm{const}} = -E_{\mathrm{int}}(\Omega)$ restores exact energy and makes $H_{\mathrm{MF}}[\Omega,\boldsymbol{\lambda}]$ the **affine tangent plane** to $\mathcal{E}_\lambda$ on $\mathrm{Gr}(2N, 4N)$. Stationarity along tangent curves $\Omega(t) = \mathrm{e}^{tX}\Omega\mathrm{e}^{-tX}$ forces

$$
\bigl[\mathbf{A}(\Omega,\boldsymbol{\lambda}),\, \Omega\bigr] = 0,
\qquad
\Omega = \mathrm{i}\tanh\!\left(\frac{\beta}{2}\mathrm{i}\mathbf{A}(\Omega,\boldsymbol{\lambda})\right)
\;\xrightarrow{T\to 0}\;
\mathrm{i}\operatorname{sgn}\bigl(\mathrm{i}\mathbf{A}(\Omega,\boldsymbol{\lambda})\bigr),
$$

matching the static Grassmann Hubbard–Stratonovich saddle equations term-by-term.

## 4. Closed-form matrix assembly for arbitrary $\mathbf{J}_{ij}$ and $\mathsf{M}_i^\alpha$ {#assembly}

Partitioning $\Omega$ into $4\times 4$ on-site blocks $\mathsf{V}_i = \Omega_{ii} \in \mathfrak{so}(4)$ and directed bond blocks $\mathsf{U}_{ij} = \Omega_{ij} \in \mathbb{R}^{4\times 4}$ ($\mathsf{U}_{ji} = -\mathsf{U}_{ij}^T$), evaluating Eq. $H_\lambda$ via the Pfaffian Wick law yields the exact mean-field Hamiltonian $H_{\mathrm{MF}} = \frac{\mathrm{i}}{4}\sum_{i,j}\gamma_i^T\mathbf{A}_{ij}\gamma_j + \frac{\mathrm{i}}{4}\sum_i \gamma_i^T\mathbf{B}_i\gamma_i + E_{\mathrm{const}}$ with

$$
\begin{aligned}
\mathbf{A}_{ij}[\mathsf{U}_{ij}] &= +\frac{1}{2}\sum_{\alpha,\beta} J_{ij}^{\alpha\beta}\,\mathsf{M}_i^\alpha\,\mathsf{U}_{ij}\,\mathsf{M}_j^\beta, \\
\mathbf{B}_i[\mathsf{V},\boldsymbol{\lambda}] &= \frac{1}{4}\sum_{j,\alpha,\beta} J_{ij}^{\alpha\beta}\langle\mathsf{M}_j^\beta, \mathsf{V}_j\rangle_F\,\mathsf{M}_i^\alpha - \sum_\alpha h_i^\alpha\,\mathsf{M}_i^\alpha + \sum_\alpha \lambda_i^\alpha\,\mathsf{R}^\alpha, \\
E_{\mathrm{const}}(\mathsf{U},\mathsf{V}) &= -\frac{1}{2}\sum_{i,j,\alpha,\beta} J_{ij}^{\alpha\beta}\!\left[\frac{1}{16}\langle\mathsf{M}_i^\alpha,\mathsf{V}_i\rangle_F\langle\mathsf{M}_j^\beta,\mathsf{V}_j\rangle_F + \frac{1}{8}\operatorname{Tr}\bigl(\mathsf{U}_{ij}^T\mathsf{M}_i^\alpha\mathsf{U}_{ij}\mathsf{M}_j^\beta\bigr)\right].
\end{aligned}
$$

Along the isotropic representation family $\mathsf{M}^\alpha = \mathsf{L}^\alpha + \eta\,\mathsf{R}^\alpha$, defining the local Weiss field $h_{\mathrm{eff},i}^\alpha \equiv h_i^\alpha - \sum_{j,\beta} J_{ij}^{\alpha\beta}\langle\hat{S}_j^{(\eta)\beta}\rangle$ separates the on-site matrix cleanly into physical-spin and gauge components:

$$
\mathbf{B}_i = -\sum_\alpha h_{\mathrm{eff},i}^\alpha\,\mathsf{L}^\alpha + \sum_\alpha \bigl(\lambda_i^\alpha - \eta\,h_{\mathrm{eff},i}^\alpha\bigr)\mathsf{R}^\alpha.
$$

Whenever $\eta \neq 0$, the Weiss field leaks directly into the unphysical $D_i = -1$ sector unless balanced by $\lambda_i^\alpha \approx \eta h_{\mathrm{eff},i}^\alpha$—a structural insight we unpack next in Part 3.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization and SO(4) Algebra](./scmft-part1-so4-spin-representations.html) · **Part 2 (this post)** · [Part 3: Local Gauge Constraints, KKT Geometry, and Analytical Models](./scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers and Convergence Certificates](./scmft-part4-solvers-and-certificates.html).
