---
id: "kitaev-mf-solvable-limits"
title: "Anisotropic chains, dimers, and polarized limits"
subtitle: ""
date: "2026-11-26"
revised_at: "2026-12-02"
order: 80
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
external_url: "https://github.com/lufreitas0000/kitaev-mf"
tags:
  - "kitaev-model"
  - "majorana-mean-field"
  - "exact-limits"
  - "dualities"
  - "asymptotics"
keywords:
  - "1D Kitaev zigzag chain"
  - "isolated dimer flat bands"
  - "high-field polarized limit"
  - "bipartite sign inversion"
  - "Klein duality"
  - "Majorana mean-field theory"
figures:
  - src: "../../assets/img/gallery/feed/kmf-solvable-limits-map.svg"
    alt: "Two-panel warm-parchment diagram showing (a) exact solvable limits of the anisotropic Kitaev triangle and exact zero-field dualities, and (b) high-field [111] exact spin energy versus site-factorized mean-field asymptotics"
    caption: "Benchmark map for Majorana sc-MFT: (a) exact solvable corners (isolated dimers, 1D zigzag chains, isotropic Dirac QSL) and exact zero-field unitary equivalences including $8$-site $(2\\times 2)$ Klein duality; (b) why finite-field polarization is only asymptotic, missing the $-K^2/(6h)$ two-spin-flip quantum lowering."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "Which limits of the extended Kitaev honeycomb model are analytically solvable in both exact spin algebra and Gaussian Majorana mean-field theory—decoupled 1D zigzag chains, isolated dimers, bipartite sign inversion, and four-sublattice Klein duality—and why the generic finite-field polarized phase is only an asymptotic reference."
---

Away from the isotropic zero-field Kitaev point, self-consistent Majorana mean-field theory restricts a many-body spin problem to a non-convex family of Gaussian fermionic states. Finding a converged fixed point does not prove that the code is free of sign errors, nor does it establish physical accuracy in a generic phase. A practical way to discipline both the mathematics and the software is to map out the boundary corners and unitary equivalences where exact spin results are known independently—and to draw an equally sharp line separating genuinely solvable limits from regimes that are merely asymptotic.

## Conventions and the solvable-limit map {#conventions}

Throughout the `kitaev-mf` series, we fix a single canonical representation matching the production codebase (`constants.py`, `correlators.py`, `observables.py`). At each honeycomb vertex $i$, four Hermitian Majorana operators $\gamma_i = (\gamma_i^0, \gamma_i^1, \gamma_i^2, \gamma_i^3)^T$ obey the canonical anticommutation relations (CAR) $\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}$. Spin Pauli operators $\sigma_i^\gamma$ ($\gamma \in \{1,2,3\} \equiv \{x,y,z\}$) and the local fermion parity $\mathcal{D}_i$ are defined by

$$\begin{aligned}
\sigma_i^\gamma &= i \gamma_i^0 \gamma_i^\gamma = \frac{i}{2}\, \gamma_i^T \mathrm{N}^\gamma \gamma_i, \\
\mathcal{D}_i &= +\gamma_i^0 \gamma_i^1 \gamma_i^2 \gamma_i^3,
\quad \mathcal{D}_i = +1 \text{ on } \mathcal{F}_+ .
\end{aligned}$$

Under the odd-parity map $(\gamma_i^0, \gamma_i^1, \gamma_i^2, \gamma_i^3) = (-c_i, b_i^x, b_i^y, b_i^z)$, these agree identically with Kitaev's original definitions $\sigma_i^\gamma = i b_i^\gamma c_i$ and $D_i = b_i^x b_i^y b_i^z c_i = +1$, preserving $\sigma_i^x \sigma_i^y \sigma_i^z = i\mathcal{D}_i$. We adopt the ferromagnetic-negative exchange convention with every physical bond counted once,

