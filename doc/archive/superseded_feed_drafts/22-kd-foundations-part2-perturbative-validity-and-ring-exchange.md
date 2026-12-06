---
id: "kd-foundations-part2-perturbative-validity-and-ring-exchange"
title: "Microscopic Kitaev Materials (Part 2): Physical-Hopping Validity, Intruder Crossings, and Ring-Exchange Audits"
subtitle: "Why 16-digit Taylor coefficient parity does not certify g = 1 accuracy: complex branch points, fail-closed adiabatic tracking, material truncation tables, and the corrected 924-state Kramers hexagon Wₚ audit"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 102
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Microscopic Kitaev Materials (Parts 1–2)"
prerequisites: "Part 1: Hubbard–Kanamori multiplet projectors, 34/66-state bond and 816-state triangle Fock spaces, and canonical Schrieffer–Wolff / BDL rotation."
conventions: "Canonical QSL spin-1/2 exchange convention H_bond = S_i^T J_gamma S_j (S_i^a = sigma_i^a / 2; Pauli-unit J_gamma^Pauli = J_gamma / 4) in meV. Adiabatic scaling family H(g) = H_0 + g V interpolates from the atomic limit (g = 0) to physical hopping (g = 1). Dressed hole imbalance delta bar_N_i^eff is audited in centered spectral 2-norm relative to exact same-gauge BDL direct rotation. Phenomenological hexagon ring exchange uses the outward commuting plaquette operator W_p = sigma_0^y sigma_1^z sigma_2^x sigma_3^y sigma_4^z sigma_5^x."
tags:
  - "kitaev-materials"
  - "perturbation-theory"
  - "schrieffer-wolff"
  - "ring-exchange"
  - "charge-density"
  - "quantum-spin-liquids"
keywords:
  - "Bravyi-DiVincenzo-Loss convergence radius"
  - "adiabatic subspace tracking"
  - "intruder state crossing"
  - "finite-hopping truncation error"
  - "Hubbard dimer complex branch points"
  - "open-wedge charge background"
  - "Peierls ring exchange"
  - "Kitaev plaquette flux W_p"
figures:
  - src: "../../assets/img/gallery/feed/kd-adiabatic-g-validity-and-intruders.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the complex-g convergence plane contrasting the exact Hubbard dimer branch points at g = +/- i U / (4|t|) against the conservative BDL Lemma 3.4 disk R_BDL = Delta / (16 ||V||_2) together with an adiabatic H(g) level-crossing diagram where a neutral j_eff = 3/2 intruder drives sigma_min(P_0 P(g)) to 10^-14 at lambda_SOC = 0.02 eV, and (b) quantitative physical-hopping g = 1 truncation errors across alpha-RuCl3 and Na2IrO3 bonds and 816-state NN-NNN triangles"
    caption: "Auditing physical-hopping ($g = 1$) perturbative validity: (a) asymptotic Taylor parity at $g = 0$ neither locates complex-$g$ branch points ($g = \\pm\\mathrm{i}U/(4|t|)$) nor guards against real-axis $j_{\\mathrm{eff}} = 3/2$ intruder crossings where $\\sigma_{\\min}(P_0 P(g))$ collapses to $10^{-14}$; (b) even on healthy finite-SOC bonds where whole-matrix error drops from $21.6\\%$ to $2.0\\%$ at $\\mathcal{O}(t^4)$, small cancelling couplings ($K$ in $\\alpha\\text{-}\\mathrm{RuCl}_3$, $J$ in $\\mathrm{Na}_2\\mathrm{IrO}_3$) and $816$-state triangle charge operators experience large finite-$g$ shifts."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 2 of the microscopic Kitaev materials series: separating asymptotic coefficient parity, physical-hopping truncation error, and rigorous BDL convergence radii; exposing j_eff = 3/2 intruder crossings via fail-closed adiabatic tracking; benchmarking g = 1 errors on alpha-RuCl3, Na2IrO3, and 816-state charge triangles; and auditing the phenomenological 924-state Kramers hexagon ring exchange under the corrected commuting W_p operator."
---

