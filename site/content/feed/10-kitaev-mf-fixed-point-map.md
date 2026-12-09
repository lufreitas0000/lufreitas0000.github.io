---
id: "kitaev-mf-fixed-point-map"
title: "Fixed-point iteration and the map Φ"
subtitle: ""
date: "2026-11-26"
revised_at: "2026-12-02"
order: 85
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
external_url: "https://github.com/lufreitas0000/kitaev-mf"
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "fixed-point-map"
  - "banach-contraction"
  - "ostrowski-stability"
keywords:
  - "self-consistency map Phi"
  - "orthogonal Grassmannian"
  - "Banach contraction principle"
  - "Ostrowski local linear stability"
  - "non-hyperbolic boundary"
  - "damped Picard stability region"
  - "dual concavity"
  - "Majorana mean-field theory"
figures:
  - src: "../../assets/img/gallery/feed/kmf-fixed-point-map-anatomy.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the four deterministic stages of the fixed-point map Phi and (b) the complex Jacobian eigenvalue plane distinguishing Ostrowski contraction, damped Picard discs, the non-hyperbolic fold boundary, and unstabilizable modes with Re(lambda) > 1"
    caption: "Anatomy of the Majorana sc-MFT fixed-point map $\\Phi$: (a) four-stage deterministic evaluation with orthogonal skew retraction and rebuilt Grassmannian tangency check; (b) complex Jacobian spectrum showing why scalar damping stabilizes any mode with $\\operatorname{Re}\\lambda < 1$ while leaving $\\operatorname{Re}\\lambda > 1$ permanently unstable."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Mathematical anatomy of the Majorana mean-field self-consistency map Phi: canonical conventions, spectral projection on the particle-hole Grassmannian, Banach contraction versus Ostrowski local linear stability, non-hyperbolic and gapless obstructions, exact damped-Picard stability regions, and primal-dual KKT stationarity."
---

Away from the zero-field integrable point, self-consistent Majorana mean-field theory turns an interacting spin problem into a nonlinear spectral fixed-point equation $X = \Phi(X)$. Before comparing accelerated numerical solvers, it is essential to state precisely what space $\Phi$ acts on, where $\Phi$ is smooth or discontinuous, how fixed-norm Banach contraction differs from local linear stability, and which unstable modes scalar damping can—and cannot—tame. This note develops the purely mathematical structure of $\Phi$; solver performance comparisons and finite-field benchmark campaigns are intentionally excluded and deferred to separate audited studies.

## State space, conventions, and the map $\Phi$ {#definition}

We fix the canonical `kitaev-mf` production convention throughout (`constants.py`, `hamiltonian.py`, `correlators.py`, `solver.py`). At every honeycomb site $i$, four Hermitian Majorana operators $\gamma_i = (\gamma_i^0, \gamma_i^1, \gamma_i^2, \gamma_i^3)^T$ satisfy $\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}$. Spin Pauli operators and local fermion parity are defined by

$$\begin{aligned}
\sigma_i^\gamma &= i \gamma_i^0 \gamma_i^\gamma = \frac{i}{2}\, \gamma_i^T N^\gamma \gamma_i, \\
\mathcal{D}_i &= +\gamma_i^0 \gamma_i^1 \gamma_i^2 \gamma_i^3, \qquad \mathcal{D}_i = +1 \text{ on } \mathcal{F}_+,
\end{aligned}$$

for $\gamma \in \{1, 2, 3\} \equiv \{x, y, z\}$. Via the odd-parity map $(\gamma_i^0, \gamma_i^1, \gamma_i^2, \gamma_i^3) = (-c_i, b_i^x, b_i^y, b_i^z)$, these agree identically with Kitaev's original definitions $\sigma_i^\gamma = i b_i^\gamma c_i$ and $D_i = b_i^x b_i^y b_i^z c_i = +1$. Here $N^\gamma$ and the gauge generators $G^\gamma$ are real $4 \times 4$ skew-symmetric matrices with $N^\gamma_{0\alpha} = \delta_{\gamma\alpha}$ (and zero on the $3 \times 3$ gauge block) and $G^\gamma_{0\alpha} = \delta_{\gamma\alpha}$, $G^\gamma_{\alpha\beta} = \epsilon_{\gamma\alpha\beta}$ for $\alpha,\beta \in \{1,2,3\}$. The spin Hamiltonian uses the ferromagnetic-negative exchange convention with each physical bond counted once,

