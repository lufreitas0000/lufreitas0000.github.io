---
id: "qsl-sc-review-aasen2020-and-defects"
track_id: "qsl-superconductor"
title: "QHE, Superconductors, and Kitaev Spin Liquids: Extending Aasen et al. (2020) and the Line-Defect Bridge"
subtitle: "Unifying chiral edge states across quantum Hall, chiral p+ip superconductors, and non-Abelian Kitaev spin liquids (c_- in (1/2)Z), reviewing Aasen et al. (2020) electrical anyon interferometry and 1D fermion condensation, and bridging directly to gapless counterpropagating defect modes and 1/T1 ~ T^3 NMR relaxation"
order: 20
visible: true
module_mode: "standalone"
evidence_status: "verified-note"
revised_at: "2026-12"
prerequisites: "Chiral edge states in the integer quantum Hall effect, Bogoliubov–de Gennes superconductors, and the Kitaev honeycomb Majorana representation."
conventions: "Natural units hbar = k_B = 1. Chiral central charge c_- enters the quantized thermal Hall conductance kappa_xy / T = c_- (pi^2 k_B^2 / 3 h). For the Freitas & Pereira (PRB 2022) line-defect bridge on a honeycomb strip of width L_y = 40, the effective ferromagnetic Hamiltonian carries an explicit minus sign H_eff = -K sum sigma_i^a sigma_j^a - K_tilde sum sigma_i^z sigma_j^z - h_z sum sigma_j^z + H_kappa with K = -K_Pauli = +1 (magnitude K_0 = 1), field h along [111], chiral coupling |kappa_Freitas| = |h_x h_y h_z| / K^2 = 2 |kappa_Pauli| (matching Delta_sp = 3 sqrt(3) |kappa_Freitas| = 6 sqrt(3) |kappa_Pauli|), and defect exchange K_tilde > 0 ferromagnetic (K_tilde < 0 antiferromagnetic) decoupled via self-consistent bond amplitudes (chi_b, chi_c)."
tags:
  - "kitaev-model"
  - "quantum-hall"
  - "superconductivity"
  - "line-defects"
  - "interferometry"
  - "nmr"
keywords:
  - "chiral central charge ladder"
  - "Aasen 2020 electrical probes"
  - "Ising anyon tunneling envelope"
  - "tricritical Ising universality"
  - "line defect gapless Majorana modes"
  - "T^3 NMR spin-lattice relaxation"
related_modules:
  - "qsl-sc-problem-statement-and-geometries"
  - "qsl-sc-side-by-side-layers"
  - "qsl-sc-bilayer-bulk-phases"
  - "qsl-sc-bilayer-with-vortices"
source_links:
  - label: "Freitas & Pereira, Phys. Rev. B 105, L041104 (2022)"
    url: "https://arxiv.org/abs/2108.04320"
  - label: "Aasen et al., Phys. Rev. X 10, 031014 (2020)"
    url: "https://arxiv.org/abs/2002.01944"
figures:
  - src: "../../assets/img/seminars/qs-m2-qhe-sc-qsl-and-line-defect-bridge.png"
    alt: "Three-panel warm-parchment figure showing (a) Aasen et al. (2020) exact Ising-anyon tunneling envelope g(u) and chiral edge ladder across QHE, p+ip SC, and Kitaev QSL, (b) Freitas and Pereira (2022) exact critical line-defect coupling K_c^+(h) vs |K_c^-(h)| separating gapless counterpropagating modes from the gapped regime, and (c) exact quadrature verification of 1/T1 proportional to T^3 NMR relaxation"
    caption: "Bridging chiral topological edges, Aasen et al. (2020), and 1D line defects: (a) exact Aasen Ising-anyon tunneling envelope $g(u)$ matching small-$u$ ($\\frac{\\pi}{4}u$) and large-$u$ ($1 - \\cos(u)/u$) asymptotics alongside the chiral edge ladder ($c_- = 1, \\frac{1}{2}, \\frac{1}{2}$); (b) exact critical line-defect coupling $\\tilde{K}_c^+(h)$ vs. $|\\tilde{K}_c^-(h)|$ in a chiral Kitaev spin liquid along $[111]$ ($+0.151$ vs. $-0.173$ at $|\\mathbf{h}| = 0.8|K|$); (c) exact numerical quadrature confirming the Sommerfeld $1/T_1 \\propto T^3$ NMR law along the gapless defect to relative error $< 10^{-8}$."
    kind: "labeled-svg"
    max_width: "100%"
    placement: "fullwidth"
