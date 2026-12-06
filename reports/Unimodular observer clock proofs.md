# Unimodular Observer Clock Proofs: Beyond Linear Order, Expanding Cosmologies, Unified $\Lambda$–Volume Geometry, and Observational Falsifiers

**Project:** TheoryExploration — Phase 2 Synthesis Report (2026-12-06)  
**Builds on:** Phase 1 report ([`Bridging theories of cosmic origin.md`](Bridging%20theories%20of%20cosmic%20origin.md))  
**Backing proofs & reproducible scripts:** [`research_notes/Unimodular observer clock proofs/`](../research_notes/Unimodular%20observer%20clock%20proofs/) (`A_theorem_proof.md`, `B_frw_inflation.md`, `C_lambda_volume_pattern.md`, `D_data_falsifiers.md`, and `track{A,B,C,D}_verify.py`).  
**Conventions:** $\hbar = c = 1$, $\ell_P^2 = G$ (non-reduced $M_P = 1.2209 \times 10^{19}\text{ GeV}$, reduced $M_{\mathrm{Pl}} = 2.4353 \times 10^{18}\text{ GeV}$). Epistemic labels: **[ESTABLISHED]** (verified primary arXiv literature), **[DERIVED HERE]** (derived analytically and verified symbolically/numerically in `track{A..D}_verify.py`), **[CONJECTURE]** (open).

---

## Executive Summary

[DERIVED HERE] With the background volume held fixed in $H_U$, the linear de Sitter entropy variation matches the CLPW observer-energy coefficient. [CONJECTURE] The HT zero mode realizes the 4D observer representation, modular action and trace.

Phase 2 extended the classical calculations and explored candidate quantum constructions and conditional forecasts:

1. **Track A:** [DERIVED HERE] The classical map pushes the assumed measure $e^{-X}dX$ to $3\pi e^{3\pi/(G\Lambda)}d\Lambda/(G\Lambda^2)$; its mass at fixed positive infrared cutoff is finite even without a UV cutoff. [CONJECTURE] This is the physical sector weight. [RETRACTED: the UV-unbounded distribution has divergent Λ moments, 2026-12-07, see ERRATA E-23] The density decays as $\Lambda^{-2}$, giving a logarithmically divergent mean and a linearly divergent second raw moment. The $1/S_{\max}$ width is a local linear estimate with a controlled tail. For $S_{\max}=20$, $S_{\min}=1$, the audit obtained $\sigma_\Lambda/\Lambda_{\min}=0.06384414$.
2. **Track B:** [DERIVED HERE] The assumed shared HT packet with $\Delta\Lambda\le\Lambda_{\rm obs}$ gives patch-volume smearing $1.8\times10^{98}$ in the stated inflation benchmark. [CONJECTURE] An inflaton-to-HT clock handover and a final Type $\mathrm{II}_1$ algebra require separate physical constructions. [DERIVED HERE] At leading single-field slow roll, $dS_H/dN=2\varepsilon S_H\simeq2/\mathcal P_\zeta$. If $\mathcal P_\zeta<1$ throughout and an independent geometric ceiling $S_f\le S_{\max}$ is assumed, $N<(S_f-S_i)/2<S_{\max}/2$ recovers the earlier de Sitter entropy bound (0704.1814).
3. **Track C:** [DERIVED HERE] For stationary $A_3$ with $dA_3=\boldsymbol\epsilon$, Cartan’s identity gives $d(\iota_\xi A_3)=-\iota_\xi\boldsymbol\epsilon$. A primitive of the positive volume derivative uses $-\iota_\xi A_3$ up to gauge and closed terms. [CONJECTURE] A common integrable generator across all five theories requires a boundary analysis. [ESTABLISHED] Jacobson–Visser (1812.01596 §3.3.3) give the causal-diamond first law with variable Λ. [DERIVED HERE] Track C independently reproduces the vacuum de Sitter geometric identity at finite radius.
4. **Track D:** [DERIVED HERE] In expanding flat FRW with the stated exchange equations, $\dot\Lambda$ cancels from $\dot H$ and $\dot S_H$, leaving nondecreasing area entropy for NEC matter. Full generalized entropy and any hidden bath require a separate model. The ansatz $Q=3\gamma H\rho_m$ turns off as $\rho_m\to0$ at finite $H$. [DERIVED HERE] For the DES-Dovekie central-value scenario, the synthetic Fisher calculation gives conditional Gaussian equivalents $3.49\sigma$ (DR3), $5.05\sigma$ (5-year DESI + SO + Rubin), $6.24\sigma$ (toy Euclid), and $8.23\sigma$ (combined, assuming independent probes after marginalization). [CONJECTURE] Actual survey reach and dates.

