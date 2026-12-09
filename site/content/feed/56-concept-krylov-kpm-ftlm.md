---
id: "krylov-kpm-ftlm"
title: "Krylov, Jackson-KPM, and Orthogonalized FTLM Solvers"
subtitle: "Matrix-free spin-space algorithms that compute zero-temperature dynamical spectra and finite-temperature thermodynamics far beyond full diagonalization limits"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 227
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "lanczos"
  - "kpm"
  - "thermodynamics"
  - "numerical-dynamics"
keywords:
  - "Lanczos continued fraction"
  - "Kernel Polynomial Method"
  - "Jackson kernel"
  - "Finite-Temperature Lanczos Method"
  - "matrix-free exact diagonalization"
summary: "When a many-body Hilbert space is too large for full diagonalization, Krylov-Lanczos recursion, Jackson-damped Chebyshev expansions (KPM), and orthogonalized Finite-Temperature Lanczos (FTLM) extract exact low-energy spectra and thermal traces using only sparse matrix-vector products."
---

Full diagonalization of a quantum spin Hamiltonian scales as $\mathcal{O}(D^3)$ in the Hilbert-space dimension $D = 2^N$, hitting a hard wall around $N \approx 16$ spins. Yet sparse matrix–vector products $H|\psi\rangle$ scale only as $\mathcal{O}(N D)$, reaching $N = 24$–$36$ spins easily. **Krylov–Lanczos**, the **Jackson Kernel Polynomial Method (KPM)**, and the **orthogonalized Finite-Temperature Lanczos Method (FTLM)** exploit this matrix-free bottleneck to compute dynamical structure factors $S^{\alpha\beta}(\mathbf{q}, \omega)$ and finite-temperature specific heat $C_v(T)$ without ever forming $H$ densely.

Think of probing the acoustics of a huge cathedral without mapping every brick: you tap one column with a hammer ($|\psi_0\rangle = S_{\mathbf{q}}^\alpha |0\rangle$) and record the echoes over $M$ reverberations ($H^k|\psi_0\rangle$), reconstructing the full frequency spectrum from a compact $M \times M$ tridiagonal or Chebyshev moment table.

## Continued fractions, Jackson damping, and low-energy deflation {#matrix-free-methods}

Rescaling the spectrum of $H$ into $[-1, 1]$ via $\tilde{H} = (H - b)/a$ (with half-bandwidth $a$ and center $b$) organizes the three complementary solvers (**[Theorem / E1]** for exact moment/continued-fraction identities; **[Numerical / E2]** for finite-$M$ convergence):

$$
\begin{aligned}
G(z) &= \langle \psi_0 | (z - H)^{-1} | \psi_0 \rangle
  = \cfrac{\|\psi_0\|^2}{z - a_0 - \cfrac{b_1^2}{z - a_1 - \cdots}}, \\
\mu_n &= \langle \psi_0 | T_n(\tilde{H}) | \psi_0 \rangle,
  \qquad \sigma_E \approx \frac{\pi a}{M}
  \quad (\text{Jackson kernel}), \\
\operatorname{Tr}\bigl(e^{-\beta H} \mathcal{O}\bigr)
  &= \operatorname{Tr}_{P_0}\bigl(e^{-\beta H} \mathcal{O}\bigr)
  + \operatorname{Tr}_{\mathcal{V}^\perp}\bigl(e^{-\beta H} \mathcal{O}\bigr).
\end{aligned}
$$

- **DGKS Lanczos continued fraction:** Re-orthogonalizing Krylov vectors via double-pass Daniel–Gragg–Kaufman–Stewart (DGKS) prevents loss of orthogonality and ghost eigenvalues, yielding exact low-energy poles and spectral moments $M_0, M_1$ (**[Numerical / E2]**).
- **Jackson-KPM:** Expanding spectral densities in Chebyshev polynomials $T_n(\tilde{H})$ damped by the strictly positive Jackson kernel $g_n^J$ guarantees a non-negative spectrum with uniform resolution $\sigma_E \approx \pi a / M$ and zero Gibbs ringing (**[Theorem / E1]**; Weiße *et al.* 2006).
- **Orthogonalized FTLM ($P_0 + \mathcal{V}^\perp$):** Deflating the exact low-lying eigenspace $P_0$ and sampling random trace vectors strictly in the orthogonal complement $\mathcal{V}^\perp$ eliminates low-temperature statistical noise across the $T_L$ vison-freezing peak (Morita–Tohyama 2020) (**[Numerical / E2]**).

## Breakdown boundary: exponential Hilbert space and finite-size gaps {#boundary}

All three algorithms remain exact-diagonalization tools on finite clusters, so memory still grows exponentially as $2^N$ (**[Boundary / E3]**). Finite cluster geometry introduces discrete energy-level spacing that can mimic or shift low-energy gaps near $T_L$, requiring systematic size scaling ($N = 12, 18, 24$) and comparison with thermodynamic sum rules and SDP lower bounds (**[Numerical / E2]**).

---

**Where this appears across the site:** [Dynamical Structure Factors & Solvers (`KSL-104`)](../../seminars/pure-kitaev-layer/pure-kitaev-numerical-dynamics.html) · [Static Bounds & Two-Scale Thermodynamics (`KSL-102`)](../../seminars/pure-kitaev-layer/pure-kitaev-static-numerical-benchmarks.html) · [Finite-Lattice Rigor & Physical Predictions (`FND-203`)](../../seminars/algebraic-foundations/finite-lattice-rigor-and-benchmarks.html).

**Related concepts:** [Dynamical Spin Structure Factor and Hohenberg–Brinkman Sum Rules](dynamical-structure-factor-sum-rules.html) · [Two-Scale Thermal Fractionalization](thermal-fractionalization.html) · [Pauli Positivstellensatz SOS SDP Lower Bounds](pauli-sos-sdp-bounds.html).

**Verified references:**

- A. Weiße, G. Wellein, A. Alvermann, and H. Fehske, *The kernel polynomial method*, Rev. Mod. Phys. **78**, 275–306 (2006), [arXiv:cond-mat/0504627](https://arxiv.org/abs/cond-mat/0504627).
- K. Morita and T. Tohyama, *Finite-temperature properties of the Kitaev–Heisenberg models on kagome and triangular lattices studied by improved finite-temperature Lanczos methods*, Phys. Rev. Research **2**, 013205 (2020), [arXiv:1911.09266](https://arxiv.org/abs/1911.09266).
- J. Knolle, D. L. Kovrizhin, J. T. Chalker, and R. Moessner, *Dynamics of a Two-Dimensional Quantum Spin Liquid: Signatures of Emergent Majorana Fermions and Fluxes*, Phys. Rev. Lett. **112**, 207203 (2014), [arXiv:1308.4336](https://arxiv.org/abs/1308.4336).
