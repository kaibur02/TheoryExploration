# HANDOVER: read this first if you are continuing the work

## Standing objective (from the project owner)
Find answers about the origin of time, space and the universe that can be **proved or heavily supported**. Use other researchers' findings and theories to look for patterns and connections between them, and work toward a solution. Save progress often (commit + push after every milestone) so another worker can continue at any point.

## Where things stand (2026-12-07)
- **Project PAUSED (2026-12-07, about 09:00 AWST) at the owner's request.** No workers are running. The owner will choose the next phase:
  - **(a) Harden and write up EV1.** First a full-CMB check of the best everpresent-Λ histories, then extra replicates or annealed importance sampling for the deep tail, then a paper-style write-up.
  - **(b) Keep exploring new directions.**
  
  Do not start new work until the owner decides.
- **Phase 4 (in progress):** see the Phase 4 section below.
- **Phase 1 (done — audited; see ERRATA E-1–E-20):** Survey, linear entropy coefficient match and sampled DESI DR2 everpresent-Λ penalties.
  - Report: `reports/Bridging theories of cosmic origin.md`
  - Notes and code: `research_notes/Bridging theories of cosmic origin/` (`bridge_calc.py` computes the background screen).
- **Phase 2 (done — audited; see ERRATA E-21–E-41):** Classical canonical coordinates, conditional trace integral, FRW geometry, and background and Fisher calculations.
  - Report: `reports/Unimodular observer clock proofs.md`
  - Notes & code: `research_notes/Unimodular observer clock proofs/` (`A_theorem_proof.md`–`D_data_falsifiers.md`, `track{A,B,C,D}_verify.py`).
- **Phase 3 (done — audited; see ERRATA E-42–E-69):** Current-objective diffusion fits, projected linear shockwaves and clock kernel, classical two-pair map, and conditional Gauss–Bonnet checks.
  - Report: `reports/Phase 3 extensions.md`
  - Notes & code: `research_notes/Phase 3 extensions/` (`E_cmb_perturbation_likelihood.md`–`H_causal_set_gb_audit.md`, `track{E,F,G,H}_verify.py`).
  - Tools & solver patches: `tools/README.md` (`tools/cosmo_boltzmann/class_unimodular_diffusion.patch`, `setup_cosmo_tools.sh`, `run_trackE_clean.py`, `trackE_clean_fits.json`, and `CLASS`/`CAMB`/PR4 validation harnesses).

| Track | File | Goal | State |
|---|---|---|---|
| **E. Full CMB perturbations** | `E_cmb_perturbation_likelihood.md` (+ `trackE_verify.py`) | Derive curl-free unimodular diffusion perturbations; fit modified `CLASS`/`CAMB` to real Planck 2018 TT+TE+EE + Planck PR4 Lensing + DESI DR2 BAO + DES-Dovekie SNe | **partial — P4-E3 comparison done**. [DERIVED HERE] With matched linear matter, Closure 2 gives Δχ² = −6.51 (CMB+PR4+DESI) and −4.63 (+DES-Dovekie). The 12-point profiles pass multistart checks and close on both sides. Nonlinear modelling and significance calibration remain open (E-43–E-49, E-67–E-68). |
| **F. Scrambling & heavy clock** | `F_scrambling_heavy_clock.md` (+ `trackF_verify.py`) | Test UOC against Cui–Kolchmeyer (`2607.13665`) shockwave scrambling & Han–Hu (`2610.14175`) heavy-clock correlators / time-reversal doubling | **done — audited**. Linear phase, projected inverse and finite-band kernel survive; 4D trace, moments and tetrad algebra need new work (E-50–E-54, E-64–E-65). |
| **G. Bi-unimodular sequestering** | `G_biunimodular_sequestering.md` (+ `trackG_verify.py`) | Quantize both 3-forms of local sequestering (`1505.01492`) on static patch; test Type $\mathrm{II}_1$ finiteness & radiative cancellation | **done — audited**. Classical map and fixed-density Wald differential survive; physical algebra, sector measure and projected radiative stability are open (E-55–E-59). |
| **H. Causal-set GB audit** | `H_causal_set_gb_audit.md` (+ `trackH_verify.py`) | Audit Tsilioukas (`2611.06102`) causal-set Gauss–Bonnet sign mechanism against Theorem A.2 | **done — audited**. Conditional topological and Poisson arithmetic survives; full saddle, effective sign and laboratory reach remain open (E-60–E-63). |
| **Phase 3 Synthesis** | `reports/Phase 3 extensions.md` | Synthesize Tracks E–H and record errata | **done — audited**. See [ERRATA.md](ERRATA.md) and [audit/](audit/). |

