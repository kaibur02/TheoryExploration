# P4-G2R — Adversarial referee review of G2 (quantised 4-form fluxes in local vacuum-energy sequestering)

**Date:** 2026-12-07 (Australia/Perth) · **Base:** cc6cb6c · **Recommendation:** major revision (no result is wrong in its algebra; the framing, the labels, the citations and one "iff" are not acceptable as written)

Reviewed: [G2 note](../research_notes/Phase%204/G2_quantised_sequestering.md), [G2_verify.py](../research_notes/Phase%204/G2_verify.py) (+ saved output/JSON), ERRATA E-58, Track G. Independent checks: `/tmp/theoryexp-g2r/g2r_checks.py` (written from scratch, does not import G2's code; sympy/mpmath; all pass). Sources were fetched as TeX and PDF (v-numbers noted) and every cited equation number below was read in the PDF text.

## 1. Verdicts

| # | Claim | Verdict | One-line evidence |
|---|---|---|---|
| 1 | Quantising momenta *and* fluxes overdetermines $S^4$ | **NEEDS-FIX** | Algebra (2.5) is right (own derivation, C1). But it is the classical statement that conjugate variables cannot both be sharp; Bousso–Polchinski already present (2.6) and (2.9) as two conditions asserted "in addition"; the Euclidean reality of the flux is not addressed; the verifier tests one generic point. |
| 2 | Scheme A destroys local sequestering; equals Kaloper's discharge; WGC step $\ge10^{42-43}\rho_{\rm obs}$ | **SOUND-BUT-KNOWN** (headline framing **NEEDS-FIX**) | Part 1 is a tautology of freezing $\rho_b$. The change of variables and the quantised-flux discretuum are already in Kaloper (1806.03308 Eq. 2, §3; 2305.02349 Eq. 22; BP). The WGC numbers reproduce (C6) and are a fair conditional **[DERIVED HERE]**. Three equation citations were wrong (fixed). |
| 3 | Scheme B: $\Delta\Lambda_f/\Delta\Lambda_i=\sigma'_i/\sigma'_f$; stable iff $0<m_1\le\sigma'\le m_2<\infty$ | **NEEDS-FIX** | Ratio law is a one-line corollary of KPSZ Eq. 9 and their "O(1) for smooth $\sigma$" remark (SOUND-BUT-KNOWN). "Only if" is correct. "If" is false as stated: counterexample (C3). Blow-ups live at $|V|\gtrsim10^2\mu^4$, outside KPSZ's own $M_{\rm UV}\simeq\mu$. |
| 4 | Compact-$S^4$ sensitivity of $\kappa^2_{\rm ren}$, evaded by Gauss–Bonnet | **NEEDS-FIX** (algebra **SOUND**) | Eq. (4.5) confirmed by finite differences (C4). The $1/\Lambda_{\rm eff}$ response needs $\lvert\hat\sigma''/\hat\sigma'\rvert\lesssim10^{-122}$, i.e. the near-linear $\hat\sigma$ KPSZ fn. 4 already excludes; for generic $\hat\sigma$ the shift is O(1), as KPSZ state. GB "evades" by construction. |
| 5 | Nonzero Killing holonomies | **SOUND-BUT-KNOWN** | Both holonomies reproduce (own integration). They are Stokes applied to the non-closure already recorded in E-55 and T1 Thm 5 (T1R: "SOUND on the stated phase space"). The "membrane cycle" reading is not derived. Wald entropy $64\pi^2\theta$ is textbook Jacobson–Myers. |

No theorem is WRONG in its mathematics. The one outright false mathematical statement is the "if" half of Theorem 3(1) (§3.3). Every equation number cited for 2305.02349, 2309.07223, 1604.04000, 1606.04958, 1812.11625, 2202.06977 and one for hep-th/0004134 was wrong (§4); these are corrected in the note.

## 2. The central physics question: which scheme, and is "destroys sequestering" genuine?

**[ESTABLISHED]** facts from the sources:

- BP (hep-th/0004134 §2.2) explicitly separate Dirac quantisation of $\int_X F_4$ (Eq. 2.6, "true") from quantisation of $c=\star F_4$ itself (Eq. 2.9/2.11, "we are asserting something in addition"), and note the latter has no obvious 4D derivation (only string embeddings). G2's Scheme B/A split is BP's split, correctly attributed; the novelty is zero here.
- The sequestering variational principle *is* Dirichlet on the 3-forms (fluxes fixed) and Neumann on the scalars $\rho_b,\kappa^2$: 1705.08950 §4 ("we impose Dirichlet boundary conditions on the 3-forms … Neumann … on the scalars") and 1812.11625 (fluxes are final boundary data; $\pi_\tau=\sigma(\Lambda/\mu^4)$ is Eq. 3.14). Fixing $p_i$ is the opposite BC, so "Scheme A at fixed $n_i$ has $\partial\Delta\Lambda/\partial V=1$" is the statement that one has swapped the sequestering variational principle for its Legendre dual. It is true and it is a tautology: $\Delta\Lambda=\rho_b+V-\bar\tau$ with $\rho_b$ frozen.
- 1705.08950 §4 does say to look for "non-quantized 4-forms", but its reason is that sequestering needs topological 4-forms *without membrane sources*. G2's gloss ("precisely because quantising the dual 0-form momentum disrupts…") is an interpretation; the note now says so.
- Kaloper 1806.03308 ("Irrational Monodromies of Vacuum Energy") already (i) performs the substitution $m\phi=\sigma(\Lambda/\mu^4)$, $\Lambda=\mu^4V(\cdot)$, $M\hat\phi=\hat\sigma(\kappa^2/M_{\rm Pl}^2)$ (its Eq. 2, the same change of variables as G2 (3.2)); (ii) states that with charged membranes the dual flux is quantised, $Q=Nq$, and restores continuous variation with a Goldstone/axion mixing (Eq. 9, discrete gauge shift $Q\to Q+q$); (iii) finds that monodromies alone turn the residual CC into a continuum or a landscape ("Instead of fixing $\Lambda_{\rm residual}$ to zero… made it a continuum"), and that a single flux plus an incommensurate non-perturbative axion period gives arbitrarily small $\Lambda$ **without** a large number of forms. This is the closest prior discussion of exactly G2's question. G2 lists the paper in its reference table and never uses it. It also contradicts G2's "requires at least two incommensurate $\rho_b$-coupled 4-forms" (true for the 4-form-only discretuum of 2202.06977/2305.02349, not in general). Neither 2202.06977, 2305.02349 nor 2309.07223 mention sequestering in their text (only bibliography entries; 2202.06977 cites KPSZ and the Étude once, as "alternatives to minimal measure"). So "$1505.01492$ Eq. 7 maps onto 2305.02349" is G2's observation, but it is a change of variables Kaloper himself made in 2018.
- Bufalo–Klusoň–Oksanen (1606.01282, abstract only read) extend the path integral to include integration over the cosmological and gravitational constants, i.e. a sum over the lattice rather than a frozen $n$.

**Referee analysis [CONJECTURE, supported by C5].** The dichotomy A/B is not physical. For a compact $U(1)$ 3-form, $T\sim T+\tilde q$ and $p\in p_0+q\mathbb Z$ are the same statement. On a spacetime *with* boundary, $\Phi=T_f-T_i$ is only defined mod $\tilde q$ (large gauge transformations shift it), so "$\Phi\in\tilde q\mathbb Z$" (Scheme B) holds only on closed manifolds, which G2 half-notes. The physical quantum object for sequestering is the Dirichlet amplitude $\langle T_f|\cdots|T_i\rangle=\sum_n e^{ip_n(T_f-T_i)}(\cdots)$, a sum over the $p$-lattice with *continuous* boundary data. Its stationary phase reproduces the continuum sequestering condition, and the lattice only matters at resolution $\Delta\rho_b$. In C5 (a toy with $\sigma=x+\tfrac12\tanh x$, $q=10^{-3}$, flux ratio fixed, $n$ free to adjust) the lattice solution tracks the continuum branch to within $0.46\times10^{-3}$, below the local step $1.0\times10^{-3}$. Therefore:

- "Sequestering destroyed" is an artefact of holding $n_i$ fixed. The defensible content is "sequestering holds only to resolution $\Delta\rho_b$ if $p$ is quantised and the lattice cannot be refined".
- That resolution statement, with the WGC bound, is the real (conditional) result of Theorem 2 and should be the headline. It is a restatement of the BP gap problem plus the KW magnetic-WGC input, applied through the local quadratic expansion.
- The same analysis shows Theorem 1 is the classical shadow of the uncertainty relation $[T,p]=i$: a countable set of $V_{\rm vac}$ values satisfies both sharp conditions; physically no such state is required.

**Euclidean reality (not addressed in G2).** The coupling $\sigma\,F_4$ is first order in $F_4$; after Wick rotation it is a $\theta$-term-like piece with an explicit $i$. For a real $\rho_b$ saddle the Euclidean flux is then imaginary (this is why 2305.02349 Eq. 30 and BP Eq. 2.3 need the dual variable and a boundary term). G2 inserts a real $S^4$ volume into the Lorentzian relations (1.3) and then imposes a real $\Phi\in\tilde q\mathbb Z$. Without a stated continuation convention, Theorems 1 and 4 and the flux integers $10^{241.87}$, $10^{122.03}$ are statements about a formal proxy, not a saddle. I did not derive the correct continuation; the point is only that the note must state it.

## 3. Proof-by-proof results

All "C" items are in `/tmp/theoryexp-g2r/g2r_checks.py` (run capped, all pass).

### 3.1 Theorem 1
- (2.5) reproduced from (1.8) (C1); (1.9) reproduced; both are correct. Counting argument is correct but gives "countable", an upper bound, not a statement that solutions exist.
- "Two continuous equations on zero continuous unknowns" treats $V_{\rm vac}$ as given. If $V_{\rm vac}$ is regarded as the unknown, (2.5) is two equations in one unknown; same conclusion, wrong count in the prose.
- Verifier §2c: one generic $V$ and nine $(n_1,n_2)$; asserts a real number is not within $10^{-3}$ of an integer. Passes for any generic input; does not test countability, and re-implements (2.5) by hand. Weak.
- Overlap: BP §2.2 sentence "this is true, but we are asserting something in addition".

### 3.2 Theorem 2
- Part 1: tautology (verifier §3a literally defines `Delta_Lam_A = mu4*sig_inv(p1) + Vvac` and differentiates: hard-coded).
- Part 2: the map to (3.2) is correct (checked: varying $p_1$ gives $F_4=V_1'(p_1)\epsilon=(\mu^4/\sigma')\epsilon$, the KPSZ equation). It is not "precisely" any one Kaloper action: 2202.06977 Eq. 7/9 has a bilinear $\kappa^2\lambda$ coupling and 2305.02349 Eq. 22 has fixed $M_{\rm Pl}$. Reworded to "of the same form as". Label as **[ESTABLISHED]** (1806.03308 Eq. 2).
- Part 3: identities (3.4)–(3.7) correct (inverse function theorem; $\Delta\rho_b=\mu^2\sqrt{|\sigma'/\sigma''|}\,\mathcal Q^{\rm phys}$ follows; $|q_{\rm KW}|=\tfrac43\gamma^2\ldots$ reproduces KW Eq. 26 with $\Delta\lambda=Q/2$). But the map is a second-order Taylor truncation, not "exact"; the text says "exactly". The WGC step then rests on assumption (iii): that the magnetic WGC applies to the vacuum-dependent canonical charge $q_1/\sqrt{Z_{\rm eff}(x)}$. Reasonable, but an assumption (like a moduli-dependent gauge coupling), correctly flagged as conditional.
- WGC numbers: $10^{43.22}/10^{42.52}$ at 1 TeV, $10^{28.22}/10^{27.52}$ at 1 GeV, $10^{120.15}/10^{119.45}$ at $M_{\rm Pl}$ reproduced (C6). They depend on $M_{\rm UV}=\mu$ and $\sqrt{|\sigma'/\sigma''|}=O(1)$; in the near-linear limit the bound diverges and the bare step $\mu^4q_1/\sigma'$ takes over (KW's linear-dominated case, where they say anthropics may be avoided). The note's quoted range is therefore for the quadratic-dominated branch only.
- Table nit: "hard floor $\rho_b\ge\frac{\mu^4}{\alpha}\ln(q_1/a)$" for the exponential assumes $p_{1,0}=0$; for generic $p_{1,0}$ the floor is set by the smallest positive $p_1$.
- Verifier §3c: evaluates the note's formula and asserts $>27$ on the formula's own output: arithmetic, not a test of the physics. Labels printed as "Eq.31/Eq.13" are wrong (see §4).

### 3.3 Theorem 3
- Implicit-derivative laws $\varepsilon/(1+\varepsilon)$ and $(\varepsilon/2)/(1+\varepsilon/2)$ and the finite ratios $\sigma'_i/\sigma'_f$, $\sqrt{\sigma'_i/\sigma'_f}$ reproduced numerically (C2, residuals $<10^{-12}$ / $10^{-30}$).
- Necessity of (4.4): proof correct ($x(V)\to\mp\infty$, IVT).
- **Sufficiency of (4.4) for a continuous branch is false.** Counterexample (C3): $\sigma'(x)=1+\tfrac12\sin(Kx)\in[0.5,1.5]$, $c=0.1$, $K=100$. The solution curve is $z=c/\sigma'(x)$, $v=z-x$; $v(x)$ is non-monotone (S-shaped), there are 5 roots at $v=0$, and no continuous single-valued $z(v)$ exists on $\mathbb R$. (4.4) bounds every root in $[c/m_2,c/m_1]$, which is all the proof shows. The uniqueness hypothesis $(c/m_1)\sup(-\sigma''/\sigma')<1$ (monotone $v(x)$) must be part of the "if" direction. G2 states it parenthetically and separately; the headline "iff" is wrong without it.
- Item (2), finite-cutoff "iff", uses $I_U=[x_0-U,x_0+U]$ as the exact image of $x(V)$; the image is shifted by $z(V)$-variation. Fine at $O(c)$ but not an "iff" as printed.
- Physical regime: the exponential/tanh blow-ups require $v=|V_{\rm vac}-\bar\tau|/\mu^4\gtrsim\tfrac12\ln(1/c)\approx140$ (tanh), 281 (exp), $10^{60}$ (arctan). KPSZ take $M_{\rm UV}\simeq\mu\lesssim M_{\rm Pl}$ and say corrections are O(1) for $\sigma(O(1)z)\sim O(1)\sigma(z)$. Theorem 3(2) (finite $U$) is the physical statement; the "global $V\in\mathbb R$" half and the table rows at $v=200,300,10^{60}$ are mathematics of an unphysical range. (Within-range amplification is real: tanh gives $\cosh^2 v$, e.g. $\approx10^{8.1}$ at $v=10$, so a bounded $\sigma$ is not harmless for $\mu\ll M_{\rm UV}$; that should be the stated criterion.)
- Cor 3B: logic correct ($\sigma'\ge m_1$ forces $\sigma<0$ somewhere). The cited condition is 1604.04000 **Eq. (34)** (not 17): $\kappa^2\hat\sigma'/(M_{\rm Pl}^2\hat\sigma)>2$ and $\sigma'/(\mu^4\sigma)>0$, offered there as a *sufficient* condition under an assumption about boundary terms for wormholes. A collision with a sufficient condition is not a contradiction.
- Numbers in the table reproduce independently: tanh fold $v=-140.30426$, $x^3$ spike $z_0=1.4938\times10^{-41}$ (+81.65 dex), tanh at $v=200$: $z=56.829$ (C7). Stale comment in the verifier (line ~599) says "3.22e-41".
- Verifier: §4a derivatives and §4b numerics are real computations. It does not test the "iff", the uniqueness claim, or any function class; the stable-class example is seven $v$ points.

### 3.4 Theorem 4
- (4.5) and $d\kappa^2/dV\to1/\Lambda_{\rm eff}$ verified by finite differences on an explicit $(\sigma,\hat\sigma)$ (C4) and re-derived by hand (log-derivative of (1.8)).
- Scope: define $K=(M_{\rm Pl}^2/\kappa^2_{\rm ren})\hat\sigma'/\hat\sigma''$. The denominator in (4.5) is $2+\varepsilon(1-K)$ with $\varepsilon\sim\Delta\Lambda/\mu^4\sim10^{-122}$. The limit (4.6) needs $|K|\varepsilon\gg2$, i.e. $|\hat\sigma''/\hat\sigma'|\lesssim10^{-122}$. For $\hat\sigma''/\hat\sigma'=O(1)$ the response is $\delta\kappa^2/M_{\rm Pl}^2\sim\tfrac12(\hat\sigma'/\hat\sigma'')(\sigma''/\sigma')\delta V/\mu^4=O(1)$: this is KPSZ's O(1) stability (they accept it since $G_N$ is measured). So the "instability" is a property of the excluded near-linear corner, not of the model.
- GB "evasion": $M_{\rm Pl}^2$ is a fixed constant in (1.6) and $\theta$ is fixed by topology; $\delta\kappa^2=0$ because the variable is removed, not because a mechanism cures it. It should be stated as a structural difference.
- Novelty: not in the sources; genuinely **[DERIVED HERE]**, but minor.

### 3.5 Theorem 5
- $\mathcal H_{\rm KPSZ}$ and $\mathcal H_{\rm GB}$ re-integrated by hand (legs and Stokes) and match (5.1), (5.4); $d\alpha_{\rm GB}=-\tfrac{16\pi^2}{M^2\beta^3}d\theta\wedge dX$ equals (5.3). $S^{\rm GB}_{\rm Wald}=24\pi^2M^4/\rho+64\pi^2\theta$ matches Jacobson–Myers ($\tfrac1{4G}(A+2\alpha\oint R_{\rm hor})$ with $\oint R_{\rm hor}=8\pi$) (hep-th/9305016, existence confirmed). $V_\xi=4\pi\ell^3/3=\int N\,dV$ on the static patch (I checked it is correct, because $dV$ carries $1/N$), so the first-law check is legitimate.
- But the holonomy of $\alpha_1=\iota_{v_1}\omega$ over a rectangle is nonzero iff $d\alpha_1\neq0$, which T1 Thm 5 / E-55 already established on the assumed chart. The "sequential membrane nucleation cycle" and "irreducible Killing-energy defect" interpretations are not derived: membrane jumps are discrete lattice steps, while the integral uses continuous legs of a chart-dependent 1-form. Verifier §5 integrates the *assumed* $\alpha$; it checks Stokes, not the physics.
- T2R/T1R scope caveats apply unchanged ("assumed reduced two-pair chart").

## 4. Citations (checked at export.arxiv.org and in full text)

All nine requested IDs exist with the stated authors/titles. (1705.08950 has six authors, as G2 writes.) Of the 11 additional IDs in G2's reference table I checked titles and authors for 1606.01282, 1806.03308, 2204.13124, 2007.07058, 2304.08512, 1011.5120, hep-th/9305016, hep-th/0601001, 1512.03768, 1309.6562, 1406.0711: all exist and match. Content of 2007.07058 (UV dressing of sequester) was read at abstract level only.

| Cited as | What it is in the paper | Status |
|---|---|---|
| 2309.07223 "Eq. (13)" exact-$G_N$ magnetic WGC | (13) is the point-particle bound $M_{\rm UV}\le e\sqrt{G_N}$; membrane magnetic bound is (15) $M_{\rm UV}\le Q^{1/3}/G_N^{1/6}$; electric (14) | **wrong number**, fixed to (14)–(15) |
| 2309.07223 "Eqs. (30)–(31)" Planck-normalised | (30)–(31) are the bounce action; WGC forms are (39) $M_{\rm Pl}Q/T\ge1$, (40) $QM_{\rm Pl}\ge M_{\rm UV}^3$ (v3; v1: 35–36, v2: 37–38) | **wrong**, fixed to (39)–(40) |
| 2309.07223 "Eqs. 20, 25, 38", "(28) & (38)" | (18) action, (20)–(21) Euclidean action and $\Lambda_{\rm tot}$, (25)–(26) junction and $q$, (43)–(44) $q_i$; (38) is $T^4>(2\Lambda)^{3/2}Q^3$ | **wrong**, fixed |
| 2305.02349 "Eq. (27)", "(33)" | (27) is a Jacobian $J=1$; (33) is the Euclidean Friedmann equation; dual action is (22) (also (7)); membrane action (28) | **wrong**, fixed |
| 2202.06977 "Eq. (10)" | (10) is the Einstein equation of a *different* model (bilinear $\kappa^2\lambda$); actions are (7), (9) | **wrong**, fixed |
| 1604.04000 "Eq. (17)" | the stability inequalities are Eq. (34); fn. 1 correct | **wrong**, fixed; "sufficient" added |
| 1606.04958 Eq. (10) GB action; Eqs. (7)–(9) loops; (12)–(15) | GB action is (8); loops (5)–(7); field eqs (10); $\Delta\Lambda$ (12); $\langle R_{\rm GB}\rangle$ (13) | **wrong**, fixed |
| 1812.11625 "Eq. (3.11)/canonicalmomenta" | (3.11) is a functional-derivative definition; $\pi_\tau=\sigma$ is (3.14) | **wrong**, fixed |
| hep-th/0004134 "Eq. (2.4)" DJ term | (2.3); (2.4) is $F=c\epsilon$ | **wrong**, fixed; (2.6), (2.9), (2.11), (2.15) correct |
| 1505.01492 Eqs. (7)–(10), fn. 1, fn. 4 | correct; "M_UV ≃ μ" is stated there | OK |
| 1705.08950 §4 Dirichlet statement and "non-quantized 4-forms" | both present; the stated reason differs from G2's gloss | OK, gloss reworded |

The bounce-action reading and all other equation numbers of KW v3 were taken from the PDF; v1/v2 differ.

## 5. Verifier assessment (`G2_verify.py`, ran in 4.8 s wall, 2.7 s internal, memory-capped scope, exit 0; output identical to the saved file except package-download lines and elapsed time; the JSON is rewritten by every run, I restored it)

Computes (real checks): §1 field-equation variation and graviton-loop leakage; $S^4$ geometry; GB $R_{\rm GB}$ from a Riemann contraction; §2 inverse-function derivatives; §4 implicit derivatives, 60-digit root checks, tanh/arctan folds, coupled $S^4$ derivative and limit; §5 Wald entropy by contraction, first law, symplectomorphism.

Re-asserts or tests only a special case: §2c (one point, countability untested); §3a (hard-coded tautology); §3c (arithmetic on the note's own formula); §3d (algebra of the note's own mapping); §4 stable-class (one example, no "iff", no uniqueness test, no counterexample); §5a/§5d (Stokes on an assumed 1-form). The saved labels "Eq.31/Eq.13" are wrong; a stale comment says $3.22\times10^{-41}$. None of the asserts would have caught the Theorem 3 sufficiency error.

## 6. Novelty / label corrections

- **[ESTABLISHED]** (not [DERIVED HERE]): the Scheme A/B distinction (BP §2.2); sequestering needs Dirichlet fluxes and Neumann scalars (1705.08950 §4; 1812.11625); the substitution $p=\sigma(\rho_b/\mu^4)$ and the quantised-flux landscape reading (1806.03308 Eq. 2, §3; 2305.02349 Eq. 22); the gap problem for one quantised flux (BP) and its two-flux/irrational remedy (BP, 2202.06977, 2305.02349) and axion remedy (1806.03308); $\Delta\Lambda\propto1/\sigma'$ and O(1) stability for smooth $\sigma$ (1505.01492 Eq. 9 and text); Wald entropy of GB (hep-th/9305016).
- **[DERIVED HERE]** and checked: (1.9); formulas (3.3)–(3.7); the specific $(\sigma,\hat\sigma)$ table; WGC numbers (conditional); (4.1)–(4.3) as exact implicit statements; (4.5)–(4.6); Theorem 3 "only if"; (5.1), (5.4) as arithmetic.
- **[CONJECTURE]**: any physical reading of Theorem 1; WGC applicability to the locally normalised charge; Euclidean $S^4$ with real quantised flux; membrane-cycle holonomy; relevance of blow-ups for $M_{\rm UV}\simeq\mu$.

## 7. Required fixes

Applied directly to the G2 note (labels, wording, citations only; no theorem rewritten):

- A1. Corrected the equation numbers for 2305.02349, 2309.07223, 1604.04000, 1606.04958, 1812.11625, 2202.06977 and hep-th/0004134 (§4 table), including the reference table, the exec summary, the proposed E-58/JOURNAL text, and the TeX labels "[Eq. (31)]/[Eq. (13)]" in (3.9).
- A2. "precisely the … action of Kaloper" reworded to "of the same form as".
- A3. Added **[REFEREE: …]** flags at Theorems 1–5 and a referee-status line in the header.
- A4. Added 1806.03308 as the established source of the change of variables and as a counter-route to "at least two incommensurate 4-forms" (exec summary, §3.2, table prose).
- A5. 1604.04000 Eq. (34) marked a sufficient condition.
- A6. 1705.08950 gloss marked as our interpretation.
- A7. Record-updates heading marks the E-58 text as superseded by this review.

Still required (not done here; they change theorem statements or the verifier):

1. Theorem 3(1): state sufficiency with the uniqueness hypothesis, or restrict to "every root lies in $[c/m_2,c/m_1]$". Add the counterexample of C3 as a verifier check. Make Theorem 3(2) (finite $U$) the physical statement, give the regime $|v|\lesssim(M_{\rm UV}/\mu)^4$, and demote the rows at $v=200,300,10^{60}$ to "mathematical illustration, requires $M_{\rm UV}\gg\mu$".
2. Reframe Theorem 2: replace "destroys sequestering" by "at fixed $n_i$ the Legendre-dual boundary condition has no sequestering; with $n_i$ free the sequestering is resolution-limited by $\Delta\rho_b$" and give the Poisson/stationary-phase argument of §2 (or mark it **[CONJECTURE]**). Re-label parts 1–2 **[ESTABLISHED]/tautology**, keep the WGC step formula as conditional **[DERIVED HERE]**.
3. Replace "maps exactly" in Theorem 2(3) by "to second order in $\delta p_1$"; restrict the $10^{42-43}$ number to the quadratic-dominated branch; note that in the linear-dominated limit the bound is replaced by the bare step $\mu^4q_1/\sigma'$ and KW say anthropics may be avoided.
4. Theorem 1: recast as "a pair of sharp conjugate conditions"; state the Euclidean continuation convention for $\Phi$ on $S^4$ (or say the $S^4$ is a formal proxy for finite $\Omega_4,\langle R\rangle$); fix the "zero unknowns" wording; remove the $10^{241.87}$ integers unless the continuation is stated.
5. Theorem 4: scope to $|\hat\sigma''/\hat\sigma'|\lesssim\Delta\Lambda/\mu^4$; state the O(1) generic result as the KPSZ statement; say the GB case has no $\kappa^2$ variable.
6. Theorem 5: say it restates E-55/T1 Thm 5 non-closure on the assumed chart; mark the membrane-cycle and Killing-energy-defect readings **[CONJECTURE]**; mark the Wald entropy **[ESTABLISHED]**.
7. Engage 1806.03308 (and 1606.01282) in §2.2: the axion/monodromy realisation is the published answer to "which scheme", and G2 cites it only in a table.
8. Verifier: replace §3a by a computed statement (e.g. build $\Delta\Lambda$ from (1.4) with $n$ free and show the lattice-resolved response, as in C5); make §2c test countability or label it an illustration; add the C3 counterexample and a uniqueness check; correct "Eq.31/Eq.13" strings and the stale $3.22\times10^{-41}$ comment; regenerate `G2_verify_output.txt` and the JSON.
9. Keep scope honest in the executive summary: "resolves the discrete-lattice question completely" is not supported; see §8.

## 8. ERRATA E-58

E-58's open items were (a) whether a discrete flux lattice constrains compensating shifts, and (b) radiative stability of the projected quantum measure, spectra and matter algebra (**[CONJECTURE]**, tied to E-55–E-57).

G2 does not close (a) in the sense it claims: for quantised momenta the lattice gives a resolution limit $\Delta\rho_b$ (BP gap problem; conditionally $\gtrsim10^{42-43}\rho_{\rm obs}$ at 1 TeV by KW's WGC), and for continuous Dirichlet fluxes the lattice plays no role and stability reduces to a bound on $\sigma'$ over the reachable range. Both are close to known results. (b) is untouched.

**E-58 should be updated, not closed.** Proposed exact replacement of the "Resolution" and "Status" lines (to be applied by the manager; I did not edit ERRATA.md):

> - Resolution (P4-G2, P4-G2R, 2026-12-07): the discrete-flux-lattice question is **partly addressed**. **[ESTABLISHED]** Sequestering uses Dirichlet conditions on the 3-forms and Neumann on the scalars (1705.08950 §4; 1812.11625); quantising the dual momentum (BP hep-th/0004134 Eq. 2.9/2.11) is the Legendre-dual boundary condition and gives a discharge discretuum (Kaloper 1806.03308 Eq. 2 and §3; 2202.06977; 2305.02349 Eq. 22). **[DERIVED HERE]** (`G2_quantised_sequestering.md`, `G2_verify.py`, `audit/G2R_review.md`): at fixed quantum numbers the residual vacuum energy moves one-for-one with $V_{\rm vac}$ (a tautology); with the quantum number free, the lattice-resolved residual is bounded by the step $\Delta\rho_b$, which under the conditional magnetic-WGC input of 2309.07223 Eq. 40 is $\gtrsim10^{42}$–$10^{43}\rho_{\Lambda,\rm obs}$ at $M_{\rm UV}=\mu=1$ TeV on the quadratic-dominated branch; for continuous fluxes and bounded $\sigma$, $\Delta\Lambda_f/\Delta\Lambda_i=\sigma'(x_i)/\sigma'(x_f)$ and the amplification of a UV shift is controlled by $\sup\sigma'/\inf\sigma'$ over $|V_{\rm vac}|\lesssim M_{\rm UV}^4$. **[CONJECTURE]** that the compact-$U(1)$ Dirichlet amplitude reproduces continuum sequestering to lattice resolution (toy check only). Radiative stability of the projected quantum measure, spectra and matter algebra remains **[CONJECTURE]** (E-55–E-57). The Euclidean-$S^4$ flux-quantisation statements of G2 Theorems 1 and 4 are formal-proxy results pending an explicit continuation convention.
> - Status: **needs-new-work** (narrowed: the classical lattice question is reduced to the resolution bound above; the quantum-measure/algebra question is unchanged). Date: 2026-12-07.

Suggested HANDOVER row wording: "**partial.** G2 (reviewed by G2R): conditional WGC resolution bound $\Delta\rho_b\gtrsim10^{42-43}\rho_{\rm obs}$ for a single quantised flux; Scheme-A 'destroys sequestering' is a fixed-$n$ tautology; Theorem 3 needs the uniqueness hypothesis; Theorem 4 only for near-linear $\hat\sigma$; Theorem 5 restates T1 Thm 5. Citations corrected."
