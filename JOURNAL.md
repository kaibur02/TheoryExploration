# Project journal

The story of the project, one dated entry per task (Australia/Perth dates). Newest at the bottom. For the current state read `HANDOVER.md`; for corrections read `ERRATA.md`.

## Backfill: Phases 1–3 (all on 2026-12-06, before this journal existed)

Reconstructed from git history (`7167854` → `2071aea`). Most of this work was done by a Gemini worker.

- **Phase 1 — Bridging theories of cosmic origin** (`d48dbd6`–`64ba252`). Surveyed six threads (quantum gravity programs, early-universe cosmology, emergent spacetime/holography, problem of time and the arrow of time, cosmological constant/dark energy), fact-checked 70 claims against arXiv, and picked one candidate bridge: in Henneaux–Teitelboim unimodular gravity Λ is conjugate to 4-volume time, which might act as the observer clock in the Chandrasekaran–Longo–Penington–Witten (CLPW) de Sitter algebra ("unimodular observer clock", UOC). Tested Sorkin's everpresent-Λ against DESI DR2 BAO + CMB and reported it excluded.
- **Phase 2 — Unimodular observer clock proofs** (`c5afcfd`–`ac3abaa`). Tracks A–D: nonlinear version of the clock map, FRW/inflation extension, a unified Λ↔volume picture via Iyer–Wald 3-form charges, and a GSL/data-falsifier study with DESI/Euclid forecasts.
- **Phase 3 — Extensions** (`08e8534`–`2071aea`). Tracks E–H: modified-CLASS perturbation fits of unimodular matter→Λ diffusion to Planck + PR4 lensing + DESI DR2 + DES SNe; shockwave scrambling and heavy-clock algebra; bi-unimodular sequestering algebra; audit of a causal-set Gauss–Bonnet paper. Boltzmann tools and the CLASS patch were committed to `tools/`.

Three phases in one day of agent time means much of this has not been independently checked. The next step is an audit.

## 2026-12-06 — New manager; worker rules; validity audit started
- A new manager (Claude) took over coordination. Added `AGENTS.md` (worker rules: claim labels, evidence rules, records, report block) and this journal.
- Started an independent audit of Phases 1–3: do the verification scripts actually compute what they claim, do the cited arXiv papers exist and say what is attributed to them, and are the headline numbers reproducible. Results will be logged below and in `ERRATA.md`.


## 2026-12-07 — R1, Phase 1–3 audit applied

- Base commit `256c4fd`. Applied the three audit ledgers to the three reports, affected research notes, README, HANDOVER and new ERRATA.
- The audit reproduced the classical geometry and canonical maps, the linear first-law coefficient, the sampled everpresent-Λ penalties and the fit values or evaluations of the current code.
- The universal everpresent-Λ bound and finite nonlinear widths for the audited unbounded supports fell. The quantum-algebra identifications remain conjectural. Track D forecast and Track E likelihood interpretations are conditional.
- The audits recorded nine verifier passes. R1 used text-only checks because the suite reruns fits.

## 2026-12-07 — P4-E1 Track E likelihood and solver validation

