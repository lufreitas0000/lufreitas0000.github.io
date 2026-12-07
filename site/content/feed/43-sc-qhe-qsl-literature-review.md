---
id: "qsl-sc-seminar-03-sc-qhe-qsl-literature-review"
title: "Superconductors, Quantum Hall Fluids, and Kitaev Spin Liquids in Context"
subtitle: "Comparing symmetry breaking, chiral central charges, non-Abelian defects, and electrical detection across topological phases and hybrid heterostructures"
date: "2026-12-06"
revised_at: "2026-12-06"
order: 123
visible: true
kind: "note"
domain: "qsl"
evidence_status: "expository-synthesis"
prerequisites: "BCS pairing, integer and fractional quantum Hall edge states, and Kitaev honeycomb Majorana fermions."
conventions: "Natural units $\hbar = k_B = 1$; chiral central charge $c_- \in \frac{1}{2}\mathbb{Z}$ governing thermal Hall response $\kappa_{xy}/T = c_- \pi^2 k_B^2 / (3h)$."
tags:
  - "kitaev-model"
  - "superconductivity"
  - "quantum-hall"
  - "quantum-spin-liquids"
  - "literature-review"
keywords:
  - "chiral central charge"
  - "Aasen et al. 2020"
  - "non-Abelian Ising anyons"
  - "thermal Hall conductance"
  - "Kondo bilayer literature"
summary: "Structured comparison of symmetry, bulk gaps, boundary anomalies, and experimental diagnostics linking superconductors, quantum Hall phases, Kitaev spin liquids, and QSL-SC heterostructure proposals."
---
## Executive Overview and Unifying Thread

Why do three seemingly distinct two-dimensional phases---an **integer or fractional quantum Hall (IQH/FQH) fluid**, a **chiral $p + \mathrm{i}p$ superconductor (SC)**, and a **non-Abelian Kitaev quantum spin liquid (KSL)**---recur together across proposals for topological quantum matter and electrical anyon detection? Because at low energies, all three share a universal $(1+1)\mathrm{D}$ **chiral edge conformal field theory (CFT)** classified by the chiral central charge $c_- = c_R - c_L \in \frac{1}{2}\mathbb{Z}$, while differing sharply in **electric charge**, **elementary carriers**, and **emergent gauge constraints** `[LITERATURE]`.

This review builds the literature foundation for our December 9, 2026 seminar in four stages:
1. **Superconductivity** (from BCS and Bogoliubov--de Gennes core states to chiral $p+\mathrm{i}p$, odd-frequency pairing, and vortex-core Kondo competition);
2. **Quantum Hall Effects** (from Chern numbers and chiral Luttinger edges to Moore--Read Ising anyons and the chiral central charge ladder);
3. **Kitaev Quantum Spin Liquids** (from Mott superexchange and Jackeli--Khaliullin spin--orbit projection to Majorana fractionalization, finite-cluster projection, and $j_{\mathrm{eff}} = 3/2$ / Yao--Lee spin-orbital extensions);
4. **QSL--SC Heterostructures and Experimental Platforms** (organizing the 1973--2026 literature across geometries `G1--G4`, Aasen *et al.* 2020 electrical interferometry, Freitas & Pereira 2022 line defects, $4\mathrm{Hb\text{-}TaS_2}$ magnetic memory, and the `Class I / II-A / II-B` exactness hierarchy).

Throughout, we adopt $\hbar = k_B = 1$, canonical site Majoranas $\gamma_i^\mu$ ($\\mu \\in \{0,x,y,z\}$, $\{\gamma_i^\mu, \gamma_j^\nu\} = 2\delta_{ij}\delta^{\mu\nu}\mathbf{1}$; Kitaev 2006 originally used $c_i \equiv \gamma_i^0$ and $b_i^\alpha \equiv \gamma_i^\alpha$), and the Pauli convention $K_{\mathrm{Pauli}} = -1$ ($K_0 = |K_{\mathrm{Pauli}}| = 1$), $\kappa_{\mathrm{spin}} = 8\kappa_{\mathrm{Pauli}}$, $\Delta_{\mathrm{sp}} = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$, $H_K = +2 J_K \sum_j \mathbf{S}_j \cdot \mathbf{s}_j = +J_K \sum_j \boldsymbol{\sigma}_j \cdot \mathbf{s}_j$. All external works are marked `[LITERATURE]` (distinguishing `[PROVED]` operator identities within published models from `[UNPROJECTED-MF]` parton approximations and `[OPEN / CONJECTURE]` experimental interpretations).

---

## 1. Superconductivity: From Conventional Vortices to Chiral and Odd-Frequency Pairing

### 1.1 BCS Mean-Field Theory, Bogoliubov--de Gennes Quasiparticles, and Vortex Cores

