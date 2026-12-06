# Track A: Nonlinear Canonical Maps, Conditional Trace Integrals, and the 4D Clock Proposal

**Status:** Complete (2026-12-06). Symbolic and numerical verification: [`trackA_verify.py`](trackA_verify.py), printed log [`trackA_verify_output.txt`](trackA_verify_output.txt), machine-readable summary [`trackA_verify_results.json`](trackA_verify_results.json).  
**Conventions:** $\hbar = c = 1$, $\ell_P^2 = G$ (non-reduced), metric signature $(-,+,+,+)$. Epistemic labels: **[ESTABLISHED]** (verified primary literature), **[DERIVED HERE]** (proved symbolically/analytically in this note and checked in `trackA_verify.py`), **[CONJECTURE]** (open/heuristic).

---

## Executive Summary of Proved Results

[DERIVED HERE] With the background volume held fixed in $H_U$, the linear de Sitter entropy variation matches the CLPW observer-energy coefficient. [CONJECTURE] The HT zero mode realizes the 4D observer representation, modular action and trace.

1. **Theorem A.1 (Exact Nonlinear Killing-Time Symplectomorphism) [DERIVED HERE]:** On the positive-$\Lambda$ phase space $T^*\mathbb{R}_+$ with HT coordinates $(T, p_T = \Lambda/8\pi G)$, there is a unique (up to an additive constant $Q_*$) exact symplectomorphism
   $$Q(\Lambda) = Q_* - \frac{\sqrt{3}}{G\sqrt{\Lambda}} = Q_* - \frac{\ell(\Lambda)}{G}, \qquad \tau = \frac{T}{V_\xi(\Lambda)} = \frac{\Lambda^{3/2}}{4\pi\sqrt{3}}\,T,$$
   satisfying $\{\tau, Q\} = 1$, the formal test-domain commutator, $\dot\tau=1$ in the chosen Killing-time normalization, and $dS_{\rm dS}/dQ=-\beta$.
2. **Result A.2 (Classical Modular Map and Conditional Trace Integral) [DERIVED HERE]:**
   $$X(\Lambda) = -S_{\mathrm{dS}}(\Lambda) = -\frac{3\pi}{G\Lambda}, \qquad \{\tilde s, X\} = 1, \qquad [\hat{\tilde s}_{\mathrm{formal}}, \hat X] = i.$$
   The pushforward of the assumed measure is
   $$e^{-X}\, dX = \frac{3\pi}{G\Lambda^2}\exp\!\left(\frac{3\pi}{G\Lambda}\right) d\Lambda$$
   On a positive interval the integral is
   $$\mathrm{Tr}\!\left(P_{[\Lambda_{\min},\Lambda_{\max}]}\right) = e^{S_{\mathrm{dS}}(\Lambda_{\min})} - e^{S_{\mathrm{dS}}(\Lambda_{\max})}.$$
   The integral is UV-finite at fixed positive lower cutoff and diverges as that cutoff tends to zero. [RETRACTED: the UV-unbounded distribution has divergent Λ moments, 2026-12-07, see ERRATA E-23] The density decays as $\Lambda^{-2}$, giving a logarithmically divergent mean and a linearly divergent second raw moment. The $1/S_{\max}$ width is a local linear estimate with a controlled tail. For $S_{\max}=20$, $S_{\min}=1$, the audit obtained $\sigma_\Lambda/\Lambda_{\min}=0.06384414$. **[DERIVED HERE]** With the explicit regulator $\Lambda\le\Lambda_{\max}$, i.e. $S\ge S_{\min}=3\pi/(G\Lambda_{\max})>0$ (for example $S_{\min}=1$, $\Lambda_{\max}\sim$ Planck scale), `trackA_verify.py` §4 computes by quadrature and closed-form $\mathrm{Ei}$ integrals $\sigma_\Lambda/\Lambda_{\min}=0.06384414$ at $S_{\max}=20$ and $\sigma_\Lambda/\Lambda_{\min}=1/S_{\max}+4/S_{\max}^2+O(S_{\max}^{-3})$ at larger $S_{\max}$ (checked at $10^2$, $10^3$, $10^4$). The raw moments at $S_{\max}=20$ grow like $\ln(1/S_{\min})$ (mean) and $1/S_{\min}$ (second moment) as $S_{\min}\to0$, which the script also asserts. **Changed conclusion:** the observed-$\Lambda$ width $1/S_{\rm dS}\approx3\times10^{-123}$ holds only as the leading term with a finite UV cutoff, not for $\Lambda_{\max}=\infty$; the trace itself stays finite in both cases.
