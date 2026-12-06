# Phase 4: Audit, Literature Check and Change of Direction

**Project:** TheoryExploration — Phase 4 Synthesis Report (2026-12-07)
**Builds on:** Phase 1 ([`Bridging theories of cosmic origin.md`](Bridging%20theories%20of%20cosmic%20origin.md)), Phase 2 ([`Unimodular observer clock proofs.md`](Unimodular%20observer%20clock%20proofs.md)) and Phase 3 ([`Phase 3 extensions.md`](Phase%203%20extensions.md))
**Backing material:** [`audit/`](../audit/) (A1–A3, T1R), [`ERRATA.md`](../ERRATA.md), [`research_notes/Phase 4/`](../research_notes/Phase%204/) (L1, E2/E3, T1, EV1, D1, B1) and [`tools/`](../tools/README.md).
**Labels:** **[ESTABLISHED]** (primary source checked), **[DERIVED HERE]** (computed by a script in this repo), **[CONJECTURE]** (anything else). Every label below is the one the source note gives it.

---

## Executive Summary

Phase 4 began with an audit of Phases 1–3 and a literature check. Together they changed the project's direction. Four results follow, and the third and fourth are negative:

1. **T1 (4D global zero-mode clock): scoped no-go.** [DERIVED HERE] A global Henneaux–Teitelboim (HT) zero mode cannot serve as a CLPW observer clock in the stated pure-global setting. The theorems were refereed by a different model and fixed. Physical-algebra questions remain [CONJECTURE].
2. **EV1 (everpresent Λ): decisively disfavoured, not mathematically excluded.** [DERIVED HERE] The seed-marginalised Bayes factor against ΛCDM is B ≈ 4·10⁻¹¹–1.2·10⁻¹⁰ for Model 1, an order-of-magnitude statement.
3. **E3 (Track E Closure 2): a reproduction, not a discovery.** [DERIVED HERE] Δχ² = −6.51 (CMB+PR4+DESI) and −4.63 (+DES-Dovekie), both below 3σ. [ESTABLISHED] The model is published interacting-vacuum ΛCDM.
4. **B1a (bimodular gravity): negative.** [DERIVED HERE] No variant beats ΛCDM on DESI DR2 + DES-Dovekie by both AIC and BIC at a physically sensible best fit. Stage 2 was not run.

---

## 1. What the Audit Found

The audit (A1 for Phases 1–2, A2 for Phase 3, A3 for citations and data; applied as R1 and recorded in `ERRATA.md`) covered the reports, notes, verifiers and tools.

**What survived.** [DERIVED HERE] The audit reproduced the classical geometry and canonical maps, the linear de Sitter first-law coefficient match (with the background volume held fixed in H_U), the sampled everpresent-Λ penalties, and the fits or saved fit evaluations of the code as it stood. A1 reran the Phase 1 script (quick mode Δχ² = +79.39615, full mode +86.58095, 327 histories after cuts) and the four Phase 2 verifiers; A2 reproduced the four Phase 3 verifiers byte for byte. The nine verification scripts passed. "Reproduces" means the computation is reproducible. It does not mean the interpretation is correct.

**What was corrected or retracted.** `ERRATA.md` holds entries E-1 to E-80. E-70 to E-80 come from the citation pass, in the "Citation completion pass P4-C1" section. Entries are marked corrected-in-text, done, done (scoped negative), partial or needs-new-work; needs-new-work means the claim was qualified or withdrawn in the text and a derivation, data check or script fix is still open. The main items:

- [RETRACTED, see ERRATA E-6] The Phase 1 claim that everpresent Λ is excluded by Δχ² ≥ 87 was a best-of-N number and not a bound. EV1 replaced it with a Bayes factor (section 3).
- [RETRACTED, see ERRATA E-53] The sharply truncated Track F state has divergent clock-time and Λ moments, so the proposed finite nonlinear spreads on the audited unbounded supports fell. A tapered state gives finite moments (P4-M1).
- [RETRACTED, see ERRATA E-49] A profile-penalty root was reported as a calibrated significance in Track E. The Track D significances are synthetic Fisher scenarios and remain conditional on assumed survey inputs.
- [RETRACTED, see ERRATA E-43] The CLASS patch kept stable-dust conversions and accepted unsupported gauge combinations. P4-E1 rebuilt and validated the pipeline.
- Concrete mathematical errors in Tracks A, C, F and G (the oriented-flux sign test, the Track C action, the Track F tail value, the Track G labels) were fixed in P4-M1.
- The 4D observer algebra, its physical trace and a positive Λ floor remain [CONJECTURE]. E-1 and E-55 remain open.

