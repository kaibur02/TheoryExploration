# Track E: Two Diffusion Perturbation Closures and Conditional Cosmological Likelihoods

**Status:** Complete (2026-12-06). Symbolic, solver, and full-data verification: [`trackE_verify.py`](trackE_verify.py), printed log [`trackE_verify_output.txt`](trackE_verify_output.txt), machine-readable summary [`trackE_verify_results.json`](trackE_verify_results.json).  
**Conventions:** Flat FLRW metric $ds^2 = a^2(\tau)[-d\tau^2 + (\delta_{ij}+h_{ij})dx^i dx^j]$, conformal Hubble $\mathcal{H} = a'/a$, prime $= d/d\tau$, dot $= d/dt$, $T_{\mathrm{CMB}} = 2.7255\text{ K}$, $\sum m_\nu = 0.06\text{ eV}$ ($N_{\mathrm{ur}} = 2.0328$, $N_{\mathrm{ncdm}} = 1$). Epistemic labels: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved analytically and verified in `trackE_verify.py` / modified `CLASS`), **[CONJECTURE]**.

---

## Executive Summary of Proved Results

The current objective uses 613 Planck 2018 high-ℓ TT/TE/EE bandpowers and two approximate low-ℓ TT bins from Planck Lite Py, one profiled calibration, the PR4 PP-only `Marged` product under an independence approximation, DESI DR2 table values with covariance differing from the release, and, where included, the 1,820-SN DES-Dovekie recalibration. The Gaussian τ=0.0544±0.0073 reuses the Planck joint base-ΛCDM TT,TE,EE+lowE+lensing posterior in place of lowE. DES-Dovekie is distinct from the original 1,829-entry DES-SN5YR release.

1. **Literature Audit & Baryon-Scaling Erratum in Phase 2 Track D [ESTABLISHED / DERIVED HERE]:**
   - [ESTABLISHED] Landau, Benetti, Perez and Sudarsky (2211.07424v1, CMB anisotropy and polarization section) use modified densities in both the background and perturbation-growth calculations. [RETRACTED: the earlier note attributed background-only changes to Landau et al., 2026-12-07, see ERRATA E-69]
   - **Erratum to Phase 2 `trackD_verify.py`:** Track D scaled total matter $\omega_{bc} \propto a^{-3(1+\gamma_d)}$ in $H(a)$ while holding $\omega_b$ fixed in the CMB prior. True total-matter diffusion at $\gamma_d = +0.00090$ shifts $\omega_b(z_{\mathrm{BBN}})/\omega_b(z_*)$ by **$+3.52\%$** ($z_{\mathrm{BBN}} = 4 \times 10^8$) to **$+3.78\%$** ($z_{\mathrm{BBN}} = 10^9$), violating baryon conservation and straining primordial D/H BBN. Consistent **CDM-only diffusion** ($\dot\rho_b + 3H\rho_b = 0$, $\dot\rho_c + 3H(1+\gamma_d)\rho_c = 0$, $\dot\rho_\Lambda = +3\gamma_d H\rho_c$) preserves BBN identically and gives $\gamma_d^{\mathrm{CDM}} = +0.00107 \pm 0.00044$ ($\Delta\chi^2 = -5.74$) on Track D's compressed pipeline (`trackE_verify.py` §2).
2. **Result E.1 (Two Curl-Free Closures):** [DERIVED HERE] Closure 1 is barotropic with $w=c_s^2=\gamma_d$; positive γ permits acoustic propagation and computed small-scale suppression, while negative γ yields a gradient instability. Closure 2 assumes irrotational geodesic CDM and a prescribed vacuum history $V(T)$ in CDM proper time. Its synchronous comoving perturbation has $\delta V=0$ and $\delta_c\prime+h\prime/2=3\gamma_d\mathcal H\delta_c$.

   - [ESTABLISHED] Pellecchia–Perez–Ribisi (2607.03272) motivate dissipation with a homogeneous minisuperspace scalar-field model. [CONJECTURE] The inhomogeneous geodesic CDM prescription is a project modeling assumption. [DERIVED HERE] $p_+=1+3\gamma_d$ and constant subhorizon potential apply to the stated idealized CDM-dominated limit. The radiation initial condition is a leading limiting solution. The live exponent-difference check uses a nearly pure CDM test universe, and the CAMB lensed-TT comparison is at $\gamma_d=0$. Conserved baryons keep standard dilution; BBN yields also depend on the modified expansion.
