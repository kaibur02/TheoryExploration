# P4-E2: Closure 1 / Closure 2 re-fit on the validated Track E pipeline (2026-12-07)

Status: done (with caveats below). Results: `tools/cosmo_boltzmann/trackE_refit_2026-12-07.json` (raw runner output copied into it).

## Method
- Pipeline: P4-E1 `tools/cosmo_boltzmann/run_trackE_clean.py` (patched CLASS, linear matter evolution for both closures). Likelihoods: planck-lite high-l TT/TE/EE (l>=30) + native SimAll lowE (l=2-29) + PR4 CMB-conditioned lensing, shared A_planck (1 +/- 0.0025), + DESI DR2 BAO (official covariance, 13 data) [+ DES-Dovekie SNe, 1820, analytic offset marginalisation]. Dataset labels: CMB = CMB+PR4 only; CMBBAO = (a); CMBBAOSN = (b).
- Six standard parameters (theta_s, omega_b, omega_cdm, ln10As, ns, z_reio) plus gamma_udiff. Optimiser Py-BOBYQA, 130 evaluations for the LCDM (gamma=0) baselines, 150 for the free-gamma Closure 2 fit (gamma in [-0.01, 0.01]), 95 for each fixed-gamma profile point, warm-started from the historical archive. Baselines are re-optimised per closure/dataset; the C1 and C2 gamma=0 baselines differ by 0.07-0.11 in chi2, which is the optimiser noise scale. Every optimiser run exited with BOBYQA flag 1 (evaluation cap reached), so all chi2 values are upper bounds on the true minima; treat differences below ~0.1-0.2 as noise.
- Profile grids (fixed in the runner): C2 gamma = -4e-4, 0, 2.5e-4, 4.5e-4, 6.5e-4, 9e-4, 1.07e-3 (CMB-only: -8e-4 ... 1.07e-3); C1 gamma = 0, 2e-7, 5e-7, 1e-6, 2e-6, 5e-6, 1.07e-3. Intervals are by linear interpolation on this coarse grid.
- Cost: 1913 s wall time, 9 workers, RSS about 0.2 GB per worker, inside a 4G cap. No reduction of restarts was needed. One start per fit (no multi-restart).
- Delta AIC = dchi2 + 2k, Delta BIC = dchi2 + k ln N, k = 1. N = number of data points: 613 plik-lite bins + 28 lowE multipoles + 9 lensing bandpowers = 650 (CMB), +13 BAO = 663, +1820 SNe = 2483. The A_planck prior term is not counted in N.

## Commands
```bash
cd /mnt/data/Projects/TheoryExploration-repo; p=/tmp/cosmo_tools; mkdir -p /tmp/theoryexp-E2
nohup systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 14400 nice -n 10 \
  $p/venv/bin/python -B tools/cosmo_boltzmann/run_trackE_clean.py --profiles --workers 9 \
  --output /tmp/theoryexp-E2/profiles.json > /tmp/theoryexp-E2/run.log 2>&1 &
```
The summary JSON was built from `/tmp/theoryexp-E2/profiles.json` by an inline Python script (Delta AIC/BIC and interpolations as defined above).

## Results: Closure 2 (gamma free, model minus LCDM, 1 extra parameter) [DERIVED HERE]
| Dataset | chi2 LCDM | chi2 C2 | Delta chi2 | Delta AIC | Delta BIC | gamma best fit (free fit) | sqrt(-Delta chi2) |
|---|---|---|---|---|---|---|---|
| CMB+PR4 only | 988.89 | 988.67 | -0.23 | +1.77 | +6.25 | -1.1e-3 | 0.5 |
| (a) CMB+PR4+DESI | 1006.53 | 1000.08 | -6.45 | -4.45 | +0.05 | +9.2e-4 | 2.5 |
| (b) (a)+DES SNe | 2641.31 | 2636.79 | -4.51 | -2.51 | +3.30 | +7.1e-4 | 2.1 |

Profile Delta chi2 vs gamma=0 (a): -4e-4: +6.55; 2.5e-4: -2.88; 4.5e-4: -4.62; 6.5e-4: -5.87; 9e-4: -6.44; 1.07e-3: -6.45. (b): -4e-4: +5.87; 2.5e-4: -2.47; 4.5e-4: -3.76; 6.5e-4: -4.50; 9e-4: -4.40; 1.07e-3: -4.07.

