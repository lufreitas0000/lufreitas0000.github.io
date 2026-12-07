---
id: "qsl-sc-seminar-07-spin32-qsl-sc-bulk-phase-diagram"
title: "Quadrupolar Spin-3/2 QSL--SC Bilayers: Integrable Sectors and Bulk Phase Diagrams"
subtitle: "From six-Majorana Clifford integrability and zero-magnetization odd-frequency pairing to Schrieffer-Wolff competition and continuum-SC baselines"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 127
visible: false
kind: "note"
domain: "qsl"
evidence_status: "verified-note"
prerequisites: "Spin-orbit quartet operators, Kitaev bond variables, and Schrieffer-Wolff perturbation theory."
conventions: "Natural units $\hbar = k_B = 1$; six-Majorana $\mathrm{Cl}(6)$ representation $(\eta_j^\gamma, \theta_j^\gamma)$ with $D_j = +\mathrm{i}\eta_j^x\eta_j^y\eta_j^z\theta_j^x\theta_j^y\theta_j^z = +1$ and Balian-Werthamer $\zeta_j^{1..4}$."
tags:
  - "kitaev-model"
  - "kondo-bilayer"
  - "quadrupolar-qsl"
  - "odd-frequency-pairing"
  - "phase-diagram"
keywords:
  - "spin-3/2 quartet"
  - "octupolar Kondo coupling"
  - "isometric projection"
  - "Bogoliubov Fermi surface"
  - "Yosida suppression"
summary: "Complete translationally invariant bulk phase diagram of the integrable $j_{\mathrm{eff}}=3/2$ quadrupolar-octupolar bilayer contrasted against dispersive continuum-SC uniform instability bounds."
---
## Executive Summary & Epistemic Architecture

Why does the $j_{\mathrm{eff}} = 3/2$ quadrupolar-octupolar bilayer of de Farias, de Carvalho, Miranda, and Pereira (PRB 102, 075110, 2020) play such a sharp diagnostic role alongside dipolar spin-$1/2$ Kitaev-superconductor bilayers? Unlike dipolar spin-$1/2$ Kondo coupling, which mixes bond fluxes and forces uncontrolled Hubbard-Stratonovich decoupling, the spin-$3/2$ octupolar Kondo channel $T_j^{xyz}$ commutes identically with every spin-liquid $\mathbb{Z}_2$ bond operator $\hat{u}_{\langle jl\rangle_\gamma}$ and locks single-site $\mathbb{Z}_2$ Kondo variables $\hat{v}_j = \pm 1$ at infinitesimal coupling ($J_c = 0^+$), breaking time-reversal symmetry ($\mathcal{T}$) spontaneously while keeping every local magnetic dipole identically zero ($\langle \mathbf{J}_j \rangle = \langle \Psi_j^\dagger \boldsymbol{\sigma} \Psi_j \rangle \equiv \mathbf{0}$).

At the same time, exact non-LLM re-derivation and unprojected many-body diagonalization up to $2^{20} = 1{,}048{,}576$ dimensions show that the translationally invariant bulk phase diagram is far richer than a simple binary split between uniform chiral ($\mathrm{F}$) and staggered Bogoliubov Fermi surface ($\mathrm{AF}$) Kondo states:

