---
id: "microscopic-charge-density-validity-and-ring-exchange"
track_id: "microscopic-derivations"
title: "Dressed Charge Density, Physical-Hopping Validity, and Sixth-Order Ring-Exchange Audits"
subtitle: "Constructing the same-gauge spin-dependent charge-density operator on $816$-state NN–NNN triangles (reconciling quadrupole moments around $\\mathbb{Z}_2$ vortices), separating $g \\to 0$ Taylor parity from complex-$g$ branch points and $j_{\\mathrm{eff}} = 3/2$ intruder crossings, and auditing $924$-state Kramers hexagon $W_p$ ring exchange"
order: 20
visible: true
module_mode: "standalone"
evidence_status: "verified-note"
revised_at: "2026-12"
prerequisites: "Schrieffer–Wolff perturbation theory, Hubbard–Kanamori $d^4$ multiplets, and the Kitaev honeycomb plaquette flux operator $W_p$."
conventions: "Canonical spin-$1/2$ bond convention $H_{\\mathrm{bond}} = \\mathbf{S}_i^T \\mathbf{J}_\\gamma \\mathbf{S}_j$ ($S_i^a = \\sigma_i^a / 2$) in eV or meV. Same-gauge dressed hole imbalance $\\delta\\bar{N}_i^{\\mathrm{eff}} = P_0 e^S (\\bar{N}_i - \\mathbf{1}) e^{-S} P_0$ satisfies $\\delta N_i^{\\mathrm{elec,eff}} = -\\delta\\bar{N}_i^{\\mathrm{eff}}$ and physical electric charge excess $\\rho_i = +e\\,\\delta\\bar{N}_i^{\\mathrm{eff}}$ ($e > 0$). Adiabatic path $H(g) = H_0 + gV$ interpolates from atomic limit ($g = 0$) to physical hopping ($g = 1$). Hexagon edges $(0,1)\\dots(5,0)$ carry bond types $(x,y,z,x,y,z)$, defining outward commuting plaquette flux $W_p^{\\mathrm{true}} = \\sigma_0^y \\sigma_1^z \\sigma_2^x \\sigma_3^y \\sigma_4^z \\sigma_5^x$."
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
  - label: "Bravyi, DiVincenzo & Loss, Ann. Phys. 326, 2793 (2011)"
    url: "https://doi.org/10.1016/j.aop.2011.06.004"
  - label: "Pereira & Egger, Phys. Rev. Lett. 125, 227202 (2020)"
    url: "https://arxiv.org/abs/2008.05334"
  - label: "Freitas, Bauer, Egger & Pereira, npj Quantum Materials 9, 33 (2024)"
    url: "https://arxiv.org/abs/2311.15750"
  - label: "Kitaev, Ann. Phys. 321, 2 (2006)"
    url: "https://arxiv.org/abs/cond-mat/0506438"
