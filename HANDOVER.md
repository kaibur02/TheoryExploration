# HANDOVER: read this first if you are continuing the work

## Standing objective (from the project owner)
Find answers about the origin of time, space and the universe that can be **proved or heavily supported**. Use other researchers' findings and theories to look for patterns and connections between them, and work toward a solution. Save progress often (commit + push after every milestone) so another worker can continue at any point.

## Where things stand (2026-12-06)
- **Phase 1 (done, merged to `main`):** Field survey (6 threads), arXiv fact-check (70 claims), first bridge derivation and DESI DR2 test of everpresent $\Lambda$.
  - Report: `reports/Bridging theories of cosmic origin.md`
  - Notes & code: `research_notes/Bridging theories of cosmic origin/` (`fact_check_arxiv.md` overrides the 6 survey notes; `bridge_calc.py` reproduces all Phase 1 numbers).
- **Phase 2 (done, merged to `main`):** Rigorous proofs beyond linear order, expanding FRW/inflation extension, unified $\Lambda \leftrightarrow \text{volume}$ geometry, and GSL/observational falsifier tests.
  - Report: `reports/Unimodular observer clock proofs.md`
  - Notes & code: `research_notes/Unimodular observer clock proofs/` (`A_theorem_proof.md`–`D_data_falsifiers.md`, `track{A,B,C,D}_verify.py`).
- **Phase 3 (done, merged to `main`):** Full CMB+lensing+BAO+SNe perturbation likelihoods, shockwave scrambling & heavy-clock algebra, bi-unimodular local sequestering crossed product, and causal-set Gauss–Bonnet audit.
  - Report: `reports/Phase 3 extensions.md`
  - Notes & code: `research_notes/Phase 3 extensions/` (`E_cmb_perturbation_likelihood.md`–`H_causal_set_gb_audit.md`, `track{E,F,G,H}_verify.py`).

| Track | File | Goal | State |
|---|---|---|---|
| **E. Full CMB perturbations** | `E_cmb_perturbation_likelihood.md` (+ `trackE_verify.py`) | Derive curl-free unimodular diffusion perturbations; fit modified `CLASS`/`CAMB` to real Planck 2018 TT+TE+EE + Planck PR4 Lensing + DESI DR2 BAO + DES-Dovekie SNe | **done** (corrected Track D baryon-scaling erratum; proved exact Closure 1 [$w=c_s^2=\gamma_d$] vs Closure 2 [$\delta\rho_\Lambda|_{\mathrm{sync}}=0$, $p_+=1+3\gamma_d$, $\Phi=\text{const}$]; real modified-`CLASS` fits show 3,000$\times$ split: Closure 1 ruled out $>41\sigma$ at Track D scale [$\gamma_d < 3.59\times 10^{-7}$ 95% CL]; Closure 2 gets $\Delta\chi^2=-6.61$ [$+2.69\sigma$] on CMB+PR4+DESI, weakened by DES-Dovekie SNe to $\Delta\chi^2=-3.96$ [$+2.01\sigma$, $\Delta\mathrm{BIC}=+3.85$], boosting $\sigma_8: 0.805\to 0.823$) |
| **F. Scrambling & heavy clock** | `F_scrambling_heavy_clock.md` (+ `trackF_verify.py`) | Test UOC against Cui–Kolchmeyer (`2607.13665`) shockwave scrambling & Han–Hu (`2610.14175`) heavy-clock correlators / time-reversal doubling | **done** (4 theorems proved & verified: pure-$\mathrm{dS}_4$ $\ell=0$ s-wave $\delta_{\ell=0}=-2G_N e^{2\pi T/\beta_{\mathrm{dS}}}P_U P_V<0$ survives at $M=0$ breaking non-perturbative OTOC trace at $t_{\mathrm{scr}}\approx 282.1\,\ell_{\mathrm{dS}}$ while preserving all-orders perturbative trace; $\ell=1$ becomes exact $SO(1,4)$ zero-dipole constraint eliminating early recoil; exact closed-form $G_{\mathrm{dS}_4}^\perp(\Theta)$ with two sign zeros at $32.89^\circ, 144.15^\circ$; two-sided UOC heavy-clock kernel with hard cutoff $E_{\max}-E_{\min}<S_{\max}$, literal $\alpha\to 0^+$ failure, midpoint Gaussian at $\bar\Lambda=2\Lambda_{\min}$; chiral metric HT $\mathcal{M}_+$ vs tetrad-doubled $\mathcal{M}_+\bar\otimes M_2(\mathbb{C})$) |
| **G. Bi-unimodular sequestering** | `G_biunimodular_sequestering.md` (+ `trackG_verify.py`) | Quantize both 3-forms of local sequestering (`1505.01492`) on static patch; test Type $\mathrm{II}_1$ finiteness & radiative cancellation | **done** (corrected Track C Jordan-frame erratum + footnotes 1 & 4; proved exact 2D symplectomorphism $(T_1,p_1;T_2,p_2)\mapsto(s_{\mathrm{mod}},X=-S_{\mathrm{dS}};\eta,\Pi_\eta=\kappa_{\mathrm{ren}}^2)$ with $\dot s_{\mathrm{mod}}=1/\beta$, $\dot\eta=0$, 50/50 Wald split; unconstrained quantization gives Type $\mathrm{II}_\infty$; restoring Type $\mathrm{II}_1$ requires superselection or compact/flux-quantized $\eta$ **plus** BOTH $\Lambda_{\mathrm{eff}}\ge\Lambda_{\min}>0$ AND weak-gravity floor $G_{\mathrm{ren}}\ge G_{\min}>0$ [unregulated by $\tanh$ Jacobians]; matter loops sequestered iff cutoff placed on IR flux ratio $|\int\hat F_4/\int F_4|\ge r_{\min}>0$) |
| **H. Causal-set GB audit** | `H_causal_set_gb_audit.md` (+ `trackH_verify.py`) | Audit Tsilioukas (`2611.06102`) causal-set Gauss–Bonnet sign mechanism against Theorem A.2 | **done** (reproduced valid algebra; documented 6 decisive flaws incl. fatal §V.5 Euclidean GB self-weight sign contradiction [$K3$ enhanced $10^{60}$ under standard Wick rotation vs runaway wormhole instability for $\bar\alpha>22.76$ under opposite sign], 62-order variance excess over Theorem A.2, and 26.5-order sub-mm lab unobservability) |
| **Phase 3 Synthesis** | `reports/Phase 3 extensions.md` | Synthesise Tracks E–H, record Phase 2 errata, and map Phase 4 | **done** |