In Bardeen--Cooper--Schrieffer (BCS, 1957) theory `[LITERATURE]`, an attractive pairing interaction condenses electron pairs into a complex pair potential $\Delta(\mathbf{r}) = |\Delta(\mathbf{r})| e^{\mathrm{i}\theta(\mathbf{r})}$, breaking global $\mathrm{U}(1)$ electromagnetic charge conservation down to physical fermion parity $\mathbb{Z}_2^F = (-1)^{N_e}$. Low-energy fermionic excitations are Bogoliubov quasiparticles governed by the Bogoliubov--de Gennes (BdG) Hamiltonian in Nambu space $\Phi(\mathbf{r}) = (u(\mathbf{r}), v(\mathbf{r}))^T$:
$$
H_{\mathrm{BdG}} = \left(\frac{(-\mathrm{i}\nabla - e\mathbf{A})^2}{2m_{\mathrm{eff}}} - \mu\right)\rho_z + |\Delta(\mathbf{r})|\bigl(\cos\theta\,\rho_x - \sin\theta\,\rho_y\bigr),
$$
where the gauge-invariant superfluid velocity tracks $\nabla\theta - 2e\mathbf{A}$ (restoring $\hbar$ gives $\nabla\theta - (2e/\hbar)\mathbf{A}$ and superconducting flux quantum $\Phi_0 = h/(2e)$). In a type-II superconductor above $H_{c1}$ (Abrikosov, 1957) `[LITERATURE]`, magnetic flux penetrates as quantized $h/(2e)$ vortices where $\theta(\mathbf{r})$ winds by $2\pi n$ ($n \in \mathbb{Z}$) and $|\Delta(0)| = 0$.

Caroli, de Gennes, and Matricon (CdGM, 1964) `[LITERATURE]` showed that an isolated singly quantized ($n = 1$) conventional $s$-wave vortex traps a discrete ladder of subgap Bogoliubov core levels at half-integer generalized angular momentum $J_z = -\mathrm{i}\partial_\theta + \frac{1}{2}\rho_z = \mu_{\mathrm{ang}} \in \mathbb{Z} + \frac{1}{2}$:
$$
E_{\mu_{\mathrm{ang}}} \simeq \mu_{\mathrm{ang}}\,\omega_0, \qquad \omega_0 \sim \frac{\Delta_0^2}{E_F} > 0.
$$
Crucially, because $\mu_{\mathrm{ang}}$ is a **half-integer**, a conventional $s$-wave vortex has **no exact zero-energy state**: its lowest bound state sits at finite minigap energy $\epsilon_0 = \frac{1}{2}\omega_0 > 0$, making the isolated $s$-wave vortex our essential **conventional control** against topological Majorana zero modes (MZMs).

### 1.2 Chiral $p + \mathrm{i}p$ Superconductors and Read--Green Topology

In contrast, Read and Green (PRB 2000) `[LITERATURE]` analyzed spinless 2D $p_x + \mathrm{i}p_y$ pairing $\Delta(\mathbf{k}) \sim \Delta_p (k_x + \mathrm{i}k_y)$. Across $\mu = 0$, the system undergoes a topological phase transition from a strong-pairing trivial phase ($\mu < 0$, Chern number $C = 0$) to a weak-pairing topological phase ($\mu > 0$, $|C| = 1$). Because spinless fermions already satisfy particle-hole symmetry without spin doubling (Altland--Zirnbauer class D), the weak-pairing phase supports:
- One chiral neutral Majorana edge mode ($c_- = \frac{1}{2}\operatorname{sgn}(C)$);
- An exact unpaired Majorana zero mode ($\gamma_{\mathrm{SC}}$) bound to every $h/(2e)$ vortex, because the odd-$p$-wave angular momentum shifts $J_z$ by $1/2$ to integer values ($l = 0$).

This also explains a vital warning for heterostructures: co-centering an external KSL vison Majorana $\gamma_v$ with a chiral $p + \mathrm{i}p$ vortex brings *two* zero modes together ($\nu_{\mathbb{Z}_2} = 1 + 1 \equiv 0 \pmod 2$), allowing local hybridization to split them away from $E = 0$---whereas a conventional $s$-wave vortex ($0 + 1 \equiv 1 \pmod 2$) keeps the single zero mode algebraically protected.

### 1.3 Odd-Frequency Pairing, Noncentrosymmetric Hosts, and Vortex-Core Kondo Competition

