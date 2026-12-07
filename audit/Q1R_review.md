# Q1R: adversarial referee review of P4-Q1 (unimodular quantum cosmology vs the one-dimensional closed-universe Hilbert space)

Date: 2026-12-07 (Australia/Perth). Reviewer: worker P4-Q1R. Base commit: `fbeef33`.
Target: `research_notes/Phase 4/Q1_unimodular_quantum_cosmology.md` and `Q1_verify.py` (written by a different AI model).
Independent checks: `audit/Q1R_checks/q1r_checks.py` (61 checks, 0 failed, 0 skipped; run time about 40 s; does not import or reuse `Q1_verify.py`).
Scratch (not in git): `/tmp/theoryexp-q1r/` (arXiv API responses, TeX sources of 2611.32987v1, 2606.17163v1, 2602.03835v2).

## 1. Verdicts

| Claim | Verdict | One-line reason |
|---|---|---|
| Q1: unimodular time lifts the fixed-Λ Hilbert space to infinite dimension only without topology change; with topology summing the Gram matrix has rank 1 in every fixed-α sector | **SOUND-BUT-KNOWN** (labels and wording NEEDS-FIX) | The rank-1 result is the factorisation input of Marolf–Maxfield/Harlow; the `Q1_verify.py` §5 test is tautological; the "∞-D without topology change" half is stated in the abstract of 2606.17163. |
| Q2a: the Gamow resonance of 2611.32987 §VIII is the continuation of an L² AdS bound state across β_c = 1, via ε = −u⁻³, G(u) = −Ai'(u²)/(u Ai(u²)) = β | **SOUND-BUT-KNOWN** (wording NEEDS-FIX) | Every identity reproduced. The uniformization is DLMF 9.2.11; 2606.17163 §3.2 already gives the same Bessel ratio and "at most one negative-λ state". The sharp threshold β_c = 1 is new but elementary. "Continuation across β_c" is path dependent. |
| Q2b: exact width series γ_G = 4e^{−4/(3ε_R)}(1 − 35/24 ε_R − 1295/1152 ε_R² − …) | **SOUND** (wording: "exact" is wrong) | Coefficients re-derived by a different route and confirmed against direct complex roots. It is an asymptotic, divergent series. |
| Q2c: needs fine tuning; no resonance for β < β_min = 0.77199 | **NEEDS-FIX** | β_min = 0.771985279579 reproduced. But "vanishes" is false as stated: only the narrow, real-centre resonance disappears; a broad pole persists. |
| Q2d: 2611.32987 has 5 sign/factor typos | **SOUND** (5 of 5 confirmed in the TeX; wording NEEDS-FIX) | All five confirmed by reading `main.tex`; one is a flawed argument rather than a typo; "eq. N" means TeX line N. |
| Q3: in any global shift-invariant HT+matter algebra Λ is central, so non-trivial unimodular time needs an anchored T = 0 or dΛ ≠ 0 | **SOUND-BUT-KNOWN** (near-tautology; wording NEEDS-FIX) | Centrality is {T,Λ} = κ restricted to observables with ∂F/∂T = 0. The "needs an anchor" half is true only for coherence between different Λ, not for relational evolution at fixed Λ. |

No claim is WRONG. Citations are SOUND (section 4).

## 2. Claim-by-claim evidence

### 2.1 Q1 (rank collapse, "only without topology change")

