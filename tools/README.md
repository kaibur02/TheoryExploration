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
| Phase 3 Track E | [`trackE_verify.py`](../research_notes/Phase%203%20extensions/trackE_verify.py) | Symbolic proofs of Closures 1 & 2, Track D baryon-scaling audit, and a spot check of the historical modified-`CLASS` likelihood archive. |
| Phase 3 Track F | [`trackF_verify.py`](../research_notes/Phase%203%20extensions/trackF_verify.py) | Pure-$\mathrm{dS}_4$ shockwave partial waves, exact dipole-subtracted Green's function $G_{\mathrm{dS}_4}^\perp(\Theta)$, two-sided UOC heavy-clock kernel, and tetrad time-reversal matrix algebra. |
| Phase 3 Track G | [`trackG_verify.py`](../research_notes/Phase%203%20extensions/trackG_verify.py) | Bi-unimodular local sequestering 2D symplectomorphism, 50/50 Wald split, 2D trace moments, compact $U(1)$ $\hat A_3$ quantization, and bounded-$\hat\sigma$ weak-gravity floor. |
| Phase 3 Track H | [`trackH_verify.py`](../research_notes/Phase%203%20extensions/trackH_verify.py) | Independent reproduction of Tsilioukas (`arXiv:2611.06102`) combinatorics/instanton tables and numerical proofs of all six audit flaws (including the §V.5 GB sign contradiction and Eöt-Wash sensitivity gap). |

---

## 2. Track E Boltzmann and likelihood pipeline

P4-E1 uses the following files in [`tools/cosmo_boltzmann/`](cosmo_boltzmann/).

| File | Role |
|---|---|
| [`class_unimodular_diffusion.patch`](cosmo_boltzmann/class_unimodular_diffusion.patch) | CDM–vacuum interaction, closure-specific evolution, gauge conversions, and unsupported-input guards. |
| [`setup_cosmo_tools.sh`](cosmo_boltzmann/setup_cosmo_tools.sh) | Fetches and checks the released inputs, builds patched and pristine CLASS in separate scratch trees, and runs the physics checks. |
| [`validate_trackE_lcdm.py`](cosmo_boltzmann/validate_trackE_lcdm.py) | Fixed-γ=0 ΛCDM fit with the four validation likelihoods. |
| [`compare_trackE_desi.py`](cosmo_boltzmann/compare_trackE_desi.py) | Reads the DESI posterior summaries and best fits, compares to Table 5, and verifies the BAO term against Cobaya using independent likelihood code. |
| [`check_physics.py`](cosmo_boltzmann/check_physics.py) | Checks Closure 2 growth and direct Φ, CDM and matter conversions, input guards, and matched γ=0 outputs against pristine CLASS. |
| [`run_trackE_clean.py`](cosmo_boltzmann/run_trackE_clean.py) | Shared likelihood implementation and opt-in Closure 1/2 profiles. Raw profile points include Δχ² against their matched ΛCDM baselines. |
| [`trackE_clean_fits.json`](cosmo_boltzmann/trackE_clean_fits.json) | Historical Phase 3 archive using the pre-audit objective. The P4-E1 profile runner reads its initial coordinates. |

### CMB likelihood

