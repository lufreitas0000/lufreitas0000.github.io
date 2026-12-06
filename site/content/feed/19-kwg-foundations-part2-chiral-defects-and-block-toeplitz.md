---
id: "kwg-foundations-part2-chiral-defects-and-block-toeplitz"
title: "Spectral Geometry of the Kitaev Spin Liquid (Part 2): Chiral Vison Defects, Cauchy Residues, and Block-Toeplitz Factorization"
subtitle: "Gauge-covariant link reversals, Lippmann-Schwinger bound states and period-3 oscillations, Citardauq 1D contour integration, the Unimodular Symbol Theorem, and constant-rank endpoint determinants"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 99
visible: false
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
series: "Spectral Geometry of the Kitaev Spin Liquid (Parts 1–3)"
prerequisites: "Part 1: Zero-flux honeycomb Bloch Hamiltonian, clean lattice resolvent G_0(z), and unified chiral-kappa conventions."
conventions: "Fixed-kappa quadratic chiral Majorana Hamiltonian H[u; J, kappa] with J = 1, kappa = kappa_KWG = 2 kappa_static, single-particle band edge E_th = 3 sqrt(3) |kappa|, and full particle-hole gap Delta_K = 6 sqrt(3) |kappa|. Primitive honeycomb vectors a_1 = (1, 0), a_2 = (1/2, sqrt(3)/2); vertical bond type bt=2 carries dual plaquette step Delta p = (+1, 0). Fixed-kappa quadratic results are kept strictly separate from physical Zeeman perturbation theory (Part 3)."
tags:
  - "kitaev-model"
  - "visons"
  - "majorana-zero-modes"
  - "lippmann-schwinger"
  - "toeplitz-operators"
  - "quantum-spin-liquids"
keywords:
  - "Lippmann-Schwinger Fredholm determinant"
  - "gauge-deformation invariance"
  - "Lahtinen period-3 oscillation"
  - "Citardauq Cauchy residue"
  - "Unimodular Symbol Theorem"
  - "block-Toeplitz factorization"
  - "Woodbury-Schur endpoint matrix"
figures:
  - src: "../../assets/img/gallery/feed/kwg-chiral-defect-block-toeplitz.svg"
    alt: "Two-panel warm-parchment diagram showing (a) a real-space honeycomb strip with a separated two-vison parallel string of length R = 3, highlighting the two pink endpoint visons, light-blue flipped vertical bonds, green repeating d=4 interior cells, amber fixed overhangs, and the unimodular Woodbury-Schur determinant factorization, and (b) the exact in-gap bound-state splitting E_0(R) for R = 1..9 at kappa = 0.1 demonstrating the period-3 intervalley rebound E_0(3) > E_0(2) and machine-precision agreement with sparse torus exact diagonalization"
    caption: "Exact scattering theory of separated chiral visons: (a) flipping $R$ parallel vertical bonds creates two endpoint visons connected by a repeating $d = 4$ interior strip whose unimodular symbol ($\\det\\mathcal{M} \\equiv 1$) proves strictly zero bulk string tension; (b) the fixed $4\\times 4$ endpoint determinant tracks the period-$3$ Majorana splitting oscillation across $R = 1\\dots 9$ to $\\le 1.22 \\times 10^{-15}$ against periodic torus exact diagonalization."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Part 2 of the spectral-geometry series: casting separated chiral Z_2 vison strings as exact finite-rank Lippmann-Schwinger perturbations, proving gauge-deformation invariance, collapsing the 2D chiral resolvent to a 1D Citardauq Cauchy-residue integral accurate to 2.8e-17, proving zero bulk string tension via the Unimodular Symbol Theorem, and reducing arbitrary-R vison splitting to a fixed 4x4 (or 7x7) block-Toeplitz endpoint determinant."
---

Flipping a straight chain of $R$ honeycomb links from $u_e = +1$ to $u_e = -1$ inserts a pair of $\mathbb{Z}_2$ vortices (visons) at the two ends of the chain separated by distance $R\mathbf{a}_1$. On a large $L\times L$ lattice with $2L^2$ Majorana sites, finding the exponentially small energy splitting $E_0(R)$ of the Majorana modes bound to those two visons looks like a massive $2L^2$-dimensional diagonalization problem—especially when $R$ grows large enough to resolve intervalley oscillations without finite-size torus interference.