$$\begin{aligned}
H &= \sum_{\langle ij \rangle_\gamma} \sum_{\alpha,\beta=1}^3
\sigma_i^\alpha \mathbf{J}_\gamma^{\alpha\beta} \sigma_j^\beta
- \sum_{i} \mathbf{h} \cdot \boldsymbol{\sigma}_i ,
\end{aligned}$$

where the pure Kitaev limit has $\mathbf{J}_\gamma^{\alpha\beta} = K_\gamma \delta^{\alpha\gamma}\delta^{\beta\gamma}$ ($K_\gamma < 0$ ferromagnetic). For a variational Gaussian state $|\Psi_{\mathrm{MF}}\rangle$ on directed $A \to B$ bonds $b = \langle ij \rangle_\gamma$, the real static correlation (covariance) matrices are

$$
U_b^{\mu\nu} = i \langle \gamma_i^\mu \gamma_j^\nu \rangle,
\qquad
V_s^{\mu\nu} = i \langle \gamma_s^\mu \gamma_s^\nu \rangle \quad (\mu \neq \nu),
$$

so that local magnetizations read $\langle \sigma_s^\gamma \rangle = V_s^{0\gamma}$, and quantum representability on every bond requires the two-site correlation matrix $\mathcal{C}_{ij}$ to be positive semidefinite (in particular, $\|U_b\|_2 \le 1$ whenever $V_i = V_j = \mathbf{0}$). The single-particle Bloch matrix assembled by the code is $\mathcal{H}(\mathbf{k}) = \frac{i}{4}\mathcal{M}(\mathbf{k})$; its positive eigenvalues $\mathcal{E}_n(\mathbf{k})$ equal one quarter of the canonical Bogoliubov quasiparticle excitation energies, $\varepsilon_n(\mathbf{k}) = 4\mathcal{E}_n(\mathbf{k})$.

Not every benchmark corner carries the same logical force. The table below separates exact solvability from exact unitary dualities and asymptotic limits.

