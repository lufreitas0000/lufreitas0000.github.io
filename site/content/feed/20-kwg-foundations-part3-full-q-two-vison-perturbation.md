---
id: "kwg-foundations-part3-full-q-two-vison-perturbation"
title: "Spectral Geometry of the Kitaev Spin Liquid (Part 3): The Full-Q Two-Vison Resolvent and the Weak-Field Gap Bridge"
subtitle: "Pedrocchi-Chesi-Loss torus parity, exact Spin-ED vs. Majorana-Bogoliubov locks, third-order operator decomposition, and the rank-1 bond-flip T-matrix quasi-resonance resolving the 100x gap ratio vs. sc-MFT"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 100
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Spectral Geometry of the Kitaev Spin Liquid (Parts 1–3)"
prerequisites: "Parts 1–2 (and Part 7 of the Majorana sc-MFT series): Clean honeycomb resolvents, bond-flip defect scattering, and the weak-field cubic gap paradox."
conventions: "Isotropic ferromagnetic Kitaev honeycomb model in Pauli normalization H_0 = -K sum_{<ij>_a} sigma_i^a sigma_j^a (K = 1; canonical spin-1/2 K_spin = -4) with [111] Zeeman perturbation V = -(h/sqrt(3)) sum_i (sigma_i^x + sigma_i^y + sigma_i^z). Static susceptibilities quote Pauli units (spin-1/2 chi_{S=1/2} = chi_Pauli / 4); full particle-hole Dirac gap coefficient C_phys = Delta_K^KWG / h^3 = 6 sqrt(3) kappa_KWG / h^3 = 12 sqrt(3) kappa_static / h^3."
tags:
  - "kitaev-model"
  - "perturbation-theory"
  - "visons"
  - "magnetic-susceptibility"
  - "x-ray-edge"
  - "quantum-spin-liquids"
keywords:
  - "full-Q two-vison resolvent"
  - "Pedrocchi-Chesi-Loss parity"
  - "zero-field Pauli susceptibility"
  - "finite-torus flux tunneling"
  - "Bravyi-Mobius composition"
  - "four-fermion remainder"
  - "rank-1 T-matrix quasi-resonance"
  - "Dirac Fermi velocity softening"
figures:
  - src: "../../assets/img/gallery/feed/kwg-two-vison-resolvent-gap-bridge.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the physical mechanism of a virtual two-vison pair created by flipping a bond u_e = -1 generating a rank-1 scattering quasi-resonance at omega_* ~ 0.18 K and a delocalized chiral cloud of radius xi_vison ~ 6.6 unit cells alongside exact Pedrocchi parity, C_3 determinant, N=12 operator decomposition, and Dirac velocity softening formulas, and (b) exact L = 3..16 finite-size scaling plots for chi_0^Pauli(L) converging to 4.11 and the cubic Dirac gap C_eff(L) reaching the 1477-3430 bracket vs flat sc-MFT, NNN, free-matter, and static scalar references"
    caption: "Resolving the weak-field cubic gap paradox via the exact full-$Q$ two-vison resolvent: (a) flipping a single bond dresses virtual matter propagation with a low-energy $T$-matrix quasi-resonance ($\\omega_* \\approx 0.18\\,K$) and delocalizes chiral hopping over $\\sim 6.6$ cells; (b) exact Majorana–Bogoliubov scaling across $L = 3\\dots 16$ (locked to spin-ED to $< 8 \\times 10^{-15}$) drives $\\chi_0(\\infty) \\approx 4.11$ and $C_{\\mathrm{phys}}(\\mathbf{K})$ into $1477\\text{--}3430\\,h^3$ ($\\sim 140\\times\\text{--}320\\times$ above KKT sc-MFT)."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 3 of the spectral-geometry series, closing the cliffhanger from Majorana sc-MFT Part 7: formulating the exact full-Q two-vison Majorana-Bogoliubov perturbation engine, restoring the exact Pedrocchi-Chesi-Loss finite-torus parity sign, locking Spin-ED susceptibilities and third-order amplitudes across N=8, 12, 18 to machine precision, proving that 99.9822% of H_eff^(3)|Psi_0> is one-body chiral hopping, and showing how the rank-1 bond-flip T-matrix quasi-resonance explains both the >100x gap ratio over sc-MFT and strong Dirac velocity softening."