3. **A.3 [CONJECTURE]:** Physical direct integral, sector trace and floor. [DERIVED HERE] The classical map pushes the assumed measure $e^{-X}dX$ to $3\pi e^{3\pi/(G\Lambda)}d\Lambda/(G\Lambda^2)$; its mass at fixed positive infrared cutoff is finite even without a UV cutoff. [CONJECTURE] This is the physical sector weight.
4. **Theorem A.4 (Exact $O(G)$ Split Between Unimodular Clock and Point-Mass Observer) [DERIVED HERE]:** Under a finite Killing-energy shift $Q \mapsto Q + \omega$, the unimodular de Sitter entropy shift **terminates exactly at second order**:
   $$\Delta S_{\mathrm{UOC}}(\omega) = -\beta\omega + \pi G\omega^2 = -\beta\omega + \frac{(\beta\omega)^2}{4 S_{\mathrm{dS}}}.$$
   By contrast, a localized Schwarzschild–de Sitter point mass $m$ at $r = 0$ gives $\Delta S_{\mathrm{SdS}}(m) = -\beta m - 2\pi G m^2 + O(G^2)$. The two clocks are entropically indistinguishable at $O(G^0)$ (linear order) but split cleanly by $+3\pi G m^2$ at $O(G^1)$.
5. **A.5 [CONJECTURE]:** 4D observer dynamics from an excised worldline tube.
   [RETRACTED: the original primitive had the wrong orientation, 2026-12-07, see ERRATA E-25]
   See §5 for the local oriented flux and global obstruction.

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

**Corollary A.1.1 (Bounds of the Classical Energy Coordinate) [DERIVED HERE].**
*Notice two striking nonlinear properties absent from the linear approximation:*
1. *Factor-of-2 relation to the linear background energy:* $H_U^{\mathrm{bg}} \equiv \frac{\Lambda V_\xi(\Lambda)}{8\pi G} = \frac{\ell(\Lambda)}{2G} = T_{\mathrm{GH}} S_{\mathrm{dS}}$, whereas $Q(\Lambda) - Q_* = -\frac{\ell(\Lambda)}{G} = -2 H_U^{\mathrm{bg}}$. Because $V_\xi \propto \Lambda^{-3/2}$, $d(\Lambda V_\xi)/d\Lambda = -\frac{1}{2} V_\xi < 0$, so the naive background product $\Lambda V_\xi/(8\pi G)$ has the **wrong sign** for $dS_{\mathrm{dS}}/d\Lambda$ beyond linear order; only the integral $Q(\Lambda) = \int \frac{V_\xi}{8\pi G}\,d\Lambda$ has the right derivative!
2. An imposed lower bound on $Q$ implies an imposed positive lower bound on $\Lambda$ by monotonicity.
   $$\Lambda \ge \Lambda_{\min} = \frac{3}{G^2(Q_* - Q_{\min})^2} > 0.$$
   Conversely, $Q(\Lambda)$ is **automatically bounded above** by $Q_*$ even without a UV cutoff on $\Lambda$.

---

### Result A.2 (Classical Modular Clock and Conditional Trace Integral) [DERIVED HERE]