$$
H = \sum_{\langle ij \rangle_\gamma} \sum_{\alpha,\beta=1}^3
\sigma_i^\alpha J_\gamma^{\alpha\beta} \sigma_j^\beta
- \sum_i \mathbf{h} \cdot \boldsymbol{\sigma}_i .
$$

For a translation-invariant variational Gaussian state $|\Psi_{\mathrm{MF}}\rangle$ on a periodic unit cell with $N_{\mathrm{sub}}$ sublattices and $N_{\mathrm{bonds}}$ directed bonds $b = \langle i \to j \rangle_\gamma$ (Bravais offset $\Delta\mathbf{R}_b = n_{1,b}\mathbf{a}_1 + n_{2,b}\mathbf{a}_2$), the real static two-point correlations (covariances) are

$$
U_b^{\mu\nu} = i\langle \gamma_i^\mu \gamma_j^\nu \rangle,
\qquad
V_s^{\mu\nu} = i\langle \gamma_s^\mu \gamma_s^\nu \rangle \quad (\mu \neq \nu),
$$

with $V_s^T = -V_s \in \mathfrak{so}(4)$ and local magnetizations $\langle \sigma_s^\gamma \rangle = V_s^{0\gamma} = \frac{1}{2}\operatorname{tr}(V_s^T N^\gamma)$. Collecting all directed-bond matrices, on-site matrices, and local gauge Lagrange multipliers $\lambda_s^\gamma$ defines the real state vector

$$\begin{aligned}
X &= \bigl(\operatorname{vec}(U),\, \operatorname{vec}(V),\, \boldsymbol{\lambda}\bigr)^T \in \mathbb{R}^D, \\
D &= 16 N_{\mathrm{bonds}} + 16 N_{\mathrm{sub}} + 3 N_{\mathrm{sub}} .
\end{aligned}$$

Because each $V_s$ lives in the $6$-dimensional skew-symmetric subspace $\mathfrak{so}(4)$ inside $\mathbb{R}^{4\times 4}$, iterative steps in $\mathbb{R}^D$ are followed by the orthogonal skew-symmetric retraction $V_s \leftarrow \frac{1}{2}(V_s - V_s^T)$ so floating-point roundoff cannot leak into the symmetric sector.

Evaluating one application of the self-consistency map $\Phi(X) = (\tilde{U}, \tilde{V}, \tilde{\boldsymbol{\lambda}})$ proceeds in four deterministic stages:

**1. Bloch Hamiltonian assembly.** From $(U, V, \boldsymbol{\lambda})$, form the real skew-symmetric on-site matrices $B_s(V, \boldsymbol{\lambda})$ (nearest-neighbor Hartree exchange plus $\sum_\gamma (\lambda_s^\gamma G^\gamma - 2h^\gamma N^\gamma)$) and directed-bond hopping matrices $A_b(U) = 2\sum_{\alpha,\beta} J_b^{\alpha\beta} N^\alpha U_b N^\beta$. With Fourier convention $\gamma_{s,\mathbf{R}}^\mu = N_{\mathbf{k}}^{-1/2}\sum_{\mathbf{k}} e^{i\mathbf{k}\cdot\mathbf{R}} \gamma_{s,\mathbf{k}}^\mu$ and bond phase $\phi_b(\mathbf{k}) = 2\pi(k_1 n_{1,b} + k_2 n_{2,b})$, the Hermitian $4N_{\mathrm{sub}}\times 4N_{\mathrm{sub}}$ Bloch matrix is $\mathcal{H}(\mathbf{k}; X) = \frac{i}{4}\mathcal{M}(\mathbf{k}; X)$, with on-site blocks $\frac{i}{4}B_s$ and bond blocks $\pm\frac{i}{4}A_b e^{i\phi_b(\mathbf{k})}$ (transposed and conjugated on the reverse block). Its positive eigenvalues $\mathcal{E}_n(\mathbf{k})$ equal one quarter of the canonical Bogoliubov quasiparticle energies, $\varepsilon_n(\mathbf{k}) = 4\mathcal{E}_n(\mathbf{k})$, and $\mathcal{H}$ obeys exact particle-hole symmetry $\mathcal{H}(-\mathbf{k}; X) = -\mathcal{H}^*(\mathbf{k}; X)$.