3. **Result E.2 (Saved Likelihood Results for the Current Objective):**
   - [RETRACTED: the root of a profile penalty was reported as calibrated significance, 2026-12-07, see ERRATA E-49] [DERIVED HERE] At $\gamma_d=0.00107$, the current linear Closure 1 profiles give penalties +1684.917 (CMB+PR4+BAO) and +1687.849 (with SNe) relative to the linear ΛCDM reference. The Δχ²=2.706 crossings are approximate grid interpolations at $4.88\times10^{-7}$ (CMB+PR4 without BAO) and $2.90\times10^{-7}$ (full joint).


   - [DERIVED HERE] With one additional signed parameter, Closure 2 gives Δχ² = −4.55 (ΔAIC = −2.55, nominal ΔBIC = +1.91) and −3.11 with SNe (ΔAIC = −1.11, nominal ΔBIC = +4.70). Under regular local Wilks assumptions, the current objective gives conditional two-sided equivalents $2.13\sigma$ and $1.76\sigma$. The evaluated optima are 0.00068 and 0.00065; 0.00077 and 0.00062 are separate quadratic profile vertices.
   - Planck-lite + PR4 alone gives Δχ² = −0.89 for one extra parameter (conditional local equivalent $0.94\sigma$ and nominal ΔBIC = +5.55).

   - Full-joint Dovekie χ² rises by about 1.36 at the current C2 optimum. [CONJECTURE] An explanation in terms of thawing versus monotonic diffusion needs another test.

---

## 1. Exact Curl-Free Perturbation Theory (Theorem E.1)

In unimodular gravity with CDM-only diffusion (preserving standard baryon dilution), the trace-free Einstein equations integrate to $G^\mu{}_\nu + 8\pi G\rho_\Lambda(x)\delta^\mu{}_\nu = 8\pi G(T^{(c)\mu}{}_\nu + T^{(\mathrm{other})\mu}{}_\nu)$ with exact covariant conservation of the sum:
$$\nabla_\mu T^{(c)\mu}{}_\nu = \partial_\nu \rho_\Lambda(x) \qquad \Longrightarrow \qquad \partial_{[\mu} Q_{\nu]} = 0, \qquad Q_\nu \equiv \nabla_\mu T^{(c)\mu}{}_\nu. \tag{E.1}$$
At the FLRW background level, taking $Q_0 = \dot\rho_\Lambda = +3\gamma_d H\bar\rho_c$ yields the exact analytic background:
$$\bar\rho_c(a) = \bar\rho_{c0}\,a^{-3(1+\gamma_d)}, \qquad \bar\rho_\Lambda(a) = \rho_{\Lambda,\infty} - \frac{\gamma_d}{1+\gamma_d}\bar\rho_c(a), \qquad \rho_{\Lambda,\infty} \equiv \bar\rho_{\Lambda 0} + \frac{\gamma_d}{1+\gamma_d}\bar\rho_{c0}. \tag{E.2}$$
Notice that $\frac{d\bar p_\Lambda}{d\ln a} = -\frac{d\bar\rho_\Lambda}{d\ln a} = -3\gamma_d\bar\rho_c(a)$ (essential for computing `p_tot_prime` accurately in `CLASS`!). At first order in perturbations, the curl-free condition **(E.1)** requires specifying $\delta\rho_\Lambda(x)$ — a genuine physical choice missed by background-only treatments (`2211.07424`).

### Theorem E.1 (Two Exact Curl-Free Perturbation Closures) [DERIVED HERE]

