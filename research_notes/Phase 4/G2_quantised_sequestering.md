# P4-G2: Quantised 4-Form Fluxes, Radiative Stability, and Phase-Space Holonomy in Local Vacuum-Energy Sequestering

**Date:** 2026-12-07 (Australia/Perth) | **Base commit:** `cc6cb6c`  
**Verification:** [`G2_verify.py`](G2_verify.py), saved stdout [`G2_verify_output.txt`](G2_verify_output.txt), machine-readable results [`G2_verify_results.json`](G2_verify_results.json).  
**Conventions:** $\hbar = c = 1$, metric signature $(-,+,+,+)$, reduced Planck mass $M_{\mathrm{Pl}}^2 = (8\pi G_N)^{-1}$ ($M_{\mathrm{Pl}} \approx 2.4353 \times 10^{18}\,\mathrm{GeV}$), observed vacuum energy density $\rho_{\Lambda,\mathrm{obs}} \approx 2.5 \times 10^{-47}\,\mathrm{GeV}^4$. To distinguish mass-dimension-4 energy densities from mass-dimension-2 geometric curvature (matching Track G), we write $\rho_b(x)$ for the bare cosmological constant denoted $\Lambda(x)$ in `1505.01492` Eq. (7), $\kappa_{\mathrm{ren}}^2 = \kappa^2 + \Delta\kappa_{\mathrm{loop}}^2 = (8\pi G_{\mathrm{ren}})^{-1}$, $T^\mu{}_\nu = -V_{\mathrm{vac}}\delta^\mu{}_\nu + \tau^\mu{}_\nu$ with $\bar\tau \equiv \frac{1}{4}\langle \tau^\alpha{}_\alpha\rangle$, residual vacuum energy density $\Delta\Lambda \equiv \frac{1}{4}\kappa_{\mathrm{ren}}^2\langle R\rangle = \rho_b + V_{\mathrm{vac}} - \bar\tau$ (mass dimension 4), and geometric cosmological constant $\Lambda_{\mathrm{eff}} \equiv \frac{1}{4}\langle R\rangle = \Delta\Lambda/\kappa_{\mathrm{ren}}^2$ (mass dimension 2; on pure $\mathrm{dS}_4$, $R = 4\Lambda_{\mathrm{eff}} = 12/\ell^2$, $\mathrm{Vol}(S^4) = 24\pi^2/\Lambda_{\mathrm{eff}}^2$, $S_{\mathrm{dS}} = 24\pi^2\kappa_{\mathrm{ren}}^2/\Lambda_{\mathrm{eff}}$). Dimensionless arguments are $x \equiv \rho_b/\mu^4$ and $y \equiv \kappa^2/M_{\mathrm{Pl}}^2$.  
**Claim labels (per `AGENTS.md`):** **[ESTABLISHED]** (verified primary arXiv/DOI source checked directly via API and primary TeX on 2026-12-07), **[DERIVED HERE]** (proved analytically here and verified with assertions in `G2_verify.py`), **[CONJECTURE]**.

---

## Executive Summary

In Kaloper–Padilla–Stefanyszyn–Zahariade local sequestering (`1505.01492`, Eq. 7) and its Gauss–Bonnet graviton-loop extension (`1606.04958`, Eq. 10), continuous 4-form sectors cancel UV matter (and, in `1606.04958`, graviton) vacuum-energy loops. Track G (`G_biunimodular_sequestering.md`) and `ERRATA.md` **E-58** left open how a continuous UV shift $\delta V_{\mathrm{vac}}$ moves the residual $\Delta\Lambda$ (and $\Lambda_{\mathrm{eff}}$) once the 4-form sectors are quantised. We resolve the classical/semiclassical discrete-lattice question completely across both canonical quantisation prescriptions:

1. **Two physically distinct quantisation schemes and mutual incompatibility (§1–§2):**
   - **Scheme A (Quantised conjugate momenta / dual 0-form fluxes):** $p_1 = \sigma(\rho_b/\mu^4) = p_{1,0} + n_1 q_1$, $p_2 = \hat\sigma(\kappa^2/M_{\mathrm{Pl}}^2) = p_{2,0} + n_2 q_2$ ($n_1, n_2 \in \mathbb{Z}$). Supported by UV-complete quantum gravity / string–M-theory embeddings (higher-dimensional magnetic flux quantisation + moduli stabilization, Bousso–Polchinski `hep-th/0004134` §2.2–2.3 **[ESTABLISHED]**), canonical quantisation of compact $U(1)$ 3-forms ($T_i \sim T_i + 2\pi/q_i$), and Neumann 3-form boundary conditions with dynamical charged membranes (`2202.06977`, `2305.02349`, `2309.07223` **[ESTABLISHED]**).
   - **Scheme B (Quantised integrated 4-form fluxes):** $\Phi_1 = \int_{\mathcal{M}} F_4 = m_1 \tilde q_1$, $\Phi_2 = \int_{\mathcal{M}} \hat F_4 = m_2 \tilde q_2$ ($m_1, m_2 \in \mathbb{Z}$, Dirac reciprocal $\tilde q_i = 2\pi/q_i$). Supported in pure 4D EFT on a compact Euclidean 4-manifold (e.g. $S^4$) with electric 2-branes only (single-valuedness of membrane amplitudes, `hep-th/0004134` Eq. (2.6) **[ESTABLISHED]**) and Dirichlet 3-form boundary conditions (`1705.08950`, `1812.11625` **[ESTABLISHED]**), *without* magnetic dual quantisation.
   - **[DERIVED HERE] Simultaneous incompatibility (Theorem 1):** Imposing **both** Scheme A and Scheme B simultaneously on a compact $S^4$ vacuum saddle overdetermines the equations of motion for generic $V_{\mathrm{vac}} \in \mathbb{R}$ (solutions exist at most on a countable measure-zero set of $V_{\mathrm{vac}}$).

2. **Scheme A destroys local sequestering and reduces exactly to Kaloper's 4-form discharge + WGC gap problem (§3, Theorem 2):**
   - **[DERIVED HERE]** At fixed quantum numbers $(n_1, n_2)$, $\rho_b(n_1) = \mu^4\sigma^{-1}(p_{1,0} + n_1 q_1)$ is completely rigid, giving $\partial\Delta\Lambda/\partial V_{\mathrm{vac}}\big|_{n_1,n_2} = 1$ (100% radiative leakage; zero sequestering) for *every* smooth invertible $(\sigma, \hat\sigma)$ in both `1505.01492` and `1606.04958`.
   - **[DERIVED HERE]** Under $p_1 = \sigma(\rho_b/\mu^4)$, $p_2 = \hat\sigma(\kappa^2/M_{\mathrm{Pl}}^2)$, `1505.01492` Eq. (7) with charged membranes is *identically* Kaloper's dual nonlinear 4-form action (`2305.02349` Eq. 27) with $V_1(p_1) = \mu^4\sigma^{-1}(p_1)$. Allowing membrane jumps $n_1 \to n_1^*$ yields a 1D discrete grid of spacing $\Delta\rho_b \approx \mu^4 q_1 / |\sigma'(x)|$. Bounded couplings ($\tanh$, $\arctan$) have only finitely many lattice states and fail completely once $|V_{\mathrm{vac}}|$ exceeds the finite lattice ceiling.
   - **[DERIVED HERE]** Locally expanding $V_1(p_1)$ to quadratic order (valid when $V_1''(p_1) > 0 \iff \sigma''/\sigma' < 0$ and $\Delta x \ll |\sigma'/\sigma''|$) maps the model **exactly** onto Kaloper–Westphal (`2309.07223` Eqs. 20, 25, 38) with $Z_{\mathrm{eff}}(x) = |\sigma'|^3/(\mu^4|\sigma''|)$ and $\mathcal{Q}_1^{\mathrm{phys}} = q_1/\sqrt{Z_{\mathrm{eff}}}$. Applying the magnetic WGC (`2309.07223` Eq. (31), $\mathcal{Q}_1^{\mathrm{phys}} M_{\mathrm{Pl}} \ge M_{\mathrm{UV}}^3$, or exact-$G_N$ Eq. (13) with $1/\sqrt{8\pi}$) yields a universal step-size lower bound $\Delta\rho_b \ge (\mu^2 M_{\mathrm{UV}}^3 / M_{\mathrm{Pl}})\sqrt{|\sigma'/\sigma''|}$: even for $\sigma(x) = a e^{\alpha x}$ the exponential suppression $e^{-\alpha x}$ cancels identically, for $x^p$ it *grows* as $\sqrt{|x|/(p-1)}$, and for $\tanh, \arctan, \sinh$ it has a uniform positive floor. At $M_{\mathrm{UV}} = \mu = 1\,\mathrm{TeV}$, $\Delta\rho_b/\rho_{\Lambda,\mathrm{obs}} \ge 10^{43.22}$ (Eq. 31) or $10^{42.52}$ (Eq. 13). Evading this gap requires at least two incommensurate $\rho_b$-coupled 4-forms (`2202.06977`, `2305.02349`).

3. **Scheme B preserves local sequestering conditionally; exact stability classification, fold catastrophes, and $S^4$ Newton's-constant instability (§4, Theorems 3–4):**
   - **[DERIVED HERE]** In Scheme B, $\rho_b$ remains continuous, so discrete $(\Phi_1, \Phi_2) = (m_1 \tilde q_1, m_2 \tilde q_2)$ preserves the continuum sequestering mechanism up to exact nonlinear derivative leakage:
     $$\frac{\partial\Delta\Lambda}{\partial V_{\mathrm{vac}}}\Bigg|_{\Phi_i} = \frac{\varepsilon_\sigma}{1 + \varepsilon_\sigma}, \quad \frac{\Delta\Lambda_f}{\Delta\Lambda_i} = \frac{\sigma'(x_i)}{\sigma'(x_f)} \quad (\text{1505.01492, fixed }\kappa_{\mathrm{ren}}^2), \qquad \frac{\partial\Delta\Lambda}{\partial V_{\mathrm{vac}}}\Bigg|_{\Phi_i,\mathrm{GB}} = \frac{\tfrac{1}{2}\varepsilon_\sigma}{1 + \tfrac{1}{2}\varepsilon_\sigma}, \quad \frac{\Delta\Lambda_f}{\Delta\Lambda_i} = \sqrt{\frac{\sigma'(x_i)}{\sigma'(x_f)}} \quad (\text{1606.04958}),$$
     where $\varepsilon_\sigma \equiv \frac{\Delta\Lambda}{\mu^4}\frac{\sigma''(x)}{\sigma'(x)}$. On observed $S^4$, natural $q_i \sim O(1)$, $\mu \sim M_{\mathrm{Pl}}$ yield integer fluxes $\log_{10} m_1 \approx 241.87$, $\log_{10}|m_2| \approx 122.03$.
   - **[DERIVED HERE] Necessary and sufficient condition for global radiative stability (Theorem 3):** Uniform multiplicative stability $M^{-1} \le \Delta\Lambda(V_2)/\Delta\Lambda(V_1) \le M$ across all $V_{\mathrm{vac}} \in \mathbb{R}$ (with a continuous positive branch) holds **if and only if** $0 < m_1 \le \sigma'(x) \le m_2 < \infty$ everywhere on $\mathbb{R}$ with $m_2/m_1 \le M$ (plus $\frac{C}{m_1\mu^4}\sup(-\sigma''/\sigma') < 1$ for global uniqueness). **Corollary:** *No* bounded smooth function ($\tanh, \arctan$) is globally stable ($\inf \sigma' = 0$). Explicitly at $c = \Delta\Lambda_0/\mu^4 = 10^{-122}$: $e^x$ explodes by $>123$ dex above $v_{\mathrm{crit}} = \ln(1/c) \approx 280.9$; $\tanh x$ explodes above $v \approx 140.5$ and suffers an exact **fold catastrophe** (no real root) for $v < v_{\mathrm{fold}} \approx -140.30$; $\arctan x$ amplifies by $10^{120}$ at $v = 10^{60}$ and folds at $v_{\mathrm{fold}} = c - 1/(4c)$; $x^3$ spikes by $+81.65$ dex when $V_{\mathrm{vac}}$ crosses $0$ ($\sigma'(0) = 0$). By contrast, $\sigma(x) = c_0 x + \epsilon\tanh(\alpha x)$ ($0 < \epsilon\alpha < c_0$) is strictly nonlinear yet keeps $\Delta\Lambda$ inside $[1, 1+\epsilon\alpha/c_0]$ across $v \in [-10^{100}, +10^{100}]$, though global $\sigma' \ge m_1 > 0$ collides with `1604.04000` Eq. (17)'s global tunneling-stability inequality $\sigma'/\sigma > 0$ (which remains compatible on any finite UV interval with an additive offset).
   - **[DERIVED HERE] Coupled $S^4$ Newton's-constant instability (Theorem 4):** On compact $S^4$ in `1505.01492` with *both* global flux equations enforced at fixed $(\Phi_1, \Phi_2)$, shifting $V_{\mathrm{vac}}$ forces $\kappa_{\mathrm{ren}}^2$ to shift too; in the nearly linear $\hat\sigma'' \to 0$ limit (with $\sigma'' \neq 0$), $d\kappa_{\mathrm{ren}}^2/dV_{\mathrm{vac}} \to +1/\Lambda_{\mathrm{eff}}$ (a $\sim 10^{122}$ destabilization of $G_N$). In `1606.04958` Gauss–Bonnet, $M_{\mathrm{Pl}}^2$ is fixed and $\hat\sigma'(\theta)\Phi_2 = -64\pi^2$ is topological ($\delta\theta = 0$), evading this $G_N$ instability completely.