**2. Zero-temperature spectral projection.** Diagonalize $\mathcal{H}(\mathbf{k}; X)\mathbf{w}_n(\mathbf{k}) = \mathcal{E}_n(\mathbf{k})\mathbf{w}_n(\mathbf{k})$ on an inversion-symmetric $N_{k_1}\times N_{k_2}$ Brillouin-zone mesh and form the scaled negative-energy projector $P(\mathbf{k}; X) = 2\Pi^-_X(\mathbf{k})$:

$$\begin{aligned}
P(\mathbf{k}; X)
&= 2\sum_{n=1}^{4N_{\mathrm{sub}}} w_n(\mathbf{k})\,
\mathbf{w}_n(\mathbf{k})\mathbf{w}_n^\dagger(\mathbf{k}), \\
w_n(\mathbf{k})
&= \begin{cases}
1, & \mathcal{E}_n(\mathbf{k}) < -\tau_0, \\
\tfrac{1}{2}, & |\mathcal{E}_n(\mathbf{k})| \le \tau_0, \\
0, & \mathcal{E}_n(\mathbf{k}) > \tau_0,
\end{cases}
\end{aligned}$$

where $\tau_0 = 10^{-12}$ handles exact zero modes symmetrically. Particle-hole symmetry gives $\Pi^-(-\mathbf{k}) = I - (\Pi^-(\mathbf{k}))^*$, which guarantees the exact canonical anticommutation (CAR) sum rule $\frac{1}{N_{\mathbf{k}}}\sum_{\mathbf{k}} \operatorname{Re}[P(\mathbf{k}; X)] = I$ on every inversion-symmetric mesh.

**3. Brillouin-zone covariance quadrature.** Expanding $H_{\mathrm{MF}} = \sum_{\mathbf{k}} \gamma_{\mathbf{k}}^\dagger \mathcal{H}(\mathbf{k}) \gamma_{\mathbf{k}} = 2\sum_{\mathbf{k},n}\mathcal{E}_n(\mathbf{k})\eta_{n,\mathbf{k}}^\dagger\eta_{n,\mathbf{k}}$ gives the ground-state two-point matrix $\langle (\gamma_{s_i,\mathbf{k}}^\mu)^\dagger \gamma_{s_j,\mathbf{k}}^\nu \rangle = P_{s_i\mu, s_j\nu}^*(\mathbf{k})$. Inverse Fourier transformation yields the real target covariances

$$\begin{aligned}
\tilde{U}_b^{\mu\nu}
&= \frac{1}{N_{\mathbf{k}}} \sum_{\mathbf{k}\in\mathrm{BZ}}
\Bigl(\operatorname{Im}[P_{s_i\mu, s_j\nu}(\mathbf{k})]\cos\phi_b(\mathbf{k}) \\
&\qquad\qquad\qquad
- \operatorname{Re}[P_{s_i\mu, s_j\nu}(\mathbf{k})]\sin\phi_b(\mathbf{k})\Bigr), \\
\tilde{V}_s^{\mu\nu}
&= \frac{1}{N_{\mathbf{k}}} \sum_{\mathbf{k}\in\mathrm{BZ}}
\operatorname{Im}[P_{s\mu, s\nu}(\mathbf{k})].
\end{aligned}$$

**4. Dual gauge-multiplier update.** Compute the local gauge residuals $g_s^\gamma(\tilde{V}) = \operatorname{tr}(G^\gamma \tilde{V}_s)$ and advance the multipliers via

$$
\tilde{\lambda}_s^\gamma = \lambda_s^\gamma - \alpha_\lambda\, g_s^\gamma(\tilde{V})
\qquad (\alpha_\lambda > 0),
$$

or its positive-definite-floored dual-Hessian preconditioned counterpart when dual preconditioning is active.

Defining the fixed-point residual $R(X) \equiv \Phi(X) - X$, a fixed point $X_*$ satisfies $R(X_*) = 0 \iff \Phi(X_*) = X_*$. Because $\alpha_\lambda > 0$, fixed-point stationarity enforces $\tilde{U} = U_*$, $\tilde{V} = V_*$, and $g_s^\gamma(V_*) = 0$ simultaneously.

## Grassmannian stationarity and primal–dual concavity {#stationarity}

For a gapped zero-temperature state, each $\Pi^-(\mathbf{k})$ lies on the complex Grassmannian manifold

$$\begin{aligned}
\mathrm{Gr}_{\mathbb{C}}(2N_{\mathrm{sub}}, 4N_{\mathrm{sub}})
&= \bigl\{ \Pi \in \mathbb{C}^{4N_{\mathrm{sub}}\times 4N_{\mathrm{sub}}}
\mid \Pi^2 = \Pi = \Pi^\dagger, \\
&\qquad \operatorname{tr}(\Pi) = 2N_{\mathrm{sub}} \bigr\},
\end{aligned}$$