---

## Plain-Language Overview

[DERIVED HERE] With the background volume held fixed in $H_U$, the linear de Sitter entropy variation matches the CLPW observer-energy coefficient. [CONJECTURE] The HT zero mode realizes the 4D observer representation, modular action and trace.

Phase 2 pushed that link as far as exact mathematics and current cosmological data allow. Four results stand out:

- The Killing and modular clock coordinates are classical canonical maps. [DERIVED HERE] The classical map pushes the assumed measure $e^{-X}dX$ to $3\pi e^{3\pi/(G\Lambda)}d\Lambda/(G\Lambda^2)$; its mass at fixed positive infrared cutoff is finite even without a UV cutoff. [CONJECTURE] This is the physical sector weight.
- [DERIVED HERE] The assumed shared HT packet with $\Delta\Lambda\le\Lambda_{\rm obs}$ gives patch-volume smearing $1.8\times10^{98}$ in the stated inflation benchmark. [CONJECTURE] An inflaton-to-HT clock handover and a final Type $\mathrm{II}_1$ algebra require separate physical constructions.
- [ESTABLISHED] Jacobson–Visser (1812.01596 §3.3.3) give the causal-diamond first law with variable Λ. [DERIVED HERE] Track C independently reproduces the vacuum de Sitter geometric identity at finite radius.
- [DERIVED HERE] For the DES-Dovekie central-value scenario, the synthetic Fisher calculation gives conditional Gaussian equivalents $3.49\sigma$ (DR3), $5.05\sigma$ (5-year DESI + SO + Rubin), $6.24\sigma$ (toy Euclid), and $8.23\sigma$ (combined, assuming independent probes after marginalization). [CONJECTURE] Actual survey reach and dates.

---

## Ledger of Classical Results, Conditional Calculations, and Open Claims

