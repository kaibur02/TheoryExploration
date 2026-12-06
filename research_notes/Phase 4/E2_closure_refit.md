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