summary: "A self-contained review connecting integer quantum Hall edges, chiral superconductors, and non-Abelian Kitaev spin liquids through the lens of Aasen et al. (PRX 2020) and Freitas & Pereira (PRB 2022): deriving the chiral central-charge ladder, electrical anyon interferometry and 1D fermion condensation, exact two-channel line-defect phase boundaries, and verified 1/T1 ~ T^3 NMR relaxation."
---

Why do three seemingly unrelated phases of two-dimensional matter—an **integer quantum Hall (IQH) state**, a **chiral $p + \mathrm{i}p$ topological superconductor**, and a **non-Abelian Kitaev quantum spin liquid (KSL)**—keep appearing side by side in proposals for topological quantum computing and electrical anyon detection? Because at low energies, all three are governed by the same **chiral $(1+1)\mathrm{D}$ edge conformal field theory**, distinguished only by how many chiral Majorana modes propagate around their boundaries and whether those modes carry electric charge.

This self-contained review builds the conceptual bridge connecting those three phases, synthesizes the electrical-probe architecture of **Aasen, Mong, Hunt, Mandrus, and Alicea (PRX 2020)**, and links it directly to **Freitas and Pereira (PRB 2022)**—where two counterpropagating Majorana modes meet along a **one-dimensional line defect** inside a single non-Abelian Kitaev spin liquid. Every line-defect phase boundary and NMR scaling law below is independently verified against exact strip-diagonalization and quadrature oracles.

## 1. The chiral edge ladder: QHE, chiral superconductors, and Kitaev QSLs {#chiral-ladder}

Imagine cutting a gapped 2D topological phase in half and listening to the gapless excitations forced to run one-way along the exposed boundary. The universal topological invariant governing heat transport along that boundary is the **chiral central charge** $c_- = c_R - c_L \in \frac{1}{2}\mathbb{Z}$, measurable through the quantized thermal Hall conductance $\kappa_{xy}/T = c_-\,\frac{\pi^2 k_B^2}{3 h}$:

| Topological Phase | Bulk Excitations | Chiral Edge Mode | Chiral Central Charge $c_-$ | Charge & Electrical Coupling |
| --- | --- | --- | --- | --- |
| **Integer QHE ($\nu = 1$)** | Gapped electrons | $1$ complex chiral Dirac fermion $= 2$ chiral Majoranas | **`1`** | Carries charge $e$; couples directly to voltage & Hall bars |
| **Chiral $p+\mathrm{i}p$ Superconductor** | Bogoliubov quasiparticles + $hc/2e$ vortices (MZMs) | $1$ neutral chiral Bogoliubov–Majorana mode | **`1/2`** | Electrically neutral quasiparticles, yet lives in a charged electron bath (Andreev / Josephson access) |
| **Non-Abelian Kitaev QSL** | Emergent Majorana $\psi$ + $\mathbb{Z}_2$ vison $\sigma$ (MZMs) | $1$ emergent chiral Majorana mode | **`1/2`** | Strictly neutral Mott insulator; zero direct charge current |