The anomalous Cooper-pair Green's function $F_{\alpha\beta}(\mathbf{r}_1, t_1; \mathbf{r}_2, t_2) = -\langle T_\tau \psi_\alpha(\mathbf{r}_1, t_1)\psi_\beta(\mathbf{r}_2, t_2)\rangle$ is antisymmetric under simultaneous exchange of **Spin ($S$), Spatial Parity ($P$), Orbital ($O$), and Time/Frequency ($T$)**---the `SPOT = -1` classification reviewed comprehensively by Linder and Balatsky (RMP 2019) `[LITERATURE]`. While conventional BCS pairing is even-frequency spin-singlet $s$-wave ($S=-1, P=+1, O=+1, T=+1$), breaking spatial translation or spin conservation inside a vortex or Kondo lattice converts bulk pairing into **odd-frequency pairing** ($T = -1$):
- **Vortex-induced odd-$\omega$ conversion:** Yokoyama, Tanaka, and Golubov (PRB 2008) `[LITERATURE]` established the exact parity rule at an Abrikosov vortex of vorticity $m = \pm 1$: odd vorticity converts bulk even-frequency pairing into odd-frequency amplitudes inside the core. Daino, Ichioka, Mizushima, and Tanaka (PRB 2012) `[LITERATURE]` worked out the quantum-limit BdG and Eilenberger structure around chiral vortices (explaining winding-$0$ odd-$\omega$ spin-triplet core selection), and Higashitani (PRB 2014) `[LITERATURE]` proved how odd-frequency core amplitudes generate paramagnetic superfluid-density shifts and enhanced Pauli spin susceptibility (see also Triola, Cayao, and Black-Schaffer 2020 `[LITERATURE]`).
- **Odd-$\omega$ Kondo lattices and core Clogston competition:** Tracing back to Coleman, Miranda, and Tsvelik (PRL 1993) `[LITERATURE]`, Majorana-fractionalized Kondo couplings generically induce odd-frequency spin-triplet pairing in the conduction self-energy $\Sigma(\mathbf{k}, \mathrm{i}\omega_n) \propto 1/\omega_n$. Inside vortex cores, Iimura, Hirayama, and Hoshino (PRB 2020) `[LITERATURE]` showed that odd-$\omega$ Kondo self-energies reshape CdGM levels to gap scale and soften first-order Pauli/Clogston collapse (studied quasiclassically by Ichioka & Machida 2007 and Suzuki *et al.* 2008 `[LITERATURE]`) into a continuous transition, while DMRG by Su *et al.* (2022) `[LITERATURE]` showed that discrete CdGM levels act as an effective core Zeeman field competing against Kondo screening (see also Chen *et al.* 2025 on Majorana--Kondo screening clouds `[LITERATURE]`).

---

## 2. Quantum Hall Effects and the Chiral Edge Ladder

### 2.1 From Integer Chern Numbers to Moore--Read Non-Abelian Anyons

The discovery of the **Integer Quantum Hall Effect (IQHE)** by von Klitzing, Dorda, and Pepper (PRL 1980) `[LITERATURE]` revealed plateaus of Hall conductance $\sigma_{xy} = \nu e^2/h$ ($\nu \in \mathbb{Z}$) quantized to parts per billion without requiring a symmetry-breaking order parameter. Thouless, Kohmoto, Nightingale, and den Nijs (TKNN, PRL 1982) `[LITERATURE]` proved that $\nu$ is the topological **first Chern number** summed over occupied magnetic Bloch bands, forcing $\nu$ gapless chiral 1D electron modes to propagate unidirectionally along any sample boundary.

When strong Coulomb interactions govern a partially filled Landau level, Tsui, Stormer, and Gossard (PRL 1982) `[LITERATURE]` discovered the **Fractional Quantum Hall Effect (FQHE)**. Laughlin (PRL 1983) `[LITERATURE]` explained odd-denominator plateaus $\nu = 1/(2k+1)$ via an incompressible trial wave function whose elementary quasiholes carry fractional charge $e^* = e/(2k+1)$ and fractional Abelian braiding statistics, while Wen (1990--1995) showed their boundaries are governed by chiral Luttinger liquids. Crucially for spin liquids, Kalmeyer and Laughlin (PRL 1987) `[LITERATURE]` observed that a bosonic $\nu = 1/2$ Laughlin state on a lattice yields an incompressible **chiral spin liquid** with semion spinons.

At even-denominator filling $\nu = 5/2$, Moore and Read (Nucl. Phys. B 1991) `[LITERATURE]` proposed the **Pfaffian paired Hall state**, separating a charged bosonic sector from a **neutral Ising CFT sector** with chiral central charge $c_- = 1/2$ and three topological superselection sectors $\{\mathbf{1}, \sigma, \psi\}$: the vacuum $\mathbf{1}$, a neutral Majorana fermion $\psi$, and a non-Abelian Ising twist vortex $\sigma$ of quantum dimension $d_\sigma = \sqrt{2}$ obeying $\sigma \times \sigma = \mathbf{1} + \psi$. Read and Green (2000) `[LITERATURE]` then demonstrated that the neutral sector of Moore--Read is identical to a 2D spinless chiral $p + \mathrm{i}p$ superconductor.

### 2.2 The Chiral Central Charge Ladder ($c_- \in \frac{1}{2}\mathbb{Z}$) and Thermal Hall Transport

Cutting any gapped 2D topological phase exposes a $(1+1)\mathrm{D}$ edge characterized by its **chiral central charge** $c_- = c_R - c_L \in \frac{1}{2}\mathbb{Z}$, measured universally by the quantized thermal Hall conductance $\kappa_{xy}/T = c_- (\pi^2 k_B^2 / 3h)$ (Kitaev 2006) `[LITERATURE]`:

| Topological Phase | Bulk Excitations | Chiral Edge Mode | $c_-$ | Charge & Electrical Coupling |
| :--- | :--- | :--- | :---: | :--- |
| **Integer QHE ($\nu = 1$)** | Gapped electrons | $1$ complex chiral Dirac fermion $= 2$ Majoranas | $1$ | Carries charge $e$; direct Hall bar / voltage access |
| **Chiral $p + \mathrm{i}p$ SC** | Bogoliubov quasiparticles + $h/(2e)$ vortices (MZMs) | $1$ neutral chiral Bogoliubov--Majorana mode | $1/2$ | Neutral quasiparticles inside a charged Cooper-pair condensate |
| **Non-Abelian Kitaev QSL** | Emergent Majorana $\psi$ + $\mathbb{Z}_2$ vison $\sigma$ | $1$ emergent chiral Majorana mode | $1/2$ | Mott insulator; zero direct charge current ($\kappa_{xy}/T$ only) |

Because one complex Dirac edge fermion decomposes into two real chiral Majoranas, $\psi_{\mathrm{IQH}} = (\gamma_1 + \mathrm{i}\gamma_2)/\sqrt{2}$ ($c_- = 1/2 + 1/2 = 1$), both the chiral $p + \mathrm{i}p$ superconductor and the non-Abelian Kitaev spin liquid realize "half" of an IQH edge (Qi, Hughes, and Zhang, PRB 2010 `[LITERATURE]`). This shared edge algebra underlies electrical transduction across QHE--SC--QSL interfaces---while underscoring why experimental $\kappa_{xy}/T$ measurements must carefully control phonons, heat leakage, and incomplete edge equilibration.

---

## 3. Kitaev Quantum Spin Liquids: Microscopic Origins, Solvability, and Higher Moments

### 3.1 From Mott Superexchange to Jackeli--Khaliullin Bond Selectivity

Anderson (1973, 1987) `[LITERATURE]` proposed that strong antiferromagnetic correlations on frustrated lattices could melt magnetic order into a **resonating-valence-bond (RVB)** quantum spin liquid. Realizing bond-directional spin interactions microscopically traces through a classic chain of many-body milestones `[LITERATURE]`:
1. **Virtual charge elimination and ligand geometry:** Kramers (1934) and Anderson (1950, 1959) derived perturbative superexchange via Schrieffer--Wolff (1966) elimination $-P T Q(Q H_0 Q - E_0)^{-1} Q T P$ in Hubbard (1963) / Kanamori (1963) and Zaanen--Sawatzky--Allen (1985) charge-transfer insulators, governed by Slater--Koster (1954) orbital overlaps and Goodenough--Kanamori (1955, 1959) interference rules (see also Moriya 1960 for Dzyaloshinskii--Moriya anisotropy and Stevens 1952 for multipolar operator equivalents).
2. **Spin--orbital exchange and $d^5$ Jackeli--Khaliullin mechanism:** Kugel and Khomskii (1973) `[LITERATURE]` elevated orbital occupation to a dynamical exchange variable (followed by $\mathrm{SU}(4)$ Kugel--Khomskii studies such as Li--Ma--Shi--Zhang 1998 and Khaliullin--Maekawa 2000). On $90^\circ$ edge-sharing octahedra of $d^5$ ($t_{2g}^5$) ions such as $\mathrm{Ir}^{4+}$ or $\mathrm{Ru}^{3+}$, strong atomic spin--orbit coupling splits $t_{2g}$ into a filled $j_{\mathrm{eff}} = 3/2$ quartet and a half-filled $j_{\mathrm{eff}} = 1/2$ Kramers doublet. Jackeli and Khaliullin (PRL 2009) `[LITERATURE]` proved that destructive interference between the two $\mathrm{M}$--$\mathrm{L}$--$\mathrm{M}$ superexchange paths cancels isotropic Heisenberg exchange at $J_H = 0$, leaving bond-directional Kitaev exchange $S_i^\gamma S_j^\gamma$ ($\gamma \in \{x,y,z\}$). Rau, Lee, and Kee (PRL 2014) and Winter *et al.* (PRB 2016) `[LITERATURE]` subsequently showed how direct metal--metal hopping and trigonal fields generate competing Heisenberg $J$ and off-diagonal $\Gamma, \Gamma'$ terms in candidate materials like $\mathrm{Na_2IrO_3}$ and $\alpha\text{-RuCl}_3$.

### 3.2 Kitaev's Exact Honeycomb Solution, Sixteenfold Way, and Physical Projection

