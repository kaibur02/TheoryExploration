# Track H: Full Technical Audit of the Causal-Set Gauss–Bonnet Sign Mechanism (`arXiv:2611.06102`)

**Status:** Complete (2026-12-06). Symbolic and numerical verification: [`trackH_verify.py`](trackH_verify.py), printed log [`trackH_verify_output.txt`](trackH_verify_output.txt), machine-readable summary [`trackH_verify_results.json`](trackH_verify_results.json).  
**Conventions:** $\hbar = c = 1$, $\ell_P^2 = G$, $M_p = (8\pi G)^{-1/2} = 2.4353 \times 10^{18}\text{ GeV}$, $\Lambda_{\mathrm{obs}}\ell_P^2 = 2.85 \times 10^{-122}$, $\bar\alpha \equiv \alpha/\ell_P^2$. Epistemic labels: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved analytically and verified in `trackH_verify.py`), **[CONJECTURE]**.

---

## Executive Summary & Verdict

Track A’s positive infrared cutoff is a hypothesis of a conditional trace model. This note tests the proposed causal-set sign mechanism under its own assumptions.

The audit reproduces selected combinatorics and instanton arithmetic and identifies missing physical inputs.

> [DERIVED HERE] For the conventional real Euclidean continuation the bare GB factor for a K3 sum is $e^{44\pi}\approx1.08\times10^{60}$ at $\bar\alpha=1$. [CONJECTURE] The effect on the summed Λ requires the glued saddle, full rate and contour or Lorentzian weights. [DERIVED HERE] The conditional Poisson rms is $1.00006\times10^{-60}$ for $V=\ell^4$ and $1.94936\times10^{-61}$ for round $S^4$, about 62 orders above the assumed linear $1/S$ comparison scale. The comparison involves different observables, and finite Poisson volumes allow zero counts. The 26.5-order laboratory number compares a density ratio with an assumed proxy; actual apparatus sensitivity remains [CONJECTURE].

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

The reproduced arithmetic is conditional on the source’s ensemble and density assumptions.

---

## 2. Six Rigorous Audit Flaws

### Flaw 1 — Sign of $\alpha$ Is Assumed, Not Derived
Equation (`eq:Leffderived`) gives $\Lambda_{\mathrm{eff}} = -16\pi^2\alpha\,\partial\chi/\partial V$. Even granting that only $\delta\chi = -2$ defects nucleate ($\partial\chi/\partial V = -2 n_1 < 0$), positivity $\Lambda_{\mathrm{eff}} > 0$ holds **if and only if $\alpha > 0$**. The paper explicitly assumes $\alpha > 0$ as an input (§I, line 191: *"Throughout, we keep the Gauss–Bonnet coupling as a free parameter and take it to be positive"*). In 4D effective field theory without an extra UV completion (such as string theory), $\alpha$ is a topological coupling that does not enter any fixed-topology scattering amplitude and has no S-matrix positivity bound. Thus the sign of $\Lambda_{\mathrm{eff}}$ is *conditional on $\alpha > 0$*, not derived.

### Flaw 2 — Bare $\Lambda_{\mathrm{bare}} = 0$ and QFT Vacuum Loops ($10^{56}\text{–}10^{120}\,\rho_\Lambda$) Unaddressed
Action (`eq:action`) omits both a bare cosmological constant $\Lambda_{\mathrm{bare}}$ and all matter-sector zero-point / vacuum-energy loop contributions $V_{\mathrm{vac}}$ (`trackH_verify.py` §3: $v_{\mathrm{EW}}^4/\rho_\Lambda \approx 1.45 \times 10^{56}$, $M_{\mathrm{Pl}}^4/\rho_\Lambda \approx 1.40 \times 10^{120}$). Unlike bi-unimodular local sequestering (`1505.01492`, Track G), causal-set Gauss–Bonnet topology change provides **zero mechanism to cancel or shield $\Lambda_{\mathrm{bare}} + 8\pi G V_{\mathrm{vac}}$**. Adding $+2.85 \times 10^{-122} M_P^2$ from wormholes does not guarantee $\Lambda_{\mathrm{tot}} > 0$ unless $\Lambda_{\mathrm{bare}} + 8\pi G V_{\mathrm{vac}}$ is already fine-tuned to zero to 122 decimal places.