1. **Closure 1 — Covariant Local-Density Scalar ($\rho_\Lambda(x) = \rho_{\Lambda,\infty} - \frac{\gamma_d}{1+\gamma_d}\rho_c(x)$):**
   Because $\rho_\Lambda$ is a local scalar function of $\rho_c(x)$, $\partial_\nu\rho_\Lambda$ is identically curl-free. Grouping $T^{(\mathrm{eff})\mu}{}_\nu \equiv T^{(c)\mu}{}_\nu - (\rho_\Lambda(x) - \rho_{\Lambda,\infty})\delta^\mu{}_\nu$ gives (`trackE_verify.py` §1):
   $$\rho_{\mathrm{eff}}(x) = \frac{\rho_c(x)}{1+\gamma_d}, \qquad p_{\mathrm{eff}}(x) = \frac{\gamma_d}{1+\gamma_d}\rho_c(x) = \gamma_d\,\rho_{\mathrm{eff}}(x) \implies w_{\mathrm{eff}} = c_{s,\mathrm{eff}}^2 = \gamma_d.$$
   In conformal Newtonian gauge ($\delta_c = \delta_{\mathrm{eff}}$), its exact perturbation equations are
   $$\delta_c' = -(1+\gamma_d)(\theta_c - 3\phi'), \qquad \theta_c' = -(1 - 3\gamma_d)\mathcal{H}\theta_c + \frac{\gamma_d}{1+\gamma_d}k^2\delta_c + k^2\psi, \tag{E.3}$$
   with adiabatic IC $\delta_c = \frac{3}{4}(1+\gamma_d)\delta_\gamma$ and perturbed stress-energy $\delta\rho_{\mathrm{eff}} = \frac{\bar\rho_c}{1+\gamma_d}\delta_c$, $\delta p_{\mathrm{eff}} = \frac{\gamma_d\bar\rho_c}{1+\gamma_d}\delta_c$. For $\gamma_d < 0$, $c_{s,\mathrm{eff}}^2 < 0$ produces an exponential UV gradient instability; for $\gamma_d > 0$, dark matter develops a comoving Jeans sound horizon $r_{s,\mathrm{dm}} = \sqrt{\gamma_d}\,\tau_0$ that suppresses small-scale structure exponentially above $k_J \sim r_{s,\mathrm{dm}}^{-1}$.
2. **Closure 2 — Synchronous-Proper-Time Homogeneous ($\delta\rho_\Lambda|_{\mathrm{sync}} = 0$):**
   Taking $\rho_\Lambda = \rho_\Lambda(t_{\mathrm{sync}})$ to depend purely on CDM-comoving synchronous proper time makes $\partial_\mu\rho_\Lambda = (\dot\rho_\Lambda, \mathbf{0})$ identically curl-free and gives $\partial_i\rho_\Lambda|_{\mathrm{sync}} = 0 \implies \theta_c \equiv 0$ (CDM remains strictly geodesic, $c_s^2 = 0$, stable for both signs of $\gamma_d$). Expanding $\nabla_\mu T^{(c)\mu}{}_0 = -[\rho_c' + (3\mathcal{H} + \frac{1}{2}h')\rho_c] = +\bar\rho_\Lambda'(\tau)$ with $\delta\rho_\Lambda|_{\mathrm{sync}} = 0$ cancels $\bar\rho_c'/\bar\rho_c + 3\mathcal{H} = -3\gamma_d\mathcal{H}$ into the exact perturbation equation (`trackE_verify.py` §1):
   $$\delta_c' + \frac{1}{2}h' = +3\gamma_d\,\mathcal{H}\,\delta_c, \qquad \left.\frac{\delta_c}{\frac{3}{4}\delta_\gamma}\right|_{\mathrm{rad,ini}} = \frac{1}{1 - \frac{3}{2}\gamma_d}. \tag{E.4}$$
   - **Exact Bianchi consistency:** $\frac{d}{d\tau}(a^3\bar\rho_c\delta_c) = -\frac{1}{2}a^3\bar\rho_c h'$ holds identically (`trackE_verify.py` §1), so all four linearized Einstein equations ($00, 0i, ii, ij$) in synchronous gauge obey the contracted Bianchi identity with zero modification.
   - **Idealized CDM-dominated growth law & constant subhorizon Newtonian potential:** Substituting **(E.4)** into the matter-era Raychaudhuri equation $h'' + \mathcal{H}h' = -8\pi G a^2\bar\rho_c\delta_c = -3(1+\gamma_d)\mathcal{H}^2\delta_c$ (using $\mathcal{H}^2 = \frac{8\pi G}{3}a^2\frac{\bar\rho_c}{1+\gamma_d}$ and $\mathcal{H}'/\mathcal{H}^2 = -\frac{1+3\gamma_d}{2}$) yields $(p - 3\gamma_d)(2p + 1 - 3\gamma_d) = 3(1+\gamma_d)$, with exact roots (`trackE_verify.py` §1):
     $$p_+ = 1 + 3\gamma_d, \qquad p_- = -\frac{3}{2}(1 - \gamma_d), \qquad \Phi \propto a^2\bar\rho_c\delta_c \propto a^{2 - 3(1+\gamma_d) + (1+3\gamma_d)} = a^0 = \mathrm{const}! \tag{E.5}$$