Intervals from the profile (Delta chi2 above the profile minimum = 1 and 3.84):
- (a): 68%: gamma > about 5.8e-4; 95%: gamma > about 2.3e-4. The profile is flat from 9e-4 to 1.07e-3 (grid edge), so no upper edge is determined by this grid. gamma = 0 sits 6.45 above the minimum, i.e. outside the 95% interval.
- (b): 68%: gamma > about 4.1e-4; 95%: gamma > about 7e-5. Upper edges are not bracketed (Delta chi2 still only 0.45 above minimum at 1.07e-3). gamma = 0 sits 4.51 above the minimum.
- The gamma < 0 side is disfavoured in both (+6.6 and +5.9 at -4e-4).

Per-probe chi2 split, Closure 2 free fit minus LCDM:
| Probe | (a) | (b) |
|---|---|---|
| plik-lite high-l | -2.36 | -2.11 |
| SimAll lowE | -1.42 | -0.84 |
| PR4 lensing | -0.68 | -0.55 |
| A_planck prior | -0.14 | -0.12 |
| DESI BAO | -1.83 (12.28 -> 10.45) | -2.37 (13.43 -> 11.06) |
| DES SNe | n/a | +1.47 (1634.63 -> 1636.10) |
| Total | -6.43 | -4.52 |

The improvement is spread over all probes rather than driven by one. The best fit shifts the background (a: H0 68.34 -> 69.08, Omega_m 0.3018 -> 0.2945, sigma8 0.809 -> 0.832; b: H0 68.23 -> 68.78, sigma8 0.809 -> 0.828). The SNe mildly prefer LCDM.

## Results: Closure 1 [DERIVED HERE]
Closure 1 best fit is gamma = 0 in every dataset (Delta chi2 rises monotonically with gamma; gamma >= 0 enforced). 95% upper limit from Delta chi2 = 3.84 (one-sided Delta chi2 = 2.71 in brackets):
- CMB+PR4: gamma < 7.7e-7 (5.5e-7).
- (a) CMB+PR4+DESI: gamma < 4.3e-7 (3.0e-7).
- (b) +DES SNe: gamma < 4.6e-7 (3.2e-7).
Delta chi2 at gamma = 1.07e-3 (the value tested in Phase 3): +1673, +1668, +1669 for CMB, (a), (b), i.e. about 41 sigma. The old ">41 sigma exclusion" is reproduced on the fixed pipeline (it is now computed with the validated inputs).

## Comparison with Phase 3 (old inputs, conditional per ERRATA)
- Old Closure 2: Delta chi2 = -4.55 (CMB+PR4+DESI), -3.11 (with DES SNe). New: -6.45 and -4.51. The Closure 2 preference **survived and grew modestly** (by 1.9 and 1.4 in Delta chi2) on the fixed pipeline; it is not an artefact that vanished.
- Significance: sqrt(6.45) = 2.5 sigma (a), 2.1 sigma (b) for one extra parameter (local, no look-elsewhere correction). Both are **below 3 sigma, so this is not evidence**. AIC mildly favours Closure 2 (-4.5, -2.5); BIC is neutral (+0.05) in (a) and disfavours it (+3.3) in (b). CMB alone shows no preference (-0.23).
- Closure 1: excluded at the same ~41 sigma at gamma = 1.07e-3, and the 95% limit is gamma < ~4e-7, consistent with the earlier exclusion.

## Caveats
- All optimiser runs hit the evaluation cap (flag 1), one start each; chi2 noise about 0.1. Profile grid is coarse; the C2 upper edge of the intervals and the exact gamma best fit (plateau 7e-4 to 1.1e-3) are not resolved. The profile grid stops at 1.07e-3 by construction in the runner.
- Linear matter evolution for Closure 2 (Halofit not run); the DESI-vs-CMB shifts in H0/sigma8 mean the preference partly reflects the Omega_m/H0 tension direction in this simplified model. Planck lensing is PR4-only with a Planck-conditioned approximation.
- Per AGENTS.md, gamma>0 values here are fit outputs of a phenomenological closure; no physical claim is made.

