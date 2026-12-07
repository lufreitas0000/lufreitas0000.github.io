---
id: "qsl-sc-seminar-08-spin32-qsl-sc-edge-modes-and-vortices"
title: "Quadrupolar Spin-3/2 QSL--SC: Edge Modes, See-Saw Ultra-Locality, and Vortex Wetting"
subtitle: "Unconditional static vison conservation, half-plane gauge duality, matched-gap chirality reversals, Fano ultra-locality, and continuum vortex cores"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 128
visible: false
kind: "note"
domain: "qsl"
evidence_status: "verified-note"
prerequisites: "Spin-3/2 quadrupolar bilayer integrability, Bogoliubov-de Gennes vortex physics, and skew-symmetric core mixing."
conventions: "Natural units $\hbar = k_B = 1$; conserved bond fluxes $\hat{u}_{\langle jl\rangle_\gamma} = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$ and octupolar stitch $\hat{v}_j(\varphi_j) = -\mathrm{i}\tilde{\zeta}_j(\varphi_j)\theta_j^z$."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "vortices"
  - "effective-field-theory"
  - "edge-modes"
keywords:
  - "see-saw ultra-locality"
  - "Fano antiresonance"
  - "core-Kondo wetting"
  - "gauge duality"
  - "antichiral edge states"
summary: "Synthesis of defect, boundary, and continuum-vortex physics in spin-3/2 quadrupolar-octupolar bilayers, highlighting exact $\omega=0$ Fano ultra-locality, Löwdin orthogonalization bounds, and open boundary/BdG frontiers."
---
## Executive Summary & Epistemic Scope

How does coupling an insulating $j_{\mathrm{eff}} = 3/2$ quadrupolar quantum spin liquid (QSL) to a superconductor (SC) govern boundary transport and vortex-vison defect binding? Across exact lattice integrability (`Regimes A, B, C`) and our hybrid Continuum-SC + Discrete-Honeycomb-QSL architecture (`M3.0`, `M3.1`), five structural results anchor the defect and boundary physics:

1. **Unconditional Static Vison Conservation (`[PROVED]`, `[EXACT ORACLE]`):** Because the octupolar Kondo channel $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$ carries zero bond-flux Majoranas $\eta_j^\gamma$, $[H_{\mathrm{tot}}, \hat{u}_{\langle jl\rangle_\gamma}] = 0$ holds identically for arbitrary superconducting order-parameter textures, including discrete $\mathbb{Z}_2$ $\pi$-flux vortices (`Regime A`), variational Kondo-angle domain walls (`Regime B`), and smooth continuous Abrikosov $\mathrm{U}(1)$ vortices (`Regime C` and Continuum-SC).
2. **Boundary Edge Modes Status (`[LITERATURE]` vs. `[OPEN / CONJECTURE]`):** Chiral Majorana edge modes in the gapped uniform $\mathrm{F}$ sector ($|C| = 1$) and **antichiral edge modes** coexisting with Bogoliubov Fermi pockets in the staggered $\mathrm{AF}$ sector are established in de Farias et al. (PRB 102, 075110, 2020). While the quadrupolar spin-$3/2$ bilayer model has verified all bulk $6\times 6$ Chern numbers ($C = \pm 1$) and Bogoliubov Fermi pockets, it has **not yet run a standalone strip/ribbon edge simulation**, so open-boundary ribbon spectra and edge-vortex hybridization remain explicitly open.
3. **Lattice Gauge Duality, Double Cancellation, and Matched-Gap Chirality Reversal (`[PROVED]`, `[EXACT ORACLE]`):** In `Regime A`, an exact half-plane $\mathbb{Z}_2$ gauge duality equates isolated vison and vortex string tensions ($\sigma_{(1,0)} = \sigma_{(0,1)} > 0$) while co-centered $(1,1)$ composites cancel the Higgs seam ($\sigma_{(1,1)} \equiv 0$), erase the $2.70\times$ real-space waveguide bridge, and restore the exact 2D Dirac decay law within $0.3\text{--}0.8\%$. In the discrete sign-cut pilot, reversing the electronic chirality at **fixed bulk Chern number $C = +1$ and matched gap `0.13935 K`** flips the defect interaction from repulsive (`+0.01698 K`) to attractive (`-0.004125 K`) at $\varphi = 0$, and reverses both choices at $\varphi = \pi/2$---proving that bulk $(C, \Delta_{\mathrm{gap}})$ alone do not fix the defect interaction sign.
4. **Exact $\omega = 0$ See-Saw Ultra-Locality vs. Retarded Anisotropy (`[PROVED]`, `[EXACT ORACLE]`):** Whenever the flat $\theta^x$ sector has zero direct hopping ($\kappa = 0$), an exact Fano antiresonance ($G_{\theta^y}(\mathrm{i}0) \equiv 0$) collapses the static spin-liquid propagator $G_{\theta^x}(\mathrm{i}0) = +\lambda^{-2} H_y[\hat{u}]$ strictly onto nearest-neighbor bonds (`|G(R >= 2, i0)| < 1e-13`), in stark contrast to the retarded near-gap $\Gamma$-point anisotropy $\xi_y/\xi_x = \sqrt{3 r_z/(r_z + 2)}$ ($r_z = K_z/K$).
5. **Certified Dec 6 Track A v2 Continuum-Vortex Results (`[PERTURBATIVE O(J_K^2)]`, `W5 Red APPROVE`):** Benchmarking against matched $n = 0$ collective uniform-bulk patches and Löwdin $S^{-1/2}$ orthogonalization refutes earlier wide-$r_0$ "core odd-$\omega$ pairing" claims and establishes a two-sided selective core-Kondo wetting window $r_0 \in [0.45, 0.75]\,a_{\mathrm{QSL}}$, horizontal NN $z$-dimer compression ($y/x = 0.855$ vs. $\Gamma$-EFT $1.302$), `36/36` strict bare $\mathcal{O}(J_K^2)$ vison repulsion, and `36/36` bond-locked `EFT-3` BIC dominance---leaving non-perturbative $(1,1)$ Bogoliubov-de Gennes binding queued in open Track B (`[OPEN / CONJECTURE]`).

Throughout, we preserve explicit epistemic tags: `[PROVED]`, `[EXACT ORACLE]`, `[EXACT ED]`, `[PERTURBATIVE O(J_K^2)]`, `[LITERATURE]`, and `[OPEN / CONJECTURE]`. As in Document 07, `Class I` (spin-$1/2$ dipolar bilayer), `Class II-A` (static-$\hat{u}$ quartic Kondo models with finite $J_c > 0$, including our hybrid Continuum-SC model), and `Class II` / `Class II-B` (integrable $j_{\mathrm{eff}} = 3/2$ de Farias bilayer with conserved $\hat{v}_j$) are **internal project taxonomy labels**.

---