**Citation audit numbers.** The full inventory has 503 rows: 387 OK, 25 MISMATCH, 10 OVERSTATED, 81 UNCHECKABLE and 0 UNCHECKED. The completion pass (C1) audited 470 rows that had been UNCHECKED. It covered 389 arXiv abstracts through the Atom API and 81 DOI or external records through Crossref and NTRS, and found 367 OK, 12 MISMATCH, 10 OVERSTATED and 81 UNCHECKABLE. It applied 25 text fixes across 7 files. A1–A3 found no cited ID shown to be nonexistent. An "OK" means the abstract-level attribution matches. It is not a full-text check.

---

## 2. Why the Direction Changed (L1)

The literature check (L1; 51 arXiv records verified, six load-bearing IDs spot-checked by the manager) returned three findings. All three are [ESTABLISHED] from the cited sources.

- **The 4D global zero-mode clock looks like a dead end.** No paper was found that builds a 4D CLPW algebra from the HT zero mode. But 4D results need localized SO(1,3) or edge-mode structure (`2511.00622`, `2601.07910`), and 2D HT boundary clocks (`2601.07911`) and variable-Λ observer algebras (`2308.03663`) are already published. A single global zero mode is therefore obstructed.
- **Track E Closure 2 (Q ∝ Hρ_c) is published interacting-vacuum ΛCDM.** DESI DR2 papers (`2504.00994`, `2510.11363`, `2606.05005`, `2603.21675`, `2611.13269`) already fit it and report ln B of about −4.4 to −9.0 against ΛCDM. Re-running it here counts as a reproduction.
- **Everpresent Λ had no published seed-marginalised DESI DR2 test.** That was open and checkable.

The manager decided to pivot to (1) a no-go theorem for the 4D global clock, (2) a real-likelihood everpresent-Λ test, and (3) treating the Closure 2 refit as a reproduction. This changes the project goal. The aim is no longer to establish a 4D unimodular observer clock. It is to find out which parts of that programme survive and to test what can be tested.

---

## 3. Phase 4 Results

| ID | Result | Label | Key numbers |
|---|---|---|---|
| **T1** | Scoped no-go for a global HT zero-mode clock | [DERIVED HERE] (physical HT centrality and tensor splitting [CONJECTURE]) | Five theorems; `T1_verify.py` passes all seven sections |
| **EV1** | Everpresent Λ disfavoured, not excluded | [DERIVED HERE] | B ≈ 4·10⁻¹¹–1.2·10⁻¹⁰ (Model 1); B ≈ 10⁻⁴ (Model 2) |
| **E3** | Closure 2 reproduces published IΛCDM; below 3σ | [DERIVED HERE]; literature match [ESTABLISHED] | Δχ² = −6.506 / −4.628; ΔBIC −0.009 / +3.190 |
| **B1a** | Bimodular gravity background fit: negative | [DERIVED HERE] | Best sensible variant ΔAIC = −0.09, ΔBIC = +10.9 |

### 3.1 T1: scoped no-go for the 4D global zero-mode clock

The draft was refereed by a different model (T1R). Verdicts: T1 and T2 needed fixes, T3 was sound but known, T4 was wrong as stated and T5 was sound for its stated flow. The fixes (T1F) separated the global and spectator claims and narrowed their scope. After the fixes:

- **Taub charges and spectator algebra. [DERIVED HERE]** On the closed slice, at fixed background Λ₀, the explicit second-order Λ terms cancel from the global Taub charge in the homogeneous variable. The raw fixed-slice clock stays gauge dependent. In a stipulated spectator product with trivial boost action on its HT factor, CLPW ergodicity leaves only the spectator algebra at the boost fixed point.
- **Coadjoint orbits and unitary boosts. [DERIVED HERE]** The nonzero so(1,4) coadjoint orbits have dimension 6 and 8. An autonomous symplectic sector below dimension six cannot carry a nontrivial action by Hamiltonians modulo constants. A semibounded Stone generator of an actual boost in a full strongly continuous unitary de Sitter action forces a trivial representation. A static-subgroup generator alone and an internal clock Hamiltonian commuting with de Sitter fall outside this obstruction.
- **Operator domains. [ESTABLISHED]** The Weyl-law and deficiency-index facts are standard operator theory, so T3 is credited to the literature. [DERIVED HERE] The two HT orderings map onto those operators.
- **Monopole selection (replaces the old T4). [DERIVED HERE]** For a smooth rotation-invariant primitive and a specified bulk extension, the pure linear δΛ pairing selects the monopole. The earlier singular primitive omitted an inner-boundary flux that cancelled the claim.
- **Frozen bi-unimodular flow. [DERIVED HERE]** On Track G's assumed two-pair chart, the unit Killing lapse is non-Hamiltonian. Admissible lapses are N = βf(X).
- Physical HT centrality of Λ and the tensor splitting are [CONJECTURE]. The scoped negatives close E-2 and E-9, and the operator-domain result closes E-21. E-1 and E-55 stay open.