constrained across opposite momenta by the particle-hole involution $\Pi^-(-\mathbf{k}) = I - (\Pi^-(\mathbf{k}))^*$. Tangent variations to the Grassmannian at $\Pi^-(\mathbf{k})$ have the skew-Hermitian commutator form $\delta\Pi(\mathbf{k}) = [\Delta(\mathbf{k}), \Pi^-(\mathbf{k})]$ with $\Delta^\dagger = -\Delta$. Requiring first-order stationarity of the constrained Gaussian variational Lagrangian with respect to $\Pi^-$ and $\boldsymbol{\lambda}$ gives two simultaneous Karush–Kuhn–Tucker (KKT) conditions:

$$\begin{aligned}
\bigl[\mathcal{H}(\mathbf{k}; X_*),\, \Pi^-(\mathbf{k}; X_*)\bigr] &= 0
\quad (\forall\,\mathbf{k}\in\mathrm{BZ}), \\
g_s^\gamma(V_*) = \operatorname{tr}(G^\gamma V_s^*) &= 0
\quad (\forall\, s,\,\gamma).
\end{aligned}$$

A subtle diagnostic distinction matters in code: the projector $P(\mathbf{k}; X) = 2\Pi^-_X(\mathbf{k})$ computed from $\mathcal{H}(\mathbf{k}; X)$ always commutes with $\mathcal{H}(\mathbf{k}; X)$ identically, even far from convergence. To measure genuine self-consistent stationarity, `solver.py` rebuilds $\mathcal{H}(\mathbf{k}; \Phi(X))$ from the integrated output state and evaluates the Brillouin-zone average $\epsilon_{\mathrm{comm}} = \frac{1}{N_{\mathbf{k}}}\sum_{\mathbf{k}}\|[\mathcal{H}(\mathbf{k}; \Phi(X)), P(\mathbf{k}; X)]\|_F$. Furthermore, $[\mathcal{H}, \Pi] = 0$ alone holds for *any* invariant subspace of $\mathcal{H}$ (including excited configurations and saddle points); the map $\Phi$ imposes the additional zero-temperature selection $\Pi^- = \mathbf{1}_{(-\infty,0)}(\mathcal{H})$.

The multiplier update has an exact variational geometry at fixed $(U, V)$. In $H_{\mathrm{MF}}$, the multipliers couple linearly to the Hermitian gauge bilinears $\mathcal{G}_s^\gamma = \frac{i}{4} \gamma_s^T G^\gamma \gamma_s$. Using $V_s^{\mu\nu} = i\langle \gamma_s^\mu \gamma_s^\nu\rangle$ and skew-symmetry of $G^\gamma$, the Hellmann–Feynman theorem gives the exact first derivative of the quadratic ground-state energy $E_{\mathrm{quad},0}(\boldsymbol{\lambda})$ (at fixed $U, V$), while concavity of a pointwise infimum of affine functions (equivalently, the second-order Lehmann representation for a non-degenerate ground state) fixes the sign of the second derivative:

$$\begin{aligned}
\frac{\partial E_{\mathrm{quad},0}}{\partial \lambda_s^\gamma}
&= \langle \mathcal{G}_s^\gamma \rangle
= -\frac{1}{4}\operatorname{tr}(G^\gamma V_s)
= -\frac{1}{4}\, g_s^\gamma, \\
\mathbf{H}_{\lambda\lambda}
&\equiv \frac{\partial \mathbf{g}}{\partial \boldsymbol{\lambda}}
= -4\,\frac{\partial^2 E_{\mathrm{quad},0}}{\partial \boldsymbol{\lambda}^2}
\succeq 0.
\end{aligned}$$

Consequently, the step $\tilde{\boldsymbol{\lambda}} - \boldsymbol{\lambda} = -\alpha_\lambda \mathbf{g} = +4\alpha_\lambda \nabla_{\boldsymbol{\lambda}} E_{\mathrm{quad},0}$ performs **dual gradient ascent** on the concave dual energy surface. Because the full KKT Lagrangian is concave in $\boldsymbol{\lambda}$ and non-convex in $(U, V)$, any unconverged iterate that violates $g_s^\gamma = 0$ can sit below the true constrained minimum energy while violating kinematic bounds such as $\|\langle\boldsymbol{\sigma}_s\rangle\|_2 \le 1$ or bond-covariance positivity $\mathcal{C}_{ij} \succeq 0$. A small step norm alone never certifies physical admissibility.