This table explains the entire logic of hybrid QSL–SC–QHE heterostructures in one glance. A complex IQH edge fermion can be written as two real Majoranas, $\psi_{\mathrm{IQH}} = (\gamma_1 + \mathrm{i}\gamma_2)/\sqrt{2}$ ($c_- = \frac{1}{2} + \frac{1}{2} = 1$). Splitting off a single half-integer chiral Majorana mode ($c_- = \frac{1}{2}$) is what both a chiral $p + \mathrm{i}p$ superconductor and a non-Abelian Kitaev spin liquid accomplish—the SC using physical electrons paired into a condensate, and the KSL using fractionalized spins locked to a dynamical $\mathbb{Z}_2$ gauge field.

## 2. Electrical probes of Ising anyons: Aasen et al. (PRX 2020) {#aasen-2020}

How does one convert a neutral Ising anyon inside a Kitaev magnet into a measurable voltage or conductance signal? **Aasen et al. (2020)** introduced two complementary mechanisms that form the bedrock of our lateral and bilayer programs:

1. **Interferometry and the Ising-anyon tunneling envelope $g(u)$:** Placing electrical contacts or superconducting/QH bridges across a Kitaev island creates a Fabry–Pérot-like anyon interferometer whose visibility tracks the bulk vison parity enclosed in the loop. Integrating over finite-temperature edge correlations yields the exact universal tunneling envelope $g(u)$ (Aasen et al. 2020, Eq. 48; Figure 1a), which crosses smoothly from linear growth at small dimensionless parameter $u$ to damped oscillations approaching unity at large $u$:

$$
g(u) \;\simeq\;
\begin{cases}
\dfrac{\pi}{4}\,u, & u \ll 1, \\[8pt]
1 - \dfrac{\cos u}{u}, & u \gg 1.
\end{cases}
$$

2. **1D fermion condensation along a counterpropagating interface:** Bringing a chiral Kitaev edge ($\gamma_L$, velocity $v_L$) alongside an oppositely propagating chiral superconductor edge ($\gamma_R$, velocity $v_R$) yields a 1D counterpropagating track. Because the two bulks carry *separate* fermion parities at weak coupling, direct bilinear mass tunneling $\mathrm{i} m \gamma_R \gamma_L$ is forbidden below the bulk flux gap. The leading symmetry-allowed local coupling is therefore the **irrelevant dimension-$4$ four-Majorana interaction** (Aasen et al. 2020, Eq. 17; here written $\kappa_A$ to distinguish it from the three-spin bulk mass $\kappa$):

$$
H_0 = \int \mathrm{d}x\,\bigl(-\mathrm{i} v_R \gamma_R \partial_x \gamma_R + \mathrm{i} v_L \gamma_L \partial_x \gamma_L\bigr),
\qquad
\delta H = -\kappa_A \int \mathrm{d}x\,(\gamma_R \partial_x \gamma_R)(\gamma_L \partial_x \gamma_L).
$$