*Define the dimensionless modular unimodular time $\tilde s$ (counting elapsed Euclidean $S^4$ 4-volumes, i.e., thermal periods $t/\beta(\Lambda)$) and its conjugate momentum $X$:*
$$\tilde s(T, \Lambda) \equiv \frac{T}{\mathrm{Vol}(S^4(\Lambda))} = \frac{\Lambda^2}{24\pi^2}\,T, \qquad X(\Lambda) \equiv -S_{\mathrm{dS}}(\Lambda) = -\frac{3\pi}{G\Lambda}.$$
*Then:*
1. *$\Phi_M : (T, p_T) \mapsto (\tilde s, X)$ is an exact global symplectomorphism $T^*\mathbb{R}_+ \xrightarrow{\sim} \mathbb{R} \times (-\infty, 0)$, with $\{\tilde s, X\} = 1$, $dX \wedge d\tilde s = dp_T \wedge dT$, and formal test-domain commutator $[\hat{\tilde s}_{\mathrm{formal}}, \hat X] = i$ identically.*
2. *With the model measure chosen to be $e^{-X}dX$, the change of variables gives*
   $$e^{-X}\, dX = e^{S_{\mathrm{dS}}(\Lambda)}\left|\frac{dS_{\mathrm{dS}}}{d\Lambda}\right| d\Lambda = \frac{3\pi}{G\Lambda^2}\exp\!\left(\frac{3\pi}{G\Lambda}\right) d\Lambda.$$
3. *For a cutoff interval, written as the formal projection $P_{[\Lambda_{\min}, \Lambda_{\max}]}$ with $0 < \Lambda_{\min} < \Lambda_{\max} \le \infty$, the assumed measure has the following mass:*
   $$\mathrm{Tr}\!\left(P_{[\Lambda_{\min},\Lambda_{\max}]}\right) = \int_{X(\Lambda_{\min})}^{X(\Lambda_{\max})} e^{-X}\,dX = e^{S_{\mathrm{dS}}(\Lambda_{\min})} - e^{S_{\mathrm{dS}}(\Lambda_{\max})}.$$
   *This is **UV-finite** as $\Lambda_{\max} \to \infty$ (yielding $e^{S_{\mathrm{dS}}(\Lambda_{\min})} - 1$), and **IR-divergent** as $\Lambda_{\min} \to 0^+$.*

**Proof.**
Since $\beta(\Lambda) V_\xi(\Lambda) = \mathrm{Vol}(S^4(\Lambda)) = 24\pi^2/\Lambda^2$ and $dX/d\Lambda = -dS_{\mathrm{dS}}/d\Lambda = +3\pi/(G\Lambda^2)$, we have $dX/dp_T = 8\pi G\, dX/d\Lambda = 24\pi^2/\Lambda^2 = \mathrm{Vol}(S^4(\Lambda))$. Therefore
$$dX \wedge d\tilde s = \frac{3\pi}{G\Lambda^2}\,d\Lambda \wedge \left(\frac{\Lambda^2}{24\pi^2}\,dT + \frac{\Lambda T}{12\pi^2}\,d\Lambda\right) = \frac{1}{8\pi G}\,d\Lambda \wedge dT = dp_T \wedge dT.$$
[DERIVED HERE] The differential commutator holds on compactly supported smooth test functions. [RETRACTED: a formal commutator was promoted to a Weyl relation, 2026-12-07, see ERRATA E-21] The bounded-above momentum spectra preclude full real translations by a self-adjoint Weyl generator.
$$\int_{-S_{\mathrm{dS}}(\Lambda_{\min})}^{-S_{\mathrm{dS}}(\Lambda_{\max})} e^{-X}\, dX = \left[-e^{-X}\right]_{-S_{\mathrm{dS}}(\Lambda_{\min})}^{-S_{\mathrm{dS}}(\Lambda_{\max})} = e^{S_{\mathrm{dS}}(\Lambda_{\min})} - e^{S_{\mathrm{dS}}(\Lambda_{\max})}.$$
As $\Lambda_{\max} \to \infty$, $S_{\mathrm{dS}}(\Lambda_{\max}) \to 0^+$, so $e^{S_{\mathrm{dS}}(\Lambda_{\max})} \to 1$. As $\Lambda_{\min} \to 0^+$, $S_{\mathrm{dS}}(\Lambda_{\min}) = 3\pi/(G\Lambda_{\min}) \to +\infty$, giving an essential exponential divergence. $\blacksquare$

