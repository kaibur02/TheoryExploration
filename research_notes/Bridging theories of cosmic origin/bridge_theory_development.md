# Bridge theory development: is the CLPW observer clock the unimodular clock, and does that give everpresent Λ ~ H²?

Status labels used throughout: **[ESTABLISHED]** = in the cited primary literature; **[DERIVED HERE]** = derived or computed in this note (sympy/numpy code in `bridge_calc.py`, full printed output in `bridge_calc_output.txt`, machine-readable numbers in `bridge_calc_results.json`, all in this folder); **[CONJECTURE]** = proposed, not derived. Units: ℓ_P² = ħG/c³ (non-reduced), ħ = c = 1 unless shown. Date of work: Dec 2026. Primary sources were read from arXiv full texts or the export.arxiv.org API in this session, unless marked "(canonical; not re-opened)".

**One-paragraph verdict (read first).** The proposed bridge only partly works, and the part that works is not the part that was hoped for.
- **What works [DERIVED HERE]:** at linear order in 4D de Sitter, the Henneaux–Teitelboim (HT) unimodular sector supplies a legitimate CLPW observer clock, with Hamiltonian H_U = (Λ−Λ₀)V_ξ/(8πG), where V_ξ = 4πℓ³/3 is the 4-volume swept per unit static time. The extended de Sitter first law then gives exactly the identity CLPW need, −β⟨H_U⟩ = δ(A/4G). Requiring this clock energy to be bounded below is the same as requiring Λ to be bounded below.
- **What fails:** the CLPW maximum-entropy state then gives Λ only a thermal spread δΛ/Λ = 1/S_dS ≈ 3×10⁻¹²³. Extended to many Λ sectors (Witten 2023), it gives the Baum–Hawking weight e^{3π/GΛ}, which pushes Λ toward 0⁺. Neither is Sorkin's everpresent spread δΛ/Λ ~ O(1). Everpresent Λ needs an independent discreteness postulate whose fluctuations are about S_dS ~ 10¹²² times larger and lie outside CLPW's G → 0 regime. Its standard phenomenological realization ("Model 1") is excluded by DESI DR2 BAO alone in my background-level test, with Δχ² ≥ 87 for the best of 327 universe-like realizations.
- **The "√N₄ ~ S_horizon" identity is 4D dimensional analysis [DERIVED HERE].** It is exact only for Euclidean de Sitter, where √N/S_dS = √(8/3). For the real causal past of a present-day observer, √N₄ ≈ 0.08–0.11 × the horizon entropies.
- **Prior art.** Ng & van Dam already combined unimodular conjugacy, Baum–Hawking and causal-set Poisson noise (1990/2001), and Das–Nasiri–Yazdi (2023) derived δΛ from a Gaussian unimodular wavefunction. What appears new here is (i) the explicit H_U ↔ CLPW-clock map, with the first-law check and the 1/S_dS result, and (ii) the DESI DR2 test of everpresent Λ.

---

## Q1. Novelty: what already exists (2018–2026 and earlier), and what is genuinely new?

### Takeaway
Most of the proposed chain is already in the literature: Λ–4-volume conjugacy (HT, Unruh 1989), everpresent Λ from that conjugacy plus Poisson noise (Sorkin; Ng–van Dam 1990/2001; Das–Nasiri–Yazdi 2023), the link between the causal-set and holographic routes to Λ ~ H² (Ng 2017; Arzano–Kephart–Ng 2006), and observer algebras summed over different Λ (Witten 2023). I found **no paper that identifies the 4D CLPW/crossed-product observer clock with HT unimodular time**. The closest is a 2026 JT-gravity paper that rewrites a boundary theory as a (0+1)-d HT "observer action".