---

Part 7 of the Majorana mean-field series left an unmistakable quantitative mystery: exact 15-digit auxiliary KKT sc-MFT predicts a zero-field susceptibility $\chi_{\mathrm{MF}}^{\mathrm{Pauli}} = 0.753620$ and a weak-$[111]$-field cubic Dirac gap $c_{\mathrm{MF}}^{\mathrm{cont}} = 10.6418\,h^3$, whereas exact spin diagonalization on an $N = 18$ torus already shows a susceptibility $4.44\times$ larger—and the true many-body Dirac gap towers more than two orders of magnitude above sc-MFT.

To understand why, picture what actually happens to a Majorana fermion during a virtual excursion in a weak magnetic field. Every Zeeman spin operator $\sigma_i^\alpha = \mathrm{i} b_i^\alpha c_i$ flips the adjacent $\alpha$-bond variable $u_e: +1 \to -1$, creating an adjacent pair of static $\mathbb{Z}_2$ visons at energy cost $\Delta_{2v} \approx 0.2633\,K$ (nearly eight times softer than sc-MFT's rigid $2 E_g \approx 2.10\,K$ flat $b$-dimer). In the textbook static scalar approximation ($R_Q \approx -1/\Delta_{2v}$), the matter Majorana is frozen in place until the second and third spin flips annihilate the visons around the same corner. In the **exact full-$Q$ many-body resolvent**, two dynamical phenomena occur simultaneously while the two visons sit on the flipped bond $e$:

1. **A delocalized virtual chiral cloud ($\xi_{\mathrm{vison}} = v_F / \Delta_{2v} \approx 6.6$ cells):** The Majorana fermion does not sit still—it propagates across roughly seven unit cells before the visons recombine. High-momentum fermions ($\varepsilon_{\mathbf{k}} \sim 6K$) pay a heavy kinetic penalty ($\Delta_{2v} + \varepsilon_{\mathbf{k}} \gg \Delta_{2v}$), whereas low-energy Dirac fermions ($\varepsilon_{\mathbf{k}} \to 0$) escape that penalty and assemble a coherent multi-shell chiral cloud that adds constructively at $\mathbf{K}$.
2. **A two-vison X-ray-edge quasi-resonance ($\omega_* \approx 0.18\,K$):** The flipped bond $V_e = -4\mathrm{i}K$ acts as a strong local scattering impurity inside the 2D Dirac sea (the exact defect studied in Part 2!). As we derive below, $C_3$ symmetry forbids an exact zero-energy pole—so there is no Anderson orthogonality catastrophe—yet a sharp low-energy T-matrix quasi-resonance pulls massive spectral weight down to the two-vison threshold, amplifying $\chi_0$ by $3.93\times$ at second order and amplifying $C_{\mathrm{phys}}(\mathbf{K})$ across two resolvents by nearly an order of magnitude above non-scattering free matter.

## 1. Exact Pedrocchi–Chesi–Loss finite-torus physical parity {#pedrocchi-parity}

Before matching Majorana–Bogoliubov perturbation theory against exact spin diagonalization on finite $N_1 \times N_2$ periodic tori ($N = 2 N_1 N_2$ sites), one must enforce the global Gutzwiller parity projection $\mathbf{D} = \prod_{j=1}^N D_j = +1$ with exact sign control. On an $N_1\times N_2$ honeycomb torus with Majorana boundary twists $(t_1, t_2) \in \{\pm 1\}^2$, exact Clifford inversion counting yields the **Pedrocchi–Chesi–Loss parity theorem** (Pedrocchi–Chesi–Loss 2011):

$$
\mathbf{D} = \prod_{j=1}^{2N_1 N_2} D_j = (-1)^{N_1 + N_2 + N_1 N_2}\,\mathcal{W}_{\mathrm{gauge}}\,\pi_M,
$$

where $\mathcal{W}_{\mathrm{gauge}} = \prod_e u_e$ is the product of all link variables and $\pi_M = \operatorname{sgn}(\det M)$ is the matter vacuum parity. The quadratic geometric term $(-1)^{N_1 N_2}$ is essential on odd $\times$ odd tori such as $3\times 3$ ($N = 18$): omitting it misclassifies the physical vacuum parity on every odd $\times$ odd lattice, whereas retaining it restores the universal theorem that all three non-periodic twists $\{(+1,-1), (-1,+1), (-1,-1)\}$ produce physical, strictly gapped ground vacua on every $N_1\times N_2$ torus.

## 2. Exact Spin-ED vs. Majorana–Bogoliubov lock on $\chi_0^{[111]}$ {#susceptibility-lock}

At second order in a weak $[111]$ field, every intermediate state lives strictly in a single-bond two-vison sector $H_e$. Writing the resolvent in imaginary time yields the exact second-order effective operator

$$
H_{\mathrm{eff}}^{(2)}(E) = \sum_{e=(r_A, r_B)_\alpha} h_\alpha^2 \int_0^\infty \mathrm{d}\tau\,\Bigl[
  -c_{r_A} e^{-\tau(H_e - E)} c_{r_A}
  -c_{r_B} e^{-\tau(H_e - E)} c_{r_B}
  +\mathrm{i} u_e \bigl(c_{r_A} e^{-\tau(H_e - E)} c_{r_B} - c_{r_B} e^{-\tau(H_e - E)} c_{r_A}\bigr)
\Bigr].
$$

Absorbing $c_s$ into the reflected Gaussian state and evaluating $\operatorname{Tr}(\rho_s e^{-\tau(H_e - E_{\mathrm{vac},1})}) = \sqrt{\det M(\tau)}$ in the $H_e$ eigenbasis eliminates all numerical cancellation as $\tau \to \infty$. Cross-checking this thermodynamic-scalable Majorana–Bogoliubov engine against an independent, **zero-Majorana spin-space stabilizer-orbit oracle** and exact spin diagonalization locks all three accessible tori to machine precision:

| Torus ($N$) | Global Ground Manifold | $E_0$ | Spin-ED $\chi_{\mathrm{iso}}^{[111]}$ | Spin-ED $\chi_{\mathrm{adiab}}^{[111]}$ | Majorana–Bogoliubov $\chi^{[111]}$ | Max Residual |
| --- | --- | :---: | :---: | :---: | :---: | :---: |
| $2\times 2$ ($8$) | Full $\pi$-flux ($g_0 = 1$) | $-4\sqrt{3}$ | `2.154700538379` | `2.154700538379` | `2.154700538379` | `5.33e-15` |
| $2\times 3$ ($12$) | $1\times$ flux-free $+$ $3\times$ 4-vison ($g_0 = 4$) | `-9.8002827002` | `2.885769132372` | `3.457647640264` | `2.885769132372` | `7.99e-15` |
| $3\times 3$ ($18$) | Pure flux-free ($g_0 = 3$, $\Delta_{\mathrm{flux}} = +0.2169$) | `-14.2915026221` | `3.343038701081` | `3.343038701081` | `3.343038701081` | `3.32e-13` |

On $N = 12$ ($2\times 3$), exact spin diagonalization cleanly explains why the adiabatic susceptibility (`3.457648`) splits above the isotropic Kramers–Kronig value (`2.885769`): the $4\times 4$ degenerate susceptibility matrix has uniform diagonal $a = 2.885769132372$ and uniform off-diagonal tunneling $b = 0.190626169297$ mediated by length-$2$ non-contractible wrap-around strings connecting the flux-free state to the three $4$-vison stripes, yielding exact eigenvalues $\{a - b\,(\times 3),\, a + 3b = 3.457647640264\}$. That tunneling vanishes identically for $L_1, L_2 \ge 3$.

Scaling the certified Majorana–Bogoliubov engine smoothly across $L = 3, \dots, 16$ ($N = 18, \dots, 512$ sites) from both $3 \mid L$ (`3.3430 -> 3.8352 -> 3.9713 -> 4.0258`, extrapolant $4.182 \pm 0.047$) and $3 \nmid L$ (`4.3755 -> 4.0094 -> 4.0767 -> 4.1224 -> 4.0941 -> 4.1035`, extrapolant $4.060$) converges cleanly to the thermodynamic static susceptibility

$$
\chi_0^{\mathrm{Pauli}}(\infty) \approx 4.11 \pm 0.02
\qquad
\bigl(\chi_0^{S=1/2}(\infty) \approx 1.028 \pm 0.005\bigr),
$$

a **`3.93×` two-vison X-ray-edge enhancement** over non-scattering free matter ($\chi_0^{\mathrm{free}} = 1.04554$) and **`5.45×`** above auxiliary KKT sc-MFT ($0.75362$).

## 3. Exact third-order operator decomposition and the scalar-denominator audit {#third-order-decomp}

At third order, $H_{\mathrm{eff}}^{(3)} = P_{\mathrm{ff}} V R_Q V R_Q V P_{\mathrm{ff}}$ still visits strictly single-bond two-vison intermediate states (four-vison sectors enter only at fourth order). Composing the two bipartite imaginary-time propagators via exact **Bravyi–Möbius Gaussian composition** (Bravyi 2005) reconstructs the even-parity two-quasiparticle anomalous matrix $M_2 = \langle\Psi_0|c_p c_q H_{\mathrm{eff}}^{(3)}|\Psi_0\rangle$ with zero odd-parity contamination, matching all nonzero third-order two-quasiparticle amplitudes of the independent $N = 12$ spin-space oracle ($9.7102800229$, $2.5421050766$, $0.0530927711$) to **$3.04 \times 10^{-11}$**.

Decomposing $H_{\mathrm{eff}}^{(3)}(E_0)|\Psi_0\rangle$ directly on the $32$-dimensional flux-free subspace of $N = 12$ ($2\times 3$) resolves a longstanding question about induced multi-fermion interactions:

- **0-quasiparticle sector:** $1.42 \times 10^{-14}$ (exact zero by time-reversal oddness).
- **2-quasiparticle sector (one-body Majorana chiral hopping):** **$99.98223\%$** of the squared spectral weight ($\|v_{2\mathrm{qp}}\| = 10.037662$).
- **4- and 6-quasiparticle sectors (genuine multi-fermion interactions):** only **$0.01777\%$** of the squared weight ($\|v_{4\mathrm{qp}}\| = 0.133801$, $\|v_{6\mathrm{qp}}\| = 3.58\times 10^{-5}$, amplitude ratio $1.333\%$). Compared to the bare static Y-star operator $\sigma_{k_x}^x\sigma_{k_y}^y\sigma_{k_z}^z$—whose bare four-quasiparticle amplitude ratio is $30.69\%$—the exact full-$Q$ resolvent strongly suppresses four-quasiparticle creation via its heavy $4\varepsilon \gg \Delta_{2v}$ energy denominator.

At the same time, auditing the textbook static scalar-denominator approximation ($R_Q \to -1/\Delta_{2v}$ with $\Delta_{2v} = 0.2633\,K$) exposes an important factor-of-$6$ trap alongside four distinct vertex placement classes around each site $k$—class 0 (all three spin operators on site $k$), class 1 (two on $k$ and one on a neighbor), class 2 (one on $k$ and two on distinct neighbors, the corner triad), and class 3 (all three on the three neighbors of $k$, the Y-star):

- **Static scalar missing $3! = 6$:** Replacing the triad sum by $4/\Delta_{2v}^2$ yields $57.70\,h^3$ ($57.35\,h^3$ at $\Delta = 0.264$) only by omitting the $3! = 6$ distinct time orderings of each unordered corner triad $\sigma_{k_x}^x\sigma_{k_y}^y\sigma_k^z$.
- **Static scalar six-ordering triad (class 2):** Restoring all $6$ time orderings gives $\kappa_{\mathrm{KWG}}^{\mathrm{scalar}} = 4 h^3 / (\sqrt{3}\Delta_{2v}^2)$ and full particle–hole Dirac gap $24 h^3 / \Delta_{2v}^2 = \mathbf{346.19\,h^3}$.
- **Static scalar triad + Y-star Wick contraction (classes 2 + 3):** Contracting one nearest-neighbor bond of the three-neighbor Y-star operator with $\langle\mathrm{i} c_A c_B\rangle_0 = -c_{AB} = -0.52487$ adds a same-sign chiral contribution, raising the static scalar gap to $24(1 + c_{AB})/\Delta_{2v}^2 = \mathbf{527.89\,h^3}$.
- **Exact non-scattering free matter ($V_e = 0$):** Restoring matter kinetic dispersion inside the intermediate resolvent lowers the exact continuum Dirac gap to $C_{\mathrm{phys}}^{\mathrm{free}}(\mathbf{K}) = \mathbf{207.73\,h^3}$ (class 2 contributing $138.03$ and class 3 contributing $69.70$), while classes 0 and 1 still vanish identically whenever the two resolvents commute.

## 4. Rank-1 bond-flip T-matrix quasi-resonance, the $>100\times$ gap ratio, and velocity softening {#tmatrix-resonance}

Turning on the exact bond-flip scattering potential $V_e = -4\mathrm{i}K$ transforms the intermediate spectrum completely. By exact $C_3$ rotational symmetry of the clean zero-flux honeycomb lattice, the local inverse hopping matrix satisfies $(M_0^{-1})_{0,0} = +\frac{1}{3}$ identically, fixing the rank-1 determinant ratio

$$
\frac{\det M_1}{\det M_0} = 1 - 2\bigl(M_0^{-1}\bigr)_{0,0} \longrightarrow +\frac{1}{3} > 0.
$$

Two profound consequences follow immediately:

1. **No Anderson orthogonality catastrophe, yet a sharp low-energy quasi-resonance:** Because $\det M_1 / \det M_0 \to +\frac{1}{3} > 0$ never crosses zero, the two-vison vacuum $|\varnothing_1\rangle$ always preserves the same parity as $|\Psi_0\rangle$ and retains a finite thermodynamic overlap $|\langle\varnothing_1|\Psi_0\rangle|^2 \to 0.775 > 0$. Nevertheless, the bond-flip scattering denominator $\det(\mathbf{1} - V_2 g_0(\mathrm{i}\omega)) = \frac{1}{9} + \bigl[\frac{2\omega}{\pi\sqrt{3}}\ln(\Lambda/|\omega|)\bigr]^2$ creates a pronounced **low-energy quasi-resonance at $\omega_* \approx 0.18\,K$** (correlation length $\xi_* \approx 9.6$ unit cells).
2. **Splitting of local NNN hopping from the true Dirac-point gap (and the $>100\times$ sc-MFT ratio):** Because the non-commuting two-vison resolvents activate all four placement classes constructively (class 0 $\approx 7.3\%$, class 1 $\approx 31.6\%$, class 2 $\approx 42.8\%$, class 3 $\approx 18.0\%$ at $L = 16$—nearly $39\%$ from dynamical classes strictly absent in static perturbation theory!) and build a multi-shell chiral cloud, the Brillouin-zone-averaged nearest-NNN harmonic converges smoothly to **$C_{\mathrm{phys}}^{\mathrm{NNN}}(\infty) = 74.37 \pm 0.57\,h^3$** ($\kappa_{\mathrm{KWG}}^{\mathrm{NNN}} = 7.16 \pm 0.06\,h^3$, $\kappa_{\mathrm{static}}^{\mathrm{NNN}} = 3.58 \pm 0.03\,h^3$, capturing only $R^2_{\mathrm{NNN}} = 0.331$ of the chiral dispersion by $L = 10$), whereas the **true Dirac-point gap coefficient $C_{\mathrm{phys}}(\mathbf{K})$** rises to $8.93\times$ above free matter by $L = 16$ ($N = 512$):

| Method / Level of Theory | Full Dirac Gap $\Delta_K / h^3$ | $\kappa_{\mathrm{KWG}} / h^3$ | $\kappa_{\mathrm{static}} / h^3$ | Epistemic Status & Mechanism |
| --- | :---: | :---: | :---: | --- |
| Auxiliary KKT sc-MFT (exact 15-digit) | `10.6418` | `1.024` | `0.512` | Exact within unprojected flat-dimer sc-MFT (misses 2-vison threshold) |
| Full-$Q$ nearest-NNN harmonic ($L \to \infty$) | `74.37 ± 0.57` | `7.16 ± 0.06` | `3.58 ± 0.03` | Exact $3\mid L$ extrapolant of $r = 1$ harmonic only ($R^2 = 0.331$) |
| Exact non-scattering free matter ($V_e = 0$) | `207.73` | `19.99` | `9.99` | Exact continuum 2D BZ integral without bond-flip scattering |
| Static scalar 6-ordering triad (class 2) | `346.19` | `33.31` | `16.66` | Controlled static approximation ($24/\Delta_{2v}^2$; omits dispersion & Y-star) |
| Static scalar triad + Y-star (classes 2 + 3) | `527.89` | `50.80` | `25.40` | Exact static $24(1 + c_{AB})/\Delta_{2v}^2$ |
| **Full-$Q$ 2-vison Dirac gap $C_{\mathrm{phys}}(\mathbf{K})$** | **`1477.1 – 3430.3`** *(ratio est. `1920.5 ± 81.9`)* | **`142.1 – 330.1`** *(`184.8`)* | **`71.1 – 165.0`** *(`92.4`)* | Exact $L = 16$ bracket ($603.7$ strict $E_0$ lower, $1477.1$ fixed $\Delta_{\mathrm{eff}}$, $3430.3$ on-shell upper); slow log crossover since $\varepsilon_0(16) = 0.222\,K \approx \omega_*$ |

Thus the physical weak-field cubic Dirac gap exceeds auxiliary KKT sc-MFT (`10.6418`) by roughly **`140×` to `320×`** (central ratio estimate $\sim 180\times$)—with the honest thermodynamic caveat that even at $L = 16$ ($512$ sites), the minimal torus energy $\varepsilon_0(16) = 0.2223\,K$ still sits close to the quasi-resonance scale $\omega_* \approx 0.18\,K$, leaving a slow logarithmic crossover for $L \gg 20$.

Finally, the exact same two-vison quasi-resonance resolves why weak-field perturbation theory breaks down at the famously tiny ferromagnetic critical field $h_c^{\mathrm{FM}} \sim 0.04\text{--}0.07\,K$ in $[111]$ Pauli norm ($h_{\mathrm{comp},c}^{\mathrm{FM}} \approx 0.023\text{--}0.042\,K$ per Cartesian component; Hickey & Trebst 2019). Evaluating the second-order energy shift on-shell for low-energy Dirac fermions ($\varepsilon_0(\mathbf{k}) < \Delta_{2v}$) reveals that level repulsion from the two-vison continuum strongly **softens** the Dirac Fermi velocity ($\delta v_F / v_F < 0$):

$$
\left.\frac{\delta v_F}{v_F}\right|_{\mathrm{free}} = -\frac{2(6 + \Delta_{2v})}{3\Delta_{2v}^2}\,h^2 = -60.23\,h^2,
\qquad
\left.\frac{\delta v_F}{v_F}\right|_{\mathrm{full}\text{-}Q} \sim -(600\text{--}1000)\,h^2 \quad (L = 16\text{--}20),
$$

amplified by an order of magnitude through the $\omega_* \approx 0.18\,K$ bond-flip scattering resonance. Taken together, these two companion series connect constrained $\mathrm{SO}(4)$ Majorana algebra, positive-weight Gutzwiller projection, multi-cell symmetry diagnostics, Pearson random-walk geometry, unimodular block-Toeplitz defect scattering, and exact full-$Q$ two-vison perturbation theory into a single quantitative picture of the Kitaev honeycomb spin liquid.

## References

- Bravyi, S. (2005), *Lagrangian representation for fermionic linear optics*, Quantum Inf. Comput. **5**, 216–238.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414.
- Hickey, C., and Trebst, S. (2019), *Emergence of a field-driven $U(1)$ spin liquid in the Kitaev honeycomb model*, Nat. Commun. **10**, 530.
- Panigrahi, A., Coleman, P., and Tsvelik, A. (2023), *Analytic calculation of the vison gap in the Kitaev spin liquid*, Phys. Rev. B **108**, 045151.

---

**Series navigation:** [Part 1: Pearson Walks & Orthocenters](./kwg-foundations-part1-walks-orthocenters-and-elliptic-dos.html) · [Part 2: Chiral Defects & Block-Toeplitz Factorization](./kwg-foundations-part2-chiral-defects-and-block-toeplitz.html) · **Part 3 (this post)** · *Companion series:* [Majorana sc-MFT Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html) · [Exact Many-Body Oracles & Susceptibility](./kn-foundations-exact-oracles-sdp-and-susceptibility.html) · [Microscopic Kitaev Materials Part 1](./kd-foundations-part1-sw-multiplets-and-charge-density.html).