| Regime | Parameter condition | Exact spin-model status | Gaussian Majorana MF status |
| --- | --- | --- | --- |
| Decoupled 1D zigzag chains | $K_x = K_y = K < 0$, $K_z = 0$, $\mathbf{h} = \mathbf{0}$ | Exact (maps to free 1D Majoranas; $2^{N/2}$ sector degeneracy) | Exact ground energy & active bond covariances ($U_x^{00} = U_y^{00} = -2/\pi$) |
| Isolated dimers (zero field) | $K_x = K_y = 0$, $K_z < 0$, $\mathbf{h} = \mathbf{0}$ | Exact two-site Ising dimers ($E_{\mathrm{site}} = -|K_z|/2$, gap $2|K_z|$) | Exact flat bands, saturated $U_z^{00} = -1$, exact energy & spin-flip gap |
| Isolated dimers + longitudinal field | $K_x = K_y = 0$, $K_z < 0$, $\mathbf{h} = (0,0,h_z)$ | Exact commuting Ising dimers ($E_{\mathrm{site}} = -|K_z|/2 - |h_z|$) | Exact on site-factorized/dimer branch; broken as soon as $K_x, K_y \neq 0$ or $h_{x,y} \neq 0$ |
| Bipartite sign inversion | Pure Kitaev $K_\gamma \mapsto -K_\gamma$, $\mathbf{h} = \mathbf{0}$ | Exact unitary equivalence ($E_{\mathrm{site}}$ & spectrum invariant) | Exact ($U_b^{00} \mapsto -U_b^{00}$, $U_b^{\gamma\gamma} = +1$ fixed) |
| Four-sublattice Klein duality | $(J,K,\Gamma,\Gamma') \mapsto (-J, K+2J, -\Gamma, \Gamma')$, $\mathbf{h} = \mathbf{0}$ | Exact unitary equivalence on infinite lattice (does *not* solve generic $JK\Gamma\Gamma'$) | Exact to $\le 6.66\times 10^{-16}$ on commensurate $8$-site $(2\times 2)$ supercell; $4$-site cell splits at $\mathcal{O}(\epsilon^3)$ under $\mathbf{O}_Z$ twist |
| High-field polarized regime | Isotropic $K < 0$, $\mathbf{h} = \frac{h}{\sqrt{3}}(1,1,1)$, $h \gg |K|$ | **Not exact at any finite $h$** ($E_{\mathrm{site}} = -h - |K|/2 - K^2/(6h) + \cdots$) | Site-factorized fixed point ($U_b \equiv \mathbf{0}$) gives classical $-h - |K|/2$ with zero $1/h$ fluctuations |

## Decoupled 1D zigzag chains {#zigzag}

Set $K_x = K_y = K < 0$, $K_z = 0$, and $\mathbf{h} = \mathbf{0}$. Geometrically, cutting every vertical $z$-rung tears the two-dimensional honeycomb lattice into parallel one-dimensional zigzag chains running along alternating $x$- and $y$-bonds. Every $z$-gauge Majorana $\gamma_i^3$ completely detaches from the Hamiltonian and sits at zero energy, while the matter fermions $\gamma_i^0$ hop solely along the chains.

In the canonical flux-free gauge ($U_x^{11} = U_y^{22} = +1$, $V_s = \mathbf{0}$, $\boldsymbol{\lambda} = \mathbf{0}$), the two-dimensional matter structure factor $f(\mathbf{k}) = 1 + e^{-2\pi i k_1} + e^{-2\pi i k_2}$ loses its constant $z$-bond term and collapses onto a one-dimensional cosine dispersion along $q = k_1 - k_2$:

$$\begin{aligned}
|f_{\mathrm{1D}}(\mathbf{k})|
&= \left| e^{-2\pi i k_1} + e^{-2\pi i k_2} \right|
= 2\left|\cos(\pi q)\right|, \\
\mathcal{E}_{\mathrm{matter}}(\mathbf{k})
&= \frac{|K|}{2}\left|f_{\mathrm{1D}}(\mathbf{k})\right|
= |K|\left|\cos(\pi q)\right|.
\end{aligned}$$

Because the primitive unit cell contains two active bonds sharing the entire one-dimensional matter bandwidth, $U_x^{00} + U_y^{00} = -\int_0^1 dq\, |f_{\mathrm{1D}}(q)| = -4/\pi$. By $x \leftrightarrow y$ reflection symmetry, each active bond carries half, while the decoupled $z$-bond vanishes identically:

$$
U_x^{00} = U_y^{00} = -\frac{2}{\pi} \approx -0.636619772368,
\qquad
U_z \equiv \mathbf{0},
\qquad
E_{\mathrm{site}}^{\mathrm{1D}} = -\frac{2|K|}{\pi}.
$$

In the 4-flavor Bloch spectrum $\mathcal{H}(\mathbf{k}) = \frac{i}{4}\mathcal{M}(\mathbf{k})$, the $x$- and $y$-gauge Majoranas form flat localized bond bands at $\pm |K|/\pi$, while the decoupled $\gamma^3$ flavor remains at $\mathcal{E} = 0$. Comparing against the exact 1D Kitaev spin chain confirms that $-\frac{2|K|}{\pi}$ is the exact thermodynamic ground-state energy per site (with the $2^{N/2}$-fold degeneracy of conserved bond-pair operators reflected in the uncoupled gauge degrees of freedom). On a finite $N_1 \times N_2$ Brillouin-zone mesh, the slope discontinuity of $|\cos(\pi q)|$ at $q = 1/2$ produces $\mathcal{O}(1/N^2)$ quadrature error rather than exponential convergence—an expected numerical behavior verified on a $48 \times 48$ mesh in `test_solvable_limits.py`.

## Isolated dimers and flat bands {#dimers}

Take the complementary anisotropic extreme: $K_x = K_y = 0$, $K_z = -|K_z| < 0$, and $\mathbf{h} = \mathbf{0}$. The honeycomb breaks into completely disconnected two-site Ising dimers, each governed by $H_{\mathrm{dimer}} = -|K_z|\,\sigma_A^z \sigma_B^z$. The exact spin spectrum of every dimer is elementary: two ferromagnetic ground states ($|\uparrow\uparrow\rangle, |\downarrow\downarrow\rangle$) at energy $-|K_z|$ (hence $E_{\mathrm{site}} = -|K_z|/2$), separated by an exact spin-flip excitation gap $2|K_z|$ from the two antiferromagnetic states ($|\uparrow\downarrow\rangle, |\downarrow\uparrow\rangle$).

Inside the four-flavor Majorana mean-field Bloch Hamiltonian, all $\mathbf{k}$-dependence disappears. The matter flavor $\gamma^0$ and the $z$-gauge flavor $\gamma^3$ pair exclusively across the $z$-bond into completely flat bands at $\mathcal{E} = \pm |K_z|/2$, while the uncoupled $x$- and $y$-gauge flavors $\gamma^1, \gamma^2$ remain flat zero modes at $\mathcal{E} = 0$. The four non-negative eigenvalues are therefore $[0, 0, \frac{|K_z|}{2}, \frac{|K_z|}{2}]$ at every wavevector. Converting back to canonical Bogoliubov normalization yields $\varepsilon = 4\mathcal{E} = 2|K_z|$, matching the exact Ising spin-flip gap of an isolated dimer.

At self-consistency, the $z$-bond covariances saturate the two-site representability bound $\|U_b\|_2 \le 1$ identically:

$$\begin{aligned}
U_z^{00} &= -1, & U_z^{33} &= +1, & U_x &= U_y \equiv \mathbf{0}, \\
E_{\mathrm{cell}} &= -|K_z|, & E_{\mathrm{site}} &= -\frac{|K_z|}{2}.
\end{aligned}$$

Adding a purely longitudinal field $\mathbf{h} = (0, 0, h_z)$ commutes with $\sigma_A^z \sigma_B^z$ and preserves exact solvability of the disconnected dimers, splitting the ground-state energy to $E_{\mathrm{site}} = -|K_z|/2 - |h_z|$. That solvability disappears immediately once either transverse field components ($h_x, h_y \neq 0$) or nonzero inter-dimer couplings ($K_x, K_y \neq 0$) are switched on together with the field.

## Bipartite sign inversion and four-sublattice Klein duality {#dualities}

Two exact unitary equivalences of the zero-field spin Hamiltonian supply non-perturbative consistency tests away from the 1D and dimer corners, without making the underlying phases analytically solvable.

**Bipartite sign inversion ($K \mapsto -K$ at $\mathbf{h} = \mathbf{0}$).** On the bipartite honeycomb lattice, flipping the sign of the matter Majorana on sublattice $B$ alone ($\gamma_A^0 \mapsto +\gamma_A^0$, $\gamma_B^0 \mapsto -\gamma_B^0$) while holding the bond gauge variables $U_b^{\gamma\gamma} = +1$ fixed reverses the sign of every pure Kitaev coupling $K_\gamma \mapsto -K_\gamma$. Consequently, the ferromagnetic ($K = -1$) and antiferromagnetic ($K = +1$) zero-field Kitaev models have strictly identical Bloch spectra and identical ground-state energy densities, while their matter bond correlators reverse sign: $U_b^{00}(+K) = -U_b^{00}(-K)$ (`test_tst_red_03_bipartite_sign_inversion`). Switching on any magnetic field breaks this symmetry explicitly because the Zeeman term distinguishes ferromagnetic alignment from antiferromagnetic frustration.

**Four-sublattice Klein duality (Kimchi & Vishwanath 2014).** At $\mathbf{h} = \mathbf{0}$, performing canonical $\pi$-rotations about alternating spin axes on the four sublattices $(A_1, B_1, A_2, B_2)$ defines an exact unitary transformation $\mathcal{K}$ of the infinite-lattice extended $JK\Gamma\Gamma'$ spin Hamiltonian:

$$
\mathcal{K}: (J, K, \Gamma, \Gamma') \longmapsto (-J,\; K + 2J,\; -\Gamma,\; \Gamma').
$$

This duality does **not** make generic $JK\Gamma\Gamma'$ models solvable; rather, it guarantees that dual parameter points share the exact same thermodynamic energy density $E_{\mathrm{site}}(\mathbf{p}) = E_{\mathrm{site}}(\mathcal{K}(\mathbf{p}))$. Fixing the invariant sum $K_0 = K + J$ and parameterizing perturbations by $\boldsymbol{\epsilon} = (\epsilon_J, \epsilon_\Gamma)$ gives a symmetric slice $\mathbf{p}(\boldsymbol{\epsilon}) = (\epsilon_J, K_0 - \epsilon_J, \epsilon_\Gamma, \Gamma'_0)^T$ satisfying $\mathcal{K}(\mathbf{p}(\boldsymbol{\epsilon})) = \mathbf{p}(-\boldsymbol{\epsilon})$.

