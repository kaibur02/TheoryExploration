# P4-D1: Next Research Directions After the Phase 4 Pivot

**Date:** 2026-12-07 (Australia/Perth) | **Base commit:** `8e8f44c`  
**Scope:** Scout 4–6 concrete, checkable, genuinely new research directions executable in a few worker-days, building on the repo's validated assets and bridging current (through Dec 2026) published literature on the origin of time, space, and the universe.  
**Claim labels (per `AGENTS.md`):** **[ESTABLISHED]** (verified primary source checked via `https://export.arxiv.org/api/query` on 2026-12-07), **[DERIVED HERE]** (already derived and script-verified in this repository, with pointer to the existing note/verifier), **[CONJECTURE]** (forward-looking hypotheses, unproved expected outcomes, feasibility/effort estimates, and anticipated findings).

---

## 0. Strategic Context and Reusable Assets

Phase 4 has clarified what is closed, what is reproduced, and what remains open:
- **Global 4D Henneaux–Teitelboim (HT) zero-mode clock is obstructed:** `T1_zero_mode_no_go.md` (**[DERIVED HERE]**, draft under adversarial review `P4-T1R`) proves five theorems showing that pure global 4D HT gravity ($d\Lambda = 0$, unbroken 2-form gauge symmetry) is an exact $\mathrm{SO}_0(1,4)$ singlet, drops out of all 10 Taub constraints, cancels symmetrically from $H_R - H_L$, fails $\mathrm{SO}_0(1,4)$ coadjoint-orbit ($\dim \ge 6$) and Pauli $(1,0)$ bounds, decouples from $\mathrm{SO}(3)$ and $\ell \ge 1$ horizon boost supertranslations, and—in Track G's bi-unimodular extension—has a non-integrable Killing flow across varying $K = \kappa_{\mathrm{ren}}^2$. Its only valid algebraic role in pure global HT is as a **central superselection label** $\Lambda$ once an external localized observer is present (matching Witten `2308.03663` **[ESTABLISHED]**).
- **Track E Closure 2 ($Q = 3\gamma_d H\rho_c$) is published interacting-vacuum $\Lambda$CDM:** 2025–2026 DESI DR2 papers (`2504.00994`, `2510.11363`, `2606.05005`, `2608.21938` **[ESTABLISHED]**) already fit $Q \propto H\rho_c$ and find it strongly disfavoured by Bayesian evidence ($\ln\mathcal{B} \approx -4.4$ to $-9.0$), while Kashyap & Singh (`2603.21675` **[ESTABLISHED]**) argue that linear unimodular diffusion maps to homogeneous $\delta Q = 0$ ($Q \propto \rho_{\mathrm{de}}$) rather than $Q \propto H\rho_c$.
- **Everpresent $\Lambda$ vs. DESI DR2 is decisively disfavoured at background level:** `EV1_everpresent_lambda.md` (**[DERIVED HERE]**) delivered the first seed-marginalised real-likelihood test (DESI DR2 BAO + DES-Dovekie SNe + DESI Appendix-A CMB prior), finding an $\alpha$-marginal Bayes factor $B \approx 4\times 10^{-11}\text{--}1.2\times 10^{-10}$ for Model 1 (with deep-tail replicate scatter) and $B \approx 10^{-4}$ for a secondary-source Model 2.

**Validated assets we can immediately deploy:**
1. **Validated full-Boltzmann cosmology pipeline** (`tools/cosmo_boltzmann/`): pinned `CLASS` + `planck-lite-py` high-$\ell$ TT/TE/EE + native Cobaya `SimAll` low-$\ell$ EE + `PlanckPR4Lensing` (CMB-conditioned, shared $A_{\mathrm{planck}}$) + pinned DESI DR2 all-tracer BAO + DES-Dovekie 1820 SNe, validated to within $0.73\sigma$ of DESI DR2 Table 5 **[DERIVED HERE]**.
2. **Validated fast background + stochastic-evidence pipeline** (`tools/everpresent/`): `evlib.py` (DESI DR2 BAO + DES-Dovekie SNe + calibrated $(\theta_\star, \omega_b, \omega_{bc})$ prior reproducing published DESI $\Lambda$CDM and $w_0w_a$ fits to $\le 0.3$ in $\chi^2$) plus multilevel splitting / rare-event infrastructure **[DERIVED HERE]**.
3. **Covariant phase-space, spectral, and algebraic symbolic verifiers** (`T1_verify.py`, `trackA`–`trackH` verifiers): tested SymPy/NumPy/SciPy/`mpmath` machinery for $\mathrm{dS}_4$ Killing fields, Iyer–Wald presymplectic forms, spherical harmonics, and bi-unimodular symplectomorphisms **[DERIVED HERE]**.

Below are **six** candidate directions—three mathematical-physics theorem tracks and three empirical/perturbative cosmology tracks—each scoped to yield a **new, checkable result in 2–4 worker-days**.

---

## 1. Candidate Research Directions

### Candidate 1: Minimal Escape Routes from T1 — 4D HT 2-Form Corner Edge Modes vs. Charged $(2+1)$-d Membranes in de Sitter Observer Algebras

- **Precise question:**
  P4-T1 rules out a CLPW observer clock in pure global 4D HT gravity under assumption **(A2)** ($d\Lambda = 0$ everywhere and unbroken 2-form gauge invariance $\delta_\alpha A_3 = d\alpha_2$). What happens under the **two minimal relaxations** of **(A2)**?
  1. **Part A (2-form corner/worldtube edge modes with $d\Lambda = 0$):** If 2-form gauge symmetry $\delta_\alpha A_3 = d\alpha_2$ is explicitly broken on the bifurcation 2-sphere $\mathcal{B} \cong S^2$ (or an excised timelike worldtube $\Gamma_{r_0} \cong \mathbb{R}\times S^2$) to introduce HT corner edge modes $\alpha_2|_{\mathcal{B}}$, while keeping bulk $d\Lambda = 0$, what is the exact rank and multipole content of the corner symplectic form $\Omega_\Lambda^{\mathrm{corner}} = \frac{1}{8\pi G}\int_{\mathcal{B}}\delta\Lambda \wedge \delta\alpha_2$? Specifically, prove whether **all $\ell \ge 1$ edge modes of $A_3$ lie in the degenerate kernel of $\Omega_\Lambda^{\mathrm{corner}}$** because $d\Lambda = 0$ restricts $\delta\Lambda$ to the $\ell = 0$ monopole—leaving at most a 2D $\ell=0$ phase space that *still* violates T1 Theorems 2 and 4 (`2511.00622`, `2601.07910`), unlike 2D JT (`2601.07911`) or metric corner edge modes (`2601.07915`, `2610.28719`) **[CONJECTURE]**.
  2. **Part B (Charged $(2+1)$-d membranes breaking $d\Lambda = 0$):** If instead $d\Lambda = 0$ is broken by a single dynamical Brown–Teitelboim / Kaloper charged membrane $\mathcal{W}$ (`2305.02349`) with tension $\mathcal{T} > 0$ and charge $q$ separating $\Lambda_R$ and $\Lambda_L = \Lambda_R - q$ in $\mathrm{dS}_4$, compute the exact linearized covariant phase space (Israel junction + Nambu–Goto + $q\int_{\mathcal{W}} A_3$) and $\mathfrak{so}(1,4)$ Noether charges: does a *rigid spherical* membrane still violate T1's $\dim \ge 6$ / $\ell \ge 1$ requirements, whereas a *deformable* charged membrane simultaneously (i) breaks the $P_R/P_L$ cancellation in $H_R - H_L$ via $\delta\Lambda_R - \delta\Lambda_L$, (ii) carries an $\mathrm{SO}_0(1,4)$ coadjoint orbit of dimension $\ge 6$ and $\ell \ge 1$ multipole charges, and (iii) supplies a bounded-below brane Hamiltonian or runs into a stability/backreaction obstruction? **[CONJECTURE]**

