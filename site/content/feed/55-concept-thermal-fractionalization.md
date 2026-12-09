---
id: "thermal-fractionalization"
title: "Two-Scale Thermal Fractionalization"
subtitle: "Why a Kitaev quantum spin liquid releases its spin entropy in two widely separated half-ln-2 steps as Majorana fermions and Z2 visons freeze at different temperatures"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 226
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "thermodynamics"
  - "pure-kitaev"
  - "visons"
keywords:
  - "thermal fractionalization"
  - "half-ln-2 entropy plateau"
  - "double-peak specific heat"
  - "vison proliferation"
  - "Majorana crossover"
summary: "Cooling a Kitaev spin liquid releases its ln 2 entropy per spin in two well-separated crossover stages: itinerant Majorana fermions develop short-range correlations around a high temperature TH, leaving a half-ln-2 plateau until Z2 visons freeze out near a much lower temperature TL."
---

An ordinary spin-$1/2$ magnet releases its full $\ln 2$ entropy per site across a single energy scale set by its exchange coupling $J$. In the Kitaev honeycomb spin liquid, however, cooling from $T = \infty$ produces a striking **double-peak specific heat** $C_v(T)$ separated by an order of magnitude in temperature, with a flat **half-entropy plateau** $s(T) \approx \frac{1}{2}\ln 2$ right in the middle—the direct thermodynamic fingerprint of spin fractionalization.

Think of a house heated by two independent thermostats: at the higher temperature $T_H$, the fast itinerant Majorana fermions settle into their kinetic band and give up half of the spin entropy ($\frac{1}{2}\ln 2$), while the heavy $\mathbb{Z}_2$ plaquette fluxes stay completely disordered like a hot gas until the temperature drops all the way down to $T_L$, where the fluxes finally freeze into the flux-free ground state and release the remaining $\frac{1}{2}\ln 2$.

## Two-scale entropy budget and crossover scales {#entropy-budget}

On an $N$-site honeycomb lattice ($N_p = N/2$ hexagonal plaquettes), the $2^N$-dimensional spin Hilbert space factorizes into $N/2$ itinerant complex-fermion degrees of freedom ($N$ Majorana modes $c_j$) plus $N/2$ static $\mathbb{Z}_2$ plaquette flux bits $W_p = \pm 1$ (**[Theorem / E1]**):

$$
\begin{aligned}
s(T \to \infty) &= \ln 2
  = \underbrace{\frac{1}{2}\ln 2}_{\text{itinerant } c\text{-Majoranas}}
  + \underbrace{\frac{1}{2}\ln 2}_{\mathbb{Z}_2\text{ plaquette fluxes}}, \\
T_L &\ll T_{\mathrm{plateau}} \ll T_H,
  \qquad s(T_{\mathrm{plateau}}) \approx \frac{1}{2}\ln 2.
\end{aligned}
$$

- **High-temperature peak ($T_H \sim 0.375\,|K|$ in $S^\alpha S^\alpha$ units, or $1.5\,|K|$ in $\sigma^\alpha\sigma^\alpha$ units):** Driven by the bandwidth of the itinerant $c$-Majorana fermions; nearest-neighbor spin correlations saturate here while plaquette fluxes remain thermally scrambled ($\langle W_p \rangle \approx 0$) (**[Numerical / E2]**; Nasu–Udagawa–Motome 2015).
- **Low-temperature peak ($T_L \sim 0.012\,|K|$ in $S^\alpha S^\alpha$ units, or $0.05\,|K|$ in $\sigma^\alpha\sigma^\alpha$ units):** Governed by the small two-vison gap $\Delta_{2v}$ that controls thermal flux proliferation; below $T_L$, $\langle W_p \rangle \to +1$ and $C_v(T)$ reflects the low-energy Majorana density of states (**[Numerical / E2]**).
- **Higher-spin generalization:** Numerical series and FTLM studies (Oitmaa–Koga–Singh 2018) show that incipient two-scale entropy plateaus also appear in higher-spin $S > 1/2$ Kitaev models despite non-integrability (**[Numerical / E2]**).

## Breakdown boundary: magnetic ordering hides $T_L$ {#boundary}

In candidate Kitaev materials such as $\alpha\text{-}\mathrm{RuCl}_3$, residual Heisenberg and $\Gamma$ couplings typically trigger long-range magnetic ordering at a Néel temperature $T_N$ that sits right on top of or above the pure-Kitaev flux scale $T_L$ (**[Boundary / E3]**). Consequently, the sharp low-temperature vison crossover is often masked by a magnetic transition, leaving the high-temperature $T_H$ anomaly and an incomplete shoulder near $\frac{1}{2}\ln 2$ as the main experimental signatures (**[Numerical / E2]**).

---

**Where this appears across the site:** [Static Bounds & Two-Scale Thermodynamics (`KSL-102`)](../../seminars/pure-kitaev-layer/pure-kitaev-static-numerical-benchmarks.html) · [Finite-Lattice Rigor & Physical Predictions (`FND-203`)](../../seminars/algebraic-foundations/finite-lattice-rigor-and-benchmarks.html) · [Dynamical Structure Factors & Solvers (`KSL-104`)](../../seminars/pure-kitaev-layer/pure-kitaev-numerical-dynamics.html).

**Related concepts:** [Kitaev Honeycomb Spin-1/2 Model](kitaev-honeycomb-model.html) · [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Krylov, Jackson-KPM, and Orthogonalized FTLM Solvers](krylov-kpm-ftlm.html) · [Pauli Positivstellensatz SOS SDP Lower Bounds](pauli-sos-sdp-bounds.html).

**Verified references:**

- J. Nasu, M. Udagawa, and Y. Motome, *Thermal fractionalization of quantum spins in a Kitaev model: Temperature-linear specific heat and coherent transport of Majorana fermions*, Phys. Rev. B **92**, 115122 (2015), [arXiv:1504.01259](https://arxiv.org/abs/1504.01259).
- J. Oitmaa, A. Koga, and R. R. P. Singh, *Incipient and well-developed entropy plateaus in spin-$S$ Kitaev models*, Phys. Rev. B **98**, 214404 (2018), [arXiv:1809.10112](https://arxiv.org/abs/1809.10112).
- K. Morita and T. Tohyama, *Finite-temperature properties of the Kitaev–Heisenberg models on kagome and triangular lattices studied by improved finite-temperature Lanczos methods*, Phys. Rev. Research **2**, 013205 (2020), [arXiv:1911.09266](https://arxiv.org/abs/1911.09266).