Verifying a perturbative Taylor coefficient to sixteen decimal places tells you that your derivative at $g = 0$ is exact—nothing more. Imagine piloting a ship out of a calm harbor where your depth soundings at the dock agree with the nautical chart to the millimeter. That precision says nothing about whether a submerged reef rises straight into your hull a mile offshore, or whether a truncated linear extrapolation still tracks the seabed at full cruising speed. In strong-coupling perturbation theory for Kitaev materials, introducing a dimensionless hopping scale $H(g) = H_0 + gV$ exposes the exact same trap: an expansion whose $\mathcal{O}(g^2)$ and $\mathcal{O}(g^4)$ coefficients match exact diagonalization to $10^{-16}$ as $g \to 0$ can still suffer $20\%$–$100\%$ truncation errors—or run headlong into a low-lying $j_{\mathrm{eff}} = 3/2$ **intruder state**—before reaching physical hopping $g = 1$.

This second part separates three questions that are routinely conflated in microscopic derivations: asymptotic coefficient verification, finite-cluster accuracy at $g = 1$, and rigorous convergence bounds. We then apply the same scrutiny to isolated-bond material benchmarks, $816$-state charge-density triangles, and a segregated sixth-order Kramers hexagon ring-exchange audit where a single subtle bond-axis convention flips both the sign and the physical interpretation of the Kitaev plaquette flux term $W_p$.

## 1. Three distinct questions and the analytic Hubbard dimer control {#three-questions}

Whenever a low-energy spin Hamiltonian $H_{\mathrm{eff}} = \sum_{n \ge 2} g^n H_{\mathrm{eff}}^{(n)}$ is extracted from a multiorbital Hubbard–Kanamori–SOC cluster, three logically separate standards must be kept apart:

1. **Asymptotic coefficient parity ($g \to 0$):** Do the symbolic terms $H_{\mathrm{eff}}^{(2)}, H_{\mathrm{eff}}^{(3)}, H_{\mathrm{eff}}^{(4)}$ match the Taylor derivatives of the non-perturbative Bravyi–DiVincenzo–Loss (BDL) direct rotation $H_{\mathrm{BDL}}(g)$? Part 1 certified this to $< 10^{-16}$ at second order and $\le 7.80 \times 10^{-10}$ at fourth order.
2. **Rigorous series convergence radius ($R_{\mathrm{BDL}}$ vs. $R_{\mathrm{exact}}$):** Does the infinite series converge at $g = 1$? For a degenerate low-energy subspace $P_0$ separated by bare gap $\Delta$ from $Q$, Lemma 3.4 of Bravyi, DiVincenzo, and Loss (2011) guarantees convergence inside the conservative sufficient disk
   $$
   R_{\mathrm{BDL}} = \frac{\Delta}{16\,\|V\|_2},
   $$
   alongside dimensionless charge ($t / \Delta_{\mathrm{ch}}$) and spin–orbit ($t^2 / (\Delta_{\mathrm{ch}}\Delta_{\mathrm{SOC}})$) perturbation ratios.
3. **Physical-hopping truncation accuracy ($g = 1$):** How close are the low-order truncations $H_2$, $H_2 + H_4$, and $\delta\bar{N}_i^{\mathrm{eff},(2/3)}$ to the exact same-gauge BDL operator $H_{\mathrm{BDL}}(g = 1)$ on a finite cluster?

Even the simplest solvable two-site Hubbard dimer ($U = 4\text{ eV}$, $t = 0.2\text{ eV}$) demonstrates why real-axis gap survival does not guarantee convergence. Its exact singlet–triplet exchange splitting is

$$
J_{\mathrm{exact}}(g) = \frac{\sqrt{U^2 + 16 g^2 t^2} - U}{2},
$$

which agrees with numerical BDL direct rotation to $1.46 \times 10^{-16}\text{ eV}$ at $g = 1$. Along the real axis $g \in \mathbb{R}$, the excited charge-transfer gap *never* closes. Yet the square root carries a conjugate pair of **complex branch points** at $g = \pm \mathrm{i}\,U / (4|t|)$, locking the exact radius of convergence at $R_{\mathrm{exact}} = U / (4|t|) = 5.0$—eight times wider than the conservative sufficient bound $R_{\mathrm{BDL}} = 0.625$. Because $R_{\mathrm{BDL}}$ is only a sufficient lower bound, seeing $R_{\mathrm{BDL}} < 1$ on a multiorbital bond does not by itself prove divergence; conversely, checking only the endpoint $g = 1$ without tracking the full path from $g = 0$ can walk blindly past a genuine level crossing.

## 2. Fail-closed adiabatic tracking and $j_{\mathrm{eff}} = 3/2$ intruder crossings {#adiabatic-intruder}

