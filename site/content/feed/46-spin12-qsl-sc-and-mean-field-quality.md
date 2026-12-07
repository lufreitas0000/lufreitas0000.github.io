---
id: "qsl-sc-seminar-06-spin12-qsl-sc-and-mean-field"
title: "Spin-1/2 Kitaev--Superconductor Bilayers: When Mean-Field Theory Works and Where It Fails"
subtitle: "Separating five control axes, weak-coupling spin-bundle EFT, and vortex trapping from unphysical gauge leakage, ghosts, and projected spectral benchmarks"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 126
visible: true
kind: "note"
domain: "qsl"
evidence_status: "verified-note"
prerequisites: "Four-Majorana parton decomposition, BCS Bogoliubov-de Gennes theory, and Gutzwiller projection."
conventions: "Natural units $\hbar = k_B = 1$, $K_0 = |K_{\mathrm{Pauli}}| = 1$, chiral three-spin coupling $\kappa_{\mathrm{spin}} = 8\kappa_{\mathrm{Pauli}}$, and AFM Kondo $H_K = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "gutzwiller-projection"
  - "rpa"
  - "vortices"
keywords:
  - "mean-field breakdown"
  - "Gutzwiller ghosts"
  - "VAP+Jastrow"
  - "opposite-parity Lehmann spectroscopy"
  - "Klein-four symmetry"
summary: "Controlled audit of Majorana mean-field theory in stacked spin-1/2 Kitaev-superconductor bilayers: reconciling qualitative phase structure against exact projection oracles, Jastrow bond-sign repair, and opposite-parity tunneling doublets."
---
## Executive Summary and Epistemic Scope

When a two-dimensional (2D) chiral Kitaev spin liquid (QSL) is stacked face-to-face ($AA$-registered) against a 2D superconductor (SC) via vertical Kondo rungs $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$, every site couples two local degrees of freedom that obey the exact same six $\mathfrak{so}(4)$ generators yet play opposite physical roles: the SC top room is a fully physical $4$-state electron Fock space, whereas the KSL bottom room doubles a $2$-state spin-$1/2$ into $4$ Majorana states split by $D_j = \gamma_j^x \gamma_j^y \gamma_j^z \gamma_j^0 = \pm 1$.

Because exact diagonalization (ED) and exact subset-sum Gutzwiller projection $P_G = \prod_j (\mathbf{1} + D_j)/2$ scale exponentially ($N \le 6$ in practice for full-flux bilayer ED), large-torus ($L = 20\text{--}33$) bilayer surveys rely heavily on unprojected Hubbard-Stratonovich plus Lagrange-multiplier (`HS+lambda`) Majorana self-consistent mean-field theory (sc-MFT). Knowing **precisely when `HS+lambda` captures genuine physics and when it fails structurally** is the central methodological lesson of the spin-$1/2$ bilayer program.

Throughout this self-contained synthesis, every claim is tagged by its explicit epistemic warrant (`[PROVED]`, `[EXACT ED]`, `[EXACT ORACLE]`, `[VARIATIONAL-BOUND]`, `[PERTURBATIVE O(J_K^2)]`, `[UNPROJECTED-MF]`, `[LITERATURE]`, and `[OPEN / CONJECTURE]`):

1. **Five control axes and exact algebraic limits (`[PROVED]` + `[UNPROJECTED-MF]`):** Apparent discrepancies across unprojected MF studies collapse once five axes are fixed; `I4` beats `2Rz` unprojected (`-43.39 mK_0/site`) with $D_s \ge 0$, while Kitaev's period-(2,2) unitary $U_{\mathrm{K4}}$ breaks at $J_K, t \neq 0$, making ferromagnetic (FM) and antiferromagnetic (AFM) Kitaev bilayers physically distinct.
2. **Where `HS+lambda` works vs. fails (`[PROVED]` + `[EXACT ORACLE]`):** `HS+lambda` reproduces exact $J_K = 0$ limits, identifies local RPA instabilities ($M_1$-stripe at heavy doping, zero primary FFLO), classifies Cycle-2 SC host symmetries (`s_onsite`, `d+id`, `p+ip`), and reveals qualitative vortex-vison trapping (`-0.0854 K` to `-0.0328 K` vs. `+0.5471 K` to `+0.5996 K` creation across $L = 20\text{--}33$). Yet it fails quantitatively and qualitatively whenever $50\%$ local leakage, zero-weight ghosts ($w = 0$), $+30\text{--}40\%$ projection threshold shifts, $5$-for-$5$ `I4`/`2Rz` PAV inversions, unphysical flat-dimer weak-field loops ($140\times\text{--}320\times$ cubic gap deficit), wrong-sign Gaussian Kitaev bonds, or $550\%\text{--}9{,}826\%$ Yang 2-RDM Wick errors intervene.
3. **Physical repair (`VAP+Jastrow`) and Gate P6 Lehmann spectroscopy (`[PROVED]` + `[EXACT ED]` + `[VARIATIONAL-BOUND]`):** A two-parameter physical exponential Jastrow repairs $100\%$ of wrong-sign Kitaev bonds and recovers `84.6%--99.9%` of the ED-VAP energy gap, while symmetry-closed Block Excitation-Krylov under anticommuting $C_{2x}, C_{2y}$ resolves exact odd-parity tunneling doublets to `0.00024%` gap error and `0.00234%` $Z_{\mathrm{phys}}$ error on $N = 6$ ($\dim = 131{,}072$).
4. **Open $L \ge 20$ thermodynamic spectroscopy (`[OPEN / CONJECTURE]`):** Separating a zero-bias electronic pole on a macroscopic $(1,1)$ vison-vortex composite inside intact $W_p^{\mathrm{far}} \to +1$ bulk from bare $(0,1)$ Caroli-de Gennes-Matricon (CdGM) vortex states remains open beyond $N = 6$ core-only clusters.

