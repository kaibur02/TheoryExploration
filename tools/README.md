# Project Tools, Patches & Simulation Pipelines

This directory tracks the custom software, Boltzmann-solver patches, numerical optimizers, and validation harnesses built during `TheoryExploration` so the full methodological evolution is visible in git history and any future worker can reproduce every simulation from scratch.

*(Third-party upstream repositories and compiled virtual environments are kept outside git — by default in `/tmp/cosmo_tools/` — and rebuilt reproducibly via pinned commit SHAs in `setup_cosmo_tools.sh`.)*

---

## 1. Track-by-Track Verification Scripts (Inside `research_notes/`)

Every analytical derivation and data test in the repository is paired with a self-contained verification script runnable via `uv run --with numpy --with scipy --with sympy python3 <script>`:

| Phase / Track | Script | Purpose |
|---|---|---|
| Phase 1 | [`bridge_calc.py`](../research_notes/Bridging%20theories%20of%20cosmic%20origin/bridge_calc.py) | Linear UOC thermodynamics, Gibbons–Hawking clock spread, and DESI DR2 BAO + CMB exclusion test of Sorkin's everpresent $\Lambda$ Model 1. |
| Phase 2 Track A | [`trackA_verify.py`](../research_notes/Unimodular%20observer%20clock%20proofs/trackA_verify.py) | Symbolic + numerical proof of exact nonlinear Killing/modular symplectomorphisms, Takesaki dual trace, $+3\pi Gm^2$ SdS split, and 4D Stokes reduction. |
| Phase 2 Track B | [`trackB_verify.py`](../research_notes/Unimodular%20observer%20clock%20proofs/trackB_verify.py) | Flat-FRW apparent-horizon first law, Hayward identity, inflation clock smearing ($\sim 10^{98}$), $N_{\mathrm{scr}} = 2N_{\mathrm{TCC}}+\ln(8\pi^2)$, and comoving classicality scale. |
| Phase 2 Track C | [`trackC_verify.py`](../research_notes/Unimodular%20observer%20clock%20proofs/trackC_verify.py) | Unified Iyer–Wald 3-form identity and exact 4D de Sitter causal-diamond first law across $R \in (0, \ell]$. |
| Phase 2 Track D | [`trackD_verify.py`](../research_notes/Unimodular%20observer%20clock%20proofs/trackD_verify.py) | FRW dissipative GSL cancellation, calibrated compressed-CMB + DESI DR2 diffusion fit, and DESI DR3 / 5-yr / SO / Rubin / Euclid Fisher forecasts. |
| Phase 3 Track E | [`trackE_verify.py`](../research_notes/Phase%203%20extensions/trackE_verify.py) | Symbolic proofs of Closures 1 & 2, Track D baryon-scaling audit, and live modified-`CLASS` + 4-probe best-fit re-verification. |
| Phase 3 Track F | [`trackF_verify.py`](../research_notes/Phase%203%20extensions/trackF_verify.py) | Pure-$\mathrm{dS}_4$ shockwave partial waves, exact dipole-subtracted Green's function $G_{\mathrm{dS}_4}^\perp(\Theta)$, two-sided UOC heavy-clock kernel, and tetrad time-reversal matrix algebra. |
| Phase 3 Track G | [`trackG_verify.py`](../research_notes/Phase%203%20extensions/trackG_verify.py) | Bi-unimodular local sequestering 2D symplectomorphism, 50/50 Wald split, 2D trace moments, compact $U(1)$ $\hat A_3$ quantization, and bounded-$\hat\sigma$ weak-gravity floor. |
| Phase 3 Track H | [`trackH_verify.py`](../research_notes/Phase%203%20extensions/trackH_verify.py) | Independent reproduction of Tsilioukas (`arXiv:2611.06102`) combinatorics/instanton tables and numerical proofs of all six audit flaws (including the §V.5 GB sign contradiction and Eöt-Wash sensitivity gap). |

---

## 2. Phase 3 Track E Cosmological Boltzmann & Likelihood Pipeline (`tools/cosmo_boltzmann/`)

To move beyond Phase 1–2's compressed 3-parameter CMB distance prior and test unimodular dark-matter $\to \Lambda$ diffusion against full linear CMB spectra, CMB lensing, BAO, and supernovae, we patched the C Boltzmann solver **`CLASS`** (`lesgourg/class_public`) and built a parallel likelihood pipeline:

