# Early-Universe Cosmology and Theories of Cosmic Origin: Observational Status and Open Problems (as of Dec 2026)

Method note: these notes come from web searches run 2026-12-06. Direct fetches of arxiv.org and act.princeton.edu were blocked in this session (DNS/allowlist), so primary-paper numbers come from search-result abstracts and snippets plus standard well-known results (Planck 2018, BK18). Anything I could not confirm from a retrieved source is marked **[unverified]** and also listed under Gaps. Every item has a date. "Measurement" means a direct data constraint. "Model-dependent" means it holds only inside a stated model, such as ΛCDM+r or w0waCDM.

---

## 1. Latest measured values and bounds (n_s, r, running, f_NL, Ω_k, N_eff), and what ACT DR6 (2025) did to n_s and to inflation models

### Takeaway
Adding ACT DR6 (March 2025) and DESI BAO to Planck pushed the scalar tilt up from Planck's n_s = 0.9649 ± 0.0042 to n_s ≈ 0.974 ± 0.003. That puts the "plateau" benchmarks Starobinsky R² and Higgs inflation (n_s ≈ 0.965 at N≈55–60) about 2σ away. SPT-3G D1 (June 2025) and the combined SPT+Planck+ACT ("CMB-SPA") give a value in between, n_s ≈ 0.968 ± 0.003, so the "Starobinsky is disfavored" claim depends on the dataset combination and is not yet robust. No primordial gravitational waves have been seen: r_0.05 < 0.036 (BK18, 2021) and r < 0.032 (BK18+Planck PR4, 2022) remain the reference limits as of late 2026. Non-Gaussianity, curvature and N_eff all agree with the simplest single-field, flat, 3-neutrino picture.

### Cited Findings

