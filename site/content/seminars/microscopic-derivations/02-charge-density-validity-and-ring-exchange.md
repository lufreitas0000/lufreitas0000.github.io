---
id: "microscopic-charge-density-validity-and-ring-exchange"
sequence_total: 4
sequence_index: 2
sequence_title: "From Correlated Electrons to Spins"
sequence_group: "microscopic-spin-models"
topic_code: "MIC-102"
track_id: "microscopic-derivations"
title: "Dressed Charge & Ring Exchange"
subtitle: "Constructing the same-gauge spin-dependent charge-density operator around $\\mathbb{Z}_2$ vortices, separating $g \\to 0$ Taylor parity from complex-$g$ branch points and $j_{\\mathrm{eff}} = 3/2$ intruder crossings, and quantifying sixth-order plaquette ring exchange $W_p$"
order: 20
visible: true
module_mode: "sequence"
evidence_status: "verified-note"
revised_at: "2026-12-08"
prerequisites: ""
conventions: "Natural units $\\hbar = 1$. Canonical spin-$1/2$ bond convention $H_{\\mathrm{bond}} = \\mathbf{S}_i^T \\mathbf{J}_\\gamma \\mathbf{S}_j$ ($S_i^a = \\sigma_i^a / 2$) in eV or meV. Same-gauge dressed hole imbalance $\\delta\\bar{N}_i^{\\mathrm{eff}} = P_0 e^S (\\bar{N}_i - \\mathbf{1}) e^{-S} P_0$ satisfies $\\delta N_i^{\\mathrm{elec,eff}} = -\\delta\\bar{N}_i^{\\mathrm{eff}}$ and physical electric charge excess $\\rho_i = +e\\,\\delta\\bar{N}_i^{\\mathrm{eff}}$ ($e > 0$). Adiabatic path $H(g) = H_0 + gV$ interpolates from atomic limit ($g = 0$) to physical hopping ($g = 1$). Hexagon edges $(0,1)\\dots(5,0)$ carry bond types $(x,y,z,x,y,z)$, defining commuting plaquette flux $W_p^{\\mathrm{true}} = \\sigma_0^y \\sigma_1^z \\sigma_2^x \\sigma_3^y \\sigma_4^z \\sigma_5^x$."
tags:
  - "kitaev-materials"
  - "charge-density"
  - "perturbation-theory"
  - "ring-exchange"
  - "quadrupole"
  - "quantum-spin-liquids"
keywords:
  - "dressed charge density operator"
  - "gauge-connection identity"
  - "vortex electric quadrupole"
  - "BDL convergence radius"
  - "j_eff = 3/2 intruder state"
  - "open-wedge background artifact"
  - "Kramers hexagon ring exchange"
  - "Kitaev plaquette flux W_p"
related_modules:
  - "microscopic-spin-half-derivation"
  - "microscopic-spin-three-halves-quartets-and-materials"
source_links:
  - label: "Kitaev (2006), Ann. Phys. 321, 2"
    url: "https://arxiv.org/abs/cond-mat/0506438"
  - label: "Bravyi, DiVincenzo & Loss (2011), Ann. Phys. 326, 2793"
    url: "https://arxiv.org/abs/1105.0675"
  - label: "Winter et al. (2016), Phys. Rev. B 93, 214431"
    url: "https://arxiv.org/abs/1603.02548"
  - label: "Pereira & Egger (2020), Phys. Rev. Lett. 125, 227202"
    url: "https://arxiv.org/abs/2008.05334"
  - label: "Freitas et al. (2024), npj Quantum Materials 9, 33"
    url: "https://arxiv.org/abs/2311.15750"