## Phase 4 (ready to start — recommended next tracks for the next worker)
Create a new branch (e.g. `phase4-extensions`) from `main`, create `research_notes/Phase 4 extensions/`, and fast-forward into `main` at each completed milestone:

1. **Track I — Growth-of-Structure ($f\sigma_8$ / DES Y3 / KiDS-1000 $S_8$) & High-$\ell$ CMB (ACT/SPT) Test of Closure 2:** Test whether Closure 2's $+2.2\%$ $\sigma_8$ boost survives direct DESI full-shape RSD ($f\sigma_8(z)$) and weak-lensing $S_8$ likelihoods, and test sign-changing / piecewise unimodular diffusion against DESI DR2 + DES-Dovekie.
2. **Track J — Graviton-Loop Sequestering & Swampland Origin of $(G_{\min}, \Lambda_{\min})$:** Investigate whether Einstein-frame / multi-4-form sequestering extensions cancel graviton loops, and test whether Swampland / Weak Gravity / Higuchi / Festina Lente bounds constrain the dual Type $\mathrm{II}_1$ floors $(\Lambda_{\mathrm{eff}} \ge \Lambda_{\min} > 0,\, G_{\mathrm{ren}} \ge G_{\min} > 0)$ discovered in Track G.
3. **Track K — Multi-Partial-Wave 4D Eikonal Scrambling Algebra on the Dipole-Free Subspace:** Extend Track F's exact $G_{\mathrm{dS}_4}^\perp(\Theta)$ to the full 4D eikonal S-matrix with both $\ell = 0$ (negative time advance) and $\ell \ge 2$ (positive time delay) modes, testing whether angular scattering alters the pure s-wave anti-scrambling Type $\mathrm{III}_1$ / free-product transition of `2607.13665`.
4. **Track L — Semiclassical Correlators Across the Two-Clock Handover (Inflaton $\to$ UOC):** Combine Track F's two-sided heavy-clock kernel and tetrad time-reversal doubling with Phase 2 Track B's inflaton $\to$ unimodular handover across reheating.

## Workflow rules for workers
- Label every claim: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved & script-checked), or **[CONJECTURE]**.
- Never cite an arXiv ID without verifying it via `export.arxiv.org` API or HTML.
- Keep a reproducible verification script (`*_verify.py`) plus its saved printed output and JSON results alongside every derivation note.
- Keep external cosmological tools/data (`class_public`, `planck-lite-py`, `planck_PR4_lensing`, `DES-SN5YR`, etc.) outside the git repo (e.g., `/tmp/cosmo_tools/`), never committed into `TheoryExploration`.
- Update this `HANDOVER.md`, commit cleanly, fast-forward `main`, and push after every completed track.