## Contraction mapping versus local linear stability {#stability}

A recurring mistake in numerical physics notes is to conflate the Banach Contraction Principle with Ostrowski's local linear stability theorem—claiming that plain Picard iteration $X_{k+1} = \Phi(X_k)$ converges locally *"if and only if"* the Jacobian spectral radius satisfies $\rho(\nabla\Phi(X_*)) < 1$, and diverges geometrically whenever $\rho \ge 1$. That equivalence is mathematically false. Three distinct theorems—and one smoothness obstruction—must be kept separate.

**1. Banach Contraction Principle (fixed-norm contraction).** Let $\mathcal{C} \subseteq \mathcal{X}$ be a nonempty closed subset of a Banach space $(\mathcal{X}, \|\cdot\|)$ satisfying invariance $\Phi(\mathcal{C}) \subseteq \mathcal{C}$. If there exists a constant $L \in [0, 1)$ in the **fixed** norm $\|\cdot\|$ such that

$$
\|\Phi(X) - \Phi(Y)\| \le L \|X - Y\| \qquad (\forall\, X, Y \in \mathcal{C}),
$$

then $\Phi$ admits a **unique** fixed point $X_* \in \mathcal{C}$, Picard iteration converges to $X_*$ from **every** initial state $X_0 \in \mathcal{C}$, and the error satisfies the explicit geometric bound $\|X_k - X_*\| \le \frac{L^k}{1-L}\|X_1 - X_0\|$. In Majorana mean-field theory, $\Phi$ cannot be globally contractive on all of $\mathbb{R}^D$ whenever multiple competing fixed points exist (such as a spin-liquid branch and a site-factorized polarized branch); Banach contractivity can apply at most on an invariant neighborhood isolating one basin. Moreover, for a $C^1$ map, Euclidean operator contractivity $\|\nabla\Phi(X_*)\|_2 < 1$ is **strictly stronger** than $\rho(\nabla\Phi(X_*)) < 1$: a non-normal Jacobian can satisfy $\rho(J_\Phi) < 1$ while $\|J_\Phi\|_2 > 1$, causing transient residual amplification for finitely many iterations before eventual geometric decay.

**2. Ostrowski's Theorem (local linear stability for $C^1$ maps).** Assume $\Phi$ is continuously differentiable in a neighborhood of $X_* = \Phi(X_*)$, with Jacobian $J_\Phi \equiv \nabla\Phi(X_*)$ and spectral radius $\rho(J_\Phi) = \max_j |\lambda_j(J_\Phi)|$.

- **Sufficient condition for local convergence ($\rho(J_\Phi) < 1$).** For any $\varepsilon > 0$ with $\rho(J_\Phi) + \varepsilon < 1$, there exists an adapted vector norm $\|\cdot\|_\varepsilon$ on $\mathbb{R}^D$ such that $\|J_\Phi\|_\varepsilon \le \rho(J_\Phi) + \varepsilon < 1$. By continuity of $\nabla\Phi$, $\Phi$ becomes a Banach contraction in $\|\cdot\|_\varepsilon$ on a sufficiently small $\|\cdot\|_\varepsilon$-ball around $X_*$. Picard iteration therefore converges locally with asymptotic root rate $\limsup_{k\to\infty}\|X_k - X_*\|^{1/k} \le \rho(J_\Phi)$.
- **Linear instability ($\rho(J_\Phi) > 1$).** At least one eigenvalue lies strictly outside the closed unit disc; $X_*$ is linearly unstable, and generic perturbations with a component along the unstable eigenspace escape any sufficiently small neighborhood of $X_*$ (though global trajectories may settle into a different bounded basin rather than diverging to infinity).
- **Non-hyperbolic boundary ($\rho(J_\Phi) = 1$, inconclusive).** First-order linearization does **not** determine stability when $\rho(J_\Phi) = 1$; higher-order nonlinear terms govern the local dynamics. Three elementary scalar maps all satisfy $\Phi(0) = 0$ and $\Phi'(0) = 1$ ($\rho = 1$) yet exhibit opposite behaviors:

$$\begin{aligned}
\Phi_-(x) &= x - x^3 &&\text{(locally convergent, sublinear } |x_k| \sim (2k)^{-1/2}\text{)}, \\
\Phi_+(x) &= x + x^3 &&\text{(locally repelling)}, \\
\Phi_{\mathrm{fold}}(x) &= x + x^2 &&\text{(one-sided semi-stable saddle-node fold)}.
\end{aligned}$$

