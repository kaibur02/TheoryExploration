# Λ's four-volume clock bridges entropy, not origins

The best current account of where time, space and the universe came from is still a patchwork. Hot-Big-Bang ΛCDM, fed by inflation-like initial perturbations, fits the data. Several quantum-gravity programs each tame one piece of the deep physics: the singularity, spacetime discreteness, or black-hole and horizon entropy. Relational and operator-algebra ideas explain how time can emerge in a universe with no external clock. No single framework covers all of it. The missing pieces are specific. They include: the past-incompleteness and initial conditions of inflation; the absence of any undisputed quantum description of a universe with positive cosmological constant Λ; Λ itself, which is about 10⁻¹²² in Planck units and unexplained; the low-entropy beginning that fixes time's arrow; and the lack of a computed link from any quantum-gravity program to the measured tilt n_s and to DESI's roughly 3σ hint that dark energy evolves. The best-developed *unbuilt* link runs through one variable. In unimodular gravity, Λ is the momentum conjugate to elapsed 4-volume. In the 2022 de Sitter algebra of Chandrasekaran–Longo–Penington–Witten (CLPW), an observer's clock is what makes horizon entropy well defined. We found no paper that identifies these two clocks in four dimensions. This project derived the identification and then tested it. **At linear order the unimodular 4-volume clock works exactly as a CLPW observer clock**: δ(A/4G) = −β⟨H_U⟩, and the algebra is type II₁ precisely when Λ is bounded below. The tempting extension fails, though. The bridge does not produce Sorkin's "everpresent" fluctuating Λ: the maximum-entropy state spreads Λ by only 1/S_dS ≈ 3×10⁻¹²³. The standard everpresent-Λ model is excluded by DESI DR2 BAO and the CMB at the background level. The famous "√(4-volume) ≈ horizon entropy" coincidence is four-dimensional dimensional analysis. What survives is a modest, falsifiable candidate. Λ is a conserved quantum number whose conjugate is the observer's clock, the background expansion is exactly ΛCDM, and the candidate dies if evolving dark energy reaches 5σ.

## The short version for non-specialists

Physics has good theories of how the universe *evolved* from a hot, dense state 13.8 billion years ago. It has no accepted theory of how that state, or time and space themselves, *began*. Researchers attack the problem from several directions at once. Cosmologists measure the faint ripples left in the microwave background and the expansion history traced by millions of galaxies. Quantum-gravity theorists try to describe spacetime at the smallest scales, where Einstein's theory breaks down. Some find a "bounce" instead of a beginning; others find that space has a grainy, atom-like structure. A third group studies the strange fact that quantum gravity's master equation contains no time at all, and asks how clocks and the arrow of time emerge from a "frozen" description. A fourth puzzles over dark energy: why empty space appears to carry a tiny, positive energy density that is speeding up cosmic expansion, and whether that energy is truly constant.

These communities speak different mathematical languages. Our question was whether a short "bridge" connects at least two of them, using standard physics and checkable numbers. The strongest candidate turned out to be a single idea that appears independently in several programs. The cosmological constant (the number that sets dark energy) can be treated as the "momentum" belonging to a cosmic clock that measures elapsed four-dimensional spacetime volume. Separately, the newest mathematics of de Sitter space (an empty universe dominated by dark energy) shows that horizon entropy only makes sense once you include an observer carrying a clock. We showed that the spacetime-volume clock can play the role of that observer's clock, and that the books balance exactly at first order.

The hope was bigger. A theory proposed by Rafael Sorkin, based on the idea that spacetime is made of discrete "atoms", says dark energy should fluctuate by about its own size every cosmic epoch. That would naturally explain why dark energy is tiny today and might explain DESI's hint that it changes over time. We tested whether the clock bridge produces this. It does not. The clock bridge predicts fluctuations 10¹²² times too small. When we ran the fluctuating-dark-energy model against the latest DESI galaxy-survey data, it failed badly. What remains is a cleaner but humbler statement: dark energy is a true constant, tied to the observer's clock, and the theory would be refuted if evolving dark energy is confirmed beyond reasonable doubt. Several of its ingredients were published before, and this report says so explicitly.

## Five frameworks each own one piece of the origin story

### The observational baseline is ΛCDM plus a red-tilted, nearly Gaussian start