| ID | Statement | Status | Script / Verification |
|---|---|---|---|
| **A.1** | Classical Killing clock $Q=Q_*-\ell/G$, $\tau=T/V_\xi$ with $\{\tau,Q\}=1$ and $dS/dQ=-\beta$. An imposed lower $Q$ bound translates to an imposed lower Λ bound. | **[DERIVED HERE]** | See the track note and ERRATA. |
| **A.2** | [DERIVED HERE] The classical map pushes the assumed measure $e^{-X}dX$ to $3\pi e^{3\pi/(G\Lambda)}d\Lambda/(G\Lambda^2)$; its mass at fixed positive infrared cutoff is finite even without a UV cutoff. [CONJECTURE] This is the physical sector weight. [DERIVED HERE] The differential commutator holds on compactly supported smooth test functions. [RETRACTED: a formal commutator was promoted to a Weyl relation, 2026-12-07, see ERRATA E-21] The bounded-above momentum spectra preclude full real translations by a self-adjoint Weyl generator. [RETRACTED: the UV-unbounded distribution has divergent Λ moments, 2026-12-07, see ERRATA E-23] The density decays as $\Lambda^{-2}$, giving a logarithmically divergent mean and a linearly divergent second raw moment. The $1/S_{\max}$ width is a local linear estimate with a controlled tail. For $S_{\max}=20$, $S_{\min}=1$, the audit obtained $\sigma_\Lambda/\Lambda_{\min}=0.06384414$. | **[DERIVED HERE]** | See the track note and ERRATA. |
| **A.3** | A normalized central measure can give finite mass to a hypothetical direct integral of finite fibers. Physical sector decomposition and trace require construction. | **[CONJECTURE]** | See the track note and ERRATA. |
| **A.4** | Exact quadratic entropy shift $\Delta S_{\mathrm{UOC}}(\omega) = -\beta\omega + \pi G\omega^2$ vs. Schwarzschild–dS $\Delta S_{\mathrm{SdS}}(m) = -\beta m - 2\pi G m^2 + O(G^2)$: exact $+3\pi G m^2$ divergence at $O(G^1)$ | **[DERIVED HERE — PROVED]** | `trackA_verify.py` §5 |
| **A.5** | [RETRACTED: the exterior derivative had the opposite sign and the worldline action was unproved, 2026-12-07, see ERRATA E-25] With orientation $dt\wedge dr\wedge d\Omega$, the local horizon-vanishing primitive is $A_3=(\ell^3-r^3)dt\wedge d\Omega/3$. The outward normal at the inner face is $-\partial_r$, inducing $+dt\wedge d\Omega$. Its flux is $4\pi(\ell^3-r_0^3)(t_2-t_1)/3$, with zero flux on the other faces for this representative. A smooth global primitive on closed $S^4$ would integrate to zero by Stokes. [CONJECTURE] A patched or excised action with boundary dynamics could define a 4D observer clock. | **[CONJECTURE] for the observer action** | See the track note and ERRATA. |
| **B.1** | Exact FRW extended apparent-horizon first law $\delta S_H = -\beta_H V_H(\delta\rho_m + \delta\Lambda/8\pi G)$ and exact Hayward unified first law $dE_{\mathrm{MS}} = W dV_H - T_{\mathrm{Hay}} dS_H$ for all $\varepsilon(t)$ | **[DERIVED HERE — PROVED]** | `trackB_verify.py` §1 |
| **B.2** | [DERIVED HERE] The assumed shared HT packet with $\Delta\Lambda\le\Lambda_{\rm obs}$ gives patch-volume smearing $1.8\times10^{98}$ in the stated inflation benchmark. [CONJECTURE] An inflaton-to-HT clock handover and a final Type $\mathrm{II}_1$ algebra require separate physical constructions. | **[DERIVED HERE]** | See the track note and ERRATA. |
| **B.3** | [DERIVED HERE] At leading single-field slow roll, $dS_H/dN=2\varepsilon S_H\simeq2/\mathcal P_\zeta$. If $\mathcal P_\zeta<1$ throughout and an independent geometric ceiling $S_f\le S_{\max}$ is assumed, $N<(S_f-S_i)/2<S_{\max}/2$ recovers the earlier de Sitter entropy bound (0704.1814). [DERIVED HERE] Defining $N_{\rm scr}=\ln S_H$ and $N_{\rm TCC}=\ln(\bar M_P/H)$ gives $N_{\rm scr}=2N_{\rm TCC}+\ln(8\pi^2)$. [CONJECTURE] A dynamical identification with 4D scrambling requires a separate calculation. | **[DERIVED HERE]** | See the track note and ERRATA. |
| **B.4** | Exact radiation-era comoving 4-volume $T_{\mathrm{com}}(a) = \frac{4\pi}{15}\frac{a^5}{H_0^4\sqrt{\Omega_r}}$ gives $\Lambda\ell_P^2 \ge 15\sqrt{\Omega_r}(H_0/M_P)^4/a_{\mathrm{cl}}^5$, reproducing Afshordi–Magueijo ($T_{\mathrm{cl}} = 3.13 \times 10^{11}\text{ GeV}$ for SM $g_{*s}$) | **[DERIVED HERE — PROVED]** | `trackB_verify.py` §3–4 |
| **C.1** | [DERIVED HERE] For stationary $A_3$ with $dA_3=\boldsymbol\epsilon$, Cartan’s identity gives $d(\iota_\xi A_3)=-\iota_\xi\boldsymbol\epsilon$. A primitive of the positive volume derivative uses $-\iota_\xi A_3$ up to gauge and closed terms. [CONJECTURE] A common integrable generator across all five theories requires a boundary analysis. | **[DERIVED HERE]** | See the track note and ERRATA. |
| **C.2** | [ESTABLISHED] Jacobson–Visser (1812.01596 §3.3.3) give the causal-diamond first law with variable Λ. [DERIVED HERE] Track C independently reproduces the vacuum de Sitter geometric identity at finite radius. | **[DERIVED HERE]** | See the track note and ERRATA. |
| **D.1** | [DERIVED HERE] In expanding flat FRW with the stated exchange equations, $\dot\Lambda$ cancels from $\dot H$ and $\dot S_H$, leaving nondecreasing area entropy for NEC matter. Full generalized entropy and any hidden bath require a separate model. The ansatz $Q=3\gamma H\rho_m$ turns off as $\rho_m\to0$ at finite $H$. | **[DERIVED HERE]** | See the track note and ERRATA. |
| **D.2** | Calibrated DESI DR2 + CMB fit to $Q = 3\gamma_d H\rho_m$: all-epoch $\gamma_d = +0.00090 \pm 0.00037$ ($\Delta\chi^2 = -5.74$, raises $H_0 \to 69.3$, matching `2607.09750`), the restricted late-$z$ fit has $\Delta\mathrm{AIC}=+0.81$ and differs from the two-component late-time model in `2609.10574`; the $w_0w_a$ fit gives $\Delta\chi^2=-8.56$ | **[DERIVED HERE]** | `trackD_verify.py` §2 |
| **D.3** | [DERIVED HERE] For the DES-Dovekie central-value scenario, the synthetic Fisher calculation gives conditional Gaussian equivalents $3.49\sigma$ (DR3), $5.05\sigma$ (5-year DESI + SO + Rubin), $6.24\sigma$ (toy Euclid), and $8.23\sigma$ (combined, assuming independent probes after marginalization). [CONJECTURE] Actual survey reach and dates. | **[DERIVED HERE]** | See the track note and ERRATA. |