The result is a negative for the pure-global model only. It says nothing about localized observers, edge modes or charged membranes, which is the subject of T2.

### 3.2 EV1: everpresent Λ against DESI DR2

[DERIVED HERE] The test is the first seed-marginalised real-likelihood fit that the literature check could find. It uses DESI DR2 BAO (vector and covariance), DES-Dovekie SNe and the DESI Appendix-A (θ*, ω_b, ω_bc) prior. Because it marginalises over seeds, it has no look-elsewhere selection. The likelihood reproduces published DESI numbers: BAO-only ΛCDM Ω_m = 0.2958 and χ² = 10.28 against DESI's 0.2975 and 10.2, and the w₀w_a − ΛCDM Δχ² = −7.69 against DESI's −8.0.

- Plain Monte Carlo (2·10⁵–10⁶ seeds per α, 11 values of α) found no history with Δχ² < +69 against ΛCDM.
- The α-marginal Bayes factor for Model 1 is **B ≈ 4·10⁻¹¹ (mean of replicates) to 1.2·10⁻¹⁰ (largest replicate)** for a log-uniform prior on α. α ≤ 0.003 is excluded, and α = 0.0075–0.01 is the least disfavoured (B ≈ 10⁻¹⁰–5·10⁻¹⁰).
- Model 2 (a smooth Gaussian process) is less disfavoured: B ≈ 10⁻⁴. A check against the primary source (`1703.06265v4`) matched the core equations. It found that μ is a free parameter in the source (best fit 0.9804) and is fixed at 1.108 here. Single-replicate checks stayed inside the baseline scatter, and a μ-marginalised B was not computed.
- **Limits.** Below P ≈ 10⁻⁹ the subset-simulation replicates disagree by many orders of magnitude (log₁₀B from −15 to −9 at α = 0.01), so B is an order-of-magnitude statement. α ≥ 0.02 is set negligible by argument, not computed. The CMB enters as a compressed prior and the test is background-only.

This closes E-6. The corrected statement is stronger than the Phase 1 "Δχ² ≥ 87", but it is a different kind of statement.

### 3.3 E3: Track E Closure 2 reproduces published interacting-vacuum ΛCDM

The P4-E1 pipeline validation came first. [DERIVED HERE] ΛCDM reproduces DESI DR2 Table 5 to within 0.73 posterior widths, and the 135 checked output arrays agree exactly across matched runs. The E2 refit then ran on that pipeline. The manager found that its ΛCDM baseline was 2.45 in χ² worse than the converged E1 fit. The cause was Halofit against linear matter, not the optimizer. E3 matched the matter treatment at linear order, reoptimized every ΛCDM control and re-ran the profiles.

- [DERIVED HERE] Halofit ΛCDM reaches χ² = 1004.077. The linear-matter baseline is 1006.525 (CMB+PR4+DESI) and 2641.302 (+DES-Dovekie).
- [DERIVED HERE] Closure 2 minus ΛCDM, one extra parameter:

| Dataset | N | Δχ² | ΔAIC | ΔBIC | γ best fit |
|---|---:|---:|---:|---:|---:|
| CMB+PR4+DESI | 663 | −6.506 | −4.506 | −0.009 | 0.999·10⁻³ |
| +DES-Dovekie | 2483 | −4.628 | −2.628 | +3.190 | 0.769·10⁻³ |

