# The Problem of Time and the Origin of the Arrow of Time in Fundamental Physics (status as of Dec 2026)

Method note for the report writer. arxiv.org could not be fetched from this session (DNS blocked). Claims about recent papers (2024–2026) come from search-engine abstracts and snippets of arXiv, JHEP, APS and Quanta pages. Equations and the standard results from older papers (1983–2023) come from the canonical papers, cited by their canonical arXiv or DOI links. Where I could not re-check the full text, the bullet says "(not re-verified this session)". Every item is tagged with a rigor level: **[THEOREM]**, **[DERIVED-IN-MODEL]**, **[CONJECTURE]** or **[PHILOSOPHICAL]**.

---

## Q1. What does each proposal derive mathematically, and what does it assume?

### Takeaway
No proposal derives time's direction from first principles alone. The operator-algebra results are genuine theorems: modular flow, KMS, Bisognano–Wichmann, Takesaki's crossed product. The relational and semiclassical constructions are derivations inside models: Page–Wootters/trinity with ideal non-interacting clocks, and WKB/Born–Oppenheimer. Every arrow-of-time proposal adds a boundary-condition or typicality postulate:
- the Past Hypothesis and the Weyl curvature hypothesis (WCH) are postulates;
- Barbour's Janus point replaces the low-entropy postulate with a dynamical theorem plus a typicality/interpretive claim;
- Carroll–Chen is a conjectural cosmological scenario.

### Cited Findings