To verify whether the exact BDL direct rotation $U_{\mathrm{eff}}(g)$ remains smoothly connected to the atomic $j_{\mathrm{eff}} = 1/2$ ground manifold $P_0$, we track the Hamiltonian family $H(g) = H_0 + gV$ step by step from $g = 0$ to $g = 1$, monitoring three coupled diagnostics at every step:

1. **Spectral separation:** the gap $\Delta_{\mathrm{next}}(g)$ between the $4$th and $5$th eigenvalues on a two-site bond (or the $8$th and $9$th eigenvalues on a three-site triangle).
2. **Bare-subspace canonical angle:** the smallest singular value $\sigma_{\min}\bigl(P_0 P(g)\bigr)$ of the overlap between the bare atomic projector $P_0$ and the exact low-energy spectral projector $P(g)$ (cross-checking SVD polar alignment against the positive-Gram inverse square root to $\le 3.28 \times 10^{-15}$).
3. **Step-to-step subspace continuity:** the overlap $\sigma_{\min}\bigl(P(g_{m-1}) P(g_m)\bigr)$ along the adiabatic grid.

A concrete counterexample shows why all three checks are indispensable. Take the idealized $\alpha\text{-}\mathrm{RuCl}_3$ hopping set $(U = 3.0\text{ eV}, J_H = 0.48\text{ eV}, t_1 = 0.05, t_2 = 0.16, t_3 = -0.19, t_4 = -0.02\text{ eV})$ and dial the spin–orbit coupling down to $\lambda_{\mathrm{SOC}} = 0.02\text{ eV}$ ($\Delta_{\mathrm{SOC}} = 30\text{ meV}$). Before the path reaches $g = 0.75$, a neutral $j_{\mathrm{eff}} = 3/2$ excited state plunges below the $j_{\mathrm{eff}} = 1/2$ quartet and crosses into the lowest four eigenstates! At the physical endpoint $g = 1$:

- The lowest-four spectral gap still looks deceptively healthy at $\Delta_{\mathrm{next}}(1) = 2.2076\text{ meV}$.
- Yet the polar map from $P_0$ onto the lowest four states is numerically singular, with **$\sigma_{\min}(P_0 P(1)) \approx 1.06 \times 10^{-14}$**!
- A naive maximum-overlap heuristic instead grabs non-contiguous eigenstate ranks $(0, 1, 3, 4)$ and incurs a **$17.2904\text{ meV}$ spectral mismatch**.

Any pipeline that inspects only the endpoint gap or silently ignores $\sigma_{\min} \to 0$ would fabricate a meaningless effective spin Hamiltonian. A fail-closed adiabatic tracker halts immediately on $\sigma_{\min}$ collapse or gap inversion, separating genuine perturbative domains from broken-manifold regimes.

## 3. Physical-hopping ($g = 1$) truncation benchmarks: bonds and 816-state triangles {#material-truncation}

Across healthy reference parameter sets—where adiabatic tracking remains smooth ($\sigma_{\min} \ge 0.963$) and small-$g$ residuals verify exact scaling slopes $R_2(g) \sim g^{4.00}$ and $R_4(g) \sim g^{6.00}$—the physical $g = 1$ truncation benchmarks expose a sobering contrast between **whole-matrix accuracy** and **individual near-cancelling exchange couplings** (all bond couplings in canonical spin-$1/2$ meV):

| Finite-Cluster Regime | $R_{\mathrm{BDL}}$ | $\sigma_{\min}$ | $\mathcal{O}(t^2)$ Err | $\mathcal{O}(t^4)$ Err | Key Perturbative Couplings | Exact BDL ($g = 1$) |
| --- | :---: | :---: | :---: | :---: | --- | --- |
| $\alpha\text{-}\mathrm{RuCl}_3$ bond ($34$-st proj) | `0.3842` | `0.9885` | `5.77%` | `0.39%` | $J_{2+4} = -2.304$, $K_{2+4} = -1.809$ | $J = -2.313$, $K = -1.821$ |
| $\alpha\text{-}\mathrm{RuCl}_3$ bond ($66$-st, $\lambda=0.15$) | `0.0332` | `0.9833` | `21.58%` | `2.04%` | $J_{2+4} = -3.496$, $K_{2+4} = -0.616$ | $J = -3.610$, $K = -0.312$ |
| $\mathrm{Na}_2\mathrm{IrO}_3$ bond ($34$-st proj) | `0.2020` | `0.9630` | `21.21%` | `5.29%` | $J_{2+4} = -2.035$, $K_{2+4} = -13.924$ | $J = -2.158$, $K = -14.699$ |
| $\mathrm{Na}_2\mathrm{IrO}_3$ bond ($66$-st, $\lambda=0.40$) | `0.0624` | `0.9773` | `17.99%` | `2.17%` | $J_2 = +0.140$, $J_{2+4} = -1.647$, $K_{2+4} = -9.047$ | $J = -1.494$, $K = -8.894$ |
| Biased $\alpha\text{-}\mathrm{RuCl}_3$ ($\delta = 0.30$, $34$-st) | `0.4601` | `0.9936` | `3.33%` | `0.13%` | $K_{2+4} = -5.208$; $\delta\bar{N}_i^{(2)}$ err `5.26%` | $K = -5.214$ |

