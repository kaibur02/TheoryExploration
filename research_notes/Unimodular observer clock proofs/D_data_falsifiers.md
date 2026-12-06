# Track D: FRW Area Entropy, DESI DR2 Background Fits, and Synthetic Fisher Scenarios

**Status:** Complete (2026-12-06). Symbolic and numerical verification: [`trackD_verify.py`](trackD_verify.py), printed log [`trackD_verify_output.txt`](trackD_verify_output.txt), machine-readable summary [`trackD_verify_results.json`](trackD_verify_results.json).  
**Conventions:** Calibrated directly to Phase 1's DESI DR2 BAO + CMB compressed prior pipeline (`bridge_calc.py` §D: $K_* = 1.00258$, $K_{\mathrm{drag}} = 0.97465$, reproducing $\Lambda$CDM $\chi^2 = 17.08$ and $w_0 w_a$CDM $\Delta\chi^2 = -8.56$). Epistemic labels: **[ESTABLISHED]**, **[DERIVED HERE]**, **[CONJECTURE]**.

---

## Executive Summary of Proved Results

[DERIVED HERE] In expanding flat FRW with the stated exchange equations, $\dot\Lambda$ cancels from $\dot H$ and $\dot S_H$, leaving nondecreasing area entropy for NEC matter. Full generalized entropy and any hidden bath require a separate model. The ansatz $Q=3\gamma H\rho_m$ turns off as $\rho_m\to0$ at finite $H$.

1. **Result D.1 (Area-Entropy Cancellation) [DERIVED HERE]:**
   $$\dot H = -4\pi G(\rho_m + p_m), \qquad \dot S_H = +\frac{8\pi^2(\rho_m + p_m)}{H^3} = \beta_H V_H \cdot 3H(\rho_m + p_m) \ge 0.$$
   - The static fixed-matter variation gives the sign of the area change; [DERIVED HERE] In expanding flat FRW with the stated exchange equations, $\dot\Lambda$ cancels from $\dot H$ and $\dot S_H$, leaving nondecreasing area entropy for NEC matter. Full generalized entropy and any hidden bath require a separate model. The ansatz $Q=3\gamma H\rho_m$ turns off as $\rho_m\to0$ at finite $H$.
   - The specific background exchange law supplies the shutoff condition.