figures:
  - src: "../../assets/img/seminars/cover-mic-charge-and-ring.svg"
    alt: "Minimalist warm-vellum triptych showing two edge-sharing octahedral ligand diamonds with interfering rose and cobalt ninety-degree superexchange paths, a sixth-order rose ring-exchange circulation loop around a honeycomb plaquette with a central charge dipole, and the perturbative Mott gap."
    caption: "Dressed charge redistribution and sixth-order ring exchange: at left, two edge-sharing ligand diamonds (rose and sky tints) join two charcoal transition-metal ions through interfering solid rose and dashed cobalt $90^\\circ$ superexchange pathways; at center, six oriented rose arrows circulate around a single bond-colored honeycomb hexagon enclosing a rose–cobalt dressed-charge dipole mark; at right, a dashed vertical gap line separates the upper rose Hubbard charge-transfer manifold from the lower charcoal-outlined Mott spin subspace."
    kind: "flagship"
    max_width: "100%"
    placement: "fullwidth"
  - src: "../../assets/img/seminars/md-m2-charge-density-validity-and-ring.png"
    alt: "Three-panel data figure showing (a) the complex-g convergence plane for the exact Hubbard dimer with branch points at g = +/- 5i versus conservative BDL disk R_BDL = 0.625 and 66-state alpha-RuCl3 low-SOC intruder callout, (b) physical-hopping g = 1 truncation errors across 66-state bonds and 608-state versus 816-state NN-NNN triangles, and (c) the 924-state Kramers hexagon W_p Frobenius share on a logarithmic scale."
    caption: "Physical-hopping validity, dressed charge density, and sixth-order ring-exchange audits: (a) complex-$g$ plane of the two-site Hubbard dimer ($U = 4\\text{ eV}, t = 0.2\\text{ eV}$) contrasting exact branch points at $g = \\pm 5\\mathrm{i}$ against the conservative BDL disk $R_{\\mathrm{BDL}} = 0.625$, paired with the separate $66$-state $\\alpha\\text{-}\\mathrm{RuCl}_3$ low-SOC intruder callout ($\\sigma_{\\min} \\approx 1.1 \\times 10^{-14}$); (b) physical-hopping ($g = 1$) relative errors contrasting $66$-state $\\alpha\\text{-}\\mathrm{RuCl}_3$ and $\\mathrm{Na}_2\\mathrm{IrO}_3$ bonds ($2.0\\%\\text{–}2.2\\%$ at fourth order) against third-order dressed hole-imbalance $\\delta\\bar{N}$ errors (printed as $\\delta\\tilde{N}$ on the biased label) across $608$-state charge-denominator triangles ($5.5\\%$ biased, $27.9\\%\\text{–}34.7\\%$ unbiased odd-$t_2'$) and the $816$-state finite-SOC Freitas triangle ($96.0\\%$ at $\\lambda_{\\mathrm{SOC}} = 0.15\\text{ eV}$); (c) on the phenomenological $924$-state Kramers hexagon ($B_e \\equiv \\sigma_e^{\\gamma_e}\\sigma_{e+1}^{\\gamma_e}$), non-commuting weight-$6$ strings carry $97.96\\%$ of $\\|H_{\\mathrm{ring}}^{(6)}\\|_F^2$ ($97.97\\%$ combined with the commuting outward flux $W_p^{\\mathrm{true}}$), leaving $W_p^{\\mathrm{true}}$ with only $0.0123\\%$ ($\\alpha\\text{-}\\mathrm{RuCl}_3$-scale) to $0.0019\\%$ ($\\mathrm{Na}_2\\mathrm{IrO}_3$-scale) across $2{,}080$ active Pauli strings."
    kind: "data-plot"
    max_width: "100%"
    placement: "fullwidth-bottom"
summary: "How virtual charge fluctuations dress a Mott-insulating Kitaev magnet—and where strong-coupling perturbation theory breaks down: deriving the same-gauge spin-dependent charge-density operator and vortex electric quadrupole, auditing physical-hopping ($g = 1$) accuracy against complex-$g$ branch points and $j_{\\mathrm{eff}} = 3/2$ intruder crossings, and quantifying sixth-order plaquette ring exchange $W_p$."
glossary_terms:
  - "schrieffer-wolff"
  - "low-energy-projection"
  - "z2-vison"
  - "feshbach-schur-resolvent"
  - "mott-insulators-local-moments"
  - "gamma8-quartet"
  - "hubbard-kanamori-multiplets"
  - "kitaev-honeycomb-model"
