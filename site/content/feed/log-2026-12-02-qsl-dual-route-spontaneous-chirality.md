---
id: "log-2026-12-02-qsl-dual-route-spontaneous-chirality"
title: "Spontaneous Chirality vs. an Exact Kitaev Twin in a Spin-3/2 Bilayer"
subtitle: "Why projecting a time-reversal-invariant perturbation onto octupolar Kondo bonds upgrades Kitaev's chiral mass to first order—and how a Dirac mixing-angle law selects a controlled benchmark window"
date: "2026-12-02"
revised_at: "2026-12-08"
event_date: "2026-12-02"
publish_after: "2026-12-08"
embargo_days: 0
embargo_status: "published"
order: 100
visible: true
kind: "daily-log"
domain: "qsl"
thread_id: "quadrupolar-qsl-sc-bilayer"
lang: "en"
evidence_status: "expository-synthesis"
tags:
  - "daily-log"
  - "qsl"
  - "kitaev-spin-liquid"
  - "topological-superconductivity"
  - "bogoliubov-fermi-surface"
keywords:
  - "quadrupolar spin liquid"
  - "spontaneous time-reversal breaking"
  - "Kitaev kappa term"
  - "Chern number"
  - "Bogoliubov Fermi surface"
  - "Dirac mixing angle"
figures:
  - src: "../../assets/img/daily-log/2026-12-02-qsl-dual-route-spontaneous-chirality.svg"
    alt: "Two-panel parchment diagram contrasting Route 1 spontaneous time-reversal-breaking conduction perturbation against Route 2 strictly exact three-site spin-liquid kappa twin, alongside Dirac mixing weights, coherence-length scaling, and the Figure 7 BdG normalization verification."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
    caption: "Top: Dual-Route chiral architecture from the bare integrable spin-$3/2$ bilayer ($\mathrm{F}/\mathrm{AF}$ degenerate) to first-order spontaneous time-reversal-breaking Route 1 ($\delta w'$) versus strictly exact Route 2 ($\kappa$). Bottom: exact $K$-point Dirac mixing-angle coherence-length laws, controlled finite-torus window, and verified Figure 7 BdG normalization."
summary: "Comparing two chiral gap mechanisms in the spin-3/2 quadrupolar Kitaev bilayer (de Farias et al., PRB 102, 075110, 2020) resolved both a factor-of-2 BdG energy normalization puzzle in published Figure 7 and a high-coupling gap crossover from K to M—yielding a Dual-Route chiral architecture anchored by a closed-form Dirac mixing-angle law."
---

In Kitaev's spin-$1/2$ honeycomb model, opening a gapped non-Abelian phase carrying chiral edge modes and Majorana zero modes requires an explicit magnetic field $\mathbf{h}$ that breaks static flux conservation and generates an effective next-nearest-neighbor hopping $\kappa \propto h_x h_y h_z / \Delta_{\mathrm{vis}}^2$ only at **third order** in perturbation theory.

When turning to the $j_{\mathrm{eff}} = 3/2$ quadrupolar spin liquid coupled to a noncentrosymmetric superconductor (de Farias, de Carvalho, Miranda, and Pereira, *Phys. Rev. B* **102**, 075110, 2020), a subtly different mechanism opens up—together with two numerical puzzles we had to resolve before trusting any phase diagram. First, reproducing the published dispersion in Figure 7 directly from Eq. (34) systematically overshot the plotted band energies by an exact factor of $2$; inspecting the positive-frequency Bogoliubov convention confirmed that Figure 7 plots $\frac{1}{2}\mathrm{eig}(\mathcal{H}_{\mathrm{Eq.34}})$ (giving $[0.438, 0.536, 1.598]\,K$ at $\Gamma$ verbatim). Second, sweeping the quadrupolar coupling $\lambda$ upward at fixed perturbations revealed a sharp kink near $\lambda_c \approx 0.98\,K$ where the global gap minimum jumps from the chiral Dirac valley $K$ to the non-chiral $M$ point, capping the Haldane gap regardless of $\delta w'$.

Diagnosing those two behaviors clarifies an exact **Dual-Route** architecture for studying gapped non-Abelian bilayers cleanly. Starting from the integrable parent Hamiltonian ($\delta H_c = 0$), where uniform ferromagnetic ($\mathrm{F}$) and staggered antiferromagnetic ($\mathrm{AF}$) $\hat{v}_j$ sectors remain gapless and degenerate:

- **Route 1 (First-order spontaneous time-reversal breaking):** Adding a time-reversal-invariant electronic hopping perturbation $\delta H_c$ breaks $[\delta H_c, \hat{v}_j] = 0$ while keeping every spin-liquid flux $\hat{u}_{\langle jl\rangle_\gamma}$ strictly conserved. Because time reversal acts as a Kramers $\pi/2$ shift $\mathcal{T}\hat{v}_j(\varphi_j)\mathcal{T}^{-1} = \hat{v}_j(\varphi_j - \pi/2)$, projecting $\delta H_c$ onto either uniform $\mathrm{F}$ sector converts the next-nearest-neighbor coupling $\delta w'$ at **first order** into a chiral $|C| = 1$ topological gap—while opposite sublattice signs in $\mathrm{AF}$ cancel the mass and inflate a gapless Bogoliubov Fermi surface.
- **Route 2 (Strictly exact spin-liquid $\kappa$ twin):** Adding the three-site spin-liquid term $\delta H_s(\kappa)$ commutes unconditionally with *both* $\hat{u}$ and $\hat{v}_j$, opening an exact $|C| = 1$ gap at $\delta H_c = 0$ with zero projection approximations.

At the Dirac cone $K$, the zero-energy eigenstate splits neatly into electronic weight $W_{\mathrm{el}} = \lambda^2/(\lambda^2 + J_K^2)$ and spin-liquid weight $W_{\mathrm{QSL}} = J_K^2/(\lambda^2 + J_K^2)$. Since the Dirac velocity tracks $W_{\mathrm{QSL}}$ while the Route 1 mass tracks $|\delta w'| W_{\mathrm{el}}$, the Majorana coherence length obeys closed-form mixing-angle laws inside $\lambda < \lambda_c$:

$$\begin{aligned}
\xi_{\mathrm{F}}^{(\mathrm{R1})}
&\simeq \frac{K}{2\sqrt{3}\,|\delta w'|}\left(\frac{J_K}{\lambda}\right)^2 d_{\mathrm{NN}}, \\
\xi_{\mathrm{F}}^{(\mathrm{R2})}
&\simeq \frac{K}{2\sqrt{3}\,|\kappa|}\,d_{\mathrm{NN}}.
\end{aligned}$$

**Cross-domain connection:** Whenever perturbative projection introduces competing gauge fluctuations—a hazard we explore directly in the companion exact-diagonalization log—comparing an approximate spontaneous-symmetry-breaking route side by side against an exact Kitaev $\kappa$ twin separates universal topological decay lengths from non-universal gauge stiffness.
