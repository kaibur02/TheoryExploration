# P4-G2: Quantised 4-Form Fluxes, Radiative Stability, and Phase-Space Holonomy in Local Vacuum-Energy Sequestering

**Date:** 2026-12-07 (Australia/Perth) | **Base commit:** `cc6cb6c`  
**Verification:** [`G2_verify.py`](G2_verify.py), saved stdout [`G2_verify_output.txt`](G2_verify_output.txt), machine-readable results [`G2_verify_results.json`](G2_verify_results.json).  
**Conventions:** $\hbar = c = 1$, metric signature $(-,+,+,+)$, reduced Planck mass $M_{\mathrm{Pl}}^2 = (8\pi G_N)^{-1}$ ($M_{\mathrm{Pl}} \approx 2.4353 \times 10^{18}\,\mathrm{GeV}$), observed vacuum energy density $\rho_{\Lambda,\mathrm{obs}} \approx 2.5 \times 10^{-47}\,\mathrm{GeV}^4$. To distinguish mass-dimension-4 energy densities from mass-dimension-2 geometric curvature (matching Track G), we write $\rho_b(x)$ for the bare cosmological constant denoted $\Lambda(x)$ in `1505.01492` Eq. (7), $\kappa_{\mathrm{ren}}^2 = \kappa^2 + \Delta\kappa_{\mathrm{loop}}^2 = (8\pi G_{\mathrm{ren}})^{-1}$, $T^\mu{}_\nu = -V_{\mathrm{vac}}\delta^\mu{}_\nu + \tau^\mu{}_\nu$ with $\bar\tau \equiv \frac{1}{4}\langle \tau^\alpha{}_\alpha\rangle$, residual vacuum energy density $\Delta\Lambda \equiv \frac{1}{4}\kappa_{\mathrm{ren}}^2\langle R\rangle = \rho_b + V_{\mathrm{vac}} - \bar\tau$ (mass dimension 4), and geometric cosmological constant $\Lambda_{\mathrm{eff}} \equiv \frac{1}{4}\langle R\rangle = \Delta\Lambda/\kappa_{\mathrm{ren}}^2$ (mass dimension 2; on pure $\mathrm{dS}_4$, $R = 4\Lambda_{\mathrm{eff}} = 12/\ell^2$, $\mathrm{Vol}(S^4) = 24\pi^2/\Lambda_{\mathrm{eff}}^2$, $S_{\mathrm{dS}} = 24\pi^2\kappa_{\mathrm{ren}}^2/\Lambda_{\mathrm{eff}}$). Dimensionless arguments are $x \equiv \rho_b/\mu^4$ and $y \equiv \kappa^2/M_{\mathrm{Pl}}^2$.  
**Referee status (P4-G2R / P4-G2F, 2026-12-07)** [G2R](../../audit/G2R_review.md) reviewed the original G2 draft. G2F (base `36ff0af`) applies the theorem, scope and verifier fixes. Equation numbering follows the versions checked in G2R, including `2309.07223` v3. See the manager-ready E-58 update at the end.<br>
**Claim labels (per `AGENTS.md`):** **[ESTABLISHED]** (verified primary arXiv/DOI source checked directly via API and primary TeX on 2026-12-07), **[DERIVED HERE]** (derived here with computed checks in `G2_verify.py`), **[CONJECTURE]**.

---

## Executive Summary