Kitaev (Ann. Phys. 2006) `[LITERATURE]` solved the spin-$1/2$ honeycomb Hamiltonian
$$
H_{\mathrm{Kitaev}} = \sum_{\langle ij\rangle_\gamma} K_\gamma \sigma_i^\gamma \sigma_j^\gamma \qquad (K_{\mathrm{Pauli}} = -1 \text{ ferromagnetic})
$$
by fractionalizing each spin into four Majorana fermions $\gamma_j^0, \gamma_j^x, \gamma_j^y, \gamma_j^z$ (written $c_j, b_j^\alpha$ in Kitaev 2006) subject to local gauge projection $D_j = \gamma_j^x \gamma_j^y \gamma_j^z \gamma_j^0 = +1$. On every bond, $\hat{u}_{\langle ij\rangle_\gamma} = \mathrm{i}\gamma_i^\gamma \gamma_j^\gamma = \pm 1$ commutes with $H_{\mathrm{Kitaev}}$ and reduces the problem to free hopping of $\gamma^0$ in static $\mathbb{Z}_2$ plaquette fluxes $W_p = \prod_{\langle ij\rangle_\gamma \in \partial p} \hat{u}_{\langle ij\rangle_\gamma} = \pm 1$. At isotropic $K_\gamma$, $\gamma^0$ forms gapless Dirac cones at $\pm\mathbf{K}$; adding a weak Zeeman field $\mathbf{h}$ generates a third-order chiral three-spin term ($\propto h_x h_y h_z / K^2$, $\Delta_{\mathrm{sp}} = 6\sqrt{3}|\kappa_{\mathrm{Pauli}}|$) that opens a bulk gap with Chern number $\nu = \pm 1$ ($c_- = \pm 1/2$), realizing the Ising topological order in Kitaev's **sixteenfold way** ($\nu \bmod 16$): every vison ($W_p = -1$) binds an unpaired neutral Majorana zero mode ($\gamma_v$) and obeys non-Abelian Ising braiding.

Because Majorana fractionalization enlarges the Hilbert space by $2^N$, finite-size and variational studies must enforce $P_G = \prod_j (1 + D_j)/2$:
- **Torus projection:** Pedrocchi, Chesi, and Loss (PRB 2011) `[LITERATURE]` derived the exact torus identity $2\mathcal{P}_0 = 1 + (-1)^\theta \det(Q^u)\hat{\pi}\prod_{\langle ij\rangle} u_{ij}$, proving that incompatible flux/boundary sectors are annihilated identically by $P_G$ and that unprojected defect energies can err even in the thermodynamic limit.
- **Exact vison gaps:** Zschocke and Vojta (PRB 2015) `[LITERATURE]` benchmarked physical projected finite-size energies ($E_0/N \to -1.5746$, two-vison gap $\Delta E_0 \to 0.2633\,|K_{\mathrm{Pauli}}|$), while Panigrahi, Coleman, and Tsvelik (PRB 2023) `[LITERATURE]` obtained a closed-form T-matrix formula for the two-vison gap, which Soares and Pereira (2026) `[LITERATURE]` extended to Majorana Fermi surfaces (finding suppressed vison gaps and enhanced finite-size oscillations). Local vison-core signatures in extended Kitaev models were also mapped by Freitas *et al.* (2023) `[LITERATURE]`.

### 3.3 Spin-$3/2$ Quadrupolar, Yao--Lee, and $d^1$ Multipolar Spin-Orbital Extensions