---

## 1. Conventions, $\mathrm{SO}(4)$ Kinematics, and Exact Decoupled / $U_{\mathrm{K4}}$ Limits

### 1.1 Canonical Notation and Two Four-State Rooms (`[PROVED]`)

We use natural units $\hbar = k_B = 1$, ferromagnetic Kitaev Pauli unit $K_0 = |K_{\mathrm{Pauli}}| = -K_{\mathrm{Pauli}} = 1$ ($K_{\mathrm{spin}} = 4 K_{\mathrm{Pauli}} = -4$), SC hopping $t = 1$, chiral three-spin coupling $\kappa_{\mathrm{spin}} = 8 \kappa_{\mathrm{Pauli}}$ ($\Delta_{\mathrm{sp}} = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$), and AFM Kondo exchange ($J_K > 0$):
$$
H_{\mathrm{phys}} = K_{\mathrm{Pauli}} \sum_{\langle ij\rangle_a} \sigma_i^a \sigma_j^a
  - \kappa_{\mathrm{Pauli}} \sum_{\langle ijk\rangle_{\mathrm{cyc}}} \sigma_i^a \sigma_j^c \sigma_k^b
  + H_{\mathrm{SC}} + H_K,
\qquad
H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j.
$$
Representing each KSL spin-$1/2$ by four site Majoranas $\gamma_j = (\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z)^T$ ($\{\gamma_j^\mu, \gamma_k^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$; corresponding to Kitaev 2006's $(c_j, b_j^x, b_j^y, b_j^z)$) and packing each conduction electron $(f_{j\uparrow}, f_{j\downarrow})$ into four Majoranas $d_j = (d_j^0, d_j^x, d_j^y, d_j^z)^T$ (Coleman, Miranda, and Tsvelik 1994) produces one eight-Majorana spinor $\Gamma_j = (\gamma_j \mid d_j)^T$. Both rooms share the identical six $\mathfrak{so}(4) \cong \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$ generators $(\hat{\mathbf{L}}_j, \hat{\mathbf{R}}_j)$ (`[PROVED]`):
$$
\text{KSL room: }\; (\hat{\mathbf{L}}_j, \hat{\mathbf{R}}_j) = (\mathbf{S}_j, \mathbf{G}_j^{\mathrm{gauge}}),
\qquad
\text{SC room: }\; (\hat{\mathbf{L}}_j, \hat{\mathbf{R}}_j) = (\mathbf{s}_j, \mathbf{I}_j^{\mathrm{charge/pair}}),
$$
with $D_j = \gamma_j^x \gamma_j^y \gamma_j^z \gamma_j^0 = +1$ projecting out the unphysical KSL $\mathrm{SU}(2)_R$ mirror doublet $\mathbf{G}_j^{\mathrm{gauge}}$ while leaving the entire SC Fock space physical. (Internal labels `Class I` for $S = 1/2$ dipolar bilayers and `Class II` for fine-tuned $j_{\mathrm{eff}} = 3/2$ quadrupolar bilayers are used only when contrasting universality classes.)

### 1.2 Exact Decoupled Limits, Weak-Coupling Oracles, and $U_{\mathrm{K4}}$ Breaking (`[PROVED]` + `[PERTURBATIVE O(J_K^2)]`)

Before any approximation is introduced, four exact structural benchmarks govern the bilayer:

1. **Exact decoupled limit ($J_K = 0$) and weak-Kondo Yosida protection (`[PROVED]` + `[PERTURBATIVE O(J_K^2)]`):** At $J_K = 0$, the KSL sits in the exact $W_p = +1$ zero-flux sector ($\gamma_{\mathrm{TEE}} = \ln 2$, $c_- = -\frac{1}{2}\operatorname{sgn}(\kappa_{\mathrm{Pauli}})$) and the SC sits in its Type-A (fixed proximity $\Delta_0$, explicitly breaking $U(1)_{\mathrm{EM}} \to \mathbb{Z}_2^F$) or Type-B (intrinsic attractive Hubbard $-U_{\mathrm{SC}}\sum_j n_{j\uparrow}n_{j\downarrow}$, exact staggered $\mathrm{SU}(2)_\eta$ SC-CDW degeneracy at $\tilde{\mu} = \mu_B + \frac{1}{2}U_{\mathrm{SC}} = 0$, Dirac threshold $U_c^{\mathrm{Dirac}} \approx 2.23713\,t$) state. For $0 < J_K \ll \Delta_{2v}, \Delta_{\mathrm{SC}}$, every spin flip creates two gapped visons ($\Delta_{2v} \approx 0.2633\,K_0$), keeping the bilayer adiabatically deconfined (`Ising` $\boxtimes$ `sVec`). Second-order Schrieffer-Wolff elimination of the SC gives Yosida-suppressed spin susceptibility ($\Pi_+(\mathbf{0}; \Delta_0 > 0) \to 0$, raising magnetic instability thresholds by $1.129\times$ in $\Pi_+$ and $1.274\times$ at peak $\Pi_-$ for $\Delta_0 = 0.35 K_0$), while integrating out the KSL generates a strictly repulsive onsite Hubbard shift $+3 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{loc}}(0)\, n_{j\uparrow}n_{j\downarrow}$ plus a nearest-neighbor compass exchange $-4 J_K^2 \chi_{\mathrm{KSL}}^{\mathrm{NN}}(0)\sum_{\langle ij\rangle_a} s_i^a s_j^a$.
2. **Period-(2,2) Klein-four unitary $U_{\mathrm{K4}}$ (`[PROVED]`):** On an isolated Kitaev layer ($J_K = 0$), the four-sublattice Klein-four $\pi$-rotation $U_{\mathrm{K4}} = \bigotimes_j \sigma_j^{g_j}$ ($Q_{\mathcal{T}} = \operatorname{diag}(1, \mathbf{O}_{\mathcal{T}}) \in \mathrm{SO}(4)$) preserves every $D_j$ and maps $\hat{H}_{\mathrm{KH}}(K, J) \mapsto \hat{H}_{\mathrm{KH}}(K + 2J, -J)$ (flipping $K_{\mathrm{Pauli}} < 0 \leftrightarrow K_{\mathrm{Pauli}} > 0$ at fixed $\kappa_{\mathrm{Pauli}}$, verified to $\le 6.66 \times 10^{-16}$ across $40$ angles on the $N = 8$ $2\times 2$ torus). Once $J_K, t \neq 0$, **$U_{\mathrm{K4}}$ duality breaks identically**: rotating only KSL spins makes $H_K$ site- and axis-anisotropic, while rotating both layers jointly turns uniform hopping $t$ into bond-dependent $\mathrm{SU}(2)$ spin-orbit hopping. Consequently, **FM and AFM Kitaev bilayers are physically inequivalent**, reversing the sign of the $O(J_K^2)$ induced compass interaction!
3. **Exact isolated-rung vs. strong-Kondo asymptotics (`[PROVED]`):** On an isolated rung ($K = t = 0, N = 1$), exact $D = +1$ ED gives Kondo singlet energy $-\frac{3}{2}J_K$ and level crossing $J_K^* = \frac{2}{3}\sqrt{\mu^2 + \Delta_0^2}$ (`0.5657` at $\mu = -0.6, \Delta_0 = 0.6$), whereas constrained `HS+lambda` MF gives $-\frac{3}{4}J_K$ and $J_K^{*,\mathrm{MF}} = \frac{4}{3}\sqrt{\mu^2 + \Delta_0^2}$ (`1.1314`)---an exact factor of $2$. However, on the 2D lattice at $J_K \gg K_0, t, \Delta_0$, exact strong-Kondo perturbation theory gives $e_{\mathrm{phys}} = -\frac{3}{2}J_K - \frac{t^2}{2J_K} - \frac{3K^2}{8J_K} - \frac{\kappa^2}{2J_K} + \frac{5 K t^2}{12 J_K^2}$, $\langle \sigma_i^\alpha \sigma_j^\alpha\rangle = +\frac{K}{2J_K}\delta_{\alpha\gamma} - \frac{5 t^2}{18 J_K^2}$, and Type-A pair tail $+\frac{2 t^2 \Delta_0}{9 J_K^3}$, yielding **four incompatible exact-to-Gaussian observable ratios $(2, \frac{1}{2}, \infty, \frac{1}{8})$** that disprove any universal factor-of-two rescaling!

---

## 2. Where `HS+lambda` Mean-Field Works: Five Control Axes, RPA, and Cycle-2 SC Hosts

### 2.1 Five Control Axes and Exact Sublattice Coherence (`[PROVED]` + `[UNPROJECTED-MF]`)

Apparent contradictions across earlier unprojected `HS+lambda` bilayer studies disappear completely once **five control axes** are specified: (1) Hamiltonian normalization ($K_{\mathrm{Pauli}}$ vs. $K_{\mathrm{spin}}$ and $+J_K \boldsymbol{\sigma}\cdot\mathbf{s}$), (2) transition criterion (linear Thouless spinodal vs. first-order free-energy crossing vs. open-boundary edge wetting), (3) relative sublattice $\mathrm{SU}(2)_R$ sector (`I4` uniform Kitaev-melted vs. `2Rz` Kitaev-coherent vs. `2Ry`), (4) pairing ensemble (Type A, Type B, Type B + Hartree), and (5) projection status (`unprojected` vs. `PAV` vs. `VAP+Jastrow`).

Under the unitary Nambu adapter $U = \mathrm{diag}(-1, 1, -1, 1)$, honeycomb $A \to B$ hopping becomes $+t M_-^3$ commuting with all spin generators, so any uniform diagonal hybridization $\mathbf{W}_A = \mathrm{diag}(w_0, w_b, w_b, w_b)$ coherently induces $\mathbf{W}_B = -\mathbf{W}_A M_-^3$ and collapses the $8N$ translation-invariant HFB problem to a $16 \times 16$ Bloch matrix. At the baseline ($K_0 = t = 1, \mu = -0.60, \kappa_{\mathrm{Pauli}} = -0.15, \Delta_0 = 0.60$), unprojected thresholds obey the strict hierarchy (`[UNPROJECTED-MF]`):
$$
J_K^{\mathrm{1st,B+H}}(2.7685)
< J_K^{\mathrm{1st,B}}(2.7882)
< J_K^{\mathrm{1st,B,2Rz}}(2.8627)
< J_K^{\mathrm{1st,A}}(2.9682)
< J_K^{\mathrm{1st,A,2Rz}}(3.0413)
< J_c^{\mathrm{bulk}}(3.5248),
$$
while open-boundary ribbons wet strictly earlier along dangling edges: $1.5837\,K_0$ (bearded, $z=1$) $< 2.6976\,K_0$ (zigzag, $z=2$) $< 3.5248\,K_0$ (bulk). Auditing continuous relative sublattice rotation $\mathbf{Z}_B(\theta) = \mathbf{Z}_A(\cos\frac{\theta}{2}\mathbf{1}_4 + \sin\frac{\theta}{2}\, 2\mathsf{R}^z)$ proves that legacy `2Rz` ($u \approx 0.116$) is a **transverse saddle** ($\partial_\theta^2 f_{\mathrm{KKT}} = -0.025411$ [Type A], $-0.023960$ [Type B] at $J_K = 3.2$), whereas uniform `I4` ($u = v = 0$) is the locally stable unprojected minimum ($\partial_\theta^2 f_{\mathrm{KKT}} = +0.018881$ / $+0.018046$, `-43.39` / `-41.22 mK_0/site` lower), yielding strictly non-negative Peierls stiffness $D_s \ge 0$ (`+0.003568` Type A, exact `0.000000` Type B Kondo insulator) and explaining negative fixed-$\mathbf{Z}$ $D_s$ (`-0.0097`/`-0.0135`) as a `2Rz` saddle artifact.

### 2.2 Finite-$\mathbf{q}$ 56-Channel RPA (Zero FFLO) and Doped $M_1$-Stripe (`[UNPROJECTED-MF]` + `[OPEN / CONJECTURE]`)

A 56-channel momentum-resolved static $\mathrm{RPA}(\mathbf{q})$ around the converged KKT saddle (anchored to independent $\Gamma$/$M_3$ finite-difference and Hessian-Jacobian oracles to $\le 2.7 \times 10^{-9}$) establishes:
- **Zero primary linear FFLO instability:** Neither decoupled ($u = 1$) nor uniform strong-Kondo `I4` ($u = 0$) phases soften at $\mathbf{q} \neq 0$. At $\kappa = 0$, only the superheated metastable decoupled spinodal shows a tiny `-3.33 mK_0` (`-0.10%`) Dirac-cone nesting preemption at $\mathbf{q}^* \approx (\pi/4, 0)$. Across all sampled Type-B equilibrium roots, the clamped pairing Stoner criterion stays strictly positive ($\ge +0.242$ decoupled, $\ge +0.5656$ condensed).
- **Doped Type-B heavy-Fermi-liquid $M_1$-stripe ($\\mu \\in [-1.60, -1.43], J_K = 3.2$):** Hole doping melts $\Delta_{\mathrm{SC}} \to 0$ and nests the heavy-fermion Fermi surface at $M_1 = (\pi, 0)$ and $M_2 = (0, \pi)$, producing a converged (`res <= 4.4e-16`) period-2 canted Kondo-SDW stripe `-1.988 mK_0/site` ($L_k = 18$) below uniform `2Rz`, with alternating in-plane spins ($\langle S_j^y\rangle = \mp 0.0379, \langle s_j^y\rangle = \mp 0.0233$), uniform out-of-plane canting, and an induced $\pi$-staggered PDW (`(+1, -1, -1, +1)` site signs, $|\Delta_j| = 0.02232\,K_0$, zero spatial average, off-mesh $E_{\min} = 0.00665\,K_0$). An exact site-local quaternion gauge filter eliminates apparent $M_3 = (\pi, \pi)$ checkerboard solutions ($\mathbf{Z}_2 = -\mathbf{Z}_0$) as pure $\mathrm{SU}(2)_{\mathrm{gauge}}$ re-labelings. Whether the doped $M_1$-stripe survives exact $D_j = +1$ projection remains `[OPEN / CONJECTURE]`.

### 2.3 Cycle-2 SC Hosts: `s_onsite`, `d+id`, and `p+ip` (`[UNPROJECTED-MF]` + `[EXACT ORACLE]`)

Extending the `16x16` bulk `HS+lambda` survey and `t-U-J_SC-V1-V2-J_comp` competition across `16` $s, d, p, f$ pairing channels (cross-checked against an exact 256-dim $N = 4$ Fock oracle to `< 1e-12` and `450/450` TRIM Pfaffian parity checks) uncovers a sharp singlet-vs.-triplet dichotomy (`[UNPROJECTED-MF]`):
- **Spin-singlet exclusion (`s_onsite` and chiral `d+-id`):** Intrinsic 2D spin-singlet SC (`s_onsite` in M1 and repulsive-$U_0$-stabilized chiral `d+-id` in M2 across $t/K \in [0.5, 4.0]$) is mutually exclusive with bulk Kondo screening (sharp 1st-order transition; Kondo hybridization suppresses $\lambda_{\max}^{\mathrm{BCS}}$ by $\sim 10\times$), confirming that bulk Kondo + chiral `d+-id` coexistence requires externally imposed Type-A proximity.
- **Majorana-glue triplet amplification (`p+ip`, `p_x`, `f_triplet_nn`):** All 6 collinear $\mathbf{d} \parallel \hat{\mathbf{z}}$ triplet hosts arrest Kitaev melting ($u \neq 0$) in `2Rz`, where coherent Kitaev bonds ($u \approx 0.11$) act as a longitudinal-triplet linear source amplifying subcritical NN triplet interactions ($\lambda_{\max}^{\mathrm{BCS}} = 0.13\text{--}0.47 < 1$) into coexisting Kondo-triplet condensates ($|\Delta| = 0.033\text{--}0.131$).
- **Exact chiral reciprocity and valley-chirality selection:** Both chiral hosts obey exact $\kappa \leftrightarrow -\kappa$ / $d+\mathrm{i}d \leftrightarrow d-\mathrm{i}d$ and $p+\mathrm{i}p \leftrightarrow p-\mathrm{i}p$ reciprocity (`< 1e-15`), induce spontaneous $\kappa = 0$ KSL bond chirality at $J_K = 4.0$ ($v_{\mathrm{NNN}} = \pm 6.619 \times 10^{-4}$ for melted $d\pm\mathrm{i}d$ vs. $\mp 7.536 \times 10^{-4}$ for coherent $p\pm\mathrm{i}p$), and exhibit **opposite chiral threshold splitting signs** ($\Delta J_c(p\pm\mathrm{i}p) = +0.1203\,K$ vs. $\Delta J_c(d\pm\mathrm{i}d) = -0.1550\,K$ at $\Delta_0 = 0.6, \kappa = +0.15$) because $C_3$ angular harmonics satisfy $l = +2 \equiv -1 \pmod 3$, matching `d+id` and `p-ip` valley chiralities to $+\kappa$.

---

## 3. Where `HS+lambda` Fails: Leakage, Zero-Weight Ghosts, Threshold Shifts, and Weak-Field Paradoxes

### 3.1 Exact Leakage Parabola, Elitzur's Rule, and Zero-Weight Odd-Parity Ghosts (`[PROVED]`)

Applying $P_G = \prod_j (\mathbf{1} + D_j)/2$ to an $8N$-Majorana Gaussian state $|\Phi(\Omega)\rangle$ obeys four exact theorems (cross-checked to `< 1e-13` across Fock trace, Pfaffian subset-sum $w_{\mathrm{Pf}} = 2^{-N}\sum_S \operatorname{Pf}(\Omega|_S)$, and spin-aligned Thouless-Onishi oracles):

1. **Positive-Casimir duality and $50\%$ local leakage:** $\hat{\mathbf{R}}_j^2 = \hat{\mathbf{G}}_j^2 = \frac{3}{4} P_{-,j}$ identically, and local unphysical occupancy obeys
   $$
   \ell_j = \frac{1}{2} - 2\|\mathbf{m}_j\|_2^2 + 2\|\mathbf{q}_j\|_2^2,
   $$
   where $\mathbf{m}_j = \langle\hat{\mathbf{L}}_j\rangle$ ($\|\mathbf{m}_j\|_2 \le 1/2$) and $\mathbf{q}_j = \langle\hat{\mathbf{R}}_j\rangle$. Enforcing the KKT constraint $\mathbf{q}_j = \mathbf{0}$ drives factorized classical magnets ($\|\mathbf{m}_j\|_2 = 1/2$) to $\ell_j = 0$, yet leaves **every unpolarized spin liquid pinned at $\ell_j = 50\%$ unphysical occupancy**.
2. **Elitzur's rule (`[PROVED]`):** Since $\{\mathbf{Z}_j, D_j\} = 0$, bare hybridization vanishes identically in every physical state: $\langle\mathbf{Z}_j\rangle_{\mathrm{phys}} \equiv \mathbf{0}$ (Elitzur 1975).
3. **Zero-weight Gutzwiller ghosts ($w = 0$):** Even with $\max|\mathbf{q}_j| < 10^{-14}$, any Gaussian state factoring into a decoupled cluster $C$ with odd cluster parity $\prod_{j\in C} D_j = -1$ has $w(\Omega) = \langle\Phi|P_G|\Phi\rangle \equiv 0$ identically. Verified witnesses include: (i) the **FM Heisenberg dimer ghost** ($\eta = -1$ energy $-3J$ violating exact triplet $-J$) and its $N = 4$ two-copy even-global-parity twin ($-6J < -2J$); (ii) the **uniform PBC $N = 4$ torus** (Pedrocchi, Chesi, and Loss 2011); (iii) half of the $8$ dangling-bond vacua of the $N = 6$ open hexagon; and (iv) the **six-site decoupled Kekule-O ghost plaquette** at $K_{\mathrm{Pauli}} = -1, \Gamma \ge +0.45$ ($w_{\mathrm{hex}} \le 1.1\times 10^{-16}$, artificially sitting `-0.041` to `-0.073`/site below the uniform QSL).
4. **Essential inter-flux mixing:** At finite $J_K$, $+J_K \sigma_0^z s_0^z$ connects $W_p = +1$ and $W_p = -1$ spin states with matrix element $+J_K/2$. Freezing $W_p = +1$ on $N = 6$ misses `+0.350 K_0/site` at $J_K = 1.5$ and `+2.293 K_0/site` at $J_K = 3.0$.

### 3.2 $+30\text{--}40\%$ Projection Threshold Shifts and the Weak-Field Cubic Gap Paradox (`[EXACT ORACLE]` + `[VARIATIONAL-BOUND]`)

Leakage asymmetry between $\ell_j = 50\%$ QSLs and $\ell_j = 0\%$ product magnets systematically biases unprojected `HS+lambda` phase boundaries (`[EXACT ORACLE]`):
- **Pure-Kitaev and extended-Kitaev shifts:** On the $N = 8$ pure-Kitaev torus at $h_{[111]} = 0.38$, the polarized product state wins unprojected (`-0.8800` vs. `-0.8656`), yet exact projection drops the QSL to `-0.9979` (`-0.1179`/site reversal). Consequently, unprojected field transitions $h_c^{\mathrm{MF}} \approx 0.332$ shift **$+30\text{--}40\%$ upward** to $h_c^{\mathrm{proj}} \approx 0.45\text{--}0.50$. Along the $\alpha\text{-}\mathrm{RuCl}_3$ ray ($K = -1, \Gamma' = -0.10$), removing $\sim 50\%$ QSL leakage drops $E_{\mathrm{VAP}}^{\mathrm{QSL}}$ by `-0.54` to `-0.66`/site (`-1.5561` vs. product Zigzag `-1.0604` and ED `-1.6323` at $\Gamma = 0.65, N = 12$).
- **Weak-field cubic gap paradox (`[PROVED]` + `[EXACT ED]`):** In a weak $[111]$ field at $K_{\mathrm{Pauli}} = -1, J_K = 0$, exact 15-digit elliptic closure via Borwein's constant $W_3(1) = 1.574597\dots$ ($v = W_3(1)/3$, $2E_g = 4|K|v = 2.099463\,|K|$) gives $\chi_{\mathrm{MF}}^{\mathrm{Pauli}} = 0.753620\,|K|^{-1}$ and $c_{\mathrm{MF}}^{\mathrm{cont}} = \lim_{h\to 0}\Delta_{\mathrm{can}}(h)/h^3 = 10.641800\,|K|^{-2}$ because auxiliary KKT sc-MFT routes third-order loops through rigid flat gauge dimers ($2E_g \approx 2.0995|K|$) and the unphysical counter-field $H_\lambda$ ($P_G H_\lambda P_G \equiv 0$). Exact $N = 18$ spin ED ($\chi_{\mathrm{ED}}^{[111]} = 3.343039$, thermodynamic $\sim 4.11$) and full-$Q$ virtual two-vison perturbation theory ($\Delta_{2v} \approx 0.2633|K|$, $\Delta_K/h^3 \in [1477, 3430]$) sit **$4.44\times\text{--}5.45\times$ higher in $\chi_0$ and $140\times\text{--}320\times$ higher in $\Delta_K/h^3$**!

---

## 4. Static $8N$ Vortex-Vison Trapping vs. the projection verification gate Oracles, `VAP+Jastrow`, and Gate P6 Spectroscopy

### 4.1 Spin-Bundle EFT, $\kappa = 0$ Zero-$\pi$-Flux Theorem, and Static $8N$ Trapping (`[PROVED]` + `[UNPROJECTED-MF]`)

In the infrared, the chiral KSL + SC bilayer is governed by a **spin-bundle-twisted $\mathbb{Z}_2$ gauge EFT** on excised spacetime $M \setminus L$ (never Abelian $K$-matrix Chern-Simons-Higgs, since $d_\sigma = \sqrt{2}$, $c_- = \pm 1/2$, and $\bar{\chi}\gamma^\mu\chi \equiv 0$):
$$
S_{\mathrm{EFT}} = \int_{M \setminus L}\mathrm{d}^3 x\,\frac{\mathrm{i}}{2}\bar{\chi}\bigl(\gamma^\mu D_\mu^{(\eta+a)} + m_\chi\bigr)\chi
+ \int_{M \setminus L}\left[\frac{2}{2\pi} a \wedge \mathrm{d}b + \frac{c_-^{\mathrm{UV}}}{96\pi}\operatorname{Tr}\!\left(\omega\wedge\mathrm{d}\omega + \frac{2}{3}\omega^3\right)\right],
$$
with meridional holonomy $\exp(\mathrm{i}\oint_{\mu_L} a) = -1$, core-regulated Jackiw-Rossi MZM length $\xi_{\mathrm{MZM}} = |K_{\mathrm{Pauli}}|/(6|\kappa_{\mathrm{Pauli}}|)$, and double-cover monodromy $\mathcal{H}_{\mathcal{C}}(n_v, m_v) = (-1)^{n_v + m_v}\mathbf{1}_4$ canceling for co-centered $(1,1)$ composites.

At weak Kondo coupling ($J_K \ll \Delta_{2v}$) around an isolated vison ($W_{p_0} = -1$) beneath a six-site $s$-wave SC hexagon (`4,096`-state Fock ED `< 1e-12`), exact Schrieffer-Wolff perturbation theory proves the **$\kappa = 0$ zero-$\pi$-flux obstruction (`[PROVED]`)**: gauge invariance preserves $C_6^{\mathrm{so}}$ and $\{C_{2x}, C_{2y}\}$, forbidding spin-orbit hopping and locking $t_{m,m+1}^{\mathrm{eff}} = t + \delta t \in \mathbb{R}$ so $\Phi_{\mathrm{eff}} \equiv 0 \pmod{2\pi}$ to all finite orders! Instead, the SC detects the vison through $O(J_K^2)$ Kitaev exchange (bond drop `0.52487 -> 0.48387` at $\kappa = 0$), $O(J_K^3\kappa)$ Haldane corner flux (`0.11186 -> 0.04121` at $\kappa_{\mathrm{Pauli}} = 0.10$), and $O(J_K^6)$ direct $W_{p_0}$ ring exchange. Unprojected `HS+lambda` bypasses this theorem only by condensing $\mathbf{Z} \neq 0$ (pre-fixing a $\mathbb{Z}_2$ gauge branch cut in the Schur complement $\Sigma_{\mathrm{KSL}}(\omega)$, yielding a $14.2\times$ ZBP at $\kappa \neq 0$).

In the **real-space $8N$ static `HS+lambda` solver** across **39 converged primary tori ($L = 20\text{--}33$)** (`[UNPROJECTED-MF]`):
- **Binding vs. creation:** Matched four-sector energies ($E_{\mathrm{int}} = E_{11} - E_{10} - E_{01} + E_{00}$ vs. $\Delta E_{m|v} = E_{11} - E_{01}$) yield **attractive vortex-vison binding between `-0.08540 K` and `-0.03283 K`**, while **vortex-conditioned vison-pair creation remains strictly endothermic between `+0.54705 K` and `+0.59960 K`** (and $\Delta F_{\mathrm{create}\mid\mathrm{vortex}} \ge +0.4058\,K_0 > 0$ across $T = 0$ and all $88$ finite-$T$ solutions). Thus $\Delta E_{\mathrm{int}} < 0$ never implies spontaneous vison nucleation.

### 4.2 the projection verification gate Projection Oracles, `VAP+Jastrow`, and Yang 2-RDM Wick Failure (`[EXACT ED]` + `[VARIATIONAL-BOUND]`)

Auditing `HS+lambda` against exact `N = 2, 4, 6` Pfaffian, Jordan-Wigner Fock, and full-flux sparse ED oracles (`< 1e-13`, `internal verification updates, the projection verification gate) exposes five sharp failures of unprojected and fixed-parent `PAV` states (the projection verification gate Gates `P1-P6`):

1. **Universal 5-for-5 `I4` vs. `2Rz` PAV inversion:** Across all 5 condensed geometries ($N = 2, 4, 6$ at $J_K = 3.0, 5.0$), `I4` wins unprojected by `-7.4` to `-34.9 mK_0/site` via unphysical $+\langle\mathbf{G}_A\cdot\mathbf{G}_B\rangle > 0$, yet after $D_j = +1$ projection `2Rz` beats `I4` by `-16.2` to `-80.6 mK_0/site` (`N = 4` Type B at $J_K = 3.0$: modulated parents beating `I4` by `264-344 mK_0/site` unprojected collapse to `0.0000`/`0.0509` fidelity under $P_G$, while `I4` wins projected by `597-932 mK_0/site`).
2. **Overestimated $J_K^{\mathrm{1st}}$ and `lam=OFF` vs. `lam=ON`:** Unprojected saddles stay decoupled at $J_K = 1.5$ ($N=2,6$) and $J_K = 3.0$ ($N=4$) after physical ED has already condensed (`W_p^ED = 0.003` at $N=6, J_K=1.5$), and `lam=OFF` beats `lam=ON` in $E_{\mathrm{PAV}}$ (`-0.0138 K_0/site`), proving the need for Variation After Projection (`VAP`).
3. **Universal wrong-sign Kitaev bond in Gaussian `VAP`:** Re-optimizing the 10-parameter Gaussian parent *after* $P_G$ (`VAP`) beats all PAV controls on `31/33` points, yet **universally yields a negative (AFM) Kitaev bond** (`-0.040` vs. ED `+0.115` on $N = 4$ Type A, $J_K = 3.0$) due to Pauli antisymmetry.
4. **Two-parameter physical exponential Jastrow repair (`VAP+Jastrow`):** Applying a zero-leakage Jastrow inside $\mathcal{H}_{\mathrm{phys}}$ (Capello *et al.* 2005),
   $$
   |\Psi_{\mathrm{VAP+J}}\rangle = \exp\bigl(\eta_K B_K + \eta_J B_{\mathrm{Kondo}}\bigr)\, P_G |\Phi_{\mathrm{VAP}}\rangle,
   \qquad
   B_K = \sum_{\langle ij\rangle_\alpha} \sigma_i^\alpha\sigma_j^\alpha,
   \qquad
   B_{\mathrm{Kondo}} = \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j,
   $$
   stays strictly variational on `33/33` points, **flips $100\%$ of Kondo-regime Kitaev bonds back to positive FM ED sign** (`+0.107` vs. ED `+0.115`), recovers **`98.9%--99.9%`** ($N=2$) and **`84.6%--97.1%`** ($N=4$) of the ED-to-VAP gap for $J_K \ge 2.5$, and captures `73.1%--79.3%` of exact 2nd-order PT at weak $J_K$.
5. **Kondo-Mott breakdown of Gaussian Wick factorization (`550%--9,826%`) and Type-B $N_e$ switching:** Once Kondo singlets suppress double occupancy, the exact physical Yang pair eigenvalue collapses to $\lambda_0^{\mathrm{Yang}} = 0.0036\text{--}0.0383$ while Gaussian Wick $C_{\mathrm{Wick}}$ stays at the $\frac{1}{4}$ floor (`550%--9,826%` Frobenius error; `21-24%` in `N=6` PAV), and exact $N = 4$ Type-B ED switches particle-number sectors $N_e = 6 \to 4$ by $J_K = 3.0$.

### 4.3 Gate P6 Opposite-Parity Lehmann Spectroscopy ($N = 2, 4, 6$) and the Open $L \ge 20$ Frontier

Scanning tunneling spectroscopy probes opposite-parity transitions in $\mathcal{H}_{\mathrm{phys}}$ via $\Delta E_{\mathrm{phys}} = E_0^{\mathrm{odd}} - E_0^{\mathrm{even}}$ and the spin-averaged Lehmann spectral weight $Z_{\mathrm{phys}}(j)$. Even when $\kappa \neq 0$ and complex vortices break time reversal, global joint $\pi$-spin rotations commute with $H_{\mathrm{phys}}$ on every even-$N$ bilayer and satisfy (`[PROVED]`):
$$
\bigl[C_{2\alpha}, H_{\mathrm{phys}}\bigr] = 0 \quad (\alpha \in \{x, y\}),
\qquad
C_{2x} C_{2y} = (-1)^{N + N_e}\, C_{2y} C_{2x}.
$$
In odd electron parity ($N_e$ odd), $C_{2x}$ and $C_{2y}$ **anticommute**, enforcing an exact Kramers-like odd-parity doublet ($d_{\mathrm{odd}} \ge 2$) without time reversal. Consequently, single-state `VAP+Jastrow` locks onto one doublet partner and suffers **`44.1%--79.1%` $Z_{\mathrm{phys}}$ errors across `15/17` benchmarks** ($N = 2, 4, 6$). Closing a **Block Projected Excitation-Krylov** basis under $\{I, C_{2x}, C_{2y}, C_{2x}C_{2y}\}$ captures exact `(2,4)`, `(2,2)`, `(1,2)` multiplets, satisfies anticommutation sum rules to `<= 1.6e-15`, clears `17/17` benchmarks within `0.0336%` ($\Delta E_{\mathrm{phys}}$) and `0.0231%` ($Z_{\mathrm{phys}}$), and on the $N = 6$ open hexagon ($\dim = 131{,}072$/parity, $J_K = 3.0$) achieves **`0.00024%` gap error and `0.00234%` $Z_{\mathrm{phys}}$ error inside just `108` / `132` basis states** (`0.082%--0.101%` of $\mathcal{H}_{\mathrm{phys}}$)!

On $N = 6$ full-flux ED (`[EXACT ED]`): at unbiased $J_K = 0.8$ ($h_W = 0$), $\langle W_p\rangle = +0.9016$ and $\Delta E_{\mathrm{phys}} = +0.3853\,K_0$; threading an $m_v = +1$ vortex collapses $\Delta E_{\mathrm{phys}}$ by $5.7\times$ to `+0.0677 K_0` and drops $\langle W_p\rangle$ by `-0.468`. At $J_K = 1.0$ under pinning fields $h_W = \pm 0.3$, parity gaps drop sequentially `(0,0): 0.3344 -> (1,0): 0.1646 -> (0,1): 0.0973 -> (1,1): 0.0731 K_0` while $Z_{\mathrm{phys}}$ jumps **`124x--493x`** above pinned `(0,0)` (`0.0001374` rising to `0.01703` `(1,0)`, `0.02234` `(1,1)`, `0.06777` `(0,1)`), with pinned binding `-0.15571 K_0` (even) and `-0.01002 K_0` (odd) (`-0.14507 K_0` even vs. `+0.01821 K_0` odd after subtracting $-h_W\langle W_p\rangle$).

**Why thermodynamic $L \ge 20$ projected spectroscopy remains open (`[OPEN / CONJECTURE]`):** On a single six-site hexagon, all six vertices lie inside the vortex core with no distant bulk plaquettes, so *both* $(1,1)$ and bare $(0,1)$ exhibit collapsed gaps and enhanced $Z_{\mathrm{phys}}$. Certifying whether a macroscopic $(1,1)$ composite hosts a true zero-bias electronic pole ($\Delta E_{\mathrm{phys}} \to 0, Z_{\mathrm{phys}}(\omega=0) > 10^{-2}$) inside an intact topological bulk ($\langle W_p^{\mathrm{far}}\rangle > +0.90$) while bare $(0,1)$ remains gapped at the CdGM spacing requires scaling symmetry-closed projected spectroscopy (`VAP+Jastrow` + Block-Krylov / VMC / tensor networks) onto $L \ge 20$ defect tori.

---

## 5. Authoritative Source Files and References


### Primary Literature
- Yang, C. N. (1962), *Rev. Mod. Phys.* **34**, 694-704; Caroli, C., de Gennes, P. G., and Matricon, J. (1964), *Phys. Lett.* **9**, 307-309.
- Elitzur, S. (1975), *Phys. Rev. D* **12**, 3978-3982; Fradkin, E., and Shenker, S. H. (1979), *Phys. Rev. D* **19**, 3682-3697.
- Jackiw, R., and Rossi, P. (1981), *Nucl. Phys. B* **190**, 681-691; Read, N., and Green, D. (2000), *Phys. Rev. B* **61**, 10267-10297.
- Coleman, P., Miranda, E., and Tsvelik, A. M. (1994), *Phys. Rev. B* **49**, 8955-8982.
- Capello, M., Becca, F., Fabrizio, M., Sorella, S., and Tosatti, E. (2005), *Phys. Rev. Lett.* **94**, 026406.
- Kitaev, A. (2006), *Ann. Phys.* **321**, 2-111; Baskaran, G., Mandal, S., and Shankar, R. (2007), *Phys. Rev. Lett.* **98**, 247201.
- Pedrocchi, F. L., Chesi, S., and Loss, D. (2011), *Phys. Rev. B* **84**, 165414; Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Ann. Phys.* **326**, 2793-2826.
- Borwein, J. M. *et al.* (2012), *Ramanujan J.* **26**, 109-132; Kimchi, I., and Vishwanath, A. (2014), *Phys. Rev. B* **89**, 014414; Chaloupka, J., and Khaliullin, G. (2015), *Phys. Rev. B* **92**, 024413.
- Burnell, F. J. (2018), *Annu. Rev. Condens. Matter Phys.* **9**, 307-327; Seifert, U. F. P., Meng, T., and Vojta, M. (2018), *Phys. Rev. B* **97**, 085118; Wang, J., Normand, B., and Liu, Z.-X. (2019), *Phys. Rev. Lett.* **123**, 197201.
- de Farias, C. S. *et al.* (2020), *Phys. Rev. B* **102**, 075110; Pereira, R. G., and Egger, R. (2020), *Phys. Rev. Lett.* **125**, 227202; Kishony, G., and Berg, E. (2021), *Phys. Rev. B* **104**, 235118.
- Bauer, T., Freitas, L. R. D., Pereira, R. G., and Egger, R. (2023), *Phys. Rev. B* **107**, 054432; Lin, S.-Z. (2024), *Phys. Rev. Research* **6**, 023224; Saheli, S. G. *et al.* (2024), *Phys. Rev. B* **109**, 014407.

## Code and Further Reading

- Companion public course curriculum: [Kitaev QSL + Superconductor Track](../../seminars/qsl-superconductor/qsl-sc-problem-statement-and-geometries.html) and [Microscopic Derivations & Materials Track](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html).
- Related published bilayer essays: [Phenomenology, Spin-Bundle EFT, and Physical Projection](kslsc-phenomenology-eft-and-projection-foundation.html) and [Gutzwiller Projection, Jastrow Repair, and Lehmann Benchmarks](kslsc-projection-jastrow-and-wick-benchmarks.html).

