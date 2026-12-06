# Track H: Full Technical Audit of the Causal-Set Gauss–Bonnet Sign Mechanism (`arXiv:2611.06102`)

**Status:** Complete (2026-12-06). Symbolic and numerical verification: [`trackH_verify.py`](trackH_verify.py), printed log [`trackH_verify_output.txt`](trackH_verify_output.txt), machine-readable summary [`trackH_verify_results.json`](trackH_verify_results.json).  
**Conventions:** $\hbar = c = 1$, $\ell_P^2 = G$, $M_p = (8\pi G)^{-1/2} = 2.4353 \times 10^{18}\text{ GeV}$, $\Lambda_{\mathrm{obs}}\ell_P^2 = 2.85 \times 10^{-122}$, $\bar\alpha \equiv \alpha/\ell_P^2$. Epistemic labels: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved analytically and verified in `trackH_verify.py`), **[CONJECTURE]**.

---

## Executive Summary & Verdict

Phase 2 Theorem A.2 proved that the Type $\mathrm{II}_1$ Unimodular Observer Clock (UOC) algebra strictly requires an infrared floor $\Lambda_{\min} > 0$, without explaining its origin. Phase 1–2 flagged Stylianos Tsilioukas's November 2026 preprint ([arXiv:2611.06102](https://arxiv.org/abs/2611.06102)), which claims that discrete Gauss–Bonnet topology change in causal set theory derives $\Lambda_{\mathrm{eff}} > 0$ and links its magnitude to a GUT-scale axion decay constant $f \approx 3.3 \times 10^{16}\text{ GeV}$.

We audited the complete LaTeX source of `2611.06102`, reproduced all of its core algebraic derivations (`trackH_verify.py` §1), and identified **six sharp flaws** (`trackH_verify.py` §2–3) — including an **internal sign contradiction in §V.5** on the Euclidean Gauss–Bonnet self-weight.