---

Matching a perturbative Taylor coefficient to sixteen decimal places as hopping $g \to 0$ proves only that your derivative at the atomic limit is exact—nothing more. It tells you neither whether the series still converges at physical hopping $g = 1$, nor whether an excited $j_{\mathrm{eff}} = 3/2$ **intruder state** crosses into the ground manifold along the way, nor how accurately a low-order operator tracks the real electronic charge shadow inside a Mott insulator.

Closing that gap requires testing strong-coupling expansions at physical hopping $g = 1$ on exact multi-site Fock spaces: constructing the same-gauge dressed charge-density operator around $\mathbb{Z}_2$ vortices, tracking adiabatic subspace continuity across complex-$g$ branch points and intruder crossings, and measuring how much sixth-order ring exchange actually projects onto the Kitaev plaquette flux $W_p$.

## 1. Same-gauge dressed charge density and vortex electric quadrupoles {#dressed-charge-density}

Even deep inside a Mott insulator where every ion holds one $t_{2g}$ hole on average, virtual three-site hopping loops around a nearest-neighbor / next-nearest-neighbor (NN–NNN) triangle $(j, k, l)$—with apex $l$, $x$-bond $(j, l)$, $y$-bond $(k, l)$, and NNN bridge $t_2'$ across $(j, k)$—cast a spin-dependent **electrostatic charge shadow** onto the lattice (MIC-102-F01). Because any low-energy observable must be transformed by the *identical* canonical Schrieffer–Wolff unitary $U_{\mathrm{eff}} = e^{-S} P_0$ that block-diagonalizes $H_{\mathrm{eff}} = U_{\mathrm{eff}}^\dagger H U_{\mathrm{eff}}$, the dressed hole imbalance reads

$$
\begin{aligned}
\delta\bar{N}_i^{\mathrm{eff}} &\equiv P_0 e^S \bigl(\bar{N}_i - \mathbf{1}\bigr) e^{-S} P_0, \\[4pt]
\delta N_i^{\mathrm{elec,eff}} &= -\delta\bar{N}_i^{\mathrm{eff}},
\qquad
\rho_i = +e\,\delta\bar{N}_i^{\mathrm{eff}} \;\;(e > 0).
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-mic102-schrieffer-wolff" markdown="1">
<summary>Wiki · Same-gauge Schrieffer–Wolff operators</summary>

Every physical observable projected into the low-energy spin manifold must be conjugated by the exact same canonical generator $e^S$ that block-diagonalizes $H_{\mathrm{eff}}$—otherwise $g$-dependent gauge-connection commutators corrupt matrix elements. <a class="glossary-wiki-link" data-glossary-term="schrieffer-wolff" href="../../notes/feed/schrieffer-wolff-perturbation-theory.html">Read Wiki note →</a>

</details>

On the three-site triangle, the fixed three-hole Fock space has exact dimension $\binom{18}{3} = 816 = 216 + 540 + 60$ with an $8$-dimensional $P_0$ subspace (omitting the $208$ neutral $j_{\mathrm{eff}} = 3/2$ states yields the $608$-state charge-denominator subspace $8 + 540 + 60$). Perturbing the microscopic Hamiltonian with a centered site potential $H(\lambda) = H + \lambda(\bar{N}_i - \mathbf{1})$ and differentiating $H_{\mathrm{eff}}(\lambda) =$ $U_{\mathrm{eff}}^\dagger(\lambda) H(\lambda) U_{\mathrm{eff}}(\lambda)$ proves two exact non-perturbative operator theorems (`[Exact theorems]`):

