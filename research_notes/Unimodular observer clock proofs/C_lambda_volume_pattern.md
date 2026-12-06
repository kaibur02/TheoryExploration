# Track C: Is $\Lambda \leftrightarrow \text{Volume}$ One Mathematical Structure? Covariant Phase-Space Unification Across Five Frameworks

**Status:** Complete (2026-12-06). Symbolic verification: [`trackC_verify.py`](trackC_verify.py), printed log [`trackC_verify_output.txt`](trackC_verify_output.txt), machine-readable summary [`trackC_verify_results.json`](trackC_verify_results.json).  
**Conventions:** $\hbar = c = 1$, signature $(-,+,+,+)$, volume 4-form $\boldsymbol{\epsilon} = \sqrt{-g}\,d^4x$. Epistemic labels: **[ESTABLISHED]**, **[DERIVED HERE]**, **[CONJECTURE]**.

---

## Executive Summary of Proved Results

The cosmological constant $\Lambda$ appears canonically or thermodynamically paired with a "volume" in five seemingly disparate programs: (1) Henneaux–Teitelboim (HT) unimodular gravity (4-volume clock $T$), (2) Chernyavsky–Hajian 3-form conserved charges, (3) Kastor–Ray–Traschen black-hole chemistry ($P = -\Lambda/(8\pi G)$, thermodynamic volume $V_{\mathrm{th}}$), (4) Jacobson's entanglement equilibrium and Jacobson–Visser causal-diamond thermodynamics, and (5) Kaloper–Padilla vacuum energy sequestering (global 4-volume average $\langle R\rangle$ and local 4-forms). Track C proves **precisely to what extent these are ONE structure, and where genuine geometric/physical distinctions live**:

1. **Theorem C.1 (Universal Iyer–Wald Covariant Phase-Space Origin) [DERIVED HERE]:** All five pairings originate from **one single differential-form presymplectic structure** on the space of solutions with a topological 3-form $A_3$ ($dA_3 = \boldsymbol{\epsilon}$) coupled to $\Lambda$:
   $$\boldsymbol{\Theta}_\Lambda = \frac{\Lambda}{8\pi G}\,\delta A_3, \qquad \boldsymbol{\omega}_\Lambda(\delta_1, \delta_2) = \frac{1}{8\pi G}\big(\delta_1\Lambda\,\delta_2 A_3 - \delta_2\Lambda\,\delta_1 A_3\big).$$
   Contracting with *any* vector field $v$ (Killing vector $\xi$ or conformal Killing vector $\zeta$) on a Cauchy slice $\Sigma$ via Cartan's magic formula $\mathcal{L}_v A_3 = \iota_v dA_3 + d(\iota_v A_3) = \iota_v\boldsymbol{\epsilon} + d(\iota_v A_3)$ yields the **universal $\Lambda$–volume Hamiltonian variation**:
   $$\delta H_v^{(\Lambda)} = \frac{\delta\Lambda}{8\pi G}\left(\int_\Sigma \iota_v\boldsymbol{\epsilon} + \int_{\partial\Sigma} \iota_v A_3\right).$$
   - The **bulk 3-form $\int_\Sigma \iota_v\boldsymbol{\epsilon}$** is simultaneously: (i) the HT unimodular 4-volume rate $dT/dt$ along $v$, (ii) the Kastor–Ray–Traschen Killing-potential thermodynamic volume $V_\xi = \int_{\partial\Sigma}\boldsymbol{\omega}_\xi$ (for Killing $\xi$, where $d(\iota_\xi\boldsymbol{\epsilon}) = 0 \implies \iota_\xi\boldsymbol{\epsilon} = d\boldsymbol{\omega}_\xi$), (iii) the Chernyavsky–Hajian chemical potential conjugate to the 3-form Noether charge $p_T = \Lambda/(8\pi G) = -P$, and (iv) the Jacobson–Visser conformal-Killing diamond volume $V_\zeta$ (for conformal Killing $\zeta$).