- **Prior art (verified via arXiv API) and why it is not already done:**
  - Chandrasekaran, Longo, Penington & Witten (`2206.10780`) construct the fixed-$\Lambda$ Type $\mathrm{II}_1$ static-patch algebra using a localized worldline observer **[ESTABLISHED]**.
  - Chen & Xu (`2511.00622`) impose all $\mathrm{SO}(1,d)$ constraints via a covariant geodesic observer QRF $L^2(\mathrm{SO}(1,d))$ **[ESTABLISHED]**.
  - Klinger, Kudler-Flam & Satishchandran (`2601.07910`) prove that gravitational backreaction generates infinite $\ell \ge 1$ horizon boost supertranslations ("edge modes"), requiring a localized multipole observer with rotational kinetic and non-gravitational binding energy for Type $\mathrm{II}_1$ **[ESTABLISHED]**.
  - Chandrasekaran & Flanagan (`2601.07915`) build Type $\mathrm{II}_\infty$ null-surface subregion algebras from metric corner edge modes, and Ciambelli, Freidel & Leigh (`2608.14449`) construct the null-hypersurface gravitational phase space **[ESTABLISHED]**.
  - Bonifacio, Hinterbichler, Law & Lochab (`2610.28719`) construct an EFT of $\mathrm{dS}_D$ horizon edge modes as Goldstone modes of $\mathrm{SO}(1,D)\times\mathrm{SO}(D-1) \to \mathrm{SO}(D-1)_{\mathrm{diag}}$ from metric diffeomorphism jets **[ESTABLISHED]**.
  - Etkin & Rassouli (`2601.07911`) reduce 2D HT JT gravity to a $(0+1)$-d boundary observer action ($U(1)$ phase + Schwarzian), and Fuentealba & Troncoso (`2309.15923`) derive $p$-form electrodynamics as edge modes of a topological field theory **[ESTABLISHED]**.
  - Kaloper (`2305.02349`) shows 4D HT gravity with charged $(2+1)$-d membranes causes $\mathrm{dS}_4$ decay and relaxes $\Lambda$ **[ESTABLISHED]**.
  - **Gap:** ArXiv and INSPIRE searches (2026-12-07) return **zero** papers computing the corner/worldtube symplectic rank of 4D HT 3-form edge modes on $\mathrm{dS}_4$ or testing whether a Kaloper charged $(2+1)$-d membrane can furnish the $\mathrm{SO}_0(1,4)$ and $\ell \ge 1$ observer degrees of freedom required by `2511.00622` and `2601.07910`.