- **[ESTABLISHED]** Planck 2018 SimAll EE uses low-multipole E-mode polarization, ℓ=2–29. P4-E1 uses the native Cobaya 3.6.2 `planck_2018_lowl.EE` implementation of the released SimAll probability table. The high-ℓ likelihood is PR3 foreground-marginalized `planck-lite-py` TT/TE/EE at ℓ≥30, with its optional low-TT bins disabled. The terms use disjoint multipoles and share one calibration parameter, `A_planck`, with its Gaussian prior 1 ± 0.0025. The EE spectrum supplies the optical-depth constraint through CLASS. The optimizer uses `z_reio` as its fit coordinate. [Planck 2018 likelihood paper](https://arxiv.org/abs/1907.12875), [Cobaya release and data](https://github.com/CobayaSampler/planck_native_data/releases/tag/v1).
- **[ESTABLISHED]** The PR4 NPIPE lensing default is `PlanckPR4Lensing` with its response to theory TT/TE/EE and the same `A_planck`. The lensing input scales the potential power spectrum by L²(L+1)²/(2π). The product of primary and reconstruction likelihoods adopts the usual cross-covariance approximation. The fit saves the released CMB-marginalized lensing variant evaluated at the same cosmology for comparison. [Carron, Mirmelstein and Lewis, §II.F](https://arxiv.org/abs/2206.07773), [PR4 implementation](https://github.com/carronj/planck_PR4_lensing/tree/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing).
- The calibration profile uses the Gaussian high-ℓ and conditioned lensing terms, whose model bandpowers are affine in the inverse square of `A_planck`, and evaluates the native SimAll EE table between its successive boundaries. The calibration search spans 1 ± 0.015, six prior standard deviations.

### CLASS gauge conversions

With conformal Hubble rate ℋ and the CLASS sync-to-Newtonian shift α, the interacting CDM density contrast shifts by `−3(1+γ) ℋ α`. The comoving matter output uses `Δᵢ = δᵢ − (ρᵢ′/ρᵢ) θᵢ/k²`. For CDM plus baryons, `−ρ_cb′/(3ℋ) = ρ_cb + γρ_c`. For the CLASS matter source that includes full massive-neutrino densities, the corresponding expression is `ρ_m + p_ν + γρ_c`. **[DERIVED HERE]** The numerical checks compare the transformed CDM density and velocity outputs and the comoving matter density with the explicit source calculation. [Physics verification](cosmo_boltzmann/check_physics.py), [saved results](cosmo_boltzmann/trackE_physics_validation.json).

Nonzero diffusion supports Closure 1 in Newtonian gauge and Closure 2 in synchronous gauge with adiabatic scalar initial conditions and the flat CDM–vacuum model used here. The patch rejects unsupported alternatives, including N-body gauge transfers and Closure 2 extra synchronous metric transfers, where upstream infers `h = −2δ_c` from the conserved-CDM continuity equation. Nonzero Closure 2 cross-gauge evolution and nonlinear diffusion modelling remain open. The profile command defaults to linear matter evolution for both closures. Closure 2 can explicitly use Halofit as an exploratory sensitivity check with its own matched Halofit ΛCDM baseline.

### Pinned inputs

| Upstream | Commit or release | Role |
|---|---|---|
| [`lesgourg/class_public`](https://github.com/lesgourg/class_public) | `9c8c7f6fa9db61d82859cd381b62ecfd360eb554` | Patched solver and exact upstream control. |
| [`heatherprince/planck-lite-py`](https://github.com/heatherprince/planck-lite-py) | `2c0d0f67e59ce781654cf62dd7fb10757b0e60be` | High-ℓ PR3 plik-lite TT/TE/EE. |
| [`carronj/planck_PR4_lensing`](https://github.com/carronj/planck_PR4_lensing) | `e08f1dc256f0c442662a708eb22e2cb488408fee` | NPIPE lensing using the CMB-conditioned and CMB-marginalized variants. |
| [`ACTCollaboration/act_dr6_lenslike`](https://github.com/ACTCollaboration/act_dr6_lenslike) | `5d54308ec60acbf545fd4e46a10091cc6f8a2237` | Optional external ACT code retained in setup. |
| [`des-science/DES-SN5YR`](https://github.com/des-science/DES-SN5YR) | `c9a4fcafc4cbd19bd750dee47fc76194a45c181f` | DES-Dovekie SNe for future profiles. |

**[ESTABLISHED]** DESI DR2 provides the all-tracer BAO vector and covariance through the release identified in the paper's data-availability section. The loader evaluates `D_V/r_d`, `D_M/r_d`, or `D_H/r_d` according to the row label and preserves covariance order, including the Lyα line-of-sight measurement before the transverse one. [DESI DR2, §X](https://arxiv.org/html/2503.14738v3#S10).

| Released file | SHA-256 |
|---|---|
| [DESI DR2 BAO vector](https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) | `9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585` |
| [DESI DR2 BAO covariance](https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt) | `252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509` |
| [SimAll EE archive v1](https://github.com/CobayaSampler/planck_native_data/releases/download/v1/planck_2018_lowE.zip) | `7537a97805952b862198b4319bf2dbc286200b945631f96583f254fd42a4183c` |
| `prob_table.txt` from that SimAll archive | `7efa150e762313f7920b7ae2b4f3cf3c7d3fdaaa6b1ae257b60b2c75279fe7b3` |

### Reproduction

The commands below use the default scratch root. For a different root, export `COSMO_TOOLS_DIR` and change `p` accordingly. The historical verifier and archive retain their Phase 3 objective.

```bash
p=/tmp/cosmo_tools
bash tools/cosmo_boltzmann/setup_cosmo_tools.sh
cap=(systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 1800 nice -n 10 ionice -c3)
"${cap[@]}" "$p/venv/bin/python" -B tools/cosmo_boltzmann/check_physics.py \
  --gamma 0.001 --output "$p/trackE_physics_validation.json"
"${cap[@]}" "$p/venv/bin/python" -B tools/cosmo_boltzmann/validate_trackE_lcdm.py \
  --starts 1 --maxfun 110 --rho-beg 0.08 \
  --seed 1.0420534356641749 0.02252250553862486 0.11776249848062732 \
         3.0510652460913095 0.9693689468892521 8.163401115136045 \
  --output "$p/trackE_lcdm_validation.json"
```

The seed is the better point from two preliminary 145-evaluation starts. Omit the optimizer flags to repeat the broad-start search on the corrected build.

For the deferred profiles, run the following command when the follow-up task calls for it. The script caps its worker count at ten and writes to a separate scratch archive.

```bash
"${cap[@]}" "$p/venv/bin/python" -B tools/cosmo_boltzmann/run_trackE_clean.py \
  --profiles --workers 4
```

### DESI DR2 comparison

**[ESTABLISHED]** The flat ΛCDM DESI+CMB row of Table 5 and Eq. (21) report H₀ = 68.17 ± 0.28 km s⁻¹ Mpc⁻¹ and Ωₘ = 0.3027 ± 0.0036 as marginalized posterior summaries. This baseline uses CamSpec PR4 high-ℓ, Commander PR3 low-TT, SimAll PR3 low-EE and joint Planck PR4+ACT DR6 lensing. The public full-Plik PR3 variant is the closer high-ℓ match. The VAC supplies σ₈ posterior summaries and the BAO χ² at the joint posterior maxima. The BAO-only χ² = 10.2 in §III.3.1 is a separate fit. [DESI DR2 Table 5](https://arxiv.org/html/2503.14738v3#S6.T5), [DESI DR2 data products](https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html).

| DESI reference | H₀ | Ωₘ | σ₈ | BAO χ² at joint MAP |
|---|---:|---:|---:|---:|
| Table 5 CamSpec baseline and companion VAC | 68.17 ± 0.28 | 0.3027 ± 0.0036 | 0.8091 (+0.0051, −0.0057) | 12.5012 |
| VAC full-Plik alternative | 68.40 ± 0.30 | 0.3012 ± 0.0038 | 0.8109 ± 0.0055 | 11.7915 |
| P4-E1 fixed-γ ΛCDM | 68.3641 | 0.301541 | 0.806933 | 12.1431 |

**[DERIVED HERE]** For H₀, Ωₘ and σ₈ respectively, the fit is +0.69, −0.32 and −0.38 published 68% posterior widths from the Table 5 baseline and −0.12, +0.09 and −0.72 from the full-Plik alternative. BAO χ² is 0.358 below and 0.352 above the respective joint best-fit values. Cobaya independently recovers the same BAO χ² at the P4-E1 cosmology to better than 10⁻¹⁰. All three optimization starts reached their caps. The final 110-evaluation refinement lowered the total objective by 0.00083 to 1004.08013, so the archive reports the best sampled point. [Fit JSON](cosmo_boltzmann/trackE_lcdm_validation.json), [comparison JSON](cosmo_boltzmann/trackE_desi_comparison.json).

Differences in the high-ℓ likelihood, omission of Commander low-TT, use of Planck-only PR4 lensing and comparison of a maximum to marginalized summaries can all shift the reported parameters. The run tests the combined pipeline and leaves each ingredient's contribution to the shifts undetermined.

The comparison script checks both pairs of VAC files against pinned SHA-256 values. To reproduce the comparison after the fit, fetch the posterior and joint best-fit files under the names the script expects.

```bash
vac=https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params
prefix=desi-bao-all_planck2018-lowl-TT-clik_planck2018-lowl-EE-clik
for tag in cam plik; do
  high=planck-NPIPE-highl-CamSpec-TTTEEE
  if [[ $tag == plik ]]; then high=planck2018-highl-plik-TTTEEE; fi
  dataset="${prefix}_${high}_planck-act-dr6-lensing"
  curl -fLsS "$vac/cobaya/base/$dataset/chain.margestats?p4e1=1" -o "$p/desi_${tag}_p4e1.margestats"
  curl -fLsS "$vac/iminuit/base/$dataset/bestfit.minimum?p4e1=1" -o "$p/desi_${tag}_p4e1.minimum"
done
"${cap[@]}" "$p/venv/bin/python" -B tools/cosmo_boltzmann/compare_trackE_desi.py \
  "$p/trackE_lcdm_validation.json" "$p" --output "$p/trackE_desi_comparison.json"
```

## 3. Everpresent-Λ pipeline (`tools/everpresent/`, P4-EV1)

Seed-marginalised test of Sorkin's everpresent Λ (Model 1 recursion, plus the smooth Model 2) against DESI DR2 BAO, DES-Dovekie SNe and the DESI Appendix-A (θ\*, ω_b, ω_bc) CMB prior. It runs in the P4-E1 environment (`/tmp/cosmo_tools/venv`, data under `/tmp/cosmo_tools`).

- `evlib.py`: background recursion and likelihood. `calibrate.py` and `validate_lcdm.py` check it against CLASS and the published DESI DR2 ΛCDM and w₀w_a fits. `lcdm_evidence.py` computes the ΛCDM evidence.
- `run_ev1.py`: plain Monte Carlo over seeds. `subset_sim.py` and `model2.py`: subset-simulation estimates of the seed-marginalised likelihood. `check_ss_vs_mc.py` checks subset simulation against brute-force MC.
- `check_das_completion.py` and `check_das_h0.py` cross-check against Das 2304.03819.
- `aggregate.py` and `make_tables.py` produce `results_ev1.json` and the note's tables.

Commands and caveats are in `research_notes/Phase 4/EV1_everpresent_lambda.md` §11. Raw per-α outputs from the production run are in `tools/everpresent/raw/`.
