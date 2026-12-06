# P4-L1: Literature Position and Research-Direction Review

**Date:** 2026-12-07 | **Base commit:** `038bb89` | **Scope:** arXiv API (`hep-th`, `gr-qc`, `astro-ph.CO`) + INSPIRE-HEP citation intersections (`2206.10780`, `2308.03663`, `2601.07911`) verified 2026-12-07.

## Executive Summary

1. **No exact 4D UOC predecessor found, but the programme faces a near-fatal structural obstruction.** Our arXiv and INSPIRE searches found no paper constructing a 4D CLPW Type $\mathrm{II}_1$ static-patch algebra from the Henneaux–Teitelboim (HT) 4-volume zero mode; however, the 2D JT analogue is already published (`2501.17213`, `2601.07911`), variable-$\Lambda$ observer algebras exist (`2308.03663`), and intrinsic cosmological clocks are well developed (`2406.02116`, `2504.07630`, `2602.22153`) **[ESTABLISHED]**.
2. **Honest verdict on UOC:** As originally pitched ("HT zero mode = 4D CLPW observer clock"), UOC is **not a mere relabeling** of a single theorem, **but looks like a dead end unless pivoted into a sharp obstruction/no-go theorem**. Recent 4D algebraic gravity (`2511.00622`, `2601.07910`) shows static-patch dressing requires localized $SO(1,3)$ and horizon-shape edge modes; a single global HT zero mode $(T,\Lambda)$ cannot fix a worldline, satisfy $\ell\ge 1$ constraints, or generate Weyl translations on a bounded-below spectrum (E-21).
3. **Track E Closure 2 ($Q = 3\gamma_d H\rho_c$) is superseded by 2025–2026 DESI DR2 literature.** Full MCMC + Bayesian-evidence fits already exist (`2504.00994`, `2510.11363`, `2606.05005`, `2608.21938`, `2603.21675`) and find $\beta = 3\gamma_d \approx 0.0015\pm 0.0009$ ($\sim 1.5\text{--}1.9\sigma$, $\sigma_8\approx 0.822\text{--}0.825$) with **strong Bayesian disfavoring vs $\Lambda$CDM** ($\ln\mathcal B \approx -4.4$ to $-9.0$), whereas $Q\propto H_0\rho_{\rm de}$ (`2510.11363`, `2610.30784`) or sign-reversing $Q(z)$ (`2506.18477`) are preferred. Moreover, `2603.21675` shows unimodular diffusion maps at perturbation level to $\delta Q=0$ ($Q\propto\rho_{\rm de}$), not $Q\propto H\rho_c$ **[ESTABLISHED]**.
4. **Best remaining targets:** (1) a provable 4D no-go/structural theorem for global zero-mode clocks vs $SO(1,3)$/edge-mode algebras; (2) the first seed-marginalized, real-likelihood DESI DR2 + CMB + SNe test of Sorkin's everpresent $\Lambda$ (zero published DESI fits found); (3) a focused Track E closure comparison using the validated P4-E1 pipeline adding $\delta Q=0$ ($Q\propto\rho_{\rm de}$) and free $\sum m_\nu$; and (4) a covariant phase-space theorem on the Track G Killing-time non-closure (E-55) and discrete flux lattices.

---

## 1. Literature Position on the Two Core Questions