## 1. Canonical Basis and Unconditional Static Vison Conservation

### 1.1 Canonical $\mathrm{Cl}(6)$ Variables and Conserved $\hat{v}_j$ Recap (`[LITERATURE]`, `[PROVED]`)

Each honeycomb spin-$3/2$ site $j$ carries six Majorana operators $(\eta_j^x, \eta_j^y, \eta_j^z, \theta_j^x, \theta_j^y, \theta_j^z)$ generating $\mathrm{Cl}(6)$ with local physical-subspace gauge constraint $D_j \equiv +\mathrm{i}\eta_j^x\eta_j^y\eta_j^z\theta_j^x\theta_j^y\theta_j^z = +1$ (`conventions-v1.0`). The conduction superconductor is mapped via the Balian-Werthamer spinor $\Psi_j = (\psi_{j\uparrow}, \psi_{j\downarrow}, -\psi_{j\downarrow}^\dagger, \psi_{j\uparrow}^\dagger)^T$ onto four Majoranas $(\zeta_j^1, \zeta_j^2, \zeta_j^3, \zeta_j^4)$, with $(\zeta_j^3, \zeta_j^4)$ gapped at $|t'| \gg K, \lambda, J_K$ in the de Farias host. At local Kondo angle $\varphi_j \in [0, 2\pi)$, the rotated conduction pair
$$
\tilde{\zeta}_j(\varphi_j) \equiv \cos\varphi_j\,\zeta_j^1 + \sin\varphi_j\,\zeta_j^2, \qquad
\chi_j^0(\varphi_j) \equiv -\sin\varphi_j\,\zeta_j^1 + \cos\varphi_j\,\zeta_j^2
$$
defines the conserved single-site octupolar Kondo link $\hat{v}_j(\varphi_j) = -\mathrm{i}\tilde{\zeta}_j(\varphi_j)\theta_j^z = \pm 1$ (reducing in discrete $\mu_j \in \{1, 2\}$ notation to $\varphi_j = 0 \iff \mu_j = 1$ with $\tilde{\zeta}_j = \zeta_j^1$, $\chi_j^0 = \zeta_j^2$, and $\varphi_j = \pi/2 \iff \mu_j = 2$ with $\tilde{\zeta}_j = \zeta_j^2$, $\chi_j^0 = -\zeta_j^1$).

### 1.2 Unconditional Vison Conservation Across Continuous Abrikosov Vortices (`[PROVED]`, `[EXACT ORACLE]`)

In the octupolar Kondo interaction $H_K = J_K\sum_j (-\mathrm{i}\zeta_j^1\zeta_j^2) T_j^{xyz}$ (or its $\mathrm{U}(1)$-invariant continuum counterpart $H_K^{\mathrm{phys}} = J_K\sum_j (\psi_j^\dagger\sigma^y\psi_j) T_j^{xyz}$), the spin-liquid factor $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$ depends exclusively on $(\theta_j^x, \theta_j^z)$ and contains **zero** gauge Majoranas $\eta_j^\gamma$. Meanwhile, any conduction-layer Hamiltonian $H_{\mathrm{SC}}[\Delta(\mathbf{r}), \mathbf{A}(\mathbf{r})]$ acts strictly within the electronic Hilbert space. Consequently (`[PROVED]`, verified to `< 1e-13` on $1024\text{D}$ Clifford matrices across all $s \in [0, 1]$):
$$
\bigl[H_{\mathrm{tot}},\, \hat{u}_{\langle jl\rangle_\gamma}\bigr] \equiv 0, \qquad
\bigl[H_{\mathrm{tot}},\, D_j\bigr] \equiv 0 \qquad \forall\, \langle jl\rangle_\gamma,\; j \in \Lambda,
$$
where $\hat{u}_{\langle jl\rangle_\gamma} = -\mathrm{i}\eta_j^\gamma\eta_l^\gamma$. This exact static vison conservation survives **unconditionally** under arbitrary $\mathbb{Z}_2$ $\pi$-flux cuts (`Regime A`), arbitrary Kondo-angle domain walls (`Regime B`), smooth $\mathrm{U}(1)$ Abrikosov phase windings $\Delta(\mathbf{r}) = |\Delta(r)|\mathrm{e}^{\mathrm{i}\phi(\mathbf{r})}$ with minimal-coupling Peierls fields $\mathbf{A}(\mathbf{r})$ (`Regime C`), and dispersive Continuum-SC vortices (`M3.0`/`M3.1`).

By contrast, conservation of the Kondo stitch $\hat{v}_j(\varphi_j)$ separates sharply across regimes (`CONVENTIONS.md`, `m2_3_exp5_exp6_detuned_hc_and_regime_c.md`):

- **Regime A ($\alpha_j \in \{0, \pi\}$, $\sin\alpha_j = 0$):** Both $\hat{u}_{\langle jl\rangle_\gamma}$ and $\hat{v}_j$ remain strictly conserved; the Exact Isometric Projection Theorem ($Q_{u,v}\mathcal{P}Q_{u,v} = 2^{-2N}Q_{u,v}$) holds with zero annihilated BdG states.
- **Regime B (variational $\varphi_j$):** Arbitrary spatial textures $\varphi_j$ remain strictly exact in $H_s + H_c + H_K$ and are studied variationally under projected $\delta H_c$.
- **Regime C (smooth $\mathrm{U}(1)$ winding, $\sin\phi(\mathbf{r}) \neq 0$):** Because $-\mathrm{i}\zeta_j^1\zeta_j^2 = \frac{1}{2}\Psi_j^\dagger(\sigma^y - \rho^y)\Psi_j$ contains the charge-$2e$ pairing component $-\rho^y$, smooth phase winding rotates $(\zeta_j^{1,2}) \leftrightarrow (\zeta_j^{3,4})$ by $\sin\phi(\mathbf{r})$, breaking $[H, \hat{v}_j] = 0$ everywhere away from $\phi \in \{0,\pi\}$. Literal projected Eq. (25) ($H_K^{\mathrm{proj}}$) suffers an unphysical $\mathcal{O}(1)$ plateau (`151.8%` binding distortion and zero MZM gap collapse at $L = 10$); restoring the $\mathrm{U}(1)$-invariant coupling $H_K^{\mathrm{phys}} \propto \psi_j^\dagger\sigma^y\psi_j$ eliminates that global distortion (`Exp-6`, `16,384D` ED and `26/26` `L = 10` ODA runs converged $\le 9.91\times 10^{-8}$). Crucially, restoring exact gauge-covariant NNN superflow on $t'_{\mathrm{sc}}$ amplifies core shifts by $10.6\text{--}18.4\times$ over the gauge-neutral ($\delta\phi_{\mathrm{NNN}} = 0$) toy limit, proving that **smooth core radius $\xi_0 \gg d_{\mathrm{NNN}}$** (not $|t'| \to \infty$ at fixed $\xi_0$) is the true physical small parameter ($\propto \xi_0^{-3.29}$, $n_{\mathrm{eff}}$ $\Delta\mathrm{BIC} = +18.82$, $\Delta\mathrm{AICc} = +18.92$; $8.4\%$ binding shift at $\xi_0 = 4.0$ with $(1,1)$ binding preserved across all `26/26` runs).