- Both are below 3σ under the local Wilks approximation. Both profiles have closed 68% and 95% intervals. The preference shrinks when SNe are added.
- [ESTABLISHED] The model is the IΛCDM2 form Q = βHρ_c studied in the cited DESI DR2 papers (conversion β = 3γ). Hui Li et al. (`2606.05005`) report marginal β = 0.0018 ± 0.0010 (CMB+DESI) and 0.0015 ± 0.0010 (+DES-Dovekie). Their model-minus-baseline Δχ² at MAP is −0.97 and −0.20. Pan et al. (`2504.00994`) report ln B = −8.4 for their Planck+DESI fit.
- [DERIVED HERE] The E3 best-fit β (0.00300 and 0.00231) and its Δχ² improvement are larger than those literature MAP values. The likelihood choices, extended-PPF perturbations, neutrino-mass treatment and posterior summaries differ, so the two are not like-for-like.
- **Closure 1.** [DERIVED HERE] The best fit is γ = 0 on every dataset, with 95% upper limits γ < 4.3·10⁻⁷ (CMB+PR4+DESI) and 4.6·10⁻⁷ (+DES-Dovekie). The penalty at the Phase 3 value γ = 1.07·10⁻³ is about +1668 to +1673. Phase 3 retracted the way this had been phrased as a significance (E-49). The Closure 1 profile is a reproduction of an exclusion on a validated pipeline.
- Open: the nonlinear treatment for the interacting model, significance calibration beyond Wilks, and the δQ = 0 and Σm_ν variants.

### 3.4 B1a: bimodular gravity (Hallam–Magueijo, `2511.13562v2`)

[ESTABLISHED] The source equations were checked against the paper. [DERIVED HERE] The homogeneous FLRW equations were derived for the BUG and BHT variants, and the paper's Fig. 1 crossing was reproduced (a* = 0.58481 against 0.585 printed). The fits use the EV1 likelihood: DESI DR2 BAO, DES-Dovekie SNe, and the compressed CMB prior only where early-time physics is standard. Fits were converged (at least 12 starts, top-two Δχ² agreeing to better than 10⁻³).

- No variant beats ΛCDM by both AIC and BIC at a physically sensible best fit. The best is BUG-E with ΔAIC = −0.09, ΔBIC = +10.9 and ln B = −1.4.
- The apparently better unrestricted fits are pathological. In BUG-M (n < 0) the metric becomes singular at z = 3.90, before recombination. BUG-E at n = 67.74 has w_DE = −1.000 for z ≥ 0.2 and then jumps to w_DE(0) = +0.061 to fit 141 SNe at z < 0.05. BHT-M improves the fit only at an unphysical Ω_m = 0.058 with G_eff/G = 4.1.
- Nothing in a physically sensible regime reaches 3σ (Δχ² ≤ −9) or positive Bayesian evidence. **Stage 2 (linear stability and CLASS) was not run.**

This is a negative result for the models as defined in that paper, tested at the background level. It does not test their perturbations.

---

## 4. What Remains Open

- **Quantum identification.** [CONJECTURE] The 4D observer algebra, physical trace, algebra type and positive Λ floor are unproven. E-1 and E-55 stay open, and many ERRATA entries are still marked needs-new-work. Tracks F and G still need the physical constraints, dressing and sector measure.
- **T1 scope.** The no-go is for the pure global model. Localized observers and relaxations of the global assumptions are untested (T2).
- **EV1.** The deep-tail scatter, a full-CMB check of the surviving histories and the μ-marginalised Model 2 are not done.
- **Track E.** Nonlinear modelling for interacting models, significance calibration, the δQ = 0 and Q ∝ ρ_de variants with free Σm_ν, and early-time and BBN checks.
- **B1.** Perturbations of bimodular gravity were not tested, and the paper's other models and priors were not explored.
- **Data and forecasts.** Track D survey inputs, covariance and overlap are still assumed. Citations marked UNCHECKABLE (81) were not verified.

## 5. Next Directions

D1 ranked six checkable directions (58 arXiv IDs verified; the manager spot-checked three). Effort estimates are [CONJECTURE].

1. **T2 (in progress).** Can 4D HT 2-form corner edge modes or charged (2+1)-d membranes (`2305.02349`, `2610.28719`) escape the T1 no-go? No T2 result exists yet, so none is claimed here.
2. **B1 Stage 2 (not run).** B1a returned NO-GO for the models as defined, so it is not recommended unless the model definition changes.
3. Quantized 4-form fluxes and radiative stability in local sequestering (E-58).
4. Everpresent Λ: scatter-free evidence and a full-CMB check of the surviving tails.
5. Unimodular quantum cosmology against the one-dimensional closed-universe Hilbert space.
6. Track E: δQ = 0 unimodular diffusion and thermogravity ξCDM with free Σm_ν.

The result so far is mostly negative: the pure-global clock is obstructed, everpresent Λ is strongly disfavoured, and Closure 2 and bimodular gravity add nothing beyond ΛCDM at present precision. What stands is the audited classical machinery, a validated likelihood pipeline, and a narrower set of open questions.

---