2. **Theorem C.2 (Exact Interpolation From Jacobson's Small Ball to CLPW's Static Patch) [DERIVED HERE]:** For a causal diamond of *arbitrary* areal radius $R \in (0, \ell]$ in 4D de Sitter space, the exact unit-surface-gravity ($\kappa = 1$) conformal Killing vector $\zeta$ yields the closed-form thermodynamic volume (`trackC_verify.py` §2):
   $$V_\zeta(R, \ell) = \int_\Sigma \iota_\zeta\boldsymbol{\epsilon} = \frac{\ell^2}{R}\left[\frac{4\pi}{3}R^3 - \sqrt{1 - \frac{R^2}{\ell^2}}\,V_{\mathrm{spatial}}(R, \ell)\right] = \frac{2\pi\ell^2}{3R}\left(3R\ell^2 - R^3 - 3\ell^2\sqrt{\ell^2 - R^2}\arcsin\frac{R}{\ell}\right),$$
   which obeys the **exact master first-law identity for every $R \in (0, \ell]$** (`trackC_verify.py` §3, residual $= 0$):
   $$\delta\!\left(\frac{A}{4G}\right) - \frac{k}{4G}\,\delta V_{\mathrm{spatial}} = -\beta_\zeta\,\frac{V_\zeta\,\delta\Lambda}{8\pi G}, \qquad k = \frac{2}{R}\sqrt{1 - \frac{R^2}{\ell^2}}, \qquad \beta_\zeta = \frac{2\pi}{\kappa} = 2\pi.$$
   This single identity bridges **both** ends of the literature seamlessly:
   - **$R \ll \ell$ (Jacobson `1505.04753`):** $V_\zeta = \frac{4\pi}{15}R^4 + \frac{16\pi}{105\ell^2}R^6 + O(R^8)$; holding $V_{\mathrm{spatial}}$ fixed gives Jacobson's exact fixed-volume area deficit $\delta A|_V = -\frac{4\pi}{15}R^4\delta\Lambda$.
   - **$R \to \ell$ (CLPW / UOC static patch):** $k \to 0$ (the $\delta V_{\mathrm{spatial}}$ term vanishes identically at the extremal horizon!), and $V_\zeta(\ell, \ell) = \frac{4\pi}{3}\ell^4 = \ell\,V_\xi(\ell) = \frac{\mathrm{Vol}(S^4)}{2\pi}$, collapsing identically to our Phase 1 / Track A identity $\delta(A/4G) = -\beta(\Lambda) V_\xi(\Lambda)\,\delta\Lambda/(8\pi G)$.