---

## 2. Boundary Edge Modes: Literature Status vs. Repository Verification

### 2.1 Chiral ($\mathrm{F}$) vs. Antichiral ($\mathrm{AF}$) Edge Modes (`[LITERATURE]`)

In Section V and Figs. 7--8 of de Farias et al. (PRB 102, 075110, 2020) (`[LITERATURE]`), projecting $\delta H_c$ onto fixed $\hat{v}_j = +1$ predicts a striking boundary dichotomy on open-boundary honeycomb ribbons:

- **Uniform $\mathrm{F}$ Phase (Chiral Edge Modes):** Because the NNN Haldane mass $m_w(\mathbf{k}) = 2\delta w'\sum_{\gamma=1}^3\sin(\mathbf{k}\cdot\boldsymbol{\delta}_\gamma)$ enters with opposite sublattice signs $(+m_w, -m_w)$, it opens a full bulk gap with quantized Chern number $|C| = 1$, supporting one topologically protected **chiral Majorana edge mode** per boundary (net chiral central charge $c_- = \pm 1/2$ in the fixed-$\hat{u}$ Majorana sector).
- **Staggered $\mathrm{AF}$ Phase (Antichiral Edge Modes + BFS):** Because the $\mathrm{AF}$ projection ($\varphi_{j\in A} = 0, \varphi_{j\in B} = \pi/2$) flips the mass sign on sublattice $B$, $m_w(\mathbf{k})$ enters with equal signs $(+m_w, +m_w)$ on both sublattices, shifting the $\mathbf{K}$ and $\mathbf{K}'$ Dirac cones oppositely in energy. On a strip geometry, this produces **antichiral edge modes**---boundary modes propagating in the *same* direction along both parallel edges, balanced in net current by counter-propagating bulk Bogoliubov Fermi surface (BFS) quasiparticles.

### 2.2 Explicit Repository Verification Boundary (`[EXACT ORACLE]` Bulk vs. `[OPEN / CONJECTURE]` Ribbons)

To keep epistemic boundaries unambiguous: the quadrupolar spin-$3/2$ bilayer model has independently certified the bulk $6\times 6$ Bloch dispersions, Fukui-Hatsugai-Suzuki Chern numbers ($C = \pm 1$ across `168` exact $\kappa > 0$ points and `36` projected $\mathrm{F}$ points to $< 10^{-8}$), and `AF` BFS pocket fractions (`36` projected $\mathrm{AF}$ points) (`[EXACT ORACLE]`). However, **the quadrupolar spin-$3/2$ bilayer model has not yet executed a standalone strip or ribbon open-boundary simulation**. Therefore:

- The existence of chiral ($\mathrm{F}$) and antichiral ($\mathrm{AF}$) edge modes is carried strictly as `[LITERATURE]` from de Farias et al. (2020), anchored indirectly via bulk-boundary correspondence for the verified $|C| = 1$ $\mathrm{F}$ phase.
- Quantitative open-boundary ribbon dispersions, edge-state decay lengths, edge-vortex hybridization, and edge thermal Hall transport remain `[OPEN / CONJECTURE]` in the project codebase.

---

## 3. Odd-Dimensional Core Matrix $A$, Schur Complement, and Hexagon-Center Geometry

### 3.1 Universal Algebraic Core Mixing: Matrix $A$ and Schur Complement (`[PROVED]`)

Consider coupling one isolated, neutral vison-bound Majorana zero mode $\gamma_v$ ($\gamma_v^\dagger = \gamma_v, \gamma_v^2 = 1$) to $N$ gapped Caroli-de Gennes-Matricon (CdGM) superconducting core Bogoliubov doublets at positive energies $0 < \epsilon_0 < \epsilon_1 < \dots < \epsilon_{N-1}$ (`the core-coupling analysis`, Chapter 2). Decomposing each complex core fermion $d_n = \frac{1}{2}(\eta_{n,1} + \mathrm{i}\eta_{n,2})$ into real Majoranas $(\eta_{n,1}, \eta_{n,2})$ yields an **odd-dimensional** $(2N+1)\times(2N+1)$ real skew-symmetric matrix $A = -A^T$ ($H = \frac{\mathrm{i}}{4}\Gamma^T A\Gamma$):

- **Minimal $3\times 3$ Case ($\Gamma = (\gamma_v, \eta_1, \eta_2)^T$):**
  $$
  A = \begin{pmatrix} 0 & a & b \\ -a & 0 & \epsilon \\ -b & -\epsilon & 0 \end{pmatrix}, \qquad
  \det(\lambda\mathbb{I}_3 - \mathrm{i}A) = \lambda\bigl[\lambda^2 - (\epsilon^2 + a^2 + b^2)\bigr] = 0.
  $$
  To all orders in $(a, b)$, one exact zero mode survives, $\mathbf{z}_0 = (\epsilon, -b, a)^T / \sqrt{\epsilon^2 + a^2 + b^2}$, repelling the ordinary CdGM doublet to $\Omega = \sqrt{\epsilon^2 + a^2 + b^2}$, lowering the core vacuum energy by $\delta E_{\mathrm{core}} = -\frac{1}{2}(\Omega - \epsilon) < 0$, and borrowing electronic Majorana weight $w_{\mathrm{core}} = (a^2 + b^2)/(\epsilon^2 + a^2 + b^2)$ with strictly equal particle and hole halves $w_p = w_h = \frac{1}{2}w_{\mathrm{core}}$.