Hence $\rho(J_\Phi) < 1$ is **sufficient**, not necessary, for local convergence, and $\rho(J_\Phi) = 1$ does **not** force geometric divergence. The fold prototype $\Phi_{\mathrm{fold}}$—where a real eigenvalue crosses $+1$ from below—captures the local geometry of spinodal breakdown, where a metastable fixed point collides with an unstable saddle and step-to-step contraction ratios $\mu_k = \|R_{k+1}\|/\|R_k\|$ approach $1^-$.

**3. Smoothness obstruction (when $\Phi$ fails to be $C^1$).** By the Riesz contour representation $\Pi^-_X(\mathbf{k}) = \frac{1}{2\pi i}\oint_\Gamma (zI - \mathcal{H}(\mathbf{k}; X))^{-1}\,dz$, the spectral projector—and therefore $\Phi$—is real-analytic in $X$ on any open domain where every sampled $\mathbf{k}$-point maintains a strictly positive spectral gap $\min_{\mathbf{k},n}|\mathcal{E}_n(\mathbf{k}; X)| > 0$. Whenever an eigenvalue crosses zero on the discrete mesh—such as the gapless Dirac points $K, K'$ at $h = 0$ when $3 \mid N_k$, or degenerate zero-energy gauge bands at $u_{\mathrm{matter}} = 0$—the step occupation $\Theta(-\mathcal{E})$ jumps discontinuously. Across such crossings $\Phi$ is not $C^1$ (nor even continuous), so Ostrowski's theorem does not apply directly; replacing the step by finite-temperature Fermi–Dirac smearing restores analyticity at the cost of perturbing the zero-temperature fixed point.

| Criterion | Hypothesis on $\Phi$ | What it establishes | What it does **not** establish |
| --- | --- | --- | --- |
| Banach contraction | $\Phi(\mathcal{C}) \subseteq \mathcal{C}$, $\|\Phi(X)-\Phi(Y)\| \le L\|X-Y\|$, $L < 1$ in fixed norm | Existence, uniqueness in $\mathcal{C}$, global convergence in $\mathcal{C}$, explicit error bounds | Global uniqueness outside $\mathcal{C}$ (other basins may exist in $\mathbb{R}^D$) |
| Ostrowski ($\rho < 1$) | $\Phi \in C^1$ near $X_*$, $\rho(\nabla\Phi(X_*)) < 1$ | Local contraction in an adapted norm; local linear convergence | Monotonic Euclidean residual decay (non-normal transient growth possible) or large basin radius |
| Non-hyperbolic ($\rho = 1$) | $\Phi \in C^1$ near $X_*$, $\rho(\nabla\Phi(X_*)) = 1$ | Linearization is inconclusive; nonlinear terms decide stability | Neither convergence nor geometric divergence |
| Hyperbolic instability ($\rho > 1$) | $\Phi \in C^1$ near $X_*$, $\rho(\nabla\Phi(X_*)) > 1$ | Linear instability; generic nearby trajectories leave $X_*$ | Unbounded blow-up (trajectories may jump to a competing bounded fixed point) |
| Gapless / level crossing | $\exists\,\mathbf{k}, n$ with $\mathcal{E}_n(\mathbf{k}; X_*) = 0$ at $T = 0$ | Half-weight $\Theta(0)=\tfrac{1}{2}$ preserves PHS at exact degeneracy | Differentiability or continuity of $\Phi$ across zero-mode sign flips |

## Exact stability region of damped Picard iteration {#damping}

To stabilize oscillatory modes of plain fixed-point iteration, **damped Picard iteration** introduces a mixing parameter $\alpha \in (0, 1]$:

$$
X_{k+1} = \Phi_\alpha(X_k) \equiv (1 - \alpha) X_k + \alpha \Phi(X_k) = X_k + \alpha R(X_k).
$$

At any $C^1$ fixed point $X_*$, the damped iteration shares the exact same fixed points as $\Phi$, while its Jacobian transforms affinely in terms of the residual Jacobian $J_R \equiv J_\Phi - I$:

$$
\nabla\Phi_\alpha(X_*) = (1 - \alpha) I + \alpha J_\Phi = I + \alpha J_R .
$$

