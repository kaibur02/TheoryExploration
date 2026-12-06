# Track G: Local Sequestering, a Classical Two-Pair Map, and Proposed Quantization

**Status:** Complete (2026-12-06). Symbolic and numerical verification: [`trackG_verify.py`](trackG_verify.py), printed log [`trackG_verify_output.txt`](trackG_verify_output.txt), machine-readable summary [`trackG_verify_results.json`](trackG_verify_results.json).  
**Conventions:** $\hbar = c = 1$, signature $(-,+,+,+)$, $\kappa_{\mathrm{ren}}^2 = (8\pi G_{\mathrm{ren}})^{-1} = (M_{\mathrm{Pl}}^{\mathrm{ren}})^2$, $\rho_{\mathrm{eff}} = \rho_b + V_{\mathrm{vac}} = \kappa_{\mathrm{ren}}^2\Lambda_{\mathrm{eff}}$ (mass dimension 4), geometric $\Lambda_{\mathrm{eff}} = R/4$ on pure dS (mass dimension 2). Epistemic labels: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved analytically and verified in `trackG_verify.py`), **[CONJECTURE]**.

---

## Executive Summary of Proved Results

Track C identified the analogy with HT. The classical map below uses the corrected local-sequestering action.

1. **Erratum to Phase 2 Track C (`1505.01492` Primary-Source Audit) [ESTABLISHED]:** Track C (§3) wrote the local sequestering action in Einstein-frame form with a fixed $M_{\mathrm{Pl}}^2 R/2$ and a matter-scale multiplier $\lambda$. In the primary source ([arXiv:1505.01492](https://arxiv.org/abs/1505.01492), eq. (7) / `\label{actionJloc}`), the manifestly local action is actually formulated in **Jordan frame** with a *dynamically constant* bare Planck mass squared $\kappa^2(x)$ multiplying $R$ and coupled to $\hat F_4 = d\hat A_3$ via $\hat\sigma(\kappa^2/M_{\mathrm{Pl}}^2)\hat F_4$. Two critical caveats from `1505.01492` also constrain any quantum-gravity embedding: (i) **footnote 1** explicitly excludes graviton loops (only matter vacuum loops are sequestered), and (ii) **footnote 4** requires $\sigma, \hat\sigma$ to be **nonlinear** functions so that arbitrary finite values of $G_N$ and $\Lambda_{\mathrm{eff}}$ can be realized by arbitrary 4-form fluxes.
2. **Theorem G.1 (Exact 2D Symplectomorphism & 50/50 Wald Entropy Split) [DERIVED HERE]:** For *arbitrary* smooth nonlinear $\sigma, \hat\sigma$ ($\sigma' \neq 0, \hat\sigma' \neq 0$), the 4D canonical phase space $(T_1, p_1; T_2, p_2)$ of the two 3-forms admits an **exact global symplectomorphism** (`trackG_verify.py` §2, $J^T \Omega J = \Omega$, $\det J = 1$, all Weyl commutators exact):
   $$X = -S_{\mathrm{dS}}(\rho_{\mathrm{eff}}, \kappa_{\mathrm{ren}}^2) = -\frac{24\pi^2 \kappa_{\mathrm{ren}}^4}{\rho_{\mathrm{eff}}}, \qquad \Pi_\eta = \kappa_{\mathrm{ren}}^2,$$
   $$s_{\mathrm{mod}} = \frac{\sigma'}{\mu^4}\frac{T_1}{\mathrm{Vol}(S^4)}, \qquad \eta = \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}\frac{\sigma'}{\mu^4}\,T_1 + \frac{\hat\sigma'}{M_{\mathrm{Pl}}^2}\,T_2.$$
   The static-patch rates are sectorwise. [DERIVED HERE] The classical symplectomorphism holds on the assumed two-pair phase space with monotone momenta and real clock fibers. At fixed effective density the two contributions to the Wald entropy derivative are equal. The static flow is sectorwise: with $K=\kappa_{\rm ren}^2$ the Killing-time contraction is proportional to $\beta^{-1}dX$, which is not closed across varying $K$ at fixed $X$.
   $$\dot s_{\mathrm{mod}} = \frac{1}{\beta}, \qquad \dot\eta = 0, \qquad -\beta\big(\delta H_\xi^{(1)} + \delta H_\xi^{(2)}\big) = \delta S_{\mathrm{dS}},$$
   The Wald split is at fixed effective vacuum density.
3. **G.2 (Candidate Operator Algebra and Conditional Integrals):** [CONJECTURE] The physical quantization contains an independent $\mathcal B(L^2(\mathbb R))$ or physical operators connecting the compact flux sectors. The first factor gives Type II∞ when tensored with a Type II₁ factor. A diffuse superselection center gives a direct integral. The proposed flat measure gives an IR and weak-gravity divergence; decreasing central weights can remove the latter.


   [DERIVED HERE] A periodic second clock and bounded conjugate flux give finitely many lattice labels. A finite matrix factor requires physical inter-sector operators; the entropy cutoff remains separate. The zero-mode flux relation holds at fixed renormalized geometry under the compensating shifts. [CONJECTURE] Radiative stability of the projected quantum theory. An absolute ratio bound alone fixes neither the dS sign nor a positive curvature floor without derivative bounds.
   The weak-gravity divergence is for the assumed flat central measure.

   Bounded flux quantization gives a finite label count under the periodic-clock assumption.
4. **G.3 (Projected Radiative Stability) [CONJECTURE]:** [DERIVED HERE] A periodic second clock and bounded conjugate flux give finitely many lattice labels. A finite matrix factor requires physical inter-sector operators; the entropy cutoff remains separate. The zero-mode flux relation holds at fixed renormalized geometry under the compensating shifts. [CONJECTURE] Radiative stability of the projected quantum theory. An absolute ratio bound alone fixes neither the dS sign nor a positive curvature floor without derivative bounds.

---

## 1. Exact Action of `1505.01492` and Erratum to Phase 2 Track C

From Kaloper, Padilla, Stefanyszyn & Zahariade ([arXiv:1505.01492](https://arxiv.org/abs/1505.01492), eq. (7) / `\label{actionJloc}`) **[ESTABLISHED]**, the manifestly local sequestering action is formulated in **Jordan frame** by absorbing the global scaling variable $\lambda$ into a local scalar field $\kappa^2(x) \equiv M_{\mathrm{Pl}}^2/\lambda^2$ coupled to a second 4-form $\hat F_4 = d\hat A_3$:
$$S_{\mathrm{KPSZ}} = \int_{\mathcal{M}}\left[\left(\frac{\kappa^2(x)}{2}R - \rho_b(x) - \mathcal{L}_m(g^{\mu\nu},\Phi)\right)\boldsymbol{\epsilon} + \sigma\!\left(\frac{\rho_b(x)}{\mu^4}\right) dA_3 + \hat\sigma\!\left(\frac{\kappa^2(x)}{M_{\mathrm{Pl}}^2}\right) d\hat A_3\right]. \tag{G.1}$$
*(Notation dictionary: `1505.01492` writes $\Lambda(x)$ for the mass-dimension-4 bare vacuum energy density; to avoid confusion with Phase 1–2's mass-dimension-2 geometric cosmological constant $\Lambda_{\mathrm{eff}} = 3/\ell^2$, we denote the bare density by $\rho_b(x)$ and the geometric constant by $\Lambda_{\mathrm{eff}} = \rho_{\mathrm{eff}}/\kappa_{\mathrm{ren}}^2$, where $\rho_{\mathrm{eff}} = \rho_b + V_{\mathrm{vac}}$ and $\kappa_{\mathrm{ren}}^2 = \kappa^2 + \Delta\kappa_{\mathrm{loop}}^2 = (8\pi G_{\mathrm{ren}})^{-1}$.)*

> **Erratum to Phase 2 Track C (`C_lambda_volume_pattern.md` §3, line 96):** Track C accidentally wrote the local action with fixed $M_{\mathrm{Pl}}^2 R/2$ and $\hat\sigma(\lambda/M_{\mathrm{Pl}}^4) d\hat A_3$. While the *Einstein-frame* global action (eq. (1) of `1505.01492`) uses $\lambda$, the *manifestly local* 3-form action (eq. (7) of `1505.01492`) is explicitly Jordan-frame **(G.1)** with $\kappa^2(x)R/2$ and $\hat\sigma(\kappa^2/M_{\mathrm{Pl}}^2) d\hat A_3$. This difference is physically crucial: the second 3-form $\hat A_3$ is canonically conjugate to **Newton's constant** $\kappa^2 = (8\pi G_{\mathrm{bare}})^{-1}$, *not* to a decoupled matter coupling, and therefore directly modifies the Wald horizon entropy $S_{\mathrm{dS}} = 2\pi\kappa_{\mathrm{ren}}^2 A$!

Varying **(G.1)** yields the exact local field equations (`1505.01492` eq. (8)) **[ESTABLISHED]**:
$$\kappa^2 G^\mu{}_\nu = (\nabla^\mu\nabla_\nu - \delta^\mu{}_\nu\nabla^2)\kappa^2 + T^\mu{}_\nu - \rho_b\delta^\mu{}_\nu, \tag{G.2a}$$
$$\frac{\sigma'}{\mu^4}\,dA_3 = \boldsymbol{\epsilon}, \qquad \frac{\hat\sigma'}{M_{\mathrm{Pl}}^2}\,d\hat A_3 = -\frac{1}{2}R\,\boldsymbol{\epsilon}, \qquad \frac{\sigma'}{\mu^4}\,d\rho_b = 0, \qquad \frac{\hat\sigma'}{M_{\mathrm{Pl}}^2}\,d\kappa^2 = 0. \tag{G.2b}$$
On non-critical branches ($\sigma' \neq 0, \hat\sigma' \neq 0$), $\rho_b$ and $\kappa^2$ are spacetime constants. Splitting matter loop corrections as $T^\mu{}_\nu = -V_{\mathrm{vac}}\delta^\mu{}_\nu + \tau^\mu{}_\nu$ and including one-loop matter renormalization of the Planck scale $\kappa_{\mathrm{ren}}^2 = \kappa^2 + \mathcal{O}(N)\mu^2 + \dots$ (`1505.01492` eq. (11)), the trace average cancels $V_{\mathrm{vac}}$ identically:
$$\kappa_{\mathrm{ren}}^2 G^\mu{}_\nu = \tau^\mu{}_\nu - \frac{1}{4}\delta^\mu{}_\nu\langle\tau^\alpha{}_\alpha\rangle - \Delta\Lambda\,\delta^\mu{}_\nu, \qquad \Delta\Lambda \equiv \frac{1}{4}\kappa_{\mathrm{ren}}^2\langle R\rangle = -\frac{\mu^4}{2}\frac{\kappa_{\mathrm{ren}}^2\hat\sigma'}{M_{\mathrm{Pl}}^2\sigma'}\frac{\int \hat F_4}{\int F_4}. \tag{G.3}$$
On eternal de Sitter ($\tau^\mu{}_\nu = 0$, $R = 4\Lambda_{\mathrm{eff}}$), $\rho_{\mathrm{eff}} = \Delta\Lambda = \kappa_{\mathrm{ren}}^2\Lambda_{\mathrm{eff}}$ is completely independent of $V_{\mathrm{vac}}$ (`trackG_verify.py` §2). Note two primary-source boundaries explicitly stated in `1505.01492`:
- **Footnote 1:** Graviton loops are ignored (only matter loops with internal matter lines are sequestered).
- **Footnote 4:** $\sigma$ and $\hat\sigma$ must be **nonlinear** so that $\sigma', \hat\sigma'$ are not fixed constants; otherwise the flux ratio $\int\hat F_4/\int F_4$ would fail to decouple $\kappa^2$ and $\Delta\Lambda$ independently.

---

## 2. Exact 2D Symplectomorphism and 50/50 Wald Entropy Split (Theorem G.1)

From the variation of **(G.1)**, the 3-form presymplectic potential is **[DERIVED HERE]**:
$$\boldsymbol{\Theta}_{\mathrm{bi}} = \sigma\!\left(\frac{\rho_b}{\mu^4}\right)\delta A_3 + \hat\sigma\!\left(\frac{\kappa^2}{M_{\mathrm{Pl}}^2}\right)\delta\hat A_3.$$
Integrating over a static-patch Cauchy slice $\Sigma$ defines two canonical pairs $(T_1, p_1; T_2, p_2)$ with $\Omega_{\mathrm{bi}} = dp_1 \wedge dT_1 + dp_2 \wedge dT_2$:
$$T_1 = \int_\Sigma A_3, \quad p_1 = \sigma\!\left(\frac{\rho_b}{\mu^4}\right), \qquad T_2 = \int_\Sigma \hat A_3, \quad p_2 = \hat\sigma\!\left(\frac{\kappa^2}{M_{\mathrm{Pl}}^2}\right). \tag{G.4}$$
On the de Sitter static patch ($R = 4\Lambda_{\mathrm{eff}} = 4\rho_{\mathrm{eff}}/\kappa_{\mathrm{ren}}^2$, $\ell = \sqrt{3\kappa_{\mathrm{ren}}^2/\rho_{\mathrm{eff}}}$, $\beta = 2\pi\ell$, $V_\xi = \frac{4\pi}{3}\ell^3$, $\mathrm{Vol}(S^4) = \beta V_\xi = \frac{24\pi^2\kappa_{\mathrm{ren}}^4}{\rho_{\mathrm{eff}}^2}$, $S_{\mathrm{dS}} = \frac{A}{4G_{\mathrm{ren}}} = 2\pi\kappa_{\mathrm{ren}}^2 A = \frac{24\pi^2\kappa_{\mathrm{ren}}^4}{\rho_{\mathrm{eff}}}$), equations **(G.2b)** in horizon-regular gauge ($\iota_\xi A_3|_{\mathcal{H}} = \iota_\xi\hat A_3|_{\mathcal{H}} = 0$) give the exact Killing-time rates:
$$\dot T_1 = \frac{\mu^4}{\sigma'}V_\xi, \qquad \dot T_2 = -\frac{M_{\mathrm{Pl}}^2}{2\hat\sigma'}\,R\,V_\xi = -\frac{2 M_{\mathrm{Pl}}^2 \rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2 \hat\sigma'} V_\xi. \tag{G.5}$$
In the Iyer–Wald Hamiltonian variations $\delta H_\xi^{(i)} = \dot T_i\,\delta p_i$, the nonlinear derivatives $\sigma', \hat\sigma'$ cancel **identically**:
$$\delta H_\xi^{(1)} = V_\xi\,\delta\rho_b, \qquad \delta H_\xi^{(2)} = -\frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}V_\xi\,\delta\kappa^2. \tag{G.6}$$

### G.1 Two-Pair Symplectomorphism and Fixed-Density Wald Split [DERIVED HERE]

*For any smooth monotonic functions $\sigma, \hat\sigma$ ($\sigma' \neq 0, \hat\sigma' \neq 0$) and fixed matter-loop renormalizations $(V_{\mathrm{vac}}, \Delta\kappa_{\mathrm{loop}}^2)$:*

1. *(Exact Iyer–Wald first law & 50/50 Wald split):* Across all variations $(\delta\rho_b, \delta\kappa^2)$ of the static patch (`trackG_verify.py` §1, residual $= 0$):
   $$-\beta\big(\delta H_\xi^{(1)} + \delta H_\xi^{(2)}\big) = -\frac{24\pi^2\kappa_{\mathrm{ren}}^4}{\rho_{\mathrm{eff}}^2}\,\delta\rho_b + \frac{48\pi^2\kappa_{\mathrm{ren}}^2}{\rho_{\mathrm{eff}}}\,\delta\kappa^2 = \delta S_{\mathrm{dS}}(\rho_{\mathrm{eff}}, \kappa_{\mathrm{ren}}^2).$$
   At fixed $\rho_{\mathrm{eff}}$, the entropy variation $\frac{\partial S_{\mathrm{dS}}}{\partial\kappa_{\mathrm{ren}}^2} = \frac{2 S_{\mathrm{dS}}}{\kappa_{\mathrm{ren}}^2}$ splits **exactly 50/50** between the explicit Wald coupling shift $2\pi A\,\delta\kappa^2 = S_{\mathrm{dS}}\frac{\delta\kappa^2}{\kappa_{\mathrm{ren}}^2}$ and the induced horizon-area shift $2\pi\kappa_{\mathrm{ren}}^2\delta A = S_{\mathrm{dS}}\frac{\delta\kappa^2}{\kappa_{\mathrm{ren}}^2}$. Equivalently, in $(\Lambda_{\mathrm{eff}}, \kappa_{\mathrm{ren}}^2)$ coordinates, $-\beta\delta H_\xi^{(2)} = +2 S_{\mathrm{dS}}\frac{\delta\kappa^2}{\kappa_{\mathrm{ren}}^2}$ while $-\beta\delta H_\xi^{(1)} = -\frac{S_{\mathrm{dS}}}{\Lambda_{\mathrm{eff}}}\delta\Lambda_{\mathrm{eff}} - S_{\mathrm{dS}}\frac{\delta\kappa^2}{\kappa_{\mathrm{ren}}^2}$, summing identically to $\delta(2\pi\kappa_{\mathrm{ren}}^2 A)$.
2. *(Exact 2D symplectomorphism):* The Type-2 generating function $F_2(T_1, T_2; X, \Pi_\eta) = p_1(X,\Pi_\eta)T_1 + p_2(X,\Pi_\eta)T_2$, with inverse map $\kappa_{\mathrm{ren}}^2 = \Pi_\eta$, $\rho_{\mathrm{eff}} = -24\pi^2\Pi_\eta^2/X$, defines an exact global symplectomorphism $(T_1, p_1; T_2, p_2) \mapsto (s_{\mathrm{mod}}, X; \eta, \Pi_\eta)$ on $\{(X, \Pi_\eta) \in (-\infty, 0) \times (0, \infty)\}$:
   $$X = -S_{\mathrm{dS}} = -\frac{24\pi^2\kappa_{\mathrm{ren}}^4}{\rho_{\mathrm{eff}}}, \qquad \Pi_\eta = \kappa_{\mathrm{ren}}^2,$$
   $$s_{\mathrm{mod}} = \frac{\sigma'}{\mu^4}\,\frac{T_1}{\mathrm{Vol}(S^4)}, \qquad \eta = \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}\frac{\sigma'}{\mu^4}\,T_1 + \frac{\hat\sigma'}{M_{\mathrm{Pl}}^2}\,T_2. \tag{G.7}$$
   All six Poisson brackets are exact ($J^T\Omega J = \Omega$, $\det J = 1$). The differential-operator checks assume common test domains.
3. *(Exact dynamical decoupling):* Along the static-patch Killing flow **(G.5)** (`trackG_verify.py` §2):
   $$\dot s_{\mathrm{mod}} = \frac{1}{\beta}, \qquad \dot\eta = 0, \qquad \dot X = 0, \qquad \dot\Pi_\eta = 0.$$
   [DERIVED HERE] The classical symplectomorphism holds on the assumed two-pair phase space with monotone momenta and real clock fibers. At fixed effective density the two contributions to the Wald entropy derivative are equal. The static flow is sectorwise: with $K=\kappa_{\rm ren}^2$ the Killing-time contraction is proportional to $\beta^{-1}dX$, which is not closed across varying $K$ at fixed $X$. A sectorwise modular-time rescaling removes this lapse obstruction. The gravitational constraint and boundary symplectic structure require a separate derivation.

**Proof.** Differentiating $F_2$ directly yields $\partial_X F_2 = (\partial_X p_1) T_1 = \frac{\sigma'}{\mu^4}\frac{24\pi^2\Pi_\eta^2}{X^2} T_1 = \frac{\sigma'}{\mu^4}\frac{T_1}{\mathrm{Vol}(S^4)}$ (since $\partial_X p_2 = 0$), and $\partial_{\Pi_\eta} F_2 = (\partial_{\Pi_\eta} p_1)T_1 + (\partial_{\Pi_\eta} p_2)T_2 = \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}\frac{\sigma'}{\mu^4}T_1 + \frac{\hat\sigma'}{M_{\mathrm{Pl}}^2}T_2$. Substituting **(G.5)** into $\dot s_{\mathrm{mod}}$ and $\dot\eta$ cancels $\sigma'$ and $\hat\sigma'$ identically, leaving $\dot s_{\mathrm{mod}} = V_\xi/\mathrm{Vol}(S^4) = 1/\beta$ and $\dot\eta = \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}V_\xi - \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}V_\xi = 0$. All matrix and operator identities are verified symbolically in `trackG_verify.py` §2. $\blacksquare$

---

## 3. Bi-Unimodular Operator Algebra Type and the Weak-Gravity Obstruction (Theorem G.2)

Consider an assumed static-patch QFT algebra and a separate quantization of the two reduced pairs. The full constraints and physical dressing are [CONJECTURE].

### G.2 Conditional Algebra Models and Trace Integrals

1. *(Unconstrained quantization yields Type $\mathrm{II}_\infty$, breaking finiteness):* If both 3-form zero modes are quantized on $\mathcal{H}_{\mathrm{bi}} = L^2(\mathbb{R}_X \times \mathbb{R}_{\Pi_\eta})$ and all bounded operators on the frozen pair $(\eta, \Pi_\eta)$ are retained in the static-patch algebra, then the gauge-invariant crossed product factors as
   $$\mathcal{M}_{\mathrm{bi}} = \big(\mathcal{A}_0 \otimes \mathcal{B}(L^2(\mathbb{R}_X)) \otimes \mathcal{B}(L^2(\mathbb{R}_{\Pi_\eta}))\big)^{\mathrm{Ad}(e^{i t (H_{\mathrm{mod}} + X)})} = \mathcal{M}_{\mathrm{UOC}} \,\bar\otimes\, \mathcal{B}\big(L^2(\mathbb{R}_{\Pi_\eta})\big). \tag{G.8}$$
   Even after projecting $\mathcal{M}_{\mathrm{UOC}}$ onto $X \ge -S_{\max}$ (Type $\mathrm{II}_1$), the tensor factor $\mathcal{B}(L^2(\mathbb{R}_{\Pi_\eta}))$ is Type $\mathrm{I}_\infty$, so $\mathcal{M}_{\mathrm{bi}}$ is **Type $\mathrm{II}_\infty$** ($\mathrm{Tr}_{\mathrm{bi}}(1) = \infty$): the infinite phase-space volume of the frozen zero mode $(\eta, \Pi_\eta)$ destroys maximum-entropy finiteness!
2. *(Two exact mechanisms restoring Type $\mathrm{II}_1$):*
   - Superselecting the second momentum over diffuse labels gives a direct integral. The chosen central measure controls its trace.
   - [DERIVED HERE] A periodic second clock and bounded conjugate flux give finitely many lattice labels. A finite matrix factor requires physical inter-sector operators; the entropy cutoff remains separate. The zero-mode flux relation holds at fixed renormalized geometry under the compensating shifts. [CONJECTURE] Radiative stability of the projected quantum theory. An absolute ratio bound alone fixes neither the dS sign nor a positive curvature floor without derivative bounds.
3. *(Conditional flat-measure trace and weak-gravity divergence $G_{\mathrm{ren}} \ge G_{\min} > 0$):* On any sector rectangle $\mathcal{R} = \{\Lambda_{\mathrm{eff}} \in [\Lambda_{\min}, \Lambda_{\max}],\; \kappa_{\mathrm{ren}}^2 \in [\kappa_{\min}^2, \kappa_{\max}^2]\}$, the entropy-pinned Takesaki gravitational trace (`trackG_verify.py` §3) evaluates in **exact closed form**:
   $$\mathrm{Tr}_{\mathrm{bi}}^{\mathrm{ss}}(P_{\mathcal{R}}) = \int_{\kappa_{\min}^2}^{\kappa_{\max}^2} d\Pi_\eta \int_{-24\pi^2\Pi_\eta/\Lambda_{\min}}^{-24\pi^2\Pi_\eta/\Lambda_{\max}} e^{-X}\,dX = \frac{\Lambda_{\min}}{24\pi^2}\!\left(e^{S(\Lambda_{\min},\kappa_{\max}^2)} - e^{S(\Lambda_{\min},\kappa_{\min}^2)}\right) - \frac{\Lambda_{\max}}{24\pi^2}\!\left(e^{S(\Lambda_{\max},\kappa_{\max}^2)} - e^{S(\Lambda_{\max},\kappa_{\min}^2)}\right). \tag{G.9}$$
   Taking the four boundary limits (`trackG_verify.py` §3) reveals a sharp asymmetry:
   - **UV limit ($\Lambda_{\max} \to \infty$):** **FINITE** (second term $\to -(\kappa_{\max}^2 - \kappa_{\min}^2)$).
   - **Strong-gravity limit ($\kappa_{\min}^2 \to 0^+ \iff G_{\mathrm{ren}} \to \infty$):** **FINITE**, leaving
     $$\lim_{\substack{\Lambda_{\max}\to\infty \\ \kappa_{\min}^2\to 0^+}} \mathrm{Tr}_{\mathrm{bi}}^{\mathrm{ss}}(P_{\mathcal{R}}) = \frac{\Lambda_{\min}}{24\pi^2}\!\left(e^{24\pi^2\kappa_{\max}^2/\Lambda_{\min}} - 1\right) - \kappa_{\max}^2 < \infty.$$
   - **IR limit ($\Lambda_{\min} \to 0^+$):** **ESSENTIALLY DIVERGENT** ($\to +\infty$, reproducing Theorem A.2).
   - **Weak-gravity limit ($\kappa_{\max}^2 \to \infty \iff G_{\mathrm{ren}} \to 0^+$):** **EXPONENTIALLY DIVERGENT** ($\to +\infty$)!

   With this flat central measure, rectangular cutoffs $\Lambda_{\min}>0$ and $G_{\min}>0$ suffice in the divergent directions. For example a dimensionless weak-gravity coordinate $u$ with weight $e^{-2u}du$ gives $\int_0^\infty(e^u-1)e^{-2u}\,du=1/2$ without a weak-gravity floor.

   In the resulting assumed finite-UV density with $S_{\max} = \frac{24\pi^2\kappa_{\max}^2}{\Lambda_{\min}} \gg 1$ and any finite UV cutoff $\Lambda_{\max} < \infty$ (e.g. $\Lambda_{\max} = M_{\mathrm{Pl}}^2$; note that while the trace itself is finite as $\Lambda_{\max} \to \infty$, the first moment $\langle\Lambda_{\mathrm{eff}}\rangle$ carries a logarithmic UV tail $\propto e^{-S_{\max}}\ln(\Lambda_{\max}/\Lambda_{\min})$ that vanishes exponentially for finite $\Lambda_{\max}$ but diverges if $\Lambda_{\max} = \infty$ is taken literally), both parameters pile up within $O(1/S_{\max})$ of their entropy-maximizing boundaries. **[DERIVED HERE]** `trackG_verify.py` §3 now isolates the subleading Λ coefficient with a multi-scale residual: $S_{\max}^2(\langle\Lambda-\Lambda_{\min}\rangle/\Lambda_{\min}-1/S_{\max})=3.126,\,3.062,\,3.030$ at $S_{\max}=100,200,400$ (finite $\Lambda_{\max}/\Lambda_{\min}=10^{10}$), converging to 3 with error halving per doubling; the leading term alone is rejected. The $1/S_{\max}$ widths of $\kappa^2$ are large-$S_{\max}$ asymptotics, and the Λ mean diverges logarithmically if $\Lambda_{\max}=\infty$.
   $$\frac{\langle\Lambda_{\mathrm{eff}} - \Lambda_{\min}\rangle}{\Lambda_{\min}} = \frac{1}{S_{\max}} + \frac{3}{S_{\max}^2} + O(S_{\max}^{-3}), \qquad \frac{\langle\kappa_{\max}^2 - \kappa_{\mathrm{ren}}^2\rangle}{\kappa_{\max}^2} = \frac{1}{S_{\max}} + O(S_{\max}^{-2}), \qquad \frac{\sigma_{\kappa^2}}{\kappa_{\max}^2} = \frac{1}{S_{\max}} + O(S_{\max}^{-2}).$$
4. *(Continuous vs. discrete bounded odd $\sigma, \hat\sigma$):* For *non-compact* $T_2 \in \mathbb{R}$, replacing flat canonical $d\Pi_\eta$ by the bare bounded-flux measure $dp_2 = \frac{\hat\sigma'(\kappa^2/M_{\mathrm{Pl}}^2)}{M_{\mathrm{Pl}}^2}\,d\kappa^2$ with a standard bounded odd function $\hat\sigma(v) = \hat\sigma_0\tanh(v)$ (`1505.01492`) gives asymptotic decay $\hat\sigma'(v) \sim 4\hat\sigma_0 e^{-2\kappa^2/M_{\mathrm{Pl}}^2}$, competing against $e^{+24\pi^2\kappa^2/\Lambda_{\min}}$ (`trackG_verify.py` §4):
   $$dp_2\,e^{S_{\mathrm{dS}}} \sim \exp\!\left[\left(\frac{24\pi^2}{\Lambda_{\min}} - \frac{2}{M_{\mathrm{Pl}}^2}\right)\kappa^2\right] d\kappa^2,$$
   which **still diverges** whenever $\Lambda_{\min} < 12\pi^2 M_{\mathrm{Pl}}^2 \approx 118.4\,M_{\mathrm{Pl}}^2$ (for $\Lambda_{\mathrm{obs}}$, the gravitational exponent exceeds the $\tanh$ damping exponent by a factor of $7.51 \times 10^{121}$!). This fixed measure also diverges at equality, where the integrand approaches a positive constant.

[CONJECTURE] A gravitational sector measure could select a weak-gravity cutoff. The conditional integral supplies no universal floor.

---

## 4. Does Radiative Cancellation Survive Inside the Type $\mathrm{II}_1$ Algebra? (Theorem G.3)

We can now give the exact answer to Phase 2's open question for Track G:

### G.3 Proposed Radiative Stability of the Projected Algebra [CONJECTURE]

[DERIVED HERE] A periodic second clock and bounded conjugate flux give finitely many lattice labels. A finite matrix factor requires physical inter-sector operators; the entropy cutoff remains separate. The zero-mode flux relation holds at fixed renormalized geometry under the compensating shifts. [CONJECTURE] Radiative stability of the projected quantum theory. An absolute ratio bound alone fixes neither the dS sign nor a positive curvature floor without derivative bounds.

1. At fixed renormalized parameters, the geometric coordinates remain fixed by substitution under the stated bare shifts.
2. A cutoff can be imposed directly on renormalized geometry. A flux magnitude lower bound requires an independent sign choice and control of the derivative ratio.
   $$\Lambda_{\mathrm{eff}} = \frac{\Delta\Lambda}{\kappa_{\mathrm{ren}}^2} = -\frac{\mu^4}{2 M_{\mathrm{Pl}}^2}\frac{\hat\sigma'(\kappa^2/M_{\mathrm{Pl}}^2)}{\sigma'(\rho_b/\mu^4)}\frac{\int\hat F_4}{\int F_4},$$
   The allowed quantum operators, spectrum, measure and feasibility of compensating shifts on a discrete flux lattice require further work.
3. **Unresolved limitations (honest boundary):**
   - **Graviton loops (`1505.01492` footnote 1):** Matter-loop sequestering does **not** cancel graviton loops (or mixed graviton–matter loops involving internal graviton propagators).
   - **Origin of numerical scales:** Just as single-3-form UOC does not explain why $\Lambda_{\min}\ell_P^2 \approx 2.8 \times 10^{-122}$, bi-unimodular UOC explains neither the value of $r_{\min}$ nor why $\kappa_{\max}^2 \sim M_{\mathrm{Pl}}^2$.

---

## 5. Summary Table: Single-3-Form UOC vs. Bi-Unimodular Local Sequestering

| Property | Single-3-Form UOC (Phase 2 Track A) | Bi-Unimodular Local Sequestering (`1505.01492`, Track G) |
|---|---|---|
| Active modular clock | $(\tilde s, X = -S_{\mathrm{dS}})$, $\dot{\tilde s} = 1/\beta$ | $(s_{\mathrm{mod}}, X = -S_{\mathrm{dS}})$, $\dot s_{\mathrm{mod}} = 1/\beta$ (identical!) |
| Extra canonical pair | None | Frozen pair $(\eta, \Pi_\eta = \kappa_{\mathrm{ren}}^2)$, $\dot\eta = 0$, $\dot\Pi_\eta = 0$ |
| Conditional algebra type | Positive-energy corner in the assumed model | Type II∞ if the full independent second factor is present |
| Cutoffs | Conditional entropy integral uses a positive Λ cutoff | The flat measure requires cutoffs in the divergent directions; compact flux gives a finite label count |
| UV / strong-gravity trace | UV-finite ($\Lambda_{\max} \to \infty$) | UV-finite ($\Lambda_{\max} \to \infty$) **and** strong-gravity-finite ($G_{\mathrm{ren}} \to \infty$) |
| Matter vacuum loops | UOC protection open | Established for the source’s local sequestering under its hypotheses; projected quantum stability open |
| Graviton loops | Unprotected | **Unprotected** (`1505.01492` footnote 1) |
