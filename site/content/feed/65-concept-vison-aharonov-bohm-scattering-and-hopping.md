---
id: "vison-aharonov-bohm-scattering-and-hopping"
title: "Vison Aharonov–Bohm Scattering and Hopping Interference"
subtitle: "How mutual pi-statistics between itinerant Majorana fermions and mobile Z2 visons produces destructive hopping interference and suppresses vison mobility"
date: "2026-12-09"
revised_at: "2026-12-09"
order: 236
visible: true
kind: "concept"
domain: "qsl"
evidence_status: "expository-synthesis"
tags:
  - "concept"
  - "vison"
  - "scattering"
  - "mobility"
keywords:
  - "Aharonov-Bohm scattering"
  - "vison mobility"
  - "mutual pi-statistics"
  - "destructive hopping interference"
  - "transport cross section"
summary: "Because itinerant Majorana fermions acquire a pi phase when circling a Z2 vison, mobile visons experience strong Aharonov-Bohm scattering and field-dependent Berry-phase interference that can suppress vison hopping and flatten vison bands."
---

When a weak magnetic field $\mathbf{h}$ or $\Gamma$ exchange makes $\mathbb{Z}_2$ visons mobile in a Kitaev spin liquid, one might expect them to hop freely across the honeycomb lattice like ordinary magnons. Instead, vison bands are extraordinarily flat and strongly sensitive to the sign of the Kitaev coupling ($K > 0$ vs. $K < 0$): **mutual $\pi$-statistics** between visons and itinerant Majorana fermions drives both **Aharonov–Bohm scattering** of thermal Majoranas and **destructive two-path hopping interference** of the visons themselves.

Think of a heavy buoy drifting through a pond filled with fast ripples that flip sign every time they pass around the buoy: the ripples scatter strongly off the buoy (creating drag), while the buoy's own step to a neighboring honeycomb cell interferes destructively between clockwise and counterclockwise paths around the shared vertex.

## Aharonov–Bohm transport cross section and vison Berry phase {#ab-scattering}

At low energy, an itinerant Majorana fermion with wavevector $k$ scatters off an isolated $\pi$-flux vison with the universal two-dimensional Aharonov–Bohm differential cross section, while a mobile vison hopping around a closed dual-lattice triangle encloses a statistical Berry phase $\Phi$ (**[Theorem / E1]** for the continuum AB cross section; **[Numerical / E2]** for lattice vison bands):

$$
\begin{aligned}
\frac{\mathrm{d}\sigma_{\mathrm{AB}}}{\mathrm{d}\theta}
  &= \frac{1}{2\pi k \sin^2(\theta / 2)}, \qquad
\sigma_{\mathrm{tr}}(k)
  = \int_0^{2\pi} (1 - \cos\theta)\,\frac{\mathrm{d}\sigma_{\mathrm{AB}}}{\mathrm{d}\theta}\,\mathrm{d}\theta
  = \frac{2}{k}, \\
t_{\mathrm{eff}} &= A_1 + A_2 \xrightarrow{\mathrm{AFM},\,\kappa \to 0} 0, \\
\Phi_{\diamond} &= \pi \;\;(\kappa = 0\;\text{projective cell flux}), \qquad
\Phi_{\triangle} = -\operatorname{sgn}(h)\,\frac{\pi}{2} \;\;(\kappa \neq 0\;\text{dual triangle}).
\end{aligned}
$$

