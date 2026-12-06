# Track E: Full CMB Perturbation Likelihood for Unimodular Diffusion — Exact Curl-Free Closures, Modified-CLASS Boltzmann Fits, and the Closure Dichotomy

**Status:** Complete (2026-12-06). Symbolic, solver, and full-data verification: [`trackE_verify.py`](trackE_verify.py), printed log [`trackE_verify_output.txt`](trackE_verify_output.txt), machine-readable summary [`trackE_verify_results.json`](trackE_verify_results.json).  
**Conventions:** Flat FLRW metric $ds^2 = a^2(\tau)[-d\tau^2 + (\delta_{ij}+h_{ij})dx^i dx^j]$, conformal Hubble $\mathcal{H} = a'/a$, prime $= d/d\tau$, dot $= d/dt$, $T_{\mathrm{CMB}} = 2.7255\text{ K}$, $\sum m_\nu = 0.06\text{ eV}$ ($N_{\mathrm{ur}} = 2.0328$, $N_{\mathrm{ncdm}} = 1$). Epistemic labels: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved analytically and verified in `trackE_verify.py` / modified `CLASS`), **[CONJECTURE]**.

---

## Executive Summary of Proved Results

Phase 2 Track D fit 1-parameter constant-coupling unimodular diffusion ($Q_{\mathrm{diff}} = 3\gamma_d H\rho_m$) to DESI DR2 BAO plus DESI's compressed background CMB prior, finding $\gamma_d = +0.00090 \pm 0.00037$ ($\Delta\chi^2 = -5.74$), and flagged full CMB perturbation likelihoods (ISW, acoustic peaks, CMB lensing) as the decisive test. Track E audits the literature and Track D's background pipeline, derives the **two exact curl-free ($\partial_{[\mu} Q_{\nu]} = 0$) linear perturbation closures** of unimodular diffusion, implements both in a **modified Einstein–Boltzmann solver (`CLASS`, cross-checked against `CAMB 2.0.5`)**, and runs high-precision, noise-tolerant 6D/7D joint likelihood optimizations and profile-$\chi^2$ scans against real **Planck 2018 TT+TE+EE (`planck-lite-py`, 615 bins + profiled `calPlanck` $1.000 \pm 0.0025$ + $\tau$ prior) + Planck PR4 NPIPE CMB Lensing (`planckpr4lensing`, 9 bins, `arXiv:2206.07773`) + DESI DR2 BAO (13 measurements, `arXiv:2503.14738`) + DES-Dovekie 5-Year SNe Ia (1,820 SNe, STAT+SYS covariance with exact `CubicSpline` $D_A(z)$, `arXiv:2511.07517`)**:

1. **Literature Audit & Baryon-Scaling Erratum in Phase 2 Track D [ESTABLISHED / DERIVED HERE]:**
   - Landau, Benetti & Perez ([arXiv:2211.07424](https://arxiv.org/abs/2211.07424) §III.A) modified only the background densities $\rho_B(a), \rho_{DM}(a), \rho_\Lambda(a)$ in `CAMB`, without enforcing the covariant unimodular integrability condition $\partial_{[\mu} Q_{\nu]} = 0$ on linear perturbations. Similarly, Pellecchia, Perez & Ribisi ([arXiv:2607.03272](https://arxiv.org/abs/2607.03272)) is strictly a homogeneous minisuperspace Caldeira–Leggett model.
   - **Erratum to Phase 2 `trackD_verify.py`:** Track D scaled total matter $\omega_{bc} \propto a^{-3(1+\gamma_d)}$ in $H(a)$ while holding $\omega_b$ fixed in the CMB prior. True total-matter diffusion at $\gamma_d = +0.00090$ shifts $\omega_b(z_{\mathrm{BBN}})/\omega_b(z_*)$ by **$+3.52\%$** ($z_{\mathrm{BBN}} = 4 \times 10^8$) to **$+3.78\%$** ($z_{\mathrm{BBN}} = 10^9$), violating baryon conservation and straining primordial D/H BBN. Consistent **CDM-only diffusion** ($\dot\rho_b + 3H\rho_b = 0$, $\dot\rho_c + 3H(1+\gamma_d)\rho_c = 0$, $\dot\rho_\Lambda = +3\gamma_d H\rho_c$) preserves BBN identically and gives $\gamma_d^{\mathrm{CDM}} = +0.00107 \pm 0.00044$ ($\Delta\chi^2 = -5.74$) on Track D's compressed pipeline (`trackE_verify.py` §2).
2. **Theorem E.1 (Exact Perturbation Classification — Two Curl-Free Closures) [DERIVED HERE]:** Because $\nabla_\mu T^{(c)\mu}{}_\nu = \partial_\nu \rho_\Lambda(x)$ must be an exact 1-form ($\partial_{[\mu} Q_{\nu]} = 0$), the same background $\rho_c(a) = \rho_{c0} a^{-3(1+\gamma_d)}$, $\rho_\Lambda(a) = \rho_{\Lambda,\infty} - \frac{\gamma_d}{1+\gamma_d}\rho_c(a)$ admits two distinct, exact, Bianchi-consistent perturbation closures (`trackE_verify.py` §1):
   - **Closure 1 (Covariant Local-Density Scalar, $\rho_\Lambda(x) = \rho_{\Lambda,\infty} - \frac{\gamma_d}{1+\gamma_d}\rho_c(x)$):** Exact non-perturbative equivalence to conserved $\Lambda_\infty$ plus a barotropic dark-matter fluid with **$w_{\mathrm{eff}} = c_{s,\mathrm{eff}}^2 = \gamma_d$**. Catastrophic UV gradient instability for $\gamma_d < 0$; dark-matter Jeans acoustic oscillations ($k_J \sim aH/\sqrt{\gamma_d}$) for $\gamma_d > 0$.
   - **Closure 2 (Synchronous-Proper-Time Homogeneous, $\delta\rho_\Lambda|_{\mathrm{sync}} = 0$):** Natural minimal inhomogeneous lift of `2607.03272` ($\partial_i\rho_\Lambda|_{\mathrm{sync}} = 0 \implies \theta_c \equiv 0$, $c_s^2 = 0$, stable for both signs). Obeys exact synchronous continuity $\delta_c' + \frac{1}{2}h' = +3\gamma_d\mathcal{H}\delta_c$, exact radiation-era adiabatic IC $\delta_c = \frac{3/4}{1 - \frac{3}{2}\gamma_d}\delta_\gamma$, exact contracted Bianchi cancellation, and exact matter-era growth exponents $p_+ = 1 + 3\gamma_d$, $p_- = -\frac{3}{2}(1 - \gamma_d)$ — **keeping the Newtonian potential $\Phi \propto a^2\bar\rho_c\delta_c \propto a^0$ strictly constant during matter domination** (verified in modified `CLASS` to $2 \times 10^{-5}$!).
3. **Result E.2 (Devastating Closure Dichotomy in Real Full-Perturbation CMB+Lensing+BAO+SNe Data) [DERIVED HERE]:**
   - **Closure 1 is COMPLETELY RULED OUT at Track D's scale ($\gamma_d = +0.00107$ excluded by $\Delta\chi^2 = +1687.8$, $> 41\sigma$!)**: exact linear perturbation fits yield the ultra-tight upper bounds
     $$\gamma_d < 4.88 \times 10^{-7}\text{ (CMB+PR4 Lensing)}, \qquad \gamma_d < 2.90 \times 10^{-7}\text{ (CMB+PR4 Lensing+DESI DR2+DES-Dovekie)}$$
     at 95% CL one-sided ($\Delta\chi^2 = 2.71$; or $< 6.89 \times 10^{-7}$ and $< 4.19 \times 10^{-7}$ at $\Delta\chi^2 = 3.84$), because dark-matter sound speed crushes $\sigma_8$ ($0.812 \to 0.020$ at $\gamma_d = 10^{-3}$) and CMB lensing.
   - **Closure 2 SURVIVES full CMB + PR4 lensing perturbations, yields a modest $+2.13\sigma$ pull on CMB + Lensing + DESI DR2 ($\Delta\chi^2 = -4.55$, still disfavoured by BIC $\Delta\mathrm{BIC} = +1.91$), and drops below $2\sigma$ once DES-Dovekie SNe are added ($\Delta\chi^2 = -3.11$, $+1.76\sigma$, $\Delta\mathrm{BIC} = +4.70$):**
     - **Planck 2018 TT+TE+EE + PR4 Lensing:** $\gamma_d = -0.0018 \pm 0.0019$ ($\Delta\chi^2 = -0.89$, $0.94\sigma$) — completely consistent with $\Lambda$CDM (protected by matter-era $\Phi = \text{const}$, with a broad geometric $(\gamma_d, H_0)$ degeneracy in CMB+lensing alone).
     - **Planck 2018 + PR4 Lensing + DESI DR2 BAO:** $\gamma_d = +0.00077 \pm 0.00036$ ($\Delta\chi^2 = -4.55$, $+2.13\sigma$, $\Delta\mathrm{AIC} = -2.55$, **$\Delta\mathrm{BIC} = +1.91$**) — improves all probes simultaneously (Planck $-1.33$, $\tau + \mathrm{cal}$ priors $-1.24$, PR4 Lensing $-0.51$, DESI BAO $-1.46$), raising $H_0: 68.41 \to 68.97\text{ km/s/Mpc}$ and $\sigma_8: 0.810 \to 0.827$, yet $\Lambda$CDM/UOC remains favoured by BIC even without supernovae.
     - **Full Joint (+ DES-Dovekie 1,820 SNe):** $\gamma_d = +0.00062 \pm 0.00035$ ($\Delta\chi^2 = -3.11$, **$+1.76\sigma$**, $\Delta\mathrm{AIC} = -1.11$, **$\Delta\mathrm{BIC} = +4.70$** on $N = 2459$ data points) — DES-Dovekie SNe penalizes Closure 2 by $+1.36$ in $\chi^2_{\mathrm{SN}}$ because low-$z$ SNe prefer thawing ($w_0 > -1$, higher $\Omega_m$), opposite to monotonic phantom diffusion ($w_{\mathrm{eff}} < -1$, lower $\Omega_m = 0.298$).

---

## 1. Exact Curl-Free Perturbation Theory (Theorem E.1)

In unimodular gravity with CDM-only diffusion (preserving baryon number and BBN identically), the trace-free Einstein equations integrate to $G^\mu{}_\nu + 8\pi G\rho_\Lambda(x)\delta^\mu{}_\nu = 8\pi G(T^{(c)\mu}{}_\nu + T^{(\mathrm{other})\mu}{}_\nu)$ with exact covariant conservation of the sum:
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
   - **Exact matter-era growth law & constant Newtonian potential:** Substituting **(E.4)** into the matter-era Raychaudhuri equation $h'' + \mathcal{H}h' = -8\pi G a^2\bar\rho_c\delta_c = -3(1+\gamma_d)\mathcal{H}^2\delta_c$ (using $\mathcal{H}^2 = \frac{8\pi G}{3}a^2\frac{\bar\rho_c}{1+\gamma_d}$ and $\mathcal{H}'/\mathcal{H}^2 = -\frac{1+3\gamma_d}{2}$) yields $(p - 3\gamma_d)(2p + 1 - 3\gamma_d) = 3(1+\gamma_d)$, with exact roots (`trackE_verify.py` §1):
     $$p_+ = 1 + 3\gamma_d, \qquad p_- = -\frac{3}{2}(1 - \gamma_d), \qquad \Phi \propto a^2\bar\rho_c\delta_c \propto a^{2 - 3(1+\gamma_d) + (1+3\gamma_d)} = a^0 = \mathrm{const}! \tag{E.5}$$
   This exact cancellation explains why Closure 2 avoids anomalous matter-era ISW and preserves CMB lensing amplitude while enhancing late-time $\delta_c(0)$ (and $\sigma_8$) by $(1+z_*)^{+3\gamma_d}$!

*(Relation to `2607.03272`: Because Pellecchia, Perez & Ribisi's Caldeira–Leggett defect bath couples homogeneously to matter in unimodular/synchronous time with $\partial\mathcal{H}_D/\partial v = 0$ and zero spatial momentum exchange, Closure 2 is the natural minimal inhomogeneous lift of `2607.03272`, whereas Closure 1 is the local-scalar covariant lift.)*

---

## 2. Modified `CLASS` Implementation & Solver Validation

We implemented both exact closures in `class_public` (cloned outside the repository at `/tmp/cosmo_tools/class_public`) via two new parameters (`gamma_udiff` default `0.0`, `udiff_closure` default `2`):
- `include/background.h` & `source/input.c`: declare and read `gamma_udiff`, `udiff_closure`.
- `source/background.c`: set $\rho_{\mathrm{cdm}} = \Omega_{0,\mathrm{cdm}} H_0^2 a^{-3(1+\gamma_d)}$, $\rho_\Lambda = \Omega_{0,\Lambda} H_0^2 + \frac{\gamma_d}{1+\gamma_d}\Omega_{0,\mathrm{cdm}} H_0^2(1 - a^{-3(1+\gamma_d)})$, and add `dp_dloga += -3.*gamma_udiff*rho_cdm`.
- `source/perturbations.c`: implement **(E.3)** for `udiff_closure == 1` (`gauge = newtonian`) and **(E.4)** for `udiff_closure == 2` (`gauge = synchronous`), including exact adiabatic initial conditions and perturbed $\delta\rho, \delta p$.

**Five independent solver & numerical validation tests (`trackE_verify.py` §3):**
1. **`CLASS` ($\gamma_d = 0$) vs. `CAMB 2.0.5`:** Maximum relative difference in lensed $D_\ell^{TT}$ across $\ell = 30\text{–}2000$ is **$0.15\%$** ($\Delta\ln\mathcal{L}_{\mathrm{Planck}} = 0.13$).
2. **Gauge invariance at $\gamma_d = 0$ & 00-Einstein Poisson check:** Newtonian (`udiff_closure = 1`) vs. synchronous (`udiff_closure = 2`) agrees to **$1.98 \times 10^{-4}$** in $C_\ell^{TT}$ and $9.9 \times 10^{-4}$ in $C_L^{\phi\phi}$; at $z = 10, k = 0.05\,h/\text{Mpc}$, both Closure 1 ($\gamma_d = 10^{-4}$) and Closure 2 ($\gamma_d = 10^{-2}$) obey the $00$ Poisson constraint $k^2\phi = -4\pi G a^2\delta\rho_{\mathrm{tot}}$ to $< 10^{-3}$.
3. **Exact Closure 2 matter-era growth law ($z = 20 \to 5$, $k = 0.05\,h/\text{Mpc}$):** Measured $p(+0.01) - p(0) = +0.029981$ (exact $+0.030000$, error $1.9 \times 10^{-5}$), $p(-0.01) - p(0) = -0.029973$ (error $2.8 \times 10^{-5}$), and $\Phi(z=5)/\Phi(z=20) = 0.9993$.
4. **Nonlinear Halofit caution for Closure 1:** Standard $\Lambda$CDM Halofit computes $n_{\mathrm{eff}}, C$ near $k_{\mathrm{NL}}$, producing a spurious $+15\%$ lensing spike at $\gamma_d \sim 10^{-7}$ due to Closure 1's sharp Jeans cutoff in $P(k)$. Closure 1 is therefore evaluated strictly in **exact linear perturbation theory** (`non linear = ''`, compared strictly against linear $\Lambda$CDM), whereas Closure 2 ($c_s^2 = 0$ cold DM) uses standard Halofit.
5. **High-precision, noise-tolerant optimization & nuisance profiling:** All 6D/7D optimizations parameterize by `(100*theta_s, omega_b, omega_cdm, ln(10^10 A_s), n_s, z_reio, gamma_d)` (using `z_reio` rather than `tau_reio` to eliminate `CLASS` reionization-shooting grid jumps), profile the Planck calibration parameter `calPlanck` ($1.000 \pm 0.0025$ Gaussian prior) on every evaluation, use exact `CubicSpline` interpolation for DES-Dovekie $D_A(z)$ (matching direct 1,820-SN evaluation to $1.4 \times 10^{-5}$ in $\chi^2_{\mathrm{SN}}$, eliminating a $+0.66$ bias from linear interpolation), and optimize with noise-tolerant trust-region `pybobyqa(..., objfun_has_noise=True)` plus Stage-3 polishing so every global minimum matches or beats every profile point to $< 0.02$ in $\chi^2$.

---

## 3. Full-Perturbation Likelihood Results (Planck 2018 + PR4 Lensing + DESI DR2 + DES-Dovekie)

### Master Comparison Table (Strictly Self-Consistent Global Best-Fit Points)

| Dataset ($N_{\mathrm{data}}$) | Model | $\gamma_d$ Constraint | $\chi^2_{\mathrm{best}}$ | $\Delta\chi^2$ vs $\Lambda$CDM | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ | $H_0$ [km/s/Mpc] | $\sigma_8$ |
|---|---|---|---:|---:|---:|---:|---:|---:|
| **CMB + PR4 Lensing** ($626$) | $\Lambda$CDM / UOC | $0$ (fixed) | $595.64$ | $0$ | $0$ | $0$ | $67.33$ | $0.8134$ |
| | **Closure 2** (sync-homog.) | $-0.0018 \pm 0.0019$ ($0.94\sigma$) | $594.76$ | $-0.89$ | $+1.11$ | $+5.55$ | $64.67$ | $0.7842$ |
| | **Closure 1** (local-scalar, lin.) | **$< 4.88 \times 10^{-7}$** (95% 1-sided) | $597.03$ | $0$ ($\gamma_d=0$) | — | — | $67.22$ | $0.8151$ |
| **CMB + PR4 Lensing + DESI DR2** ($639$) | $\Lambda$CDM / UOC | $0$ (fixed) | $611.94$ | $0$ | $0$ | $0$ | $68.41$ | $0.8099$ |
| | **Closure 2** (sync-homog.) | **$+0.00077 \pm 0.00036$** ($+2.13\sigma$) | **$607.39$** | **$-4.55$** | **$-2.55$** | **$+1.91$** | **$68.97$** | **$0.8268$** |
| **CMB + PR4 Lensing + DESI DR2 + DES-Dovekie** ($2459$) | $\Lambda$CDM / UOC | $0$ (fixed) | $2246.96$ | $0$ | $0$ | $0$ | $68.27$ | $0.8101$ |
| | **Closure 2** (sync-homog.) | **$+0.00062 \pm 0.00035$** ($+1.76\sigma$) | $2243.85$ | **$-3.11$** | $-1.11$ | **$+4.70$** | $68.78$ | $0.8267$ |
| | **Closure 1** (local-scalar, lin.) | **$< 2.90 \times 10^{-7}$** (95% 1-sided) | $2249.31$ | $0$ ($\gamma_d=0$) | — | — | $68.23$ | $0.8120$ |

*(Note: Significance for Closure 2 is the exact likelihood-ratio $\sqrt{-\Delta\chi^2}$. For Closure 1, 95% bounds at $\Delta\chi^2 = 3.84$ are $\gamma_d < 6.89 \times 10^{-7}$ [CMB+Lensing] and $< 4.19 \times 10^{-7}$ [Full Joint]; at Track D's background best fit $\gamma_d = +0.00107$, Closure 1 suffers **$\Delta\chi^2 = +1684.9$** [CMB+Lensing] and **$\Delta\chi^2 = +1687.8$** [Full Joint] — excluded at $> 41\sigma$!)*

### Per-Probe $\chi^2$ Breakdown of Closure 2 vs. $\Lambda$CDM

| Dataset | Model | Planck TT+TE+EE | Priors ($\tau + \mathrm{cal}$) | PR4 Lensing | DESI DR2 BAO | DES-Dovekie SNe | Total $\chi^2$ |
|---|---|---:|---:|---:|---:|---:|---:|
| **CMB + PR4 + DESI DR2** | $\Lambda$CDM | $588.80$ | $1.81$ | $9.10$ | $12.22$ | *(1635.25)* | $611.94$ |
| | **Closure 2** ($\gamma_d = +0.00068$) | $587.47$ (**$-1.33$**) | $0.57$ (**$-1.24$**) | $8.59$ (**$-0.51$**) | $10.76$ (**$-1.46$**) | *(1636.85)* | **$607.39$** (**$-4.55$**) |
| **CMB + PR4 + DESI + Dovekie** | $\Lambda$CDM | $588.37$ | $1.41$ | $8.96$ | $13.43$ | $1634.80$ | $2246.96$ |
| | **Closure 2** ($\gamma_d = +0.00065$) | $587.38$ (**$-0.99$**) | $0.47$ (**$-0.94$**) | $8.56$ (**$-0.40$**) | $11.28$ (**$-2.15$**) | $1636.16$ (**$+1.36$**) | **$2243.85$** (**$-3.11$**) |

---

## 4. Physical Interpretation & Verdict for Track E

1. **The perturbation closure is decisive (a $>3{,}500$-fold gap!):** Two mathematically exact, curl-free unimodular diffusion closures with the **identical** FLRW background yield observational bounds differing by **more than three and a half orders of magnitude**:
   - **Closure 1** (covariant local-scalar $\rho_\Lambda(\rho_c)$, $c_s^2 = \gamma_d$) is **dead** as a cosmological dark-energy / $H_0$ mechanism ($\gamma_d < 2.90 \times 10^{-7}$ at 95% CL; Track D's $+0.00107$ is excluded by $\Delta\chi^2 = +1688$, $>41\sigma$).
   - **Closure 2** (synchronous-proper-time homogeneous $\delta\rho_\Lambda|_{\mathrm{sync}} = 0$, $c_s^2 = 0$, constant matter-era $\Phi$) **fully survives CMB + PR4 lensing perturbations** and relieves the Planck–DESI DR2 $\Omega_m$ and $\tau$ mismatch across all early/BAO probes simultaneously ($\Delta\chi^2 = -4.55$, $+2.13\sigma$, raising $H_0 \to 68.97\text{ km/s/Mpc}$), though $\Lambda$CDM/UOC already remains preferred by BIC ($\Delta\mathrm{BIC} = +1.91$).
2. **Why DES-Dovekie SNe reduces the hint below $2\sigma$ & favors pure UOC ($\Lambda$CDM) under BIC:** Adding the 1,820 recalibrated DES-Dovekie SNe Ia penalizes Closure 2 by $+1.36$ in $\chi^2_{\mathrm{SN}}$ (because low-$z$ SNe favor thawing $w_0 > -1$ / higher $\Omega_m$, whereas monotonic $\gamma_d > 0$ diffusion is strictly phantom $w_{\mathrm{eff}} < -1$ and drives $\Omega_m$ down to $0.298$). On the full 2,459-point joint dataset, Closure 2 drops to **$1.76\sigma$** ($\Delta\chi^2 = -3.11$) and is **disfavoured by BIC** ($\Delta\mathrm{BIC} = +4.70$) relative to conserved-$\Lambda$ UOC / $\Lambda$CDM.
3. **New falsifiable growth signature of Closure 2 ($\sigma_8$ vs. weak lensing):** Because Closure 2 boosts $\delta_c(0)$ by $(1+z_*)^{3\gamma_d}$, it increases $\sigma_8$ from $0.810 \to 0.827$ ($+2.0\%$) and $S_8$ from $0.814 \to 0.823$. Upcoming Stage-IV cosmic shear + redshift-space distortions (Euclid 3x2pt + DESI DR3 full-shape clustering) will therefore cleanly discriminate Closure 2 ($\gamma_d \approx +6.5 \times 10^{-4}$, enhanced $f\sigma_8$) from pure UOC ($\gamma_d = 0$).