On a commensurate $8$-site $2\times 2$ honeycomb supercell—matching the full $(2\mathbf{a}_1, 2\mathbf{a}_2)$ lattice period of the four-sublattice Klein tiling—this unitary equivalence holds with **zero boundary twist** for arbitrary spin orientations, locking energies to $\le 6.66\times 10^{-16}$ and Bloch spectra to $\le 1.11\times 10^{-15}$ across the entire Kitaev–Heisenberg circle (developed further in Part 6 of the Majorana sc-MFT series). By contrast, on the smaller periodic 4-sublattice rectangular Bloch cell (`make_honeycomb_4site_rectangular`), wrapping bonds across the supercell boundary introduces a relative $\mathbf{O}_Z$ rotation twist between $\mathbf{p}(\boldsymbol{\epsilon})$ and $\mathbf{p}(-\boldsymbol{\epsilon})$, creating a finite-cell energy splitting $\delta E_{\mathrm{site}}(\boldsymbol{\epsilon}) = E_{\mathrm{site}}(\mathbf{p}(\boldsymbol{\epsilon})) - E_{\mathrm{site}}(\mathbf{p}(-\boldsymbol{\epsilon}))$. By construction $\delta E_{\mathrm{site}}$ is strictly odd ($\delta E_{\mathrm{site}}(-\boldsymbol{\epsilon}) = -\delta E_{\mathrm{site}}(\boldsymbol{\epsilon})$), killing all even Taylor terms. Moreover, at the unperturbed Kitaev point $\boldsymbol{\epsilon} = \mathbf{0}$, orthogonal spin correlators vanish ($\langle \sigma_i^{\gamma^+}\sigma_j^{\gamma^-}\rangle_0 = 0$) and $\langle \boldsymbol{\sigma}_i \cdot \boldsymbol{\sigma}_j \rangle_0 = \langle \sigma_i^{\gamma_b}\sigma_j^{\gamma_b}\rangle_0$, so the Hellmann–Feynman first derivatives along both $\epsilon_J$ and $\epsilon_\Gamma$ cancel identically. The residual finite-cell boundary splitting therefore vanishes cubically,