> **Final Verdict for Track H [DERIVED HERE]:** `2611.06102` does **NOT** provide a rigorous derivation of $\Lambda_{\min} > 0$ compatible with Theorem A.2. Its valid internal causal-set results (Levitt's combinatorial Euler density, binomial thinning of Benincasa–Dowker, and $3+1$-d antichain Betti-number detection) are cleanly executed, **but** its cosmological-constant sign and magnitude claims fail on six independent grounds: (1) $\alpha > 0$ is assumed by hand; (2) $\Lambda_{\mathrm{bare}} = 0$ and QFT vacuum loops ($10^{56}\text{–}10^{120}\,\rho_\Lambda$) are unaddressed; (3) Ricci-flat $\delta\chi = +22$ instantons ($K3$, $S_{\mathrm{EH}} = 0$) are unexcluded; (4) the entire rate calculation is imported from continuum Euclidean gravity with open Lorentzian wormhole stability; (5) §V.5's claim that the Euclidean GB self-weight reinforces the $\delta\chi = -2$ sign *"in whichever direction the Euclidean continuation is taken"* is **mathematically false** (standard Wick rotation enhances $K3$ by $e^{+44\pi\bar\alpha} \approx 1.08 \times 10^{60}$ at $\bar\alpha = 1$; the opposite sign causes a runaway wormhole instability $S_{\mathrm{tot}} < 0$ for $\bar\alpha > S_1/(4\pi) \approx 22.76$, invalidating the paper's own $\bar\alpha = 10^2, 10^4$ table rows); and (6) the foam's Poisson variance $\Delta\Lambda/\Lambda \approx 1.0 \times 10^{-60}$ at $L = \ell_{\mathrm{dS}}$ sits **62 orders of magnitude above** Theorem A.2's Type $\mathrm{II}_1$ width $1/S_{\mathrm{dS}} = 3.02 \times 10^{-123}$ (and has no hard lower bound preventing $\Lambda \le 0$ in sub-horizon cells), while the suggested sub-mm granularity at $\ell_{\mathrm{def}} = 0.166\text{ mm}$ is **$\sim 26.5$ orders of magnitude too weak** for Eöt-Wash torsion balances.

---

## 1. Independent Reproduction of Valid Results in `2611.06102`

To audit fairly, we first verified every algebraic step in `2611.06102` (`trackH_verify.py` §1) **[ESTABLISHED / VERIFIED HERE]**:

| Equation / Claim in `2611.06102` | Exact Formula Reproduced | Paper Value | Audit Status |
|---|---|---|---|
| App. B eq. (`eq:f4`), binomial thinning | $\sum_{k=0}^3 c_k \binom{n}{k}\varepsilon^k(1-\varepsilon)^{n-k} = f_4(n,\varepsilon)$ | Exact | **Verified exact** ($n=0\dots 11$, residual $= 0$) |
| §V.B eq. (`eq:norm`), BD normalization | $S_{\mathrm{core}} = 2\sqrt{6}\pi\,S_{\mathrm{EH}} = 15.3906\,S_{\mathrm{EH}}$ ($\ell^2=G$) | $15.391$ | **Verified exact** |
| §IV.B eq. (`eq:Leffderived`), $N$-linear matching | $\Lambda_{\mathrm{eff}} = -16\pi^2\alpha\,\partial\chi/\partial V$ | $-16\pi^2\alpha\,\partial\chi/\partial V$ | **Algebraically consistent** (given assumptions i–iv) |
| §V.E eq. (`eq:master`), master equation | $\Lambda_{\mathrm{eff}}\ell_P^2 = \frac{9\pi^4}{2}\bar\alpha\,e^{-S_1} = 438.34\,\bar\alpha\,e^{-S_1}$ | $438.3\,\bar\alpha\,e^{-S_1}$ | **Verified exact** |
| §V.E eq. (`eq:sol`–`eq:pred`), $\bar\alpha = 1$ | $S_1 = 285.95$, $a_0 = 6.215\,\ell_P$, $f = 3.277 \times 10^{16}\text{ GeV}$ | $286.0$, $6.22$, $3.28\times 10^{16}$ | **Verified exact** |
| §V.E cell prefactor $A = a_0^{-4}$ ($\bar\alpha = 1$) | $S_1 = 278.37$, $f = 3.366 \times 10^{16}\text{ GeV}$ | $278.4$, $3.37\times 10^{16}$ | **Verified exact** |
| §IV.C eq. (`eq:coincidence`), defect scale | $\ell_{\mathrm{def}}/\rho_\Lambda^{-1/4} = (4\pi)^{1/4} = 1.8828$; $\ell_{\mathrm{def}} = 0.1658\text{ mm}$ | $1.883$; $0.166\text{ mm}$ | **Verified exact** |
| §V.D eq. (`eq:gpexponent`), Nariai suppression | $\Delta S = S_{\mathrm{Nariai}} - S_{\mathrm{dS}} = +\frac{\pi}{G\Lambda} = \frac{1}{3}S_{\mathrm{dS}}$ | $+1.10\times 10^{122}$ | **Verified exact** |

The combinatorial algebra and continuum instanton arithmetic in `2611.06102` are cleanly computed. Every failure below is a **physical, mathematical, or logical obstruction** in the claimed derivation of $\Lambda > 0$.

---

## 2. Six Rigorous Audit Flaws

### Flaw 1 — Sign of $\alpha$ Is Assumed, Not Derived
Equation (`eq:Leffderived`) gives $\Lambda_{\mathrm{eff}} = -16\pi^2\alpha\,\partial\chi/\partial V$. Even granting that only $\delta\chi = -2$ defects nucleate ($\partial\chi/\partial V = -2 n_1 < 0$), positivity $\Lambda_{\mathrm{eff}} > 0$ holds **if and only if $\alpha > 0$**. The paper explicitly assumes $\alpha > 0$ as an input (§I, line 191: *"Throughout, we keep the Gauss–Bonnet coupling as a free parameter and take it to be positive"*). In 4D effective field theory without an extra UV completion (such as string theory), $\alpha$ is a topological coupling that does not enter any fixed-topology scattering amplitude and has no S-matrix positivity bound. Thus the sign of $\Lambda_{\mathrm{eff}}$ is *conditional on $\alpha > 0$*, not derived.

### Flaw 2 — Bare $\Lambda_{\mathrm{bare}} = 0$ and QFT Vacuum Loops ($10^{56}\text{–}10^{120}\,\rho_\Lambda$) Unaddressed
Action (`eq:action`) omits both a bare cosmological constant $\Lambda_{\mathrm{bare}}$ and all matter-sector zero-point / vacuum-energy loop contributions $V_{\mathrm{vac}}$ (`trackH_verify.py` §3: $v_{\mathrm{EW}}^4/\rho_\Lambda \approx 1.45 \times 10^{56}$, $M_{\mathrm{Pl}}^4/\rho_\Lambda \approx 1.40 \times 10^{120}$). Unlike bi-unimodular local sequestering (`1505.01492`, Track G), causal-set Gauss–Bonnet topology change provides **zero mechanism to cancel or shield $\Lambda_{\mathrm{bare}} + 8\pi G V_{\mathrm{vac}}$**. Adding $+2.85 \times 10^{-122} M_P^2$ from wormholes does not guarantee $\Lambda_{\mathrm{tot}} > 0$ unless $\Lambda_{\mathrm{bare}} + 8\pi G V_{\mathrm{vac}}$ is already fine-tuned to zero to 122 decimal places.

### Flaw 3 — Ricci-Flat $\delta\chi = +22$ Manifolds ($K3$, $S_{\mathrm{EH}} = 0$) Are Not Excluded
Tsilioukas's exclusion of $\delta\chi > 0$ topologies (§V.D) relies on Besse's theorem (a Ricci-flat metric on a manifold admitting positive scalar curvature is flat), which excludes $S^2 \times S^2$ ($\delta\chi = +2$) and $\mathbb{CP}^2$ ($\delta\chi = +1$) at $\Lambda = 0$. However, **spin Ricci-flat 4-manifolds such as $K3$** ($b_1 = 0, b_2 = 22, \chi = 24, \delta\chi = +22, S_{\mathrm{EH}} = 0$) admit no positive-scalar-curvature metric (by Lichnerowicz's theorem, $\hat A(K3) = 2 \neq 0$) and **are exact $\Lambda = 0$ vacuum solutions with zero Einstein–Hilbert action**!

Tsilioukas acknowledges this exception (§V.D, lines 1422–1434) and argues that gluing $K3$ into a background requires a non-Ricci-flat neck whose action is uncomputed. Yet for $\delta\chi = -2$ to dominate over $K3$, Eq. (`eq:signbound`) requires $S_{K3,\mathrm{glued}} > S_1 \approx 286$. Because a thin Kummer/Gibbons–Pope neck of radius $\epsilon$ contributes $S_{\mathrm{neck}} \sim \pm \mathcal{O}(\epsilon^2/G)$, small necks ($\epsilon \sim \text{few}\,\ell_P$) have $|S_{\mathrm{neck}}| \ll 286$ (and even negative conformal-mode action) — so the $K3$ channel is **not** excluded and can easily overwhelm $S_1 \approx 286$ by hundreds of $e$-folds!

### Flaw 4 — Continuum Euclidean Inputs & Open Lorentzian/Causal-Set Existence
As `2611.06102` candidly records in §VII.A (lines 1846–1890):
- **No order-theoretic $\chi_{\mathrm{CST}}$ exists:** all three order-theoretic complexes tested in §II.B fail to recover manifold topology, so $\chi_{\mathrm{CST}}$ is not directly computable on a causal set.
- **Manifoldlikeness is assumed**, despite entropic dominance of Kleitman–Rothschild non-manifoldlike posets.
- **All rates and actions are continuum Euclidean:** $S_1 = \frac{\sqrt{6}\pi}{2}M_p/f$, $A_1$, and $n_1 = A_1 e^{-S_1}$ are imported verbatim from continuum Euclidean quantum gravity, where Giddings–Strominger axion wormholes face long-standing perturbative negative-mode / stability debates and their relevance to a *Lorentzian* causal-set path integral is unproven (Open Problem (i) of `2611.06102`).

### Flaw 5 — Fatal Internal Sign Contradiction in the Euclidean Gauss–Bonnet Self-Weight (§V.E) [DERIVED HERE]
Section V.E (lines 1605–1620) notes that each defect carries a topological Gauss–Bonnet self-action $|I_{\mathrm{GB}}| = 2\pi\bar\alpha|\delta\chi| = 4\pi\bar\alpha$, and claims:
> *"The two species of (9) are therefore split by $e^{8\pi\bar\alpha}$ before any gravitational difference. **This reinforces the conclusion of Sec. V.4, in whichever direction the Euclidean continuation of the topological term is taken.**"*

**This statement is provably false (`trackH_verify.py` §2).** From the Lorentzian action (`eq:action`), $S_L = \frac{1}{16\pi G}\int\sqrt{-g}\,(R + \alpha\mathcal{G})$, Wick-rotating $t = -i\tau$ ($iS_L = -I_E$, $\sqrt{-g}\,d^4x = -i\sqrt{g_E}\,d^4x_E$) yields the Euclidean action shift $\Delta I_{\mathrm{GB},E} = s_{\mathrm{GB}}\cdot 2\pi\bar\alpha\,\delta\chi$ with two mutually exclusive sign branches:

| Euclidean Continuation Branch | $\Delta I_{\mathrm{GB},E}$ | Wormhole ($\delta\chi=-2$) Weight | $\delta\chi > 0$ Weight ($S^2\times S^2$, $K3$) | Consequence |
|---|---|---|---|---|
| **Branch A (Standard Wick rotation, $s_{\mathrm{GB}} = -1$)** | $-2\pi\bar\alpha\,\delta\chi$ | **Suppressed** by $e^{-4\pi\bar\alpha}$ | **Enhanced:** $S^2\times S^2$ by $e^{+4\pi\bar\alpha}$ ($e^{+8\pi\bar\alpha} = 8.22 \times 10^{10}$ over wormhole at $\bar\alpha=1$); **$K3$ by $e^{+44\pi\bar\alpha} = 1.08 \times 10^{60}$** ($3.09 \times 10^{65}$ over wormhole!) | **Directly contradicts "reinforces Sec. V.4"!** Violently enhances $K3$ ($\delta\chi=+22$) and flips $\Lambda_{\mathrm{eff}} < 0$! |
| **Branch B (Opposite sign, $s_{\mathrm{GB}} = +1$)** | $+2\pi\bar\alpha\,\delta\chi$ | **Enhanced** by $e^{+4\pi\bar\alpha}$ ($S_{\mathrm{tot}} = S_1 - 4\pi\bar\alpha$) | Suppressed by $e^{-2\pi\bar\alpha\delta\chi}$ | **(i) Runaway wormhole instability:** $S_{\mathrm{tot}} = S_1 - 4\pi\bar\alpha < 0$ for $\bar\alpha > S_1/(4\pi) = \mathbf{22.76}$ (invalidating the paper's own $\bar\alpha = 10^2$ [$S_{\mathrm{tot}} = -971$] and $\bar\alpha = 10^4$ [$S_{\mathrm{tot}} = -1.25 \times 10^5$] table rows!); **(ii) inconsistent with Wick-rotating eq. (24) with $\alpha > 0$!** |

Neither sign branch works cleanly for $\bar\alpha \gtrsim 1$: Branch A destabilizes the sign via $K3$ enhancement ($10^{60}$ already at $\bar\alpha = 1$), while Branch B triggers a runaway wormhole instability for $\bar\alpha > 22.8$ and contradicts standard Wick rotation of eq. (`eq:action`). *(Fairness note: lines 1613–1620 of `2611.06102` do add the caveat that $\pm 4\pi\bar\alpha$ dominates for $\bar\alpha \gtrsim 10^2$ and shifts $S_1$ by $\pm 4\pi$ at $\bar\alpha = 1$, restricting $\alpha$-independence to $\bar\alpha \lesssim 0.1$; however, this caveat does not repair either the false "reinforces Sec. V.4 in whichever direction" claim on lines 1610–1611 or the Branch B $S_{\mathrm{tot}} < 0$ runaway instability for $\bar\alpha > 22.76$.)*

### Flaw 6 — Incompatibility with Theorem A.2 & Experimental Unobservability at $0.1\text{ mm}$ [DERIVED HERE]
1. **62-order mismatch with Theorem A.2:** Equation (`eq:fluct`) gives the Poisson variance $\frac{\Delta\Lambda_{\mathrm{eff}}}{\Lambda_{\mathrm{eff}}} = \frac{1}{\sqrt{n V_L}} = (\ell_{\mathrm{def}}/L)^2$ with $\ell_{\mathrm{def}} = 0.1658\text{ mm}$. Evaluating at the cosmological horizon scale (`trackH_verify.py` §3):
   $$\left.\frac{\Delta\Lambda_{\mathrm{eff}}}{\Lambda_{\mathrm{eff}}}\right|_{L = \ell_{\mathrm{dS}}} = 1.00 \times 10^{-60}, \qquad \left.\frac{\Delta\Lambda_{\mathrm{eff}}}{\Lambda_{\mathrm{eff}}}\right|_{\mathrm{Vol}(S^4)} = 1.95 \times 10^{-61},$$
   which is **$6.5 \times 10^{61}$ to $3.3 \times 10^{62}$ times larger** than Phase 2 Theorem A.2's exact maximum-entropy Type $\mathrm{II}_1$ width $\sigma_\Lambda/\Lambda_{\min} = 1/S_{\mathrm{dS}} = 3.02 \times 10^{-123}$! (Scaling difference: Poisson foam has $S_{\mathrm{dS}}^{-1/2}$, whereas UOC Type $\mathrm{II}_1$ has $S_{\mathrm{dS}}^{-1}$.) Moreover, a Poisson count of defects in a finite volume has nonzero probability of $N_1 = 0$ (and $\Lambda_{\mathrm{eff}} = 0$) in sub-horizon cells $L \lesssim \ell_{\mathrm{def}}$ — providing **no strict lower bound $\Lambda_{\min} > 0$** for the UOC spectral projection.
2. **Sub-mm torsion balances are $\sim 26.5$ orders too insensitive:** Section IV.C notes that $\ell_{\mathrm{def}} = 0.166\text{ mm}$ sits at the sub-millimeter frontier of Newtonian gravity tests. However, an $\mathcal{O}(1)$ granularity fluctuation $\Delta\Lambda \sim \Lambda_{\mathrm{obs}}$ ($\rho_\Lambda = 5.85 \times 10^{-27}\text{ kg/m}^3$) at $L = 0.1\text{ mm}$ produces a gravitational acceleration relative to a tungsten test mass ($\rho_W = 19{,}300\text{ kg/m}^3$) of only (`trackH_verify.py` §3):
   $$\frac{a_{\Delta\Lambda}}{a_{\mathrm{Newton}}(W)} \sim \frac{\rho_\Lambda}{\rho_W} = 3.03 \times 10^{-31},$$
   which is **$26.5$ orders of magnitude below** current Eöt-Wash torsion-balance sensitivity ($\sim 10^{-4}$ at $0.1\text{ mm}$). Thus sub-mm granularity of $\Lambda_{\mathrm{eff}}$ is completely unobservable in laboratory gravity experiments.

---

## 3. Conclusion for the UOC Program

The origin of the strictly positive infrared floor $\Lambda_{\min} > 0$ required by Phase 2 Theorem A.2 (and of the weak-gravity floor $G_{\min} > 0$ found in Phase 3 Track G) remains **open**. Causal-set Gauss–Bonnet topology change (`2611.06102`) does not supply it: the mechanism assumes $\alpha > 0$ and $\Lambda_{\mathrm{bare}} + 8\pi G V_{\mathrm{vac}} = 0$, fails to exclude Ricci-flat $K3$ instantons, suffers an internal Euclidean GB self-weight sign contradiction in §V.E, and yields Poisson fluctuations $62$ orders of magnitude broader than Theorem A.2.
