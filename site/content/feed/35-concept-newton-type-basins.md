---
id: "newton-type-basins-of-attraction"
title: "Newton-Type Basins of Attraction in Self-Consistent Solvers"
subtitle: "What fractal-like convergence maps actually measure—why they are properties of the root-finding algorithm rather than physical time evolution or phase probabilities"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 206
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "fixed-point-solvers"
  - "nonlinear-dynamics"
  - "numerical-methods"
keywords:
  - "basin of attraction"
  - "Newton-type basins"
  - "fractal-like boundaries"
  - "gauge twins"
  - "saddle capture"
  - "multi-seed validation"
summary: "Coloring initial trial states by which mean-field fixed point a solver reaches often reveals intricate, fractal-like boundaries. Those maps diagnose algorithm sensitivity—gauge copies, limit cycles, and unstable saddle capture—not physical time evolution or thermodynamic probabilities."
---

When solving a nonlinear self-consistent equation $\mathbf{x} = \Phi(\mathbf{x})$ with multiple stationary points, different initial guesses $\mathbf{x}_0$ can land on completely different outcomes. Coloring every starting point $\mathbf{x}_0$ in parameter space according to its final destination produces a **basin of attraction map**. For quasi-Newton accelerators such as DIIS/Anderson and Good Broyden, those basin boundaries often fold into intricate swirls, filaments, and petals reminiscent of complex Newton fractals.

## What a basin map is—and what it is *not* {#meaning}

Three misinterpretations come up repeatedly when reading basin atlases in computational physics, and keeping them separate is essential:

1. **Solver dynamics is not physical time evolution.** The discrete iteration index $k = 0, 1, 2, \dots$ is an artificial relaxation clock defined by the numerical algorithm. Switching from damped Picard to DIIS or Good Broyden reshapes the basins drastically even though the physical Hamiltonian and variational energy landscape never changed.
2. **Basin area is not a physical phase probability.** If $35\%$ of uniform initial guesses converge to a polarized state or an unstable saddle, that fraction measures **how easily a given algorithm and seed distribution can be fooled**, not the thermodynamic stability or likelihood of that state in nature. Physical ranking always comes from comparing certified constrained energies and local stability—never from counting seeds.
3. **"Fractal-like" versus proved mathematical fractality.** Pixel-exact numerical grids can reveal self-similar-looking filaments and sharp boundary folding down to the tested mesh resolution, yet finite-resolution sampling alone does not prove a non-integer Hausdorff dimension or Wada property without dedicated analytical or box-counting bounds.

## The four outcomes in a mean-field basin atlas {#outcomes}

Even on the exact two-parameter pure-Kitaev honeycomb reduction $\mathbf{x} = (\chi_b, \chi_0)^T$, all four generic solver outcomes appear cleanly:

- **Gauge-equivalent physical minima (twins):** Flipping all four Majoranas on sublattice $A$ maps $(\chi_b, \chi_0) \mapsto (-\chi_b, -\chi_0)$ while leaving every physical spin operator and plaquette flux invariant. Thus $\mathrm{QSL}_+$ and $\mathrm{QSL}_-$ are two gauge copies of the exact same physical spin liquid, not two distinct phases.
- **Limit cycles and nonconvergence:** Plain Picard iteration traps positive-energy seeds ($\chi_b\chi_0 > 0$) in an endless period-2 ping-pong; at discontinuous exact $T = 0$, damped Picard still traps an analytical rectangle $\chi_0 < \bar{u}_0$ in a shrunken cycle.
- **Unstable saddle capture:** Quasi-Newton root-finders (DIIS and Good Broyden) converge rapidly onto any root with invertible residual Jacobian $J_R = J_\Phi - \mathbf{1}$—pulling intricate amber petals straight onto the high-energy trivial saddle $(0, 0)$ at smooth finite temperature, or onto newly bifurcated mountain-pass barriers in a weak magnetic field.
- **Seed and algorithm sensitivity:** Physically motivated initial guesses inside the expected local basin are genuinely useful on large real-space lattices, yet they are never a guarantee; near competing phases, small perturbations to $\mathbf{x}_0$ or mixing $\eta_{\mathrm{mix}}$ can cross a folded separatrix.

**Practical workflow:** Combine multi-seed **damped-Picard warm-up** (which strictly repels unstable saddles) with **DIIS or Good Broyden polish** (for rapid $10^{-12}$ convergence), then compare competing converged branches by variational energy and independent stationarity/admissibility certificates.

---

**Where this appears across the site:** [Pure-Kitaev Fixed-Point Dynamics](../../seminars/non-integrable-kitaev-layer/fixed-point-dynamics-and-basins.html) · [Majorana sc-MFT Foundations (Part 4)](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html) · [kitaev-mf: Majorana mean-field theory](kitaev-mf.html).

**Related concepts:** [Picard Iteration and Linear Mixing](picard-iteration-and-linear-mixing.html) · [DIIS and Anderson Acceleration](diis-and-anderson-acceleration.html) · [Good Broyden Quasi-Newton Updates](good-broyden-quasi-newton.html).

**Verified references:**
- C. G. Broyden, *A Class of Methods for Solving Nonlinear Simultaneous Equations*, Math. Comp. **19**(92), 577–593 (1965), [DOI: 10.1090/S0025-5718-1965-0198670-6](https://doi.org/10.1090/S0025-5718-1965-0198670-6).
- H. F. Walker and P. Ni, *Anderson Acceleration for Fixed-Point Iterations*, SIAM J. Numer. Anal. **49**(4), 1715–1735 (2011), [DOI: 10.1137/10078356X](https://doi.org/10.1137/10078356X).