$$
\delta E_{\mathrm{site}}(\boldsymbol{\epsilon}) = c_3 \epsilon^3 + \mathcal{O}(\epsilon^5),
$$

providing a sensitive numerical check on the code's extended exchange tensor assembly—halving $\epsilon$ reduces $|\delta E_{\mathrm{site}}|$ by a factor of $8$ in `klein_duality_splitting.dat`.

## High-field polarized asymptotics—and why finite-field phases are not exact {#polarized}

Now restore isotropic ferromagnetic Kitaev coupling $K < 0$ and apply a strong Zeeman field $\mathbf{h} = h\,\hat{\mathbf{n}}$ along $\hat{\mathbf{n}} = \frac{1}{\sqrt{3}}(1, 1, 1)$. In the fully polarized classical product state $|\Uparrow\rangle^{\otimes N}$ with $\langle \boldsymbol{\sigma}_i \rangle = \hat{\mathbf{n}}$, each bond contributes $K n_\gamma^2 = K/3$. Across the three bonds per two-site unit cell, $E_{\mathrm{exchange}}/\text{cell} = K(n_x^2 + n_y^2 + n_z^2) = K$ (independent of field direction for isotropic $K$), giving the classical product-state energy per site

$$
E_{\mathrm{site}}^{\mathrm{cl}}(h) = -h + \frac{K}{2} = -h - \frac{|K|}{2}.
$$