Two physical lessons jump directly out of this table (complementing exact-diagonalization cluster studies such as Winter *et al.* 2016):

1. **Whole-matrix convergence hides severe relative shifts on cancelling couplings:** On finite-SOC $\alpha\text{-}\mathrm{RuCl}_3$ ($\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$), including fourth-order terms slashes the centered spectral-norm matrix error from `21.58%` to `2.04%`. Yet because $K_2 = -1.588\text{ meV}$ and $K_4 = +0.972\text{ meV}$ strongly cancel each other, the residual $0.304\text{ meV}$ sixth-and-higher-order shift moves the Kitaev coupling from $K_{2+4} = -0.6163\text{ meV}$ to $K_{\mathrm{exact}} = -0.3124\text{ meV}$—a **`97.28%` relative shift** on $K$ alone! Similarly, on finite-SOC $\mathrm{Na}_2\mathrm{IrO}_3$ ($\lambda_{\mathrm{SOC}} = 0.40\text{ eV}$), second-order perturbation theory gets even the *sign* of $J$ wrong ($+0.1397\text{ meV}$ vs. $-1.4938\text{ meV}$ exact), while fourth order brings the whole matrix within `2.17%`.
2. **Open-wedge $\mathcal{O}(t_{\mathrm{NN}}^4)$ background vs. connected odd-$t_2'$ scaling on $816$-state triangles:** Auditing the dressed apex charge density $\delta\bar{N}_l^{\mathrm{eff}}$ on an isolated three-site NN–NNN triangle uncovers an unexpected geometric artifact. Even when the NNN bridge is turned off completely ($t_2' = 0$), the apex site $l$ has coordination $2$ while the base sites $j, k$ have coordination $1$ on an isolated wedge. At fourth order $\mathcal{O}(t_{\mathrm{NN}}^4)$, that open-cluster asymmetry generates an even-in-$t_2'$ background charge shift comparable in magnitude to the entire third-order $\mathcal{O}(t_a t_b t_2')$ signal, pushing raw $g = 1$ relative errors to **`79.01%`–`131.53%`** with exact residual slope $g^{4.00}$!

Antisymmetrizing under $t_2' \mapsto -t_2'$ cleanly strips away the isolated-wedge background—isolating the physical connected three-hop channel that survives in the periodic bulk—and immediately restores clean fifth-order residual scaling $g^{5.00}$:

| $816$-State Triangle Regime | $R_{\mathrm{BDL}}$ | $\sigma_{\min}$ | $\|\delta\bar{N}_l^{\mathrm{ex}}\|_2$ | Raw $\mathcal{O}(g^4)$ Err | Odd-$t_2'$ $\mathcal{O}(g^5)$ Err | Residual Slopes $(p_{\mathrm{raw}}, p_{\mathrm{odd}})$ |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Pereira–Egger (2020) ($608$-st proj) | `0.1358` | `0.9781` | `4.67e-4` | `131.53%` | `34.70%` | `(4.01, 5.00)` |
| Freitas *et al.* (2024) ($608$-st proj) | `0.1901` | `0.9889` | `2.11e-4` | `79.01%` | `27.93%` | `(3.99, 5.00)` |
| Biased $\alpha\text{-}\mathrm{RuCl}_3$ + $t_4$ ($608$-st proj) | `0.1703` | `0.9884` | `2.12e-3` | `5.51%` | `10.09%` | `(3.99, 5.00)` |
| Freitas *et al.* (2024) ($816$-st, $\lambda=0.15$) | `0.0205` | `0.9877` | `2.83e-4` | `100.19%` | `96.04%` | `(4.01, 5.00)` |