The CMB has measured a primordial spectrum that is not scale invariant. Planck 2018 gives **n_s = 0.9649 ± 0.0042**, excluding n_s = 1 at more than 8σ ([Planck 2018 X](https://arxiv.org/abs/1807.06211)). ACT DR6 combined with Planck, CMB lensing and DESI BAO (P-ACT-LB) raises this to **n_s = 0.974 ± 0.003** ([ACT DR6, Louis et al.](https://arxiv.org/abs/2503.14452)). SPT-3G D1 combined with Planck and ACT (CMB-SPA) gives **0.9679 ± 0.0033** ([SPT-3G D1](https://arxiv.org/abs/2506.20707)). The two combinations differ by about 1.3σ and share Planck data, so the "Starobinsky inflation is disfavoured" headline depends on which combination you use. ACT's extended-model paper reports running dn_s/dln k = 0.0062 ± 0.0052, curvature Ω_k = 0.0019 ± 0.0015 and **N_eff = 2.86 ± 0.13** for P-ACT-LB. The often-quoted 2.60 is ACT spectra alone. The headline is about 1.4σ from the Standard Model's 3.044, so ACT finds neutrino properties "consistent with Standard Model predictions" ([ACT DR6 extended models](https://arxiv.org/abs/2503.14454)). Primordial gravitational waves remain undetected: r₀.₀₅ < 0.036 from BK18 ([BICEP/Keck](https://arxiv.org/abs/2110.00483)), r < 0.032 with Planck PR4 ([Tristram et al.](https://arxiv.org/abs/2112.07961)), and r < 0.038 for P-ACT-LB-BK18 ([ACT DR6](https://arxiv.org/abs/2503.14454)). Non-Gaussianity is consistent with zero, with f_NL^local = −0.9 ± 5.1 ([Planck 2018 IX](https://arxiv.org/abs/1905.05697)).

The late universe is less settled. **DESI DR2 prefers evolving dark energy (w₀ > −1, w_a < 0) at 3.1σ for DESI+CMB**, with w₀ = −0.42 ± 0.21 and w_a = −1.75 ± 0.58. Adding supernovae gives 2.8σ, 3.8σ or 4.2σ depending on the sample, and DR2 also sets Σm_ν < 0.064 eV in ΛCDM ([DESI DR2](https://arxiv.org/abs/2503.14738)). Since then the trend has been flat or downward:

| Analysis | Preference for evolving dark energy |
|---|---|
| DES-Dovekie supernova recalibration | 3.2σ (w₀ = −0.803 ± 0.054, w_a = −0.72 ± 0.21), described by the authors as "only a weak preference" ([Popovic et al.](https://arxiv.org/abs/2511.07517)) |
| DESI Lyα Alcock–Paczyński measurement | 2.7σ for DESI+CMB, 3.2σ with supernovae ([DESI DR2 IV](https://arxiv.org/abs/2607.27410)) |
| Full DES multiprobe + CMB | 3.0σ ([DES](https://arxiv.org/abs/2605.27221)) |
| Bayesian evidence, DESI+CMB | Mildly favours ΛCDM: ln B = −0.57 ± 0.26 ([Ong, Yallup, Handley](https://arxiv.org/abs/2511.10631)) |

Combinations using DES-SN, WMAP, SPT and ACT-DR6 stay within about 1σ of ΛCDM ([2507.09981](https://arxiv.org/abs/2507.09981)). The defensible summary is "about 3σ, sensitive to supernova calibration". The Hubble tension persists: SH0ES gives 73.04 ± 1.04 km/s/Mpc ([Riess et al.](https://arxiv.org/abs/2112.04510)), against 67.19 ± 0.38 from CMB-SPA. Strong-lensing time delays still show 2.7σ tension with Planck after the distance ladder is removed entirely ([TDCOSMO 2026](https://arxiv.org/abs/2610.14881)).

### Origin-of-the-universe theories: each succeeds somewhere and fails somewhere specific

**Inflation** is the only paradigm whose quantitative predictions have been confirmed: red tilt, adiabaticity, near-Gaussianity. Its open problems are foundational. The Borde–Guth–Vilenkin theorem makes any spacetime with positive average expansion past-incomplete, so inflation cannot be the beginning ([BGV](https://arxiv.org/abs/gr-qc/0110012)). Eternal inflation makes probabilities depend on an unresolved measure ([Freivogel](https://arxiv.org/abs/1105.0244)). Long inflation stretches trans-Planckian modes into observable scales ([Martin & Brandenberger](https://arxiv.org/abs/hep-th/0005209)). And inflation cannot make a low-entropy start more probable under unitary evolution ([Carroll & Chen](https://arxiv.org/abs/hep-th/0410270)). The Trans-Planckian Censorship Conjecture would cap inflationary r below about 10⁻³⁰, so any r detection would falsify TCC plus standard inflation ([Bedroya & Vafa](https://arxiv.org/abs/1909.11063)). **Ekpyrotic and cyclic models** avoid eternal inflation and predict r ≈ 0, but they need a bounce whose stability and UV completion are debated ([Ijjas & Steinhardt](https://arxiv.org/abs/1803.01961); [Brandenberger & Peter](https://arxiv.org/abs/1603.05834)). **String-gas cosmology** predicts a blue tensor tilt but has no controlled Hagedorn-phase dynamics ([Brandenberger](https://arxiv.org/abs/0808.0746)). **Emergent (static-seed) universes** escape BGV but their seed is unstable ([Mithani & Vilenkin](https://arxiv.org/abs/1204.4658)). **Conformal cyclic cosmology's** claimed "Hawking points" also appear in Gaussian ΛCDM simulations ([Jow & Scott](https://arxiv.org/abs/1909.09672)).

Quantum-creation proposals remain contested at the level of definitions. Feldbrugge, Lehners and Turok's Lorentzian path integral found that no-boundary perturbations are unsuppressed ([FLT](https://arxiv.org/abs/1703.02076)). Diaz Dorronsoro et al. obtained a stable, real no-boundary state on a different contour ([DDHHJ](https://arxiv.org/abs/1705.05340)). Maldacena showed that adding an observer cancels most of the phase of the de Sitter sphere partition function, but his v2/v3 conclusion is that **"an overall minus sign remains"** ([Maldacena, "Real observers solving imaginary problems"](https://arxiv.org/abs/2412.14014)).

**The Boyle–Turok CPT-symmetric universe** makes parameter-free predictions, which makes it the cleanest test case. Its tilt is n_s − 1 ≈ −7α₃/π, which gives **n_s ≈ 0.958** using α₃(M_P) = 0.0189 ([Boyle & Turok 2023](https://arxiv.org/abs/2302.00344)). That is **about 5.3σ below ACT's 0.974**, 3.0σ below CMB-SPA, and 1.6σ below Planck's ΛCDM value. The paper's own comparison point (0.9587 ± 0.0056) was a Planck fit with running, and ACT finds running consistent with zero. The Deng–Handley CPT boundary condition allows Ω_K ∈ {−0.014, −0.009, −0.003, …} ([Deng & Handley](https://arxiv.org/abs/2407.18225)). The value closest to zero sits about 3.3σ from ACT's Ω_k.

### Origin of space: quantum-gravity programs each resolve one problem and leave another

The quantum-gravity programs have hard results, but they sit mostly in their own frameworks or in black-hole physics:

| Program | Hard result | Main missing piece |
|---|---|---|
| String theory / AdS-CFT | Exact entropy counting for BPS black holes ([Strominger & Vafa](https://arxiv.org/abs/hep-th/9601029)); a derived Page curve via islands and replica wormholes ([Penington](https://arxiv.org/abs/1905.08255); [AHMST](https://arxiv.org/abs/1911.12333)) | An undisputed de Sitter vacuum; KKLT is contested by the swampland dS conjecture ([KKLT](https://arxiv.org/abs/hep-th/0301240); [OOSV](https://arxiv.org/abs/1806.08362)) |
| Loop quantum cosmology | A bounce at **ρ_c = √3/(32π²γ³) ρ_Pl ≈ 0.41 ρ_Pl** for γ ≈ 0.2375 and area gap Δ = 4√3πγℓ_P² ([Ashtekar & Singh review](https://arxiv.org/abs/1108.0893)). The 2006 "improved dynamics" paper used Δ = 2√3πγℓ_P² and found 0.82 ρ_Pl ([APS](https://arxiv.org/abs/gr-qc/0607039)) | A derivation from full LQG; different regularizations give different pre-bounce physics ([Dapor–Liegener](https://arxiv.org/abs/1806.08926)) |
| Causal dynamical triangulations | An emergent de Sitter-like 4D universe, with spectral dimension 4.02 ± 0.1 at large scales and 1.80 ± 0.25 at short scales ([AJL](https://arxiv.org/abs/hep-th/0505113)) | Foliation is put in by hand, and the continuum limit is not established |
| Asymptotic safety | A non-Gaussian fixed point with d_s = 2 ([Lauscher & Reuter](https://arxiv.org/abs/hep-th/0508202)); first Lorentzian fixed points ([D'Angelo](https://arxiv.org/abs/2310.20603)) | Truncation and scheme dependence; unitarity |
| Causal sets | Lorentz-invariant discreteness, and an order-of-magnitude Λ ~ 1/√V "prediction" made before 1998 ([Ahmed, Dodelson, Greene, Sorkin](https://arxiv.org/abs/astro-ph/0209274)) | No quantum dynamics with a proven continuum phase ([Surya](https://arxiv.org/abs/1903.11544)) |
| Group field theory | Condensate cosmology with a bounce ([Oriti, Sindoni, Wilson-Ewing](https://arxiv.org/abs/1602.08271)) | Existence of the condensate phase is unproven |

The most widely shared feature is **ultraviolet dimensional reduction to d_s ≈ 2** ([Carlip](https://arxiv.org/abs/1705.05417)). It arises through different mechanisms in each program, and causal sets can show d_s *increasing* at short scales ([Eichhorn & Mizera](https://arxiv.org/abs/1311.2530)). LHAASO's observation of GRB 221009A pushes linear Lorentz violation above **10 E_Pl** ([LHAASO](https://arxiv.org/abs/2402.06009)). That favours discreteness that keeps Lorentz invariance, as causal sets do.

The emergent-spacetime program has derived the most, but almost all of it in anti-de Sitter space. The RT/HRT/QES formulas, the JLMS relation, and the linearized and second-order Einstein equations "from entanglement" are derived for asymptotically AdS spacetimes ([Engelhardt & Wall](https://arxiv.org/abs/1408.3203); [Faulkner et al.](https://arxiv.org/abs/1312.7856)). Jacobson's thermodynamic derivation works in any spacetime but yields **Λ only as an integration constant** ([Jacobson 1995](https://arxiv.org/abs/gr-qc/9504004); [entanglement equilibrium](https://arxiv.org/abs/1505.04753)). For our universe, which has Λ > 0 and no timelike boundary, there is no agreed Hilbert space. Gravitational path-integral counting gives a one-dimensional Hilbert space for a closed universe. Harlow–Usatyuk–Zhao rescue an effective space of dimension about e^{S_Ob} for an internal observer ([HUZ](https://arxiv.org/abs/2501.02359)), while Abdalla–Antonini–Iliesiu–Levine use different rules and find a dimension exponential in 1/G ([AAIL](https://arxiv.org/abs/2501.02632)).

### Origin of time: the formalism is understood, the arrow is not

The Wheeler–DeWitt equation ĤΨ = 0 contains no time ([Isham](https://arxiv.org/abs/gr-qc/9210011)). Relational quantum mechanics now handles this in models. Page–Wootters conditioning, relational Dirac observables and relational Heisenberg pictures are proven equivalent for ideal, non-interacting clocks ([Höhn, Smith, Lock](https://arxiv.org/abs/1912.00033)). The operator-algebra program makes the same point for quantum field theory with gravity, in three steps:

1. Local QFT algebras are type III₁ and have no entropy.
2. Imposing the gravitational constraint relative to an observer's clock turns the algebra into a crossed product, which is type II ([Witten](https://arxiv.org/abs/2112.12828)).
3. In the de Sitter static patch, a clock whose energy is bounded below gives a **type II₁ algebra whose maximum-entropy state is empty de Sitter**, with entropy equal to the generalized entropy S_gen = A/4G + S_out up to a constant ([CLPW](https://arxiv.org/abs/2206.10780)).

Jensen, Sorce and Speranza extend this to compact subregions ([JSS](https://arxiv.org/abs/2306.01837)). Klinger, Kudler-Flam and Satishchandran derive II₁ from the observer's binding energy ([KKS](https://arxiv.org/abs/2601.07910)). The picture is already under pressure. The tracial state does not reproduce semiclassical correlators ([Han & Hu](https://arxiv.org/abs/2610.14175)). The Hartle–Hawking state is not a trace once scrambling is included ([Cui & Kolchmeyer](https://arxiv.org/abs/2607.13665)). And gravitational entropy depends on the observer ([De Vuyst, Eccles, Höhn, Kirklin](https://arxiv.org/abs/2405.00114)).

What none of this supplies is the **low-entropy initial state**. The algebra gives the arrow's *endpoint* (maximum entropy) and its *direction*, since the generalized second law follows from monotonicity of relative entropy ([Chandrasekaran, Penington, Witten](https://arxiv.org/abs/2209.10454)). It does not explain why the universe started far from equilibrium. Barbour's Janus point gives two arrows for every N-body solution ([Barbour, Koslowski, Mercati](https://arxiv.org/abs/1409.0917)). Clifton–Ellis–Tavakol gravitational entropy describes the Weyl curvature hypothesis but does not explain it ([CET](https://arxiv.org/abs/1303.5612)).

### Λ itself: the one number every framework takes as input

Observed dark energy is ρ_Λ ≈ (2.24 meV)⁴, so Λℓ_P² ≈ 2.8×10⁻¹²². Standard-Model vacuum energy computed carefully overshoots by about 10⁵⁵, not the folklore 10¹²⁰ ([Martin](https://arxiv.org/abs/1205.3365)). Unimodular gravity removes the radiative instability by making Λ an integration constant, but it does not fix the value. Weinberg's anthropic bound predicted a small positive Λ before 1998 ([Weinberg 1987](https://doi.org/10.1103/PhysRevLett.59.2607)). Causal-set "everpresent Λ" predicted Λ ~ 1/√V ~ H², also before 1998 ([Das, Nasiri, Yazdi I](https://arxiv.org/abs/2304.03819)). Holographic dark energy reaches the same scaling, ρ ~ M_P²H², from the Cohen–Kaplan–Nelson UV/IR bound ([CKN](https://arxiv.org/abs/hep-th/9803132)). The observed value also gives the de Sitter entropy **S_dS = 3π/(Λℓ_P²) ≈ 3.3×10¹²²**, the only number in the holographic dictionary fixed directly by observation.

## Ten candidate links, and the one that is closest to closing

Surveying the programs side by side turns up about ten proposed bridges. Most share a scaling or a symbol rather than a mechanism:

| Bridge | Shared object | Status (Dec 2026) |
|---|---|---|
| A. Unimodular gravity ↔ problem of time ↔ causal sets | Λ conjugate to 4-volume time | Conjugacy established; everpresent-Λ phenomenology fails (below) |
| B. Thermal time ↔ dS temperature ↔ CLPW observer algebra | Modular flow = static-patch boost | Rigorous in dS at O(G⁰); FRW versions partial ([Chen & Penington](https://arxiv.org/abs/2406.02116)) |
| C. Jacobson thermodynamics ↔ unimodular structure ↔ holographic DE | Λ as integration constant | Established for the trace-free equations; nothing fixes Λ |
| D. Padmanabhan's holographic equipartition / "CosMIn" | N_sur vs N_bulk | Rests on a postulated 4π ([Padmanabhan](https://arxiv.org/abs/1302.3226)) |
| E. d_s → 2 ↔ scale-invariant spectrum | Heat-kernel dimension | Gives n_s = 1 exactly ([Amelino-Camelia et al.](https://arxiv.org/abs/1305.3153)), 8.7σ from ACT |
| F. Hartle–Hawking ↔ dS/CFT ↔ CDT | Late-time wavefunction | dS/CFT ↔ HH semiclassically established; CDT link is profile shape only |
| G. LQC bounce ↔ minimal length | ρ(1 − ρ/ρ_c) | Formal similarity; ρ_c depends on γ |
| H. Janus point ↔ CPT-symmetric universe | Two-sided time | No formal map; CPT tilt is 5.3σ from ACT |
| I. Verlinde emergent gravity ↔ dark energy | Volume-law entanglement | No covariant cosmology |
| J. Weyl curvature hypothesis ↔ complexity | Low initial "structure" | Conceptual only |

Bridges A and B share the most structure, and they have not been joined. In Henneaux–Teitelboim (HT) unimodular gravity, Λ is a canonical momentum, and its conjugate "unimodular time" measures elapsed 4-volume. That conjugacy is now used as a physical clock in quantum cosmology ([Alexandre, Etkin, Rassouli](https://arxiv.org/abs/2501.17213); [Magueijo](https://arxiv.org/abs/2104.11529); [Sahota, Mukherjee, Shankaranarayanan](https://arxiv.org/abs/2505.16863)). In CLPW, a clock with Hamiltonian bounded below is the ingredient that makes horizon entropy finite. Abstract-field searches of the arXiv API turned up nothing on unimodular gravity combined with crossed products, von Neumann algebras or type II structure. The closest prior art is two-dimensional. Etkin and Rassouli show that in JT gravity the cosmological constant becomes "a top form degree of freedom conjugate to spacetime volume" and that the boundary theory "can itself be rewritten as an observer action, equivalently a (0+1)-dimensional HT theory" ([Etkin & Rassouli](https://arxiv.org/abs/2601.07911)). Witten's background-independent algebra already sums over de Sitter sectors with different Λ, weighted by e^{A/4G}. In his treatment Λ labels superselection sectors, not a canonical variable with a clock ([Witten 2023](https://arxiv.org/abs/2308.03663)).

The minimal bridge is therefore "observer clock = unimodular clock". A larger version was hoped for: that this identification produces Sorkin's everpresent Λ, Λ ~ ±1/√V, which would explain Λ's size and possibly DESI's signal. Much of that larger chain is prior art. Ng and van Dam combined HT conjugacy, Baum–Hawking weighting and causal-set Poisson noise to reach Λ ~ H² in 1990/2001, and noted that a holographic-foam argument agrees ([Ng 2017 summary](https://arxiv.org/abs/1706.04287); [Arzano, Kephart, Ng](https://arxiv.org/abs/gr-qc/0605117)). Das, Nasiri and Yazdi derived δΛ = 4π(ℓ_P/ℓ_cs)²/√V from a minimum-uncertainty unimodular wavefunction. They state that a canonical [Λ, V] commutator for the light-cone volume is unproven, and call the result "a well motivated conjecture" ([DNY I](https://arxiv.org/abs/2304.03819)). The first law with varying Λ is known from black-hole chemistry ([Kastor, Ray, Traschen](https://arxiv.org/abs/0904.2765); [Chernyavsky & Hajian](https://arxiv.org/abs/1710.07904)).

Two corrections to the earlier literature summaries matter for judging the bridge. First, Zwane, Afshordi and Sorkin's "2.5σ" is **ΛCDM's** tension with BOSS Lyα BAO, a tension that everpresent Λ *removes*. It is not a tension of everpresent Λ ([Zwane, Afshordi, Sorkin](https://arxiv.org/abs/1703.06265)). Second, the only careful CMB test of the phenomenological everpresent model ("Model 1") failed badly. Its best χ² was 2495.56 against about 2339 for ΛCDM, so **Δχ² ≈ +157**, with best-fit H₀ of 40–51 km/s/Mpc. Even ad hoc suppression of Λ at last scattering left it about 20 worse ([DNY II](https://arxiv.org/abs/2307.13743)). As of December 2026 no everpresent-Λ fit to DESI existed in the arXiv record.

## The candidate theory: postulates, equations and derived identities

We call the proposal the **unimodular observer clock (UOC)**. It is stated as four postulates plus one interpretive choice. Units are ħ = c = 1 and ℓ_P² = G (non-reduced). Results labelled "derived here" were obtained symbolically and numerically in this project (`bridge_calc.py`, with output in `bridge_calc_output.txt` and `bridge_calc_results.json`). They are not peer reviewed.

**Postulate 1: Λ is the momentum of 4-volume time.** Gravity is Henneaux–Teitelboim unimodular gravity:

$$S_{HT}=\frac{1}{16\pi G}\int d^4x\,\sqrt{-g}\,(R-2\Lambda)+\frac{1}{8\pi G}\int d^4x\,\Lambda\,\partial_\mu T^\mu+S_m .$$

Varying Λ gives ∂_μT^μ = √−g. Varying T^μ gives ∂_μΛ = 0. Varying g gives G_μν + Λg_μν = 8πG T_μν. The zero mode T(Σ) = ∫_Σ T⁰ d³x therefore advances by the 4-volume between slices. Its conjugate momentum is p_T = Λ/8πG, so

$$[\hat T,\hat\Lambda]=8\pi i\,\ell_P^2 ,\qquad \Delta T\,\Delta\Lambda\ \ge\ 4\pi\ell_P^2 .$$

Numerically 8πℓ_P² = 6.57×10⁻⁶⁹ m². In the canonical theory, Λ̂ commutes with the Hamiltonian constraint. So Page–Wootters conditioning on T gives a Schrödinger evolution with Λ as "energy", and **a static spread of Λ, never a time-dependent Λ** (derived here).

**Postulate 2: the observer's clock is the unimodular clock.** In the de Sitter static patch, ds² = −f dt² + dr²/f + r²dΩ² with f = 1 − r²/ℓ² and ℓ² = 3/Λ, unimodular time runs linearly in Killing time:

$$T_{\rm patch}=V_\xi\,t,\qquad V_\xi=\int_0^\ell 4\pi r^2\,dr=\tfrac{4\pi}{3}\ell^3 .$$

V_ξ is the patch's thermodynamic volume. Write Λ̂ = Λ₀ + δΛ̂. The boost constraint of CLPW then becomes

$$\hat H_{\rm total}=H+H_{\rm obs}+\hat H_U\approx 0,\qquad \hat H_U=\frac{V_\xi\,\delta\hat\Lambda}{8\pi G},$$

with clock variable T/V_ξ ≈ static time. This has exactly the form of CLPW's observer (q, p ≈ −t).

**Postulate 3: the clock energy is bounded below.** spec(Λ̂) ≥ Λ_min. This projects the crossed product of the type III₁ static-patch algebra by its modular flow from II_∞ to **II₁**.

**Postulate 4: the physical state is the maximum-entropy state.** The state is CLPW's Ψ_max, with the clock thermally populated at the Gibbons–Hawking temperature, p(H_U) ∝ e^{−βH_U}.

**Interpretive choice: Λ is conserved and central.** Λ is drawn once and never wanders. This is what Postulate 1 forces, because ∂_μΛ = 0 and [Λ̂, Ĉ] = 0.

From these postulates the following identities hold exactly in the de Sitter background, at linear order in δΛ (all derived here and checked symbolically):

$$\beta V_\xi=2\pi\ell\cdot\tfrac{4\pi}{3}\ell^3=\tfrac{8\pi^2}{3}\ell^4={\rm Vol}(S^4)=\frac{24\pi^2}{\Lambda^2},$$

$$\frac{dS_{dS}}{d\Lambda}=-\frac{3\pi}{G\Lambda^2}=-\frac{\beta V_\xi}{8\pi G}\quad\Longrightarrow\quad \delta\!\left(\frac{A}{4G}\right)=-\beta\,\langle \hat H_U\rangle .$$

This is CLPW's eq. 3.27, the condition that makes algebraic entropy equal S_gen, now satisfied by the unimodular clock. In entropy terms, a small unimodular δΛ cannot be distinguished from an observer's energy. On the background, the clock energy equals Gibbons–Hawking temperature times entropy, Λ₀V_ξ/8πG = T_GH S_dS = √3/(2G√Λ). The thermal state then fixes the spread of Λ:

$$p(\delta\Lambda)\propto\exp\!\Big(-\frac{\beta V_\xi\,\delta\Lambda}{8\pi G}\Big)=e^{\delta S_{dS}},\qquad \frac{\sigma_\Lambda}{\Lambda}=\frac{G\Lambda}{3\pi}=\frac{1}{S_{dS}}\approx 3.0\times10^{-123}.$$

This is the linearization of Witten's sector weight e^{A/4G}. Extended to a continuum of sectors, the trace is tr 1 = ∫dΛ μ(Λ) e^{3π/(GΛ)}. That integral diverges as Λ → 0⁺ unless Λ_min > 0 or the measure vanishes faster than e^{−3π/GΛ}. A continuous dynamical Λ reaching zero would leave only a semifinite algebra with no normalizable maximum-entropy state (heuristic, derived here). Finally, because δS_gen = −βV_ξδΛ/8πG, **the generalized second law in this algebra favours Λ decreasing**, the Baum–Hawking/Brown–Teitelboim direction.

## What the bridge earned when tested against mathematics and data

The table scores each component at the strength the evidence supports.

| Claim | Verdict | Evidence |
|---|---|---|
| The unimodular clock is a valid CLPW observer clock in 4D de Sitter | **Survives (linear order)** | First-law identity exact; no prior 4D statement found. The 2D analogue is [Etkin & Rassouli](https://arxiv.org/abs/2601.07911) |
| Type II₁ ⇔ Λ bounded below | **Survives** | The CLPW/Witten projection applied to Ĥ_U. Λ > 0 is a *precondition* (a horizon must exist; with no horizon Witten expects type I), not a prediction |
| The conserved-Λ reading reproduces observations | **Survives, trivially** | It is ΛCDM at the background level. On DESI DR2 BAO + (θ*, ω_b, ω_bc) it gives χ² = 17.1, identical to ΛCDM and 8.6 worse than the best w₀w_a fit |
| The bridge produces everpresent Λ (δΛ/Λ ~ 1) | **Fails** | The max-entropy state gives δΛ/Λ = 1/S_dS. The everpresent spread on S⁴ is √6/3 ≈ 0.82, a ratio of about **2.7×10¹²²** |
| Everpresent Λ (Model 1) fits current data | **Fails** | Best DESI-BAO-only χ² is 97 versus 10.5 for ΛCDM (**Δχ² ≥ 87**); with θ* the best is 771 versus 17.1; CMB Δχ² ≈ +157 ([DNY II](https://arxiv.org/abs/2307.13743)) |
| √N₄ ~ S_horizon is a deep identity | **Fails** | 4D dimensional analysis: Λ²Vol(S⁴) = 24π², with no G. For the real causal past √N₄/S_dS = 0.076, against √(8/3) = 1.63 for Euclidean dS |
| Novelty of the chain Λ–V conjugacy → Poisson noise → Λ ~ H² | **Prior art** | [Ng–van Dam via Ng](https://arxiv.org/abs/1706.04287); [DNY I](https://arxiv.org/abs/2304.03819); Λ-summed observer algebra in [Witten 2023](https://arxiv.org/abs/2308.03663) |

### The everpresent-Λ test in detail

The data test used DESI DR2's 13 BAO numbers plus the compressed CMB prior on (θ*, ω_b, ω_bc) that DESI itself uses ([DESI DR2](https://arxiv.org/abs/2503.14738)). The pipeline was validated against DESI's published fits. It reproduces the ΛCDM BAO-only Ω_m = 0.2972 (DESI: 0.2975) and a w₀w_a improvement of Δχ² = −8.56 at w₀ = −0.442, w_a = −1.627 (DESI: −8.0, with w₀ = −0.43, w_a = −1.72).

Model 1 assigns each point a Λ drawn from its past light cone, Λ ~ 𝒩(0, 8πα/√V), with α = ½(ℓ_P/ℓ_cs)². It was integrated from a = 10⁻⁸ and from a = 10⁻⁴ for α between 0.0005 and 0.02. Only **2.5×10⁻⁵ to 5.2×10⁻³** of realizations resemble our universe today (0.64 < h < 0.72 and 0.62 < Ω_Λ0 < 0.76). For α = 0.01 started at a = 10⁻⁸, 99.8% "crash" with H² < 0, which reproduces DNY's own warning. Of the 327 universe-like realizations across all settings, **none comes within Δχ² = 87 of ΛCDM on BAO alone**, and none within about 750 once θ* is included.

The physical reason is simple. Ω_Λ decorrelates over Δln a ≈ 1/3, so across DESI's redshift range 0.3 < z < 2.3 the dark-energy fraction wanders by 0.3–0.5. BAO distances are measured to 0.5–1%.

Fitting CPL to each realization shows why the model looked superficially promising. Between 50% and 65% land in DESI's w₀ > −1, w_a < 0 quadrant. But CPL never describes the realizations (residual χ² > 4 in every case), and the amplitude is about ten times too large.

This test covers the background only: no perturbations, ISW or supernovae. Adding supernovae would only tighten the exclusion, and DNY II already covers the CMB perturbation side.

### The magnitude of Λ: an O(1) coincidence with one free coefficient

For Planck 2018 ΛCDM, the 4-volume of the causal past of here-and-now is V₄ = 0.1229 H₀⁻⁴ = 4.37×10¹⁰³ m⁴, so √N₄ = √V₄/ℓ_P² = 2.53×10¹²¹. The pipeline was validated on the computed age, 13.795 Gyr, and on DNY's matter-only H₀⁴V = 0.033.

The observed Λ satisfies **Λ_obs·√V₄ = 0.72**. "Λ ~ 1/√V" therefore holds to better than a factor of two. But this is the same statement as "Ω_Λ ~ 1 today": ħG cancels between the uncertainty relation and the Poisson width. The Planck scale enters only through α. Making the observed value a 1σ draw requires α = 0.0286, i.e. a discreteness scale ℓ_cs ≈ 4.2 ℓ_P, and nothing in the theory fixes it. The choice of "V" also matters. Using H₀⁻⁴, or the Hubble volume times the age, gives Λ√V = 2.05 or 4.10.

In the conserved-Λ reading, σ(Ω_Λ0) = 23.9α:

| α | Probability that Λ is at least as large as observed |
|---|---|
| 0.002 | 1.6×10⁻⁴⁶ |
| 0.005 | 1.0×10⁻⁸ |
| 0.01 | 4.2×10⁻³ |
| 0.0286 | 0.32 |

This is a one-number accommodation, not a prediction.

The same four-dimensional dimensional analysis explains why holographic dark energy with L = H⁻¹, Padmanabhan's N_sur and everpresent Λ all reach ρ ~ M_P²H². Each needs only one postulate (the CKN bound, N_sur = N_bulk, or Poisson noise) plus the coincidence. The dynamics they predict are incompatible. Hsu showed that L = H⁻¹ gives w = 0 ([Hsu](https://arxiv.org/abs/hep-th/0403052)), while Li's event-horizon version gives w ≈ −0.90 ([Li](https://arxiv.org/abs/hep-th/0403127)).

### Why the observer framing cannot rescue the fluctuations

Three ways of "letting the observer suppress early fluctuations" were checked:

1. Restricting fluctuations to the observer's causal past changes nothing, because Model 1 already uses the past light cone.
2. Making Λ "relative to the clock" removes all time dependence, because Λ̂ commutes with the constraint.
3. Weighting by e^{S_gen} suppresses upward O(Λ) fluctuations by e^{−10¹²²}.

The formalism offers no principled middle ground, so DNY's last-scattering suppression remains ad hoc.

There are also structural mismatches:

- **Wrong conjugate variable.** HT's canonical variable is the whole-slab 4-volume, not the light-cone volume everpresent Λ needs.
- **Classical, not quantum, noise.** Poisson noise is a classical ensemble over embeddings, not a coherent quantum spread.
- **No covariant action.** A time-varying Λ violates the Bianchi identity unless w diverges at zero crossings ([DNY I](https://arxiv.org/abs/2304.03819)).
- **Undefined when Λ < 0.** Everpresent Λ spends about half its time negative, where there is no horizon and the bridge is undefined.

## Predictions, falsifiers, and the next calculations

The UOC candidate makes four commitments that data or mathematics can break.

**Commitment 1: dark energy is a true constant, w = −1 at all epochs.** This follows because Λ̂ is a constant of motion. It also means no early dark energy and no Λ near last scattering. The decisive falsifier is evolving dark energy confirmed at **≥ 5σ** by DESI's later releases, Euclid, Rubin supernovae or recalibrated compilations. The current trajectory (3.1σ in DR2, then 3.2σ, 2.7σ and 3.0σ in 2025–2026 analyses, with Bayesian evidence mildly favouring ΛCDM) keeps the candidate alive but untested. The prediction is shared with ΛCDM, so confirming it would not single out UOC.

**Commitment 2: Λ > 0 with a horizon.** The construction requires a horizon, and II₁ requires a spectrum bounded below. This is consistent with two independent quantum-unimodular results. Yamashita finds that self-adjointness is incompatible with Λ < 0 in a minimal model ([Yamashita](https://arxiv.org/abs/2602.19704)). Afshordi and Magueijo find that a universe with Λ fixed at *any* value is perennially quantum, and that classicality for the observed Λ emerges near 7×10¹¹ GeV ([Afshordi & Magueijo](https://arxiv.org/abs/2209.07914)). A robust observational preference for Λ ≤ 0, or a negative-Λ phase in our past light cone, would remove the bridge's domain of validity.

**Commitment 3: any Λ-changing process must lower Λ.** Since δS_gen = −βV_ξδΛ/8πG, a process obeying the GSL relaxes Λ downward. This creates a concrete check against 2026 unimodular-dissipation work. Pellecchia, Perez and Ribisi find that hidden-sector dissipation can generate "a small positive cosmological constant" starting from none ([Pellecchia, Perez, Ribisi](https://arxiv.org/abs/2607.03272)). Unimodular-diffusion models have been fit to DESI DR2 ([2609.10574](https://arxiv.org/abs/2609.10574); [2607.09750](https://arxiv.org/abs/2607.09750)). Either those models evade the static-patch GSL (for example because they are posed on FRW rather than de Sitter), or one side needs revising. We have not computed this, and it is the sharpest theoretical test available.

**Commitment 4: everpresent-type fluctuations need new physics outside the bridge.** A stochastic Λ can only coexist with UOC through an independent discreteness postulate, and the data set targets for it. Relative to Model 1, its late-time amplitude must drop by about an order of magnitude while keeping Ω_Λ0 ~ 0.7, and its amplitude near recombination must be suppressed. A causal-set law that meets both targets, for instance one driven by the Benincasa–Dowker action or by the fluctuation tools of [Moradi, Yazdi, Zilhão](https://arxiv.org/abs/2407.03395), would be a real advance. Its absence leaves everpresent Λ excluded in its standard form. The claim that only one sign of Λ survives in causal sets ([Tsilioukas](https://arxiv.org/abs/2611.06102)) is a single-author preprint and has not been checked.

The calculations that would most change the picture, in order of leverage:

1. **A rigorous direct-integral version of the CLPW algebra over a range of Λ.** V_ξ, β and the background all depend on Λ, so beyond linear order the object is a direct integral of different backgrounds, not one crossed product. This would test the claimed trace divergence at Λ → 0⁺ and decide whether a normalizable state forces Λ_min > 0.
2. **A 4D analogue of the Etkin–Rassouli result.** Showing that a 4D boundary or observer action *is* an HT clock would turn Postulate 2 from an identification into a derivation.
3. **An FRW version.** Following Chen–Penington's intrinsic clocks ([Chen & Penington](https://arxiv.org/abs/2406.02116)) and Speranza's intrinsic observer ([Speranza](https://arxiv.org/abs/2504.07630)), check whether unimodular time can serve as the clock when the background is not de Sitter. This is what DESI-era cosmology needs.
4. **A full likelihood for any revised stochastic-Λ model** on DESI DR2 BAO, Pantheon+/Union3/DES-Dovekie supernovae and full CMB perturbations, with seeds marginalized. The background screen here is not a Bayesian evidence.

On the early-universe side, the bridges that compete with this one are in worse shape. Their falsifiers are already in hand: the CPT-universe tilt is 5.3σ from ACT, and bare dimensional reduction is 8.7σ from ACT. The live observational discriminants for origin theories are r and n_s. CMB-S4 lost DOE/NSF support in July 2025 ([Science](https://www.science.org/content/article/u-s-abandons-hunt-signal-cosmic-inflation)), and LiteBIRD now targets JFY2036 with δr < 0.002 ([LiteBIRD SPIE 2026](https://ntrs.nasa.gov/api/citations/20260008581/downloads/SPIE2026Aizawa.pdf)). A Starobinsky-class r ≈ 0.003 is therefore unlikely to be decided before the mid-2030s. The Simons Observatory, fully online since late 2026, together with SPT and ACT, is the near-term route to settling n_s between 0.968 and 0.974.

## Conclusion

The search for a minimal bridge produced a sharper map more than a new cosmology. The one structural link that closes is real: the variable conjugate to Λ can serve as the clock that makes de Sitter entropy well defined, and the first law balances exactly. But it does not explain where the universe, its low-entropy start, or the value of Λ came from. Its natural fluctuations are smaller than everpresent Λ needs by a factor equal to the de Sitter entropy itself, about 10¹²². That factor is the most informative result of the exercise. It measures exactly how far a semiclassical observer-algebra description sits from any mechanism in which spacetime discreteness sets Λ. It also shows that "Λ ~ 1/√V", "S_dS ~ 10¹²²" and "Ω_Λ ~ 1 today" are one coincidence written three ways, not three clues.

The practical consequence is a clear division of labour. The conserved-Λ reading is now a falsifiable statement tied to an operational quantity: it stands or falls with whether DESI-type evolution reaches 5σ. The open theoretical question has moved. It is no longer whether observers and unimodular clocks can be identified (at linear order they can). It is whether any consistent quantum dynamics lets Λ vary by order one per Hubble time while respecting a generalized second law that, in this algebra, pushes Λ only downward. A dissipative unimodular model that generates positive Λ and also obeys that law would be the first genuinely new bridge between the origin of time and the dark energy we observe.

*Note on sources and corrections.* The six survey notes behind this report were written while arXiv was unreachable. Every arXiv citation was later checked against the arXiv API and full texts, and corrected values were used throughout. Five citations had wrong IDs or authors:

- The 2D closed-universe paper is [2402.00098](https://arxiv.org/abs/2402.00098), not 2402.00274.
- The Gautason et al. Page-curve paper is [2004.00598](https://arxiv.org/abs/2004.00598), not 2004.14944.
- [gr-qc/0611007](https://arxiv.org/abs/gr-qc/0611007) is by E. Anderson, not Kiefer.
- [2306.01837](https://arxiv.org/abs/2306.01837) is by Jensen, Sorce and Speranza.
- [2405.00114](https://arxiv.org/abs/2405.00114) is by De Vuyst, Eccles, Höhn and Kirklin.

The bridge derivations and the DESI test in this report are this project's own calculations. They have not been independently reproduced or peer reviewed. The novelty searches covered arXiv abstracts only.