**Corollary A.2.1 (Entropy Moments for the Assumed Measure) [DERIVED HERE].**
On $[\Lambda_{\min}, \infty)$ with $S_{\max} \equiv S_{\mathrm{dS}}(\Lambda_{\min})$, the normalized maximum-entropy state induces the exact exponential distribution $p(S)\,dS = \frac{e^S}{e^{S_{\max}} - 1}\,dS$ on $S \in (0, S_{\max}]$. Exact integration (`trackA_verify.py` §4) gives:
$$\langle S_{\max} - S\rangle = 1 - \frac{S_{\max}}{e^{S_{\max}} - 1}, \qquad \mathrm{Var}(S) = 1 - \frac{S_{\max}^2 e^{S_{\max}}}{(e^{S_{\max}} - 1)^2}.$$
For $S_{\max}\gg1$, $\sigma_S$ approaches 1 and $\Lambda=3\pi/(GS)$.
[RETRACTED: the UV-unbounded distribution has divergent Λ moments, 2026-12-07, see ERRATA E-23] The density decays as $\Lambda^{-2}$, giving a logarithmically divergent mean and a linearly divergent second raw moment. The $1/S_{\max}$ width is a local linear estimate with a controlled tail. For $S_{\max}=20$, $S_{\min}=1$, the audit obtained $\sigma_\Lambda/\Lambda_{\min}=0.06384414$.

---

## 3. Direct-Integral Algebra Over $\Lambda$ Sectors and the $\Lambda \to 0^+$ Divergence

A genuine subtle issue arises when trying to build a *single* von Neumann algebra across macroscopic values of $\Lambda$: the background metric $g_{\mu\nu}(\Lambda)$, horizon radius $\ell(\Lambda)$, inverse temperature $\beta(\Lambda)$, and local static-patch QFT algebra $\mathcal{A}_0(\Lambda)$ all depend on $\Lambda$.

### A.3 Proposed Sector Algebra and Conditional Integrability [CONJECTURE]

*Let $\mathcal{I} \subseteq (0, \infty)$ be a measurable set of cosmological constant values, and consider perturbative QFT matter (typical Killing energy $\omega \sim O(\ell^{-1}) = O(G^0)$) dressed to the unimodular clock in the semiclassical limit $G \to 0$.*

1. **Prescribed shift [DERIVED HERE]:** Apply the classical coordinate shift $Q\mapsto Q+\omega$. The $O(1/S)$ comparison assumes $\beta\omega=O(1)$.
   $$\frac{\Delta\Lambda}{\Lambda} = \left(1 - \frac{\beta\omega}{2S_{\mathrm{dS}}}\right)^{-2} - 1 = \frac{\beta\omega}{S_{\mathrm{dS}}} + O\!\left(S_{\mathrm{dS}}^{-2}\right) = O(G\Lambda).$$
   Consider a hypothetical measurable family of finite factors with a chosen central measure:
   $$\mathcal{M}_{\mathrm{global}} = \int_{\mathcal{I}}^{\oplus} \mathcal{M}_{\bar\Lambda}\, d\mu(\bar\Lambda), \qquad Z(\mathcal{M}_{\mathrm{global}}) \cong L^\infty(\mathcal{I}, d\mu).$$