Each eigenvalue $\lambda \in \operatorname{spec}(J_\Phi)$ (equivalently $\mu = \lambda - 1 \in \operatorname{spec}(J_R)$) maps to $\lambda_\alpha = 1 - \alpha + \alpha\lambda = 1 + \alpha\mu$. Requiring strict linear contraction $|\lambda_\alpha| < 1$ yields a sharp algebraic characterization:

$$\begin{aligned}
|\lambda_\alpha|^2
&= |1 + \alpha\mu|^2
= 1 + 2\alpha\operatorname{Re}(\mu) + \alpha^2 |\mu|^2 < 1 \\
&\iff \operatorname{Re}(\lambda) < 1
\quad\text{and}\quad
0 < \alpha < \frac{2\bigl(1 - \operatorname{Re}\lambda\bigr)}{|1 - \lambda|^2}.
\end{aligned}$$

Geometrically, for fixed $\alpha > 0$, the stabilized region in the complex $\lambda$-plane is the open disc centered at $1 - 1/\alpha$ of radius $1/\alpha$, which always lies strictly inside the open half-plane $\operatorname{Re}(\lambda) < 1$ and approaches that entire half-plane as $\alpha \to 0^+$. This yields three sharp consequences for mean-field solvers:

1. **What damping can stabilize ($\max_j \operatorname{Re}\lambda_j < 1$).** Any mode with $\operatorname{Re}(\lambda) < 1$—including strongly negative real eigenvalues $\lambda < -1$ that cause alternating overshoots, and complex conjugate oscillatory pairs with $\operatorname{Re}(\lambda) < 1$—can be pulled inside the unit disc by taking $0 < \alpha < \min\!\bigl(1, \min_j \frac{2(1 - \operatorname{Re}\lambda_j)}{|1 - \lambda_j|^2}\bigr)$. In the illustrative linear toy $A = \operatorname{diag}(-1.5, 0.4)$ on the `kitaev-mf` overview page, $\lambda_1 = -1.5$ gives $\alpha_{\max} = \frac{2(2.5)}{2.5^2} = 0.8$, reproducing the exact stability window $0 < \alpha < 0.8$.
2. **What damping cannot stabilize ($\exists\,\lambda_j$ with $\operatorname{Re}\lambda_j > 1$).** If *any* eigenvalue of $J_\Phi$ lies in the open right half-plane $\operatorname{Re}(\lambda) > 1$ (equivalently $\operatorname{Re}(\mu) > 0$, an unstable hyperbolic saddle mode), then $|1 + \alpha\mu|^2 = 1 + 2\alpha\operatorname{Re}(\mu) + \alpha^2|\mu|^2 > 1$ for **every** $\alpha > 0$. No choice of scalar damping $\alpha \in (0, 1]$ can stabilize a fixed point possessing a $\operatorname{Re}(\lambda) > 1$ mode.
3. **Primal–dual stiffness and critical slowing down ($\operatorname{Re}\lambda_j \to 1^-$).** Even when all eigenvalues satisfy $\operatorname{Re}(\lambda_j) < 1$, the coupled $(U, V, \boldsymbol{\lambda})$ map exhibits wide timescale separation: electronic bond covariances often relax rapidly (with negative or oscillatory eigenvalues requiring small $\alpha$), while fixed-step dual ascent $\tilde{\boldsymbol{\lambda}} = \boldsymbol{\lambda} - \alpha_\lambda \mathbf{g}$ moves slowly whenever $\alpha_\lambda \mathbf{H}_{\lambda\lambda}$ has small eigenvalues, pinning eigenvalues of $J_\Phi$ close to $+1$. Under damping, a real eigenvalue $\lambda = 1 - \delta$ ($0 < \delta \ll 1$) maps to $\lambda_\alpha = 1 - \alpha\delta$, compounding slow linear convergence. Resolving primal–dual stiffness and approaching non-hyperbolic spinodal boundaries therefore calls for multi-secant or quasi-Newton root-finding on $R(X) = 0$ (such as DIIS/Anderson acceleration, Broyden, or Newton–Krylov methods) paired with dual-Hessian preconditioning—topics examined separately once paired solver campaigns pass independent verification.

