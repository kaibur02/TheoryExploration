# HANDOVER: read this first if you are continuing the work

## Standing objective (from the project owner)
Find answers about the origin of time, space and the universe that can be **proved or heavily supported**. Use other researchers' findings and theories to look for patterns and connections between them, and work toward a solution. Save progress often so another worker can continue at any point.

## Where things stand
- Phase 1 (done, merged to main): survey, arXiv fact-check, and the first bridge test.
  Report: `reports/Bridging theories of cosmic origin.md`
  Notes: `research_notes/Bridging theories of cosmic origin/` (`fact_check_arxiv.md` overrides the survey notes)
- Phase 1 result: the unimodular 4-volume clock (whose conjugate is Λ) works as the Chandrasekaran–Longo–Penington–Witten (CLPW) de Sitter observer clock at LINEAR order: δ(A/4G) = −β⟨H_U⟩. The observer algebra is type II₁ ⇔ Λ is bounded below. Everpresent Λ fails DESI DR2 + CMB. The surviving candidate is "Λ is a conserved quantum number conjugate to the observer clock" (expansion exactly ΛCDM; refuted if evolving dark energy reaches 5σ).

## Phase 2 (in progress): turn the candidate into proved or heavily supported results
Working branch: `claude/phase2-proofs`. It is fast-forwarded into `main` at each milestone.
Notes folder: `research_notes/Unimodular observer clock proofs/`

| Track | File | Goal | State |
|---|---|---|---|
| A. Rigorous proof | `A_theorem_proof.md` (+ `trackA_verify.py`) | State and prove the clock identification beyond linear order in 4D. Handle the sum over Λ sectors and the ∫dΛ e^{3π/GΛ} divergence at Λ→0 | **done** (5 theorems proved & sympy-checked: exact nonlinear Killing & modular symplectomorphisms, exact Takesaki trace = $e^{S(\Lambda_{\min})}-e^{S(\Lambda_{\max})}$ UV-finite/IR-divergent, direct-integral correction, exact $+3\pi Gm^2$ split vs SdS, 4D Stokes reduction + obstruction) |
| B. Cosmology (FRW) | `B_frw_inflation.md` (+ `trackB_verify.py`) | Extend to expanding / inflationary spacetimes (Chen–Penington inflaton clock, Speranza's cosmological observer). Look for derived bounds (e-folds, TCC, lower bound on Λ) | **done** (4 theorems proved & verified: exact FRW extended first law & Hayward identity, two-clock handover inflaton $\to$ unimodular closing $\mathrm{II}_\infty \to \mathrm{II}_1$, $N_{\mathrm{tot}} < S_{\mathrm{dS}}/2$ vs $N_{\mathrm{scr}} = 2N_{\mathrm{TCC}} + \ln(8\pi^2)$, comoving classicality bound reproducing $T_{\mathrm{cl}} \approx 3.1\times 10^{11}$ GeV) |
| C. Pattern: Λ ↔ volume | `C_lambda_volume_pattern.md` (+ `trackC_verify.py`) | Λ is paired with a volume in unimodular gravity (4-volume), black-hole chemistry (P = −Λ/8πG, thermodynamic volume), sequestering (4-volume average) and Jacobson. Is it one structure? | **done** (3 theorems proved & sympy-checked: unified Iyer–Wald 3-form presymplectic current $\boldsymbol{\omega}_\Lambda \to \int_\Sigma\iota_v\boldsymbol{\epsilon}$; exact dS causal-diamond law $\delta(A/4G)-\frac{k}{4G}\delta V_{\mathrm{spatial}} = -\beta_\zeta V_\zeta\delta\Lambda/(8\pi G)$ for all $R \in (0,\ell]$ bridging Jacobson $R\ll\ell$ to CLPW $R=\ell$; $V_{\mathrm{spatial}}/V_\xi = 3\pi/4$; local sequestering = bi-unimodular HT) |
| D. Data / falsifiers | `D_data_falsifiers.md` (+ `trackD_verify.py`) | Check the "Λ can only decrease" prediction against unimodular dissipation and DESI-fitted models; build a forecast for DESI DR3 / Euclid | **done** (GSL tension resolved: $\dot\Lambda$ cancels identically in $\dot H, \dot S_H$ for matter-to-$\Lambda$ diffusion while requiring a low-$S$ defect bath; calibrated DESI DR2 diffusion fit reproduces $\gamma_d=+0.00090\pm0.00037$ $H_0$-pull & late-$z$ AIC/BIC failure; Fisher+CLOE forecast shows DESI 5-yr+SO+Rubin [$5.05\sigma$] & Euclid [$6.24\sigma$] decisively test S2 while DR3 reaches $3.49\sigma$) |

## How to continue if this stops mid-phase
1. `git log` and this file's table show what finished. Any track file present but marked incomplete has a "Status / next step" line at its top.
2. Re-run unfinished tracks, then write `reports/Unimodular observer clock proofs.md`, which synthesises A–D with the phase 1 report.
3. Commit and push after every completed file.