2. **(Abstract algebra type — correction to Phase 1's heuristic statement):** If every fiber $\mathcal{M}_{\bar\Lambda}$ is a Type $\mathrm{II}_1$ factor (with unique normalized trace $\tau_{\bar\Lambda}(1_{\bar\Lambda}) = 1$), then $\mathcal{M}_{\mathrm{global}}$ is **abstractly a finite Type $\mathrm{II}_1$ von Neumann algebra** (non-factor) *for every measurable $\mathcal{I} \subseteq (0,\infty)$, including $\mathcal{I} = (0,\infty)$*. Indeed, for any normalized strictly positive probability density $p \in L^1(\mathcal{I}, d\mu)$, $\tau_p(a) = \int_{\mathcal{I}} p(\bar\Lambda)\,\tau_{\bar\Lambda}(a_{\bar\Lambda})\,d\mu(\bar\Lambda)$ is a faithful normal tracial state on $\mathcal{M}_{\mathrm{global}}$.
3. **Conditional gravitational weighting [CONJECTURE]:** Suppose relative sector weights use a saddle factor and a sector-normalization prefactor:
   $$\mathrm{Tr}_{\mathrm{grav}}\!\left(\int_{\mathcal{I}}^\oplus a_{\bar\Lambda}\, d\mu(\bar\Lambda)\right) = \int_{\mathcal{I}} Z_{\mathrm{1\text{-}loop}}(\bar\Lambda)\, e^{3\pi/(G\bar\Lambda)}\, \tau_{\bar\Lambda}(a_{\bar\Lambda})\, d\mu(\bar\Lambda).$$
   For any power-law measure $Z_{\mathrm{1\text{-}loop}}(\bar\Lambda)\, d\mu(\bar\Lambda) \sim C\,\bar\Lambda^\alpha\, d\bar\Lambda$ ($\alpha \in \mathbb{R}$):
   - **Infrared ($\bar\Lambda \to 0^+$):** Because $e^{3\pi/(G\bar\Lambda)}$ grows faster than $\bar\Lambda^{-N}$ for every $N > 0$, $\mathrm{Tr}_{\mathrm{grav}}(1) = \infty$ whenever $0 \in \overline{\mathcal{I}}$ (for any non-zero measure near $0$). Thus $\mathrm{Tr}_{\mathrm{grav}}$ is a **strictly semifinite (unnormalizable) weight**, and the Hartle–Hawking / gravitational maximum-entropy functional $\Psi_{\mathrm{HH}}$ is **not a normalizable state** unless either (i) $\Lambda_{\min} = \inf\mathcal{I} > 0$, or (ii) the measure carries a non-perturbative super-exponential suppression $o(e^{-3\pi/(G\bar\Lambda)})$ as $\bar\Lambda \to 0^+$.
   - **Ultraviolet ($\bar\Lambda \to \infty$):** Since $e^{3\pi/(G\bar\Lambda)} \to 1$, the UV integral $\int^\infty \bar\Lambda^\alpha\, d\bar\Lambda$ converges **if and only if $\alpha < -1$**. Checking the three canonical measures (`trackA_verify.py` §4):
     - Modular canonical $dX = \frac{3\pi}{G}\bar\Lambda^{-2}\,d\bar\Lambda$: $\alpha = -2 < -1$ $\implies$ **UV convergent**;
     - Killing canonical $dQ = \frac{\sqrt{3}}{2G}\bar\Lambda^{-3/2}\,d\bar\Lambda$: $\alpha = -3/2 < -1$ $\implies$ **UV convergent**;
     - Raw HT momentum $dp_T = \frac{1}{8\pi G}\,d\bar\Lambda$: $\alpha = 0$ $\implies$ **UV divergent** (requires $\Lambda_{\max} < \infty$).
     *(One-loop graviton/matter determinants on $S^4$ shift $\alpha \mapsto \alpha + \gamma_{\mathrm{1\text{-}loop}}$, where $\gamma_{\mathrm{1\text{-}loop}}$ depends on the field content; e.g., in pure 4D Einstein gravity $\gamma_{\mathrm{1\text{-}loop}} = -571/90$ from Christensen–Duff's logarithmic trace anomaly, which makes the UV even more convergent while leaving the IR essential divergence completely untouched.)*

[DERIVED HERE] The classical map pushes the assumed measure $e^{-X}dX$ to $3\pi e^{3\pi/(G\Lambda)}d\Lambda/(G\Lambda^2)$; its mass at fixed positive infrared cutoff is finite even without a UV cutoff. [CONJECTURE] This is the physical sector weight. A normalized central measure can make a direct integral of finite fibers finite even when the proposed saddle integral diverges.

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

**Physical meaning:** For a $1\text{ GeV}$ observer in our universe ($\Lambda_{\mathrm{obs}} = 1.089 \times 10^{-52}\text{ m}^{-2}$), the $O(G)$ split is $\sim 3\pi G m^2 \approx 6.32 \times 10^{-38}$ — completely unobservable directly, which confirms how remarkably tight the linear-order CLPW equivalence is, while proving mathematically that the two clocks are *distinct physical systems* at $O(G^1)$ (one is a global $\Lambda$-mode, the other is a localized stress-energy worldline). Note also that Cui & Kolchmeyer ([arXiv:2607.13665](https://arxiv.org/abs/2607.13665)) and Han & Hu ([arXiv:2610.14175](https://arxiv.org/abs/2610.14175)) emphasize that shockwave scrambling and heavy-clock backreaction already modify the naive tracial state at $O(G)$ / scrambling times $t_{\mathrm{scr}} \sim \ell\ln S_{\mathrm{dS}}$; Theorem A.4 gives the exact static $O(G)$ benchmark for the unimodular sector. [RETRACTED: the earlier estimate used πGm² instead of 3πGm², 2026-12-07, see ERRATA E-24]

---

## 5. Proposed 4D Extension of Etkin–Rassouli (`2601.07911`): Local Flux to the Observer Worldline

[ESTABLISHED] Etkin–Rassouli obtain a boundary phase-field clock in 2D JT gravity with mixed boundary conditions, boundary terms and a field redefinition of a particle-on-$U(1)$ action (2601.07911, §§2 and 4). [CONJECTURE] A corresponding 4D observer action can be constructed.

### A.5 Local Flux and Proposed 4D Clock

*Consider the 4D HT topological action $S_{\mathrm{top}} = \frac{1}{8\pi G}\int_{\mathcal{P}} \Lambda\, dA_3$ on the static patch $\mathcal{P} = \{(t,r,\Omega) : t \in [t_1, t_2],\; r \in [r_0, \ell(\Lambda)]\}$, where a small worldline tube $\Gamma_{r_0} = [t_1, t_2] \times S^2_{r_0}$ around the observer's worldline $r = 0$ is excised.*

[RETRACTED: the exterior derivative had the opposite sign and the worldline action was unproved, 2026-12-07, see ERRATA E-25] With orientation $dt\wedge dr\wedge d\Omega$, the local horizon-vanishing primitive is $A_3=(\ell^3-r^3)dt\wedge d\Omega/3$. The outward normal at the inner face is $-\partial_r$, inducing $+dt\wedge d\Omega$. Its flux is $4\pi(\ell^3-r_0^3)(t_2-t_1)/3$, with zero flux on the other faces for this representative. A smooth global primitive on closed $S^4$ would integrate to zero by Stokes. [CONJECTURE] A patched or excised action with boundary dynamics could define a 4D observer clock.

**Euclidean ensemble.** The round Einstein–Hilbert value is $-S_{\rm dS}$. [CONJECTURE] The HT boundary Legendre term yields the proposed ensemble after specifying the flux patches or excision and boundary conditions.
**4D boundary construction.** Unlike 2D (`2601.07911`), where $\partial\mathcal{M}_2$ is already 1-dimensional and $A_1$ pulls back natively to a $(0+1)$-d boundary action, in 4D $A_3$ is a **3-form** whose native charged defect is a **$(2+1)$-d membrane** (Brown–Teitelboim domain wall), not a $(0+1)$-d worldline. Obtaining a $(0+1)$-d worldline clock action in 4D could use a stretched worldline tube $\Gamma_{r_0} \cong \mathbb{R} \times S^2_{r_0}$ (matching Banihashemi–Jacobson–Svesko–Visser's shrinking York boundary, [arXiv:2208.11706](https://arxiv.org/abs/2208.11706)) and integrating $A_3$ over $S^2_{r_0}$ (s-wave reduction). The status of higher modes and their possible coupling to horizon edge modes requires a boundary constraint analysis ([Klinger, Kudler-Flam, Satishchandran, arXiv:2601.07910](https://arxiv.org/abs/2601.07910)).

**[DERIVED HERE]** `trackA_verify.py` §6 now computes the exterior derivative component by component (`d(A_3)=+ε` for the primitive above, `-ε` for the previous one), fixes the boundary orientation by explicit permutation parity (outer face $-dt\wedge d\Omega$, inner face $+dt\wedge d\Omega$) and checks that boundary flux equals the integral of $\epsilon$ over $\mathcal P$. The inner-tube rate as $r_0\to0$ equals $V_\xi$. Etkin–Rassouli (arXiv:2601.07911, verified via the arXiv API 2026-12-07: "Unimodular time in JT gravity: a holographic clock") is the 2D precedent only; the 4D worldline action is [CONJECTURE]. The Euclidean Legendre/ensemble term is not derived; the verifier computes only $I_{\rm EH}=-S_{\rm dS}$.

## 6. Summary Status & Open Questions Handed Forward

| Result | Status | Verified In |
|---|---|---|
| Exact nonlinear Killing symplectomorphism $(\tau, Q)$ with $Q = Q_* - \ell/G$ | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §2–3 |
| Exact nonlinear modular symplectomorphism $(\tilde s, X = -S_{\mathrm{dS}})$ | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §3 |
| Assumed weight $e^{-X}dX = \frac{3\pi}{G\Lambda^2}e^{3\pi/G\Lambda}d\Lambda$ exact to all orders | **[DERIVED HERE]** | `trackA_verify.py` §4 |
| Conditional integral $\mathrm{Tr}(P_{[\Lambda_{\min},\Lambda_{\max}]}) = e^{S(\Lambda_{\min})} - e^{S(\Lambda_{\max})}$ (UV finite, IR divergent) | **[DERIVED HERE]** | `trackA_verify.py` §4 |
| Physical direct integral, trace and positive floor | **[CONJECTURE]** | See §3 |
| Exact $O(G)$ split: $\Delta S_{\mathrm{UOC}} - \Delta S_{\mathrm{SdS}} = +3\pi G m^2$ | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §5 |
| Oriented local flux $\int_{\mathcal P}\epsilon=\oint A_3$ (explicit orientation) | **[DERIVED HERE]** | `trackA_verify.py` §6 |
| 4D boundary clock | **[CONJECTURE]** | Open action problem in §5 |
| Full non-perturbative finite-$G$ factor algebra (with shockwaves / scrambling `2607.13665`) | **[OPEN]** | Beyond semiclassical $G \to 0$ |

[DERIVED HERE] The classical map pushes the assumed measure $e^{-X}dX$ to $3\pi e^{3\pi/(G\Lambda)}d\Lambda/(G\Lambda^2)$; its mass at fixed positive infrared cutoff is finite even without a UV cutoff. [CONJECTURE] This is the physical sector weight. [DERIVED HERE] With the background volume held fixed in $H_U$, the linear de Sitter entropy variation matches the CLPW observer-energy coefficient. [CONJECTURE] The HT zero mode realizes the 4D observer representation, modular action and trace.