### Cited Findings
- **Sorkin-type heuristic, as made explicit by Das–Nasiri–Yazdi (DNY 2023).** The uncertainty relation is "(δΛ/8πG)·δV ≥ ħ/2". With Poisson δV = √N/ρ_cs and a minimum-uncertainty Gaussian wavefunction, "δΛ = 4π(ℓ_p/ℓ_cs)² (1/√V)", where ℓ_cs = ρ_cs^{-1/4}. DNY add that "if by conjugacy one means the existence of a commutation relation like [Λ,V] ~ 1 in a canonical analysis, then there is currently no proof available". They call the derivation "not rigorous… a well motivated conjecture". The mean of Λ is set to zero by assumption ("does not stem from any fundamental aspect"). — [DNY, Aspects of Everpresent Λ (I), arXiv:2304.03819](https://arxiv.org/abs/2304.03819)
- **DNY Model 1** (after Ahmed–Dodelson–Greene–Sorkin). Λ(x) is assigned to the past light cone of x: Λ ~ 𝒩(0, 8πα/√V), with α ≡ ½(ℓ_p/ℓ_cs)². The update rule is Λ(x_n) = [Λ(x_{n−1})V(x_{n−1}) + 8πα√ΔV_n ξ_n]/V(x_n). Only the first Friedmann equation is used. — [arXiv:2304.03819](https://arxiv.org/abs/2304.03819); [Ahmed, Dodelson, Greene, Sorkin, astro-ph/0209274](https://arxiv.org/abs/astro-ph/0209274)
- **Ng & van Dam (PRL 65, 1972 (1990); IJMPD 2001), as summarized by Ng (2017).** They start from the HT action and conclude "Λ/G and V are conjugate to each other… δVδΛ/G ~ 1". Following Baum and Hawking, the Euclidean vacuum functional is Z ≈ ∫dμ(Λ) exp(3π/GΛ), so "Λ = 0 dominates the path integral… if it does [fluctuate], it fluctuates about Λ = 0 over positive values". Causal-set δV ~ ℓ_P²√V then gives "Λ ~ δΛ ~ V^{-1/2} ~ H²". The same paper reaches Λ ~ H² from holographic spacetime foam and says the two methods "agree with each other". — [Ng, arXiv:1706.04287](https://arxiv.org/abs/1706.04287); [Arzano, Kephart, Ng, gr-qc/0605117](https://arxiv.org/abs/gr-qc/0605117)
- **Sorkin (2005)** argues that the quantum-gravity discreteness scale "cannot be much larger than the Planck length", because otherwise the Λ fluctuations would be too small. — [gr-qc/0503057](https://arxiv.org/abs/gr-qc/0503057)
- **CLPW (2022)**
  - Static-patch algebra, operators dressed to an observer, type II₁.
  - Observer model: "H_obs = q… it is physically sensible to assume that the energy of the observer is non-negative, so we will assume that q ≥ 0". The constraint is Ĥ = H + q, "a reasonable model in the limit G_N → 0".
  - Maximum-entropy state: Ψ_dS tensored with "a thermal energy distribution p(q) = β_dS e^{−β_dS q}".
  - The entropy formula uses the fact that an object of energy E at the centre "reduces A_hor/4G_N… by βE".
  - [arXiv:2206.10780](https://arxiv.org/abs/2206.10780)
- **Witten (2023), "A background independent algebra"**
  - Observer-worldline algebra, with the Hartle–Hawking state as a universal maximum-entropy state.
  - §4.2 treats "de Sitter vacua with different values of the cosmological constant" and finds p_α = (1/Z) exp(A_α/4G − β_α m). With this, S(ρ_max,α) = A_α/4G − β_α m − log Z.
  - Λ here labels superselection sectors. It is **not** a canonical variable with a conjugate clock.
  - [arXiv:2308.03663](https://arxiv.org/abs/2308.03663)
- **Etkin & Rassouli (Jan 2026), JT gravity.** "The vacuum cosmological constant becomes a top form degree of freedom conjugate to spacetime volume, thereby defining a notion of bulk physical time… the resulting boundary theory can itself be rewritten as an observer action, equivalently a (0+1)-dimensional HT theory". This is the closest prior art to "observer clock = unimodular clock", but it is 2D and holographic, not the 4D CLPW static patch. — [arXiv:2601.07911](https://arxiv.org/abs/2601.07911); Page–Wootters with unimodular time in JT: [arXiv:2501.17213](https://arxiv.org/abs/2501.17213)
- **Λ as a conserved charge with a first law.** "Cosmological constant… is the charge of global part of the gauge symmetry… we introduce its conjugate chemical potential, and prove the generalized first law… including variation of cosmological constant" — [Chernyavsky & Hajian, arXiv:1710.07904](https://arxiv.org/abs/1710.07904). The coefficient of δΛ in the first law is an effective (thermodynamic) volume from the Killing potential — [Kastor, Ray, Traschen, arXiv:0904.2765](https://arxiv.org/abs/0904.2765)
- **Observer-clock variants.** A generalized observer Hamiltonian |π| (forward- and backward-running clocks) still gives a type II₁ factor — [Han & Hu, arXiv:2610.14175](https://arxiv.org/abs/2610.14175). Covariant observers in dS — [arXiv:2511.00622](https://arxiv.org/abs/2511.00622). Intrinsic clocks in cosmology — [Chen & Penington, arXiv:2406.02116](https://arxiv.org/abs/2406.02116); [Speranza, arXiv:2504.07630](https://arxiv.org/abs/2504.07630)
- **Quantum unimodular cosmology, 2024–2026.** Unitarity in unimodular time in dS — [Gielen & Neves, arXiv:2412.01907](https://arxiv.org/abs/2412.01907). HT in Regge calculus — [Gielen & Ried, arXiv:2610.03479](https://arxiv.org/abs/2610.03479). "Self-adjointness… incompatible with a negative cosmological constant" — [Yamashita, arXiv:2602.19704](https://arxiv.org/abs/2602.19704). Classicality lower bound on Λ (~7×10¹¹ GeV) — [Afshordi & Magueijo, arXiv:2209.07914](https://arxiv.org/abs/2209.07914). Post-selection with unimodular time giving apparent acceleration — [Davies & Magueijo, arXiv:2606.02514](https://arxiv.org/abs/2606.02514)
- **Sign of Λ in causal sets.** A Nov 2026 preprint claims that the "everpresent cosmological constant… assumes that the mean topological charge vanishes. We show that it does not… Only one sign survives". It is a single-author preprint and I did not check it beyond the abstract. — [Tsilioukas, arXiv:2611.06102](https://arxiv.org/abs/2611.06102)
- **Searches run on the export.arxiv.org API this session** (abstract-field queries):
  - `unimodular AND "crossed product"`, `unimodular AND "von Neumann"`, `unimodular AND "type II"`: only unrelated maths hits.
  - `"cosmological constant" AND "crossed product"`: 0 hits.
  - `"cosmological constant" AND "type II" AND observer`: no relevant hits.
  - `unimodular AND "thermodynamic volume"`: 0 hits.
  - `"causal set" AND DESI`: 0 hits.
  - `everpresent`: the 2017 and 2023 papers plus the 2026 Tsilioukas preprint; no DESI-era fit.
  - A general web search also found no paper combining all three ideas.

### Inferences
- **Not new:** (a) Λ–V conjugacy; (b) δΛ ~ 1/√V from a Gaussian unimodular wavefunction with Poisson width (DNY 2023 §3; Ng–van Dam earlier); (c) "the causal-set route and the holographic route both give Λ ~ H²" (Ng 2017; AKN 2006); (d) observer algebras with several Λ values weighted by e^{A/4G} (Witten 2023 §4.2); (e) Λ as a conserved top-form charge with a first law (Chernyavsky–Hajian 2017; KRT 2009 for the volume coefficient).
- **Apparently new [DERIVED HERE]:**
  1. Writing the HT zero mode, restricted to the 4D static patch, as a CLPW clock: H_U = (Λ−Λ₀)V_ξ/8πG, conjugate clock T/V_ξ.
  2. Checking that the extended first law reproduces CLPW's −β⟨H_obs⟩ = δA/4G for this clock.
  3. The thermal-clock result δΛ/Λ = 1/S_dS, and the resulting factor of about S_dS ≈ 10¹²² between the "CLPW-natural" spread and the everpresent spread.
  4. The statement that a continuous unimodular Λ reaching 0⁺ makes the summed trace diverge, so there is no normalizable maximum-entropy state.
  5. The O(1) numbers for the real causal past (Q3).
  6. The background-level DESI DR2 test of everpresent Λ (Q4).
- Novelty claims are limited by search coverage. The API searches only cover abstracts, so a paper that makes the identification only in its body text would be missed. Item 1 could be considered "folklore" by algebraists, but I found no written source.

### Gaps
- I could not open Henneaux & Teitelboim (PLB 222, 195, 1989) or Unruh (PRD 40, 1048, 1989), which are pre-arXiv. Their content is used here in the standard form quoted by Ng 2017, DNY 2023 and Gielen–Ried 2026.
- The Ng–van Dam 1990/2001 originals were not opened; the content is taken from Ng's 2017 summary.
- Tsilioukas 2611.06102 (sign of Λ) was not checked beyond the abstract.

---

## Q2. Derivation: action, commutator, Page–Wootters conditioning, crossed product, and whether "observer energy bounded below" means "Λ ≥ 0"

### Takeaway
At linear order, the HT unimodular sector is exactly a CLPW-type clock [DERIVED HERE]. Its "energy" is H_U = V_ξ(Λ−Λ₀)/8πG, its conjugate is unimodular time divided by V_ξ, and the dS first law makes it shift the horizon entropy exactly as CLPW's observer energy does. II₁ (rather than II_∞) then requires a Λ-spectrum bounded below. Λ ≥ 0 is not derived: a horizon (Λ > 0) is a precondition of the static-patch construction. The CLPW maximum-entropy state then gives Λ a thermal spread δΛ/Λ = 1/S_dS, about 10¹²² times smaller than everpresent Λ needs.

### Cited Findings
- HT action, as written by Ng: S′ = −(1/16πG)∫[√g(R+2Λ) − 2Λ∂_μT^μ] d³x dt (Ng's sign conventions). The equation of motion is √g = ∂_μT^μ, and "Λ/G plays the role of 'momentum' conjugate to the 'coordinate' ∫d³x T⁰, the spacetime volume V". Integrating over T^μ gives δ(∂_μΛ), so Λ is constant. — [Ng, arXiv:1706.04287](https://arxiv.org/abs/1706.04287)
- HT time is a boundary variable "whose difference between hypersurfaces measures the enclosed 4-volume" — [Gielen & Ried, arXiv:2610.03479](https://arxiv.org/abs/2610.03479)
- CLPW constraint Ĥ = H + H_obs; the observer Hilbert space is L²(ℝ₊); a maximum-entropy state exists; S(semiclassical) = S_gen + const — [arXiv:2206.10780](https://arxiv.org/abs/2206.10780). Witten's crossed product of type III₁ by its modular group is type II_∞ — [arXiv:2112.12828](https://arxiv.org/abs/2112.12828). Jensen–Sorce–Speranza: compact regions with an observer give II₁, "conjectural states whose modular flow is geometric" — [arXiv:2306.01837](https://arxiv.org/abs/2306.01837)
- **Witten (2023) on the type of the observer algebra.** "If the spacetime region causally accessible to the observer includes a complete Cauchy hypersurface, then one expects that [the algebra] is of Type I". He also notes that Ψ_HH may be a weight (unnormalizable), not a state. — [arXiv:2308.03663](https://arxiv.org/abs/2308.03663)

### Inferences (step-by-step derivation)

**Step 1. Action and constraints [ESTABLISHED, standard form; signs as in DNY/HT, c=1].**
S_HT = (1/16πG)∫d⁴x √−g (R − 2Λ) + (1/8πG)∫d⁴x Λ ∂_μT^μ + S_matter.
- Varying Λ gives ∂_μT^μ = √−g.
- Varying T^μ gives ∂_μΛ = 0.
- Varying g gives G_μν + Λg_μν = 8πG T_μν.
- With T(Σ) ≡ ∫_Σ d³x T⁰, T(Σ₂) − T(Σ₁) = ∫_{Σ₁}^{Σ₂} √−g d⁴x = 4-volume between the slices.

Dimensions:
- [Λ] = L⁻² and [T] = L⁴ (x⁰ = ct).
- Restoring c, the second term is (c³/8πG)∫Λ dT, and [c³/G]·L² = kg s⁻¹·m² = J·s = [ħ]. ✓

**Step 2. Canonical pair and commutator [ESTABLISHED structure; units DERIVED HERE].**
- The Λ-term is ∫dt (Λ/8πG) dT/dt, after the spatial divergence is dropped on closed or fast-falling slices. So p_T = Λ/(8πG) is conjugate to the zero mode T.
- Quantum version: [T̂, Λ̂] = 8πiħG/c³ = 8πi ℓ_P², with units L⁴·L⁻² = L² ✓. Numerically 8πℓ_P² = 6.57×10⁻⁶⁹ m².
- Robertson bound: ΔT·ΔΛ ≥ 4πℓ_P². This is the DNY form (δΛ/8πG)δV ≥ ħ/2.
- Caveat: only the zero mode T is canonical. Local "T(x)" is pure gauge (T^i is unconstrained). So the variable conjugate to Λ is the global slab volume, not the volume of an observer's past light cone.

**Step 3. Hamiltonian constraint and Page–Wootters [ESTABLISHED structure].**
- With lapse N, the HT super-Hamiltonian is H_⊥^{(0)} + √h·p_T ≈ 0. Here H_⊥^{(0)} is the Λ = 0 GR+matter constraint and p_T is spatially constant.
- Smeared: C[N] = H^{(0)}[N] + p_T·V_N ≈ 0, where V_N ≡ ∫d³x N√h. The clock advances as dT/dt = V_N.
- Page–Wootters: physical states Ψ = ∫dT |T⟩ ⊗ |ψ(T)⟩ solve Ĉ Ψ = 0. The conditional state ψ(T) = ⟨T|Ψ⟩ obeys iħ ∂_Tψ = (Ĥ^{(0)}/V_N) ψ, which is the Unruh-type Schrödinger equation with Λ as "energy" (sign conventions vary).
- Λ̂ commutes with Ĉ and is a constant of motion. Its distribution |c(Λ)|² is independent of the clock reading T.
- **Consequence [DERIVED HERE]:** HT quantum mechanics gives a spread in Λ, not a time-varying Λ. Any "everpresent" time dependence must come from outside HT unitary dynamics, such as stochastic causal-set growth.

**Step 4. Restrict to the dS static patch [DERIVED HERE].**
- Metric: ds² = −f dt² + dr²/f + r²dΩ², with f = 1 − r²/ℓ², ℓ² = 3/Λ. Then N_ξ√h = r² sinθ.
- V_ξ ≡ ∫_0^ℓ 4πr² dr = 4πℓ³/3 (sympy-checked). This equals the "thermodynamic volume" of the dS static patch (cf. KRT 2009).
- So unimodular time on the patch runs linearly in Killing time: T_patch = V_ξ·t.
- Over one Euclidean thermal period β = 2πℓ: β·V_ξ = (8π²/3)ℓ⁴ = Vol(S⁴) (sympy: β V_ξ − Vol(S⁴) = 0).
- The boost constraint gains the term H_U ≡ p_T V_ξ = ΛV_ξ/(8πG). On the background value Λ₀ this equals T_GH·S_dS = √3/(2G√Λ) (sympy-checked).
- Split Λ̂ = Λ₀ + δΛ̂. The c-number part is absorbed into the background dS boost generator H. What remains is
  Ĥ_total = H + H_obs + Ĥ_U, with Ĥ_U = V_ξ δΛ̂/(8πG),
  where H_U and its conjugate clock variable T/V_ξ (≈ static time) have exactly the form of CLPW's (q, p ≈ −t) observer.

**Step 5. The entropy consistency check [DERIVED HERE, exact at linear order].**
- CLPW's identification S_alg = S_gen + const uses δ(A/4G) = −β⟨H_obs⟩ (their eq. 3.27, Schwarzschild–dS).
- For the unimodular clock: dS_dS/dΛ = −3π/(GΛ²), and −βV_ξ/(8πG) = −πℓ⁴/(3G) = −3π/(GΛ²). Sympy: βV_ξ/(8πG) + dS/dΛ = 0. So δ(A/4G) = −β⟨Ĥ_U⟩ exactly.
- This is the dS first law with varying Λ. Its content is known from black-hole chemistry (KRT 2009; Chernyavsky–Hajian 2017). The new step is reading it as the CLPW clock condition.
- **Conclusion:** at linear order, a unimodular δΛ is entropically indistinguishable from an observer's energy. The CLPW construction (crossed product of the static-patch type III₁ algebra by the boost/modular flow, with clock Ĥ_U) goes through formally unchanged.

**Step 6. "Energy bounded below" ↔ Λ [DERIVED HERE].**
- CLPW get II₁ by projecting onto H_obs ≥ 0. Without the projection, the crossed product is II_∞ (Witten 2112.12828).
- With Ĥ_U = V_ξδΛ̂/8πG, II₁ requires spec(Λ̂) bounded below (Λ ≥ Λ_min for any finite Λ_min). The choice Λ_min = 0 is not forced; any lower bound works.
- The physical reason to require Λ > 0 is different: for Λ ≤ 0 there is no cosmological horizon and no static patch. The observer's causally accessible region then contains a Cauchy surface, so the algebra is expected to be type I (Witten 2023).
- So Λ > 0 is a precondition of the construction, not an output. Han–Hu's |π| clock (II₁ with both clock orientations) shows that boundedness of the Hamiltonian, not the sign of the momentum, is what matters.
- This agrees with, but does not derive, independent 2022–2026 statements that a quantum unimodular universe prefers Λ > 0 (Afshordi–Magueijo; Yamashita 2602.19704).

**Step 7. Maximum-entropy state ⇒ Λ distribution [DERIVED HERE].**
- CLPW's Ψ_max has p(q) = βe^{−βq}. For q = Ĥ_U this means p(δΛ) ∝ exp(−βV_ξδΛ/8πG) = exp(δS_dS) to linear order. It is the linearization of Witten's sector weight e^{A/4G}.
- Thermal widths: σ_{H_U} = 1/β, so σ_Λ = 8πG/(βV_ξ) and σ_Λ/Λ = GΛ/(3π) = 1/S_dS (sympy-checked). For Λ_obs this is 1/3.3×10¹²² = 3.0×10⁻¹²³.
- The conjugate clock spread is then δT ~ βV_ξ = Vol(S⁴), the whole Euclidean 4-volume, so the clock is as poor as CLPW's thermal observer.
- **Sorkin vs CLPW.** Evaluated on S⁴, Sorkin/DNY's δΛ = 4π(ℓ_P/ℓ_cs)²/√V gives δΛ/Λ = √6/3 ≈ 0.816 (ℓ_cs = ℓ_P). The ratio of the everpresent spread to the CLPW thermal spread is √6π/(GΛ) = 0.816·S_dS ≈ 2.7×10¹²².
- So **the observer-algebra clock does not produce everpresent Λ.** It produces Λ fluctuations 10¹²² times smaller, which is the standard δT ~ V uncertainty, not the δT ~ √N ℓ_P⁴ Poisson one.

**Step 8. Global (non-linear) extension [DERIVED HERE, heuristic].**
- Summing CLPW algebras over a continuum of Λ sectors with Witten's normalization gives tr 1 = ∫dΛ μ(Λ) e^{3π/(GΛ)}. This diverges at Λ → 0⁺ unless μ vanishes there faster than e^{−3π/GΛ} or Λ ≥ Λ_min > 0.
- So a continuous, dynamical unimodular Λ reaching 0⁺ removes the finite trace. The algebra is then only semifinite: no normalizable maximum-entropy state, matching Witten's remark that Ψ_HH may only be a weight.
- The GSL in this algebra favours δΛ < 0 (entropy rises as Λ falls). This is the Baum–Hawking/Coleman direction already used by Ng–van Dam. Upward O(Λ) fluctuations, which everpresent Λ needs half the time, cost ΔS ≈ −S_dS·δΛ/Λ ~ −10¹²² and are weighted by e^{−10¹²²} in any e^{S_gen}-weighted (CLPW/HH) state.

**Step 9. What the √N₄ ~ S identity really is [DERIVED HERE].**
- In 4D, any 4-volume V and area A built from a single length ℓ satisfy √V ∝ A. Exact de Sitter values: Λ²·Vol(S⁴) = 24π² (no G, no ħ), and √(Vol(S⁴)/ℓ_P⁴)/S_dS = √(8/3) = 1.633.
- Everpresent Λ with ℓ_cs = ℓ_P predicts Λ ~ 4π/√V, which also contains no Planck length: ħG cancels between the uncertainty relation (8πħG) and the Poisson width (ℓ_P²√V).
- The "10⁻¹²² prediction" is therefore equivalent to "Λ ~ H² today", i.e. the coincidence that Ω_Λ ~ O(1). The Planck scale enters only through α = ½(ℓ_P/ℓ_cs)², which must be O(10⁻²). This explains why holographic DE (CKN, L = H⁻¹), Padmanabhan's N_sur and everpresent Λ all give ρ_Λ ~ M_P²H². It is dimensional analysis plus one postulate each (CKN bound, N_sur = N_bulk, Poisson noise), not a shared mechanism.

### Gaps
- The restriction of HT's global T to a static patch (Step 4) is a choice. HT's canonical T is the whole-slab 4-volume, and a single observer cannot access it in finite time.
- Steps 4–7 are linear in δΛ. V_ξ, β and the background dS all depend on Λ, so the crossed product over a finite Λ-range is a direct integral of different backgrounds, not one crossed product.
- No FRW (non-dS) version of the construction exists. Chen–Penington and Speranza use intrinsic clocks (inflaton), not unimodular time.

---

## Q3. O(1) coefficients: V₄ of the causal past, ℓ_P²/√V₄ vs Λ_obs, √N₄ vs horizon entropies

### Takeaway
For Planck 2018 ΛCDM [DERIVED HERE]:
- 4-volume of the causal past of here-now: V₄ = 0.1229 H₀⁻⁴ = 4.37×10¹⁰³ m⁴, so √N₄ = √V₄/ℓ_P² = 2.53×10¹²¹.
- Λ_obs·√V₄ = 0.72: Λ_obs = 0.72 ℓ_P²/(ℓ_P²√V₄), so the everpresent scaling holds to better than O(1).
- In DNY's convention, the observed Λ is a 1σ draw if α = 0.0286, i.e. ℓ_cs ≈ 4.2 ℓ_P. Nothing in the theory fixes α.
- √N₄ is 0.076 S_dS, 0.084 S_event and 0.112 S_apparent: the "identity" is off by a factor of about 9–13 for the real causal past, against √(8/3) for Euclidean dS.

### Cited Findings
- Planck 2018 base ΛCDM (TT,TE,EE+lowE+lensing): H₀ = 67.36 km/s/Mpc, Ω_m = 0.3153, age 13.797 ± 0.023 Gyr — [Planck 2018 VI, arXiv:1807.06209](https://arxiv.org/abs/1807.06209) (canonical; inputs used as given)
- DNY quote "H₀⁴V = 0.033" for a zero-dark-energy universe, and use α = 0.005–0.015 in simulations — [arXiv:2304.03819](https://arxiv.org/abs/2304.03819)
- Holographic DE: with L = H⁻¹, "w = 0… strongly disfavored" — [Hsu, hep-th/0403052](https://arxiv.org/abs/hep-th/0403052). With L = event horizon, w = −0.90 for Ω_Λ = 0.73 — [Li, hep-th/0403127](https://arxiv.org/abs/hep-th/0403127). Padmanabhan's N_sur: "dV/dt = (N_sur − N_bulk)" — [arXiv:1206.4916](https://arxiv.org/abs/1206.4916)

### Inferences (computation; code `bridge_calc.py` §B–C, output `bridge_calc_output.txt`)

Method:
- V₄ = (4π/3)∫₀^{τ₀} dτ a⁴(τ₀−τ)³. This is the comoving ball of the past light cone integrated over conformal time, i.e. the 4-volume of J⁻(here, now) from the big bang, as in DNY eq. 34.
- Computed on a 200,001-point ln a grid from a = 10⁻⁹. Radiation: Ω_γh² = 2.4728×10⁻⁵, N_eff = 3.044, massless ν.
- Validation: the computed age is 13.795 Gyr (Planck: 13.797). For the matter + radiation universe, H₀⁴V = 0.0338, which matches DNY's 0.033 and the analytic EdS value (4π/3)·2⁴·B(9,4) = 0.03385.

Key code (excerpt):
```python
lna = np.linspace(np.log(1e-9), 0.0, 200001); a = np.exp(lna)
dtau_dlna = 1/(a*E(a))                         # E = H/H0, flat LCDM + radiation
tau = cumulative_trapezoid(dtau_dlna, lna, initial=0) + 1e-9/np.sqrt(Or0)
V4_H0 = (4*np.pi/3)*trapezoid(a**4*(tau[-1]-tau)**3*dtau_dlna, lna)   # units H0^-4
```

| Quantity [DERIVED HERE] | Value |
|---|---|
| V₄ (causal past, ΛCDM) | 0.12287 H₀⁻⁴ = 4.3705×10¹⁰³ m⁴ |
| √N₄ = √V₄/ℓ_P² (ℓ_cs = ℓ_P) | 2.531×10¹²¹ (N₄ = 6.41×10²⁴²) |
| Λ_obs = 3Ω_ΛH₀²/c² | 1.0890×10⁻⁵² m⁻²; Λℓ_P² = 2.845×10⁻¹²² |
| ℓ_P²/√V₄ (dimensionless) | 3.951×10⁻¹²² |
| Λ_obs·√V₄ | **0.720** |
| α giving Λ_obs = 1σ of 𝒩(0, 8πα/√V₄) | **0.0286** → ℓ_cs/ℓ_P = 1/√(2α) = **4.18** |
| Λ_obs·√V for V = H₀⁻⁴ / (4π/3)H₀⁻³·ct₀ | 2.05 / 4.10 (choice of V matters at factor ~6) |
| S_dS = 3π/(Λℓ_P²) | 3.313×10¹²² |
| S_apparent = πc²/(H₀²ℓ_P²) | 2.268×10¹²² |
| S_event (R_EH = 1.150 c/H₀) | 2.999×10¹²² |
| S_particle (R_PH = 3.179 c/H₀) | 2.292×10¹²³ |
| √N₄/S_dS; √N₄/S_AH; √N₄/S_EH | **0.0764; 0.1116; 0.0844** |
| Euclidean dS exact: √N/S_dS | √(8/3) = 1.633 |

Interpretation:
- **"Λ ~ ℓ_P²/√V₄ in Planck units" holds to within a factor 0.72** for the causal past. This is the everpresent-Λ success, and it is equivalent to Ω_Λ ~ O(1) today.
- **"√N₄ ~ S_horizon" holds only to an order of magnitude** (factor ≈ 1/13 to 1/9). The causal past of a present observer has about 1/460 of the 4-volume of the full Euclidean de Sitter 4-sphere, Vol(S⁴) = 24π²/Λ² = 56.2 H₀⁻⁴ for Ω_Λ = 0.685.
- **What fixes the coefficient:** nothing in the theory.
  - In DNY's minimal-uncertainty derivation α = ½(ℓ_P/ℓ_cs)², with ℓ_cs a free discreteness scale.
  - The observed value needs ℓ_cs ≈ 4ℓ_P at 1σ, or ≈ 7ℓ_P for DNY's typical α = 0.01. In that case the observed Λ is a 2.9σ draw in the frozen version (Q4).
  - Sorkin's 2005 argument (ℓ_cs not ≫ ℓ_P) is consistent with this but does not fix it.
  - A further O(1)–O(6) ambiguity comes from the choice of V: causal past, H⁻⁴, or Hubble volume × age.

### Gaps
- Massive neutrinos (Σm_ν ≈ 0.06 eV) were neglected. They change V₄ by ≪ 1%, which is irrelevant at the O(1) level.
- The 4-volume of the observer's full causal diamond (including the future) diverges for Λ > 0 eternal futures. Only the past was computed.

---

## Q4. Consequences and tests: w(z) statistics vs DESI DR2, the CMB problem, and whether the observer framing helps

### Takeaway
I ran a background-level test using DESI DR2 BAO plus the CMB compressed prior (θ*, ω_b, ω_bc) that DESI itself uses [DERIVED HERE]. The pipeline reproduces DESI's ΛCDM and w₀w_a results (Δχ² = −8.56 vs DESI's −8.0). In it, everpresent-Λ Model 1 is excluded:
- Only 2.5×10⁻⁵ to 5.2×10⁻³ of realizations look like our universe today (0.64 < h < 0.72, 0.62 < Ω_Λ0 < 0.76).
- Of the 327 that do (summed over α values and start epochs), none comes within Δχ² = 87 of ΛCDM on DESI BAO alone, and none within Δχ² ≈ 750 once θ* is included.
- Their apparent CPL parameters do land in DESI's quadrant (w₀ > −1, w_a < 0) about 50–65% of the time, but CPL never describes them well.

The observer-algebra reading does not suppress the fluctuations selectively. Its consistent version (a conserved Λ) removes them entirely: a pure w = −1 cosmological constant, with no DESI signal and no CMB problem.

### Cited Findings
- **DESI DR2 BAO** (Table IV), e.g. LRG1 z = 0.510: D_M/r_d = 13.588 ± 0.167, D_H/r_d = 21.863 ± 0.425, r = −0.459. Seven tracers, 13 numbers.
  - Early-universe prior μ(θ*, ω_b, ω_bc) = (0.01041, 0.02223, 0.14208), covariance given in App. A eq. 36.
  - DESI + (θ*, ω_b, ω_bc)_CMB: "w₀ = −0.43 ± 0.22, w_a = −1.72 ± 0.64", "Δχ²_MAP… −8.0… 2.4σ".
  - DESI + CMB: w₀ = −0.42 ± 0.21, w_a = −1.75 ± 0.58, 3.1σ.
  - With Pantheon+/Union3/DESY5: 2.8σ/3.8σ/4.2σ, e.g. DESY5 w₀ = −0.752 ± 0.057, w_a = −0.86 (+0.23/−0.20).
  - BAO-only ΛCDM: Ω_m = 0.2975 ± 0.0086.
  - [DESI DR2 Results II, arXiv:2503.14738](https://arxiv.org/abs/2503.14738)
- **Later dataset dependence.** DES-Dovekie recalibration gives 3.2σ — [arXiv:2511.07517](https://arxiv.org/abs/2511.07517). The preference "no longer requires a dynamical dark energy" when low-z SNe are excluded — [arXiv:2512.10585](https://arxiv.org/abs/2512.10585). Both as summarized in `cosmological_constant_dark_energy.md`; not re-opened here.
- **Everpresent Λ vs CMB (DNY II).**
  - "For the CMB data, the χ² values for the best fit Model 1 realizations… were more than 150.0 greater than ΛCDM" (best 2495.56 vs ΛCDM 2339.0).
  - With artificial dark-energy suppression at last scattering, "χ² about 20.0 greater than ΛCDM".
  - On SNe, "16 out of 90000, or about 0.017%" of seeds beat ΛCDM. The CMB-allowed variation "is significantly smaller than what is typical for Everpresent Λ".
  - [arXiv:2307.13743](https://arxiv.org/abs/2307.13743)
- **Earlier fits.** Zwane–Afshordi–Sorkin (2017) found everpresent Λ "can fit the current cosmological observations as well as the ΛCDM model does", using pre-DESI BAO and a seed-as-parameter MCMC that DNY II criticize (their App. A, "Method 2") — [arXiv:1703.06265](https://arxiv.org/abs/1703.06265)
- **Model 1 stability.** DNY note that with "a logarithmic time step in a and a starting redshift z ~ 10⁸, the crashing fraction is almost 100% for α = 0.01" — [arXiv:2304.03819](https://arxiv.org/abs/2304.03819)

### Inferences (computation; `bridge_calc.py` §D–E)

**Pipeline validation [DERIVED HERE].**
- Setup: flat background, massless ν. z* from Hu–Sugiyama and z_d from Eisenstein–Hu, with a single calibration of r*, r_d to Planck/DESI (K* = 1.0026, K_d = 0.9747).
- ΛCDM best fit: h = 0.6854, Ω_m = 0.2969, χ² = 17.08.
- w₀w_aCDM best fit: w₀ = −0.442, w_a = −1.627, χ² = 8.52, so Δχ² = −8.56. DESI's published values are −0.43, −1.72, −8.0.
- BAO-only ΛCDM: Ω_m = 0.2972, χ² = 10.54 (DESI: 0.2975).
- So the pipeline reproduces DESI's background inference to about 0.5 in Δχ².

**Model 1 setup [DERIVED HERE].**
- Λ(V) = 8πα W(V)/V, where W is a Wiener process in the light-cone 4-volume V.
- Integrated from a = 10⁻⁸, with the earlier radiation-era volume and noise inserted analytically. A second start at a = 10⁻⁴ is DNY-like.
- ω_b and ω_bc are fixed at the CMB-prior means; h and Ω_Λ0 are outputs. Only the first Friedmann equation is used (as DNY do).

**Model 1 results [DERIVED HERE].**
- Unconditional ensembles (6,000 each): the standard deviation of Ω_Λ0 scales as ≈ 47α, matching DNY's matter-era formula ⟨Ω_Λ²⟩ = (8πα)²/(9H⁴V).
  - α ≤ 0.005: no realization has 0.6 < Ω_Λ0 < 0.8 and ⟨h⟩ ≈ 0.38.
  - α = 0.01, start 10⁻⁸: 99.8% "crash" (H² < 0), reproducing DNY's remark.
- Conditional scan (40,000 realizations per α and start; universe-like selection 0.64 < h < 0.72, 0.62 < Ω_Λ0 < 0.76):

| start a | α | survive | P(universe-like) | min χ² (BAO+θ*+ω) | min χ² BAO-only (free r_d) | P(Λ changes sign, z < 2.5) |
|---|---|---|---|---|---|---|
| 10⁻⁸ | 0.0075 | 0.27 | 4.0×10⁻⁴ (16) | 1403 | 119 | 0.38 |
| 10⁻⁸ | 0.01 | 0.002 | 2.5×10⁻⁵ (1) | 2.4×10⁵ | 221 | 1.0 |
| 10⁻⁴ | 0.0075 | 0.92 | 8.3×10⁻⁴ (33) | 2938 | 97 | 0.45 |
| 10⁻⁴ | 0.01 | 0.43 | 5.2×10⁻³ (208) | 771 | 98 | 0.66 |
| 10⁻⁴ | 0.0125 | 0.07 | 1.6×10⁻³ (62) | 2028 | 107 | 0.84 |
| ΛCDM | — | — | — | 17.1 | 10.5 | — |

  For α = 0.005 (both starts), α ≥ 0.0125 (start 10⁻⁸) and α = 0.02 (start 10⁻⁴), no universe-like realization appeared in 40,000; α = 0.015 at start 10⁻⁴ gave 7, the best at 8.6×10⁴ (BAO-only 300). See `bridge_calc_output.txt`.

- So even ignoring the CMB, DESI DR2's 13 BAO numbers alone exclude every universe-like Model 1 realization by Δχ² ≥ 87, i.e. over 9σ-equivalent for one extra parameter. The reason: Ω_Λ decorrelates over Δln a ≈ 1/3 (DNY eq. 50, ⟨Ω_Λ(λ₁)Ω_Λ(λ₂)⟩ ∝ e^{−3|λ₁−λ₂|}). Over DESI's 0.3 < z < 2.3 (Δln a ≈ 0.9), the dark-energy density therefore wanders by about σ_Ω ~ 0.3–0.5, while BAO distances are measured to about 0.5–1%.
- θ* adds χ² of hundreds to thousands, because O(0.1–0.3) dark-energy fractions near z ≈ 1100 shift r* and D_M(z*). This is the background part of DNY II's CMB problem.
- **w(z) statistics.** I fitted w₀w_aCDM to each universe-like realization's own noise-free BAO + θ*.
  - Medians across the five (start, α) cases: w₀ from −0.29 to +0.04 (16–84% ranges roughly −0.9 to +0.9); w_a from −0.86 to −0.03 (16–84% ranges reach −5 to +0.6).
  - Fraction in DESI's quadrant (w₀ > −1, w_a < 0): 0.50–0.65. Fraction also with w₀ + w_a < −1 ("phantom crossing"): 0.14–0.39.
  - In **no** case does CPL describe the realization (residual χ² > 4 in 100%).
  - Qualitatively, everpresent Λ often mimics DESI's sign pattern. Quantitatively, its amplitude is about 10× too large, and its history is too jagged for CPL.
- **The 2017 claim that everpresent Λ fits as well as ΛCDM does not survive DESI DR2 in Model 1 form.** I found no published DESI-era everpresent-Λ fit (Q1 searches). This test is background-only: no ISW, no perturbations, ω's fixed at prior means. Freeing ω_bc and ω_b for the best unconditional seeds (α = 0.001, 0.002) lowered their χ² only to ≥ 5,450, against 17 for ΛCDM.

**Frozen (central) Λ: what the observer-algebra/HT reading actually predicts [DERIVED HERE].**
- Λ is a conserved, central variable drawn once from 𝒩(0, 8πα/√V₀). Then w = −1 at all times. DESI + (θ*, ω_b, ω_bc) gives χ² identical to ΛCDM (17.1), i.e. +8.6 relative to the best w₀w_a fit, and the CMB has no early-Λ problem.
- The only prediction is the magnitude. σ(Ω_Λ0) = 23.9α, so P(|Ω_Λ0| ≥ 0.685) is:

| α | P(\|Ω_Λ0\| ≥ 0.685) |
|---|---|
| 0.002 | 1.6×10⁻⁴⁶ |
| 0.005 | 1.0×10⁻⁸ |
| 0.01 | 4.2×10⁻³ |
| 0.0286 | 0.32 |

- This is a one-number "explanation" with one free parameter (ℓ_cs): it can be tuned to fit, but nothing is predicted beyond the coincidence.
- **Falsifiable consequence:** if DESI-type evolving dark energy is confirmed at ≥ 5σ, the frozen version is falsified, because it is exactly ΛCDM at the background level.

**Can the observer framing fix the CMB problem? [DERIVED HERE / CONJECTURE]**
- (a) "Fluctuations only in the observer's causal past": that is already Model 1's V (the past light cone), so no change.
- (b) "Λ only relative to the clock": in HT/Page–Wootters, Λ̂ commutes with the constraint, so its distribution is clock-independent and there is no time variation (Q2 Step 3). This kills the early-time problem but also the late-time DESI-like behaviour.
- (c) The CLPW-weighted state suppresses upward O(1) Λ fluctuations by e^{−10¹²²} (Q2 Step 8). This gives no fluctuations at all.
- No principled intermediate exists in the formalism. DNY II's last-scattering suppression (Δχ² ≈ +20) remains ad hoc.
- [CONJECTURE] A model in which Λ updates only when the causal-set "clock" increments decohere would need a rule for decoherence events. I found none in the literature and cannot derive one.

**Arrow-of-time consequences [DERIVED HERE / CONJECTURE].**
- In the II₁ algebra the GSL follows from monotonicity of relative entropy (CPW 2022). Making Λ unimodular adds a direction: δS_gen = −β V_ξ δΛ/8πG, so entropy increases as Λ decreases. A Λ-changing process consistent with the GSL therefore relaxes Λ downward, as in Brown–Teitelboim/Abbott-type relaxation (canonical, not re-opened).
- Initial low entropy is **not** explained. [CONJECTURE] In clock language, the past hypothesis becomes "the unimodular clock starts sharply localized (T ≈ 0 at the big bang, δT ≪ thermal width Vol(S⁴))". This is a restatement, not a derivation.

### Gaps
- No perturbation-level (ISW, lensing, growth) test was done. DNY II's Planck result already covers the CMB side.
- SN data (Pantheon+/Union3/DESY5) were not included. They would only tighten the exclusion of Model 1.
- Model 2 (Gaussian-process everpresent Λ, Zwane et al.) was not tested. Its amplitude α̃ and correlation μ are free functions, so it is less tied to the bridge.
- I did not run a full seed-marginalized Bayesian evidence. The selection-then-χ² approach is a frequentist screen.

---

## Q5. Failure modes (ruthless list)

### Takeaway
The bridge breaks in at least five independent places:
1. HT makes Λ conserved, so there is no "everpresent" time dependence.
2. Poisson noise is a classical ensemble, not a coherent quantum spread.
3. A time-varying Λ violates the Bianchi identity, or needs w divergences.
4. CLPW is valid only for O(1) entropy changes, while everpresent needs O(10¹²²), and the e^{S} weighting suppresses it.
5. The data: Model 1 fails DESI DR2 BAO and θ*.

What survives is the linear-order identification H_U ↔ CLPW clock, which is consistent but predicts nothing observable.

### Cited Findings
- **Einstein equations vs varying Λ.** "the Einstein equation does not admit a varying cosmological constant"; with p_Λ = −ρ_Λ, the Friedmann and continuity equations are inconsistent. The fluid fixes give w_Λ divergences at zero crossings ("Whenever Λ crosses zero, the perturbation theory of Scheme 1 breaks down") or numerical instability (Scheme 2) — [DNY I, arXiv:2304.03819](https://arxiv.org/abs/2304.03819)
- **Model 1 failure modes.** H² < 0 "crashes" are "of physical origin"; the mean of Λ = 0 is an unjustified assumption; the quantum random walk is replaced by a classical one — [arXiv:2304.03819](https://arxiv.org/abs/2304.03819)
- **CLPW scope.** The constraint H + q is "a reasonable model in the limit G_N → 0… for G_N > 0, one would expect corrections" — [arXiv:2206.10780](https://arxiv.org/abs/2206.10780). Gravitational entropy is observer-dependent — [arXiv:2405.00114](https://arxiv.org/abs/2405.00114)
- **DESI's evolving-DE preference is dataset-dependent**: 2.8–4.2σ in DR2 depending on SNe, 3.1σ DESI+CMB — [arXiv:2503.14738](https://arxiv.org/abs/2503.14738)

### Inferences
1. **Λ is a constant of motion in HT [DERIVED HERE].** Since ∂_μΛ = 0 and [Λ̂, Ĉ] = 0, the uncertainty relation gives a static spread. Everpresent time dependence needs a non-unitary, stochastic (classical sequential growth) dynamics that HT does not supply. DNY call Model 1 "phenomenological".
2. **Classical vs quantum spread.** Poisson sprinkling variance is an ensemble over causal-set-to-manifold embeddings, not a superposition in V. The Robertson inequality bounds δΛ from below only for a pure, coherent state, and saturation (Gaussian minimum-uncertainty) is an extra assumption (DNY say so explicitly).
3. **Wrong conjugate variable.** HT's canonical T is the whole-slab 4-volume (infinite in flat FRW; only differences are finite). The past light-cone volume V(J⁻(x)) used by everpresent Λ is not HT's conjugate. In the static patch the observer-adapted variable is V_ξ·t, which gives the CLPW-thermal, not the Poisson, scaling.
4. **Bianchi identity / energy conservation.** ∇^μ(Λg_μν) = ∂_νΛ ≠ 0 requires either matter non-conservation, a non-cosmological-constant fluid with w → ±∞ at Λ = 0 crossings, or abandoning the second Friedmann equation. There is no covariant action.
5. **Nonlocality and inhomogeneity.** Λ(x) depends on the entire past light cone. Neighbouring Hubble patches differ by O(1) in Λ, so spatial Λ gradients on the Hubble scale are unavoidable. Their effects (anisotropic stress, ISW, bulk flows) are unmodelled (DNY I lists inhomogeneities as open).
6. **CLPW regime mismatch [DERIVED HERE].** CLPW and Witten's crossed products are leading order in G with a fixed background; entropy differences are O(1). Everpresent Λ needs δS_dS ~ S_dS. Witten's sector generalization weights sectors by e^{A/4G}, which is the opposite tendency to zero-mean, both-signs fluctuations.
7. **Sign problem [DERIVED HERE].** Everpresent Λ has zero mean and spends about half the time at Λ < 0. A Λ < 0 phase has no horizon, no static patch and (per Witten) a type I observer algebra, so the bridge is undefined there. Model 1's H² < 0 crashes have no algebraic counterpart either.
8. **Measure problem [DERIVED HERE].** ∫dΛ e^{3π/GΛ} diverges at Λ → 0⁺: no normalizable maximum-entropy state if Λ is continuous and dynamical. Baum–Hawking predicts Λ → 0, an empty universe; the standard objections apply (canonical; not re-opened).
9. **Free coefficient and choice of V.** α (equivalently ℓ_cs/ℓ_P ≈ 4–7) is free. Λ√V varies 0.72 → 4.1 across reasonable choices of V. The √N ~ S "identity" is dimensional analysis and is numerically off by 9–13× for the real causal past.
10. **Shared scaling ≠ shared physics.** Holographic DE with L = H⁻¹ has w = 0 (Hsu), Li's event-horizon version has w = −0.90 at Ω_Λ = 0.73, and everpresent Λ has a stochastic w. All share ρ ~ M_P²H² but have incompatible dynamics. Hence "explaining why ρ_Λ ~ M_P²H² appears in all of them" is explained by 4D dimensional analysis plus the coincidence Ω_Λ ~ 1, not by a common mechanism.
11. **Data.** Model 1 is excluded at the background level by DESI DR2 BAO + θ* (this note) and by Planck (DNY II, Δχ² ≥ 150). The frozen version survives but equals ΛCDM. DESI's signal itself is 2.8–4.2σ and dataset-dependent, so it cannot yet arbitrate between ΛCDM and smooth evolving-DE models.
12. **Observer dependence.** The algebra and entropy depend on the observer or clock (De Vuyst et al. 2405.00114). An "observer's Λ" could differ between observers, while cosmological data measure one global expansion history.

### Gaps
- I did not test whether a different stochastic law (e.g. Λ responding to the causal-set action rather than the volume, or the 2024 causal-set fluctuation tools of arXiv:2407.03395) could reduce the amplitude by about 10× while keeping Ω_Λ0 ~ 0.7. That would be the most promising repair. The Q4 numbers say the late-time amplitude must fall by about an order of magnitude relative to Model 1.

---

## Q6. Is another bridge smaller or stronger? (spectral dimension ↔ n_s; Boyle–Turok CPT tilt ↔ ACT DR6) and overall verdict

### Takeaway
Neither alternative beats the narrowed Λ bridge:
- Boyle–Turok's parameter-free tilt n_s ≈ 0.958 is ~5.3σ from ACT DR6 P-ACT-LB (0.974 ± 0.003) and ~3.0σ from CMB-SPA (0.9679 ± 0.0033) [arithmetic DERIVED HERE].
- The bare spectral-dimension mechanism gives n_s = 1, about 8.7σ from ACT DR6.

The smallest **consistent** bridge left standing is the narrow one: "the unimodular Λ is the energy of a CLPW-type observer clock in the dS static patch; the extended first law makes the two descriptions agree; the maximum-entropy state weights Λ by e^{S_dS(Λ)}." It is consistent at linear order but explains neither the magnitude of Λ nor DESI's hints.

### Cited Findings
- **Boyle & Turok (2023).** "n_s ≈ 1 − 7α₃(M_P)/π = 0.958", using α₃(M_P) = 0.0189. Compared there with Planck "n_s = 0.9587 ± 0.0056" (fit with running). The result rests on "two key theoretical assumptions", including constant scaling dimension over more than 30 orders of magnitude in scale. — [arXiv:2302.00344](https://arxiv.org/abs/2302.00344)
- **ACT DR6 P-ACT-LB:** "n_s = 0.974 ± 0.003" — [arXiv:2503.14452](https://arxiv.org/abs/2503.14452). CMB-SPA n_s = 0.9679 ± 0.0033 — [SPT-3G D1, arXiv:2506.20707](https://arxiv.org/abs/2506.20707) (via `early_universe_cosmology.md`)
- **Dimensional reduction to d_s = 2** gives exactly scale-invariant vacuum fluctuations — [arXiv:1305.3153](https://arxiv.org/abs/1305.3153) (via `bridge_candidates.md`)

### Inferences
- **Arithmetic [DERIVED HERE]:**
  - (0.974 − 0.958)/0.003 = 5.3σ.
  - (0.9679 − 0.958)/0.0033 = 3.0σ.
  - (1 − 0.974)/0.003 = 8.7σ.
  - Boyle–Turok would need α₃ ≈ π(1 − 0.974)/7 = 0.0117 to match ACT, i.e. evaluation at a scale far above M_P, where α₃ is smaller. That is not their stated assumption.
- So the CPT-universe tilt bridge is in tension with the newest CMB (strength depends on whether P-ACT or CMB-SPA is used). The spectral-dimension bridge needs an uncomputed correction. Neither is "smaller" than the Λ bridge.
- **Overall verdict.**
  - Partially works (linear order): HT unimodular time can serve as the CLPW observer clock in dS.
  - Breaks: it predicts δΛ/Λ = 1/S_dS (not everpresent Λ). Everpresent Λ needs an additional, independent discreteness postulate and then lies outside CLPW's validity. Its phenomenology (Model 1) is ruled out by DESI DR2 BAO + θ* in my test.
  - The √N₄ ~ S link is dimensional analysis, off by about 10× numerically.
- **Most promising next steps:**
  - (i) A causal-set stochastic law with about 10× smaller late-time amplitude and suppressed early amplitude, tested on DESI DR2 + SNe + full CMB.
  - (ii) A rigorous direct-integral (over Λ) version of the CLPW algebra, to check the trace-divergence claim.
  - (iii) A 4D analogue of the 2026 JT result that the boundary observer *is* an HT clock.

### Gaps
- I did not check whether Boyle–Turok updated their tilt after ACT DR6. Only the 2023 paper was read.
- The CMB-SPA value is taken from the companion note, not re-opened here.