### Flaw 3 — Ricci-Flat $\delta\chi = +22$ Manifolds ($K3$, $S_{\mathrm{EH}} = 0$) Are Not Excluded
Tsilioukas's exclusion of $\delta\chi > 0$ topologies (§V.D) relies on Besse's theorem (a Ricci-flat metric on a manifold admitting positive scalar curvature is flat), which excludes $S^2 \times S^2$ ($\delta\chi = +2$) and $\mathbb{CP}^2$ ($\delta\chi = +1$) at $\Lambda = 0$. However, **spin Ricci-flat 4-manifolds such as $K3$** ($b_1 = 0, b_2 = 22, \chi = 24, \delta\chi = +22, S_{\mathrm{EH}} = 0$) admit no positive-scalar-curvature metric (by Lichnerowicz's theorem, $\hat A(K3) = 2 \neq 0$) and **are exact $\Lambda = 0$ vacuum solutions with zero Einstein–Hilbert action**!

[DERIVED HERE] For the conventional real Euclidean continuation the bare GB factor for a K3 sum is $e^{44\pi}\approx1.08\times10^{60}$ at $\bar\alpha=1$. [CONJECTURE] The effect on the summed Λ requires the glued saddle, full rate and contour or Lorentzian weights.

### Flaw 4 — Continuum Euclidean Inputs & Open Lorentzian/Causal-Set Existence
As `2611.06102` candidly records in §VII.A (lines 1846–1890):
- The three order-theoretic complexes tested in §II.B fail the source’s criteria. A suitable estimator remains open.
- **Manifoldlikeness is assumed**, despite entropic dominance of Kleitman–Rothschild non-manifoldlike posets.
- **All rates and actions are continuum Euclidean:** $S_1 = \frac{\sqrt{6}\pi}{2}M_p/f$, $A_1$, and $n_1 = A_1 e^{-S_1}$ are imported verbatim from continuum Euclidean quantum gravity, where Giddings–Strominger axion wormholes face long-standing perturbative negative-mode / stability debates and their relevance to a *Lorentzian* causal-set path integral is unproven (Open Problem (i) of `2611.06102`).

### Flaw 5 — Sign-Dependent Bare Euclidean Self-Weight
Section V.E (lines 1605–1620) notes that each defect carries a topological Gauss–Bonnet self-action $|I_{\mathrm{GB}}| = 2\pi\bar\alpha|\delta\chi| = 4\pi\bar\alpha$, and claims:
> *"The two species of (9) are therefore split by $e^{8\pi\bar\alpha}$ before any gravitational difference. **This reinforces the conclusion of Sec. V.4, in whichever direction the Euclidean continuation of the topological term is taken.**"*

[DERIVED HERE] For the conventional real Euclidean continuation the bare GB factor for a K3 sum is $e^{44\pi}\approx1.08\times10^{60}$ at $\bar\alpha=1$. [CONJECTURE] The effect on the summed Λ requires the glued saddle, full rate and contour or Lorentzian weights.

| Euclidean Continuation Branch | $\Delta I_{\mathrm{GB},E}$ | Wormhole ($\delta\chi=-2$) Weight | $\delta\chi > 0$ Weight ($S^2\times S^2$, $K3$) | Consequence |
|---|---|---|---|---|
| **Branch A (Standard Wick rotation, $s_{\mathrm{GB}} = -1$)** | $-2\pi\bar\alpha\,\delta\chi$ | **Suppressed** by $e^{-4\pi\bar\alpha}$ | **Enhanced:** $S^2\times S^2$ by $e^{+4\pi\bar\alpha}$ ($e^{+8\pi\bar\alpha} = 8.22 \times 10^{10}$ over wormhole at $\bar\alpha=1$); **$K3$ by $e^{+44\pi\bar\alpha} = 1.08 \times 10^{60}$** ($3.09 \times 10^{65}$ over wormhole!) | Favors positive-$\delta\chi$ factors at fixed bare action (E-60). |
| **Branch B (Opposite sign)** | $+2\pi\bar\alpha\,\delta\chi$ | Enhanced by $e^{+4\pi\bar\alpha}$ | Suppressed for positive $\delta\chi$ | Threshold depends on the dilute model (E-61). |

[RETRACTED: a model-dependent action crossing was called a runaway instability, 2026-12-07, see ERRATA E-61] The opposite-sign dilute model at the original fixed bare action crosses zero at $\bar\alpha=22.75526$. Along the original varying-bare-action table the crossing is 23.00479 and the total at 100 is −966.08. Re-solving the abundance with self-weight gives positive total actions 290.556 and 295.161 at 100 and 10,000. [CONJECTURE] A multi-defect runaway would require a separate stability analysis.

### Flaw 6 — Conditional Poisson rms and a Laboratory Density Proxy
1. [DERIVED HERE] The conditional Poisson rms is $1.00006\times10^{-60}$ for $V=\ell^4$ and $1.94936\times10^{-61}$ for round $S^4$, about 62 orders above the assumed linear $1/S$ comparison scale. The comparison involves different observables, and finite Poisson volumes allow zero counts. The 26.5-order laboratory number compares a density ratio with an assumed proxy; actual apparatus sensitivity remains [CONJECTURE].
   $$\left.\frac{\Delta\Lambda_{\mathrm{eff}}}{\Lambda_{\mathrm{eff}}}\right|_{L = \ell_{\mathrm{dS}}} = 1.00 \times 10^{-60}, \qquad \left.\frac{\Delta\Lambda_{\mathrm{eff}}}{\Lambda_{\mathrm{eff}}}\right|_{\mathrm{Vol}(S^4)} = 1.95 \times 10^{-61},$$
   The width comparison assumes the local linear UOC scale.
2. The laboratory estimate uses the ratio of the quoted density to tungsten density:
   $$\frac{a_{\Delta\Lambda}}{a_{\mathrm{Newton}}(W)} \sim \frac{\rho_\Lambda}{\rho_W} = 3.03 \times 10^{-31},$$
   A response model for patterned torque and a specified noise observable are needed to connect this density to the torsion-balance measurement.

---

## 3. Conclusion for the UOC Program

Both the full effective cosmological term and a physical link to the UOC infrared cutoff remain [CONJECTURE].