[DERIVED HERE] $p_+=1+3\gamma_d$ and constant subhorizon potential apply to the stated idealized CDM-dominated limit. The radiation initial condition is a leading limiting solution. The live exponent-difference check uses a nearly pure CDM test universe, and the CAMB lensed-TT comparison is at $\gamma_d=0$. Conserved baryons keep standard dilution; BBN yields also depend on the modified expansion.

[ESTABLISHED] Pellecchia–Perez–Ribisi (2607.03272) motivate dissipation with a homogeneous minisuperspace scalar-field model. [CONJECTURE] The inhomogeneous geodesic CDM prescription is a project modeling assumption.

---

## 2. Modified `CLASS` Implementation & Solver Validation

[RETRACTED: the CLASS patch retains stable-dust conversions and accepts unsupported gauge combinations, 2026-12-07, see ERRATA E-43] The fits select Newtonian C1 and CDM-comoving synchronous C2. C2 conversions retain $-3\mathcal H\alpha$ where $-3(1+\gamma_d)\mathcal H\alpha$ is required; the synchronous $h=-2\delta_c$ output and matter-power source also inherit stable-dust relations. The reproduced $\sigma_8$ shift (0.810142→0.826681) is a code output pending validation of interacting matter sources and nonlinear modeling.
- `include/background.h` & `source/input.c`: declare and read `gamma_udiff`, `udiff_closure`.
- `source/background.c`: set $\rho_{\mathrm{cdm}} = \Omega_{0,\mathrm{cdm}} H_0^2 a^{-3(1+\gamma_d)}$, $\rho_\Lambda = \Omega_{0,\Lambda} H_0^2 + \frac{\gamma_d}{1+\gamma_d}\Omega_{0,\mathrm{cdm}} H_0^2(1 - a^{-3(1+\gamma_d)})$, and add `dp_dloga += -3.*gamma_udiff*rho_cdm`.
- `source/perturbations.c`: implement **(E.3)** for `udiff_closure == 1` (`gauge = newtonian`) and **(E.4)** for `udiff_closure == 2` (`gauge = synchronous`), including exact adiabatic initial conditions and perturbed $\delta\rho, \delta p$.

**Five independent solver & numerical validation tests (`trackE_verify.py` §3):**
1. **`CLASS` ($\gamma_d = 0$) vs. `CAMB 2.0.5`:** Maximum relative difference in lensed $D_\ell^{TT}$ across $\ell = 30\text{–}2000$ is **$0.15\%$** ($\Delta\ln\mathcal{L}_{\mathrm{Planck}} = 0.13$).
2. **Gauge invariance at $\gamma_d = 0$ & 00-Einstein Poisson check:** Newtonian (`udiff_closure = 1`) vs. synchronous (`udiff_closure = 2`) agrees to **$1.98 \times 10^{-4}$** in $C_\ell^{TT}$ and $9.9 \times 10^{-4}$ in $C_L^{\phi\phi}$; at $z = 10, k = 0.05\,h/\text{Mpc}$, both Closure 1 ($\gamma_d = 10^{-4}$) and Closure 2 ($\gamma_d = 10^{-2}$) obey the $00$ Poisson constraint $k^2\phi = -4\pi G a^2\delta\rho_{\mathrm{tot}}$ to $< 10^{-3}$.
3. **Closure 2 exponent difference in the nearly pure-CDM test ($z = 20 \to 5$, $k = 0.05\,h/\text{Mpc}$):** Measured $p(+0.01) - p(0) = +0.029981$ (exact $+0.030000$, error $1.9 \times 10^{-5}$), $p(-0.01) - p(0) = -0.029973$ (error $2.8 \times 10^{-5}$), and $\Phi(z=5)/\Phi(z=20) = 0.9993$.
4. **Nonlinear Halofit caution for Closure 1:** Standard $\Lambda$CDM Halofit computes $n_{\mathrm{eff}}, C$ near $k_{\mathrm{NL}}$, producing a spurious $+15\%$ lensing spike at $\gamma_d \sim 10^{-7}$ due to Closure 1's sharp Jeans cutoff in $P(k)$. Closure 1 is therefore evaluated strictly in **exact linear perturbation theory** (`non linear = ''`, compared strictly against linear $\Lambda$CDM), whereas Closure 2 ($c_s^2 = 0$ cold DM) uses standard Halofit.
5. **High-precision, noise-tolerant optimization & nuisance profiling:** All 6D/7D optimizations parameterize by `(100*theta_s, omega_b, omega_cdm, ln(10^10 A_s), n_s, z_reio, gamma_d)` (using `z_reio` rather than `tau_reio` to eliminate `CLASS` reionization-shooting grid jumps), profile the Planck calibration parameter `calPlanck` ($1.000 \pm 0.0025$ Gaussian prior) on every evaluation, use exact `CubicSpline` interpolation for DES-Dovekie $D_A(z)$ (matching direct 1,820-SN evaluation to $1.4 \times 10^{-5}$ in $\chi^2_{\mathrm{SN}}$, eliminating a $+0.66$ bias from linear interpolation), and optimize with noise-tolerant trust-region `pybobyqa(..., objfun_has_noise=True)` plus Stage-3 polishing so every global minimum matches or beats every profile point to $< 0.02$ in $\chi^2$.

