---
id: "kslsc-part2-bulk-swave-phases-rpa-and-projection"
title: "Kitaev–Superconductor Bilayers (Part 2): Bulk s-Wave Phases, Finite-q RPA Instabilities, and the Physical Projection Gate"
subtitle: "Comparing Type A proximity against Type B intrinsic pairing, 56-channel momentum-resolved RPA separating genuine M₁-stripe order from ℤ₂ gauge artifacts, and exact Dⱼ = +1 Gutzwiller projection reversals"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 106
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Kitaev–Superconductor Bilayers (Parts 1–4)"
prerequisites: "Part 1: eight-Majorana SO(4)_K × SO(4)_SC algebra, Type A / Type B pairing models, and the 4 ⊕ 12 Kondo Fock kernel; plus basic familiarity with Gutzwiller projection."
conventions: "Ferromagnetic Kitaev bilayer in Pauli exchange units K_0 = |K_Pauli| = |K|/4 = 1 (canonical spin-1/2 K = -4) and electron hopping t = 1; energy differences reported in milli-exchange units mK_0 = 10^{-3} K_0. Baseline control parameters: chiral coupling kappa_Pauli = 0.15 (kappa_spin = 1.20), chemical potential mu = -0.60, reference s-wave gap Delta_0 = 0.60 (Type B attractive coupling g_SC calibrated uniquely at J_K = 0 to reproduce Delta_0). Interlayer Kondo coupling H_K = +2 J_K sum_i S_i . s_i = +J_K sum_i sigma_i . s_i; physical Gutzwiller projector P_G = prod_j (1 + D_j)/2."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "rpa-instability"
  - "gutzwiller-projection"
  - "quantum-spin-liquids"
keywords:
  - "Type A vs Type B bulk phase diagram"
  - "momentum-resolved RPA"
  - "M1-stripe canted Kondo-SDW"
  - "Z2 gauge-artifact checkerboard"
  - "FFLO absence"
  - "Pfaffian subset-sum oracle"
  - "Jastrow variation after projection"
  - "projection-after-variation reversal"
figures:
  - src: "../../assets/img/gallery/feed/kslsc-bulk-phases-rpa-and-projection.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the Type-B bulk phase diagram in the (|mu|, J_K/K_0) plane with decoupled KSL+BCS, incompressible I4 Kondo insulator, triple points TP1 and TP2, doped 2Ry nematic wedge, and doped 2Rz region destabilized by a period-2 M1-stripe canted Kondo-SDW phase alongside a Brillouin-zone map separating genuine M1/M2 nesting from the proved M3 Z2 gauge artifact and zero FFLO instabilities, and (b) the exact N=4 Type-B Gutzwiller projection reversal where uniform I4 overturns staggered 2Rz by -995.3 mK_0/site (F_ED = 0.000) above the N=2 dimer progression from PAV to Gaussian VAP (wrong AFM bond sign) to single-parameter Jastrow VAP (99.0 percent gap recovery and restored FM bond)"
    caption: "Bulk mean-field landscape versus exact physical projection: (a) in unprojected Type-B $\\mathrm{HS}+\\lambda$ theory, doping beyond the incompressible $I_4$ Kondo insulator opens $2R_y$ nematic and $2R_z$ heavy-Fermi-liquid wedges where full-$16$ momentum-resolved $\\mathrm{RPA}(\\mathbf{q}^*)$ uncovers a genuine gauge-invariant period-$2$ $M_1$-stripe canted Kondo–SDW phase ($-1.830\\,\\mathrm{m}K_0/\\text{site}$, gap $E_{\\min} = 0.0422\\,K_0$), cleanly separated from a proved $\\mathbb{Z}_2$-gauge-artifact $M_3$ checkerboard and zero FFLO instabilities ($0/63$); (b) exact $D_j = +1$ Gutzwiller projection on $N = 4$ reverses modulated-parent victories by $+995.3\\,\\mathrm{m}K_0/\\text{site}$ ($F_{\\mathrm{ED}} = 0.000$), while on the $N = 2$ dimer a single-parameter physical Jastrow factor repairs Gaussian VAP's wrong-sign spin bond and recovers $97.7\\%\\text{–}99.0\\%$ of the energy gap."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 2 of the Kitaev–superconductor bilayer series: contrasting Type A proximity against Type B self-consistent bulk s-wave phase diagrams, presenting a 56-channel momentum-resolved RPA(q*) and 4/8-site supercell stability audit (zero FFLO instabilities across 0/63 cuts, a mesh-converged gauge-invariant M1-stripe canted Kondo–SDW phase in doped 2Rz, and a proved M3 Z2 gauge artifact), and confronting every mean-field phase boundary with exact N=1,2,4,6 D_j=+1 Pfaffian projection, Wick completeness, VAP+Jastrow recovery, and catastrophic modulated-parent projection reversals."