It is tempting to call the high-field polarized phase "exact." **That statement is false at every finite magnetic field.** Because the bond-dependent Kitaev interactions $\sigma_i^\gamma \sigma_j^\gamma$ do not commute with the Zeeman operator $\hat{\mathbf{n}}\cdot(\boldsymbol{\sigma}_i + \boldsymbol{\sigma}_j)$, the fully polarized state $|\Uparrow\rangle^{\otimes N}$ is never an eigenstate of $H$ for $0 < h < \infty$.

Second-order perturbation theory in $K/h$ makes the discrepancy explicit. Writing $|\pm\rangle$ for the local eigenstates of $\hat{\mathbf{n}}\cdot\boldsymbol{\sigma}$ with eigenvalues $\pm 1$, single-spin-flip processes cancel identically around each site along $[111]$ by $C_3$ symmetry:

$$
\sum_{\gamma=x,y,z} \langle +|\sigma^\gamma|+\rangle \langle -|\sigma^\gamma|+\rangle
= \frac{1}{\sqrt{3}} \langle -|(\sigma^x + \sigma^y + \sigma^z)|+\rangle
= \langle -|\hat{\mathbf{n}}\cdot\boldsymbol{\sigma}|+\rangle = 0.
$$

Two-spin-flip processes on each bond, however, survive with squared matrix element $|\langle --|\sigma_i^\gamma \sigma_j^\gamma|++\rangle|^2 = (1 - n_\gamma^2)^2 = \frac{4}{9}$ and intermediate excitation energy $\Delta E = 4h$. Multiplying $-\frac{K^2 (4/9)}{4h} = -\frac{K^2}{9h}$ by the $\frac{3}{2}$ bonds per site gives the exact asymptotic large-$h$ expansion of the interacting spin ground-state energy per site:

$$
E_{\mathrm{site}}^{\mathrm{exact}}(h)
= -h - \frac{|K|}{2} - \frac{K^2}{6h}
+ \mathcal{O}\!\left(\frac{|K|^3}{h^2}\right).
$$

Even for a field aligned along a single crystal axis such as $[001]$, where $|\uparrow\uparrow\cdots\rangle$ is an eigenstate of the $z$-bonds, the $x$- and $y$-bonds still generate pair spin flips at every finite field.

What happens inside Gaussian Majorana mean-field theory in the same regime? Setting all inter-site bond covariances to zero ($U_b \equiv \mathbf{0}$, so $W_p = 0$) annihilates all hopping blocks $A_b = 0$ in $H_{\mathrm{MF}}$ and decouples the lattice into independent sites polarized along $\hat{\mathbf{n}}$ with $\|\langle\boldsymbol{\sigma}_s\rangle\|_2 = 1$. This site-factorized product state is an exact self-consistent fixed point of the mean-field map $\Phi$ with energy

$$
E_{\mathrm{site}}^{\mathrm{MF,pol}}(h) = -h - \frac{|K|}{2}
$$

identically—capturing the leading classical asymptotics $E_{\mathrm{site}}/h \to -1$ (`test_tst_asy_01_high_field_classical_energy`), while **missing** the $-\frac{K^2}{6h}$ quantum zero-point fluctuations because all inter-site Fock contractions vanish on that branch. Moreover, in the two-site mean-field equations this site-factorized fixed point remains a local variational minimum all the way down to $h = 0$ (where it sits at $E_{\mathrm{site}} = -|K|/2$, strictly above the zero-field spin-liquid energy $-\frac{3}{2}|K|\bar U \approx -0.7873|K|$), generating a broad artificial hysteresis loop rather than a physical low-field phase.