**1. Wheeler–DeWitt equation and the "frozen formalism"**
- In canonical GR the Hamiltonian is a sum of constraints. Quantizing gives the momentum constraint (spatial diffeomorphism invariance of Ψ[h_ij, φ]) and the Wheeler–DeWitt (WDW) equation ĤΨ = 0.
  - Schematic form: [−16πGħ² G_ijkl δ²/(δh_ij δh_kl) − (√h/16πG)(R − 2Λ) + Ĥ_matter] Ψ[h_ij, φ] = 0, where G_ijkl is the DeWitt supermetric.
  - Ψ carries no external time parameter. Dirac observables commute with the constraints, so they are constants of motion (the "frozen formalism").
  - Status: formal **[DERIVED-IN-MODEL]**; operator ordering and regularization are unresolved.
  - Sources: [Isham, "Canonical quantum gravity and the problem of time", gr-qc/9210011](https://arxiv.org/abs/gr-qc/9210011); [Kiefer, "Semiclassical gravity and the problem of time", gr-qc/9405039](https://arxiv.org/pdf/gr-qc/9405039); [Anderson, *The Problem of Time*, Springer FTP 190 (2017)](https://link.springer.com/chapter/10.1007/978-3-319-58848-3_46).
- The DeWitt supermetric has Lorentzian signature (−,+,+,+,+,+). The conformal mode (scale factor a, or ln a) enters with the negative sign, so the WDW equation is hyperbolic. ln a acts as an "intrinsic time". This is the basis of Zeh's and Kiefer's arrow-of-time boundary condition (see item 7). [Kiefer gr-qc/9405039](https://arxiv.org/pdf/gr-qc/9405039); [Kiefer & Zeh, "Arrow of time in a recollapsing quantum universe", PRD 51, 4145 (1995), gr-qc/9402036](https://arxiv.org/abs/gr-qc/9402036) (not re-verified this session).
- Isham and Kuchař group the strategies into three families: (i) "tempus ante quantum", i.e. choose an internal time before quantizing; (ii) "tempus post quantum", i.e. time emerges after quantization (semiclassical/WKB, Page–Wootters); (iii) "tempus nihil est", i.e. timeless or relational. [Isham gr-qc/9210011](https://arxiv.org/abs/gr-qc/9210011).

**2. Page–Wootters (PW) mechanism**
- Assumptions: a global constraint on a clock ⊗ system Hilbert space, Ĉ|Ψ⟩⟩ = (Ĥ_C ⊗ 1 + 1 ⊗ Ĥ_S)|Ψ⟩⟩ = 0, with no clock–system interaction.
- Construction: clock states |t⟩_C = e^{−iĤ_C t/ħ}|0⟩_C. Conditional states are |ψ_S(t)⟩ = ⟨t|_C |Ψ⟩⟩.
- Result: these satisfy iħ ∂_t |ψ_S(t)⟩ = Ĥ_S |ψ_S(t)⟩. Time evolution is just correlation (entanglement) between clock and system in a globally static state.
- Status: **[DERIVED-IN-MODEL]**.
- Sources: [Page & Wootters, PRD 27, 2885 (1983)](https://doi.org/10.1103/PhysRevD.27.2885); [Giovannetti, Lloyd, Maccone, "Quantum time", PRD 92, 045033 (2015), arXiv:1504.04215](https://arxiv.org/abs/1504.04215) (not re-verified this session).
- Kuchař (1992) raised three objections:
  - (a) conditioning on a clock reading takes the state out of the physical (constraint-satisfying) Hilbert space;
  - (b) two-time conditional probabilities give wrong propagators;
  - (c) relativistic models give wrong localization probabilities.
  - [Kuchař, "Time and interpretations of quantum gravity" (1992), reprinted IJMPD 20, 3 (2011)](https://doi.org/10.1142/S0218271811019347).
- Giovannetti–Lloyd–Maccone (2015) answered (b) by modelling measurements with ancilla memories. [arXiv:1504.04215](https://arxiv.org/abs/1504.04215).

**3. Höhn–Smith–Lock "trinity" (2019–2021)**
- Result: three formalisms are the same theory written in different "pictures", provided the clock is well behaved (ideal) and does not couple to the system:
  - (i) relational Dirac observables in the clock-neutral physical Hilbert space;
  - (ii) the PW conditional-state picture, which is a relational Schrödinger picture;
  - (iii) relational Heisenberg picture from quantum symmetry reduction.
- The equivalence is given by explicit unitary reduction maps.
- Conditional probabilities computed via relational Dirac observables give the correct two-time transition probabilities. This answers Kuchař's objection (b).
- Status: **[THEOREM within the stated assumptions]**.
- Sources: [Höhn, Smith, Lock, PRD 104, 066001 (2021), arXiv:1912.00033](https://arxiv.org/pdf/1912.00033); [OIST repository copy](https://oist.repo.nii.ac.jp/record/2250/files/Hohn-2021-Trinity%20of%20relational%20quantum%20dynami.pdf).
- Relativistic extension: the equivalence holds for constraints with clock Hamiltonians quadratic in momentum. The paper also addresses Kuchař's localization objection (c). [Höhn, Smith, Lock, "Equivalence of approaches to relational quantum dynamics in relativistic settings", Front. Phys. 9, 587083 (2021), arXiv:2007.00580](https://arxiv.org/pdf/2007.00580).
- Further theory work (2025–2026):
  - two consistent PW treatments of sequential measurement events relative to temporal quantum reference frames (QRFs) [Quantum 9, 1616 (2025)](https://quantum-journal.org/papers/q-2025-01-30-1616/);
  - PW with gravitationally interacting, quasi-ideal finite-dimensional clocks ([Universe 2025, USP repository](https://repositorio.usp.br/bitstreams/ab7286e4-2eaf-4708-8372-331dcbd9d7e5));
  - emergent gravitational time dilation from coupling to a global quantum clock ([arXiv:2304.01263](https://arxiv.org/pdf/2304.01263));
  - PW applied to singularity resolution in quantum cosmology ([arXiv:2605.06093](https://arxiv.org/pdf/2605.06093));
  - time delocalization and causality across temporal QRFs ([arXiv:2603.08845](https://www.alphaxiv.org/abs/2603.08845)).
  - Status: all **[DERIVED-IN-MODEL]**.
- Quantum reference frames (QRFs): frame changes are unitaries between "perspectives" obtained by reducing a perspective-neutral constraint-satisfying state.
  - [Giacomini, Castro-Ruiz, Brukner, Nat. Commun. 10, 494 (2019), arXiv:1712.07207](https://arxiv.org/abs/1712.07207)
  - [Vanrietvelde, Höhn, Giacomini, Castro-Ruiz, Quantum 4, 225 (2020), arXiv:1809.00556](https://arxiv.org/abs/1809.00556)
  - Spacetime QRFs and superpositions of proper times: [arXiv:2101.11628](https://arxiv.org/pdf/2101.11628)
  - Status: **[DERIVED-IN-MODEL]**; first two items not re-verified this session.

**4. Thermal time hypothesis (Connes–Rovelli 1994)**
- Mathematics (Tomita–Takesaki) **[THEOREM]**:
  - Take a von Neumann algebra 𝒜 with a cyclic and separating vector Ω (a faithful normal state ω).
  - Define S aΩ = a*Ω and take its polar decomposition S = J Δ^{1/2}.
  - Then Δ^{is} 𝒜 Δ^{−is} = 𝒜, and σ_s(a) = Δ^{is} a Δ^{−is} is the modular automorphism group.
  - ω is KMS with respect to σ at inverse temperature β = 1 (or −1, depending on sign convention): ω(a σ_{−i}(b)) = ω(b a).
  - The modular Hamiltonian is K = −ln Δ. For type I factors, ρ = e^{−K}/Z.
  - Connes' cocycle theorem: σ is state-independent up to inner automorphisms. So the outer class of σ is intrinsic to 𝒜 ("a von Neumann algebra has its own time flow").
- Hypothesis **[CONJECTURE/PHILOSOPHICAL]**: in a generally covariant quantum theory, physical time is the modular flow of the state.
  - For a Gibbs state ρ ∝ e^{−βH}, σ_s is Hamiltonian evolution rescaled: the "thermal time" s is related to physical time by t = βħ s.
  - So "temperature is the ratio between thermal time and physical time".
  - Source: [Connes & Rovelli, CQG 11, 2899 (1994), gr-qc/9406019](https://arxiv.org/abs/gr-qc/9406019) (not re-verified this session).
- Secondary summary: "the physical time is given by the modular group σ_t of ω when the system is in state ω". Equilibrium means the modular flow coincides with a time-translation group. [Paetz, Göttingen diploma thesis analyzing thermal time](https://www.theorie.physik.uni-goettingen.de/forschung2/qft/theses/dipl/Paetz.pdf).
- Cosmological claim: Rovelli argued that in a radiation-filled FRW universe the thermal time of the CMB thermal state coincides with FRW cosmic time. [Paetz thesis](https://www.theorie.physik.uni-goettingen.de/forschung2/qft/theses/dipl/Paetz.pdf); [epistemic-analysis paper arXiv:2203.07909](https://arxiv.org/pdf/2203.07909).
  - This is **[DERIVED-IN-MODEL]** for a KMS state on the free-radiation algebra, not for a general cosmological state.
- Link to Unruh / Bisognano–Wichmann **[THEOREM]**:
  - For a Rindler wedge W and the Minkowski vacuum, Δ^{is} = U(Λ_W(−2πs)), a Lorentz boost of rapidity −2πs. J is CPT composed with a rotation.
  - So the modular flow is the boost. Along a uniformly accelerated worldline with acceleration a, proper time is τ = (2π/a)s.
  - Hence the vacuum is KMS at the Unruh temperature T = ħa/(2πck_B).
  - Source: [Bisognano & Wichmann, J. Math. Phys. 16, 985 (1975)](https://doi.org/10.1063/1.522605) (not re-verified this session).
- Extensions:
  - Martinetti–Rovelli "diamond temperature" for bounded (double-cone) observers: [gr-qc/0212074](https://arxiv.org/abs/gr-qc/0212074).
  - Rovelli–Smerlak re-derive the Tolman–Ehrenfest relation T√g_00 = const from thermal time: [arXiv:1005.2985](https://arxiv.org/abs/1005.2985).
  - Both not re-verified this session.

**5. Barbour shape dynamics and the "Janus point"**
- Setting: Newtonian N-body problem with energy E ≥ 0 and angular momentum L = 0 (the "universe" case).
- Theorems (Lagrange–Jacobi) **[THEOREM]**:
  - The center-of-mass moment of inertia I_cm satisfies Ï_cm = 4E − 2V_New. With V_New < 0, Ï_cm > 0, so I_cm is concave up and has a unique minimum.
  - The dilatational momentum D = Σ r_a·p_a satisfies Ḋ = 2E − V_New > 0, so D is strictly monotonic.
  - Every solution therefore has a unique "Janus point" J, where I_cm is minimal and D = 0.
- Barbour, Koslowski and Mercati define a scale-invariant "complexity" C_S = ℓ_rms/ℓ_mhl ∝ −V_New √I_cm (the shape potential).
  - C_S is minimal near J. With fluctuations, it grows between rising bounds in both directions away from J. Clustering into subsystems produces records.
  - So two arrows point away from J ("like the Roman god"). J serves as the common past of both.
  - Status: **[DERIVED-IN-MODEL]**, from numerics and asymptotic analysis.
  - Identifying this as *the* arrow of time is **[PHILOSOPHICAL]**.
  - Sources: [BKM, "Identification of a gravitational arrow of time", PRL 113, 181101 (2014), arXiv:1409.0917](https://web3.arxiv.org/pdf/1409.0917); [BKM, "A gravitational origin of the arrows of time", arXiv:1310.5167](https://ar5iv.labs.arxiv.org/html/1310.5167).
- BKM stress that the Janus point is not a special condition: "whatever the initial conditions of a numerical solution, it must have a unique Janus point somewhere". [Zeh's critique, which quotes BKM](https://www.thp.uni-koeln.de/gravitation/zeh/JanusPoint.pdf).
- Zeh counters that J is effectively a "middle condition" equivalent to the known entropy minimum, so it is not a free lunch. [Zeh, "The Janus point"](https://www.thp.uni-koeln.de/gravitation/zeh/JanusPoint.pdf).
- Lazarovici & Reichert give a Janus-type account of "arrow(s) of time without a past hypothesis". They distinguish the complexity arrow from the Boltzmann-entropy arrow. [arXiv:1809.04646](https://arxiv.org/pdf/1809.04646).
- 2026 preprint: J is fixed by the minimum of the overall scale and is generically not a critical point of the shape potential. Extra relational observables may be needed to quantify structure. [arXiv:2607.27526](https://arxiv.org/pdf/2607.27526).

**6. Past Hypothesis (PH), Penrose WCH, and gravitational entropy**
- The general question is how time-asymmetric thermodynamics can arise from (nearly) time-symmetric laws. [SEP, "Thermodynamic Asymmetry in Time"](https://plato.stanford.edu/entries/time-thermo/).
- PH (Albert, *Time and Chance*, 2000; Carroll, *From Eternity to Here*, 2010) **[PHILOSOPHICAL/postulate]**:
  - Postulate a very low-entropy initial macrostate, together with a uniform (Liouville) "statistical postulate" over its microstates.
  - Add time-symmetric dynamics. This is Loewer's "Mentaculus".
  - Nothing is derived about *why* the initial state is low-entropy.
  - (Books; not linked online. The SEP entry above is the survey source.)
- Penrose's WCH **[CONJECTURE]**: the Weyl tensor C_abcd → 0 at past (initial) singularities but not at future ones (black holes, big crunch).
  - Penrose estimates the specialness of the initial state as ~1 part in 10^{10^{123}}. This is the phase-space volume ratio against a black-hole-dominated universe with S ~ 10^{123}.
  - Penrose 1979, "Singularities and time-asymmetry"; *The Emperor's New Mind* (1989). Not re-verified online this session.
  - Recent treatment of the WCH with quantum backreaction at singularities and bounces: [arXiv:2110.01104](https://arxiv.org/pdf/2110.01104).
- Clifton–Ellis–Tavakol (CET 2013) gravitational entropy **[DERIVED-IN-MODEL / proposal]**:
  - Take the unique "square root" t_ab of the Bel–Robinson tensor, T_abcd = t_(ab t_cd).
  - Treat t_ab as an effective energy-momentum tensor of the free gravitational field, giving ρ_grav ∝ |Weyl|.
  - Define s_grav through a Gibbs-like relation T_grav ds_grav = d(ρ_grav v) + p_grav dv.
  - Properties:
    - it vanishes iff Weyl = 0, so it is zero for FLRW and Minkowski (consistent with the WCH);
    - it grows as structure forms;
    - it reproduces Bekenstein–Hawking entropy for stationary black holes.
  - Limits: only valid in GR, and unique only for Petrov type D and N.
  - Sources: [arXiv:1303.5612](https://pdf.arxiv.org/pdf/1303.5612); applications in [arXiv:1912.01414](https://arxiv.org/pdf/1912.01414) and [arXiv:2509.25007](https://arxiv.org/pdf/2509.25007); Petrov type I extension 2026 [arXiv:2605.20611](https://arxiv.org/pdf/2605.20611); review [arXiv:2306.04172](https://arxiv.org/pdf/2306.04172).

**7. Semiclassical emergence of time from WDW (Banks 1985; Kiefer–Singh 1991)**
- Assumptions:
  - a Born–Oppenheimer split, with gravity "heavy" (because m_P is large) and matter "light";
  - a WKB ansatz Ψ = exp[i(m_P² S_0 + S_1 + m_P^{−2} S_2 + …)], with m_P² = 1/(32πG) in Kiefer–Singh conventions;
  - restriction to one WKB branch, justified by decoherence.
- Results order by order **[DERIVED-IN-MODEL]**:
  - O(m_P²): S_0 obeys the Einstein–Hamilton–Jacobi equation, i.e. the classical Einstein equations.
  - O(m_P⁰): define WKB time by ∂/∂t ≡ G_ijkl (δS_0/δh_kl) δ/δh_ij, i.e. derivative along the classical trajectory. Write ψ = D[h]e^{iS_1}. The matter wavefunctional then obeys the functional Schrödinger equation iħ ∂ψ/∂t = Ĥ_m ψ.
  - O(m_P^{−2}): quantum-gravitational correction terms of order Ĥ_m²/m_P² (some non-unitary, depending on scheme).
- Sources:
  - [Banks, Nucl. Phys. B249, 332 (1985)](https://doi.org/10.1016/0550-3213(85)90020-3)
  - [Kiefer & Singh, PRD 44, 1067 (1991)](https://doi.org/10.1103/PhysRevD.44.1067)
  - Born–Oppenheimer framing (gravity = "nuclei", matter = "electrons") and the remark that WKB time "cannot be defined globally": [Kiefer gr-qc/9405039](https://arxiv.org/pdf/gr-qc/9405039)
  - [Edward Anderson, gr-qc/0611007](https://arxiv.org/pdf/gr-qc/0611007) [RETRACTED: original attribution to Kiefer was incorrect, 2026-12-07, see ERRATA E-13]
  - [review arXiv:2307.12102](https://arxiv.org/pdf/2307.12102)
- History: the idea is in DeWitt (1967) and was developed canonically by Banks (1985). [Chua & Callender, "No time for time from no-time", arXiv:2303.14854](https://arxiv.org/pdf/2303.14854).
- Arrow from WDW (Zeh; Kiefer–Zeh) **[CONJECTURE]**:
  - Impose a "simple", unentangled boundary condition on Ψ as a → 0 (small intrinsic time).
  - Entanglement and decoherence, and hence entropy, then grow with a. The arrow follows the expansion of the universe, not a time parameter.
  - In recollapsing models there is no classical turning point at the quantum level.
  - [gr-qc/9402036](https://arxiv.org/abs/gr-qc/9402036); not re-verified this session.

**8. Carroll–Chen spontaneous inflation and Boltzmann brains**
- Carroll–Chen (2004) assume the stationary measure on the universe's phase space is unbounded, so entropy can always increase.
  - De Sitter (dS) vacuum fluctuations occasionally nucleate baby universes that inflate.
  - The resulting multiverse is statistically time-symmetric. Arrows point away from low-entropy nucleation events in both directions.
  - Status: **[CONJECTURE]**. It depends on poorly understood quantum-gravitational tunnelling of the Farhi–Guth–Guven type.
  - Carroll and Chen are "skeptical that any theory of fluctuations around equilibrium would be able to resolve" the Boltzmann-brain problem.
  - Source: [hep-th/0410270](https://arxiv.org/abs/hep-th/0410270).
- Aguirre–Carroll–Johnson on how evolution to lower-entropy states can occur: [arXiv:1108.0417](https://ar5iv.arxiv.org/html/1108.0417).
- Note: the Boltzmann-brain problem is serious for a stable positive-energy true vacuum, and scenarios survive if the low-energy vacuum decays fast enough (standard literature; [RETRACTED: `arXiv:1305.3836` was misattributed here — Vilenkin `1305.3836` analyzes two-arrow bounce cosmologies and singularity/compactness theorems, not Boltzmann brains or vacuum decay, 2026-12-07]).
- Boltzmann brains **[CONJECTURE/PHILOSOPHICAL]**:
  - With Λ > 0 and a finite-dimensional dS Hilbert space (dim ~ e^{S_dS}, S_dS ~ 10^{122}), Poincaré recurrences and thermal fluctuations make freak observers dominate ([Dyson, Kleban, Susskind, hep-th/0208013](https://arxiv.org/abs/hep-th/0208013)); Albrecht & Sorbo analyze this freak-observer / inflation-likelihood problem and present an alternative semiclassical calculation in which inflation is exponentially favored ([Albrecht & Sorbo, hep-th/0405270](https://arxiv.org/abs/hep-th/0405270)).
  - Carroll argues such theories are "cognitively unstable" (self-undermining): [arXiv:1702.00850](https://arxiv.org/abs/1702.00850).
  - Boddy–Carroll–Pollack argue that in the Everett picture the stationary Bunch–Davies vacuum has no dynamical fluctuations and escapes Boltzmann brains *when embedded in a larger theory with an infinite-dimensional Hilbert space*, while noting that a closed finite-dimensional dS patch still has Poincaré recurrences and Boltzmann fluctuations: [arXiv:1405.0298](https://arxiv.org/abs/1405.0298).
  - These four sources were not re-verified this session.

**9. Time from entanglement and decoherence**
- PW time is literally clock–system entanglement (item 2). Kiefer–Zeh tie the thermodynamic and quantum arrows to the growth of entanglement between the scale factor and the other degrees of freedom (item 7).

### Inferences
- A common structure links the relational and algebraic strands. Each one (a) imposes a constraint H_total = H_sys + H_clock ≈ 0 and (b) dresses observables to a physical clock. PW/trinity does this in finite-dimensional or quantum-mechanical models. The crossed-product algebras of Q3 do it for QFT plus gravity.
- The arrow-of-time proposals all move the asymmetry into one of three places:
  - a boundary condition (PH, WCH, Kiefer–Zeh simple Ψ at a → 0);
  - a dynamical extremum that exists for *every* solution (Janus point);
  - a statistical-mechanical multiverse (Carroll–Chen).
- None explains the asymmetry without one of these inputs.

### Gaps
- I could not fetch the Connes–Rovelli, Witten or Banks full texts, so the sign and ħ conventions (t = βħs) follow the standard literature from memory.
- I found no online source quantifying Penrose's 10^{10^{123}}; it comes from his books.

---

## Q2. Open problems: clock ambiguity, multiple choice, modular flow vs. cosmic time, low initial gravitational entropy

### Takeaway
The trinity and QRF work have largely tamed the technical objections to relational time. Five foundational problems remain open:
- which clock (clock ambiguity / multiple choice);
- non-ideal and interacting clocks;
- the global time problem;
- why the actual cosmological state's modular flow should match cosmic time when that state is out of equilibrium;
- why the initial state had vanishing Weyl curvature and low gravitational entropy.

### Cited Findings
- **Multiple-choice problem** (Kuchař): different choices of internal time can give unitarily inequivalent quantum theories.
  - **Global time problem**: generic GR has no globally monotonic clock function.
  - [Kuchař 1992/2011](https://doi.org/10.1142/S0218271811019347); [Isham gr-qc/9210011](https://arxiv.org/abs/gr-qc/9210011); [Anderson 2017](https://link.springer.com/chapter/10.1007/978-3-319-58848-3_46) (Anderson splits the problem into ~8 facets).
  - The trinity defuses this partly: changes between clock perspectives are unitary *within* the perspective-neutral framework for non-interacting (including non-ideal, covariant-POVM) clocks. [Höhn–Smith–Lock arXiv:1912.00033](https://arxiv.org/pdf/1912.00033).
- **Clock ambiguity** (Albrecht–Iglesias 2008): for a timeless |Ψ⟩⟩, different factorizations into clock ⊗ system can produce different effective Hamiltonians, i.e. different "laws". [arXiv:0708.2743](https://arxiv.org/abs/0708.2743) (not re-verified this session).
- **Non-ideal clocks**: interacting or bounded-spectrum clocks give time-nonlocal effective Schrödinger equations. [Smith & Ahmadi, "Quantizing time", Quantum 3, 160 (2019), arXiv:1712.00081](https://arxiv.org/abs/1712.00081) (not re-verified).
  - Gravitationally interacting quasi-ideal clocks in PW: [Universe 2025](https://repositorio.usp.br/bitstreams/ab7286e4-2eaf-4708-8372-331dcbd9d7e5).
- **Circularity of WKB time**:
  - Chua & Callender argue the semiclassical program either applies the Born–Oppenheimer and WKB approximations unjustifiably to timeless solutions, or "succeeds only on pains of circularity". [arXiv:2303.14854](https://arxiv.org/pdf/2303.14854)
  - The Born–Oppenheimer split for gravity is justified by differing dynamical timescales, not mass ratios. [arXiv:2307.12102](https://arxiv.org/pdf/2307.12102)
  - WKB time is not globally defined. [Kiefer gr-qc/9405039](https://arxiv.org/pdf/gr-qc/9405039)
- **Thermal time vs. cosmic time**:
  - The hypothesis is tied to equilibrium (KMS) states, but local observers mostly experience non-equilibrium flow. [arXiv:2203.07909](https://arxiv.org/pdf/2203.07909)
  - Swanson raises objections about coincidence with proper time outside equilibrium. [Swanson, "Can quantum thermodynamics save time?"](https://files.core.ac.uk/download/pdf/295732429.pdf)
  - Chua critiques the identification of modular flow with time. [arXiv:2407.18948](https://arxiv.org/pdf/2407.18948)
  - The FRW agreement has only been shown for a radiation KMS state. [Paetz thesis](https://www.theorie.physik.uni-goettingen.de/forschung2/qft/theses/dipl/Paetz.pdf)
  - "Entropy as a clock" (2025) generalizes modular-flow time: [Int. J. Theor. Phys. (2025)](https://link.springer.com/article/10.1007/s10773-025-06212-1).
- **Low initial gravitational entropy**:
  - CET entropy is zero for FLRW and increases with structure. It can *describe* but not *explain* the WCH, and it is unique only for Petrov D/N. [arXiv:1303.5612](https://pdf.arxiv.org/pdf/1303.5612)
  - Zeh: the Janus point is equivalent to an entropy minimum, so it does not remove the need for a special condition. [Zeh](https://www.thp.uni-koeln.de/gravitation/zeh/JanusPoint.pdf)
  - BKM claim it is generic. [arXiv:1409.0917](https://web3.arxiv.org/pdf/1409.0917)
- **Boltzmann brains** remain a live constraint on any Λ > 0 cosmology with long-lived vacua. [Dyson–Kleban–Susskind hep-th/0208013](https://arxiv.org/abs/hep-th/0208013); [Carroll–Chen hep-th/0410270](https://arxiv.org/abs/hep-th/0410270)
- **Observer dependence of entropy** (new, see Q3): the gravitational entropy defined by crossed products depends on which observer/QRF is used. [De Vuyst, Eccles, Höhn and Kirklin, arXiv:2405.00114](https://arxiv.org/pdf/2405.00114)
- **Closed-universe triviality**: gravitational path-integral and quantum-extremal-surface arguments suggest the Hilbert space of a closed universe is one-dimensional. Harlow–Usatyuk–Zhao propose that an observer inside nonetheless experiences an effective Hilbert space of dimension ≈ e^{S_Ob}. [arXiv:2501.02359](https://arxiv.org/html/2501.02359v2); [JHEP 02 (2026) 108](https://link.springer.com/article/10.1007/JHEP02(2026)108); [Quanta coverage, Nov 2025](https://www.quantamagazine.org/cosmic-paradox-reveals-the-awful-consequence-of-an-observer-free-universe-20251119/)
  - Quanta notes the framework's limitation regarding the "anti-de Sitter" setting.

### Inferences
- The "frozen formalism" is now mostly seen as an interpretational problem solved relationally. The *physics* problem has moved to three places:
  - which observer or clock subsystem exists;
  - the clock's energy spectrum (bounded below or not);
  - the state's modular structure.
- The modular-flow vs. cosmic-time problem is partly answered in de Sitter. There the static-patch modular flow of the Bunch–Davies state *is* the observer's time translation, at β_dS = 2πℓ_dS (CLPW, Q3). That realizes Connes–Rovelli in a model. There is no analogous result for a generic out-of-equilibrium FRW state with structure.
- The low-gravitational-entropy problem is untouched by the algebraic developments. Type II_1 algebras supply a *maximum*-entropy state (empty dS), which is the opposite end of the arrow. Why our universe started far from it remains a boundary-condition question.

### Gaps
- No consensus solution to the multiple-choice or clock-ambiguity problems in full quantum gravity. I found no 2025–26 paper claiming one.
- No derivation of the WCH from a dynamical principle was found. CCC and shape-dynamics continuations exist but are not derivations in the strict sense.

---

## Q3. 2020–2026: von Neumann algebra types, crossed products, and the observer's clock (in depth)

### Takeaway
A rigorous operator-algebraic result has emerged. The theorems are Takesaki's: the crossed product of a type III_1 algebra by its modular group is type II_∞, and a projection to bounded-below clock energy gives II_1. The physical identification is **[DERIVED-IN-MODEL]**: perturbative G_N → 0, semiclassical states. In outline:
- QFT subregion algebras are type III_1: no trace, no density matrices, divergent entanglement entropy.
- Imposing the gravitational constraint relative to an observer's clock (an algebra "dressed" to a worldline or QRF) turns the algebra into a crossed product by the modular flow, which is type II.
- Type II algebras have a trace, so density matrices and von Neumann entropy are defined up to a state-independent constant. For semiclassical states this entropy equals S_gen = A/4G_N + S_out.

So an observer's clock is what makes gravitational entropy well defined, and the clock's modular flow is the time flow. This is a concrete realization of the thermal time hypothesis plus Page–Wootters relationalism. Since 2024, work has emphasised observer/QRF dependence, intrinsic clocks (inflaton, evaporating black hole), a generalized second law (GSL) derived algebraically, and the closed-universe "one-state" puzzle.

### Cited Findings

**Background: the type classification**
- Type I has pure states and density matrices. Type II has a trace but no pure states, and entropy is defined only up to an additive constant. II_1 has tr 1 finite, so a maximal-entropy state exists; II_∞ does not. Type III has no trace.
- Local QFT algebras are type III_1, which is why entanglement entropy is UV-divergent.
- CLPW summarize: "the fact that gravity converts the algebra of observables from being of Type III to being of Type II gives an abstract explanation of why the entropy of a region of spacetime is better-defined in the presence of gravity."
- Source: [CLPW arXiv:2206.10780](https://arxiv.org/abs/2206.10780v3); [JHEP 02 (2023) 082](https://link.springer.com/10.1007/JHEP02(2023)082).

**Leutheusser–Liu (2021)**
- At N = ∞ the algebra of single-trace operators in the thermofield double, above the Hawking–Page temperature, is an emergent type III_1 algebra.
- [arXiv:2110.05497](https://arxiv.org/abs/2110.05497); [arXiv:2112.12156](https://arxiv.org/abs/2112.12156) (not re-verified this session).

**Witten, "Gravity and the crossed product" (2021–22)**
- Construction: include the 1/N fluctuation of the boundary Hamiltonian, Û = (H − ⟨H⟩)/N. Because H_R − H_L = modular Hamiltonian, the algebra becomes the crossed product 𝒜 ⋊_σ ℝ of the type III_1 algebra by its modular group, which is type II_∞.
- Generators on ℋ ⊗ L²(ℝ): a ⊗ 1 for a ∈ 𝒜, and ĥ_Ψ + x̂, where ĥ_Ψ = −ln Δ_Ψ and x̂ is the added "clock-energy" variable.
- Trace, schematically: tr â = ∫ dx e^{x} ⟨Ψ| â(x) |Ψ⟩.
- The fact that the crossed product of III_1 by its modular group is II_∞ is Takesaki's theorem **[THEOREM]**.
- [arXiv:2112.12828](https://arxiv.org/abs/2112.12828) (not re-verified this session).

**CLPW 2022: de Sitter static patch with an observer**
- Setup: operators are dressed to an observer's worldline. Because dS is closed, the boost generator H is a constraint and must be imposed together with the observer's Hamiltonian, H + H_obs ≈ 0.
- Taking H_obs = q ≥ 0 (energy bounded below) projects the crossed product to a **type II_1** factor.
- The maximum-entropy state is empty dS: the Bunch–Davies state with a thermal observer energy distribution ∝ e^{−β_dS q}.
- For semiclassical states, S_alg = S_gen + const. The constant is unavoidable because II_1 entropy needs renormalization.
- This is the precise sense in which "the observer's clock makes entropy well-defined".
- [arXiv:2206.10780](https://arxiv.org/abs/2206.10780v3); [Princeton listing](https://collaborate.princeton.edu/en/publications/an-algebra-of-observables-for-de-sitter-space/)

**Chandrasekaran–Penington–Witten 2022: black holes**
- For black holes the von Neumann entropy of the crossed-product (type II_∞) algebra equals S_gen = ⟨A⟩/4G_N + S_out up to a constant.
- They prove the GSL from monotonicity of relative entropy.
- [arXiv:2209.10454](https://arxiv.org/abs/2209.10454) (not re-verified this session).

**Jensen–Sorce–Speranza 2023: general subregions**
- Setting: Einstein gravity plus matter as G_N → 0.
- For spatially compact regions they introduce a model of an observer living in the region. For regions reaching an asymptotic boundary, the ADM Hamiltonian acts as the observer.
- The algebra is a type II factor (II_1 for compact regions, so an entropy-maximizing state exists). Its entropy is UV-finite and equals S_gen up to a state-independent constant.
- They connect this to Jacobson's entanglement-equilibrium hypothesis.
- Caveat: the construction relies on "well-motivated but conjectural" states whose modular flow is geometric at an instant.
- [arXiv:2306.01837](https://arxiv.org/abs/2306.01837); [MIT DSpace](https://dspace.mit.edu/handle/1721.1/153209); [JHEP 12 (2023) 020](https://link.springer.com/10.1007/JHEP12(2023)020)

**Related subregion results**
- Ali Ahmad & Jefferson: crossed products for arbitrary QFT subregions, emphasising that the construction itself is independent of gravity. [arXiv:2306.07323](https://arxiv.org/abs/2306.07323)
- A local GSL in crossed-product constructions: [arXiv:2404.00718](https://arxiv.org/pdf/2404.00718)
- Algebraic GSL beyond the semiclassical regime (Kirklin): [arXiv:2412.01903](https://arxiv.org/pdf/2412.01903)
- Nov 2026 (Lin & Mondal): the GSL for black-hole exteriors under unitary driving and relaxation on a *fixed semifinite (type II) dressed exterior algebra*. Uses quantum fluctuation theorems for the exterior channel and relative-entropy contraction (data processing), as an alternative to Wall's semiclassical-geometry proof. Preprint, not peer reviewed. [arXiv:2611.29415](https://arxiv.org/abs/2611.29415)

**Witten, observers and background independence (2023)**
- [Witten, "Algebras, regions, and observers", arXiv:2303.02837](https://arxiv.org/abs/2303.02837) (not re-verified).
- Witten, "A background-independent algebra in quantum gravity":
  - Algebras attached to a region U ⊂ M depend on M and U, so they are not background independent.
  - Instead, take the algebra of operators along an observer's timelike worldline. In the dS static patch this is type II_1, with a maximum-entropy state (empty dS).
  - [arXiv:2308.03663](https://arxiv.org/pdf/2308.03663); [JHEP 03 (2024) 077](https://link.springer.com/doi/10.1007/JHEP03(2024)077)

**Observer and QRF dependence (2024–2025)**
- De Vuyst, Eccles, Höhn, Kirklin, "Gravitational entropy is observer-dependent":
  - Crossed products are reinterpreted as algebras of observables relative to a QRF/clock. They are type II_∞, a mathematical result.
  - Different observers give different algebras and different entropies.
  - [arXiv:2405.00114](https://arxiv.org/pdf/2405.00114) (revised 2025).
- Follow-up on how unique the crossed product is for a given frame: [arXiv:2412.15502](https://arxiv.org/abs/2412.15502) (not re-verified).
- Fewster et al.: QRFs and measurement schemes change the type of local algebras in QFT. [arXiv:2403.11973](https://arxiv.org/abs/2403.11973) (not re-verified).
- "Linearization (in)stabilities and crossed products" (rev. May 2025): the constraint-invariant algebra is a crossed product by modular flow, hence type II, "and thus has well-defined traces and renormalized entropies". This ties the crossed product directly to the gravitational constraint. [arXiv:2411.19931](https://arxiv.org/pdf/2411.19931)

**Cosmology: intrinsic clocks (2024–2025)**
- Chen & Penington, "A clock is just a way to tell the time":
  - In slow-roll inflation the inflaton serves as the clock; for evaporating Schwarzschild–de Sitter black holes, the evaporating black hole does. No separate observer system is needed.
  - There is a nontrivial algebra of diffeomorphism-invariant observables without an explicit clock or asymptotic charges.
  - The algebras are type II (II_∞ per summaries) and not manifestly crossed products. The type II entropy matches S_gen for appropriate states.
  - [arXiv:2406.02116](https://www.arxiv.org/abs/2406.02116) (note: PRD DOI `10.1103/gbv2-n513` previously linked here belongs to Kudler-Flam, Leutheusser & Satishchandran 2026, not Chen & Penington)
- Speranza, "An intrinsic cosmological observer" (Apr 2025): the crossed product is type II_∞. Type II_1 cases are read as non-ideal clocks. [arXiv:2504.07630](https://arxiv.org/pdf/2504.07630)
- Covariant observers in dS (Nov 2025):
  - a type II algebra with an explicit faithful normal trace;
  - algebraic entropy = generalized entropy for semiclassical states;
  - a lower bound on the clock Hamiltonian's spectrum reduces the algebra to II_1.
  - [arXiv:2511.00622](https://arxiv.org/html/2511.00622v1)
- Further 2025–2026 preprints:
  - two-area algebras: [arXiv:2512.04435](https://arxiv.org/pdf/2512.04435)
  - "Generalized entropy is von Neumann entropy II" (complete symmetry group, edge modes, Jan 2026): [arXiv:2601.07910](https://arxiv.org/pdf/2601.07910)
  - dS observable algebra with "gap protection and modular dressings" (2026): [arXiv:2607.26194](https://arxiv.org/pdf/2607.26194)
  - These were seen only as search hits; content not verified.

**Observers in closed universes (2025–2026)**
- Harlow–Usatyuk–Zhao: the closed-universe Hilbert space is (arguably) one-dimensional. An internal observer nonetheless sees effective quantum mechanics on a space of dimension ≈ e^{S_Ob}. One reading: "there can be no external observer". [arXiv:2501.02359](https://arxiv.org/html/2501.02359v2); [JHEP 02 (2026) 108](https://link.springer.com/article/10.1007/JHEP02(2026)108)
- Abdalla–Antonini–Iliesiu–Levine give a parallel observer-inclusion approach to the gravitational path integral, and Akers et al. build on both. [Akers talk slides](https://phys.ncts.ntu.edu.tw/uploads/asset/data/68e480a998bbfb15dd294e56/Chris_Akers_-_On_observers_in_holographic_maps.pdf)

### Inferences
- **Synthesis: thermal time, relational clocks and entropy.**
  1. The modular flow of a KMS-like state (Connes–Rovelli) becomes a gauge constraint once gravity is on: in dS the boost is both the modular flow of Bunch–Davies (Bisognano–Wichmann-type, T = 1/2πℓ_dS) and a diffeomorphism.
  2. Imposing it relative to a clock is the algebraic version of Page–Wootters/trinity conditioning (Ĉ = H + H_clock).
  3. The crossed product's extra variable is the clock energy. Its fluctuations regulate the type III divergence, so a trace and entropy exist (Takesaki).
  4. A clock spectrum bounded below (a physical clock cannot have arbitrarily negative energy) gives II_1, hence a maximum-entropy equilibrium (empty dS).
  - This is the strongest recent bridge between "the problem of time" and "the meaning of gravitational entropy". Status: **[DERIVED-IN-MODEL]** on top of **[THEOREM]**-level operator algebra.
- **Implications for the arrow of time.**
  - The II_1 structure supplies a universal endpoint, the maximum-entropy dS state. The GSL follows from relative-entropy monotonicity (CPW; Kirklin 2024; Lin–Mondal 2026).
  - So the *direction* of increase is algebraically grounded once a state and clock are given. The *low starting point* still needs a PH or WCH.
  - Observer dependence (Kirklin et al.) means "gravitational entropy" and therefore the GSL-defined arrow are frame-relative. That is in tension with treating the WCH as an objective property.
- **Caveats.**
  - The results hold at leading order in G_N (or 1/N), for semiclassical states, with ideal or idealized clocks.
  - Non-ideal clocks, the type of the full non-perturbative algebra, and the one-dimensional closed-universe Hilbert space all suggest the type II structure may be emergent and observer-relative, not fundamental.

### Gaps
- No full-text verification this session of Witten 2112.12828, CPW 2209.10454, 2412.15502 or 2403.11973.
- Whether the Chen–Penington algebras are II_1 or II_∞ in every case is stated differently by secondary summaries; the summaries indicate II_∞.
- I found no 2026 result that computes a crossed-product entropy for a realistic FRW universe with structure, or that connects type II_1 maximum-entropy states to the WCH.

---

## Q4. Quantitative and experimental handles

### Takeaway
Direct tests of the "problem of time" are table-top analogues: PW with entangled photons, and quantum clocks in superposition of proper times. Cosmological handles are indirect and so far null or contested:
- WKB quantum-gravity corrections to the CMB are far below sensitivity;
- the WCH is consistent with small primordial anisotropy (~10^{−5});
- Boltzmann-brain arguments bound vacuum lifetimes.

Thermodynamic clock experiments supply a real, measured link between timekeeping and entropy production.

### Cited Findings
- **Moreva et al. 2014** **[experiment, illustration only]**: the first PW demonstration, Moreva, Brida, Gramegna, Giovannetti, Maccone and Genovese, PRA 89, 052122.
  - A polarization-entangled photon pair; one photon's polarization rotation in birefringent plates serves as the clock for the other.
  - An "internal observer" sees evolution in the correlations. An "external observer" doing tomography finds a static global state.
  - It is an illustration and cannot discriminate PW from standard quantum mechanics.
  - [arXiv:1310.4691](https://arxiv.org/abs/1310.4691); [INRiM repository](https://iris.inrim.it/handle/11696/34432)
- **Moreva et al. 2017** (PRD 96, 102005): multi-time correlations within PW, with Leggett–Garg violation seen by the internal observer. [arXiv:1710.00707](https://arxiv.org/abs/1710.00707v1)
- **Leggett–Garg / PW analysis**: [arXiv:1608.06070](https://arxiv.org/pdf/1608.06070)
- **2025 PRL quantum-dot clock (Ares and colleagues)**: reportedly found that reading the clock costs far more energy than running it. I could only find it in low-quality secondary sources (a Substack post, a PhilPapers PDF) and could **not** verify it. [secondary only](https://philpapers.org/archive/SERTAP-6.pdf)
- **Thermodynamic cost of timekeeping**:
  - Clock accuracy is bounded by entropy production per tick: [Erker et al., PRX 7, 031022 (2017), arXiv:1609.06704](https://arxiv.org/abs/1609.06704)
  - Measured experimentally in an optomechanical clock: [Pearson et al., PRX 11, 021029 (2021), arXiv:2006.08670](https://arxiv.org/abs/2006.08670)
  - Not re-verified this session.
- **Proper-time superposition and quantum-clock interferometry** (tests of the "clocks are quantum systems" premise):
  - [Zych et al., Nat. Commun. 2, 505 (2011), arXiv:1105.4531](https://arxiv.org/abs/1105.4531)
  - [Smith & Ahmadi, Nat. Commun. 11, 5360 (2020), arXiv:1904.12390](https://arxiv.org/abs/1904.12390)
  - [Pikovski et al., Nat. Phys. 11, 668 (2015), arXiv:1311.1095](https://arxiv.org/abs/1311.1095)
  - Not re-verified this session.
- **WKB quantum-gravity corrections**: Kiefer & Krämer (PRL 108, 021301, 2012) computed O(m_P^{−2}) corrections to the primordial power spectrum. They give a large-scale suppression too small to detect currently. [arXiv:1103.4967](https://arxiv.org/abs/1103.4967) (not re-verified)
- **Cosmological numbers**: S_dS ~ 10^{122} sets the Hilbert-space dimension, recurrence times and Boltzmann-brain rates. [Dyson–Kleban–Susskind hep-th/0208013](https://arxiv.org/abs/hep-th/0208013)
- **Gravitational entropy**: CET entropy can be evaluated on perturbed FLRW and on black holes, reproducing Bekenstein–Hawking. This gives a computable "gravitational arrow" diagnostic for structure formation. [arXiv:1303.5612](https://pdf.arxiv.org/pdf/1303.5612); [arXiv:1912.01414](https://arxiv.org/pdf/1912.01414)

### Inferences
- The PW photon experiments are best described as *demonstrations of a reinterpretation*. Any quantum mechanics with a clock subsystem gives identical predictions, so they cannot test the WDW/frozen-time picture.
- The most promising empirical frontier is quantum-clock physics: superposed proper times, clock–gravity entanglement and thermodynamic cost per tick. It probes the QRF/clock assumptions that the type II algebra story relies on (ideal clocks, energy bounded below). It does not probe quantum gravity directly.
- Cosmological handles are all upper bounds or consistency checks: small primordial Weyl curvature, no detected WKB corrections, Λ > 0 with Boltzmann-brain constraints on vacuum stability.

### Gaps
- I could not verify the reported 2025 PRL on quantum-dot clocks.
- I found no experiment or observation that discriminates thermal time, shape dynamics or the Janus point from standard cosmology.
- No quantitative observational test of the crossed-product or observer-dependent entropy proposals exists yet. They are purely theoretical as of Dec 2026.