Because the flipped links modify the Hamiltonian strictly along a narrow one-dimensional strip, however, scattering theory turns the problem inside out. The entire $2L^2$-dimensional lattice collapses into an exact finite-rank **Fredholm determinant** supported only on the flipped strip, and along a straight repeating string that determinant factors algebraically into a repeating **block-Toeplitz bulk operator** times a tiny **fixed-size endpoint matrix** ($4\times 4$ for a parallel string, $7\times 7$ for a zigzag string)—independent of how far apart the visons sit. Even better, the determinant of the block-Toeplitz symbol equals **$1$ identically**, proving directly from operator theory that a true two-vison gauge string carries strictly zero bulk string tension.

Every theorem and numerical benchmark in this post applies strictly to the **fixed-$\kappa$ quadratic chiral Kitaev Majorana Hamiltonian** $H[u; J, \kappa]$ (chiral band edge $E_{\mathrm{th}} = 3\sqrt{3}|\kappa|$, full gap $\Delta_K = 6\sqrt{3}|\kappa|$ in the $\kappa_{\mathrm{KWG}} = 2\kappa_{\mathrm{static}}$ convention of Part 1), separating exact quadratic defect geometry cleanly from physical Zeeman perturbation theory in Part 3.

## 1. Direct link-sign assembly, vison geometry, and gauge invariance {#gauge-invariance}

In the chiral Kitaev model, flipping a finite set of links $F$ ($u(e) = -1$ for $e \in F$, $+1$ otherwise) alters both nearest-neighbor bonds and next-nearest-neighbor Haldane wedges passing through any hinge vertex incident to $F$. Writing the defect potential directly as the link-sign difference $V_C = H[u] - H[+1]$ yields

$$
\begin{aligned}
(V_C)_{A, B} &= 2\mathrm{i}J\bigl(u(e) - 1\bigr) = -4\mathrm{i}J \qquad (e \in F), \\
(V_C)_{s_1, s_2} &= \mathrm{i}\kappa\bigl(u(e_1)u(e_2) - 1\bigr) \qquad (s_1 \xrightarrow{e_1} v \xrightarrow{e_2} s_2).
\end{aligned}
$$

Whenever both legs of a next-nearest-neighbor wedge are flipped simultaneously, $u(e_1)u(e_2) - 1 = (-1)(-1) - 1 = 0$ vanishes automatically. On an $8$-bond touching zigzag string, this shared-vertex rule cancels exactly $14$ of the $32$ raw wedges without any manual book-keeping.

Choosing the link orientation matters critically for physical geometry:

- **Canonical two-vison parallel string (`parallel_y`):** Flipping $R$ vertical links $C_R^\parallel = \{(A(r,0), B(r,-1)) : r = 0, \dots, R-1\}$ steps horizontally across the dual lattice ($\Delta p = (+1, 0)$ per link). All interior plaquettes flip twice and cancel, leaving **exactly two visons** at $p(0,-1)$ and $p(R,-1)$ separated by $R\mathbf{a}_1$.
- **Gauge-equivalent zigzag string (`zigzag`):** Flipping the alternating upper chain differs from $C_R^\parallel$ solely by local $\mathbb{Z}_2$ star flips on $\{A(r,0)\}$, producing the exact same two visons and global Wilson sector.
- **Physical contrast—$2R$-vison dipole ladder:** Translating a slanted link (dual step $\Delta p = (+1, -1)$) horizontally along $\mathbf{a}_1$ fails to cancel neighboring plaquettes and creates **$2R$ uncancelled visons** (one vison dipole per rung).

By the Lippmann–Schwinger resolvent identity $G = G_0 + G_0 T G_0$ with $T(z) = V(\mathbf{1} - G_0(z)V)^{-1}$ and Sylvester's determinant identity, bound-state energies strictly inside the chiral gap ($|E| < E_{\mathrm{th}}$) satisfy the finite-support Fredholm determinant equation

$$
D_C(z) \equiv \det\!\bigl(\mathbf{1} - G_0(z)V_C\bigr) = \det\!\bigl(\mathbf{1}_{|S|} - G_{0,SS}(z)\,V_{C,SS}\bigr) = 0.
$$

If two finite strings $C$ and $C'$ connect the same visons and differ by local $\mathbb{Z}_2$ star flips $U_\Lambda = \operatorname{diag}(\pm 1)$ ($U_\Lambda^2 = \mathbf{1}$, $\det U_\Lambda = \pm 1$), then $H[u'] = U_\Lambda H[u] U_\Lambda$ forces **exact gauge-deformation invariance** of the full determinant:

$$
D_{C'}(z) = \frac{\det(z\mathbf{1} - U_\Lambda H[u] U_\Lambda)}{\det(z\mathbf{1} - H_0)} = (\det U_\Lambda)^2 D_C(z) = D_C(z).
$$

On an $L = 24$ torus at $R = 3, \kappa = 0.1, z = 0.2$, the `parallel_y` string ($|S| = 14$), `zigzag` string ($|S| = 16$), and a four-vertex detoured string ($|S| = 20$) agree in $D_C(z)$ to $3.39\times 10^{-17}$ and $6.83\times 10^{-17}$ and in $E_0 = 0.15877411929875$ to $< 10^{-14}$. Conversely, wrapping the string the opposite way around the torus changes the relative global Wilson homology $(W_1, W_2)$ from $(+1,+1)$ to $(+1,-1)$, shifting $E_0$ physically by $9.687\times 10^{-4}$ while matching the antiperiodic-$k_2$ Fredholm determinant of the short string to $< 10^{-11}$.

## 2. Shallow chiral modes and period-3 intervalley oscillations {#shallow-modes}

At $\kappa = 0$, a single flipped bond creates only a gapless pseudogap resonance with algebraic $1/R$ tails. Turning on nonzero chiral mass $\kappa \neq 0$ opens the bulk band edge $E_{\mathrm{th}} = 3\sqrt{3}|\kappa|$ and traps particle–hole conjugate discrete bound states $\pm E_0$ whose wavefunctions decay exponentially as $|\psi(R)|^2 \sim R^{-1} e^{-2R/\xi_D}$ with Dirac decay length $\xi_D = v_F/\sqrt{E_{\mathrm{th}}^2 - E_0^2}$ ($v_F = \sqrt{3}J$).

For an adjacent vison pair ($R = 1$) at $\kappa = 0.05$ ($L = 18$), the gauge-covariant perturbation (including all four flipped Haldane wedges) binds a mode at $|E_0|/\Delta_K \approx 0.3542$ ($|E_0|/E_{\mathrm{th}} \approx 0.7084$), shifted noticeably from the pure nearest-neighbor flip ($0.3700$) and matching exact torus diagonalization to $< 10^{-11}$. At very small mass ($\kappa = 0.02$), the adjacent-pair mode becomes extremely shallow: on $L = 480$, periodic and half-step shifted meshes bracket $|E_0|/E_{\mathrm{th}}$ from opposite sides ($0.998317$ vs. $1.004447$), illustrating why continuum claims near the band edge require singular-value completeness checks and explicit finite-size bracketing rather than naive sign-change scans.

As two visons separate ($R = 1, 2, 3, \dots$), the localized Majorana zero modes bound to each isolated vison hybridize across distance $R$ with an exponentially decaying envelope modulated by the iconic **Lahtinen period-3 intervalley oscillation** $\propto \cos(\mathbf{K}\cdot\mathbf{R})$ (Lahtinen 2011). Because $\mathbf{K}\cdot\mathbf{a}_1 = 2\pi/3$, the splitting does not decay monotonically: at $\kappa = 0.1, J = 1$, $E_0(R)$ drops from $0.292130$ ($R = 1$) to $0.089070$ ($R = 2$), then **rebounds sharply upward** to $0.158774$ at $R = 3$ before decaying through $0.066257$ ($R = 4$), $0.044925$ ($R = 6$), and $0.014297$ ($R = 9$).

## 3. Exact 1D Cauchy-residue resolvent and Citardauq stabilization {#cauchy-residue}

Evaluating the clean thermodynamic Green's function $G_0(\Delta\mathbf{R}; z)$ via 2D Brillouin-zone grids becomes prohibitively expensive as $R$ grows or $\kappa$ shrinks. Fortunately, setting $w \equiv e^{\mathrm{i}k_2}$ reveals a hidden symmetry of the chiral secular denominator $D(k_1, w; z) = z^2 - \Delta(k_1, w)^2 - 4J^2|f(k_1, w)|^2$: it is **strictly invariant under the involution $w \mapsto e^{\mathrm{i}k_1}/w$** for every complex $z$.

Shifting to $\tilde{w} = e^{-\mathrm{i}k_1/2}w$ ($|\tilde{w}| = |w|$) and setting $u = \tilde{w} + \tilde{w}^{-1} = 2\cos(k_2 - k_1/2)$, $s = \sin(k_1/2)$, and $c = \cos(k_1/2)$ collapses the degree-$4$ Laurent polynomial in $w$ into an **exact closed-form quadratic in $u$**:

$$
\begin{aligned}
D(k_1, w; z) &= A_2(k_1)\,u^2 + A_1(k_1)\,u + A_0(k_1; z), \\
A_2 &= -4\kappa^2 s^2, \qquad A_1 = 8c(2\kappa^2 s^2 - J^2), \\
A_0 &= z^2 - 16\kappa^2 s^2 c^2 - 4J^2(1 + 4c^2).
\end{aligned}
$$

For every $z \notin \sigma(H_0)$ (including the entire chiral gap $|z| < E_{\mathrm{th}}$), no root lies on the unit circle $|\tilde{w}| = 1$: strictly **two roots** satisfy $|\tilde{w}_j| < 1$ when $\kappa \neq 0$ (and one root when $\kappa = 0$). As $s \to 0$, $|u_j| \to \infty$ causes naive quadratic subtraction to lose all digits; evaluating the larger exterior root $\tilde{w}_{\mathrm{out}} = \frac{1}{2}(u_j \pm \sqrt{u_j^2 - 4})$ and inverting via **Citardauq's formula** $\tilde{w}_{\mathrm{in}} = 1 / \tilde{w}_{\mathrm{out}}$ eliminates catastrophic cancellation completely. Summing the two interior Cauchy residues collapses every channel of the 2D clean resolvent to a single 1D integral over $k_1 \in [0, 2\pi)$ that matches $256\times 256$ 2D Brillouin-zone quadrature to **$2.80 \times 10^{-17}$** inside the chiral gap ($\kappa = 0.10, z = 0.25$) and **$8.54 \times 10^{-18}$** outside the continuum ($\kappa = 0, z = 7.5$).

## 4. The Unimodular Symbol Theorem and constant-rank block-Toeplitz factorization {#block-toeplitz}

For a straight repeating string of length $R$ along $\mathbf{a}_1$, partition the active defect sites into $R$ translated interior cells $\mathcal{C}_r = \mathcal{C}_0 + (r, 0)$ of size $d$ ($d = 4$ for $\kappa \neq 0$, $d = 2$ for $\kappa = 0$) plus $n_{\mathrm{ov}}$ fixed boundary overhangs $\mathcal{E}$ ($n_{\mathrm{ov}} = 2$ for `parallel_y`, $n_{\mathrm{ov}} = 4$ for `zigzag`). The infinite periodic string perturbation is strictly block-tridiagonal across cells, defining the $d\times d$ **block-Toeplitz symbol**

$$
\mathcal{M}^{(\kappa)}(z, k_1) \equiv \mathbf{1}_d - \hat{\mathcal{G}}(k_1; z)\bigl(V_0 + e^{\mathrm{i}k_1} V_{+1} + e^{-\mathrm{i}k_1} V_{-1}\bigr),
$$

with $R\times R$ block-Toeplitz truncation $\bigl(T_R[\mathcal{M}^{(\kappa)}]\bigr)_{r,c} = \int_0^{2\pi}\frac{\mathrm{d}k_1}{2\pi} e^{\mathrm{i}k_1(c-r)}\mathcal{M}^{(\kappa)}(z, k_1)$. Two exact structural theorems govern the finite-$R$ determinant:

1. **Unimodular Symbol Theorem (Zero Bulk String Tension):** For an infinite straight two-vison string ($C_\infty^\parallel$ or $C_\infty^{\mathrm{zz}}$), negating all Majorana operators in the upper half-plane $m_2 \ge 0$ maps $H_0 \mapsto U_{\mathrm{half}} H_0 U_{\mathrm{half}} = H[C_\infty]$ unitarily without creating a single vison anywhere on $\mathbb{Z}^2$. Because $U_{\mathrm{half}}$ commutes with translations along $\mathbf{a}_1$, it preserves the $k_1$-resolved resolvent determinant pointwise:
   $$
   \det\mathcal{M}_\parallel^{(\kappa)}(z, k_1) \equiv 1,
   \qquad
   \det\mathcal{M}_{\mathrm{zz}}^{(\kappa)}(z, k_1) \equiv 1
   \qquad \bigl(\forall\,k_1 \in [0, 2\pi),\; z \notin \sigma(H_0)\bigr).
   $$
   The bulk Szegő linear exponent $\frac{R}{2\pi}\int_0^{2\pi}\ln\det\mathcal{M}^{(\kappa)}(z, k_1)\,\mathrm{d}k_1 \equiv 0$ therefore vanishes identically—an exact first-principles proof that **two-vison gauge strings carry strictly zero bulk string tension**. By sharp contrast, the physical $2R$-vison dipole ladder is *not* pure gauge when infinite ($\max_{k_1}|\det\mathcal{M}_{\mathrm{ladder}}(0.25, k_1) - 1| = 1.003$), producing genuine linear Szegő growth proportional to $2R$ vison creation energies.
2. **Exact Constant-Rank Endpoint Factorization:** Every interior column $1 \le c \le R - 2$ of the interior block $M_{\mathrm{int}}$ coincides with $T_R[\mathcal{M}^{(\kappa)}]$ identically ($\le 5.55\times 10^{-16}$), while the boundary mismatch $M_{\mathrm{int}} - T_R = U L^T$ has **constant rank $k_{\mathrm{def}}$ independent of $R$**: strictly $k_{\mathrm{def}} = 2$ for `parallel_y` (from the two missing boundary Haldane wedges, third singular value $\le 1.13\times 10^{-15}$) and $k_{\mathrm{def}} = 3$ for `zigzag` (fourth singular value $\le 1.01\times 10^{-15}$). Bordered Woodbury–Schur reduction then factors the full $(4R + n_{\mathrm{ov}})\times(4R + n_{\mathrm{ov}})$ determinant into

$$
D_R(z) = \det\!\bigl(T_R[\mathcal{M}^{(\kappa)}]\bigr)\,\det\!\bigl(S_{\mathrm{endpoint}}(z)\bigr),
$$

where $S_{\mathrm{endpoint}}(z)$ has fixed dimension **`4 × 4`** (`parallel_y`) or **`7 × 7`** (`zigzag`) for *every* separation $R \ge 1$! Across $R \in \{1, 2, 3, 4, 6, 9\}$ on periodic tori ($L = 24, 27$, $\kappa = 0.1, J = 1$), the factored $4\times 4$ determinant reproduces independent sparse torus exact diagonalization to machine precision:

| Separation $R$ | Torus $L$ | Factored $4\times 4$ Fredholm $E_0$ | Sparse Torus ED $E_0$ | $|E_0^{\mathrm{Fredholm}} - E_0^{\mathrm{ED}}|$ | Relative $4\times 4$ Det Residual |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $1$ | $24$ | `0.29213003820155` | `0.29213003820155` | `1.11e-16` | `3.83e-17` |
| $2$ | $24$ | `0.08907024707345` | `0.08907024707345` | `1.25e-16` | `1.14e-16` |
| $3$ | $24$ | `0.15877411929875` | `0.15877411929875` | `2.22e-16` | `5.05e-17` |
| $4$ | $24$ | `0.06625683994787` | `0.06625683994787` | `1.22e-15` | `3.02e-17` |
| $6$ | $24$ | `0.04492482149098` | `0.04492482149098` | `4.16e-17` | `2.24e-16` |
| $9$ | $27$ | `0.01429737684914` | `0.01429737684914` | `1.74e-18` | `7.32e-16` |

Moreover, the factored `parallel_y` ($4\times 4$) and `zigzag` ($7\times 7$) determinants yield $E_0$ agreeing to `0.00e+00`, and at $R = 3, \kappa = 0.25$ the thermodynamic 1D-Cauchy factored root ($0.03897008201619$) matches $L = 36$ sparse torus exact diagonalization ($0.03897008201604$) to `1.48e-13`.

Now we are ready for the central many-body question left open in Part 7 of the sc-MFT series: when a real magnetic field creates *virtual* two-vison pairs dynamically rather than static fixed-$\kappa$ fluxes, how does the exact two-vison scattering T-matrix control the physical susceptibility, Dirac velocity, and cubic gap? Part 3 answers that question in full.

## References

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Willans, A. J., Chalker, J. T., and Moessner, R. (2010), *Disorder in a quantum spin liquid: Flux binding and local moment formation*, Phys. Rev. Lett. **104**, 237203.
- Lahtinen, V. (2011), *Interacting non-Abelian anyons as Majorana fermions in the honeycomb lattice model*, New J. Phys. **13**, 075009.
- Panigrahi, A., Coleman, P., and Tsvelik, A. (2023), *Analytic calculation of the vison gap in the Kitaev spin liquid*, Phys. Rev. B **108**, 045151.

---

**Series navigation:** [Part 1: Pearson Walks & Orthocenters](./kwg-foundations-part1-walks-orthocenters-and-elliptic-dos.html) · **Part 2 (this post)** · [Part 3: Full-Q Two-Vison Resolvent](./kwg-foundations-part3-full-q-two-vison-perturbation.html) · *Companion series:* [Majorana sc-MFT Part 7: Weak-Field Cubic Gap & Limits](./kmf-foundations-part7-weak-field-gap-and-limits.html).