## Phase 4 (started 2026-12-07): audit follow-up and pivot
The audit (R1, `ERRATA.md`) and the literature check (L1) changed direction:
- **4D global unimodular observer clock:** likely a dead end. Recent 4D results require SO(1,3)/edge modes, which obstruct a pure global zero-mode clock (`2511.00622`, `2601.07910`). The goal now is to prove that obstruction (T1).
- **Track E Closure 2 (Q ∝ Hρ_c):** this is published interacting-vacuum ΛCDM, and 2025–26 DESI DR2 papers already disfavour it. Re-running it here counts as a reproduction, not a new finding.
- **Everpresent Λ:** a seed-marginalised DESI DR2 test had not been published. EV1 has now done it.

| Task | File | State |
|---|---|---|
| **P4-L1 literature position** | `research_notes/Phase 4/L1_literature_position.md` | **done.** 51 arXiv records verified; the manager spot-checked six load-bearing IDs. |
| **P4-C1 citation completion** | `audit/A3_citations_data.md` | **done.** 0 UNCHECKED rows remain; 25 text fixes (ERRATA E-70–E-80). |
| **P4-M1 math fixes (Tracks A, C, F, G)** | Phase 2–3 notes and verifiers | **done.** See ERRATA E-23–E-59 updates. |
| **P4-E1 Track E pipeline validation** | `tools/cosmo_boltzmann/`, `tools/README.md` §2 | **done.** ΛCDM reproduces DESI DR2 Table 5 to within 0.73σ. |
| **P4-E2/E3 Closure 1/2 refit** | `research_notes/Phase 4/E2_closure_refit.md` | **done.** [DERIVED HERE] E3 recovers χ² = 1004.077 with Halofit and 1006.525 with linear ΛCDM. The matched linear Closure 2 fits give Δχ² = −6.51 and −4.63 with nominal ΔBIC ≈ 0 and +3.19, respectively. Both remain below 3σ under the local Wilks approximation. |
| **P4-T1 4D zero-mode clock no-go** | `research_notes/Phase 4/T1_zero_mode_no_go.md`, `audit/T1R_review.md` | **done (scoped).** The draft was refereed by a different model (T1R) and fixed (T1F); T4 is replaced by a linear monopole selection rule. E-2, E-9 and E-21 are closed; E-1 and E-55 are open. |
| **P4-EV1 everpresent Λ vs DESI DR2 + SNe + CMB prior** | `research_notes/Phase 4/EV1_everpresent_lambda.md`, `tools/everpresent/` | **done.** It is decisively disfavoured but not a hard exclusion: the α-marginal Bayes factor is B ≈ 10⁻¹⁰, with large deep-tail estimator scatter. Closes E-6. P4-EV1b checked Model 2's core equations against 1703.06265v4: they match (μ is a fixed slice; sensitivity checked). |
| **P4-D1 next research directions** | `research_notes/Phase 4/D1_next_directions.md` | **done.** It ranks six checkable directions; 58 arXiv IDs were verified, and the manager spot-checked 2511.13562, 2305.02349 and 2610.28719. Top two: P4-T2 (4D HT corner edge modes and charged membranes as routes around T1; gated on T1R) and P4-B1 (first DESI DR2 test of bimodular gravity, 2511.13562). |
| **P4-B1a bimodular gravity: background fit** | `research_notes/Phase 4/B1_bimodular_desi_test.md`, `tools/bimodular/` | **done: negative.** No BUG or BHT variant beats ΛCDM on DESI DR2 + DES SNe (+ the CMB prior where it is valid); the best fits are pathological. Stage 2 was not run. |
| **P4-S1 Phase 4 synthesis** | `reports/Phase 4 audit and pivot.md` | **done.** Covers the audit, the L1 pivot, T1, EV1, E3, B1a, open items and next directions; README updated. T2 is in progress. |
| **P4-T2 / T2R / T2F routes around T1** | `research_notes/Phase 4/T2_escape_routes.md`, `audit/T2R_review.md` | **done (scoped negative).** [DERIVED HERE] HT corner/worldtube modes and minimal charged BT membranes do not give a 4D Λ-driven clock in the specified implementations; a different model refereed the result, and it was fixed. Universal G→0 suppression and automatic superselection are retracted. [CONJECTURE] A general 4D no-go. E-26 stays open. |
| **P4-G2 / G2R / G2F quantised local sequestering** | `research_notes/Phase 4/G2_quantised_sequestering.md`, `G2_verify.py`, `audit/G2R_review.md` | **partial.** **[DERIVED HERE]** Free-sector lattice resolution at a bracketed target and conditional magnetic-WGC step at a 1 TeV cutoff on the quadratic-dominated branch. The fixed-$n$ response is a tautology. Global T3 sufficiency uses the uniqueness hypothesis, T4's inverse-curvature response needs near-linear $\hat\sigma$, and T5 restates E-55 / T1 Theorem 5. The Euclidean continuation and the projected quantum measure and algebra remain open under E-58. |
| **P4-Q1 unimodular quantum cosmology vs. 1D closed universe (Q1, Q1R, Q1F)** | `research_notes/Phase 4/Q1_unimodular_quantum_cosmology.md`, `Q1_verify.py`, `audit/Q1R_review.md` | **done (scoped; mostly known structure plus a small model-specific spectral audit).** **[ESTABLISHED]**: rank-1 per $\alpha$-sector (factorisation assumption; $\alpha$-states only in $1+1$D), uniformization / AdS bound state (DLMF 9.2.11; `2606.17163` §3.2), $\{T,\Lambda\}=\kappa$; Q3 centrality is a definitional corollary. **[DERIVED HERE]**: the sharp $\beta_c=1$ threshold with an existence/uniqueness argument (continuation across it is path dependent), the width-series coefficients (an asymptotic series), $\beta_{\min}=0.771985$; five typos in `2611.32987v1` confirmed by source reading (TeX line numbers). **[RETRACTED]** "vanishes for $\beta<\beta_{\min}$": only the narrow real-centre resonance goes; a broad pole persists ($0.54+0.27i$ at $\beta=0.70$), $\mathrm{Im}/\mathrm{Re}<0.1$ needs $\beta\gtrsim0.89$. Fine-tuning figures $10^{-120}$, $10^{-10}$ are order-of-magnitude **[CONJECTURE]**. Nothing positive about the origin of time is established. Verifier `Q1_verify.py` re-run capped, every remaining assert can fail (§5, §6.2 are labelled illustrations). |