figures:
  - src: "../../assets/img/seminars/md-m2-charge-density-validity-and-ring.png"
    alt: "Three-panel warm-parchment figure showing (a) the complex-g convergence plane for the exact Hubbard dimer with branch points at g = +/- 5i versus conservative BDL disk R_BDL = 0.625 and 66-state RuCl3 low-SOC intruder callout, (b) physical-hopping g = 1 truncation errors across alpha-RuCl3 and Na2IrO3 bonds and 816-state NN-NNN triangles, and (c) the 924-state Kramers hexagon W_p Frobenius share on a logarithmic scale"
    caption: "Figure 1: Physical-hopping validity, dressed charge density, and sixth-order ring-exchange audits: (a) complex-$g$ plane of the two-site Hubbard dimer ($U = 4\\text{ eV}, t = 0.2\\text{ eV}$) contrasting exact branch points at $g = \\pm 5\\mathrm{i}$ against the conservative BDL disk $R_{\\mathrm{BDL}} = 0.625$, paired with the $66$-state $\\alpha\\text{-}\\mathrm{RuCl}_3$ low-SOC intruder callout ($\\sigma_{\\min} \\approx 1.1 \\times 10^{-14}$); (b) $g = 1$ truncation errors showing healthy $2\\%$ fourth-order bond matrices contrasted against $28\\%\\text{–}96\\%$ third-order charge-density errors on unbiased $816$-state triangles; (c) on the phenomenological $924$-state Kramers hexagon, the commuting outward flux operator $W_p^{\\mathrm{true}}$ carries only $0.0123\\%$ ($\\mathrm{RuCl}_3$-scale) to $0.0019\\%$ ($\\mathrm{Na}_2\\mathrm{IrO}_3$-scale) of $\\|H_{\\mathrm{ring}}^{(6)}\\|_F^2$ across $2{,}080$ active Pauli strings."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "A self-contained microscopic audit connecting three advanced frontiers of Kitaev candidate materials: deriving the same-gauge spin-dependent charge-density operator and electric quadrupole response around $\\mathbb{Z}_2$ vortices on $816$-state triangles, auditing physical-hopping ($g = 1$) accuracy against complex-$g$ branch points and $j_{\\mathrm{eff}} = 3/2$ intruder crossings, and quantifying sixth-order plaquette ring exchange on a segregated $924$-state Kramers hexagon."
---

Matching a perturbative Taylor coefficient to sixteen decimal places as hopping $g \to 0$ proves only that your derivative at the atomic limit is exact—nothing more. It tells you neither whether the series still converges at physical hopping $g = 1$, nor whether an excited $j_{\mathrm{eff}} = 3/2$ **intruder state** crosses into the ground manifold along the way, nor how accurately a low-order operator tracks the real electronic charge shadow inside a Mott insulator.

This self-contained module audits three subtle strong-coupling frontiers side by side: **(1)** the same-gauge dressed charge-density operator $\delta\bar{N}_i^{\mathrm{eff}}$ that gives $\mathbb{Z}_2$ vortices an electric quadrupole moment, **(2)** fail-closed adiabatic tracking of physical-hopping ($g = 1$) accuracy on $66$-state bonds and $816$-state triangles, and **(3)** a segregated sixth-order ring-exchange audit exposing both a hidden Kitaev $W_p$ commutation trap and why $W_p$ represents less than $0.02\%$ of the hexagon winding operator.

## 1. Same-gauge dressed charge density and vortex electric quadrupoles {#dressed-charge-density}

Even deep inside a Mott insulator where every ion holds one $t_{2g}$ hole on average, virtual three-site hopping loops around a nearest-neighbor / next-nearest-neighbor (NN–NNN) triangle $(j, k, l)$—with apex $l$, $x$-bond $(j, l)$, $y$-bond $(k, l)$, and NNN bridge $t_2'$ across $(j, k)$—cast a spin-dependent **electrostatic charge shadow** onto the lattice. Because any low-energy observable must be transformed by the *identical* canonical Schrieffer–Wolff unitary $U_{\mathrm{eff}} = e^{-S} P_0$ that block-diagonalizes $H_{\mathrm{eff}} = U_{\mathrm{eff}}^\dagger H U_{\mathrm{eff}}$, the dressed hole imbalance reads

$$
\delta\bar{N}_i^{\mathrm{eff}} \equiv P_0 e^S \bigl(\bar{N}_i - \mathbf{1}\bigr) e^{-S} P_0,
\qquad
\delta N_i^{\mathrm{elec,eff}} = -\delta\bar{N}_i^{\mathrm{eff}},
\qquad
\rho_i = +e\,\delta\bar{N}_i^{\mathrm{eff}} \;\;(e > 0).
$$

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