- **All-Orders $(2N+1)$-Mode Schur Complement:** For $\Gamma = (\gamma_v, \eta_{0,1}, \eta_{0,2}, \dots, \eta_{N-1,1}, \eta_{N-1,2})^T$ with coupling vector $\mathbf{v} = (a_0, b_0, \dots, a_{N-1}, b_{N-1})^T \in \mathbb{R}^{2N}$ and invertible $2N\times 2N$ block $A_{\mathrm{SC}} = \bigoplus_{n=0}^{N-1} \begin{pmatrix} 0 & \epsilon_n \\ -\epsilon_n & 0 \end{pmatrix}$, Jacobi's identity enforces $\det A \equiv 0$. Solving $A\mathbf{z}_0 = \mathbf{0}$ via the Schur complement gives $\mathbf{z}_{0,\mathrm{SC}} = z_{0,0}\,A_{\mathrm{SC}}^{-1}\mathbf{v}$; the first-row consistency condition $\mathbf{v}^T A_{\mathrm{SC}}^{-1}\mathbf{v} = 0$ holds **identically** because $A_{\mathrm{SC}}^{-1}$ is skew-symmetric! Hence:
  $$
  \mathbf{z}_0 = \frac{1}{\sqrt{1 + \sum_{n=0}^{N-1}(a_n^2+b_n^2)/\epsilon_n^2}}
  \begin{pmatrix} 1 \\ A_{\mathrm{SC}}^{-1}\mathbf{v} \end{pmatrix}, \qquad
  w_{\mathrm{core}}^{(N)} = \frac{\sum_{n=0}^{N-1}(a_n^2+b_n^2)/\epsilon_n^2}{1 + \sum_{n=0}^{N-1}(a_n^2+b_n^2)/\epsilon_n^2}.
  $$
  Because $\epsilon_n = (n + 1/2)\omega_0$ gives $1/\epsilon_n^2 \propto 1, 1/9, 1/25, \dots$, the lowest $n = 0$ CdGM doublet captures $\sim 90\%$ of the subgap sum. In contrast, a spinless chiral $p+ip$ vortex brings its own MZM, giving an *even*-dimensional $2\times 2$ block that splits both zero modes to $\pm|m|$.

### 3.2 Double Superselection Barrier, Hexagon-Center Ring Sum, and the Lehmann Filter (`[PROVED]`)

A bare bilinear $\mathrm{i}\gamma_v(a\eta_1 + b\eta_2)$ is microscopically forbidden because $\gamma_v$ carries $\mathbb{Z}_2$ gauge charge ($D_j = -1$) and even electron parity, whereas $(\eta_1, \eta_2)$ carry trivial $\mathbb{Z}_2$ gauge charge and odd electron parity $(-1)^{N_e}$. In `Class II-B` (`Regimes A & B`), locking conserved $\hat{v}_j = +1$ builds this bridge at $J_K = 0^+$ without mean-field error (`[PROVED]`), whereas in `Class I` and `Class II-A` it requires condensing a local hybridization field above $J_c^{\mathrm{core}}$.

Geometrically, although the vison flux $W_{p_0} = -1$ threads the **empty hexagon center $\mathbf{R}_{p_0}$** (devoid of spins), the vison MZM $\gamma_v = \sum_j u_j^{\mathrm{MZM}}\theta_j$ lives on the **six surrounding honeycomb vertices** at $|\mathbf{R}_j - \mathbf{R}_{p_0}| = a_{\mathrm{QSL}}$, which coincide with the annular ring maximum of the $l = -1/2$ CdGM core mode. In the co-centered $(1,1)$ composite, the vison's $\pi$ branch-cut holonomy cancels the superconducting half-flux monodromy, allowing all six vertices to interfere constructively in $(a, b)$. Finally, the **Lehmann filter** separates auxiliary weight $w_{\mathrm{core}}$ from physical STM tunneling conductance $A_\sigma(\mathbf{r}, \omega)$ between opposite-parity eigenstates in $\mathcal{P}\mathcal{H}$: an ordinary $(0,1)$ vortex already hosts finite-energy CdGM peaks near $\pm\epsilon_0$, so $(1,1)$ detection requires isolating excess zero-bias weight above the matched bare $(0,1)$ control.

---

## 4. Lattice Flux-Vortex Physics: Regimes A, B, C and Matched-Gap Chirality Reversal

### 4.1 Regime A Exact Half-Plane Gauge Duality and $(1,1)$ Double Cancellation (`m2_1`, `[PROVED]`, `[EXACT ORACLE]`)