2. **Result D.2 (Exact 1-Parameter Unimodular Diffusion Fit to DESI DR2 BAO + CMB Prior) [DERIVED HERE]:** For constant dimensionless coupling $Q_{\mathrm{diff}} = 3\gamma_d H \rho_m$, we derived the exact closed-form background solution (`trackD_verify.py` §1) and fit it directly to DESI DR2 BAO + CMB $(\theta_*, \omega_b, \omega_{bc})$ (`trackD_verify.py` §2):
   - **All-epoch diffusion** (evaluating $\omega_{bc}(z_*)$ self-consistently at recombination): $\gamma_d = +0.00090 \pm 0.00037$ ($2.4\sigma$), $\chi^2 = 11.34$ ($\Delta\chi^2 = -5.74$, $\Delta\mathrm{AIC} = -3.74$, $\Delta\mathrm{BIC} = -2.97$), raising $H_0$ from $68.54 \to 69.30\text{ km/s/Mpc}$. The positive sign ($\dot\Lambda > 0$, phantom-like $1 + w_{\mathrm{eff}} = -\dot\Lambda/(3H\Lambda) < 0$) relieves the low-$z$ BAO vs. recombination $\Omega_m$ mismatch — independently reproducing the $H_0$-pull found in [arXiv:2607.09750](https://arxiv.org/abs/2607.09750) (though full CMB perturbation likelihoods will tighten early-epoch $\gamma_d$).
   - **Late-time-only diffusion ($z < 3$):** $\gamma_{\mathrm{late}} = +0.0085 \pm 0.0078$, $\Delta\chi^2 = -1.19$, $\Delta\mathrm{AIC} = +0.81$, $\Delta\mathrm{BIC} = +1.58$ — disfavoured by AIC/BIC. The comparison with Gomez–Palma–Cruz is qualitative and uses different models and data.
   - **Why monotonic diffusion trails $w_0 w_a$CDM ($\Delta\chi^2 = -8.56$):** Monotonic $\gamma_d > 0$ only captures the $z > 0.5$ phantom leg ($\dot\Lambda > 0$) and cannot generate the $z < 0.5$ thawing leg ($w_0 > -1$, $\dot\Lambda < 0$).
3. **Result D.3 (Synthetic Survey Fisher Scenarios):**
   - [DERIVED HERE] For the DES-Dovekie central-value scenario, the synthetic Fisher calculation gives conditional Gaussian equivalents $3.49\sigma$ (DR3), $5.05\sigma$ (5-year DESI + SO + Rubin), $6.24\sigma$ (toy Euclid), and $8.23\sigma$ (combined, assuming independent probes after marginalization). [CONJECTURE] Actual survey reach and dates.
   - $|1+w_p|\ge0.060$ is the toy combined one-parameter pivot threshold. The two-parameter $5\sigma$ threshold is $\Delta\chi^2\ge28.74370$.

---

## 1. Resolution of Commitment 3: Static-Patch GSL vs. Dissipative Unimodular Gravity

In unimodular gravity, the trace-free Einstein equations $R_{\mu\nu} - \frac{1}{4}R g_{\mu\nu} = 8\pi G(T_{\mu\nu} - \frac{1}{4}T g_{\mu\nu})$ do not enforce $\nabla^\nu T_{\mu\nu} = 0$ by themselves **[ESTABLISHED]** ([Josset, Perez, Sudarsky, arXiv:1604.04183](https://arxiv.org/abs/1604.04183); [Pellecchia, Perez, Ribisi, arXiv:2607.03272](https://arxiv.org/abs/2607.03272)). Defining the diffusion current $J_\mu \equiv 8\pi G\,\nabla^\nu T_{\mu\nu}$ with integrability condition $dJ = 0$ yields:
$$R_{\mu\nu} - \frac{1}{2}R\,g_{\mu\nu} + \Lambda(x)\,g_{\mu\nu} = 8\pi G\,T_{\mu\nu}, \qquad \Lambda(x) = \Lambda_0 + \int_\ell J, \qquad \nabla_\mu\Lambda = 8\pi G\,\nabla^\nu T_{\mu\nu}.$$
In spatially flat FRW with perfect-fluid matter $(\rho_m, p_m)$ and diffusion rate $Q_{\mathrm{diff}}(t) \equiv \dot\Lambda/(8\pi G)$:
$$H^2 = \frac{8\pi G}{3}\rho_m + \frac{\Lambda}{3}, \qquad \dot\rho_m + 3H(\rho_m + p_m) = -Q_{\mathrm{diff}}, \qquad \frac{\dot\Lambda}{8\pi G} = +Q_{\mathrm{diff}}.$$

### Result D.1 (Horizon Area-Entropy Cancellation) [DERIVED HERE]

1. *(Exact cancellation in the apparent-horizon GSL):* Differentiating $H^2 = \frac{8\pi G}{3}\rho_m + \frac{\Lambda}{3}$ and substituting $\dot\rho_m + \frac{\dot\Lambda}{8\pi G} = -3H(\rho_m + p_m)$ cancels $Q_{\mathrm{diff}}$ identically (`trackD_verify.py` §1):
   $$\dot H = -4\pi G(\rho_m + p_m), \qquad \frac{dS_H}{dt} = -\frac{2\pi\dot H}{GH^3} = +\frac{8\pi^2(\rho_m + p_m)}{H^3} = \beta_H V_H\cdot 3H(\rho_m + p_m).$$
   Thus **$\dot S_H \ge 0$ holds for every NEC-satisfying matter sector ($\rho_m + p_m \ge 0$) regardless of the sign of $\dot\Lambda$**.
2. *(Why Commitment 3 is NOT refuted, and where it applies):* From Track B Theorem B.1, $\delta S_H = -\beta_H V_H(\delta\rho_m + \frac{\delta\Lambda}{8\pi G})$.
   - **Vacuum / fixed-matter $\Lambda$-transitions ($\delta\rho_m = 0$):** $\delta S_H = -\frac{\beta_H V_H}{8\pi G}\delta\Lambda \ge 0 \implies \delta\Lambda \le 0$. Commitment 3 holds **strictly** in empty de Sitter (e.g. Brown–Teitelboim membrane nucleation or pure vacuum $\Lambda$-relaxation).
   - **Matter-to-$\Lambda$ dissipative exchange ($\delta\rho_m^{\mathrm{diff}} = -\delta\Lambda/(8\pi G)$):** Instantaneously $\delta\rho_m^{\mathrm{diff}} + \delta\Lambda/(8\pi G) = 0$, so the apparent-horizon entropy suffers **zero** reduction when matter energy converts into $\Lambda$!
3. **Local entropy balance [CONJECTURE]:** A hidden-sector bath is a possible mechanism. This calculation tracks area entropy.


4. *(Asymptotic de Sitter restoration and phantom equation of state):* Defining the effective dark energy equation of state via $\dot\rho_\Lambda + 3H(1 + w_{\mathrm{eff}})\rho_\Lambda = 0$ gives (`trackD_verify.py` §1):
   $$1 + w_{\mathrm{eff}} = -\frac{\dot\Lambda}{3H\Lambda} = -\frac{8\pi G\,Q_{\mathrm{diff}}}{3H\Lambda}.$$
For $H>0$ and $\Lambda>0$, positive transfer to vacuum gives $w_{\rm eff}<-1$ in this continuity-equation definition, which is singular at $\Lambda=0$. [DERIVED HERE] In expanding flat FRW with the stated exchange equations, $\dot\Lambda$ cancels from $\dot H$ and $\dot S_H$, leaving nondecreasing area entropy for NEC matter. Full generalized entropy and any hidden bath require a separate model. The ansatz $Q=3\gamma H\rho_m$ turns off as $\rho_m\to0$ at finite $H$.

[DERIVED HERE] In expanding flat FRW with the stated exchange equations, $\dot\Lambda$ cancels from $\dot H$ and $\dot S_H$, leaving nondecreasing area entropy for NEC matter. Full generalized entropy and any hidden bath require a separate model. The ansatz $Q=3\gamma H\rho_m$ turns off as $\rho_m\to0$ at finite $H$.

---

## 2. Exact 1-Parameter Unimodular Diffusion Fit to DESI DR2 + CMB Prior

To test unimodular diffusion quantitatively in the exact same calibrated background pipeline as Phase 1 (`bridge_calc.py` §D), consider constant dimensionless diffusion coupling $Q_{\mathrm{diff}} = 3\gamma_d H \rho_m$ ($\gamma_d > 0$: matter $\to \Lambda$, $\dot\Lambda > 0$; $\gamma_d < 0$: $\Lambda \to$ matter, $\dot\Lambda < 0$). Solving $\dot\rho_m + 3H(1+\gamma_d)\rho_m = 0$ and $\dot\rho_\Lambda = +3\gamma_d H\rho_m$ gives the **exact analytic background** (`trackD_verify.py` §1, residual $= 0$):
$$\rho_m(a) = \rho_{m0}\,a^{-3(1+\gamma_d)}, \qquad \rho_\Lambda(a) = \rho_{\Lambda 0} + \frac{\gamma_d}{1+\gamma_d}\rho_{m0}\left(1 - a^{-3(1+\gamma_d)}\right),$$
$$H^2(a) = H_{100}^2\left[\omega_r a^{-4} + \frac{\omega_{m0}}{1+\gamma_d}\,a^{-3(1+\gamma_d)} + \omega_{\Lambda 0} + \frac{\gamma_d}{1+\gamma_d}\omega_{m0}\right].$$
We fit two variants to DESI DR2's 13 BAO measurements + the 3-parameter CMB compressed prior $(\theta_*, \omega_b, \omega_{bc})$ ($N = 16$ data points), self-consistently evaluating the CMB prior's $\omega_{bc}(z_*)$ at recombination $z_*$ (`trackD_verify.py` §2):

| Model | Free params ($k$) | Best-fit parameters | $\chi^2$ | $\Delta\chi^2$ vs $\Lambda$CDM | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ |
|---|---:|---|---:|---:|---:|---:|
| **$\Lambda$CDM / UOC** | 3 | $h = 0.6854$, $\omega_{bc} = 0.13946$ | $17.08$ | $0$ | $0$ | $0$ |
| **$w_0 w_a$CDM** | 5 | $h = 0.6371$, $w_0 = -0.442$, $w_a = -1.627$ | $8.53$ | $-8.56$ | $-4.56$ | $-3.01$ |
| **UG-diffusion (all $z$)** | 4 | $h = 0.6930$, $\gamma_d = +0.00090 \pm 0.00037$ | $11.34$ | $-5.74$ | $-3.74$ | $-2.97$ |
| **UG-diffusion (late $z < 3$)** | 4 | $h = 0.6918$, $\gamma_{\mathrm{late}} = +0.0085 \pm 0.0078$ | $15.89$ | $-1.19$ | $+0.81$ | $+1.58$ |

**Interpretation and cross-check against 2026 literature:**
1. **Late-time diffusion:** The one-coupling compressed-CMB fit gives ΔAIC = +0.81 and ΔBIC = +1.58. Gomez–Palma–Cruz use three extra diffusion parameters with other data combinations and also report positive BIC changes. The agreement is qualitative.
2. **All-epoch diffusion** prefers a tiny **positive** coupling $\gamma_d = +0.00090 \pm 0.00037$ ($2.4\sigma$, $\Delta\chi^2 = -5.74$) that raises $H_0$ from $68.54 \to 69.30\text{ km/s/Mpc}$ by making $\omega_{bc}(z_*) \approx 1.019\,\omega_{m0}$ (+1.9% higher matter density at recombination than today!). This independently reproduces the exact physical mechanism noted by [Chavarría et al. (arXiv:2607.09750)](https://arxiv.org/abs/2607.09750) (*"slightly higher values of $H_0$ favor a time-increasing effective cosmological constant"*).
3. **Important caveat:** Because our fit uses the compressed background CMB prior rather than full Planck $C_\ell$ perturbations (where non-standard matter dilution alters the late ISW effect, CMB lensing amplitude, and acoustic peak ratios), $\Delta\chi^2 = -5.74$ is a result for this background objective for all-epoch diffusion. Furthermore, even at the background level, monotonic diffusion trails $w_0 w_a$CDM by $\Delta\chi^2 = 2.82$ because DESI DR2's full signal favors a **phantom crossing** ($w < -1$ at $z > 0.5$ switching to $w > -1$ at $z < 0.5$), which no single-sign diffusion law can mimic.

---

## 3. Conditional Fisher Significances for Synthetic Survey Scenarios

The test compares $(w_0,w_a)=(-1,0)$ to input CPL scenarios. Its assumptions include rescaled BAO errors, a $1/0.7^2$ multiplication of the entire CMB inverse covariance for the SO scenario, synthetic SN errors of 0.015/0.012/0.008 mag, and a toy Euclid ellipse with FoM 400, pivot 0.35 and $\sigma(w_a)=0.11$. The combined case adds marginalized Fisher matrices assuming independence. Euclid CLOE (2510.09153 §5) supports the overall FoM scale for its full primary-probe combination.

- **S1 (DESI DR2 + CMB central):** $(w_0, w_a) = (-0.42, -1.75)$ ([arXiv:2503.14738](https://arxiv.org/abs/2503.14738)).
- **S2 (DES-Dovekie recalibrated SNe + DESI + CMB):** $(w_0, w_a) = (-0.803, -0.72)$ ([Popovic et al., arXiv:2511.07517](https://arxiv.org/abs/2511.07517)).
- **S3 (Modest thawing / 20% diffusion):** $(w_0, w_a) = (-0.88, -0.35)$.

| Survey Combination | $\sigma_{w_0}$ | $\sigma_{w_a}$ | $z_p$ | $\sigma_{w_p}$ | $\mathrm{FoM}$ | S1 ($N\sigma$) | S2 ($N\sigma$) | S3 ($N\sigma$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DESI DR2 + CMB (baseline) | $0.169$ | $0.447$ | $0.58$ | $0.0387$ | $57.8$ | $3.85\sigma$ | $1.89\sigma$ | $0.36\sigma$ |
| DESI DR2 + CMB + Dovekie-like SNe | $0.062$ | $0.223$ | $0.34$ | $0.0238$ | $188.2$ | $9.33\sigma$ | $2.82\sigma$ | $1.51\sigma$ |
| **DESI DR3 + CMB + SNe** | $0.051$ | $0.191$ | $0.33$ | $0.0197$ | $266.1$ | $11.67\sigma$ | **$3.49\sigma$** | $2.03\sigma$ |
| **DESI 5-yr + SO CMB + Rubin SNe** | $0.036$ | $0.142$ | $0.31$ | $0.0140$ | $505.1$ | $16.88\sigma$ | **$5.05\sigma$** | $3.19\sigma$ |
| **Euclid CLOE primary (`2510.09153`)** | $0.036$ | $0.110$ | $0.35$ | $0.0227$ | $400.0$ | $16.67\sigma$ | **$6.24\sigma$** | $2.99\sigma$ |
| **Euclid + DESI 5-yr + SO + Rubin** | $0.024$ | $0.087$ | $0.32$ | $0.0119$ | $969.2$ | $23.84\sigma$ | **$8.23\sigma$** | **$4.61\sigma$** |

The stated σ values are conditional Gaussian equivalents for these inputs. S1 and S2 use literature central values, and S3 is illustrative.

### Interpretation of the synthetic scenarios

1. [DERIVED HERE] For the DES-Dovekie central-value scenario, the synthetic Fisher calculation gives conditional Gaussian equivalents $3.49\sigma$ (DR3), $5.05\sigma$ (5-year DESI + SO + Rubin), $6.24\sigma$ (toy Euclid), and $8.23\sigma$ (combined, assuming independent probes after marginalization). [CONJECTURE] Actual survey reach and dates.
2. Dated survey reach requires sourced precision, covariance and shared-nuisance assumptions.
3. **Discriminating UOC vs. Unimodular Diffusion:** Even if evolving dark energy is detected at $5\sigma$, measuring the *sign* of $\dot\Lambda$ across $0 < z < 2$ sharply discriminates models:
   - Pure UOC predicts $\dot\Lambda = 0$ ($w = -1$ everywhere).
   - Pure Ohmic dissipation (`2607.03272`) predicts $\dot\Lambda > 0$ ($w < -1$, phantom) monotonically, with $\gamma_d > 0$ raising $H_0$.
   - Pure vacuum $\Lambda$-decay (Commitment 3 without matter dissipation) predicts $\dot\Lambda < 0$ ($w > -1$, thawing) monotonically.
   - A confirmed **phantom crossing** ($w < -1$ at $z > 0.5$ to $w > -1$ at $z < 0.5$) would falsify **all three** (pure UOC, pure Ohmic dissipation, and single-sign vacuum decay), pointing instead to a multi-field / non-minimal dark energy sector or modified gravity.