Because $H_{\mathrm{eff}}$ begins at $\mathcal{O}(t^2)$ and the gauge connection $A_\lambda$ begins at $\mathcal{O}(t^2)$, their commutator $[A_\lambda, H_{\mathrm{eff}}]$ vanishes identically through $\mathcal{O}(t^3)$. That explains why through $\mathcal{O}(t_a t_b t_2')$ the dressed charge operator contracts the **exact same 12 oriented three-hop paths** as $H_{\mathrm{eff}}^{(3)}$, simply differentiating the energy denominator with respect to $\epsilon_i$—whereas at physical hopping $g = 1$ on the $816$-state non-perturbative BDL oracle, $\|[A_{\epsilon_l}, H_{\mathrm{eff}}]\|_{\max} \approx 8.49 \times 10^{-6}$ becomes explicitly nonzero while the full identity holds to `5.7e-11`!

Unified $12$-path Baker–Campbell–Hausdorff contraction matches the independent $816$-state Fock oracle to `6.94e-18` and reconciles the published literature cleanly:

- **Pereira and Egger (2020):** On the unbiased pure-$t_2$ triangle ($U = 2.4\text{ eV}$, $J_H = 0.4\text{ eV}$, $t_2 = 0.16\text{ eV}$, $t_2' = +60\text{ meV}$), $\delta N_l^{\mathrm{elec},(3)} = -\delta\bar{N}_l^{\mathrm{eff},(3)}$ matches all nine spin-bilinear Pauli coefficients of Eqs. (5)–(6) to `2.57e-19`, while a scalar-biased bond matches Eq. (10) directly with sign $+1$.
- **Freitas, Bauer, Egger, and Pereira (*npj Quantum Materials* 2024):** Retaining direct hoppings $(t_1, t_2, t_3) = (13, 160, -33)\text{ meV}$ and $t_2' = -60\text{ meV}$ ($U = 2.6\text{ eV}$, $J_H = 0.3\text{ eV}$), the printed coefficients equal $+\frac{1}{2}\mathcal{C}^{\mathrm{elec}} = -\frac{1}{2}\mathcal{C}^{\mathrm{hole}}$ across every channel (the exact factor $\frac{1}{2}$ coming from ordered-pair $\sum_{j \neq k}$ triangle summation). Around an isolated $\mathbb{Z}_2$ vortex ($W_p = -1$) in an extended $J\text{–}K\text{–}\Gamma\text{–}\Gamma'$ lattice, global charge neutrality ($\sum_l \langle\delta\bar{N}_l^{\mathrm{eff}}\rangle = 0$) combined with plaquette-center spatial inversion kills both the net monopole charge and net electric dipole ($\mathbf{P}_v = \mathbf{0}$), leaving the field- and anisotropy-dependent **electric quadrupole tensor $Q_{\alpha\beta}(\mathbf{h})$** as the leading electrostatic signature!
- **Trigonal-$t_4$ scalar shift:** Turning on $t_4 = -20\text{ meV}$ generates a spin-independent scalar shift (`-1.150e-6` at apex $l$ balanced by `+5.748e-7` on each base site $j, k$) on an isolated triangle that cancels identically on a translation-invariant infinite honeycomb lattice.

## 2. Complex-$g$ convergence disks and fail-closed intruder tracking {#validity-and-intruders}

To separate **asymptotic Taylor parity ($g \to 0$)** from **series convergence** and **physical-hopping accuracy ($g = 1$)**, consider the adiabatic family $H(g) = H_0 + gV$. For bare ground-to-excited gap $\Delta$, Lemma 3.4 of Bravyi, DiVincenzo, and Loss (2011) guarantees convergence inside the conservative sufficient disk

$$
R_{\mathrm{BDL}} = \frac{\Delta}{16\,\|V\|_2}.
$$

Even the exactly solvable two-site Hubbard dimer ($U = 4\text{ eV}$, $t = 0.2\text{ eV}$, $\|V\|_2 = 2|t| = 0.4\text{ eV}$) teaches a crucial lesson (Figure 1a): its exact singlet–triplet splitting $J_{\mathrm{exact}}(g) =$ $\frac{1}{2}\bigl(\sqrt{U^2 + 16 g^2 t^2} - U\bigr)$ never closes its excited gap along the real axis $g \in \mathbb{R}$, yet carries a pair of **complex branch points** at $g = \pm \mathrm{i}\,U/(4|t|) = \pm 5\mathrm{i}$, fixing $R_{\mathrm{exact}} = 5.0$—eight times larger than the sufficient bound $R_{\mathrm{BDL}} = 0.625$. Thus $R_{\mathrm{BDL}} < 1$ does not prove divergence; conversely, checking only the endpoint $g = 1$ without following the path from $g = 0$ can walk blindly past a level crossing.

Monitoring three coupled diagnostics along $g \in [0, 1]$ makes the tracker **fail-closed**: the spectral gap $\Delta_{\mathrm{next}}(g)$, the canonical subspace overlap $\sigma_{\min}\bigl(P_0 P(g)\bigr)$ between the bare atomic projector $P_0$ and exact spectral projector $P(g)$, and step-to-step continuity $\sigma_{\min}\bigl(P(g_{m-1}) P(g_m)\bigr)$. Dialing the spin–orbit coupling on the $66$-state $\alpha\text{-}\mathrm{RuCl}_3$ bond down to $\lambda_{\mathrm{SOC}} = 0.02\text{ eV}$ ($\Delta_{\mathrm{SOC}} = 30\text{ meV}$) triggers a textbook **neutral $j_{\mathrm{eff}} = 3/2$ intruder crossing** before $g = 0.75$: at $g = 1$, the lowest-four gap still looks healthy (`2.2076 meV`), yet **$\sigma_{\min}(P_0 P(1)) \approx 1.06 \times 10^{-14}$** collapses to numerical singularity (and a naive max-overlap heuristic incurs a `17.29 meV` spectral error)!

## 3. Physical-hopping ($g = 1$) benchmarks: bonds vs. $816$-state triangles {#g1-benchmarks}

Across healthy reference parameter sets where adiabatic tracking stays smooth ($\sigma_{\min} \ge 0.977$ across the six finite-cluster rows below, Figure 1b), exact finite-cluster BDL audits reveal two vital practical caveats (`[Exact finite-cluster BDL]`):

- **Whole-matrix convergence hides large relative shifts on cancelling couplings:** On finite-SOC $\alpha\text{-}\mathrm{RuCl}_3$ ($\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$), fourth-order perturbation theory reduces the centered spectral-norm matrix error from `21.58%` to `2.04%`. Yet because $K_2 = -1.588\text{ meV}$ and $K_4 = +0.972\text{ meV}$ partially cancel, the remaining `0.304 meV` higher-order tail shifts $K_{2+4} = -0.616\text{ meV}$ to $K_{\mathrm{exact}} = -0.312\text{ meV}$ (`97.3%` relative shift on $K$ alone!).
- **Open-wedge $\mathcal{O}(t_{\mathrm{NN}}^4)$ artifact vs. odd-$t_2'$ scaling on $816$-state triangles:** On an isolated three-site wedge, apex $l$ has coordination $2$ while base sites $j, k$ have coordination $1$. Even at $t_2' = 0$, that open-boundary coordination asymmetry produces an even-in-$t_2'$ $\mathcal{O}(t_{\mathrm{NN}}^4)$ charge shift comparable to the entire third-order signal, inflating raw $g = 1$ relative errors to `79.0%–131.5%` (residual slope `4.00`). Antisymmetrizing under $t_2' \mapsto -t_2'$ strips away the open-wedge artifact and restores exact fifth-order residual scaling `g^5.00` (for the biased $\alpha\text{-}\mathrm{RuCl}_3$ row below, site potentials are $(\epsilon_j, \epsilon_k, \epsilon_l) = (0.10, -0.05, -0.05)\text{ eV}$ with $t_4 = -0.02\text{ eV}$):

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

Auditing that $924$-state ring model at two control points—$\mathrm{RuCl}_3$-scale $(U_{\mathrm{eff}}, t_{\mathrm{iso}}, t_K) = (2.0, 0.10, 0.16)\text{ eV}$ and $\mathrm{Na}_2\mathrm{IrO}_3$-scale $(2.5, 0.15, 0.20)\text{ eV}$—exposes three crisp lessons (Figure 1c):

### Outward vs. edge-axis $W_p$ commutation trap (`[Exact theorem]`)

Labeling hexagon edges $(0,1),\dots,(5,0)$ cyclically with Kitaev bond types $(x, y, z, x, y, z)$, the unique **outward (missing)** axis at each vertex defines the commuting plaquette flux operator (Kitaev 2006):

$$
W_p^{\mathrm{true}} = \sigma_0^y \sigma_1^z \sigma_2^x \sigma_3^y \sigma_4^z \sigma_5^x,
\qquad
\bigl\|[W_p^{\mathrm{true}},\, \sigma_e^{\gamma_e}\sigma_{e+1}^{\gamma_e}]\bigr\|_F = 0 \;\;\forall e \in \{0,\dots,5\}.
$$

Projecting instead onto the edge-shifted cyclic string $W_p^{\mathrm{wrong}} =$ $\sigma_0^x \sigma_1^y \sigma_2^z \sigma_3^x \sigma_4^y \sigma_5^z$ tests an operator that **strictly anticommutes** with every Kitaev bond ($\{W_p^{\mathrm{wrong}}, B_e\} = 0$, verified to `0.0` norm in $64\mathrm{D}$ Pauli algebra)! Pure-$t_{\mathrm{iso}}$ and pure-$t_K$ tests miss that error because a local $\mathrm{SU}(2)$ gauge rotation maps pure $t_K$ onto scalar hopping while fixing both operators; turning on both $t_{\mathrm{iso}} \neq 0$ and $t_K \neq 0$ flips the sign of $c(W_p)$ and changes its magnitude by $3.8\times\text{–}13.8\times$.

### Tiny $W_p$ weight and strict phenomenological segregation (`[Exact 924-state BDL]`)

- **$H_{\mathrm{ring}}^{(6)}$ is not proportional to $W_p$:** Expanding the $64 \times 64$ Hermitian winding operator across all $4^6 = 4{,}096$ Pauli strings shows that $W_p^{\mathrm{true}}$ carries only **`0.01230%`** ($\mathrm{RuCl}_3$-scale, $c(W_p) = -3.357 \times 10^{-6}\text{ eV}$) to **`0.00194%`** ($\mathrm{Na}_2\mathrm{IrO}_3$-scale, $c(W_p) = -2.361 \times 10^{-6}\text{ eV}$) of $\|H_{\mathrm{ring}}^{(6)}\|_F^2$! Across `2,080` active Pauli strings (`97.97%` total weight 6), competing non-commuting six-spin strings dominate completely, leaving $\|H_{\mathrm{ring}}^{(6)} - c(W_p) W_p\|_F$ $> 0.9999\,\|H_{\mathrm{ring}}^{(6)}\|_F$.
- **Strict phenomenological segregation (`[Exact]`):** Direct one-particle Kramers projection of real symmetric $t_{2g}$ hopping is purely scalar, $B^\dagger(\mathbf{1}_2 \otimes \mathbf{T}_\gamma) B$ $= \frac{2t_1 + t_3}{3}\mathbf{1}_2$, and does *not* produce $\mathrm{i} t_K \sigma^\gamma$. Phenomenological Kramers-hexagon outputs must therefore never be mixed directly into microscopic multiorbital $t_{2g}$ parameter tables.

## 5. References {#references}

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826.
- Winter, S. M., Li, Y., Jeschke, H. O., and Valentí, R. (2016), *Challenges in design of Kitaev materials: Magnetic interactions from competing energy scales*, Phys. Rev. B **93**, 214431.
- Pereira, R. G., and Egger, R. (2020), *Electrical access to Ising anyons in Kitaev spin liquids*, Phys. Rev. Lett. **125**, 227202.
- Freitas, L. R. D., Bauer, T., Egger, R., and Pereira, R. G. (2024), *Electric polarization near vortices in the extended Kitaev model*, npj Quantum Materials **9**, 33.