| File | What it is | Purpose |
|---|---|---|
| [`class_unimodular_diffusion.patch`](cosmo_boltzmann/class_unimodular_diffusion.patch) | 6-file, 49-line C/Cython `git diff` against `class_public@9c8c7f6f` (`background.h`, `background.c`, `input.c`, `perturbations.c`, `cclassy_auto.pxd`, `classy_auto.pyx`). | Adds parameters `gamma_udiff` ($\gamma_d$) and `udiff_closure` (`1` or `2`) to `CLASS`, implementing exact background $\bar\rho_c \propto a^{-3(1+\gamma_d)}$, $\bar\rho_\Lambda(a) = \rho_{\Lambda 0} + \frac{\gamma_d}{1+\gamma_d}\rho_{c0}(1-a^{-3(1+\gamma_d)})$, and both exact curl-free ($\partial_{[\mu}Q_{\nu]}=0$) linear perturbation closures: Closure 1 (covariant local density, $w_{\mathrm{eff}} = c_{s,\mathrm{eff}}^2 = \gamma_d$) and Closure 2 (synchronous-proper-time homogeneous $\delta\rho_\Lambda|_{\mathrm{sync}}=0$, $\delta_c' + \frac{1}{2}h' = +3\gamma_d\mathcal{H}\delta_c$, exact adiabatic ICs). |
| [`setup_cosmo_tools.sh`](cosmo_boltzmann/setup_cosmo_tools.sh) | Executable bash bootstrap script. | Rebuilds the complete external environment in `${COSMO_TOOLS_DIR:-/tmp/cosmo_tools}`: clones exact pinned commits of `class_public`, `planck-lite-py`, `planck_PR4_lensing`, `act_dr6_lenslike`, and `DES-SN5YR`, applies `class_unimodular_diffusion.patch`, creates the `uv` virtualenv (`camb`, `cobaya`, `py-bobyqa`, `planckpr4lensing`, etc.), compiles `libclass.a` + `classy`, and runs `check_physics.py`. |
| [`run_trackE_clean.py`](cosmo_boltzmann/run_trackE_clean.py) | Production 10-worker parallel profile-likelihood optimizer (`py-bobyqa`, `objfun_has_noise=True`). | Runs 8 global minima + 31 profile-$\chi^2$ scans + Stage-3 polishing across Planck 2018 `planck-lite-py` TT+TE+EE (with profiled `calPlanck` $1.000 \pm 0.0025$), Planck PR4 NPIPE lensing, DESI DR2 BAO (13 points), and DES-Dovekie 1,820 SNe Ia (exact `CubicSpline` $D_A(z)$). Supersedes earlier prototypes (`run_trackE_fits.py`, `run_trackE_parallel.py`) after auditing out a $+0.659$ linear-interp SN bias and `CLASS` $\tau_{\mathrm{reio}}$ shooting jitter (replaced by $z_{\mathrm{reio}}$). |
| [`trackE_clean_fits.json`](cosmo_boltzmann/trackE_clean_fits.json) | Complete JSON archive (39 KB) of all converged Track E global fits and profile points. | Preserves exact raw parameter vectors, per-probe $\chi^2$ breakdowns (`pl`, `lens`, `bao`, `sn`), `calPlanck`, $H_0$, $\Omega_m$, $\sigma_8$, and $S_8$ for auditability and warm-starting Phase 4 Track I fits. |
| [`check_physics.py`](cosmo_boltzmann/check_physics.py) | Modified-`CLASS` physical diagnostic script. | Verifies matter-era growth exponent $p_+ = 1 + 3\gamma_d$ to $2\times 10^{-5}$, constancy of the matter-era Newtonian potential $\Phi$, adiabatic initial conditions, and the $00$-Einstein Poisson constraint. |
| [`test_solvers.py`](cosmo_boltzmann/test_solvers.py) | `CLASS` vs. `CAMB 2.0.5` cross-validation harness. | Benchmarks modified `CLASS` at $\gamma_d = 0$ against `CAMB 2.0.5` (`<0.2%` max relative TT difference across $\ell = 30\dots 2000$) and validates `planck-lite-py` + PR4 lensing loaders. |
| [`test_pr4.py`](cosmo_boltzmann/test_pr4.py) | Direct Planck PR4 lensing matrix checker. | Independently multiplies PR4 bandpower window matrices, fiducial corrections, and CMB-marginalized covariance against `PlanckPR4LensingMarged`. |
| [`inspect_class.py`](cosmo_boltzmann/inspect_class.py), [`inspect_class2.py`](cosmo_boltzmann/inspect_class2.py) | C source inspection helpers. | Used prior to patching to locate every `rho_cdm`, `delta_cdm`, `dp_dloga`, and `metric_continuity` hook in `class_public`. |

---

## 3. Pinned Upstream Dependencies (Used by `setup_cosmo_tools.sh`)

| Upstream Repo | Pinned Commit SHA | Role |
|---|---|---|
| `lesgourg/class_public` | `9c8c7f6fa9db61d82859cd381b62ecfd360eb554` | Base C/Cython linear Boltzmann solver patched for unimodular diffusion. |
| `heatherprince/planck-lite-py` | `2c0d0f67e59ce781654cf62dd7fb10757b0e60be` | Planck 2018 foreground-marginalized TT+TE+EE high-$\ell$ + low-$\ell$ TT likelihood. |
| `carronj/planck_PR4_lensing` | `e08f1dc256f0c442662a708eb22e2cb488408fee` | Planck PR4 NPIPE CMB-marginalized lensing likelihood (`PlanckPR4LensingMarged`). |
| `ACTCollaboration/act_dr6_lenslike` | `5d54308ec60acbf545fd4e46a10091cc6f8a2237` | ACT DR6 CMB lensing code (ready for Phase 4 Track I once NASA LAMBDA bandpower data is fetched). |
| `des-science/DES-SN5YR` | `c9a4fcafc4cbd19bd750dee47fc76194a45c181f` | DES-Dovekie 1,820-SN Ia Hubble diagram & STAT+SYS inverse covariance. |

---

## 4. Quick Reproduction (Fresh Machine)

```bash
# 1. Build external modified CLASS + likelihood environment in /tmp/cosmo_tools
bash tools/cosmo_boltzmann/setup_cosmo_tools.sh

# 2. Re-run Track E live modified-CLASS + 4-probe verification (~10s)
/tmp/cosmo_tools/venv/bin/python "research_notes/Phase 3 extensions/trackE_verify.py"

# 3. (Optional) Re-run the full 39-fit parallel profile-chi2 scan (~20 min on 10 cores)
/tmp/cosmo_tools/venv/bin/python tools/cosmo_boltzmann/run_trackE_clean.py
```
