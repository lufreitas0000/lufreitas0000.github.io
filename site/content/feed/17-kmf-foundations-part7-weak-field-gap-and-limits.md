---
id: "kmf-foundations-part7-weak-field-gap-and-limits"
title: "Majorana Mean-Field Theory (Part 7): Exact Weak-Field Brillouin Integrals and the Cubic Gap Paradox"
subtitle: "Closing auxiliary KKT weak-field response to 15 digits via Borwein's constant and complete elliptic integrals, the factor-of-4 Bloch-to-Bogoliubov bridge, and why exact many-body physics beats sc-MFT by two orders of magnitude"
date: "2026-12-02"
revised_at: "2026-12-06"
order: 97
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Self-Consistent Majorana Mean-Field Theory (Parts 1–7)"
prerequisites: "Parts 1–6: Pure Kitaev Majorana pairing, KKT gauge multipliers, and Pauli vs. spin-1/2 normalizations."
conventions: "Isotropic ferromagnetic Kitaev model in Pauli units H_0 = -|K| sum_{<ij>_a} sigma_i^a sigma_j^a (|K| = 1; canonical spin-1/2 K_spin = -4) with weak [111] Zeeman field h = (h/sqrt(3))(1,1,1) (spin-1/2 h_spin = 2 h_Pauli). Canonical Bogoliubov Hamiltonian H_can(k) = 4 H_Bloch(k) gives canonical Dirac band separation Delta_can = 4 Delta_K^MF = 2 |m_Dirac|."
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "perturbation-theory"
  - "elliptic-integrals"
  - "quantum-spin-liquids"
keywords:
  - "weak-field cubic Dirac gap"
  - "KKT multiplier activation"
  - "Borwein random-walk constant"
  - "honeycomb elliptic resolvent"
  - "Bloch vs Bogoliubov normalization"
  - "zero-field Pauli susceptibility"
  - "Feshbach-Schur reduction"
figures:
  - src: "../../assets/img/gallery/feed/kmf-weak-field-cubic-gap-paradox.svg"
    alt: "Two-panel warm-parchment diagram showing (a) the third-order Feshbach-Schur virtual loop in auxiliary KKT sc-MFT connecting the matter Dirac cone through rigid flat b-Majorana dimers at +/-E_g via the unphysical KKT counter-field H_lambda along with exact 15-digit elliptic constants, and (b) quantitative bar charts comparing auxiliary sc-MFT against exact finite-torus spin-ED and full-Q many-body perturbation theory for both zero-field susceptibility (5.5x gap) and the cubic Dirac gap (~180x gap)"
    caption: "The weak-field cubic gap paradox: (a) inside auxiliary KKT sc-MFT, the cubic Dirac gap $c_{\\mathrm{MF}}^{\\mathrm{cont}} h^3 = 10.6418\\,h^3$ is generated entirely through rigid localized $b$-dimers ($2 E_g = 2.099|K|$) and the unphysical counter-field $H_\\lambda$ ($P_G H_\\lambda P_G = 0$); (b) exact spin-ED susceptibility and full-$Q$ two-vison perturbation theory sit $4.4\\times$–$5.5\\times$ higher in $\\chi_0$ and two orders of magnitude higher in $\\Delta_K / h^3$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 7 of the Majorana sc-MFT series: deriving the exact 15-digit closed-form Brillouin-zone solution of weak-field auxiliary KKT sc-MFT (exact susceptibility, KKT multiplier ratio refuting the empirical sqrt(5) guess, and cubic Dirac gap prefactor), auditing the factor-of-4 Bloch vs. canonical Bogoliubov bridge, and exposing the two-order-of-magnitude physical gap paradox resolved in the companion walk-geometry series."
---

Applying a weak magnetic field $\mathbf{h} = (h_x, h_y, h_z)$ to the isotropic Kitaev honeycomb spin liquid breaks time-reversal symmetry and opens a topological chiral gap scaling as $h_x h_y h_z / K^2$ (or $h^3 / K^2$ along the $[111]$ direction) at the Majorana Dirac cones (Kitaev 2006). Because self-consistent Majorana mean-field theory reproduces that exact cubic scaling law $c_{\mathrm{MF}}\,h^3$ when KKT gauge multipliers are enforced, it is tempting to assume that sc-MFT has captured the microscopic perturbation mechanism.