**Is the rank-1 result an input?** Yes. In 2602.03835 (Harlow), the inner product on closed-universe states factorises in a fixed α-state (his eq. "alphafac2": ⟦J'…|J…⟧ = Z_α(J')*… Z_α(J)…, "the inner product matrix has rank one"), and the Cauchy–Schwarz identity Q1 quotes (Q1 eq. 2.2) is derived from that factorisation. Q1's Theorem 1 items 1, 3, 4 are that structure with J replaced by a label T. Item 4 is the assumption "a fixed-α sector is a factorising (holographic) theory", not a derived consequence of Henneaux–Teitelboim (HT) gravity.
- `q1r_checks.py` F1: rank 1 per sector holds for arbitrary noise Z_α(T) unrelated to unimodular gravity. F2: averaging m sectors gives rank m, so the Gram rank counts α's, nothing more.
- `Q1_verify.py` §5 builds G_α = outer(Z_α*, Z_α), which has rank 1 by construction; builds "commuting" Z-operators as diagonal matrices in a rotated basis, which commute by construction; and its "Cauchy–Schwarz variance 1.5e-14" is zero identically for products of scalars. Nothing is tested.
- Q1's item 2 ("full rank M for unimodular CQG") is a positive-weight Fourier/Vandermonde Gram matrix: rank M for any M ≤ K distinct T's (F3). It is a statement about overlaps of T-eigenstates.

**Hidden tension with Q3.** Q1's own §4 says that if T → T + c is respected, Λ is central. Then L²(σ(ĥ_β)) is a direct integral of 1-D Λ-sectors, i.e. exactly the α-parameter structure, and the "∞-D lift" is a lift by a classical superselected label (in the abelian-algebra sense Q1 itself notes for BUFT). Moreover, if |T⟩ and |T+c⟩ were gauge-identified, the vector |T+c⟩ − |T⟩ would be null, which forces the weight w(Λ) onto Λ = 0 (F4). So the Gram rank of T-eigenstates is not a gauge-invariant statement. §2.2 and §4 should be reconciled.

**"Only without topology change" is imprecise.** Q1's own table (§2.3) lists the topology-summing BUFT ensemble as "∞ (abelian)". What is lost with topology summing is a non-abelian algebra, and the one-state Hilbert space appears only at fixed α.

**Applicability.** Harlow (2602.03835, introduction) says α-states are well defined only where the sum over topologies is under control, as far as he knows only in 1+1 dimensions, and that in higher dimensions α-parameters are probably absent. Q1 states Theorem 1 for 4D HT gravity as if the BUFT construction existed there. It is a toy-model extension. The step that would carry real content (wormholes force a common Λ across connected universes, so Λ becomes an α-like parameter, the Coleman/Giddings–Strominger mechanism) is not derived: Q1 posits two alternatives (global Λ or per-component Λ) in item 4.

**Already known.** [ESTABLISHED] 2002.08950, 2004.06738 (McNamara–Vafa), 2402.00098 (Usatyuk–Wang), 2501.02359 (Harlow–Usatyuk), 2602.03835, 2602.05939 for the 1-D closed-universe Hilbert space and the abelian baby-universe algebra. [ESTABLISHED] 2606.17163 abstract: fixed Λ gives a 1-D space; Λ left arbitrary gives an infinite-dimensional Hilbert space of energy eigenstates of an effective Hamiltonian, i.e. the "∞-D at fixed topology" half. Earlier: gr-qc/9305016 (Daughton–Louko–Sorkin, closed unimodular minisuperspace with self-adjoint extensions and unitary evolution in T) and 2109.02660.

**What remains non-trivial.** Only the observation that carrying a unimodular label through the Marolf–Maxfield/Harlow argument changes nothing. That is a short, correct remark, not a result.

### 2.2 Q2a (AdS bound state, uniformization, continuation)