1. **Exact Isometric Projection & Bipartite Selection Rule (`[PROVED]`, `[EXACT ORACLE]`):** Fixing both $\{\hat{u}\}$ and $\{\hat{v}_j\}$ turns the Gutzwiller projector $\mathcal{P} = \prod_j (1 + D_j)/2$ into an exact scaled isometry $Q_{u,v}\mathcal{P}Q_{u,v} = 2^{-2N}Q_{u,v}$ (zero Bogoliubov-de Gennes eigenstates annihilated, versus $50\%$ annihilation at $J_K = 0$), while an exact bipartite coupling symmetry forces the on-site composite order parameter of de Farias Eq. (38) to vanish identically and shifts composite vestigial order onto inter-sublattice bonds.
2. **Exact 210-Point and 72-Point Bulk Topological Surveys (`[EXACT ORACLE]`):** Across $210$ exact fixed-sector points, all $168$ points with $\kappa > 0$ carry quantized Chern number $C = +1$ (in the adopted orientation), while the $42$ points at $\kappa = 0$ host gapless Dirac nodes; across $72$ projected electronic-perturbation points, all $36$ uniform $\mathrm{F}$ points are gapped ($|C| = 1$) whereas all $36$ staggered $\mathrm{AF}$ points inflate Bogoliubov Fermi surface (BFS) pockets.
3. **Exact Local $\mathrm{SU}(2)$ Factorization & Hidden $\hat{\tau}^z$-FM Ising Instability (`[PROVED]`, `[EXACT ED]`, `[PERTURBATIVE O(J_K^2)]`):** At $\delta H_c = 0$, the bilayer possesses an exact local $\mathrm{SU}(2)$ Kondo pseudospin $\hat{\boldsymbol{\tau}}_j = (\hat{v}_j^{(1)}, \hat{v}_j^{(2)}, -\mathrm{i}\zeta_j^1\zeta_j^2)$ commuting with $H_0$, so flipping $\hat{v}_j$ costs strictly zero energy ($E_v \equiv 0$). Second-order degenerate Schrieffer-Wolff perturbation theory over $(\delta w, \delta w', \kappa)$ across $L = 8, 10, 14$ ($1{,}080$ trial comparisons) proves that pure next-nearest-neighbor $\delta w'$ drives the system into an unhybridized $\hat{\tau}^z$-FM Ising condensate for $\lambda < \lambda_c^{\mathrm{Ising}} \approx 1.46\,K$, requiring a finite nearest-neighbor $\delta w > \delta w_c(\lambda)(\delta w')^2$ to stabilize the $\varphi = \pi/2$ chiral $\mathrm{F}$ phase (or $\delta t$ for $\mathrm{AF}$).
4. **Continuum-SC Uniform Bulk Baseline (`[PROVED]`, `[EXACT ORACLE]`):** Replacing the fine-tuned flat-band parent superconductor by a dispersive 2D continuum superconductor coupled via localized Wannier orbitals $\mathcal{O}_j^{\mathrm{Wann}} = \psi_j^\dagger \sigma^y \psi_j$ removes the flat-band $J_c = 0^+$ artifact while preserving $[H, \hat{u}] \equiv 0$. On this common Wannier operator, Rayleigh-Ritz enforces $J_c^{\mathrm{SDW,Wann}} \le J_c^{\mathrm{loc,Wann}}$ unconditionally below Fock Kondo and spontaneous odd-frequency spin-triplet pairing, while smooth $\mathbf{G} = 0$ continuum density exhibits exact Yosida suppression of $\mathbf{q} = 0$ ferromagnetism unless Rashba spin-orbit coupling ($\alpha_R \neq 0$) or Wannier umklapp ($\mathbf{G} \neq 0$) intervenes.

Throughout this document, every claim carries an explicit epistemic tag:

- `[PROVED]`: exact analytical theorem or algebraic identity proved without uncontrolled approximations.
- `[EXACT ORACLE]`: verified to machine or specified quadrature precision against non-LLM symbolic (`SymPy`), Clifford matrix, Bloch, Woodbury $T$-matrix, or Pfaffian oracles.
- `[EXACT ED]`: exact many-body diagonalization on finite Hilbert spaces (up to $2^{20}$-dimensional Fock space).
- `[PERTURBATIVE O(J_K^2)]` / `[PERTURBATIVE O(\delta H_c^2)]`: controlled weak-coupling or degenerate Schrieffer-Wolff expansion verified against exact oracles.
- `[LITERATURE]`: result established in published external work (notably de Farias et al., PRB 102, 075110, 2020) and cross-referenced rather than independently re-run when outside current simulation scope.
- `[OPEN / CONJECTURE]`: unresolved question or queued work beyond currently certified datasets.

*Internal Taxonomy Note:* Following our federation conventions, `Class I` (dipolar spin-$1/2$ Kitaev-SC bilayer, dynamic $\hat{u}$ fluxes and mean-field decoupling), `Class II` / `Class II-B` (integrable $j_{\mathrm{eff}} = 3/2$ octupolar-quadrupolar bilayer of de Farias et al., static $\hat{u}$ and conserved $\hat{v}_j$), and `Class II-A` (static-$\hat{u}$ models with quartic Kondo coupling and finite $J_c > 0$, including Yao-Lee/CPT models and our Hybrid Continuum-SC + Discrete-QSL architecture) are **internal project taxonomy labels** rather than external literature standard terminology.

---

## 1. Six-Majorana $\mathrm{Cl}(6)$ Basis, Multipole Audit, and Canonical Mapping

### 1.1 $\Gamma_8$ Quartet Factorization and $\mathrm{Cl}(6)$ Representation (`[LITERATURE]`, `[PROVED]`)

On each honeycomb site $j$ of the spin-liquid sheet (primitive Bravais vectors $\mathbf{n}_{1,2} = \frac{\sqrt{3}}{2}(\pm 1, \sqrt{3})a_{\mathrm{QSL}}$ and nearest-neighbor bond length $d_{\mathrm{NN}} = a_{\mathrm{QSL}}/\sqrt{3}$, setting $a_{\mathrm{QSL}} = 1$ in lattice units), the four-dimensional $j_{\mathrm{eff}} = 3/2$ ($\Gamma_8$) multiplet $\{|m_J\rangle : m_J = \pm 3/2, \pm 1/2\}$ factorizes into commuting pseudospin $\mathbf{s}_j$ (Kramers-odd) and pseudo-orbital $\boldsymbol{\tau}_j$ (non-Kramers) spin-$1/2$ operators (`conventions-v1.0`, Eq. (1) of de Farias et al. 2020):
$$
\left|\frac{3}{2}\right\rangle = |{-+}\rangle, \qquad
\left|\frac{1}{2}\right\rangle = -|{+-}\rangle, \qquad
\left|-\frac{1}{2}\right\rangle = |{--}\rangle, \qquad
\left|-\frac{3}{2}\right\rangle = -|{++}\rangle,
$$
with antiunitary Kramers time reversal $\mathcal{T} = -2\mathrm{i} s^y \mathcal{K}$ acting as $\mathcal{T}\mathbf{s}_j\mathcal{T}^{-1} = -\mathbf{s}_j$ and $\mathcal{T}(\tau_j^x, \tau_j^y, \tau_j^z)\mathcal{T}^{-1} = (+\tau_j^x, -\tau_j^y, +\tau_j^z)$.

To fractionalize the $15$ $\mathrm{SU}(4)$ generators on site $j$, one introduces six real Majorana operators generating the local Clifford algebra $\mathrm{Cl}(6)$: three bond-flux Majoranas $(\eta_j^x, \eta_j^y, \eta_j^z)$ and three matter/flavor Majoranas $(\theta_j^x, \theta_j^y, \theta_j^z)$, obeying $\{\eta_j^\alpha, \eta_l^\beta\} = \{\theta_j^\alpha, \theta_l^\beta\} = 2\delta_{jl}\delta^{\alpha\beta}$ and $\{\eta_j^\alpha, \theta_l^\beta\} = 0$. They represent $\mathbf{s}_j$ and $\boldsymbol{\tau}_j$ via
$$
s_j^\gamma = -\frac{\mathrm{i}}{4}\epsilon^{\alpha\beta\gamma}\eta_j^\alpha\eta_j^\beta, \qquad
\tau_j^\gamma = -\frac{\mathrm{i}}{4}\epsilon^{\alpha\beta\gamma}\theta_j^\alpha\theta_j^\beta, \qquad
D_j \equiv +\mathrm{i}\,\eta_j^x\eta_j^y\eta_j^z\theta_j^x\theta_j^y\theta_j^z = +1,
$$
where the physical Hilbert space is selected by the gauge projector $\mathcal{P} = \prod_j (1 + D_j)/2$. Note that under locked `conventions-v1.0`, $D_j$ carries the explicit $+\mathrm{i}$ sign. Evaluating all nine spin-orbital bilinears against $D_j$ establishes the exact universal physical-subspace identity (`[PROVED]`, `[EXACT ORACLE]` to $0.0$ across all $9$ pairs):
$$
-4 s_j^\alpha \tau_j^\beta = +\mathrm{i}\,D_j\,\eta_j^\alpha \theta_j^\beta \qquad \forall\, \alpha, \beta \in \{x, y, z\}.
$$

A SymPy and 8D Clifford audit of all $15$ dipole, quadrupole, and octupole operators in Table 1 of de Farias et al. (2020) certifies (`[EXACT ORACLE]`):

- **Exact $J^\alpha \leftrightarrow (\mathbf{s},\boldsymbol{\tau})$ equivalence ($15/15$):** Every multipole matches its $4\times 4$ spin-$3/2$ polynomial to identically zero residual with the exact $\mathcal{T}$ eigenvalue.
- **All $6$ Hamiltonian operators match Table 1 verbatim ($< 10^{-15}$):** The five quadrupoles $O_j^{3z^2-r^2} = 2\tau_j^z = -\mathrm{i}\theta_j^x\theta_j^y$, $O_j^{x^2-y^2} = 2\tau_j^x = -\mathrm{i}\theta_j^y\theta_j^z$, $O_j^{\alpha\beta} = -4 s_j^\gamma \tau_j^y = +\mathrm{i} D_j \eta_j^\gamma \theta_j^y$ (for $(\alpha,\beta,\gamma)$ cyclic in $(x,y,z)$), and the $\Gamma_2$ octupole $T_j^{xyz} = \frac{2}{3\sqrt{3}}\overline{J^x J^y J^z} = 2\tau_j^y = -\mathrm{i}\theta_j^z\theta_j^x$ are 100% exact on $D_j = +1$.
- **Minor non-Hamiltonian errata documented:** The remaining $9$ non-Hamiltonian rows ($J^\gamma$ dipoles and $\Gamma_4/\Gamma_5$ octupoles) carry published sign/prefactor misprints relative to $-4 s_j^\alpha \tau_j^\beta = +\mathrm{i} D_j \eta_j^\alpha \theta_j^\beta$ (for example, $J^\gamma = \frac{\mathrm{i}}{2}\epsilon^{\alpha\beta\gamma}\eta^\alpha\eta^\beta + \mathrm{i}\eta^\gamma(\mathbf{u}^\gamma\cdot\boldsymbol{\theta})$ rather than $-2\mathrm{i}$), and the four Fock states of Appendix A Eq. (52) span the exact $D_j = +1$ subspace in the $\mathrm{i}\eta^\alpha\theta^\alpha$ eigenbasis up to a $2\times 2$ block rotation diagonalizing $J^z$. None of these $9$ operators enters $H_s$, $H_c$, or $H_K$.

### 1.2 Conduction-Electron Majoranas, Canonical $(\tilde{\zeta}_j, \chi_j^0)$ Mapping, and Conserved $\hat{v}_j$ (`[PROVED]`)

In the top superconducting layer, the four-component Balian-Werthamer Nambu spinor $\Psi_j = (\psi_{j\uparrow}, \psi_{j\downarrow}, -\psi_{j\downarrow}^\dagger, \psi_{j\uparrow}^\dagger)^T$ maps by an exact unitary bijection (zero Hilbert-space enlargement) onto four real Majorana operators $\{\zeta_j^\mu, \zeta_l^\nu\} = 2\delta_{jl}\delta^{\mu\nu}$:
$$
\zeta_j^1 = \psi_{j\uparrow} + \psi_{j\uparrow}^\dagger, \quad
\zeta_j^2 = \psi_{j\downarrow} + \psi_{j\downarrow}^\dagger, \quad
\zeta_j^3 = -\mathrm{i}(\psi_{j\uparrow} - \psi_{j\uparrow}^\dagger), \quad
\zeta_j^4 = -\mathrm{i}(\psi_{j\downarrow} - \psi_{j\downarrow}^\dagger).
$$
Under Kramers time reversal $\mathcal{T}\Psi_j\mathcal{T}^{-1} = -\mathrm{i}\sigma^y\Psi_j$, these transform as $\mathcal{T}(\zeta_j^1, \zeta_j^2, \zeta_j^3, \zeta_j^4)\mathcal{T}^{-1} = (\zeta_j^2, -\zeta_j^1, \zeta_j^4, -\zeta_j^3)$.

The integrable bilayer Hamiltonian $H_0 = H_s + H_c + H_K$ (`conventions-v1.0`, Eqs. (8), (22), (26)) reads:
$$
H_s = \mathrm{i}\sum_{\gamma=x,y,z}\sum_{\langle jl\rangle_\gamma} K_\gamma \hat{u}_{\langle jl\rangle_\gamma}\theta_j^y\theta_l^y + \mathrm{i}\lambda\sum_j \theta_j^x\theta_j^y, \qquad \hat{u}_{\langle jl\rangle_\gamma} \equiv -\mathrm{i}\eta_j^\gamma\eta_l^\gamma = -\hat{u}_{\langle lj\rangle_\gamma},
$$
$$
H_c = \mathrm{i}\sum_{\langle jl\rangle}\left[t_{jl}(\zeta_j^3\zeta_l^4 + \zeta_j^4\zeta_l^3) + w_{jl}(\zeta_j^3\zeta_l^3 - \zeta_j^4\zeta_l^4)\right] + \mathrm{i}\sum_{\langle\langle jl\rangle\rangle} t'_{jl}(\zeta_j^3\zeta_l^4 + \zeta_j^4\zeta_l^3),
$$
$$
H_K = \frac{J_K}{2}\sum_j \Psi_j^\dagger(\sigma^y - \rho^y)\Psi_j\, T_j^{xyz} = J_K \sum_j \zeta_j^1 \zeta_j^2 \theta_j^x \theta_j^z.
$$
Here $H_c$ gaps the high-energy Majorana doublet $(\zeta_j^3, \zeta_j^4)$ at scale $|t'| \gg K, \lambda, J_K$ while leaving the low-energy doublet $(\zeta_j^1, \zeta_j^2)$ completely flat at zero energy. Notice how the $\mathrm{Cl}(6)$ and low-energy Majorana bases map onto one another:

1. **Full vs. Low-Energy On-Site Basis:** On each site $j$, the spin liquid contributes six Majoranas $(\eta_j^x, \eta_j^y, \eta_j^z, \theta_j^x, \theta_j^y, \theta_j^z)$ generating $\mathrm{Cl}(6)$, and the superconductor contributes four Majoranas $(\zeta_j^1, \zeta_j^2, \zeta_j^3, \zeta_j^4)$ ($10$ Majoranas total, or $2^{5N}$ states on $N$ two-site unit cells). Once the static gauge links $\hat{u}_{\langle jl\rangle_\gamma}$ are fixed and $(\zeta_j^3, \zeta_j^4)$ are gapped out at large $|t'|$, the active low-energy degrees of freedom per site are $(\zeta_j^1, \zeta_j^2, \theta_j^x, \theta_j^y, \theta_j^z)$.
2. **Exact $\mathrm{SO}(2)$ Kondo Angle & Canonical $(\tilde{\zeta}_j, \chi_j^0)$ Mapping:** Introduce an arbitrary site-dependent angle $\varphi_j \in [0, 2\pi)$ rotating $(\zeta_j^1, \zeta_j^2)$ into the **bound Kondo Majorana** $\tilde{\zeta}_j(\varphi_j)$ and the orthogonal **itinerant electronic Majorana** $\chi_j^0(\varphi_j)$:
   $$
   \tilde{\zeta}_j(\varphi_j) \equiv \cos\varphi_j\,\zeta_j^1 + \sin\varphi_j\,\zeta_j^2, \qquad
   \chi_j^0(\varphi_j) \equiv -\sin\varphi_j\,\zeta_j^1 + \cos\varphi_j\,\zeta_j^2.
   $$
   Because $\zeta_j^1\zeta_j^2 = \tilde{\zeta}_j(\varphi_j)\chi_j^0(\varphi_j)$ identically for every $\varphi_j$, the local octupolar Kondo stitch operator
   $$
   \hat{v}_j(\varphi_j) \equiv -\mathrm{i}\,\tilde{\zeta}_j(\varphi_j)\,\theta_j^z = -\mathrm{i}\bigl(\cos\varphi_j\,\zeta_j^1 + \sin\varphi_j\,\zeta_j^2\bigr)\theta_j^z = \pm 1
   $$
   commutes with the entire integrable Hamiltonian, $[H_0, \hat{v}_j(\varphi_j)] = [H_0, \hat{u}_{\langle jl\rangle_\gamma}] = [H_0, D_j] = 0$.
3. **Dictionary to Discrete $\mu_j \in \{1, 2\}$ Sectors:** In the discrete notation of de Farias et al. (2020), $\hat{v}_j = -\mathrm{i}\zeta_j^{\mu_j}\theta_j^z$ with $\mu_j \in \{1, 2\}$ selects the two orthogonal axes:
   - $\mu_j = 1$ ($\varphi_j = 0$): $\tilde{\zeta}_j = \zeta_j^1$, $\hat{v}_j^{(1)} = -\mathrm{i}\zeta_j^1\theta_j^z = +1$, leaving $\chi_j^0 = +\zeta_j^2$ itinerant and $H_{K,j} = +\mathrm{i}J_K \zeta_j^2\theta_j^x$.
   - $\mu_j = 2$ ($\varphi_j = \pi/2$): $\tilde{\zeta}_j = \zeta_j^2$, $\hat{v}_j^{(2)} = -\mathrm{i}\zeta_j^2\theta_j^z = +1$, leaving $\chi_j^0 = -\zeta_j^1$ itinerant and $H_{K,j} = -\mathrm{i}J_K \zeta_j^1\theta_j^x$.
   - Uniform **$\mathrm{F}$** sector sets $\varphi_j$ equal on both sublattices ($\varphi_j \equiv 0$, or the $\delta w > 0$-stabilized branch $\varphi_j \equiv \pi/2$); staggered **$\mathrm{AF}$** sector sets $\varphi_{j\in A} = 0$ ($\mu_A = 1$) and $\varphi_{j\in B} = \pi/2$ ($\mu_B = 2$).
4. **Six-Majorana-Per-Cell Quadratic Block ($6N \times 6N$):** Fixing $\hat{v}_j(\varphi_j) = +1$ binds $\tilde{\zeta}_j$ and $\theta_j^z$ into a static $\mathbb{Z}_2$ dimer and reduces the low-energy sector to three Majoranas per site, $(\theta_j^x, \theta_j^y, \chi_j^0)$---i.e., six Majoranas per honeycomb unit cell $(A, B)$---yielding a strictly quadratic free-Majorana bilayer at arbitrarily weak $J_K > 0$ ($J_c = 0^+$).

---

## 2. Isometric Projection, Spontaneous TRB Without Magnetism, Vestigial Order, and Odd-Frequency Pairing

### 2.1 Exact Isometric Projection Theorem (`[PROVED]`, `[EXACT ORACLE]`)

In the bare spin-$1/2$ or $J_K = 0$ spin-$3/2$ Kitaev spin liquid on a finite torus, the global parity $\prod_{j=1}^{2N} D_j$ commutes with every bond operator $\hat{u}_{\langle jl\rangle_\gamma}$. By the Pedrocchi-Chesi-Loss decomposition $\mathcal{P} = \mathcal{S}\cdot\mathcal{P}_0$, fixing $\{\hat{u}\}$ alone leaves $\mathcal{P}_0 = \frac{1}{2}(1 + \prod_j D_j)$ diagonal in the fixed-$\{u\}$ sector $\widetilde{\mathcal{L}}_u$, annihilating **exactly $50\%$** of the states (`64/128` surviving on a 2-site, $1024$-dimensional Clifford oracle).

At $J_K \neq 0$, the exact opposite happens (`[PROVED]`, `exact_rederivation.tex` Section 3). Because every local gauge generator $D_k$ **anticommutes** with the single-site Kondo stitch $\hat{v}_k(\varphi_k)$ ($\{D_k, \hat{v}_k(\varphi_k)\} = 0$, while $[D_j, \hat{v}_k] = 0$ for $j \neq k$), every non-empty subset product $D_S = \prod_{k\in S} D_k$ ($S \neq \emptyset$, including $S = \Lambda$) flips at least one $\hat{v}_k$ eigenvalue and maps the fixed-sector subspace $\widetilde{\mathcal{L}}_{u,v} = \mathrm{im}(Q_{u,v})$ into an orthogonal sector: $Q_{u,v} D_S Q_{u,v} = 0$ for all $S \neq \emptyset$. Expanding $\mathcal{P} = 2^{-2N}\sum_{S\subseteq\Lambda} D_S$ gives the **Exact Isometric Projection Theorem**:
$$
Q_{u,v}\,\mathcal{P}\,Q_{u,v} = 2^{-2N} Q_{u,v} \qquad (J_K \neq 0).
$$
Verified to Frobenius error $< 10^{-15}$ on the $1024\text{D}$ 2-site Clifford oracle (`rank = 32/32`, zero BdG states annihilated, including random Regime B angles $(\varphi_1, \varphi_2) = (0.37, 1.19)$ with $\max\|[H, \hat{v}_j]\| < 3\times 10^{-16}$), this guarantees that every eigenvalue of the $(u,v)$ Majorana BdG matrix corresponds to a normalized physical eigenstate $|\Psi_{\mathrm{phys}}\rangle = 2^N\mathcal{P}|\Psi\rangle_{u,v}$. Crucially, however, $[Q_{u,v}, (-1)^{N_e^{\mathrm{tot}}}] \neq 0$: the physical subspace $\mathcal{P}\widetilde{\mathcal{L}}_{u,v}$ splits evenly into $16$ even-parity and $16$ odd-parity electronic states, so exact Pfaffian parity projection remains indispensable for closed-island energetics.

### 2.2 Zero Local Magnetization and Bipartite Selection Rule on Vestigial Order (`[PROVED]`, `[EXACT ORACLE]`)

Applying antiunitary time reversal $\mathcal{T}$ to $\hat{v}_j(\varphi_j)$ gives the exact rotation law (`exact_rederivation.tex`, Appendix B):
$$
\mathcal{T}\,\hat{v}_j(\varphi_j)\,\mathcal{T}^{-1} = \hat{v}_j\left(\varphi_j - \frac{\pi}{2}\right), \qquad
\mathcal{T}^2\,\hat{v}_j(\varphi_j)\,\mathcal{T}^{-2} = -\hat{v}_j(\varphi_j) = D_j\,\hat{v}_j(\varphi_j)\,D_j.
$$
Thus condensing $\hat{v}_j(\varphi_j) = +1$ maps an orthogonal sector $\mathrm{F}_1$ ($\varphi_j = 0$) onto its $\mathcal{T}$-conjugate partner $\mathrm{F}_2 = \mathcal{T}\mathrm{F}_1$ ($\varphi_j = -\pi/2$) and spontaneously breaks $\mathcal{T}$ at $J_c = 0^+$, while $\mathcal{T}^2$ acts as the identity on all gauge-invariant bosonic observables ($D_j = +1$). Because $H_0$ contains no magnetic dipole couplings and mixes only $(\theta^x, \theta^y, \chi^0)$ with locked $\hat{v}_j$, every local magnetic dipole vanishes identically (`< 2e-16` on the $1024\text{D}$ oracle):
$$
\langle \mathbf{J}_j \rangle \equiv \mathbf{0}, \qquad \langle \Psi_j^\dagger \boldsymbol{\sigma} \Psi_j \rangle \equiv \mathbf{0}.
$$

How, then, does spontaneous $\mathcal{T}$-breaking manifest in local gauge-invariant observables? Here our exact re-derivation uncovered an **exact bipartite Majorana selection rule** (`[PROVED]`, `[EXACT ORACLE]`):

- The Majorana hopping graph of $H_s + H_K^{\mathrm{F}}$ is strictly bipartite between the two color sets $\{\theta_A^x, \theta_B^y, \zeta_B^2\}$ and $\{\theta_A^y, \theta_B^x, \zeta_A^2\}$.
- Because $\zeta_j^2$ and $\theta_j^y$ on the **same** site $j$ belong to the **same** bipartite color (graph distance $2$), $\langle \mathrm{i}\zeta_j^2\theta_j^y\rangle \equiv 0$ identically for all $N$. Consequently, the on-site composite order parameter proposed in Eq. (38) of de Farias et al. (2020), $\langle O_j^{x^2-y^2} \Psi_j^\dagger \sigma^y \Psi_j\rangle$, vanishes identically ($< 10^{-15}$ on both the $1024\text{D}$ oracle and the $L=\infty$ Bloch ground state).
- Instead, the true nonzero vestigial order parameters live on **opposite-color inter-sublattice** links: $|\langle (-4 s_0^z \tau_0^z) O_1^{xy} (\Psi_0^\dagger \sigma^y \Psi_0)\rangle| = 0.1805$ on the 2-site oracle ($\langle \mathrm{i}\zeta_A^2 \theta_B^y\rangle = 0.1313$ in the thermodynamic limit), accompanied by finite inter-sublattice electronic bond pairing $\langle \mathrm{i}\zeta_A^2 \zeta_B^2\rangle$.

### 2.3 Exact Matsubara Self-Energy and Odd-Frequency vs. Mixed Pairing (`[PROVED]`, `[EXACT ORACLE]`)

Integrating out the spin-liquid Majoranas $(\theta_A^x, \theta_B^x, \theta_A^y, \theta_B^y)$ exactly via the Schur complement yields the $8\times 8$ conduction-electron Matsubara self-energy in Balian-Werthamer space $\Psi(\mathbf{k}, \mathrm{i}\omega_n) = (\Psi_A, \Psi_B)^T$:
$$
\Sigma_{\mathrm{F}/\mathrm{AF}}(\mathbf{k}, \mathrm{i}\omega_n) = \mathcal{V}_{\mathrm{F}/\mathrm{AF}}\bigl[\mathrm{i}\omega_n \mathbb{I}_4 - \mathcal{H}_s(\mathbf{k})\bigr]^{-1} \mathcal{V}_{\mathrm{F}/\mathrm{AF}}^\dagger,
$$
where $\mathcal{H}_s(\mathbf{k})$ is the $4\times 4$ spin-liquid Bloch matrix and $g(\mathbf{k}) = K_x \mathrm{e}^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_1} + K_y \mathrm{e}^{\mathrm{i}\mathbf{k}\cdot\mathbf{n}_2} + K_z$. Extracting the anomalous block $\Delta_{bb'}^{\mathrm{SC}} = -\mathrm{i}\Sigma_{b,b'}^{21}$ reproduces Eqs. (43) and (45) of de Farias et al. (2020) to $< 10^{-14}$ (max residual $8.88\times 10^{-16}$):
$$
\Delta_{AA}^{\mathrm{SC,F}}(\mathbf{k}, \mathrm{i}\omega_n) = \Delta_{BB}^{\mathrm{SC,F}}(\mathbf{k}, \mathrm{i}\omega_n) = \frac{J_K^2}{2}\,\frac{\omega_n(\omega_n^2 + |g(\mathbf{k})|^2 + \lambda^2)}{(\omega_n^2 + \lambda^2)^2 + |g(\mathbf{k})|^2 \omega_n^2}\,\sigma^+,
$$
$$
\Delta_{AB}^{\mathrm{SC,F}}(\mathbf{k}, \mathrm{i}\omega_n) = -\frac{J_K^2}{2}\,\frac{\lambda^2 g(\mathbf{k})}{(\omega_n^2 + \lambda^2)^2 + |g(\mathbf{k})|^2 \omega_n^2}\,\sigma^+,
$$
with $\sigma^\pm = (\sigma^x \pm \mathrm{i}\sigma^y)/2$. In the uniform $\mathrm{F}$ sector, intra-sublattice pairing $\Delta_{AA}^{\mathrm{SC,F}}$ is **strictly odd in Matsubara frequency $\omega_n$** and pure equal-spin triplet ($\sigma^+$), surviving alone at the Dirac points $\pm\mathbf{K}$ where $g(\mathbf{K}) = 0$, whereas inter-sublattice pairing $\Delta_{AB}^{\mathrm{SC,F}}$ is even in $\omega_n$ and spin-triplet. In the staggered $\mathrm{AF}$ sector, $\Delta_{BB}^{\mathrm{SC,AF}} = -\Delta_{AA}^{\mathrm{SC,AF}}(\sigma^+ \to \sigma^-)$, while the inter-sublattice amplitudes mix spin-singlet ($\mathbb{I}_2$) and $S_z = 0$ spin-triplet ($\sigma^z$) components.

---

## 3. Exact $6\times 6$ Bloch Spectrum, Chern Surveys, and Bogoliubov Fermi Pockets

### 3.1 Dual-Route Chiral Gap Opening (`[PROVED]`, `[EXACT ORACLE]`)

In the low-energy spinor bases $\Upsilon_{\mathrm{F}}(\mathbf{k}) = (\theta_A^x, \theta_B^x, \theta_A^y, \theta_B^y, \zeta_A^2, \zeta_B^2)^T$ (written at $\varphi_j = 0$; at stabilized $\varphi_j = \pi/2$, $\zeta^2 \to -\zeta^1$) and $\Upsilon_{\mathrm{AF}}(\mathbf{k}) = (\theta_A^x, \theta_B^x, \theta_A^y, \theta_B^y, \zeta_A^2, -\zeta_B^1)^T$, the unperturbed integrable bilayer ($\delta H_c = \kappa = 0$) produces an identical $6\times 6$ Bloch matrix $\mathcal{H}(\mathbf{k})$ in both $\mathrm{F}$ and $\mathrm{AF}$ sectors, hosting massless Majorana-Dirac cones at $\mathbf{K}$ and $\mathbf{K}'$ ($g(\pm\mathbf{K}) = 0$). Two distinct chiral routes lift the Dirac nodes (`qualitative_briefing.tex` Section 2):

1. **Route 2 ($\kappa \neq 0, \delta H_c = 0$):** Turning on Kitaev's gauge-covariant three-spin term $\delta H_s(\kappa) = \mathrm{i}\kappa \sum_{\langle\langle ijk\rangle\rangle}\epsilon_{ijk}\hat{u}_{ij}\hat{u}_{jk}\theta_i^y\theta_k^y$ opens a bulk chiral gap $|C| = 1$ while keeping $[H, \hat{u}] = [H, \hat{v}_j] = 0$ strictly exact. At the Dirac point $\mathbf{K}$, the zero-energy doublet splits between QSL weight $W_{\mathrm{QSL}} = J_K^2/(\lambda^2 + J_K^2)$ and electronic weight $W_{\mathrm{el}} = \lambda^2/(\lambda^2 + J_K^2)$, giving first-order Dirac coherence length
   $$
   \xi_K^{(\mathrm{R2})} = \frac{K}{2\sqrt{3}|\kappa|}\,d_{\mathrm{NN}},
   $$
   where $W_{\mathrm{QSL}}$ cancels cleanly between Fermi velocity $v_F$ and Haldane gap $\Delta_K$.
2. **Route 1 ($\delta H_c \neq 0, \kappa = 0$):** Turning on the $\mathcal{T}$-invariant electronic next-nearest-neighbor hopping $\delta H_c^{(w')} = +\mathrm{i}\sum_{\langle\langle jl\rangle\rangle}\delta w'_{jl}(\zeta_j^1\zeta_l^1 - \zeta_j^2\zeta_l^2)$ (projected onto fixed $\hat{v}_j = +1$) generates a Haldane mass $m_w(\mathbf{k}) = 2\delta w'\sum_{\gamma=1}^3\sin(\mathbf{k}\cdot\boldsymbol{\delta}_\gamma)$ whose sublattice structure splits $\mathrm{F}$ from $\mathrm{AF}$:
   - **Uniform $\mathrm{F}$ sector:** $m_w(\mathbf{k})$ enters with **opposite signs** $(+m_w, -m_w)$ on sublattices $(A, B)$, opening a full topological gap with quantized Fukui-Hatsugai-Suzuki Chern number $C = -\operatorname{sgn}(\delta w')$ in $\mathrm{F}_1$ ($\varphi = 0$) and $C = +\operatorname{sgn}(\delta w')$ in $\mathrm{F}_2$ ($\varphi = \pi/2$ or $-\pi/2$). Including nearest-neighbor $\delta w$, the first-order Dirac coherence length follows the mixing-angle law $\xi_K^{(\mathrm{R1})} = \frac{K W_{\mathrm{QSL}} + |\delta w| W_{\mathrm{el}}}{2\sqrt{3}|\delta w'| W_{\mathrm{el}}}\,d_{\mathrm{NN}}$, until above $\lambda_c \approx 0.98\,K$ (at strong $\delta w'$) the non-chiral $M$-point band edge dips below the $K$-point Dirac gap ($K \to M$ indirect-gap crossover).
   - **Staggered $\mathrm{AF}$ sector:** Because $\varphi_A = 0$ and $\varphi_B = \pi/2$ select opposite signs on $(\zeta_A^2, -\zeta_B^1)$, $m_w(\mathbf{k})$ enters with the **same sign** $(+m_w, +m_w)$ on sublattices $(A, B)$, shifting the $\mathbf{K}$ and $\mathbf{K}'$ Dirac cones oppositely in energy and inflating closed **Bogoliubov Fermi surface (BFS)** pockets where the occupied negative-band count departs from $3$.

### 3.2 Exact 210-Point and Projected 72-Point Chern Surveys (`[EXACT ORACLE]`)

The seminar numerical dataset (`05-run-results.md` Panel B, the benchmark dataset, the benchmark dataset, the benchmark dataset) exhaustively maps these fixed-sector Bloch phases:

| Survey Dataset | Parameter Points | Topological / Spectral Breakdown | Minimum-Gap Momentum Locations ($96\times 96$ mesh) |
| :--- | :---: | :--- | :--- |
| Exact fixed-sector (`quartet-bulk-exact.tsv`) | `210` | `168` gapped points ($\kappa > 0$) with $C = +1$ (adopted orientation); `42` gapless $\kappa = 0$ Dirac controls (no $C$ assigned) | `126` minima at $\mathbf{K} + \mathbf{K}'$; `42` minima at zone-edge $M_1+M_2+M_3$ |
| Projected $\delta H_c$ (`quartet-bulk-projected.tsv`, $\varphi=0, \delta w=0$) | `72` | `36` uniform $\mathrm{F}$ points fully gapped ($|C| = 1$, $C=-1$ for $\delta w'>0$ at $\varphi=0$, `pocket_fraction = 0`); `36` staggered $\mathrm{AF}$ points with finite BFS pockets | `34` gapped $\mathrm{F}$ minima at high-symmetry $\mathbf{K}$/$M$; `2` refined minima away from high-symmetry momenta |

*(Unit convention note: Bloch band gaps in Panel B and Fig. 7 of de Farias et al. use single-particle units equal to half the Eq. (34) Bloch matrix eigenvalue, whereas total defect and stability energies below use canonical operator Eq. (8) units.)*

---

## 4. Exact Local $\mathrm{SU}(2)$ Factorization and Degenerate Schrieffer-Wolff Phase Diagram

### 4.1 Local $\mathrm{SU}(2)$ Pseudospin Degeneracy (`[PROVED]`, `[EXACT ED]`)

In Section V of de Farias et al. (2020), $\hat{v}_j$ was treated as a gapped $\mathbb{Z}_2$ variable when projecting $\delta H_c$ onto $\mathrm{F}$ or $\mathrm{AF}$. Exact unprojected $1024\text{D}$ ($2\times 1$) and $32{,}768\text{D}$ ($3\times 1$) many-body diagonalization (`m1_2c_faf_sw_stability_and_app_b_degeneracy.md`) proved instead that at $\delta H_c = 0$ and fixed static fluxes $\hat{u}_{\langle jl\rangle_\gamma} = +1$, $H_0 = H_s + H_c + H_K$ commutes identically with a **full continuous local $\mathrm{SU}(2)$ Pauli algebra** at every site $j$:
$$
\hat{\tau}_j^x = \hat{v}_j^{(1)} = -\mathrm{i}\zeta_j^1\theta_j^z, \qquad
\hat{\tau}_j^y = \hat{v}_j^{(2)} = -\mathrm{i}\zeta_j^2\theta_j^z, \qquad
\hat{\tau}_j^z = -\mathrm{i}\zeta_j^1\zeta_j^2.
$$
Crucially, $\hat{\tau}_j^z = -\mathrm{i}\zeta_j^1\zeta_j^2$ is $100\%$ gauge-invariant ($[\hat{\tau}_j^z, D_l] = 0$) and generates the unitary flip $\hat{v}_j^{(1)} \mapsto -\hat{v}_j^{(1)}$ at **strictly zero energy cost** ($E_v \equiv 0$). Consequently, the ground-state manifold $\mathcal{M}_0$ of $H_0$ is macroscopically $2^{2N}$-fold degenerate (protected by a finite spin-fermion gap $\Delta_{\mathrm{exc}} > 0$). Defining $\tilde{\theta}_j^z = \hat{\tau}_j^z\theta_j^z$ decouples $(\theta^x, \theta^y, \tilde{\theta}^z)$ identically from $\{\hat{\boldsymbol{\tau}}_j\}$, giving $\zeta_j^1 = +\hat{\tau}_j^y\tilde{\theta}_j^z$, $\zeta_j^2 = -\hat{\tau}_j^x\tilde{\theta}_j^z$, and an exact tensor-product factorization:
$$
\mathcal{H}_{2^{5N}} = \mathcal{H}_{6N}(\theta^x, \theta^y, \tilde{\theta}^z) \otimes \mathcal{H}_{2^{2N}}(\hat{\boldsymbol{\tau}}), \qquad
H_0 = H_{6N}^{(0)}(\theta^x, \theta^y, \tilde{\theta}^z) \otimes \mathbb{I}_\tau.
$$
On the Bloch sphere of $\hat{\boldsymbol{\tau}}_j$, the equator $(\tau^x, \tau^y)$ represents coherent Kondo hybridization ($\mathrm{F}$ and $\mathrm{AF}$ states), whereas the poles ($\tau^z = \pm 1$) represent an unhybridized local electron-pairing condensate ($\langle\hat{v}_j\rangle = 0$).

### 4.2 Second-Order Degenerate Schrieffer-Wolff Theory & 1,080-Comparison Phase Diagram (`[PERTURBATIVE O(\delta H_c^2)]`, `[EXACT ED]`)

In this exact spin-fermion basis, any $\mathcal{T}$-invariant low-energy electronic perturbation reads $\delta H_c = \sum_{b\in \mathrm{NN},\mathrm{NNN}} \hat{T}_b(\hat{\boldsymbol{\tau}})\otimes(\mathrm{i}\tilde{\theta}_{j_b}^z\tilde{\theta}_{l_b}^z)$, where $\hat{T}_b^{\mathrm{NN}} = \delta w_{jl}(\hat{\tau}_j^y\hat{\tau}_l^y - \hat{\tau}_j^x\hat{\tau}_l^x) + \delta t_{jl}(\hat{\tau}_j^x\hat{\tau}_l^y + \hat{\tau}_j^y\hat{\tau}_l^x)$ and $\hat{T}_b^{\mathrm{NNN}} = \pm[\delta w'_{jl}(\hat{\tau}_j^y\hat{\tau}_l^y - \hat{\tau}_j^x\hat{\tau}_l^x) - \delta t'_{jl}(\hat{\tau}_j^x\hat{\tau}_l^y + \hat{\tau}_j^y\hat{\tau}_l^x)]$. Degenerate 1st+2nd-order Schrieffer-Wolff perturbation theory reduces without approximation to:
$$
H_{\mathrm{eff}}^{(1)+(2)}(\hat{\boldsymbol{\tau}}) = \sum_b C_b^{zz}\,\hat{T}_b(\hat{\boldsymbol{\tau}}) - \sum_{b, b'} \chi_{b, b'}^{zz}\,\hat{T}_b(\hat{\boldsymbol{\tau}})\hat{T}_{b'}(\hat{\boldsymbol{\tau}}),
$$
where $C_b^{zz} = \langle\Omega_{6N}|\mathrm{i}\tilde{\theta}_{j_b}^z\tilde{\theta}_{l_b}^z|\Omega_{6N}\rangle$ and $\chi_{b,b'}^{zz}$ is the static 2-quasiparticle susceptibility of $H_{6N}^{(0)}$. This analytical formula reproduces all $16$ eigenvalues of the $1024\text{D}$ ($2\times 1$) Rayleigh-Schrodinger Hamiltonian to $\le 6.55\times 10^{-17}$, matches $32{,}768\text{D}$ ($3\times 1$) Lanczos ED to $5.9\times 10^{-5}\,K/\text{cell}$, and matches all $10$ full $1{,}048{,}576\text{D}$ ($2\times 2$) unprojected ED anchors (`B3` in `m1_2d`) to $6.2\times 10^{-5}\text{--}5.4\times 10^{-4}\,K/\text{cell}$.

Evaluating $H_{\mathrm{eff}}^{(1)+(2)}$ in the $(\delta w, \delta w', \delta t, \kappa)$ parameter space establishes four decisive bulk phase-diagram facts:

1. **Hidden Easy-Axis $\hat{\tau}^z$-FM Trap for Pure $\delta w'$:** By time-reversal invariance, $C_{\mathrm{NNN}}^{zz} \equiv 0$. Because $(\hat{T}_b^{\mathrm{NNN}})^2 = 2(\delta w'_b)^2(\mathbb{I} + \hat{\tau}_{j_b}^z\hat{\tau}_{l_b}^z)$ identically, pure $\delta w'$ generates a second-order ferromagnetic Ising coupling $-2\chi_{\mathrm{NNN}}^{zz}(\delta w')^2\hat{\tau}_i^z\hat{\tau}_j^z$. Across converged $L = 14\text{--}26$ bulk susceptibilities (`< 2.7e-5` drift), for all $\lambda < \lambda_c^{\mathrm{Ising}} \approx 1.46\,K$ (including de Farias Fig. 7 at $\lambda = 0.75\,K$ and $1.25\,K$), the unhybridized **$\hat{\tau}^z$-FM condensate** ($\langle\hat{\tau}_i^z\hat{\tau}_j^z\rangle_{\mathrm{NNN}} \to 0.9975$, zero chiral gap) beats both chiral $\mathrm{F}$ and $\mathrm{AF}$. Only above $\lambda_c^{\mathrm{Ising}} \approx 1.46\,K$ (`~1.60 K` on $L=10$) does second-order in-plane chiral coupling self-stabilize $\mathrm{F}$ at $\delta w = 0$.
2. **Stabilization via NN $\delta w$ (and the $\varphi = \pi/2$ Chirality Sign Lock):** Nearest-neighbor hopping enters at **first order** via $C_{\mathrm{NN}}^{zz} \neq 0$:
   $$
   H_{\mathrm{eff}}^{(1)} = -|C_{\mathrm{NN}}^{zz}|\,\delta w \sum_{\langle AB\rangle}\bigl(\hat{\tau}_A^y\hat{\tau}_B^y - \hat{\tau}_A^x\hat{\tau}_B^x\bigr) - |C_{\mathrm{NN}}^{zz}|\,\delta t \sum_{\langle AB\rangle}\bigl(\hat{\tau}_A^x\hat{\tau}_B^y + \hat{\tau}_A^y\hat{\tau}_B^x\bigr).
   $$
   For $\delta w > \delta w_c(\lambda)(\delta w')^2$, the easy-plane XY compass tips the pseudospins smoothly into the equatorial plane with zero out-of-plane canting ($\langle\tau^x\tau^z\rangle_{\mathrm{rms}} \le 1.3\times 10^{-15}$ across $348$ `2D` points). Crucially, because $\tau_A^y\tau_B^y$ and $\tau_A^x\tau_B^x$ enter with **opposite signs**, positive $\delta w > 0$ selects the **$\varphi = \pi/2$ chiral $\mathrm{F}$ vacuum** ($\langle\tau_A^y\tau_B^y\rangle > 0, \langle\tau_A^x\tau_B^x\rangle < 0$, $C = +1$ for $\delta w' > 0$), leaving $\varphi = 0$ as a metastable opposite-chirality branch (`+19.3 meV/cell` higher in `m1_2d` Slice 1). Likewise, NN $\delta t > 0$ stabilizes orthogonal-sublattice $\mathrm{AF}$ ($\varphi_A = 0, \varphi_B = \pi/2$).
3. **1,080-Comparison Survey Across $L = 8, 10, 14$ (`05-run-results.md` Panel C):** Sweeping $(\delta w, \delta w', \delta t)$ at $\kappa = \delta t' = 0$ across $L = 8, 10, 14$ ($360$ rows per size, $1{,}080$ trial comparisons total among $\mathrm{F}$, $\mathrm{AF}$, and $\hat{\tau}^z$-FM trial energies at $J_K/K = 1.0, \lambda/K = 0.75$):
   - At $\delta w'/K = 0.02$, increasing $\delta w/K$ to `0.0064` lowers the $\mathrm{F}$ trial energy below $\hat{\tau}^z$-FM across all three sizes (`L = 8, 10, 14`).
   - At $\delta w'/K = 0.08$, increasing $\delta w/K$ up to `0.1024` along the $\delta t = 0$ line leaves the $\hat{\tau}^z$-FM trial lower across $L = 8, 10, 14$! Even though the leading-order balance sits near $\delta w/K \approx 0.087$, including the second-order nearest-neighbor terms shifts the true crossover upward above `0.1024`---demonstrating quantitatively why one must verify the host phase before inserting defects.
   - *Perturbative Route 1 Ceiling & Route 2 Exactness:* Diagonal $\hat{v}$-flipping shifts cancel identically in $E_{\mathrm{F}} - E_{\mathrm{AF}}$, while perturbative control ($|E_{\mathrm{fluct}}|/\Delta E_{\mathrm{vis}} \le 15\%$) caps Route 1 at $\delta w'_{\max} \le 0.108\text{--}0.133\,K$ ($\lambda = 0.75\,K$) and $\delta w'_{\max} \le 0.066\text{--}0.099\,K$ ($\lambda = 1.25\,K$). By contrast, Route 2 ($\kappa \neq 0, \delta w' = 0$) satisfies $[\delta H_s(\kappa), \hat{\boldsymbol{\tau}}_j] \equiv 0$, so it has **zero** $\hat{\tau}^z$-Ising instability and requires only infinitesimal $\delta w$ to lock $\mathrm{F}$.

| $\lambda / K$ | $C_{\mathrm{NN}}^{zz}$ | $\chi_{\mathrm{NNN}}^{\mathrm{diag}}$ | $\delta w'_{\max}$ ($15\%$ $\Delta E_{\mathrm{vis}}^{\mathrm{F}}$) | $\delta w'_{\max}$ ($15\%$ $\Delta E_{\mathrm{vis}}^{\mathrm{AF}}$) | $|\delta w|_c / (\delta w')^2$ ($\mathrm{F}$ beats $\hat{\tau}^z$-FM, $L=10$) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0.50` | `-0.0324` | `0.2631` | `0.1427 K` | `0.1403 K` | `30.87` |
| `0.75` | `-0.0696` | `0.2825` | `0.1333 K` | `0.1076 K` | `13.52` |
| `0.98` | `-0.1120` | `0.3118` | `0.1185 K` | `0.0840 K` | `7.19` |
| `1.25` | `-0.1666` | `0.3653` | `0.0988 K` | `0.0663 K` | `3.18` |
| `1.50` | `-0.2174` | `0.4382` | `0.0812 K` | `0.0512 K` | `0.81` |
| `1.75` | `-0.2587` | `0.5313` | `0.0654 K` | `0.0431 K` | `0.00` ($\mathrm{F}$ wins at $\delta w=0$) |

*(Appendix B Bare-QSL Torus Control, `m1_2c`: Sweeping all four $(W_1, W_2) \in \{\pm 1\}^2$ zero-flux sectors verifies exact 4-fold Abelian degeneracy at $K_z = 2.6, \lambda = 0.50$ (`spread` $1.71\times 10^{-3}\,K$ at $L=6 \to 1.99\times 10^{-4}\,K$ at $L=10$), 4-fold degeneracy in chiral $\kappa = 0.15$ at even $L = 8$ (`3.66e-5 K`), and exact selection of 2 physical vs. 2 unphysical vacua at odd $L = 7$ when $\Pi_{\theta^z} = +1$ is fixed (`spread_fixed = 0.1658 K`).)*

---

## 5. Continuum-SC `M3.0` Uniform Bulk Baseline (the quadrupolar spin-$3/2$ bilayer model `6463465`)

### 5.1 From Fine-Tuned Flat-Band `Class II-B` to Dispersive `Class II-A` (`[PROVED]`)

What happens when the fine-tuned noncentrosymmetric parent superconductor of de Farias et al. (2020) is replaced by a realistic dispersive 2D continuum superconductor ($\xi(-\mathrm{i}\nabla) = -\nabla^2/(2m) - \mu$, uniform $s$-wave gap $\Delta_0$, optional Rashba spin-orbit coupling $\alpha_R$) coupled to the discrete honeycomb spin-$3/2$ QSL? In `m3_0_foundations_eft_and_symmetry_audit.md` (the quadrupolar spin-$3/2$ bilayer model `6463465`, `SHARED_INTERFACE.md`), three structural theorems govern the uniform ($n = 0$) bulk:

1. **Unconditional Static Vison Conservation vs. Finite $J_c^{\mathrm{bulk}}$:** Because neither $H_{\mathrm{SC}}^{\mathrm{cont}}$ nor the octupole $T_j^{xyz} = -\mathrm{i}\theta_j^z\theta_j^x$ touches $\eta_j^\gamma$, $[H, \hat{u}_{\langle jl\rangle_\gamma}] \equiv 0$ and $[H, D_j] \equiv 0$ stay exact. However, dispersing electrons remove the flat-band condition on $(\zeta_j^1, \zeta_j^2)$, breaking $[H, \hat{v}_j] = 0$ and shifting the model from `Class II-B` ($J_c = 0^+$) to `Class II-A` ($J_c^{\mathrm{bulk}} > 0$).
2. **Exact Even-$\mathbf{k}$ $\mathcal{T}$-Theorem (`[PROVED]`, 32D & 64D oracles):** Since $T_j^{xyz}$ is $\mathcal{T}$-odd, a $\mathrm{U}(1)$-conserving continuum coupling $\psi^\dagger[\mathbf{d}(-\mathrm{i}\nabla - e\mathbf{A})\cdot\boldsymbol{\sigma}]\psi$ preserves $\mathcal{T}$ in $H_K$ **if and only if $\mathbf{d}(-\mathbf{k}) = +\mathbf{d}(\mathbf{k})$ (even in $\mathbf{k}$)**. Linear Rashba $(\boldsymbol{\sigma}\times\mathbf{k})_z$ is $\mathcal{T}$-even and breaks $\mathcal{T}$ if coupled directly to $T_j^{xyz}$. This locks the `U(1)`-invariant local Wannier spin density $\mathcal{O}_j^{\mathrm{Wann}} = \psi_j^\dagger\sigma^y\psi_j = -\frac{\mathrm{i}}{2}(\zeta_j^1\zeta_j^2 + \zeta_j^3\zeta_j^4)$ (Candidate A, `PI_LOCKED`) built from $L^2$-normalized Gaussian Wannier orbitals $w_{r_0}(\mathbf{r}) = (2\pi r_0^2)^{-1/2} \mathrm{e}^{-r^2/(4r_0^2)}$ as primary, with Candidate B ($-\mathrm{i}\zeta_j^1\zeta_j^2$, obeying $J_c^{(A)} = 2 J_c^{(B)}$) kept as an analytical control.
3. **Commuting-Submanifold FFLO Pathology of de Farias Eq. (14) (`m2_3`, `[PROVED]`):** On the lattice side, de Farias et al.'s Eq. (14) parent Hamiltonian satisfies $[(t\sigma^x+w\sigma^z)\rho^z, (\Delta_t\sigma^z-\Delta_w\sigma^x)\rho^x] = 2\mathrm{i}(w\Delta_t - t\Delta_w)\rho^y = 0 \iff \Delta_t/t = \Delta_w/w$. This commuting submanifold produces the flat $(\zeta^1, \zeta^2)$ bands at the cost of a negative bulk superfluid stiffness ($K_{\mathrm{bulk}}^{\mathrm{iso}} < 0$, FFLO instability); detuning off that submanifold ($\Delta_w \in \{0, -w\}$ or crossing into anticommuting $s$-wave BCS) restores diamagnetism ($K_{\mathrm{bulk}}^{\mathrm{iso}} > 0$), though in a bare dispersing BCS host without repulsive protection, $H_K^{\mathrm{phys}}$ collapses above $J_c^{\mathrm{SDW}} \approx 0.6\,K$ into an unhybridized ($v_2 = 0$) staggered AF spin-octupole SDW.

### 5.2 Wannier Instability Hierarchy and Exact Yosida Suppression (`F-Exp 1a/1b`, `[PROVED]`, `[EXACT ORACLE]`)

Evaluating all bulk instabilities on the **identical Wannier operator** $\mathcal{O}_j^{\mathrm{Wann}} = \psi_j^\dagger \sigma^y \psi_j$ ($\mu = 4.0, m = 0.5, r_0 = 0.35\,a_{\mathrm{QSL}}, \lambda = 0.75\,K, T = 0.03\,K$, including reciprocal-lattice umklapp $\sum_{\mathbf{G}}$ verified against Parseval's identity to $\le 1.04\%$) establishes a clean quantitative hierarchy (`m3_0_foundations_eft_and_symmetry_audit.md` Table 4.1):

| $\Delta_0 / K$ | $\alpha_R$ | $J_c^{\mathrm{SDW,Wann}}$ | $J_c^{\mathrm{loc,Wann}}$ | $J_c^{\mathrm{Fock},(A)}$ | $J_c^{\mathrm{Fock},(B)}$ | $J_c^{\mathrm{odd\text{-}pair}}$ | $\lambda_{\mathrm{singlet}}^{\mathrm{even}}$ | $\lambda_{\mathrm{odd}}^{d_x}$ | $\lambda_{\mathrm{odd}}^{d_z}$ | $J_c^{\mathrm{FM,dens}}$ ($\mathbf{G}=0$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.00` | `0.0` | `1.0818` | `1.1773` | `1.6067` | `0.8033` | `2.6539` | `-0.7285` | `+0.1420` | `+0.1420` | `1.264` |
| `0.10` | `0.0` | `1.1085` | `1.2150` | `1.7312` | `0.8656` | `2.7276` | `-0.5616` | `+0.1344` | `+0.1344` | `3.048` |
| `0.40` | `0.0` | `1.2456` | `1.3428` | `2.1256` | `1.0628` | `3.0627` | `-0.2777` | `+0.1066` | `+0.1066` | `323.8` |
| `0.85` | `0.0` | `1.4478` | `1.5428` | `2.5627` | `1.2813` | `3.5591` | `-0.1622` | `+0.0789` | `+0.0789` | `4.88e5` |
| `0.00` | `0.4` | `1.0853` | `1.1891` | `1.6296` | `0.8148` | `3.2688` | `-0.7145` | `+0.0936` | `+0.0608` | `1.264` |
| `0.40` | `0.4` | `1.2554` | `1.3528` | `2.1522` | `1.0761` | `3.5232` | `-0.2726` | `+0.0806` | `+0.0604` | `2.172` |
| `0.85` | `0.4` | `1.4543` | `1.5504` | `2.5911` | `1.2955` | `3.8745` | `-0.1594` | `+0.0666` | `+0.0564` | `3.017` |

Four physical conclusions follow directly from this certified bulk baseline:

1. **Unconditional SDW Bound (`[PROVED]`):** Collective Wannier Hartree SDW obeys Rayleigh-Ritz $J_c^{\mathrm{SDW,Wann}} \le J_c^{\mathrm{loc,Wann}}$ on every single row (`32/32` rows), sitting systematically below Candidate A Fock Kondo (`1.082--1.448 K` vs. `1.607--2.563 K`), whereas Candidate B Fock Kondo (`0.803--1.281 K`) wins cleanly.
2. **Repulsive Even-$s$ vs. Attractive Retarded Odd-$\omega$ Triplet (`[PROVED]`, `[EXACT ORACLE]`):** Integrating out the strictly local octupole $T_j^{xyz}$ yields $S_{\mathrm{int}} = -\frac{J_K^2}{2}\sum_j \chi_{T^{xyz}}^{\mathrm{loc}} (\psi_j^\dagger\sigma^y\psi_j)^2$. By the exact 32D Hubbard identity $(\psi_j^\dagger\sigma^y\psi_j)^2 = n_{j\uparrow} + n_{j\downarrow} - 2 n_{j\uparrow} n_{j\downarrow}$, even-frequency local $s$-wave spin-singlet pairing is **strictly repulsive** ($\lambda_{\mathrm{singlet}}^{\mathrm{even}} = -0.7285$ at $T=0.03$, $-0.915$ at $T/K=0.015$). Retardation turns **local odd-frequency spin-triplet ($d_x, d_z$) pairing** strictly attractive, peaking near $T \sim \varepsilon_\Gamma / 2$ (`+0.1833` at $T/K=0.18$, $J_c^{\mathrm{odd}} = 2.336\,K$) and remaining finite as $T \to 0$ (`+0.1409`, $J_c^{\mathrm{odd}} = 2.664\,K$) because $K_{\mathrm{odd}}(\omega, \omega') \propto \omega\omega'$ cancels the BCS infrared logarithm; Rashba $\alpha_R = 0.4$ splits in-plane $d_x$ (`50%` intra + `50%` inter-helicity) from purely inter-helicity $d_z$. Weak-coupling spontaneous pairing (`2.65--3.87 K`) never wins first in the uniform bulk.
3. **Exact Yosida Suppression of Continuum $\mathbf{q} = 0$ Ferromagnetism Unless $\alpha_R \neq 0$ (`[PROVED]`, `[EXACT ORACLE]`):** On the separate smooth continuum-density control $\mathcal{O}_j^{\mathrm{dens}} = A_{\mathrm{site}}\rho_j^y$ ($\mathbf{G} = 0$), singlet BCS pairing at $\alpha_R = 0$ enforces exact Yosida suppression of uniform $\mathbf{q} = 0$ ferromagnetism: $J_c^{\mathrm{FM,dens}}$ diverges exponentially as $\Delta_0$ grows (`1.264 -> 3.048 -> 323.8 -> 4.88e5 K`), matching analytical Yosida EFT $\chi_Y(T)$ to $4.5\text{--}12$ digits and $< 10^{-13}$ at $T = 0$. Turning on Rashba SOC ($\alpha_R = 0.4$) revives spin-triplet admixture and restores a finite $\mathbf{q} = 0$ susceptibility ($\chi(0) = 0.0279$ at $\Delta_0 = 0.85\,K$, lowering $J_c^{\mathrm{FM,dens}}$ to `3.017 K`). Meanwhile, localized Wannier orbitals ($r_0 = 0.35 < a_{\mathrm{QSL}}$) bypass strict $\mathbf{G}=0$ Yosida vanishing at $\alpha_R = 0$ via $\mathbf{G} \neq 0$ reciprocal-lattice umklapp scattering (`J_c^{FM,Wann} = 2.57 K` at $\Delta_0 = 0.40\,K$).
4. **Consequence for Vortex Physics (Bridge to Document 08):** Because Wannier SDW beats Candidate A Fock Kondo everywhere in the uniform $n = 0$ bulk, any non-magnetic core-Kondo wetting phase requires subgap Caroli-de Gennes-Matricon vortex-core states to invert the hierarchy locally ($J_c^{\mathrm{Fock,core}} < J_c^{\mathrm{Hartree,core}}, J_c^{\mathrm{SDW,bulk}}$)---the central Track A discovery detailed in Document 08.

---

## Authoritative Primary Sources

- **External Literature:** C. S. de Farias, V. S. de Carvalho, E. Miranda, and R. G. Pereira, *Phys. Rev. B* **102**, 075110 (2020) [`arXiv:2003.13790`]; F. L. Pedrocchi, S. Chesi, and D. Loss, *Phys. Rev. B* **84**, 165414 (2011).
- **Internal Repository Notes & Benchmarks (`research/qsl`):**
  - the quadrupolar spin-$3/2$ bilayer model/doc/notes/exact_rederivation/exact_rederivation.tex` (`M1.1`, `the corresponding hypothesis check`, `conventions-v1.0`)
  - the quadrupolar spin-$3/2$ bilayer model/doc/rnd/lattice/m1_2c_faf_sw_stability_and_app_b_degeneracy.md` (`RND-LAT-M1.2C-01`, `1024D`/`32,768D` ED & SW)
  - the quadrupolar spin-$3/2$ bilayer model/doc/rnd/lattice/m1_2d_large_l_campaigns_physics_synthesis.md` (`RND-LAT-M1.2D-01`, `2^{20}`-D ED & $L=26$ SW)
  - the quadrupolar spin-$3/2$ bilayer model/doc/rnd/continuum_sc/m3_0_foundations_eft_and_symmetry_audit.md` (`RND-CONT-SC-M3.0-01`, `6463465`)
  - the quadrupolar spin-$3/2$ bilayer model/.worktrees/cont-sc-frontier/doc/notes/qualitative_briefing/qualitative_briefing.tex` (v2.1 synthesis)
  - `deliverables/seminar-2026-12-09/05-run-results.md` (Panels B--C, the benchmark dataset, the benchmark dataset, the benchmark dataset, `data/quartet-stability-L{8,10,14}.tsv`)

## Code and Further Reading

- Companion public course curriculum: [Kitaev QSL + Superconductor Track](../../seminars/qsl-superconductor/qsl-sc-problem-statement-and-geometries.html) and [Microscopic Derivations & Materials Track](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html).
- Related published bilayer essays: [Phenomenology, Spin-Bundle EFT, and Physical Projection](kslsc-phenomenology-eft-and-projection-foundation.html) and [Gutzwiller Projection, Jastrow Repair, and Lehmann Benchmarks](kslsc-projection-jastrow-and-wick-benchmarks.html).