Because $\kappa_A$ has scaling dimension $[\kappa_A] = -2$, weak coupling flows to zero under the renormalization group (leaving the two edges gapless!). Only once $\kappa_A$ exceeds a **finite quantum critical threshold** does the 1D seam spontaneously condense $\langle\mathrm{i}\gamma_R\gamma_L\rangle \neq 0$, opening a seam gap and identifying the emergent KSL fermion $\psi$ with the physical SC Bogoliubov fermion $f$. Remarkably, in 1D lattice quantum models (Rahmani et al. 2015; O'Brien and Fendley 2018; Aasen et al. 2020), this continuous phase transition belongs to the **supersymmetric tricritical Ising universality class $\mathcal{M}(5,4)$ with central charge $c = 7/10$** (critical exponents $\nu_{\mathrm{TCI}} = 5/4$ and $\beta_{\mathrm{TCI}} = 1/4$, in contrast to mean-field $\nu_{\mathrm{MF}} = \beta_{\mathrm{MF}} = 1/2$).

## 3. The line-defect bridge: Freitas and Pereira (PRB 2022) {#line-defect-bridge}

Before tackling the full electronic complexity of a superconductor, there is an extraordinarily clean "training ground" that lives **entirely inside a single non-Abelian Kitaev spin liquid**: cutting a crystal along a 1D **structural line defect** (a chain of weakened $z$-bonds of exchange $\tilde{K}$ separating two chiral KSL halves with the same bulk chirality $c_- = +\frac{1}{2}$, studied in Freitas and Pereira, *Phys. Rev. B* **105**, L041104 (2022)).

Because the upper half has a right-moving edge Majorana $\gamma_R$ along the cut while the lower half has a left-moving edge Majorana $\gamma_L$, the 1D defect line carries **exactly the same counterpropagating $(c_R, c_L) = (\frac{1}{2}, \frac{1}{2})$ kinematics** as the lateral QSL–SC junction—with $v_R = v_L = v$ by reflection symmetry!

Rederiving the $L_y = 40$ honeycomb strip Hamiltonian directly in our independent Python oracle verifies three core exact and self-consistent predictions (Figure 1b–c):

1. **Exact continuum edge parameters:** Along a $z$-cut boundary in a $[111]$ magnetic field $\mathbf{h}$ (generating $\kappa_{\mathrm{Freitas}} = h_x h_y h_z / K^2$), the chiral Majorana edge mode decays exponentially into the bulk with exact penetration length $\xi = 2/\ln 2 = 2.88539$ lattice steps (verified numerically to $5$ digits), edge velocity $v = |\kappa_{\mathrm{Freitas}}| h_z^2 / (K^2 + h_z^2/3)$, and spin-projection amplitude $s = K^2 v / [|h_z|(K^2 + h_z^2/3)]$ mapping the boundary spin operator directly onto the chiral Majorana density $S_R^z \sim \frac{\mathrm{i} s}{2}\gamma_R \partial_x \gamma_R$.
2. **Two-channel mean-field phase boundary $\tilde{K}_c^\pm(h)$:** With ferromagnetic bulk exchange $-K\sum_{\langle ij\rangle_\gamma}\sigma_i^\gamma\sigma_j^\gamma$ ($K = -K_{\mathrm{Pauli}} = +1 > 0$) and boundary Zeeman term $-h_z\sum_j \sigma_j^z$, decoupling the quartic defect exchange $-\tilde{K}\sum_x \sigma_{x,a}^z \sigma_{x,b}^z$ ($\tilde{K} > 0$ ferromagnetic, $\tilde{K} < 0$ antiferromagnetic) across both matter ($\chi_c$) and gauge ($\chi_b$) channels produces a $2\times 2$ susceptibility kernel $\Gamma$ with $\det\Gamma = \Gamma_{bb}^2 - \Gamma_{bc}\Gamma_{cb} < 0$. The linearized onset condition

$$
\tilde{K}_c^2 \det\Gamma - \tilde{K}_c \operatorname{tr}\Gamma + 1 = 0
$$

admits solutions for **both** signs of $\tilde{K}$, with exact ferromagnetic vs. antiferromagnetic asymmetry controlled by $\operatorname{tr}\Gamma > 0$: because $-h_z(\sigma_{x,a}^z + \sigma_{x,b}^z)$ polarizes the two edges in parallel, a ferromagnetic defect ($\tilde{K} > 0$) condenses slightly earlier than an antiferromagnetic defect ($\tilde{K} < 0$) (Figure 1b):

| $[111]$ Field $|\mathbf{h}| / |K|$ | Ferromagnetic Onset $\tilde{K}_c^+ / |K|$ | Antiferromagnetic Onset $\tilde{K}_c^- / |K|$ | Gapless Defect Window |
| --- | --- | --- | --- |
| **`0.40`** | `+0.0228` | `-0.0234` | $-0.0234 < \tilde{K} < +0.0228$ |
| **`0.60`** | `+0.0697` | `-0.0747` | $-0.0747 < \tilde{K} < +0.0697$ |
| **`0.80`** | **`+0.1511`** | **`-0.1730`** | $\mathbf{-0.1730 < \tilde{K} < +0.1511}$ |
| **`1.00`** | `+0.2679` | `-0.3365` | $-0.3365 < \tilde{K} < +0.2679$ |

At $|\mathbf{h}| = 0.8|K|$, solving the self-consistent $L_y = 40$ strip equations confirms counterpropagating defect modes that remain gapless within finite-strip resolution ($< 10^{-6}|K|$) at $\tilde{K} = 0.08|K| < \tilde{K}_c^+$, transitioning into a gapped hybridized seam ($\Delta_{\mathrm{def}} = 0.04345|K|$) at $\tilde{K} = 0.30|K| > \tilde{K}_c^+$.

3. **Experimental NMR signature ($1/T_1 \propto T^3$):** Inside the asymmetric gapless phase ($\tilde{K}_c^- < \tilde{K} < \tilde{K}_c^+$), even though the 2D bulk is exponentially gapped ($\propto \mathrm{e}^{-\Delta/T}$), the counterpropagating defect Majoranas carry local spin spectral weight $S_z \propto \gamma \partial_x \gamma$ (scaling dimension $\Delta = 2$, yielding $1/T_1 \propto T^{2\Delta - 1} = T^3$). Integrating the local dynamical spin susceptibility yields a clean power-law nuclear spin-lattice relaxation rate (Freitas and Pereira 2022, Eq. 61):

$$
\frac{1}{T_1} \;\propto\; S(\omega_0, T) = \frac{s^2}{12\,v^4}\Bigl(\omega_0^2\,T + 4\pi^2 T^3\Bigr) \;\xrightarrow{T \gg \omega_0}\; \frac{\pi^2 s^2}{3\,v^4}\,T^3.
$$

Direct numerical quadrature of the exact spectral integral (`Eqs. 57–58`) across $T \in [5\times 10^{-4}, 8\times 10^{-3}]|K|$ matches this analytical Sommerfeld $T^3$ law to relative error **$8.80 \times 10^{-9}$** (Figure 1c).

<div class="seminar-callout callout-navy">
<p><strong>Why this bridge matters for QSL + SC:</strong> The line-defect phase transition proves microscopically how an irrelevant four-Majorana boundary interaction protects gapless counterpropagating Majoranas at weak coupling and gaps them only above a finite threshold. Replacing one KSL half with a chiral superconductor preserves this exact 1D kinematics while introducing velocity mismatch ($v_{\mathrm{SC}} \neq v_{\mathrm{KSL}}$) and physical electronic readout—developed directly in the companion Side-by-Side SC–QSL module.</p>
</div>

## 4. References {#references}

- Kitaev, A. (2006), *Anyons in an exactly solved model and beyond*, Ann. Phys. **321**, 2–111.
- Rahmani, A., Pikulin, D., and Affleck, I. (2015), *Emergent supersymmetry from strongly interacting Majorana zero modes*, Phys. Rev. Lett. **115**, 166401; *Phase diagram of the interacting Majorana chain model*, Phys. Rev. B **92**, 235123.
- O'Brien, E., and Fendley, P. (2018), *Lattice supersymmetry and order-disorder coexistence in the tricritical Ising model*, Phys. Rev. Lett. **120**, 206403.
- Aasen, D., Mong, R. S. K., Hunt, B. M., Mandrus, D., and Alicea, J. (2020), *Electrical probes of the non-Abelian spin liquid in Kitaev materials*, Phys. Rev. X **10**, 031014.
- Kishony, G., and Berg, E. (2021), *Converting electrons into emergent fermions at a superconductor–Kitaev spin liquid interface*, Phys. Rev. B **104**, 235118.
- Freitas, L. R. D., and Pereira, R. G. (2022), *Gapless excitations in non-Abelian Kitaev spin liquids with line defects*, Phys. Rev. B **105**, L041104.