- **What would be derived, computed, or fitted:**
  Pure analytical + symbolic/numerical derivation (no observational data):
  1. Compute the full Iyer–Wald corner presymplectic form $\Omega_{\mathrm{HT}}^{\mathrm{ext}}$ on $\Sigma_R$ with explicit 2-form edge mode $\alpha_2|_{\mathcal{B}}$ and on an excised worldtube $\Gamma_{r_0}$ (also directly resolving ERRATA E-26), decomposing $\alpha_2$ in spherical harmonics $Y_{\ell m}$ and computing the exact symplectic matrix rank and $\mathfrak{so}(1,4)$ / boost-supertranslation charges.
  2. Derive the coupled Einstein–HT–membrane action $S_{\mathrm{HT}} - \mathcal{T}\int_{\mathcal{W}} d^3\xi\sqrt{-\gamma} + q\int_{\mathcal{W}} A_3$ around a thin-wall static-patch bubble or equatorial/worldtube membrane in $\mathrm{dS}_4$, compute its Israel junction conditions, linearized normal-displacement spectrum $X_\perp(\tau,\Omega) = \sum_{\ell m} c_{\ell m}(\tau) Y_{\ell m}(\Omega)$, symplectic form, $\mathrm{SO}_0(1,4)$ moment map, and $O(G)$ horizon entropy shift (comparing to Track A's $+3\pi G m^2$ split).
  3. Verify every exterior-derivative, junction, harmonic, and Poisson-bracket identity symbolically and numerically in `T2_verify.py`.

- **Success vs. failure criteria:**
  - *Success:* (i) An airtight, machine-checked theorem proving that breaking 2-form gauge invariance on $\mathcal{B}$ or $\Gamma_{r_0}$ with bulk $d\Lambda = 0$ still has symplectic rank 2 ($\ell = 0$ only), extending T1's no-go to all 4D HT edge-mode models; AND (ii) an exact characterization of the charged-membrane phase space establishing either that a deformable membrane satisfies all T1 necessary conditions (explicit $\dim \ge 6$ orbit + $\ell \ge 1$ charges + energy spectrum) or that thin-wall instability / tachyonic $\ell = 0,1$ modes (cf. negative modes of $\mathrm{dS}$ bubbles) obstruct a bounded-below Type $\mathrm{II}_1$ clock.
  - *Failure:* If the membrane embedding in $\mathrm{dS}_4$ admits no static/stationary perturbative background without uncontrolled $O(1)$ backreaction, or if the membrane sector decouples trivially from $A_3$ and merely duplicates the pure-metric membrane EFT of `2610.28719`.

- **Feasibility with our tools:**
  Very high (**2–3 worker-days**) **[CONJECTURE]**. Builds directly on `T1_verify.py` (SymPy + NumPy, zero external data or heavy compute).

- **Novelty risk:**
  **Low–medium.** The 2026 de Sitter edge-mode literature (`2601.07910`, `2601.07915`, `2610.28719`) is active and fast-moving, though no group currently bridges 4D HT 3-forms / Kaloper membranes to CLPW observer algebras.

---

### Candidate 2: First Observational and Linear-Perturbation Test of Bimodular Gravity (`2511.13562`) Against DESI DR2 + DES-Dovekie + Planck

- **Precise question:**
  Hallam & Magueijo's *Bimodular Gravity* (`2511.13562`, Nov 2025) introduces a second, disformally related matter metric with a second unimodular volume constraint, producing a **non-propagating scalar** (avoiding standard quintessence/phantom ghosts at the level of degrees of freedom) that replaces $\Lambda$ with an evolving vacuum energy exhibiting a **frame-dependent phantom crossing** in Bimetric Unimodular Gravity (BUG), but *no* phantom crossing in Bimetric HT gravity (BHT) **[ESTABLISHED]**.
  1. **Background viability:** When confronted with real DESI DR2 BAO (`2503.14738`), DES-Dovekie SNe, and Planck CMB distance priors, can BUG's power-law / disformal volume-constraint evolution reproduce DESI's apparent phantom-crossing preference ($\Delta\chi^2 \sim -8$ to $-11$ vs. $\Lambda$CDM) with competitive $\Delta\mathrm{AIC}$ / $\Delta\mathrm{BIC}$, or does the rigid relation between the disformal factor and $H(z)$ fail the joint BAO+SNe+$\theta_\star$ fit?
  2. **Linear perturbation stability & full-CMB test:** Deriving the linear cosmological perturbation equations of BUG (and BHT) in both gravitational and matter frames, are scalar/tensor perturbations ghost-free ($c_s^2 \ge 0$, positive kinetic norms, luminal or bounded $c_T$) across the phantom crossing? If stable, how does BUG perform in a **full-Boltzmann CLASS** fit to Planck 2018 TT/TE/EE + SimAll EE + PR4 Lensing + DESI DR2 + DES-Dovekie (including free $\sum m_\nu$, testing whether its phantom crossing relaxes the DESI neutrino-mass tension)? **[CONJECTURE]**

- **Prior art (verified via arXiv API & INSPIRE-HEP) and why it is not already done:**
  - DESI Collaboration (`2503.14738`) reports a $2.8\text{--}4.2\sigma$ preference for dynamical dark energy ($w_0 w_a$ crossing $w = -1$) and tight $\sum m_\nu$ bounds **[ESTABLISHED]**.
  - Hallam & Magueijo (`2511.13562`, Nov 2025) formulate BUG, BHT, and diffeomorphism-invariant bimodular gravity, deriving **only homogeneous FLRW background equations** (§§4.1–4.4: BUG frame-dependent phantom crossing, power-law relative volume element; BHT speed of sound and absence of phantom crossing) with **no** cosmological perturbations and **no** observational data fits **[ESTABLISHED]**.
  - INSPIRE-HEP check (2026-12-07) confirms `2511.13562` has **only 2 citations** (`2601.07911` on 2D JT unimodular time; `2607.16395` on rolling Galileons), and arXiv queries for `bimodular` or `disformal` + `DESI` return **zero** observational or perturbation papers on `2511.13562`.
  - **Gap:** Both the linear perturbation stability analysis and the first real-data DESI DR2 + DES-Dovekie + Planck test of bimodular gravity are completely undone.

- **What would be derived, computed, or fitted (and with which data):**
  Two-stage gated pipeline:
  - *Stage 1 (Background fit + analytical perturbation audit):* Extract and symbolically verify the exact BUG and BHT FLRW equations (including the exact Jordan/matter-frame vs. Einstein/gravitational-frame observational dictionary for $D_M(z)$, $D_H(z)$, $r_d$, and $\theta_\star$) from `2511.13562`; fit BUG and BHT to the already-validated `tools/everpresent/evlib.py` likelihood (DESI DR2 13-point BAO + DES-Dovekie 1820 SNe + DESI Appendix-A $(\theta_\star, \omega_b, \omega_{bc})$ prior) reporting $\Delta\chi^2$, $\Delta\mathrm{AIC}$, $\Delta\mathrm{BIC}$, and Laplace/grid Bayes factor vs. $\Lambda$CDM and $w_0w_a$; simultaneously derive the quadratic perturbation action of BUG/BHT in SymPy to check ghost/gradient/tensor-speed ($c_T = 1$, GW170817) stability.
  - *Stage 2 (Conditional on Stage 1 passing):* Implement the verified BUG/BHT background and linear perturbation equations in a clean CLASS patch (or exact dark-fluid / modified-gravity mapping) and run the validated P4-E1 full-Boltzmann likelihood (Planck high-$\ell$ + SimAll EE + PR4 Lensing + DESI DR2 + DES-Dovekie, with and without free $\sum m_\nu$).

- **Success vs. failure criteria:**
  - *Success (either sign is publishable):* (a) Positive result: BUG passes ghost/gradient/$c_T$ checks and improves on $\Lambda$CDM in full DESI DR2 + Planck + DES-Dovekie with $\Delta\mathrm{BIC} < 0$ (or relaxes $\sum m_\nu$ above $0.059\text{ eV}$), giving the first empirically supported unimodular mechanism for DESI's phantom crossing; OR (b) Sharp falsification: BUG is ruled out either by a proved linear ghost/gradient/disformal-$c_T$ instability or by $\Delta\chi^2$ / $\Delta\mathrm{BIC} > +6$ against DESI DR2 + Planck + DES-Dovekie (establishing the first quantitative observational bound on bimodular gravity).
  - *Failure:* Only if the exact BUG/BHT field equations in `2511.13562` contain an unfixed arbitrary function $f(t)$ with too many functional degrees of freedom to make a falsifiable prediction without ad-hoc parameterization (checkable on Day 1 from §4.3.4's power-law ansatz).

- **Feasibility with our tools:**
  High (**1–2 worker-days** for Stage 1 background + perturbation stability; **+2 worker-days** for Stage 2 full CLASS fit if Stage 1 passes) **[CONJECTURE]**. Directly reuses `tools/everpresent/evlib.py` and `tools/cosmo_boltzmann/` with zero new data downloads.

- **Novelty risk:**
  **Very low.** Zero competing fits or perturbation analyses exist more than 12 months after `2511.13562` appeared.

---

### Candidate 3: Quantized 4-Form Fluxes, Membrane Jumps, and Radiative-Stability Obstructions in Local Vacuum Energy Sequestering

- **Precise question:**
  Kaloper, Padilla, Stefanyszyn & Zahariade's local sequestering (`1505.01492`, Eq. 7) and its graviton-loop extension "Omnia Sequestra" (`1606.04958`) cancel arbitrary continuous UV vacuum-energy shifts $\delta V_{\mathrm{vac}}$ via two continuous 4-form fluxes $(\Phi_1, \Phi_2) = (\int F_4, \int \hat F_4)$ coupled through **nonlinear** functions $\sigma(\rho_b/\mu^4)$ and $\hat\sigma(\kappa^2/M_{\mathrm{Pl}}^2)$ (`1505.01492` footnote 4 **[ESTABLISHED]**). In quantum gravity (Dirac quantization, Absence of Global Symmetries, Weak Gravity Conjecture for 3-forms; `2202.06977`, `2305.02349`, `2309.07223` **[ESTABLISHED]**), 4-form sectors must either carry quantized fluxes or couple to charged membranes.
  1. **Discrete-flux radiative obstruction (resolving ERRATA E-58):** Under the two canonical quantization prescriptions for compact 3-forms—(i) quantized conjugate momenta $(p_1, p_2) = (\sigma(\rho_b/\mu^4), \hat\sigma(\kappa^2/M_{\mathrm{Pl}}^2)) \in q_1\mathbb{Z}\times q_2\mathbb{Z}$, versus (ii) quantized integrated 4-form fluxes $(\Phi_1, \Phi_2) \in \tilde q_1\mathbb{Z}\times \tilde q_2\mathbb{Z}$—compute the **exact** sensitivity $\delta\Delta\Lambda(\delta V_{\mathrm{vac}})$ of the residual cosmological constant $\Delta\Lambda = -\frac{\mu^4}{2}\frac{\kappa_{\mathrm{ren}}^2\hat\sigma'}{M_{\mathrm{Pl}}^2\sigma'}\frac{\Phi_2}{\Phi_1}$ to a continuous UV shift $\delta V_{\mathrm{vac}}$! Specifically, test whether nonlinear $\sigma'' \neq 0$ (required by `1505.01492` footnote 4) forces a **nonzero radiative leakage** whenever $\Phi_1, \Phi_2$ or $p_1, p_2$ are discrete, and derive the exact minimum residual tuning $\min_{n_1,n_2}|\Delta\Lambda|$ allowed under the 3-form WGC tension/charge bounds of Kaloper & Westphal (`2309.07223`) **[CONJECTURE]**.
  2. **Covariant phase-space holonomy across $\kappa^2$-jumping membranes:** Extending P4-T1 Theorem 5 (exact Killing non-integrability $d(\iota_{v_K}\omega_{\mathrm{bi}}) = -\frac{1}{2K\beta}dK\wedge dX \neq 0$ **[DERIVED HERE]**), compute the exact closed-loop symplectic/thermodynamic holonomy $\oint \iota_{v_K}\omega_{\mathrm{bi}}$ when a static patch undergoes a cycle of $A_3$- and $\hat A_3$-membrane nucleations changing $(\Lambda_{\mathrm{eff}}, K = \kappa_{\mathrm{ren}}^2)$ discretely, and check whether the Gauss–Bonnet / "Omnia Sequestra" (`1606.04958`) and 5D lapse-sequestering (`2604.08659`) generalizations evade or inherit the same obstructions **[CONJECTURE]**.

- **Prior art (verified via arXiv API & INSPIRE-HEP) and why it is not already done:**
  - Local sequestering and graviton-loop sequestering: Kaloper et al. (`1505.01492`), Kaloper & Padilla (`1606.04958`), canonical/constraint analyses by Bufalo, Klusoň & Oksanen (`1606.01282`) and Svesko & Zahariade (`1812.11625`) **[ESTABLISHED]**.
  - Continuous UV loop dressing of rigid scalars: Lawrence & Seery (`2007.07058`) show non-graviton-sequestered models suffer UV dressing while the Gauss–Bonnet formulation absorbs it by rescaling **[ESTABLISHED]**.
  - Discrete 4-form discharge and WGC bounds: Kaloper (`2202.06977`, `2305.02349`) and Kaloper & Westphal (`2309.07223`) analyze **linear/polynomial** 4-form relaxation with irrational charges (replacing sequestering by Brown–Teitelboim decay), while Burgess & Quevedo (`2509.11340`) analyze non-propagating 3-form EFT dualities and Khoury, Muntz & Padilla (`2604.08659`) introduce 5D anisotropic-lapse sequestering **[ESTABLISHED]**.
  - **Gap:** INSPIRE checks of all 2023–2026 citers of `1505.01492` and `2305.02349` find **zero** papers proving the discrete-flux radiative-stability theorem for nonlinear local sequestering (`1505.01492`, `1606.04958`) under WGC bounds, and zero papers connecting `1505.01492`'s Killing-flow non-integrability (T1 Theorem 5) to discrete membrane-transition cycles.

- **What would be derived, computed, or fitted:**
  Exact analytical + SymPy/NumPy verification (`G2_verify.py`, extending `trackG_verify.py` and `T1_verify.py` §7):
  - Explicit radiative-leakage derivatives and finite-shift bounds $\Delta\Lambda(V_{\mathrm{vac}} + \delta V_{\mathrm{vac}})$ under both quantization schemes (quantized $p_i$ vs. quantized $\Phi_i$) for representative nonlinear functions ($\sigma(x) = x^n$, $e^x$, $\tanh x$, $\arctan x$).
  - Diophantine approximation / WGC minimum step-size bounds combining `1505.01492` Eq. (11) with `2309.07223`'s WGC inequalities $\mathcal{T}_i \le \sqrt{2} M_{\mathrm{Pl}} |q_i|$ (verifying exact coefficients from `2309.07223` primary text).
  - Exact 2-form curvature integral $\iint_{\mathcal{D}} d(\iota_{v_K}\omega_{\mathrm{bi}})$ over discrete $(X, K)$ transition plaquettes and explicit check for `1606.04958` (Gauss–Bonnet term).

- **Success vs. failure criteria:**
  - *Success:* A clean, machine-checked theorem specifying necessary and sufficient conditions on $(\sigma, \hat\sigma, q_1, q_2)$ for quantized local sequestering to preserve radiative stability (resolving ERRATA E-58) plus the exact phase-space holonomy of discrete $(X, K)$ transitions.
  - *Failure:* If the exact Dirac quantization condition in `1505.01492` forces $\sigma, \hat\sigma$ to be periodic so that the model trivially reduces to Kaloper's already-published linear-flux discharge (`2202.06977`, `2305.02349`) without new quantitative bounds. (Even proving that exact reduction would be a valid negative theorem, though narrower.)

- **Feasibility with our tools:**
  Very high (**2–3 worker-days**) **[CONJECTURE]**. Pure SymPy + NumPy + `mpmath` building directly on `trackG_verify.py` and `T1_verify.py`.

- **Novelty risk:**
  **Low.** Very small overlap with active 2026 groups; directly resolves an open repo erratum (E-58).

---

### Candidate 4: Everpresent $\Lambda$ Completion — Scatter-Free AIS Evidence, Full-CMB Boltzmann Test of Surviving Tails, and Causal-Set Correlation-Scale / Discrete-Jump Exclusion Map

- **Precise question:**
  P4-EV1 (`EV1_everpresent_lambda.md` **[DERIVED HERE]**) showed that original Model 1 everpresent $\Lambda$ is decisively disfavoured at background level ($B \approx 10^{-10}$), while leaving four concrete gaps: (i) orders-of-magnitude subset-simulation replicate scatter below $P \sim 10^{-9}$, (ii) compressed-CMB prior instead of full Boltzmann Planck TT/TE/EE + PR4 lensing, (iii) $\alpha \ge 0.02$ left as `[CONJECTURE]`, and (iv) a 6-order-of-magnitude gap to secondary-source smooth Model 2 ($B \approx 10^{-4}$, where $\sim 10^{-9}$ rare draws mimic DESI's $w_0w_a$ preference).
  1. When EV1's deep-tail scatter is eliminated via Annealed Importance Sampling (AIS) / Tempered Sequential Monte Carlo (SMC) AND the rare background-viable realizations ($\Delta\chi^2_{\mathrm{bg}} < 10$) are evaluated in **full Boltzmann CLASS** (Planck high-$\ell$ + SimAll EE + PR4 Lensing + DESI DR2 + DES-Dovekie, comparing PPF/smooth-DE vs. $c_s^2 = 1$ perturbation closures), do the late-time ISW, CMB lensing, and early-$\Lambda$ acoustic effects crush the surviving tail even further ($B_{\mathrm{full\,CMB}} \ll 10^{-12}$)?
  2. Scanning a **two-parameter causal-set stochastic-$\Lambda$ family**—primary-source Model 2 (`1703.06265`) generalized to variable log-scale correlation length $\tau_c$ (interpolating continuously from white-noise Model 1 to smooth Model 2, informed by Moradi, Yazdi & Zilhão `2407.03395`) PLUS a discrete Poisson step-decay variant motivated by Kaloper's *Discretely Evanescent Dark Energy* (`2506.04317`, where $\Lambda$ jumps downward stochastically at rate $\Gamma \gtrsim H_0^4$)—does **any** region of the $(\alpha, \tau_c)$ or $(\Gamma, \Delta\Lambda)$ plane achieve a competitive Bayes factor ($B \gtrsim 0.1$) on DESI DR2 + DES-Dovekie + Planck, or is the entire stochastic-vacuum paradigm quantitatively ruled out by DESI DR2? **[CONJECTURE]**

- **Prior art (verified via arXiv API) and why it is not already done:**
  - Everpresent $\Lambda$: Ahmed, Dodelson, Greene & Sorkin (`astro-ph/0209274`), Zwane, Afshordi & Sorkin (`1703.06265`, Model 2), Das, Nasiri & Yazdi (`2304.03819`, `2307.13743`, pre-DESI CMB $\Delta\chi^2 > 150$), and Moradi, Yazdi & Zilhão (`2407.03395`, causal-set action fluctuations and correlations) **[ESTABLISHED]**.
  - Discrete stochastic dark-energy decay: Kaloper (`2506.04317`, *Discretely Evanescent Dark Energy*) and Koren, Tsai & Wang (`2509.07076`, constraining completed single late-time first-order phase transitions via CMB ISW) **[ESTABLISHED]**.
  - **Gap:** ArXiv searches (2026-12-07) confirm **zero** published papers test everpresent $\Lambda$ (Model 1, primary-source Model 2, or a correlation-length family) OR Kaloper's `2506.04317` discrete stochastic step-decay against DESI DR2 BAO + DES-Dovekie SNe + full Planck CMB via seed-marginalized Bayesian evidence.

- **What would be derived, computed, or fitted (and with which data):**
  - Upgrade `tools/everpresent/` with a tempered SMC / AIS sampler (`ais_evidence.py`) validated against brute-force MC down to $P \sim 10^{-5}$ and run with $\ge 5$ independent replicates per $\alpha$ (including resolving $\alpha \ge 0.02$ via exact importance weighting or proven analytic upper bound on completion probability).
  - Verify primary-source Model 2 directly from `1703.06265` and compute the 2D $(\alpha, \tau_c)$ seed-marginalized Bayes-factor map on DESI DR2 BAO + DES-Dovekie SNe + DESI Appendix-A prior (plus the discrete step-decay $(\Gamma/H_0^4, \Delta\Lambda)$ evidence map for `2506.04317`).
  - Add a ~30-line tabulated-$\Lambda(a)$ hook (via CLASS's PPF fluid interface for stable $w(a)$ crossing $-1$) to our validated P4-E1 `tools/cosmo_boltzmann/` pipeline and evaluate full Planck high-$\ell$ + SimAll EE + PR4 Lensing + DESI DR2 + DES-Dovekie on the top 20–50 surviving Model 1 and Model 2 histories.

- **Success vs. failure criteria:**
  - *Success:* Replicate scatter reduced to $< 0.3$ dex across all resolved $\alpha$; a definitive, publication-grade full-CMB + DESI DR2 + DES-Dovekie exclusion contour across the $(\alpha, \tau_c)$ stochastic-$\Lambda$ plane (and Kaloper step-decay plane)—either ruling out the entire family at $B < 10^{-3}$ or pinpointing an allowed smooth-correlation island ($\tau_c \sim O(1)$ e-fold) that survives full CMB.
  - *Failure:* If AIS/SMC still suffers severe path degeneracy in 2800-dimensional Model 1 noise space without an analytic low-dimensional surrogate, or if no perturbation closure for stochastic $\Lambda(a)$ is physically agreed upon (forcing all full-CMB conclusions to be stated conditionally on the PPF smooth-DE closure).

- **Feasibility with our tools:**
  High (**3–4 worker-days**, $\sim 4\text{--}8$ CPU-hours within the 4 GB cap) **[CONJECTURE]**. Merges our two already-validated pipelines (`tools/everpresent/` + `tools/cosmo_boltzmann/`).

- **Novelty risk:**
  **Very low.** Zero competing DESI DR2 everpresent-$\Lambda$ or `2506.04317` evidence papers exist. Main limitation is strategic rather than novelty: EV1 already proved the headline negative verdict for Model 1 at background level, so this direction primarily hardens and generalizes an existing negative result (unless `2506.04317` or an intermediate-$\tau_c$ kernel produces a surprise).

---

### Candidate 5: Unimodular Quantum Cosmology vs. the One-Dimensional Closed-Universe Hilbert Space and the Vilenkin Gamow Resonance

- **Precise question:**
  Three recent 2026 lines collide sharply on the origin of time and the wavefunction of a closed universe:
  1. Holographic / gravitational-path-integral arguments assert that a closed universe has a **1-dimensional Hilbert space** per $\alpha$-sector, with an observer required to recover semiclassical quantum mechanics (Harlow `2602.03835`; Zhao `2602.05939`; Nomura `2602.13387`; Geng `2610.10667` **[ESTABLISHED]**).
  2. Gielen (`2606.17163`, Jun 2026) shows in closed-FRW no-roll minisuperspace that fixed $\Lambda$ gives a 1D Hilbert space (Vilenkin state), whereas leaving $\Lambda$ free as a unimodular clock gives an $\infty$-D Hilbert space with a 1-parameter family of self-adjoint boundary conditions at $a \to 0$ mixing Hartle–Hawking and Vilenkin **[ESTABLISHED]**, while Yamashita (`2602.19704`, Feb 2026) argues self-adjointness in the connection representation forbids $\Lambda < 0$ **[ESTABLISHED]** and Alexandre, Isichei & Magueijo (`2304.00666`) show unimodular unitarity fails for the pure Vilenkin wavefunction **[ESTABLISHED]**.
  3. Two weeks ago, Alexander & Howard (`2611.32987`, Nov 24, 2026) proposed that in covariant HT unimodular gravity, exact Chern–Simons–Kodama solutions yield unitary minisuperspace evolution and reveal the Vilenkin wavefunction as a **gravitational Gamow resonance** (non-normalizable due to outgoing boundary conditions) **[ESTABLISHED]**.

  **Precise question:** In closed-FRW ($k = +1$) unimodular minisuperspace (and with a coupled dust/observer clock):
  - **(a) Spectral & Gamow-resonance audit:** Computing the exact deficiency indices, scattering matrix $S(\Lambda)$, and complex-$\Lambda$ poles of the minisuperspace unimodular Hamiltonian across the metric (`2606.17163`) and connection (`2602.19704`, `2611.32987`) representations, does a genuine normalizable-flux **Gamow resonance** exist for Vilenkin's wavefunction, or does outgoing-wave non-Hermiticity violate probability conservation in unimodular time $T$ (reconciling `2611.32987` with `2304.00666`, `2606.17163`, and P4-T1 Theorem 3)?
  - **(b) Algebraic 1D vs. $\infty$D reconciliation:** When an observable algebra (including an intrinsic York-time clock as in Blommaert & Chen `2602.22153` or a localized observer) is adjoined to closed-FRW unimodular gravity, does the continuous $\Lambda$ spectrum of `2606.17163` generate a *coherent* $\infty$-D quantum Hilbert space, or does $\mathrm{SO}(4)$/diffeomorphism invariance force $\Lambda$ into the **classical center** ($\alpha$-parameters / baby-universe direct integral of 1D sectors, matching `2602.05939` and P4-T1 Theorem 1(3))? **[CONJECTURE]**

- **Prior art (verified via arXiv API & INSPIRE-HEP) and why it is not already done:**
  - Unimodular quantum cosmology & unitarity: Alexandre, Isichei & Magueijo (`2304.00666`), Gielen & Neves (`2412.01907`), Yamashita (`2602.19704`), Gielen (`2606.17163`, 1 citation), Gielen & Ried (`2610.03479`, Regge unimodular boundary time), Alexander & Howard (`2611.32987`, 0 citations) **[ESTABLISHED]**.
  - Closed-universe 1D Hilbert space & clocks: Blommaert & Chen (`2602.22153`, York time in closed universes), Harlow (`2602.03835`), Zhao (`2602.05939`), Nomura (`2602.13387`), Geng (`2610.10667`) **[ESTABLISHED]**.
  - **Gap:** `2611.32987` was posted on 2026-11-24 (0 citations) and has never been independently audited or mathematically reconciled with `2606.17163`, `2602.19704`, `2304.00666`, and the 2026 closed-universe superselection debate (`2602.05939`, `2602.03835`).

- **What would be derived, computed, or fitted:**
  Analytical + symbolic/numerical spectral analysis (`QC1_verify.py` using SymPy, `mpmath`, SciPy):
  - Exact Sturm–Liouville / Airy-function deficiency-index classification and self-adjoint extension family $U(1)_\theta$ of the closed-FRW unimodular operator in both scale-factor and connection representations.
  - Numerical root-finding of the Jost function / scattering matrix $S(\Lambda)$ in the complex $\Lambda$-plane to locate (or rule out) Gamow resonance poles, plus explicit time-evolution unitarity check $\| \psi(T) \|^2$ and Hartle–Hawking vs. Vilenkin amplitude ratio as a function of $\theta$.
  - Commutant / superselection-sector proof showing which operators commute with all closed-universe constraints when $\Lambda$ is promoted to a canonical variable alongside a matter clock.

- **Success vs. failure criteria:**
  - *Success:* An exact, verified spectral classification reconciling `2606.17163`, `2602.19704`, `2304.00666`, and `2611.32987`—either confirming and precisely locating the Vilenkin Gamow-resonance pole spectrum with explicit decay width in unimodular time $T$, or proving a rigorous obstruction to `2611.32987`'s unitarity/resonance claim—plus an algebraic theorem pinning down whether free unimodular $\Lambda$ lifts the 1D closed-universe Hilbert space or is purely central ($\alpha$-parameter).
  - *Failure:* If reading the full text of `2611.32987` and `2606.17163` shows that `2611.32987` already rigorously computes the exact Gamow pole locations, complex-$\Lambda$ S-matrix, and reconciliation with `2606.17163` without gaps (making a Step-0 full-text audit mandatory before committing).

- **Feasibility with our tools:**
  High (**2–3 worker-days**) **[CONJECTURE]**. Pure SymPy + `mpmath` + SciPy Airy/ODE numerics, zero heavy compute.

- **Novelty risk:**
  **Medium.** Closed-universe Hilbert spaces and unimodular quantum cosmology are very active in late 2026 (`2606.17163`, `2610.10667`, `2611.32987`), and `2611.32987`'s full body must be checked first to avoid duplicating what its §§VIII–IX already derive.

---

### Candidate 6: Track E Pivot — Head-to-Head Full-Boltzmann Comparison of Homogeneous Unimodular Diffusion ($\delta Q = 0$, `2603.21675`) and Thermogravity $\xi\mathrm{CDM}$ (`2609.29206`) with Free $\sum m_\nu$

- **Precise question:**
  Kashyap & Singh (`2603.21675`) proved that linear unimodular diffusion uniquely maps to **homogeneous** vacuum energy transfer ($\delta Q = 0$, $Q = \xi H\rho_{\mathrm{de}}$), NOT Track E's geodesic-CDM Closure 2 ($Q = 3\gamma_d H\rho_c$), but only tested it against background data + CMB distance priors + RSD **[ESTABLISHED]**. Independently, Lee, Magueijo, van de Bruck & Di Valentino (`2609.29206`, Sep 2026) tested trace-free **thermogravity without vacuum energy** ($\Lambda = 0$, CDM non-conservation $\xi\mathrm{CDM}$) at **background level only**, finding $\Delta\chi^2 = -4.85$ and $\ln\mathcal{B} = +2.77$ **[ESTABLISHED]**. Meanwhile, H. Li et al. (`2606.05005`) and Yang et al. (`2610.33729`) showed that generic phenomenological interacting-vacuum models preferred by DESI DR2 ($Q \propto H_0\rho_{\mathrm{de}}$) *tighten* $\sum m_\nu < 0.051\text{ eV}$ (worsening the oscillation tension), whereas $Q \propto H\rho_c$ relaxes it ($\sum m_\nu < 0.129\text{ eV}$) **[ESTABLISHED]**.
  On our single, cross-gauge-verified P4-E1 full-Boltzmann pipeline (closing ERRATA E-43 by verifying synchronous vs. Newtonian evolution at $\gamma \neq 0$), how do **true homogeneous unimodular diffusion ($\delta Q = 0$, $Q = \xi H\rho_{\mathrm{de}}$)** and **perturbed thermogravity ($\xi\mathrm{CDM}$, $\Lambda = 0$)** perform head-to-head against Closure 1, Closure 2, and $\Lambda$CDM on full Planck 2018 + SimAll EE + PR4 Lensing + DESI DR2 + DES-Dovekie with both fixed ($0.06\text{ eV}$) and free $\sum m_\nu$? **[CONJECTURE]**

- **Prior art (verified via arXiv API) and why it is not already done:**
  - Generic interacting dark energy with DESI DR2 + Planck + DES-Dovekie + $\sum m_\nu$: Pan et al. (`2504.00994`), Y.-H. Li & Zhang (`2506.18477`), T.-N. Li et al. (`2510.11363`), H. Li et al. (`2606.05005`), Yang et al. (`2608.21938`, `2610.33729`), Sabogal, Vagnozzi & Di Valentino (`2609.18288`), Z.-Y. Li et al. (`2610.30784`), and T.-N. Li et al. (`2611.14584`, coupled quintessence) **[ESTABLISHED]**.
  - Direct unimodular diffusion & thermogravity: Kashyap & Singh (`2603.21675`, background + CMB distance priors + RSD only), Chavarría et al. (`2607.09750`), Gomez, Palma & Cruz (`2609.10574`), Lee et al. (`2609.29206`, background-only $\xi\mathrm{CDM}$), Cruz & Lepe (`2611.13269`) **[ESTABLISHED]**.
  - **Gap:** Neither `2603.21675`'s exact $\delta Q = 0$ unimodular closure nor `2609.29206`'s $\Lambda = 0$ thermogravity $\xi\mathrm{CDM}$ has a published full-Boltzmann Planck + PR4 Lensing + DESI DR2 + DES-Dovekie fit with free $\sum m_\nu$ and exact synchronous/Newtonian cross-gauge validation.

- **What would be derived, computed, or fitted (and with which data):**
  - Implement a second-gauge cross-check in `tools/cosmo_boltzmann/class_unimodular_diffusion.patch` (closing E-43), add the $\delta Q = 0$ ($Q = \xi H\rho_{\mathrm{de}}$) and $\xi\mathrm{CDM}$ ($\Lambda = 0$) branches to CLASS, and run converged multi-start profile fits + free-$\sum m_\nu$ scans on Planck high-$\ell$ + SimAll EE + PR4 Lensing + DESI DR2 + DES-Dovekie (reporting $\Delta\chi^2$, $\Delta\mathrm{AIC}$, $\Delta\mathrm{BIC}$, and $95\%$ $\sum m_\nu$ bounds).

- **Success vs. failure criteria:**
  - *Success:* Exact $< 10^{-5}$ synchronous/Newtonian gauge agreement for nonzero diffusion (closing E-43), plus the first full-CMB + DESI DR2 + DES-Dovekie + $\sum m_\nu$ test of $\delta Q = 0$ unimodular diffusion and $\Lambda = 0$ thermogravity $\xi\mathrm{CDM}$ (either confirming that full CMB kills $\xi\mathrm{CDM}$'s $\ln\mathcal{B}=+2.77$ background preference as `2609.29206` suspected via $r_s$, or finding a viable $\delta Q = 0$ / $\sum m_\nu$ corner).
  - *Failure:* If `2603.21675`'s $\delta Q = 0$ perturbation equations turn out mathematically identical to the $Q \propto H\rho_{\mathrm{de}}$ branch already tested with Planck + DESI DR2 + DES-Dovekie + $\sum m_\nu$ in `2606.05005` / `2610.33729` (reducing that sub-branch to a reproduction, leaving only $\xi\mathrm{CDM}$ genuinely new).

- **Feasibility with our tools:**
  Very high (**2–3 worker-days**) **[CONJECTURE]**. Smallest code delta on top of `tools/cosmo_boltzmann/`.

- **Novelty risk:**
  **Medium–high.** The DESI DR2 interacting-dark-sector + $\sum m_\nu$ field is extremely crowded (`2510.11363`, `2606.05005`, `2608.21938`, `2610.30784`, `2610.33729`, `2611.14584`). Only the full-Boltzmann test of `2609.29206` ($\Lambda = 0$ thermogravity $\xi\mathrm{CDM}$) and the exact cross-gauge unimodular $\delta Q = 0$ comparison have clear differentiation.

---

## 2. Comparative Ranking and Recommendation

| Rank | Candidate | Core Physics Domain | Checkable Deliverable | Est. Effort | Novelty Risk | Strategic Value |
|---:|---|---|---|---|---|---|
| **1** | **C1: Minimal Escape Routes from T1 (4D HT Edge Modes & Charged Membranes)** | Origin of time / dS observer algebras | Provable no-go for $d\Lambda=0$ edge modes + exact charged-membrane phase space (`T2_verify.py`) | 2–3 days **[CONJECTURE]** | Low–medium | **Highest:** directly deepens T1, settles E-26, interfaces with 2026 frontier (`2511.00622`, `2601.07910`, `2610.28719`) |
| **2** | **C2: Bimodular Gravity (`2511.13562`) — Perturbations & First DESI DR2 + Planck Test** | Origin of dark energy / phantom crossing | Analytical perturbation stability audit + first real-data DESI DR2 + DES-Dovekie (+ full CLASS) test | 1–2d (Stage 1) + 2d (Stage 2) **[CONJECTURE]** | **Very low** (0 prior fits/pert. papers) | **Highest empirical:** genuinely unknown verdict on a unimodular phantom-crossing mechanism using validated P4-E1/EV1 tools |
| **3** | **C3: Quantized 4-Form Fluxes & Radiative Stability in Local Sequestering** | Cosmological constant / swampland / Track G | Provable radiative-leakage theorem under quantized fluxes/WGC + T1 Thm 5 holonomy (`G2_verify.py`) | 2–3 days **[CONJECTURE]** | Low | **High:** airtight theorem closing E-58; clean follow-up after C1 |
| **4** | **C4: Everpresent $\Lambda$ Full-CMB + AIS + $(\alpha,\tau_c)$ / Discrete-Jump Map** | Causal sets / stochastic $\Lambda$ | Scatter-free AIS evidence + full-CMB check of rare EV1 tails + 2D $(\alpha,\tau_c)$ & `2506.04317` map | 3–4 days **[CONJECTURE]** | **Very low** | **Medium–high:** turns EV1 into a publication-grade exclusion map, though mostly hardening a negative result already known |
| **5** | **C5: Unimodular Quantum Cosmology vs. 1D Closed Universe & Vilenkin Resonance** | Origin of time / quantum cosmology | Spectral/Gamow-pole audit of `2611.32987` vs. `2606.17163`/`2602.19704` + central-$\Lambda$ proof | 2–3 days **[CONJECTURE]** | Medium | **Medium–high:** very timely (2-week-old paper), but gated on full-text audit of `2611.32987` first |
| **6** | **C6: Track E Pivot ($\delta Q=0$ Unimodular Diffusion + $\xi\mathrm{CDM}$ + $\sum m_\nu$)** | Interacting vacuum / neutrino mass | Cross-gauge CLASS check (E-43) + full-Boltzmann fits of `2603.21675` & `2609.29206` with free $\sum m_\nu$ | 2–3 days **[CONJECTURE]** | **Medium–high** (crowded IDE field) | **Medium:** lowest implementation friction, but highest risk of partial overlap with `2606.05005` / `2610.33729` |

**Why Top 2 = Candidate 1 + Candidate 2:**
- Together they pair **one pure mathematical-physics theorem track (C1)** on the origin of time / de Sitter observer algebras with **one genuinely open, virgin empirical + analytical cosmology track (C2)** on the origin of DESI's dynamical dark energy / phantom crossing.
- Both maximize **novelty per worker-day** (avoiding the crowded IDE literature of C6 and avoiding spending the next sprint solely polishing EV1's already-decisive negative result in C4), while reusing the repository's two strongest validated assets (`T1_verify.py` covariant phase-space code and the P4-E1/EV1 DESI DR2 + DES-Dovekie + Planck/CLASS likelihoods).
- Both are cleanly gated so that an unexpected negative result (e.g., BUG failing background DESI DR2 or having a linear ghost in C2 Stage 1; or charged membranes having a tachyonic/unstable clock mode in C1) still produces a **sharp, publishable, checkable result** in 2 worker-days.

---

## 3. Concrete First Tasks for the Top 2 Recommendations

### Recommended Task 1 (`P4-T2`): 4D HT Corner Edge Modes and Charged $(2+1)$-d Membrane Phase Space on $\mathrm{dS}_4$

- **Parent direction:** Candidate 1 (direct successor to `P4-T1`, to be launched once `P4-T1R` review finishes).
- **Scoped goal:**
  1. Prove the exact symplectic rank and harmonic decomposition of the 4D HT corner/worldtube presymplectic form when 2-form gauge symmetry $\delta_\alpha A_3 = d\alpha_2$ is broken on $\mathcal{B} \cong S^2$ or on an excised worldtube $\Gamma_{r_0} \cong \mathbb{R}\times S^2_{r_0}$ while maintaining bulk $d\Lambda = 0$ (settling ERRATA E-26 completely).
  2. Derive the linearized covariant phase space, Israel junction conditions, $\mathrm{SO}_0(1,4)$ Noether charges, and $\ell \ge 1$ horizon-supertranslation couplings of a single dynamical charged $(2+1)$-d Brown–Teitelboim / Kaloper membrane (`2305.02349`) separating $\Lambda_R$ and $\Lambda_L = \Lambda_R - q$ in $\mathrm{dS}_4$, testing whether it satisfies or violates every obstruction of `T1_zero_mode_no_go.md` (Theorems 1–4) and the multipole requirements of `2511.00622` / `2601.07910`.
- **Inputs:**
  - `research_notes/Phase 4/T1_zero_mode_no_go.md` and `research_notes/Phase 4/T1_verify.py` (for conventions, Killing fields, Iyer–Wald 2-forms, and harmonic tests).
  - Primary sources to check directly before deriving: `2305.02349` (Kaloper charged-membrane unimodular action), `2601.07910` (boost supertranslations & multipole observer requirements), `2601.07911` (2D HT boundary reduction contrast), `2610.28719` (metric horizon edge-mode EFT contrast).
- **Outputs:**
  - `research_notes/Phase 4/T2_ht_edge_modes_membranes.md` (full proofs with explicit assumptions, claim labels, and comparison table against T1 and `2610.28719`).
  - `research_notes/Phase 4/T2_verify.py`, `T2_verify_output.txt`, and `T2_verify_results.json`.
- **Acceptance checks (all must pass with exit code 0):**
  1. `uv run --with numpy --with scipy --with sympy python3 "research_notes/Phase 4/T2_verify.py"` passes all `assert` checks:
     - Symbolic proof (for $\ell = 0, 1, 2, 3, 4$) that $\Omega_\Lambda^{\mathrm{corner}}(\delta_1, \delta_2) = 0$ identically on all $\ell \ge 1$ 2-form edge modes $\alpha_2|_{\mathcal{B}}$ when $d\Lambda = 0$, leaving exact rank $2$ ($\ell = 0$ only).
     - Exact symbolic verification of the thin-wall Israel junction equations and $A_3$ jump $\Lambda_R - \Lambda_L = q$ on a static/equatorial $\mathrm{dS}_4$ membrane, plus explicit check of the $\ell = 0, 1, 2$ normal-mode equations and their $\mathfrak{so}(1,4)$ charge algebra ($\{Q_\xi, Q_\eta\} = Q_{[\xi,\eta]}$ to zero symbolic residual).
     - Explicit computation of the membrane phase-space dimension for rigid ($\ell=0$ only) vs. dipole-deformable ($\ell \le 1$) vs. full-shape ($\ell \ge 0$) membranes, and explicit comparison of the $O(G)$ horizon entropy shift with Track A's $+3\pi G m^2$ split.
  2. Every cited arXiv ID verified against `export.arxiv.org/api/query`; every non-trivial claim labeled per `AGENTS.md`.
  3. Existing suite `bash tools/run_all_verify.sh` remains green.

---

### Recommended Task 2 (`P4-B1`): Primary-Source Verification, Linear Perturbation Stability Audit, and First Real-Likelihood DESI DR2 + DES-Dovekie + CMB-Prior Test of Bimodular Gravity (`2511.13562`)

- **Parent direction:** Candidate 2 (Stage 1 gatekeeper before touching CLASS).
- **Scoped goal:**
  1. Read the primary text of Hallam & Magueijo (`2511.13562` §§3–5) and derive/verify symbolically the exact homogeneous FLRW background equations for **BUG** (Bimetric Unimodular Gravity, including the §4.3.4 power-law relative volume element and frame-dependent phantom crossing) and **BHT** (Bimetric HT gravity), plus the exact observational distance dictionary ($D_M(z), D_H(z), r_d, \theta_\star$) in the matter-coupled metric frame.
  2. Derive the linearized quadratic scalar and tensor perturbation actions of BUG and BHT around FLRW in SymPy to test for ghost instabilities, gradient instabilities ($c_s^2 < 0$), and gravitational-wave speed deviations ($|c_T - 1|$ vs. GW170817) across the phantom-crossing epoch.
  3. Fit BUG and BHT to the already-validated `tools/everpresent/evlib.py` background likelihood (DESI DR2 all-tracer BAO + DES-Dovekie 1820 SNe + DESI Appendix-A $(\theta_\star, \omega_b, \omega_{bc})$ prior), comparing directly against $\Lambda$CDM and $w_0 w_a$CDM via $\Delta\chi^2$, $\Delta\mathrm{AIC}$, $\Delta\mathrm{BIC}$, and Laplace/grid Bayesian evidence $\ln\mathcal{B}$, to issue a clean **go / no-go decision** for Stage 2 (full-Boltzmann CLASS implementation).
- **Inputs:**
  - Primary paper: `https://arxiv.org/html/2511.13562` (Hallam & Magueijo 2025).
  - Validated likelihood and calibration code: `tools/everpresent/evlib.py` and `tools/everpresent/validate_lcdm.py` (using the pinned DESI DR2 BAO and DES-Dovekie SNe files under `/tmp/cosmo_tools/`).
- **Outputs:**
  - `research_notes/Phase 4/B1_bimodular_desi_test.md` (exact verified BUG/BHT equations, frame dictionary, perturbation stability verdict, DESI DR2 + DES-Dovekie + CMB-prior fit table, and Stage-2 go/no-go recommendation).
  - `research_notes/Phase 4/B1_verify.py` (SymPy check of BUG/BHT field equations, phantom crossing condition, and quadratic perturbation stability), `B1_verify_output.txt`, `B1_verify_results.json`.
  - `tools/bimodular/fit_bimodular.py`, saved fit JSON `tools/bimodular/bimodular_fits.json`, and run log.
- **Acceptance checks (all must pass with exit code 0, inside `MemoryMax=4G`):**
  1. `uv run --with numpy --with scipy --with sympy python3 "research_notes/Phase 4/B1_verify.py"` passes all assertions:
     - Reproduces the exact $\Lambda$CDM limit when the disformal coupling vanishes (residual $= 0$).
     - Verifies the exact BUG phantom-crossing condition ($w_{\mathrm{eff}}(z)$ crossing $-1$) and BHT absence-of-crossing statement of `2511.13562` §§4.3–4.4 symbolically.
     - Computes symbolic kinetic and gradient coefficients of linear scalar and tensor perturbations around FLRW and explicitly checks positivity / $c_T$ across the best-fit trajectory.
  2. `/tmp/cosmo_tools/venv/bin/python tools/bimodular/fit_bimodular.py` reproduces the validated `EV1` $\Lambda$CDM baseline ($\chi^2 = 1649.87 \pm 0.05$) and $w_0w_a$ reference ($\Delta\chi^2 = -10.57 \pm 0.1$) in the same run before fitting BUG and BHT, uses multi-start optimization (at least 10 starts per model, converged to $|\Delta\chi^2| < 10^{-4}$ across best starts), and reports $\Delta\chi^2$, extra parameter count $k$, $\Delta\mathrm{AIC}$, $\Delta\mathrm{BIC}$, and grid/Laplace $\ln\mathcal{B}$.
  3. Clear Stage-2 gate criterion recorded: proceed to full-Boltzmann CLASS (`P4-B2`) **only if** BUG/BHT is both linearly stable (no ghosts, $c_s^2 \ge 0$, viable $c_T$) AND improves background+CMB-prior fit with $\Delta\chi^2 \le -4$ (or competitive $\Delta\mathrm{AIC} < 0$). Otherwise record the honest falsification and stop.

---

## 4. Verified Bibliography (All IDs Checked via `export.arxiv.org/api/query`, 2026-12-07)

| arXiv ID | Authors | Title |
|---|---|---|
| `astro-ph/0209274` | M. Ahmed, S. Dodelson, P. B. Greene, R. Sorkin | Everpresent Lambda |
| `1505.01492` | N. Kaloper, A. Padilla, D. Stefanyszyn, G. Zahariade | A Manifestly Local Theory of Vacuum Energy Sequestering |
| `1606.01282` | R. Bufalo, J. Klusoň, M. Oksanen | Canonical formulation and path integral for local vacuum energy sequestering |
| `1606.04958` | N. Kaloper, A. Padilla | Vacuum Energy Sequestering and Graviton Loops |
| `1703.06265` | N. Zwane, N. Afshordi, R. Sorkin | Cosmological Tests of Everpresent $\Lambda$ |
| `1812.11625` | A. Svesko, G. Zahariade | On the Constraint Structure of Vacuum Energy Sequestering |
| `2007.07058` | M. G. Lawrence, D. Seery | Ultraviolet sensitivity of the cosmological sequester |
| `2202.06977` | N. Kaloper | Hidden Variables of Gravity and Geometry and the Cosmological Constant Problem |
| `2206.10780` | V. Chandrasekaran, R. Longo, G. Penington, E. Witten | An Algebra of Observables for de Sitter Space |
| `2304.00666` | B. Alexandre, R. Isichei, J. Magueijo | Unitary and Vilenkin's wave functions |
| `2304.03819` | S. Das, A. Nasiri, Y. K. Yazdi | Aspects of Everpresent $\Lambda$ (I): A Fluctuating Cosmological Constant from Spacetime Discreteness |
| `2305.02349` | N. Kaloper | de Sitter Space Decay and Cosmological Constant Relaxation in Unimodular Gravity with Charged Membranes |
| `2307.13743` | S. Das, A. Nasiri, Y. K. Yazdi | Aspects of Everpresent $\Lambda$ (II): Cosmological Tests of Current Models |
| `2308.03663` | E. Witten | A Background Independent Algebra in Quantum Gravity |
| `2309.07223` | N. Kaloper, A. Westphal | Implications of Weak Gravity Conjecture for de Sitter Decay by Flux Discharge |
| `2309.15923` | O. Fuentealba, R. Troncoso | $p$-form electrodynamics as edge modes of a topological field theory |
| `2406.02116` | C.-H. Chen, G. Penington | A clock is just a way to tell the time: gravitational algebras in cosmological spacetimes |
| `2407.03395` | H. Moradi, Y. K. Yazdi, M. Zilhão | Fluctuations and Correlations in Causal Set Theory |
| `2411.19931` | J. De Vuyst, S. Eccles, P. A. Höhn, J. Kirklin | Linearization (in)stabilities and crossed products |
| `2412.01907` | S. Gielen, R. B. Neves | Low-curvature quantum corrections from unitary evolution of de Sitter space |
| `2501.17213` | B. Alexandre, A. Etkin, F.-S. Rassouli | Unimodular JT gravity and de Sitter quantum cosmology |
| `2503.14738` | DESI Collaboration | DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints |
| `2504.00994` | S. Pan et al. | Interacting dark energy after DESI DR2: a challenge for $\Lambda$CDM paradigm? |
| `2504.07630` | A. J. Speranza | An intrinsic cosmological observer |
| `2506.04317` | N. Kaloper | Discretely Evanescent Dark Energy |
| `2506.18477` | Y.-H. Li, X. Zhang | Cosmic sign-reversal: non-parametric reconstruction of interacting dark energy with DESI DR2 |
| `2509.07076` | S. Koren, Y. Tsai, R. Wang | Boiling After the Dust Settles: Constraining First-Order Phase Transitions During Dark Energy Domination |
| `2509.11340` | C. P. Burgess, F. Quevedo | Dual is Different: EFTs, Axions and Nonpropagating Form Fields in Cosmology |
| `2510.11363` | T.-N. Li et al. | Updated constraints on interacting dark energy: A comprehensive analysis using multiple CMB probes, DESI DR2, and supernovae observations |
| `2511.00622` | B. Chen, J. Xu | An algebra for covariant observers in de Sitter space |
| `2511.13562` | J. Hallam, J. Magueijo | Bimodular Gravity: Vacuum Evolution with a Frame-Dependent Phantom Crossing |
| `2601.07910` | M. S. Klinger, J. Kudler-Flam, G. Satishchandran | Generalized Entropy is von Neumann Entropy II: The complete symmetry group and edge modes |
| `2601.07911` | A. Etkin, F.-S. Rassouli | Unimodular time in JT gravity: a holographic clock |
| `2601.07915` | V. Chandrasekaran, É. É. Flanagan | Subregion algebras in classical and quantum gravity |
| `2602.03835` | D. Harlow | Observers, $\alpha$-parameters, and the Hartle-Hawking state |
| `2602.05939` | Y. Zhao | "It from Bit": The Hartle-Hawking state and quantum mechanics for de Sitter observers |
| `2602.13387` | Y. Nomura | Physical Predictions in Closed Quantum Gravity |
| `2602.19704` | S. Yamashita | Unimodular quantum cosmology in the connection representation: A minimal model |
| `2602.22153` | A. Blommaert, C.-H. Chen | Time in gravitational subregions and in closed universes |
| `2603.21675` | G. Kashyap, N. K. Singh | Unimodular Diffusion and Interacting Vacuum Cosmology |
| `2604.08659` | J. Khoury, B. Muntz, A. Padilla | A Lapse in the Cosmological Constant Problem |
| `2606.05005` | H. Li, G.-H. Du, T.-N. Li, H.-L. Li | Neutrino mass constraints in interacting dark energy models after DESI DR2 |
| `2606.17163` | S. Gielen | Boundary conditions and Hilbert spaces in no-roll quantum cosmology |
| `2607.09750` | J. Chavarría, S. Fromenteau, D. Sudarsky, M. Vargas-Magaña | Constraints on unimodular diffusion models with latest observables |
| `2607.16395` | J. Hallam, K. Naidoo, S. Sirera, T. Baker | Rolling Galileons: Evolving Braiding Strength for Viable Dark Energy |
| `2608.14449` | L. Ciambelli, L. Freidel, R. G. Leigh | The Phase Space of Gravity on Null Hypersurfaces |
| `2608.21938` | W. Yang et al. | Beyond dynamical dark energy: the role of dark sector interactions after DESI DR2 |
| `2609.10574` | G. Gomez, G. Palma, N. Cruz | Observational constraints on Diffusion Cosmologies in Unimodular Gravity from DESI DR2 |
| `2609.18288` | M. A. Sabogal, S. Vagnozzi, E. Di Valentino | Cosmological anatomy of interacting dark energy |
| `2609.29206` | D. H. Lee, J. Magueijo, C. van de Bruck, E. Di Valentino | Testing cosmic acceleration from thermogravity without vacuum energy |
| `2610.03479` | S. Gielen, S. Ried | Unimodular boundary time for Regge calculus |
| `2610.10667` | H. Geng | Closed Universe, Quantum Entanglement and Observers |
| `2610.28719` | J. Bonifacio, K. Hinterbichler, Y. T. A. Law, V. Lochab | De Sitter Observers and an Effective Field Theory of Horizon Edge Modes |
| `2610.30784` | Z.-Y. Li et al. | Constraints on interacting dark energy with a constant equation of state in light of DESI DR2: The role of the interaction term |
| `2610.33729` | W. Yang, S. Zhang, S. Pan, L. A. Anchordoqui | Exploring the Limits: Neutrino Mass and Interacting Dark Sector in the DESI Era |
| `2611.13269` | M. Cruz, S. Lepe | Viscosity heats, diffusion drains: Open-system thermodynamics in unimodular cosmology |
| `2611.14584` | T.-N. Li, W. Giarè, G.-H. Du, E. Di Valentino | A Positive Turn: Coupled Quintessence and Cosmological Neutrino Masses |
| `2611.32987` | S. Alexander, M. Howard | The Cosmological Constant as a Clock and the Vilenkin Wavefunction as a Resonance |

---

## Record updates (for manager to merge)

*(Per task instructions, no other file in the repository was edited.)*

### Proposed `HANDOVER.md` Phase 4 table row
`| **P4-D1 next research directions** | research_notes/Phase 4/D1_next_directions.md | **done.** Scouted and ranked 6 checkable directions (58 arXiv IDs verified via API + INSPIRE citation checks). Recommended top 2: (1) P4-T2 on 4D HT corner edge modes & charged membranes escaping T1, and (2) P4-B1 on linear perturbation stability & first DESI DR2 + DES-Dovekie + CMB-prior test of Bimodular Gravity (2511.13562). |`

### Proposed `JOURNAL.md` entry
`- **2026-12-07 — P4-D1, Next research directions after Phase 4 pivot** (base 8e8f44c). Verified 58 arXiv records via export.arxiv.org/api/query and checked INSPIRE-HEP citation graphs to identify 6 genuinely open, checkable 2–4 worker-day directions building on T1, EV1, and P4-E1: (1) minimal escape routes from T1 via 4D HT 2-form corner edge modes vs. charged (2+1)-d membranes (2305.02349, 2601.07910, 2610.28719); (2) first observational DESI DR2 + DES-Dovekie + Planck test and linear perturbation stability audit of Hallam–Magueijo Bimodular Gravity (2511.13562 — 0 prior fits or perturbation papers); (3) quantized 4-form fluxes, WGC bounds (2309.07223), and radiative-stability obstructions in local sequestering (1505.01492, 1606.04958, resolving E-58); (4) scatter-free AIS evidence, full-CMB check of rare EV1 tails, and generalized correlation-length / discrete-jump (2506.04317) exclusion map for everpresent Λ; (5) spectral/Gamow-resonance audit of unimodular quantum cosmology (2611.32987, 2606.17163, 2602.19704) vs. 1D closed-universe Hilbert spaces; and (6) Track E full-Boltzmann pivot to δQ=0 unimodular diffusion (2603.21675) and thermogravity ξCDM (2609.29206) with free Σm_ν. Ranked all 6 and wrote scoped first worker tasks for the top 2 (P4-T2 and P4-B1). Added research_notes/Phase 4/D1_next_directions.md.`
