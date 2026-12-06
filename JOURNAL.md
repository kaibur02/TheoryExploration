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