## Record updates (for manager to merge)
**JOURNAL.md entry (2026-12-07, P4-E2).** Base commit: see manager. Ran the prepared Closure 1/2 profile runner on the P4-E1 pipeline (1913 s, 9 workers, 4G cap). Closure 2 vs LCDM: Delta chi2 = -6.45 (CMB+PR4+DESI, gamma ~ +9e-4, Delta AIC -4.45, Delta BIC +0.05 with N=663) and -4.51 (with DES-Dovekie SNe, Delta AIC -2.51, Delta BIC +3.30, N=2483), about 2.5 and 2.1 sigma for one parameter; CMB alone -0.23. The Phase 3 preference (-4.55, -3.11) survived and grew slightly but remains below 3 sigma and is not evidence. Closure 1 best fit is gamma=0, 95% limit gamma < 4.3e-7 (a) / 4.6e-7 (b); Delta chi2 = +1668 (41 sigma) at gamma=1.07e-3. Optimiser caveats: all runs reached their evaluation cap, noise ~0.1. Files: `tools/cosmo_boltzmann/trackE_refit_2026-12-07.json`, `research_notes/Phase 4/E2_closure_refit.md`.

**ERRATA.md addition.** The Phase 3 Track E numbers (Closure 1 excluded >41 sigma; Closure 2 Delta chi2 = -4.55 and -3.11) were computed with the flawed inputs. Re-fit on the fixed pipeline (P4-E2): Closure 1 exclusion at gamma=1.07e-3 is reproduced (about 41 sigma; 95% limit 4.3e-7); Closure 2 Delta chi2 = -6.45 and -4.51 (2.5 and 2.1 sigma, not evidence). The older numbers can be marked superseded by these.

**HANDOVER.md row.** Track E: done (P4-E2) - Closure 2 preference 2.1-2.5 sigma on fixed pipeline, Closure 1 gamma < ~4e-7. Next: converge optimisation (multi-start, finer gamma grid beyond 1.07e-3), Halofit/nonlinear sensitivity, full-Plik/CamSpec high-l check, MCMC marginal posterior before any claim.

## Manager review (2026-12-07)
- **Convergence hole:** the refit's LCDM baseline on CMB+PR4+DESI has chi^2 = 1006.53, while the converged P4-E1 LCDM validation on the same data reached 1004.08 (Halofit there; this refit used linear matter). Part (up to ~2.4) of the Closure 2 Delta chi^2 = -6.45 may therefore be optimizer non-convergence of the baseline and/or the nonlinear-treatment difference, not model preference. All Closure 2 numbers in this note are **[CONJECTURE] / provisional** until a converged multi-start rerun with matched nonlinear treatment (queued as P4-E3).
- The Closure 1 exclusion (gamma < ~4e-7 at 95%) is robust to this caveat (Delta chi^2 of order +1668 at the old best fit).
- Context: published DESI DR2 interacting-vacuum fits of the same Q ∝ H rho_c class find beta = 3 gamma ≈ 0.0015 ± 0.0009 and Bayes factors disfavouring it (see L1_literature_position.md); this refit is a reproduction exercise, not a new claim.

## E3 converged results (2026-12-07)

### Likelihood and convergence rule

E3 uses the P4-E1 likelihood, synchronous-gauge Closure 2, one massive neutrino
with `m_ncdm = 0.06 eV`, and the same linear matter and lensing-potential
calculation for both models. The likelihood includes lensed primary spectra,
CMB-conditioned PR4 reconstruction with shared profiled calibration, and DESI
DR2 BAO. Dataset (b) adds DES-Dovekie with a marginalized magnitude offset.
The Planck primary–reconstruction covariance is treated as in E1.

