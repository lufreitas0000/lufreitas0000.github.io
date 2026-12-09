---
id: "picard-iteration-and-linear-mixing"
title: "Picard Iteration, Linear Mixing, and Saddle Repulsion"
subtitle: "Why feeding mean-field outputs straight back into the Hamiltonian can lock into period-2 sloshing, and why linear mixing tames oscillations without ever stabilizing an unstable saddle"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 203
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "fixed-point-solvers"
  - "numerical-methods"
  - "nonlinear-dynamics"
keywords:
  - "Picard iteration"
  - "linear mixing"
  - "damped Picard"
  - "Ostrowski stability"
  - "Banach contraction"
  - "saddle repulsion"
summary: "Plain Picard iteration x_{n+1} = Phi(x_n) is the simplest self-consistent loop, but off-diagonal couplings easily trap it in endless period-2 ping-pong. Linear mixing with parameter eta_mix stabilizes oscillatory Jacobian eigenvalues (Re lambda < 1) while guaranteeing that unstable saddle modes (Re lambda > 1) remain strictly repelling."
---

Every self-consistent mean-field calculation boils down to a nonlinear fixed-point problem: guess a vector of trial covariances $\mathbf{x}_n$, assemble the quadratic Hamiltonian, compute its ground or thermal covariances $\Phi(\mathbf{x}_n)$, and repeat until the residual $\mathbf{R}(\mathbf{x}) \equiv \Phi(\mathbf{x}) - \mathbf{x}$ vanishes. The most direct algorithm—**plain Picard iteration**, $\mathbf{x}_{n+1} = \Phi(\mathbf{x}_n)$—is easy to code, yet frequently oscillates forever instead of converging. **Linear mixing** (also called damped Picard) blends a fraction $\eta_{\mathrm{mix}} \in (0, 1]$ of the new output with the previous iterate:

$$\begin{aligned}
\mathbf{x}_{n+1}
&= \Phi_{\eta_{\mathrm{mix}}}(\mathbf{x}_n)
\equiv (1 - \eta_{\mathrm{mix}})\,\mathbf{x}_n
       + \eta_{\mathrm{mix}}\,\Phi(\mathbf{x}_n) \\
&= \mathbf{x}_n + \eta_{\mathrm{mix}}\,\mathbf{R}(\mathbf{x}_n).
\end{aligned}$$

*(Notation note: in exposition we write $\eta_{\mathrm{mix}}$ for the mixing fraction to avoid collision with the honeycomb bond index $\alpha \in \{x, y, z\}$; older solver code and widgets often use $\alpha$ for this same scalar parameter.)*

## Local stability: why linear mixing is selective {#stability}

Near a smooth fixed point $\mathbf{x}_*$ where $\Phi(\mathbf{x}_*) = \mathbf{x}_*$, small perturbations $\delta\mathbf{x}_n = \mathbf{x}_n - \mathbf{x}_*$ evolve linearly under the Jacobian matrix $J_\Phi(\mathbf{x}_*) = \nabla\Phi(\mathbf{x}_*)$. By Ostrowski's local stability theorem, plain Picard converges locally whenever the spectral radius satisfies $\rho(J_\Phi(\mathbf{x}_*)) < 1$ (note that this local condition is strictly weaker than global Banach contractivity in a fixed norm).

Under linear mixing, every eigenvalue $\lambda \in \operatorname{spec}(J_\Phi(\mathbf{x}_*))$ shifts along the straight segment from $1$ to $\lambda$:

$$
\mu(\lambda) = 1 - \eta_{\mathrm{mix}} + \eta_{\mathrm{mix}}\,\lambda.
$$

This affine map separates eigenvalues into two completely different regimes:

1. **Oscillatory or overshooting modes ($\operatorname{Re}\lambda < 1$):** Whenever $0 < \eta_{\mathrm{mix}} < 2(1 - \operatorname{Re}\lambda)/|1 - \lambda|^2$, the shifted eigenvalue moves strictly inside the unit disc ($|\mu(\lambda)| < 1$), stabilizing oscillations that caused plain Picard to overshoot.
2. **Unstable saddle modes ($\operatorname{Re}\lambda > 1$):** Because $\operatorname{Re}\mu(\lambda) = 1 + \eta_{\mathrm{mix}}(\operatorname{Re}\lambda - 1) > 1$ for *every* $\eta_{\mathrm{mix}} > 0$, **linear mixing can never stabilize an unstable saddle direction with $\operatorname{Re}\lambda > 1$**.

That asymmetry is a feature, not a bug: damped Picard naturally runs away from high-energy saddle points while gently suppressing oscillatory ping-pong.

## Concrete benchmark: pure-Kitaev bipartite sloshing {#kitaev-example}

At the isotropic zero-field pure-Kitaev honeycomb point, the entire 60-parameter translation-invariant mean-field map collapses to two bond covariances $\mathbf{x} = (\chi_b, \chi_0)^T$, with $\Phi_\beta : \mathbb{R}^2 \to \mathbb{R}^2$ given explicitly by

$$
\Phi_\beta\!\left(\begin{pmatrix}\chi_b \\ \chi_0\end{pmatrix}\right)
=
\begin{pmatrix}
-\tanh(\beta|K|\chi_0 / 4) \\[4pt]
-\frac{1}{3}\bigl\langle |f_{\mathbf{k}}|\,\tanh(\beta|K|\chi_b|f_{\mathbf{k}}| / 4)\bigr\rangle_{\mathrm{BZ}}
\end{pmatrix},
$$

where $\langle \cdots \rangle_{\mathrm{BZ}}$ is the normalized Brillouin-zone average and $f_{\mathbf{k}}$ is the honeycomb structure factor. (Note that $\Phi_\beta$ is a nonlinear vector map, not a $2\times 2$ matrix; its derivative $J_\Phi$ is a $2\times 2$ matrix.) At the trivial zero-energy saddle $\mathbf{x} = (0, 0)^T$, Parseval's identity gives exact Jacobian eigenvalues $\lambda_\pm = \pm\beta|K|/4$.

Because both components of $\Phi_\beta$ flip signs simultaneously when $\chi_b$ and $\chi_0$ share the same sign, **plain Picard** ($\eta_{\mathrm{mix}} = 1$) traps every positive-energy seed ($\chi_b\chi_0 > 0$) in an endless period-2 sloshing cycle. Turning on **linear mixing** (for instance $\eta_{\mathrm{mix}} = 0.5$ at $\beta|K| = 10$) shifts the oscillatory eigenvalue from $-2.5$ to $-0.75$ (inside the unit circle) while keeping the unstable spin-liquid direction at $+1.75 > 1$, so smooth trajectories peel cleanly off the saddle into the true $\mathrm{QSL}_\pm$ ground-state minima. The price of this safety is speed: damped Picard converges only linearly and slows down dramatically near small gaps, motivating hybrid pipelines that warm-start with damped Picard before switching to quasi-Newton polish.

---

**Where this appears across the site:** [Pure-Kitaev Fixed-Point Dynamics](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html) · [kitaev-mf: Majorana mean-field theory](kitaev-mf.html) · [Majorana sc-MFT Foundations (Part 4)](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html).

**Related concepts:** [DIIS and Anderson Acceleration](diis-and-anderson-acceleration.html) · [Good Broyden Quasi-Newton Updates](good-broyden-quasi-newton.html) · [Newton-Type Basins of Attraction](newton-type-basins-of-attraction.html).

**Verified references:**
- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**(1), 2–111 (2006), [DOI: 10.1016/j.aop.2005.10.005](https://doi.org/10.1016/j.aop.2005.10.005).
- J. M. Borwein, A. Straub, J. Wan, and W. Zudilin, *Densities of short uniform random walks*, Canad. J. Math. **64**(5), 961–990 (2012), [DOI: 10.4153/CJM-2011-079-2](https://doi.org/10.4153/CJM-2011-079-2).