---

Sweeping interlayer Kondo exchange $J_K$ and electronic chemical potential $\mu$ stages a three-way tug-of-war across a Kitaev–superconductor bilayer. At weak coupling, the insulating Kitaev spin liquid and the $s$-wave BCS superconductor coexist essentially unperturbed; at strong coupling, local Kondo singlets dissolve the spin liquid into an incompressible Kondo insulator (`I4`) or, upon strong doping, a heavy-Fermi-liquid metal (`2Rz`); and at intermediate doping, chiral or spatially modulated Kondo states enter the arena.

Yet unprojected Gaussian mean-field theory is a treacherous referee. Because every unpolarized Gaussian trial state sits half inside the unphysical mirror sector ($D_j = -1$), auxiliary energies can crown the wrong competing phase unless **two independent audits** are enforced: a full Brillouin-zone momentum-resolved stability check separating genuine translation breaking from $\mathbb{Z}_2$ gauge artifacts, and an exact physical $D_j = +1$ Gutzwiller projection gate anchored to full-flux exact diagonalization. Throughout the numerical benchmarks below, we measure energies in the ferromagnetic Kitaev Pauli exchange scale $K_0 \equiv |K_{\mathrm{Pauli}}| = |K|/4 = 1$ (canonical spin-$1/2$ $K = -4$) with hopping $t = 1$, using milli-exchange units $\mathrm{m}K_0 \equiv 10^{-3}K_0$ to avoid any confusion with millikelvin.

## 1. Bulk $s$-wave phases: Type A proximity versus Type B self-consistency {#bulk-swave-phases}

Before turning to projection, we establish the converged unprojected $\mathrm{HS}+\lambda$ mean-field baseline (explicitly tagged *conditional mean-field* throughout) across the three relative-sublattice hybridization sectors $\mathbf{Z}_B = \mathbf{Z}_A O_{\mathrm{rel}}$ with $O_{\mathrm{rel}} \in \{\mathbf{1}_4, 2\mathsf{R}^z, 2\mathsf{R}^y\}$ (denoted `I4`, `2Rz`, and `2Ry`).

