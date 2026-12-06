# Track G: Bi-Unimodular (Local Sequestering) Crossed Product — Exact 2D Symplectomorphism, Weak-Gravity Bound, and Radiative Stability in Type $\mathrm{II}_1$

**Status:** Complete (2026-12-06). Symbolic and numerical verification: [`trackG_verify.py`](trackG_verify.py), printed log [`trackG_verify_output.txt`](trackG_verify_output.txt), machine-readable summary [`trackG_verify_results.json`](trackG_verify_results.json).  
**Conventions:** $\hbar = c = 1$, signature $(-,+,+,+)$, $\kappa_{\mathrm{ren}}^2 = (8\pi G_{\mathrm{ren}})^{-1} = (M_{\mathrm{Pl}}^{\mathrm{ren}})^2$, $\rho_{\mathrm{eff}} = \rho_b + V_{\mathrm{vac}} = \kappa_{\mathrm{ren}}^2\Lambda_{\mathrm{eff}}$ (mass dimension 4), geometric $\Lambda_{\mathrm{eff}} = R/4$ on pure dS (mass dimension 2). Epistemic labels: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved analytically and verified in `trackG_verify.py`), **[CONJECTURE]**.

---

## Executive Summary of Proved Results

Phase 2 Track C showed that manifestly local vacuum energy sequestering ([Kaloper, Padilla, Stefanyszyn & Zahariade, arXiv:1505.01492](https://arxiv.org/abs/1505.01492)) is structurally a bi-unimodular (two-3-form) generalization of Henneaux–Teitelboim (HT) gravity. Track G corrects a framing erratum in Track C, quantizes **both** 3-form zero modes $(A_3, \hat A_3)$ on the 4D de Sitter static patch, and determines exactly when Type $\mathrm{II}_1$ finiteness and radiative vacuum-energy cancellation coexist:

1. **Erratum to Phase 2 Track C (`1505.01492` Primary-Source Audit) [ESTABLISHED]:** Track C (§3) wrote the local sequestering action in Einstein-frame form with a fixed $M_{\mathrm{Pl}}^2 R/2$ and a matter-scale multiplier $\lambda$. In the primary source ([arXiv:1505.01492](https://arxiv.org/abs/1505.01492), eq. (7) / `\label{actionJloc}`), the manifestly local action is actually formulated in **Jordan frame** with a *dynamically constant* bare Planck mass squared $\kappa^2(x)$ multiplying $R$ and coupled to $\hat F_4 = d\hat A_3$ via $\hat\sigma(\kappa^2/M_{\mathrm{Pl}}^2)\hat F_4$. Two critical caveats from `1505.01492` also constrain any quantum-gravity embedding: (i) **footnote 1** explicitly excludes graviton loops (only matter vacuum loops are sequestered), and (ii) **footnote 4** requires $\sigma, \hat\sigma$ to be **nonlinear** functions so that arbitrary finite values of $G_N$ and $\Lambda_{\mathrm{eff}}$ can be realized by arbitrary 4-form fluxes.
2. **Theorem G.1 (Exact 2D Symplectomorphism & 50/50 Wald Entropy Split) [DERIVED HERE]:** For *arbitrary* smooth nonlinear $\sigma, \hat\sigma$ ($\sigma' \neq 0, \hat\sigma' \neq 0$), the 4D canonical phase space $(T_1, p_1; T_2, p_2)$ of the two 3-forms admits an **exact global symplectomorphism** (`trackG_verify.py` §2, $J^T \Omega J = \Omega$, $\det J = 1$, all Weyl commutators exact):
   $$X = -S_{\mathrm{dS}}(\rho_{\mathrm{eff}}, \kappa_{\mathrm{ren}}^2) = -\frac{24\pi^2 \kappa_{\mathrm{ren}}^4}{\rho_{\mathrm{eff}}}, \qquad \Pi_\eta = \kappa_{\mathrm{ren}}^2,$$
   $$s_{\mathrm{mod}} = \frac{\sigma'}{\mu^4}\frac{T_1}{\mathrm{Vol}(S^4)}, \qquad \eta = \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}\frac{\sigma'}{\mu^4}\,T_1 + \frac{\hat\sigma'}{M_{\mathrm{Pl}}^2}\,T_2.$$
   On every de Sitter static patch, the two canonical pairs **decouple dynamically** (`trackG_verify.py` §1–2):
   $$\dot s_{\mathrm{mod}} = \frac{1}{\beta}, \qquad \dot\eta = 0, \qquad -\beta\big(\delta H_\xi^{(1)} + \delta H_\xi^{(2)}\big) = \delta S_{\mathrm{dS}},$$
   with an exact **50/50 Wald entropy split** at fixed $\rho_{\mathrm{eff}}$ ($\partial S_{\mathrm{dS}}/\partial\kappa_{\mathrm{ren}}^2 = \frac{1}{2}\cdot 2S_{\mathrm{dS}}/\kappa_{\mathrm{ren}}^2$ from explicit $1/(4G_{\mathrm{ren}})$ coupling variation $+ \frac{1}{2}\cdot 2S_{\mathrm{dS}}/\kappa_{\mathrm{ren}}^2$ from horizon area variation $A \propto \kappa_{\mathrm{ren}}^2/\rho_{\mathrm{eff}}$).
3. **Theorem G.2 (Bi-Unimodular Operator Algebra Type & Weak-Gravity Bound $G_{\mathrm{ren}} \ge G_{\min} > 0$) [DERIVED HERE]:** Because $(\eta, \Pi_\eta)$ has zero Hamiltonian flow ($\dot\eta = \dot\Pi_\eta = 0$) and commutes with the static-patch modular constraint $H_{\mathrm{mod}} + X = 0$:
   - **Unconstrained quantization of both 3-forms destroys Type $\mathrm{II}_1$ finiteness:**
     $$\mathcal{M}_{\mathrm{bi}} = \mathcal{M}_{\mathrm{UOC}} \,\bar\otimes\, \mathcal{B}\big(L^2(\mathbb{R}_{\Pi_\eta})\big) = \mathrm{II}_1 \,\bar\otimes\, \mathrm{I}_\infty = \textbf{Type }\mathrm{II}_\infty.$$
   - **Restoring Type $\mathrm{II}_1$ finiteness** requires *either* (a) superselecting $\kappa_{\mathrm{ren}}^2$ (replacing $\mathcal{B}(L^2)$ by the abelian center $L^\infty$, yielding a direct integral $\int^\oplus \mathcal{M}_{\mathrm{UOC}}(\kappa_{\mathrm{ren}}^2)\,d\nu$) *or* (b) compactifying / flux-quantizing $\eta \sim \eta + L_\eta$ so $\dim\mathcal{H}_\eta = N_\eta < \infty$ ($\mathcal{M}_{\mathrm{UOC}} \otimes M_{N_\eta}(\mathbb{C})$, a strict Type $\mathrm{II}_1$ factor).
   - **New Weak-Gravity Obstruction:** Evaluating the exact closed-form 2D Takesaki gravitational trace on $\mathcal{R} = [\Lambda_{\min}, \Lambda_{\max}] \times [\kappa_{\min}^2, \kappa_{\max}^2]$ (`trackG_verify.py` §3) proves it is **UV-finite** ($\Lambda_{\max} \to \infty$) and **strong-gravity-finite** ($\kappa_{\min}^2 \to 0^+$), while diverging exponentially in **two** limits: $\Lambda_{\min} \to 0^+$ (Theorem A.2) **and** $\kappa_{\max}^2 \to \infty \iff G_{\mathrm{ren}} \to 0^+$. Thus a normalizable maximum-entropy state strictly requires **both** $\Lambda_{\mathrm{eff}} \ge \Lambda_{\min} > 0$ **and** a positive lower bound on Newton's constant:
     $$\kappa_{\mathrm{ren}}^2 \le \kappa_{\max}^2 < \infty \iff G_{\mathrm{ren}} \ge G_{\min} \equiv \frac{1}{8\pi\kappa_{\max}^2} > 0.$$
   - **Bounded odd $\sigma, \hat\sigma$ cannot regulate this divergence (`trackG_verify.py` §4):** Even for $\hat\sigma(v) = \hat\sigma_0\tanh(v)$, the Jacobian decay $\hat\sigma' \sim e^{-2\kappa^2/M_{\mathrm{Pl}}^2}$ loses to $e^{24\pi^2\kappa^2/\Lambda_{\min}}$ whenever $\Lambda_{\min} < 12\pi^2 M_{\mathrm{Pl}}^2$ (violated by a factor of $7.5 \times 10^{121}$ in our universe!).
4. **Theorem G.3 (Conditional Survival of Radiative Cancellation Inside Type $\mathrm{II}_1$) [DERIVED HERE]:** Matter vacuum-energy cancellation survives inside the Type $\mathrm{II}_1$ algebra **if and only if** the spectral cutoff $\Lambda_{\mathrm{eff}} \ge \Lambda_{\min} > 0$ is imposed on the **renormalized geometric / IR flux-ratio invariant** $|\int\hat F_4 / \int F_4| \ge r_{\min} > 0$ (not on bare $\rho_b$), and remains strictly limited to matter loops (graviton loops are not sequestered, per `1505.01492` footnote 1).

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

### Theorem G.1 (Exact 2D Symplectomorphism, Decoupled Zero Mode, and 50/50 Wald Split) [DERIVED HERE]

*For any smooth monotonic functions $\sigma, \hat\sigma$ ($\sigma' \neq 0, \hat\sigma' \neq 0$) and fixed matter-loop renormalizations $(V_{\mathrm{vac}}, \Delta\kappa_{\mathrm{loop}}^2)$:*

1. *(Exact Iyer–Wald first law & 50/50 Wald split):* Across all variations $(\delta\rho_b, \delta\kappa^2)$ of the static patch (`trackG_verify.py` §1, residual $= 0$):
   $$-\beta\big(\delta H_\xi^{(1)} + \delta H_\xi^{(2)}\big) = -\frac{24\pi^2\kappa_{\mathrm{ren}}^4}{\rho_{\mathrm{eff}}^2}\,\delta\rho_b + \frac{48\pi^2\kappa_{\mathrm{ren}}^2}{\rho_{\mathrm{eff}}}\,\delta\kappa^2 = \delta S_{\mathrm{dS}}(\rho_{\mathrm{eff}}, \kappa_{\mathrm{ren}}^2).$$
   At fixed $\rho_{\mathrm{eff}}$, the entropy variation $\frac{\partial S_{\mathrm{dS}}}{\partial\kappa_{\mathrm{ren}}^2} = \frac{2 S_{\mathrm{dS}}}{\kappa_{\mathrm{ren}}^2}$ splits **exactly 50/50** between the explicit Wald coupling shift $2\pi A\,\delta\kappa^2 = S_{\mathrm{dS}}\frac{\delta\kappa^2}{\kappa_{\mathrm{ren}}^2}$ and the induced horizon-area shift $2\pi\kappa_{\mathrm{ren}}^2\delta A = S_{\mathrm{dS}}\frac{\delta\kappa^2}{\kappa_{\mathrm{ren}}^2}$. Equivalently, in $(\Lambda_{\mathrm{eff}}, \kappa_{\mathrm{ren}}^2)$ coordinates, $-\beta\delta H_\xi^{(2)} = +2 S_{\mathrm{dS}}\frac{\delta\kappa^2}{\kappa_{\mathrm{ren}}^2}$ while $-\beta\delta H_\xi^{(1)} = -\frac{S_{\mathrm{dS}}}{\Lambda_{\mathrm{eff}}}\delta\Lambda_{\mathrm{eff}} - S_{\mathrm{dS}}\frac{\delta\kappa^2}{\kappa_{\mathrm{ren}}^2}$, summing identically to $\delta(2\pi\kappa_{\mathrm{ren}}^2 A)$.
2. *(Exact 2D symplectomorphism):* The Type-2 generating function $F_2(T_1, T_2; X, \Pi_\eta) = p_1(X,\Pi_\eta)T_1 + p_2(X,\Pi_\eta)T_2$, with inverse map $\kappa_{\mathrm{ren}}^2 = \Pi_\eta$, $\rho_{\mathrm{eff}} = -24\pi^2\Pi_\eta^2/X$, defines an exact global symplectomorphism $(T_1, p_1; T_2, p_2) \mapsto (s_{\mathrm{mod}}, X; \eta, \Pi_\eta)$ on $\{(X, \Pi_\eta) \in (-\infty, 0) \times (0, \infty)\}$:
   $$X = -S_{\mathrm{dS}} = -\frac{24\pi^2\kappa_{\mathrm{ren}}^4}{\rho_{\mathrm{eff}}}, \qquad \Pi_\eta = \kappa_{\mathrm{ren}}^2,$$
   $$s_{\mathrm{mod}} = \frac{\sigma'}{\mu^4}\,\frac{T_1}{\mathrm{Vol}(S^4)}, \qquad \eta = \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}\frac{\sigma'}{\mu^4}\,T_1 + \frac{\hat\sigma'}{M_{\mathrm{Pl}}^2}\,T_2. \tag{G.7}$$
   All six Poisson brackets are exact ($J^T\Omega J = \Omega$, $\det J = 1$), and under the half-density unitary pullback $U\psi(X,\Pi_\eta) = |\det\frac{\partial(p_1,p_2)}{\partial(X,\Pi_\eta)}|^{1/2}\psi(p_1,p_2)$ the Weyl-ordered operators obey $[\hat s_{\mathrm{mod}}, \hat X] = i$, $[\hat\eta, \hat\Pi_\eta] = i$, $[\hat s_{\mathrm{mod}}, \hat\eta] = [\hat s_{\mathrm{mod}}, \hat\Pi_\eta] = [\hat\eta, \hat X] = [\hat X, \hat\Pi_\eta] = 0$ identically (`trackG_verify.py` §2).
3. *(Exact dynamical decoupling):* Along the static-patch Killing flow **(G.5)** (`trackG_verify.py` §2):
   $$\dot s_{\mathrm{mod}} = \frac{1}{\beta}, \qquad \dot\eta = 0, \qquad \dot X = 0, \qquad \dot\Pi_\eta = 0.$$
   Thus **only $(s_{\mathrm{mod}}, X)$ acts as a clock**; the second canonical pair $(\eta, \Pi_\eta)$ is a completely frozen, zero-Hamiltonian topological sector!

**Proof.** Differentiating $F_2$ directly yields $\partial_X F_2 = (\partial_X p_1) T_1 = \frac{\sigma'}{\mu^4}\frac{24\pi^2\Pi_\eta^2}{X^2} T_1 = \frac{\sigma'}{\mu^4}\frac{T_1}{\mathrm{Vol}(S^4)}$ (since $\partial_X p_2 = 0$), and $\partial_{\Pi_\eta} F_2 = (\partial_{\Pi_\eta} p_1)T_1 + (\partial_{\Pi_\eta} p_2)T_2 = \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}\frac{\sigma'}{\mu^4}T_1 + \frac{\hat\sigma'}{M_{\mathrm{Pl}}^2}T_2$. Substituting **(G.5)** into $\dot s_{\mathrm{mod}}$ and $\dot\eta$ cancels $\sigma'$ and $\hat\sigma'$ identically, leaving $\dot s_{\mathrm{mod}} = V_\xi/\mathrm{Vol}(S^4) = 1/\beta$ and $\dot\eta = \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}V_\xi - \frac{2\rho_{\mathrm{eff}}}{\kappa_{\mathrm{ren}}^2}V_\xi = 0$. All matrix and operator identities are verified symbolically in `trackG_verify.py` §2. $\blacksquare$

---

## 3. Bi-Unimodular Operator Algebra Type and the Weak-Gravity Obstruction (Theorem G.2)

Now quantize the bi-unimodular static-patch system alongside the static-patch QFT algebra $\mathcal{A}_0$ (Type $\mathrm{III}_1$) with modular Hamiltonian $H_{\mathrm{mod}} = \beta H_{\mathrm{QFT}}$. Because the gravitational Hamiltonian constraint enforces $\delta S_{\mathrm{dS}} + \delta S_{\mathrm{QFT}} = 0$ (i.e., $H_{\mathrm{tot}} = H_{\mathrm{mod}} + X = 0$), the constraint generator **depends solely on $X$ and is strictly independent of both $\eta$ and $\Pi_\eta$**.

### Theorem G.2 (Algebra Classification & Dual IR/Weak-Gravity Bounds) [DERIVED HERE]

1. *(Unconstrained quantization yields Type $\mathrm{II}_\infty$, breaking finiteness):* If both 3-form zero modes are quantized on $\mathcal{H}_{\mathrm{bi}} = L^2(\mathbb{R}_X \times \mathbb{R}_{\Pi_\eta})$ and all bounded operators on the frozen pair $(\eta, \Pi_\eta)$ are retained in the static-patch algebra, then the gauge-invariant crossed product factors as
   $$\mathcal{M}_{\mathrm{bi}} = \big(\mathcal{A}_0 \otimes \mathcal{B}(L^2(\mathbb{R}_X)) \otimes \mathcal{B}(L^2(\mathbb{R}_{\Pi_\eta}))\big)^{\mathrm{Ad}(e^{i t (H_{\mathrm{mod}} + X)})} = \mathcal{M}_{\mathrm{UOC}} \,\bar\otimes\, \mathcal{B}\big(L^2(\mathbb{R}_{\Pi_\eta})\big). \tag{G.8}$$
   Even after projecting $\mathcal{M}_{\mathrm{UOC}}$ onto $X \ge -S_{\max}$ (Type $\mathrm{II}_1$), the tensor factor $\mathcal{B}(L^2(\mathbb{R}_{\Pi_\eta}))$ is Type $\mathrm{I}_\infty$, so $\mathcal{M}_{\mathrm{bi}}$ is **Type $\mathrm{II}_\infty$** ($\mathrm{Tr}_{\mathrm{bi}}(1) = \infty$): the infinite phase-space volume of the frozen zero mode $(\eta, \Pi_\eta)$ destroys maximum-entropy finiteness!
2. *(Two exact mechanisms restoring Type $\mathrm{II}_1$):*
   - **(a) Superselection of $\kappa_{\mathrm{ren}}^2$ (no $\eta$ operator in the static patch):** Dropping the non-local topological shift $\eta$ reduces $\mathcal{B}(L^2(\mathcal{J}))$ to the abelian center $L^\infty(\mathcal{J})$, yielding the von Neumann direct integral $\mathcal{M}_{\mathrm{bi}}^{\mathrm{ss}} = \int_{\mathcal{J}}^\oplus \mathcal{M}_{\mathrm{UOC}}(\Pi_\eta)\,d\nu(\Pi_\eta)$ (finite Type $\mathrm{II}_1$, non-factor, analogous to Track A Theorem A.3).
   - **(b) Compactification / flux quantization of $(\eta, \Pi_\eta)$:** If the 3-form gauge group is compact ($U(1)$ rather than $\mathbb{R}$, so $\eta \sim \eta + L_\eta$ is an $S^1$ of finite circumference $L_\eta$), then $\Pi_\eta = \kappa_{\mathrm{ren}}^2 \in \frac{2\pi}{L_\eta}\mathbb{Z}$ is discrete; restricting to a bounded interval $[\kappa_{\min}^2, \kappa_{\max}^2]$ gives a finite-dimensional Hilbert space $\mathbb{C}^{N_\eta}$ ($N_\eta = \lfloor\frac{L_\eta(\kappa_{\max}^2 - \kappa_{\min}^2)}{2\pi}\rfloor < \infty$), so $\mathcal{M}_{\mathrm{bi}} = \mathcal{M}_{\mathrm{UOC}} \otimes M_{N_\eta}(\mathbb{C})$ is a **strict Type $\mathrm{II}_1$ factor**.
3. *(Exact 2D Takesaki trace and the mandatory weak-gravity bound $G_{\mathrm{ren}} \ge G_{\min} > 0$):* On any sector rectangle $\mathcal{R} = \{\Lambda_{\mathrm{eff}} \in [\Lambda_{\min}, \Lambda_{\max}],\; \kappa_{\mathrm{ren}}^2 \in [\kappa_{\min}^2, \kappa_{\max}^2]\}$, the entropy-pinned Takesaki gravitational trace (`trackG_verify.py` §3) evaluates in **exact closed form**:
   $$\mathrm{Tr}_{\mathrm{bi}}^{\mathrm{ss}}(P_{\mathcal{R}}) = \int_{\kappa_{\min}^2}^{\kappa_{\max}^2} d\Pi_\eta \int_{-24\pi^2\Pi_\eta/\Lambda_{\min}}^{-24\pi^2\Pi_\eta/\Lambda_{\max}} e^{-X}\,dX = \frac{\Lambda_{\min}}{24\pi^2}\!\left(e^{S(\Lambda_{\min},\kappa_{\max}^2)} - e^{S(\Lambda_{\min},\kappa_{\min}^2)}\right) - \frac{\Lambda_{\max}}{24\pi^2}\!\left(e^{S(\Lambda_{\max},\kappa_{\max}^2)} - e^{S(\Lambda_{\max},\kappa_{\min}^2)}\right). \tag{G.9}$$
   Taking the four boundary limits (`trackG_verify.py` §3) reveals a sharp asymmetry:
   - **UV limit ($\Lambda_{\max} \to \infty$):** **FINITE** (second term $\to -(\kappa_{\max}^2 - \kappa_{\min}^2)$).
   - **Strong-gravity limit ($\kappa_{\min}^2 \to 0^+ \iff G_{\mathrm{ren}} \to \infty$):** **FINITE**, leaving
     $$\lim_{\substack{\Lambda_{\max}\to\infty \\ \kappa_{\min}^2\to 0^+}} \mathrm{Tr}_{\mathrm{bi}}^{\mathrm{ss}}(P_{\mathcal{R}}) = \frac{\Lambda_{\min}}{24\pi^2}\!\left(e^{24\pi^2\kappa_{\max}^2/\Lambda_{\min}} - 1\right) - \kappa_{\max}^2 < \infty.$$
   - **IR limit ($\Lambda_{\min} \to 0^+$):** **ESSENTIALLY DIVERGENT** ($\to +\infty$, reproducing Theorem A.2).
   - **Weak-gravity limit ($\kappa_{\max}^2 \to \infty \iff G_{\mathrm{ren}} \to 0^+$):** **EXPONENTIALLY DIVERGENT** ($\to +\infty$)!

   Hence a normalizable maximum-entropy / Hartle–Hawking state in bi-unimodular gravity **strictly requires BOTH**:
   $$\Lambda_{\mathrm{eff}} \ge \Lambda_{\min} > 0 \qquad \textbf{AND} \qquad \kappa_{\mathrm{ren}}^2 \le \kappa_{\max}^2 < \infty \iff G_{\mathrm{ren}} \ge G_{\min} > 0. \tag{G.10}$$
   In the resulting maximum-entropy state with $S_{\max} = \frac{24\pi^2\kappa_{\max}^2}{\Lambda_{\min}} \gg 1$, both parameters pile up within $O(1/S_{\max})$ of their entropy-maximizing boundaries (`trackG_verify.py` §3):
   $$\frac{\langle\Lambda_{\mathrm{eff}} - \Lambda_{\min}\rangle}{\Lambda_{\min}} = \frac{1}{S_{\max}} + O(S_{\max}^{-2}), \qquad \frac{\langle\kappa_{\max}^2 - \kappa_{\mathrm{ren}}^2\rangle}{\kappa_{\max}^2} = \frac{1}{S_{\max}} + O(S_{\max}^{-2}), \qquad \frac{\sigma_{\kappa^2}}{\kappa_{\max}^2} = \frac{1}{S_{\max}}.$$
4. *(Failure of bounded odd $\sigma, \hat\sigma$ to regulate the weak-gravity divergence):* Even if one replaces flat canonical $d\Pi_\eta$ by the bare bounded-flux measure $dp_2 = \frac{\hat\sigma'(\kappa^2/M_{\mathrm{Pl}}^2)}{M_{\mathrm{Pl}}^2}\,d\kappa^2$ with a standard bounded odd function $\hat\sigma(v) = \hat\sigma_0\tanh(v)$ (`1505.01492`), the asymptotic decay $\hat\sigma'(v) \sim 4\hat\sigma_0 e^{-2\kappa^2/M_{\mathrm{Pl}}^2}$ competes against $e^{+24\pi^2\kappa^2/\Lambda_{\min}}$ (`trackG_verify.py` §4):
   $$dp_2\,e^{S_{\mathrm{dS}}} \sim \exp\!\left[\left(\frac{24\pi^2}{\Lambda_{\min}} - \frac{2}{M_{\mathrm{Pl}}^2}\right)\kappa^2\right] d\kappa^2,$$
   which **still diverges** whenever $\Lambda_{\min} < 12\pi^2 M_{\mathrm{Pl}}^2 \approx 118.4\,M_{\mathrm{Pl}}^2$ (for $\Lambda_{\mathrm{obs}}$, the gravitational exponent exceeds the $\tanh$ damping exponent by a factor of $7.51 \times 10^{121}$!). Thus bounded odd $\sigma, \hat\sigma$ cannot substitute for a hard upper bound $\kappa_{\mathrm{ren}}^2 \le \kappa_{\max}^2$ (or super-exponential cutoff).

*(Physical remark [CONJECTURE]):* The requirement $G_{\mathrm{ren}} \ge G_{\min} > 0$ is strikingly reminiscent of the **Weak Gravity Conjecture / Swampland "gravity cannot decouple" principle**: in the bi-unimodular static patch, sending $G \to 0$ at fixed $\Lambda > 0$ drives $S_{\mathrm{dS}} = 3\pi/(G\Lambda) \to \infty$ and destroys the finite-entropy Type $\mathrm{II}_1$ algebra!

---

## 4. Does Radiative Cancellation Survive Inside the Type $\mathrm{II}_1$ Algebra? (Theorem G.3)

We can now give the exact answer to Phase 2's open question for Track G:

### Theorem G.3 (Conditional Survival of Matter-Loop Sequestering in Type $\mathrm{II}_1$) [DERIVED HERE]

*Under arbitrary matter-sector loop shifts $V_{\mathrm{vac}} \to V_{\mathrm{vac}} + \delta V$ ($|\delta V| \lesssim \mu^4$) and induced Planck-scale shifts $\Delta\kappa_{\mathrm{loop}}^2 \to \Delta\kappa_{\mathrm{loop}}^2 + \delta\kappa^2$ ($|\delta\kappa^2| \lesssim M_{\mathrm{Pl}}^2$):*

1. **Exact invariance of the physical symplectomorphism and modular flow:** Shifting bare variables $(\rho_b, \kappa^2) \mapsto (\rho_b - \delta V, \kappa^2 - \delta\kappa^2)$ leaves $(X, \Pi_\eta) = (-S_{\mathrm{dS}}, \kappa_{\mathrm{ren}}^2)$, the modular rate $\dot s_{\mathrm{mod}} = 1/\beta$, the frozen mode $\dot\eta = 0$, and the static-patch QFT + crossed-product algebra **strictly invariant** (`trackG_verify.py` §2).
2. **Crucial condition on the Type $\mathrm{II}_1$ spectral projection:** For radiative stability to survive the Type $\mathrm{II}_1$ projection $P_{\mathcal{R}}$, the lower bound $\Lambda_{\mathrm{eff}} \ge \Lambda_{\min} > 0$ and upper bound $\kappa_{\mathrm{ren}}^2 \le \kappa_{\max}^2$ **must be imposed on the renormalized geometric / IR flux-ratio observables**, *not* on bare $(\rho_b, \kappa^2)$. Because **(G.3)** expresses
   $$\Lambda_{\mathrm{eff}} = \frac{\Delta\Lambda}{\kappa_{\mathrm{ren}}^2} = -\frac{\mu^4}{2 M_{\mathrm{Pl}}^2}\frac{\hat\sigma'(\kappa^2/M_{\mathrm{Pl}}^2)}{\sigma'(\rho_b/\mu^4)}\frac{\int\hat F_4}{\int F_4},$$
   a topological lower bound on the IR flux ratio $|\int\hat F_4/\int F_4| \ge r_{\min} > 0$ (e.g., excluding the $n_{\hat F} = 0$ topological sector when $\hat F_4$ flux is quantized) protects $\Lambda_{\min} > 0$ from $O(\mu^4)$ matter-loop shifts up to $\mathcal{O}(1)$ factors of $\hat\sigma'/\sigma'$ (provided $|\rho_b| \lesssim \mu^4$ and $\kappa^2 \lesssim M_{\mathrm{Pl}}^2$ so $\sigma', \hat\sigma'$ stay $\mathcal{O}(1)$). By contrast, naively imposing a bare cutoff $\rho_b \ge \rho_{b,\min}$ would immediately reintroduce the $O(\mu^4)$ radiative instability into $\Lambda_{\min} = (\rho_{b,\min} + V_{\mathrm{vac}})/\kappa_{\mathrm{ren}}^2$.
3. **Unresolved limitations (honest boundary):**
   - **Graviton loops (`1505.01492` footnote 1):** Matter-loop sequestering does **not** cancel graviton loops (or mixed graviton–matter loops involving internal graviton propagators).
   - **Origin of numerical scales:** Just as single-3-form UOC does not explain why $\Lambda_{\min}\ell_P^2 \approx 2.8 \times 10^{-122}$, bi-unimodular UOC explains neither the value of $r_{\min}$ nor why $\kappa_{\max}^2 \sim M_{\mathrm{Pl}}^2$.

---

## 5. Summary Table: Single-3-Form UOC vs. Bi-Unimodular Local Sequestering

| Property | Single-3-Form UOC (Phase 2 Track A) | Bi-Unimodular Local Sequestering (`1505.01492`, Track G) |
|---|---|---|
| Active modular clock | $(\tilde s, X = -S_{\mathrm{dS}})$, $\dot{\tilde s} = 1/\beta$ | $(s_{\mathrm{mod}}, X = -S_{\mathrm{dS}})$, $\dot s_{\mathrm{mod}} = 1/\beta$ (identical!) |
| Extra canonical pair | None | Frozen pair $(\eta, \Pi_\eta = \kappa_{\mathrm{ren}}^2)$, $\dot\eta = 0$, $\dot\Pi_\eta = 0$ |
| Naive quantization type | Type $\mathrm{II}_1$ (for $\Lambda \ge \Lambda_{\min} > 0$) | **Type $\mathrm{II}_\infty$** ($\mathcal{M}_{\mathrm{UOC}} \bar\otimes \mathcal{B}(L^2(\mathbb{R}))$) |
| Type $\mathrm{II}_1$ restoration | $\Lambda \ge \Lambda_{\min} > 0$ | Superselection or compact/flux-quantized $\eta$, **plus** $\Lambda_{\mathrm{eff}} \ge \Lambda_{\min} > 0$ **and** $G_{\mathrm{ren}} \ge G_{\min} > 0$ |
| UV / strong-gravity trace | UV-finite ($\Lambda_{\max} \to \infty$) | UV-finite ($\Lambda_{\max} \to \infty$) **and** strong-gravity-finite ($G_{\mathrm{ren}} \to \infty$) |
| Matter vacuum loops | Unprotected (UV-sensitive $\Lambda_{\min}$) | **Sequestered** if cutoff placed on IR flux ratio $|\int\hat F_4/\int F_4| \ge r_{\min} > 0$ |
| Graviton loops | Unprotected | **Unprotected** (`1505.01492` footnote 1) |