Look closely at the virtual intermediate states, however, and a striking paradox emerges. Inside the exact spin liquid, a single spin operator $\sigma_i^\alpha = \mathrm{i} b_i^\alpha c_i$ flips the adjacent link variable $u_e: +1 \to -1$ and excites a pair of $\mathbb{Z}_2$ visons at the soft two-vison energy threshold $\Delta_{2v} \approx 0.2633\,|K|$. Inside unprojected KKT sc-MFT, by contrast, the gauge $b$-Majoranas remain locked into **rigid, immobile flat dimers** at canonical excitation energy $2 E_g = 4|K|v \approx 2.0995\,|K|$—nearly eight times stiffer than the physical two-vison gap—and the third-order chiral loop is closed strictly by the KKT Lagrange-multiplier counter-field $H_\lambda = \sum_i \boldsymbol{\lambda}_i\cdot\hat{\mathbf{R}}_i$, an operator that **vanishes identically on the physical spin subspace** ($P_G H_\lambda P_G \equiv 0$).

This closing post of the sc-MFT series solves the weak-field auxiliary KKT problem in exact 15-digit closed form, audits every convention factor cleanly, and quantifies the exact discrepancy against finite-torus exact diagonalization—opening the bridge directly into the companion spectral-geometry series.

## 1. Zero-field background and Borwein's walk constant $W_3(1)$ {#borwein-background}

Working in Pauli normalization ($K_{\mathrm{Pauli}} = -|K| = -1$, canonical spin-$1/2$ $K_{\mathrm{spin}} = -4$), the zero-field zero-flux fixed point ($\mathsf{V}^{(0)} = \mathbf{0}$, $\boldsymbol{\lambda}^{(0)} = \mathbf{0}$, $u_g = +1$) separates cleanly into one dispersive matter channel with canonical Bogoliubov energies $\pm\varepsilon_0(\mathbf{k}) = \pm 2|K|\,|f(\mathbf{k})|$ ($f(\mathbf{k}) = 1 + e^{-\mathrm{i}k_1} + e^{-\mathrm{i}k_2}$) and three flat localized gauge-dimer channels at $\pm E_g = \pm 2|K|v$, where

$$
v \equiv |\bar{u}_0| = \frac{1}{3} W_3(1),
\qquad
W_3(1) = \int_{[0, 2\pi)^2} |f(\mathbf{k})|\,\frac{\mathrm{d}^2\mathbf{k}}{(2\pi)^2}.
$$

By Borwein, Nuyens, Straub, and Wan (2012, Theorem 4.2), the mean length of a three-step planar random walk admits an exact closed-form Gamma evaluation:

$$\begin{aligned}
W_3(1)
&= \frac{3\cdot 2^{1/3}}{16\pi^4}\,\Gamma\!\left(\frac{1}{3}\right)^6
+ \frac{32\pi^2}{2^{1/3}\,\Gamma(1/3)^6} \\
&= 1.574597237551894\dots
\end{aligned}$$

This fixes the flat gauge-dimer energy scale analytically to machine precision: $v = 0.524865745850631\dots$, $E_g = 1.049731491701262\dots\,|K|$, and canonical two-level dimer separation $2 E_g = 4|K|v = 2.099462983402525\dots\,|K|$.

## 2. Exact 15-digit reduction to one 1D complete elliptic integral {#elliptic-reduction}

Turning on a weak uniform field $\mathbf{h} = (h_x, h_y, h_z)$ induces an on-site perturbation combining the bare Zeeman field, the Hartree molecular field from the single $\gamma$-bond per site, and the KKT gauge multiplier $\lambda_\gamma$, controlled by the combined matter–gauge coupling $\alpha_\gamma = \lambda_\gamma - 2 h_\gamma - 2|K| m_\gamma$ (where $m_\gamma = \langle\sigma_s^\gamma\rangle$ is the Pauli magnetization).

First-order perturbation of the Bloch spectral projector around $H_0(\mathbf{k})$ yields three exact simplifications:

1. **Pointwise cancellation of $\mathcal{O}(h)$ Fock bond mixing:** The off-diagonal matter–gauge bond shift $(\delta\mathsf{U}_b)_{0\gamma}$ vanishes identically at every wavevector $\mathbf{k}$, entering only at $\mathcal{O}(h^2)$ and dropping completely out of linear response.
2. **Exact reduction of the matter–gauge bubble to the honeycomb density of states:** Using $C_3$ rotational symmetry over the Brillouin zone collapses the 2D momentum sum into a single 1D integral weighted by the exact elliptic honeycomb density of states $\rho_{\mathrm{hc}}(x)$ (Hobson & Nierenberg 1953; derived geometrically from Pearson's walk in Part 1 of the walk-geometry series):
   $$
   \begin{aligned}
   \mathcal{J}_{\mathrm{mg}}
   &= \frac{1}{2|K|}\int_{[0,2\pi)^2}
      \frac{1 + \frac{1}{3}|f(\mathbf{k})|}{|f(\mathbf{k})| + v}\,
      \frac{\mathrm{d}^2\mathbf{k}}{(2\pi)^2} \\
   &= \frac{1}{|K|}\left[\frac{1}{6} + \frac{3 - v}{6}\,I_0(v)\right], \\
   I_0(v) &= \int_0^3 \frac{\rho_{\mathrm{hc}}(x)}{x + v}\,\mathrm{d}x
   = 0.544978259921615\dots,
   \end{aligned}
   $$
   yielding $\mathcal{J}_{\mathrm{mg}} = 0.391482393149785\dots\,|K|^{-1}$ (verified to $2.22\times 10^{-16}$, one double-precision ULP, against 45-digit arithmetic–geometric-mean quadrature).
3. **Purely local gauge-sector KKT closure:** Because inter-axis bond phases average to zero across the Brillouin zone, the KKT constraint $\langle\hat{R}_s^\gamma\rangle = 0$ closes algebraically as $\lambda_\gamma = 4|K|v\,m_\gamma = 2 E_g\,m_\gamma$.

Solving the resulting $2\times 2$ linear system fixes every $\mathcal{O}(h)$ response coefficient in closed form ($|K_{\mathrm{Pauli}}| = 1$):

$$
\begin{aligned}
\chi_{\mathrm{MF}}^{\mathrm{Pauli}}
&= \frac{m_\gamma}{h_\gamma}
= \frac{2\mathcal{J}_{\mathrm{mg}}}{1 + 2|K|(2v - 1)\mathcal{J}_{\mathrm{mg}}} \\
&= 0.753620313431478\dots\,|K|^{-1}, \\
r_\lambda
&= \frac{\lambda_s^\gamma}{h_\gamma}
= 4|K|v\,\chi_{\mathrm{MF}}^{\mathrm{Pauli}}
= 1.582197951589598\dots, \\
r_\alpha
&= \frac{\alpha_\gamma}{h_\gamma}
= -\frac{2}{1 + 2|K|(2v - 1)\mathcal{J}_{\mathrm{mg}}} \\
&= -1.925042675273359\dots
\end{aligned}
$$

Two immediate checks clarify historical numerical fits. First, in spin-$1/2$ normalization ($\mathbf{S}_i = \boldsymbol{\sigma}_i/2$), the exact per-site auxiliary susceptibility is $\chi_{\mathrm{MF}}^{S=1/2} = \frac{1}{4}\chi_{\mathrm{MF}}^{\mathrm{Pauli}} = 0.188405078357870\dots\,|K_{\mathrm{Pauli}}|^{-1} = 0.753620313431478\dots\,|K_{\mathrm{spin}}|^{-1}$. Second, stacking the two sublattice multiplier vectors $(\boldsymbol{\lambda}_A^*, \boldsymbol{\lambda}_B^*) \in \mathbb{R}^6$ of the primitive two-site cell gives the exact Euclidean norm ratio

$$
\frac{\|\boldsymbol{\lambda}^*\|_2}{h} = \sqrt{2}\,r_\lambda = 2.237565801496938\dots,
$$

which definitively **refutes** the earlier empirical guess $\sqrt{5} = 2.236067977500$ (which sits $-0.0670\%$ below the true elliptic constant).

## 3. Exact cubic Dirac mass and the factor-of-4 normalization bridge {#cubic-gap-bridge}

Evaluating the dressed third-order Feshbach–Schur effective Hamiltonian $H_{\mathrm{eff}}^{(3)}(\mathbf{K}) = P\,\delta V_{PQ}(H_0^{(Q)})^{-1}\delta V_{QQ}(H_0^{(Q)})^{-1}\delta V_{QP}\,P$ directly at the Dirac corner $\mathbf{K}$—where $(H_0^{(Q)})^{-1} = H_0^{(Q)}/E_g^2$ and $\delta V_{QQ}$ is supplied exclusively by the KKT gauge term $r_\lambda h_\gamma$—gives the exact signed chiral Dirac mass and canonical particle–hole separation:

$$
\begin{aligned}
m_{\mathrm{Dirac}}(\mathbf{h})
&= +\frac{3\sqrt{3}\,r_\alpha^2 r_\lambda}{E_g^2}\,h_x h_y h_z
+ \mathcal{O}(\|\mathbf{h}\|^5), \\
\Delta_{\mathrm{can}}(\mathbf{h})
&= 2|m_{\mathrm{Dirac}}(\mathbf{h})|
= \frac{6\sqrt{3}\,r_\alpha^2 r_\lambda}{E_g^2}\,|h_x h_y h_z|.
\end{aligned}
$$

Along the $[111]$ direction ($h_x h_y h_z = h^3 / (3\sqrt{3})$), the $3\sqrt{3}$ cancels cleanly, delivering the exact continuum cubic gap coefficient of auxiliary KKT sc-MFT:

$$
c_{\mathrm{MF}}^{\mathrm{cont}} \equiv \lim_{h\to 0}\lim_{N_k\to\infty} \frac{\Delta_{\mathrm{can}}(h)}{h^3}
= \frac{2 r_\alpha^2 r_\lambda}{E_g^2}
= \frac{16\,\mathcal{J}_{\mathrm{mg}}}{|K|^2 v\,\bigl(1 + 2|K|(2v - 1)\mathcal{J}_{\mathrm{mg}}\bigr)^3}
= 10.641799801488216\dots\,|K|^{-2}.
$$

Because internal Majorana Bloch matrices $\mathcal{H}_{\mathrm{Bloch}}(\mathbf{k}) = \frac{\mathrm{i}}{4}\mathcal{M}(\mathbf{k})$ differ by an exact factor of $4$ from canonical fermionic Bogoliubov excitation energies (and by a factor of $2$ from single-particle positive energies $|m_{\mathrm{Dirac}}|$), every published gap comparison must state its normalization explicitly:

| Normalization / Convention | Exact Relation to $c_{\mathrm{MF}}^{\mathrm{cont}}$ | 15-Digit Value ($|K_{\mathrm{Pauli}}| = 1$) |
| --- | --- | :---: |
| Canonical particle–hole band separation $\Delta_{\mathrm{can}}/h^3$ along $[111]$ (Pauli) | $1 \times c_{\mathrm{MF}}^{\mathrm{cont}}$ | `10.64179980148822` |
| Single-particle positive Dirac mass $|m_{\mathrm{Dirac}}|/h^3$ along $[111]$ (Pauli) | $\frac{1}{2}\,c_{\mathrm{MF}}^{\mathrm{cont}}$ | `5.32089990074411` |
| Internal Bloch-matrix gap $\Delta_K^{\mathrm{MF}}/h^3$ ($\mathcal{H}_{\mathrm{Bloch}} = \frac{\mathrm{i}}{4}\mathcal{M}$) | $\frac{1}{4}\,c_{\mathrm{MF}}^{\mathrm{cont}}$ | `2.66044995037205` |
| General-angle canonical prefactor $\Delta_{\mathrm{can}}/|h_x h_y h_z|$ (Pauli) | $3\sqrt{3}\,c_{\mathrm{MF}}^{\mathrm{cont}}$ | `55.29641382046197` |
| Canonical spin-$1/2$ units ($\Delta_{\mathrm{can}} / (h_{\mathrm{spin}}^3 / K_{\mathrm{spin}}^2)$) | $2\,c_{\mathrm{MF}}^{\mathrm{cont}}$ | `21.28359960297643` |

Three finite-field diagnostics confirm this exact formula against direct sc-MFT solves to $4.20\times 10^{-11}$ (extrapolated) and $1.47\times 10^{-10}$ (at $N_k = 25$):

- **Zero-component field ($[110]$, $h_z = 0$):** The signed chiral mass vanishes to $5.75\times 10^{-16}$, even though evaluating the spectrum at the fixed high-symmetry corner $\mathbf{K}$ shows an apparent $\mathcal{O}(h^2)$ gap ($3.80\times 10^{-4}$ at $h = 0.01$) simply because breaking $C_3$ shifts the gapless Dirac node away from $\mathbf{K}$.
- **Fifth-order wavefunction renormalization $Z$:** At finite $h$, the static Schur complement $S(E = 0)$ exceeds the direct eigenvalue gap by the exact renormalization factor $Z = \bigl(1 + (r_\alpha/E_g)^2 h^2\bigr)^{-1} \approx 1 - 3.363\,h^2$, explaining to four digits the $3.363\times 10^{-4}$ relative split observed at $h = 0.01$.
- **Auxiliary Dirac velocity softening:** Along $[111]$, the auxiliary Dirac cone softens quadratically as $v_F(h)/v_F(0) = 1 - 3.297\,h^2 + \mathcal{O}(h^4)$ toward the unprojected spinodal $h_c^* \approx 0.3325\,|K|$.

## 4. The quantitative paradox: why exact spin physics beats sc-MFT by two orders of magnitude {#weak-field-paradox}

Closing auxiliary KKT sc-MFT to 15 digits removes every numerical excuse: any remaining discrepancy against exact spin diagonalization is a **genuine physical failure** of unprojected flat-dimer mean-field theory. Comparing directly against exact finite-torus spin diagonalization exposes two massive deficits:

1. **Zero-field static susceptibility ($4.44\times$ to $5.45\times$ deficit):** On the smallest periodic torus whose ground manifold sits strictly in the zero-flux sector ($3\times 3$, $N = 18$, $g_0 = 3$, flux gap $\Delta_{\mathrm{flux}} = +0.216864$), exact spin diagonalization gives $\chi_{\mathrm{ED}}^{[111]} = 3.343038701081$ per site in Pauli units ($\chi^{S=1/2} = 0.835759675270$)—already **$4.436\times$ larger** than auxiliary sc-MFT's exact $0.753620313431$! In the thermodynamic limit, the true bulk susceptibility climbs further to $\chi_0^{\mathrm{Pauli}}(\infty) \approx 4.11$ (**$5.45\times$** larger than sc-MFT).
2. **Weak-field cubic Dirac gap (more than $100\times$ deficit):** Because the third-order gap scales inversely with the *square* of the intermediate-state energy denominator, replacing the soft two-vison threshold $\Delta_{2v} \approx 0.2633\,|K|$ by rigid flat gauge dimers at $2E_g \approx 2.0995\,|K|$ suppresses sc-MFT's cubic prefactor by two orders of magnitude: even non-scattering free matter gives $207.73\,h^3$, Kitaev's six-ordering static scalar approximation gives $24/\Delta_{2v}^2 = 346.19\,h^3$, and exact full-$Q$ many-body perturbation theory pushes the true Dirac-point gap coefficient into the $1477\text{--}3430\,h^3$ bracket (ratio-extrapolated center $\sim 1920\,h^3$)—roughly **$140\times$ to $320\times$ larger** than sc-MFT's exact $10.6418\,h^3$!

Why is the physical many-body gap not merely larger by the ratio $(2E_g/\Delta_{2v})^2 \approx 64$, but larger still—and why does the same virtual two-vison scattering soften the physical Dirac velocity by an order of magnitude more than free matter? Answering that question requires leaving mean-field theory entirely and studying the exact spectral geometry of Majorana fermions scattering off static and virtual $\mathbb{Z}_2$ visons. That is the exact thread picked up in the companion three-part spectral-geometry series, culminating in Part 3 on the full-$Q$ two-vison resolvent.

## References

- Hobson, J. P., and Nierenberg, W. A. (1953), *The statistics of a two-dimensional, hexagonal net*, Phys. Rev. **89**, 662.
- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Borwein, J. M., Nuyens, D., Straub, A., and Wan, J. (2012), *Some arithmetic properties of short random walk integrals*, Ramanujan J. **26**, 109–132; Borwein, J. M., Straub, A., Wan, J., and Zudilin, W. (2012), *Densities of short uniform random walks*, Canad. J. Math. **64**, 961–990.

---

**Series navigation:** [Part 1: Spin-1/2 Fractionalization](../../seminars/non-integrable-kitaev-layer/scmft-part1-so4-spin-representations.html) · [Part 2: HS Path Integrals & Grassmannian](../../seminars/non-integrable-kitaev-layer/scmft-part2-hs-and-grassmannian.html) · [Part 3: KKT Constraints & Lift Selection](../../seminars/non-integrable-kitaev-layer/scmft-part3-kkt-constraints-and-models.html) · [Part 4: Solvers & Certificates](../../seminars/non-integrable-kitaev-layer/scmft-part4-solvers-and-certificates.html) · [Part 5: Projection & Ghosts](./kmf-foundations-part5-projection-and-ghosts.html) · [Part 6: Klein Duality, RPA & Multi-Cell Phases](./kmf-foundations-part6-symmetry-rpa-and-multicell.html) · **Part 7 (this post)** · *Published Pure Kitaev companion Notes:* [KSL-101: Kinematics & Orthocenters](../../seminars/pure-kitaev-layer/pure-kitaev-kinematics-walks-and-dos.html) · [KSL-103: Exact Dynamics & Two-Vison Resolvents](../../seminars/pure-kitaev-layer/pure-kitaev-exact-dynamics.html).