- **Time-reversal-symmetric AFM limit ($\kappa = 0$):** Joy and Rosch (2022) and Chen, Rao, and Sodemann (2022) showed that in the **antiferromagnetic** Kitaev model ($K < 0$ in $H_0 = -K\sum \sigma_i^\alpha\sigma_j^\alpha$, i.e. $K > 0$ in $+K\sum\sigma_i^\alpha\sigma_j^\alpha$), visons at $\kappa = 0$ carry a projective $\pi$ flux per rhombic dual unit cell ($T_1 T_2 T_1^{-1} T_2^{-1} = -1$), while mirror symmetry forbids a net dual-triangle flux and enforces exact destructive two-path interference ($t_h, t_\Gamma \to 0$), strongly suppressing vison dispersion and stabilizing the AFM spin liquid (**[Theorem / E1]** / **[Numerical / E2]**).
- **Time-reversal-broken AFM field ($\kappa \neq 0$) vs. ferromagnetic sign:** Turning on a $[111]$ magnetic field $\mathbf{h}$ breaks time-reversal and mirror symmetry, lifts the destructive cancellation, and splits the rhombic $\pi$ flux into a $-\operatorname{sgn}(h)\,\pi/2$ Berry flux per dual triangle, producing topological vison bands with Chern number $C_V = \pm 1$ (lowest band $C_V = -\operatorname{sgn}(h_x h_y h_z)$ at $t_\Gamma = 0$). By contrast, in the **ferromagnetic** sign ($K > 0$ in $H_0 = -K\sum \sigma_i^\alpha\sigma_j^\alpha$), trivial ($0 \bmod 2\pi$) projective flux allows constructive two-path hopping, wide trivial vison bands, and earlier vison condensation (**[Numerical / E2]**).
- **Thermal transport drag:** Even at low vison density $n_v \propto e^{-\Delta_v / T}$, the $1/k$ Aharonov–Bohm transport cross section $\sigma_{\mathrm{tr}}(k) = 2/k$ makes thermally excited visons potent scatterers of itinerant Majorana heat carriers (**[Theorem / E1]** / **[Numerical / E2]**).

## Breakdown boundary: dense vison gas and chiral gap closing {#boundary}

Single-vison scattering and perturbative hopping formulas apply only in the dilute, gapped vison regime ($n_v \xi^2 \ll 1$, $|\mathbf{h}| \ll \Delta_{2v}$) (**[Boundary / E3]**). Once vison density becomes appreciable or the magnetic field approaches the confinement transition, multi-vison interactions, bound vison pairs, and Majorana gap renormalization dominate and require full many-body numerics (**[Numerical / E2]**).

---

**Where this appears across the site:** [Mobile Visons, Bands & Lifetimes (`KMF-108`)](../../seminars/non-integrable-kitaev-layer/vortex-dynamics-mobility-and-scattering.html) · [Static Visons, Core Spectra & Disorder (`KMF-107`)](../../seminars/non-integrable-kitaev-layer/vortex-properties-ldos-and-interactions.html) · [Exact Sum Rules & Topological Constraints (`KMF-109`)](../../seminars/non-integrable-kitaev-layer/exact-sum-rules-and-topological-constraints.html).

**Related concepts:** [Z2 Vison Flux and Wilson Loops](z2-vison-flux-and-wilson-loops.html) · [Majorana Chern Topology and the Kitaev 16-Fold Way](chern-topology-sixteenfold-way.html) · [Two-Scale Thermal Fractionalization](thermal-fractionalization.html).

**Verified references:**

- A. P. Joy and A. Rosch, *Dynamics of visons and thermal Hall effect in perturbed Kitaev models*, Phys. Rev. X **12**, 041004 (2022), [arXiv:2109.00250](https://arxiv.org/abs/2109.00250).
- C. Chen, P. Rao, and I. Sodemann, *Berry phases of vison transport in $\mathbb{Z}_2$ topologically ordered states from exact fermion-flux lattice dualities*, Phys. Rev. Research **4**, 043003 (2022), [arXiv:2202.01238](https://arxiv.org/abs/2202.01238).
- S.-S. Zhang, G. B. Halász, and C. D. Batista, *Theory of the Kitaev model in a $[111]$ magnetic field*, Nat. Commun. **13**, 399 (2022), [arXiv:2104.02892](https://arxiv.org/abs/2104.02892).