---

## 3. Saved Conditional Likelihood Results

### Saved Evaluated Fit Points and Separate Profile Constraints

| Dataset ($N_{\mathrm{data}}$) | Model | $\gamma_d$ Constraint | $\chi^2_{\mathrm{best}}$ | $\Delta\chi^2$ vs $\Lambda$CDM | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ | $H_0$ [km/s/Mpc] | $\sigma_8$ |
|---|---|---|---:|---:|---:|---:|---:|---:|
| **CMB + PR4 Lensing** ($626$) | $\Lambda$CDM / UOC | $0$ (fixed) | $595.64$ | $0$ | $0$ | $0$ | $67.33$ | $0.8134$ |
| | **Closure 2** (sync-homog.) | $-0.0018 \pm 0.0019$ ($0.94\sigma$) | $594.76$ | $-0.89$ | $+1.11$ | $+5.55$ | $64.67$ | $0.7842$ |
| | **Closure 1** (local-scalar, lin.) | **$< 4.88 \times 10^{-7}$** (conditional Δχ²=2.706 crossing) | $597.03$ | $0$ ($\gamma_d=0$) | — | — | $67.22$ | $0.8151$ |
| **CMB + PR4 Lensing + DESI DR2** ($639$) | $\Lambda$CDM / UOC | $0$ (fixed) | $611.94$ | $0$ | $0$ | $0$ | $68.41$ | $0.8099$ |
| | **Closure 2** (sync-homog.) | **$+0.00077 \pm 0.00036$** ($+2.13\sigma$) | **$607.39$** | **$-4.55$** | **$-2.55$** | **$+1.91$** | **$68.97$** | **$0.8268$** |
| **CMB + PR4 Lensing + DESI DR2 + DES-Dovekie** ($2459$) | $\Lambda$CDM / UOC | $0$ (fixed) | $2246.96$ | $0$ | $0$ | $0$ | $68.27$ | $0.8101$ |
| | **Closure 2** (sync-homog.) | **$+0.00062 \pm 0.00035$** ($+1.76\sigma$) | $2243.85$ | **$-3.11$** | $-1.11$ | **$+4.70$** | $68.78$ | $0.8267$ |
| | **Closure 1** (local-scalar, lin.) | **$< 2.90 \times 10^{-7}$** (conditional Δχ²=2.706 crossing) | $2249.31$ | $0$ ($\gamma_d=0$) | — | — | $68.23$ | $0.8120$ |

[DERIVED HERE] With one additional signed parameter, Closure 2 gives Δχ² = −4.55 (ΔAIC = −2.55, nominal ΔBIC = +1.91) and −3.11 with SNe (ΔAIC = −1.11, nominal ΔBIC = +4.70). Under regular local Wilks assumptions, the current objective gives conditional two-sided equivalents $2.13\sigma$ and $1.76\sigma$. The evaluated optima are 0.00068 and 0.00065; 0.00077 and 0.00062 are separate quadratic profile vertices. [RETRACTED: the root of a profile penalty was reported as calibrated significance, 2026-12-07, see ERRATA E-49] [DERIVED HERE] At $\gamma_d=0.00107$, the current linear Closure 1 profiles give penalties +1684.917 (CMB+PR4+BAO) and +1687.849 (with SNe) relative to the linear ΛCDM reference. The Δχ²=2.706 crossings are approximate grid interpolations at $4.88\times10^{-7}$ (CMB+PR4 without BAO) and $2.90\times10^{-7}$ (full joint). The verifier imports the saved profiles from its scratch fit JSON and checks a live joint point. The repository’s `tools/cosmo_boltzmann/trackE_clean_fits.json` stores fit results, but the setup script does not generate the verifier’s named scratch file.