Open follow-ups:
- **EV1:** run a full-CMB check of the best everpresent histories, and remove the deep-tail scatter (more replicates or annealed importance sampling).
- **Track E:** test δQ = 0 / Q ∝ ρ_de with Σm_ν.
- **Track H:** physical checks.
- **Phase 4 exploratory tracks (T2, G2, Q1):** all came back as scoped negatives or known results after independent review. The most novel result is still EV1.
- **Phase 4:** synthesis done (`reports/Phase 4 audit and pivot.md`).

## Needs-new-work items from the audit
Provisional list. The manager will set the Phase 4 order.

- **Track E profiles:** Use the P4-E1 inputs and the opt-in `run_trackE_clean.py --profiles` command. Assess the nonlinear approximation for diffusion before interpreting Δχ². The Planck-primary and reconstruction covariance remains approximate (E-46, E-48–E-49, E-68).
- **CLASS physics:** The tested Closure 2 output conversions and matter source use the interacting continuity equation. Independent nonzero evolution in a second gauge, early-time precision, and BBN yields remain open (E-43–E-44).
- **Tracks F and G operator algebras:** Derive constraints, physical dressing, allowable observables and the measure. Compute the 4D trace properties and determine whether orientation or flux labels admit physical matrix units (E-50, E-54–E-58, E-65).
- **Divergent moments:** Use controlled UV support for the Track A trace moments and a smooth wall-vanishing Track F state. Recompute moments and kernel error (E-23, E-52–E-53, E-59).
- **Stokes sign and 4D clock attribution:** Verify oriented fluxes and derive an action on patched or excised geometry. The Etkin–Rassouli clock depends on its 2D boundary variational principle (E-9, E-25–E-26, E-38).
- **Sequestering action:** Align the Track C verifier with the sourced Jordan-frame action and determine which cancellation survives the projected theory (E-34, E-39, E-58).
- **Track D survey inputs:** Source or vary survey precisions, covariance and overlap (E-36–E-37, E-40).
- **Track H physical checks:** Compute the glued saddle and rates, determine Lorentzian relevance, and model the laboratory response (E-60–E-63).
- **Script output reconciliation:** Reconcile the printed claims listed in ERRATA (the script-output follow-up). Citation rows are done (P4-C1).

## Workflow rules for workers
- Label every claim: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved & script-checked), or **[CONJECTURE]**.
- Never cite an arXiv ID without verifying it via `export.arxiv.org` API or HTML.
- Keep a reproducible verification script (`*_verify.py`) plus its saved printed output and JSON results alongside every derivation note.
- Keep third-party upstream repositories, compiled binaries, and virtualenvs (`class_public`, `planck-lite-py`, `planck_PR4_lensing`, `DES-SN5YR`, `venv`) outside the git repo (e.g. `/tmp/cosmo_tools/`), **but commit all project-authored patches, simulation/optimizer scripts, bootstrap scripts, and a catalog in `tools/`** so the evolution of our computational tooling is preserved in git history and immediately reproducible by future workers (`bash tools/cosmo_boltzmann/setup_cosmo_tools.sh`).
- Update the `HANDOVER.md` rows your task changed and add a `JOURNAL.md` entry. Do not commit or push; the manager commits (see `AGENTS.md`).