3. **Theorem C.3 (Exact Classification — Why Not All "Volumes" Are Equal) [DERIVED HERE]:** Despite sharing one covariant phase-space origin, two critical distinctions must not be conflated:
   - **Proper spatial 3-volume $V_{\mathrm{spatial}}$ vs. thermodynamic Killing volume $V_\xi$:** In the full de Sitter static patch, $V_{\mathrm{spatial}}(\ell) = \pi^2\ell^3$ whereas $V_\xi(\ell) = \frac{4\pi}{3}\ell^3$ — a ratio of $\frac{3\pi}{4} \approx 2.356$. $V_{\mathrm{spatial}}$ is conjugate to the boundary mean curvature $k/(4G)$ (York boundary term), *not* to $\Lambda$; $\Lambda$ is always conjugate to the lapse-weighted integral $\int_\Sigma \iota_v\boldsymbol{\epsilon}$.
   - **Global vs. Local Sequestering:** Global sequestering ([Kaloper & Padilla, arXiv:1309.6562](https://arxiv.org/abs/1309.6562)) enforces a finite total spacetime 4-volume $V_4 = \int_{\mathcal{M}}\boldsymbol{\epsilon} < \infty$ (incompatible with eternal $\Lambda > 0$ de Sitter). By contrast, **manifestly local sequestering** ([Kaloper, Padilla, Stefanyszyn, Zahariade, arXiv:1505.01492](https://arxiv.org/abs/1505.01492)) is **bi-unimodular (two-3-form) HT gravity** ($\boldsymbol{\Theta}_{\mathrm{seq}} = \sigma(\Lambda_b)\,\delta A_3 + \hat\sigma(\lambda)\,\delta\hat A_3$), compatible with eternal de Sitter and radiatively canceling vacuum-energy loops while leaving a finite integration-constant $\Lambda$ indistinguishable at low energies from single-3-form UOC.

---

## 1. Master Covariant Phase-Space Derivation (Theorem C.1)

Start from the 4D Einstein–Hilbert + topological 3-form action **[ESTABLISHED]** (Henneaux & Teitelboim 1989; [Chernyavsky & Hajian, arXiv:1710.07904](https://arxiv.org/abs/1710.07904); [Page & Magueijo, arXiv:2105.00297](https://arxiv.org/abs/2105.00297)):
$$\mathbf{L} = \frac{1}{16\pi G}(R - 2\Lambda)\,\boldsymbol{\epsilon} + \frac{1}{8\pi G}\,\Lambda\, dA_3 + \mathbf{L}_{\mathrm{matter}}.$$
Taking a first variation $\delta$ yields bulk equations of motion plus the exact boundary presymplectic potential 3-form:
$$\delta\mathbf{L} = \mathbf{E}_g\cdot\delta g + \frac{1}{8\pi G}\Big[\delta\Lambda\,(dA_3 - \boldsymbol{\epsilon}) - d\Lambda\wedge\delta A_3\Big] + \mathbf{E}_m\cdot\delta\Phi + d\!\left(\boldsymbol{\Theta}_{\mathrm{GR}} + \boldsymbol{\Theta}_\Lambda + \boldsymbol{\Theta}_m\right),$$
where the unimodular/3-form presymplectic potential and presymplectic current are **[DERIVED HERE]**:
$$\boldsymbol{\Theta}_\Lambda(\delta) = \frac{\Lambda}{8\pi G}\,\delta A_3, \qquad \boldsymbol{\omega}_\Lambda(\delta_1, \delta_2) = \frac{1}{8\pi G}\big(\delta_1\Lambda\,\delta_2 A_3 - \delta_2\Lambda\,\delta_1 A_3\big).$$
Now evaluate the Iyer–Wald Hamiltonian variation $\delta H_v^{(\Lambda)} \equiv \int_\Sigma \boldsymbol{\omega}_\Lambda(\delta, \mathcal{L}_v)$ for *any* spacetime vector field $v$ on a Cauchy slice $\Sigma$ (with $\partial\Sigma$ its boundary). On-shell ($d\Lambda = 0 \implies \mathcal{L}_v\Lambda = 0$, and $dA_3 = \boldsymbol{\epsilon}$), Cartan's magic formula gives $\mathcal{L}_v A_3 = \iota_v dA_3 + d(\iota_v A_3) = \iota_v\boldsymbol{\epsilon} + d(\iota_v A_3)$, hence:
$$\delta H_v^{(\Lambda)} = \frac{\delta\Lambda}{8\pi G}\left(\int_\Sigma \iota_v\boldsymbol{\epsilon} + \int_{\partial\Sigma} \iota_v A_3\right). \tag{C.1}$$

Look at how **(C.1)** specializes directly to every framework in the literature:

1. **HT Unimodular Gravity (4-volume clock):** On a foliation with flow vector $v = \partial_t = N n + \vec N$, $\int_\Sigma \iota_{\partial_t}\boldsymbol{\epsilon} = \int_\Sigma N\sqrt{h}\,d^3x = \frac{dT}{dt}$. Thus $\delta H_{\partial_t}^{(\Lambda)} = \dot T\,\delta p_T$ with $p_T = \Lambda/(8\pi G)$, reproducing the canonical pair $\{T, p_T\} = 1$ (Phase 1 & Track A).
2. **Chernyavsky–Hajian (`1710.07904`) Conserved Charge:** The 2-form gauge transformation $\delta_\lambda A_3 = d\lambda_2$ has Noether charge $Q_{\mathrm{global}} = \frac{\Lambda}{8\pi G}$ (conserved identically because $d\Lambda = 0$). In the horizon-regular gauge where $\iota_\xi A_3|_{\mathcal{H}} = 0$ (Track A Theorem A.5), the boundary term at the horizon vanishes and the conjugate chemical potential is $\Phi_\Lambda = \int_\Sigma \iota_\xi\boldsymbol{\epsilon} = V_\xi$.
3. **Kastor–Ray–Traschen (`0904.2765`) Black-Hole Chemistry:** When $v = \xi$ is a true **Killing vector**, $\mathcal{L}_\xi\boldsymbol{\epsilon} = (\nabla_\mu\xi^\mu)\boldsymbol{\epsilon} = 0$, so $d(\iota_\xi\boldsymbol{\epsilon}) = 0$. By the Poincaré lemma, locally $\iota_\xi\boldsymbol{\epsilon} = d\boldsymbol{\omega}_\xi$ where $\boldsymbol{\omega}_\xi$ is the KRT Killing potential 2-form ($\nabla_\nu\omega^{\nu\mu} = \xi^\mu$). By Stokes' theorem:
   $$V_\xi \equiv \int_\Sigma \iota_\xi\boldsymbol{\epsilon} = \int_{\partial\Sigma} \boldsymbol{\omega}_\xi.$$
   In `trackC_verify.py` §1 we verified symbolically for static spherically symmetric metrics ($ds^2 = -f(r)dt^2 + dr^2/f(r) + r^2d\Omega^2$):
   - $\omega^{rt} = r/3 - C_{\mathrm{KRT}}/r^2$ obeys $\nabla_r\omega^{rt} = 1 = \xi^t$ identically, giving flux $4\pi(r^3/3 - C_{\mathrm{KRT}})$ — **identical** to the HT 3-form flux $\int_{S^2_r} \iota_{\partial_t} A_3 = 4\pi(r^3/3 - C_{\mathrm{gauge}})$ from Track A Theorem A.5!
   - Defining $P \equiv -\frac{\Lambda}{8\pi G} = -p_T$:
     - **AdS–Schwarzschild** ($\Lambda = -3/L^2 < 0$, $P > 0$): subtracting the pure AdS background gives excluded volume $V_{\mathrm{BH}} = \frac{4\pi}{3}r_+^3$, exact first law $\delta M = T\delta S + V_{\mathrm{BH}}\,\delta P$, and exact Smarr formula $M = 2TS - 2PV_{\mathrm{BH}}$ (`trackC_verify.py` §1).
     - **Empty de Sitter static patch** ($\Lambda = +3/\ell^2 > 0$, $P < 0$, $M = 0$): $V_\xi = \frac{4\pi}{3}\ell^3$, exact first law $T_{\mathrm{GH}}\delta S_{\mathrm{dS}} = +V_\xi\,\delta P = -\frac{V_\xi}{8\pi G}\,\delta\Lambda$, and exact Smarr formula $T_{\mathrm{GH}} S_{\mathrm{dS}} + P_{\mathrm{dS}} V_\xi = 0$ (`trackC_verify.py` §1).
   Thus **black-hole-chemistry pressure $P$ is literally minus the HT unimodular momentum $p_T$, and KRT's Killing potential $\boldsymbol{\omega}_\xi$ is literally the contraction $\iota_\xi A_3$ (up to a closed 2-form)!**

---

## 2. Exact Unification with Jacobson's Entanglement Equilibrium & Causal Diamonds (Theorem C.2)

Does the same structure govern **sub-horizon causal diamonds** where there is NO Killing vector (Jacobson [arXiv:1505.04753](https://arxiv.org/abs/1505.04753); Jacobson & Visser [arXiv:1812.01596](https://arxiv.org/abs/1812.01596))?

In 4D de Sitter space, a causal diamond centered at $r = 0, t = 0$ of areal radius $R \in (0, \ell]$ (tortoise radius $R_* = \ell\,\mathrm{arctanh}(R/\ell)$, polar angle $\chi_0 = \arcsin(R/\ell) \in (0, \pi/2]$) has no Killing vector preserving its boundary, but admits an exact **conformal Killing vector** $\zeta$ normalized to unit surface gravity $\kappa = 1$ at the edge $r = R, t = 0$ **[ESTABLISHED, `1812.01596`; verified symbolically in `trackC_verify.py` §2]**:
$$\zeta^t(t, r_*) = \frac{\ell}{\sinh(R_*/\ell)}\left[\cosh\!\left(\frac{R_*}{\ell}\right) - \cosh\!\left(\frac{t}{\ell}\right)\cosh\!\left(\frac{r_*}{\ell}\right)\right], \qquad \zeta^{r_*}(t, r_*) = -\frac{\ell}{\sinh(R_*/\ell)}\sinh\!\left(\frac{t}{\ell}\right)\sinh\!\left(\frac{r_*}{\ell}\right).$$
All three conformal Killing equations on 4D static de Sitter and $\kappa = -\partial_{r_*}\zeta^t|_{t=0, r_*=R_*} = 1$ are verified symbolically in `trackC_verify.py` §2.

On the maximal slice $t = 0$, $\zeta^t(0, r) = \frac{\ell^2}{R}\!\left(1 - \frac{\sqrt{1 - R^2/\ell^2}}{\sqrt{1 - r^2/\ell^2}}\right)$. Plugging $v = \zeta$ into the **exact same Iyer–Wald 3-form integral** $\int_\Sigma \iota_\zeta\boldsymbol{\epsilon}$ from Theorem C.1 gives in closed form **[DERIVED HERE]**:
$$V_\zeta(R, \ell) = \int_0^R \zeta^t(0, r)\,4\pi r^2\,dr = \frac{2\pi\ell^4}{3}\left(2 + \cos^2\chi_0 - \frac{3\chi_0}{\tan\chi_0}\right) = \frac{\ell^2}{R}\left[V_{\mathrm{Eucl}}(R) - \sqrt{1 - \frac{R^2}{\ell^2}}\,V_{\mathrm{spatial}}(R, \ell)\right],$$
where $V_{\mathrm{Eucl}}(R) = \frac{4\pi}{3}R^3$ and the proper spatial 3-volume of the ball is
$$V_{\mathrm{spatial}}(R, \ell) = \int_0^R \frac{4\pi r^2\,dr}{\sqrt{1 - r^2/\ell^2}} = 2\pi\ell^3\left(\chi_0 - \frac{1}{2}\sin 2\chi_0\right) = 2\pi\ell\left(\ell^2\arcsin\frac{R}{\ell} - R\sqrt{\ell^2 - R^2}\right).$$

### Theorem C.2 (Exact Causal-Diamond First Law Across All Scales $0 < R \le \ell$) [DERIVED HERE]

*For arbitrary independent variations $(\delta R, \delta\ell)$ (equivalently $(\delta\chi_0, \delta\Lambda)$) of a vacuum de Sitter causal diamond of radius $R \in (0, \ell]$, the boundary area $A = 4\pi R^2$, proper spatial volume $V_{\mathrm{spatial}}$, boundary mean curvature $k = \frac{2}{R}\sqrt{1 - R^2/\ell^2}$, and conformal-Killing volume $V_\zeta = \int_\Sigma \iota_\zeta\boldsymbol{\epsilon}$ obey the exact identity (`trackC_verify.py` §3, residual $= 0$):*
$$\delta\!\left(\frac{A}{4G}\right) - \frac{k}{4G}\,\delta V_{\mathrm{spatial}} = -\beta_\zeta\,\frac{V_\zeta\,\delta\Lambda}{8\pi G}, \qquad \beta_\zeta = \frac{2\pi}{\kappa} = 2\pi.$$

**Proof.**
Direct differentiation in $(\chi_0, \ell)$ shows $\partial_{\chi_0} A - k\,\partial_{\chi_0} V_{\mathrm{spatial}} = 0$ identically, and $(\partial_\ell A - k\,\partial_\ell V_{\mathrm{spatial}})/\partial_\ell\Lambda = \frac{2\pi\ell^4}{3}(3\chi_0/\tan\chi_0 + \sin^2\chi_0 - 3) = -V_\zeta(\chi_0, \ell)$ identically via $\sin^2\chi_0 - 3 = -(\cos^2\chi_0 + 2)$ (`trackC_verify.py` §3). Dividing by $4G$ and writing $\frac{1}{4G} = \frac{2\pi}{8\pi G} = \frac{\beta_\zeta}{8\pi G}$ gives the theorem. $\blacksquare$

**Continuous interpolation across scales:**
- **Small-ball limit ($R \ll \ell$, Jacobson `1505.04753`):**
  $$V_\zeta(R, \ell) = \frac{4\pi}{15}R^4 + \frac{16\pi}{105\ell^2}R^6 + O(R^8), \qquad V_{\mathrm{spatial}}(R, \ell) = \frac{4\pi}{3}R^3 + \frac{2\pi}{5\ell^2}R^5 + O(R^7).$$
  Holding $V_{\mathrm{spatial}}$ fixed ($\delta V_{\mathrm{spatial}} = 0$) leaves $\delta(A/4G)|_V = -\frac{\pi}{15 G}R^4\,\delta\Lambda$ — **exact agreement with Jacobson's entanglement-equilibrium area deficit**! Notice why Jacobson's 2015 derivation left $\Lambda$ as an undetermined integration constant: varying at *fixed spatial volume* eliminates the $k\,\delta V_{\mathrm{spatial}}$ term but still pairs $\delta\Lambda$ with the *conformal-Killing* volume $V_\zeta$ (or equivalently shifts the background curvature inside the diamond).
- **Horizon limit ($R \to \ell$, $\chi_0 \to \pi/2$, CLPW / UOC static patch):**
  $$k \to 0, \qquad V_\zeta(\ell, \ell) = \frac{4\pi}{3}\ell^4 = \ell\,V_\xi(\ell) = \frac{\mathrm{Vol}(S^4)}{2\pi}, \qquad \beta_\zeta V_\zeta(\ell, \ell) = \mathrm{Vol}(S^4) = \beta(\Lambda) V_\xi(\Lambda).$$
  The $k\,\delta V_{\mathrm{spatial}}$ term drops out identically because the cosmological horizon is an extremal 2-sphere ($k = 0$) in $S^3$, and Theorem C.2 collapses **identically** to the Phase 1 / Track A static-patch first law $\delta(A/4G) = -\beta(\Lambda) V_\xi(\Lambda)\,\delta\Lambda/(8\pi G)$!

---

## 3. Vacuum Energy Sequestering & Comparative Classification (Theorem C.3)

How does **vacuum energy sequestering** fit into this structure?

1. **Global Sequestering** ([Kaloper & Padilla, arXiv:1309.6562](https://arxiv.org/abs/1309.6562)) **[ESTABLISHED]**:
   - Promotes $\Lambda$ and a matter-scale parameter $\lambda$ to *global* variables (outside the spacetime integral), giving the global constraint $\langle R\rangle_{\mathrm{4\text{-}vol}} = 0 \implies \Lambda_{\mathrm{eff}} = \frac{1}{4}\langle T^\mu{}_\mu\rangle_{\mathrm{4\text{-}vol}}$.
   - **Critical incompatibility with eternal $\Lambda > 0$ de Sitter:** The 4-volume average $\langle X\rangle = \int_{\mathcal{M}} X\boldsymbol{\epsilon} / \int_{\mathcal{M}}\boldsymbol{\epsilon}$ requires a **finite total spacetime 4-volume** $V_4 < \infty$ (hence a universe that turns around and collapses in the future, with no eternal de Sitter horizon and no CLPW static patch!).
2. **Manifestly Local Sequestering** ([Kaloper, Padilla, Stefanyszyn, Zahariade, arXiv:1505.01492](https://arxiv.org/abs/1505.01492)) **[ESTABLISHED / DERIVED HERE]**:
   - Replaces the global variables by **two local 3-form gauge potentials** $A_3, \hat A_3$ with 4-form field strengths $F_4 = dA_3, \hat F_4 = d\hat A_3$:
     $$S_{\mathrm{loc\text{-}seq}} = \int_{\mathcal{M}}\left[\left(\frac{M_{\mathrm{Pl}}^2}{2}R - \Lambda_b - \mathcal{L}_m(g,\Phi;\lambda)\right)\boldsymbol{\epsilon} + \sigma\!\left(\frac{\Lambda_b}{\mu^4}\right) dA_3 + \hat\sigma\!\left(\frac{\lambda}{M_{\mathrm{Pl}}^4}\right) d\hat A_3\right].$$
   - **Structural identity:** This is literally **bi-unimodular (two-3-form) Henneaux–Teitelboim gravity**! Its presymplectic potential is $\boldsymbol{\Theta}_{\mathrm{seq}} = \sigma(\Lambda_b)\,\delta A_3 + \hat\sigma(\lambda)\,\delta\hat A_3$ — two copies of Theorem C.1's exact $\Lambda\,\delta A_3$ pairing!
   - **Physical payoff:** Unlike global sequestering, local sequestering works in **infinite-4-volume eternal de Sitter**! The two conserved 4-form fluxes automatically absorb arbitrary radiative shifts $\rho_{\mathrm{vac}} \to \rho_{\mathrm{vac}} + \delta\rho$ into $\Lambda_b \to \Lambda_b - \delta\rho$, leaving a finite, radiatively stable residual cosmological constant $\Lambda_{\mathrm{res}}$ that is **dynamically identical to single-3-form UOC** at low energies (providing a UV radiative-stability shield for Postulate 1 of Phase 1!).

### Master Comparison Table of the Five $\Lambda \leftrightarrow \text{Volume}$ Frameworks

| Framework | Variable paired with $\Lambda$ | Exact geometric definition | Same as $\int_\Sigma \iota_v\boldsymbol{\epsilon}$? | Role of proper $V_{\mathrm{spatial}}$ | Compatible with eternal dS ($\Lambda > 0$)? |
|---|---|---|---|---|---|
| **HT Unimodular Gravity** | 4-volume clock $T$ | $T(\Sigma_2)-T(\Sigma_1) = \int_{\Sigma_1}^{\Sigma_2}\boldsymbol{\epsilon}$; $\dot T = \int_\Sigma \iota_{\partial_t}\boldsymbol{\epsilon}$ | **YES** ($v = \partial_t$) | Not conjugate to $\Lambda$ | **Yes** (UOC, Phase 1 / Track A) |
| **Chernyavsky–Hajian (`1710.07904`)** | 3-form chemical potential $\Phi_\Lambda$ | $\int_\Sigma \iota_\xi\boldsymbol{\epsilon}$ (horizon-regular gauge) | **YES** ($v = \xi$) | Not conjugate to $\Lambda$ | **Yes** |
| **Black-Hole Chemistry (`0904.2765`)** | Thermodynamic volume $V_{\mathrm{th}}$ (paired with $P = -\Lambda/8\pi G$) | $\int_{\partial\Sigma}\boldsymbol{\omega}_\xi = \int_\Sigma \iota_\xi\boldsymbol{\epsilon}$ | **YES** ($v = \xi$ Killing) | Differs by $\frac{3\pi}{4} \approx 2.356$ in dS | **Yes** (dS Smarr $TS + PV_\xi = 0$) |
| **Jacobson (`1505.04753`) / JV (`1812.01596`)** | Conformal-Killing volume $V_\zeta$ | $\int_\Sigma \iota_\zeta\boldsymbol{\epsilon}$ ($= \frac{4\pi}{15}R^4$ small, $\to \ell V_\xi$ at $R=\ell$) | **YES** ($v = \zeta$ CKV) | Conjugate to $k/(4G)$ (vanishes at $R=\ell$) | **Yes** (interpolates smoothly to UOC!) |
| **Global Sequestering (`1309.6562`)** | Global spacetime 4-volume $V_4$ | $\langle R\rangle = \int R\boldsymbol{\epsilon}/\int\boldsymbol{\epsilon} = 0$ | **NO** (requires global $V_4 < \infty$) | N/A | **No** (requires big crunch) |
| **Local Sequestering (`1505.01492`)** | Two HT 3-forms $(A_3, \hat A_3)$ | $\sigma(\Lambda_b)\,dA_3 + \hat\sigma(\lambda)\,d\hat A_3$ | **YES** (2 copies of HT!) | Not conjugate to $\Lambda$ | **Yes** (shields UOC from QFT loops!) |

---

## 4. Verdict for Track C

**Yes — with two sharp qualifications.** Across HT unimodular gravity, 3-form Noether charges, black-hole chemistry, Jacobson–Visser causal diamonds, and manifestly local sequestering, the $\Lambda \leftrightarrow \text{Volume}$ pairing is **one single covariant phase-space structure**: the Iyer–Wald presymplectic current $\boldsymbol{\omega}_\Lambda = \frac{1}{8\pi G}(\delta_1\Lambda\,\delta_2 A_3 - \delta_2\Lambda\,\delta_1 A_3)$ contracted with a flow vector $v$ to yield $\int_\Sigma \iota_v\boldsymbol{\epsilon}$. The exact closed-form causal-diamond law (Theorem C.2) proves continuously how Jacobson's small-ball entanglement equilibrium ($R \ll \ell$) flows into our CLPW unimodular observer clock ($R = \ell$). The only two things that are *not* the same volume are: (1) proper spatial 3-volume $V_{\mathrm{spatial}}$ (which differs by $\frac{3\pi}{4}$ at the de Sitter horizon and is conjugate to extrinsic curvature $k$, not $\Lambda$), and (2) global sequestering's finite total 4-volume $V_4 < \infty$ (whose local 3-form upgrade `1505.01492` rejoins the unified structure and supplies radiative stability for UOC).
