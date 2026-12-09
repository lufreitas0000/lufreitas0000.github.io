---
id: "2d-coherent-spectroscopy"
title: "Two-Dimensional Coherent Spectroscopy (2DCS)"
subtitle: "How phase-locked multi-pulse nonlinear Kubo responses separate intrinsic fractionalized Majorana continua and vison echoes from inhomogeneous disorder broadening"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 228
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "2d-coherent-spectroscopy"
  - "exact-dynamics"
  - "pure-kitaev"
keywords:
  - "two-dimensional coherent spectroscopy"
  - "nonlinear susceptibility"
  - "spin echo"
  - "rephasing signal"
  - "Majorana continuum"
summary: "Linear spectroscopy cannot easily distinguish an intrinsic fractionalized spin-liquid continuum from disorder-broadened magnons; two-dimensional coherent spectroscopy uses timed terahertz pulse sequences to isolate sharp diagonal rephasing streaks and off-diagonal vison-Majorana cross-peaks."
---

A single-pulse linear measurement such as neutron scattering or terahertz absorption records only a one-dimensional spectrum $\chi^{(1)}(\omega)$, where a broad intrinsic continuum of fractionalized Majorana pairs looks frustratingly similar to a smeared collection of disordered magnons. **Two-dimensional coherent spectroscopy (2DCS)** applies two or three phase-locked electromagnetic pulses separated by controlled delay times $(\tau, t)$ and Fourier-transforms both delays to spread overlapping signals across a two-dimensional frequency plane $(\omega_\tau, \omega_t)$.

Think of a choir singing slightly out of tune in a noisy hall: a single audio recording blends all the voices into one wide blur, whereas a timed echo pulse reverses each singer's phase drift so the true intrinsic linewidth collapses onto a razor-sharp diagonal streak while random disorder stretches only along the perpendicular axis.

## Nonlinear Kubo susceptibilities and rephasing channels {#nonlinear-kubo}

For a sequence of uniform magnetic field pulses coupling to $M^\alpha = \sum_i S_i^\alpha$, the $n$-th order causal nonlinear susceptibility is given by nested retarded commutators (**[Theorem / E1]**):

$$
\begin{aligned}
\chi^{(2)}_{\gamma\beta\alpha}(t, \tau)
  &= -\Theta(t)\Theta(\tau)\,
    \frac{1}{N} \bigl\langle \bigl[\bigl[M^\gamma(t+\tau), M^\beta(\tau)\bigr],
    M^\alpha(0)\bigr] \bigr\rangle, \\
\chi^{(3)}_{\delta\gamma\beta\alpha}(t_3, t_2, t_1)
  &\propto \mathrm{i}\,\bigl\langle
    \bigl[\bigl[\bigl[M^\delta, M^\gamma\bigr], M^\beta\bigr], M^\alpha\bigr]
    \bigr\rangle.
\end{aligned}
$$

- **Separating intrinsic continua from disorder:** In fractionalized magnets, two-quasiparticle excitations produce a sharp **rephasing (echo) streak** along the anti-diagonal $\omega_t = -\omega_\tau$ whose width directly measures the intrinsic quasiparticle lifetime rather than inhomogeneous disorder (**[Numerical / E2]**; Qiang *et al.* 2024 for Kitaev spin liquids; Watanabe–Trebst–Hickey 2024 for 1D spinon chains).
- **Flux-parity and $D_2$ selection rules:** Magnetic dipoles $M^\alpha$ are inversion-even axial vectors, so lattice inversion never forbids magnetic $\chi^{(2)}$. In the pure Kitaev limit at $h = 0$, $D_2$ spin-flip parity ($N_x \equiv N_y \equiv N_z \pmod 2$) and time reversal annihilate all collinear ($\chi^{(2)}_{\alpha\alpha\alpha}$) and two-axis ($\chi^{(2)}_{\alpha\alpha\beta}$) channels, whereas the crossed three-axis component $\chi^{(2)}_{yzx}$ survives even at $h = 0$ (Qiang *et al.* 2024), while $\chi^{(3)}$ resolves both zero-flux Majorana pair echoes and two-vison pathways (**[Theorem / E1]** / **[Numerical / E2]**).

## Breakdown boundary: finite-cluster revivals and pulse heating {#boundary}

Exact diagonalization of 2DCS is restricted to small finite clusters ($N \le 24$), where discrete energy levels create artificial Poincaré revivals at long delay times $\tau, t$ unless carefully damped or cross-checked against exact Majorana-sector dynamics (**[Boundary / E3]**). Experimentally, strong terahertz pulses can also drive nonlinear phonon modes or Joule heating that must be separated from pure magnetic dipole/magnetoelectric channels (**[Numerical / E2]**).

---

**Where this appears across the site:** [Exact Quenches & Nonlinear Spectroscopy (`KSL-103`)](../../seminars/pure-kitaev-layer/pure-kitaev-exact-dynamics.html) · [Dynamical Structure Factors & Solvers (`KSL-104`)](../../seminars/pure-kitaev-layer/pure-kitaev-numerical-dynamics.html).

**Related concepts:** [Dynamical Spin Structure Factor and Hohenberg–Brinkman Sum Rules](dynamical-structure-factor-sum-rules.html) · [Kitaev Honeycomb Spin-1/2 Model](kitaev-honeycomb-model.html) · [Krylov, Jackson-KPM, and Orthogonalized FTLM Solvers](krylov-kpm-ftlm.html).

**Verified references:**

- Y. Qiang, V. L. Quito, T. V. Trevisan, and P. P. Orth, *Probing Majorana fermions in Kitaev spin liquids via two-dimensional coherent spectroscopy*, Phys. Rev. Lett. **133**, 126505 (2024), [arXiv:2301.11243](https://arxiv.org/abs/2301.11243).
- Y. Watanabe, S. Trebst, and C. Hickey, *Exploring two-dimensional coherent spectroscopy with exact diagonalization: Spinons and confinement in 1D quantum magnets*, Phys. Rev. B **110**, 134443 (2024), [arXiv:2401.17266](https://arxiv.org/abs/2401.17266).
- J. Knolle, D. L. Kovrizhin, J. T. Chalker, and R. Moessner, *Dynamics of a Two-Dimensional Quantum Spin Liquid: Signatures of Emergent Majorana Fermions and Fluxes*, Phys. Rev. Lett. **112**, 207203 (2014), [arXiv:1308.4336](https://arxiv.org/abs/1308.4336).
- G. Baskaran, S. Mandal, and R. Shankar, *Exact Results for Spin Dynamics and Fractionalization in the Kitaev Model*, Phys. Rev. Lett. **98**, 247201 (2007), [arXiv:cond-mat/0611547](https://arxiv.org/abs/cond-mat/0611547).
