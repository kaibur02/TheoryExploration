# HANDOVER: read this first if you are continuing the work

## Standing objective (from the project owner)
Find answers about the origin of time, space and the universe that can be **proved or heavily supported**. Use other researchers' findings and theories to look for patterns and connections between them, and work toward a solution. Save progress often (commit + push after every milestone) so another worker can continue at any point.

## Where things stand (2026-12-07)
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
| **E. Full CMB perturbations** | `E_cmb_perturbation_likelihood.md` (+ `trackE_verify.py`) | Derive curl-free unimodular diffusion perturbations; fit modified `CLASS`/`CAMB` to real Planck 2018 TT+TE+EE + Planck PR4 Lensing + DESI DR2 BAO + DES-Dovekie SNe | **partial — P4-E1 pipeline validated**. Released SimAll EE and DESI DR2 BAO, shared-calibration PR4 lensing, and corrected CLASS gauge conversions are in place. Diffusion profiles, significance and nonlinear modelling are open (E-43–E-49, E-67–E-68). |
| **F. Scrambling & heavy clock** | `F_scrambling_heavy_clock.md` (+ `trackF_verify.py`) | Test UOC against Cui–Kolchmeyer (`2607.13665`) shockwave scrambling & Han–Hu (`2610.14175`) heavy-clock correlators / time-reversal doubling | **done — audited**. Linear phase, projected inverse and finite-band kernel survive; 4D trace, moments and tetrad algebra need new work (E-50–E-54, E-64–E-65). |
| **G. Bi-unimodular sequestering** | `G_biunimodular_sequestering.md` (+ `trackG_verify.py`) | Quantize both 3-forms of local sequestering (`1505.01492`) on static patch; test Type $\mathrm{II}_1$ finiteness & radiative cancellation | **done — audited**. Classical map and fixed-density Wald differential survive; physical algebra, sector measure and projected radiative stability are open (E-55–E-59). |
| **H. Causal-set GB audit** | `H_causal_set_gb_audit.md` (+ `trackH_verify.py`) | Audit Tsilioukas (`2611.06102`) causal-set Gauss–Bonnet sign mechanism against Theorem A.2 | **done — audited**. Conditional topological and Poisson arithmetic survives; full saddle, effective sign and laboratory reach remain open (E-60–E-63). |
| **Phase 3 Synthesis** | `reports/Phase 3 extensions.md` | Synthesize Tracks E–H and record errata | **done — audited**. See [ERRATA.md](ERRATA.md) and [audit/](audit/). |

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
- **Unchecked citation rows and script output:** Complete the remaining quantitative, DOI and secondary-source checks and reconcile the printed claims listed in ERRATA (E-8, E-16 and the script-output follow-up).

## Workflow rules for workers
- Label every claim: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved & script-checked), or **[CONJECTURE]**.
- Never cite an arXiv ID without verifying it via `export.arxiv.org` API or HTML.
- Keep a reproducible verification script (`*_verify.py`) plus its saved printed output and JSON results alongside every derivation note.
- Keep third-party upstream repositories, compiled binaries, and virtualenvs (`class_public`, `planck-lite-py`, `planck_PR4_lensing`, `DES-SN5YR`, `venv`) outside the git repo (e.g. `/tmp/cosmo_tools/`), **but commit all project-authored patches, simulation/optimizer scripts, bootstrap scripts, and a catalog in `tools/`** so the evolution of our computational tooling is preserved in git history and immediately reproducible by future workers (`bash tools/cosmo_boltzmann/setup_cosmo_tools.sh`).
- Update this `HANDOVER.md`, commit cleanly, fast-forward `main`, and push after every completed track.
