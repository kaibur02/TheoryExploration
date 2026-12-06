# HANDOVER: read this first if you are continuing the work

## Standing objective (from the project owner)
Find answers about the origin of time, space and the universe that can be **proved or heavily supported**. Use other researchers' findings and theories to look for patterns and connections between them, and work toward a solution. Save progress often (commit + push after every milestone) so another worker can continue at any point.

## Where things stand (2026-12-06)
- **Phase 1 (done, merged to `main`):** Field survey (6 threads), arXiv fact-check (70 claims), first bridge derivation and DESI DR2 test of everpresent $\Lambda$.
  - Report: `reports/Bridging theories of cosmic origin.md`
  - Notes & code: `research_notes/Bridging theories of cosmic origin/` (`fact_check_arxiv.md` overrides the 6 survey notes; `bridge_calc.py` reproduces all Phase 1 numbers).
  - Phase 1 result: the unimodular 4-volume clock (conjugate to $\Lambda$) works as a CLPW de Sitter observer clock at linear order ($\delta(A/4G) = -\beta\langle H_U\rangle$); everpresent $\Lambda$ (Model 1) is excluded by DESI DR2 BAO + CMB; the surviving candidate (UOC) predicts exact $\Lambda$CDM expansion.
- **Phase 2 (done, merged to `main`):** Rigorous proofs beyond linear order, expanding FRW/inflation extension, unified $\Lambda \leftrightarrow \text{volume}$ geometry, and GSL/observational falsifier tests.
  - Report: `reports/Unimodular observer clock proofs.md`
  - Notes & code: `research_notes/Unimodular observer clock proofs/` (all four tracks symbolically/numerically verified via `uv run --with numpy --with scipy --with sympy python3 track{A,B,C,D}_verify.py`).

| Track | File | Goal | State |
|---|---|---|---|
| A. Rigorous proof | `A_theorem_proof.md` (+ `trackA_verify.py`) | Prove clock identification beyond linear order in 4D; handle sum over $\Lambda$ sectors & $\int d\Lambda\,e^{3\pi/G\Lambda}$ divergence; 4D Etkin–Rassouli analogue | **done** (5 theorems proved & sympy-checked: exact nonlinear Killing & modular symplectomorphisms, exact Takesaki trace $e^{S(\Lambda_{\min})}-e^{S(\Lambda_{\max})}$ UV-finite/IR-divergent forcing $\Lambda_{\min}>0$, direct-integral classification refinement, exact $+3\pi Gm^2$ split vs SdS, 4D Stokes reduction + obstruction) |
| B. Cosmology (FRW) | `B_frw_inflation.md` (+ `trackB_verify.py`) | Extend to expanding / inflationary spacetimes (Chen–Penington, Speranza); test $e$-fold, TCC, and $\Lambda_{\min}$ bounds | **done** (4 theorems proved & verified: exact FRW extended first law & Hayward identity, two-clock handover inflaton $\to$ unimodular closing $\mathrm{II}_\infty \to \mathrm{II}_1$, $N_{\mathrm{tot}} < S_{\mathrm{dS}}/2$ vs $N_{\mathrm{scr}} = 2N_{\mathrm{TCC}} + \ln(8\pi^2)$, comoving classicality bound $T_{\mathrm{cl}} \approx 3.1\times 10^{11}\text{ GeV}$) |
| C. Pattern: $\Lambda \leftrightarrow$ volume | `C_lambda_volume_pattern.md` (+ `trackC_verify.py`) | Unify unimodular gravity, black-hole chemistry, sequestering, 3-form charges, and Jacobson causal diamonds | **done** (3 theorems proved & sympy-checked: unified Iyer–Wald 3-form presymplectic current $\boldsymbol{\omega}_\Lambda \to \int_\Sigma\iota_v\boldsymbol{\epsilon}$; exact dS causal-diamond law $\delta(A/4G)-\frac{k}{4G}\delta V_{\mathrm{spatial}} = -\beta_\zeta V_\zeta\delta\Lambda/(8\pi G)$ for all $R \in (0,\ell]$; $V_{\mathrm{spatial}}/V_\xi = 3\pi/4$; local sequestering = bi-unimodular HT) |
| D. Data / falsifiers | `D_data_falsifiers.md` (+ `trackD_verify.py`) | Resolve "$\Lambda$ can only decrease" vs 2026 unimodular dissipation (`2607.03272`, `2607.09750`, `2609.10574`); build DESI DR3 / Euclid forecast | **done** (GSL tension resolved via exact $\dot\Lambda$ cancellation in $\dot H, \dot S_H$ + low-$S$ bath requirement; DESI DR2 diffusion fit reproduces $\gamma_d=+0.00090\pm0.00037$ $H_0$-pull & late-$z$ AIC/BIC failure; Fisher+CLOE forecast: DESI DR3 $3.49\sigma$, DESI 5-yr+SO+Rubin $5.05\sigma$, Euclid $6.24\sigma$, combined $8.23\sigma$ on DES-Dovekie S2) |
| Synthesis | `reports/Unimodular observer clock proofs.md` | Synthesise Tracks A–D with Phase 1 report and map Phase 3 | **done** |

## Phase 3 (ready to start — recommended next tracks for the next worker)
Create a new branch (e.g. `phase3-extensions`) from `main`, create `research_notes/Phase 3 extensions/`, and fast-forward into `main` at each completed milestone:

1. **Track E — Full CMB Perturbation Likelihood for Unimodular Diffusion:** Modify `CLASS` or `CAMB` for $\dot\rho_m + 3H(1+\gamma_d)\rho_m = 0$ and test against full Planck PR4 + ACT DR6 + DESI DR2 + DES-Dovekie SNe (checking whether Track D's background $\Delta\chi^2 = -5.74$ survives CMB lensing and ISW constraints).
2. **Track F — Shockwave Scrambling & Heavy-Clock Algebra for the Unimodular Clock:** Test whether the global unimodular clock $(\tilde s, -S_{\mathrm{dS}})$ evades Cui & Kolchmeyer's ([arXiv:2607.13665](https://arxiv.org/abs/2607.13665)) scrambling breakdown of the KMS trace (since it carries no localized worldline stress-energy), and check Han & Hu's ([arXiv:2610.14175](https://arxiv.org/abs/2610.14175)) heavy-clock semiclassical correlators for the unimodular sector.
3. **Track G — Bi-Unimodular (Local Sequestering) Crossed Product:** Quantize both 3-forms $(A_3, \hat A_3)$ of Kaloper–Padilla–Stefanyszyn–Zahariade ([arXiv:1505.01492](https://arxiv.org/abs/1505.01492)) on the static patch and test whether radiative vacuum-energy cancellation survives inside the Type $\mathrm{II}_1$ operator algebra.
4. **Track H — Audit of Causal-Set Gauss–Bonnet Sign Mechanism:** Audit [Tsilioukas (arXiv:2611.06102)](https://arxiv.org/abs/2611.06102) in full detail to test whether discrete Gauss–Bonnet topology change produces a rigorous lower bound $\Lambda_{\min} > 0$ compatible with Theorem A.2.

## Workflow rules for workers
- Label every claim: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved & script-checked), or **[CONJECTURE]**.
- Never cite an arXiv ID without verifying it via `export.arxiv.org` API or HTML.
- Keep a reproducible verification script (`*_verify.py`) plus its saved printed output and JSON results alongside every derivation note.
- Update this `HANDOVER.md`, commit cleanly, fast-forward `main`, and push after every completed track.