High-field polarization is therefore an essential **asymptotic** sanity check on Zeeman signs, magnetization saturation, and energy normalization—not an exact solution of the finite-field honeycomb model.

<details class="kmf-claim-ledger">
<summary>Claims, status, and independent verification</summary>
<table>
<thead><tr><th scope="col">Statement</th><th scope="col">Status</th><th scope="col">Independent check</th></tr></thead>
<tbody>
<tr><td>1D zigzag limit ($K_z=0, \mathbf{h}=\mathbf{0}$): $U_x^{00}=U_y^{00}=-2/\pi$, $E_{\mathrm{site}}=-2|K|/\pi$</td><td>Exact in both spin model and Gaussian MF</td><td>Closed-form 1D integral and exact diagonalization of 1D Kitaev chains; tested on $48\times 48$ mesh in <code>test_solvable_limits.py</code>.</td></tr>
<tr><td>Isolated dimer limit ($K_x=K_y=0, \mathbf{h}=\mathbf{0}$): flat bands $[0,0,|K_z|/2,|K_z|/2]$, $U_z^{00}=-1$, $E_{\mathrm{site}}=-|K_z|/2$</td><td>Exact in both spin model and Gaussian MF</td><td>Two-site Ising dimer spectrum (gap $2|K_z| = 4\mathcal{E}$); tested to machine precision in <code>test_solvable_limits.py</code>.</td></tr>
<tr><td>Four-sublattice Klein duality at $\mathbf{h}=\mathbf{0}$ and $\mathcal{O}(\epsilon^3)$ 4-site rectangular boundary splitting</td><td>Exact infinite-volume unitary equivalence; $\mathcal{O}(\epsilon^3)$ finite-cell theorem</td><td>Kimchi &amp; Vishwanath (2014); odd-parity + Hellmann–Feynman proof in <code>ch_m1_4_5_invariants_dualities.tex</code>; tested in <code>test_dualities_and_asymptotics.py</code>.</td></tr>
<tr><td>High-field $[111]$ polarized branch: $E_{\mathrm{site}}^{\mathrm{exact}} = -h - |K|/2 - K^2/(6h) + \cdots$ vs. $E_{\mathrm{site}}^{\mathrm{MF,pol}} = -h - |K|/2$</td><td>Asymptotic reference only (finite-field phase not exact)</td><td>Second-order $K/h$ perturbation theory checked against $2\times 2$ honeycomb exact diagonalization; mean-field saturation checked at $h=50$ in <code>test_solvable_limits.py</code>.</td></tr>
</tbody>
</table>
</details>

**Sources and references:** Kitaev (2006), *Ann. Phys.* **321**, 2–111 ([arXiv:cond-mat/0506438](https://arxiv.org/abs/cond-mat/0506438)) · Kimchi and Vishwanath (2014), *Phys. Rev. B* **89**, 014414 ([arXiv:1302.2639](https://arxiv.org/abs/1302.2639)) · Freitas, Bauer, Egger, and Pereira (2024), *npj Quantum Materials* **9**, 33 ([arXiv:2311.15750](https://arxiv.org/abs/2311.15750)) · [kitaev-mf Ch. M1.4.5 source](https://github.com/lufreitas0000/kitaev-mf/blob/main/doc/labbook/chapters/ch_m1_4_5_invariants_dualities.tex) · [solvable-limit unit tests](https://github.com/lufreitas0000/kitaev-mf/blob/main/test/unit/test_solvable_limits.py) · [duality integration tests](https://github.com/lufreitas0000/kitaev-mf/blob/main/test/integration/test_dualities_and_asymptotics.py).