Independent checks (`q1r_checks.py` A, B, C):
- A1: D_A + iD_B = 2e^{iπ/3} Ai(u²)(G(u) − β) with u = e^{−iπ/3} ε^{−1/3} (rel. err 3e-35); this is the Airy connection formula Ai(ze^{−2πi/3}) = ½e^{−πi/3}(Ai(z) + iBi(z)) (DLMF 9.2.11). A2: for u > 0, G(u) = K_{2/3}(2u³/3)/K_{1/3}(2u³/3). 2606.17163 §3.2 gives exactly this ratio (−12π² K_{2/3}/K_{1/3}(12π²/|λ|)) for the negative-λ state, remarks that "even for a suitable choice of boundary condition one would expect only one such state", and notes that γ = 1/(12π²) (β = −1) has none. I checked the dictionary β = −1/(12π²γ) against Gielen's Robin condition (his eq. "Robinbound") and his "almost HH" relation; it is correct.
- B (rigorous, elementary): |φ(0)|² ≤ ∫(|φ|² + |φ'|²)ds, so the quadratic form of −ĥ_β is ≥ (1 − β)|φ(0)|², hence no negative ε for β ≤ 1, while φ = e^{−s} gives a negative value for β > 1. Uniqueness: every negative-ε solution Ai(|ε|^{−2/3}(1 + |ε|s)) is positive, so it is nodeless, and two orthogonal positive functions cannot both be eigenfunctions. This replaces Q1's seven-point scan of G' < 0 (`Q1_verify.py` §2.2), which is not a proof. An independent finite-element spectrum of the generalised problem (−d² + 1)φ = ε s φ gives 0 negative eigenvalues for β = 0.5, 0.9, 1.0 and exactly one for β = 1.1, 1.5, 3.0 (ε_b(1.5) = −4.4525 vs Q1's −4.4532, B3-B5).
- C1: direct roots of D_A + iD_B = 0 in the ε-plane (no u-variable) reproduce all four quoted poles: 0.292273 + 0.022818i (β = 0.90), 0.075894 + 8.26e-8 i (0.98), 0.482252 + 0.166081i (0.772), 0.544220 + 0.576669i (0.50).
- C6/C7: continuing the AdS bound state from β = 1.05 to 0.95 along a semicircle in the upper half β-plane lands on the Gamow pole (0.172307 + 0.001190i); the lower half-plane lands on its complex conjugate. So "the resonance is the analytic continuation across β_c = 1" holds only along a complex path: at β = 1 the pole sits at ε = 0 where the width has an essential singularity (e^{−4/(3ε_R)}). The real part is analytic across β = 1 (ε ≈ 4(1 − β) on both sides).

Physically this is the standard picture of a surface (Robin) state in a uniform field becoming a tunnelling resonance; I did not look up a specific textbook problem and make no citation claim.

### 2.3 Q2b (width series)

