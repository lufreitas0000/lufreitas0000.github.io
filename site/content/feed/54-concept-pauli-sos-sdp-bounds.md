---
id: "pauli-sos-sdp-bounds"
title: "Pauli Positivstellensatz SOS SDP Lower Bounds"
subtitle: "How convex semidefinite relaxations over local Pauli-word moment matrices produce rigorous, wavefunction-free lower bounds on quantum many-body ground-state energies"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 225
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "semidefinite-programming"
  - "many-body-rigor"
  - "pure-kitaev"
keywords:
  - "sum-of-squares"
  - "semidefinite programming"
  - "Pauli moment matrix"
  - "ground-state energy lower bound"
  - "convex relaxation"
summary: "Variational methods such as DMRG and VMC bound a many-body ground-state energy from above, whereas Pauli sum-of-squares semidefinite programming certifies rigorous, wavefunction-free lower bounds directly in the thermodynamic limit."
---

Every variational wavefunction—whether exact diagonalization on a sub-manifold, DMRG, or Gutzwiller-projected mean-field theory—bounds the true ground-state energy $E_0$ from **above** ($E_{\mathrm{var}} \ge E_0$). Without an independent lower bound, one never knows how close a variational state is to the exact thermodynamic ground state. **Pauli sum-of-squares (SOS) semidefinite programming (SDP)** supplies the complementary **lower bound** $E_{\mathrm{SDP}} \le E_0$ directly from local operator algebra, without ever storing a many-body wavefunction.

Think of bracketing the lowest point of a misty valley from both sides: a hiker standing on the ground reports an upper bound on the valley floor, while a horizontal glass floor proved to lie strictly beneath every rock gives a certified lower bound—and when the glass floor rises to meet the hiker's boots, the ground-state energy is pinned down rigorously.

## Moment-matrix relaxation and dual SOS certificate {#sos-certificate}

Choose a finite basis $\mathcal{B} = \{P_1, \dots, P_m\}$ of local Pauli-word operators on a patch of the lattice. For any physical quantum state $\rho \succeq 0$, the local moment matrix $M_{ab} = \operatorname{Tr}(\rho\, P_a^\dagger P_b)$ is positive semidefinite ($M \succeq 0$) and satisfies linear commutation and translation identities. Maximizing a lower bound $E$ subject to a **sum-of-squares decomposition** yields the primal–dual SDP pair (**[Theorem / E1]**):

$$
\begin{aligned}
H - E\mathbf{1} &= \sum_{k} O_k^\dagger O_k
  = \sum_{a,b} Q_{ab}\, P_a^\dagger P_b \succeq 0,
  \qquad Q \succeq 0, \\
E_{\mathrm{SDP}} &\le E_0 \le E_{\mathrm{var}}
  \qquad (\text{rigorous two-sided bracket}).
\end{aligned}
$$

- **Dual certificate check:** Any feasible positive-semidefinite Gram matrix $Q \succeq 0$ proves $H - E\mathbf{1} \succeq 0$ as an operator inequality on the full Hilbert space—even in the thermodynamic limit $N \to \infty$—and its validity can be verified independently by checking eigenvalues of $Q$ and coefficient residuals (**[Theorem / E1]** / **[Numerical / E2]**).
- **Exact benchmarks on Kitaev models:** On the pure Kitaev honeycomb lattice, small local Pauli hierarchies recover the exact thermodynamic ground-state energy per site ($e_0 \approx -0.1968\,|K|$ in the $S^\alpha S^\alpha$ convention, or $-0.7873\,|K|$ in the $\sigma^\alpha\sigma^\alpha$ convention) to high precision and certify non-integrable Kitaev–Heisenberg–$\Gamma$ windows alongside finite-cluster Lanczos (**[Numerical / E2]**).

## Breakdown boundary: hierarchy scaling and solver conditioning {#boundary}

The size of the moment matrix $M$ grows rapidly with the spatial support and Pauli weight of $\mathcal{B}$, limiting practical SDP relaxations to local patches of a few sites or plaquettes (**[Boundary / E3]**). Near gapless critical points or phases with long-range entanglement, low-order local hierarchies can leave a noticeable gap $E_{\mathrm{var}} - E_{\mathrm{SDP}} > 0$, and interior-point solvers require careful dual-residual verification so numerical infeasibility is never mistaken for a rigorous certificate (**[Numerical / E2]**).

---

**Where this appears across the site:** [Static Bounds & Two-Scale Thermodynamics (`KSL-102`)](../../seminars/pure-kitaev-layer/pure-kitaev-static-numerical-benchmarks.html) · [Finite-Lattice Rigor & Physical Predictions (`FND-203`)](../../seminars/algebraic-foundations/finite-lattice-rigor-and-benchmarks.html) · [Exact Sum Rules & Topological Constraints (`KMF-109`)](../../seminars/non-integrable-kitaev-layer/exact-sum-rules-and-topological-constraints.html).

**Related concepts:** [Kitaev Honeycomb Spin-1/2 Model](kitaev-honeycomb-model.html) · [Gaussian States and Wick Energy](gaussian-wick-energy.html) · [Two-Scale Thermal Fractionalization](thermal-fractionalization.html).

**Verified references:**

- A. Kitaev, *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111 (2006), [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- E. H. Lieb, *Flux phase of the half-filled band*, Phys. Rev. Lett. **73**, 2158–2161 (1994), [arXiv:cond-mat/9410025](https://arxiv.org/abs/cond-mat/9410025).
- M. Gohlke, R. Moessner, and F. Pollmann, *Dynamical and topological properties of the Kitaev model in a $[111]$ magnetic field*, Phys. Rev. B **98**, 014418 (2018), [arXiv:1804.06811](https://arxiv.org/abs/1804.06811).