---

## What Changed From Phase 1 to Phase 2

1. **Classical foundations:** [DERIVED HERE] The classical map pushes the assumed measure $e^{-X}dX$ to $3\pi e^{3\pi/(G\Lambda)}d\Lambda/(G\Lambda^2)$; its mass at fixed positive infrared cutoff is finite even without a UV cutoff. [CONJECTURE] This is the physical sector weight.
2. **Two explicit corrections / refinements to Phase 1:**
   - [CONJECTURE] The variable-background theory realizes a direct integral with this physical sector weight. For a flat sector measure $d\Lambda$, an $e^{-S}$ weight cancels $e^S$ and gives a locally finite integral. For $dX\propto\Lambda^{-2}d\Lambda$, cancellation also needs an integrable prefactor, for example $\Lambda^p$ with $p>1$.
   - [DERIVED HERE] In expanding flat FRW with the stated exchange equations, $\dot\Lambda$ cancels from $\dot H$ and $\dot S_H$, leaving nondecreasing area entropy for NEC matter. Full generalized entropy and any hidden bath require a separate model. The ansatz $Q=3\gamma H\rho_m$ turns off as $\rho_m\to0$ at finite $H$.
3. **Local sequestering:** [ESTABLISHED] Kaloper et al. (1505.01492 Eq. (7)) use two four-forms with nonlinear couplings to a bare vacuum-energy variable and to $\kappa^2(x)$, which multiplies $R/2$ in the Jordan frame. Matter-loop cancellation assumes their flux and boundary conditions. The source sets graviton loops aside (footnote 1).
4. **Open questions:** The physical 4D observer algebra, sector weights, and initial state require further derivation.

---

## Recommended Phase 3 Research Fronts (For the Next Worker)

In order of scientific leverage:

1. **Full CMB Perturbation Likelihood for Unimodular Diffusion & Bi-Unimodular Sequestering:** Track D's $\gamma_d = +0.00090 \pm 0.00037$ ($\Delta\chi^2 = -5.74$) used DESI's compressed background CMB prior. Running a full Einstein–Boltzmann perturbation code (`CLASS` or `CAMB` modified for $\dot\rho_m + 3H(1+\gamma_d)\rho_m = 0$) against Planck PR4 + ACT DR6 + DESI DR2 + DES-Dovekie will test whether all-epoch unimodular diffusion survives full CMB lensing and ISW constraints.
2. **Scrambling & Heavy-Clock Corrections to the Unimodular Algebra:** Combine Theorem A.4's exact $+3\pi G m^2$ $O(G)$ entropy split with Cui & Kolchmeyer ([arXiv:2607.13665](https://arxiv.org/abs/2607.13665)) and Han & Hu ([arXiv:2610.14175](https://arxiv.org/abs/2610.14175)): does the global unimodular clock evade shockwave scrambling time-advances (since it has no localized stress-energy worldline sourcing a Dray–'t Hooft shockwave!), or does dressing matter operators to $\hat\tau$ still induce scrambling breakdown via matter-matter horizon scattering?
3. **Bi-unimodular local sequestering:** [ESTABLISHED] Kaloper et al. (1505.01492 Eq. (7)) use two four-forms with nonlinear couplings to a bare vacuum-energy variable and to $\kappa^2(x)$, which multiplies $R/2$ in the Jordan frame. Matter-loop cancellation assumes their flux and boundary conditions. The source sets graviton loops aside (footnote 1).
4. **Audit of Causal-Set Gauss–Bonnet Sign Mechanism (`2611.06102`):** Phase 1 and Phase 2 flagged Stylianos Tsilioukas's Nov 2026 preprint ([arXiv:2611.06102](https://arxiv.org/abs/2611.06102)) claiming that discrete Gauss–Bonnet topology change fixes the sign of $\Lambda$ in causal sets. Read and audit its full text and check whether its combinatorics yield a positive lower bound $\Lambda_{\min} > 0$ compatible with Theorem A.2.
5. **Reproducing All Computations:** Every script in Phase 1 and Phase 2 runs cleanly with `uv`:
   ```bash
   uv run --with numpy --with scipy --with sympy python3 "research_notes/Unimodular observer clock proofs/trackA_verify.py"
   uv run --with numpy --with scipy --with sympy python3 "research_notes/Unimodular observer clock proofs/trackB_verify.py"
   uv run --with numpy --with scipy --with sympy python3 "research_notes/Unimodular observer clock proofs/trackC_verify.py"
   uv run --with numpy --with scipy --with sympy python3 "research_notes/Unimodular observer clock proofs/trackD_verify.py"
   ```