- **[ESTABLISHED]** The Takahashi et al. Halofit recalibration used simulations
  near WMAP cosmologies, including constant-`w` dark energy. Its quoted
  calibration covers those simulated models. E3 uses linear matter because
  the calibration provides no validation for Closure 2's interacting CDM
  growth law. The resulting comparison is conditional on linear matter.
  [Takahashi et al., arXiv:1208.2701](https://arxiv.org/abs/1208.2701v2).
- **[DERIVED HERE]** At the archived E1 cosmology, rerunning Halofit gives
  total χ² = 1004.080128 and PR4 χ² = 8.657456. Switching to linear matter at
  the same cosmology, with calibration profiled again, gives 1006.613122 and
  9.626266, respectively. The changes are +2.532994 total, +0.968809 in PR4
  lensing, +1.531398 in lensed high-ℓ TTTEEE, +0.002501 in SimAll, +0.030286 in
  the calibration penalty, and zero in BAO. A change of settings already
  accounts for the scale of the E1–E2 discrepancy before reoptimization.
- Each fit uses four BOBYQA starts seeded from E1, E2 and two perturbations.
  Fixed-γ starts use the E2 profile's cosmology shifts and use nearby E3 fits
  for perturbations when available. E3 raises the initial evaluation cap to
  220 and polishes the leading two independent trajectories with a smaller
  trust region and a cap of 240. If they fail the agreement test, the runner
  polishes all four with a wider initial trust region and a cap of 260.
  The optimizer explores scaled coordinates
  with the high-ℓ amplitude–reionization correlation partly removed. The
  agreement criterion is a gap of at most 0.1 in total χ² between the best
  two independently initialized trajectories after polishing. The Halofit
  control must also reproduce or improve on the archived E1 result within 0.1
  before any nonzero-γ fits run. The free fits also receive two starts from
  distinct certified fixed-γ minima and are polished again.

### ΛCDM controls

**[DERIVED HERE]** All three baselines met the start-agreement criterion.

| Dataset | Matter treatment | Best total χ² | PR4 lensing χ² | Best-two gap |
|---|---|---:|---:|---:|
| (a) CMB+PR4+DESI | Halofit | 1004.07725 | 8.65825 | 0.00651 |
| (a) CMB+PR4+DESI | Linear | 1006.52524 | 9.27333 | 0.02247 |
| (b) (a)+DES-Dovekie | Linear | 2641.30244 | 9.14782 | 0.03721 |

**[DERIVED HERE]** After refitting dataset (a) separately in each setting,
linear minus Halofit is +2.44799 in total χ² and +0.61508 in PR4 lensing χ².
The Halofit control improves on E1 by 0.00288. The linear minima improve on
E2's linear ΛCDM baselines by just 0.00128 (a) and 0.00527 (b). At these
minima, the apparent E2 baseline deficit comes from the matter treatment.

### Closure 2 versus linear ΛCDM

**[DERIVED HERE]** Changes are Closure 2 minus ΛCDM. Closure 2 adds one
parameter. The BIC uses the nominal number of data values, comprising
613 plik-lite bins, 28 SimAll multipoles, 9 PR4 bandpowers, 13 DESI BAO
entries, and 1,820 SNe for dataset (b). The calibration prior is excluded
from that count. ΔAIC = Δχ² + 2 and ΔBIC = Δχ² + ln N.

| Dataset | N | χ² ΛCDM | χ² Closure 2 | Δχ² | ΔAIC | ΔBIC | 10³ γ best | 10³ β best |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| (a) | 663 | 1006.525 | 1000.019 | -6.506 | -4.506 | -0.009 | 0.999 | 2.997 |
| (b) | 2483 | 2641.302 | 2636.675 | -4.628 | -2.628 | +3.190 | 0.769 | 2.308 |

**[DERIVED HERE]** Approximate connected profile intervals use Δχ² = 1
and 3.84 above the best fit, with linear interpolation between sampled
points. The JSON records the endpoint brackets.

| Dataset | Fixed γ points passing | 68% interval for 10³ γ | 95% interval for 10³ γ |
|---|---:|---|---|
| (a) | 12 | [0.604, 1.320] | [0.226, 1.674] |
| (b) | 12 | [0.436, 1.138] | [0.083, 1.482] |

**[DERIVED HERE]** The per-probe χ² values at each joint minimum are
shown with the model-minus-baseline difference.

| Probe | (a) ΛCDM → Closure 2 (Δχ²) | (b) ΛCDM → Closure 2 (Δχ²) |
|---|---:|---:|
| plik-lite high-ℓ | 586.742 → 584.847 (-1.895) | 586.220 → 584.549 (-1.671) |
| SimAll lowE | 398.033 → 396.057 (-1.977) | 397.671 → 396.252 (-1.419) |
| PR4 lensing | 9.273 → 8.605 (-0.668) | 9.148 → 8.609 (-0.539) |
| A_planck penalty | 0.192 → 0.060 (-0.132) | 0.193 → 0.067 (-0.126) |
| DESI DR2 BAO | 12.285 → 10.450 (-1.834) | 13.454 → 11.139 (-2.315) |
| DES-Dovekie | n/a | 1634.617 → 1636.059 (+1.441) |

**[DERIVED HERE]** Fixed-γ profiles below use Δχ² relative to the corresponding
ΛCDM fit. All values and the full start accounting are in the checkpoint.

| 10³ γ (a) | Δχ² (a) | start gap (a) | 10³ γ (b) | Δχ² (b) | start gap (b) |
|---:|---:|---:|---:|---:|---:|
| -0.500 | +8.528 | 0.017 | -0.500 | +7.651 | 0.034 |
| 0.000 | +0.000 | 0.022 | 0.000 | +0.000 | 0.037 |
| 0.200 | -2.435 | 0.007 | 0.300 | -2.838 | 0.052 |
| 0.450 | -4.657 | 0.095 | 0.520 | -4.115 | 0.072 |
| 0.700 | -6.037 | 0.004 | 0.650 | -4.518 | 0.032 |
| 0.850 | -6.412 | 0.011 | 0.770 | -4.612 | 0.018 |
| 1.000 | -6.491 | 0.034 | 0.900 | -4.496 | 0.009 |
| 1.150 | -6.247 | 0.031 | 1.050 | -4.142 | 0.049 |
| 1.350 | -5.373 | 0.016 | 1.300 | -2.679 | 0.030 |
| 1.650 | -2.976 | 0.078 | 1.650 | +0.965 | 0.018 |
| 2.000 | +1.501 | 0.027 | 2.100 | +8.504 | 0.009 |
| 3.000 | +24.991 | 0.018 | 3.000 | +33.353 | 0.043 |

**[DERIVED HERE]** The largest best-two χ² gap among the 27 fits was 0.09471.
The free-fit gaps were 0.05690 (a) and 0.02552 (b). Their final minima also
beat the best fixed-grid solutions by 0.01457 and 0.01576. All 172
optimizer trajectories or polishing runs ended below their evaluation
caps. They used 4,655 objective evaluations in about 57 minutes of wall
time. The runs used one thread per solver process, at most five solvers at
once, and a 4 GiB memory cap. The full grid was completed.

**[DERIVED HERE]** The matched fit preserves E2's improvement. Δχ² changes
from −6.445 to −6.506 in (a), and from −4.514 to −4.628 in (b). DES-Dovekie
adds a +1.44 χ² penalty at the Closure 2 minimum. The one-parameter local
Wilks equivalents are about 2.55σ and 2.15σ, below the project's 3σ evidence
threshold. AIC favors Closure 2 in both fits. Nominal BIC is effectively
tied in (a) and favors ΛCDM in (b). The intervals and information criteria
are conditional on the matched linear likelihood and fixed neutrino mass.

### Comparison with DESI DR2 interacting-vacuum studies

- **[ESTABLISHED]** Both Li et al. papers define IΛCDM2 by
  $Q = \beta H\rho_c$ and place $-Q$ in the CDM continuity equation.
  The Track E CLASS patch uses `rho_c ∝ a^(-3(1+gamma))`, which gives
  `beta = 3 gamma` with the same sign. Both analyses use extended PPF at
  the perturbation level. The 2025/26 Tian-Nuo Li et al. analysis
  quotes marginal β = 0.0015 ± 0.0009 with Planck+DESI+DESY5 and
  0.0017 ± 0.0009 with PantheonPlus. Its IΛCDM2 log Bayes factors with DESY5
  are −7.51, −4.37 and −6.32 for Planck, ACT and SPT, respectively.
  [Tian-Nuo Li et al., §II.1 and Tables 2 and 3](https://arxiv.org/html/2510.11363v2).
- **[ESTABLISHED]** Hui Li et al. vary the neutrino mass and use extended PPF
  perturbations. Their marginal β is 0.0018 ± 0.0010 (CMB+DESI) and
  0.0015 ± 0.0010 (+DES-Dovekie). Their model-minus-baseline
  Δχ² at MAP is −0.97 and −0.20, and ΔDIC is −0.49 and +0.72, respectively.
  Hui Li et al. combine CamSpec, PR4 and ACT DR6 lensing. E3 uses plik-lite and
  PR4. The coupling conversion follows the background equation. The E3
  perturbation prescription uses a vacuum history homogeneous in CDM proper
  time.
  [Hui Li et al., Eqs. 1–4 and Tables 1–2](https://arxiv.org/html/2606.05005v1).
- **[ESTABLISHED]** Pan et al. parameterize the background by
  `rho_c ∝ a^(-3+delta0)`, so `delta0 = -3 gamma`. Their Planck+DESI fit
  reports Δχ² = +0.2, ΔAIC = +2.2 and ln B = −8.4. Across their data
  selections, ln B ranges from −9.0 to −6.5. Yang et al. use the same
  exponent convention in models with additional dark-energy equation-of-state
  freedom and also report unfavorable Bayes factors. Kashyap and Singh place
  $-Q$ in the CDM equation, so for $Q = \xi H\rho_c$,
  `xi = 3 gamma`. Their background data fit gives ξ = 0.0018 ± 0.0031,
  which converts to γ = 0.00060 ± 0.00103, with Δχ² = +0.5. Their
  perturbation-level correspondence selects homogeneous transfer.
  [Pan et al., Eq. 7 and Table 2](https://arxiv.org/html/2504.00994v3),
  [Yang et al., §§II and IV](https://arxiv.org/html/2608.21938v1),
  [Kashyap and Singh, Eqs. 3–5 and §§6–7](https://arxiv.org/html/2603.21675v2).

**[DERIVED HERE]** E3's best-fit β is 0.00300 (a) and 0.00231 (b), above
the marginal central values of 0.0018 and 0.0015 from Hui Li et al. The
E3 profile improvement is larger than their reported MAP improvement in
both datasets. E3 also retains the reduction in preference when adding
DES-Dovekie. The literature's likelihood choices, extended PPF,
neutrino-mass treatment and posterior summaries differ from this fit.
[Tian-Nuo Li et al.](https://arxiv.org/html/2510.11363v2),
[Hui Li et al.](https://arxiv.org/html/2606.05005v1).

### Reproduction

The [E3 checkpoint](../../tools/cosmo_boltzmann/trackE_converged_2026-12-07.json)
contains every start coordinate, fit and optimizer exit, along with the replay
and summary sources. It is updated atomically after each completed start or
polish. These commands extract the sources and write a separate result file.
Run from the repository root with the P4-E1 environment already set up.

```bash
scratch=$(mktemp -d /tmp/theoryexp-e3-replay.XXXXXXXX)
export TRACK_E_E3_OUTPUT="$scratch/results.json"
python3 -B - "$scratch" <<'PY'
import json
from pathlib import Path
import sys

archive = Path('tools/cosmo_boltzmann/trackE_converged_2026-12-07.json')
sources = json.loads(archive.read_text())['reproduction']
for key, filename in (('runner_source', 'fit_e3.py'), ('summary_source', 'summarize_e3.py')):
    (Path(sys.argv[1]) / filename).write_text('\n'.join(sources[key]) + '\n')
PY

fit_e3() {
    systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 \
        timeout 1800 nice -n 10 ionice -c3 /tmp/cosmo_tools/venv/bin/python \
        -B -u "$scratch/fit_e3.py" "$@"
}
fit_e3 baseline --workers 4
fit_e3 free --workers 5
fit_e3 grid --workers 5 --grid-from 1 --grid-to 4
fit_e3 grid --workers 5 --grid-from 4 --grid-to 7
fit_e3 grid --workers 5 --grid-from 7 --grid-to 10
fit_e3 grid --workers 5 --grid-from 10 --grid-to 12
fit_e3 refine --workers 5
systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 \
    timeout 1800 nice -n 10 ionice -c3 /tmp/cosmo_tools/venv/bin/python \
    -B "$scratch/summarize_e3.py" --save --require-full --replay
bash tools/run_all_verify.sh
```
