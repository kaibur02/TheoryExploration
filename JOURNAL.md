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