- Base commit `bfbcf1f`. Replaced the inherited joint-posterior τ penalty with released Planck 2018 SimAll EE and loaded the pinned DESI DR2 BAO vector and covariance in release order. Selected CMB-conditioned PR4 lensing with shared Planck calibration.
- Rebuilt patched and pristine CLASS in separate directories under `/tmp/cosmo_tools`. **[DERIVED HERE]** The first exact comparison exposed arithmetic drift in the inherited γ=0 background expression. After restoring the upstream γ=0 expression, all 135 checked output arrays agreed exactly across matched synchronous and Newtonian runs. Closure 2 γ=0.001 passed the finite matter-era growth, direct-potential and gauge-conversion checks.
- **[DERIVED HERE]** Two 145-evaluation starts and a 110-evaluation refinement reached their caps in about 11 minutes total. The final refinement on the corrected build lowered the objective by 0.00083. The best point has H₀ = 68.3641, Ωₘ = 0.301541, σ₈ = 0.806933 and BAO χ² = 12.1431. All three parameters are within 0.73 published posterior widths of both the Table 5 baseline and the full-Plik VAC alternative. The independent Cobaya BAO calculation agrees to better than 10⁻¹⁰. The Closure 1 and 2 profiles are deferred. [Reproduction commands](tools/README.md#reproduction), [DESI DR2 Table 5](https://arxiv.org/html/2503.14738v3#S6.T5).
- The P4-E1 setup, physics checks, DESI comparison and all nine checks in `bash tools/run_all_verify.sh` passed.
- Updated `tools/cosmo_boltzmann/`, `tools/README.md`, `HANDOVER.md`, `ERRATA.md`, and this journal. The historical fit archive was preserved.

## 2026-12-07 — P4-M1, concrete mathematical errors in Tracks A, C, F (and G widths)

- Base commit `bfbcf1f`-era working tree (manager commits). Fixed verifier and note text for E-23, E-25, E-26 (partial), E-34, E-38, E-39, E-52, E-53, E-58 (partial), E-59; E-9 only re-labelled.
- **[DERIVED HERE]** Track A: Λ moments with the explicit UV regulator S_min>0 (σ_Λ/Λ_min=0.06384414 at S_max=20, S_min=1; 1/S+4/S² at larger S_max); without it the mean grows as ln(1/S_min) and the second moment as 1/S_min. The oriented flux is recomputed component by component: the corrected primitive gives dA₃=+ε, the old one −ε; Stokes flux with outward-normal-first orientation equals ∫ε. The old test passed only because it compared magnitudes. The Euclidean HT ensemble term is not derived (only I_EH=−S_dS).
- Track C: the verifier now varies the sourced Jordan-frame action of 1505.01492 Eq. (7) (arXiv API and PDF checked; footnote 1 excludes graviton loops). Surviving statement: matter vacuum energy drops out of ρ_eff at fixed κ² and fluxes. Nothing about graviton loops, quantum algebra or UOC.
- Track F: sharp truncated Gaussian deficit log₁₀(1−K)=−543.616885620 by stable tails (the earlier −543.5795 was a tail approximation); its clock-time and Λ moments diverge. A tapered Gaussian×sin(π·π/S) gives finite ΔπΔs=0.500000, σ_Λ/Λ_min=0.04003, log₁₀(1−K)=−549.4936.
- Track G (task-listed E-58, E-59): multi-scale residual isolates the 3/S² Λ coefficient; flux-ratio check relabelled a consistency identity, with computed sign and lower-bound caveats.
- Failure along the way: first Track C patch duplicated the script body (caught on run); fixed. Files: Track A, C verifiers, notes, outputs and JSON; Track F, G verifiers, notes, outputs and JSON; ERRATA.md; this entry. HANDOVER.md untouched.


## 2026-12-07 — P4-L1 literature position (Gemini)
- (base `038bb89`). Verified 51 arXiv records via `export.arxiv.org` API and INSPIRE-HEP citation intersections. Found no 4D HT-clock CLPW construction, but 4D $SO(1,3)$/edge-mode requirements (`2511.00622`, `2601.07910`) strongly obstruct a pure global zero-mode clock, and 2D HT boundary clocks (`2601.07911`) plus variable-$\Lambda$ observer algebras (`2308.03663`) are published. Found Track E Closure 2 ($Q\propto H\rho_c$) and Track D.1 GSL superseded by 2025–2026 DESI DR2 papers (`2504.00994`, `2510.11363`, `2606.05005`, `2603.21675`, `2611.13269`), which disfavor $Q\propto H\rho_c$ by Bayes factor ($\ln\mathcal B\approx -4.4$ to $-9.0$). Recommended pivoting to: (1) a 4D zero-mode clock obstruction theorem, (2) a seed-marginalized everpresent-$\Lambda$ DESI DR2 test (no prior DESI fit found), and (3) a unified Track E closure + $\delta Q=0$ + $\sum m_\nu$ test. Added `research_notes/Phase 4/L1_literature_position.md`.
- Manager spot-checked six of the load-bearing IDs (2603.21675, 2504.00994, 2511.00622, 2601.07910, 2611.13269, 2308.03663) against the arXiv API: they exist and their abstracts match the attributed content. Decision: Phase 4 pivots to (1) a 4D zero-mode clock no-go theorem, (2) a real-likelihood everpresent-Λ test, and treats the Track E Closure 2 refit as a reproduction of published IΛCDM results rather than a new finding.

## 2026-12-07 — P4-E2 Closure 1/2 refit on the fixed pipeline (Sonnet)
- Re-ran Closure 1/2 global fits and gamma profiles on the P4-E1 pipeline (planck-lite + SimAll lowE + PR4 lensing + DESI DR2, ± DES SNe). Closure 1 remains excluded (gamma < ~4.3e-7 at 95%). Closure 2 gave Delta chi^2 = -6.45 (CMB+PR4+DESI) and -4.51 (+SNe), below 3 sigma, with Delta BIC ≈ 0 and +3.3.
- Manager review found the LCDM baseline in this refit 2.45 in chi^2 worse than the converged P4-E1 LCDM fit (optimizer evaluation caps; linear vs Halofit matter). The Closure 2 numbers are therefore provisional; a converged multi-start rerun (P4-E3) is queued. Files: `research_notes/Phase 4/E2_closure_refit.md`, `tools/cosmo_boltzmann/trackE_refit_2026-12-07.json`.

## 2026-12-07 — P4-C1, citation audit completion (Gemini) (E-8, E-16, A3 inventory)
- Base commit `a7c3f5b`. Audited all 470 previously `UNCHECKED` rows of `audit/A3_citations_data.md` (389 arXiv abstracts via Atom API, 81 DOI/external records via Crossref/NTRS): **367 OK, 12 MISMATCH, 10 OVERSTATED, 81 UNCHECKABLE** (0 UNCHECKED remain).
- Applied 25 surgical text fixes across `reports/Bridging theories of cosmic origin.md` and six Phase 1 research notes (closing E-16 and abstract-level E-8, with proposed ERRATA E-70–E-80 queued in `audit/A3_citations_data.md`).
- Files touched: `audit/A3_citations_data.md`, `reports/Bridging theories of cosmic origin.md`, and six Phase 1 notes in `research_notes/Bridging theories of cosmic origin/`.

## 2026-12-07 — P4-EV1, seed-marginalised real-likelihood test of everpresent Λ (Sonnet)
- Base `91d789b`. New `tools/everpresent/`: Model 1 recursion (Λ = 8πα·S/V), background likelihood with DESI DR2 BAO + DES-Dovekie SNe + DESI Appendix-A (θ\*, ω_b, ω_bc) prior. Validation: BAO-only ΛCDM Ω_m = 0.2958, χ² = 10.28 (DESI: 0.2975, 10.2); w₀w_a − ΛCDM Δχ² = −7.69 (DESI: −8.0); completion fractions and H₀ distribution match Das 2304.03819.
- **[DERIVED HERE]** Plain MC (2·10⁵–10⁶ seeds per α, 11 α values): no history with Δχ² < +69. Seed-marginalised likelihood by subset simulation (checked against brute force down to P ≈ 10⁻⁵): α-marginal Bayes factor B ≈ 4·10⁻¹¹–1.2·10⁻¹⁰; α ≤ 0.003 excluded; least disfavoured α = 0.0075–0.01 (B ≈ 10⁻¹⁰–5·10⁻¹⁰). Model 2 (smooth GP, definition from a secondary source) B ≈ 10⁻⁴. Closes ERRATA E-6: the Phase 1 "Δχ² ≥ 87" was a best-of-N number, not a bound.
- Manager review: the test asks the right question (marginal likelihood, so no look-elsewhere selection) and the likelihood reproduces published DESI numbers. Weak point, stated in the note: below P ≈ 10⁻⁹ subset-simulation replicates disagree by many orders of magnitude, so B is an order-of-magnitude statement; α ≥ 0.02 is set negligible by argument, not computed. Background-only: the CMB enters as a compressed prior.
- Files: `research_notes/Phase 4/EV1_everpresent_lambda.md`, `tools/everpresent/`.

## 2026-12-07 — P4-EV1b, Model 2 checked against its primary source (Gemini)
- Base `8e8f44c`. Read Zwane–Afshordi–Sorkin `1703.06265v4` §2.2 (eqs. 2.9–2.10). The GP kernel on ln a, the α̃ normalisation and Ω_Λ = tanh(Ω̂) match `model2.py`; they are now [ESTABLISHED] in EV1 §8a.
- One mismatch: μ is a free parameter in the source (best fit 0.9804) but EV1 fixes it at 1.108, following Das. The GP domain and a_start are not stated in the source.
- [DERIVED HERE] Single-replicate checks at α̃ = 1 (μ = 0.9804: B = 1.4·10⁻⁴; a_start = 10⁻⁶: B = 3.0·10⁻⁵) fall inside the baseline replicate range, so the headline numbers are unchanged. A μ-marginalised Bayes factor was not computed.
- Files: EV1 note §8/§8a/§10, `tools/everpresent/model2.py` (docstring, `--astart`), `tools/everpresent/raw/ss/m2sens_*.json`.

## 2026-12-07 — P4-D1, next research directions (Gemini)
- Base `8e8f44c`. Ranked six checkable directions, with 58 arXiv IDs verified through the API (the manager spot-checked three). The top two:
  - T2: can 4D HT 2-form corner edge modes or charged (2+1)-d membranes (`2305.02349`, `2610.28719`) escape the T1 no-go?
  - B1: the first real-data and perturbation test of Hallam–Magueijo bimodular gravity (`2511.13562`). It is a unimodular model with a frame-dependent phantom crossing, the feature DESI DR2 hints at.
- Others ranked: quantised 4-form fluxes in sequestering; everpresent-Λ full-CMB and AIS hardening; unimodular quantum cosmology; δQ=0 diffusion with free Σm_ν.
- Manager decision: run B1 in stages. First a background fit with the validated EV1 likelihood; then linear stability by a different model, only if the fit is competitive; then CLASS. T2 waits for the T1R verdict.

## 2026-12-07 — P4-E3, matched and converged Closure 2 comparison

- Base `87f9fdb`. Matched the matter treatment at linear order, verified the original E1 Halofit reference directly, and reoptimized all ΛCDM controls before varying γ.
- [DERIVED HERE] Halofit ΛCDM reached χ² = 1004.077. Refitting with linear matter increased total χ² by 2.448 and PR4 lensing χ² by 0.615. At the E1 cosmology before refitting, the increases were 2.533 and 0.969. The new matched linear ΛCDM baselines improve on E2 by 0.0013 without SNe and 0.0053 with SNe.
- [DERIVED HERE] All 12 grid points per dataset and both free fits passed the 0.1 best-two criterion. Δχ² is −6.506 (CMB+PR4+DESI, γ = 0.0009991) and −4.628 (+DES-Dovekie, γ = 0.0007692), close to E2. Both profiles have closed 68% and 95% intervals. ΔAIC is −4.51 and −2.63 and nominal ΔBIC is −0.01 and +3.19 with N = 663 and 2483. The 4 GiB runs completed in about 57 minutes without reducing the grid.
- Checked the sign and factor of three against both Li et al. papers, and recorded the per-probe differences, comparisons and replay commands in `research_notes/Phase 4/E2_closure_refit.md`. Saved the checkpoint and reproducibility sources in `tools/cosmo_boltzmann/trackE_converged_2026-12-07.json` and updated `HANDOVER.md` and this journal.
- Manager review: the test is valid; both models use the same linear-matter treatment, and every fit passed the best-two agreement check. My E2 caveat was only half right. E2's ΛCDM baseline was already converged for linear matter (1006.525 vs 1006.527). The 2.45 gap to P4-E1 came from Halofit vs linear matter, not from the optimizer. The E2 Δχ² stands. This is a reproduction of published IΛCDM (Q ∝ Hρ_c), below 3σ, with ΔBIC ≈ 0 to +3. Open: nonlinear corrections for the interacting model.

## 2026-12-07 — P4-T1R, referee review of the T1 no-go theorems (Codex)
- Base `87f9fdb`. Verdicts: T1 and T2 NEEDS-FIX, T3 SOUND-BUT-KNOWN (established operator theory), T4 WRONG as stated (its singular primitive omits an inner-boundary flux that cancels the claimed monopole term), T5 SOUND for the stated frozen-coordinate flow. **[DERIVED HERE]** The explicit second-order Λ terms cancel from the closed-slice Taub charges. All six load-bearing citations were checked. File: `audit/T1R_review.md`.

## 2026-12-07 — P4-T1F, T1 referee fixes applied (Codex)
- Base `1d35d20`. Separated the global Taub and spectator claims and narrowed their scope. Corrected the orbit and Weyl arguments and credited T3 to the literature. Replaced T4's singular primitive with a smooth representative: **[DERIVED HERE]** the linear pairing selects the monopole for the prescribed extension, and the old pairing cancels against its inner flux. Stated T5's assumptions. Physical HT centrality and tensor splitting are now [CONJECTURE].
- ERRATA merged: E-21 closed; E-2 and E-9 closed as scoped negatives (pure-global spectator model only); E-1 and E-55 stay open with status notes. `T1_verify.py` passes all seven sections.

## 2026-12-07 — P4-B1a, bimodular gravity background test (Gemini)
- Base `87f9fdb`. Verified Hallam–Magueijo `2511.13562v2` and derived the matter-frame FLRW equations for the BUG and BHT variants. **[DERIVED HERE]** Reproduced the paper's Fig. 1 crossing (a* = 0.58481 vs 0.585 printed) and the EV1 ΛCDM/w₀w_a references.
- Variants with non-standard early-time physics were fitted without the compressed CMB prior. **[DERIVED HERE]** No variant beats ΛCDM by both AIC and BIC (best: BUG-E ΔAIC = −0.09, ΔBIC = +10.9, ln B = −1.4). The apparently better unrestricted fits are pathological (ν² → 0 or ρ_DE → 0 near today). Verdict: NO-GO for Stage 2. Files: `research_notes/Phase 4/B1_*`, `tools/bimodular/`.

## 2026-12-07 — P4-S1, Phase 4 synthesis report (Sonnet)
- Wrote `reports/Phase 4 audit and pivot.md`. It covers the audit outcome, the L1 pivot, T1's scoped no-go, EV1 (B ≈ 10⁻¹⁰), E3 (Δχ² = −6.51/−4.63, a reproduction of IΛCDM) and B1a (negative), plus open items and the D1 directions. Updated README.md and marked the Phase 3 Track E numbers as superseded. Docs only.
- Manager: retitled ERRATA's P4-C1 section so E-70–E-80 no longer read as "proposed" (they were already merged on 2026-12-07).

## 2026-12-07 — P4-T2 / T2R / T2F, routes around the T1 no-go (Gemini; Codex review and fixes)
- T2 (Gemini, base `8ae6b1a`) tested two routes: HT 2-form corner/worldtube edge modes, and charged Brown–Teitelboim membranes. Neither gave a 4D Λ-driven CLPW clock.
- T2R (Codex referee). It confirmed the scoped corner rank, the fixed-charge cancellation and the spherical-wall instability. The probe tachyon and the detailed-balance exponent are published results. It also found two errors in the verifier, a wall kinetic sign flip and a missing flux term in the probe brackets, and a counterexample to "universal G→0 tunnelling suppression". `audit/T2R_review.md`.
- T2F (Codex, base `447b086`) corrected the action and brackets. The universal suppression, automatic superselection and orbit claims are marked [RETRACTED]. All 7 verifier sections pass. Result: obstructions to the two specified implementations only; the general 4D no-go stays [CONJECTURE]. E-26 has a status note and stays open.

## 2026-12-07 — P4-G2 / G2R / G2F, quantised sequestering
- G2 (base `cc6cb6c`) derived the flux identities, conditional WGC step and compact-proxy response. G2R (base `cc6cb6c`) verified the algebra, corrected citations and used C3 to refute the original sufficiency claim.
- G2F (base `36ff0af`) reframed T2 as lattice resolution, corrected T1 and T3–T5, and regenerated the G2 verifier outputs after the C3 and free-sector checks. Files: `research_notes/Phase 4/G2_quantised_sequestering.md`, `G2_verify.py`, `G2_verify_output.txt`, `G2_verify_results.json`. E-58 stays open.
- Manager note: under the conditional WGC input, the lattice step at a TeV cutoff is ≳ 10⁴² times the observed vacuum energy. The residual is only guaranteed to be smaller than that step. Reaching the observed Λ would need a near-coincidence with a lattice point, or extra structure (e.g. 1806.03308's axion) [CONJECTURE].

## 2026-12-07 — P4-Q1 / Q1R / Q1F, unimodular quantum cosmology vs. the 1D closed-universe Hilbert space; Gamow resonance audit of 2611.32987
- Q1: reviewed 2611.32987, 2606.17163 and the Marolf–Maxfield/Harlow framework. Rank-1 per fixed-alpha sector is the established factorisation assumption (alpha-states exist only in 1+1D), the AdS bound state/uniformization is established (DLMF 9.2.11, 2606.17163 §3.2) and centrality of Lambda is a definitional corollary of {T,Lambda}=kappa; new and computed: the sharp beta_c=1 threshold (existence/uniqueness argument), an asymptotic width series, beta_min=0.771985, and five confirmed typos in 2611.32987v1 (TeX-line numbers). Q1R (referee): no claim wrong, all 21 citations OK, 61 independent checks pass, verifier sections 5 and 6.2 tautological, "vanishes" for beta<beta_min false. Q1F: all ten fixes applied; "vanishes" [RETRACTED] (only the narrow real-centre resonance goes; broad pole 0.54+0.27i at beta=0.70, Im/Re<0.1 needs beta>~0.89); verifier rewritten so every assert can fail, broad-pole check added.
- Nothing positive about the origin of time is established: global unimodular time is defined up to a shift, so interference between different Lambda needs an anchor or a non-conserved Lambda (restatement of the Henneaux–Teitelboim structure).
- Base commits `fbeef33` (Q1R) and `f362933` (Q1F). Files: research_notes/Phase 4/Q1_unimodular_quantum_cosmology.md, Q1_verify.py, Q1_verify_output.txt, Q1_verify_results.json, audit/Q1R_review.md, audit/Q1R_checks/q1r_checks.py.

## 2026-12-07 — Project paused
- Phase 4 is complete. Every exploratory track (T1, T2, G2, Q1, B1a) was refereed by a different model, fixed and merged. They are all scoped negatives or known results. The most novel result is EV1, the seed-marginalised everpresent-Λ test against DESI DR2.
- Paused at the owner's request before choosing between hardening EV1 for a write-up and further exploration. A queued full-CMB EV1 check (P5-EV2) was cancelled before it started.
