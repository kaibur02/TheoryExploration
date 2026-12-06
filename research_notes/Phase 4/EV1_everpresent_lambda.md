# EV1 — Seed-marginalised real-likelihood test of Sorkin's everpresent Λ against DESI DR2 BAO + DES-Dovekie SNe + CMB prior

Task P4-EV1 · 2026-12-07 (Australia/Perth) · base commit `91d789b` · status: **done** (compute reduced where stated) · code, raw results and logs in `tools/everpresent/`.

## 0. Result in one paragraph

**[DERIVED HERE]** With the original recursion (Model 1; Λ = 8πα·S/V, V = past-light-cone 4-volume, S a random walk in V) and a background-only likelihood (DESI DR2 BAO vector + covariance, DES-Dovekie SNe with M marginalised, DESI Appendix-A (θ\*, ω_b, ω_bc) prior; validated against published DESI DR2 ΛCDM and w₀w_a numbers), everpresent Λ is **decisively disfavoured but not mathematically excluded**:

- No history among 2·10⁵–10⁶ plain Monte-Carlo seeds per α (11 values of α from 10⁻³ to 10⁻¹; ω_bc, ω_b fitted per history) has Δχ² < +69 relative to ΛCDM (+74 in the production run); the median Δχ² is ≈ 7·10⁴ and the 5th percentile 4·10³–3·10⁴ (α ≤ 0.0075). The fraction with Δχ² < 4 or < 0 is 0 in every plain-MC sample (< 1.5·10⁻⁵ per seed at 95 %).
- The seed-marginalised likelihood (the look-elsewhere-free quantity), estimated by subset simulation and checked against brute force where it can be (P down to 10⁻⁵), gives a Bayes factor against ΛCDM of **B ≈ 4·10⁻¹¹ (mean of replicates) to 1.2·10⁻¹⁰ (largest replicate)** for a log-uniform prior α ∈ [10⁻³, 10⁻¹] (integral covers α ≤ 0.015; α ≥ 0.02 contributes negligibly, see §6/§10). Replicates scatter by many orders of magnitude (log₁₀B from −15 to −9 at α = 0.01, −11.5 to −9.6 at α = 0.0075); the quoted numbers are the model-favourable end.
- Per α: **α ≤ 0.003 excluded** (B ≈ 7·10⁻²⁴ at α = 0.003; below that only a conservative bound B ≲ 10⁻⁷ was resolved, the trend is ≪ 10⁻²⁴); α = 0.005 B ≈ 4·10⁻¹³; **α = 0.0075–0.01 is the least disfavoured, B ≈ 10⁻¹⁰–5·10⁻¹⁰**, P(Δχ² < 4) ≈ 10⁻¹⁵–4·10⁻¹⁴, P(Δχ² < 0) ≈ 6·10⁻¹⁷–4·10⁻¹⁵ (histories that fit better than ΛCDM exist, with that prior probability); α = 0.015 B ≲ 10⁻²⁶ (bound); α ≥ 0.02: valid (non-crashing) histories have probability ≤ 10⁻³ and the ones found are Λ-dominated at all epochs (Δχ² ≳ 10¹¹).
- The Phase 1 "Δχ² ≥ 87" was a best-of-N number (consistent with +74…+300 here for N ~ 3·10⁵) and not a bound; the correct inference is the Bayes factor above, which is stronger than Phase 1 claimed, but of a different kind.
- Model 2 (smooth Gaussian-process Ω_Λ(ln a) with tanh map, effective model) is much less disfavoured: α̃-marginal B ≈ 10⁻⁴ (peak B ≈ 5·10⁻⁴ at α̃ ≈ 0.5), P(Δχ² < 0) ≈ 10⁻⁹. It still needs a ~10⁻⁹-probability draw to fit.


## 1. Sources (verified through `export.arxiv.org`, 2026-12-07)