Notice the crisp epistemic boundary: on an electrically biased triangle where the leading $\mathcal{O}(t^2)$ signal is an order of magnitude larger ($\|\delta\bar{N}_l^{\mathrm{ex}}\|_2 = 2.12 \times 10^{-3}$), the perturbative charge density is accurate to `5.51%` raw (`10.09%` odd-$t_2'$). On unbiased triangles, by contrast, the connected odd-$t_2'$ third-order truncation still carries `27.9%`–`34.7%` finite-$g$ error in the charge-denominator regime and swells to **`96.04%`** at finite SOC $\lambda_{\mathrm{SOC}} = 0.15\text{ eV}$ because neutral $j_{\mathrm{eff}} = 3/2$ fifth-order pathways compete directly with $U$-suppressed third-order paths. All of these results remain **exact finite-cluster benchmarks**, not lattice-limit convergence proofs—establishing quantitatively where low-order microscopic formulas stay trustworthy and where higher-order finite-SOC renormalization matters.

## 4. Segregated 924-state Kramers hexagon ring-exchange audit and the $W_p$ erratum {#hexagon-ring-audit}

A natural next question in Kitaev materials is whether sixth-order hopping around a single honeycomb plaquette generates an appreciable six-spin Kitaev flux coupling $k_{\mathrm{ring}}\,W_p$ that stabilizes or destabilizes the $\mathbb{Z}_2$ flux sector. A full microscopic six-site multiorbital $t_{2g}$ calculation lives in a $\binom{36}{6} = 1{,}947{,}792$-state Fock space and remains an open frontier. As a tractable phenomenological testbed, one can construct a **two-mode single-band Kramers-doublet Hubbard hexagon** ($\binom{12}{6} = 924$ states) with assumed spin-dependent bond hopping $T_\gamma = t_{\mathrm{iso}}\mathbf{1}_2 + \mathrm{i} t_K \sigma^\gamma$, isolating odd-winding sixth-order ring processes by threading a Peierls magnetic flux $\Phi \in \{0, \pi\}$ through the plaquette and taking $H_{\mathrm{ring}}^{(6)} = \frac{1}{2}\bigl(H_{\mathrm{loop}}^{(6)}(0) - H_{\mathrm{loop}}^{(6)}(\pi)\bigr)$.

Auditing that phenomenological hexagon exposed three fundamental lessons—two mathematical and one about epistemic scoping:

1. **Outward vs. edge-axis $W_p$ commutation trap:** Label the six hexagon edges $(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)$ cyclically with Kitaev bond types $(x, y, z, x, y, z)$. At every vertex $i$, the unique **outward (missing)** bond axis defines the commuting Kitaev plaquette flux operator (Kitaev 2006):
   $$
   W_p^{\mathrm{true}} = \sigma_0^y \sigma_1^z \sigma_2^x \sigma_3^y \sigma_4^z \sigma_5^x,
   \qquad
   \bigl\|[W_p^{\mathrm{true}},\, \sigma_e^{\gamma_e}\sigma_{e+1}^{\gamma_e}]\bigr\|_F = 0 \;\;\forall e \in \{0,\dots,5\}.
   $$
   Projecting instead onto the edge-shifted cyclic string $W_p^{\mathrm{wrong}} = \sigma_0^x \sigma_1^y \sigma_2^z \sigma_3^x \sigma_4^y \sigma_5^z$ tests an operator that **strictly anticommutes** with all six Kitaev bonds ($\{W_p^{\mathrm{wrong}}, B_e\} = 0$)! Remarkably, pure-$t_{\mathrm{iso}}$ and pure-$t_K$ unit tests completely missed that error—in the pure-$t_K$ limit, a local single-site $\mathrm{SU}(2)$ gauge rotation $U_{b+1} = (-\mathrm{i}\sigma^{\gamma_b}) U_b$ maps the entire ring unitarily onto uniform scalar hopping while fixing both $W_p^{\mathrm{true}}$ and $W_p^{\mathrm{wrong}}$, forcing their projections to coincide identically! Only when *both* $t_{\mathrm{iso}} \neq 0$ and $t_K \neq 0$ does the gauge equivalence break, flipping the sign of $c(W_p)$ and reducing its magnitude by $3.8\times$–$13.8\times$.
2. **$H_{\mathrm{ring}}^{(6)}$ is not proportional to $W_p$:** Expanding the exact $64 \times 64$ Hermitian winding operator across all $4^6 = 4{,}096$ six-qubit Pauli strings (Parseval residual $\le 3.39 \times 10^{-21}$, matching BDL to $\le 7.31 \times 10^{-7}$) reveals that the commuting flux operator $W_p$ carries a vanishingly tiny fraction of the total Frobenius weight:

| Phenomenological Hexagon Control $(U_{\mathrm{eff}}, t_{\mathrm{iso}}, t_K)$ | Corrected $c(W_p)$ (eV) | $W_p$ Weight $64 c_{W_p}^2 / \|H_{\mathrm{ring}}^{(6)}\|_F^2$ | Nonzero Pauli Strings | Weight-6 Share |
| --- | :---: | :---: | :---: | :---: |
| $\mathrm{RuCl}_3$-scale $(2.0, 0.10, 0.16)$ | `-3.357e-6` | **`0.01230%`** | `2,080 / 4,096` | `97.97%` |
| $\mathrm{Na}_2\mathrm{IrO}_3$-scale $(2.5, 0.15, 0.20)$ | `-2.361e-6` | **`0.00194%`** | `2,080 / 4,096` | `97.97%` |
| Pure $t_{\mathrm{iso}}$ control $(2.0, 0.10, 0.00)$ | `-4.922e-7` | `0.53478%` | `544 / 4,096` | `97.86%` |
| Pure $t_K$ control $(2.0, 0.00, 0.16)$ | `-8.258e-6` | `0.53478%` | `544 / 4,096` | `97.86%` |

Across the $2{,}080$ active Pauli strings (`~97.97%` of weight $6$), competing non-commuting six-spin strings such as $\sigma^x\sigma^z\sigma^z\sigma^y\sigma^x\sigma^y$ (`-2.130e-5`, $6.34\times$ larger than $|c_{W_p}|$) and $\sigma^z\sigma^y\sigma^x\sigma^x\sigma^z\sigma^y$ (`-3.865e-5`, $16.37\times$ larger) completely dominate the ring operator, leaving $\|H_{\mathrm{ring}}^{(6)} - c(W_p) W_p\|_F > 0.9999\,\|H_{\mathrm{ring}}^{(6)}\|_F$.
3. **Strict phenomenological vs. microscopic segregation:** Direct one-particle Kramers projection of real symmetric $t_{2g}$ hopping is purely scalar, $B^\dagger(\mathbf{1}_2 \otimes \mathbf{T}_\gamma) B = \frac{2t_1 + t_3}{3}\mathbf{1}_2$, and does *not* generate an $\mathrm{i} t_K \sigma^\gamma$ single-band hopping matrix. Phenomenological Kramers-hexagon outputs must therefore stay strictly segregated from multiorbital $t_{2g}$ bond tables rather than being fed downstream as microscopic ring-exchange couplings.

With the microscopic cluster derivation and its physical-hopping boundaries cleanly audited, the next two companion posts step up to the lattice many-body problem itself: first constructing rigorous numerical energy sandwiches and exact finite-torus susceptibility oracles, and then probing fractionalized Majorana and vison dynamics with two-dimensional coherent spectroscopy.

## References

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Bravyi, S., DiVincenzo, D. P., and Loss, D. (2011), *Schrieffer–Wolff transformation for quantum many-body systems*, Ann. Phys. **326**, 2793–2826.
- Winter, S. M., Li, Y., Jeschke, H. O., and Valentí, R. (2016), *Challenges in design of Kitaev materials: Magnetic interactions from competing energy scales*, Phys. Rev. B **93**, 214431.
- Pereira, R. G., and Egger, R. (2020), *Electrical Access to Ising Anyons in Kitaev Spin Liquids*, Phys. Rev. Lett. **125**, 227202.
- Freitas, L. R. D., Bauer, T., Egger, R., and Pereira, R. G. (2024), *Electric polarization near vortices in the extended Kitaev model*, npj Quantum Materials **9**, 33.

---

**Series navigation:** [Part 1: Hubbard–Kanamori Multiplets & Dressed Charge Density](./kd-foundations-part1-sw-multiplets-and-charge-density.html) · **Part 2 (this post)** · *Companion series:* [Exact Oracles, SDP Sandwich & Susceptibility](./kn-foundations-exact-oracles-sdp-and-susceptibility.html) · [2D Coherent Spectroscopy](./kcs-foundations-2d-coherent-spectroscopy.html) · [Walk Geometry Part 3: Full-Q Two-Vison Resolvent](./kwg-foundations-part3-full-q-two-vison-perturbation.html).