<details class="kmf-claim-ledger">
<summary>Claims, status, and independent verification</summary>
<table>
<thead><tr><th scope="col">Statement</th><th scope="col">Status</th><th scope="col">Independent check or counterexample</th></tr></thead>
<tbody>
<tr><td>Canonical Majorana representation ($\sigma_i^\gamma = i \gamma_i^0 \gamma_i^\gamma$, $U_b^{\mu\nu} = i\langle \gamma_i^\mu \gamma_j^\nu\rangle$, $\mathcal{H} = \frac{i}{4}\mathcal{M}$, $\varepsilon_n = 4\mathcal{E}_n$) and odd-parity map to Kitaev (2006)</td><td>Exact convention and algebraic identity</td><td>Check matrix entries in <code>constants.py</code>, <code>hamiltonian.py</code>, <code>correlators.py</code>, and <code>observables.py</code>; evaluate the single-site Zeeman limit $H = -h\sigma^z$.</td></tr>
<tr><td>Particle-hole symmetry $\Pi^-(-\mathbf{k}) = I - (\Pi^-(\mathbf{k}))^*$ and CAR sum rule $\frac{1}{N_{\mathbf{k}}}\sum_{\mathbf{k}}\operatorname{Re}[P(\mathbf{k})] = I$</td><td>Exact algebraic theorem on inversion-symmetric meshes</td><td>Direct consequence of $\mathcal{H}(-\mathbf{k}) = -\mathcal{H}^*(\mathbf{k})$ and $\Theta(0) = \tfrac{1}{2}$; verified in <code>test_correlators.py</code>.</td></tr>
<tr><td>Dual gradient $\partial E_{\mathrm{quad},0}/\partial\lambda_s^\gamma = -g_s^\gamma/4$ and dual Hessian $\mathbf{H}_{\lambda\lambda} = \partial\mathbf{g}/\partial\boldsymbol{\lambda} \succeq 0$ at fixed $(U,V)$</td><td>Exact variational theorem</td><td>Hellmann–Feynman theorem plus concavity of the ground-state energy as a pointwise infimum of affine functions of $\boldsymbol{\lambda}$.</td></tr>
<tr><td>Banach fixed-norm contraction vs. Ostrowski sufficiency ($\rho < 1$), instability ($\rho > 1$), and non-hyperbolic indeterminacy ($\rho = 1$)</td><td>Exact mathematical theorems</td><td>Compare explicit 1D $\rho=1$ maps $x - x^3$ (convergent), $x + x^3$ (repelling), and $x + x^2$ (semi-stable fold); non-normal $2\times 2$ Jordan blocks show $\rho < 1$ with $\|J\|_2 > 1$.</td></tr>
<tr><td>Damped Picard stability criterion: $\exists\,\alpha \in (0,1]$ with $\rho(\nabla\Phi_\alpha) < 1$ iff $\max_j \operatorname{Re}\lambda_j < 1$, with bound $\alpha < \min_j \frac{2(1-\operatorname{Re}\lambda_j)}{|1-\lambda_j|^2}$</td><td>Exact spectral equivalence for $C^1$ fixed points</td><td>Direct expansion of $|1 + \alpha(\lambda - 1)|^2 < 1$; tested on $A = \operatorname{diag}(-1.5, 0.4)$ in <code>kitaev_jacobian_toy.test.mjs</code>.</td></tr>
<tr><td>Empirical solver rankings and finite-field spinodal phase boundaries</td><td>Excluded from this pure-math note</td><td>Deferred to separate audited paired solver benchmarks.</td></tr>
</tbody>
</table>
</details>

**Sources and references:** Banach (1922), *Fund. Math.* **3**, 133–181 · Ortega and Rheinboldt (1970), *Iterative Solution of Nonlinear Equations in Several Variables* (Ch. 10, Ostrowski's theorem) · Kato (1995), *Perturbation Theory for Linear Operators* (Ch. II, spectral projections) · Kitaev (2006), *Ann. Phys.* **321**, 2–111 ([arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438)) · [kitaev-mf `constants.py`](https://github.com/lufreitas0000/kitaev-mf/blob/main/src/kitaev_mf/domain/constants.py) · [kitaev-mf `hamiltonian.py`](https://github.com/lufreitas0000/kitaev-mf/blob/main/src/kitaev_mf/services/hamiltonian.py) · [kitaev-mf `correlators.py`](https://github.com/lufreitas0000/kitaev-mf/blob/main/src/kitaev_mf/services/correlators.py) · [kitaev-mf `solver.py`](https://github.com/lufreitas0000/kitaev-mf/blob/main/src/kitaev_mf/services/solver.py) · [Ch. M1.3 source](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/labbook/chapters/ch_m1_3_spectral_projector_diis.tex) · [Ch. M1.6 source](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/labbook/chapters/ch_m1_6_solvers_and_basins.tex).