### 1.1 Unimodular / Dynamical-$\Lambda$ Clocks vs Observer Algebras
- **Closest prior/concurrent work [ESTABLISHED]:**
  - **2D HT unimodular clock $\leftrightarrow$ holographic observer:** Alexandre, Etkin & Rassouli (`2501.17213`) formulate 2D HT JT gravity with Page–Wootters unimodular time; Etkin & Rassouli (`2601.07911`) prove that on the Euclidean disk with mixed boundary conditions and a field redefinition, 2D HT bulk time reduces to a $(0+1)$D boundary observer action ($U(1)$ phase mode + Schwarzian).
  - **Variable-$\Lambda$ observer algebras:** Witten (`2308.03663`) already extends the CLPW (`2206.10780`) worldline algebra across de Sitter vacua with varying $\Lambda$ weighted by Hartle–Hawking $e^{S_{\rm dS}}$, without invoking HT unimodular gravity.
  - **Intrinsic clocks in cosmological/subregion crossed products:** Chen & Penington (`2406.02116`, inflaton / SdS), Speranza (`2504.07630`, flow of weights), Blommaert & Chen (`2602.22153`, York-time extrinsic curvature in JT subregions and closed universes, showing non-isometric clocks produce bulk entropy terms), and Chandrasekaran & Flanagan (`2601.07915`, null-surface corner edge modes yielding Type $\mathrm{II}_\infty$, GSL, and QFC).
  - **4D obstructions to a global zero-mode clock:** Chen & Xu (`2511.00622`) show 4D perturbative consistency requires gauging the full $SO(1,d)$ isometry group via a covariant localized geodesic observer; Klinger, Kudler-Flam & Satishchandran (`2601.07910`) prove that gravitational backreaction perturbs horizon shape (infinite boost supertranslations), requiring a localized observer with rotational kinetic and non-gravitational binding energy for Type $\mathrm{II}_1$. Meanwhile, Cui & Kolchmeyer (`2607.13665`), Harlow & Zhao (`2607.14215`), and Chen, Stanford, Tang & Yang (`2607.14042`) establish anti-scrambling and trace cyclicity/positivity violations in dS OTOCs, while Han & Hu (`2610.14175`) identify semiclassical correlator failure and time-reversal doubling.
  - **Quantum unimodular dS & local sequestering:** Gielen & Neves (`2412.01907`, unitary unimodular time resolves flat dS horizon with strong quantum effects), Yamashita (`2602.19704`, self-adjointness excludes $\Lambda<0$ in a minimal model), Afshordi & Magueijo (`2209.07914`, early-universe classicality bound), Bufalo, Klusoň & Oksanen (`1606.01282`, canonical Hamiltonian and path integral over $(\Lambda,G)$ for Kaloper et al.'s local sequestering `1505.01492`), and Hallam & Magueijo (`2511.13562`, a distinct disformal "bimodular gravity").

### 1.2 Interacting Vacuum ($Q \propto H\rho_c$) and Unimodular Diffusion with DESI DR2
- **Geodesic-CDM interacting vacuum formalism [ESTABLISHED]:** Track E's Closure 2 ($\delta V=0$ in CDM-comoving synchronous gauge, $Q^\mu = Q u_c^\mu$) is the standard geodesic-CDM interacting vacuum framework of Borges & Wands (`1709.08933`), Martinelli et al. (`1902.10694`), and Kaeonikhom et al. (`2210.05363`), recently extended by Gao, Xue & Zhang (`2611.11835`) and Guedezounme, Dinda & Maartens (`2612.02202`).
- **DESI DR2 constraints on $Q = \beta H\rho_c$ ($\beta = 3\gamma_d$) [ESTABLISHED]:**
  - **Pan, Paul, Saridakis & Yang (`2504.00994`):** $\rho_{\rm dm}\propto a^{-3+\delta}$ on Planck 2018 + DESI DR2 + SNe (Pantheon+, Union3, DESY5) gives $1\text{--}2\sigma$ in $\Delta\chi^2_{\min}$, with $\Delta\mathrm{AIC}>0$ and $\ln B_{ij}\in[-9.0,-6.5]$ strongly favoring $\Lambda$CDM.
  - **Tian-Nuo Li et al. (`2510.11363`):** Full Planck/ACT/SPT + DESI DR2 + DESY5/Pantheon+ test of four kernels; **I$\Lambda$CDM2 ($Q=\beta H\rho_c$, $\beta=3\gamma_d$)** gives $\beta = 0.0015\pm 0.0009$ (Planck+DESI+DESY5, $1.7\sigma$), $0.0017\pm 0.0009$ (+Pantheon+, $1.9\sigma$), $0.0032\pm 0.0013$ (ACT+DESI+Pantheon+, $2.5\sigma$), with **$\ln\mathcal B = -7.51$ (Planck), $-4.37$ (ACT), $-6.32$ (SPT)** strongly disfavoring I$\Lambda$CDM2, whereas I$\Lambda$CDM3 ($Q=\beta H_0\rho_{\rm de}$) reaches $3.4\sigma$ and $\ln\mathcal B = +1.09\text{ to }+2.13$.
  - **Hui Li et al. (`2606.05005`):** Planck + DESI DR2 + DES-Dovekie/Pantheon+/DESY5 with free $\sum m_\nu$; I$\Lambda$CDM2 gives $\beta = 0.0018\pm 0.0010$ (CMB+DESI, $\sigma_8=0.8250\pm 0.0091$, $\Delta\chi^2_{\rm MAP}=-0.97$, $\Delta\mathrm{DIC}=-0.49$) and $\beta = 0.0015\pm 0.0010$ (+DES-Dovekie, $\sigma_8=0.8225\pm 0.0089$, $\Delta\chi^2_{\rm MAP}=-0.20$, $\Delta\mathrm{DIC}=+0.72$), matching Track E's parameter point while uniquely relaxing $\sum m_\nu < 0.129\text{ eV}$ (vs $<0.051\text{ eV}$ for $Q\propto H_0\rho_{\rm de}$).
  - **Yang et al. (`2608.21938`) & Zhao-Yu Li et al. (`2610.30784`):** Confirm Bayesian evidence favors $\Lambda$CDM for $\rho_{\rm dm}\propto a^{-3+\delta}$ with Planck + DESI DR2 + DES-Dovekie, while $Q\propto\rho_{\rm de}$ models perform significantly better. Non-parametric interacting vacuum reconstruction (`2506.18477`) prefers a sign-reversing $\beta(z)$ ($\Delta\chi^2=-17.76$ with DESY5).
- **Direct unimodular-diffusion DESI DR2 papers [ESTABLISHED]:** Kashyap & Singh (`2603.21675`) explicitly map unimodular diffusion to $Q=\xi H\rho_{\rm dm}$ ($\xi=0.0018$) and $Q=\xi H\rho_{\rm de}$ ($\xi=-0.0197\pm 0.0076$) with DESI BAO, and show linear unimodular diffusion requires homogeneous $\delta Q=0$ ($Q\propto\rho_{\rm de}$). Chavarría et al. (`2607.09750`), Gomez, Palma & Cruz (`2609.10574`), and Cruz, González & Palma (`2601.17281`) fit unimodular diffusion to Planck + DESI DR2 + DESY5/DES-Dovekie (mild $\Delta\chi^2$, BIC favors $\Lambda$CDM). Cruz & Lepe (`2611.13269`) establish the Hayward–Kodama GSL in unimodular diffusion and show rest-mass-conserving CDM forbids phantom diffusion.

---

## 2. Project Claims vs. Literature

| Report / ID | Project Claim (post-audit status) | Classification | Literature & Assessment |
|---|---|---|---|
| **P1** | HT $(\Lambda,T)$ conjugacy & linear $\mathrm{dS}_4$ shift $\delta(A/4G)=-\beta\langle \hat H_U\rangle$ (`[DERIVED HERE]`) | **Already known** | HT conjugacy is classic; varying-$\Lambda$ first law in `1812.01596` §3.3.3; CLPW observer shift in `2206.10780` Eq. (60). Matching coefficients is elementary. |
| **P1, A.2–A.3** | 4D UOC Type $\mathrm{II}_1$ algebra, direct integral over $\Lambda$, forced $\Lambda_{\min}>0$ (`[CONJECTURE]`) | **Partially known (obstructed)** | Variable-$\Lambda$ observer algebra in `2308.03663`; 2D HT boundary clock in `2601.07911`; $\Lambda>0$ from self-adjointness in `2602.19704`. Obstructed in 4D by $SO(1,3)$/edge modes (`2511.00622`, `2601.07910`) and Pauli theorem (E-21). |
| **P1** | Everpresent $\Lambda$ chain ($\Lambda\sim 1/\sqrt V$) and DESI DR2 BAO+CMB screen (`[DERIVED HERE]`, bound retracted E-6) | **Chain already known; first seed-marginalised DESI DR2 test done in P4-EV1** (`EV1_everpresent_lambda.md`) | Chain in `1706.04287`, `2304.03819`, `2307.13743` (pre-DESI CMB $\Delta\chi^2\approx +157$). Zero arXiv hits for everpresent $\Lambda$ + DESI; repo screen needs seed-marginalized likelihood. |
| **A.1, A.4** | Classical Killing/modular maps; exact $+3\pi Gm^2$ $O(G)$ split between $\delta\Lambda$ and SdS (`[DERIVED HERE]`) | **Partially known / apparently new (A.4)** | Canonical maps & SdS entropy are standard; explicit $+3\pi Gm^2$ split diagnosing global-$\Lambda$ vs localized-mass backreaction appears new. |
| **A.5** | 4D Stokes reduction of HT 3-form to observer worldline action (`[CONJECTURE]`, sign fixed E-25) | **Partially known (2D)** | Proven in 2D JT via mixed BCs + $U(1)$ redefinition (`2601.07911`); unproved in 4D and impossible via smooth global primitive on closed $S^4$. |
| **B.1–B.4** | FRW first law, inflaton-to-HT handover (`[CONJECTURE]`), $N<S_{\max}/2$, radiation classicality | **Already known / partially known** | $N<S_{\max}/2$ recovers `0704.1814`; classicality reproduces `2209.07914`; intrinsic cosmological crossed products already built in `2406.02116`, `2504.07630`, `2602.22153`. |
| **C.1–C.3** | Common Iyer–Wald 3-form, $\mathrm{dS}_4$ causal-diamond first law, local sequestering check | **Already known** | `1812.01596` §3.3.3 already includes HT 3-form in causal diamonds; local sequestering and its canonical formulation are in `1505.01492` & `1606.01282`. |
| **D.1** | Expanding FRW area-entropy non-decrease under $Q=3\gamma H\rho_m$ (`[DERIVED HERE]`) | **Now superseded by literature** | Cruz & Lepe (`2611.13269`) derive full open-system thermodynamics and Hayward–Kodama GSL for unimodular diffusion. |
| **D.2–D.3** | Background DESI DR2 diffusion fit & synthetic Fisher forecasts (`[CONJECTURE]` reach) | **Now superseded by literature** | Full-likelihood DESI DR2 fits in `2504.00994`, `2510.11363`, `2606.05005`, `2603.21675`, `2607.09750`, `2609.10574`; survey forecasts in `2603.24554`. |
| **E.1–E.2** | Full Boltzmann fits: Closure 1 (barotropic) & Closure 2 (geodesic CDM $Q=3\gamma_d H\rho_c$) | **Closure 2 superseded; Closure 1 partially known** | Closure 2 formalism (`1709.08933`, `1902.10694`) and DESI DR2+CMB+DES-Dovekie fits (`2510.11363`, `2606.05005`, `2608.21938`) already exist ($\beta\approx 0.0015\pm 0.0010$, $\ln\mathcal B\ll 0$). Closure 1 positive-$\gamma_d$ DESI+CMB bound is minor/new once cleanly re-run. |
| **F.1–F.4** | Pure-$\mathrm{dS}_4$ dipole-subtracted shockwave $G^\perp(\Theta)$, finite-band kernel, tetrad doubling (`[CONJECTURE]`) | **Partially known / superseded** | $\mathrm{dS}_4$ shockwave equation (`hep-th/9408169`), $\ell=1$ zero modes & observer recoil (`2607.13665`, `2607.14042`), anti-scrambling (`2607.14215`), and heavy-clock doubling (`2610.14175`) are published. Only the explicit 4D angular zeros ($32.89^\circ, 144.15^\circ$) and tapered state check are minor additions. |
| **G.1–G.3** | Bi-unimodular local sequestering symplectomorphism, Killing non-closure, Type $\mathrm{II}_\infty$/lattice (`[CONJECTURE]`) | **Partially known / apparently new (G.1 obstruction)** | Canonical local sequestering is in `1606.01282`; disformal "bimodular gravity" in `2511.13562`. Non-closure of $\iota_v\omega\propto\beta^{-1}dX$ across varying $K$ (E-55) appears new. |
| **H.1** | Audit of Tsilioukas (`2611.06102`) causal-set Gauss–Bonnet sign mechanism | **Partially known (local check)** | Direct critique of `2611.06102` (cf. `2611.22731` on GB fixing Type II entropy ambiguity); self-consistent abundance re-solve (E-61) is a clean local correction, saddle/Lorentzian physics open. |

---

## 3. Ranked Research Directions (Value vs. Effort)

1. **Rank 1 (Highest Value / Medium Effort — Provable Theorem): 4D Obstruction & Necessary-Conditions Theorem for Global Zero-Mode Clocks in de Sitter Algebras**
   - *Why:* Turns the conjectural core of Phases 1–3 into an airtight, honest, publishable theorem resolving E-1, E-2, E-9, E-21, E-25, E-50, and E-55.
   - *Provable statements:* (a) On $\mathrm{dS}_4$, the HT zero mode $(T,\Lambda)$ is an $SO(1,3)$ singlet, so it commutes with all boost/rotation Abbott–Deser charges and cannot dress static-patch observables against linearized $SO(1,3)$ constraints (`2511.00622`), $\ell\ge 1$ horizon-shape edge modes (`2601.07910`), or $\ell=1$ shockwave zero modes (`2607.14042`); (b) any lower-bounded $\Lambda\ge\Lambda_{\min}>0$ obstructs a self-adjoint Weyl time-translation generator (Pauli obstruction, E-21), restricting clocks to POVMs or extended algebras; (c) in covariant phase space on an excised static patch (fixing E-25/E-26), prove the minimal corner/worldline degrees of freedom required to lift the HT first law to a crossed product.
   - *First step:* Compute the exact Iyer–Wald presymplectic form $\Omega_{\rm HT}$ for 4D HT gravity on an excised static patch with $SO(1,3)$ Killing variations in SymPy (`trackA`/`trackC` codebase) and verify explicitly that $\delta H_\xi^{\rm HT} = 0$ for all non-time-translation $SO(1,3)$ generators.

2. **Rank 2 (High Value / Medium Effort — Heavily Supported Data Test): First Seed-Marginalized Real-Likelihood Test of Everpresent $\Lambda$ against DESI DR2 + CMB + SNe**
   - *Why:* Verified **zero** published everpresent-$\Lambda$ fits to DESI DR2 exist; replaces the retracted Phase 1 background screen (E-6) with a genuinely original, decisive empirical result.
   - *Deliverable:* Compute the true seed-marginalized likelihood and Bayesian evidence $\ln\mathcal B$ (via Monte Carlo / nested sampling over stochastic realizations, $\alpha$, $a_s$, and cosmological parameters) for DNY Model 1 and Model 2 (`2304.03819`, `2307.13743`) using the pinned released DESI DR2 BAO, DES-Dovekie / Pantheon+ SNe, and Planck distance/Boltzmann likelihoods already validated in P4-E1.
   - *First step:* Reuse P4-E1's pinned DESI DR2 + DES-Dovekie likelihood modules (`tools/cosmo_boltzmann/`) to replace `bridge_calc.py`'s conditional grid with a calibrated importance-sampled marginal likelihood over stochastic seeds.

3. **Rank 3 (Medium-High Value / Low Effort — Real-Likelihood Data Test Already 80% Built): Pivoted Track E Perturbation Comparison (Closure 1 vs Closure 2 vs $\delta Q=0$ Vacuum Diffusion + $\sum m_\nu$)**
   - *Why:* Re-running Closure 2 alone duplicates `2510.11363` and `2606.05005`. Pivoting the already-validated P4-E1 pipeline (`CLASS` + Planck 2018 + SimAll + PR4 + DESI DR2 + DES-Dovekie) to directly compare **all three** unimodular closures—barotropic Closure 1, geodesic-CDM Closure 2, and Kashyap–Singh's (`2603.21675`) homogeneous $\delta Q=0$ ($Q\propto\rho_{\rm de}$) closure—with free $\sum m_\nu$ closes E-43–E-49 and tests the live neutrino-mass relaxation anomaly (`2606.05005`) in one unified codebase.
   - *First step:* Implement a second-gauge consistency check (Newtonian vs synchronous at $\gamma_d\neq 0$, closing E-43), run `run_trackE_clean.py --profiles` for Closure 1 & 2, and add the $\delta Q=0$ ($Q=\beta H_0\rho_{\rm de}$) branch plus free $\sum m_\nu$.

4. **Rank 4 (Medium Value / Medium Effort — Provable Classical/Semiclassical Theorem): Covariant Phase Space Non-Integrability & Discrete Flux Lattices in Local Sequestering (Track G)**
   - *Why:* Audit E-55 uncovered a genuinely new obstruction: for Kaloper et al.'s two-4-form local sequestering (`1505.01492`, `1606.01282`), the Killing-time symplectic contraction $\iota_v\omega\propto\beta^{-1}dX$ is non-closed across varying $K=\kappa_{\rm ren}^2$.
   - *Provable statements:* Prove rigorously when a sector-dependent lapse restores integrability, and prove whether compact/quantized 4-form fluxes (charged membranes, `2305.02349`) obstruct exact radiative cancellation of arbitrary UV vacuum shifts $\delta V_{\rm vac}$ (resolving E-55, E-58).
   - *First step:* Derive the full covariant presymplectic 2-form of `1505.01492` Eq. (7) on the static patch and test integrability $d(\iota_v\omega)=0$ symbolically across all $(K,\Lambda)$ variations.

*Deprioritize:* Track D synthetic Fisher forecasts (superseded), further pure-$\mathrm{dS}_4$ UOC scrambling claims without a 4D observer Hilbert space (Tracks F.1/F.4), and speculative Track H torsion-balance bounds (E-63).

---

## 4. Verified Bibliography (All IDs Checked via `export.arxiv.org` API, 2026-12-07)

| arXiv ID | First Author | Title |
|---|---|---|
| `hep-th/9408169` | K. Sfetsos | On Gravitational Shock Waves in Curved Spacetimes |
| `0704.1814` | N. Arkani-Hamed | A Measure of de Sitter Entropy and Eternal Inflation |
| `1505.01492` | N. Kaloper | A Manifestly Local Theory of Vacuum Energy Sequestering |
| `1606.01282` | R. Bufalo | Canonical formulation and path integral for local vacuum energy sequestering |
| `1706.04287` | Y. J. Ng | Effective Cosmological Constant and Dark Energy |
| `1709.08933` | H. A. Borges | Growth of structure in interacting vacuum cosmologies |
| `1812.01596` | T. Jacobson | Gravitational Thermodynamics of Causal Diamonds in (A)dS |
| `1902.10694` | M. Martinelli | Constraints on the interacting vacuum -- geodesic CDM scenario |
| `2002.01326` | L. Aalsma | Chaos and complementarity in de Sitter space |
| `2112.12828` | E. Witten | Gravity and the Crossed Product |
| `2206.10780` | V. Chandrasekaran | An Algebra of Observables for de Sitter Space |
| `2209.07914` | N. Afshordi | Lower bound on the cosmological constant from the classicality of the Early Universe |
| `2210.05363` | C. Kaeonikhom | Observational constraints on interacting vacuum energy with linear interactions |
| `2304.03819` | S. Das | Aspects of Everpresent $\Lambda$ (I): A Fluctuating Cosmological Constant from Spacetime Discreteness |
| `2305.02349` | N. Kaloper | de Sitter Space Decay and Cosmological Constant Relaxation in Unimodular Gravity with Charged Membranes |
| `2306.01837` | K. Jensen | Generalized entropy for general subregions in quantum gravity |
| `2307.13743` | S. Das | Aspects of Everpresent $\Lambda$ (II): Cosmological Tests of Current Models |
| `2308.03663` | E. Witten | A Background Independent Algebra in Quantum Gravity |
| `2405.00114` | J. De Vuyst | Gravitational entropy is observer-dependent |
| `2406.02116` | C.-H. Chen | A clock is just a way to tell the time: gravitational algebras in cosmological spacetimes |
| `2412.01907` | S. Gielen | Low-curvature quantum corrections from unitary evolution of de Sitter space |
| `2501.17213` | B. Alexandre | Unimodular JT gravity and de Sitter quantum cosmology |
| `2503.14738` | DESI Collaboration | DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints |
| `2504.00994` | S. Pan | Interacting dark energy after DESI DR2: a challenge for $\Lambda$CDM paradigm? |
| `2504.07630` | A. J. Speranza | An intrinsic cosmological observer |
| `2506.18477` | Y.-H. Li | Cosmic sign-reversal: non-parametric reconstruction of interacting dark energy with DESI DR2 |
| `2510.11363` | T.-N. Li | Updated constraints on interacting dark energy: A comprehensive analysis using multiple CMB probes, DESI DR2, and supernovae observations |
| `2511.00622` | B. Chen | An algebra for covariant observers in de Sitter space |
| `2511.13562` | J. Hallam | Bimodular Gravity: Vacuum Evolution with a Frame-Dependent Phantom Crossing |
| `2601.07910` | M. S. Klinger | Generalized Entropy is von Neumann Entropy II: The complete symmetry group and edge modes |
| `2601.07911` | A. Etkin | Unimodular time in JT gravity: a holographic clock |
| `2601.07915` | V. Chandrasekaran | Subregion algebras in classical and quantum gravity |
| `2601.17281` | N. Cruz | Dissipative Unimodular Gravity: Linking Energy Diffusion to Bulk Viscosity as an Alternative to $\Lambda$CDM under DESI DR2 Data |
| `2602.19704` | S. Yamashita | Unimodular quantum cosmology in the connection representation: A minimal model |
| `2602.22153` | A. Blommaert | Time in gravitational subregions and in closed universes |
| `2603.21675` | G. Kashyap | Unimodular Diffusion and Interacting Vacuum Cosmology |
| `2603.24554` | R. Shah | Probing Interacting Dark Sectors with upcoming Post-Reionization and Galaxy Surveys |
| `2606.05005` | H. Li | Neutrino mass constraints in interacting dark energy models after DESI DR2 |
| `2607.09750` | J. Chavarría | Constraints on unimodular diffusion models with latest observables |
| `2607.13665` | W. Cui | A de Sitter Anti-Scrambling Algebra |
| `2607.14042` | Y. Chen | Negative shocks versus static patch holography |
| `2607.14215` | D. Harlow | Anti-scrambling and euclidean folds from observer correlators in de Sitter space |
| `2608.21938` | W. Yang | Beyond dynamical dark energy: the role of dark sector interactions after DESI DR2 |
| `2609.10574` | G. Gomez | Observational constraints on Diffusion Cosmologies in Unimodular Gravity from DESI DR2 |
| `2610.14175` | M. Han | Semiclassical state on algebra of observables for de Sitter space and time reversal symmetry |
| `2610.30784` | Z.-Y. Li | Constraints on interacting dark energy with a constant equation of state in light of DESI DR2: The role of the interaction term |
| `2611.06102` | S. A. Tsilioukas | Topology change and the Gauss Bonnet term in causal set theory: the sign of the cosmological term and the axion decay constant |
| `2611.11835` | L.-Y. Gao | Vacuum energy interacting with dark matter and dark radiation: alleviating the $H_0$-$S_8$ seesaw |
| `2611.13269` | M. Cruz | Viscosity heats, diffusion drains: Open-system thermodynamics in unimodular cosmology |
| `2611.22731` | S. A. Tsilioukas | The additive ambiguity of gravitational entropy fixed by the topology of the horizon |
| `2612.02202` | S. L. Guedezounme | A self-consistent interacting dark sector model |

---

## Journal entry (for manager to merge)

- **2026-12-07 — P4-L1, Literature position and research-direction review** (base `038bb89`). Verified 51 arXiv records via `export.arxiv.org` API and INSPIRE-HEP citation intersections. Found no 4D HT-clock CLPW construction, but 4D $SO(1,3)$/edge-mode requirements (`2511.00622`, `2601.07910`) strongly obstruct a pure global zero-mode clock, and 2D HT boundary clocks (`2601.07911`) plus variable-$\Lambda$ observer algebras (`2308.03663`) are published. Found Track E Closure 2 ($Q\propto H\rho_c$) and Track D.1 GSL superseded by 2025–2026 DESI DR2 papers (`2504.00994`, `2510.11363`, `2606.05005`, `2603.21675`, `2611.13269`), which disfavor $Q\propto H\rho_c$ by Bayes factor ($\ln\mathcal B\approx -4.4$ to $-9.0$). Recommended pivoting to: (1) a 4D zero-mode clock obstruction theorem, (2) a seed-marginalized everpresent-$\Lambda$ DESI DR2 test (no prior DESI fit found), and (3) a unified Track E closure + $\delta Q=0$ + $\sum m_\nu$ test. Added `research_notes/Phase 4/L1_literature_position.md`.
