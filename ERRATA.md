# Errata

Locations and audit rows refer to the pre-correction records. A status of **needs-new-work** means the claim has been qualified or withdrawn in the text and an unresolved derivation, data check or script correction remains.

## Phase 1

### E-1 — HT conjugacy, conservation and centrality

- Original location: P1 98–127, P1 development 66–148, bridge 33–46.
- Audit: [A1 row 1](audit/A1_phase1_phase2.md#L13). The script prints the canonical normalization in SI. In HT, the multiplier momentum is proportional to Λ and variation of its conjugate form implies $d\Lambda=0$. Commutation with one constraint establishes conservation under that constraint. Centrality requires commutation with the entire specified observable algebra, and the extended clock algebra explicitly includes a conjugate with nonzero bracket. The conditioning and physical-algebra step is absent. [Henneaux–Teitelboim](https://doi.org/10.1016/0370-2693(89)91251-3)
- Correction: [ESTABLISHED] for HT conservation and conjugacy. [CONJECTURE] for the proposed physical center and clock identification.
- Status: **needs-new-work**. Date: 2026-12-07.
- Status note (P4-T1F, 2026-12-07): **needs-new-work**. **[ESTABLISHED]** HT conservation and the closed-slice background singlet survive. **[DERIVED HERE]** Explicit multiplier cancellation in the classical Taub charge at fixed background and a gauge-dependent fixed-slice clock example. **[CONJECTURE]** Physical centrality of $\Lambda$ and the reduced status of its global conjugate await a reduced symplectic calculation.

### E-2 — The coefficient match and a lower bound on Λ produce CLPW Type Ⅱ₁

- Original location: P1 123–134, 142–145, P2 12, 25.
- Audit: [A1 row 4](audit/A1_phase1_phase2.md#L16). CLPW construct a fixed-background algebra and project onto a positive observer-energy spectral corner. The equality in row 3 supplies one scalar relation. The scripts supply no map of the gauge-invariant observables, modular flow, or trace. [CLPW, arXiv:2206.10780, Eqs. 2, 23–25 and 56–58](https://arxiv.org/html/2206.10780)
- Correction: [CONJECTURE] for the UOC realization. Cite the CLPW result with its hypotheses.
- Resolution: P4-T1F **[DERIVED HERE]**. In the stipulated pure-global HT spectator model the order-$\kappa^2$ global boost has no explicit additive HT clock term, and with the stipulated trivial HT boost action the CLPW boost fixed point contains only the spectator algebra. The coefficient match and lower bound therefore fail to produce a dressed patch matter algebra in this model. Subregion or coupled constructions and larger observable algebras remain open.
- Status: **done (scoped negative)**. Date: 2026-12-07.

### E-3 — Linear thermal width $\sigma_\Lambda/\Lambda_0=1/S_0$ and causal-set comparison

- Original location: P1 126–134, 181–189, bridge 144–150.
- Audit: [A1 row 5](audit/A1_phase1_phase2.md#L17). Independently integrating $p(q)=\beta_0e^{-\beta_0q}$ on $q\ge0$ gives moments $1,1/\beta_0,2/\beta_0^2$. The affine relation $\sigma_\Lambda=8\pi G\sigma_q/V_{\xi,0}$ gives $1/S_0$. The half-line and thermal measure are state assumptions. Bridge substitutes $\sigma_q=1/\beta_0$ and computes only the conversion and comparison. DNY's separate uncertainty model gives $4\pi(\ell_P/\ell_{\rm cs})^2/\sqrt{V_4}$, hence $\sigma_\Lambda/\Lambda=\sqrt{2/3}$ on round $S^4$ if $\ell_{\rm cs}=\ell_P$. [DNY I, Eq. 20](https://arxiv.org/html/2304.03819v2)
- Correction: [DERIVED HERE] for the conditional linear moment conversion. [CONJECTURE] for the state and affine clock realized by gravity.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-4 — Frozen Gaussian probability of positive Λ at least as large as observed

- Original location: P1 168–175, bridge 445–454.
- Audit: [A1 row 6](audit/A1_phase1_phase2.md#L18). The code computes $2\Phi(-\lvert\Omega_{\Lambda0}\rvert/\sigma)$. This is the two-sided magnitude tail, while the caption describes the positive tail, e.g. about 0.16 at $\alpha=.0286$, versus 0.32. The fit holds $H_0,V_4$ at fiducial values.
- Correction: Relabel the table as a magnitude tail or halve its values. Keep the fixed-background assumption.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-5 — Static entropy as a global constraint on dynamical Λ and sector weights

- Original location: P1 181–208, P2 61–62.
- Audit: [A1 row 7](audit/A1_phase1_phase2.md#L19). The static vacuum variation in row 3 has negative slope. Track D explicitly allows positive Λ exchange with increasing area entropy in flat expanding FRW. Also, for a flat sector measure, merely canceling an $e^S$ weight with $e^{-S}$ already makes the local IR integral finite. For the $dX$ measure a power prefactor can repair a canceled exponential.
- Correction: Replace Commitment 3 with the static, fixed-matter statement. Specify the sector measure when giving IR conditions on the weight.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-6 — Everpresent-Λ BAO Δχ² ≥ 87 exclusion

- Original location: P1 146, 150–160, P1 development 237–301, bridge 269–405.
- Audit: [A1 row 9](audit/A1_phase1_phase2.md#L21). A finite, numerically sensitive search found BAO penalties +79.39615 (quick, 1,600 grid points, 96,000 conditional histories, 80 after cuts) and +86.58095 (full, 2,400 points, 480,000 histories, 327 after cuts). Joint penalties were +559.40335 and +753.44571. Both minima came from the cell starting at a=10⁻⁴ with α=.0075.
- Correction: [DERIVED HERE] for finite sampled penalties. Use ≈ +87 for the saved run only. The 12 conditional cells use two starting epochs and six amplitudes at fixed physical densities. A model exclusion requires a likelihood or calibrated comparison that handles the seed distribution, parameter range and numerical convergence. The sampled counts have no regular added-parameter AIC/BIC or σ interpretation.
- Status: **needs-new-work**. Date: 2026-12-07.
- **Update P4-EV1 (2026-12-07): resolved.** [DERIVED HERE] A seed-marginalised likelihood (DESI DR2 BAO + DES-Dovekie SNe + DESI (θ\*, ω_b, ω_bc) prior, validated against published DESI DR2 ΛCDM/w₀w_a fits) replaces the best-of-N number. The "Δχ² ≥ 87" is not a bound: best-of-N penalties are +69…+300 for N ~ 10⁵–10⁶. The α-marginal Bayes factor against ΛCDM is B ≈ 4·10⁻¹¹–1.2·10⁻¹⁰ (log-uniform α ∈ [10⁻³, 10⁻¹]); decisively disfavoured, not a hard exclusion. Deep-tail estimates scatter by orders of magnitude between replicates. See `research_notes/Phase 4/EV1_everpresent_lambda.md`.

### E-7 — CPL mock projections and corroborating CMB result

- Original location: P1 92, 154–160, bridge 408–442.
- Audit: [A1 row 10](audit/A1_phase1_phase2.md#L22). The code really fits CPL to subsets of accepted mock distances (up to 120 per cell in full mode or 30 in quick mode, omitting cells with fewer than five). The low-residual count covers those subsets. The effective equation of state mentioned at 428 and the redshift decorrelation story are absent as direct checks. The separate CMB difference $2495.6-2339.0=156.6$ is from the primary source. Its SNe-only fits can be viable, and adding SNe can change the relative penalty either way. [DNY II, Table 1 and SNe fits](https://arxiv.org/html/2307.13743v2)
- Correction: [DERIVED HERE] for the tested projections, [ESTABLISHED] for DNY's particular CMB result, [CONJECTURE] for the asserted mechanism and added-SNe direction.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-8 — Wider literature-survey claims and current completeness of the record

- Original location: P1 13–94, supporting origin/time/space survey notes.
- Audit: [A1 row 36](audit/A1_phase1_phase2.md#L48). A1 examined the verifiers, derivations and load-bearing primary attributions above. The broad bibliographic and observational survey is not exercised by these verifiers and was not reproduced here.
- Correction: Leave these claims to citation and dataset review.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-9 — Matching the extended first law gives a legitimate CLPW clock in 4D.

- Original location: `bridge_theory_development.md:6,69,106–116`; `Bridging theories of cosmic origin.md:142`.
- Audit: [A3 row 2](audit/A3_citations_data.md#L17). HT and CLPW establish the two ingredients in row 1. The first law matches an entropy variation. CLPW additionally require the operator constraint, the dressing and the positive-energy representation. The variation alone does not establish those ingredients for the HT zero mode.
- Correction: Cite the ingredients separately. Call the physical identification a project postulate unless its representation and dynamical action are established independently.
- Resolution: P4-M1: Track A §5 now separates the ingredients and labels the 4D clock a proposed extension. The physical identification still needs an independent representation and dynamical action (Phase 1 note text is outside the P4-M1 scope and already carries the postulate label).
- Resolution: P4-T1F **[ESTABLISHED]** for the single-patch extended first-law coefficient and **[DERIVED HERE]** for its cancellation between the two signed terms of the pure-global boost. The entropy variation alone does not identify a CLPW clock in four dimensions. A new local variational principle and quantum representation would be a separate construction. This closure uses the global cancellation.
- Status: **done (scoped negative)**. Date: 2026-12-07.

### E-10 — The inverted-ordering neutrino mass floor is 0.059 eV.

- Original location: `early_universe_cosmology.md:167`; `fact_check_arxiv.md:33,48`.
- Audit: [A3 row 15](audit/A3_citations_data.md#L30). [2503.14738v3 §VII.3](https://arxiv.org/html/2503.14738v3) uses 0.06 eV as the **normal**-ordering minimum and puts the inverted threshold near 0.10 eV. The DESI upper limit 0.064 eV is valid for the specified baseline analysis, with other bounds for alternative configurations. The prior fact-check verifies the bound and misses the reversed ordering.
- Correction: Correct both ordering labels and qualify the bound by model and likelihood.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-11 — 2D precursor cited as 2402.00274

- Original location: emergent_spacetime_holography.md:94 and fact_check_arxiv.md:217.
- Audit: [A3 row 16](audit/A3_citations_data.md#L31). The cited ID identifies Kim Fook Lee and Prem Kumar’s fiber-buffer paper.
- Correction: Use 2402.00098 for the intended 2D precedent.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-12 — Gautason et al. Page curve cited as 2004.14944

- Original location: emergent_spacetime_holography.md:38 and fact_check_arxiv.md:218.
- Audit: [A3 row 16](audit/A3_citations_data.md#L31). 2004.14944 is Hollowood and Kumar’s JT islands paper.
- Correction: Use 2004.00598 for Gautason et al.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-13 — gr-qc/0611007 attributed to Kiefer

- Original location: problem_of_time_arrow.md:139 and fact_check_arxiv.md:219.
- Audit: [A3 row 16](audit/A3_citations_data.md#L31). Edward Anderson is the sole author.
- Correction: Attribute the cited work to Anderson.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-14 — APS improved dynamics gives 0.41 Planck density

- Original location: quantum_gravity_programs.md:26.
- Audit: [A3 row 17](audit/A3_citations_data.md#L32). APS used the earlier area gap and obtained about 0.82.
- Correction: Attribute approximately 0.41 to the doubled-gap convention reviewed by Ashtekar–Singh (1108.0893).
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-15 — Everpresent Λ is in 2.5σ tension with BOSS Lyα

- Original location: bridge_candidates.md:20.
- Audit: [A3 row 17](audit/A3_citations_data.md#L32). Zwane et al. attribute the discrepancy to their ΛCDM comparison.
- Correction: Attribute the 2.5σ tension to ΛCDM with BOSS Lyα in that analysis.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-16 — No previous DESI fit or 4D UOC predecessor exists.

- Original location: `fact_check_arxiv.md:97`; Phase 1 report lines 88,92,142.
- Audit: [A3 row 18](audit/A3_citations_data.md#L33). Prior note lists its search terms. API record checks establish existence and contents of known records. They cannot establish a literature-wide negative, and relevant work can use different terminology.
- Correction: Say what was searched and what those searches returned.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-17 — Maldacena’s one-loop observer correction permits interpreting the result as a count of states.

- Original location: `emergent_spacetime_holography.md:98`; corrected in `fact_check_arxiv.md:146`.
- Audit: [A3 row 21](audit/A3_citations_data.md#L37). [2412.14014v3 §§1, 5](https://arxiv.org/html/2412.14014v3) obtains a real but negative result and adds a note pointing to [Chen et al. §4](https://arxiv.org/html/2511.01400v2), which obtains a positive result with a different order of conditionally convergent integrations.
- Correction: Attribute the positive result to the follow-up prescription and the residual sign to the original calculation.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-18 — Compact-subregion construction credited solely to Speranza

- Original location: quantum_gravity_programs.md:16 and fact_check_arxiv.md:142.
- Audit: [A3 row 23](audit/A3_citations_data.md#L39). 2306.01837 is by Jensen, Sorce and Speranza.
- Correction: Use the complete attribution.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-19 — Observer-dependent entropy credited to Kirklin et al. or De Vuyst and Kirklin

- Original location: fact_check_arxiv.md:143 and survey citations to 2405.00114.
- Audit: [A3 row 23](audit/A3_citations_data.md#L39). The author list is De Vuyst, Eccles, Höhn and Kirklin.
- Correction: Use the complete attribution.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-20 — CLPW's linearized central-observer energy shift is their Eq. (3.27).

- Original location: Phase 1 report line 130; `bridge_theory_development.md:114`.
- Audit: [A3 row 30](audit/A3_citations_data.md#L48). [2206.10780v3 §3](https://arxiv.org/html/2206.10780v3) gives the relation to observer energy in Eq. (57), the Schwarzschild–dS metric in Eq. (58), and the horizon entropy shift in Eq. **(60)**.
- Correction: Correct the equation number and keep the distinction between the CLPW observer and proposed UOC identification.
- Status: **corrected-in-text**. Date: 2026-12-07.

## Phase 2

### E-21 — A.2 quantum Weyl pair

- Original location: P2 41, A note 93–96, A script 92–109.
- Audit: [A1 row 12](audit/A1_phase1_phase2.md#L24). The script differentiates a test function to verify a formal commutator on compactly supported functions. A self-adjoint clock obeying the full Weyl translation law would translate the spectrum of $X$ or $Q$ by every real amount. Both proposed momenta are bounded above. The differential identity supplies no self-adjoint generator of the asserted translations.
- Correction: State the formal commutator and common test domain. A Weyl representation or a different quantum clock requires a separate construction.
- Resolution: P4-T1F **[DERIVED HERE]** for the HT Jacobian transformation, preserving the formal commutators on the common compactly supported smooth test domain. **[ESTABLISHED]** Weyl translation requires real-line spectrum, and the transformed minimal operator $i\,d/dy$ on each left half-line has deficiency indices $(1,0)$ and no self-adjoint extension. Finite-interval extensions have indices $(1,1)$ and wrap instead of implementing the Weyl law. The auxiliary finite-band CLPW corner is compatible with these results.
- Status: **done**. Date: 2026-12-07.

### E-22 — A.2–A.3 unique gravitational trace, actual direct integral and forced IR floor

- Original location: P2 16, 42, 59–61, A note 110–131, A script 139–149, 151–159.
- Audit: [A1 row 14](audit/A1_phase1_phase2.md#L26). CLPW use $e^{+\beta x}dx$ with $x=-q$; the increasing energy coordinate $X=-\beta x+\text{const}$ gives the appropriate exponential after changing orientation. Applying that measure to the entire variable-background theory requires an algebra and trace normalization across sectors. Witten's saddle entropy weight has subleading factors and supplies no $dX$ Jacobian for this theory. The script's $\Lambda^{-2},\Lambda^{-3/2},1$ powers are fixed inputs in the (p)-test. $e^{C/\Lambda}$ beats powers at zero. A lower bound on $Q$ implies a positive Λ floor by monotonicity, and a finite direct integral of hypothesized finite fibers can use a normalized central measure regardless of a particular weight's divergence. The energy shift gives $\Delta \Lambda/\Lambda\simeq2G\omega/\ell=\beta\omega/S$, so the (O(1/S)) comparison needs a specified βω scaling. [CLPW, Eq. 23](https://arxiv.org/html/2206.10780), [Witten, Eqs. 59–60](https://arxiv.org/html/2308.03663)
- Correction: Keep the conditional integrability results. [CONJECTURE] for the physical measure, floor, actual direct integral and finite-(G) Type Ⅱ assignment.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-23 — A.2 exact nonlinear Λ spread on the UV-unbounded trace

- Original location: P2 41, A note 97–102, A script 126–137, 235–247.
- Audit: [A1 row 15](audit/A1_phase1_phase2.md#L27). The verifier computes entropy moments and substitutes a linearized Λ width. On unbounded UV support the Λ density decays as Λ⁻², giving logarithmically divergent mean and linearly divergent second raw moment.
- Correction: Retract the nonlinear width as stated. Retain the entropy moments and distinguish a locally linear width with a controlled tail.
- Resolution: P4-M1: `trackA_verify.py` §4 computes the Λ moments with the explicit regulator Λ ≤ Λ_max (S_min>0): σ_Λ/Λ_min=0.06384414 at S_max=20,S_min=1 and 1/S+4/S² at larger S_max; asserts the ln(1/S_min) and 1/S_min growth of the raw moments without the regulator. The 1/S_dS width is a leading term that needs a finite UV cutoff.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-24 — A.4 numerical split for a 1 GeV observer

- Original location: A note 149, A script 225–238.
- Audit: [A1 row 17](audit/A1_phase1_phase2.md#L29). $3\pi G(1\ \mathrm{GeV})^2\simeq6.32\times10^{-38}$. The note's $2.1\times10^{-38}$ is π $Gm^2$.
- Correction: Correct the coefficient in the estimate.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-25 — A.5 oriented Stokes reduction

- Original location: P2 44, A note 157–174, A script 190–207.
- Audit: [A1 row 18](audit/A1_phase1_phase2.md#L30). With orientation dt∧dr∧dΩ the written primitive differentiates to minus the volume form; the test checks magnitude only. A smooth global primitive on closed S⁴ is impossible by Stokes.
- Correction: Fix orientation, tube boundary signs and the global patch or excision prescription. A local flux identity could survive as a restricted result.
- Resolution: P4-M1: `trackA_verify.py` §6 computes dA₃ component by component (new primitive gives +ε, old gives −ε), fixes boundary orientation by permutation parity and asserts Stokes flux = ∫ε over the patch, plus tube rate → V_ξ. The global closed-S⁴ primitive is excluded by Vol(S⁴)>0. The worldline clock action remains [CONJECTURE].
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-26 — A.5 Euclidean Legendre term and saddle weight

- Original location: A note 168–174, A script 209–222.
- Audit: [A1 row 19](audit/A1_phase1_phase2.md#L31). The Einstein–Hilbert value −S follows from the round geometry. The code defines `I_HT_bulk` and `I_EH` by the same expression and inserts the candidate canceling term. It does not derive the Euclidean boundary ensemble or justify a smooth primitive on the closed manifold.
- Correction: [DERIVED HERE] for the EH arithmetic. [CONJECTURE] for the HT ensemble argument pending a consistent action and flux treatment.
- Resolution: P4-M1: the verifier now computes only I_EH=−S_dS and no longer asserts a canceling Legendre sum; the HT ensemble term is labelled [CONJECTURE] in the script. A consistent Euclidean action with flux patches or excision is still missing.
- Status: **needs-new-work**. Date: 2026-12-07.
- Status note (P4-T2F, 2026-12-07): **needs-new-work**. [DERIVED HERE] The nonzero S⁴ flux excludes a smooth global primitive and a single exact transition across S³. In the specified reduction the Lorentzian tube contributes −2π(8πG)²κ_b N₀ r₀² p_T² and adds no independent HT pair; its fixed-momentum contribution vanishes in the shrinking limit. The Euclidean patching action, ensemble and any Legendre term still need a derivation.

### E-27 — B.1 pure radiation apparent horizon causal character

- Original location: B note 50–54.
- Audit: [A1 row 21](audit/A1_phase1_phase2.md#L33). For flat FRW, its comoving radius is $r_H=1/(aH)$, with $a\dot r_H=\varepsilon-1$. The radial tangent has squared norm $-1+(\varepsilon-1)^2=0$ at pure radiation ε $=2$. The temperature zero in the script is correct.
- Correction: Describe the pure-radiation horizon as null in this geometry.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-28 — B.2 forced two-clock handover and algebra type

- Original location: P2 17, 30, 46, B note 64–82.
- Audit: [A1 row 23](audit/A1_phase1_phase2.md#L35). The uncertainty estimate does not construct either physical algebra or its evolution across reheating. Chen–Penington's type result uses a specified rolling-scalar construction. A geometric entropy ceiling by itself supplies no finite trace on the cosmological algebra. [Chen–Penington](https://arxiv.org/html/2406.02116), [Speranza](https://arxiv.org/abs/2504.07630)
- Correction: [CONJECTURE] for the handover and Type Ⅱ₁ final algebra.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-29 — B.3 non-eternal expansion ceiling from Type Ⅱ₁

- Original location: P2 47, B note 87–109, B script 65–69.
- Audit: [A1 row 24](audit/A1_phase1_phase2.md#L36). $dS_H/dN=2\varepsilon S_H$ follows exactly from $S_H=\pi/(GH^2)$. It equals $2/\mathcal P_\zeta$ when the leading single-field slow-roll power formula is inserted. If $\mathcal P_\zeta<1$ over the interval, integration yields $N<(S_f-S_i)/2$. The further bound assumes $S_f\le S_{\max}$; algebra type provides no step in the computation. [Earlier de Sitter entropy bound](https://arxiv.org/abs/0704.1814)
- Correction: State the slow-roll regime and geometric cap. Present it as a conditional recovery of an earlier entropy bound.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-30 — B.3 exact scrambling/TCC identity and benchmark

- Original location: P2 47, B note 95–109, B script 72–78, 124–159.
- Audit: [A1 row 25](audit/A1_phase1_phase2.md#L37). $\bar M_P^2=1/(8\pi G)$ gives $S_H=8\pi^2(\bar M_P/H)^2$. Both SymPy checks yield $N_{\rm scr}=2N_{\rm TCC}+\log(8\pi^2)$ for $N_{\rm scr}=\log S_H$ and $N_{\rm TCC}=\log(\bar M_P/H)$. The equality relates definitions. The cited scrambling analysis gives logarithmic scales with model-dependent normalization, principally in 2D. The script calls $H=10^9$ GeV “TCC-compatible 45 e-folds” but computes $N_{\rm TCC}=21.61$ and $N_{\rm scr}=47.60$. In this fixed-$H$ convention, 45 TCC-compatible e-folds require $H\lesssim0.070$ GeV. [TCC](https://arxiv.org/abs/1909.11063), [Cui–Kolchmeyer](https://arxiv.org/html/2607.13665)
- Correction: [DERIVED HERE] for the logarithm identity under the definitions. Correct the 45-e-fold benchmark and leave the dynamical identification conjectural.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-31 — B.4 radiation-era comoving volume and classicality scale

- Original location: P2 48, B note 113–138, B script 82–95, 161–219.
- Audit: [A1 row 26](audit/A1_phase1_phase2.md#L38). The integral genuinely gives $(4\pi/15)a^5/(H_0^4\sqrt{\Omega_r})$ for a chosen fixed comoving sphere. The numerical quadrature and benchmark inversions are real. ΔT ≤ T and ΔΛ ≤ Λ are imposed, giving a necessary condition. The $3.13\times10^{11}$ GeV estimate uses an entropy-degrees-of-freedom correction to $T(a)$ with no matching energy-degrees-of-freedom correction to $H(a)$. [Afshordi–Magueijo](https://arxiv.org/html/2209.07914)
- Correction: [DERIVED HERE] for the idealized integral and bound. State the chosen comoving radius and temperature approximation. [CONJECTURE] for a physical transition.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-32 — C.1 exact common 3-form generator

- Original location: P2 18, 49, C note 30–53, C script 23–40.
- Audit: [A1 row 28](audit/A1_phase1_phase2.md#L40). The local HT potential admits the usual Cartan identity. For stationary $A_3$ with $dA_3=\epsilon$, $d(\iota_\xi A_3)=-\iota_\xi\epsilon$. With a primitive defined by the positive volume derivative, the comparison to $+\iota_\xi A_3$ at C note 45–52 needs a sign or orientation correction. The script compares coordinate coefficients and supplies no boundary integrability or equivalence proof for the five full theories. Jacobson–Visser already discuss the HT 3-form contribution. [Jacobson–Visser, §3.3.3](https://arxiv.org/html/1812.01596)
- Correction: Keep the local presymplectic relation with consistent signs and gauge. Qualify its scope to the relevant classical terms.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-33 — C.2 exact de Sitter causal-diamond first law

- Original location: P2 50, C note 56–84, C script 90–205.
- Audit: [A1 row 29](audit/A1_phase1_phase2.md#L41). The script checks the CKV equations, $\kappa=1$, integrals and independent variations. Independently, with $R=\ell\sin\chi$, $A=4\pi\ell^2\sin^2\chi$, $k=2\cot\chi/\ell$, $V=4\pi\ell^3\int_0^\chi\sin^2u\,du$, and $V_\zeta=(4\pi\ell^4/\sin\chi)\int_0^\chi\sin^2 u(\cos u-\cos\chi)du$, the $\chi$ coefficient of $\delta A-k\delta V$ vanishes and the $\ell$ coefficient equals $-V_\zeta\partial_\ell\Lambda$. Dividing by $4G$ gives $\delta(A/4G)-k\,\delta V/(4G)=-\beta_\zeta V_\zeta\,\delta\Lambda/(8\pi G)$ with $\beta_\zeta=2\pi$. Small $R$ gives $4\pi R^4/15+16\pi R^6/(105\ell^2)$ through $R^6$; the horizon gives $4\pi\ell^4/3$ and $V/V_\xi=3\pi/4$. [Jacobson–Visser, Eqs. 3.21–3.22 and §3.3.3](https://arxiv.org/html/1812.01596)
- Correction: [ESTABLISHED] with genuine explicit verification. At $R=\ell$ use the limiting diamond or allowed first variations.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-34 — C.3 local and global sequestering

- Original location: P2 18, 63, C note 87–110, C script 209–234.
- Audit: [A1 row 30](audit/A1_phase1_phase2.md#L42). The code writes down a fixed Einstein coefficient and a matter-rescaling field, then prints vacuum cancellation. The cited local action instead has $\kappa^2(x)R/2$ and a second 4-form coupled to $\hat\sigma(\kappa^2)$. The local primary derives matter-loop stability given flux and boundary hypotheses. The script does not check graviton loops, equivalence of quantum algebras or a dS UOC state. Finite spacetime volume in global sequestering applies under the original massive-matter assumptions. [Local, Eq. 7](https://arxiv.org/html/1505.01492), [global](https://arxiv.org/abs/1309.6562)
- Correction: Correct the action and restrict the loop statement to the primary's regime. Keep the relation to UOC as [CONJECTURE].
- Resolution: P4-M1: `trackC_verify.py` §4 now varies the sourced Eq. (7) density, recovers Eq. (8)–(9) symbolically and asserts that V_vac drops out of ρ_eff=ρ_b+V_vac at fixed κ² and fluxes. Graviton loops, quantum-algebra equivalence and the dS UOC state are not covered ([CONJECTURE]).
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-35 — D.1 full GSL, necessary hidden bath, automatic shutoff and effective $w$

- Original location: P2 19, 51, 62, D note 33–50, D script 41–57.
- Audit: [A1 row 32](audit/A1_phase1_phase2.md#L44). There is no matter/defect entropy computation. $\rho_m+p_m\to0$ alone places no condition on $Q$ in the equations; the particular ansatz $Q=3\gamma H\rho_m$ does switch off as matter vanishes at finite $H$. The script genuinely differentiates the vacuum solution to verify this ansatz. $1+w_{\rm eff}=-\dot\Lambda/(3H\Lambda)$ is a continuity-equation definition, and the sign rule assumes positive Λ and $H$; it is singular at Λ zero.
- Correction: [DERIVED HERE] for the background solution and cancellation. Separate the model-specific switch-off from [CONJECTURE] about generalized entropy.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-36 — D.3 DESI DR3 and 5-year nominal significances

- Original location: P2 19, 32, 53, D note 73–103, D script 273–367.
- Audit: [A1 row 34](audit/A1_phase1_phase2.md#L46). The σ arithmetic reproduces with synthetic binned SNe and assumed BAO and CMB rescalings. The code scales the full CMB prior inverse covariance by 1/.7².
- Correction: [DERIVED HERE] for the scenario arithmetic. [CONJECTURE] for forecast precision and calendar dates.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-37 — D.3 Euclid and combined nominal significance

- Original location: P2 19, 53, D script 368–410.
- Audit: [A1 row 35](audit/A1_phase1_phase2.md#L47). A chosen FoM, pivot and σ(wₐ) determine the toy Euclid ellipse. Adding marginalized Fisher matrices assumes independence and a treatment of shared nuisances.
- Correction: [DERIVED HERE] for the toy ellipse and σ conversion. Use a survey covariance and joint nuisance model for a quantitative forecast; retain separate one- and two-parameter thresholds.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-38 — Etkin–Rassouli obtain a 2D JT bulk clock and a 0+1-dimensional boundary observer by simply reducing the bulk HT term.

- Original location: `A_theorem_proof.md:153–155`; Phase 1 report line 88.
- Audit: [A3 row 3](audit/A3_citations_data.md#L18). [2601.07911 §§2, 4](https://arxiv.org/html/2601.07911) confirms the bulk conjugacy and phase-field boundary clock. The boundary theory uses a variational principle with mixed boundary conditions and boundary terms, followed by a field redefinition of a particle-on-`U(1)` action. Stokes' identity is insufficient to obtain that boundary dynamics.
- Correction: Keep the JT precedent. Spell out the boundary assumptions and treat 4D as the repo's proposed extension.
- Resolution: P4-M1: arXiv 2601.07911 verified through the arXiv API 2026-12-07 (Etkin and Rassouli, "Unimodular time in JT gravity: a holographic clock"; boundary Schwarzian plus a particle on U(1)). Track A §5 is retitled as a proposed 4D extension and states the JT boundary assumptions; the 4D worldline action stays [CONJECTURE].
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-39 — The Track C action is the manifestly local sequestering action and shields UOC from QFT loops.

- Original location: `C_lambda_volume_pattern.md:94–109`; corrected in `G_biunimodular_sequestering.md:30–41,125`.
- Audit: [A3 row 7](audit/A3_citations_data.md#L22). [1505.01492 Eq. (7), Eq. (8) and footnote 1](https://arxiv.org/html/1505.01492) have `κ²(x)R/2`, `σ̂(κ²/MPl²)`, and a separate bare vacuum-energy variable. Track C writes a fixed Planck coefficient and couples a matter-scale variable to the second form. The paper treats matter-loop sequestering and discusses the limitation with graviton loops.
- Correction: Preserve the Track G correction and explicitly mark the superseded Track C formulas and broad protection claim. The UOC crossed product is a separate calculation.
- Resolution: P4-M1: 1505.01492 verified via the arXiv API and PDF (Kaloper, Padilla, Stefanyszyn, Zahariade; Eq. (7)–(10), footnote 1 re-read). Track C's fixed-coefficient action is marked [RETRACTED] in the note; the verifier uses the Jordan-frame action. The surviving statement is the matter-vacuum-energy cancellation at fixed fluxes.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-40 — The S1/S2 inputs are actual current-data survey forecasts.

- Original location: `D_data_falsifiers.md:77–94`; `Unimodular observer clock proofs.md:19,52–53`; `trackD_verify.py:274–305,324–342,368–387`.
- Audit: [A3 row 13](audit/A3_citations_data.md#L28). S1 and S2 are typed-in scenarios from rows 11–12. Forecasts use synthetic SNe (0.015/0.012/0.008 mag), scalar BAO and CMB error rescalings, and a Euclid covariance constructed from fixed `FoM=400`, pivot 0.35 and `σ(wa)=0.11`. S3 is an illustrative input. Euclid's [2510.09153 §5](https://arxiv.org/html/2510.09153) supports an FoM around/above 400 for the full primary-probe combination, not this covariance or its independence from the other forecasts. The assert at line 381 checks how the matrix was constructed.
- Correction: Label as [CONJECTURE] for survey reach and as a worked Fisher scenario for the derived significance. Source or vary each assumption before treating the quoted σ as survey performance.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-41 — A local `z<3` single-coupling fit independently confirms the low-z Gomez–Palma–Cruz DESI result.

- Original location: `D_data_falsifiers.md:18,67`; Phase 2 report line 19.
- Audit: [A3 row 29](audit/A3_citations_data.md#L47). [2609.10574 Table 3 and §§III–IV](https://arxiv.org/html/2609.10574) fits three additional diffusion parameters and combines DR2 BAO with alternative SNe or cosmic chronometers, without the repo's compressed-CMB fit. Their total Δχ² ranges from −4.51 for Pantheon+ and chronometers to −11.25 for original DESY5 in the discussed joint SN results. BIC disfavors the three-parameter model. [2607.09750 Table 4](https://arxiv.org/html/2607.09750) compares different continuous and discrete models and also reports positive BIC changes.
- Correction: Describe consistency of the qualitative model comparison. The models, data and information penalties differ.
- Status: **corrected-in-text**. Date: 2026-12-07.

## Phase 3

### E-42 — Closure 1 is a local covariant barotropic source

- Original location: E 39–44, patch 121–146, verifier 43–53.
- Audit: [A2 row E2](audit/A2_phase3.md#L19). **[DERIVED HERE]** Combining the two tensors after removing constant vacuum gives `ρeff=ρc/(1+γ)`, `peff=γρeff` and `ρeff+peff=ρc`. The Newtonian continuity, Euler and stress sources follow from this conserved fluid. The verifier symbolically differentiates the pressure. Negative γ gives a high-k gradient instability. Positive γ supplies acoustic propagation. The high-k homogeneous equation has leading term `δ''+γk²δ=0`, so the claim of exponential damping in k does not follow from the sound speed.
- Correction: Retain equivalence and gradient instability. Describe the positive-γ suppression using the computed transfer function.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-43 — The patch implements both closures consistently through every CLASS path

- Original location: patch 73–79, 109–119, 135–160, installed CLASS `source/perturbations.c` 7730–7747, 8976–8984, 9034–9039, 9845–9847.
- Audit: [A2 row E4](audit/A2_phase3.md#L21). The pipeline explicitly selects Newtonian for C1 and synchronous for C2. CLASS accepts the swapped combinations and evolves the wrong equations. Its C2 sync-to-Newtonian initial-condition branch and diagnostic conversion still use `−3ℋα`, where `−3(1+γ)ℋα` is required. The synchronous `h=-2δc` output uses the conserved-CDM relation. Matter power sources still apply the stable-dust `3ℋθm/k²` correction to interacting matter. The size of the resulting matter-power/Halofit error is **[CONJECTURE]** pending a gauge-consistent calculation.
- Correction: Guard gauge and species combinations. Fix output and matter-source conversions before treating σ₈ as validated. Independently compare the nonzero-γ calculation in two gauges.
- P4-E1 (2026-12-07): **[DERIVED HERE]** P4-E1 corrected CDM sync-to-Newtonian density output and the comoving matter and CDM-plus-baryon conversions using the interacting continuity equation. Incompatible gauges, other dark sectors, nonadiabatic scalar ICs, N-body gauge transfers and the unsupported Closure 2 metric transfer fail explicitly. Closure 2 nonzero-gamma transformed outputs were checked. Independent nonzero evolution in a second gauge and the nonlinear response remain open.
- Status: **partial**. Date: 2026-12-07.

### E-44 — Exact growth, initial conditions and standard BBN in the fitted universe

- Original location: E 17, 31, 47–51, 65–67, verifier 72–94, 101–189, 227–280.
- Audit: [A2 row E5](audit/A2_phase3.md#L22). The polynomial and radiation-era leading ansatz genuinely yield `p+=1+3γ`, `p−=−3(1−γ)/2` and the quoted radiation coefficient in their limiting problems. The live growth check measures a **difference** of exponents over z=20→5 in an artificial nearly pure-CDM universe. The one-point Poisson check is subhorizon and compares a matter-source approximation. CAMB compares only lensed TT at γ=0. The setup diagnostic in `check_physics.py` 15–67 infers its potential ratio from the same growth data, tests gauge agreement only at γ=0 and uses no failure assertions. Conserved baryons preserve their standard dilution, while a modified H(a) still enters BBN. The background optimizer genuinely runs, using a compressed CMB prior and calibrated analytic distance approximations.
- Correction: **[DERIVED HERE]** Limiting growing-mode scaling and one-point numerical checks. Treat actual ISW/lensing, BBN yields and the background significance separately.
- P4-E1 (2026-12-07): **[DERIVED HERE]** P4-E1 asserts the limiting growth-exponent shift and measures the Newtonian potential directly in the approximate matter-era setup. The diagnostic does not establish exact growth in the fitted cosmology or validate its early-time IC accuracy and BBN yields.
- Status: **partial**. Date: 2026-12-07.

### E-45 — Planck-lite, calibration and τ are independent inputs

- Original location: fit 36–38, 128–146, R 14–16.
- Audit: [A2 row E7](audit/A2_phase3.md#L24). There is no low-ℓ EE likelihood. The Gaussian τ=0.0544±0.0073 is Planck’s joint base-ΛCDM TT,TE,EE+lowE+lensing posterior and reuses information.
- Correction: Use the actual lowE or a validated standalone low-ℓ polarization likelihood. Profile a single shared calibration where applicable.
- P4-E1 (2026-12-07): **[ESTABLISHED]** P4-E1 uses native Planck 2018 SimAll EE at ℓ=2–29 and plik-lite TT/TE/EE at ℓ≥30 with one shared calibration, replacing the historical τ Gaussian. [Planck likelihood paper](https://arxiv.org/abs/1907.12875).
- Status: **done**. Date: 2026-12-07.

### E-46 — PR4 is correctly normalized and the Planck-primary–PR4 product is exact

- Original location: fit 38, 145–146, installed PR4 YAML and dataset.
- Audit: [A2 row E8](audit/A2_phase3.md#L25). The lensing code uses the nine released PP bands and their covariance with the expected `[L(L+1)]²Cφφ/(2π)` convention. The official `Marged` variant is PP-only and has no calibration input. It uses PR3 plik-lite bandpowers and covariance to integrate the CMB response into its lensing-only data vector/covariance (paper §II.F). Primary two-point power and lens reconstruction are different observables. The code supplies no joint covariance or check of the independence approximation. The alternative PR4 likelihood conditions on theory TT/TE/EE and shares `A_planck`. [Carron et al., §II.F](https://arxiv.org/abs/2206.07773), [PR4 likelihood and configurations](https://github.com/carronj/planck_PR4_lensing/tree/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing)
- Correction: Identify the lens-only approximation. Compare to the CMB-dependent implementation with shared calibration for the joint result.
- P4-E1 (2026-12-07): **[DERIVED HERE]** P4-E1 defaults to the released CMB-conditioned PR4 likelihood with shared Planck calibration. The validation records the CMB-marginalized variant at the same cosmology. Residual primary–reconstruction covariance remains an approximation.
- Status: **partial**. Date: 2026-12-07.

### E-47 — DESI DR2 vector and covariance are the released likelihood inputs

- Original location: fit 40–57, 148–157, verifier 112–127.
- Audit: [A2 row E9](audit/A2_phase3.md#L26). The hand-entered published-table values differ from the released likelihood vector and covariance. At z=0.934 the correlation is −0.416 in code versus −0.347233 in the release.
- Correction: Load the released vector and covariance in file order. Refit after correcting τ and BAO.
- P4-E1 (2026-12-07): **[DERIVED HERE]** P4-E1 loads the pinned release vector and full covariance in file order. A fixed-γ ΛCDM refit checks its BAO term against Cobaya using the same CLASS distances. The interacting profiles are deferred.
- Status: **done**. Date: 2026-12-07.

### E-48 — C2 preference is exactly +2.13σ (+1.76σ with SNe)

- Original location: E 22–25, 82–97, fit 271–282, 335–349.
- Audit: [A2 row E11](audit/A2_phase3.md#L28). **[DERIVED HERE]** The saved objectives give improvements **4.549443 / 3.111926**. C2 adds one signed parameter and ΛCDM is interior, so under regular local Wilks assumptions `χ²₁` gives **p=0.03293 / 0.07772** and two-sided Gaussian equivalents **2.133 / 1.764**. The sign indicates the fitted direction. ΔAIC is **−2.55 / −1.11** and nominal bin-count ΔBIC **+1.91 / +4.70**. The saved CMB+BAO and full-joint optima are **0.00068 / 0.00065**. The reported **0.00077 / 0.00062** are separate quadratic vertices. The statistic uses the reused τ posterior, non-release BAO covariance and an unvalidated nonlinear prescription for C2. A plug-in BIC with heterogeneous correlated bins and two penalties counted as data is a convention. [Likelihood-ratio asymptotics](https://arxiv.org/abs/1007.1727)
- Correction: Quote a local, conditional likelihood improvement and distinguish profile curvature from the evaluated best fit. The fit cannot alone establish the proposed SNe thawing explanation or forecast a clean survey discrimination.
- P4-E1 (2026-12-07): P4-E1 replaced the likelihood inputs used by future profiles. The historical values remain conditional on the audited objective. No replacement Δχ² or significance was computed.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-49 — C1 at γ=0.00107 is ruled out at >41σ; 95% bound is exact

- Original location: E 19–21, 86–88, fit 284–291, 352–365.
- Audit: [A2 row E12](audit/A2_phase3.md#L29). The saved profile increases **1684.917 / 1687.849** relative to the **linear** γ=0 baseline. The roots **41.048 / 41.083** are arithmetic. For exclusion of a fixed γ=0.00107, use its likelihood ratio to the free C1 optimum, with a calibrated distribution under that fixed hypothesis. The saved grid minimum sits at zero. Fixing γ gives the same nuisance-parameter count as the linear ΛCDM reference, while profiling against free C1 introduces one additional parameter. Ordinary interior Wilks for a discovery test at γ=0 is inapplicable to the γ≥0 boundary. A one-sided threshold of 2.706 is a conventional asymptotic construction and the upper endpoints **4.88×10⁻⁷ / 2.90×10⁻⁷** are grid interpolations. The far-tail significance was not calibrated. Likelihood-input issues and the use of linear-only lensing also carry through. The live verifier merely reads these C1 profile results. [Boundary behavior and upper-limit statistics](https://arxiv.org/abs/1007.1727)
- Correction: Keep the large conditional Δχ² and approximate profile crossing. Remove the calibrated-sigma wording and distinguish the linear reference from the C2 Halofit reference.
- P4-E1 (2026-12-07): P4-E1 provides a matched linear ΛCDM baseline for the future Closure 1 profiles. Reprofiling and the fixed-hypothesis calibration remain open.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-50 — The phase proves pure-dS UOC nonperturbative trace breakdown and exact survival in other orderings

- Original location: F 24, 44–54, 101–104, R 17 and 40.
- Audit: [A2 row F3](audit/A2_phase3.md#L32). The projected inverse requires the dipole source to vanish by Fredholm orthogonality. This linear condition does not establish a full dressed-observer constraint or rule out alternate backreaction. The primary source takes a recoil double scaling in eqs. (2.34)–(2.37) and studies the anti-scrambling algebra in a distinct near-Nariai KK/JT limit in §3. The repo checks the linear phase, an expansion and clock-scale formulae. It computes neither the pure-dS gravitational OTOC nor the trace in that model. [Cui & Kolchmeyer](https://arxiv.org/abs/2607.13665)
- Correction: **[CONJECTURE]** for the OTOC and the gravitational constraints. Retain linear dipole projection and phase as conditional results.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-51 — Finite-band exponential kernel and uniform limit

- Original location: F 64–76, R 42, verifier 178–200.
- Audit: [A2 row F4](audit/A2_phase3.md#L33). **[DERIVED HERE]** Intersect the translated intervals with the original band to get F.7–F.8. The integral is computed on a nonempty intersection. The global uniform limit is `max(0,U−L)/Smax`, including 1 when all excursions are zero. F line 75 omits the positive part and prints a strict inequality even at zero excursions. Exact recovery for a specified finite set of interior excursions also follows by choosing any normalized state supported in their common intersection.
- Correction: Qualify the claimed breakdown as applying to the exponential family with nonzero excursions. Write the cutoff using the span of Ω=`{0,E₁,…,Eₙ₋₁}`.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-52 — Truncated midpoint Gaussian gives the stated exponential kernel accuracy

- Original location: F 79–81, verifier 201–236.
- Audit: [A2 row F5](audit/A2_phase3.md#L34). **[DERIVED HERE]** For the stated two-sided ±5 example and normalized truncated Gaussian, high-precision complementary error functions give **log₁₀(1−K)=−543.616885619824675**. The repo's direct float64 subtraction gives zero for the deficit and its quoted value comes from a tail approximation. This is a controlled pointwise example. Integrating a full correlator needs control of its high modular-energy spectral tail.
- Correction: Replace the floated deficit check with stable tail probabilities. State the energy domain for the exponential estimate.
- Resolution: P4-M1: `trackF_verify.py` §2 computes the two-sided tails with mpmath erfc (float64 log_ndtr cross-check): log₁₀(1−K)=−543.616885620 for the sharp state; the earlier −543.5795 came from a tail approximation. A full correlator still needs the modular-energy spectral tail ([CONJECTURE]).
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-53 — That Gaussian has finite minimum uncertainty and finite Λ spread

- Original location: F 79–81, R 17, verifier 201–236.
- Audit: [A2 row F6](audit/A2_phase3.md#L35). The wavefunction has jumps at the two walls after zero extension, yielding divergent clock-time second moment. The upper endpoint has positive probability density and Λ has a simple pole there, yielding divergent first and second Λ moments.
- Correction: Use a smooth taper that vanishes at the walls, then rederive the moments and tail error for that state.
- Resolution: P4-M1: the sharp state's divergent ⟨s²⟩ (∝1/ε) and Λ moments (ln 1/δ, 1/δ) are asserted with mpmath. The regulator ψ∝Gaussian·sin(π·π/S) gives Δs=5.005e-3, ΔπΔs=0.500000, σ_Λ/Λ_min=0.04003 and log₁₀(1−K)=−549.4936; finite moments hold only for the tapered state.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-54 — Signed tetrad volume realizes the full doubled algebra and unique dressing

- Original location: F 85–95, R 43, verifier 242–274.
- Audit: [A2 row F7](audit/A2_phase3.md#L36). The script assumes the 2×2 factor, then checks its variance and invariant-state algebra. Two sign sectors alone allow a direct sum with central orientation projectors, so doubling the classical solutions does not supply physical off-diagonal matrix units. Han–Hu supplies these for an explicit doubled clock with `Hobs=abs(π)`. Their uniqueness argument uses faithful matrix density and correlator recovery. F line 94 also labels the normality equation `[m,m†]=0` as self-adjointness. [Han & Hu, §§5–7](https://arxiv.org/abs/2610.14175)
- Correction: **[CONJECTURE]** for the reduction, matrix units and physical dressing. Retain the conditional faithful 2×2 moment calculation.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-55 — The frozen coordinate proves the assumed full quantum modular constraint

- Original location: G 69–81, R 18, verifier 191–235.
- Audit: [A2 row G4](audit/A2_phase3.md#L40). The rates follow by substituting the four-form zero-mode equations. Across both pairs in Killing time, `i_vω` is proportional to `β⁻¹ dX`. Since `∂K β⁻¹=β⁻¹/(2K)≠0` at fixed X, this one-form is not closed. The stated vector cannot have a single Killing-time Hamiltonian for the full written two-form. The rescaled sectorwise modular-time field removes this obstruction. It does not fix the QFT constraint or identify a single matter algebra over the family of geometries. The test supplies those ingredients as assumptions.
- Correction: Explain the sector-dependent lapse. Derive the full constraints and boundary symplectic structure before quantizing.
- Status: **needs-new-work**. Date: 2026-12-07.
- Status note (P4-T1F, 2026-12-07): **needs-new-work**. **[DERIVED HERE]** On the assumed two-pair chart with independent $X,K$ and frozen $\eta$, the unit Killing lapse is non-Hamiltonian and the admissible lapses are $N=\beta f(X)$, extending the classification of the non-closure recorded by Track G and E-55. The full quantum modular constraint, boundary symplectic structure and common matter algebra remain open.

### E-56 — Type II∞ and a universal weak-gravity floor follow from the two-form theory

- Original location: G 79–106, R 45, verifier 216–332.
- Audit: [A2 row G5](audit/A2_phase3.md#L41). The factor-type statement follows **if** the full independent `B(L²(R))` is present alongside a Type II₁ factor. The script chooses that algebra, chooses a flat central measure and integrates the resulting trace. This genuinely yields the stated rectangular-cutoff divergence and the tanh divergence in the specified range. At the stated tanh equality the weighted integrand approaches a positive constant and also diverges. Using dimensionless u proportional to K, the alternative central weight `e^(−2u)du` gives `∫(e^u−1)e^(−2u)du=1/2` on unbounded u. No governing measure is derived.
- Correction: State the tensor product and flat-measure result conditionally. A diffuse superselection center yields a direct integral rather than a single factor.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-57 — Compact flux quantization restores the exact finite matrix factor

- Original location: G 103–113, R 45, verifier 299–332.
- Audit: [A2 row G6](audit/A2_phase3.md#L42). Bounded p₂ and an assumed periodic quantum T₂ give finitely many lattice labels. The lift to canonical coordinates leaves the first clock unchanged and identifies the shifted second clock periodically at each momentum. The script counts an example lattice. Finiteness of the list supplies neither physical inter-sector matrix units nor a positive Λ floor. At any fixed positive K the proposed entropy integral still diverges as `Λmin→0`.
- Correction: Report conditional finite label count and retain a separate entropy cutoff. Derive which operators survive gauge reduction.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-58 — Flux-ratio selection is required and loop-safe

- Original location: G 116–126, R 46, verifier 191–206.
- Audit: [A2 row G7](audit/A2_phase3.md#L43). Shifting bare parameters at fixed renormalized values leaves the geometric coordinates unchanged by substitution. The verifier's ratio test inserts the rate ratio from the same equations and recovers its input. An absolute ratio alone does not fix the dS sign. A magnitude lower bound also needs a uniform lower bound on `abs(σ̂′/σ′)`. The proposed cutoff can instead be expressed directly on renormalized geometric observables. A discrete flux lattice can constrain whether arbitrary compensating shifts exist.
- Correction: Retain the conditional zero-mode flux identity. Treat radiative stability of the projected quantum measure, spectra and matter algebra as **[CONJECTURE]**.
- Resolution: P4-M1: `trackG_verify.py` labels the ratio check as a consistency identity, asserts that |ratio| alone leaves the dS sign free and that tanh couplings have no uniform |σ̂'/σ'| lower bound. Radiative stability of the projected measure stays [CONJECTURE]; the discrete flux-lattice question is open.
- Resolution (P4-G2, P4-G2R, 2026-12-07): the discrete-flux-lattice question is **partly addressed**. **[ESTABLISHED]** Sequestering uses Dirichlet conditions on the 3-forms and Neumann on the scalars (1705.08950 §4; 1812.11625); quantising the dual momentum (BP hep-th/0004134 Eq. 2.9/2.11) is the Legendre-dual boundary condition and gives a discharge discretuum (Kaloper 1806.03308 Eq. 2 and §3; 2202.06977; 2305.02349 Eq. 22). **[DERIVED HERE]** (`G2_quantised_sequestering.md`, `G2_verify.py`, `audit/G2R_review.md`): at fixed quantum numbers the residual vacuum energy moves one-for-one with $V_{\rm vac}$ (a tautology); with the quantum number free, the lattice-resolved residual is bounded by the step $\Delta\rho_b$, which under the conditional magnetic-WGC input of 2309.07223 Eq. 40 is $\gtrsim10^{42}$–$10^{43}\rho_{\Lambda,\rm obs}$ at $M_{\rm UV}=\mu=1$ TeV on the quadratic-dominated branch; for continuous fluxes and bounded $\sigma$, $\Delta\Lambda_f/\Delta\Lambda_i=\sigma'(x_i)/\sigma'(x_f)$ and the amplification of a UV shift is controlled by $\sup\sigma'/\inf\sigma'$ over $|V_{\rm vac}|\lesssim M_{\rm UV}^4$. **[CONJECTURE]** that the compact-$U(1)$ Dirichlet amplitude reproduces continuum sequestering to lattice resolution (toy check only). Radiative stability of the projected quantum measure, spectra and matter algebra remains **[CONJECTURE]** (E-55–E-57). The Euclidean-$S^4$ flux-quantisation statements of G2 Theorems 1 and 4 are formal-proxy results pending an explicit continuation convention.
- Status: **needs-new-work** (narrowed: the classical lattice question is reduced to the resolution bound above; the quantum-measure/algebra question is unchanged). Date: 2026-12-07.

### E-59 — Large-entropy widths follow from the selected trace

- Original location: G 102–103, verifier 237–293.
- Audit: [A2 row G8](audit/A2_phase3.md#L44). The script computes the K marginal moments and obtains the leading exponential-boundary asymptotics. Its Λ quadrature at Smax=100 accepts absolute error **0.0005**, which also accepts the leading term alone and therefore cannot isolate the **3/Smax²=0.0003** correction. The logarithmic UV divergence of the mean follows directly at fixed K from the `dΛ/Λ` moment integrand even though the trace is finite.
- Correction: Mark the K standard deviation formula as asymptotic. Use a multi-scale residual check for the subleading Λ coefficient and keep the finite UV assumption.
- Resolution: P4-M1: `trackG_verify.py` §3 replaces the 5e-4 tolerance by a multi-scale residual S²(mean−1/S)=3.126, 3.062, 3.030 at S=100,200,400 (→3, error halving), rejecting the leading term alone. K widths are marked asymptotic; the Λ mean diverges logarithmically if Λ_max=∞ (note edit by P4-M1 in the Track G note, requested in the task).
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-60 — K3 enhancement flips the sign of the effective cosmological term

- Original location: H 45–54 and 64–67, R 47.
- Audit: [A2 row H3](audit/A2_phase3.md#L47). An isolated Ricci-flat K3 has zero Einstein–Hilbert action at Λ=0. The source allows the exception and leaves the glued neck uncomputed. Neither calculation demonstrates a saddle on the chosen contour, its complete action and determinant, relative populations, or a Lorentzian causal-set weight. The three failures of order complexes reported in §II.B also establish failure of those tested estimators only. [Tsilioukas, §§II.B, V.D and VII.A](https://arxiv.org/abs/2611.06102)
- Correction: **[CONJECTURE]** for K3 dominance and the sign of the summed Λ. Describe the estimator gap as an open construction.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-61 — Opposite sign creates a runaway above ᾱ=22.76

- Original location: H 65–67, R 47, verifier 114–140.
- Audit: [A2 row H4](audit/A2_phase3.md#L48). The threshold 22.75526 holds at fixed original bare action. Along the old table the crossing is 23.00479; at ᾱ=100 the old total is −966.08. Re-solving the abundance gives positive total actions 290.556 and 295.161 at ᾱ=100 and 10,000.
- Correction: Give the fixed-bare threshold and corrected table separately. Treat runaway behavior as untested.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-62 — Poisson fluctuations differ by about 62 orders and contradict the UOC width

- Original location: H 69–72, R 47, verifier 140–155.
- Audit: [A2 row H5](audit/A2_phase3.md#L49). **[DERIVED HERE]** Poisson rms over mean is `1/√(nV)`. Using the quoted defect separation yields **1.00006×10⁻⁶⁰** for V=ℓ⁴ and **1.94936×10⁻⁶¹** for the Euclidean four-sphere. The log₁₀ gaps from the stated `1/SdS` comparison width are **62.51945** and **61.80932**. The verifier computes these numbers. Finite Poisson volumes have nonzero zero-count probability. Comparing a spacetime sampling fluctuation with a projected clock spectrum requires a shared observable and measure, and the supplied `1/SdS` has not been shown here to be an ensemble-independent width bound.
- Correction: Call the numbers rms and retain the conditional comparison. A Poisson count alone supplies no strictly positive floor for the random count density.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-63 — Existing torsion balances miss the predicted signal by 26.5 orders

- Original location: H 73–75, R 47, verifier 157–171.
- Audit: [A2 row H6](audit/A2_phase3.md#L50). The density is **5.84549×10⁻²⁷ kg/m³** and dividing by the supplied tungsten density gives **3.02875×10⁻³¹**. Relative to the assumed **10⁻⁴** proxy this is a **26.51874** log₁₀ gap. The verifier hard-codes that proxy and has no prediction of the patterned torque or readout. The cited experiment constrains a separation-dependent Yukawa correction for its apparatus. Its published response cannot be applied directly to a stochastic Λ fluctuation via the density ratio. [Lee et al., Fig. 5](https://arxiv.org/abs/2002.11761)
- Correction: Label as an order-of-magnitude density estimate. Leave experimental reach **[CONJECTURE]** pending a response model and a specified noise observable.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-64 — Cui–Kolchmeyer give the shockwave phase in Eq. (2.25) and the recoil phase in Eq. (2.29).

- Original location: `F_scrambling_heavy_clock.md:16,30–31,42`.
- Audit: [A3 row 4](audit/A3_citations_data.md#L19). [2607.13665 §2.1](https://arxiv.org/html/2607.13665) has the quoted general phase in Eq. **(2.28)** and the leading recoil phase in Eq. **(2.32)**. Eqs. (2.25) and (2.29) are QFT and dressed correlators.
- Correction: Correct both locators. Call the matched recoil coefficient leading order in the small-mass expansion.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-65 — The same source establishes OTOC trace breakdown and the exact all-orders perturbative trace for massless 4D UOC.

- Original location: `F_scrambling_heavy_clock.md:12–17,38–44`; `Phase 3 extensions.md:17,40`; `HANDOVER.md:21`.
- Audit: [A3 row 5](audit/A3_citations_data.md#L20). [2607.13665 §§2.1, 2.1.2, 3–5](https://arxiv.org/html/2607.13665) assumes an invertible angular operator before projecting and focuses on the **near-Nariai, dimensionally reduced** model for the algebra/correlators. Its small-Schwarzschild-radius recoil limit retains an observer with large mass in dS units. Substituting the pure-dS `ℓ=0` eigenvalue −2 in Eq. (2.28) gives the negative coefficient `16πG/(4π×−2)=−2G`. At `ℓ=1` the operator has zero modes. The sign check does not compute 4D UOC correlators or justify importing the reduced algebra.
- Correction: Keep the projected phase as a calculation under the projection assumptions. Mark the 4D operator/trace conclusions and the transfer of the reduced-model suppression law as conjectural.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-66 — Pellecchia–Perez–Ribisi generate positive effective Λ through an Ohmic bath and furnish the synchronous perturbation closure.

- Original location: `fact_check_arxiv.md:120–125`; `Phase 3 extensions.md:16`; `E_cmb_perturbation_likelihood.md:17,53`.
- Audit: [A3 row 8](audit/A3_citations_data.md#L23). [2607.03272 abstract and toy model](https://arxiv.org/html/2607.03272) develop a hidden-sector dissipation mechanism in a homogeneous minisuperspace scalar-field model. The paper supplies neither a gauge-invariant prescription for inhomogeneous CDM transfer nor a derivation of the repo's `δρΛ(sync)=0` closure.
- Correction: Credit the homogeneous model as motivation. Label the CDM perturbation closure as a project assumption tested under stated conditions.
- Status: **needs-new-work**. Date: 2026-12-07.

### E-67 — Planck 2018 background constants and Track E likelihood represent the same Planck data product.

- Original location: `bridge_calc.py:49–56,70`; `trackE_verify.py:227–239`; `run_trackE_clean.py:29,36–38,133–146`; `E_cmb_perturbation_likelihood.md:10`; `HANDOVER.md:20`.
- Audit: [A3 row 14](audit/A3_citations_data.md#L29). [Planck VI Table 2](https://arxiv.org/html/1807.06209) verifies `H₀=67.36`, `Ωm=0.3153`, age `13.797±0.023 Gyr` and the fiducial baryon/CDM density, tilt and τ used in the solver check. The quoted `T_CMB=2.7255 K` is adopted from Fixsen in §2.3. The background uses a massless-neutrino approximation. Track E reads [Planck Lite Py](https://github.com/heatherprince/planck-lite-py/tree/2c0d0f67e59ce781654cf62dd7fb10757b0e60be) with 217/199/199 TT/TE/EE bins, including two low-ℓ TT bins. It adds a Gaussian `τ=0.0544±0.0073` from the VI **joint base-ΛCDM posterior** in place of lowE. The `1±0.0025` calibration agrees numerically with the [upstream Planck nuisance prior](https://github.com/carronj/planck_PR4_lensing/blob/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/PlanckPR4Lensing.yaml). [Carron et al. PR4](https://arxiv.org/abs/2206.07773) is a separate lensing likelihood loaded from the pinned package.
- Correction: State the exact combinations. The τ Gaussian is an approximation with a model and data-overlap dependency. The source of the τ value is verified, the independence approximation and impact on Δχ² are unchecked.
- P4-E1 (2026-12-07): P4-E1 documents the distinction between the joint Planck posterior used as a historical background reference and the released CMB likelihood inputs used by the new pipeline. The Planck-only validation uses high-ℓ plik-lite primary spectra, SimAll low-EE and PR4 lensing.
- Status: **done**. Date: 2026-12-07.

### E-68 — The Track E headline likelihood numbers are directly reproducible by its verification script.

- Original location: `trackE_verify.py:212–224,283–293,338–366`; `tools/cosmo_boltzmann/setup_cosmo_tools.sh:21–25,42–47`.
- Audit: [A3 row 19](audit/A3_citations_data.md#L34). The suite passed on the existing machine. Track E loads `/tmp/cosmo_tools/trackE_full_fits.json` and spot-checks a live joint point, then computes summaries from the stored fit/profile records. The repository stores `tools/cosmo_boltzmann/trackE_clean_fits.json`; its setup does not create the verifier's named file. The optimizer is a separate entry point.
- Correction: Cite the results file, fit command and data versions for each reported fit. A clean independent rerun is still needed for headline significance validation.
- P4-E1 (2026-12-07): **[DERIVED HERE]** The fixed-γ ΛCDM acceptance fit has a standalone command and saved JSON, and the profile entry point writes a separate results file. The historical science significance remains an archive summary with a spot check. Its independent rerun using corrected inputs is deferred.
- Status: **partial**. Date: 2026-12-07.

### E-69 — Landau, Benetti and Perez changed only background densities in CAMB.

- Original location: `E_cmb_perturbation_likelihood.md:13`.
- Audit: [A3 row 28](audit/A3_citations_data.md#L46). [2211.07424v1, “Considerations for the CMB anisotropy and polarization spectra”](https://arxiv.org/html/2211.07424v1) explicitly says the modified densities enter the background and perturbation-growth calculations. This does not establish their implementation of the repo's curl-free closures. The fourth author is Daniel Sudarsky.
- Correction: Describe the implementation as changing densities in both calculations. Identify any missing interaction terms with implementation evidence. Credit Landau et al.
- Status: **corrected-in-text**. Date: 2026-12-07.

## Script output follow-up

All rows below are **needs-new-work** as of 2026-12-07. They record messages that still carry the original interpretation. R1 leaves the verifier code and saved outputs intact.

| Phase / verifier | Output needing correction | Errata |
|---|---|---|
| 2 / `trackA_verify.py` | The formal algebra and boundary calculation are presented as a physical clock construction. The flux sign, fixed-Λ action and “exact nonlinear” (1/S_{mathrm{dS}}) output need revision. P4-M1 (2026-12-07) corrected the flux sign/orientation (E-25) and the Λ width regulator (E-23) in the verifier; E-21, E-22, E-24, E-26 unchanged. | E-21–E-26 |
| 2 / `trackB_verify.py` | “TCC-compatible 45 e-folds” lacks the assumptions needed for a TCC comparison. | E-29–E-30 |
| 2 / `trackC_verify.py` | The local sequestering summary uses the unsupported simplified coefficient and action. P4-M1 (2026-12-07) replaced it with the sourced Jordan-frame action check. | E-34, E-39 |
| 2 / `trackD_verify.py` | The GSL and effective dark-energy interpretation exceed the area calculation. The significance outputs depend on synthetic survey inputs. | E-35–E-37, E-40 |
| 3 / `trackE_verify.py`, `run_trackE_clean.py` | Growth and initial-condition checks and profile-likelihood summaries need the closure, data-product and likelihood qualifications. The verifier and optimizer result paths also need reconciliation. | E-43–E-49, E-67–E-68 |
| 3 / `trackF_verify.py` | The recoil output points to Eq. (2.29) instead of Eq. (2.32), the truncated Gaussian output assigns a finite time resolution (P4-M1: fixed for E-52, E-53 with a tapered regulator), and the matrix result assumes the matrix units and trace. | E-52–E-54, E-64 |
| 3 / `trackG_verify.py` | The printed quantum constraint, factor type, flux selection and trace widths assume a physical representation and sector measure. | E-55–E-59 |
| 3 / `trackH_verify.py` | “RUNAWAY INSTABILITY,” “exact Type II₁ width” and the Eöt-Wash sensitivity output overstate the conditional results. | E-60–E-63 |

## Citation completion pass P4-C1 (2026-12-07)

Merged from the record-update section of `audit/A3_citations_data.md` (Gemini P4-C1).

### Updates to E-8 and E-16, and new entries E-70–E-80

- **E-8 (update):** P4-C1 (2026-12-07) audited all 470 previously `UNCHECKED` inventory rows (389 arXiv + 81 DOI/external): 367 OK, 12 MISMATCH, 10 OVERSTATED, 81 UNCHECKABLE (0 UNCHECKED remain). All 22 MISMATCH/OVERSTATED issues in Phase 1–3 files were fixed in text (E-70–E-80); remaining 81 `UNCHECKABLE` rows reflect body-only numbers, older DOIs lacking Crossref abstracts, or secondary press/talk URLs. Status: **done** (abstract/Crossref scope).
- **E-16 (update):** P4-C1 (2026-12-07) scoped `fact_check_arxiv.md:86,97` to the listed arXiv API queries (matching `Bridging theories of cosmic origin.md:92`). Status: **corrected-in-text**.

### E-70 — Höhn–Smith–Lock trinity (`1912.00033`) restricted to "ideal" clocks
- Original location: `reports/Bridging theories of cosmic origin.md:57`; `research_notes/Bridging theories of cosmic origin/problem_of_time_arrow.md:194`.
- Audit: [A3 L203](audit/A3_citations_data.md). The abstract of `1912.00033` explicitly states the covariant-POVM trinity encompasses non-ideal clocks ("does not invoke approximations, ideal clocks or ancilla systems").
- Correction: Replaced "ideal, non-interacting clocks" with "non-interacting (including non-ideal, covariant-POVM) clocks".
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-71 — Phase 1 report attribution tightenings (`1409.0917`, `1703.02076`, `2112.12828`)
- Original location: `reports/Bridging theories of cosmic origin.md:34,60,65`.
- Audit: [A3 L118, L149, L244](audit/A3_citations_data.md). `1409.0917` proves Janus-point splitting for typical E=0, J=0 Newtonian N-body solutions (not "every"); `1703.02076` treats the Lorentzian background while unsuppressed perturbations are in `1705.00192`; Witten `2112.12828` uses the ADM Hamiltonian in AdS/CFT rather than an observer clock.
- Correction: Added `1705.00192` at L34, clarified ADM vs observer clock at L60, and qualified typical E=0, J=0 solutions at L65.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-72 — Vilenkin `1305.3836` misattributed to Boltzmann brains and vacuum decay
- Original location: `research_notes/Bridging theories of cosmic origin/problem_of_time_arrow.md:156,212,376`.
- Audit: [A3 L99](audit/A3_citations_data.md). `1305.3836` analyzes two-arrow bounce cosmologies (Aguirre–Gratton, Carroll–Chen) and singularity/compactness theorems, not Boltzmann brains or vacuum decay to AdS/Minkowski bubbles.
- Correction: Marked the misattribution retracted at L156 and removed `1305.3836` from L212 and L376.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-73 — Omitted caveats for Boddy–Carroll–Pollack (`1405.0298`) and Albrecht–Sorbo (`hep-th/0405270`)
- Original location: `research_notes/Bridging theories of cosmic origin/problem_of_time_arrow.md:158,160`.
- Audit: [A3 L113, L468](audit/A3_citations_data.md). `1405.0298` requires an infinite-dimensional Hilbert space to avoid Boltzmann brains (explicitly noting finite-dimensional closed dS still has recurrences); `hep-th/0405270` presents an alternative semiclassical calculation favoring inflation.
- Correction: Added both caveats in place.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-74 — Aalsma & Shiu (`2002.01326`) mislisted under de Sitter entanglement islands
- Original location: `research_notes/Bridging theories of cosmic origin/emergent_spacetime_holography.md:121`.
- Audit: [A3 L206](audit/A3_citations_data.md). `2002.01326` studies 3D de Sitter shockwaves, traversable wormholes, OTOCs, and complementarity, not entanglement islands.
- Correction: Removed `2002.01326` from the de Sitter islands list with an explicit note.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-75 — Misattributed journal/loop citations in `emergent_spacetime_holography.md` (`2009.12464`, `2206.14821`, `10.1007/jhep09(2025)173`)
- Original location: `research_notes/Bridging theories of cosmic origin/emergent_spacetime_holography.md:53,117,153`.
- Audit: [A3 L221, L254, L494](audit/A3_citations_data.md). `2009.12464` computes one-loop dS entropy generally (all-loop only in 3D higher-spin CS); `2206.14821` is PRL 130, 221601 (2023), distinct from the JHEP (2023) 203 Waddell paper; `JHEP 09 (2025) 173` belongs to Botta-Cantcheff et al., not Cotler & Jensen (`2506.20547`).
- Correction: Fixed all three attributions in place.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-76 — Finke & Razzaque (`2210.11261`) LIV claim misattributed to 18 TeV LHAASO photon
- Original location: `research_notes/Bridging theories of cosmic origin/quantum_gravity_programs.md:89`; `fact_check_arxiv.md:199`.
- Audit: [A3 L262](audit/A3_citations_data.md). `2210.11261` finds the 18 TeV LHAASO photon consistent with standard EBL; their LIV claim ($E_{\rm QG} < 49\,E_{\rm Pl}$) comes from the preliminary 251 TeV Carpet-2 event.
- Correction: Corrected both files to name the 251 TeV Carpet-2 event.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-77 — `arXiv:2409.14990v2` mislabeled as JCAP 2025 hilltop-quintessence paper
- Original location: `research_notes/Bridging theories of cosmic origin/cosmological_constant_dark_energy.md:29`.
- Audit: [A3 L314](audit/A3_citations_data.md). `2409.14990v2` is Arjona & Nesseris, "Reconstruction of the swampland conjectures with DESI DR1 BAO data".
- Correction: Corrected the paper attribution in place.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-78 — Attribution and scope errors in `quantum_gravity_programs.md` (`2511.00622`, `2604.09141`, `10.1088/1361-6382/ad2cec`, `2507.08116`)
- Original location: `research_notes/Bridging theories of cosmic origin/quantum_gravity_programs.md:16,19,25,29,159`.
- Audit: [A3 L356, L371, L388, L503, L550](audit/A3_citations_data.md). `2511.00622` is by Bin Chen & Jie Xu and states "type II" (not "Xu" / "Type II_∞"); `2604.09141` bounds axion thawing quintessence rather than dark-dimension variants; `10.1088/1361-6382/ad2cec` (Sahlmann & Seeger) treats classical self-dual GR rather than BH entropy counting; `2507.08116` (Bojowald, Diaz & Duque) summary was garbled.
- Correction: Fixed all four attributions in place.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-79 — Misattached PRD DOI (`10.1103/gbv2-n513`) and `bridge_candidates.md` overstatements (`2305.09380`, `10.3847/2041-8213/ade1cc`)
- Original location: `research_notes/Bridging theories of cosmic origin/problem_of_time_arrow.md:308`; `bridge_candidates.md:15,87`.
- Audit: [A3 L276, L508, L517](audit/A3_citations_data.md). `10.1103/gbv2-n513` is Kudler-Flam et al. (2026), not Chen & Penington (`2406.02116`); `2305.09380` focuses on breaking U(1) via a Proca mass term; `10.3847/2041-8213/ade1cc` (Choudhury) finds dynamical DE inconclusive rather than 2.8–3.8σ.
- Correction: Fixed all three locations in place.
- Status: **corrected-in-text**. Date: 2026-12-07.

### E-80 — False-positive regex row `1009.2631` in A3 citation inventory
- Original location: `audit/A3_citations_data.md` (`bridge_calc_output.txt:57`).
- Audit: [A3 L78](audit/A3_citations_data.md). `1009.2631` is a numeric `chi2_bao` output value, not a citation to Abel & Shepelyansky (`arXiv:1009.2631`).
- Correction: Marked `MISMATCH` (false-positive regex match) in `audit/A3_citations_data.md`.
- Status: **corrected-in-text**. Date: 2026-12-07.