**E-58 is partly addressed and stays open.** **[ESTABLISHED]** Local sequestering fixes the 3-form data (Dirichlet) and varies the rigid scalars (Neumann). Bousso–Polchinski distinguish closed-manifold flux quantisation from dual-momentum quantisation. Kaloper gives the change of variables and the quantised-flux discretuum, including an axion route with one vacuum-energy-scanning flux and an incommensurate nonperturbative period. [D'Amico et al. §4](https://arxiv.org/abs/1705.08950), [Svesko–Zahariade Eq. (3.14)](https://arxiv.org/abs/1812.11625), [Bousso–Polchinski §2.2](https://arxiv.org/abs/hep-th/0004134), [Kaloper Eq. (2), §3](https://arxiv.org/abs/1806.03308).

1. **T1 — Sharp conjugate conditions. [DERIVED HERE]** Simultaneously prescribing a momentum eigenvalue and a closed-manifold flux integer gives at most a countable set of compatible vacuum energies in the formal real-$S^4$ proxy. The Euclidean reality and contour needed to interpret it as a quantised saddle remain open.
2. **T2 — Lattice resolution.** The fixed-$n_i$ unit response is a tautology in the Legendre-dual boundary problem. **[DERIVED HERE]** With $n$ free, a continuum target bracketed by neighbouring lattice levels can be tracked within the local step $\Delta\rho_b$. Assuming the magnetic WGC applies to the locally normalised charge on the quadratic-dominated branch, the lower bound at $M_{\rm UV}=\mu=1\,\mathrm{TeV}$ is $10^{43.22}\rho_{\Lambda,\rm obs}$ (KW v3 Eq. 40) or $10^{42.52}\rho_{\Lambda,\rm obs}$ (Eq. 15). **[CONJECTURE]** The compact-$U(1)$ Dirichlet amplitude realises lattice-resolved sequestering. The verifier checks the free-$n$ response in a toy model. [Kaloper–Westphal v3 Eqs. (15), (40)](https://arxiv.org/abs/2309.07223v3).
3. **T3 — Stability over the reachable range.** **[ESTABLISHED]** With continuous Dirichlet fluxes, the KPSZ residual scales as $1/\sigma'$ at fixed $\kappa^2_{\rm ren}$ and fixed flux ratio. **[DERIVED HERE]** Its finite-shift amplification is controlled by $\sup\sigma'/\inf\sigma'$ on the actual branch image for $|V_{\rm vac}|\lesssim M_{\rm UV}^4$. The Gauss–Bonnet analogue takes the square root of this ratio. Global two-sided bounds on $\sigma'$ bound all roots. The global continuous-branch result also uses the stated sufficient uniqueness hypothesis. Large-$|v|$ blow-ups of the exponential and bounded examples start at $|V_{\rm vac}-\bar\tau|\gtrsim10^2\mu^4$ for the chosen hierarchy, outside KPSZ's $M_{\rm UV}\simeq\mu$. [KPSZ Eq. (9) and accompanying discussion](https://arxiv.org/abs/1505.01492).
4. **T4 — Coupled response in the formal $S^4$ proxy. [DERIVED HERE]** The $1/\Lambda_{\rm eff}$ sensitivity is confined to the near-linear $\hat\sigma$ regime, $|\hat\sigma''/\hat\sigma'|\lesssim\Delta\Lambda/\mu^4$ for order-one remaining ratios, with the asymptotic limit deep inside that regime. The illustrative hierarchy is $10^{-122}$. **[ESTABLISHED]** KPSZ describe generic order-one variations for smooth couplings. The Gauss–Bonnet action fixes $M_{\rm Pl}^2$ by construction. [KPSZ discussion following Eq. (11)](https://arxiv.org/abs/1505.01492), [Kaloper–Padilla Eq. (8)](https://arxiv.org/abs/1606.04958).
5. **T5 — SOUND-BUT-KNOWN. [DERIVED HERE]** The rectangular integrals restate E-55 / P4-T1 Theorem 5's non-closure via Stokes on the assumed reduced chart. **[ESTABLISHED]** The Gauss–Bonnet Wald entropy follows from Jacobson–Myers. **[CONJECTURE]** A physical membrane-cycle or Killing-energy-defect interpretation. [Jacobson–Myers](https://arxiv.org/abs/hep-th/9305016).

Radiative stability of the projected quantum measure, spectra and matter algebra remains **[CONJECTURE]** (E-55–E-57).

---

## 1. Actions, Field Equations, Graviton Loops, and $S^4$ Identities

### 1.1 Local Jordan-frame sequestering (`1505.01492` Eq. 7) and graviton loops (`1606.04958`)

**[ESTABLISHED]** Kaloper, Padilla, Stefanyszyn & Zahariade (`1505.01492` Eq. (7)) formulate manifestly local vacuum-energy sequestering in Jordan frame with action
$$S_{\mathrm{KPSZ}} = \int_{\mathcal{M}}\left[\left(\frac{\kappa^2(x)}{2}R - \rho_b(x) - \mathcal{L}_m(g^{\mu\nu},\Phi)\right)\boldsymbol{\epsilon} + \sigma\!\left(\frac{\rho_b(x)}{\mu^4}\right)F_4 + \hat\sigma\!\left(\frac{\kappa^2(x)}{M_{\mathrm{Pl}}^2}\right)\hat F_4\right], \tag{1.1}$$
where $F_4 = dA_3$, $\hat F_4 = d\hat A_3$, $\boldsymbol{\epsilon} = \sqrt{-g}\,d^4x$, and $\sigma, \hat\sigma$ are smooth. KPSZ require nonlinearity to allow arbitrary flux data (`1505.01492` footnote 4; `1604.04000` footnote 1). Varying $A_3, \hat A_3, \rho_b, \kappa^2, g_{\mu\nu}$ on the non-degenerate branch ($\sigma' \neq 0, \hat\sigma' \neq 0$) gives `1505.01492` Eq. (8):
$$d\rho_b = 0, \qquad d\kappa^2 = 0, \qquad \frac{\sigma'(x)}{\mu^4}F_4 = \boldsymbol{\epsilon}, \qquad \frac{\hat\sigma'(y)}{M_{\mathrm{Pl}}^2}\hat F_4 = -\frac{1}{2}R\,\boldsymbol{\epsilon}, \qquad \kappa^2 G^\mu{}_\nu = T^\mu{}_\nu - \rho_b\delta^\mu{}_\nu. \tag{1.2}$$
Including matter-loop renormalization of the Planck scale $\kappa_{\mathrm{ren}}^2 = \kappa^2 + \Delta\kappa_{\mathrm{loop}}^2$ (with $\Delta\kappa_{\mathrm{loop}}^2$ independent of $\kappa^2$, `1505.01492` Eq. (11)) and splitting $T^\mu{}_\nu = -V_{\mathrm{vac}}\delta^\mu{}_\nu + \tau^\mu{}_\nu$, integrating **(1.2)** over $\mathcal{M}$ with 4-volume $\Omega_4 \equiv \int_{\mathcal{M}}\boldsymbol{\epsilon}$ and fluxes $\Phi_1 \equiv \int_{\mathcal{M}} F_4$, $\Phi_2 \equiv \int_{\mathcal{M}}\hat F_4$ yields (`1505.01492` Eq. (9); verified by direct symbolic variation in `G2_verify.py` §1):
$$\Omega_4 = \frac{\sigma'(x)}{\mu^4}\Phi_1, \qquad \Omega_4\langle R\rangle = -\frac{2\hat\sigma'(y)}{M_{\mathrm{Pl}}^2}\Phi_2, \tag{1.3}$$
$$\rho_b + V_{\mathrm{vac}} = \bar\tau + \Delta\Lambda, \qquad \Delta\Lambda \equiv \frac{1}{4}\kappa_{\mathrm{ren}}^2\langle R\rangle = -\frac{\mu^4}{2}\,\frac{\kappa_{\mathrm{ren}}^2\,\hat\sigma'(y)}{M_{\mathrm{Pl}}^2\,\sigma'(x)}\,\frac{\Phi_2}{\Phi_1}. \tag{1.4}$$

**[ESTABLISHED]** As stated in `1505.01492` footnote 1 and derived explicitly in Kaloper & Padilla (`1606.04958` Eqs. (5)–(7)), loops containing internal graviton lines generate $\kappa^2$-dependent vacuum energy $V_{\mathrm{vac}}(\kappa^2) = a_0 M^4 + a_1 M^6/\kappa^2 + a_2 M^8/\kappa^4 + \cdots$, which modifies the $\kappa^2$ equation of motion and does *not* cancel: direct variation (`G2_verify.py` §1) recovers `1606.04958` Eq. (7) identically,
$$\rho_{\mathrm{eff}}^{\mathrm{grav}} = \Delta\Lambda - \frac{1}{2}a_1\frac{M^6}{\kappa^2} - a_2\frac{M^8}{\kappa^4} - \cdots \tag{1.5}$$
To sequester graviton loops as well, `1606.04958` Eq. (8) replaces $\frac{\kappa^2(x)}{2}R$ by fixed $\frac{M_{\mathrm{Pl}}^2}{2}R + \theta(x)R_{\mathrm{GB}}$ with $R_{\mathrm{GB}} = R_{\mu\nu\alpha\beta}^2 - 4R_{\mu\nu}^2 + R^2$:
$$S_{\mathrm{GB}} = \int_{\mathcal{M}}\left[\left(\frac{M_{\mathrm{Pl}}^2}{2}R + \theta(x)R_{\mathrm{GB}} - \rho_b(x) - \mathcal{L}_m\right)\boldsymbol{\epsilon} + \sigma\!\left(\frac{\rho_b(x)}{\mu^4}\right)F_4 + \hat\sigma(\theta(x))\hat F_4\right]. \tag{1.6}$$
Its integrated constraints (`1606.04958` Eqs. (10), (12), (13)) are $\Omega_4 = \frac{\sigma'(x)}{\mu^4}\Phi_1$, $\hat\sigma'(\theta)\Phi_2 = -\int_{\mathcal{M}} R_{\mathrm{GB}}\,\boldsymbol{\epsilon}$, and in vacuum ($\tau^\mu{}_\nu = 0$, $W_{\mu\nu\alpha\beta} = 0$, where $R_{\mathrm{GB}} = \frac{1}{6}R^2$):
$$(\Delta\Lambda)^2 = \frac{3 M_{\mathrm{Pl}}^4}{8}\langle R_{\mathrm{GB}}\rangle = -\frac{3}{8} M_{\mathrm{Pl}}^4 \mu^4 \frac{\hat\sigma'(\theta)}{\sigma'(x)}\frac{\Phi_2}{\Phi_1}. \tag{1.7}$$

### 1.2 Exact consistency relations in the formal compact-$S^4$ proxy **[DERIVED HERE]**

As a formal proxy, insert the geometry of a round 4-sphere into the Lorentzian integrated relations. On a round 4-sphere $S^4$ of radius $\ell$ ($\Lambda_{\mathrm{eff}} = 3/\ell^2$, $R = 12/\ell^2$, $\Omega_4 = \mathrm{Vol}(S^4) = \frac{8\pi^2}{3}\ell^4 = \frac{24\pi^2}{\Lambda_{\mathrm{eff}}^2}$, $R_{\mathrm{GB}} = 24/\ell^4$), $\Omega_4$ and $\langle R\rangle$ are *not* independent: $\Omega_4\langle R\rangle^2 = 384\pi^2$ and $\int_{S^4} R_{\mathrm{GB}}\boldsymbol{\epsilon} = 64\pi^2 = 32\pi^2\chi(S^4)$ (`G2_verify.py` §1). Consequently:
1. **In `1505.01492` on $S^4$**, **(1.3)** reduces to the two coupled equations
   $$\Lambda_{\mathrm{eff}}^2\,\sigma'(x) = \frac{24\pi^2\mu^4}{\Phi_1}, \qquad \Lambda_{\mathrm{eff}}\,\hat\sigma'(y) = -\frac{48\pi^2 M_{\mathrm{Pl}}^2}{\Phi_2}, \tag{1.8}$$
   Eliminating the curvature scale removes dependence on $\ell$ and $\kappa_{\mathrm{ren}}^2$, yielding the exact $S^4$ consistency identity
   $$\frac{\big(\hat\sigma'(y)\big)^2}{\sigma'(x)}\,\frac{\Phi_2^2}{\Phi_1} = 96\pi^2\frac{M_{\mathrm{Pl}}^4}{\mu^4}. \tag{1.9}$$
   This makes `1505.01492` footnote 4 sharp: if both $\sigma$ and $\hat\sigma$ are linear ($\sigma', \hat\sigma'$ constant), **(1.9)** constrains the flux ratio $\Phi_2^2/\Phi_1$ directly, admitting **zero** solutions for generic discrete $(\Phi_1, \Phi_2)$.
2. **In `1606.04958` on $S^4$**, the Gauss–Bonnet constraint is purely topological:
   $$\hat\sigma'(\theta)\,\Phi_2 = -64\pi^2, \qquad (\Delta\Lambda)^2 = \frac{24\pi^2 M_{\mathrm{Pl}}^4 \mu^4}{\sigma'(x)\,\Phi_1} \quad (\Lambda_{\mathrm{eff}} > 0\text{ on } S^4),\qquad \Lambda_{\mathrm{eff}} = \sqrt{\frac{24\pi^2\mu^4}{\sigma'(x)\,\Phi_1}}. \tag{1.10}$$
   Notably, $\theta$ decouples completely from $V_{\mathrm{vac}}$ on $S^4$, on a non-degenerate branch. The squared constraint by itself leaves the sign of $\Delta\Lambda$ unfixed. The round positive-curvature proxy uses the positive sign.

---

## 2. Derivation of the Two 4-Form Quantisation Schemes from Primary Sources

### 2.1 Canonical structure, boundary conditions, and Dirac reciprocity

**[ESTABLISHED]** From the Hamiltonian analyses of Bufalo–Klusoň–Oksanen (`1606.01282`), Svesko–Zahariade (`1812.11625` Eq. (3.14)), and Track G Eq. (G.4), the 3-form zero modes on a spatial slice $\Sigma$ and their canonically conjugate momenta in **(1.1)** are
$$T_1(\Sigma) = \int_\Sigma A_3, \quad p_1 = \sigma\!\left(\frac{\rho_b}{\mu^4}\right), \qquad T_2(\Sigma) = \int_\Sigma \hat A_3, \quad p_2 = \hat\sigma\!\left(\frac{\kappa^2}{M_{\mathrm{Pl}}^2}\right), \qquad \{T_i, p_j\} = \delta_{ij}. \tag{2.1}$$
In the conventions of **(1.1)** where $\sigma, \hat\sigma$ are dimensionless, $[p_i] = [T_i] = [\Phi_i] = 0$. Coupling the 3-forms to charged $(2+1)$-dimensional membranes $\mathcal{W}_i$ with elementary dimensionless charges $q_i > 0$ and tensions $\mathcal{T}_i > 0$ (`2202.06977` Eq. (7); `2305.02349` Eq. (28); `hep-th/0004134` Eq. (2.7)),
$$S_{\mathrm{mem}} = -\sum_{i=1,2}\left(\mathcal{T}_i\int_{\mathcal{W}_i} d^3\xi\sqrt{-\gamma_i} + q_i\int_{\mathcal{W}_i} A_3^{(i)}\right), \tag{2.2}$$
motivates two quantisation conditions distinguished in the literature (**[ESTABLISHED]** in Bousso–Polchinski `hep-th/0004134` §2.2 Eqs. (2.6)–(2.16) and Kaloper `2202.06977`, `2305.02349`, `2309.07223`; applied to **(1.1)** here):

- **Scheme A — Quantised conjugate momenta (dual 0-form fluxes):**
  Integrating $\int p_i\,dA_3^{(i)} = \int d(p_i A_3^{(i)}) - \int dp_i \wedge A_3^{(i)}$ and varying $A_3^{(i)}$ yields the local Gauss-law jump across each membrane wall, $dp_i = -q_i\,\delta_1(\mathcal{W}_i)$, so $p_i$ changes across walls in integer multiples of $q_i$:
  $$p_1 = \sigma\!\left(\frac{\rho_b}{\mu^4}\right) = p_{1,0} + n_1 q_1, \qquad p_2 = \hat\sigma\!\left(\frac{\kappa^2}{M_{\mathrm{Pl}}^2}\right) = p_{2,0} + n_2 q_2, \qquad n_1, n_2 \in \mathbb{Z}. \tag{2.3}$$
  Equivalently, in canonical quantisation of a compact $U(1)$ 3-form where large 2-form gauge transformations identify $T_i \sim T_i + \tilde q_i$ with $\tilde q_i = 2\pi/q_i$ and Bloch/$\theta$-angle $\theta_i \in [0, 2\pi)$, the eigenvalues of $\hat p_i = -i\partial/\partial T_i$ are $p_i = (2\pi n_i + \theta_i)/\tilde q_i = n_i q_i + p_{i,0}$ with $p_{i,0} = \theta_i q_i/(2\pi) \in [0, q_i)$. In the Euclidean variational principle with membranes, fixing $p_i$ in each bulk patch requires adding the Duncan–Jensen boundary term (`hep-th/0004134` Eq. (2.3); `2305.02349` Eq. (17)), i.e. **Neumann** boundary conditions on $A_3^{(i)}$ (**Dirichlet** on $p_i$).

- **Scheme B — Quantised integrated 4-form fluxes (Dirac instanton condition):**
  On any closed Euclidean 4-manifold $X$ (such as $S^4$), a closed membrane worldvolume $\mathcal{W}_i = \partial\mathcal{D}_4^+ = -\partial\mathcal{D}_4^-$ divides $X = \mathcal{D}_4^+ \cup \mathcal{D}_4^-$. Single-valuedness of the membrane amplitude $\exp(-i q_i \int_{\mathcal{W}_i} A_3^{(i)}) = \exp(-i q_i \int_{\mathcal{D}_4^+} F_4^{(i)}) = \exp(+i q_i \int_{\mathcal{D}_4^-} F_4^{(i)})$ requires (`hep-th/0004134` Eq. (2.6) **[ESTABLISHED]**)
  $$\Phi_1 = \int_X F_4 = m_1 \tilde q_1, \qquad \Phi_2 = \int_X \hat F_4 = m_2 \tilde q_2, \qquad \tilde q_i \equiv \frac{2\pi}{q_i}, \qquad m_1, m_2 \in \mathbb{Z}. \tag{2.4}$$
  With Dirac reciprocity $\tilde q_i = 2\pi/q_i$, shifting $p_i \to p_i + n_i q_i$ shifts the topological phase $p_i\Phi_i$ by $2\pi n_i m_i \in 2\pi\mathbb{Z}$, leaving $e^{i p_i \Phi_i}$ invariant (`G2_verify.py` §2). **[ESTABLISHED]** The local sequestering variational principle fixes 3-form boundary data (Dirichlet) and leaves $(\rho_b,\kappa^2)$ free (Neumann). On a region with boundary, fixed endpoint holonomies up to large gauge transformations give an integrated flux displacement modulo $\tilde q_i$. Equation **(2.4)** concerns the period on a closed 4-manifold. [D'Amico et al. §4](https://arxiv.org/abs/1705.08950), [Svesko–Zahariade Eq. (3.14) and final boundary conditions](https://arxiv.org/abs/1812.11625).

### 2.2 Quantisation and the choice of boundary data

**[ESTABLISHED]** Bousso–Polchinski distinguish Dirac quantisation of the integrated closed-manifold flux (Eq. 2.6) from the additional quantisation of the dual scalar flux (Eqs. 2.9, 2.11). The latter has a higher-dimensional flux origin in their string/M-theory examples. Fixing a momentum eigenvalue requires the Legendre-dual boundary term. Local sequestering fixes the 3-form data and determines the rigid scalars by the global equations. D'Amico et al. seek topological 4-forms without membrane sources in a string embedding. Connecting that observation specifically to quantisation of the conjugate momentum is **[CONJECTURE]**. [Bousso–Polchinski §2.2 and Eq. (2.3)](https://arxiv.org/abs/hep-th/0004134), [D'Amico et al. §4](https://arxiv.org/abs/1705.08950).

**[ESTABLISHED]** Kaloper's axion/monodromy realisation uses $m\phi=\sigma(\rho_b/\mu^4)$, $M\hat\phi=\hat\sigma(\kappa^2/M_{\rm Pl}^2)$ in Eq. (2). Charged membranes quantise the dual flux $Q=Nq$. A continuous axion mixes with it and obeys the discrete gauge shift $Q\to Q+q,\ \phi\to\phi-q/m$ of Eq. (9). Monodromies alone give a continuum in his effective discussion. The incommensurate nonperturbative axion period gives a discretuum with arbitrarily small vacuum energies using one vacuum-energy-scanning flux. Bufalo–Klusoň–Oksanen integrate over the cosmological and gravitational constants in a superposition of sectors. Their integrals motivate summing over sectors if the corresponding momenta are discretised. The compact lattice sum dynamics is a separate **[CONJECTURE]** here. [Kaloper Eq. (2), Eq. (9) and §3](https://arxiv.org/abs/1806.03308), [Bufalo–Klusoň–Oksanen abstract](https://arxiv.org/abs/1606.01282).

### 2.3 Theorem 1 — Compatibility of two sharp conjugate conditions in the formal $S^4$ proxy **[DERIVED HERE]**

Apply both sharp conditions **(2.3)** and **(2.4)** to the real flux variables in **(1.8)**, with fixed $p_{i,0},q_i,\Delta\kappa^2_{\rm loop}$, invertible couplings and nonzero first derivatives. For a momentum pair $(n_1,n_2)$ with $\rho_b(n_1)+V_{\rm vac}>0$ and $\kappa_{\rm ren}^2(n_2)>0$, the KPSZ proxy fixes
$$\Phi_1 = \frac{24\pi^2\mu^4\kappa_{\mathrm{ren}}^4(n_2)}{\sigma'(x_{n_1})\big(\rho_b(n_1) + V_{\mathrm{vac}}\big)^2}, \qquad \Phi_2 = -\frac{48\pi^2 M_{\mathrm{Pl}}^2\kappa_{\mathrm{ren}}^2(n_2)}{\hat\sigma'(y_{n_2})\big(\rho_b(n_1) + V_{\mathrm{vac}}\big)}. \tag{2.5}$$
For each integer quadruple, requiring $\Phi_i=m_i\tilde q_i$ gives two conditions on the one continuous unknown $V_{\rm vac}$. Each nonzero $\Phi_1$ fixes at most one value on the positive-curvature branch. The union over $\mathbb Z^4$ is at most countable and has Lebesgue measure zero. In the GB proxy the first flux gives the same counting argument with fixed $M_{\rm Pl}^2$. The second imposes $\hat\sigma'(\theta(n_2))m_2\tilde q_2=-64\pi^2$. The verifier derives **(2.5)** from the integrated equations and illustrates incompatibility at one vacuum energy. The countability argument is analytic. This is the classical compatibility problem for sharp conjugate data. The Dirichlet amplitude can sum over momentum eigenvalues.

**[CONJECTURE] Euclidean reality.** Wick rotation of the first-order $\sigma F_4$ coupling can put an explicit $i$ in the Euclidean action. With real $\rho_b$ this leads to an imaginary stationary flux on the corresponding contour. A physical continuation must specify the real or dual variable, contour and boundary term before imposing a real lattice of flux periods. Equations **(1.8)**–**(1.10)**, T1 and T4 use $S^4$ as a geometric proxy for finite $\Omega_4,\langle R\rangle$. Physical Euclidean flux quantisation remains open. [Bousso–Polchinski Eq. (2.3)](https://arxiv.org/abs/hep-th/0004134), [Kaloper Eq. (30)](https://arxiv.org/abs/2305.02349).

---

## 3. Quantised conjugate momenta, lattice resolution and conditional WGC bounds

### 3.1 Theorem 2 — Fixed-$n$ identity and free-$n$ lattice resolution

1. **Fixed momentum (tautology).** **[ESTABLISHED]** Fixing $p_i$ uses the Legendre-dual variational principle. With $n_i$ held fixed in **(2.3)**, $\rho_b$ is constant. At fixed $\bar\tau$, **(1.4)** gives
   $$\left.\frac{\partial\Delta\Lambda}{\partial V_{\mathrm{vac}}}\right|_{n_1,n_2}=1. \tag{3.1}$$
   The identity describes a frozen sector in which the sequestering counterterm cannot adjust. [D'Amico et al. §4](https://arxiv.org/abs/1705.08950), [Svesko–Zahariade Eq. (3.14)](https://arxiv.org/abs/1812.11625).
2. **Change of variables and discretuum. [ESTABLISHED]** Kaloper's change of variables in Eq. (2) gives $V_1(p_1)=\mu^4\sigma^{-1}(p_1)$ and $V_2(p_2)=M_{\rm Pl}^2\hat\sigma^{-1}(p_2)$. Including membranes and the appropriate boundary term gives
   $$S = \int_{\mathcal{M}}\left[\left(\frac{V_2(p_2)}{2}R - V_1(p_1) - \mathcal{L}_m\right)\boldsymbol{\epsilon} + p_1\,dA_3 + p_2\,d\hat A_3\right] + S_{\mathrm{mem}} + S_{\mathrm{bdy}}. \tag{3.2}$$
   This is of the same form as the cited magnetic-dual actions. Here $p_1$ scans $\rho_b$ and $p_2$ scans the Einstein coupling. Kaloper treats the quantised-flux discretuum in §3. [Kaloper Eq. (2) and §3](https://arxiv.org/abs/1806.03308), [Kaloper Eqs. (22), (28)](https://arxiv.org/abs/2305.02349), [Kaloper Eqs. (7), (9)](https://arxiv.org/abs/2202.06977).

   **[DERIVED HERE]** If a continuum target $\rho_{b,*}$ is bracketed by adjacent levels of a monotone branch, either endpoint has an error of at most the full local step. The nearer endpoint in $\rho_b$ has a worst-case error of half the step. At the same $V_{\rm vac}$ and $\bar\tau$, this is also the error in the trace residual. Equation **(3.3)** and the toy calculation in verifier §3 give the resolution:
   $$\Delta\rho_b(n_1) \equiv |V_1(p_1+q_1)-V_1(p_1)| = \frac{\mu^4 q_1}{|\sigma'(x)|}+O(q_1^2). \tag{3.3}$$
   **[CONJECTURE]** In a momentum-diagonal approximation, the compact $U(1)$ Dirichlet kernel is
   $$\langle T_f|\mathcal U|T_i\rangle \sim \sum_{n\in\mathbb Z} e^{ip_n(T_f-T_i)}\,W(p_n),\qquad p_n=p_0+nq.$$
   The weight $W$ includes the remaining fields and measure. Poisson summation gives continuum integrals with displacements $T_f-T_i+2\pi k/q$, $k\in\mathbb Z$. For a weight with the bulk phase in **(3.2)**, stationarity of the zero image with respect to $p_i$ gives the fixed-flux equation, for example $F_4=V_1'(p_1)\boldsymbol{\epsilon}$. Dominance of this image and lattice-resolved adjustment require control of the measure, other images and transitions between momenta. Verifier §3 checks a local example at fixed flux ratio, using $\sigma=x+\tfrac12\tanh x$ and selecting a neighbour by minimising the flux-equation mismatch over candidate momenta at each shift. The quantum amplitude and physical sector selection remain open.

3. **Local matching through second order in $\delta p_1$. [DERIVED HERE]** Inverse differentiation gives
   $$V_1'(p_1) = \frac{\mu^4}{\sigma'(x)}, \qquad V_1''(p_1) = -\frac{\mu^4\sigma''(x)}{\big(\sigma'(x)\big)^3}. \tag{3.4}$$
   A positive local quadratic coefficient requires
   $$\frac{\sigma''(x)}{\sigma'(x)} < 0 \qquad (\text{convex branch } V_1''(p_1) > 0). \tag{3.5}$$
   At the expansion point take $Z_{\rm eff}=1/V_1''=|\sigma'|^3/(\mu^4|\sigma''|)$, $\lambda=\delta p_1/(2\sqrt{Z_{\rm eff}})$, $\mathcal Q_1^{\rm phys}=q_1/\sqrt{Z_{\rm eff}}$ and $\Delta\lambda=\mathcal Q_1^{\rm phys}/2$. The expansion is $V_1(p_*)+b\lambda+2\lambda^2+O(\delta p_1^3)$, with $|b|=2\mu^2\sqrt{|\sigma'/\sigma''|}$. This matches the local linear-plus-quadratic form of KW through second order after orienting $\lambda$ and rescaling the corresponding 3-form by $\sqrt{Z_{\rm eff}}$. The leading step, or the step using the midpoint slope of the quadratic truncation with the expansion point at that midpoint, is
   $$\Delta\rho_b^{(1)}(x) = \tfrac12|b|\mathcal Q_1^{\mathrm{phys}} = \mu^2\sqrt{\frac{|\sigma'(x)|}{|\sigma''(x)|}}\,\mathcal Q_1^{\mathrm{phys}}(x). \tag{3.6}$$
   The order-$q_1^2$ correction to the signed forward step at a lattice site is $V_1''q_1^2/2$. With the leading step in the KW junction slope and $\gamma_{\rm WGC}=M_{\rm Pl}\mathcal Q_1^{\rm phys}/\mathcal T_1$,
   $$|q_{\mathrm{KW}}| = \frac{4 M_{\mathrm{Pl}}^2 \Delta\rho_b^{(1)}}{3\mathcal T_1^2} = \frac{4}{3}\,\gamma_{\mathrm{WGC}}^2\,\frac{\mu^2}{\mathcal Q_1^{\mathrm{phys}}}\sqrt{\frac{|\sigma'(x)|}{|\sigma''(x)|}}. \tag{3.7}$$
   [Kaloper–Westphal v3 Eqs. (18), (20)–(21), (25)–(26), (43)–(44)](https://arxiv.org/abs/2309.07223v3).

### 3.2 Representative $(\sigma, \hat\sigma)$ spectra and conditional magnetic-WGC step bounds

**[ESTABLISHED]** Kaloper–Westphal v3 state the 4D membrane electric and magnetic WGC inequalities in two normalisations.
- Exact-$G_N$ form (`2309.07223` Eqs. (14)–(15), citing `hep-th/0601001` and `1512.03768`):
  $$\frac{\mathcal{Q}}{\mathcal{T}} \ge \sqrt{G_N} = \frac{1}{\sqrt{8\pi}\,M_{\mathrm{Pl}}}, \qquad M_{\mathrm{UV}} \le \frac{\mathcal{Q}^{1/3}}{G_N^{1/6}} \iff \mathcal{Q} \ge \frac{M_{\mathrm{UV}}^3}{\sqrt{8\pi}\,M_{\mathrm{Pl}}}. \tag{3.8a}$$
- Planck-normalized form used in `2309.07223` §4 Eqs. (39)–(40) (dropping $\sqrt{8\pi} \approx 5.01$):
  $$M_{\mathrm{Pl}}\frac{\mathcal{Q}}{\mathcal{T}} \ge 1, \qquad \mathcal{Q} M_{\mathrm{Pl}} \ge M_{\mathrm{UV}}^3. \tag{3.8b}$$

**Conditional WGC step-size bound [DERIVED HERE].** Assume (i) Scheme A quantisation **(2.3)**, (ii) use of the quadratic-dominated flux branch, convexity **(3.5)** and control of higher Taylor terms over one step, with $\Delta x \equiv q_1/|\sigma'| \ll |\sigma'/\sigma''|$, i.e. $(\mathcal{Q}_1^{\mathrm{phys}}/\mu^2)\sqrt{|\sigma''/\sigma'|} \ll 1$, and (iii) that the magnetic WGC **(3.8)** applies to the locally canonically normalized charge $\mathcal{Q}_1^{\mathrm{phys}}(x)$. Substituting **(3.8)** into **(3.6)** yields a lower bound at leading order in the step.
$$\Delta\rho_b^{(1)}(x) \ge \frac{\mu^2 M_{\mathrm{UV}}^3}{M_{\mathrm{Pl}}}\sqrt{\frac{|\sigma'(x)|}{|\sigma''(x)|}} \quad \text{[Eq. (40)]}, \qquad \Delta\rho_b^{(1)}(x) \ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{8\pi}\,M_{\mathrm{Pl}}}\sqrt{\frac{|\sigma'(x)|}{|\sigma''(x)|}} \quad \text{[Eq. (15)]}. \tag{3.9}$$

Evaluating **(3.3)**–**(3.9)** across all representative nonlinear couplings (`G2_verify.py` §3) gives:

| Coupling $\sigma(x)$ ($a,\alpha > 0$) | Lattice $\rho_b(n_1)/\mu^4$ ($p_1 = p_{1,0} + n_1 q_1$) | Convex branch ($V_1'' > 0$) | Bare step $\Delta\rho_b/\mu^4$ | $\sqrt{\|\sigma'/\sigma''\|}$ | Leading WGC bound $\Delta\rho_b^{(1)}$ (Eq. 40) | Domain / ceiling obstruction |
|---|---|---|---|---|---|---|
| **Power law** $a x^p$ (odd $p \ge 3$) | $\operatorname{sgn}(p_1)\|p_1/a\|^{1/p}$ | $x < 0$ ($V_{\mathrm{vac}} > 0$) | $\approx \frac{q_1}{p a \|x\|^{p-1}}$ (widens to $(q_1/a)^{1/p}$ at $x=0$) | $\sqrt{\frac{\|x\|}{p-1}}$ (**grows** with $\|x\|$) | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{M_{\mathrm{Pl}}}\sqrt{\frac{\|x\|}{p-1}}$ | None ($p_1 \in \mathbb{R}$), but WGC step *grows* at large $\|V_{\mathrm{vac}}\|$ |
| **Exponential** $a e^{\alpha x}$ | $\frac{1}{\alpha}\ln(p_1/a)$ ($p_1 > 0$) | Increasing: none. Decreasing: all $x$. | $\frac{1}{\alpha}\ln(1 + q_1/p_1)$ (both orientations, magnitude) | $\frac{1}{\sqrt{\alpha}}$ ($e^{-\alpha x}$ **cancels!**) | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{\alpha}\,M_{\mathrm{Pl}}}$ (decreasing variant) | For the increasing exponential, the lowest level is $(\mu^4/\alpha)\ln(p_{\min}/a)$, with $p_{\min}$ the smallest positive lattice value ($p_{\min}=q_1$ for zero offset). |
| **Odd $\sinh$** $a\sinh(\alpha x)$ | $\frac{1}{\alpha}\operatorname{arsinh}(p_1/a)$ | $x < 0$ ($V_{\mathrm{vac}} > 0$) | $\approx \frac{q_1}{a\alpha\cosh(\alpha x)}$ | $\frac{1}{\sqrt{\alpha\|\tanh(\alpha x)\|}} \ge \frac{1}{\sqrt{\alpha}}$ | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{\alpha}\,M_{\mathrm{Pl}}}$ | None ($p_1 \in \mathbb{R}$), uniform WGC floor |
| **Bounded $\tanh$** $a\tanh(\alpha x)$ | $\frac{1}{\alpha}\operatorname{artanh}(p_1/a)$ ($\|p_1\| < a$) | $x > 0$ ($V_{\mathrm{vac}} < 0$) | $\approx \frac{q_1}{a\alpha}\cosh^2(\alpha x)$ (**diverges** as $\|p_1\| \to a$) | $\frac{1}{\sqrt{2\alpha\|\tanh(\alpha x)\|}} \ge \frac{1}{\sqrt{2\alpha}}$ | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{2\alpha}\,M_{\mathrm{Pl}}}$ | **Finite lattice** ($N_1 \le \lfloor 2a/q_1\rfloor + 1$): hard $\|V_{\mathrm{vac}}\|$ ceiling |
| **Bounded $\arctan$** $a\arctan(\alpha x)$ | $\frac{1}{\alpha}\tan(p_1/a)$ ($\|p_1\| < \frac{\pi a}{2}$) | $x > 0$ ($V_{\mathrm{vac}} < 0$) | $\approx \frac{q_1}{a\alpha}(1+\alpha^2 x^2)$ (**diverges** as $\|p_1\| \to \frac{\pi a}{2}$) | $\sqrt{\frac{1+\alpha^2 x^2}{2\alpha^2\|x\|}} \ge \frac{1}{\sqrt{\alpha}}$ (min at $\|x\|=1/\alpha$) | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{\alpha}\,M_{\mathrm{Pl}}}$ | **Finite lattice** ($N_1 \le \lfloor \pi a/q_1\rfloor + 1$): hard $\|V_{\mathrm{vac}}\|$ ceiling |

Two quantitative results follow from **(3.9)** (`G2_verify.py` §3):
1. **Step size and charge normalisation.** At fixed bare $q_1$, the leading step $\Delta\rho_b^{(1)}\propto1/|\sigma'|$ shrinks in the direction of increasing $|\sigma'|$. The locally normalised charge also changes through $Z_{\mathrm{eff}}$. Their ratio is constant, $\mu^2/\sqrt{\alpha}$, for the convex exponential variant. For the odd power law on the convex branch it grows as $\mu^2\sqrt{|x|/(p-1)}$.
2. **Quantitative WGC gap problem (single $\rho_b$-coupled 4-form):** Taking $\mu=M_{\mathrm{UV}}$ and setting the benchmark factor $\sqrt{|\sigma'/\sigma''|}=1$:
   - $M_{\mathrm{UV}} = 1\,\mathrm{GeV}$: $\Delta\rho_b^{(1)} / \rho_{\Lambda,\mathrm{obs}} \ge 10^{28.22}$ (Eq. 40) / $10^{27.52}$ (Eq. 15).
   - $M_{\mathrm{UV}} = 1\,\mathrm{TeV}$: $\Delta\rho_b^{(1)} / \rho_{\Lambda,\mathrm{obs}} \ge 10^{43.22}$ (Eq. 40) / $10^{42.52}$ (Eq. 15).
   - $M_{\mathrm{UV}} = 10^{10}\,\mathrm{GeV}$: $\Delta\rho_b^{(1)} / \rho_{\Lambda,\mathrm{obs}} \ge 10^{78.22}$ (Eq. 40) / $10^{77.52}$ (Eq. 15).
   - $M_{\mathrm{UV}} = M_{\mathrm{Pl}}$ (formal extrapolation beyond the small-step regime): $\Delta\rho_b^{(1)} / \rho_{\Lambda,\mathrm{obs}} \ge 10^{120.15}$ (Eq. 40) / $10^{119.45}$ (Eq. 15).

These benchmarks use the locally normalised quadratic charge. In a near-linear, linear-dominated flux action the bare leading step is $\mu^4q_1/|\sigma'|$. Kaloper–Westphal describe a linear-dominated discharge regime in which anthropics may be avoided. [Kaloper–Westphal v3 §4 and Conclusions](https://arxiv.org/abs/2309.07223v3).

**[ESTABLISHED]** Bousso–Polchinski's one-flux gap is the relevant obstruction for a single unrefined lattice. Two incommensurate vacuum-energy flux steps give a refinement in the specified 4-form-only models. Kaloper's one-scanning-flux axion alternative uses an incommensurate nonperturbative period. [Bousso–Polchinski §2](https://arxiv.org/abs/hep-th/0004134), [Kaloper 2022](https://arxiv.org/abs/2202.06977), [Kaloper 2023](https://arxiv.org/abs/2305.02349), [Kaloper 2018 §3](https://arxiv.org/abs/1806.03308).

---

## 4. Fixed Dirichlet fluxes, finite radiative shifts and stability

The Dirichlet calculation holds $(\Phi_1,\Phi_2)$ fixed while the rigid scalars remain continuous. The boundary data can be continuous. On a closed manifold, inserting **(2.4)** fixes allowed constant values of the fluxes. Any use of such real lattice values with the $S^4$ equations is subject to the continuation caveat in §2.3.

### 4.1 Regime B1 (KPSZ at fixed $\kappa_{\mathrm{ren}}^2$) and Regime B3 (Gauss–Bonnet)

**[ESTABLISHED]** KPSZ Eq. (9) gives $\Delta\Lambda\propto1/\sigma'$ at fixed flux ratio and fixed gravitational coupling. Holding $\Phi_1$, $\Phi_2$, $\bar\tau$, and $\kappa_{\mathrm{ren}}^2$ (and $\kappa^2$, hence $C$) fixed, **(1.4)** defines $\Delta\Lambda(V_{\mathrm{vac}})$ implicitly via
$$\Delta\Lambda\,\sigma'\!\left(\frac{\Delta\Lambda + \bar\tau - V_{\mathrm{vac}}}{\mu^4}\right) = C \equiv -\frac{\mu^4}{2}\frac{\kappa_{\mathrm{ren}}^2\hat\sigma'(y)}{M_{\mathrm{Pl}}^2}\frac{\Phi_2}{\Phi_1}. \tag{4.1}$$
In `1606.04958` Gauss–Bonnet vacuum **(1.7)**, holding $(\Phi_1, \Phi_2, \theta)$ fixed gives instead
$$(\Delta\Lambda)^2\,\sigma'\!\left(\frac{\Delta\Lambda + \bar\tau - V_{\mathrm{vac}}}{\mu^4}\right) = C_{\mathrm{GB}} \equiv -\frac{3}{8} M_{\mathrm{Pl}}^4 \mu^4 \hat\sigma'(\theta)\frac{\Phi_2}{\Phi_1}. \tag{4.2}$$
**[DERIVED HERE]** Implicit differentiation with respect to $V_{\mathrm{vac}}$ (`G2_verify.py` §4) yields the **exact** infinitesimal and finite-shift laws (setting $\varepsilon_\sigma \equiv \frac{\Delta\Lambda}{\mu^4}\frac{\sigma''(x)}{\sigma'(x)}$):
$$\frac{\partial\Delta\Lambda}{\partial V_{\mathrm{vac}}}\Bigg|_{\text{B1}} = \frac{\varepsilon_\sigma}{1 + \varepsilon_\sigma}, \qquad \frac{\Delta\Lambda_f}{\Delta\Lambda_i} = \frac{\sigma'(x_i)}{\sigma'(x_f)} \qquad \text{(1505.01492, fixed }\kappa_{\mathrm{ren}}^2\text{)}, \tag{4.3a}$$
$$\frac{\partial\Delta\Lambda}{\partial V_{\mathrm{vac}}}\Bigg|_{\text{B3}} = \frac{\tfrac{1}{2}\varepsilon_\sigma}{1 + \tfrac{1}{2}\varepsilon_\sigma}, \qquad \frac{\Delta\Lambda_f}{\Delta\Lambda_i} = \sqrt{\frac{\sigma'(x_i)}{\sigma'(x_f)}} \qquad \text{(1606.04958 GB)}, \tag{4.3b}$$
where $x_f = x_i - \frac{\delta V_{\mathrm{vac}}}{\mu^4} + \frac{\Delta\Lambda_f - \Delta\Lambda_i}{\mu^4}$.

At fixed $(\Phi_1,\Phi_2)$ the fluxes enter through $C$ or $C_{\rm GB}$, including when their values lie on a closed-manifold lattice. The differential law requires a regular branch with nonzero implicit derivative denominator. The finite law compares two positive roots at the same flux data.

**[DERIVED HERE]** The B1 examples use $z=\Delta\Lambda/\mu^4$, $v=(V_{\rm vac}-\bar\tau)/\mu^4$, $c=C/\mu^4=10^{-122}$. KPSZ use $M_{\rm UV}\simeq\mu$, so the cutoff regime for the shift is $|v|\lesssim(M_{\rm UV}/\mu)^4$ when $\bar\tau$ is fixed and sets the reference. For the chosen hierarchy the large-$|v|$ blow-ups of the exponential and bounded examples require $|V_{\rm vac}-\bar\tau|\gtrsim10^2\mu^4$. The large-$|v|$ entries are mathematical illustrations requiring $M_{\rm UV}\gg\mu$ to bring them inside the EFT range. Finite-range amplification can still be large when the scales are separated. For instance, $\tanh x$ gives $z/c\simeq\cosh^2v$ on the small root, with $z/c\approx10^{8.1}$ at $v=10$. The $x^3$ spike instead illustrates loss of a positive lower bound near a critical point within the range. [KPSZ discussion following Eqs. (9)–(11)](https://arxiv.org/abs/1505.01492).

| Coupling $\sigma(x)$ | Exact implicit equation ($z\,\sigma'(z-v) = c$) | Closed-form / 60-digit behavior at $c = 10^{-122}$ | Failure mode |
|---|---|---|---|
| **Exponential** $e^{x}$ | $z\,e^{z-v} = c$ | Exact Lambert $W$: $z = W(c\,e^v)$. At $v=1$: $z/c = 2.71828$. Illustration at $v = 300 > v_{\mathrm{crit}} = \ln(1/c) \approx 280.92$: $z = 16.294$ (**$+123.2$ dex explosion** to $z \sim v$!). | Exponential blow-up for $v \gtrsim \ln(1/c)$ |
| **Bounded $\tanh$** $\tanh(x)$ | $z\,\operatorname{sech}^2(z-v) = c$ | At $v=1$: $z/c = 2.3811$. Illustration at $v = +200 > \frac{1}{2}\ln(1/c) \approx 140.46$: $z = 56.829$ (**$+123.8$ dex explosion**!). For $v < 0$: exact **saddle-node fold** ($\sinh(2w) = 1/c$, $1+\varepsilon_\sigma=0$) at $v_{\mathrm{fold}} = -140.30426$, $z_{\mathrm{fold}} = 0.50000$; **no real solution** for $v < v_{\mathrm{fold}}$! | Positive-$v$ blow-up AND negative-$v$ **fold catastrophe** |
| **Bounded $\arctan$** $\arctan(x)$ | $\frac{z}{1+(z-v)^2} = c$ | Exact quadratic: $z_\pm = \frac{1+2cv\mp\sqrt{1+4cv-4c^2}}{2c}$. For $|cv| \ll 1$, $z_- \approx c(1+v^2)$. Illustration at $v = 10^{60}$: $z_- = 0.01$ (**$+120.0$ dex amplification**!). Exact fold at $v_{\mathrm{fold}} = c - \frac{1}{4c}$ (discriminant $= 0$). | Algebraic $v^2$ amplification AND negative-$v$ **fold catastrophe** |
| **Power law** $x^3$ | $3z(z-v)^2 = c$ | At $v = 1$: $z = 3.333\times 10^{-123}$. At $v = 0$ ($\sigma'(0) = 0$ critical point): $z = (c/3)^{1/3} = 1.494\times 10^{-41}$ ($+81.65$ dex relative to $v=1$). Large $\|v\|$: $z \approx c/(3v^2)$. | Critical-point **spike** at $V_{\mathrm{vac}} = \bar\tau$ |
| **Globally stable** $c_0 x + \epsilon\tanh(x)$ ($c_0=1,\epsilon=0.5$) | $z(1 + 0.5\operatorname{sech}^2(z-v)) = c$ | $\sup_{x\in\mathbb{R}}\|\sigma''/\sigma'\| = 0.29193$. The uniqueness bound below holds globally. Over the tested range $[-10^{100},10^{100}]$, the sampled ratio $z(v)/z(0)$ runs from $1$ to approximately $1.5$. | None in Scheme B1/B3 (see Remark on `1604.04000` below) |

### 4.2 Theorem 3 — Bounds on the reachable branch **[DERIVED HERE]**

Take $c=C/\mu^4>0$, $\sigma\in C^2$ and tolerance $M\ge1$. The equation is $z\,\sigma'(x)=c$, $x=z-v$.

1. **Global branch on $\mathbb R$.** **[RETRACTED: two-sided bounds alone do not ensure a continuous branch, as the C3 counterexample shows, 2026-12-07]** The original “if” direction stated that $m_2/m_1\le M$ and the following bounds alone suffice for a continuous positive branch with multiplicative stability factor $M$.
   $$0 < m_1 \le \sigma'(x) \le m_2 < \infty \qquad \forall x\in\mathbb R. \tag{4.4}$$
   These bounds are necessary for such a global branch and place every root in $[c/m_2,c/m_1]$. A sufficient hypothesis for a unique continuous global branch is **(4.4)** together with
   $$\frac{c}{m_1}\sup_{x\in\mathbb R}\left(-\frac{\sigma''(x)}{\sigma'(x)}\right)<1.$$
   Under this hypothesis its stability factor is at most $m_2/m_1$.
2. **Finite-cutoff branch (physical criterion).** For $|V_{\rm vac}-V_0|\le M_{\rm UV}^4$ let $U=(M_{\rm UV}/\mu)^4$ and let $I_{\rm reach}$ be the actual image of $x(v)$ along a continuous positive branch over the corresponding $v$ interval. On that branch, stability within factor $M$ is equivalent to $\sup_{I_{\rm reach}}\sigma'/\inf_{I_{\rm reach}}\sigma'\le M$. For B3 the square root of the ratio applies. The branch is regular where the implicit derivative denominator is nonzero. A bound on any interval containing $I_{\rm reach}$ suffices. The exact relation $x-x_0=-(v-v_0)+(z-z_0)$ gives $[x_0-U,x_0+U]$ as the small-residual approximation to the reachable range.
3. **Corollary 3A.** A bounded $\sigma$ cannot satisfy **(4.4)** globally. A positive uniform lower bound would force unbounded growth.
4. **Corollary 3B.** The global bound **(4.4)** is incompatible with imposing $\sigma'/(\mu^4\sigma)>0$ for every real $x$. **[ESTABLISHED]** This is one of two inequalities in a sufficient wormhole-stability criterion under a boundary-term assumption, alongside $\kappa^2\hat\sigma'/(M_{\rm Pl}^2\hat\sigma)>2$. An additive constant can enforce the first inequality on a finite interval where $\sigma'>0$. [Kaloper–Padilla–Stefanyszyn Eq. (34)](https://arxiv.org/abs/1604.04000).

**Proof.** A globally bounded continuous positive branch makes $x(v)=z(v)-v$ continuous and surjective since its limits at $v\to\pm\infty$ are $\mp\infty$. Substituting $\sigma'(x)=c/z$ gives the necessary two-sided bound and ratio. Under **(4.4)**, $z\,\sigma'(z-v)$ starts at zero and is bounded below by $m_1z$, so it crosses $c$. Every root obeys $c/m_2\le z\le c/m_1$. The derivative with respect to $z$ on that interval is $\sigma'(z-v)[1+z\sigma''/\sigma']>0$ under the additional hypothesis. This gives a unique root, and the implicit-function theorem gives continuity everywhere. On a finite branch, **(4.3)** yields the ratio over the image directly. For Corollary 3B, integration gives $\sigma(x)\le\sigma(0)+m_1x$ for $x<0$, which becomes negative at sufficiently negative $x$.

**Counterexample (G2R C3, reproduced in verifier §4).** Set $\sigma'(x)=1+\tfrac12\sin(100x)$ and $c=0.1$. Its range is $[0.5,1.5]$, yet $v(x)=c/\sigma'(x)-x$ is nonmonotone and has at least five distinct roots at $v=0$. A continuous global branch would give a surjective $x(v)$ by the argument above. Since $v(x(v))=v$, surjectivity would make $v(x)$ injective, contradicting the example. The verifier also checks the strict uniqueness bound for the stable example $\sigma=x+\tfrac12\tanh x$, in addition to its numerical root ratios.

### 4.3 Theorem 4 — Coupled Newton-coupling response in the formal $S^4$ proxy **[DERIVED HERE]**

In the KPSZ proxy hold both fluxes and the loop offset $\Delta\kappa_{\rm loop}^2$ fixed and take a regular vacuum branch of **(1.8)**. Differentiation yields
$$\frac{1}{\Lambda_{\mathrm{eff}}}\frac{d\Lambda_{\mathrm{eff}}}{dV_{\mathrm{vac}}} = \frac{\dfrac{1}{\mu^4}\dfrac{\sigma''(x)}{\sigma'(x)}}{2 + \varepsilon_\sigma\left(1 - \dfrac{M_{\mathrm{Pl}}^2}{\kappa_{\mathrm{ren}}^2}\dfrac{\hat\sigma'(y)}{\hat\sigma''(y)}\right)}, \qquad \frac{d\kappa_{\mathrm{ren}}^2}{dV_{\mathrm{vac}}} = -M_{\mathrm{Pl}}^2\frac{\hat\sigma'(y)}{\hat\sigma''(y)}\,\frac{1}{\Lambda_{\mathrm{eff}}}\frac{d\Lambda_{\mathrm{eff}}}{dV_{\mathrm{vac}}}. \tag{4.5}$$
If $\hat\sigma''/\hat\sigma'=O(1)$, $\kappa_{\rm ren}^2\sim M_{\rm Pl}^2$ and $|\varepsilon_\sigma|\ll1$, the leading fractional shift is
$\delta\kappa_{\rm ren}^2/M_{\rm Pl}^2 \simeq -\tfrac12(\hat\sigma'/\hat\sigma'')(\sigma''/\sigma')\,\delta V_{\rm vac}/\mu^4$.
**[ESTABLISHED]** KPSZ give order-one radiative variations for smooth couplings and shifts of order the cutoff. Footnote 4 requires nonlinear couplings to accommodate arbitrary flux data. [KPSZ footnote 4 and discussion following Eq. (11)](https://arxiv.org/abs/1505.01492).

The inverse-curvature response needs $\big|\varepsilon_\sigma(M_{\rm Pl}^2/\kappa_{\rm ren}^2)(\hat\sigma'/\hat\sigma'')\big|\gg |2+\varepsilon_\sigma|$. For the remaining ratios of order one, the crossover is at $|\hat\sigma''/\hat\sigma'|\lesssim\Delta\Lambda/\mu^4$, about $10^{-122}$ for the illustrative hierarchy. Deep inside that near-linear regime and with $\sigma''\ne0$,
$$\lim_{\hat\sigma'' \to 0}\frac{d\Lambda_{\mathrm{eff}}}{dV_{\mathrm{vac}}} = 0, \qquad \lim_{\hat\sigma'' \to 0}\frac{d\kappa_{\mathrm{ren}}^2}{dV_{\mathrm{vac}}} = +\frac{1}{\Lambda_{\mathrm{eff}}}. \tag{4.6}$$
The first of **(1.8)** then pins $x$ locally and the trace equation puts the change in $\kappa_{\rm ren}^2$. The verifier checks the finite-difference response and the two curvature regimes. The Euclidean continuation issue in §2.3 applies.

**[ESTABLISHED]** In the Gauss–Bonnet action $M_{\rm Pl}^2$ is fixed by construction. **[DERIVED HERE]** In the formal $S^4$ proxy $\hat\sigma'(\theta)\Phi_2=-64\pi^2$ is independent of $V_{\rm vac}$, giving $\delta\theta=0$ on a branch with $\hat\sigma''(\theta)\Phi_2\ne0$. [Kaloper–Padilla Eqs. (8), (10), (12)–(13)](https://arxiv.org/abs/1606.04958).

---

## 5. Killing-form holonomy on the assumed reduced chart

In P4-T1 Theorem 5 (`T1_zero_mode_no_go.md` §6, Eqs. (6.2)–(6.4) **[DERIVED HERE]**), on the assumed Track G canonical chart $(s_{\mathrm{mod}}, X; \eta, K)$ ($\omega_{\mathrm{bi}} = dX\wedge ds_{\mathrm{mod}} + dK\wedge d\eta$, $X = -S_{\mathrm{dS}} < 0$, $K = \kappa_{\mathrm{ren}}^2 > 0$, $\beta = \sqrt{-X/(2K)}$), the frozen-$\eta$ unit-Killing-lapse flow $v_1 = \beta^{-1}\partial_{s_{\mathrm{mod}}}$ has non-closed contraction $\alpha_1 \equiv \iota_{v_1}\omega_{\mathrm{bi}} = -\beta^{-1}dX$ with curvature 2-form $d\alpha_1 = -\frac{1}{2K\beta}\,dK\wedge dX \neq 0$. The rectangular integrals below restate the non-closure recorded in E-55 and P4-T1 Theorem 5 via Stokes. They use continuous legs on the assumed chart.

### 5.1 Theorem 5 — SOUND-BUT-KNOWN (E-55 / P4-T1 Theorem 5)

1. **Closed-loop integral in `1505.01492`. [DERIVED HERE]** Let $\mathcal{D} = [S_1, S_2] \times [K_1, K_2]$ ($0 < S_1 < S_2$, $0 < K_1 < K_2$, with $S \equiv -X = S_{\mathrm{dS}}$) be any counterclockwise cycle in the $(S, K)$ plane. On the assumed Track G chart, the line integral and Stokes area integral agree identically (`G2_verify.py` §5):
   $$\mathcal{H}_{\mathrm{KPSZ}}(\mathcal{D}) \equiv \oint_{\partial\mathcal{D}} \iota_{v_1}\omega_{\mathrm{bi}} = \iint_{\mathcal{D}} d(\iota_{v_1}\omega_{\mathrm{bi}}) = -2\sqrt{2}\big(\sqrt{K_2} - \sqrt{K_1}\big)\big(\sqrt{S_2} - \sqrt{S_1}\big) \neq 0. \tag{5.1}$$
   For an elementary small plaquette $(\Delta S,\Delta K)$, $\mathcal{H}_{\mathrm{KPSZ}}=-\Delta S\,\Delta K/\sqrt{2K_1S_1}+O(\Delta^3)$. **[CONJECTURE]** Interpreting these continuous chart integrals as physical sequences of membrane nucleations or as an irreducible Killing-energy defect requires a map from discrete jumps to physical paths and energies.

2. **Gauss–Bonnet entropy and chart integral. [ESTABLISHED]** Jacobson–Myers's Lovelock entropy on the round horizon gives the Wald entropy in **(5.2)**. [Jacobson–Myers](https://arxiv.org/abs/hep-th/9305016).

   The independent contraction in verifier §5 uses the Wald entropy $S_{\mathrm{Wald}} = -2\pi\int_{\mathcal{B}} \frac{\partial\mathcal{L}}{\partial R_{\mu\nu\rho\sigma}}\varepsilon_{\mu\nu}\varepsilon_{\rho\sigma}\,dA$ and the $\mathrm{dS}_4$ Riemann tensor.
   $$S_{\mathrm{Wald}}^{\mathrm{GB}}(\rho_{\mathrm{eff}}, \theta) = \frac{24\pi^2 M_{\mathrm{Pl}}^4}{\rho_{\mathrm{eff}}} + 64\pi^2\theta \equiv S_{\mathrm{EH}}(\rho_{\mathrm{eff}}) + 64\pi^2\theta, \tag{5.2}$$

   **[DERIVED HERE]** On the assumed reduced chart this satisfies the static-patch Iyer–Wald first law $-\beta(\delta H_\xi^{(1)} + \delta H_\xi^{(2)}) = \delta S_{\mathrm{Wald}}^{\mathrm{GB}}$ (where $\delta H_\xi^{(1)} = V_\xi\delta\rho_b$ and $\delta H_\xi^{(2)} = -R_{\mathrm{GB}} V_\xi\delta\theta = -\frac{24}{\ell^4}V_\xi\delta\theta$). The Type-2 generating function $F_2 = p_1(X_{\mathrm{GB}}, \theta)T_1 + p_2(\theta)T_2$ with $X_{\mathrm{GB}} \equiv -S_{\mathrm{Wald}}^{\mathrm{GB}}$ defines a symplectomorphism of the two canonical pairs on the non-degenerate invertible branch $(T_1, p_1; T_2, p_2) \mapsto (s_{\mathrm{mod}}, X_{\mathrm{GB}}; \eta_{\mathrm{GB}}, \theta)$ ($J^T\Omega J = \Omega$, $\det J = 1$) with $\dot s_{\mathrm{mod}} = 1/\beta$ and $\dot\eta_{\mathrm{GB}} = 0$ (`G2_verify.py` §5).

   Because $\beta(X_{\mathrm{GB}}, \theta) = \sqrt{-(X_{\mathrm{GB}} + 64\pi^2\theta)/(2 M_{\mathrm{Pl}}^2)}$ **still depends on $\theta$ at fixed $X_{\mathrm{GB}}$** despite $M_{\mathrm{Pl}}^2$ being fixed, the unit-Killing-lapse flow $v_1 = \beta^{-1}\partial_{s_{\mathrm{mod}}}$ ($\dot\eta_{\mathrm{GB}} = 0$) remains **strictly non-Hamiltonian**:
   $$d(\iota_{v_1}\omega_{\mathrm{GB}}) = -\frac{32\pi^2}{\beta\,S_{\mathrm{EH}}}\,d\theta\wedge dX_{\mathrm{GB}} \neq 0, \tag{5.3}$$
   with exact closed-loop holonomy around any counterclockwise $(S_{\mathrm{EH}}, \theta)$ plaquette $[S_1, S_2]\times[\theta_1, \theta_2]$ (`G2_verify.py` §5, Stokes verified):
   $$\mathcal{H}_{\mathrm{GB}} \equiv \oint \iota_{v_1}\omega_{\mathrm{GB}} = 64\pi^2\sqrt{2}\,M_{\mathrm{Pl}}\,(\theta_2 - \theta_1)\left(\frac{1}{\sqrt{S_2}} - \frac{1}{\sqrt{S_1}}\right) \neq 0. \tag{5.4}$$
   The GB integral exhibits the same non-closure for the prescribed frozen-coordinate flow. **[CONJECTURE]** Deriving a physical membrane-cycle operator or associated energy defect would require the full gravitational constraints and a treatment of the flux jumps.

---

## 6. Disposition of ERRATA E-58

**E-58 stays open.** **[DERIVED HERE]** The classical lattice question is partly addressed by the local resolution bound on a bracketed target and the stability criterion over the reachable continuous Dirichlet branch. The WGC number assumes a locally normalised quadratic branch. **[CONJECTURE]** Physical sector selection in the compact Dirichlet amplitude and the Euclidean reality and continuation for $S^4$ fluxes remain open. Radiative stability of the projected quantum measure, spectra and matter algebra remains **[CONJECTURE]** under E-55–E-57. The exact proposed Errata text is below.

### Reproduction

```bash
systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 \
  timeout 1800 nice -n 10 ionice -c3 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  UV_CACHE_DIR=/tmp/theoryexp-g2/uv-cache \
  uv run --no-project --with numpy --with scipy --with sympy --with mpmath \
  python3 "research_notes/Phase 4/G2_verify.py" > "research_notes/Phase 4/G2_verify_output.txt" 2>&1
bash tools/run_all_verify.sh
```

---

## 7. Verified References (All arXiv IDs Checked via Atom API 2026-12-07)

| Reference | Identifier | Role in P4-G2 |
|---|---|---|
| Jacobson & Myers (1993) | `hep-th/9305016` | Gauss–Bonnet / Lovelock Wald entropy |
| Bousso & Polchinski (2000) | `hep-th/0004134` (§2.2–2.3, Eqs. 2.3, 2.6, 2.9, 2.11, 2.15) | Dirac quantisation of $\int F_4$ vs dual 0-form $F_0$, $\theta$-parameter, gap problem |
| Arkani-Hamed, Motl, Nicolis & Vafa (2006) | `hep-th/0601001` | Electric & magnetic Weak Gravity Conjecture |
| Banks & Seiberg (2011) | `1011.5120` | Absence of global symmetries in quantum gravity |
| Kaloper & Padilla (2013, 2014) | `1309.6562`, `1406.0711` | Global vacuum-energy sequestering |
| Kaloper, Padilla, Stefanyszyn & Zahariade (2015) | `1505.01492` (Eqs. 7–11, footnotes 1, 4) | Manifestly local Jordan-frame sequestering action |
| Hebecker, Rompineve & Westphal (2015) | `1512.03768` | Magnetic WGC for 3-form / membrane cutoffs |
| Kaloper, Padilla & Stefanyszyn (2016) | `1604.04000` (Eq. 34, footnote 1) | Sufficient wormhole-stability inequalities $\sigma'/\sigma > 0$, $\kappa^2\hat\sigma'/(M_{\mathrm{Pl}}^2\hat\sigma) > 2$ |
| Bufalo, Klusoň & Oksanen (2016) | `1606.01282` | Canonical formulation and path integral for local sequestering |
| Kaloper & Padilla (2016) | `1606.04958` (Eqs. 5–8, 10, 12–13) | Graviton-loop leakage & Gauss–Bonnet sequestering |
| D'Amico, Kaloper, Padilla, Stefanyszyn, Westphal & Zahariade (2017) | `1705.08950` (§4) | Dirichlet BCs on 3-forms, Legendre dual 4-form action, non-quantised 4-form caveat |
| Kaloper (2018) | `1806.03308` (Eq. 2, Eq. 9, §3) | Change of variables, quantised flux and incommensurate axion completion |
| Svesko & Zahariade (2018) | `1812.11625` (Eq. 3.14, §§1–3) | Hamiltonian constraint analysis & final/Dirichlet 3-form boundary conditions |
| Lawrence & Seery (2020) | `2007.07058` | UV dressing of rigid-scalar couplings in sequestering |
| Kaloper (2022) | `2202.06977` (Eqs. 7–24) | 4-form hidden variables & two-flux irrational-ratio discharge |
| Kaloper & Westphal (2022) | `2204.13124` | Linear 4-form discharge attractor toward $\Lambda \to 0^+$ |
| Reece (2023) | `2304.08512` | No global symmetries & higher-form symmetry breaking |
| Kaloper (2023) | `2305.02349` (§§3–4, Eqs. 17, 22, 28) | Exact equivalence of generalized unimodular gravity and dual 4-form theories with charged membranes |
| Kaloper & Westphal (2023) | `2309.07223` (Eqs. 14–15, 18, 20–21, 25–26, 39–40, 43–44; numbering of arXiv v3) | Electric/magnetic membrane WGC bounds and linear vs quadratic flux discharge |

---

## Record updates G2F (for manager to merge)

### JOURNAL.md

```markdown
## 2026-12-07 — P4-G2 / G2R / G2F, quantised sequestering
- G2 (base `cc6cb6c`) derived the flux identities, conditional WGC step and compact-proxy response. G2R (base `cc6cb6c`) verified the algebra, corrected citations and used C3 to refute the original sufficiency claim.
- G2F (base `36ff0af`) reframed T2 as lattice resolution, corrected T1 and T3–T5, and regenerated the G2 verifier outputs after the C3 and free-sector checks. Files: `research_notes/Phase 4/G2_quantised_sequestering.md`, `G2_verify.py`, `G2_verify_output.txt`, `G2_verify_results.json`. E-58 stays open.
```

### HANDOVER.md

| **P4-G2 / G2R / G2F quantised local sequestering** | `research_notes/Phase 4/G2_quantised_sequestering.md`, `G2_verify.py`, `audit/G2R_review.md` | **partial.** **[DERIVED HERE]** Free-sector lattice resolution at a bracketed target and conditional magnetic-WGC step at a 1 TeV cutoff on the quadratic-dominated branch. The fixed-$n$ response is a tautology. Global T3 sufficiency uses the uniqueness hypothesis, T4's inverse-curvature response needs near-linear $\hat\sigma$, and T5 restates E-55 / T1 Theorem 5. The Euclidean continuation and the projected quantum measure and algebra remain open under E-58. |

### ERRATA.md — E-58

- Resolution (P4-G2, P4-G2R, 2026-12-07): the discrete-flux-lattice question is **partly addressed**. **[ESTABLISHED]** Sequestering uses Dirichlet conditions on the 3-forms and Neumann on the scalars (1705.08950 §4; 1812.11625); quantising the dual momentum (BP hep-th/0004134 Eq. 2.9/2.11) is the Legendre-dual boundary condition and gives a discharge discretuum (Kaloper 1806.03308 Eq. 2 and §3; 2202.06977; 2305.02349 Eq. 22). **[DERIVED HERE]** (`G2_quantised_sequestering.md`, `G2_verify.py`, `audit/G2R_review.md`): at fixed quantum numbers the residual vacuum energy moves one-for-one with $V_{\rm vac}$ (a tautology); with the quantum number free, the lattice-resolved residual is bounded by the step $\Delta\rho_b$, which under the conditional magnetic-WGC input of 2309.07223 Eq. 40 is $\gtrsim10^{42}$–$10^{43}\rho_{\Lambda,\rm obs}$ at $M_{\rm UV}=\mu=1$ TeV on the quadratic-dominated branch; for continuous fluxes and bounded $\sigma$, $\Delta\Lambda_f/\Delta\Lambda_i=\sigma'(x_i)/\sigma'(x_f)$ and the amplification of a UV shift is controlled by $\sup\sigma'/\inf\sigma'$ over $|V_{\rm vac}|\lesssim M_{\rm UV}^4$. **[CONJECTURE]** that the compact-$U(1)$ Dirichlet amplitude reproduces continuum sequestering to lattice resolution (toy check only). Radiative stability of the projected quantum measure, spectra and matter algebra remains **[CONJECTURE]** (E-55–E-57). The Euclidean-$S^4$ flux-quantisation statements of G2 Theorems 1 and 4 are formal-proxy results pending an explicit continuation convention.
- Status: **needs-new-work** (narrowed: the classical lattice question is reduced to the resolution bound above; the quantum-measure/algebra question is unchanged). Date: 2026-12-07.