- **[ESTABLISHED]** Model 1 originates in M. Ahmed, S. Dodelson, P. B. Greene, R. Sorkin, *Everpresent Λ*, [astro-ph/0209274](https://arxiv.org/abs/astro-ph/0209274) (API title "Everpresent Lambda", 2002-09-13). The text read here gives: V(t) = (4π/3)∫dt′a³(t′)[∫dt″/a(t″)]³ (their eq. 3), δN_i = V(t_{i+1}) − V(t_i), ρ_Λ,i+1 = (S_i + α ξ_{i+1}√δN_i)/(N_i+δN_i) (eq. 5), Friedmann equation H² = (ρ_m+ρ_r+ρ_Λ)/3 with 8πG = 1 (eq. 6), runs terminated when ρ_tot < 0 ("H² < 0 crash"), α ≈ 0.01–0.02 viable.
- **[ESTABLISHED]** The modern restatement that fixes the α convention used here: S. Das, *Aspects of Everpresent Λ (I)*, [arXiv:2304.03819](https://arxiv.org/abs/2304.03819) (eqs. 4.4–4.12: S_i = S_{i−1} + α√(V_i−V_{i−1}) ξ_i/G, Λ_i = 8πG S_i/V_i), and *(II): Cosmological Tests of Current Models*, [arXiv:2307.13743](https://arxiv.org/abs/2307.13743) (eqs. 2.1–2.4; also contains the Model 2 summary and the published full-CMB result that the best Model 1 realisations are > 150 in χ² worse than ΛCDM). Model 2 originates in N. Zwane, N. Afshordi, R. Sorkin, *Cosmological tests of Everpresent Λ*, [arXiv:1703.06265](https://arxiv.org/abs/1703.06265) (ID/title verified via the API; its content was **not** read, the implementation follows the description in Das I §5.4.1, eq. 5.8).
- **[ESTABLISHED]** DESI DR2: [arXiv:2503.14738](https://arxiv.org/abs/2503.14738): BAO vector/covariance (the files pinned by P4-E1 in `tools/README.md`, SHA-256 re-checked), the CMB compression prior (θ\*, ω_b, ω_bc) of Appendix A (eqs. A1, A2), and the comparison numbers of Tables 4–6.

## 2. Model 1 as implemented (every choice)

Units: H₁₀₀ = 100 km s⁻¹ Mpc⁻¹/c; E² = H²/H₁₀₀²; τ̂ = τH₁₀₀; V̂ = VH₁₀₀⁴; Λ̂ = Λ/H₁₀₀². Code: `tools/everpresent/evlib.py` (`run_m1`).

| Choice | Value | Why / status |
|---|---|---|
| Λ law | Λ_i = 8π S_i/V_i, S_{i+1} = S_i + α √(V_{i+1}−V_i) ξ_{i+1}, ξ iid N(0,1), V in Mpc⁴, S in Mpc² | Das I eqs. 4.11–4.12 / Das II eq. 2.2; α ≡ Das's α. Its relation to the α printed in ADGS eq. 5 (units ħ=c=m_p=1, "8πG = 1") is **[CONJECTURE]** (a unit-convention factor was not resolved). The grid α ∈ [10⁻³, 10⁻¹] covers more than a factor 5 around the viable range of either paper. |
| Volume | V = (4π/3)∫ dτ′ a⁴(τ′)(τ−τ′)³, evolved through the four moment integrals ∫a⁴τ′ʲdτ′ (j = 0–3) (Das I eq. 4.5), trapezoid in each cell | past-light-cone 4-volume since the big bang; the pre-start part is computed, not assumed |
| Friedmann equation | only the first equation (ADGS §II); E² = (ω_γ+ω_ur)a⁻⁴ + ω_ν(a) + ω_bc a⁻³ + Λ̂/3 | flat; photons T = 2.7255 K, N_ur = 2.0328, one 0.06 eV ncdm (T_ν = 0.71611 T) with the exact Fermi–Dirac density, i.e. the CLASS settings of P4-E1 |
| Start | a_start = 10⁻⁴ (z ≈ 10⁴), Λ = 0 before; V₀ from the matter+radiation universe integrated from a = 10⁻⁹ (analytic radiation start) | same as Das I §5.2 (z ≈ 10⁴; "volume calculated with matter and radiation only") |
| S₀ | S(a_start) = 0, i.e. Λ(a_start) = 0 (the walk starts at V₀) | Das I's S₀ = 0 choice; the most favourable (least early noise). Variant S₀ = α√V₀ ξ₀ (walk from the big bang) tested in §6. |
| Time step | log-uniform a-grid, 6300 nodes on [10⁻⁹, 1], 2800 cells after a_start (304/e-fold); Λ constant per cell and updated at the cell end; dτ by trapezoid | the crash fraction depends on the step (Das I §5.2); the reproduction in §3 is at this resolution; sensitivity: 3600 nodes, a_start = 3·10⁻⁴ (§6) |
| Crash | E² ≤ 0 at either end of any cell ⇒ history abandoned (ADGS/Das) | main statistics: crashed = likelihood 0 (the model has no prediction there). The conditional-on-completion value is also tabulated. |
| Parameters | α, seed (the ξ vector, marginalised), (ω_bc, ω_b) (nuisance, shared with ΛCDM). H₀ is an output | In Model 1 h is not free: it follows from ω_bc and the history. |
| Early Λ | ρ_Λ(a ≥ a_start) enters r_s, r_d, z-integrals, D_M(z\*) | recombination/drag-epoch redshifts use the HS/EH fitting formulae of (ω_b, ω_bc) only [CONJECTURE: negligible feedback of Λ on freeze-out] |
| Perturbations | none (no established theory); likelihood is background-only | the CMB enters only through the compression prior |

## 3. Cross-checks of the implementation against published numbers

All **[DERIVED HERE]** by scripts below; comparators **[ESTABLISHED]** (read in the PDF text).

| Quantity (Ω_m h² = 0.14, S₀ = 0, a_start = 10⁻⁴) | Published (Das I §5.1–5.2, Fig. 2/3) | Here |
|---|---|---|
| completed fraction, α = 0.005 / 0.01 / 0.012 (10⁴ seeds) | 9990 / 3228 / 535 per 10⁴ = 0.999 / 0.3228 / 0.0535 | constant Δτ = 2 Mpc grid: 0.998 / 0.323 / 0.061; log-a grid of this note (304/e-fold): 0.9996 / 0.326 / 0.049 (`check_das_completion_output.txt`; finer grids lower the 0.01 and 0.012 fractions, 0.5 Mpc: 0.29 / 0.04, i.e. ±15 % step dependence) |
| zero-DE H₀ and H₀⁴V | 37.7 km/s/Mpc; 0.033 | 37.5; 0.0338 |
| H₀ peak of completed runs in σ below 72 km/s/Mpc, α = 0.005 / 0.01 / 0.012 | 7.9 / 3.44 / 2.74 | 7.96 / 3.68 / 3.10 (`check_das_h0_output.txt`) |

An equal-a grid with n = 10⁴ steps (a = i/n) does **not** reproduce the published fractions (0.67 / 0.15 / 0.04); its first cells double a and are coarse. The published values are reproduced on constant-Δτ and fine log-a grids, so Das's Fig. 2 was presumably not made with that grid.

## 4. Likelihood (background-only) and its validation

Code: `evlib.py`. Data: DESI DR2 all-tracer BAO vector + covariance (13 entries, pinned files, `load_bao`), DES-Dovekie 1820 SNe with STAT+SYS inverse covariance, same row parsing as `run_trackE_clean.load_sn` (μ = 5log₁₀[(1+z_hel) D_M(z_HD)] + 25, absolute magnitude marginalised analytically), CMB: DESI Appendix A Gaussian prior on (θ\*, ω_b, ω_bc) with the printed covariance.

- r_s, D_M from the stored H(a) by trapezoid on the 6300-node grid: integrator agrees with CLASS to ≤ 3·10⁻⁶ in D_M(z), H(z) and r_s(z_rec) at fixed z (`calibrate_output.txt`).
- z\* (Hu–Sugiyama) and z_d (Eisenstein–Hu) fits are not accurate in absolute terms, so r\* and r_d are multiplied by calibration factors fixed at the Planck-2018 base-ΛCDM best fit (100θ\* = 1.04110; r_d = CLASS rs_drag = 147.097 Mpc) with local linear corrections in (ω_b, ω_bc) fitted to CLASS (rms residual 6·10⁻⁷ in θ\*, 5·10⁻⁶ in r_d over ω_bc ± 0.005, ω_b ± 6·10⁻⁴, h ∈ [0.64, 0.72]; σ_θ\*/θ\* = 2.5·10⁻⁴).
- **Choice flagged:** the printed Appendix A mean θ\* = 0.01041 is rounded (±5·10⁻⁶ = ±2σ_θ\*). The central value 0.010411 (DESI eq. 16 / Planck 100θ\* = 1.04110) is used. With 0.01041 the ΛCDM χ² moves by +0.21 and the w₀w_a Δχ² by −0.16 (`validate_lcdm_output.txt`).

| Validation fit (`validate_lcdm.py`) | Published (DESI DR2) | Here |
|---|---|---|
| ΛCDM, BAO only, r_d free | Ω_m = 0.2975 ± 0.0086; χ² = 10.2 (13−2 dof) | Ω_m = 0.2958 (+0.0088 −0.0085); χ² = 10.28 |
| ΛCDM, BAO + (θ\*, ω_b, ω_bc) prior | no row; full-CMB DESI+CMB: Ω_m = 0.3027 ± 0.0036, H₀ = 68.17 ± 0.28; BAO+BBN+θ\*: 0.2967 ± 0.0045, 68.45 ± 0.47 | Ω_m = 0.2992 (0.3006 incl. massive ν), h = 0.6838 |
| w₀w_aCDM − ΛCDM, BAO + prior | Δχ²_MAP = −8.0; w₀ = −0.43 ± 0.22, w_a = −1.72 ± 0.64, Ω_m = 0.353 ± 0.022, H₀ = 63.7 (+1.7 −2.2) (posterior means) | Δχ² = −7.69; w₀ = −0.45, w_a = −1.62, Ω_m = 0.349, h = 0.6375 |
| + DES-Dovekie SNe (no published match; DESI+CMB+DESY5 Δχ² = −21.0 uses different SNe and the full CMB) | — | ΛCDM χ² = 1649.87 (BAO 12.39, CMB 2.61, SN 1634.87); w₀w_a Δχ² = −10.57 |

The ΛCDM minimum 1649.871 (h = 0.68235, ω_b = 0.02238, ω_bc = 0.14015) is the reference for every Δχ² below.

## 5. Statistics: what is computed and how the look-elsewhere effect is handled

Definitions. Δχ² ≡ χ²_total(history, ω_bc, ω_b; α) − 1649.871, the ΛCDM joint minimum (3 free parameters h, ω_bc, ω_b; the SN offset M is marginalised in both). For Model 1, h is an output.

1. **Plain Monte Carlo** (`run_ev1.py`): for each α, N seeds (ξ vectors; common random numbers across α). Stage A evaluates every completed history at the CMB-prior mean (ω_bc, ω_b) = (0.14208, 0.02223) (BAO + θ\*; SNe for the subset passing |θ\*/θ\*₀−1| < 2 %, χ²_BAO < 150). Stage B refines the two nuisance parameters of (i) a random subsample of 100 completed histories per 2500 seeds (unbiased Δχ² distribution) and (ii) every history with Δχ²_{BAO+SN} < 250 (Newton iteration on a 6-point stencil; each trial point recomputes the whole history). Reported per α: completion fraction, median / 5th percentile of the refined Δχ² of the subsample, the best Δχ² over *all* refined histories, the number with Δχ² < 4 and < 0.
   - The "best of N" statistic is **not** a test statistic: it improves with N and α-grid size, and is what the Phase 1 "Δχ² ≥ 87" claim was (see §9). It is reported only descriptively.
2. **Seed-marginalised likelihood** L(α) = E_ξ,x [exp(−Δχ²/2)] over the prior of the noise (iid N(0,1)) and of the nuisance parameters, with crashed histories contributing 0 (`L_uncond`); `L_cond` = same conditional on completion = L_uncond/p_c. Marginalising over seeds is, by construction, immune to the look-elsewhere effect: no seed is "selected"; every seed counts with its prior weight and its likelihood. The nuisance prior is uniform on ω_bc ∈ [0.130, 0.155], ω_b ∈ [0.0215, 0.0230] (the same for both models, so the dependence cancels in the Bayes factor). L(α) ≤ 1 requires Δχ² ≥ 0; histories with Δχ² < 0 do occur in the tail.
3. **ΛCDM reference** Z_ΛCDM = E_prior[exp(−Δχ²/2)] over the same ω box and h ∈ U[0.5, 0.9]: 5.88·10⁻⁵ (Laplace; 5.89·10⁻⁵ by 21³ grid quadrature, `lcdm_evidence_output.txt`). The posterior is far inside the prior (σ_h = 0.0029, σ_ωb = 1.2·10⁻⁴, σ_ωbc = 6.1·10⁻⁴). B(α) = L(α)/Z_ΛCDM; the h-prior width (0.4) enters Z_ΛCDM linearly (h ∈ U[0.6, 0.8] would double all B).
4. **Why plain MC cannot give L(α)**: at α = 0.01 the best of 10⁵–3·10⁵ seeds has Δχ² ≈ +70…+250 and the weight exp(−Δχ²/2) is dominated by seeds that are ~10⁻¹⁰–10⁻¹⁵ rare. L is therefore estimated by **subset simulation** (multilevel splitting; `subset_sim.py`): N = 3000 chains, level probability p₀ = 0.2, pCN moves on ξ (2800 coordinates) and random-walk moves on (ω_bc, ω_b), 10 MCMC steps per level, thresholds c_j = p₀-quantile of the current population, P(Δ<c_j) = p₀ʲ, L = Σ_j P_{j−1}·⟨e^{−Δ/2}·1(Δ ≥ c_j)⟩_{level j−1} + P_J⟨e^{−Δ/2}⟩_J. It also gives the tail probabilities F(c) = P(Δχ² < c) (including crashes), in particular F(4) and F(0).
   - **Validation [DERIVED HERE]** (`check_ss_vs_mc.py`, 6·10⁵ prior draws at α = 0.01): counts with Δχ² < 3000 / 1650 / 840 / 475 / 250: MC 1100 / 252 / 34 / 6 / 0 vs subset-simulation expectation 1038 / 268 / 36 / 5.6 / 0.5.
   - **Limitation, stated plainly:** below F ≈ 10⁻⁹ (Δχ² ≲ 60) independent replicates disagree by many orders of magnitude (e.g. at α = 0.01: log₁₀L_uncond = −13.1, −15.4, −19.4 for three replicates; individual levels deviate far more): the pCN step shrinks to ~0.4 % per move and the populations lose genealogical diversity. The replicate spread is therefore reported as is, and the arithmetic mean / maximum over replicates is used (the estimator is unbiased in expectation, and subset simulation of multi-modal sets tends to under-estimate, so the maximum is the model-favourable summary). Agreement between replicates at F ≳ 10⁻⁹ is within a factor ~10.
   - **Crash-penalty mode** (`--crash-mode`, used for α = 0.015 only): crashed histories get the finite response 10⁹ + 10⁸(1 − crash step/N_steps) so that subset simulation also climbs the completion probability; it is a heuristic (it failed for α ≥ 0.03: the population converged on histories that crash at the last node, which are not connected to the S > 0 completion region, so those runs were discarded and their logs are not part of the results).
5. **α-marginalised Bayes factor**: B = (1/ln 100) ∫ L(α)/Z_ΛCDM d ln α, log-uniform prior on α ∈ [10⁻³, 10⁻¹]; trapezoid in ln α on the grid.

## 6. Results: Model 1

All Δχ² are relative to the ΛCDM joint minimum 1649.871; "completed" = no H² < 0 crash; Δχ² includes the nuisance fit (ω_bc, ω_b) per history. N = seeds generated.

### 6a. Distribution of Δχ² per α (plain Monte Carlo, `run_ev1.py`)

| alpha | generated | completed (p_c) | median dchi2 | 5th pct | best dchi2 (all) | # dchi2<4 / <0 | frac<4 (subsample) |
|---|---|---|---|---|---|---|---|
| 0.001 | 200000 | 200000 (1) | 7.46e+04 | 3.17e+04 | 7881.0 | 0 / 0 | 0 |
| 0.002 | 200000 | 200000 (1) | 7.42e+04 | 1.02e+04 | 3913.5 | 0 / 0 | 0 |
| 0.003 | 200000 | 200000 (1) | 7.38e+04 | 6.79e+03 | 2208.4 | 0 / 0 | 0 |
| 0.005 | 200000 | 199918 (1) | 7.44e+04 | 4.83e+03 | 297.9 | 0 / 0 | 0 |
| 0.0075 | 200000 | 177043 (0.885) | 9e+04 | 4.28e+03 | 73.8 | 0 / 0 | 0 |
| 0.01 | 300000 | 98391 (0.328) | 1.21e+05 | 4.03e+03 | 246.6 | 0 / 0 | 0 |
| 0.015 | 600000 | 399 (0.000665) | 2.25e+05 | 2.89e+03 | 415.5 | 0 / 0 | 0 |
| 0.02 | 1000000 | 0 (0) | — | — | — | 0 / 0 | — |
| 0.03 | 1000000 | 1 (1e-06) | 1.92e+11 | 1.92e+11 | 191812621388.0 | 0 / 0 | 0 |
| 0.05 | 1000000 | 35 (3.5e-05) | 1.87e+12 | 7.33e+11 | 407459798664.0 | 0 / 0 | 0 |
| 0.1 | 1000000 | 1206 (0.00121) | 1.42e+13 | 4.65e+12 | 1978619766939.4 | 0 / 0 | 0 |

(Subsample = 100 random completed histories per 2500 seeds, refined; "best" = minimum over all refined histories (subsample + all histories with Δχ²_{BAO+SN} < 250); "# Δχ²<4 / <0" counts over all refined histories. For α ≥ 0.03 the completed histories are Λ-dominated at all epochs with Δχ² ~ 10¹¹–10¹³; α = 0.02: no completed history in 10⁶ seeds. The completion fraction p_c is non-monotonic: it falls to ≲ 10⁻⁶ at α ≈ 0.02–0.03 and rises again (1.2·10⁻³ at α = 0.1) because for Λ ≫ H² the crash criterion reduces to "S stays > 0".)

**Look-elsewhere:** these best-of-N values are descriptive only. For α = 0.01 the best value moved from +69 (10⁵ seeds, earlier exploratory run, same code) to +247 (a different 3·10⁵ seeds): the minimum is a noisy extreme of a heavy tail, not a parameter-independent bound.

### 6b. Seed-marginalised likelihood L(α) = E[exp(−Δχ²/2)] and Bayes factor (subset simulation, `subset_sim.py`)

| alpha | reps | L_uncond mean [min, max] | B = L/Z_LCDM | P(dchi2<4) | P(dchi2<0) | c_last |
|---|---|---|---|---|---|---|
| 0.001 | 1 | 1.00e-300 [1.00e-300, 1.00e-300] | 1.70e-296 | — | — | 4023.5 |
| 0.002 | 1 | 1.41e-153 [1.41e-153, 1.41e-153] | 2.40e-149 | — | — | 914.2 |
| 0.003 | 1 | 3.88e-28 [3.88e-28, 3.88e-28] | 6.60e-24 | 1.45e-28 | 6.46e-30 | -4.8 |
| 0.005 | 2 | 2.15e-17 [3.06e-18, 3.99e-17] | 3.66e-13 | 1.88e-17 | 2.06e-18 | -5.7, -5.0 |
| 0.0075 | 3 | 5.67e-15 [1.86e-16, 1.54e-14] | 9.65e-11 | 2.12e-15 | 6.54e-17 | -4.1, -4.1, -4.6 |
| 0.01 | 3 | 2.61e-14 [4.10e-20, 7.80e-14] | 4.45e-10 | 3.63e-14 | 3.82e-15 | -4.4, 1.8, -4.3 |
| 0.015 | 1 | 3.72e-41 [3.72e-41, 3.72e-41] | 6.32e-37 | — | — | 71.0 |

(Columns: L_uncond = prior-predictive likelihood with crashes counted as 0, mean [min, max] over independent replicates (3 for α = 0.0075 and 0.01, 2 for 0.005, 1 otherwise); B = L/Z_ΛCDM with Z_ΛCDM = 5.88·10⁻⁵; P(Δχ² < 4), P(Δχ² < 0) = mean over replicates of the subset-simulation tail estimates (unreliable to ~ orders of magnitude, §5); c_last = final threshold of each replicate. α = 0.001 and 0.002 were stopped at c ≈ 4000 and 900 (jmax 20/22): L is then unresolved and only the bound L ≤ Σ P_{j−1}e^{−c_j/2} + P_J e^{10} (assuming Δχ² ≥ −20) is meaningful: L(0.002) ≲ 9·10⁻¹², L(0.001) ≲ 2·10⁻¹⁰ (B ≲ 1.6·10⁻⁷ and 4·10⁻⁶); the trend (α = 0.003: 4·10⁻²⁸) makes these absurdly conservative. α = 0.015 was run in "crash-penalty" mode (§10) and stopped at c = 71: L ≲ 4·10⁻⁴¹ estimated, ≲ 4·10⁻³¹ as a bound.)

Per-replicate log₁₀L_uncond: α = 0.005: −17.5, −16.4; α = 0.0075: −13.8, −15.7, −14.9; α = 0.01: −15.4, −19.4, −13.1.

**α-marginalised Bayes factor** (log-uniform prior on α ∈ [10⁻³, 10⁻¹], trapezoid in ln α over the covered range [10⁻³, 0.015]; α ≥ 0.02 not resolved, set to 0 by [CONJECTURE]): L_marg = 2.4·10⁻¹⁵ (mean replicates) / 7.0·10⁻¹⁵ (max replicate) → **B = 4.1·10⁻¹¹ / 1.2·10⁻¹⁰** (`results_ev1.json: alpha_marginal`). A flat prior on α ∈ [0, 0.02] would put most prior weight in the excluded α < 0.005 range and give a smaller B; ΛCDM's h-prior width (0.4) and the box prior enter linearly, so ±1 dex of prior choices leave the verdict unchanged.

**Why the numbers look like this [CONJECTURE]:** for the Brownian path S(V) to build ρ_Λ ≈ 0.7ρ_c today costs ∼ exp(−κ/α²) with κ ∼ Λ̂²V̂/(128π²) ≈ 2·10⁻⁴ (rises steeply with α: L rises 10 decades from α = 0.003 to 0.005), while at larger α the early-time Ω_Λ(a) must be cancelled to |Ω_Λ| ≲ 10⁻² for 7 e-folds (θ\*, r_d) and the crash probability grows (p_c = 0.33 at 0.01, 7·10⁻⁴ at 0.015): L peaks at α ≈ 0.0075–0.01.

## 7. Sensitivity (subset simulation, α = 0.01, single replicate each; baseline replicates: log₁₀L = −15.4, −19.4, −13.1)

| variant | L_uncond | B | comment |
|---|---|---|---|
| 3600 nodes (174/e-fold) | 1.3·10⁻¹⁶ | 2.3·10⁻¹² | p_c = 0.355 |
| a_start = 3·10⁻⁴ | 1.2·10⁻²¹ | 2·10⁻¹⁷ | later start suppresses; p_c = 0.50 |
| S₀ = α√V₀ ξ₀ ("walk" from the big bang) | 2.6·10⁻¹³ | 4.4·10⁻⁹ | most model-favourable variant tried (≈ 10³ above baseline; within replicate scatter) |

None moves B within many orders of magnitude of 1. A finer grid (12600 nodes) was not run (the plain crash fraction changes by ≈ 15 %, §3).

## 8. Model 2 (optional; `model2.py`)

**[ESTABLISHED]** Core Model 2 definition verified directly against the primary source N. Zwane, N. Afshordi, R. D. Sorkin, *Cosmological Tests of Everpresent Λ*, [arXiv:1703.06265v4](https://arxiv.org/abs/1703.06265) (DOI `10.1088/1361-6382/aadc36`, §2.2, eqs. 2.9–2.10; audited 2026-12-07 in task P4-EV1b): $\hat{\Omega}_{de}(\lambda)$ is a zero-mean Gaussian random process in $\lambda = \ln a$ with kernel $\langle\hat{\Omega}_{de}(\lambda_1)\hat{\Omega}_{de}(\lambda_2)\rangle = \alpha^2 \exp[-\mu(\lambda_1-\lambda_2)^2/2]$ (eq. 2.9; Das `2304.03819` eq. 5.8 renames $\alpha \to \tilde{\alpha}$) and $\Omega_{de}(\lambda) = \tanh[\hat{\Omega}_{de}(\lambda)]$ (eq. 2.10) in flat FRW ($E^2 = (\text{matter}+\text{radiation})/(1-\Omega_\Lambda)$).

### 8a. Primary-source audit (`1703.06265v4` vs `model2.py` and §8)

| Item | Primary source (`1703.06265v4`) | `model2.py` / EV1 §8 | Status |
|---|---|---|---|
| GP kernel & coordinate | Zero-mean GP on $\lambda = \log(a)$ (natural log; correlation time $\text{Hubble Time}/\sqrt{\mu}$), $\langle\hat{\Omega}_{de}(\lambda_1)\hat{\Omega}_{de}(\lambda_2)\rangle = \alpha^2 e^{-\mu(\lambda_1-\lambda_2)^2/2}$ (§2.2, eq. 2.9) | Zero-mean GP on $\lambda = \ln a$, $K = \tilde{\alpha}^2 \exp(-\tfrac{1}{2}\mu(\lambda_1-\lambda_2)^2)$ (`model2.py` L22, L36) | **MATCH** |
| Normalisation of $\tilde{\alpha}$ | $\langle\hat{\Omega}_{de}(\lambda)^2\rangle = \alpha^2$ (eq. 2.9; prose after eq. 2.10 slips "variance $\alpha$", but eq. 2.9 and §3's check at $\alpha=0.8824$ — typical $|\Omega_{de}|\approx\tanh(0.8824)=0.71$ and $P(|\Omega_{de}|<0.25)=\operatorname{erf}(\operatorname{atanh}(0.25)/(\alpha\sqrt{2}))=22.8\%\approx 23\%$ — confirm $\sigma=\alpha$). Renamed $\tilde{\alpha}$ in Das `2304.03819` eq. 5.8. | $\langle\hat{\Omega}^2\rangle = \tilde{\alpha}^2$ (`model2.py` L36) | **MATCH** ($\tilde{\alpha}\equiv\alpha_{\rm ZAS}$) |
| Mapping to $\Omega_\Lambda$ & FRW | $\Omega_{de}(\lambda) = \tanh[\hat{\Omega}_{de}(\lambda)] \in (-1,1)$ (§2.2, eq. 2.10), flat FRW with $\Omega_{de}=\rho_{de}/\rho_c < 1$ | $\Omega_\Lambda = \tanh(\hat{\Omega})$, $\hat{\Lambda} = 3B\Omega_\Lambda/(1-\Omega_\Lambda)$, $E^2 = B/(1-\Omega_\Lambda)$ (`evlib.py:m2_arrays`) | **MATCH** |
| Coherence parameter $\mu$ | Second independent **free** $\mathcal{O}(1)$ parameter varied in CosmoMC (§2.2, §3 Table 1 best fit $\mu=0.9804$ at $\alpha=0.8824$). The value `1.108` does not appear in `1703.06265v4` (it is from Das `2304.03819` Fig. 9). | **Fixed** to $\mu = 1.108$; only $\tilde{\alpha}$ is scanned and marginalised (`model2.py` default `--mu 1.108`) | **MISMATCH** (free vs fixed slice; no prior on $\mu$ stated in source) |
| GP domain, $a_{\rm start}$, discretisation | No $a_{\rm start}$ cutoff or $[\lambda_{\min}, 0]$ domain stated; §2.2 eq. (2.11) Fourier-samples "a set of frequencies" (Fig. 3 caption: "1000 $\omega$'s sampled", no $\omega_{\min},\omega_{\max}$). Fig. 1 plots to $z=10^4$; §7 also applies Model 2 at BBN ($z\sim 10^9$). Note: eq. (2.11) prints $e^{-\omega^2/(4\mu)}\sqrt{\pi/\mu}$, off by a factor of 2 in $\mu$ from the exact FT of eq. (2.9) ($e^{-\omega^2/(2\mu)}\sqrt{2\pi/\mu}$). | $a_{\rm start}=10^{-4}$ ($\Omega_\Lambda=0$ for $a<10^{-4}$, which freezes 16.9% of $r_*$ and 16.6% of $r_d$), GP on $[\ln 10^{-4}, 0]$, 80-point KL decomposition (eigenvalues $>10^{-9}w_{\max}$, rank 24 at $\mu=1.108$), cubic spline. Samples eq. (2.9) directly in real space. | **NOT-STATED-IN-SOURCE** |
| Priors & perturbations | No prior bounds stated for $(\alpha,\mu)$; §2.3/§3 use CAMB quintessence perturbations ($c_s^2=1$) for full CMB + BAO | Log-uniform $\tilde{\alpha}\in[0.03, 3]$, background-only likelihood (explicit EV1 scope, §10) | **NOT-STATED-IN-SOURCE** (priors) / EV1 scope (background-only) |

### 8b. Subset-simulation results (fixed $\mu = 1.108$, $a_{\rm start} = 10^{-4}$, $N = 2500$, 24 KL modes)

Same likelihood, nuisance box and subset simulation as Model 1. Single/double replicates:


| α̃ | replicates | L [min, max] | B = L/Z_ΛCDM | P(Δχ²<4) | P(Δχ²<0) | final threshold c |
|---|---|---|---|---|---|---|
| 0.03 | 1 | < 1e-30 (unresolved) | — | — | — | 2560.0 |
| 0.1 | 1 | 1.3e-69 [1.3e-69, 1.3e-69] | 2.1e-65 | — | — | 182.3 |
| 0.2 | 1 | 2.4e-19 [2.4e-19, 2.4e-19] | 4.1e-15 | — | — | 5.6 |
| 0.3 | 2 | 2.3e-17 [1.2e-18, 4.6e-17] | 4.0e-13 | — | — | 10.8, 12.8 |
| 0.5 | 1 | 3.1e-08 [3.1e-08, 3.1e-08] | 5.4e-04 | 7.8e-09 | 3.6e-09 | -6.9 |
| 0.7 | 1 | 1.1e-08 [1.1e-08, 1.1e-08] | 1.9e-04 | 4.7e-09 | 1.3e-09 | -7.4 |
| 1.0 | 2 | 1.4e-08 [1.4e-09, 2.7e-08] | 2.4e-04 | 4.2e-09 | 1.8e-09 | -6.7, -6.0 |
| 1.5 | 1 | 8.6e-10 [8.6e-10, 8.6e-10] | 1.5e-05 | 9.3e-10 | 1.4e-10 | -7.1 |
| 2.0 | 1 | 7.7e-09 [7.7e-09, 7.7e-09] | 1.3e-04 | 1.4e-09 | 7.0e-10 | -7.6 |
| 3.0 | 2 | 3.6e-10 [1.6e-10, 5.6e-10] | 6.1e-06 | 1.7e-10 | 5.5e-11 | -7.1, -7.1 |

α̃-marginal (log-uniform [0.03, 3] at fixed $\mu = 1.108$): L = 5.6·10⁻⁹, **B ≈ 9.5·10⁻⁵** (ln B ≈ −9.3). The tail reaches Δχ² < 0 with probability ≈ 10⁻⁹ (F0 ≈ 1.3–3.6·10⁻⁹ at α̃ = 0.5–1): Model 2 histories can mimic the evolving-dark-energy preference of DESI (Δχ²_{w₀w_a} = −10.6 here), but only for a ~10⁻⁹ fraction of draws; α̃ ≲ 0.3 and α̃ ≳ 3 are strongly suppressed.

**Sensitivity checks at $\tilde{\alpha} = 1.0$ [DERIVED HERE]** (single replicate each, $N = 2500$, `nmcmc = 8`; baseline $\mu = 1.108, a_{\rm start} = 10^{-4}$ has 2 replicates $L \in [1.4\times 10^{-9}, 2.7\times 10^{-8}]$, mean $1.4\times 10^{-8}$, $B = 2.4\times 10^{-4}$):
- ZAS Table 1 $\mu = 0.9804$ (`a_start = 1e-4`, KL rank 23, `m2sens_mu0.9804_a1.0_r0.json`): $L = 8.34\times 10^{-9}$, $B = 1.4\times 10^{-4}$, $P(\Delta\chi^2<4) = 1.9\times 10^{-9}$, $P(\Delta\chi^2<0) = 8.8\times 10^{-10}$, $c_{\rm last} = -7.45$. Squarely inside the baseline replicate range, so fixing $\mu = 1.108$ vs $\mu = 0.9804$ does not change the conclusion; the table above is not re-run (a full 2D $(\tilde{\alpha},\mu)$ marginalisation has no source-specified prior on $\mu$).
- Earlier GP start $a_{\rm start} = 10^{-6}$ (`mu = 1.108`, KL rank 34, `m2sens_astart1e-6_a1.0_r0.json`, freezing $<0.2\%$ of $r_*$): $L = 1.75\times 10^{-9}$, $B = 3.0\times 10^{-5}$, $P(\Delta\chi^2<4) = 6.8\times 10^{-10}$, $P(\Delta\chi^2<0) = 2.1\times 10^{-10}$, $c_{\rm last} = -7.24$. Still within the baseline replicate range (at the lower end, consistent with releasing early-time modes during $r_*, r_d$).


## 9. Comparison with the Phase 1 claim

| | Phase 1 (`bridge_calc.py`, ERRATA E-6) | This task |
|---|---|---|
| Statistic | minimum over sampled seeds of Δχ² (BAO + θ\*, no SNe), "Δχ² ≥ 87" read as a bound | seed-marginalised likelihood and Bayes factor; best-of-N reported only descriptively |
| Audit (A1 #9) | sampled penalties +79.4 (quick) / +86.6 (full); not a bound | consistent: best refined Δχ² of 2·10⁵–6·10⁵ histories per α is +74 (α = 0.0075), +247 (0.01), +298 (0.005), +415 (0.015), +2.2·10³ (0.003), with SNe and fitted ω_bc, ω_b |
| Nuisance | ω_bc, ω_b fixed at the CMB means | fitted per history (and marginalised) |
| Seeds | 6000 (full) per α, α ≤ 0.01, two start epochs | 2·10⁵–10⁶ plain seeds per α + subset simulation (≈ 1.2·10⁷ history evaluations over the baseline runs) over 11 α values |
| Verdict | "excluded, Δχ² ≥ 87" | **not excluded as an absolute statement** (histories with Δχ² < 0 exist, with prior probability ~ 10⁻¹⁵–10⁻¹⁷ at the most favourable α), but **decisively disfavoured**: B ≲ 10⁻¹⁰ (mean 4·10⁻¹¹) vs ΛCDM |

The Phase 1 number happens to be the right order of magnitude for the *best of a few 10⁵ histories*, but the inference drawn from it was wrong in kind (a best-of-N minimum is neither a bound nor a test), and its size was a seed-count artefact: the best Δχ² keeps improving as N grows (it is a noisy extreme: α = 0.01 gave +69 and +247 in two different 10⁵–3·10⁵-seed samples), and reaching Δχ² < 4 takes ≳ 10¹⁴ seeds at the most favourable α. The right quantity is the weighted tail, which here gives the Bayes factor above.

## 10. Caveats and what this does *not* show

- **Background only.** Everpresent Λ has no established perturbation theory; the CMB enters through the DESI compression prior (θ\*, ω_b, ω_bc), which already assumes standard pre-recombination physics. Das II's full-CMB MCMC (Planck likelihoods, 10⁵ seeds) reached Δχ² > 150 for the best Model 1 realisations; this note's number is a different quantity (marginal likelihood) but points the same way **[ESTABLISHED]** for the comparator.
- **Model-specific choices** (§2): a_start, S₀ = 0, step size, crash treatment, α-convention, the box prior on (ω_bc, ω_b) and the h-prior of ΛCDM. Variation of those moves log₁₀B by a few orders (§6), never by the ~10 needed to rescue the model.
- **Tail estimation.** Beyond F ≈ 10⁻⁹ the subset-simulation estimates carry replicate-to-replicate scatter of many orders of magnitude (§5); the quoted B is the model-favourable end (largest replicate). A [CONJECTURE]-level cross-check: the replicate-consistent tail F(Δχ²<60) ≈ (0.3–3)·10⁻¹⁰ combined with a tail exponent F ∝ c^s, s ≥ 5 (≥ 10 independent constraints) gives L ≲ F(60) Γ(s+1) 30⁻ˢ ≲ 2·10⁻¹⁵, i.e. B ≲ 3·10⁻¹¹.
- **α ≥ 0.02** is not resolved by subset simulation: completion requires the walk to stay positive (probability 10⁻⁶–10⁻³, increasing again for α ≳ 0.05 because the crash criterion degenerates to sign(S) when Λ ≫ H²), and those completed histories are Λ-dominated at all epochs (all completed histories found by plain MC at α ≥ 0.03 have χ²_BAO(x₀) > 1.3·10⁵, refined Δχ² ≥ 10¹¹). No finite upper bound on L at α ≥ 0.02 is derived here; negligible weight is **[CONJECTURE]**, supported by the monotone fall of L from α ≈ 0.0075 to 0.015 (≳ 8 orders) and by the MC minima.
- **Model 2** is an effective model. Its core equations are now checked against 1703.06265v4 (§8a, P4-EV1b). μ is fixed at 1.108 rather than marginalised, and the GP domain and a_start are not stated in the source; single-replicate checks of both fall inside the replicate range; it is smooth, has no crashes and about 24 effective degrees of freedom, and is a much weaker-prior alternative.
- Not run: `bash tools/run_all_verify.sh` (no existing file was changed; the new tools are outside that suite).

## 11. Reproduction

```bash
cd /mnt/data/Projects/TheoryExploration-repo
py=/tmp/cosmo_tools/venv/bin/python           # P4-E1 environment (numpy, scipy, classy, cobaya); data under /tmp/cosmo_tools
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cap=(systemd-run --user --scope -q -p MemoryMax=3G -p MemorySwapMax=0)
"${cap[@]}" $py tools/everpresent/calibrate.py                 > tools/everpresent/calibrate_output.txt
"${cap[@]}" $py tools/everpresent/validate_lcdm.py             > tools/everpresent/validate_lcdm_output.txt
"${cap[@]}" $py tools/everpresent/lcdm_evidence.py             > tools/everpresent/lcdm_evidence_output.txt
NSEED=10000 "${cap[@]}" $py tools/everpresent/check_das_completion.py > tools/everpresent/check_das_completion_output.txt
"${cap[@]}" $py tools/everpresent/check_das_h0.py              > tools/everpresent/check_das_h0_output.txt
# plain Monte Carlo (one process per alpha; <= 10 in parallel)
"${cap[@]}" $py tools/everpresent/run_ev1.py --alpha 0.0075 --nseed 200000 --subsample 100 --cut 150 --out mc_0.0075.npz
# subset simulation (Model 1 / Model 2); replicate = --rep; sensitivity: --ntot 3600, --astart 3e-4, --s0 walk
"${cap[@]}" $py tools/everpresent/subset_sim.py --alpha 0.0075 --rep 0 --npop 3000 --nmcmc 10 --jmax 50 --out ss_m1_0.0075_r0.json
"${cap[@]}" $py tools/everpresent/model2.py --alphat 1.0 --rep 0 --npop 2500 --nmcmc 8 --jmax 45 --stop -6 --out ss_m2_1.0_r0.json
$py tools/everpresent/check_ss_vs_mc.py 0.01 600000 ss_m1_0.01_r0.json > tools/everpresent/check_ss_vs_mc_output.txt
python3 tools/everpresent/aggregate.py MC_DIR SS_DIR tools/everpresent/results_ev1.json
python3 tools/everpresent/make_tables.py tools/everpresent/results_ev1.json
```

Run logs and per-α raw outputs were kept under `/tmp/theoryexp-EV1/` (not in git); `results_ev1.json` holds the aggregated numbers.

## 12. Files

- `tools/everpresent/evlib.py` (engine: grid, Model-1 recursion, distances, likelihood), `run_ev1.py` (plain MC + nuisance refinement), `subset_sim.py` (subset simulation), `model2.py`, `lcdm_evidence.py`, `aggregate.py`, `make_tables.py`.
- Validation/cross-check scripts with saved stdout: `calibrate.py` (+`calibration.json`, `calibrate_output.txt`), `validate_lcdm.py` (+`.json`, `_output.txt`), `check_das_completion.py`, `check_das_h0.py`, `check_ss_vs_mc.py` (each with `_output.txt`/`.json`), `lcdm_evidence_output.txt`/`.json`.
- Results: `tools/everpresent/results_ev1.json` (aggregated), `tools/everpresent/raw/ss/*.json` (every subset-simulation run, per-level thresholds and probabilities). The plain-MC `.npz` files (12 MB) are not stored; they are deterministic (`--key 20261207`, chunk 0).
- Compute: ≈ 2.5 h wall on ≤ 12 processes (cap 3 GB each); ≈ 1.2·10⁷ history evaluations in the baseline subset simulations, ≈ 5.7·10⁶ plain-MC seeds. Reduced relative to the full wish list: ≤ 3 replicates per α, no 12600-node grid run, α ≥ 0.02 not resolved by subset simulation.

## Record updates (for manager to merge)

Nothing in `JOURNAL.md`, `ERRATA.md`, `HANDOVER.md`, `README.md`, reports or other notes was edited.

- **JOURNAL.md** (2026-12-07, base `91d789b`): *P4-EV1, seed-marginalised real-likelihood test of everpresent Λ.* New `tools/everpresent/` (Model 1 recursion, DESI DR2 BAO + DES-Dovekie SNe + (θ\*, ω_b, ω_bc) prior likelihood validated against DESI DR2 ΛCDM/w₀w_a numbers; Model 1 completion fractions and H₀ distribution reproduce Das 2304.03819 Figs 2–3 numbers; plain MC 2·10⁵–10⁶ seeds per α and subset simulation). Found: Bayes factor vs ΛCDM B ≈ 4·10⁻¹¹–1.2·10⁻¹⁰ (α-marginal), per-α peak B ≈ 10⁻¹⁰–5·10⁻¹⁰ at α = 0.0075–0.01, α ≤ 0.003 excluded; best plain-MC Δχ² ≥ +69; histories with Δχ² < 0 exist at prior probability 10⁻¹⁵–10⁻¹⁷; Model 2 B ≈ 10⁻⁴. Caveat: replicate scatter of many orders of magnitude in the deep tail. Files: this note and `tools/everpresent/`.
- **HANDOVER.md**: add/flip row "P4-EV1 everpresent Λ vs DESI DR2 + SNe + CMB prior: done (decisively disfavoured, B ≲ 10⁻¹⁰; not a hard exclusion)"; the L1 "rank 2" target is done. Next tracks unchanged except that follow-ups listed below are available.
- **ERRATA.md** (E-6 addendum, optional): the retracted "Δχ² ≥ 87" is replaced by the seed-marginalised statement in §0/§9 of this note: it is not a bound; the best-of-N penalty is +69…+300 for N ~ 10⁵–10⁶; the Bayes factor is ≲ 10⁻¹⁰.
- **README.md / `tools/README.md`**: add a §3 "Everpresent-Λ pipeline" listing the scripts of §12 and the reproduction block of §11.
- **L1_literature_position.md** P1 row: "DESI test apparently new" can be updated to "first seed-marginalised real-likelihood test: this note (EV1)".
- Suggested follow-ups: (i) full-CMB (CLASS/CAMB with Λ(a) tabulated) check of the few histories with Δχ² < 10 from subset-simulation populations (Das II found > 150 in χ² for the best full-CMB Model 1 histories); (ii) longer MCMC / more replicates (or an annealed-importance-sampling cross-check) to remove the deep-tail scatter; (iii) Model 2 definition against 1703.06265 itself.

## Record updates EV1b (for manager to merge)

Nothing in `JOURNAL.md`, `HANDOVER.md`, or `ERRATA.md` was edited.

- **JOURNAL.md** (2026-12-07, base `8e8f44c`): *P4-EV1b, Model 2 primary-source audit against Zwane–Afshordi–Sorkin (`1703.06265v4`).* Verified `1703.06265v4` via `export.arxiv.org` API and read the LaTeX/PDF source (§2.2, eqs. 2.9–2.11; §3 Table 1). Core Model 2 equations — zero-mean GP kernel on $\lambda=\ln a$ with $\langle\hat{\Omega}_{de}(\lambda_1)\hat{\Omega}_{de}(\lambda_2)\rangle = \alpha^2 e^{-\mu(\lambda_1-\lambda_2)^2/2}$ (eq. 2.9), $\tilde{\alpha}\equiv\alpha_{\rm ZAS}$ normalisation, and $\Omega_{de}=\tanh(\hat{\Omega}_{de})$ (eq. 2.10) — **MATCH** `model2.py` and are relabelled **[ESTABLISHED]** in EV1 §8. Found one **MISMATCH** in parameter status ($\mu$ is a free $\mathcal{O}(1)$ parameter in `1703.06265v4` with Table 1 best fit $\mu=0.9804$, whereas EV1 §8 fixes $\mu=1.108$ from Das `2304.03819` Fig. 9 with no prior on $\mu$ stated in the primary source) and **NOT-STATED-IN-SOURCE** items ($a_{\rm start}=10^{-4}$, GP domain $[\ln 10^{-4}, 0]$, discretisation, and parameter priors). Single-replicate sensitivity checks at $\tilde{\alpha}=1.0$ (`mu=0.9804`: $B=1.4\times 10^{-4}$; `a_start=1e-6`: $B=3.0\times 10^{-5}$) fall inside the baseline replicate range $[2.4\times 10^{-5}, 4.6\times 10^{-4}]$, so the main §8 table was not re-run. Fixed the `arXiv:1704.?` docstring typo and added `--astart` to `tools/everpresent/model2.py`. Files: `research_notes/Phase 4/EV1_everpresent_lambda.md` (§8 + this block), `tools/everpresent/model2.py`, `tools/everpresent/raw/ss/m2sens_*.json`.
- **HANDOVER.md**: under P4-EV1 (or follow-ups), note that the Model 2 definition is now verified against `1703.06265v4` (P4-EV1b done: eqs. 2.9–2.10 **[ESTABLISHED]**; fixed $\mu=1.108$ slice and $a_{\rm start}=10^{-4}$ sensitivity checked).
- **ERRATA.md**: no erratum needed (no Model 2 formula error or headline number change; EV1 §1's "content was not read" note can be updated by the manager if desired).

