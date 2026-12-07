---
id: "qsl-sc-seminar-05-lateral-qsl-sc-phases-and-vortices"
title: "Side-by-Side Kitaev--Superconductor Junctions: Edge EFT, Vortices, and Conversion Gates"
subtitle: "How 1D edge stitching avoids bulk string confinement, splits arithmetic and geometric velocity averages, and enables four-gate vison-to-vortex conversion"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 125
visible: false
kind: "note"
domain: "qsl"
evidence_status: "verified-note"
prerequisites: "Chiral edge states in Kitaev spin liquids and superconductors, and Majorana fermion condensation."
conventions: "Natural units $\hbar = k_B = 1$; canonical site Majoranas $\gamma_i^\mu$, Pauli unit $K_0 = |K_{\mathrm{Pauli}}| = 1$, and isotropic AFM seam Kondo coupling $J_K > 0$."
tags:
  - "kitaev-model"
  - "superconductivity"
  - "heterostructures"
  - "effective-field-theory"
  - "vortices"
keywords:
  - "lateral QSL-SC junction"
  - "unequal edge velocity"
  - "Jackiw-Rebbi kink"
  - "vortex seam unzipping"
  - "coherent flux conversion"
summary: "Analysis of side-by-side QSL-SC junctions showing how a 1D $z$-cut seam avoids stacked confinement, separates arithmetic and geometric velocity scales, protects counterpropagating vortices, and contrastingly frames spin-3/2 lateral extensions."
---
## Executive Summary and Epistemic Scope

Welding a Kitaev spin liquid (QSL) and a superconductor (SC) face-to-face across a two-dimensional (2D) bilayer subjects the entire bulk to Kondo exchange, generating a linear 2D membrane tension $\Delta E(L) = \sigma_{\mathrm{str}} L$ once an interlayer Higgs condensate forms. Placing the two 2D sheets **side-by-side along a one-dimensional (1D) $z$-cut zigzag seam** acts instead like stitching two topological fabrics along a single zipper: both 2D bulks remain independently gapped and deconfined, while Majorana hybridization, fermion condensation, and vison-vortex communication occur inside a 1D counterpropagating track.

This self-contained preparation document synthesizes the lateral QSL-SC program through Milestone `M3.1` (`v3.1`) with explicit epistemic tags (`[PROVED]`, `[EXACT ED]`, `[EXACT ORACLE]`, `[VARIATIONAL-BOUND]`, `[STATIC-PRESCRIBED]`, `[UNPROJECTED-MF]`, `[LITERATURE]`, and `[OPEN / CONJECTURE]`):