4. **Phase-space holonomy across discrete membrane cycles (§5, Theorem 5, extending P4-T1 Theorem 5):**
   - **[DERIVED HERE]** Integrating T1 Theorem 5's non-integrability 2-form $d(\iota_{v_1}\omega_{\mathrm{bi}}) = -\frac{1}{2K\beta} dK\wedge dX$ around any rectangular $(S, K)$ plaquette $[S_1, S_2]\times[K_1, K_2]$ gives exact Stokes-verified holonomy $\mathcal{H}_{\mathrm{KPSZ}} = -2\sqrt{2}(\sqrt{K_2}-\sqrt{K_1})(\sqrt{S_2}-\sqrt{S_1}) \neq 0$.
   - **[DERIVED HERE]** For `1606.04958` Gauss–Bonnet, direct Riemann-tensor contraction yields $S_{\mathrm{Wald}}^{\mathrm{GB}} = \frac{24\pi^2 M_{\mathrm{Pl}}^4}{\rho_{\mathrm{eff}}} + 64\pi^2\theta$, satisfying the exact Iyer–Wald first law and a global 2D symplectomorphism ($\det J = 1$, $\dot s_{\mathrm{mod}} = 1/\beta$, $\dot\eta_{\mathrm{GB}} = 0$). Despite fixed $M_{\mathrm{Pl}}^2$, Killing non-integrability **persists** ($d(\iota_{v_1}\omega_{\mathrm{GB}}) = -\frac{32\pi^2}{\beta S_{\mathrm{EH}}}d\theta\wedge dX_{\mathrm{GB}} \neq 0$) with exact holonomy $\mathcal{H}_{\mathrm{GB}} = 64\pi^2\sqrt{2}M_{\mathrm{Pl}}(\theta_2-\theta_1)(S_2^{-1/2} - S_1^{-1/2}) \neq 0$.

---

## 1. Actions, Field Equations, Graviton Loops, and $S^4$ Identities

### 1.1 Local Jordan-frame sequestering (`1505.01492` Eq. 7) and graviton loops (`1606.04958`)

**[ESTABLISHED]** Kaloper, Padilla, Stefanyszyn & Zahariade (`1505.01492` Eq. (7)) formulate manifestly local vacuum-energy sequestering in Jordan frame with action
$$S_{\mathrm{KPSZ}} = \int_{\mathcal{M}}\left[\left(\frac{\kappa^2(x)}{2}R - \rho_b(x) - \mathcal{L}_m(g^{\mu\nu},\Phi)\right)\boldsymbol{\epsilon} + \sigma\!\left(\frac{\rho_b(x)}{\mu^4}\right)F_4 + \hat\sigma\!\left(\frac{\kappa^2(x)}{M_{\mathrm{Pl}}^2}\right)\hat F_4\right], \tag{1.1}$$
where $F_4 = dA_3$, $\hat F_4 = d\hat A_3$, $\boldsymbol{\epsilon} = \sqrt{-g}\,d^4x$, and $\sigma, \hat\sigma$ are smooth functions that cannot both be linear (`1505.01492` footnote 4; `1604.04000` footnote 1). Varying $A_3, \hat A_3, \rho_b, \kappa^2, g_{\mu\nu}$ on the non-degenerate branch ($\sigma' \neq 0, \hat\sigma' \neq 0$) gives `1505.01492` Eq. (8):
$$d\rho_b = 0, \qquad d\kappa^2 = 0, \qquad \frac{\sigma'(x)}{\mu^4}F_4 = \boldsymbol{\epsilon}, \qquad \frac{\hat\sigma'(y)}{M_{\mathrm{Pl}}^2}\hat F_4 = -\frac{1}{2}R\,\boldsymbol{\epsilon}, \qquad \kappa^2 G^\mu{}_\nu = T^\mu{}_\nu - \rho_b\delta^\mu{}_\nu. \tag{1.2}$$
Including matter-loop renormalization of the Planck scale $\kappa_{\mathrm{ren}}^2 = \kappa^2 + \Delta\kappa_{\mathrm{loop}}^2$ (with $\Delta\kappa_{\mathrm{loop}}^2$ independent of $\kappa^2$, `1505.01492` Eq. (11)) and splitting $T^\mu{}_\nu = -V_{\mathrm{vac}}\delta^\mu{}_\nu + \tau^\mu{}_\nu$, integrating **(1.2)** over $\mathcal{M}$ with 4-volume $\Omega_4 \equiv \int_{\mathcal{M}}\boldsymbol{\epsilon}$ and fluxes $\Phi_1 \equiv \int_{\mathcal{M}} F_4$, $\Phi_2 \equiv \int_{\mathcal{M}}\hat F_4$ yields (`1505.01492` Eq. (9); verified by direct symbolic variation in `G2_verify.py` §1):
$$\Omega_4 = \frac{\sigma'(x)}{\mu^4}\Phi_1, \qquad \Omega_4\langle R\rangle = -\frac{2\hat\sigma'(y)}{M_{\mathrm{Pl}}^2}\Phi_2, \tag{1.3}$$
$$\rho_b + V_{\mathrm{vac}} = \bar\tau + \Delta\Lambda, \qquad \Delta\Lambda \equiv \frac{1}{4}\kappa_{\mathrm{ren}}^2\langle R\rangle = -\frac{\mu^4}{2}\,\frac{\kappa_{\mathrm{ren}}^2\,\hat\sigma'(y)}{M_{\mathrm{Pl}}^2\,\sigma'(x)}\,\frac{\Phi_2}{\Phi_1}. \tag{1.4}$$