- D1/D2: from the Riccati ODE ε²L' = −(2/3)(1 − L²) + εL/3 (derived from y' = z − y²) I obtained L_B, L_A by formal series (Q1's eq. 3.11 reproduced through ε⁵) and the ratio Ai/Bi by integrating d ln(Ai/Bi)/dε = −(2/3)ε⁻²(L_A − L_B). This route uses no Debye coefficients u_k, unlike `Q1_verify.py`. Result for γ_G/(4e^{−4/(3ε_R)}): 1, −35/24, −1295/1152, −276605/82944, −108918215/7962624, identical to Q1.
- D3: direct complex roots at 120 digits agree with the 4th-order series up to a remainder of about 70–100 ε⁵ (e.g. ε_R = 0.01: 0.98530077 vs 0.98530078).
- D5: successive coefficients grow (1.46, 1.12, 3.33, 13.7), so it is an asymptotic series; "exact" in the title of §3.3 should read "exact coefficients of an asymptotic series". The leading-order structure (first Newton step in D_A/D_B') is exponentially accurate, which is why the series works.
- D4: Re ε_* − ε_R is O(γ²) only up to a polynomial prefactor in 1/ε_R (3.3e3 at 0.02, 532 at 0.05, 132 at 0.1). Q1's table entry −2.10e-151 at ε_R = 0.005 is at the 150-digit precision floor (γ² there is 3.7e-231), so that cell is noise. Fixed in the note.

### 2.4 Q2c (fine tuning; β_min)

- C2: minimising L_B(ε) = ε^{1/3}Bi'(z0)/Bi(z0) independently: ε_min = 1.04675241563, β_min = 0.771985279579, matching Q1 to all quoted digits. L_B → 1 at 0⁺ and → ∞ at large ε (C3).
- The overstatement: the equation β = L_B(ε_R) is the condition for a real-centre (narrow) resonance. For β < β_min it has no real root, but the pole equation D_A + iD_B = 0 still has a pole: 0.538 + 0.272i at β = 0.70 (Im/Re = 0.51), 0.482 + 0.166i at β_min (C5, C1). Im/Re < 0.1 needs β ≳ 0.89 (Im/Re = 0.078 at 0.90, 0.097 at 0.89, 0.117 at 0.88). Q1's §3.3 states this correctly; the HANDOVER row ("vanishes for DeWitt, Neumann and almost-HH") and the task wording do not. Correct statement: no narrow resonance for β < β_min (and not narrow for β ≲ 0.89).
- Higher branches (I2/I3): adaptive continuation in the ε-plane from the Neumann poles to β = 1000 gives min Im/Re ≈ 1.61 (n = 2) and 2.83 (n = 3), and end points at the DeWitt poles i a_1^{−3/2} and i a_2^{−3/2} as Q1 says. My adaptive sampling is not finer than Q1's grid at every β, so 1.61 vs Q1's 1.593 is a sampling difference (the true minimum is at most 1.59). n ≥ 5 is unchecked by anyone.
- Fine tuning: since ε_R is fixed by β through L_B(ε_R) = β, small Λ_R requires 1 − β ≈ ε_R/4. The figures "10⁻¹²⁰ (today) and 10⁻¹⁰ (inflation)" are order-of-magnitude estimates [CONJECTURE] that I did not recompute (ε_R = Λ/(18π²) in Planck units, so the required 1 − β is ε_R/4). The statement itself is sound.
- Wavepacket test (E1/E2, finite-element evolution, no continuum quadrature): survival-probability decay rate Γ = 0.04569 vs 2 Im ε_* = 0.04564 (0.11 %; Q1 quotes 0.25 %); band weight 0.888 at β = 0.9 vs 0.048 at β = −1 (Q1: 0.889, 0.049). Confirms Q1's §3.4. Caveat: the paper's proposed test is a packet with non-zero residue at the pole; this is a survival-probability test of one packet, so "fulfilling" was softened to "addressing".

### 2.5 Q2d (claimed typos in 2611.32987v1)

I downloaded the arXiv source (`main.tex`, 708 lines) and checked all five items programmatically and by hand (`q1r_checks.py` G1-G5). "eq. N" in Q1 means line N of `main.tex`.
1. Line 252 writes Λ̂ = +i l_P² ∂_T. Line 240 has Λ̂ = −i l_P² δ/δT⁰, line 255 has i l_P² ∂_TΨ = ĥΨ, line 294 has ĥψ_Λ = −Λψ_Λ, and [T⁰,Λ̂] = +i l_P² (line 237); +i l_P² ∂_T gives [T,Λ̂] = −i l_P². Confirmed typo.
2. Line 354 defines T_CS ≡ −(3/2Λ²) Im Ẏ_CS = Ṫ, conflating T_CS with its derivative; line 359 then uses d/dt(T − T_CS) = 0. Confirmed notation slip.
3. Lines 398/404. Line 379 correctly expands ψ_Λ ≈ exp(−3Y/(2l²Λ_0)(1 − δ/Λ_0)); line 398 writes Λ_0² in Ψ_{Λ_0}, and line 404 writes τ[A] = 3iY/(2 l_P²Λ_0²), whereas expanding the phase gives τ = 3iY/(2Λ_0²) (sympy, G3a) and the same line's S[A] = 3/(2Λ_0²) Re Y has no l_P². Confirmed.
4. Line 432 writes [T̂,Λ̂] = i l_P²/(3V_c); lines 214 ({T,Λ} = κ), 237, the phase e^{iΛT/l_P²} (line 461) and the normalisation ετ = ΛT/l_P² (line 485) all require i l_P². Confirmed internal inconsistency.
5. Appendix. Line 641 (classical H) has +Λ/3 ε E but the quantised line 652 has −(l²Λ/3)ε δ/δA; line 656/662 inherit that sign, giving δψ/δA = +3/(2l²Λ) εF ψ, which with line 277 (δY_CS/δA = +εF) integrates to exp(+3Y/…); line 667 then writes −3/(2l²Λ) δY_CS/δA, silently flipping back to the intended Kodama sign. Line 688 applies ∂_a to a functional ψ[A] that has no spatial argument; the argument should use the Bianchi identity and small-gauge invariance. Confirmed, but this is one sign inconsistency plus one flawed step, not two typos.

None affects §VIII (the Gamow computation), which I re-did independently. Counting: five items covering about nine lines. Label: this is a source reading, so [ESTABLISHED by source reading], not [DERIVED HERE]; `Q1_verify.py` §1.5 computes only the sign algebra of item 1, and the other four are hard-coded strings.

### 2.6 Q3 (centrality of Λ, anchored T = 0)

- {F,Λ} = κ ∂F/∂T is the canonical bracket {T,Λ} = κ applied to a general F (the script literally imposes that bracket). It is the same algebra as {F,E} = ∂_t F for energy and time translation (`q1r_checks.py` F5). "Observables with ∂F/∂T = 0 commute with Λ" and "relational ΔT has zero bracket with Λ" are definitional.
- Tier 1's [ŝ,ĥ_β] = −2ψ'/s ≠ 0 (reproduced, F6) says only that s is not conserved under a Hamiltonian with s-dependence. "Anchoring T = T_0" is the Schrödinger/Heisenberg-picture choice of a reference time. The commutant of ĥ_β in B(L²(s ds)) is L^∞(σ(ĥ_β)) because ĥ_β has simple spectrum: again the textbook statement that the Hamiltonian is central in the algebra of its own conserved quantities.
- [ESTABLISHED] input: the bracket {T,Λ} = κ and Λ as a constant of motion (Henneaux–Teitelboim 1989, Unruh 1989; cited by 2611.32987 §III and 2606.17163, both of which I read; the 1989 originals are pre-arXiv and I did not check them). Λ as an α-like superselected constant: Coleman and Giddings–Strominger (1988), cited as such in 2602.03835; also pre-arXiv, unchecked.
- Non-trivial content that remains: (i) the explicit fork. If T → T + c is a gauge identification, Λ is superselected and interference between Λ sectors is invisible; if it is only a global symmetry with charge Λ, interference in e^{iΛT} is physical but the origin of T is a free boundary datum (the "anchor"). 2611.32987's own wavepackets peaked at T = T_CS[A] appear (my reading) to fix the origin through the state, so which branch applies is exactly what the paper leaves open. (ii) Relational ΔT(φ₁,φ₂), defined through a matter clock, does not un-freeze Λ. (iii) The classical global dS solution has infinite past 4-volume, so T measured from the past is undefined without a cut (this is correct in Q1 §4.2).
- Wording problem: "non-trivial unimodular time needs an anchored T = 0 or dΛ ≠ 0" is too strong. Relational evolution in ΔT at fixed Λ is non-trivial and needs no anchor (Q1 §4.2 item 3 says so itself). What requires the anchor is coherence between different Λ. dΛ ≠ 0 via Brown–Teitelboim membranes is cited from memory in Q1 and unchecked.

## 3. What `Q1_verify.py` actually does

Run: `systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 1800 uv run --with numpy --with scipy --with sympy --with mpmath python3 "research_notes/Phase 4/Q1_verify.py"`: exit 0, 15 s, ALL 6 SECTIONS PASSED. The stdout reproduces `Q1_verify_output.txt` apart from the elapsed-time line. The JSON differs only in `runtime_seconds`; I restored it from backup (git shows no change in `Q1_verify_results.json` or `Q1_verify_output.txt`).

| Section | Computes the claim? | Can the assert fail? |
|---|---|---|
| 1.1-1.3 operator dictionary, Robin map, current/WKB | Yes (sympy to zero) | Yes |
| 1.4 Yamashita ODE | Yes | Yes |
| 1.5 "5 typos" | Only the sign algebra of item 1; the list is hard-coded strings | The 4 other items cannot fail |
| 2.1 deficiency indices | Yes (norms, exponential growth) | Yes |
| 2.2 uniqueness (G' < 0) | 7 sample points only; not a proof | Weak |
| 2.3 Parseval at β = 1.5 | Yes (sum 0.99989, tolerance 2e-3) | Yes |
| 3.1-3.6 uniformization, series, β_min, pole map | Yes; all reproduced independently here | Yes |
| 4.1-4.3 wavepacket, flux | Yes (Γ match 2.5e-3 vs tolerance 5e-3, a thin margin) | Yes |
| 5 Gram ranks | No: rank 1 and commutation hold by construction | Effectively no |
| 6.1 [s,h] | Yes (trivially) | Yes |
| 6.2 {F,Λ} = κ∂F/∂T | Re-asserts the imposed bracket | No |

Sections 5 and 6.2 should be described as illustrations of definitions, not verification; per AGENTS.md they cannot carry a [DERIVED HERE] label.

## 4. Citations

Via `export.arxiv.org/api/query?id_list=…` I checked title and first authors of all 21 IDs in Q1's §1.1 table against Q1's own table: all 21 match, including 2611.32987v1 (Alexander and Howard, 2026-11-24), 2606.17163v1 (Gielen), 2602.19704v3 (Yamashita; abstract confirms spatially flat k = 0, correcting D1), 2304.00666v2, 2602.03835v2 (Harlow), 2602.05939v3 (Zhao), 2002.08950v1 (Marolf–Maxfield). The abstract of 2602.05939 matches Q1's use ("baby-universe Hilbert space with its commutative algebra is repackaged classical probability"). Five further sources, not cited in Q1, were verified and added to the note: gr-qc/9305016 (Daughton, Louko, Sorkin), 2109.02660 (Gielen, Menéndez-Pidal), 2004.06738 (McNamara, Vafa), 2402.00098 (Usatyuk, Wang), 2501.02359 (Harlow, Usatyuk). The full texts of 2611.32987v1, 2606.17163v1 and 2602.03835v2 were read for the points above. No invented citation found.

## 5. Novelty

| Item | Status |
|---|---|
| Rank-1 / one-state closed universe per α-sector; abelian BUFT algebra | [ESTABLISHED] 2002.08950, 2004.06738, 2402.00098, 2501.02359, 2602.03835, 2602.05939 |
| Unimodular time gives an infinite-dimensional fixed-topology Hilbert space; self-adjoint extensions in closed unimodular minisuperspace | [ESTABLISHED] 2606.17163 (abstract, §3), gr-qc/9305016, 2109.02660 |
| Λ conjugate to 4-volume time, constant of motion | [ESTABLISHED] HT/Unruh 1989 (pre-arXiv, via 2611.32987, 2606.17163) |
| Pure outgoing Vilenkin state has non-zero flux, so no real-β eigenstate | Stated in 2611.32987 §VIII itself and in 2304.00666; Q1 only adds the Wronskian value 2ε^{1/3}/π |
| Negative-Λ bound state, K_{2/3}/K_{1/3} ratio, "at most one" | Partly in 2606.17163 §3.2; **new**: sharp threshold β_c = 1 (equivalently γ ∈ (−1/12π², 0)), and the rigorous existence/uniqueness |
| Bound state to tunnelling resonance in a uniform field | Textbook-type phenomenon (not cited here) |
| β_min = 0.771985, NLO/NNLO width coefficients, pole map, wavepacket check | **DERIVED HERE**, checked independently; small model-specific computations. I searched only arXiv titles and abstracts; I found no prior statement of them but cannot exclude one. |
| Centrality of Λ in the shift-invariant algebra | Definitional corollary of the HT bracket; same as "energy is central among conserved quantities" |

## 6. Required fixes (numbered)

1. Relabel Theorem 1 (Q1 §2.2): items 1, 3, 4 are [ESTABLISHED] structure with factorisation as an assumption; say that carrying the label T is definitional; state that α-states are only constructed in 1+1D (Harlow). Done in the note (labels and a [Q1R] note); the body text of the theorem is unchanged. *Still to do by the author:* either derive the wormhole-forces-common-Λ step in HT gravity or label it [CONJECTURE].
2. Reword "only without topology change": at fixed topology the Hilbert space is ∞-D with a non-abelian algebra; with topology summing it is ∞-D but abelian and each α-sector is 1-D. Reconcile §2.2 item 2 with §4: with Λ central the ∞-D space is a direct integral of 1-D sectors, and T-eigenstate Gram rank is not gauge invariant. (Open.)
3. Cite the missing prior art and mark pre-arXiv sources as unchecked. Citations for the five added sources done in the note; Coleman/Giddings–Strominger/HT/Unruh/Brown–Teitelboim remain pre-arXiv and unchecked (open: add as "[from memory, not verified]").
4. Q2a: state that the continuation across β_c = 1 is path dependent (C6/C7), credit 2606.17163 §3.2 and DLMF 9.2.11, and replace the seven-point monotonicity scan by the nodeless-eigenfunction proof and the inequality proof of existence (Done as a [Q1R] note; the author should fold the proofs into §3.2).
5. Q2b: "exact" should read "exact coefficients of an asymptotic series"; keep that ε_R is defined by L_B(ε_R) = β; O(γ²) holds up to a polynomial prefactor; fix the ε_R = 0.005 table cell (Done).
6. Q2c: replace "vanishes"/"no resonance" by "no narrow (real-centre) resonance" in every record, including the HANDOVER row in Q1's merge block (not done: that block is for the manager; flagged in the note); mark the 10⁻¹²⁰/10⁻¹⁰ tuning figures as order-of-magnitude [CONJECTURE]; n ≥ 5 branches are unchecked (done for the statement of coverage).
7. Typos: relabel §1.3 [ESTABLISHED by source reading], say "TeX line N" instead of "eq. N", and separate the one flawed argument (line 688) and the one sign inconsistency (652/662/667) from the three pure typos (Done in the note).
8. Q3: relabel as a definitional corollary of the established bracket; state the fork (T-shift gauge vs only global); replace "non-trivial unimodular time evolution requires an anchor" by "interference between different Λ requires an anchor"; drop the implication that Tier 1's [ŝ,ĥ_β] ≠ 0 is a finding (Done as a [Q1R] note on the heading; the Executive Summary bullet still carries the original wording, open).
9. Verifier: describe §5 and §6.2 as illustrations; replace the hard-coded typo strings in §1.5 by a TeX parse (as `q1r_checks.py` G does) or label them as source readings; add the nodeless/inequality argument or a dense scan to §2.2. (Open.)
10. Record merge text (HANDOVER row, JOURNAL entry, in Q1's last section): do not merge verbatim; use the verdicts in section 1 of this file, "asymptotic width series", "narrow resonance absent" instead of "vanishes", and [ESTABLISHED]/definitional labels for Q1 and Q3. (Flagged in the note; manager to apply, since I may not edit HANDOVER/JOURNAL/ERRATA.)

## 7. Edits made to `research_notes/Phase 4/Q1_unimodular_quantum_cosmology.md`

Label, wording and citation changes only, each marked **[Q1R]** or "relabelled by Q1R"; the original is saved at `/tmp/theoryexp-q1r/backup/Q1_note_orig.md` (not in git; git diff shows every change).
1. Banner after the header with verdict summary and pointer to this review.
2. §1.1: new table of five additional verified sources (Daughton–Louko–Sorkin, Gielen–Menéndez-Pidal, McNamara–Vafa, Usatyuk–Wang, Harlow–Usatyuk).
3. §1.3 heading: [DERIVED HERE] → [ESTABLISHED by source reading; independently re-confirmed]; note that "eq./line N" are TeX line numbers and that item 5 is a sign inconsistency plus a flawed step.
4. §2.2 heading label; new [Q1R] paragraph (rank-1 is an input, tautological verifier, α-state caveat, Gielen abstract); §2.3 AH row marked "assumed".
5. §3.2 heading note (DLMF 9.2.11, Gielen §3.2 ratio, rigorous uniqueness/existence, path-dependent continuation).
6. §3.3: "Exact asymptotic" wording; ε_R = 0.005 table cell (precision floor); O(γ²) prefactor; β < β_min bullet (broad pole persists, β ≳ 0.89 for Im/Re < 0.1); higher-branch coverage statement.
7. §3.4 heading: "Fulfilling" → "Addressing", with an independent FE result.
8. §4.1/4.2 headings relabelled with the definitional-corollary note and the Λ-coherence clarification.
9. Note preceding "Record updates" that the merge block must not be merged verbatim.
The claim text (executive summary, theorem statements, tables) was not rewritten.

## 8. What Q1 establishes about the origin of time

Nothing positive. Q1 does not derive an origin, a direction or a beginning of time. Its Q3 result says that a global unimodular (four-volume) time is, like any global time, defined only up to an additive constant, so if physical observables are invariant under that shift then Λ is superselected and interference between different Λ is unobservable; any claim that it is observable presupposes an anchor (a distinguished T = 0 hypersurface, an external clock or a non-conserved Λ). This is a restatement of the textbook structure of the Henneaux–Teitelboim pair with the problem of time, and it does not decide whether the shift is a gauge symmetry. Q1's Q1 result adds that, in the topology-summing, factorising framework of Marolf–Maxfield and Harlow, carrying a unimodular time label does not enlarge the one-state closed-universe Hilbert space; that is the established structure plus a label, conditional on α-states existing in 4D, which Harlow doubts. The checked and genuinely new content is spectral and model specific: in the closed minisuperspace of 2611.32987 and 2606.17163 (one factor ordering, Robin conditions), the "Vilenkin outgoing state" appears as a narrow resonance only if the boundary parameter β lies within about ε_R/4 of 1 (an AdS-bound-state threshold), is absent in the narrow sense for DeWitt, Neumann and Gielen's almost-Hartle–Hawking choices, and decays in unimodular time at 2 Im ε_*. That says tunnelling "from nothing" is not generic in this framework; it says nothing about why time has a beginning, and it should not be extrapolated beyond the minisuperspace, the factor ordering and the Robin family.

## 9. Limits of this review

Not checked: the 1989 originals (Henneaux–Teitelboim, Unruh), Coleman and Giddings–Strominger (1988), Brown–Teitelboim; the HT bracket from the action; the 4D T1/T2 inputs of Q1 §4.1 Tier 3; the Yamashita and Alexandre–Isichei–Magueijo full texts beyond their abstracts; Q1's Level A/B summaries of 2602.05939 beyond the abstract. My novelty search used arXiv titles and abstracts only.

## 10. Reproduction

```bash
systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 1800 \
  uv run --with numpy --with scipy --with sympy --with mpmath \
  python3 audit/Q1R_checks/q1r_checks.py
```
Result: passed 61, failed 0, skipped 0 (about 40 s; needs network for blocks G (TeX download, cached in `/tmp/theoryexp-q1r/src2611/`) and H (arXiv API); both print SKIP rather than pass if offline).
