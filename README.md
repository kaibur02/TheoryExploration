# TheoryExploration

Deep research into gaps and solutions for scientific theories, with symbolically and numerically verified derivations and reproducible scripts.

Read [`HANDOVER.md`](HANDOVER.md) first if you are picking up this project to continue the work.

**Audit status (2026-12-07).** The audit reproduced the classical calculations, the linear de Sitter first-law match, and fits or saved fit evaluations from the current code. The 4D observer algebra, its physical trace and positive Λ floor remain conjectural. The proposed finite nonlinear spreads on the audited unbounded Λ supports were withdrawn. The everpresent-Λ penalties are sampled results, Track D significances are synthetic Fisher scenarios, and Track E significance depends on the current likelihood approximation. See [ERRATA.md](ERRATA.md) and the [audit reports](audit/).

## Project Status (2026-12-07)

| Phase | Report | Research Notes & Scripts | State |
|---|---|---|---|
| **Phase 1: Bridging theories of cosmic origin** | [`reports/Bridging theories of cosmic origin.md`](reports/Bridging%20theories%20of%20cosmic%20origin.md) | `research_notes/Bridging theories of cosmic origin/` (`bridge_calc.py`, `fact_check_arxiv.md`, 6 survey notes) | **done — audited** |
| **Phase 2: Unimodular observer clock proofs** | [`reports/Unimodular observer clock proofs.md`](reports/Unimodular%20observer%20clock%20proofs.md) | `research_notes/Unimodular observer clock proofs/` (`A_theorem_proof.md`–`D_data_falsifiers.md`, `track{A,B,C,D}_verify.py`) | **done — audited** |
| **Phase 3: Perturbation likelihoods, scrambling, bi-unimodular sequestering & GB audit** | [`reports/Phase 3 extensions.md`](reports/Phase%203%20extensions.md) | `research_notes/Phase 3 extensions/` (`E_cmb_perturbation_likelihood.md`–`H_causal_set_gb_audit.md`, `track{E,F,G,H}_verify.py`) + [`tools/`](tools/README.md) | **done — audited** |
| **Phase 4** | Provisional follow-up | See [audit items](HANDOVER.md#needs-new-work-items-from-the-audit) | **partial — order pending** |

## Summary of Results

### Phase 1 — Finding the smallest unbuilt bridge
[DERIVED HERE] With the background volume held fixed in $H_U$, the linear de Sitter entropy variation matches the CLPW observer-energy coefficient. [CONJECTURE] The HT zero mode realizes the 4D observer representation, modular action and trace. [RETRACTED: the earlier summary gave the full sampled penalty as a bound, 2026-12-07, see ERRATA E-6] The quick/full sampled BAO minima were Δχ² = +79.39615/+86.58095 (80/327 histories after cuts); joint penalties were +559.40335/+753.44571. The [Phase 1 report](reports/Bridging%20theories%20of%20cosmic%20origin.md) gives the sampling settings.

### Phase 2 — Classical clock maps, FRW, horizon thermodynamics, and Fisher scenarios
- **Track A [DERIVED HERE]:** Classical canonical maps, the integral for an assumed entropy weight, and the $+3\pi Gm^2$ split between the prescribed pure-dS and SdS horizon deformations. [CONJECTURE] Physical trace and 4D observer action.
- **Track B [DERIVED HERE]:** Flat FRW horizon identities and conditional clock and slow-roll estimates. [CONJECTURE] The inflationary clock handover and resulting algebra type.
- **Track C:** [ESTABLISHED] Jacobson–Visser’s causal-diamond first law; [DERIVED HERE] independent de Sitter geometric reproduction and local 3-form relations. The original local-sequestering formula is superseded.
- **Track D [DERIVED HERE]:** Area-entropy cancellation and a calibrated background fit. For the DES-Dovekie scenario, the synthetic DR3, five-year DESI + SO + Rubin, Euclid and combined calculations give conditional $3.49\sigma$, $5.05\sigma$, $6.24\sigma$ and $8.23\sigma$.

### Phase 3 — Perturbation likelihoods, shockwave scrambling, bi-unimodular algebra & GB audit
- **Track E [DERIVED HERE]:** The current code gives a sampled Closure 1 profile penalty of about +1688 at $\gamma_d=0.00107$ relative to its linear reference. Closure 2 gives Δχ² of −4.55 and −3.11 (nominal ΔBIC +1.91 and +4.70 for one extra parameter). The local $2.13\sigma$ and $1.76\sigma$ equivalents depend on the current τ penalty, DESI covariance and model assumptions. The reproduced $\sigma_8$ shift awaits interacting matter-source validation.
- **Track F [DERIVED HERE]:** The linear projected Green function has zeros near $32.89^\circ$ and $144.15^\circ$. The negative s-wave and finite-band kernel survive with their stated assumptions. [CONJECTURE] The physical trace and tetrad doubling.
- **Track G [DERIVED HERE]:** The assumed two-pair classical symplectic map and fixed-density Wald split survive. [CONJECTURE] The physical algebra, universal weak-gravity floor and quantum radiative stability.
- **Track H [DERIVED HERE]:** Conditional Poisson arithmetic and a sign-dependent bare Euclidean Gauss–Bonnet weight. [CONJECTURE] The effective cosmological sign, instability and laboratory reach.

## Conventions & Reproducibility
- Claims are explicitly tagged: **[ESTABLISHED]**, **[DERIVED HERE]**, or **[CONJECTURE]**.
- [ERRATA.md](ERRATA.md) records December 7 changes to earlier notes. The companion verification outputs retain their original wording.
- All symbolic and numerical checks are reproducible via `uv`:
  ```bash
  uv run --with numpy --with scipy --with sympy python3 "research_notes/Bridging theories of cosmic origin/bridge_calc.py" --quick
  for t in A B C D; do
    uv run --with numpy --with scipy --with sympy python3 "research_notes/Unimodular observer clock proofs/track${t}_verify.py"
  done
  for t in E F G H; do
    uv run --with numpy --with scipy --with sympy python3 "research_notes/Phase 3 extensions/track${t}_verify.py"
  done
  ```
  *(For Track E's live modified-`CLASS` + `CAMB` + Planck/PR4/DESI/Dovekie check, rebuild the patched Boltzmann environment via `bash tools/cosmo_boltzmann/setup_cosmo_tools.sh` — see [`tools/README.md`](tools/README.md) for the full tool catalog and exact pinned upstream commits.)*