1. **Exact unequal-velocity edge EFT (`[PROVED]` + `[EXACT ORACLE]`):** Generalizing Aasen *et al.* (2020) to $v_{\mathrm{SC}} \neq v_{\mathrm{KSL}}$ proves that equal-time variational condensation depends solely on the **arithmetic mean** $\bar{v} = \frac{1}{2}(v_{\mathrm{SC}} + v_{\mathrm{KSL}})$ ($(\kappa_A \Lambda^2 / \bar{v})_c = 101.613$ invariant across all $r = v_{\mathrm{SC}}/v_{\mathrm{KSL}} > 0$), whereas the indirect single-particle gap $\Delta_{\mathrm{sp}}$, Jackiw-Rebbi kink length $\xi_{\mathrm{kink}}$, and evanescent vison leakage obey the **geometric mean** $\sqrt{v_{\mathrm{SC}} v_{\mathrm{KSL}}}$ and inverse-velocity slow-edge concentration $w_{\mathrm{KSL}}/w_{\mathrm{SC}} = v_{\mathrm{SC}}/v_{\mathrm{KSL}}$.
2. **Longitudinal `H12` theorem (`[PROVED]`):** In 64-dimensional Clifford algebra, the longitudinal seam link $\mathrm{i}\gamma_0^z d_0^0$ commutes identically with $-K S_0^x S_1^x$ and $-K S_0^y S_1^y$ (conserved along a dangling $z$-cut lateral seam) but fails to commute with bulk $z$-bonds ($\|[\mathrm{i}\gamma_0^z d_0^0, -K S_0^z S_1^z]\| = 0.500000$), falsifying the longitudinal exact-bilayer conjecture for spin-$1/2$ (`H12`).
3. **Vortex-free and 2D vortex-across-seam spin-$1/2$ physics through `M3.1` (`[VARIATIONAL-BOUND]` + `[STATIC-PRESCRIBED]` + `[EXACT ORACLE]`):** Only a **Chern-matched** counterpropagating seam ($\chi_{\mathrm{SC}} = -1.0$) gaps out ($c_L + c_R: 2.0012 \to 1.0132$, $127\times$ stronger defect protection than $\chi_{\mathrm{SC}} = +1.0$), exhibits flat deconfinement ($\Delta\mathrm{BIC}_{\mathrm{sat/lin}} = +45.51$ via gauge-consistent L-cuts), collapses onto exact zero-parameter complex-Bloch poles $\xi_{\mathrm{Bloch}}$ to `-0.11%` (`VM`), and uncovers a **2D self-consistent crossover from a rigid-seam core to localized 3-column vortex-induced seam unzipping**.
4. **Four-gate $U_{\mathrm{sec}} = 0$ dynamical conversion and beyond-MFT projection (`[EXACT ED]` + `[VARIATIONAL-BOUND]`):** Closed-ring rotor ED ($\dim = 16{,}384\text{--}24{,}576$) proves four simultaneous prerequisites---including breaking $Q_{\mathbb{Z}_2} / C_{2z}^{\mathrm{tot}}$ via $J_K^{xz}$ or $h_x$---to open an $11$-order-of-magnitude inductive-free avoided crossing, while `N4..N12` cluster ED and 2-reference odd `VAP+Jastrow` separate physical cross-seam entanglement from static gauge entropy.
5. **Explicit Spin-$3/2$ Lateral Gap (`[OPEN / CONJECTURE]`):** For **spin-$3/2$ lateral QSL-SC heterostructures, no standalone numerical lateral junction calculation has been run yet**. We state the exact structural symmetry contrast---conserved $\hat{v}_j$ parity predicting thresholdless $J_c = 0^+$ stitching and frozen visons unless explicit flux-mixing terms are added---as a sharp open frontier.

---

## 1. Canonical Notation and Normalization Bridge

We set $\hbar = k_B = 1$ and work in the unified `conventions-v3.0` lateral/bilayer bridge:

- **Spin-$1/2$ lattice Hamiltonian and Pauli conversion:** In ferromagnetic Pauli units, $K_{\mathrm{Pauli}} = -1$ ($K_0 = |K_{\mathrm{Pauli}}| = 1$, $K_{\mathrm{spin}} = 4K_{\mathrm{Pauli}} = -4$). On a honeycomb lattice, the chiral three-spin coupling obeys $\kappa_{\mathrm{spin}} = 8\kappa_{\mathrm{Pauli}}$, and in the lateral junction model the chiral KSL parameter is $\kappa_{\mathrm{KSLSC}} \equiv |\kappa_{\mathrm{Pauli}}| = \frac{1}{2}\kappa_{\mathrm{Freitas}} = \frac{1}{8}\kappa_{\mathrm{spin}}$, giving bulk single-particle gap $\Delta_{\mathrm{sp}} = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$ (note: in Sections 2-5 we write $K = K_0 = 1$ for energy units matching the the lateral junction model data tables, distinct from Aasen 2020's quartic coupling $\kappa_A$).
- **Site Majoranas and Kondo seam:** Each KSL site $i$ carries four canonical Hermitian Majoranas $\gamma_i^\mu$ ($\\mu \\in \{0, x, y, z\}$, $\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$; Kitaev 2006 writes $(c_i, b_i^x, b_i^y, b_i^z)$) with $D_i = \gamma_i^x \gamma_i^y \gamma_i^z \gamma_i^0 = +1$. Registered seam pairs $(i, j) \in \mathcal{B}_\partial$ couple via
  $$
  H_K = +2 \sum_{(i,j)\in\mathcal{B}_\partial} \mathbf{J}_K \cdot (\mathbf{S}_i \odot \mathbf{s}_j)
  = + \sum_{(i,j)\in\mathcal{B}_\partial} \sum_{a} J_K^a \sigma_i^a s_j^a,
  $$
  where isotropic antiferromagnetic Kondo exchange is $J_K^x = J_K^y = J_K^z = J_K > 0$ (and continuum Majoranas in Aasen's Eq. (16) obey $\{\gamma_A(x), \gamma_B(y)\} = \frac{1}{2}\delta_{AB}\delta(x-y)$ with $v_R \equiv v_{\mathrm{SC}}$, $v_L \equiv v_{\mathrm{KSL}}$).
- **Superconducting hosts:** `chiral_bdg_sc` with $\chi_{\mathrm{SC}} = -1.0$ denotes **Chern-matched** $p + \mathrm{i}\chi_{\mathrm{SC}} p$ pairing whose interface edge counterpropagates against the $\nu_{\mathrm{KSL}} = +1$ KSL edge ($c_-^{\mathrm{edge}} = 0$); `chiral_bdg_sc` with $\chi_{\mathrm{SC}} = +1.0$ denotes **Chern-mismatched** copropagating edges ($c_-^{\mathrm{edge}} = \pm 1$); `swave_bdg_sc` ($\chi_{\mathrm{SC}} = 0$) denotes the conventional $s$-wave control ($c_-^{\mathrm{edge}} = +1/2$).

---

## 2. Unequal-Velocity Edge EFT and the `H12` Longitudinal Seam Obstruction

### 2.1 Why Velocity Mismatch Preserves Condensation (`[PROVED]` + `[EXACT ORACLE]`)

Across a lateral QSL-SC junction, no reflection symmetry equates $v_{\mathrm{SC}}$ and $v_{\mathrm{KSL}}$; typically $v_{\mathrm{SC}} \gg v_{\mathrm{KSL}}$ by an order of magnitude. Generalizing Aasen *et al.* (2020, App. A.1) with $\bar{v} = \frac{1}{2}(v_R + v_L)$ and $\delta v = \frac{1}{2}(v_R - v_L)$, the linearized BdG seam Hamiltonian splits into a commuting tilt and a massive Dirac block:
$$
h_{\mathrm{MF}}(k) = \delta v\, k\,\mathbf{1} + \bar{v} k\,\sigma_z - \frac{m}{2}\,\sigma_y,
\qquad
E_{\pm}(k) = \delta v\, k \pm \sqrt{(\bar{v} k)^2 + (m/2)^2}.
$$
Because $\delta v\, k\,\mathbf{1}$ commutes identically with $\bar{v} k\,\sigma_z - \frac{m}{2}\sigma_y$, two distinct velocity averages govern ground-state vs. spectral physics (`[PROVED]`):

1. **Arithmetic mean $\bar{v}$ fixes condensation:** As long as both branches stay chiral ($v_R, v_L > 0$), $\delta v\, k$ shifts both eigenvalues equally without changing any eigenstate or equal-time projector. The variational energy density collapses onto Aasen's exact `Eq. (A13)` form with $v \mapsto \bar{v}$, locking the dimensionless continuum jump threshold $(\kappa_A \Lambda^2 / \bar{v})_c = 101.613$ (`< 1e-9` drift across all $r = v_{\mathrm{SC}}/v_{\mathrm{KSL}} > 0$). This immediately explains Aasen Fig. 6's $< 1\%$ DMRG threshold shift even at $14\times$ velocity mismatch ($v_R/v_L \approx 0.07$).
2. **Geometric mean $v_{\mathrm{geom}} = \sqrt{v_R v_L}$ governs the indirect gap and defect scales:** Minimizing $E_+(k)$ yields
   $$
   \Delta_{\mathrm{sp}} = \min_k E_+(k) = \frac{|m|\sqrt{v_R v_L}}{v_R + v_L} = \frac{|m|}{2}\,\frac{2\sqrt{r}}{1 + r},
   \qquad
   r \equiv \frac{v_{\mathrm{SC}}}{v_{\mathrm{KSL}}}.
   $$
   Coupled two-layer $z$-cut honeycomb strip diagonalization confirms this formula to relative error `3.5e-6` to `1.5e-4` across $r \in [0.48, 3.00]$ (with reciprocal ratios $r = 0.50$ and $2.00$ giving the identical `0.0073598` gap), breaking down only when bulk $\kappa/K > 1/4$ delocalizes the $z$-cut edge mode (`rel_err = 0.351`).

Meanwhile, replacing the continuum UV cutoff $\Lambda$ by lattice dispersion $4t\sin k$ removes the spurious continuum first-order jump: Aasen App. A.2 (`Eq. A29`) transitions smoothly above $U_c^{\mathrm{var}} \approx 0.295\,t$ (passing the frustration-free point $U = 0.5\,t$) and 1D DMRG finds a continuous $c = 7/10$ $\mathcal{M}(5,4)$ tricritical Ising transition at $U_c^{\mathrm{DMRG}} \approx 0.42799(2)\,t$ ($\nu_{\mathrm{TCI}} = 5/4, \beta_{\mathrm{TCI}} = 1/4$). By contrast, adjacent-site $U_R \gamma_{a-1}\gamma_a\gamma_{a+1}\gamma_{a+2}$ (App. B) shifts edge velocity linearly upward, $v_{\mathrm{renorm}} = 4t + \frac{128}{3\pi} U_R$, eliminating any variational transition and pushing DMRG onset to $U_{R,c} \approx 250\,t$.

### 2.2 Slow-Edge Jackiw-Rebbi Kinks and Evanescent Vison Clouds (`[PROVED]` + `[EXACT ORACLE]`)

Solving the unequal-velocity Dirac equation across a seam mass kink $m(x) \to \pm m_0$ and coupling a bulk vison $\gamma_v$ to $\gamma_L(0)$ via $\mathrm{i}\lambda_{\mathrm{eff}}\gamma_L(0)\gamma_v$ ($\tilde{\lambda} = \lambda_{\mathrm{eff}}/2$) gives three exact predictions (`[PROVED]`, checked to `< 1e-4` against $361$-mode Fourier-ring BdG):
$$
\xi_{\mathrm{kink}} = \frac{2\sqrt{v_{\mathrm{SC}} v_{\mathrm{KSL}}}}{|m_0|},
\qquad
\frac{w_{\mathrm{KSL}}}{w_{\mathrm{SC}}} = \frac{v_{\mathrm{SC}}}{v_{\mathrm{KSL}}},
\qquad
\frac{w_{\mathrm{SC}}^{\mathrm{vis}}}{w_v} = \frac{\tilde{\lambda}^2}{2 |m_0|\sqrt{v_{\mathrm{SC}} v_{\mathrm{KSL}}}}.
$$
Because $v_{\mathrm{SC}} \gg v_{\mathrm{KSL}}$ in realistic junctions, a Jackiw-Rebbi seam kink piles weight onto the slower Kitaev edge ($w_{\mathrm{SC}} = 1/(1+r), w_{\mathrm{KSL}} = r/(1+r)$), yet a bulk KSL vison behind a gapped seam always injects a nonzero evanescent electronic ripple $w_{\mathrm{SC}}^{\mathrm{vis}} > 0$ into the SC edge and splits against a facing SC vortex at distance $\Delta x$ with $E_{\mathrm{split}}(\Delta x) \propto \mathrm{e}^{-|\Delta x|/\xi_{\mathrm{kink}}}$.

### 2.3 Longitudinal Seam Limit vs. `H12` Spin-$1/2$ Bilayer Obstruction (`[PROVED]`)

On a $z$-cut lateral seam, KSL boundary sites carry dangling $\gamma_i^z$ Majoranas. In the fine-tuned longitudinal limit ($J_K^\perp = h_z = 0$ and $d_j^0$ decoupled from $H_{\mathrm{SC}}$), the seam link $\hat{u}_{ij}^\partial = \mathrm{i}\gamma_i^z d_j^0$ is strictly conserved (`0.00e+00` commutator in 16D and 256D Fock oracles), yielding a relevant Dirac mass $+J_K^z/4$ with $J_{K,c}^z = 0^+$.

Does that exact longitudinal conservation extend to a 2D stacked spin-$1/2$ bilayer? **No---falsified by `H12` (`[PROVED]`):** in 64D Clifford algebra, $\mathrm{i}\gamma_0^z d_0^0$ commutes identically with $-K S_0^x S_1^x$ and $-K S_0^y S_1^y$ (`0.00e+00` on a dangling $z$-cut seam), **but has exact nonzero commutator $\|[\mathrm{i}\gamma_0^z d_0^0, -K S_0^z S_1^z]\| = 0.500000$ whenever bulk $K_z \neq 0$**. Moreover, in realistic `chiral_bdg_sc`, $d_j^0$ disperses and unfreezes $\hat{u}_{ij}^\partial$ (`H2`: $J_{K,c}^z \to 4.06596\,K$ at $h_z = 0$ where edge crossings misalign, and BCS-log MFT $(1/J_{K,c}^z)^2 = A + B\ln L_x$ at $h_z = 0.35$, flowing in RG to a true finite threshold $J_{K,c} > 0$).

---

## 3. Spin-$1/2$ Lateral Numerics Through `M3.1`: Phases, Bloch-Pole FSS, and Seam Unzipping

### 3.1 Vortex-Free Seam Regimes, CFT Central-Charge Drop, and Deconfinement (`[VARIATIONAL-BOUND]`)

Across 1D $q_x$-resolved strips and full 2D APBC cylinders (`K = 1.0`, `kappa_kslsc = 0.15`, `h_z = 0.35`, `t_sc = 0.50`, `mu_up = -1.0`, `mu_dn = -2.2`, `delta_p = 0.40`):
- **Chirality-selective seam gapping:** Only Chern-matched `chiral_bdg_sc` ($\chi_{\mathrm{SC}} = -1.0$) lowers the AFM threshold to $J_{K,c}^+ = +1.4740$ (vs. $+2.7226$ for $\chi_{\mathrm{SC}} = +1.0$ and $+1.6661$ for `swave_bdg_sc`; transverse $J_K^\perp$ cooperates with $J_K^z$, halving Ising $J_{K,c}^+ = 2.7067 \to 1.4740$) and opens a clean seam gap (`0.02290` at $J_K = +2.50$, with zero spontaneous period-2 dimerization, `dimer_amp = 4.44e-8`). Both $\chi_{\mathrm{SC}} = +1.0$ and `swave_bdg_sc` condense $\|\mathbf{Z}\| \sim 1.0\text{--}1.35$ while remaining gapless ($\le 5\times 10^{-5}$).
- **Large-slab Calabrese-Cardy CFT (`M3.1`, $L_x = 48, n_y = 12$ in the Velocity-Matched `VM` window at $J_K = 2.20$):** Full-slab real-space entanglement proves that gapping the Chern-matched seam drops total central charge **$c_L + c_R: 2.0012 \to 1.0132$** ($\Delta(c_L+c_R) = -0.9880$, `1.2%` from exact $-1.000$, $\Delta\mathrm{BIC} = +62.60$), whereas Chern-mismatched ($2.0012 \to 2.0104$, $\Delta = +0.0092$) and $s$-wave ($0.9983 \to 1.0033$, $\Delta = +0.0049$) leave edge modes untouched.
- **Avoidance of stacked linear confinement (`M3.1` `Exp-P4`):** With `build_gauge_consistent_l_cut` (vertical in KSL at fixed $x_{\mathrm{KSL}}$, crossing the seam once, routing strictly inside the $U(1)$-exact SC bulk with constant `n_KSL = 2`), pulling a defect along the lateral system on $L_x = 24, n_y = 10$ produces a flat energy plateau in Canonical ($\Delta E(d) \in [0.38416, 0.38466]\,K$, $\sigma_{\mathrm{lat}} = +2.81\times 10^{-5}\,K/a$) and decisive exponential saturation in `VM` (**$\Delta\mathrm{BIC}_{\mathrm{sat/lin}} = +45.51$**), completely avoiding stacked bilayer $\sigma_{\mathrm{str}} L$ string confinement.

### 3.2 `M3.1` Adversarial Redesign, Complex-Bloch Pole FSS, and $127\times$ Chirality Protection

An adversarial audit (`M3.1`) uncovered six flaws in the initial `M3.0-A` finite-size pass (branch-swapped finite-difference velocities, linear-space tail weighting beating against finite-$n_y$ outer-edge tunneling, $n_y = 6$ $s$-wave bulk-floor false positives, horizontal non-gauge $h_z$ KSL cuts, narrow-$n_y$ partial CFT drops, and 2D SCF DIIS resets). Resolving all six introduces the **Velocity-Matched (`VM`) Clean Dirac Window** ($\kappa_{\mathrm{KSLSC}} = 0.30\,K$, $h_z = 0.65\,K$, $t_{\mathrm{SC}} = 0.22\,K$, $\Delta_p = 0.40\,K$, $\mu_\uparrow = -0.44\,K$, $\mu_\downarrow = -2.2\,K$, $\chi_{\mathrm{SC}} = -1.0$; $v_{\mathrm{KSL}} = +0.03604, v_{\mathrm{SC}} = -0.14662$, `4.1:1` ratio vs. `33:1` Canonical) and yields three flagship results (`[EXACT ORACLE]` + `[STATIC-PRESCRIBED]` + `[VARIATIONAL-BOUND]`):

1. **Zero-parameter complex-Bloch pole FSS (`nn_err = 1.31e-16`):** Solving $\det(A_0 + A_{+1} z + A_{-1} z^{-1}) = 0$ yields exact $\xi_{\mathrm{Bloch}} = -1/\ln|z_1|$ and $q_{\mathrm{Re}} = |\arg z_1|$ (`sv_err <= 1.86e-14`). Whenever the 2D aspect-ratio law $\Delta x / \xi_{\mathrm{Bloch}} < n_y / \xi_{\mathrm{bulk}}^{\mathrm{KSL}}$ holds ($\xi_{\mathrm{bulk}}^{\mathrm{KSL}} = 1.571$ Canonical, $1.962$ `VM`), 2D cylinder cross-seam splittings collapse monotonically onto zero-parameter $\xi_{\mathrm{Bloch}}$ to **`-0.11%`** in `VM` ($L_x = 32, n_y = 12$, $\xi_{\mathrm{Bloch}} = 2.772$) and **`+1.22%`** in Canonical ($L_x = 32, n_y = 10$, $\xi_{\mathrm{Bloch}} = 2.196$, confirming the `dx = 1` dip as genuine 2-pole interference $\xi_1 = 2.196$ vs. $\xi_2 = 1.001$).
2. **$127\times$ $\chi = -1$ vortex protection:** On `lx=12, ny=6` Canonical APBC cylinders (`Part 4`), tracking one defect across KSL $\to$ seam $\to$ SC $\pi$-twist $\to$ smooth self-consistent Peierls $m_v = +1$ vortex ($|\Delta_{\mathrm{core}}|/\Delta_p = 0.771$) pins the zero mode ($e_0 = 0.02583 \to 0.00283 \to 0.00039 \to 0.000041 \to 0.000078$) beneath `gap_above = 0.02274`, whereas $\chi_{\mathrm{SC}} = +1.0$ collapses `gap_above` by **$127\times$** (`0.000178`) and `swave_bdg_sc` lacks a core MZM (`gap_above = 0.00735`, higher energy `+0.688` vs. `+0.493`). In `M3.1` `VM` ($n_y = 10, L_x = 12\dots 40$), $\Delta_\infty^{\mathrm{vort}} = +0.02477\,K$ ($\Delta\mathrm{BIC} = +74.5$, MZM $E_0 = 1.84\times 10^{-5}\,K$ vs. $s$-wave CdGM $2.00\times 10^{-3}\,K$).
3. **2D SCF crossover: rigid-seam core vs. vortex-induced seam unzipping (`Exp-P3`):** Using a single equilibrated bulk pairing constant $g_{\mathrm{bulk}}$ and trust-region SVD-Pulay SCF (`conv = 1`, `res < 5e-5`), deep in the gapped regime (Canonical $J_K/J_{K,c}^+ = 1.70$) an adjacent $y_{\mathrm{SC}} = 1$ vortex only dents the seam (`Z_vort/Z_eq = 0.630-0.656`, `0` unzipped columns below $0.5$). Near threshold (`VM` $J_K/J_{K,c}^+ = 1.23$, $J_K = 2.20$), a $y_{\mathrm{SC}} = 1$ vortex opens an intrinsic, size-independent **3-column localized unzipping pocket** (`Z_vort/Z_eq = 0.383, 0.091, 0.383` on $L_x = 20$, healing to `0.954` far away and re-zipping immediately to `0.850` at $y_{\mathrm{SC}} = 2$).

---

## 4. Dynamical Conversion (`U_sec = 0`), Projected Lehmann Spectroscopy, and Entanglement

### 4.1 Four-Gate $U_{\mathrm{sec}} = 0$ Coherent Conversion Ratchet (`[EXACT ED]`)

Static prescribed branch cuts and Peierls vortices always yield zero dynamical transition matrix element ($t_{\mathrm{conv}} \equiv 0$) because $m_v$ is a fixed external parameter. Coupling closed KSL plaquettes to a 2-site/3-site SC with a cyclic $\mathbb{Z}_{2N_{\mathrm{cut}}}$ $4\pi$-periodic quantum Josephson phase-slip rotor ($t_J, E_C > 0$) and eliminating all cross-layer inductive bias ($U_{\mathrm{sec}} = 0.0$, $\dim = 16{,}384$ and $24{,}576$ in `M3.0-B`) proves **four simultaneous selection rules** for coherent same-parity vison-to-vortex conversion (`the four-gate conversion hypothesis`):

1. **Fixed total physical fermion parity** $(-1)^{F_{\mathrm{tot}}}$.
2. **Non-commuting KSL flux dynamics** ($[W_p, H] \neq 0$ via $J_K^\perp > 0$ or $h_z \neq 0$).
3. **Dynamical SC phase slips** ($E_C > 0$ and $t_J > 0$; setting either to zero gives exact nulls `1.23e-13 K` and `1.81e-13 K`).
4. **Breaking residual $\mathbb{Z}_2$ spin-flux parity $C_{2z}^{\mathrm{tot}} = (\prod_k \sigma_k^z)(-1)^{N_\downarrow^{\mathrm{SC}}}$** (called $Q_{\mathbb{Z}_2}$ on 1 plaquette; `H9`): when $J_K^{xz} = h_x = 0$, $C_{2z}^{\mathrm{tot}}$ blocks conversion (`3.02e-14 K` to `6.39e-14 K` on the 8-spin $z$-linked 2-plaquette model, and `7.53e-13 K` for pinned-partner transfer on the 6-spin shared-bond model). Turning on seam spin-orbit Kondo $J_K^{xz} = 0.35$ opens an **11-order-of-magnitude** avoided crossing **`2|t_conv| = 6.073e-3 K`** ($N_c = 4$, $\dim = 16{,}384$) and **`5.464e-3 K`** ($N_c = 6$, $\dim = 24{,}576$), while on the 6-spin shared-bond model single-vison transfer ($W_2 = +1$) preserves $\langle C_{2z}^{\mathrm{KSL}}\rangle = +1$ and already opens `1.92e-7 K` at $J_K^{xz} = 0$ (amplified $580\times$ to `1.11e-4 K` at $J_K^{xz} = 0.25$).

### 4.2 Gate P6 Projected Spectroscopy, `H10`, and Beyond-MFT Entanglement (`[EXACT ED]` + `[VARIATIONAL-BOUND]`)

On minimal seam clusters (`seam_quad_N4`, `ksl_hex_seam_N6plus2`, and `L6..L12` up to $\dim = 32{,}768$):
- **Static MFT vs. `VAP+Jastrow` and `H10`:** At $h_z = 0.25$ on `ksl_hex_N6+2`, multi-flux fluctuations melt $W_p^{\mathrm{ED}}$ to $0.1745\text{--}0.1759$, leaving fixed-flux MFT `0.612 K` above $E_{\mathrm{ED}}$ while SW2 tracks energy to `2.5e-6`. In odd-parity Gate P6 Lehmann spectroscopy (`M3.0-B3`), solving a 2-reference $D_i = +1$ `VAP+Jastrow` generalized eigenproblem lifts doublet-subspace fidelity from `61-75%` to **`83.1%--95.6%`**. Meanwhile, `H10` shows that at $h_x = 0$ an exact symmetry $Q_{\mathrm{bulk}} = \sigma_0^z \sigma_4^z \sigma_5^z$ suppresses $Z_\uparrow = 4.73\times 10^{-33}$ at $V_p = -1.0$, and a small $h_x = 0.05$ breaks $Q_{\mathrm{bulk}}$ to drive a **$9.55\times$ enhancement** ($Z_\uparrow \to 0.3898$).
- **Yao-Qi entanglement (`M3.0-C`):** On `L12_N8plus4` ($\dim = 32{,}768$, exact $[H_{\mathrm{KSL}}, W_p] = 0$), Chern-matched SC preserves a flux-protected window before shifting peak susceptibility to $J_K^* = 1.20\,K$ (vs. $s$-wave immediate Kondo melting at $0.80\,K$). At $J_K = 0$, $D_i = +1$ projection strips spurious static bond-fermion gauge entropy ($\Delta S_{\mathrm{proj}} = -0.69295 \approx -\ln 2$ on `L6`; `-1.52138` on `L8/L10`; `-1.30607` on `L12`), after which physical cross-seam entanglement grows smoothly to `2.717` at $J_K = 3.0\,K$ (near $4\ln 2 = 2.773$), tracked by `VAP+Jastrow` (`2.740` vs. `2.696` at $J_K = 2.5\,K$).

---

## 5. Spin-1/2 vs. Spin-3/2 Lateral Contrast and the Open Spin-3/2 Frontier

### 5.1 Honest Scope Statement (`[OPEN / CONJECTURE]`)

While spin-$1/2$ lateral QSL-SC junctions are deeply solved numerically and analytically through `M3.1` above, **no standalone numerical lateral junction calculation has been run yet for spin-$3/2$ ($j_{\mathrm{eff}} = 3/2$) quadrupolar QSL-SC models**. Rather than fabricating phase boundaries or numerical thresholds, we isolate the exact structural operator contrast (`[PROVED]` + `[OPEN / CONJECTURE]`):

| Property / Mechanism | Dipolar Spin-$1/2$ Lateral Seam (Solved through `M3.1`) | Quadrupolar Spin-$3/2$ Lateral Seam (`[OPEN / CONJECTURE]`) |
| :--- | :--- | :--- |
| **Chirality-locked seam zipper** | Verified: only Chern-matched $\chi_{\mathrm{SC}} = -1.0$ opens $O(1)$ gap and drops $c_L + c_R$ by `-0.9880` (`[VARIATIONAL-BOUND]`). | Expected universally by bulk-boundary framing anomaly (`[OPEN / CONJECTURE]`). |
| **Seam link conservation & threshold $J_{K,c}$** | Generic $J_K^\perp, h_z$, and dispersing $d_j^0$ break $\hat{u}_{ij}^\partial = \mathrm{i}\gamma_i^z d_j^0$, leaving finite $J_{K,c} > 0$ (`H2`, `[VARIATIONAL-BOUND]`). | Fine-tuned de Farias octupolar exchange $T_j^{xyz} = -\Gamma_j^4 \Gamma_j^5$ commutes with all bond links $\hat{u}_{ij}$ and preserves local $\hat{v}_j$ parity, predicting **thresholdless ($J_c = 0^+$) isometric stitching** (`[PROVED]` operator structure; lateral numerics `[OPEN / CONJECTURE]`). |
| **Bulk deconfinement** | Verified flat plateau (`M3.1` `Exp-P4`: $\Delta\mathrm{BIC} = +45.51$). | Expected universally in lateral geometry (`[OPEN / CONJECTURE]`). |
| **STM visibility & projection** | Requires exact $D_i = +1$ projection (eliminating $50\%$ local leakage and $-\ln 2$ / `-1.52` gauge entropy). | Exact isometric projection $Q_v \mathcal{P}_j Q_v = \frac{1}{2} Q_v$ removes dipolar leakage (`[PROVED]` in bulk; lateral finite-size check `[OPEN / CONJECTURE]`). |
| **Dynamical vison-vortex conversion** | Dipolar $J_K^\perp$ naturally supplies flux-flipping dynamics; 4-gate ratchet opens $10^{-3}\text{--}10^{-2}\,K$ avoided crossings (`[EXACT ED]`). | Strict $[H_K, \hat{u}_{ij}] = 0$ **freezes visons completely** in pure octupolar models; dynamical conversion requires adding explicit flux-mixing perturbations (`[PROVED]` selection rule). |

This contrast makes the two models exact theoretical complements: spin-$3/2$ octupolar coupling offers a clean projection-controlled static benchmark, whereas spin-$1/2$ dipolar Kondo naturally supplies the flux-mixing channel mandatory for dynamical vison-to-vortex conversion.

---

## 6. Authoritative Source Files and References


### Primary Literature
- Rahmani, A., Pikulin, D., and Affleck, I. (2015), *Phys. Rev. Lett.* **115**, 166401; O'Brien, E., and Fendley, P. (2018), *Phys. Rev. Lett.* **120**, 206403.
- Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Phys. Rev. X* **10**, 031014.
- de Farias, C. S., de Carvalho, V. S., Miranda, E., and Pereira, R. G. (2020), *Phys. Rev. B* **102**, 075110.
- Kishony, G., and Berg, E. (2021), *Phys. Rev. B* **104**, 235118.
- Freitas, L. R. D., and Pereira, R. G. (2022), *Phys. Rev. B* **105**, L041104.

## Code and Further Reading

- Companion public course curriculum: [Kitaev QSL + Superconductor Track](../../seminars/qsl-superconductor/qsl-sc-problem-statement-and-geometries.html) and [Microscopic Derivations & Materials Track](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html).
- Related published bilayer essays: [Phenomenology, Spin-Bundle EFT, and Physical Projection](kslsc-phenomenology-eft-and-projection-foundation.html) and [Gutzwiller Projection, Jastrow Repair, and Lehmann Benchmarks](kslsc-projection-jastrow-and-wick-benchmarks.html).

