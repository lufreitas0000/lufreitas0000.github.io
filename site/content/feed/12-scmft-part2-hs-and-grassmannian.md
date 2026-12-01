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
prerequisites: "Part 1: Spin-1/2 fractionalization and the universal SO(4) Majorana generators (L^a, R^a)."
conventions: "Spin-1/2 units; global real skew covariance Omega_{pq} = i<gamma^p gamma^q - delta_{pq} 1> with upward Majorana indices; site blocks V_i = Omega_{ii} and directed bond blocks U_{ij} = Omega_{ij}."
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
  - src: "../../assets/img/gallery/feed/scmft-hs-grassmannian-duality.svg"
    alt: "Non-convex Gaussian manifold inside convex state space bracketed by the 2-RDM SDP relaxation, paired with the exact equivalence diagram between Grassmann Hubbard-Stratonovich saddles and Bogoliubov-Feynman HFB stationarity"
    caption: "Geometric and path-integral duality of Majorana sc-MFT: static Hubbard–Stratonovich saddles coincide term-by-term with tangent-plane Euler–Lagrange stationarity on the real orthogonal Grassmannian Gr(2N, 4N)."
    kind: "labeled-svg"
    max_width: "100%"
summary: "Part 2 of a self-contained four-part theoretical review of Majorana sc-MFT: starting from an exact two-spin singlet counterexample proving Wick decoupling is never an operator identity, we derive self-consistent mean-field theory independently via Grassmann Hubbard–Stratonovich path integrals and Grassmannian variational geometry, obtaining closed-form matrix assembly equations for arbitrary spin-1/2 exchange J_{ij} and representation M_i^a."
---

Mean-field decoupling is often introduced with the shorthand $O_1 O_2 \approx \langle O_1\rangle O_2 + O_1\langle O_2\rangle - \langle O_1\rangle\langle O_2\rangle$, as though a quartic operator could be approximated directly by a quadratic operator. That shorthand obscures both the physics and the mathematics. An exact two-spin counterexample reveals what is actually happening.

Take two spin-$1/2$ moments in the exact physical ($D_1 = D_2 = +1$) spin singlet $|\Psi_{\mathrm{singlet}}\rangle = \frac{1}{\sqrt{2}}(|\!\uparrow\downarrow\rangle - |\!\downarrow\uparrow\rangle)$. Any inter-site Majorana bilinear $\gamma_1^\mu\gamma_2^\nu$ anticommutes with $D_1$ and $D_2$, flipping $(+1,+1) \to (-1,-1)$ and therefore having zero expectation value; on-site bilinears decompose into $\mathbf{S}_i$ (zero by singlet invariance) and $\mathbf{G}_i$ (zero on $D_i = +1$). Thus **every single two-point Majorana covariance vanishes identically**, $\Omega_{pq} \equiv 0$, so Gaussian Wick factorization predicts $\langle\sigma_1^z\sigma_2^z\rangle_{\mathrm{Wick}} = \langle(\mathrm{i}\gamma_1^z\gamma_1^0)(\mathrm{i}\gamma_2^z\gamma_2^0)\rangle_{\mathrm{Wick}} = 0$ whereas the exact singlet has $\langle\sigma_1^z\sigma_2^z\rangle = -1$ (fourth cumulant $\kappa_4 = -1$).

Wick's theorem is **never an identity on operators**; it is the defining property of *quasi-free (Gaussian) states*. Self-consistent mean-field theory (sc-MFT) admits two completely equivalent derivations—one from functional integrals, one from operator geometry—that meet at the exact same matrix equations.

## 1. General spin-1/2 lattice Hamiltonian {#general-hamiltonian}