For a $j_{\mathrm{eff}} = 3/2$ ($\Gamma_8$) quartet (realized in $d^1$ octahedral ions, where $l_{\mathrm{eff}} = 1$ combines with $s = 1/2$ to yield $16 = 1 + 3 + 5 + 7$ operators: scalar, dipole, quadrupole, and octupole), or spin-orbital $S = 1/2 \otimes \tau = 1/2$ sites:
- **Yao--Lee $\mathrm{SO}(6)$ spin-orbital liquids:** Yao and Lee (PRL 2011) `[LITERATURE]` introduced a 6-Majorana $\mathrm{SU}(2)$-spin-symmetric honeycomb model with exact static orbital $\mathbb{Z}_2$ fluxes, subsequently expanded to realize Kitaev's sixteenfold way (Chulliparambil *et al.* 2020), Gross--Neveu criticality (Seifert *et al.* 2020), Zeeman/DM vison crystals (Akram *et al.* 2023), higher-spin extensions (Wu, Zhang, and Yao 2024), $d^1/d^2$ material roadmaps (Churchill, Zhang, and Kee 2024), and RG stability analyses (Tsvelik 2026) `[LITERATURE]`.
- **$j_{\mathrm{eff}} = 3/2$ quadrupolar/octupolar QSLs:** de Farias, de Carvalho, Miranda, and Pereira (PRB 2020) `[LITERATURE]` formulated an exactly solvable $\Gamma_5$ quadrupolar honeycomb QSL with 6 Majoranas $(\eta_j^\gamma, \theta_j^\gamma)$ and single-ion anisotropy $\lambda O_j^{3z^2-r^2}$, later generalized by de Carvalho, Freire, and Pereira (PRB 2023) `[LITERATURE]` with bond-directional octupole couplings ($C \in \{0, \pm 1, \pm 2\}$) and by Fontana *et al.* (2025) `[LITERATURE]` to classical kagome spin ice and fractons (alongside DMRG/parton studies of $S=3/2$ Kitaev by Natori *et al.* 2017, 2023 and Jin *et al.* 2021 `[LITERATURE]`).
- **Microscopic $d^1$ derivations and material caveats:** Chen, Pereira, and Balents (PRB 2010) `[LITERATURE]` derived multipolar fcc exchange for $d^1$ double perovskites ($\mathrm{Ba_2MgReO_6}$, $\mathrm{Ba_2NaOsO_6}$, $\mathrm{Ba_2YMoO_6}$; see also Chen & Balents 2011 $d^2$ and Natori's 2018 IFSC--USP dissertation `[LITERATURE]`), while Yamada, Oshikawa, and Jackeli (PRL 2018) and Natori, Andrade, and Pereira (PRB 2018) `[LITERATURE]` obtained an $\mathrm{SU}(4)$ permutation limit on edge-sharing $d^1$ bonds ($\alpha\text{-ZrCl}_3$, subject to dimerization competition). Crucially for experimental context, diffraction and RIXS on $\mathrm{Ba_2MgReO_6}$ (Hirai *et al.* 2020, Frontini *et al.* 2024, Huang *et al.* 2026 `[LITERATURE]`) constrain quadrupolar and spin-vibronic physics on an **fcc lattice**, not the fine-tuned honeycomb Hamiltonian of de Farias *et al.* (2020).

---

## 4. Electrical, Interferometric, and Superconducting QSL--SC Heterostructures

### 4.1 Four Physical Settings (`G1`--`G4`) and Our Internal Exactness Hierarchy

Published "QSL + superconductor" studies span four distinct microscopic settings `[LITERATURE]`:
- **`G1` (Doped Mott / QSL Parent):** Mobile holes enter the spin-liquid lattice directly (You *et al.* 2012; Kadow *et al.* 2024 single-hole Nagaoka vs. fractionalization `[LITERATURE]`).
- **`G2` (QSL + Normal Metal, Kitaev--Kondo Lattice):** An insulating QSL exchanges spin with a metallic band where SC is an emergent instability (Seifert *et al.* 2018, Choi *et al.* 2018, de Carvalho *et al.* 2021 odd-$\omega$ PDW, Bunney *et al.* 2025 fRG $\mathrm{SC}^*$, Lin & Krüger 2026 AFM-wins-over-SC control `[LITERATURE]`).
- **`G3` (Insulating QSL + Pre-existing Superconductor):** A separately gapped superconductor with $\Delta_0 > 0$ and vortices couples across a 2D bilayer or 1D lateral edge (de Farias *et al.* 2020, Kishony & Berg 2021, Luo & Chen 2024, Lin 2024, König 2024 `[LITERATURE]`).
- **`G4` (SC--QSL--SC Junctions and Circuits):** Tunneling barriers or engineered superconducting circuits (Aasen *et al.* 2020, Pereira & Egger 2020 `[LITERATURE]`).

Within our research group, we also use an **internal project taxonomy**---**`Class I`**, **`Class II-A`**, and **`Class II-B`**---strictly as shorthand (not standard published nomenclature) to classify models by whether $[H_K, \hat{u}_{ij}] = 0$ and whether $H_K$ factorizes without Hubbard--Stratonovich (HS) decoupling:
- **`Class I` (Spin-$1/2$ Dipolar KSL--SC Bilayer, the spin-$1/2$ bilayer model):** $[H_K, \hat{u}_{ij}] \neq 0$, quartic $H_K$, requires `HS+lambda` or projected variational/ED methods.
- **`Class II-A` (3D/2D Yao--Lee--Kondo Lattice, Coleman--Panigrahi--Tsvelik 2022--2026):** $[H_K, \hat{u}_{ij}] = 0$ (fluxes live on orbitals), yet $H_K$ remains quartic and requires HS decoupling into a charge-$e$ $\mathrm{SU}(2)$ spinor $\hat{v}_j$ (order fractionalization, Tsvelik & Coleman 2022; hyperoctagon PDW $T_{c1} \sim 0.036\,K$ Coleman--Panigrahi--Tsvelik 2022; strong-$J$ breakdown Panigrahi *et al.* 2024; 3D Bose metal $R \sim T^3$ Coleman *et al.* 2026; 2D YRZ Fermi arcs and $d+\mathrm{i}d$ $\mathrm{SC}^*$, Zhuang & Coleman 2024, Tang & Yao 2025 `[LITERATURE]`).
- **`Class II-B` ($j_{\mathrm{eff}} = 3/2$ Quadrupolar--Octupolar Bilayer, de Farias *et al.* 2020):** Both $[H_K, \hat{u}_{ij}] = 0$ and local $\hat{v}_j = -\mathrm{i}\zeta_j^{\mu_j}\theta_j^z = \pm 1$ commute at $\delta H_c = 0$, turning $H_K$ strictly quadratic with zero MF error and exact odd-$\omega$ triplet self-energy $\Sigma_{\mathrm{F/AF}}(\mathbf{k}, \mathrm{i}\omega_n)$.

### 4.2 Aasen *et al.* (2020), Kishony & Berg (2021), and Freitas & Pereira (2022)

Three foundational papers bridge chiral edges, electrical interferometry, and 1D Majorana condensation `[LITERATURE]`:
1. **Aasen, Mong, Hunt, Mandrus, and Alicea (PRX 2020):** Proposed Fabry--Pérot Ising-anyon interferometry using QH/SC contacts on a Kitaev island, deriving the exact finite-temperature tunneling envelope $g(u) \simeq \frac{\pi}{4}u$ ($u \ll 1$) and $1 - \cos(u)/u$ ($u \gg 1$). For a lateral counterpropagating QSL--SC interface ($c_- = 1/2$ vs. $-1/2$), separate bulk fermion parities forbid bilinear tunneling $\mathrm{i} m \gamma_R \gamma_L$ below the vison gap, leaving the irrelevant dimension-$4$ four-Majorana operator
   $$
   \delta H = -\kappa_A \int \mathrm{d}x\,(\gamma_R \partial_x \gamma_R)(\gamma_L \partial_x \gamma_L),
   $$
   which triggers **1D fermion condensation** $\langle \mathrm{i}\gamma_R \gamma_L\rangle \neq 0$ above a finite threshold in the supersymmetric **tricritical Ising universality class $\mathcal{M}(5,4)$ ($c = 7/10$, $\nu_{\mathrm{TCI}} = 5/4$, $\beta_{\mathrm{TCI}} = 1/4$)** (Rahmani *et al.* 2015; O'Brien & Fendley 2018 `[LITERATURE]`).
2. **Kishony and Berg (PRB 2021):** Used DMRG on a chiral KSL edge coupled to a *non-chiral* SC strip, proving strong-coupling $e \leftrightarrow \psi$ conversion and $\mathbb{Z}_2^{\mathrm{SC}} \times \mathbb{Z}_2^{\mathrm{KSL}} \to \mathbb{Z}_2^{\mathrm{diag}}$ parity locking via Jordan--Wigner string order.
3. **Freitas and Pereira (PRB 2022):** Analyzed an internal 1D $z$-bond line defect ($\tilde{K}$) between two chiral KSL halves ($v_R = v_L$), deriving exact penetration length $\xi = 2/\ln 2$, two-channel FM/AFM asymmetry $\tilde{K}_c^+(h) \neq |\tilde{K}_c^-(h)|$ ($+0.1511$ vs. $-0.1730$ at $|\mathbf{h}| = 0.8|K|$), and a clean NMR spin-lattice relaxation law $1/T_1 \propto T^3$ inside the gapless window despite an exponentially gapped 2D bulk.

### 4.3 $4\mathrm{Hb\text{-}TaS_2}$, Effective Gauge Fields, and Flat-Band Fano Context

Experimentally, $4\mathrm{Hb\text{-}TaS_2}$ (alternating $1T\text{-TaS}_2$ Mott/candidate-QSL layers and $1H\text{-TaS}_2$ SC layers) exhibits spontaneous zero-field vortices after normal-state field training (Persky *et al.* 2022 `[LITERATURE]`), two-component chiral SC competing with nematicity (Almoalem *et al.* 2024; Choi & Lin 2026 `[LITERATURE]`), and **October 2026 evidence for persistent magnetic memory inside the vortex-free Meissner regime** pointing to an effective internal gauge field $\mathbf{A} \to \mathbf{A} + \mathbf{a}$ (Gur *et al.* 2026 `[LITERATURE]`). Competing interpretations include vison-crystal nucleation (Luo & Chen 2024), chiral spinon--vortex transmutation (Lin 2024), slave-boson vortex attraction in a heavy Fermi liquid (König 2024), and a **non-QSL null countermodel** with SOC and magnetic inclusions (Levitan *et al.* 2025 `[LITERATURE]`). Finally, our see-saw ultra-locality mechanism in the $j_{\mathrm{eff}} = 3/2$ bilayer connects directly to the mathematical physics of compact localized states (CLS) and Fano-defect RKKY decoupling in nonsingular flat bands (Leykam, Andreanov, and Flach 2018; Rhim & Yang 2018; Luo & Yang, PRB 2024 `[LITERATURE]`).

---

## References (Selected Primary Anchors)

- **Superconductivity & Vortices:** Bardeen, Cooper, & Schrieffer, *Phys. Rev.* **108**, 1175 (1957); Abrikosov, *Sov. Phys. JETP* **5**, 1174 (1957); Caroli, de Gennes, & Matricon, *Phys. Lett.* **9**, 307 (1964); Read & Green, *Phys. Rev. B* **61**, 10267 (2000); Ichioka & Machida, `arXiv:0708.0072` (2007); Yokoyama, Tanaka, & Golubov, *Phys. Rev. B* **78**, 012508 (2008); Daino *et al.*, *Phys. Rev. B* **86**, 064512 (2012); Higashitani, *Phys. Rev. B* **89**, 184505 (2014); Linder & Balatsky, *Rev. Mod. Phys.* **91**, 045005 (2019); Iimura, Hirayama, & Hoshino, *Phys. Rev. B* **102**, 064505 (2020); Su *et al.*, `arXiv:2206.04862` (2022).
- **Quantum Hall & Chiral Edges:** von Klitzing, Dorda, & Pepper, *Phys. Rev. Lett.* **45**, 494 (1980); Thouless *et al.*, *Phys. Rev. Lett.* **49**, 405 (1982); Tsui, Stormer, & Gossard, *Phys. Rev. Lett.* **48**, 1559 (1982); Laughlin, *Phys. Rev. Lett.* **50**, 1395 (1983); Kalmeyer & Laughlin, *Phys. Rev. Lett.* **59**, 2095 (1987); Moore & Read, *Nucl. Phys. B* **360**, 362 (1991); Qi, Hughes, & Zhang, *Phys. Rev. B* **82**, 184516 (2010).
- **Kitaev QSL & Microscopic Multipoles:** Anderson, *Mater. Res. Bull.* **8**, 153 (1973); Kugel & Khomskii, *JETP* **37**, 725 (1973); Kitaev, *Ann. Phys.* **321**, 2 (2006); Jackeli & Khaliullin, *Phys. Rev. Lett.* **102**, 017205 (2009); Chen, Pereira, & Balents, *Phys. Rev. B* **82**, 174440 (2010); Pedrocchi, Chesi, & Loss, *Phys. Rev. B* **84**, 165414 (2011); Yao & Lee, *Phys. Rev. Lett.* **107**, 087205 (2011); Rau, Lee, & Kee, *Phys. Rev. Lett.* **112**, 077204 (2014); Zschocke & Vojta, *Phys. Rev. B* **92**, 014403 (2015); Yamada, Oshikawa, & Jackeli, *Phys. Rev. Lett.* **121**, 097201 (2018); Natori, Andrade, & Pereira, *Phys. Rev. B* **98**, 195113 (2018); Panigrahi, Coleman, & Tsvelik, *Phys. Rev. B* **108**, 045151 (2023); de Carvalho, Freire, & Pereira, *Phys. Rev. B* **108**, 195131 (2023); Soares & Pereira (2026); Hirai *et al.*, `arXiv:2004.13928` (2020); Frontini *et al.*, *Nat. Commun.* **15**, 10185 (2024); Huang *et al.*, `arXiv:2611.33814` (2026).
- **QSL--SC Heterostructures, Line Defects & $4\mathrm{Hb\text{-}TaS_2}$:** Coleman, Miranda, & Tsvelik, *Phys. Rev. Lett.* **70**, 2960 (1993); Seifert, Meng, & Vojta, *Phys. Rev. B* **97**, 085118 (2018); Choi *et al.*, *Phys. Rev. B* **98**, 241114(R) (2018); Aasen *et al.*, *Phys. Rev. X* **10**, 031014 (2020); de Farias, de Carvalho, Miranda, & Pereira, *Phys. Rev. B* **102**, 075110 (2020); Pereira & Egger, *Phys. Rev. Lett.* **125**, 227202 (2020); Kishony & Berg, *Phys. Rev. B* **104**, 235118 (2021); de Carvalho *et al.*, *Phys. Rev. B* **103**, 174403 (2021); Freitas & Pereira, *Phys. Rev. B* **105**, L041104 (2022); Persky *et al.*, *Nature* **607**, 692 (2022); Tsvelik & Coleman, *Phys. Rev. B* **106**, 125144 (2022); Coleman, Panigrahi, & Tsvelik, *Phys. Rev. Lett.* **129**, 177601 (2022) and `arXiv:2604.18451v3` (2026); König, *Phys. Rev. Research* **6**, 013058 (2024); Luo & Chen (2024); Lin (2024); Churchill, Zhang, & Kee, `arXiv:2410.21389` (2024); Zhuang & Coleman, *Phys. Rev. B* **110**, 235148 (2024); Tang & Yao, `arXiv:2512.17729` (2025); Bunney *et al.* (2025); Levitan *et al.* (2025); Gur *et al.*, `arXiv:2610.39979` (2026); Choi & Lin, `arXiv:2610.02635` (2026); Leykam, Andreanov, & Flach, *Adv. Phys.: X* **3**, 1473052 (2018); Luo & Yang, *Phys. Rev. B* **110**, 144402 (2024).

## Code and Further Reading

- Companion public course curriculum: [Kitaev QSL + Superconductor Track](../../seminars/qsl-superconductor/qsl-sc-problem-statement-and-geometries.html) and [Microscopic Derivations & Materials Track](../../seminars/microscopic-derivations/microscopic-spin-half-derivation.html).
- Related published bilayer essays: [Phenomenology, Spin-Bundle EFT, and Physical Projection](kslsc-phenomenology-eft-and-projection-foundation.html) and [Gutzwiller Projection, Jastrow Repair, and Lehmann Benchmarks](kslsc-projection-jastrow-and-wick-benchmarks.html).

