# Track A: Rigorous Proof Beyond Linear Order — Exact Nonlinear Unimodular Clock, Direct-Integral Algebra, Trace Convergence, and 4D Stokes Reduction

**Status:** Complete (2026-12-06). Symbolic and numerical verification: [`trackA_verify.py`](trackA_verify.py), printed log [`trackA_verify_output.txt`](trackA_verify_output.txt), machine-readable summary [`trackA_verify_results.json`](trackA_verify_results.json).  
**Conventions:** $\hbar = c = 1$, $\ell_P^2 = G$ (non-reduced), metric signature $(-,+,+,+)$. Epistemic labels: **[ESTABLISHED]** (verified primary literature), **[DERIVED HERE]** (proved symbolically/analytically in this note and checked in `trackA_verify.py`), **[CONJECTURE]** (open/heuristic).

---

## Executive Summary of Proved Results

Phase 1 established that at *linear* order in $\delta\Lambda$ around a fixed de Sitter background $\Lambda_0 > 0$, the Henneaux–Teitelboim (HT) unimodular clock acts as a Chandrasekaran–Longo–Penington–Witten (CLPW, [arXiv:2206.10780](https://arxiv.org/abs/2206.10780)) static-patch observer clock. Track A extends this analysis **beyond linear order** and proves five sharp results:

1. **Theorem A.1 (Exact Nonlinear Killing-Time Symplectomorphism) [DERIVED HERE]:** On the positive-$\Lambda$ phase space $T^*\mathbb{R}_+$ with HT coordinates $(T, p_T = \Lambda/8\pi G)$, there is a unique (up to an additive constant $Q_*$) exact symplectomorphism
   $$Q(\Lambda) = Q_* - \frac{\sqrt{3}}{G\sqrt{\Lambda}} = Q_* - \frac{\ell(\Lambda)}{G}, \qquad \tau = \frac{T}{V_\xi(\Lambda)} = \frac{\Lambda^{3/2}}{4\pi\sqrt{3}}\,T,$$
   satisfying $\{\tau, Q\} = 1$, Weyl-ordered $[\hat\tau, Q(\hat\Lambda)] = i$, $\dot\tau = 1$ (Killing time), and the exact nonlinear first law $dS_{\mathrm{dS}}/dQ = -\beta(\Lambda)$ for all $\Lambda > 0$. **Crucial nonlinear discovery:** unlike the linear approximation $H_U^{\mathrm{lin}} = V_\xi(\Lambda_0)(\Lambda - \Lambda_0)/8\pi G$, the exact clock energy $Q(\Lambda)$ is **unbounded below as $\Lambda \to 0^+$** ($Q \to -\infty$) and **bounded above as $\Lambda \to \infty$** ($Q \to Q_*$). Hence bounding $Q$ below **forces a strictly positive lower bound $\Lambda \ge \Lambda_{\min} > 0$**; $\Lambda_{\min} = 0$ no longer suffices.
2. **Theorem A.2 (Exact Nonlinear Modular Symplectomorphism & Exact Takesaki Trace) [DERIVED HERE]:** Passing to the dimensionless modular unimodular time $\tilde s \equiv T / \mathrm{Vol}(S^4(\Lambda)) = \Lambda^2 T / (24\pi^2)$ yields a second exact symplectomorphism whose conjugate momentum is **literally minus the de Sitter entropy**:
   $$X(\Lambda) = -S_{\mathrm{dS}}(\Lambda) = -\frac{3\pi}{G\Lambda}, \qquad \{\tilde s, X\} = 1, \qquad [\hat{\tilde s}_{\mathrm{Weyl}}, \hat X] = i.$$
   Consequently, the Takesaki crossed-product dual trace weight $e^{-X}\, dX$ equals the **exact nonlinear Baum–Hawking / Witten weight**
   $$e^{-X}\, dX = \frac{3\pi}{G\Lambda^2}\exp\!\left(\frac{3\pi}{G\Lambda}\right) d\Lambda$$
   to **all orders in $\Lambda$** without linearization. On any interval $[\Lambda_{\min}, \Lambda_{\max}] \subset (0,\infty)$, the projection trace evaluates in closed form to
   $$\mathrm{Tr}\!\left(P_{[\Lambda_{\min},\Lambda_{\max}]}\right) = e^{S_{\mathrm{dS}}(\Lambda_{\min})} - e^{S_{\mathrm{dS}}(\Lambda_{\max})}.$$
   Remarkably, this trace is **UV-convergent** ($\Lambda_{\max} \to \infty$ gives $e^{S_{\mathrm{dS}}(\Lambda_{\min})} - 1 < \infty$), while suffering an **essential IR divergence** as $\Lambda_{\min} \to 0^+$. The exact nonlinear moments of $S = S_{\mathrm{dS}}(\Lambda)$ in the maximum-entropy state are $\langle S_{\max} - S\rangle \to 1$ and $\mathrm{Var}(S) \to 1$, confirming $\sigma_\Lambda/\Lambda_{\min} = 1/S_{\mathrm{dS}}(\Lambda_{\min})$ beyond linear order.
3. **Theorem A.3 (Two-Scale Direct Integral & Correction of Phase 1's Abstract-Type Claim) [DERIVED HERE]:** Under any perturbative ($O(G^0)$) Killing-energy injection $\omega$, $\Lambda$ shifts by only $\Delta\Lambda/\Lambda = O(G\Lambda) = O(1/S_{\mathrm{dS}})$. Therefore, in the $G \to 0$ limit, macroscopic sectors $\bar\Lambda \in \mathcal{I}$ become central, and the global algebra is a direct integral $\mathcal{M}_{\mathrm{global}} = \int_{\mathcal{I}}^\oplus \mathcal{M}_{\bar\Lambda}\, d\mu(\bar\Lambda)$ of Type $\mathrm{II}_1$ factors. **Sharp correction to Phase 1:** abstractly, a direct integral of Type $\mathrm{II}_1$ factors is *always* finite (Type $\mathrm{II}_1$, non-factor) because its trace is not unique across the center $L^\infty(\mathcal{I})$. What fails as $\inf\mathcal{I} \to 0^+$ is **not** abstract finiteness of $\mathcal{M}_{\mathrm{global}}$, but the **normalizability of the unique gravitational/Hartle–Hawking trace** $\mathrm{Tr}_{\mathrm{grav}}$ pinned by cross-sector entropy matching $S_{\mathrm{alg}} = S_{\mathrm{dS}}(\bar\Lambda) + c$. For every power-law measure $d\mu \propto \bar\Lambda^\alpha d\bar\Lambda$, $\mathrm{Tr}_{\mathrm{grav}}(1)$ diverges essentially at $\bar\Lambda \to 0^+$ (making $\Psi_{\mathrm{HH}}$ a semifinite weight rather than a state unless $\Lambda_{\min} > 0$), while UV convergence at $\bar\Lambda \to \infty$ holds iff $\alpha < -1$ (satisfied by both canonical measures $dX$ [$\alpha=-2$] and $dQ$ [$\alpha=-3/2$], but violated by raw $dp_T$ [$\alpha=0$]).
4. **Theorem A.4 (Exact $O(G)$ Split Between Unimodular Clock and Point-Mass Observer) [DERIVED HERE]:** Under a finite Killing-energy shift $Q \mapsto Q + \omega$, the unimodular de Sitter entropy shift **terminates exactly at second order**:
   $$\Delta S_{\mathrm{UOC}}(\omega) = -\beta\omega + \pi G\omega^2 = -\beta\omega + \frac{(\beta\omega)^2}{4 S_{\mathrm{dS}}}.$$
   By contrast, a localized Schwarzschild–de Sitter point mass $m$ at $r = 0$ gives $\Delta S_{\mathrm{SdS}}(m) = -\beta m - 2\pi G m^2 + O(G^2)$. The two clocks are entropically indistinguishable at $O(G^0)$ (linear order) but split cleanly by $+3\pi G m^2$ at $O(G^1)$.
5. **Theorem A.5 (4D Static-Patch Stokes Reduction — 4D Analogue & Topological Obstruction vs Etkin–Rassouli `2601.07911`) [DERIVED HERE]:** Rewriting the 4D HT term via its dual 3-form $A_3$ ($dA_3 = \sqrt{-g}\,d^4x$), requiring regularity of $A_3$ at the Euclidean/Lorentzian cosmological horizon ($r = \ell$) uniquely fixes the gauge $C_{\mathrm{gauge}} = \ell^3/3$ and forces a non-vanishing codimension-3 holonomy on the excised observer worldline tube $\Gamma_{r_0}$:
   $$\lim_{r_0 \to 0} \int_{S^2_{r_0}} A_3 = -V_\xi(\Lambda)\,dt.$$
   This derives the $(0+1)$-d observer clock rate from bulk 4D HT gravity, generalizing Etkin–Rassouli ([arXiv:2601.07911](https://arxiv.org/abs/2601.07911)) to 4D. However, 4D differs topologically from 2D: because $A_3$ is a 3-form rather than a 1-form, obtaining a $(0+1)$-d worldline action requires spherical reduction over the shrinking $S^2_{r_0}$ around the worldline (its natural defect is a $2+1$-d membrane, not a $0+1$-d particle), and reproducing $I_E = -S_{\mathrm{dS}}$ rather than $-2S_{\mathrm{dS}}$ requires the boundary Legendre term fixing $\Lambda$.

---

## 1. Setup and Conventions

Consider 4D Henneaux–Teitelboim (HT) unimodular gravity **[ESTABLISHED]** (Henneaux & Teitelboim 1989; [Ng, arXiv:1706.04287](https://arxiv.org/abs/1706.04287); [Gielen & Ried, arXiv:2610.03479](https://arxiv.org/abs/2610.03479)):
$$S_{\mathrm{HT}} = \frac{1}{16\pi G}\int_{\mathcal{M}} d^4x\,\sqrt{-g}\,(R - 2\Lambda) + \frac{1}{8\pi G}\int_{\mathcal{M}} d^4x\,\Lambda\,\partial_\mu T^\mu + S_{\mathrm{matter}} + S_{\mathrm{bdy}}.$$
Equivalently, defining the 3-form gauge potential $A_3$ dual to the vector density $T^\mu$ by $T^\mu = \frac{1}{3!}\tilde\epsilon^{\mu\nu\rho\sigma} A_{\nu\rho\sigma}$ so that $dA_3 = (\partial_\mu T^\mu)\,d^4x$, the topological term is $\frac{1}{8\pi G}\int_{\mathcal{M}} \Lambda\, dA_3$ **[ESTABLISHED]** ([Chernyavsky & Hajian, arXiv:1710.07904](https://arxiv.org/abs/1710.07904); [Page & Magueijo, arXiv:2105.00297](https://arxiv.org/abs/2105.00297)).

The canonical zero-mode phase space for $\Lambda > 0$ is $\mathcal{P}_{\mathrm{HT}} = T^*\mathbb{R}_+ = \{(T, p_T) : T \in \mathbb{R},\; p_T = \Lambda/(8\pi G) > 0\}$ with canonical symplectic form and Poisson bracket **[ESTABLISHED]**:
$$\Omega = dp_T \wedge dT = \frac{1}{8\pi G}\, d\Lambda \wedge dT, \qquad \{T, p_T\} = 1 \iff \{T, \Lambda\} = 8\pi G.$$

On the 4D de Sitter static patch for any $\Lambda > 0$:
$$ds^2 = -\left(1 - \frac{r^2}{\ell^2}\right) dt^2 + \left(1 - \frac{r^2}{\ell^2}\right)^{-1} dr^2 + r^2 d\Omega_2^2, \qquad r \in [0, \ell(\Lambda)],$$
the exact geometric quantities as functions of $\Lambda > 0$ are (`trackA_verify.py` §1):
$$\ell(\Lambda) = \sqrt{\frac{3}{\Lambda}}, \qquad \beta(\Lambda) = 2\pi\ell(\Lambda) = \frac{2\pi\sqrt{3}}{\sqrt{\Lambda}}, \qquad S_{\mathrm{dS}}(\Lambda) = \frac{A(\Lambda)}{4G} = \frac{3\pi}{G\Lambda},$$
$$V_\xi(\Lambda) = \int_0^{\ell(\Lambda)} 4\pi r^2\,dr = \frac{4\pi}{3}\ell(\Lambda)^3 = \frac{4\pi\sqrt{3}}{\Lambda^{3/2}}, \qquad \mathrm{Vol}(S^4(\Lambda)) = \frac{8\pi^2}{3}\ell(\Lambda)^4 = \frac{24\pi^2}{\Lambda^2} = \beta(\Lambda) V_\xi(\Lambda).$$

---

## 2. Exact Nonlinear Symplectomorphisms: Killing Clock and Modular Clock

In Phase 1, the linear-order clock Hamiltonian was $H_U^{\mathrm{lin}} = \frac{V_\xi(\Lambda_0)}{8\pi G}(\Lambda - \Lambda_0)$, conjugate to $T/V_\xi(\Lambda_0)$. Beyond linear order, $V_\xi(\Lambda)$ and $\beta(\Lambda)$ depend on $\Lambda$, so $T/V_\xi(\Lambda_0)$ does *not* measure Killing time $t$ when $\Lambda \neq \Lambda_0$. To go to all orders in $\Lambda$, we construct the exact canonical transformations on $T^*\mathbb{R}_+$.

### Theorem A.1 (Exact Nonlinear Killing-Time Clock) [DERIVED HERE]

*There exists a smooth global symplectomorphism $\Phi_K : T^*\mathbb{R}_+ \to \mathbb{R} \times (-\infty, Q_*)$, $(T, p_T) \mapsto (\tau, Q)$, unique up to an additive constant $Q_* \in \mathbb{R}$, satisfying:*
1. *Exact Killing-time evolution $\dot\tau = \{\tau, Q\} = 1$ with $\tau = T/V_\xi(\Lambda)$ on every static-patch background $\Lambda > 0$;*
2. *Exact nonlinear de Sitter first law $dS_{\mathrm{dS}}(\Lambda) = -\beta(\Lambda)\, dQ(\Lambda)$ for all $\Lambda > 0$.*

*Explicitly:*
$$Q(\Lambda) = Q_* - \frac{\sqrt{3}}{G\sqrt{\Lambda}} = Q_* - \frac{\ell(\Lambda)}{G}, \qquad \tau(T, \Lambda) = \frac{T}{V_\xi(\Lambda)} = \frac{\Lambda^{3/2}}{4\pi\sqrt{3}}\,T.$$

**Proof.**
Condition (2) determines $dQ/d\Lambda$ uniquely:
$$\frac{dQ}{d\Lambda} = -\frac{1}{\beta(\Lambda)}\frac{dS_{\mathrm{dS}}}{d\Lambda} = -\frac{\sqrt{\Lambda}}{2\pi\sqrt{3}}\left(-\frac{3\pi}{G\Lambda^2}\right) = \frac{\sqrt{3}}{2G\Lambda^{3/2}} = \frac{V_\xi(\Lambda)}{8\pi G}.$$
Integrating with respect to $\Lambda > 0$ yields $Q(\Lambda) = Q_* - \frac{\sqrt{3}}{G\sqrt{\Lambda}} = Q_* - \frac{\ell(\Lambda)}{G}$. Since $dQ/dp_T = 8\pi G\, dQ/d\Lambda = V_\xi(\Lambda)$, the unique function of the form $\tau = f(\Lambda) T$ with $\{\tau, Q\} = 1$ is $\tau = T/V_\xi(\Lambda)$. Checking the symplectic 2-form directly:
$$dQ \wedge d\tau = \left(\frac{V_\xi(\Lambda)}{8\pi G}\,d\Lambda\right) \wedge \left(\frac{dT}{V_\xi(\Lambda)} - \frac{V_\xi'(\Lambda) T}{V_\xi(\Lambda)^2}\,d\Lambda\right) = \frac{1}{8\pi G}\,d\Lambda \wedge dT = dp_T \wedge dT,$$
since $d\Lambda \wedge d\Lambda = 0$. The Jacobian determinant is identically $1$, and the map $\Lambda \mapsto Q(\Lambda)$ is a smooth strictly increasing diffeomorphism $(0, \infty) \xrightarrow{\sim} (-\infty, Q_*)$. In the quantum representation on $L^2(\mathbb{R}_+, d\Lambda)$ with $\hat T = 8\pi i G\,\partial_\Lambda$, the Weyl-ordered operator $\hat\tau = \frac{1}{2}(V_\xi(\hat\Lambda)^{-1}\hat T + \hat T V_\xi(\hat\Lambda)^{-1})$ satisfies $[\hat\tau, Q(\hat\Lambda)] = i$ identically (`trackA_verify.py` §2–3). $\blacksquare$

**Corollary A.1.1 (Nonlinear Spectrum Obstruction for Type $\mathrm{II}_1$) [DERIVED HERE].**
*Notice two striking nonlinear properties absent from the linear approximation:*
1. *Factor-of-2 relation to the linear background energy:* $H_U^{\mathrm{bg}} \equiv \frac{\Lambda V_\xi(\Lambda)}{8\pi G} = \frac{\ell(\Lambda)}{2G} = T_{\mathrm{GH}} S_{\mathrm{dS}}$, whereas $Q(\Lambda) - Q_* = -\frac{\ell(\Lambda)}{G} = -2 H_U^{\mathrm{bg}}$. Because $V_\xi \propto \Lambda^{-3/2}$, $d(\Lambda V_\xi)/d\Lambda = -\frac{1}{2} V_\xi < 0$, so the naive background product $\Lambda V_\xi/(8\pi G)$ has the **wrong sign** for $dS_{\mathrm{dS}}/d\Lambda$ beyond linear order; only the integral $Q(\Lambda) = \int \frac{V_\xi}{8\pi G}\,d\Lambda$ has the right derivative!
2. *Strict positivity of $\Lambda_{\min}$:* Because $\lim_{\Lambda \to 0^+} Q(\Lambda) = -\infty$ while $\lim_{\Lambda \to \infty} Q(\Lambda) = Q_* < \infty$, **imposing a lower bound $Q(\hat\Lambda) \ge Q_{\min}$ (the CLPW condition for Type $\mathrm{II}_1$) is strictly equivalent to imposing a positive infrared cutoff**
   $$\Lambda \ge \Lambda_{\min} = \frac{3}{G^2(Q_* - Q_{\min})^2} > 0.$$
   Conversely, $Q(\Lambda)$ is **automatically bounded above** by $Q_*$ even without a UV cutoff on $\Lambda$.

---

### Theorem A.2 (Exact Nonlinear Modular Clock & Exact Takesaki Trace) [DERIVED HERE]

*Define the dimensionless modular unimodular time $\tilde s$ (counting elapsed Euclidean $S^4$ 4-volumes, i.e., thermal periods $t/\beta(\Lambda)$) and its conjugate momentum $X$:*
$$\tilde s(T, \Lambda) \equiv \frac{T}{\mathrm{Vol}(S^4(\Lambda))} = \frac{\Lambda^2}{24\pi^2}\,T, \qquad X(\Lambda) \equiv -S_{\mathrm{dS}}(\Lambda) = -\frac{3\pi}{G\Lambda}.$$
*Then:*
1. *$\Phi_M : (T, p_T) \mapsto (\tilde s, X)$ is an exact global symplectomorphism $T^*\mathbb{R}_+ \xrightarrow{\sim} \mathbb{R} \times (-\infty, 0)$, with $\{\tilde s, X\} = 1$, $dX \wedge d\tilde s = dp_T \wedge dT$, and Weyl-ordered commutator $[\hat{\tilde s}_{\mathrm{Weyl}}, \hat X] = i$ identically.*
2. *Under $\Phi_M$, the Takesaki crossed-product dual trace weight $e^{-X}\,dX$ is **identically equal** (to all orders in $\Lambda$, with no linearization) to the Baum–Hawking / Witten entropy weight:*
   $$e^{-X}\, dX = e^{S_{\mathrm{dS}}(\Lambda)}\left|\frac{dS_{\mathrm{dS}}}{d\Lambda}\right| d\Lambda = \frac{3\pi}{G\Lambda^2}\exp\!\left(\frac{3\pi}{G\Lambda}\right) d\Lambda.$$
3. *For any spectral projection $P_{[\Lambda_{\min}, \Lambda_{\max}]}$ with $0 < \Lambda_{\min} < \Lambda_{\max} \le \infty$, the trace evaluates in closed form:*
   $$\mathrm{Tr}\!\left(P_{[\Lambda_{\min},\Lambda_{\max}]}\right) = \int_{X(\Lambda_{\min})}^{X(\Lambda_{\max})} e^{-X}\,dX = e^{S_{\mathrm{dS}}(\Lambda_{\min})} - e^{S_{\mathrm{dS}}(\Lambda_{\max})}.$$
   *This is **UV-finite** as $\Lambda_{\max} \to \infty$ (yielding $e^{S_{\mathrm{dS}}(\Lambda_{\min})} - 1$), and **IR-divergent** as $\Lambda_{\min} \to 0^+$.*

**Proof.**
Since $\beta(\Lambda) V_\xi(\Lambda) = \mathrm{Vol}(S^4(\Lambda)) = 24\pi^2/\Lambda^2$ and $dX/d\Lambda = -dS_{\mathrm{dS}}/d\Lambda = +3\pi/(G\Lambda^2)$, we have $dX/dp_T = 8\pi G\, dX/d\Lambda = 24\pi^2/\Lambda^2 = \mathrm{Vol}(S^4(\Lambda))$. Therefore
$$dX \wedge d\tilde s = \frac{3\pi}{G\Lambda^2}\,d\Lambda \wedge \left(\frac{\Lambda^2}{24\pi^2}\,dT + \frac{\Lambda T}{12\pi^2}\,d\Lambda\right) = \frac{1}{8\pi G}\,d\Lambda \wedge dT = dp_T \wedge dT.$$
The Weyl-ordered commutator $[\hat{\tilde s}_{\mathrm{Weyl}}, \hat X] = i$ is verified identically in `trackA_verify.py` §3. Because $X(\Lambda) = -S_{\mathrm{dS}}(\Lambda)$ is strictly increasing from $-\infty$ (at $\Lambda \to 0^+$) to $0^-$ (at $\Lambda \to \infty$), the Takesaki dual trace weight of a crossed product by modular flow (Witten [arXiv:2112.12828](https://arxiv.org/abs/2112.12828); CLPW [arXiv:2206.10780](https://arxiv.org/abs/2206.10780)) integrates to
$$\int_{-S_{\mathrm{dS}}(\Lambda_{\min})}^{-S_{\mathrm{dS}}(\Lambda_{\max})} e^{-X}\, dX = \left[-e^{-X}\right]_{-S_{\mathrm{dS}}(\Lambda_{\min})}^{-S_{\mathrm{dS}}(\Lambda_{\max})} = e^{S_{\mathrm{dS}}(\Lambda_{\min})} - e^{S_{\mathrm{dS}}(\Lambda_{\max})}.$$
As $\Lambda_{\max} \to \infty$, $S_{\mathrm{dS}}(\Lambda_{\max}) \to 0^+$, so $e^{S_{\mathrm{dS}}(\Lambda_{\max})} \to 1$. As $\Lambda_{\min} \to 0^+$, $S_{\mathrm{dS}}(\Lambda_{\min}) = 3\pi/(G\Lambda_{\min}) \to +\infty$, giving an essential exponential divergence. $\blacksquare$

**Corollary A.2.1 (Exact Nonlinear $\Lambda$-Distribution in the Maximum-Entropy State) [DERIVED HERE].**
On $[\Lambda_{\min}, \infty)$ with $S_{\max} \equiv S_{\mathrm{dS}}(\Lambda_{\min})$, the normalized maximum-entropy state induces the exact exponential distribution $p(S)\,dS = \frac{e^S}{e^{S_{\max}} - 1}\,dS$ on $S \in (0, S_{\max}]$. Exact integration (`trackA_verify.py` §4) gives:
$$\langle S_{\max} - S\rangle = 1 - \frac{S_{\max}}{e^{S_{\max}} - 1}, \qquad \mathrm{Var}(S) = 1 - \frac{S_{\max}^2 e^{S_{\max}}}{(e^{S_{\max}} - 1)^2}.$$
For $S_{\max} \gg 1$ (e.g., $S_{\mathrm{dS}}(\Lambda_{\mathrm{obs}}) = 3.313 \times 10^{122}$), $\sigma_S = 1$ to exponentially tiny accuracy, and $\Lambda = 3\pi/(GS)$ obeys
$$\frac{\langle\Lambda\rangle - \Lambda_{\min}}{\Lambda_{\min}} = \frac{1}{S_{\max}} + O(S_{\max}^{-2}), \qquad \frac{\sigma_\Lambda}{\Lambda_{\min}} = \frac{1}{S_{\max}} + O(S_{\max}^{-2}) \approx 3.02 \times 10^{-123}.$$
This proves rigorously that Phase 1's $1/S_{\mathrm{dS}}$ width is **exact beyond linear order**: the maximum-entropy state piles up within one nat of entropy above the infrared floor $\Lambda_{\min}$, and never generates $O(1)$ everpresent-$\Lambda$ fluctuations.

---

## 3. Direct-Integral Algebra Over $\Lambda$ Sectors and the $\Lambda \to 0^+$ Divergence

A genuine subtle issue arises when trying to build a *single* von Neumann algebra across macroscopic values of $\Lambda$: the background metric $g_{\mu\nu}(\Lambda)$, horizon radius $\ell(\Lambda)$, inverse temperature $\beta(\Lambda)$, and local static-patch QFT algebra $\mathcal{A}_0(\Lambda)$ all depend on $\Lambda$.

### Theorem A.3 (Two-Scale Separation, Direct-Integral Type, and Gravitational Trace Convergence) [DERIVED HERE]

*Let $\mathcal{I} \subseteq (0, \infty)$ be a measurable set of cosmological constant values, and consider perturbative QFT matter (typical Killing energy $\omega \sim O(\ell^{-1}) = O(G^0)$) dressed to the unimodular clock in the semiclassical limit $G \to 0$.*

1. **(Two-scale separation and emergence of a central macroscopic $\bar\Lambda$):** Under a perturbative dressed operator $e^{i H_{\bar\Lambda} \hat\tau}\, a\, e^{-i H_{\bar\Lambda} \hat\tau}$ shifting $Q \mapsto Q + \omega$, the shift in $\Lambda$ is
   $$\frac{\Delta\Lambda}{\Lambda} = \left(1 - \frac{\beta\omega}{2S_{\mathrm{dS}}}\right)^{-2} - 1 = \frac{\beta\omega}{S_{\mathrm{dS}}} + O\!\left(S_{\mathrm{dS}}^{-2}\right) = O(G\Lambda).$$
   As $G \to 0$, no finite polynomial in perturbative dressed operators can map a macroscopic sector $\bar\Lambda$ to any distinct $\bar\Lambda' \neq \bar\Lambda$. Defining the microscopic tangent coordinate $x \equiv Q(\Lambda) - Q(\bar\Lambda) = O(G^0)$ (or modular coordinate $\xi \equiv X(\Lambda) - X(\bar\Lambda) = \beta(\bar\Lambda) x$), each fiber at fixed $\bar\Lambda$ forms an independent CLPW crossed product $\mathcal{M}_{\bar\Lambda} = e_{\bar\Lambda}\big(\mathcal{A}_0(\bar\Lambda) \rtimes_{\sigma^{\bar\Lambda}} \mathbb{R}\big)e_{\bar\Lambda}$ (a Type $\mathrm{II}_1$ factor when $x$ is bounded below in the fiber, or Type $\mathrm{II}_\infty$ without projection). The global semiclassical algebra is rigorously the **von Neumann direct integral** (Takesaki, *Theory of Operator Algebras*, Vol. I Ch. IV):
   $$\mathcal{M}_{\mathrm{global}} = \int_{\mathcal{I}}^{\oplus} \mathcal{M}_{\bar\Lambda}\, d\mu(\bar\Lambda), \qquad Z(\mathcal{M}_{\mathrm{global}}) \cong L^\infty(\mathcal{I}, d\mu).$$
2. **(Abstract algebra type — correction to Phase 1's heuristic statement):** If every fiber $\mathcal{M}_{\bar\Lambda}$ is a Type $\mathrm{II}_1$ factor (with unique normalized trace $\tau_{\bar\Lambda}(1_{\bar\Lambda}) = 1$), then $\mathcal{M}_{\mathrm{global}}$ is **abstractly a finite Type $\mathrm{II}_1$ von Neumann algebra** (non-factor) *for every measurable $\mathcal{I} \subseteq (0,\infty)$, including $\mathcal{I} = (0,\infty)$*. Indeed, for any normalized strictly positive probability density $p \in L^1(\mathcal{I}, d\mu)$, $\tau_p(a) = \int_{\mathcal{I}} p(\bar\Lambda)\,\tau_{\bar\Lambda}(a_{\bar\Lambda})\,d\mu(\bar\Lambda)$ is a faithful normal tracial state on $\mathcal{M}_{\mathrm{global}}$.
3. **(Gravitational trace pinning and necessary/sufficient condition for normalizable $\Psi_{\mathrm{HH}}$):** In quantum gravity, the relative trace normalization across sectors $\bar\Lambda$ is **not free**: requiring the algebraic entropy of the fiber maximum-entropy state $\rho_{\bar\Lambda}$ to match the generalized entropy $S_{\mathrm{dS}}(\bar\Lambda) + c$ with a *$\bar\Lambda$-independent* additive constant $c$ (Witten [arXiv:2308.03663](https://arxiv.org/abs/2308.03663) §4.2) uniquely pins the center weight of the gravitational trace to
   $$\mathrm{Tr}_{\mathrm{grav}}\!\left(\int_{\mathcal{I}}^\oplus a_{\bar\Lambda}\, d\mu(\bar\Lambda)\right) = \int_{\mathcal{I}} Z_{\mathrm{1\text{-}loop}}(\bar\Lambda)\, e^{3\pi/(G\bar\Lambda)}\, \tau_{\bar\Lambda}(a_{\bar\Lambda})\, d\mu(\bar\Lambda).$$
   For any power-law measure $Z_{\mathrm{1\text{-}loop}}(\bar\Lambda)\, d\mu(\bar\Lambda) \sim C\,\bar\Lambda^\alpha\, d\bar\Lambda$ ($\alpha \in \mathbb{R}$):
   - **Infrared ($\bar\Lambda \to 0^+$):** Because $e^{3\pi/(G\bar\Lambda)}$ grows faster than $\bar\Lambda^{-N}$ for every $N > 0$, $\mathrm{Tr}_{\mathrm{grav}}(1) = \infty$ whenever $0 \in \overline{\mathcal{I}}$ (for any non-zero measure near $0$). Thus $\mathrm{Tr}_{\mathrm{grav}}$ is a **strictly semifinite (unnormalizable) weight**, and the Hartle–Hawking / gravitational maximum-entropy functional $\Psi_{\mathrm{HH}}$ is **not a normalizable state** unless either (i) $\Lambda_{\min} = \inf\mathcal{I} > 0$, or (ii) the measure carries a non-perturbative super-exponential suppression $o(e^{-3\pi/(G\bar\Lambda)})$ as $\bar\Lambda \to 0^+$.
   - **Ultraviolet ($\bar\Lambda \to \infty$):** Since $e^{3\pi/(G\bar\Lambda)} \to 1$, the UV integral $\int^\infty \bar\Lambda^\alpha\, d\bar\Lambda$ converges **if and only if $\alpha < -1$**. Checking the three canonical measures (`trackA_verify.py` §4):
     - Modular canonical $dX = \frac{3\pi}{G}\bar\Lambda^{-2}\,d\bar\Lambda$: $\alpha = -2 < -1$ $\implies$ **UV convergent**;
     - Killing canonical $dQ = \frac{\sqrt{3}}{2G}\bar\Lambda^{-3/2}\,d\bar\Lambda$: $\alpha = -3/2 < -1$ $\implies$ **UV convergent**;
     - Raw HT momentum $dp_T = \frac{1}{8\pi G}\,d\bar\Lambda$: $\alpha = 0$ $\implies$ **UV divergent** (requires $\Lambda_{\max} < \infty$).
     *(One-loop graviton/matter determinants on $S^4$ shift $\alpha \mapsto \alpha + \gamma_{\mathrm{1\text{-}loop}}$, where $\gamma_{\mathrm{1\text{-}loop}}$ depends on the field content; e.g., in pure 4D Einstein gravity $\gamma_{\mathrm{1\text{-}loop}} = -571/90$ from Christensen–Duff's logarithmic trace anomaly, which makes the UV even more convergent while leaving the IR essential divergence completely untouched.)*

**Significance:** Theorem A.3 resolves Question 1 of Phase 1's "next calculations" with mathematical precision. Phase 1's physical conclusion (*a normalizable gravitational maximum-entropy state requires $\Lambda_{\min} > 0$*) **stands**, while its algebraic phrasing is sharpened: $\mathcal{M}_{\mathrm{global}}$ remains abstractly Type $\mathrm{II}_1$, but the **physically selected gravitational trace $\mathrm{Tr}_{\mathrm{grav}}$** fails to be finite unless $\Lambda_{\min} > 0$ (matching Witten's remark in [arXiv:2308.03663](https://arxiv.org/abs/2308.03663) that $\Psi_{\mathrm{HH}}$ may only be a weight rather than a normalizable state). Furthermore, **at finite $G > 0$** (if non-perturbative tunneling or finite-$G$ dressing connects sectors $\bar\Lambda$ into a *factor*), Theorem A.1 shows that $Q(\Lambda) \to -\infty$ as $\Lambda \to 0^+$, so even the *abstract* algebra without $\Lambda_{\min} > 0$ becomes Type $\mathrm{II}_\infty$ rather than Type $\mathrm{II}_1$! Thus, **both** the $G \to 0$ direct-integral picture (normalizability of $\mathrm{Tr}_{\mathrm{grav}}$) **and** the finite-$G$ irreducible picture (lower-boundedness of $Q(\hat\Lambda)$) independently require a strictly positive floor $\Lambda_{\min} > 0$.

---

## 4. Exact $O(G)$ Split Between Unimodular Clock and Localized Worldline Observer

Phase 1 proved that at linear order $O(G^0)$, $\delta(A/4G) = -\beta\langle\hat H_U\rangle$, making a unimodular clock entropically indistinguishable from a CLPW observer of energy $m$. What happens at the first nonlinear order $O(G^1)$?

### Theorem A.4 (Exact Quadratic Entropy Law and $O(G)$ Divergence from Schwarzschild–dS) [DERIVED HERE]

1. *Under any finite Killing-energy shift $Q(\Lambda) \mapsto Q(\Lambda) + \omega$ (with $\omega < \omega_{\max} \equiv \ell/G$), the cosmological horizon radius shifts linearly, $\ell \mapsto \ell - G\omega$, and the de Sitter entropy shift **terminates exactly at second order**:*
   $$\Delta S_{\mathrm{UOC}}(\omega) = S_{\mathrm{dS}}(\Lambda_{\mathrm{new}}) - S_{\mathrm{dS}}(\Lambda) = -\beta(\Lambda)\,\omega + \pi G\omega^2 = -\beta(\Lambda)\,\omega + \frac{(\beta\omega)^2}{4 S_{\mathrm{dS}}(\Lambda)}.$$
2. *For a localized point-mass observer of mass $m$ at $r = 0$ (Schwarzschild–de Sitter, $f(r) = 1 - \frac{2Gm}{r} - \frac{r^2}{\ell^2}$), the cosmological horizon radius expands as $r_c = \ell - Gm - \frac{3}{2}\frac{G^2 m^2}{\ell} + O(G^3)$, giving:*
   $$\Delta S_{\mathrm{SdS}}(m) = -\beta m - 2\pi G m^2 + O(G^2).$$
3. *Therefore, the unimodular clock and a localized CLPW point-mass observer agree at $O(G^0)$ and diverge at $O(G^1)$ by:*
   $$\Delta S_{\mathrm{UOC}}(m) - \Delta S_{\mathrm{SdS}}(m) = +3\pi G m^2 + O(G^2).$$

**Proof.**
Direct algebraic verification in `trackA_verify.py` §5. Physically, adding a localized mass $m$ pulls the cosmological horizon inward *faster* than linearly because of the nonlinear Schwarzschild attraction (culminating at the Nariai bound $m_{\mathrm{Nariai}} = \ell/(3\sqrt{3}G)$, where $r_c = \ell/\sqrt{3}$ meets the black hole horizon). By contrast, shifting $\Lambda$ upward uniformly preserves pure de Sitter geometry with no central black hole, so $r_c = \ell_{\mathrm{new}} = \ell - G\omega$ has positive quadratic curvature in $S = \pi r_c^2/G$ and continues all the way to $\omega_{\max} = \ell/G = 3\sqrt{3}\, m_{\mathrm{Nariai}}$ ($\Lambda \to \infty$). $\blacksquare$

**Physical meaning:** For a $1\text{ GeV}$ observer in our universe ($\Lambda_{\mathrm{obs}} = 1.089 \times 10^{-52}\text{ m}^{-2}$), the $O(G)$ split is $\sim 3\pi G m^2 \approx 2.1 \times 10^{-38}$ — completely unobservable directly, which confirms how remarkably tight the linear-order CLPW equivalence is, while proving mathematically that the two clocks are *distinct physical systems* at $O(G^1)$ (one is a global $\Lambda$-mode, the other is a localized stress-energy worldline). Note also that Cui & Kolchmeyer ([arXiv:2607.13665](https://arxiv.org/abs/2607.13665)) and Han & Hu ([arXiv:2610.14175](https://arxiv.org/abs/2610.14175)) emphasize that shockwave scrambling and heavy-clock backreaction already modify the naive tracial state at $O(G)$ / scrambling times $t_{\mathrm{scr}} \sim \ell\ln S_{\mathrm{dS}}$; Theorem A.4 gives the exact static $O(G)$ benchmark for the unimodular sector.

---

## 5. 4D Analogue of Etkin–Rassouli (`2601.07911`): Stokes Reduction to the Observer Worldline

In 2D JT gravity, Etkin & Rassouli ([arXiv:2601.07911](https://arxiv.org/abs/2601.07911)) showed that the bulk HT topological term $\int_{\mathcal{M}_2} \Lambda\, dA_1$ reduces by Stokes' theorem to a $(0+1)$-dimensional boundary observer action $\int_{\partial\mathcal{M}_2} \Lambda\, A_1$ where the $U(1)$ phase mode is the boundary clock. Can we derive Postulate 2 ("observer clock = unimodular clock") in 4D by the same mechanism?

### Theorem A.5 (4D Static-Patch Stokes Reduction & Topological Obstruction) [DERIVED HERE]

*Consider the 4D HT topological action $S_{\mathrm{top}} = \frac{1}{8\pi G}\int_{\mathcal{P}} \Lambda\, dA_3$ on the static patch $\mathcal{P} = \{(t,r,\Omega) : t \in [t_1, t_2],\; r \in [r_0, \ell(\Lambda)]\}$, where a small worldline tube $\Gamma_{r_0} = [t_1, t_2] \times S^2_{r_0}$ around the observer's worldline $r = 0$ is excised.*

1. *On-shell ($d\Lambda = 0$, $dA_3 = \sqrt{-g}\,d^4x = r^2\sin\theta\,dt\wedge dr\wedge d\theta\wedge d\phi$), the general spherically symmetric static gauge potential is*
   $$A_3 = \left(\frac{r^3}{3} - C_{\mathrm{gauge}}\right)\sin\theta\,dt\wedge d\theta\wedge d\phi + dB_2.$$
2. *Requiring $A_3$ to be smooth at the cosmological horizon $r = \ell(\Lambda)$ — where the Euclidean Killing circle $\partial_{\tau_E}$ shrinks to zero (the bifurcation 2-sphere $\mathcal{B}$) — uniquely fixes the gauge constant $C_{\mathrm{gauge}} = \ell(\Lambda)^3/3$.*
3. *By Stokes' theorem on $\partial\mathcal{P} = \mathcal{H} \cup (-\Gamma_{r_0}) \cup \Sigma_{t_2} \cup (-\Sigma_{t_1})$, in this horizon-regular gauge the entire bulk flux concentrates as a non-vanishing worldline holonomy on $\Gamma_{r_0}$ as $r_0 \to 0$:*
   $$\lim_{r_0 \to 0} \left(-\int_{\Gamma_{r_0}} A_3\right) = \frac{4\pi}{3}\ell(\Lambda)^3 \int_{t_1}^{t_2} dt = V_\xi(\Lambda)\,(t_2 - t_1),$$
   *so the s-wave reduction $\alpha_1 \equiv -\lim_{r_0 \to 0} \int_{S^2_{r_0}} A_3$ yields an effective $(0+1)$-d observer worldline term*
   $$S_{\mathrm{top,on\text{-}shell}} = \frac{1}{8\pi G}\int_\gamma \Lambda\,\alpha_1 = \int_\gamma p_T\,\dot T\,dt = \int_\gamma Q(\Lambda)\,\dot\tau\,dt + \text{total derivative}.$$
4. *(Euclidean ensemble subtlety):* On Euclidean $S^4$, the bulk Einstein–Hilbert action gives $I_{\mathrm{EH}} = -S_{\mathrm{dS}}$, and the bulk HT term gives $I_{\mathrm{HT,bulk}} = -\frac{1}{8\pi G}\int_{S^4} \Lambda\, dA_3 = -S_{\mathrm{dS}}$ (`trackA_verify.py` §6). Thus without the boundary Legendre term $+\frac{1}{8\pi G}\int_{\partial} \Lambda A_3$ (equivalently fixing $\Lambda$ rather than $T$ at the worldline tube), the total action doubles to $-2S_{\mathrm{dS}}$. Including the Legendre term fixing $\Lambda$ restores $I_E = -S_{\mathrm{dS}}$ and the Gibbons–Hawking / Witten weight $e^{-I_E} = e^{+S_{\mathrm{dS}}}$.
5. *(Honest 4D vs 2D Obstruction):* Unlike 2D (`2601.07911`), where $\partial\mathcal{M}_2$ is already 1-dimensional and $A_1$ pulls back natively to a $(0+1)$-d boundary action, in 4D $A_3$ is a **3-form** whose native charged defect is a **$(2+1)$-d membrane** (Brown–Teitelboim domain wall), not a $(0+1)$-d worldline. Obtaining a $(0+1)$-d worldline clock action in 4D requires excising a stretched worldline tube $\Gamma_{r_0} \cong \mathbb{R} \times S^2_{r_0}$ (matching Banihashemi–Jacobson–Svesko–Visser's shrinking York boundary, [arXiv:2208.11706](https://arxiv.org/abs/2208.11706)) and integrating $A_3$ over $S^2_{r_0}$ (s-wave reduction). Higher angular harmonics $\ell \ge 1$ of $A_3$ on $S^2_{r_0}$ are locally pure gauge ($d\Lambda = 0$) and decouple from the single zero-mode clock, though they could couple to angle-dependent horizon edge modes ([Klinger, Kudler-Flam, Satishchandran, arXiv:2601.07910](https://arxiv.org/abs/2601.07910)).

**Proof.**
Verified symbolically in `trackA_verify.py` §6. Note that the worldline flux $+\frac{4\pi}{3}(\ell^3 - r_0^3)$ is exact for any finite stretched tube radius $r_0$ (corresponding to a physical observer cavity of radius $r_0$ inside the static patch), and approaches $V_\xi(\Lambda)$ smoothly as $r_0 \to 0$. $\blacksquare$

---

## 6. Summary Status & Open Questions Handed Forward

| Result | Status | Verified In |
|---|---|---|
| Exact nonlinear Killing symplectomorphism $(\tau, Q)$ with $Q = Q_* - \ell/G$ | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §2–3 |
| Exact nonlinear modular symplectomorphism $(\tilde s, X = -S_{\mathrm{dS}})$ | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §3 |
| Takesaki weight $e^{-X}dX = \frac{3\pi}{G\Lambda^2}e^{3\pi/G\Lambda}d\Lambda$ exact to all orders | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §4 |
| Exact closed trace $\mathrm{Tr}(P_{[\Lambda_{\min},\Lambda_{\max}]}) = e^{S(\Lambda_{\min})} - e^{S(\Lambda_{\max})}$ (UV finite, IR divergent) | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §4 |
| Direct-integral Type $\mathrm{II}_1$ correction + $\Lambda_{\min} > 0$ needed for normalizable $\mathrm{Tr}_{\mathrm{grav}}$ | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §4 |
| Exact $O(G)$ split: $\Delta S_{\mathrm{UOC}} - \Delta S_{\mathrm{SdS}} = +3\pi G m^2$ | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §5 |
| 4D Stokes reduction via horizon-regular gauge + s-wave $S^2_{r_0}$ obstruction | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §6 |
| Full non-perturbative finite-$G$ factor algebra (with shockwaves / scrambling `2607.13665`) | **[OPEN]** | Beyond semiclassical $G \to 0$ |

**What Track A changes in the global picture:** Postulate 2 of Phase 1 is no longer merely a linear-order ansatz — it elevates to an **exact nonlinear symplectomorphism** $(\tilde s, X) = (T/\mathrm{Vol}(S^4), -S_{\mathrm{dS}})$ whose Takesaki trace reproduces Witten's $e^{S_{\mathrm{dS}}}$ weight to all orders, is **automatically UV-finite**, and **proves** (in both the $G \to 0$ direct-integral and finite-$G$ regimes) that a normalizable maximum-entropy state strictly requires $\Lambda_{\min} > 0$.