**[ESTABLISHED]** As stated in `1505.01492` footnote 1 and derived explicitly in Kaloper & Padilla (`1606.04958` Eqs. (7)–(9)), loops containing internal graviton lines generate $\kappa^2$-dependent vacuum energy $V_{\mathrm{vac}}(\kappa^2) = a_0 M^4 + a_1 M^6/\kappa^2 + a_2 M^8/\kappa^4 + \cdots$, which modifies the $\kappa^2$ equation of motion and does *not* cancel: direct variation (`G2_verify.py` §1) recovers `1606.04958` Eq. (9) identically,
$$\rho_{\mathrm{eff}}^{\mathrm{grav}} = \Delta\Lambda - \frac{1}{2}a_1\frac{M^6}{\kappa^2} - a_2\frac{M^8}{\kappa^4} - \cdots \tag{1.5}$$
To sequester graviton loops as well, `1606.04958` Eq. (10) replaces $\frac{\kappa^2(x)}{2}R$ by fixed $\frac{M_{\mathrm{Pl}}^2}{2}R + \theta(x)R_{\mathrm{GB}}$ with $R_{\mathrm{GB}} = R_{\mu\nu\alpha\beta}^2 - 4R_{\mu\nu}^2 + R^2$:
$$S_{\mathrm{GB}} = \int_{\mathcal{M}}\left[\left(\frac{M_{\mathrm{Pl}}^2}{2}R + \theta(x)R_{\mathrm{GB}} - \rho_b(x) - \mathcal{L}_m\right)\boldsymbol{\epsilon} + \sigma\!\left(\frac{\rho_b(x)}{\mu^4}\right)F_4 + \hat\sigma(\theta(x))\hat F_4\right]. \tag{1.6}$$
Its integrated constraints (`1606.04958` Eqs. (12)–(15)) are $\Omega_4 = \frac{\sigma'(x)}{\mu^4}\Phi_1$, $\hat\sigma'(\theta)\Phi_2 = -\int_{\mathcal{M}} R_{\mathrm{GB}}\,\boldsymbol{\epsilon}$, and in vacuum ($\tau^\mu{}_\nu = 0$, $W_{\mu\nu\alpha\beta} = 0$, where $R_{\mathrm{GB}} = \frac{1}{6}R^2$):
$$(\Delta\Lambda)^2 = \frac{3 M_{\mathrm{Pl}}^4}{8}\langle R_{\mathrm{GB}}\rangle = -\frac{3}{8} M_{\mathrm{Pl}}^4 \mu^4 \frac{\hat\sigma'(\theta)}{\sigma'(x)}\frac{\Phi_2}{\Phi_1}. \tag{1.7}$$

### 1.2 Exact compact-$S^4$ consistency relations **[DERIVED HERE]**

On a compact Euclidean de Sitter 4-sphere $S^4$ of radius $\ell$ ($\Lambda_{\mathrm{eff}} = 3/\ell^2$, $R = 12/\ell^2$, $\Omega_4 = \mathrm{Vol}(S^4) = \frac{8\pi^2}{3}\ell^4 = \frac{24\pi^2}{\Lambda_{\mathrm{eff}}^2}$, $R_{\mathrm{GB}} = 24/\ell^4$), $\Omega_4$ and $\langle R\rangle$ are *not* independent: $\Omega_4\langle R\rangle^2 = 384\pi^2$ and $\int_{S^4} R_{\mathrm{GB}}\boldsymbol{\epsilon} = 64\pi^2 = 32\pi^2\chi(S^4)$ (`G2_verify.py` §1). Consequently:
1. **In `1505.01492` on $S^4$**, **(1.3)** reduces to the two coupled equations
   $$\Lambda_{\mathrm{eff}}^2\,\sigma'(x) = \frac{24\pi^2\mu^4}{\Phi_1}, \qquad \Lambda_{\mathrm{eff}}\,\hat\sigma'(y) = -\frac{48\pi^2 M_{\mathrm{Pl}}^2}{\Phi_2}, \tag{1.8}$$
   whose ratio eliminates both $\ell$ and $\kappa_{\mathrm{ren}}^2$, yielding the exact $S^4$ consistency identity
   $$\frac{\big(\hat\sigma'(y)\big)^2}{\sigma'(x)}\,\frac{\Phi_2^2}{\Phi_1} = 96\pi^2\frac{M_{\mathrm{Pl}}^4}{\mu^4}. \tag{1.9}$$
   This makes `1505.01492` footnote 4 sharp: if both $\sigma$ and $\hat\sigma$ are linear ($\sigma', \hat\sigma'$ constant), **(1.9)** constrains the flux ratio $\Phi_2^2/\Phi_1$ directly, admitting **zero** solutions for generic discrete $(\Phi_1, \Phi_2)$.
2. **In `1606.04958` on $S^4$**, the Gauss–Bonnet constraint is purely topological:
   $$\hat\sigma'(\theta)\,\Phi_2 = -64\pi^2, \qquad (\Delta\Lambda)^2 = \frac{24\pi^2 M_{\mathrm{Pl}}^4 \mu^4}{\sigma'(x)\,\Phi_1} \iff \Lambda_{\mathrm{eff}} = \sqrt{\frac{24\pi^2\mu^4}{\sigma'(x)\,\Phi_1}}. \tag{1.10}$$
   Notably, $\theta$ decouples completely from $V_{\mathrm{vac}}$ on $S^4$, and $(\Delta\Lambda)^2$ leaves the *sign* of $\Delta\Lambda$ unfixed.

---

## 2. Derivation of the Two 4-Form Quantisation Schemes from Primary Sources

### 2.1 Canonical structure, boundary conditions, and Dirac reciprocity

**[ESTABLISHED]** From the Hamiltonian analyses of Bufalo–Klusoň–Oksanen (`1606.01282`), Svesko–Zahariade (`1812.11625` Eq. (3.11) / `canonicalmomenta`), and Track G Eq. (G.4), the 3-form zero modes on a spatial slice $\Sigma$ and their canonically conjugate momenta in **(1.1)** are
$$T_1(\Sigma) = \int_\Sigma A_3, \quad p_1 = \sigma\!\left(\frac{\rho_b}{\mu^4}\right), \qquad T_2(\Sigma) = \int_\Sigma \hat A_3, \quad p_2 = \hat\sigma\!\left(\frac{\kappa^2}{M_{\mathrm{Pl}}^2}\right), \qquad \{T_i, p_j\} = \delta_{ij}. \tag{2.1}$$
In the conventions of **(1.1)** where $\sigma, \hat\sigma$ are dimensionless, $[p_i] = [T_i] = [\Phi_i] = 0$. Coupling the 3-forms to charged $(2+1)$-dimensional membranes $\mathcal{W}_i$ with elementary dimensionless charges $q_i > 0$ and tensions $\mathcal{T}_i > 0$ (`2202.06977` Eq. (7); `2305.02349` Eq. (33); `hep-th/0004134` Eq. (2.7)),
$$S_{\mathrm{mem}} = -\sum_{i=1,2}\left(\mathcal{T}_i\int_{\mathcal{W}_i} d^3\xi\sqrt{-\gamma_i} + q_i\int_{\mathcal{W}_i} A_3^{(i)}\right), \tag{2.2}$$
leads to two distinct quantisation conditions (**[ESTABLISHED]** in Bousso–Polchinski `hep-th/0004134` §2.2 Eqs. (2.6)–(2.16) and Kaloper `2202.06977`, `2305.02349`, `2309.07223`; applied to **(1.1)** here):

- **Scheme A — Quantised conjugate momenta (dual 0-form fluxes):**
  Integrating $\int p_i\,dA_3^{(i)} = \int d(p_i A_3^{(i)}) - \int dp_i \wedge A_3^{(i)}$ and varying $A_3^{(i)}$ yields the local Gauss-law jump across each membrane wall, $dp_i = -q_i\,\delta_1(\mathcal{W}_i)$, so $p_i$ changes across walls in integer multiples of $q_i$:
  $$p_1 = \sigma\!\left(\frac{\rho_b}{\mu^4}\right) = p_{1,0} + n_1 q_1, \qquad p_2 = \hat\sigma\!\left(\frac{\kappa^2}{M_{\mathrm{Pl}}^2}\right) = p_{2,0} + n_2 q_2, \qquad n_1, n_2 \in \mathbb{Z}. \tag{2.3}$$
  Equivalently, in canonical quantisation of a compact $U(1)$ 3-form where large 2-form gauge transformations identify $T_i \sim T_i + \tilde q_i$ with $\tilde q_i = 2\pi/q_i$ and Bloch/$\theta$-angle $\theta_i \in [0, 2\pi)$, the eigenvalues of $\hat p_i = -i\partial/\partial T_i$ are $p_i = (2\pi n_i + \theta_i)/\tilde q_i = n_i q_i + p_{i,0}$ with $p_{i,0} = \theta_i q_i/(2\pi) \in [0, q_i)$. In the Euclidean variational principle with membranes, fixing $p_i$ in each bulk patch requires adding the Duncan–Jensen boundary term (`hep-th/0004134` Eq. (2.4); `2305.02349` Eq. (17)), i.e. **Neumann** boundary conditions on $A_3^{(i)}$ (**Dirichlet** on $p_i$).

- **Scheme B — Quantised integrated 4-form fluxes (Dirac instanton condition):**
  On any closed Euclidean 4-manifold $X$ (such as $S^4$), a closed membrane worldvolume $\mathcal{W}_i = \partial\mathcal{D}_4^+ = -\partial\mathcal{D}_4^-$ divides $X = \mathcal{D}_4^+ \cup \mathcal{D}_4^-$. Single-valuedness of the membrane amplitude $\exp(-i q_i \int_{\mathcal{W}_i} A_3^{(i)}) = \exp(-i q_i \int_{\mathcal{D}_4^+} F_4^{(i)}) = \exp(+i q_i \int_{\mathcal{D}_4^-} F_4^{(i)})$ requires (`hep-th/0004134` Eq. (2.6) **[ESTABLISHED]**)
  $$\Phi_1 = \int_X F_4 = m_1 \tilde q_1, \qquad \Phi_2 = \int_X \hat F_4 = m_2 \tilde q_2, \qquad \tilde q_i \equiv \frac{2\pi}{q_i}, \qquad m_1, m_2 \in \mathbb{Z}. \tag{2.4}$$
  With Dirac reciprocity $\tilde q_i = 2\pi/q_i$, shifting $p_i \to p_i + n_i q_i$ shifts the topological phase $p_i\Phi_i$ by $2\pi n_i m_i \in 2\pi\mathbb{Z}$, leaving $e^{i p_i \Phi_i}$ invariant (`G2_verify.py` §2). Scheme B corresponds to **Dirichlet** boundary conditions on $A_3^{(i)}$ (fixing $\Phi_i$) and **Neumann** (free) variations on $(\rho_b, \kappa^2)$, which is the variational principle required for local sequestering (`1705.08950` §4; `1812.11625` §§1–2 **[ESTABLISHED]**).

### 2.2 Which scheme does the physics support?

We do not assume either scheme; the primary literature separates their regimes sharply:

1. **Pure 4D semiclassical EFT with electric 2-branes only $\implies$ Scheme B is required on closed 4-manifolds; Scheme A's offset $p_{i,0}$ is not fixed by 4D consistency alone.** As Bousso & Polchinski (`hep-th/0004134` §2.2) explicitly note, $\int_X F_4 \in \frac{2\pi}{q}\mathbb{Z}$ (Scheme B) follows from 2-brane quantum mechanics alone, whereas quantising the dual 0-form $p_i$ (Scheme A) has no obvious 4D magnetic $(-2)$-brane derivation, leaving a continuous Schwinger-model-like $\theta$-angle $p_{i,0} \in [0, q_i)$. However, two major caveats restrict Scheme B even in 4D: (i) on an infinite-4-volume Lorentzian spacetime (`1505.01492` §3), $\Phi_i = \int F_4^{(i)}$ diverges, so Scheme B is only well-defined on compact 4-manifolds (e.g. $S^4$) or finite-box regulators; (ii) even if $p_{i,0}$ is a continuous parameter of the 4D theory, fixing it as a superselection $\theta$-angle still puts the theory in Scheme A, so Scheme B requires integrating over continuous $p_i$ with Dirichlet BCs on $A_3^{(i)}$ (`1812.11625`).
2. **UV-complete quantum gravity / string–M-theory embeddings and dynamical membrane-discharge models $\implies$ Scheme A is supported.** In string/M-theory compactifications (`hep-th/0004134` §2.2 Eqs. (2.11)–(2.16) & §2.3 **[ESTABLISHED]**), higher-dimensional magnetic flux quantisation (e.g. M5-brane flux $\int_{K_7} F_7 = 2\pi n$ in M-theory) directly quantises the 4D dual 0-form $p_i = \star F_4^{(i)}$, and the flat background gauge potentials shifting $p_{i,0}$ are dynamical moduli that must be stabilized, enforcing discrete $p_i$ (Scheme A). Likewise, the Absence of Global Symmetries (`1011.5120`, `2304.08512`, `2305.02349` §4 **[ESTABLISHED]**) requires dynamical charged membranes breaking the 3-form global symmetry $d\star F_4 = 0$, whose local junction conditions and Euclidean instanton actions use fixed-$p_i$ bulk patches (Scheme A, `2202.06977`, `2305.02349`, `2309.07223`). Notably, D'Amico, Kaloper, Padilla, Stefanyszyn, Westphal & Zahariade (`1705.08950` §4 **[ESTABLISHED]**) explicitly acknowledge that local sequestering calls for *"non-quantized 4-forms"* in string theory precisely because quantising the dual 0-form momentum disrupts continuous bare-counterterm adjustment.

### 2.3 Theorem 1 (Simultaneous Scheme A + B Overdetermination on $S^4$) **[DERIVED HERE]**

*Suppose both Scheme A **(2.3)** and Scheme B **(2.4)** are imposed simultaneously on a compact Euclidean $S^4$ vacuum saddle of **(1.1)** (or **(1.6)**) with fixed $(p_{i,0}, q_i, \Delta\kappa_{\mathrm{loop}}^2)$ and invertible $\sigma, \hat\sigma$. Then:*
1. *For each $(n_1, n_2) \in \mathbb{Z}^2$ with $\rho_{\mathrm{eff}}(n_1) \equiv \rho_b(n_1) + V_{\mathrm{vac}} > 0$ and $\kappa_{\mathrm{ren}}^2(n_2) > 0$, the bulk equations uniquely determine*
   $$\Phi_1 = \frac{24\pi^2\mu^4\kappa_{\mathrm{ren}}^4(n_2)}{\sigma'(x_{n_1})\big(\rho_b(n_1) + V_{\mathrm{vac}}\big)^2}, \qquad \Phi_2 = -\frac{48\pi^2 M_{\mathrm{Pl}}^2\kappa_{\mathrm{ren}}^2(n_2)}{\hat\sigma'(y_{n_2})\big(\rho_b(n_1) + V_{\mathrm{vac}}\big)}. \tag{2.5}$$
2. *Requiring $(\Phi_1, \Phi_2) = (m_1 \tilde q_1, m_2 \tilde q_2) \in \tilde q_1\mathbb{Z}\times\tilde q_2\mathbb{Z}$ imposes two continuous equations on zero remaining continuous unknowns. Hence classical $S^4$ saddles exist only on an at most countable (Lebesgue measure zero) subset of $V_{\mathrm{vac}} \in \mathbb{R}$.*

**Proof.** Each tuple $(n_1, n_2, m_1, m_2) \in \mathbb{Z}^4$ fixes at most two values of $V_{\mathrm{vac}}$ from $\Phi_1 = m_1 \tilde q_1$ and one value from $\Phi_2 = m_2 \tilde q_2$; the union over $\mathbb{Z}^4$ is countable. (For `1606.04958` on $S^4$, $\hat\sigma'(\theta(n_2)) m_2 \tilde q_2 = -64\pi^2$ is already overdetermined independently of $V_{\mathrm{vac}}$.) Physically, $(T_i, p_i)$ are canonically conjugate, so imposing sharp momentum eigenstates (Neumann BC on $A_3^{(i)}$) and sharp integrated flux displacements (Dirichlet BC on $A_3^{(i)}$) simultaneously is classically inconsistent. Verified explicitly in `G2_verify.py` §2 for $\sigma = \hat\sigma = \tanh$ ($q_1 = q_2 = 0.5$, generic $V_{\mathrm{vac}}$: $m_1 = 497.552$, $m_2 = -223.650$, with zero simultaneous integer solutions across all 9 lattice pairs). $\blacksquare$

---

## 3. Scheme A (Quantised Conjugate Momenta): Exact Reduction to 4-Form Discharge and WGC Bounds

### 3.1 Theorem 2 (Exact Equivalence to Dual 4-Form Discharge and Fixed-Sector Failure) **[DERIVED HERE]**

*Under Scheme A **(2.3)** with smooth locally invertible $\sigma, \hat\sigma$ ($\sigma' \neq 0, \hat\sigma' \neq 0$):*

1. **Exact fixed-sector failure of sequestering:** Holding $(n_1, n_2)$ fixed, $\rho_b(n_1) = \mu^4\sigma^{-1}(p_{1,0} + n_1 q_1)$ and $\kappa^2(n_2) = M_{\mathrm{Pl}}^2\hat\sigma^{-1}(p_{2,0} + n_2 q_2)$ are independent of $V_{\mathrm{vac}}$. Hence for any continuous shift $V_{\mathrm{vac}} \to V_{\mathrm{vac}} + \delta V_{\mathrm{vac}}$ (in both `1505.01492` and `1606.04958`),
   $$\Delta\Lambda(V_{\mathrm{vac}} + \delta V_{\mathrm{vac}}) - \Delta\Lambda(V_{\mathrm{vac}}) = \delta V_{\mathrm{vac}}, \qquad \frac{\partial\Delta\Lambda}{\partial V_{\mathrm{vac}}}\Bigg|_{n_1,n_2} = 1, \qquad \Lambda_{\mathrm{eff}}(V_{\mathrm{vac}} + \delta V_{\mathrm{vac}}) = \frac{\Delta\Lambda(V_{\mathrm{vac}}) + \delta V_{\mathrm{vac}}}{\kappa_{\mathrm{ren}}^2 + \delta\kappa_{\mathrm{loop}}^2}. \tag{3.1}$$
   Sequestering fails completely at fixed $(n_1, n_2)$: 100% of $\delta V_{\mathrm{vac}}$ gravitates.

2. **Exact reduction to Kaloper's nonlinear 4-form discharge (`2202.06977`, `2305.02349`):** Changing variables to $(p_1, p_2) = (\sigma(\rho_b/\mu^4), \hat\sigma(\kappa^2/M_{\mathrm{Pl}}^2))$ with $V_1(p_1) \equiv \mu^4\sigma^{-1}(p_1)$ and $V_2(p_2) \equiv M_{\mathrm{Pl}}^2\hat\sigma^{-1}(p_2)$ maps **(1.1)** + **(2.2)** identically (without approximation) into
   $$S = \int_{\mathcal{M}}\left[\left(\frac{V_2(p_2)}{2}R - V_1(p_1) - \mathcal{L}_m\right)\boldsymbol{\epsilon} + p_1\,dA_3 + p_2\,d\hat A_3\right] + S_{\mathrm{mem}} + S_{\mathrm{bdy}}, \tag{3.2}$$
   which is precisely the generalized unimodular / magnetic-dual 4-form action of Kaloper (`2305.02349` Eq. (27) & (33), `2202.06977` Eq. (10)) with a *single* 4-form $A_3$ screening $\rho_b$ and a decoupled 4-form $\hat A_3$ scanning $\kappa^2$ (note that varying $n_2$ cannot suppress $\Lambda_{\mathrm{eff}}$ without changing Newton's constant, `2202.06977` §2 **[ESTABLISHED]**). Allowing membrane transitions $n_1 \to n_1^*$ to minimize $|\rho_b(n_1) + V_{\mathrm{vac}} - \bar\tau|$ leaves a worst-case residual $|\Delta\Lambda|_{\min} \le \frac{1}{2}\Delta\rho_b(n_1^*)$, where the local grid spacing is
   $$\Delta\rho_b(n_1) \equiv \rho_b(n_1 + 1) - \rho_b(n_1) = V_1(p_1 + q_1) - V_1(p_1) \approx \frac{\mu^4 q_1}{\sigma'(x)}. \tag{3.3}$$

3. **Exact mapping to Kaloper–Westphal (`2309.07223`) and local convexity condition:** By the inverse-function theorem (`G2_verify.py` §2),
   $$V_1'(p_1) = \frac{\mu^4}{\sigma'(x)}, \qquad V_1''(p_1) = -\frac{\mu^4\sigma''(x)}{\big(\sigma'(x)\big)^3}. \tag{3.4}$$
   A locally positive-energy (non-ghost, convex) dual 4-form kinetic term $-\frac{Z_{\mathrm{eff}}}{2\cdot 4!}F_4^2$ with $Z_{\mathrm{eff}}(x) = [V_1''(p_1)]^{-1} > 0$ requires
   $$\frac{\sigma''(x)}{\sigma'(x)} < 0 \qquad (\text{convexity condition } V_1''(p_1) > 0). \tag{3.5}$$
   Expanding $V_1(p_1) = V_1(p_{1,0}) + V_1'\,\delta p_1 + \frac{1}{2}V_1''\,(\delta p_1)^2 + \cdots$ and setting $\lambda \equiv \delta p_1 / (2\sqrt{Z_{\mathrm{eff}}})$ (where $Z_{\mathrm{eff}} = |\sigma'|^3/(\mu^4|\sigma''|)$) maps **(3.2)** *exactly* to Kaloper–Westphal (`2309.07223` Eqs. (20), (25), (38)) with $\frac{1}{2}|V_1''|(\delta p_1)^2 = 2\lambda^2$, canonically normalized physical membrane charge $\mathcal{Q}_1^{\mathrm{phys}} = q_1/\sqrt{Z_{\mathrm{eff}}} = q_1\mu^2\sqrt{|\sigma''|/|\sigma'|^3}$ (mass dimension 2), jump $\Delta\lambda = \frac{1}{2}\mathcal{Q}_1^{\mathrm{phys}}$, effective linear slope $c_{1,\mathrm{eff}} M_{\mathrm{UV}}^2 = 2\mu^2\sqrt{|\sigma'/\sigma''|}$, step size
   $$\Delta\rho_b(x) = \frac{1}{2}\,c_{1,\mathrm{eff}} M_{\mathrm{UV}}^2\,\mathcal{Q}_1^{\mathrm{phys}} = \mu^2\sqrt{\frac{|\sigma'(x)|}{|\sigma''(x)|}}\,\mathcal{Q}_1^{\mathrm{phys}}(x), \tag{3.6}$$
   and Kaloper–Westphal bounce-slope parameter (`2309.07223` Eq. (28) & Eq. (38), $\gamma_{\mathrm{WGC}} \equiv M_{\mathrm{Pl}}\mathcal{Q}_1^{\mathrm{phys}}/\mathcal{T}_1$)
   $$|q_{\mathrm{KW}}| = \frac{4 M_{\mathrm{Pl}}^2 \Delta\rho_b}{3\mathcal{T}_1^2} = \frac{4}{3}\,\gamma_{\mathrm{WGC}}^2\,\frac{\mu^2}{\mathcal{Q}_1^{\mathrm{phys}}}\sqrt{\frac{|\sigma'(x)|}{|\sigma''(x)|}}. \tag{3.7}$$

### 3.2 Representative $(\sigma, \hat\sigma)$ spectra and conditional magnetic-WGC step bounds

**[ESTABLISHED]** From `2309.07223` primary text, the 4D membrane electric and magnetic WGC inequalities are:
- Exact-$G_N$ form (`2309.07223` Eqs. (12)–(13), citing `hep-th/0601001` and `1512.03768`):
  $$\frac{\mathcal{Q}}{\mathcal{T}} \ge \sqrt{G_N} = \frac{1}{\sqrt{8\pi}\,M_{\mathrm{Pl}}}, \qquad M_{\mathrm{UV}} \le \frac{\mathcal{Q}^{1/3}}{G_N^{1/6}} \iff \mathcal{Q} \ge \frac{M_{\mathrm{UV}}^3}{\sqrt{8\pi}\,M_{\mathrm{Pl}}}. \tag{3.8a}$$
- Planck-normalized form used in `2309.07223` §4 Eqs. (30)–(31) (dropping $\sqrt{8\pi} \approx 5.01$):
  $$M_{\mathrm{Pl}}\frac{\mathcal{Q}}{\mathcal{T}} \ge 1, \qquad \mathcal{Q} M_{\mathrm{Pl}} \ge M_{\mathrm{UV}}^3. \tag{3.8b}$$

**Conditional WGC Step-Size Bound [DERIVED HERE]:** Assume (i) Scheme A quantisation **(2.3)**, (ii) convexity **(3.5)** and validity of the local quadratic truncation over one step ($\Delta x \equiv q_1/|\sigma'| \ll |\sigma'/\sigma''|$, i.e. $(\mathcal{Q}_1^{\mathrm{phys}}/\mu^2)\sqrt{|\sigma''/\sigma'|} \ll 1$), and (iii) that the magnetic WGC **(3.8)** applies to the locally canonically normalized charge $\mathcal{Q}_1^{\mathrm{phys}}(x)$. Substituting **(3.8)** into **(3.6)** yields
$$\Delta\rho_b(x) \ge \frac{\mu^2 M_{\mathrm{UV}}^3}{M_{\mathrm{Pl}}}\sqrt{\frac{|\sigma'(x)|}{|\sigma''(x)|}} \quad \text{[Eq. (31)]}, \qquad \Delta\rho_b(x) \ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{8\pi}\,M_{\mathrm{Pl}}}\sqrt{\frac{|\sigma'(x)|}{|\sigma''(x)|}} \quad \text{[Eq. (13)]}. \tag{3.9}$$

Evaluating **(3.3)**–**(3.9)** across all representative nonlinear couplings (`G2_verify.py` §3) gives:

| Coupling $\sigma(x)$ ($a,\alpha > 0$) | Lattice $\rho_b(n_1)/\mu^4$ ($p_1 = p_{1,0} + n_1 q_1$) | Convex branch ($V_1'' > 0$) | Bare step $\Delta\rho_b/\mu^4$ | $\sqrt{\|\sigma'/\sigma''\|}$ | WGC step bound $\Delta\rho_b$ (Eq. 31) | Domain / ceiling obstruction |
|---|---|---|---|---|---|---|
| **Power law** $a x^p$ (odd $p \ge 3$) | $\operatorname{sgn}(p_1)\|p_1/a\|^{1/p}$ | $x < 0$ ($V_{\mathrm{vac}} > 0$) | $\approx \frac{q_1}{p a \|x\|^{p-1}}$ (widens to $(q_1/a)^{1/p}$ at $x=0$) | $\sqrt{\frac{\|x\|}{p-1}}$ (**grows** with $\|x\|$) | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{M_{\mathrm{Pl}}}\sqrt{\frac{\|x\|}{p-1}}$ | None ($p_1 \in \mathbb{R}$), but WGC step *grows* at large $\|V_{\mathrm{vac}}\|$ |
| **Exponential** $a e^{\alpha x}$ | $\frac{1}{\alpha}\ln(p_1/a)$ ($p_1 > 0$) | None for $+\alpha$; all $x$ for $-\alpha$ | $\frac{1}{\alpha}\ln(1 + q_1/p_1)$ | $\frac{1}{\sqrt{\alpha}}$ ($e^{-\alpha x}$ **cancels!**) | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{\alpha}\,M_{\mathrm{Pl}}}$ | Hard floor $\rho_b \ge \frac{\mu^4}{\alpha}\ln(q_1/a)$: large $V_{\mathrm{vac}} > 0$ unscreenable! |
| **Odd $\sinh$** $a\sinh(\alpha x)$ | $\frac{1}{\alpha}\operatorname{arsinh}(p_1/a)$ | $x < 0$ ($V_{\mathrm{vac}} > 0$) | $\approx \frac{q_1}{a\alpha\cosh(\alpha x)}$ | $\frac{1}{\sqrt{\alpha\|\tanh(\alpha x)\|}} \ge \frac{1}{\sqrt{\alpha}}$ | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{\alpha}\,M_{\mathrm{Pl}}}$ | None ($p_1 \in \mathbb{R}$), uniform WGC floor |
| **Bounded $\tanh$** $a\tanh(\alpha x)$ | $\frac{1}{\alpha}\operatorname{artanh}(p_1/a)$ ($\|p_1\| < a$) | $x > 0$ ($V_{\mathrm{vac}} < 0$) | $\approx \frac{q_1}{a\alpha}\cosh^2(\alpha x)$ (**diverges** as $\|p_1\| \to a$) | $\frac{1}{\sqrt{2\alpha\|\tanh(\alpha x)\|}} \ge \frac{1}{\sqrt{2\alpha}}$ | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{2\alpha}\,M_{\mathrm{Pl}}}$ | **Finite lattice** ($N_1 \le \lfloor 2a/q_1\rfloor + 1$): hard $\|V_{\mathrm{vac}}\|$ ceiling |
| **Bounded $\arctan$** $a\arctan(\alpha x)$ | $\frac{1}{\alpha}\tan(p_1/a)$ ($\|p_1\| < \frac{\pi a}{2}$) | $x > 0$ ($V_{\mathrm{vac}} < 0$) | $\approx \frac{q_1}{a\alpha}(1+\alpha^2 x^2)$ (**diverges** as $\|p_1\| \to \frac{\pi a}{2}$) | $\sqrt{\frac{1+\alpha^2 x^2}{2\alpha^2\|x\|}} \ge \frac{1}{\sqrt{\alpha}}$ (min at $\|x\|=1/\alpha$) | $\ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{\alpha}\,M_{\mathrm{Pl}}}$ | **Finite lattice** ($N_1 \le \lfloor \pi a/q_1\rfloor + 1$): hard $\|V_{\mathrm{vac}}\|$ ceiling |

Two striking quantitative results follow directly from **(3.9)** (`G2_verify.py` §3):
1. **Cancellation of naive nonlinear step-shrinking:** For $\sigma(x) = a e^{\alpha x}$ (or $\sinh(\alpha x)$, $x^p$), fixing bare $q_1$ naively shrinks $\Delta\rho_b \propto 1/\sigma'(x)$ at large $|x|$. However, $Z_{\mathrm{eff}}(x) = |\sigma'|^3/(\mu^4|\sigma''|)$ grows even faster, so $\mathcal{Q}_1^{\mathrm{phys}} = q_1/\sqrt{Z_{\mathrm{eff}}}$ shrinks faster than $\Delta\rho_b$: for $e^{\alpha x}$ the factor $e^{-\alpha x}$ cancels *identically* from $\Delta\rho_b/\mathcal{Q}_1^{\mathrm{phys}} = \mu^2/\sqrt{\alpha}$, and for $x^p$ the ratio *grows* as $\sqrt{|x|/(p-1)}$.
2. **Quantitative WGC gap problem (single $\rho_b$-coupled 4-form):** Setting natural $\mu = M_{\mathrm{UV}}$ and $\sqrt{|\sigma'/\sigma''|} \sim O(1)$:
   - $M_{\mathrm{UV}} = 1\,\mathrm{GeV}$: $\Delta\rho_b / \rho_{\Lambda,\mathrm{obs}} \ge 10^{28.22}$ (Eq. 31) / $10^{27.52}$ (Eq. 13).
   - $M_{\mathrm{UV}} = 1\,\mathrm{TeV}$: $\Delta\rho_b / \rho_{\Lambda,\mathrm{obs}} \ge 10^{43.22}$ (Eq. 31) / $10^{42.52}$ (Eq. 13).
   - $M_{\mathrm{UV}} = 10^{10}\,\mathrm{GeV}$: $\Delta\rho_b / \rho_{\Lambda,\mathrm{obs}} \ge 10^{78.22}$ (Eq. 31) / $10^{77.52}$ (Eq. 13).
   - $M_{\mathrm{UV}} = M_{\mathrm{Pl}}$: $\Delta\rho_b / \rho_{\Lambda,\mathrm{obs}} \ge 10^{120.15}$ (Eq. 31) / $10^{119.45}$ (Eq. 13).
   Trying to shrink **(3.9)** by dialing $|\sigma''/\sigma'| \gg 1$ breaks the local quadratic truncation once $\sqrt{|\sigma'/\sigma''|} \lesssim \mathcal{Q}_1^{\mathrm{phys}}/\mu^2$ (effectively lowering the coupling scale of $\sigma$ below $M_{\mathrm{UV}}$); even at that breakdown edge, $\Delta\rho_b \sim (\mathcal{Q}_1^{\mathrm{phys}})^2 \ge M_{\mathrm{UV}}^6/M_{\mathrm{Pl}}^2$, which is still $10^{27.83}\,\rho_{\Lambda,\mathrm{obs}}$ at $M_{\mathrm{UV}} = 1\,\mathrm{TeV}$ (`G2_verify.py` §3). Moreover, achieving Kaloper–Westphal's non-anthropic attractor $|q_{\mathrm{KW}}| < 1$ in **(3.7)** with $\gamma_{\mathrm{WGC}} \ge 1$ and $\mathcal{Q}_1^{\mathrm{phys}} \le M_{\mathrm{UV}}^2 \le \mu^2$ requires $\sqrt{|\sigma'/\sigma''|} < \frac{3}{4}\mathcal{Q}_1^{\mathrm{phys}}/(\mu^2\gamma_{\mathrm{WGC}}^2) \le \frac{3}{4}$. Thus Scheme A **reduces local sequestering to a single-flux 4-form discharge model with the Bousso–Polchinski gap problem**, which can only reach $\rho_{\Lambda,\mathrm{obs}}$ without tuning $p_{1,0}$ by introducing $\ge 2$ incommensurate $\rho_b$-coupled 4-forms (`2202.06977`, `2305.02349`, `2309.07223` **[ESTABLISHED]**).

---

## 4. Scheme B (Quantised Integrated Fluxes): Exact Radiative-Shift Formulas, Fold Catastrophes, and Necessary & Sufficient Stability Conditions

In Scheme B **(2.4)**, $(\Phi_1, \Phi_2) = (m_1 \tilde q_1, m_2 \tilde q_2)$ are discrete integers while $(\rho_b, \kappa^2)$ remain continuous variables. Three distinct physical regimes must be separated carefully.

### 4.1 Regime B1 (`1505.01492` fixed $\kappa_{\mathrm{ren}}^2$ / general cosmology) and Regime B3 (`1606.04958` GB) **[DERIVED HERE]**

Holding $\Phi_1 = m_1 \tilde q_1$, $\Phi_2 = m_2 \tilde q_2$, $\bar\tau$, and $\kappa_{\mathrm{ren}}^2$ (and $\kappa^2$, hence $C$) fixed, **(1.4)** defines $\Delta\Lambda(V_{\mathrm{vac}})$ implicitly via
$$\Delta\Lambda\,\sigma'\!\left(\frac{\Delta\Lambda + \bar\tau - V_{\mathrm{vac}}}{\mu^4}\right) = C \equiv -\frac{\mu^4}{2}\frac{\kappa_{\mathrm{ren}}^2\hat\sigma'(y)}{M_{\mathrm{Pl}}^2}\frac{m_2\tilde q_2}{m_1\tilde q_1}. \tag{4.1}$$
In `1606.04958` Gauss–Bonnet vacuum **(1.7)**, holding $(\Phi_1, \Phi_2, \theta)$ fixed gives instead
$$(\Delta\Lambda)^2\,\sigma'\!\left(\frac{\Delta\Lambda + \bar\tau - V_{\mathrm{vac}}}{\mu^4}\right) = C_{\mathrm{GB}} \equiv -\frac{3}{8} M_{\mathrm{Pl}}^4 \mu^4 \hat\sigma'(\theta)\frac{m_2\tilde q_2}{m_1\tilde q_1}. \tag{4.2}$$
Implicit differentiation with respect to $V_{\mathrm{vac}}$ (`G2_verify.py` §4) yields the **exact** infinitesimal and finite-shift laws (setting $\varepsilon_\sigma \equiv \frac{\Delta\Lambda}{\mu^4}\frac{\sigma''(x)}{\sigma'(x)}$):
$$\frac{\partial\Delta\Lambda}{\partial V_{\mathrm{vac}}}\Bigg|_{\text{B1}} = \frac{\varepsilon_\sigma}{1 + \varepsilon_\sigma}, \qquad \frac{\Delta\Lambda_f}{\Delta\Lambda_i} = \frac{\sigma'(x_i)}{\sigma'(x_f)} \qquad \text{(1505.01492, fixed }\kappa_{\mathrm{ren}}^2\text{)}, \tag{4.3a}$$
$$\frac{\partial\Delta\Lambda}{\partial V_{\mathrm{vac}}}\Bigg|_{\text{B3}} = \frac{\tfrac{1}{2}\varepsilon_\sigma}{1 + \tfrac{1}{2}\varepsilon_\sigma}, \qquad \frac{\Delta\Lambda_f}{\Delta\Lambda_i} = \sqrt{\frac{\sigma'(x_i)}{\sigma'(x_f)}} \qquad \text{(1606.04958 GB)}, \tag{4.3b}$$
where $x_f = x_i - \frac{\delta V_{\mathrm{vac}}}{\mu^4} + \frac{\Delta\Lambda_f - \Delta\Lambda_i}{\mu^4}$.

Notice two immediate structural facts:
1. **Discreteness of $(\Phi_1, \Phi_2)$ alone does not spoil local sequestering at fixed $(m_1, m_2)$:** $(m_1, m_2)$ enter only through the constant $C$ (or $C_{\mathrm{GB}}$); the radiative leakage **(4.3)** is identical to the continuum theory of `1505.01492`, and on $S^4$ with observed $\Lambda_{\mathrm{eff}}/M_{\mathrm{Pl}}^2 \approx 7.1 \times 10^{-121}$ (at $q_1 = q_2 = 1$, $\mu = M_{\mathrm{Pl}}$, $\sigma' = \hat\sigma' = 1$), the discrete flux integers are huge ($m_1 \approx 10^{241.87}$, $|m_2| \approx 10^{122.03}$; `G2_verify.py` §4), so $m_2/m_1 \in \mathbb{Q}$ densely populates $\Delta\Lambda$.
2. **However, nonlinear $\sigma'' \neq 0$ produces exact finite-shift blow-ups, critical spikes, and fold catastrophes** whenever $\sigma'(x)$ fails uniform two-sided bounds! Setting dimensionless $z \equiv \Delta\Lambda/\mu^4$, $v \equiv (V_{\mathrm{vac}} - \bar\tau)/\mu^4$, $c \equiv C/\mu^4 = 10^{-122}$ (verified to 60 decimal digits in `G2_verify.py` §4):

| Coupling $\sigma(x)$ | Exact implicit equation ($z\,\sigma'(z-v) = c$) | Closed-form / 60-digit behavior at $c = 10^{-122}$ | Failure mode |
|---|---|---|---|
| **Exponential** $e^{x}$ | $z\,e^{z-v} = c$ | Exact Lambert $W$: $z = W(c\,e^v)$. At $v=1$: $z/c = 2.71828$. At $v = 300 > v_{\mathrm{crit}} = \ln(1/c) \approx 280.92$: $z = 16.294$ (**$+123.2$ dex explosion** to $z \sim v$!). | Exponential blow-up for $v \gtrsim \ln(1/c)$ |
| **Bounded $\tanh$** $\tanh(x)$ | $z\,\operatorname{sech}^2(z-v) = c$ | At $v=1$: $z/c = 2.3811$. At $v = +200 > \frac{1}{2}\ln(1/c) \approx 140.46$: $z = 56.829$ (**$+123.8$ dex explosion**!). For $v < 0$: exact **saddle-node fold** ($\sinh(2w) = 1/c$, $1+\varepsilon_\sigma=0$) at $v_{\mathrm{fold}} = -140.30426$, $z_{\mathrm{fold}} = 0.50000$; **no real solution** for $v < v_{\mathrm{fold}}$! | Positive-$v$ blow-up AND negative-$v$ **fold catastrophe** |
| **Bounded $\arctan$** $\arctan(x)$ | $\frac{z}{1+(z-v)^2} = c$ | Exact quadratic: $z_\pm = \frac{1+2cv\mp\sqrt{1+4cv-4c^2}}{2c}$. For $|cv| \ll 1$, $z_- \approx c(1+v^2)$. At $v = 10^{60}$ (e.g. $M_{\mathrm{Pl}}^4/\mathrm{TeV}^4$): $z_- = 0.01$ (**$+120.0$ dex amplification**!). Exact fold at $v_{\mathrm{fold}} = c - \frac{1}{4c}$ (discriminant $= 0$). | Algebraic $v^2$ amplification AND negative-$v$ **fold catastrophe** |
| **Power law** $x^3$ | $3z(z-v)^2 = c$ | At $v = 1$: $z = 3.333\times 10^{-123}$. At $v = 0$ ($\sigma'(0) = 0$ critical point): $z = (c/3)^{1/3} = 1.494\times 10^{-41}$ (**$+81.65$ dex spike**!). Large $\|v\|$: $z \approx c/(3v^2)$. | Critical-point **spike** at $V_{\mathrm{vac}} = \bar\tau$ |
| **Globally stable** $c_0 x + \epsilon\tanh(x)$ ($c_0=1,\epsilon=0.5$) | $z(1 + 0.5\operatorname{sech}^2(z-v)) = c$ | $\sup_{x\in\mathbb{R}}\|\sigma''/\sigma'\| = 0.29193$. Across $v \in [-10^{100}, +10^{100}]$, $z(v)/z(0) \in [1.000, 1.500] \subset [1/1.5, 1.5]$ with unique root everywhere! | None in Scheme B1/B3 (see Remark on `1604.04000` below) |

*(In Regime B3 / `1606.04958` GB, the identical failure modes occur with square-root exponents: e.g., $e^x$ explodes at $v_{\mathrm{crit}} = 2\ln(\mu^4/\Delta\Lambda_0)$, $\tanh x$ folds at $v_{\mathrm{fold}} \approx -\ln(\mu^4/\Delta\Lambda_0)$, $\arctan x$ amplifies linearly by $|v|$, and $x^3$ spikes to $(c_{\mathrm{GB}}/3)^{1/4}$.)*

### 4.2 Theorem 3 (Necessary and Sufficient Conditions for Radiative Stability in Scheme B) **[DERIVED HERE]**

*Fix $C > 0$, $\bar\tau \in \mathbb{R}$, $\mu > 0$, a multiplicative stability tolerance $M \ge 1$, and $\sigma \in C^2(\mathbb{R})$.*

1. **Global UV stability ($V_{\mathrm{vac}} \in \mathbb{R}$):** *Equation **(4.1)** admits a continuous positive solution branch $\Delta\Lambda : \mathbb{R} \to (0, \infty)$ satisfying $M^{-1} \le \Delta\Lambda(V_2)/\Delta\Lambda(V_1) \le M$ for all $V_1, V_2 \in \mathbb{R}$ **if and only if** there exist constants $0 < m_1 \le m_2 < \infty$ with $m_2/m_1 \le M$ such that*
   $$0 < m_1 \le \sigma'(x) \le m_2 < \infty \qquad \forall\,x \in \mathbb{R}. \tag{4.4}$$
   *Under **(4.4)**, every positive root lies in $[C/m_2, C/m_1]$, and uniqueness (absence of fold bifurcations $1 + \varepsilon_\sigma = 0$ for all $V_{\mathrm{vac}} \in \mathbb{R}$) is guaranteed whenever $\frac{C}{m_1\mu^4}\sup_{x\in\mathbb{R}}\big(-\sigma''(x)/\sigma'(x)\big) < 1$.*
2. **Finite-cutoff UV stability ($|V_{\mathrm{vac}} - V_0| \le M_{\mathrm{UV}}^4$, $U \equiv M_{\mathrm{UV}}^4/\mu^4$):** *On the shifted domain $I_U = [x_0 - U, x_0 + U]$, stability within factor $M$ holds **if and only if** $\sigma'$ has constant sign on $I_U$ and $\sup_{I_U}|\sigma'| / \inf_{I_U}|\sigma'| \le M$ (with $1 + \varepsilon_\sigma > 0$ along the branch).*
3. **Corollary 3A (No bounded $\sigma$ is globally stable):** *If $\sigma$ is bounded on $\mathbb{R}$ (including $\tanh$ and $\arctan$), then $\int_{-\infty}^\infty \sigma'(x)\,dx < \infty$, forcing $\inf_{x\in\mathbb{R}} \sigma'(x) = 0$ and violating **(4.4)**.*
4. **Corollary 3B (Collision with `1604.04000` global tunneling stability):** *No $C^1$ function $\sigma : \mathbb{R} \to \mathbb{R}$ can simultaneously satisfy **(4.4)** globally and Kaloper–Padilla–Stefanyszyn's vacuum-decay stability condition $\sigma'(x)/\sigma(x) > 0$ (`1604.04000` Eq. (17) **[ESTABLISHED]**) for all $x \in \mathbb{R}$.*

**Proof.**
*(1) Necessity:* If $\Delta\Lambda(V_{\mathrm{vac}}) \in [\Delta\Lambda_{\min}, \Delta\Lambda_{\max}]$ is continuous with $\Delta\Lambda_{\max}/\Delta\Lambda_{\min} \le M$, then $x(V_{\mathrm{vac}}) = (\Delta\Lambda(V_{\mathrm{vac}}) + \bar\tau - V_{\mathrm{vac}})/\mu^4 \to \mp\infty$ as $V_{\mathrm{vac}} \to \pm\infty$, so $x : \mathbb{R} \to \mathbb{R}$ is surjective by the Intermediate Value Theorem. Hence for every $x \in \mathbb{R}$, $\sigma'(x) = C/\Delta\Lambda(V_{\mathrm{vac}}) \in [C/\Delta\Lambda_{\max}, C/\Delta\Lambda_{\min}] \equiv [m_1, m_2]$ with $m_2/m_1 \le M$.
*Sufficiency:* Under **(4.4)**, $g(z) = z\,\sigma'(z-v)$ satisfies $g(0) = 0$ and $g(z) \ge m_1 z \to \infty$, so a root $z > 0$ exists for every $v \in \mathbb{R}$, and every positive root obeys $c/m_2 \le z \le c/m_1$, giving $\Delta\Lambda(V_2)/\Delta\Lambda(V_1) \le m_2/m_1 \le M$. Uniqueness follows from $g'(z) = \sigma'(z-v)[1 + z\sigma''/\sigma'] > 0$ on $[c/m_2, c/m_1]$ when $(c/m_1)\sup(-\sigma''/\sigma') < 1$.
*(2)* Identical on $I_U$ (making `1505.01492` §2 and `1606.04958` §1's informal smoothness condition exact). *(3)* Immediate from integrability of $\sigma' \ge m_1 > 0$. *(4)* From **(4.4)**, for $x < -\sigma(0)/m_1$ we have $\sigma(x) \le \sigma(0) + m_1 x < 0$ while $\sigma'(x) \ge m_1 > 0$, so $\sigma'(x)/\sigma(x) < 0$ (verified numerically in `G2_verify.py` §4; on any *finite* interval $I_U$, shifting $\sigma(x) \to \sigma(x) + d_0$ with $d_0 > -\inf_{I_U}\sigma$ restores $\sigma'/\sigma > 0$ on $I_U$). $\blacksquare$

### 4.3 Theorem 4 (Coupled $S^4$ Newton's-Constant Instability in Regime B2) **[DERIVED HERE]**

*In `1505.01492` on compact Euclidean $S^4$, **both** flux equations **(1.8)** hold simultaneously at fixed $(\Phi_1, \Phi_2) = (m_1\tilde q_1, m_2\tilde q_2)$, determining both $\Lambda_{\mathrm{eff}}(V_{\mathrm{vac}})$ and $\kappa_{\mathrm{ren}}^2(V_{\mathrm{vac}})$. Differentiating **(1.8)** with respect to $V_{\mathrm{vac}}$ (`G2_verify.py` §4) yields the exact coupled linear response:*
$$\frac{1}{\Lambda_{\mathrm{eff}}}\frac{d\Lambda_{\mathrm{eff}}}{dV_{\mathrm{vac}}} = \frac{\dfrac{1}{\mu^4}\dfrac{\sigma''(x)}{\sigma'(x)}}{2 + \varepsilon_\sigma\left(1 - \dfrac{M_{\mathrm{Pl}}^2}{\kappa_{\mathrm{ren}}^2}\dfrac{\hat\sigma'(y)}{\hat\sigma''(y)}\right)}, \qquad \frac{d\kappa_{\mathrm{ren}}^2}{dV_{\mathrm{vac}}} = -M_{\mathrm{Pl}}^2\frac{\hat\sigma'(y)}{\hat\sigma''(y)}\,\frac{1}{\Lambda_{\mathrm{eff}}}\frac{d\Lambda_{\mathrm{eff}}}{dV_{\mathrm{vac}}}. \tag{4.5}$$
*Consequently:*
1. *For generic nonlinear $\hat\sigma$ ($\hat\sigma''/\hat\sigma' \sim O(1)$) and $\Delta\Lambda \ll \mu^4$, $\delta\Lambda_{\mathrm{eff}}/\Lambda_{\mathrm{eff}} \approx \frac{1}{2}\frac{\sigma''}{\sigma'}\frac{\delta V_{\mathrm{vac}}}{\mu^4}$ (square-root sensitivity, as in `1606.04958`), while Newton's constant shifts by $\delta\kappa_{\mathrm{ren}}^2/M_{\mathrm{Pl}}^2 \approx -\frac{1}{2}\frac{\hat\sigma'}{\hat\sigma''}\frac{\sigma''}{\sigma'}\frac{\delta V_{\mathrm{vac}}}{\mu^4} \sim O(1)$ when $\delta V_{\mathrm{vac}} \sim \mu^4$.*
2. *In the nearly linear $\hat\sigma$ limit ($\hat\sigma''(y) \to 0$ with $\sigma''(x) \neq 0$),*
   $$\lim_{\hat\sigma'' \to 0}\frac{d\Lambda_{\mathrm{eff}}}{dV_{\mathrm{vac}}} = 0, \qquad \lim_{\hat\sigma'' \to 0}\frac{d\kappa_{\mathrm{ren}}^2}{dV_{\mathrm{vac}}} = +\frac{1}{\Lambda_{\mathrm{eff}}}. \tag{4.6}$$
   *Thus making $\hat\sigma$ nearly linear on $S^4$ locks $\Lambda_{\mathrm{eff}}$ and $\rho_b$ rigidly, diverting the entire UV shift $\delta V_{\mathrm{vac}}$ into a $\sim 1/\Lambda_{\mathrm{eff}} \sim 10^{122}\,\delta V_{\mathrm{vac}}/M_{\mathrm{Pl}}^2$ destabilization of Newton's constant!*
3. *In `1606.04958` Gauss–Bonnet on $S^4$ **(1.10)**, $M_{\mathrm{Pl}}^2$ is fixed and $\hat\sigma'(\theta)\Phi_2 = -64\pi^2$ is independent of $V_{\mathrm{vac}}$, so $\delta\theta = 0$ and the $G_N$ instability **(4.6)** is completely absent.*

---

## 5. Covariant Phase-Space Holonomy Across Discrete Membrane Cycles (Extending P4-T1 Theorem 5)

In P4-T1 Theorem 5 (`T1_zero_mode_no_go.md` §6, Eqs. (6.2)–(6.4) **[DERIVED HERE]**), on the assumed Track G canonical chart $(s_{\mathrm{mod}}, X; \eta, K)$ ($\omega_{\mathrm{bi}} = dX\wedge ds_{\mathrm{mod}} + dK\wedge d\eta$, $X = -S_{\mathrm{dS}} < 0$, $K = \kappa_{\mathrm{ren}}^2 > 0$, $\beta = \sqrt{-X/(2K)}$), the frozen-$\eta$ unit-Killing-lapse flow $v_1 = \beta^{-1}\partial_{s_{\mathrm{mod}}}$ has non-closed contraction $\alpha_1 \equiv \iota_{v_1}\omega_{\mathrm{bi}} = -\beta^{-1}dX$ with curvature 2-form $d\alpha_1 = -\frac{1}{2K\beta}\,dK\wedge dX \neq 0$. We extend this result to discrete membrane cycles in both `1505.01492` and `1606.04958`.

### 5.1 Theorem 5 (Exact Killing-Form Holonomy in `1505.01492` and Persistence in `1606.04958`) **[DERIVED HERE]**

1. **Exact closed-loop holonomy in `1505.01492`:** Let $\mathcal{D} = [S_1, S_2] \times [K_1, K_2]$ ($0 < S_1 < S_2$, $0 < K_1 < K_2$, with $S \equiv -X = S_{\mathrm{dS}}$) be any counterclockwise cycle in the $(S, K)$ plane formed by sequential $A_3$- and $\hat A_3$-membrane nucleations changing $(p_1, p_2)$ discretely. On the assumed Track G chart, the line integral and Stokes area integral agree identically (`G2_verify.py` §5):
   $$\mathcal{H}_{\mathrm{KPSZ}}(\mathcal{D}) \equiv \oint_{\partial\mathcal{D}} \iota_{v_1}\omega_{\mathrm{bi}} = \iint_{\mathcal{D}} d(\iota_{v_1}\omega_{\mathrm{bi}}) = -2\sqrt{2}\big(\sqrt{K_2} - \sqrt{K_1}\big)\big(\sqrt{S_2} - \sqrt{S_1}\big) \neq 0. \tag{5.1}$$
   Physically, along each fixed-$K$ leg $\int_{S_1}^{S_2} \beta^{-1}dS = \int_{S_1}^{S_2} T_{\mathrm{GH}}(S, K)\,dS$ is the Killing thermodynamic work $\Delta E_{\mathrm{Killing}}(K)$, so $\mathcal{H}_{\mathrm{KPSZ}}(\mathcal{D}) = \Delta E_{\mathrm{Killing}}(K_1) - \Delta E_{\mathrm{Killing}}(K_2)$ is the irreducible Killing-energy holonomy defect. For an elementary small plaquette $(\Delta S, \Delta K)$, $\mathcal{H}_{\mathrm{KPSZ}} = -\frac{\Delta S\,\Delta K}{\sqrt{2 K_1 S_1}} + O(\Delta^3)$.

2. **Exact Wald entropy, 2D symplectomorphism, and persistent non-integrability in `1606.04958` (Gauss–Bonnet):**
   Evaluating the Wald entropy $S_{\mathrm{Wald}} = -2\pi\int_{\mathcal{B}} \frac{\partial\mathcal{L}}{\partial R_{\mu\nu\rho\sigma}}\varepsilon_{\mu\nu}\varepsilon_{\rho\sigma}\,dA$ directly from the $\mathrm{dS}_4$ Riemann tensor (`G2_verify.py` §5; consistent with Jacobson–Myers `hep-th/9305016` **[ESTABLISHED]**) yields
   $$S_{\mathrm{Wald}}^{\mathrm{GB}}(\rho_{\mathrm{eff}}, \theta) = \frac{24\pi^2 M_{\mathrm{Pl}}^4}{\rho_{\mathrm{eff}}} + 64\pi^2\theta \equiv S_{\mathrm{EH}}(\rho_{\mathrm{eff}}) + 64\pi^2\theta, \tag{5.2}$$
   which satisfies the exact static-patch Iyer–Wald first law $-\beta(\delta H_\xi^{(1)} + \delta H_\xi^{(2)}) = \delta S_{\mathrm{Wald}}^{\mathrm{GB}}$ (where $\delta H_\xi^{(1)} = V_\xi\delta\rho_b$ and $\delta H_\xi^{(2)} = -R_{\mathrm{GB}} V_\xi\delta\theta = -\frac{24}{\ell^4}V_\xi\delta\theta$). The Type-2 generating function $F_2 = p_1(X_{\mathrm{GB}}, \theta)T_1 + p_2(\theta)T_2$ with $X_{\mathrm{GB}} \equiv -S_{\mathrm{Wald}}^{\mathrm{GB}}$ defines a global 2D symplectomorphism $(T_1, p_1; T_2, p_2) \mapsto (s_{\mathrm{mod}}, X_{\mathrm{GB}}; \eta_{\mathrm{GB}}, \theta)$ ($J^T\Omega J = \Omega$, $\det J = 1$) with $\dot s_{\mathrm{mod}} = 1/\beta$ and $\dot\eta_{\mathrm{GB}} = 0$ (`G2_verify.py` §5).

   Because $\beta(X_{\mathrm{GB}}, \theta) = \sqrt{-(X_{\mathrm{GB}} + 64\pi^2\theta)/(2 M_{\mathrm{Pl}}^2)}$ **still depends on $\theta$ at fixed $X_{\mathrm{GB}}$** despite $M_{\mathrm{Pl}}^2$ being fixed, the unit-Killing-lapse flow $v_1 = \beta^{-1}\partial_{s_{\mathrm{mod}}}$ ($\dot\eta_{\mathrm{GB}} = 0$) remains **strictly non-Hamiltonian**:
   $$d(\iota_{v_1}\omega_{\mathrm{GB}}) = -\frac{32\pi^2}{\beta\,S_{\mathrm{EH}}}\,d\theta\wedge dX_{\mathrm{GB}} \neq 0, \tag{5.3}$$
   with exact closed-loop holonomy around any counterclockwise $(S_{\mathrm{EH}}, \theta)$ plaquette $[S_1, S_2]\times[\theta_1, \theta_2]$ (`G2_verify.py` §5, Stokes verified):
   $$\mathcal{H}_{\mathrm{GB}} \equiv \oint \iota_{v_1}\omega_{\mathrm{GB}} = 64\pi^2\sqrt{2}\,M_{\mathrm{Pl}}\,(\theta_2 - \theta_1)\left(\frac{1}{\sqrt{S_2}} - \frac{1}{\sqrt{S_1}}\right) \neq 0. \tag{5.4}$$
   Thus replacing $\kappa^2(x)R$ by fixed $M_{\mathrm{Pl}}^2 R + \theta(x)R_{\mathrm{GB}}$ cures graviton-loop leakage (`1606.04958`) and the $S^4$ Newton's-constant instability (Theorem 4), but does **not** remove T1 Theorem 5's Killing-lapse non-integrability (which still requires modular lapse $N = \beta f(X_{\mathrm{GB}})$ or allowing $\eta_{\mathrm{GB}}$ to drift). As in T1 Theorem 5, these holonomies hold on the assumed reduced two-pair chart; deriving the full gravitational constraint algebra and physical membrane-cycle operators remains **[CONJECTURE]**.

---

## 6. Synthesis and Disposition of ERRATA E-58

| Question | Scheme A (Quantised $p_i = p_{i,0} + n_i q_i$) | Scheme B (Quantised $\Phi_i = m_i \tilde q_i$) |
|---|---|---|
| **Physical origin** | Compact $U(1)$ 3-form, charged membranes, string/M-theory dual fluxes + moduli stabilization (`hep-th/0004134`, `2305.02349`) | Pure 4D closed-4-manifold 2-brane amplitude single-valuedness + Dirichlet BCs on $A_3, \hat A_3$ (`hep-th/0004134` Eq. 2.6, `1812.11625`) |
| **Fixed-sector $\partial\Delta\Lambda/\partial V_{\mathrm{vac}}$** | $= 1$ (**sequestering destroyed**) | $= \frac{\varepsilon_\sigma}{1+\varepsilon_\sigma}$ (`1505.01492` B1); $\frac{\varepsilon_\sigma/2}{1+\varepsilon_\sigma/2}$ (`1606.04958` B3) |
| **Bounded $\sigma$ ($\tanh, \arctan$)** | Finite lattice; hard $\|V_{\mathrm{vac}}\|$ ceiling; WGC floor $\Delta\rho_b \ge \frac{\mu^2 M_{\mathrm{UV}}^3}{\sqrt{2\alpha} M_{\mathrm{Pl}}}$ | Exponential/algebraic blow-up at large $+V_{\mathrm{vac}}$; **fold catastrophe** (no real root) at large $-V_{\mathrm{vac}}$ |
| **Radiative-stability N&S condition** | Impossible for single $\rho_b$ 4-form under WGC without tuning $p_{1,0}$; reduces to $\ge 2$-flux discharge (`2202.06977`/`2305.02349`) | Global: $0 < m_1 \le \sigma'(x) \le m_2 < \infty$ (excludes all bounded $\sigma$); finite cutoff $U$: bounded $\sup_{I_U}\|\sigma'\|/\inf_{I_U}\|\sigma'\|$ |
| **Compact $S^4$ $G_N$ stability** | $\kappa^2(n_2)$ rigid at fixed $n_2$ | `1505.01492`: $d\kappa_{\mathrm{ren}}^2/dV_{\mathrm{vac}} \to 1/\Lambda_{\mathrm{eff}}$ as $\hat\sigma''\to 0$; `1606.04958`: $\delta\theta = 0$ (safe) |
| **T1 Thm 5 Killing holonomy** | $\mathcal{H}_{\mathrm{KPSZ}} \neq 0$ and $\mathcal{H}_{\mathrm{GB}} \neq 0$ across discrete $(S,K)$ / $(S_{\mathrm{EH}},\theta)$ membrane cycles | Same intrinsic 2-form curvature on the assumed reduced chart |

**Honest scope and E-58 disposition:** This note resolves the entire classical and semiclassical discrete-flux radiative-stability question flagged in **E-58** (showing sharply that compact-$U(1)$ / momentum quantisation destroys local sequestering and reduces to published 4-form discharge, while integrated-flux quantisation preserves local sequestering iff $\sigma'$ is uniformly bounded away from $0$ and $\infty$, ruling out Track G's bounded $\tanh$ for global UV shifts). The *projected quantum measure, Hilbert-space representation, and common matter algebra* aspects of E-58 remain **[CONJECTURE]**, coupled to E-55, E-56, and E-57.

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
| Bousso & Polchinski (2000) | `hep-th/0004134` (§2.2–2.3, Eqs. 2.6, 2.11, 2.15) | Dirac quantisation of $\int F_4$ vs dual 0-form $F_0$, $\theta$-parameter, gap problem |
| Arkani-Hamed, Motl, Nicolis & Vafa (2006) | `hep-th/0601001` | Electric & magnetic Weak Gravity Conjecture |
| Banks & Seiberg (2011) | `1011.5120` | Absence of global symmetries in quantum gravity |
| Kaloper & Padilla (2013, 2014) | `1309.6562`, `1406.0711` | Global vacuum-energy sequestering |
| Kaloper, Padilla, Stefanyszyn & Zahariade (2015) | `1505.01492` (Eqs. 7–11, footnotes 1, 4) | Manifestly local Jordan-frame sequestering action |
| Hebecker, Rompineve & Westphal (2015) | `1512.03768` | Magnetic WGC for 3-form / membrane cutoffs |
| Kaloper, Padilla & Stefanyszyn (2016) | `1604.04000` (Eq. 17, footnote 1) | Vacuum-decay stability bounds $\sigma'/\sigma > 0$, $\kappa^2\hat\sigma'/(M_{\mathrm{Pl}}^2\hat\sigma) > 2$ |
| Bufalo, Klusoň & Oksanen (2016) | `1606.01282` | Canonical formulation and path integral for local sequestering |
| Kaloper & Padilla (2016) | `1606.04958` (Eqs. 7–15) | Graviton-loop leakage & Gauss–Bonnet sequestering |
| D'Amico, Kaloper, Padilla, Stefanyszyn, Westphal & Zahariade (2017) | `1705.08950` (§4) | Dirichlet BCs on 3-forms, Legendre dual 4-form action, non-quantised 4-form caveat |
| Kaloper (2018) | `1806.03308` | Flux monodromy completion of local sequestering |
| Svesko & Zahariade (2018) | `1812.11625` (§§1–3) | Hamiltonian constraint analysis & final/Dirichlet 3-form boundary conditions |
| Lawrence & Seery (2020) | `2007.07058` | UV dressing of rigid-scalar couplings in sequestering |
| Kaloper (2022) | `2202.06977` (Eqs. 7–24) | 4-form hidden variables & two-flux irrational-ratio discharge |
| Kaloper & Westphal (2022) | `2204.13124` | Linear 4-form discharge attractor toward $\Lambda \to 0^+$ |
| Reece (2023) | `2304.08512` | No global symmetries & higher-form symmetry breaking |
| Kaloper (2023) | `2305.02349` (§§3–4, Eqs. 17, 27, 33) | Exact equivalence of generalized unimodular gravity and dual 4-form theories with charged membranes |
| Kaloper & Westphal (2023) | `2309.07223` (Eqs. 12–13, 20, 25, 28, 30–31, 38) | Electric/magnetic membrane WGC bounds and linear vs quadratic flux discharge |

---

## Record updates (for manager to merge)

### ERRATA.md

**E-58** — Append the P4-G2 resolution and update the status line:

- Resolution (P4-G2, 2026-12-07): **[DERIVED HERE]** Resolved the discrete flux-lattice and semiclassical radiative-stability questions for both `1505.01492` Eq. (7) and `1606.04958` Eq. (10) (`research_notes/Phase 4/G2_quantised_sequestering.md`, `G2_verify.py`). Under Scheme A (quantised conjugate momenta $p_i \in p_{i,0} + q_i\mathbb{Z}$, supported by compact $U(1)$ quantisation, charged membranes, and string/M-theory embeddings), fixed-sector $\partial\Delta\Lambda/\partial V_{\mathrm{vac}} = 1$ (sequestering fails completely), bounded $\sigma$ ($\tanh, \arctan$) admits only finitely many lattice levels with a hard $|V_{\mathrm{vac}}|$ ceiling, and membrane-jump relaxation reduces identically to Kaloper's dual 4-form discharge (`2202.06977`/`2305.02349`) with a conditional magnetic-WGC single-flux gap $\Delta\rho_b/\rho_{\Lambda,\mathrm{obs}} \ge 10^{42.5}$ at $M_{\mathrm{UV}} = \mu = 1\,\mathrm{TeV}$ (`2309.07223` Eqs. 13, 31). Under Scheme B (quantised integrated fluxes $\Phi_i \in \frac{2\pi}{q_i}\mathbb{Z}$, pure 4D Dirichlet BCs on $A_3, \hat A_3$), local sequestering survives up to $\Delta\Lambda_f/\Delta\Lambda_i = \sigma'(x_i)/\sigma'(x_f)$ (square root in `1606.04958`), which is globally stable iff $0 < m_1 \le \sigma'(x) \le m_2 < \infty$ (excluding all bounded $\sigma$, which suffer exponential/algebraic blow-up and fold catastrophes), while compact $S^4$ in `1505.01492` suffers a $d\kappa_{\mathrm{ren}}^2/dV_{\mathrm{vac}} \to 1/\Lambda_{\mathrm{eff}}$ instability as $\hat\sigma'' \to 0$. Simultaneous Scheme A + B overdetermines $S^4$ for generic $V_{\mathrm{vac}}$. Radiative stability of the projected quantum measure and operator algebra remains **[CONJECTURE]** (linked to E-55–E-57).
- Status: **partial** (classical/semiclassical discrete-lattice and radiative-stability questions **done**; projected quantum measure/algebra remains **needs-new-work** under E-55–E-57). Date: 2026-12-07.

### HANDOVER.md

Add row to Phase 4 table:

| **P4-G2 quantised local sequestering** | `research_notes/Phase 4/G2_quantised_sequestering.md`, `G2_verify.py` | **done (scoped).** **[DERIVED HERE]** Scheme A (quantised conjugate momenta) destroys local sequestering ($\partial\Delta\Lambda/\partial V_{\mathrm{vac}} = 1$ at fixed $n_i$) and reduces identically to Kaloper's 4-form discharge (`2202.06977`/`2305.02349`) with a conditional magnetic-WGC single-flux gap $\ge 10^{42.5}\,\rho_{\Lambda,\mathrm{obs}}$ at TeV cutoff (`2309.07223`). Scheme B (quantised integrated fluxes) preserves local sequestering globally iff $0 < m_1 \le \sigma' \le m_2 < \infty$ (ruling out bounded $\tanh/\arctan$ via blow-ups and fold catastrophes), with a coupled-$S^4$ $G_N$ blow-up as $\hat\sigma'' \to 0$ (evaded by `1606.04958` GB). T1 Thm 5 Killing holonomy is computed in closed form and persists in `1606.04958`. Resolves E-58's discrete-lattice question; projected quantum algebra stays open under E-55–E-57. |

### JOURNAL.md

```markdown
## 2026-12-07 — P4-G2, quantised 4-form fluxes and radiative stability in local sequestering
- Base `cc6cb6c`. Verified 19 primary arXiv records via API and primary TeX (`1505.01492`, `1606.04958`, `1604.04000`, `1705.08950`, `1812.11625`, `2202.06977`, `2305.02349`, `2309.07223`, `hep-th/0004134`, etc.).
- **[DERIVED HERE]** Separated Scheme A (quantised conjugate momenta $p_i \in p_{i,0}+q_i\mathbb{Z}$, supported by compact $U(1)$, charged membranes, and string/M-theory embeddings) from Scheme B (quantised integrated fluxes $\Phi_i \in (2\pi/q_i)\mathbb{Z}$, pure 4D Dirichlet BCs on closed 4-manifolds), and proved simultaneous A+B overdetermines $S^4$ for generic $V_{\mathrm{vac}}$.
- **[DERIVED HERE]** Scheme A destroys fixed-sector sequestering ($\partial\Delta\Lambda/\partial V_{\mathrm{vac}} = 1$) and reduces `1505.01492` Eq. (7) identically to Kaloper's dual 4-form discharge (`2305.02349`) with a conditional magnetic-WGC single-flux gap $\Delta\rho_b/\rho_{\Lambda,\mathrm{obs}} \ge 10^{43.2}$ (Eq. 31) / $10^{42.5}$ (Eq. 13) at $M_{\mathrm{UV}}=\mu=1\,\mathrm{TeV}$ across power-law, $\exp$, $\sinh$, $\tanh$, and $\arctan$.
- **[DERIVED HERE]** Scheme B yields exact $\Delta\Lambda_f/\Delta\Lambda_i = \sigma'(x_i)/\sigma'(x_f)$ (square root in `1606.04958` GB), globally stable iff $0 < m_1 \le \sigma' \le m_2 < \infty$ (excluding all bounded $\sigma$, which exhibit blow-ups and fold catastrophes, verified to 60 digits at $c = 10^{-122}$). Proved coupled-$S^4$ $d\kappa_{\mathrm{ren}}^2/dV_{\mathrm{vac}} \to 1/\Lambda_{\mathrm{eff}}$ as $\hat\sigma'' \to 0$ (absent in `1606.04958`) and exact Killing-form holonomies for both `1505.01492` and `1606.04958` (extending T1 Theorem 5).
- Added `research_notes/Phase 4/G2_quantised_sequestering.md`, `G2_verify.py`, `G2_verify_output.txt`, and `G2_verify_results.json`. Proposed updating E-58 to resolve the classical/semiclassical discrete-lattice question while leaving projected quantum measure/algebra open under E-55–E-57.
```