$$
\begin{aligned}
\sum_{i \in \{j,k,l\}} \delta\bar{N}_i^{\mathrm{eff}} &= 0
&&\text{(exact operator charge neutrality)}, \\[4pt]
\frac{\partial H_{\mathrm{eff}}}{\partial \lambda}
&= \delta\bar{N}_i^{\mathrm{eff}} + \bigl[A_\lambda,\, H_{\mathrm{eff}}\bigr],
\qquad A_\lambda \equiv \bigl(\partial_\lambda U_{\mathrm{eff}}^\dagger\bigr) U_{\mathrm{eff}}
&&\text{(exact gauge-connection identity)}.
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-mic102-low-energy-projection" markdown="1">
<summary>Wiki · Low-energy projection &amp; realizability</summary>

Projecting $\bar{N}_i - \mathbf{1}$ naively with $P_0(\bar{N}_i - \mathbf{1})P_0$ gives identically zero; only dressed Schrieffer–Wolff compression captures the true low-energy charge shadow while exposing where naive projection fails. <a class="glossary-wiki-link" data-glossary-term="low-energy-projection" href="../../notes/feed/low-energy-projection-and-operator-realizability.html">Read Wiki note →</a>

</details>

Because $H_{\mathrm{eff}}$ begins at $\mathcal{O}(t^2)$ and the gauge connection $A_\lambda$ begins at $\mathcal{O}(t^2)$, their commutator $[A_\lambda, H_{\mathrm{eff}}]$ vanishes identically through $\mathcal{O}(t^3)$. At leading third order in $(t_{\mathrm{NN}}, t_2')$, contracting those **exact same 12 oriented three-hop paths** expresses the apex hole imbalance directly in spin-bilinear form:

$$
\delta\bar{N}_l^{\mathrm{eff},(3)}
= c_0\,\mathbf{1} + \sum_{a,b} \mathcal{C}_{ab}^{\mathrm{hole}}\,\sigma_j^a \sigma_k^b
+ \bigl(\sigma_l\text{-coupled bilinears when } t_1, t_3, t_4 \neq 0\bigr),
$$

obtained simply by differentiating the energy denominators with respect to $\epsilon_l$. At physical hopping $g = 1$ on the $816$-state non-perturbative Freitas *et al.* triangle ($\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$), the dimensionless hole-number commutator residual $\|[A_{\epsilon_l}, H_{\mathrm{eff}}]\|_{\max} \approx 8.49 \times 10^{-6}$ becomes explicitly nonzero while the exact full gauge-connection identity holds to dimensionless residual `5.7e-11`!

Unified $12$-path Baker–Campbell–Hausdorff contraction matches the independent $816$-state Fock oracle to `6.94e-18` and reconciles the published literature cleanly:

- **Pereira and Egger (2020):** On the unbiased pure-$t_2$ triangle ($U = 2.4\text{ eV}$, $J_H = 0.4\text{ eV}$, $t_2 = 0.16\text{ eV}$, $t_2' = +60\text{ meV}$), $\delta N_l^{\mathrm{elec},(3)} = -\delta\bar{N}_l^{\mathrm{eff},(3)}$ matches all nine spin-bilinear Pauli coefficients of Eqs. (5)–(6) to `2.57e-19`, while a scalar-biased bond matches Eq. (10) directly with sign $+1$.
- **Freitas, Bauer, Egger, and Pereira (*npj Quantum Materials* 2024):** Retaining direct hoppings $(t_1, t_2, t_3) = (13, 160, -33)\text{ meV}$ and $t_2' = -60\text{ meV}$ ($U = 2.6\text{ eV}$, $J_H = 0.3\text{ eV}$), the printed coefficients equal $+\frac{1}{2}\mathcal{C}^{\mathrm{elec}} = -\frac{1}{2}\mathcal{C}^{\mathrm{hole}}$ across every channel (the exact factor $\frac{1}{2}$ coming from ordered-pair $\sum_{j \neq k}$ triangle summation). Around an isolated $\mathbb{Z}_2$ vortex ($W_p = -1$) in an extended $J\text{–}K\text{–}\Gamma\text{–}\Gamma'$ lattice, global charge neutrality ($\sum_l \langle\delta\bar{N}_l^{\mathrm{eff}}\rangle = 0$) combined with plaquette-center spatial inversion kills both the net monopole charge and net electric dipole ($\mathbf{P}_v = \mathbf{0}$), leaving the field- and anisotropy-dependent **electric quadrupole tensor $Q_{\alpha\beta}(\mathbf{h})$** as the leading electrostatic signature (MIC-102-F01)!
- **Trigonal-$t_4$ scalar shift:** Turning on $t_4 = -20\text{ meV}$ generates a spin-independent scalar shift (`-1.150e-6` at apex $l$ balanced by `+5.748e-7` on each base site $j, k$) on an isolated triangle that cancels identically on a translation-invariant infinite honeycomb lattice.

## 2. Complex-$g$ convergence disks and fail-closed intruder tracking {#validity-and-intruders}

To separate **asymptotic Taylor parity ($g \to 0$)** from **series convergence** and **physical-hopping accuracy ($g = 1$)**, consider the adiabatic family $H(g) = H_0 + gV$. For bare ground-to-excited gap $\Delta$, Lemma 3.4 of Bravyi, DiVincenzo, and Loss (2011) guarantees convergence inside the conservative sufficient disk

$$
R_{\mathrm{BDL}} = \frac{\Delta}{16\,\|V\|_2}.
$$

Even the exactly solvable two-site Hubbard dimer ($U = 4\text{ eV}$, $t = 0.2\text{ eV}$, $\|V\|_2 = 2|t| = 0.4\text{ eV}$) teaches a crucial lesson (MIC-102-F02, panel a): its exact singlet–triplet splitting $J_{\mathrm{exact}}(g) =$ $\frac{1}{2}\bigl(\sqrt{U^2 + 16 g^2 t^2} - U\bigr)$ never closes its excited gap along the real axis $g \in \mathbb{R}$, yet carries a pair of **complex branch points** at $g = \pm \mathrm{i}\,U/(4|t|) = \pm 5\mathrm{i}$, fixing $R_{\mathrm{exact}} = 5.0$—eight times larger than the sufficient bound $R_{\mathrm{BDL}} = 0.625$. Thus $R_{\mathrm{BDL}} < 1$ does not prove divergence; conversely, checking only the endpoint $g = 1$ without following the path from $g = 0$ can walk blindly past a level crossing.

<details class="tufte-sidenote" id="sn-mic102-feshbach-schur" markdown="1">
<summary>Wiki · Feshbach–Schur resolvents &amp; branch points</summary>

The exact energy-dependent Schur complement $H_{\mathrm{eff}}(z) = P H P + P H Q(z - QHQ)^{-1} Q H P$ tracks resolvent poles directly in the complex plane, explaining why real-axis gaps can hide nearby complex branch points or intruder crossings. <span class="glossary-wiki-planned" data-glossary-term="feshbach-schur-resolvent" data-wiki-slug="feshbach-schur-resolvent">Concept Wiki note planned</span>

</details>

Monitoring three coupled diagnostics along $g \in [0, 1]$ makes the tracker **fail-closed**: the ground-to-excited spectral gap $\Delta_{\mathrm{next}}(g) \equiv E_5(g) - E_4(g)$ above the four-state bond manifold, the canonical subspace overlap $\sigma_{\min}\bigl(P_0 P(g)\bigr)$ between the bare atomic projector $P_0$ and exact spectral projector $P(g)$, and step-to-step continuity $\sigma_{\min}\bigl(P(g_{m-1}) P(g_m)\bigr)$. Dialing the spin–orbit coupling on the $66$-state $\alpha\text{-}\mathrm{RuCl}_3$ bond down to $\lambda_{\mathrm{SOC}} = 0.02\text{ eV}$ ($\Delta_{\mathrm{SOC}} = 30\text{ meV}$) triggers a textbook **neutral $j_{\mathrm{eff}} = 3/2$ intruder crossing** before $g = 0.75$: at $g = 1$, the lowest-four gap still looks healthy (`2.2076 meV`), yet **$\sigma_{\min}(P_0 P(1)) \approx 1.06 \times 10^{-14}$** collapses to numerical singularity (and a naive max-overlap heuristic incurs a `17.29 meV` spectral error)!

## 3. Physical-hopping ($g = 1$) benchmarks: bonds vs. $816$-state triangles {#g1-benchmarks}

Across healthy reference parameter sets where adiabatic tracking stays smooth ($\sigma_{\min} \ge 0.977$ across the six finite-cluster rows below, MIC-102-F02, panel b), exact finite-cluster BDL audits reveal two vital practical caveats (`[Exact finite-cluster BDL]`):

- **Whole-matrix convergence hides large relative shifts on cancelling couplings:** On finite-SOC $\alpha\text{-}\mathrm{RuCl}_3$ ($\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$), fourth-order perturbation theory reduces the centered spectral-norm matrix error from `21.58%` to `2.04%`. Yet because $K_2 = -1.588\text{ meV}$ and $K_4 = +0.972\text{ meV}$ partially cancel, the remaining `0.304 meV` higher-order tail shifts $K_{2+4} = -0.616\text{ meV}$ to $K_{\mathrm{exact}} = -0.312\text{ meV}$ (`97.3%` relative shift on $K$ alone!).
- **Open-wedge $\mathcal{O}(t_{\mathrm{NN}}^4)$ artifact vs. odd-$t_2'$ scaling on $816$-state triangles:** On an isolated three-site wedge, apex $l$ has coordination $2$ while base sites $j, k$ have coordination $1$. Even at $t_2' = 0$, that open-boundary coordination asymmetry produces an even-in-$t_2'$ $\mathcal{O}(t_{\mathrm{NN}}^4)$ charge shift comparable to the entire third-order signal, inflating raw $g = 1$ relative errors to `79.0%–131.5%` (residual slope `4.00`). Antisymmetrizing under $t_2' \mapsto -t_2'$ strips away the open-wedge artifact and restores exact fifth-order residual scaling $g^{5.00}$ (for the biased $\alpha\text{-}\mathrm{RuCl}_3$ row below, site potentials are $(\epsilon_j, \epsilon_k, \epsilon_l) = (0.10, -0.05, -0.05)\text{ eV}$ with $t_4 = -0.02\text{ eV}$):

| Finite-Cluster Benchmark | $R_{\mathrm{BDL}}$ | $\sigma_{\min}$ | Leading Err | Higher / Odd-$t_2'$ Err | Key Exact BDL ($g = 1$) Anchor |
| --- | :---: | :---: | :---: | :---: | --- |
| $\alpha\text{-}\mathrm{RuCl}_3$ bond ($66$-st, $\lambda=0.15$) | `0.0332` | `0.9833` | `21.58%` ($\mathcal{O}(t^2)$) | `2.04%` ($\mathcal{O}(t^4)$) | $J = -3.610$, $K = -0.312\text{ meV}$ |
| $\mathrm{Na}_2\mathrm{IrO}_3$ bond ($66$-st, $\lambda=0.40$) | `0.0624` | `0.9773` | `17.99%` ($\mathcal{O}(t^2)$) | `2.17%` ($\mathcal{O}(t^4)$) | $J = -1.494$, $K = -8.894\text{ meV}$ |
| Biased $\alpha\text{-}\mathrm{RuCl}_3$ triangle ($608$-st) | `0.1703` | `0.9884` | `5.51%` (raw $\delta\bar{N}$) | `10.09%` (odd-$t_2'$) | $\|\delta\bar{N}_l^{\mathrm{ex}}\|_2 = 2.12 \times 10^{-3}$ |
| Pereira–Egger triangle ($608$-st) | `0.1358` | `0.9781` | `131.53%` (raw) | `34.70%` (odd-$t_2'$) | $\|\delta\bar{N}_l^{\mathrm{ex}}\|_2 = 4.67 \times 10^{-4}$ |
| Freitas *et al.* triangle ($608$-st) | `0.1901` | `0.9889` | `79.01%` (raw) | `27.93%` (odd-$t_2'$) | $\|\delta\bar{N}_l^{\mathrm{ex}}\|_2 = 2.11 \times 10^{-4}$ |
| Freitas *et al.* triangle ($816$-st, $\lambda=0.15$) | `0.0206` | `0.9877` | `100.19%` (raw) | `96.04%` (odd-$t_2'$) | $\|\delta\bar{N}_l^{\mathrm{ex}}\|_2 = 2.83 \times 10^{-4}$ |

Notice the clear physical boundary: on an electrically biased triangle where the $\mathcal{O}(t^2)$ signal dominates, perturbation theory holds to `5.5%`; on unbiased triangles at realistic $\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$, fifth-order neutral $j_{\mathrm{eff}} = 3/2$ paths compete directly with $U$-suppressed third-order paths, driving a `96.0%` finite-$g$ renormalization!

## 4. Segregated $924$-state Kramers hexagon ring exchange and the $W_p$ trap {#hexagon-ring-audit}

A full six-site multiorbital $t_{2g}$ plaquette calculation lives in a $\binom{36}{6} = 1{,}947{,}792$-state Fock space and remains an open frontier. As a strictly segregated phenomenological testbed, one can study a **two-mode single-band Kramers-doublet Hubbard hexagon** ($\binom{12}{6} = 924$ states) with assumed bond hopping $T_\gamma = t_{\mathrm{iso}}\mathbf{1}_2 + \mathrm{i} t_K \sigma^\gamma$, isolating odd-winding sixth-order ring processes via the Peierls flux difference

$$
H_{\mathrm{ring}}^{(6)} = \frac{1}{2}\Bigl(H_{\mathrm{loop}}^{(6)}(0) - H_{\mathrm{loop}}^{(6)}(\pi)\Bigr).
$$

Auditing that $924$-state ring model at two control points—$\mathrm{RuCl}_3$-scale $(U_{\mathrm{eff}}, t_{\mathrm{iso}}, t_K) = (2.0, 0.10, 0.16)\text{ eV}$ and $\mathrm{Na}_2\mathrm{IrO}_3$-scale $(2.5, 0.15, 0.20)\text{ eV}$—exposes three crisp lessons (MIC-102-F02, panel c):

### Outward vs. edge-axis $W_p$ commutation trap (`[Exact theorem]`)

Labeling hexagon edges $(0,1),\dots,(5,0)$ cyclically with Kitaev bond types $(x, y, z, x, y, z)$, the unique **outward (missing)** axis at each vertex defines the commuting plaquette flux operator (Kitaev 2006):

$$
\begin{aligned}
W_p^{\mathrm{true}} &= \sigma_0^y \sigma_1^z \sigma_2^x \sigma_3^y \sigma_4^z \sigma_5^x, \\[4pt]
\bigl\|[W_p^{\mathrm{true}},\, \sigma_e^{\gamma_e}\sigma_{e+1}^{\gamma_e}]\bigr\|_F
&= 0 \qquad \forall e \in \{0,\dots,5\}.
\end{aligned}
$$

<details class="tufte-sidenote" id="sn-mic102-z2-vison" markdown="1">
<summary>Wiki · $\mathbb{Z}_2$ vison flux &amp; Wilson loops</summary>

The six-spin plaquette invariant $W_p = \prod_{\langle ij\rangle \in p} \hat{u}_{ij} = \pm 1$ uses the outward bond label at each vertex so it commutes with every Kitaev bond; flipping $W_p \to -1$ nucleates a localized $\mathbb{Z}_2$ vison excitation. <span class="glossary-wiki-planned" data-glossary-term="z2-vison" data-wiki-slug="z2-vison-flux-and-wilson-loops">Concept Wiki note planned</span>

</details>

Projecting instead onto the edge-shifted cyclic string $W_p^{\mathrm{wrong}} =$ $\sigma_0^x \sigma_1^y \sigma_2^z \sigma_3^x \sigma_4^y \sigma_5^z$ tests an operator that **strictly anticommutes** with every Kitaev bond ($\{W_p^{\mathrm{wrong}}, B_e\} = 0$, verified to `0.0` norm in $64\mathrm{D}$ Pauli algebra)! Pure-$t_{\mathrm{iso}}$ and pure-$t_K$ tests miss that error because a local $\mathrm{SU}(2)$ gauge rotation maps pure $t_K$ onto scalar hopping while fixing both operators; turning on both $t_{\mathrm{iso}} \neq 0$ and $t_K \neq 0$ flips the sign of $c(W_p)$ and changes its magnitude by $3.8\times\text{–}13.8\times$.

### Tiny $W_p$ weight and strict phenomenological segregation (`[Exact 924-state BDL]`)

- **$H_{\mathrm{ring}}^{(6)}$ is not proportional to $W_p$:** Expanding the $64 \times 64$ Hermitian winding operator across all $4^6 = 4{,}096$ Pauli strings shows that $W_p^{\mathrm{true}}$ carries **`0.535%`** of $\|H_{\mathrm{ring}}^{(6)}\|_F^2$ along the gauge-equivalent pure-$t_{\mathrm{iso}}$ or pure-$t_K$ limit (shown as the upper reference bar in MIC-102-F02, panel c), and collapses under mixed $(t_{\mathrm{iso}}, t_K)$ interference to only **`0.01230%`** ($\mathrm{RuCl}_3$-scale, $c(W_p) = -3.357 \times 10^{-6}\text{ eV}$) and **`0.00194%`** ($\mathrm{Na}_2\mathrm{IrO}_3$-scale, $c(W_p) = -2.361 \times 10^{-6}\text{ eV}$)! Across `2,080` active Pauli strings (`97.97%` total weight 6, comprising `97.96%` non-commuting weight-6 strings plus `0.0123%` from $W_p^{\mathrm{true}}$), competing non-commuting six-spin strings dominate completely, leaving $\|H_{\mathrm{ring}}^{(6)} - c(W_p) W_p\|_F$ $> 0.9999\,\|H_{\mathrm{ring}}^{(6)}\|_F$.
- **Strict phenomenological segregation (`[Exact]`):** Denoting by $B$ the $6 \times 2$ single-site Clebsch–Gordan isometry projecting the $t_{2g}$ orbital–spin space onto the $j_{\mathrm{eff}} = 1/2$ Kramers doublet ($B^\dagger B = \mathbf{1}_2$), direct one-particle projection of real symmetric $t_{2g}$ hopping is purely scalar, $B^\dagger(\mathbf{1}_2 \otimes \mathbf{T}_\gamma) B = \frac{2t_1 + t_3}{3}\mathbf{1}_2$, and does *not* produce $\mathrm{i} t_K \sigma^\gamma$. Phenomenological Kramers-hexagon outputs must therefore never be mixed directly into microscopic multiorbital $t_{2g}$ parameter tables.

## 5. References {#references}

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111, [arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438).
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826, [arXiv:1105.0675](https://arxiv.org/abs/1105.0675).
- Winter, S. M., Li, Y., Jeschke, H. O., and Valentí, R. (2016), *Challenges in design of Kitaev materials: Magnetic interactions from competing energy scales*, Phys. Rev. B **93**, 214431, [arXiv:1603.02548](https://arxiv.org/abs/1603.02548).
- Pereira, R. G., and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202, [arXiv:2008.05334](https://arxiv.org/abs/2008.05334).
- Freitas, L. R. D., Bauer, T., Egger, R., and Pereira, R. G. (2024), *Electric polarization near vortices in the extended Kitaev model*, npj Quantum Materials **9**, 33, [arXiv:2311.15750](https://arxiv.org/abs/2311.15750).