**Scalar spectral index n_s**
- Planck 2018 (TT,TE,EE+lowE+lensing): n_s = 0.9649 ± 0.0042 (68%), ruling out exact scale invariance at >8σ. This is a model-dependent ΛCDM fit, but a robust one. — [Planck 2018 X, arXiv:1807.06211](https://arxiv.org/abs/1807.06211)
- ACT DR6 (Louis et al., released 18 March 2025), P-ACT-LB (Planck+ACT+CMB lensing+DESI DR1 BAO): n_s = 0.9743 ± 0.0034. — [arXiv:2503.21030 summarizing ACT DR6](https://arxiv.org/html/2503.21030v2); primary paper [ACT DR6 Louis et al., arXiv:2503.14452](https://arxiv.org/abs/2503.14452)
- With BK18 added (P-ACT-LB-BK18), n_s ≈ 0.975 ± 0.005 in the n_s–r plane. — [arXiv:2509.04105](https://arxiv.org/html/2509.04105v1)
- SPT-3G D1 (Camphuis et al., arXiv:2506.20707, June 2025; published in PRD; v2 April 2026), CMB-SPA = SPT-3G D1 + Planck + ACT DR6: n_s = 0.9679 ± 0.0033 in v1, which is ≈9.9σ from n_s = 1 and ≈1σ from Planck. A later paper quotes n_s = 0.9684 ± 0.0030 for CMB-SPA, so the exact value depends on the version and likelihood. — [SPT-3G D1, arXiv:2506.20707](https://arxiv.org/abs/2506.20707); [attractor-model constraints, arXiv:2510.18656](https://arxiv.org/pdf/2510.18656)
- Interpretation in the literature: the ACT collaboration says P-ACT-LB disfavors Starobinsky at ≳2σ. Another analysis puts canonical Starobinsky outside the 95% region (~2σ tension). Some authors call the tension "mild but definite", others "striking and unexpected". — [arXiv:2503.21030v1](https://arxiv.org/html/2503.21030v1); [arXiv:2510.18656](https://arxiv.org/pdf/2510.18656); [arXiv:2509.04105](https://arxiv.org/html/2509.04105v1); [arXiv:2509.23329](https://arxiv.org/pdf/2509.23329)
- Response from model builders (2025–2026): a large literature of ACT-motivated models. Examples are α-attractor/α-Starobinsky extensions, higher-curvature corrections, non-minimal Higgs variants, reheating-history modifications that change N_*, and non-canonical chaotic inflation. α-Starobinsky reportedly fits Planck 2018 over a limited N_k range but cannot reach n_s ≈ 0.974 without extensions. — [arXiv:2606.24131](https://arxiv.org/pdf/2606.24131); [arXiv:2510.18320](https://arxiv.org/pdf/2510.18320); [arXiv:2605.16772](https://arxiv.org/html/2605.16772); [arXiv:2607.04504](https://arxiv.org/html/2607.04504); ["ACT stands for Awkward Cosmology Theories", arXiv:2607.09808](https://arxiv.org/pdf/2607.09808)
- Standard predictions for reference (textbook slow-roll): Starobinsky/Higgs give n_s ≈ 1 − 2/N and r ≈ 12/N², so n_s ≈ 0.964–0.967 and r ≈ 0.003–0.004 for N = 55–60. — [Planck 2018 X, arXiv:1807.06211](https://arxiv.org/abs/1807.06211)

**Tensor-to-scalar ratio r (primordial gravitational waves)**
- BICEP/Keck BK18 (Oct 2021): r_0.05 < 0.036 (95% CL). — [BK18, arXiv:2110.00483](https://arxiv.org/abs/2110.00483)
- BK18 + Planck PR4 reanalysis (Tristram et al., 2022): r < 0.032 (95% CL). — [arXiv:2112.07961](https://arxiv.org/abs/2112.07961); also quoted in [LiteBIRD PTEP 2023](https://academic.oup.com/ptep/article/2023/4/042F01/6835420)
- A 2026 LiteBIRD overview still calls the BICEP/Keck 2018-season result the state-of-the-art upper limit. I found no newer BICEP/Keck r limit published in 2025–2026. — [LiteBIRD SPIE 2026, NTRS](https://ntrs.nasa.gov/api/citations/20260008581/downloads/SPIE2026Aizawa.pdf)
- ACT DR6 extended-models paper (Calabrese et al., JCAP 11 (2025) 063) includes inflation constraints. The P-ACT-LB-BK18 bound is commonly quoted as r < 0.038 (95%) **[unverified: not retrieved]**. A follow-up paper quotes r < 0.035 (95%) for ACT DR6-based combinations. — [ACT DR6 extended, JCAP](https://iopscience.iop.org/article/10.1088/1475-7516/2025/11/063); [arXiv:2506.20744](https://arxiv.org/html/2506.20744)
- Implication: monomial potentials V ∝ φ² and φ (and generally convex potentials) were already excluded by BK18+Planck. Plateau and attractor models with r ~ 10⁻³ remain viable. — [Planck 2018 X](https://arxiv.org/abs/1807.06211); [BK18](https://arxiv.org/abs/2110.00483)

**Running of the spectral index**
- Planck 2018: dn_s/dlnk = −0.0045 ± 0.0067, consistent with zero. — [Planck 2018 X, arXiv:1807.06211](https://arxiv.org/abs/1807.06211)
- ACT DR6 combinations: one 2026 paper says ACT favors higher n_s with negative running of order 10⁻³. A separate 2026 paper ("The End of the First Act") analyzes spectral running together with interacting dark radiation and the Hubble tension using ACT DR6. I did not retrieve the exact ACT DR6 running value. — [arXiv:2506.15407](https://arxiv.org/html/2506.15407v4); [arXiv:2604.26541](https://arxiv.org/pdf/2604.26541)

**Primordial non-Gaussianity f_NL (Planck 2018 is still the reference)**
- Planck 2018 (T+E): f_NL^local = −0.9 ± 5.1, f_NL^equil = −26 ± 47, f_NL^ortho = −38 ± 24 (68%). All are consistent with zero and with single-field slow roll, where f_NL^local ~ O(10⁻²) by the Maldacena consistency relation. — [Planck 2018 IX, arXiv:1905.05697](https://arxiv.org/abs/1905.05697)

**Spatial curvature Ω_k**
- Planck 2018 alone (TT,TE,EE+lowE): Ω_k = −0.044 (+0.018/−0.015), a ~2–3σ preference for closed geometry that is tied to the lensing-amplitude (A_L) anomaly. Adding lensing and BAO gives Ω_k = 0.0007 ± 0.0019, consistent with flat. This is model-dependent: it assumes ΛCDM+Ω_k. — [Planck 2018 VI, arXiv:1807.06209](https://arxiv.org/abs/1807.06209)
- ACT DR6 / DESI DR2 curvature constraints: I could not retrieve exact values (see Gaps).

**Effective number of relativistic species N_eff**
- Planck 2018 + BAO: N_eff = 2.99 ± 0.17. The Standard Model expects 3.044. — [Planck 2018 VI](https://arxiv.org/abs/1807.06209)
- ACT DR6 spectra: N_eff = 2.60 (+0.21/−0.29). The combined constraint is about 25% tighter than Planck+lensing+BAO. Self-interacting dark radiation N_idr < 0.134 shows no evidence for extra dark radiation. — [ACT DR6 extended models, JCAP 11(2025)063](https://iopscience.iop.org/article/10.1088/1475-7516/2025/11/063); [Duke Scholars record](https://scholars.duke.edu/publication/1705081)

**Amplitude and background parameters (ΛCDM, model-dependent)**
- Planck 2018: H0 = 67.4 ± 0.5 km/s/Mpc. — [Planck 2018 VI](https://arxiv.org/abs/1807.06209)
- SPT-3G D1 alone: H0 = 66.66 ± 0.60. SPT+ACT: 66.59 ± 0.46. CMB-SPA: H0 = 67.19 ± 0.38, which is ~6.4σ from SH0ES, and σ8 = 0.8137 ± 0.0037. — [SPT-3G D1, arXiv:2506.20707](https://arxiv.org/abs/2506.20707)

### Inferences
- The n_s "shift" is about 2σ and comes mostly from ACT's small-scale TT/TE/EE plus DESI BAO pulling the ΛCDM fit, not from a single unambiguous feature. Because CMB-SPA (with SPT) pulls n_s back to ≈0.968, Starobinsky and Higgs inflation should be described as "under mild pressure", not "ruled out". The n_s value also depends on the background model. If late-time dark energy is evolving (Section 3), the inferred n_s can shift, so inflation-model selection now depends partly on late-universe modelling.
- Since r is undetected, no inflation model has a "smoking gun". The live discriminant through 2030 is whether r ~ 0.003 (Starobinsky class) is detected or excluded.
- n_s ≠ 1 at ~10σ is the strongest established observational support for a quasi-de Sitter origin of perturbations. It is also reproduced by any mechanism with a slightly red tilt.

### Gaps
- Exact ACT DR6 extended-model values for r (P-ACT-LB-BK18), running, Ω_k and the P-ACT-LB N_eff: the primary PDFs were not fetchable. The figure "r < 0.038" is unverified; one secondary source says r < 0.035.
- Which SPT-3G D1 version gives 0.9679 vs 0.9684 is unclear.
- I found no reliable 2025–2026 update to the Planck f_NL limits. Large-scale-structure f_NL^local results (DESI, ~±10 range) were not retrieved.

---

## 2. Origin theories: what each fails to explain, distinguishing predictions, and the foundational problems (singularity, initial conditions, measure, trans-Planckian)

### Takeaway
Inflation is the only paradigm with confirmed quantitative predictions: a red tilt n_s ≈ 0.97, adiabatic, nearly Gaussian, phase-coherent acoustic peaks, and a super-horizon TE anticorrelation. Its unresolved problems are foundational: past-incompleteness (BGV), its own initial conditions, eternal inflation and the measure problem, the trans-Planckian issue, and an unexplained low-entropy start. Alternatives (ekpyrotic/cyclic, bounces, string gas, emergent) can reproduce n_s but mostly predict r ≈ 0, or a blue tensor tilt for string gas. A clean r detection at ~10⁻³–10⁻² would strongly disfavor ekpyrotic/cyclic models. Quantum-creation proposals (Hartle–Hawking, Vilenkin) are not yet sharply testable. Their Lorentzian path-integral formulation has an unresolved technical dispute about whether perturbations are stable. CMB anomalies are each ≈2–3σ with look-elsewhere issues. No origin theory has been confirmed by them.

### Cited Findings

**Inflation: established successes vs. open problems**
- Successes: Planck measured a red tilt, adiabaticity, Gaussianity (f_NL limits above) and flatness consistent with generic predictions. — [Planck 2018 X](https://arxiv.org/abs/1807.06211); [Planck 2018 IX](https://arxiv.org/abs/1905.05697)
- Critique (Ijjas, Steinhardt, Loeb 2013): the Planck-favored plateau potentials need more fine-tuned initial conditions than simple potentials. They suffer an "unlikeliness problem" and still lead to eternal inflation and the multiverse/measure problem. — [arXiv:1304.2785](https://arxiv.org/abs/1304.2785)
- Measure problem: eternal inflation produces infinitely many pocket universes, so probabilities depend on a regulator (proper-time, scale-factor, causal-patch cutoffs and others), and these give different answers. There are known pathologies (youngness paradox, Boltzmann brains). No consensus measure exists. — [Freivogel, "Making predictions in the multiverse", arXiv:1105.0244](https://arxiv.org/abs/1105.0244); [Guth, "Eternal inflation and its implications", hep-th/0702178](https://arxiv.org/abs/hep-th/0702178)

**Initial singularity: the Borde–Guth–Vilenkin theorem and its limits**
- BGV (2003): any spacetime whose average expansion rate along a past-directed geodesic is positive (H_avg > 0) is past geodesically incomplete. The theorem does not assume energy conditions, so inflation cannot be past-eternal. — [Borde, Guth, Vilenkin, gr-qc/0110012](https://arxiv.org/abs/gr-qc/0110012)
- Limits: BGV shows incompleteness, not a curvature singularity. The incomplete boundary could be a coordinate artefact or could be extendible. Examples are Aguirre–Gratton steady-state eternal inflation, which uses an arrow-of-time reversal across a boundary, and past-incomplete spacetimes that can be extended through a non-singular boundary. Classical BGV also does not apply to quantum-gravity regimes or to spacetimes with H_avg ≤ 0, such as bounces and emergent/static phases. — [Aguirre & Gratton, astro-ph/0111191](https://arxiv.org/abs/astro-ph/0111191); [Lesnefsky, Easson, Davies, "Past-completeness of inflationary spacetimes", arXiv:2207.00955](https://arxiv.org/abs/2207.00955); [Geshnizjani, Ling, Quintin, arXiv:2305.01676](https://arxiv.org/abs/2305.01676)
- Vilenkin and Mithani argue that emergent, cyclic and "eternal" alternatives each face their own past-incompleteness or instability, so the universe "probably had a beginning". — [Mithani & Vilenkin, "Did the universe have a beginning?", arXiv:1204.4658](https://arxiv.org/abs/1204.4658)

**Low-entropy / initial-conditions problem**
- Penrose's argument: the Weyl curvature at the Big Bang was extraordinarily low, so the initial state was highly special (Penrose's famous estimate is 1 in 10^(10^123)). Inflation does not explain this. Carroll & Chen and Carroll & Tam argue that under unitary evolution inflation cannot make the initial state more probable, because an inflating patch is itself a low-entropy state. — [Carroll & Chen, hep-th/0410270](https://arxiv.org/abs/hep-th/0410270); [Carroll & Tam, arXiv:1007.1417](https://arxiv.org/abs/1007.1417)

**Trans-Planckian problem**
- If inflation lasts much more than the minimum ~60 e-folds, today's CMB scales were smaller than the Planck length at the start of inflation. The predictions then rely on extrapolating QFT into an unknown regime. — [Martin & Brandenberger, hep-th/0005209](https://arxiv.org/abs/hep-th/0005209)
- The Trans-Planckian Censorship Conjecture (Bedroya & Vafa 2019) forbids sub-Planckian modes from ever crossing the horizon. Applied to inflation, it bounds the energy scale to ≲10⁹ GeV and r < 10⁻³⁰. Varying the sound speed in k-inflation gives r < 10⁻³³. Any detection of r would therefore falsify TCC + standard inflation. — [Bedroya & Vafa, arXiv:1909.11063](https://arxiv.org/abs/1909.11063); [Bedroya, Brandenberger, Loverde, Vafa, PRD 101, 103502 / arXiv:1909.11106](https://arxiv.org/pdf/1909.11106); [k-inflation, arXiv:1911.03736](https://arxiv.org/html/1911.03736)

**Ekpyrotic / cyclic (Khoury–Ovrut–Steinhardt–Turok 2001; Steinhardt–Turok; Ijjas–Steinhardt)**
- A slow contraction with w ≫ 1 smooths and flattens the universe without inflation and avoids eternal inflation and the multiverse. — [Khoury et al., hep-th/0103239](https://arxiv.org/abs/hep-th/0103239); [Lehners, "Ekpyrotic and cyclic cosmology" review, arXiv:0806.1245](https://arxiv.org/abs/0806.1245)
- Distinguishing predictions: negligible primordial tensor modes (r ≈ 0), so any detection of r ≳ 10⁻³ disfavors it. Entropic-mechanism versions generically predict local non-Gaussianity of order |f_NL^local| ~ few–tens and a specific sign/size relation. Planck's f_NL^local = −0.9 ± 5.1 already squeezes many such versions. — [Lehners & Steinhardt, arXiv:0712.3779](https://arxiv.org/abs/0712.3779); [Planck 2018 IX](https://arxiv.org/abs/1905.05697)
- Problems: the bounce itself (contraction to expansion) needs new physics or NEC violation. Non-singular bounce constructions exist but stability and UV completion are debated. — [Ijjas & Steinhardt, "Bouncing cosmology made simple", arXiv:1803.01961](https://arxiv.org/abs/1803.01961); [Brandenberger & Peter, "Bouncing cosmologies: progress and problems", arXiv:1603.05834](https://arxiv.org/abs/1603.05834)

**Other bounces (matter bounce, LQC bounce)**
- Generic problems: anisotropy (BKL) instability during contraction for w < 1, matter bounces that over-produce tensors (r too large) unless the sound speed is tuned, and ghost/gradient instabilities at NEC-violating bounces. — [Brandenberger & Peter, arXiv:1603.05834](https://arxiv.org/abs/1603.05834)

**String gas cosmology (Brandenberger–Vafa 1989)**
- A quasi-static Hagedorn phase of strings. Thermal string fluctuations generate nearly scale-invariant scalar perturbations. Distinguishing prediction: a slightly **blue** tensor tilt (n_t > 0), opposite to inflation's consistency relation n_t = −r/8. — [Brandenberger, Nayeri, Patil, Vafa, hep-th/0608121](https://arxiv.org/abs/hep-th/0608121); [Brandenberger, "String gas cosmology" review, arXiv:0808.0746](https://arxiv.org/abs/0808.0746)
- Weaknesses: no controlled dynamical description of the Hagedorn phase, and the exit and dilaton stabilization issues are still open. — [Brandenberger, arXiv:0808.0746](https://arxiv.org/abs/0808.0746)

**Emergent universe (Ellis–Maartens 2002)**
- A past-eternal Einstein-static (or simple-harmonic) state that then inflates. It escapes BGV because H_avg = 0 in the past. — [Ellis & Maartens, gr-qc/0211082](https://arxiv.org/abs/gr-qc/0211082)
- Problem: the static/oscillating seed is classically unstable or quantum-mechanically unstable to collapse by tunneling, so it cannot be past-eternal. — [Mithani & Vilenkin, arXiv:1110.4096](https://arxiv.org/abs/1110.4096); [Mithani & Vilenkin, arXiv:1204.4658](https://arxiv.org/abs/1204.4658)

**Hartle–Hawking no-boundary vs. Vilenkin tunneling; the Lorentzian path-integral debate**
- Vilenkin (1982) proposed "creation of a universe from nothing" by quantum tunneling. It favors high-energy initial states that are good for inflation, while Hartle–Hawking's Euclidean weighting e^{+S} favors low-energy and less inflation. The two proposals differ in the sign of the exponent. — [Vilenkin, Phys. Lett. B 117, 25 (1982)](https://doi.org/10.1016/0370-2693(82)90866-8); [Lehners review, arXiv:2303.08802](https://arxiv.org/abs/2303.08802)
- Feldbrugge, Lehners and Turok (FLT, 2017) defined the gravitational path integral as a Lorentzian integral over the lapse, evaluated with Picard–Lefschetz theory. In this formulation the no-boundary saddle gives Vilenkin-like weighting, and perturbations are *unsuppressed* (inverse Gaussian). They concluded there is "no smooth beginning for spacetime". — [FLT, "Lorentzian quantum cosmology", arXiv:1703.02076](https://arxiv.org/abs/1703.02076); [FLT, "No smooth beginning for spacetime", arXiv:1705.00192](https://arxiv.org/abs/1705.00192)
- Diaz Dorronsoro, Halliwell, Hartle, Hertog and Janssen (2017–2018) responded that choosing a different (complex/closed) contour gives a *real* no-boundary wave function with the standard Hartle–Hawking weighting and damped, stable perturbations. — [Diaz Dorronsoro et al., "Real no-boundary wave function in Lorentzian quantum cosmology", arXiv:1705.05340](https://arxiv.org/abs/1705.05340); [Diaz Dorronsoro et al., "Damped perturbations in the no-boundary state", arXiv:1804.01102](https://arxiv.org/abs/1804.01102)
- FLT's reply was that this contour is not a Lorentzian path integral and that the result is ambiguous ("No rescue for the no boundary proposal"). In "Inconsistencies of the New No-Boundary Proposal" they argue the problem lies in the no-boundary condition itself, not the Lorentzian method. — [FLT, arXiv:1708.05104](https://www.arxiv.org/pdf/1708.05104v1); [FLT, Edinburgh repository copy of arXiv:1805.01609](https://www.pure.ed.ac.uk/ws/files/172722939/1805.01609v2.pdf)
- Later developments: Di Tucci & Lehners proposed imposing initial momentum (Robin/Neumann) boundary conditions to get a consistent Lorentzian no-boundary state. Lehners' 2023 *Physics Reports* review summarizes the debate. Papers in 2026 continue the work, for example on the inner product of closed universes and the dimensional (in)dependence of Lorentzian quantum cosmology. — [Di Tucci & Lehners et al., arXiv:1911.06701](https://arxiv.org/pdf/1911.06701); [Lehners, "Review: The No-Boundary Proposal", arXiv:2303.08802](https://arxiv.org/abs/2303.08802); [arXiv:2611.03789](https://arxiv.org/pdf/2611.03789); [arXiv:2609.33452](https://arxiv.org/pdf/2609.33452)

**Penrose's Conformal Cyclic Cosmology (CCC)**
- CCC: the conformal infinity of one aeon becomes the Big Bang of the next. The claimed signatures are concentric low-variance circles (Gurzadyan & Penrose 2010) and "Hawking points" from black holes evaporating in a prior aeon (An, Meissner, Nurowski, Penrose 2018). — [Gurzadyan & Penrose, arXiv:1011.3706](https://arxiv.org/abs/1011.3706); [An et al., arXiv:1808.01740](https://arxiv.org/abs/1808.01740)
- Critique: Jow & Scott (JCAP 2020) found similar warm spots in Gaussian ΛCDM simulations and no significant evidence. DeAbreu et al. reached a similar conclusion. The earlier circle claims were also disputed in 2010–2011 by several groups. — [Jow & Scott, arXiv:1909.09672](https://arxiv.org/abs/1909.09672); [secondary summary](https://theoriesofanything.com/research/conformal-cyclic-cosmology-penrose-s-vision-of-eternal-recurrence)
- CCC also does not predict the measured red tilt n_s ≈ 0.97 from first principles (my inference; I found no source deriving n_s from CCC).

**CMB anomalies as discriminants**
- Known large-angle anomalies: lack of power at large angles / low-ℓ deficit (variance anomaly at p ~ 1%), parity asymmetry, quadrupole–octopole alignment, hemispherical power asymmetry (direction (l,b) ≈ (209°, −15°), ~3σ), and the Cold Spot (mean profile anomalous at ~1% level in Planck 2015). — [Planck 2015 XVI, arXiv:1506.07135](https://arxiv.org/pdf/1506.07135); [LiteBIRD inflation paper, arXiv:2202.02773](https://arxiv.org/pdf/2202.02773); [Schwarz et al., "CMB anomalies after Planck", arXiv:1510.07929](https://arxiv.org/pdf/1510.07929)
- A 2025 reanalysis (arXiv:2509.03720) concludes that individual features could be unlikely realizations of standard ΛCDM. After look-elsewhere (a posteriori) corrections, the significances drop. — [arXiv:2509.03720](https://arxiv.org/pdf/2509.03720); [Schwarz et al.](https://arxiv.org/pdf/1510.07929); [Planck 2015 XVI](https://arxiv.org/pdf/1506.07135)
- Relevance to origins: a low-ℓ power deficit could fit "just enough" inflation or pre-inflationary bounce/fast-roll/closed-universe scenarios. These remain suggestive only. Planck temperature data is cosmic-variance limited at low ℓ, so only new large-scale *polarization* data (LiteBIRD) can test them independently. — [LiteBIRD PTEP 2023](https://academic.oup.com/ptep/article/2023/4/042F01/6835420)

### Inferences
- Discriminating observables, ranked by realistic decisiveness in the 2030s:
  1. r. Detection at ≳0.003 favors plateau inflation and rules out standard ekpyrotic/cyclic models and TCC-compatible inflation. A null result at σ(r) ~ 10⁻³ squeezes Starobinsky-type models.
  2. Tensor tilt n_t. Blue would mean string gas; −r/8 would mean single-field inflation. This needs r to be detected first.
  3. f_NL^local ~ 1. Single-field inflation predicts ≈0, so detection would point to multi-field or ekpyrotic models. LSS surveys target σ(f_NL) ~ 1.
  4. Oscillatory or feature signals in P(k), from axion monodromy or "primordial standard clocks" that could separate expansion from contraction.
  5. Large-scale polarization anomalies.
- The BGV theorem, the low-entropy problem and the measure problem are not observationally decidable in any known way. They are theory-selection criteria.

### Gaps
- I did not retrieve 2025–2026 searches for oscillatory features or primordial-standard-clock tests using ACT/SPT data.
- I did not retrieve a direct Penrose response to Jow–Scott.
- I did not find a 2025–2026 consensus statement on the Lorentzian no-boundary debate. It appears unresolved.
- The Ijjas–Steinhardt vs. Guth–Kaiser–Linde–Nomura et al. "Pop goes the universe" exchange (Scientific American, 2017) was not retrieved, so I did not cite it.

---

## 3. Cosmological tensions (H0, S8) and DESI evolving dark energy; links to early-universe physics

### Takeaway
As of late 2026 the Hubble tension persists. Distance-ladder H0 ≈ 73.0–73.5 ± ~0.8–1.0 (SH0ES, Local Distance Network) compares with the CMB-ΛCDM value ≈67.2 ± 0.4 (CMB-SPA). That is ~6–7σ by some counts, but CCHP JWST TRGB/JAGB gives ≈68.8–70.4 with larger errors, so the ladder itself is contested. The S8 tension has largely dissolved (KiDS-Legacy 2025), though DES Y6 (2026) still shows ~2.3σ. DESI DR2 (March 2025) prefers evolving dark energy (w0 > −1, wa < 0) at 2.8–4.2σ depending on the supernova sample. The DES SN recalibration (DES-Dovekie, late 2025/2026) cut the strongest case to 3.2σ, and Bayesian analyses are weaker still. Early-dark-energy solutions to H0 are constrained by ACT DR6, which finds H0 ≈ 69–70 at most in such models.

### Cited Findings

**Hubble tension**
- SH0ES (Riess et al. 2022): H0 = 73.04 ± 1.04 km/s/Mpc, 5σ from Planck-ΛCDM. JWST Cepheid analyses give 73.49 ± 0.93. Combined HST+JWST Cepheid+TRGB gives 73.18 ± 0.88, ~6σ. — [Riess et al. 2022, arXiv:2112.04510](https://arxiv.org/abs/2112.04510); [Hubble tension decade review, arXiv:2606.20434](https://arxiv.org/html/2606.20434)
- Local Distance Network (H0DN, Casertano et al. 2026): H0 = 73.50 ± 0.81. That is 7.1σ from flat ΛCDM+CMB and 5.0σ from BBN+BAO. — [Decade review, arXiv:2606.20434](https://arxiv.org/pdf/2606.20434)
- CCHP (Freedman et al.): JWST TRGB H0 = 70.39 ± 1.22 (stat) ± 1.33 (sys) ± 0.70 (SN) (2024). JWST-only H0 = 68.81 ± 1.79 (stat) ± 1.32 (sys) (2025). — [Decade review](https://arxiv.org/html/2606.20434); [CCHP JAGB paper, arXiv:2408.03474](https://arxiv.org/pdf/2408.03474)
- Independent of the ladder: TDCOSMO 2026 strong-lensing time delays find ≥2.7σ tension with Planck. — [TDCOSMO 2026, arXiv:2610.14881](https://arxiv.org/pdf/2610.14881)
- CMB side: CMB-SPA H0 = 67.19 ± 0.38 (6.4σ from SH0ES). ACT DR6 P-ACT-LB ΛCDM gives ≈68.2 ± 0.4 **[value unverified]**. — [SPT-3G D1](https://arxiv.org/abs/2506.20707)

**Early-universe solutions to H0 (early dark energy and others)**
- Early dark energy (EDE; Poulin et al. 2019) shrinks the sound horizon by adding a transient energy component near matter–radiation equality. — [Poulin, Smith, Karwal, Kamionkowski, arXiv:1811.04083](https://arxiv.org/abs/1811.04083)
- ACT DR6 (2025): with EDE, primordial magnetic fields or modified recombination, H0 = 69.9 (+0.8/−1.5), 69.1 ± 0.5 or 69.6 ± 1.0 respectively, with DESI BAO. Using BOSS BAO instead lowers these by ~1–1.5. None reaches 73. — [ACT DR6 extended models, JCAP 11(2025)063](https://iopscience.iop.org/article/10.1088/1475-7516/2025/11/063)
- Extra radiation (ΔN_eff) is constrained: ACT N_eff = 2.60 (+0.21/−0.29), below the SM value. This removes room for dark-radiation solutions. — [ACT DR6 extended](https://iopscience.iop.org/article/10.1088/1475-7516/2025/11/063)
- Link to inflation: EDE-type fits raise the inferred n_s (often toward ≈0.98–1.0). ACT's higher n_s and H0 solutions are therefore entangled with inflation-model selection. — [arXiv:2604.26541](https://arxiv.org/pdf/2604.26541) (running, dark radiation and H0 with ACT DR6). The exact EDE n_s shift is from general literature knowledge **[unverified here]**.

**S8 tension**
- KiDS-Legacy (2025, A&A): S8 = 0.815 (+0.016/−0.021), "no evidence of significant tension" with Planck (N_σ = 0.77). This resolves an earlier ~2–3σ KiDS tension. — [KiDS-Legacy, A&A 2025](https://www.aanda.org/articles/aa/full_html/2025/11/aa54908-25/aa54908-25.html); [KiDS-Legacy consistency, A&A 2025](https://www.aanda.org/articles/aa/full_html/2025/10/aa54893-25/aa54893-25.html)
- DES Y6 cosmic shear (Feb 2026): S8 ≈ 0.798 (+0.014) with NLA, 0.803 with fixed m_ν. TATT gives ΔS8 = 2.3σ from CMB, the same as DES Y3. — [DES Y6, arXiv:2602.10065](https://arxiv.org/pdf/2602.10065)
- An earlier draft of KiDS-Legacy reportedly cited 2.9σ, which conflicts with the final "no tension" statement. The final A&A version should be preferred. — [ResearchGate copy](https://www.researchgate.net/publication/396361093_KiDS-Legacy_Cosmological_constraints_from_cosmic_shear_with_the_complete_Kilo-Degree_Survey)

**DESI evolving dark energy**
- DESI DR1 (April 2024) found a 2.5–3.9σ preference for w0waCDM depending on the SN sample. — [DESI DR1, arXiv:2404.03002](https://arxiv.org/abs/2404.03002)
- DESI DR2 BAO (released 19 March 2025; arXiv:2503.14738): w0waCDM is preferred over ΛCDM at 2.8σ (DESI+CMB+Pantheon+), 3.8σ (+Union3) and 4.2σ (+DESY5). DESI+CMB without SNe gives 3.1σ, with w0 = −0.42 ± 0.21 and wa = −1.75 ± 0.58. — [DESI DR2, alphaxiv abstract mirror](https://www.alphaxiv.org/abs/2503.14738); [Nature Astronomy 2025 analysis](https://www.nature.com/articles/s41550-025-02669-6); [arXiv:2505.24732](https://arxiv.org/html/2505.24732v2)
- Commonly quoted DR2 central values: DESI+CMB+DESY5 gives w0 = −0.752 ± 0.057, wa = −0.86 (+0.23/−0.20) **[unverified; the search showed −0.752 ± 0.057 in a table with unclear combination]**. Another follow-up paper reports w0 = −0.788 ± 0.049 (DESY5) and −0.720 (+0.070/−0.078) (Union3) with its own CMB choice. — [arXiv:2505.24732](https://arxiv.org/html/2505.24732v2)
- DES-Dovekie SN recalibration (Popovic et al., arXiv:2511.07517, Nov 2025; MNRAS 2026) improved photometric cross-calibration, used new white-dwarf standards, retrained SALT3 and fixed a colour-law bug. The DESY5 combination drops from 4.2σ to **3.2σ**, with w0 = −0.803 ± 0.054 and wa = −0.72 ± 0.21 (CMB+DESI DR2+DES-Dovekie). That is roughly 5:1 Bayesian odds. — [arXiv:2511.07517](https://arxiv.org/abs/2511.07517v2); [Popovic Dovekie PDF](https://public.websites.umich.edu/~huterer/Papers/DES-Y5/Popovic_Dovekie.pdf)
- Bayesian counterpoint: for DR2 BAO+Planck, ln B = −0.57 ± 0.26, which mildly favors ΛCDM (Ong, Yallup, Handley). Ó Colgáin et al. say the DR2 signal is driven by the LRG2 bin and is prior-sensitive. — [arXiv:2511.10631](https://arxiv.org/html/2511.10631v2); [arXiv:2504.04417](https://arxiv.org/html/2504.04417v4)
- Further reviews and analyses (Dec 2025 – Aug 2026): "Is Dark Energy Dynamical in the DESI Era? A Critical Review" (arXiv:2512.10585). "Robust evidence for dynamical dark energy in light of DESI DR2 and joint ACT, SPT, and Planck data" (arXiv:2511.22512). "Dark Energy After DESI DR2" (arXiv:2602.05368). A unified-tracer DR2 BAO analysis (arXiv:2608.27830). The community view in 2026 is "suggestive, ~3σ, not settled". — [arXiv:2512.10585](https://arxiv.org/pdf/2512.10585); [arXiv:2511.22512](https://arxiv.org/pdf/2511.22512); [arXiv:2602.05368](https://arxiv.org/html/2602.05368v1); [arXiv:2608.27830](https://arxiv.org/pdf/2608.27830)
- Neutrinos: DESI DR2+CMB in ΛCDM gives Σm_ν < 0.064 eV (95%), in tension with the oscillation minimum of 0.059 eV for the inverted ordering and close to the normal-ordering minimum. This is linked to the w0wa preference **[from recollection of the DESI DR2 paper; unverified here]**. — [DESI DR2](https://www.alphaxiv.org/abs/2503.14738)

### Inferences
- The three issues interact. (a) DESI's evolving-DE preference partly reflects resolving mild BAO–CMB–SN inconsistencies within ΛCDM. (b) Evolving late-time DE does *not* raise H0. The w0>−1 solutions tend to lower it, so DESI does not help with the Hubble tension. (c) Early-time fixes (EDE) are capped near H0 ≈ 70 by ACT DR6. Today no single early-universe modification resolves H0 within current CMB data.
- For origin theories: the measured n_s and the r limits that drive inflation-model selection are derived inside a cosmological model (ΛCDM or extensions). If ΛCDM is wrong at late times, as DESI hints, or at early times, as H0 hints, the inflationary inferences shift by ~1σ. That is the same size as the ACT–Planck n_s difference.

### Gaps
- I did not retrieve the DESI DR2 primary text (arxiv blocked). The w0/wa central values for the three SN combinations and the Σm_ν bound are partly from memory and should be checked.
- I found no DESI DR3 or 2026 full-shape cosmology result in searches.
- I did not retrieve the exact P-ACT-LB ΛCDM H0.

---

## 4. Upcoming experiments and what they could decide

### Takeaway
The US flagship ground CMB project CMB-S4 lost DOE/NSF support in July 2025 and is winding down. The Simons Observatory (fully online in late 2026) is the main successor but is less sensitive. LiteBIRD has slipped to a JFY2036 target with a relaxed goal of δr < 0.002. A decisive test of r ~ 10⁻³ (Starobinsky-class) is therefore pushed into the mid-2030s or later. LSS surveys (Euclid, Rubin LSST, DESI) target f_NL^local and dark-energy evolution. LISA (~2035) and PTAs probe primordial or early-universe GW backgrounds at other frequencies.

### Cited Findings
- **CMB-S4:** On 10 July 2025 DOE and NSF said they "can no longer support the CMB-S4 project". In May 2024 NSF had declined to advance it and barred new South Pole instruments. The project is in an orderly shutdown and is archiving its designs. Science magazine headline: "U.S. abandons hunt for signal of cosmic inflation". — [Science](https://www.science.org/content/article/u-s-abandons-hunt-signal-cosmic-inflation); [CMB-S4 site](https://cmb-s4.org/); [Scientific American](https://www.scientificamerican.com/article/cosmic-microwave-background-observatory-hits-south-pole-stumbling-block/)
- **Simons Observatory (Atacama, Chile):** The small-aperture telescopes began observing in late 2023 and exceed baseline sensitivity: NET 2.4 µK√s at 90 GHz and 3.2 µK√s at 150 GHz. The observatory was declared fully online around Oct–Nov 2026. Its data are "already competitive" with Planck maps, but B-mode sensitivity "will be a few years" away. A spokesperson said SO is "not as sensitive as the original CMB-S4 was planned to be, but we're covering all of the same science". The SO baseline goal is σ(r) ≈ 0.002–0.003 **[forecast number from the 2019 SO forecasts; not retrieved here]**. — [SO SAT commissioning, arXiv:2609.26938](https://arxiv.org/abs/2609.26938); [Simons Foundation news](https://www.simonsfoundation.org/news/now-fully-online-simons-observatory-begins-probe-of-universes-birth/); [phys.org, Nov 2026](https://phys.org/news/2026-11-fully-online-simons-observatory-milky.html); [Science](https://www.science.org/content/article/u-s-abandons-hunt-signal-cosmic-inflation)
- **LiteBIRD (JAXA-led satellite):** The original target was 2028–29, then JFY2032 (2024 paper). After the 2024 Mission Definition Review the mission went through "reformation", and the target launch is now **JFY2036 on H3**. The goal was relaxed from δr < 0.001 to δr < 0.002 (68% CL, total uncertainty). It is the only planned mission able to measure the reionization bump (ℓ < 10) and large-scale polarization anomalies. — [LiteBIRD SPIE 2026](https://ntrs.nasa.gov/api/citations/20260008581/downloads/SPIE2026Aizawa.pdf); [arXiv:2406.02724](https://arxiv.org/abs/2406.02724); [LiteBIRD overview after reformation](https://www.alphaxiv.org/abs/2607.25285)
- **BICEP/Keck (BICEP Array):** Continuing; no published r update beyond BK18 was found as of late 2026. — [LiteBIRD SPIE 2026](https://ntrs.nasa.gov/api/citations/20260008581/downloads/SPIE2026Aizawa.pdf)
- **Rubin Observatory LSST:** Per Wikipedia (a secondary source, needs verification), full survey operations began in July 2026 for a 10-year survey. — [Wikipedia: Vera C. Rubin Observatory](https://en.wikipedia.org/wiki/Vera_C._Rubin_Observatory)
- **LISA:** ESA adopted the mission in January 2024, with launch planned ~2035. It would probe stochastic GW backgrounds from first-order phase transitions, cosmic strings, or blue-tilted inflationary spectra at mHz frequencies. — [ESA LISA adoption](https://www.esa.int/Science_Exploration/Space_Science/Capturing_the_ripples_of_spacetime_LISA_gets_go-ahead)
- **Euclid:** Launched July 2023. The quick release Q1 was in March 2025. The DR1 date was not confirmed in my searches (see Gaps).
- **What each could decide (forecast-level, model-dependent):**
  - r: SO plus BICEP Array, then LiteBIRD (δr ≲ 0.002), would detect Starobinsky-class r ≈ 0.003–0.004 at ~2σ at best. A null result would disfavor the simplest plateau models whose r is fixed by N_*. — [LiteBIRD SPIE 2026](https://ntrs.nasa.gov/api/citations/20260008581/downloads/SPIE2026Aizawa.pdf)
  - n_s: SO/SPT-3G/ACT combined could settle 0.968 vs 0.974 (now ~2σ apart) and so decide whether Starobinsky/Higgs inflation is genuinely disfavored. (Inference from the numbers above.)
  - Dark energy: DESI's further data releases, Euclid, Rubin SNe and recalibrated SN compilations will test the 3–4σ w0wa signal.
  - f_NL^local: Euclid, SPHEREx (launched March 2025, designed for σ(f_NL) ~ 0.5) and DESI could reach σ ~ 1, which would discriminate single-field from multi-field and ekpyrotic models **[SPHEREx details from general knowledge; not retrieved]**.

### Inferences
- The CMB-S4 cancellation is the most consequential programmatic change for the origin question. Without it, the ~10⁻³ threshold for r, which separates "large-field-like" plateau inflation from very low-scale inflation and non-inflationary models, may not be reached before the late 2030s.
- If r is not detected at the ~10⁻³ level, inflation remains viable through very low-scale or small-field models, but it loses its most direct confirmation. That would strengthen the relative standing of TCC-compatible models and ekpyrotic/bounce models, which predict r ≈ 0.

### Gaps
- Euclid DR1 release status in 2026, SPHEREx first-results status and the current SO r forecast were not verified in this session.
- Rubin's survey start is supported only by a secondary source.
- I did not research PTA (NANOGrav/EPTA) GW-background interpretations as early-universe signals.