In `Regime A`, once $\hat{v}_j = +1$ is locked uniformly and electronic hopping $\delta H_c$ breaks local $\chi$-parity, the spin-liquid $\mathbb{Z}_2$ gauge field is **Higgsed**. Under a local $\mathbb{Z}_2$ gauge transformation $\eta_j = \pm 1$, $\hat{u}_{\langle jl\rangle} \to \eta_j\eta_l\hat{u}_{\langle jl\rangle}$ and $\hat{v}_j \to \eta_j\hat{v}_j$. Away from defect endpoints, a simultaneous half-plane gauge transformation on both layers maps an isolated $(1,0)$ vison string ($\hat{u} = -1, s^{\mathrm{SC}} = +1$) identically onto an isolated $(0,1)$ superconducting $\pi$-flux vortex string ($\hat{u} = +1, s^{\mathrm{SC}} = -1$), enforcing the **exact infinite-string gauge duality**:
$$
\sigma_{(1,0)} = \sigma_{(0,1)} > 0, \qquad \sigma_{(1,1)} \equiv 0.
$$
By contrast, pure bottom-layer `Route 2` ($\kappa$) is manifestly $\mathbb{Z}_2$ gauge-covariant and remains deconfined ($\sigma \equiv 0$), while unstabilized $\mathrm{AF}$ ($\delta t = 0$) exhibits a negative string tension $\sigma_{\mathrm{AF}} = -0.00105\,K/a$ ($\lambda = 0.75, \delta w' = 0.08$) signaling a long-wavelength vison-stripe instability above $R_c \approx 155$.

`Exp-2` ($L = \infty$ Woodbury `nk = 240`, dense BdG + bordered Pfaffian `L = 18..30`, and sparse Lanczos `L = 60, 100`) establishes four quantitative `Regime A` discoveries (`m2_1_exp2_regime_a_composites_synthesis.md`):

1. **String Tension Cancellation & Monotonic Binding (`the corresponding hypothesis check`):** At Slice 1 ($\varphi = \pi/2$ chiral $\mathrm{F}$, $\lambda = 0.75, \delta w = 0.04, \delta w' = 0.08$), $\sigma_{(1,0)} = +0.013002\,K/a$ ($n_{\mathrm{eff}}$-adjusted $\Delta\mathrm{BIC}_{\mathrm{lin}>\log} = +14.8$) matches $\sigma_{(0,1)} = +0.012907\,K/a$ ($n_{\mathrm{eff}}$ $\Delta\mathrm{BIC} = +92.7$), while co-centered $(1,1)$ cancels $99.6\%$ of the tension ($\sigma_{(1,1)} = +0.000048\,K/a$; $99.97\text{--}99.98\%$ on Slices 2--3, and also canceling cleanly in gapless $\mathrm{AF}+$ BFS Slice 5). Pulling $(1,0)$ and $(0,1)$ apart produces a strictly monotonic unbinding potential $V_{(1,0)-(0,1)}(d) > 0$ matching $\sigma_{(0,1)}$ to $0.09\%$.
2. **Kinetic Flux Selection & Closed-Island Parity Cusps (`W2`):** Because $98\%$ of $v_F$ comes from the QSL ($K W_{\mathrm{QSL}} = 0.640 \gg |\delta w| W_{\mathrm{el}} = 0.0144$), a bare $(0,1)$ vortex leaves the dominant kinetic channel flux-free, carrying **zero** mid-gap MZM ($\epsilon_1 \in [0.2864, 0.2909]\,K$) and `0` parity flips. Conversely, $(1,1)$ composites bind an unpaired MZM whose hybridization flips locked electron parity $\Pi_{12}$ `6--10` times, creating closed-island energy cusps up to `0.177 K` (`0.206 K` in `(1,0)`) that vanish exponentially for $R \gg \xi_K$.
3. **Double Cancellation & Waveguide Erasure (`W1`, `L = 60, 100`):** Isolated $(1,0)$ visons stretch $\xi_{\mathrm{2D}}/a$ by $+10.3\%\text{--}23.9\%$ above the exact $6\times 6$ Bloch Dirac coherence length $\xi_{\mathrm{Bloch}}/a$ because the Higgs string creates a $2.70\times$ real-space waveguide bridge (`inside/outside = 3.931` vs. Route 2's `1.455`). Co-centered $(1,1)$ erases the bridge completely (`1.487`, `1.02x` Route 2, midpoint density drops $2.49\times$) and collapses $\xi_{\mathrm{2D}}/a$ straight onto $\xi_{\mathrm{Bloch}}/a$ within **$0.3\%\text{--}0.8\%$** (`3.7210 [3.6799, 3.7550]` vs. `3.6902` at Slice 1; `2.5742 [2.5510, 2.5981]` vs. `2.5654` at Slice 2; `2.3827 [2.3578, 2.4084]` vs. `2.3716` at Slice 3).

### 4.2 Discrete Sign-Cut Matched-Gap Relative-Chirality Sign Reversal (`05-run-results.md` Panel D & `02-project-review.md`)

In the seminar discrete sign-cut pilot (`05-run-results.md` Panel D, the benchmark dataset, the benchmark dataset), two vison fluxes and two electronic $\pi$ sign cuts are inserted at matched separation and holonomy in the $6N$ quadratic block at $\lambda/K = 0.75, J_K/K = 1.0, \delta w/K = 0.01$ on $L = 8, 10, 12, 14$:

| Kondo Angle $\varphi$ | Case ($L = 14$, aligned defects) | $\kappa / K$ | $\delta w' / K$ | Chern $C$ | Sampled Gap (`Fig. 7`, $96\times 96$) | $E_{\mathrm{int}}$ (`Eq. 8`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| $\varphi = 0$ | Baseline chiral $\mathrm{F}$ | `+0.10` | `+0.02` | `+1` | `0.13934978 K` | **`+0.01698 K`** (repulsive) |
| $\varphi = 0$ | Reversed $\delta w'$ (fixed $\kappa$) | `+0.10` | `-0.02` | `+1` | `0.18027 K` | **`-0.00600 K`** (attractive) |
| $\varphi = 0$ | **Matched-gap** reversed $\delta w'$ | `0.07352466` | `-0.02` | `+1` | **`0.13934978 K`** | **`-0.004125 K`** (attractive) |
| $\varphi = \pi/2$ | Reference $\delta w' = +0.02$ | `+0.10` | `+0.02` | `+1` | `0.180273 K` | **`-0.01583 K`** (attractive) |
| $\varphi = \pi/2$ | **Matched-gap** $\delta w' = -0.02$ | tuned | `-0.02` | `+1` | `0.180273 K` | **`+0.00643 K`** (repulsive) |

Both the decoupled control ($J_K = 0$) and inactive-cut control ($\delta w = \delta w' = 0$) give zero interaction to machine precision, while joint chiral reversal $(\kappa, \delta w') \mapsto (-\kappa, -\delta w')$ maps real skew kernels $A \mapsto -SAS$ (preserving vacuum energies identically). Crucially, replaying the matched-gap comparison at the $\delta w > 0$-stabilized angle $\varphi = \pi/2$ (`02-project-review.md`, `48`-row recheck) **also yields opposite interaction signs at matched $C = +1$ and matched gap (`0.180273 K`), with the attractive and repulsive choices reversed**. Bulk Chern number and bulk gap alone therefore leave the defect interaction sign undetermined unless relative interlayer chirality and Kondo angle are specified.

### 4.3 Regime B Kondo-Wall Crossing, Zero-Magnetization Core Probes, and Class I/II-B Triad (`m2_2`, `m2_3`)

Allowing every site's Kondo angle $\varphi_j \in [0, 2\pi)$ to relax freely (`Regime B`, `Exp-3`, $50 \times 50 = 2{,}500$ L-BFGS-B runs) uncovers a **first-order (subcritical) level crossing** at $\delta w'_c \approx 0.020\text{--}0.029\,K$: below $\delta w'_c$, a localized Kondo domain wall ($|\Delta\varphi| \approx 73^\circ\text{--}83^\circ$) screens $44\text{--}61\%$ of isolated $(1,0)$ or $(0,1)$ string tension (while $(1,1)$ remains the unique ground state everywhere); above $\delta w'_c$, relaxation drops to $0.0\%$. Intersecting $\delta w' > \delta w'_c$ with the upper $\hat{\tau}^z$-FM ceiling $\delta w'_{\max}$ carves out a **two-sided certified dual-stable rigid-Higgs window** ($\delta w' \in [0.024, 0.044]\,K$ at $\lambda = 0.75\,K$, widening strongly at $\lambda = 0.90\,K$ where $\delta w = \delta w' = 0.04\,K$ is globally stable).

Inside this dual-stable window (`Exp-4 v2`, $\lambda = 0.90\,K, \delta w = \delta w' = 0.04\,K$, fixed 6-vertex core plaquette, exact $\zeta^2$ flip gap $\Delta E_v = 0.02825\,K$, $\langle \mathbf{J}_j\rangle \equiv \mathbf{0}$):

- **Disorder-protected active MZM STM peak:** Spin-$\uparrow$ Nambu spectroscopy ($\int A_{\mathrm{el},\uparrow}\mathrm{d}\omega = 1$) shows bare $(0,1)$ already hosts a non-topological parent-$H_c$ Kramers core peak ($Z_\uparrow = 0.04825$) with **no** active Majorana channel ($Z_\chi = 0.00040$). Co-centered $(1,1)$ adds an unpaired active MZM peak $Z_\chi = 0.01077$ (`27.1x` bare $(0,1)$, `28.3x` bulk, converged to $L = 48$ at $M = 1024$ KPM) that stays completely flat (`0.01034 -> 0.01026`, `50/50` survival) up to $15\%$ all-layer non-magnetic bond disorder while parent $Z_\uparrow$ decays (`0.0457 -> 0.0318`).
- **Extended odd-frequency halo and active paramagnetic shift:** Active odd-frequency pairing $F_\chi^{\mathrm{odd}}(\mathrm{i}\omega_n) \propto 1/\omega_n$ exhibits a $17.2\times$ core peak and an extended $r \approx 2a$ halo ($4.94\times$ max / $3.84\times$ mean over bare $(0,1)$). Isolated intra-band active paramagnetic response peaks positively at $\delta\Pi_{\mathrm{iso}}^{\mathrm{intra},\chi} = +8.81\times 10^{-3}\,K$ (opposite to bare $(0,1)$'s $-3.31\times 10^{-3}\,K$; `47/50` survival at $15\%$ disorder). Crucially, we honestly record that fine-tuned $|\Delta| = |t|$ parent $H_c$ already carries negative full-spin bulk curvature ($K_{\mathrm{bulk}}^{\mathrm{full}} = -4.44\,K$); detuning to a diamagnetic $s$-wave BCS host (`Exp-5`, zero-Hartree branch) protects $K_{\mathrm{bulk}} > 0$ (`+0.225..+0.252 K`) and yields `-11%--23%` core suppression in bare $(0,1)$ plus an additional `-0.31%--2.58%` differential $(1,1)$ dip (`3.2--11.7x` $Z_\uparrow$, up to `48.6x` $F^{\mathrm{odd}}$), with $K_{\mathrm{core}} > 0$ everywhere.
- **Class I vs. Class II-B Universality Triad (`Exp-7`):** Both classes obey universal $1{:}1$ gauge-stitching binding ($\sigma_{\mathrm{bind}}/\sigma_{(1,0)} = 1.066$ in `Class I` vs. `0.993` in `Class II-B`) and $52\text{--}61\%$ soft-regime domain-wall relief, whereas `Class II-B` uniquely contributes the first-order rigid window ($0.00\%$ relief), exact static fluxes, $0\%$ projection loss, $\langle\mathbf{J}_j\rangle \equiv \mathbf{0}$, and sharp $(1,1)/(0,1)$ core ZBP contrast (`7.0x--27.1x` vs. `0.95x--1.64x` in `Class I`).

---

## 5. Exact $\omega = 0$ See-Saw Ultra-Locality Theorem vs. Retarded Anisotropy

### 5.1 Static Fano Antiresonance and Real-Space Collapse (`seesaw_ultralocality.tex`, `[PROVED]`, `[EXACT ORACLE]`)

In the bare spin-$3/2$ QSL ($\kappa = 0$), the matter sector decomposes into an immobile flat species $\theta^x$ ($H_{AA} \equiv 0$) coupled locally via $V = 2\mathrm{i}\lambda\mathbb{I}$ to the dispersive Kitaev species $\theta^y$ ($H_{\mathrm{disp}} = 2 H_y[\hat{u}]$):
$$
z\mathbb{I} - 2 H_{\mathrm{op}}[\hat{u}] = \begin{pmatrix} z\mathbb{I} & -2\mathrm{i}\lambda\mathbb{I} \\ +2\mathrm{i}\lambda\mathbb{I} & z\mathbb{I} - 2 H_y[\hat{u}] \end{pmatrix}, \qquad
G_\gamma(z) = 2\bigl(z\mathbb{I} - 2 H_{\mathrm{op}}[\hat{u}]\bigr)^{-1}.
$$
Even if $H_{\mathrm{disp}}$ is gapless or hosts arbitrary visons $\{\hat{u}_{\langle jl\rangle_\gamma}\}$, $\det\mathcal{H} = (-1)^N |\det V|^2 \neq 0$, and at $z = \mathrm{i}0$ the exact block inverse collapses **without ever inverting $H_{\mathrm{disp}}$** (`[PROVED]`):
$$
G_\gamma(j, l; \mathrm{i}0) = \begin{pmatrix} G_{\theta^x}(j,l;\mathrm{i}0) & G_{\theta^x\theta^y}(j,l;\mathrm{i}0) \\ G_{\theta^y\theta^x}(j,l;\mathrm{i}0) & G_{\theta^y}(j,l;\mathrm{i}0) \end{pmatrix} = \begin{pmatrix} +\dfrac{1}{\lambda^2}\bigl(H_y[\hat{u}]\bigr)_{jl} & -\dfrac{\mathrm{i}}{\lambda}\delta_{jl} \\[6pt] +\dfrac{\mathrm{i}}{\lambda}\delta_{jl} & 0 \end{pmatrix}.
$$
Three structural consequences follow identically (`[PROVED]`, `[EXACT ORACLE]` to `< 1e-13`):

1. **Exact Fano Antiresonance Zero:** $G_{\theta^y}(j,l;\mathrm{i}0) \equiv 0$ everywhere; destructive interference with the flat $\theta^x$ mode turns $\theta^y$ into a perfect static reflector.
2. **Strict Nearest-Neighbor Static Support & Vison Transparency:** At $\kappa = 0$, $G_{\theta^x}(j,l;\mathrm{i}0) = \lambda^{-2}(H_y[\hat{u}])_{jl}$ vanishes identically beyond nearest-neighbor bonds (`|G(R >= 2, i0)| < 1e-13`; strictly NNN-bounded at $\kappa \neq 0$). A vison alters $G_{\theta^x}(\mathrm{i}0)$ solely on the branch-cut bonds, creating zero static Yukawa tail. Spectrally, this arises from exact residue cancellation between the two see-saw bands $\varepsilon_{\mathrm{lo/hi}}(\mathbf{k}) = \sqrt{|g(\mathbf{k})|^2 + 4\lambda^2} \mp |g(\mathbf{k})|$: $-Z_-(\mathbf{k})/E_-(\mathbf{k}) - Z_+(\mathbf{k})/E_+(\mathbf{k}) = +|g(\mathbf{k})|/\lambda^2$ cancels the non-analytic square-root branch structure identically. At finite Matsubara frequency $\omega_n$, $\xi(\mathrm{i}\omega_n) \sim a_{\mathrm{QSL}}/\ln(\lambda^2/(\omega_n K)) \to 0$ logarithmically ($\xi_x(\mathrm{i}\omega_0) = 0.2224\,a_{\mathrm{QSL}}$ at $\omega_0 = 0.02\,K$ vs. naive parabolic EFT $0.55\text{--}0.73\,a_{\mathrm{QSL}}$).
3. **Exact Single-Site Octupolar Bubble:** Because $[H_s, \theta_j^z] = 0$, $G_{\theta^z}(j,l;\tau) = -\delta_{jl}\operatorname{sgn}(\tau)$ forces the bare octupolar susceptibility $\chi_{T^{xyz}}(j,l;\mathrm{i}\Omega_m) \propto \delta_{jl}$ to be strictly on-site in all flux backgrounds. Thus, in the adiabatic static limit ($|E_{\mathrm{CdGM}}| \ll \varepsilon_\Gamma$), $100\%$ of any extended $\sim \xi_{\mathrm{SC}}$ spatial halo around a vortex originates from the superconductor's CdGM states, not from a QSL Yukawa tail.

### 5.2 Retarded $\Gamma$-Point Anisotropy vs. Static Ultra-Locality (`m3_0`, `[PROVED]`, `[EXACT ORACLE]`)

Because $\varepsilon_{\mathrm{lo}}(\mathbf{k})$ decreases monotonically with $|g(\mathbf{k})|$, see-saw inversion pushes the minimum QSL gap from the spin-$1/2$ Dirac points $\pm\mathbf{K}$ ($\varepsilon_{\mathrm{lo}}(\mathbf{K}) = 2\lambda$, band *maximum*) to the Brillouin-zone center $\Gamma$ ($\varepsilon_\Gamma = \sqrt{g_0^2 + 4\lambda^2} - g_0$, $g_0 = K_x + K_y + K_z$). Expanding around $\Gamma$ for $K_x = K_y = K$ and anisotropy $r_z = K_z / K$ gives the exact parameter-free near-gap ($E = 0.85\,\varepsilon_\Gamma$) evanescent aspect ratio:
$$
\frac{\xi_y(E)}{\xi_x(E)} = \sqrt{\frac{3 r_z}{r_z + 2}},
$$
which matches exact $L = \infty$ honeycomb numerics to `< 2%` for $r_z \ge 0.7$ ($\le 4.3\%$ across $r_z \in [0.4, 2.6]$) and passes smoothly across the spin-$1/2$ toric-code point $r_z = 2$ ($\xi_y/\xi_x = \sqrt{3/2} = 1.2247$). Retaining both fields $(\psi_A, \psi_B)$ without integrating out $\psi_B$ before $\omega \to 0$ yields the minimal faithful two-field local EFT capturing both near-gap $\Gamma$-point anisotropy and $\omega = 0$ ultra-locality.

---

## 6. Certified Dec 6 Track A v2 Continuum-Vortex Results and Open Track B Frontier

In Sprint 2 (`m3_1_track_a_effective_action_and_anisotropy.md`, the quadrupolar spin-$3/2$ bilayer model `main @ b7059e5`, PR the projection verification gate **`W5 Red APPROVE`**, `141` ACID points at `5e949cd`, `8/8` non-LLM oracles), perturbative Gaussian integration of converged Gygi-Schlüter Bessel CdGM vortex states ($n = +1$) against the discrete anisotropic honeycomb QSL was rigorously benchmarked against **matched $n = 0$ collective uniform-bulk patches** ($N_c = 24$ complete $C_6$ shells) and **Löwdin $S^{-1/2}$ canonical Wannier orthogonalization**.

This audit **refuted earlier wide-$r_0$ "core odd-$\omega$ pairing" claims** (which proved to be a delocalized uniform-bulk band-bottom instability driven by non-orthogonal Gaussian overlap $|\tilde{w}(k)|^4 \propto (8\pi r_0^2)^2 \mathrm{e}^{-4k^2 r_0^2}$ at $k < 1.2$) and certified four `[PERTURBATIVE O(J_K^2)]` results:

1. **Two-Sided Selective Core-Kondo Wetting Window $r_0 \in [0.45, 0.75]\,a_{\mathrm{QSL}}$ (`TA-1 v2`, `TA-3 Slice 3`):**
   - **Lower boundary ($r_0 \lesssim 0.425\,a_{\mathrm{QSL}}, S_{\mathrm{NN}} \lesssim 0.50$):** Tight umklapp scattering allows **Core Hartree Magnetism** (`1.023 K` at $r_0 = 0.35$, `1.044 K` at $r_0 = 0.40$ at $\Delta_0 = 0.75\,K, \alpha_R = 0$) to edge out Core Fock Kondo (`1.067 K`, `1.062 K`), though Rashba $\alpha_R = 0.4$ flips $r_0 = 0.35, \Delta_0 = 0.75$ back to Core Kondo (`1.023 < 1.026 K`).
   - **Certified Core-Only Kondo Wetting Window ($r_0 \in [0.45, 0.75]\,a_{\mathrm{QSL}}$, sweet spot $r_0 = 0.50\text{--}0.65$):** Non-magnetic core Fock Kondo wetting (`1.107--1.992 K` at $\Delta_0 = 0.75, \alpha_R = 0$) beats **every** matched $n = 0$ collective bulk channel (bulk Fock `1.954--2.410 K`, bulk Wannier SDW `1.541--4.057 K`, collective bulk odd-$\omega$ `2.507--3.189 K`) and core Hartree magnetism (`1.125--3.088 K`), with **`98.9%--100.0%` probability inside $r \le 2.5\,a_{\mathrm{QSL}}$** (`PR = 6.23--7.29` sites; deepest global undercut `c/b_all = 0.691` at $r_0 = 0.55$ and `0.735` at $r_0 = 0.65$).
   - **Upper boundary ($r_0 \gtrsim 0.80\text{--}0.85\,a_{\mathrm{QSL}}, S_{\mathrm{NN}} \gtrsim 0.82$):** Non-orthogonal Gaussian overlap drives bulk collective odd-$\omega$ pairing (`2.076 -> 1.477 K` at $L \to \infty$ $\mathbf{G}=0$) below core Kondo (`c/b_all >= 0.999` for $r_0 \ge 0.95$) while core Kondo delocalizes. Applying exact **Löwdin $S^{-1/2}$ orthogonalization** (`TA-3 Slice 3`) completely erases the wide-$r_0$ odd-$\omega$ blowup (`OddC = 3.27--4.28 K`), locks `100.0%` core localization (`w25 = 1.000, PR = 6.14--6.28`) everywhere, and revives umklapp core magnetism (`0.90--1.17 K`) right beside core Kondo (`0.94--1.20 K`).

| $r_0 / a_{\mathrm{QSL}}$ | $S_{\mathrm{NN}}$ | $J_c^{\mathrm{Fock,core}}$ | $J_c^{\mathrm{Fock,bulk,coll}}$ | $J_c^{\mathrm{Hartree,core}}$ | $J_c^{\mathrm{SDW,bulk}}$ | $J_c^{\mathrm{odd,core}}$ ($N_c=24$) | $J_c^{\mathrm{odd,bulk,coll}}$ ($N_c=24$) | `c/b_all` | `w(r<=2.5)` | Winning Regime ($\Delta_0=0.75, \alpha_R=0$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `0.35` | `0.360` | `1.067` | `2.037` | `1.023` | `1.402` | `3.477` | `3.671` | `0.730` | `1.000` | Core Magnetism |
| `0.45` | `0.539` | `1.107` | `1.954` | `1.125` | `1.541` | `3.096` | `3.189` | `0.718` | `1.000` | **Core Kondo** |
| `0.55` | `0.662` | `1.323` | `2.051` | `1.473` | `1.915` | `2.888` | `2.923` | `0.691` | `0.999` | **Core Kondo** |
| `0.65` | `0.744` | `1.636` | `2.226` | `2.111` | `2.667` | `2.692` | `2.704` | `0.735` | `0.997` | **Core Kondo** |
| `0.75` | `0.801` | `1.992` | `2.410` | `3.088` | `4.057` | `2.501` | `2.507` | `0.827` | `0.989` | **Core Kondo** |
| `0.95` | `0.871` | `2.565` | `2.683` | `5.099` | `11.424` | `2.185` | `2.186` | `0.999` | `0.881` | Bulk Odd-$\omega$ Overlap (erased by Löwdin) |

2. **Horizontal NN $z$-Dimer Compression vs. $\Gamma$-EFT (`TA-2 v2`, $r_0 = 0.65$):** Because static $G_{\theta^x}(\mathrm{i}0)$ is strictly nearest-neighbor at $\kappa = 0$, a `PLAQUETTE_CENTER` vortex at $\alpha_R = 0$ locks wetting amplitude onto the two lateral $z$-bond dimers, **compressing horizontally** (`y/x = 0.855`, ellipticity `-0.156` at $r_z = 2.6$)---the **opposite sign** to smooth $\Gamma$-point EFT (`y/x = 1.302`)! Shifting sub-unit-cell centering at $r_z = 1.6$ jumps the twist-invariant principal aspect ratio from `1.022` (`PLAQUETTE`) to `1.408` (`SITE_A`), `1.783` (`BOND_X`), and `2.098` (`BOND_Z`), while Rashba $\alpha_R = 0.4$ breaks $C_3 \to C_2$ (`y/x = 0.955` at $r_z = 1.0$).
3. **`36/36` Strict Bare $\mathcal{O}(J_K^2)$ Vison Repulsion:** Across all **`36/36`** `TA-2 v2` points and all four Gold Anchors (`CT-1..CT-4`, `< 0.1%` contract), bare perturbative $U_{\mathrm{vort\text{-}vis}}^{(2)} > 0$ is **strictly repulsive** at the core (e.g., `+5.0121e-5 K` on `CT-1_iso_r065`, `+6.0732e-5 K` on `CT-3_bond_z_aniso_rz16`; nematic $(U_z - U_x)/|U_x|$ splitting from `-5.7%` at $r_z=0.5$ to `+17.5%` at $r_z=2.6$ and `+24.3%` on `BOND_Z`; amplified $4.0\text{--}4.4\times$ by $\kappa = 0.30$).
4. **`36/36` Bond-Locked `EFT-3` BIC Dominance:** Under Rule 08 model comparison against isotropic `EFT-1` (`Dirac_Cone_GL`) and anisotropic $\Gamma$-locked `EFT-2` (`Gamma_Parabolic_GL`), the bond-locked `EFT-3` (`SeeSaw_Bond_Friedel_EFT`, distinct $A_z, A_{xy}$ amplitudes times smooth $\operatorname{sech}^2(R/\xi_c)$ with $2k_F$ Friedel ripples) wins BIC on **`36/36`** points (decisive $\Delta\mathrm{BIC} > 10$ on `29/36` points, peaking at `44.9` at $r_z=1.6, \alpha_R=0$ and `62.2` at $r_z=1.8, \alpha_R=0.4$; $R^2 = 0.994\text{--}0.996$) and beats `EFT-2` on twist-invariant shell-grouped leave-$R_{\max}$ holdouts on **`36/36`** points by `1.24x--3.39x` lower RMSE (`EFT-3b` confirms the remaining `7` non-decisive rows stem from the discrete $R = 0$ central-dimer contact spike).

### 6.1 Open Track B Non-Perturbative $(1,1)$ BdG Frontier (`[OPEN / CONJECTURE]`)

Because bare $\mathcal{O}(J_K^2)$ continuum vortex-vison interaction is strictly repulsive across all `36/36` points, testing whether crossing $J_K > J_c^{\mathrm{Fock,core}}$ inside the non-magnetic core-only window ($J_K \in [1.64, 2.11]\,K$ on `CT-1`, $[1.59, 1.92]\,K$ on `CT-2`, below both core Hartree magnetism and collective bulk Fock) drives a non-perturbative sign reversal to attractive $(1,1)$ binding (`the corresponding hypothesis check`, $U < 0$), preserves `BOND_Z` pinning (`CT-3`), or tilts under the $\mathcal{O}(J_K)$ Rashba Edelstein bias (`CT-4`) remains **active, queued non-perturbative Track B BdG work** (the quadrupolar spin-$3/2$ bilayer model `ddbef3d`).

---

## Authoritative Primary Sources

- **External Literature:** C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Phys. Rev. B* **102**, 075110 (2020) [`arXiv:2003.13790`].
- **Internal Repository Notes & Benchmarks (`research/qsl`):**
  - the quadrupolar spin-$3/2$ bilayer model/doc/rnd/lattice/m2_1_exp2_regime_a_composites_synthesis.md` (`RND-LAT-M2.1-01`, `Exp-2`)
  - the quadrupolar spin-$3/2$ bilayer model/doc/rnd/lattice/m2_2_exp3_exp4_regime_b_and_core_probes.md` (`RND-LAT-M2.2-01`, `Exp-3`, `Exp-4 v2`)
  - the quadrupolar spin-$3/2$ bilayer model/doc/rnd/lattice/m2_3_exp5_exp6_detuned_hc_and_regime_c.md` (`RND-LAT-M2.3-01`, `Exp-5`, `Exp-6`, `Exp-7`)
  - the quadrupolar spin-$3/2$ bilayer model/doc/notes/seesaw_ultralocality/seesaw_ultralocality.tex` (v1.0, `e1e04c8`)
  - the quadrupolar spin-$3/2$ bilayer model/doc/rnd/continuum_sc/m3_1_track_a_effective_action_and_anisotropy.md` (`RND-CONT-SC-M3.1-01`, `W5 Red APPROVE`, `5e949cd` / `b7059e5`)
  - `deliverables/vison-vortex-mzm-guide/the core-coupling analysis` (Matrix $A$, Schur complement, hexagon-center ring sum, Lehmann filter)
  - `deliverables/seminar-2026-12-09/05-run-results.md` (Panel D & Dec 6 addendum) & `02-project-review.md` ($\varphi = 0$ vs. $\varphi = \pi/2$ recheck)

## Code and Further Reading

- Companion public course curriculum: [Kitaev QSL + Superconductor Track](../../seminars/qsl-superconductor/qsl-sc-problem-statement-and-geometries.html) and [Microscopic Derivations & Materials Track](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html).
- Related published bilayer essays: [Phenomenology, Spin-Bundle EFT, and Physical Projection](kslsc-phenomenology-eft-and-projection-foundation.html) and [Gutzwiller Projection, Jastrow Repair, and Lehmann Benchmarks](kslsc-projection-jastrow-and-wick-benchmarks.html).