On any finite graph $\Lambda = (\mathcal{V}, \mathcal{E})$ with $N$ sites, consider a completely general two-body plus Zeeman spin-$1/2$ Hamiltonian (with $J_{ii}^{ab} = 0$ and transposition symmetry $\mathbf{J}_{ji} = \mathbf{J}_{ij}^T$, accommodating Heisenberg, Kitaev, $\Gamma, \Gamma'$, and antisymmetric Dzyaloshinskii–Moriya couplings):

$$
H = \frac{1}{2}\sum_{i,j\in\mathcal{V}}\sum_{a,b} J_{ij}^{ab}\,S_i^a S_j^b - \sum_{i\in\mathcal{V}}\sum_a h_i^a S_i^a \quad (+ H_3).
$$

Inserting any local Majorana spin realization $\hat{S}_i^a = \frac{\mathrm{i}}{4}\gamma_i^T \mathsf{M}_i^a \gamma_i$ with $\mathsf{M}_i^a = \mathsf{L}^a + \sum_b C_i^{ab}\mathsf{R}^b$ from [Part 1](./scmft-part1-so4-spin-representations.html) and adding site-resolved gauge Lagrange multipliers $\boldsymbol{\lambda}_i \in \mathbb{R}^3$ gives the quartic extended Hamiltonian

$$
H_\lambda = -\frac{1}{32}\sum_{i,j,a,b} J_{ij}^{ab}(\gamma_i^T\mathsf{M}_i^a\gamma_i)(\gamma_j^T\mathsf{M}_j^b\gamma_j) - \frac{\mathrm{i}}{4}\sum_{i,a} h_i^a \gamma_i^T\mathsf{M}_i^a\gamma_i + \frac{\mathrm{i}}{4}\sum_{i,a}\lambda_i^a \gamma_i^T\mathsf{R}^a\gamma_i.
$$

## 2. Derivation I: Exact Grassmann Hubbard–Stratonovich path integral {#hs-derivation}

Collect all $4N$ Hermitian Majoranas into a flattened vector $\gamma = (\gamma^1, \dots, \gamma^{4N})^T$ ($p, q \in \{1, \dots, 4N\}$) and promote them to antiperiodic Grassmann fields $\gamma^p(\tau)$ in the imaginary-time action $S[\gamma, \boldsymbol{\lambda}] = \int_0^\beta \mathrm{d}\tau\,[\frac{1}{4}\gamma^T\partial_\tau\gamma + H_\lambda(\gamma,\boldsymbol{\lambda})]$ (where the prefactor $\frac{1}{4}$ matches $\{\gamma^p,\gamma^q\} = 2\delta_{pq}\mathbf{1}$).

Any quartic product of commuting Hermitian Majorana bilinears $g\,\hat{O}_1\hat{O}_2$ decouples **with zero approximation** at every time slice $\Delta\tau$ via a conjugate pair of auxiliary Hubbard–Stratonovich (HS) fields $(\phi_1(\tau), \phi_2(\tau))$ integrated along a convergent mixed contour ($\phi_1+\phi_2 \in \mathbb{R}$, $\phi_1-\phi_2 \in \mathrm{i}\mathbb{R}$ for $g > 0$):

$$
\exp\bigl(-\Delta\tau\,g\,O_1 O_2\bigr) = \mathcal{N}\iint \mathrm{d}\phi_1\,\mathrm{d}\phi_2\,\exp\Bigl(-\Delta\tau\,g\bigl[\phi_2 O_1 + \phi_1 O_2 - \phi_1 \phi_2\bigr]\Bigr).
$$

Completing the square $(\phi_1 - O_1)(\phi_2 - O_2) = \phi_1\phi_2 - \phi_2 O_1 - \phi_1 O_2 + O_1 O_2$ verifies exactness immediately, while simultaneously explaining why the classical counterterm $-g\phi_1\phi_2$ must be present. For cubic three-bilinear terms such as the chiral Haldane three-spin interaction $\kappa\hat{O}_1\hat{O}_2\hat{O}_3$, introducing auxiliary fields $(\phi_1,\phi_2,\phi_3)$ enforced by multipliers $(\mu_1,\mu_2,\mu_3)$ gives the stationary saddle $\kappa(\phi_2\phi_3\hat{O}_1 + \phi_1\phi_3\hat{O}_2 + \phi_1\phi_2\hat{O}_3 - 2\phi_1\phi_2\phi_3)$, where $(1+1+1-2)=+1$ prevents triple-counting.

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

Working directly in the operator algebra $\mathcal{A}_{\mathrm{CAR}}(\mathbb{R}^{4N})$ (Araki 1970; Bach–Lieb–Solovej 1994), a **quasi-free (Gaussian) state** $\omega$ is determined completely by its real skew-symmetric covariance matrix $\Omega_{pq} \equiv \mathrm{i}\,\omega(\gamma^p\gamma^q - \delta_{pq}\mathbf{1}) \in \mathfrak{so}(4N)$ via the Pfaffian Wick law

$$
\omega(\gamma^{p_1}\cdots\gamma^{p_{2k}}) = (-\mathrm{i})^k \operatorname{Pf}\bigl[\Omega_{p_r p_s}\bigr]_{1\le r,s\le 2k}.
$$

In particular, for Kitaev's local parity $D_i = \gamma_i^x\gamma_i^y\gamma_i^z\gamma_i^0 = -\gamma_i^0\gamma_i^x\gamma_i^y\gamma_i^z$, one immediately obtains $\omega_\Omega(D_i) = +\operatorname{Pf}(\mathsf{V}_i)$. Positivity $\omega(O^\dagger O) \ge 0$ holds if and only if $\mathbf{1} + \mathrm{i}\Omega \succeq 0 \iff \|\Omega\|_2 \le 1$; pure Gaussian states saturate $\Omega^2 = -\mathbf{1}$ and form the compact homogeneous space known as the **real orthogonal Grassmannian**,

$$
\mathrm{Gr}(2N, 4N) \cong \frac{\mathrm{O}(4N)}{\mathrm{U}(2N)},
\qquad
T_\Omega\mathrm{Gr}(2N, 4N) = \bigl\{\Xi \in \mathfrak{so}(4N) : \Xi\Omega + \Omega\Xi = 0\bigr\},
$$

split into two topological components by the global fermion parity $\operatorname{Pf}(\Omega) = \pm 1$. Although the admissible covariance ball $\|\Omega\|_2 \le 1$ is convex, the manifold of Gaussian density matrices $\mathcal{M}_{\mathrm{QF}}$ is **non-convex** because the Pfaffian is nonlinear in $\Omega$.

Restricting the Bogoliubov–Feynman free energy $F_{\mathrm{var}}(\Omega,\boldsymbol{\lambda}) = \mathcal{E}_\lambda(\Omega) - T S[\rho_\Omega]$ to $\mathcal{M}_{\mathrm{QF}}$ defines the single-particle matrix $\mathbf{A}(\Omega,\boldsymbol{\lambda})$ as the skew functional gradient $\delta\mathcal{E}_\lambda = -\frac{1}{4}\operatorname{Tr}(\mathbf{A}\,\delta\Omega)$. Because the interaction energy $E_{\mathrm{int}}(\Omega)$ is homogeneous of degree $2$ in $\Omega$, Euler's homogeneous function theorem proves immediately that $\omega_\Omega(\frac{\mathrm{i}}{4}\gamma^T\mathbf{A}\gamma) = E_{\mathrm{quad}} + 2E_{\mathrm{int}}$, so subtracting $E_{\mathrm{const}} = -E_{\mathrm{int}}(\Omega)$ restores exact energy and makes $H_{\mathrm{MF}}[\Omega,\boldsymbol{\lambda}]$ the **affine tangent plane** to $\mathcal{E}_\lambda$ on $\mathrm{Gr}(2N, 4N)$. Stationarity along tangent curves $\Omega(t) = \mathrm{e}^{t\Xi}\Omega\mathrm{e}^{-t\Xi}$ forces

$$
\bigl[\mathbf{A}(\Omega,\boldsymbol{\lambda}),\, \Omega\bigr] = 0,
\qquad
\Omega = \mathrm{i}\tanh\!\left(\frac{\beta}{2}\mathrm{i}\mathbf{A}(\Omega,\boldsymbol{\lambda})\right)
\;\xrightarrow{T\to 0}\;
\mathrm{i}\operatorname{sgn}\bigl(\mathrm{i}\mathbf{A}(\Omega,\boldsymbol{\lambda})\bigr),
$$

matching the static Grassmann Hubbard–Stratonovich saddle equations term-by-term.

## 4. Closed-form matrix assembly for arbitrary $\mathbf{J}_{ij}$ and $\mathsf{M}_i^a$ {#assembly}

Partitioning $\Omega$ into $4\times 4$ on-site blocks $\mathsf{V}_i = \Omega_{ii} \in \mathfrak{so}(4)$ and directed bond blocks $\mathsf{U}_{ij} = \Omega_{ij} \in \mathbb{R}^{4\times 4}$ ($\mathsf{U}_{ji} = -\mathsf{U}_{ij}^T$), evaluating $H_\lambda$ via the Pfaffian Wick law yields the exact mean-field Hamiltonian $H_{\mathrm{MF}} = \frac{\mathrm{i}}{4}\sum_{i,j}\gamma_i^T\mathbf{A}_{ij}\gamma_j + \frac{\mathrm{i}}{4}\sum_i \gamma_i^T\mathbf{B}_i\gamma_i + E_{\mathrm{const}}$ with

$$
\begin{aligned}
\mathbf{A}_{ij}[\mathsf{U}_{ij}] &= +\frac{1}{2}\sum_{a,b} J_{ij}^{ab}\,\mathsf{M}_i^a\,\mathsf{U}_{ij}\,\mathsf{M}_j^b, \\
\mathbf{B}_i[\mathsf{V},\boldsymbol{\lambda}] &= \frac{1}{4}\sum_{j,a,b} J_{ij}^{ab}\langle\mathsf{M}_j^b, \mathsf{V}_j\rangle_F\,\mathsf{M}_i^a - \sum_a h_i^a\,\mathsf{M}_i^a + \sum_a \lambda_i^a\,\mathsf{R}^a, \\
E_{\mathrm{const}}(\mathsf{U},\mathsf{V}) &= -\frac{1}{2}\sum_{i,j,a,b} J_{ij}^{ab}\!\left[\frac{1}{16}\langle\mathsf{M}_i^a,\mathsf{V}_i\rangle_F\langle\mathsf{M}_j^b,\mathsf{V}_j\rangle_F + \frac{1}{8}\operatorname{Tr}\bigl(\mathsf{U}_{ij}^T\mathsf{M}_i^a\mathsf{U}_{ij}\mathsf{M}_j^b\bigr)\right].
\end{aligned}
$$

Along the isotropic representation family $\mathsf{M}^a = \mathsf{L}^a + \eta\,\mathsf{R}^a$, defining the local Weiss field $h_{\mathrm{eff},i}^a \equiv h_i^a - \sum_{j,b} J_{ij}^{ab}\langle\hat{S}_j^{(\eta)b}\rangle$ separates the on-site matrix cleanly into physical-spin and gauge components:

$$
\mathbf{B}_i = -\sum_a h_{\mathrm{eff},i}^a\,\mathsf{L}^a + \sum_a \bigl(\lambda_i^a - \eta\,h_{\mathrm{eff},i}^a\bigr)\mathsf{R}^a.
$$

Whenever $\eta \neq 0$, the Weiss field leaks directly into the unphysical $D_i = -1$ sector unless balanced by $\lambda_i^a \approx \eta h_{\mathrm{eff},i}^a$—a structural insight we unpack next in Part 3.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization, SO(4) Algebra, and Projective Groups](./scmft-part1-so4-spin-representations.html) · **Part 2 (this post)** · [Part 3: Local Gauge Constraints, KKT Geometry, and Analytical Models](./scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers and Convergence Certificates](./scmft-part4-solvers-and-certificates.html).