Around the decoupled state ($\mathbf{Z} = \mathbf{0}$, $u = 1$), the linearized Kondo susceptibility receives contributions from both itinerant matter Majoranas ($\chi_0$) and localized Kitaev bond dimers ($\chi_b$, gapped by $E_{\mathrm{bond}}^*(0) \approx 1.04972\,K_0$ and stiffened at small $\kappa_{\mathrm{Pauli}}$ by the continuum Dirac law $-144|\kappa_{\mathrm{Pauli}}|^3/(\pi K_0^2)$, verified at $L_k = 240$ to $0.027\%$ relative error). Because $\chi_b \gg \chi_0$ generically, turning on $\mathbf{Z}_s \neq \mathbf{0}$ rapidly melts the Kitaev bond amplitude $u$, injecting a large negative bond-feedback shift $-\Delta b_{uv}$ into the KKT Landau quartic coefficient. Condensation is therefore **universally first-order** with broad RPA hysteresis ($0.91\text{–}1.76\,K_0$) and no tricritical point anywhere in the baseline planes. At the reference point ($\kappa_{\mathrm{Pauli}} = 0.15$, $\mu = -0.60$, $\Delta_0 = 0.60$, $L_k = 60$, where Type B's coupling $g_{\mathrm{SC}}$ is calibrated uniquely at $J_K = 0$ to reproduce $\Delta_0$), the first-order condensation thresholds obey a strict six-curve hierarchy below the shared linear spinodal $J_c^{\mathrm{bulk}}$:

$$
\begin{aligned}
J_K^{\mathrm{1st,B+H}}(2.7685) &< J_K^{\mathrm{1st,B}}(2.7882) < J_K^{\mathrm{1st,B,2Rz}}(2.8627) \\
&< J_K^{\mathrm{1st,A}}(2.9682) < J_K^{\mathrm{1st,A,2Rz}}(3.0413) < J_c^{\mathrm{bulk}}(3.5248),
\end{aligned}
$$

where `B+H` includes variational attractive-Hubbard Hartree feedback. Eliminating the Type B condensation penalty $+\Delta_0^2 / g_{\mathrm{SC}}$ turns the quartic Landau coefficient strongly subcritical ($b_{\mathrm{eff}}^{(B)} = -0.700$ vs. $b_{\mathrm{eff}}^{(A)} = +0.017$) and collapses intrinsic superconductivity ($\Delta_{\mathrm{SC}} \equiv 0$, superfluid stiffness $D_s = 0$) inside the condensed `I4` Kondo insulator, whereas Type A proximity retains a weak induced pairing tail $F_{\mathrm{MF}}^{(A)} \propto t^2\Delta_0/J_K^3$. Moreover, because $H_\kappa \propto \kappa u^2$ vanishes identically once Kitaev bonds melt ($u = 0$), all three `I4` lower RPA spinodals (where Kitaev bond revival destabilizes the supercooled Kondo branch, strictly above the constrained $u=0$ saddle-node fold) are identically $\kappa$-independent ($2.3627$, $2.2965$, and $2.1566\,K_0$ for Type A, Type B Cooper, and Type B+H), and pure-Cooper Type B is also $\Delta_0$-independent.

Doping the bilayer in the $(J_K, \mu)$ plane exposes the sharpest divergence between Type A and Type B:

- **Type A ($(J_K, \mu)$):** Remains strictly two-phase (decoupled KSL+BCS versus `I4`), with $J_K^{\mathrm{1st,A}}(\mu)$ bending smoothly upward from $2.9112\,K_0$ ($\mu = 0$) to $3.3638\,K_0$ ($|\mu| = 1.50$).
- **Type B ($(J_K, \mu)$):** Exhibits a **four-phase conditional mean-field topology** meeting at two triple points, $\mathrm{TP}_1 \approx (|\mu| = 1.019, J_K = 2.911)$ and $\mathrm{TP}_2 \approx (|\mu| = 1.119, J_K = 2.956)$. Along the $J_K = 3.20$ doping cut, crossing the `I4` Kondo-insulator band edge ($|\mu| = 1.2029$) drives a continuous Lifshitz bifurcation into a broken-$C_3$ doped `2Ry` nematic wedge ($1.2029 < |\mu| \le 1.426$, which relaxes under unconstrained bond anisotropy into a bond-reversal nematic state with $u_z$ opposite in sign to $u_x, u_y$), followed at $|\mu| \ge 1.430$ by the Kitaev-coherent doped `2Rz` regime ($\Delta_{\mathrm{SC}} \equiv 0$). Within a uniform-scalar $(u, v, v_{\mathrm{NNN}})$ Kitaev ansatz, `2Rz` opens auxiliary BdG chiral topological gaps ($\nu_{\mathrm{BdG}} = +2$ with $\Delta_{\mathrm{qp}} = 0.03484\,K_0$ at $\mu = -1.50$, and $\nu_{\mathrm{BdG}} = +1$ at $\mu = -1.4375$), connecting qualitatively to Kitaev–Kondo chiral superconductivity (Seifert, Meng, and Vojta 2018; Choi et al. 2018). Releasing all $16$ components of $\mathbf{Z}_j$, however, turns uniform `2Rz` into a gapless heavy-Fermi-liquid metal whose Fermi surface immediately invites a finite-$\mathbf{q}$ stability test.

## 2. Momentum-resolved static $\mathrm{RPA}(\mathbf{q}^*)$ and supercells: $M_1$-stripe versus $\mathbb{Z}_2$ gauge artifact {#rpa-and-supercells}

Restricting sc-MFT to a $2$-site primitive cell can hide spontaneous translation-symmetry breaking—whether Fulde–Ferrell–Larkin–Ovchinnikov (FFLO) finite-$\mathbf{q}$ pairing or staggered Kondo–spin-density-wave (SDW) order. We audited the full honeycomb Brillouin zone using a deterministic $56$-channel static Bloch $\mathrm{RPA}(\mathbf{q})$ engine paired with $4$-site (`rect_4` folding $\Gamma + M_3$, `stripe_4` folding $\Gamma + M_1$) and $8$-site (`super_2x2_8` folding $\Gamma + M_{1,2,3}$) supercell KKT solvers. Independent deterministic oracles verify $\Gamma$ finite differences to $\le 2.73\times 10^{-9}$, $M_3$ `rect_4` finite differences to $\le 3.65\times 10^{-10}$, $C_3$ symmetry to $\le 5.55\times 10^{-16}$, inversion $\chi(-\mathbf{q}) = \chi(\mathbf{q})$ to $\le 1.47\times 10^{-14}$, and exact $2 \to 4 \to 8$-site uniform folding parity to $\le 2.22\times 10^{-15}$.

Scanning $63$ parameter points across baseline Kondo sweeps (Type A and Type B), doping cuts ($J_K = 3.20$), and $\kappa_{\mathrm{Pauli}} = 0$ versus $0.15$ resolves translation-symmetry breaking into three crisp verdicts:

1. **Global baseline stability and zero FFLO pairing (`0/63`):** Across all $63$ audited cuts, **not a single finite-$\mathbf{q}$ superconducting pairing (FFLO) instability occurs**: the bare clamped FFLO Stoner eigenvalue stays strictly positive everywhere ($\ge +0.242$ decoupled and $\ge +0.566$ condensed). Neither the gapped decoupled KSL+BCS ground state nor the incompressible `I4` Kondo insulator softens anywhere at $\mathbf{q} \neq \mathbf{0}$. Turning off $\kappa$ produces only a tiny $-3.33\,\mathrm{m}K_0$ ($-0.100\%$ at $L_k = 32$) nesting dip at $\mathbf{q}^* = (\pi/4, 0)$ on the *metastable superheated* decoupled spinodal ($3.331\,K_0 \gg J_K^{\mathrm{1st}}$), completely removed once $\kappa_{\mathrm{Pauli}} = 0.15$.
2. **Genuine, gauge-invariant period-$2$ $M_1$-stripe canted Kondo–SDW instability in Type-B `2Rz`:** Once all $16$ components of $\mathbf{Z}_j$ are released beyond the $5$-parameter `so4_5` subspace (which artificially forces $z_x = z_y = z_z$ even though `2Rz` breaks spin $\mathrm{SO}(3) \to \mathrm{SO}(2)_z$ and splits $z_z = 0.762 \neq z_x = z_y = 0.838$ at $\mu = -1.45$), the uniform $2$-site `2Rz` heavy-Fermi-liquid metal remains locally stable at $\Gamma$ ($+0.0258$) and $M_3$ ($+0.0033$), yet develops a rock-solid, mesh-converged instability at $M_1 = (\pi, 0)$ and $M_2 = (0, \pi)$ ($\lambda_{\min}^{\mathrm{RPA}} = -0.0108 \to -0.00945 \to -0.00915$ across $L_k = 12, 18, 24$ at $\mu = -1.45$). Direct $4$-site `stripe_4` and lifted $8$-site `super_2x2_8` KKT solves converge to machine precision (residual $3.9\times 10^{-16}$, gauge residual $5.0\times 10^{-17}$, $4$-to-$8$ energy parity $1.33\times 10^{-15}$), lowering the energy by **$-1.830\,\mathrm{m}K_0/\text{site}$** at $\mu = -1.45, L_k = 18$ ($-1.792\,\mathrm{m}K_0/\text{site}$ at $L_k = 12$) and **opening a full nesting gap $E_{\min} = 0.0422\,K_0$** ($2E_{\mathrm{gap}} \approx 0.084\,K_0$, compared to gapless $E_{\min} = 0.00015\,K_0$ in uniform `2Rz`). Adjacent zigzag rows lock via $\mathbf{Z}_2 = U_z \mathbf{Z}_0 U_z^T$ ($U_z = 4\mathsf{L}^z\mathsf{R}^z = \operatorname{diag}(1,-1,-1,1)$) and generate strictly **gauge-invariant physical spin order**—alternating in-plane antiferromagnetism superimposed on uniform out-of-plane canting:
   $$
   \begin{aligned}
   \langle\mathbf{S}_{\text{cell }0/1}\rangle &= (\mp 0.0008,\; \mp 0.0374,\; -0.0428), \\
   \langle\mathbf{s}_{\text{cell }0/1}\rangle &= (\mp 0.0015,\; \mp 0.0230,\; -0.0177).
   \end{aligned}
   $$
   Beyond the linear spinodal ($\mu_{\mathrm{spin}} \approx -1.52$), this finite-amplitude $M_1$-stripe branch continues smoothly to $\mu = -1.60$, remaining $-0.717\,\mathrm{m}K_0/\text{site}$ below uniform `2Rz`.
3. **Proved $\mathbb{Z}_2$-gauge-artifact $M_3$ checkerboard:** By contrast, a seemingly period-$2$ checkerboard solution ($\mathbf{Z}_2 = -\mathbf{Z}_0$ to $5.1\times 10^{-10}$) appearing on $4$-site `rect_4` supercells is **not** translation breaking at all. Applying the exact local $\mathbb{Z}_2$ gauge flip $D_{\mathrm{cell}\,1} = -1$ sends $\mathbf{Z}_2 \mapsto +\mathbf{Z}_0$ and reverses inter-cell bonds $(+0.394, +0.453, +0.453) \mapsto (+0.394, -0.453, -0.453)$ while leaving every plaquette flux $W_p = +1$ untouched—proving the checkerboard is a disguised uniform $\Gamma$-point bond-reversed state. Without checking gauge-invariant observables ($\langle\mathbf{S}_j\rangle$, $\langle\mathbf{s}_j\rangle$, spectral gap), parton supercell solvers can easily mistake a $\mathbb{Z}_2$ gauge copy for a new crystal phase.

## 3. Physical gauge-projection gate, Wick completeness, VAP+Jastrow, and modulation reversal {#projection-gate}

Does any unprojected phase ranking—uniform `I4` versus `2Rz`, or the bulk $M_1$-stripe Kondo–SDW condensate—survive exact physical projection $P_G = \prod_{j=1}^N \frac{1}{2}(\mathbf{1} + D_j)$? Five exact finite-lattice theorems anchor the answer:

- **Positive-Casimir physicality and $50\%$ local leakage:** Because $C_j = \hat{\mathbf{R}}_j^2 = \frac{3}{4}P_{-,j}$, a state lies in $\mathcal{H}_{\mathrm{phys}}$ if and only if $\operatorname{Tr}(\rho\sum_j C_j) = 0$. In any even Gaussian state, Wick's theorem enforces $\ell_j = \langle P_{-,j}\rangle = \frac{1}{2} - 2|\mathbf{m}_j|^2 + 2|\mathbf{q}_j|^2$, pinning every unpolarized gauge-neutral state ($\mathbf{m}_j = \mathbf{q}_j = \mathbf{0}$) to exact $50\%$ local parity leakage and excluding every entangled physical spin-liquid or Kondo-singlet state from the unprojected Gaussian manifold.
- **Exact atomic $2\times$ factor and Elitzur selection rule:** On an isolated site ($K = t = 0$), KKT locks $\boldsymbol{\lambda}_A^* = (-2\operatorname{Re}\Delta_0, -2\operatorname{Im}\Delta_0, +2\mu)$ and gives $w = \frac{1}{2}$, $f_{\mathrm{KKT}} = -\frac{3}{4}J_K$, and a threshold $J_K^{\mathrm{KKT}} = \frac{4}{3}E_{\mathrm{SC},0}$ precisely twice the exact physical crossing $\frac{2}{3}E_{\mathrm{SC},0}$, yet $P_+|\Phi_{\mathrm{at}}\rangle/\sqrt{1/2}$ recovers the exact physical singlet ($-\frac{3}{2}J_K$). Simultaneously, Elitzur's rule forces $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$.
- **Cross-locked finite-cluster projection oracles ($N = 1, 2, 4, 6$):** Evaluating the exact physical projection weight via the $2^N$-term real Pfaffian subset sum (Wimmer 2012),
  $$
  w(\Omega) = \operatorname{Tr}(\rho_G P_G) = 2^{-N} \sum_{X \subseteq \{1,\dots,N\}} \operatorname{Pf}\bigl(\Omega_{\gamma_X,\gamma_X}\bigr),
  \qquad
  E_{\mathrm{proj}}(\Omega) = \frac{\operatorname{Tr}(\rho_G P_G H_{\mathrm{ext}} P_G)}{w(\Omega)} \ge E_{\mathrm{ED}},
  $$
  cross-checked against a zero-Pfaffian enlarged-Fock Jordan–Wigner projector ($\dim \le 65{,}536$ for $N \le 4$), bordered complex-Pfaffian amplitudes, and full-flux parity-resolved sparse exact diagonalization ($\dim = 131{,}072$/parity on $N = 6$), locks every weight and energy to $< 10^{-14}$ and $< 10^{-13}$. It certifies three exact $w = 0$ obstructions—the ferromagnetic Heisenberg dimer, the Pedrocchi–Chesi–Loss (2011) $N = 4$ uniform PBC torus, and four incompatible dangling-mode vacua on the $N = 6$ open hexagon—and exposes an exact **$+J_K/2$ inter-flux matrix element** coupling $W_p = +1$ and $W_p = -1$ sectors on $N = 6$ ($< 10^{-15}$), causing fixed-flux approximations to miss $+0.350\,K_0/\text{site}$ at $J_K = 1.5$ and $+2.293\,K_0/\text{site}$ at $J_K = 3.0$ as the true ground state melts $\langle W_p\rangle$ to $2.3\times 10^{-5}$.
- **Full Wick-contraction completeness audit:** Auditing quartic multi-channel pairing functionals against exact $256$-state Jordan–Wigner matrices shows that retaining only Cooper-channel contractions omits **$96.3\%\text{–}99.5\%$** of the normal Hartree and Fock interaction energy across onsite Hubbard, density–density, Heisenberg, and compass couplings; even inside pure Kitaev exchange, keeping only the $(u,v)$ bond channel misses non-$uv$ Wick contractions whenever $\mathbf{Z}_j \neq \mathbf{0}$ (a $+22.18\,\mathrm{m}K_0/\text{site}$ shift on a $2\times 2$ momentum benchmark).

Applying these exact finite-cluster projection oracles to competing unprojected phases reveals **three decisive lessons**:

1. **Fixed-parent PAV reversal, VAP collapse, and Jastrow bond recovery:** Across five $N = 2, 4, 6$ Type A benchmarks, exact projection-after-variation (PAV) reverses the unprojected `I4` versus `2Rz` ordering 5-for-5 (`2Rz` beats `I4` by $16.2\text{–}80.6\,\mathrm{m}K_0/\text{site}$ after $P_G$). Minimizing $E_{\mathrm{proj}}$ directly over Gaussian parents (variation-after-projection, **VAP**) collapses this `I4`–`2Rz` split identically ($< 10^{-8}$ on $N = 2$) via local $\mathrm{SU}(2)_R$ gauge equivalence—yet Gaussian VAP *universally* produces the **wrong (antiferromagnetic) Kitaev spin-bond sign** ($\langle\sigma_0^z\sigma_1^z\rangle_{\mathrm{VAP}} = -0.0564$ vs. ED $+0.2252$ at $J_K = 1.5$; $-0.0174$ vs. ED $+0.1379$ at $J_K = 3.0$). Acting with a **single-parameter non-Gaussian Jastrow spin-bond factor** $e^{\eta\sigma_0^z\sigma_1^z} P_G |\Phi_{\mathrm{VAP}}\rangle$ immediately restores the ferromagnetic sign ($+0.234$ at $J_K = 1.5$, $+0.140$ at $J_K = 3.0$) and recovers **$97.7\%\text{–}99.0\%$** of the remaining dimer energy gap (fidelity $F = 0.999927$ at $J_K = 3.0$; extending to a two-parameter spin+Kondo Jastrow factor achieves $99.0\%\text{–}99.9\%$ on $N = 2$ and $61.7\%\text{–}86.2\%$ on $N = 4$, while exposing $5.5\times\text{–}98\times$ Kondo–Mott breakdown of Gaussian Wick factorization in the physical Yang pair 2-RDM).
2. **Catastrophic exact $N = 4, 6$ projection reversal of modulated parents:** Projecting spatially modulated unprojected winners against uniform parents on $N = 4$ and $N = 6$ clusters produces dramatic inversions:

| Cluster & Regime (Type B, $\kappa_{\mathrm{Pauli}} = 0.15$) | Parent Branch | $e_{\mathrm{unproj}}/K_0$ | $e_{\mathrm{PAV}}/K_0$ | $e_{\mathrm{ED}}/K_0$ | Fidelity $F_{\mathrm{ED}}$ | Projection Outcome |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| $N = 4$, $J_K = 3.2$, $\mu = -1.4$ | `uniform_I4` | $-2.9134$ | **$-4.7846$** | $-5.1646$ | **$0.8289$** | **Wins $P_G$ by $-995.3\,\mathrm{m}K_0/\text{site}$** |
| $N = 4$, $J_K = 3.2$, $\mu = -1.4$ | `staggered_kondo_2Rz` | **$-3.2256$** | $-3.7893$ | $-5.1646$ | $0.0000$ | Wins unproj. ($-312.2\,\mathrm{m}K_0$), collapses under $P_G$ |
| $N = 6$, $J_K = 3.2$, $\mu = -1.4$ | `uniform_I4` | **$-2.6061$** | **$-4.8191$** | $-4.9835$ | **$0.8995$** | **Wins $P_G$ by $-377.5\,\mathrm{m}K_0/\text{site}$** |
| $N = 6$, $J_K = 3.2$, $\mu = -1.4$ | `staggered_kondo_2Rz` | $-2.5904$ | $-4.4417$ | $-4.9835$ | $0.0000$ | Modulated parent collapses to $F_{\mathrm{ED}} = 0$ |

3. **Six quantitative physical promotion criteria:** Together, these discoveries define six non-negotiable requirements for upgrading any bilayer result from conditional mean-field to certified physical truth: (1) explicit positive projection weight $w > 10^{-14}$; (2) direct evaluation of full-flux $H_{\mathrm{phys}}$ rather than truncated HS scores or fixed-$W_p$ approximations; (3) treating fixed-parent PAV strictly as an upper-bound diagnostic; (4) mandatory multi-start VAP over all competing basins for energetic ordering; (5) beyond-Gaussian Jastrow spin-bond checks for magnetic correlators; and (6) direct opposite-parity physical Lehmann spectroscopy rather than projecting single auxiliary Bogoliubons.

The honest scientific verdict is therefore crystal clear: while the period-$2$ $M_1$-stripe canted Kondo–SDW state is a completely verified, mesh-converged, gauge-invariant ground state of unconstrained $8N$ unprojected mean-field theory, its **thermodynamic survival after exact $D_j = +1$ physical projection remains an open conjecture** requiring large-scale VAP+Jastrow variational Monte Carlo or multi-leg DMRG.

| Result | Epistemic Status | Verification Anchor |
| --- | --- | --- |
| Exact $N = 1, 2, 4, 6$ Pfaffian/Fock/ED projection, $+J_K/2$ inter-flux mixing, and $96\%\text{–}99.5\%$ Cooper-only Wick omission | Proved finite-cluster exact theorems & oracles | $< 10^{-14}$ weights, $< 10^{-13}$ energies, $256$-dim CAR checks |
| $N = 2$ VAP collapse & $97.7\%\text{–}99.0\%$ Jastrow recovery; $N = 4, 6$ modulated-parent reversal ($+377.5$ to $+995.3\,\mathrm{m}K_0/\text{site}$) | Exact finite-cluster variational bounds & ED | Exact Pfaffian subset-sum + full-flux sparse ED |
| Type A vs. Type B bulk phase maps, `0/63` FFLO absence, $M_3$ gauge artifact, and $M_1$-stripe canted Kondo–SDW (`-1.830 mK_0/site`) | Conditional unprojected Gaussian sc-MFT | $L_k = 12\text{–}240$ convergence, FD RPA oracles $\le 2.7\times 10^{-9}$, folding $\le 2.2\times 10^{-15}$ |
| Thermodynamic survival of bulk $M_1$-stripe SDW or chiral `2Rz` after exact $D_j = +1$ projection | Open beyond-MF conjecture | Awaits physical VAP+Jastrow VMC or multi-leg cylinder DMRG |

Having established how bulk phases behave and where projection guards them, Part 3 turns from translationally invariant crystals to localized topological defects: visons, vortices, discrete topological winding, and lattice flux probes.

## References

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Physical solutions of the Kitaev honeycomb model*, Phys. Rev. B **84**, 165414.
- Wimmer, M. (2012), *Algorithm 923: Efficient numerical computation of the Pfaffian for dense and banded skew-symmetric matrices*, ACM Trans. Math. Softw. **38**, 30.
- Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Fractionalized Fermi liquids and exotic superconductivity in the Kitaev–Kondo lattice*, Phys. Rev. B **97**, 085118.
- Choi, W., Klein, P. W., Rosch, A., and Kim, Y. B. (2018), *Topological superconductivity in the Kondo–Kitaev model*, Phys. Rev. B **98**, 155123.
- Kishony, G. and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.
- Yang, C. N. (1962), *Concept of off-diagonal long-range order and the quantum phases of liquid He and of superconductors*, Rev. Mod. Phys. **34**, 694–704.

---

**Series navigation:** [Part 1: Formalism, Pairing & Klein-Four](./kslsc-part1-kondo-bilayer-formalism-and-pairing.html) · **Part 2 (this post)** · [Part 3: Vison–Vortex Conversion & Winding](./kslsc-part3-vison-vortex-conversion-and-winding.html) · [Part 4: Vison Trapping & Finite-T Thermodynamics](./kslsc-part4-vison-trapping-and-finite-temperature.html) · *Companion series:* [Majorana sc-MFT Part 6: Klein Duality, RPA & Multi-Cell Phases](./kmf-foundations-part6-symmetry-rpa-and-multicell.html).