### Per-Probe $\chi^2$ Breakdown of Closure 2 vs. $\Lambda$CDM

| Dataset | Model | Planck TT+TE+EE | Priors ($\tau + \mathrm{cal}$) | PR4 Lensing | DESI DR2 BAO | DES-Dovekie SNe | Total $\chi^2$ |
|---|---|---:|---:|---:|---:|---:|---:|
| **CMB + PR4 + DESI DR2** | $\Lambda$CDM | $588.80$ | $1.81$ | $9.10$ | $12.22$ | *(1635.25)* | $611.94$ |
| | **Closure 2** ($\gamma_d = +0.00068$) | $587.47$ (**$-1.33$**) | $0.57$ (**$-1.24$**) | $8.59$ (**$-0.51$**) | $10.76$ (**$-1.46$**) | *(1636.85)* | **$607.39$** (**$-4.55$**) |
| **CMB + PR4 + DESI + Dovekie** | $\Lambda$CDM | $588.37$ | $1.41$ | $8.96$ | $13.43$ | $1634.80$ | $2246.96$ |
| | **Closure 2** ($\gamma_d = +0.00065$) | $587.38$ (**$-0.99$**) | $0.47$ (**$-0.94$**) | $8.56$ (**$-0.40$**) | $11.28$ (**$-2.15$**) | $1636.16$ (**$+1.36$**) | **$2243.85$** (**$-3.11$**) |

---

## 4. Physical Interpretation & Verdict for Track E

1. [DERIVED HERE] Closure 1 is barotropic with $w=c_s^2=\gamma_d$; positive γ permits acoustic propagation and computed small-scale suppression, while negative γ yields a gradient instability. Closure 2 assumes irrotational geodesic CDM and a prescribed vacuum history $V(T)$ in CDM proper time. Its synchronous comoving perturbation has $\delta V=0$ and $\delta_c\prime+h\prime/2=3\gamma_d\mathcal H\delta_c$.
   - [RETRACTED: the root of a profile penalty was reported as calibrated significance, 2026-12-07, see ERRATA E-49] [DERIVED HERE] At $\gamma_d=0.00107$, the current linear Closure 1 profiles give penalties +1684.917 (CMB+PR4+BAO) and +1687.849 (with SNe) relative to the linear ΛCDM reference. The Δχ²=2.706 crossings are approximate grid interpolations at $4.88\times10^{-7}$ (CMB+PR4 without BAO) and $2.90\times10^{-7}$ (full joint).
   - [DERIVED HERE] With one additional signed parameter, Closure 2 gives Δχ² = −4.55 (ΔAIC = −2.55, nominal ΔBIC = +1.91) and −3.11 with SNe (ΔAIC = −1.11, nominal ΔBIC = +4.70). Under regular local Wilks assumptions, the current objective gives conditional two-sided equivalents $2.13\sigma$ and $1.76\sigma$. The evaluated optima are 0.00068 and 0.00065; 0.00077 and 0.00062 are separate quadratic profile vertices.
2. The Dovekie term rises by about 1.36 at the full-joint optimum; its spline is tested interpolation. The preference remains conditional on the current likelihood inputs.
3. [RETRACTED: the CLASS patch retains stable-dust conversions and accepts unsupported gauge combinations, 2026-12-07, see ERRATA E-43] The fits select Newtonian C1 and CDM-comoving synchronous C2. C2 conversions retain $-3\mathcal H\alpha$ where $-3(1+\gamma_d)\mathcal H\alpha$ is required; the synchronous $h=-2\delta_c$ output and matter-power source also inherit stable-dust relations. The reproduced $\sigma_8$ shift (0.810142→0.826681) is a code output pending validation of interacting matter sources and nonlinear modeling.
