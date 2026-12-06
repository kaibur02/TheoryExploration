# The Cosmological Constant Problem, Dark Energy and Related Missing Pieces (status as of Dec 2026)

> Method note (read first): arxiv.org and its mirrors (alphaxiv, web3.arxiv) could not be fetched from this session's network, so everything below comes from web-search snippets, abstracts quoted in them, and canonical references I know well. Canonical papers are cited by their arXiv/DOI URL even where I could not re-open them in this session; those are marked "(canonical ref, not re-fetched)". The numerical values in the "computed" bullets are my own arithmetic from Planck-2018-like inputs (h = 0.674, Ω_Λ = 0.685, t0 = 13.8 Gyr). They are not quotes. **Observation** means what a measurement gives. **Interpretation** means what a theory reads into it. The two are labelled throughout.

---

## Q0. The vacuum-energy problem, the coincidence problem, and the proposed solutions (background for all other sections)

### Takeaway
The observed vacuum energy, ρ_Λ ≈ (2.24 meV)^4 ≈ 2.5×10^-47 GeV^4, is 10^-120 to 10^-123 in Planck units, depending on whether you use the reduced or the non-reduced Planck mass. Naive QFT estimates overshoot it by about 10^120 with a Planck-scale cutoff, about 10^55 from the electroweak/Higgs sector, and about 10^44 from QCD. As of 2026 no proposed solution is both accepted and tested. The anthropic/landscape route is the most widely cited "explanation". Unimodular gravity and sequestering remove the radiative-instability part of the problem but do not predict the value. Everpresent Λ, holographic dark energy and the swampland are the approaches that make the value depend on cosmic history, and so are the ones that can be falsified.

### Cited Findings
**The size of the problem (observation plus standard QFT reasoning)**
- Reviews treat the cosmological constant problem as the mismatch between the zero-point energy of quantum fields and the measured ρ_Λ. Martin (2012) argues that a careful, Lorentz-invariant calculation (dimensional regularisation) gives ρ_vac ∝ m^4 ln(m²/μ²) summed over massive SM particles, which reduces the discrepancy from the folklore "10^120" to roughly 10^55 (dominated by the heaviest particles: top, Higgs, W, Z). — [Martin 2012, "Everything you always wanted to know about the CC problem" (canonical ref, not re-fetched)](https://arxiv.org/abs/1205.3365)
- Weinberg's 1989 review frames the "old" problem as why ρ_Λ is not of order M_P^4 (or at least the electroweak or QCD scale), and sets out a no-go theorem against adjustment mechanisms based on a scalar field. — [Weinberg, Rev. Mod. Phys. 61, 1 (1989) (canonical ref, not re-fetched)](https://doi.org/10.1103/RevModPhys.61.1)
- Computed (my arithmetic, Planck-2018 inputs h = 0.674, Ω_Λ = 0.685):
  - ρ_crit = 8.10×10^-47 h² GeV^4, so ρ_Λ = 2.52×10^-47 GeV^4 and ρ_Λ^{1/4} = 2.24 meV.
  - In reduced-Planck units, ρ_Λ/M_P^4 = 7.2×10^-121 (M_P = 2.435×10^18 GeV). In non-reduced units, ρ_Λ/M_Pl^4 = 1.1×10^-123 (M_Pl = 1.22×10^19 GeV).
  - Λ = 3Ω_Λ H0²/c² = 1.09×10^-52 m^-2, so Λ l_P² = 2.8×10^-122.
  - QFT overshoots: Higgs-potential vacuum energy |V(v)| ~ m_H² v²/8 ≈ 1.2×10^8 GeV^4 is about 5×10^54 ρ_Λ, and Λ_QCD^4 ≈ (0.2 GeV)^4 is about 6×10^43 ρ_Λ.
  - So the familiar statements "ρ_Λ ≈ (2.3 meV)^4" and "10^-122" are both correct to within the stated conventions. "10^-122" is Λ l_P², and "10^-120/-123" is ρ_Λ in reduced or non-reduced Planck units.

**The "why now" (coincidence) problem**
- In ΛCDM, ρ_Λ/ρ_m ∝ a³. The two are equal only at z ≈ 0.3 (a ≈ 0.77). That today's observers live within about one e-fold of this crossing is the "coincidence problem". Everpresent Λ was designed so that ρ_Λ ~ ρ_crit at every epoch, which removes the problem. — [Das, Nasiri, Yazdi 2023, Aspects of Everpresent Λ (I)](https://arxiv.org/pdf/2304.03819)

**Weinberg's anthropic bound and the string landscape**
- Weinberg (1987) showed that if Λ varies across a multiverse, galaxies form only if ρ_Λ is at most of order a few hundred times the matter density at the epoch of galaxy formation. That makes a small positive Λ "typical" for observers. The prediction (about 1–2 orders of magnitude above zero) came before the 1998 supernova discovery. — [Weinberg, PRL 59, 2607 (1987) (canonical ref, not re-fetched)](https://doi.org/10.1103/PhysRevLett.59.2607)
- Bousso-Polchinski (2000) supplied a mechanism. Four-form fluxes give a "discretuum" of vacua with spacing fine enough to contain ρ_Λ ~ 10^-120 M_P^4. KKLT (2003) constructed metastable de Sitter vacua, and estimates of the landscape run to ~10^500 vacua. — [Bousso & Polchinski 2000 (canonical ref, not re-fetched)](https://arxiv.org/abs/hep-th/0004134); [KKLT 2003 (canonical ref, not re-fetched)](https://arxiv.org/abs/hep-th/0301240)
- The swampland de Sitter conjecture (2018 onward) directly challenges the existence of such metastable dS vacua (see below; [Arjona & Nesseris, 2409.14990v2](https://arxiv.org/html/2409.14990v2), reconstructs the swampland conjectures with DESI DR1 BAO data — note: previously mislabeled here as a "JCAP 2025 hilltop-quintessence paper").

**Unimodular gravity: Λ as an integration constant and as a conjugate to time**
- In unimodular gravity, √(−g) is fixed (or volume-preserving diffeomorphisms are imposed). Only the traceless Einstein equations follow from the action. The Bianchi identity then returns the full equations, with Λ appearing as an integration constant. A constant vacuum energy in T_μν therefore drops out of the field equations and does not gravitate.
- Henneaux & Teitelboim (1989) wrote a fully covariant version in which Λ becomes a dynamical, canonically conjugate partner of a "cosmic time" T_Λ given by a spacetime 4-volume (T_Λ = ∫ d^4x ∂_μ T^μ). Λ is constant on-shell but quantum-mechanically complementary to 4-volume time. — [Henneaux & Teitelboim, Phys. Lett. B 222, 195 (1989) (canonical ref, not re-fetched)](https://doi.org/10.1016/0370-2693(89)91251-3)
- Unruh (1989) used unimodular time as the time variable for canonical quantum gravity, giving a Schrödinger-like equation with Λ as the "energy". — [Unruh, PRD 40, 1048 (1989) (canonical ref, not re-fetched)](https://doi.org/10.1103/PhysRevD.40.1048)
- Magueijo (2021) generalised the idea that the conjugate of each "constant" acts as a clock: "the conjugate of Λ was identified with a time variable, which turned out to be Misner's volume time". — [Magueijo 2021, Cosmological time and the constants of nature](https://arxiv.org/pdf/2104.11529)
- Interpretation: unimodular gravity solves the radiative-stability part of the problem, because loop corrections no longer feed into the gravitating Λ. It does not explain why the integration constant is about 10^-122.

**Vacuum-energy sequestering (Kaloper-Padilla 2013–2017)**
- The mechanism prevents any SM vacuum energy, classical or quantum, from sourcing curvature. It does this with global (non-local) constraints that involve the total spacetime volume. The residual Λ_eff is fixed by the spacetime average of the matter stress-tensor trace (Λ_eff = ¼⟨T^μ_μ⟩) over the whole history of the universe.
- Stated consequences: "the vacuum curvature of an old and large universe is not zero, but very small", w_DE ≈ −1 is a transient, and "the Universe will collapse in the future". — [Kaloper & Padilla (1406.0711, long paper; PRL 2014 short version)](https://www.arxiv.org/abs/1406.0711)
- Later versions: a local, diffeomorphism-invariant formulation (2015), extension to graviton loops (2016), vacuum-transition suppression by ratios of spacetime volumes (2016), and a "global" version (D'Amico, Kaloper, Padilla et al. 2017). — [Kaloper et al. 1505.01492](https://www.arxiv.org/pdf/1505.01492); [1604.04000](https://arxiv.org/abs/1604.04000v1); [1606.04958](https://ar5iv.labs.arxiv.org/html/1606.04958); [1705.08950](https://arxiv.org/abs/1705.08950v1)

**Causal-set "everpresent Λ" (Sorkin)**
- Λ is a stochastic function of cosmic time. It fluctuates around zero with magnitude near the critical density at each epoch. Sorkin first gave the heuristic argument in 1987 and published it in the early 1990s. — [Das, Nasiri, Yazdi 2023 (I)](https://arxiv.org/html/2304.03819v2)
- Mechanism: in unimodular causal-set quantum gravity, Λ is conjugate to the 4-volume V, which equals the number of causal-set elements N in Planck units. Poisson fluctuations give ΔV ~ √V, so Δ Λ ~ 1/ΔV ~ V^{-1/2}. With V ~ H^-4 this gives Λ ~ H² ~ ρ_crit/M_P². Today V ~ 10^244 in Planck units, so Λ ~ 10^-122. Sorkin made this "prediction" in the 1990s, before the 1998 discovery of acceleration. — [Ahmed, Dodelson, Greene, Sorkin 2004, "Everpresent Λ"](https://arxiv.org/abs/astro-ph/0209274); [Causal-set cosmology review 2311.14881](https://arxiv.org/pdf/2311.14881)

**Holographic dark energy (CKN 1999, Li 2004)**
- Cohen-Kaplan-Nelson's UV/IR bound requires that a region of size L not contain more energy than a black hole of the same size: L³ Λ_UV^4 ≲ L M_P², which gives ρ_vac ≲ M_P²/L². Taking L = H0^-1 gives ρ ~ M_P² H0² ~ ρ_Λ,obs. — [CKN, PRL 82, 4971 (1999) (canonical ref, not re-fetched)](https://arxiv.org/abs/hep-th/9803132)
- A 2026 paper notes that cosmological holographic dark energy rests "more specifically on the Cohen–Kaplan–Nelson UV/IR energy bound". — [arXiv:2611.17374](https://arxiv.org/pdf/2611.17374)
- Li (2004) used the future event horizon R_h as L: ρ_DE = 3c² M_P² / R_h², with w = −1/3 − (2/3c)√Ω_DE. Hubble-scale L gives the wrong equation of state (w = 0, per Hsu 2004). — [Li 2004 (canonical ref, not re-fetched)](https://arxiv.org/abs/hep-th/0403127)

**Degravitation**
- Arkani-Hamed, Dimopoulos, Dvali & Gabadadze (2002) and Dvali, Hofmann & Khoury (2007) proposed that gravity acts as a high-pass filter: G_N(L²□) is effectively weaker for sources with wavelength ≳ L ~ H0^-1. A large vacuum energy would then barely gravitate. The idea is closely tied to massive or resonance gravitons. — [ADDG 2002 (canonical ref, not re-fetched)](https://arxiv.org/abs/hep-th/0209227); [Dvali-Hofmann-Khoury 2007 (canonical ref, not re-fetched)](https://arxiv.org/abs/hep-th/0703027)

**Swampland de Sitter conjecture and quintessence**
- Obied, Ooguri, Spodyneiko & Vafa (2018) conjectured |∇V| ≥ c·V/M_P with c ~ O(1) for any consistent quantum-gravity EFT, which forbids (meta)stable dS. A refined version (Ooguri-Palti-Shiu-Vafa 2018) allows tachyonic maxima. Agrawal-Obied-Steinhardt-Vafa (2018) concluded that dark energy should be quintessence with w > −1 today and an O(1) slope. — [OOSV 2018 (canonical ref, not re-fetched)](https://arxiv.org/abs/1806.08362); [Agrawal et al. 2018 (canonical ref, not re-fetched)](https://arxiv.org/abs/1806.09718)
- In "most viable quintessence models … these conjectures are at a mild level of tension", while the distance criterion is "typically well fulfilled". — [News from the Swampland review 2307.15060](https://arxiv.org/pdf/2307.15060)

**The "dark dimension" (Montero-Vafa-Valenzuela 2022)**
- The Distance/Duality conjecture applied to the tiny Λ predicts a tower of light states with m ~ Λ^{α}, α ≈ 1/4. Combined with experimental bounds, this singles out one mesoscopic extra dimension of length l ~ λ Λ^{-1/4}, which lies in the micron range. Dark-matter candidates are KK gravitons in that dimension. — [Montero, Vafa, Valenzuela 2022 (2205.12293)](https://arxiv.org/pdf/2205.12293.pdf); [summary in 2507.03090](https://arxiv.org/html/2507.03090v1)
- Computed: Λ^{-1/4} in length units is ħc/ρ_Λ^{1/4} = 197.3 MeV·fm / 2.24 meV ≈ 88 μm. The dark dimension takes R ~ 10^-1 to 10^-4 × this, which gives R ~ 1–10 μm.

**Axion-like early dark energy (EDE) for the Hubble tension**
- EDE models add a field with V ∝ [1 − cos(φ/f)]^n (n ≈ 3). It contributes about 10% of the energy density near z_c ~ 3500 and then decays faster than radiation. This shrinks the sound horizon r_d and raises the CMB-inferred H0 toward about 70–72 km/s/Mpc. — [Poulin, Smith, Karwal, Kamionkowski 2019 (canonical ref, not re-fetched)](https://arxiv.org/abs/1811.04083)
- A DESI DR2 Lyα-forest analysis (2026) finds H0 = 66.5 ± 1.3 km/s/Mpc in ΛCDM using only Lyα plus a BBN prior, with no CMB. That is a low-H0 result independent of the CMB, and it does not ease the tension with SH0ES-type values (~73). — [DESI DR2 Results IV (arXiv:2607.27410)](https://arxiv.org/abs/2607.27410)

### Inferences
- The "10^120" is convention- and regularisation-dependent: it is ~10^120–123 for a Planck cutoff but only ~10^55 for the SM-computed contribution (Martin). The strongest form of the problem is the electroweak/Higgs one (~10^55), because those physics scales are measured, not speculative.
- Only four approaches produce a number near the observed value from first principles: everpresent Λ (V^{-1/2}), holographic/CKN (M_P² H²), the anthropic bound (galaxy-formation density), and sequestering (spacetime-averaged T, sized by the universe's lifetime). All four tie the value to cosmic size or age. Unimodular gravity, degravitation and the swampland set the value by fiat or input.

### Gaps
- I could not find a 2025–2026 status review or observational test of sequestering against DESI.
- I found no 2025–2026 degravitation papers confronting DESI.
- I could not verify the latest ACT DR6 / SPT-3G bounds on the EDE fraction f_EDE (believed to have tightened in 2025), so no number is given.

---

## Q1. What DESI DR1 (2024), DR2 (2025) and the 2026 updates show about w0, wa, and what that does to each theory

### Takeaway
**Observation.** DESI BAO combined with the CMB and supernovae consistently prefers the quadrant w0 > −1, wa < 0, and w0 + wa < −1. That means a phantom-like w < −1 at z ≳ 0.4–0.5 crossing to w > −1 today.

The significance of this preference varies:

| Data / analysis | Preference over ΛCDM |
|---|---|
| DR1 (2024) | 2.5–3.9σ |
| DR2 (Mar 2025), DESI + CMB | 3.1σ |
| DR2 + Pantheon+ / Union3 / DESY5 | 2.8σ / 3.8σ / 4.2σ |
| DR2 + recalibrated DES-Dovekie SNe (Nov 2025) | 3.2σ |
| Lyα full-shape (Jul 2026), + CMB | 2.7σ |
| Lyα full-shape (Jul 2026), + CMB + SNe | 3.2σ |

No combination has reached 5σ. Critical reviews (late 2025 to 2026) call the signal dataset-dependent and possibly driven by low-z supernova systematics.

**Interpretation.** Taken at face value, the data disfavour a pure cosmological constant. They also disfavour any single minimally coupled quintessence field, because such a field cannot cross w = −1. They mildly favour swampland-style "w > −1 today" readings and stochastic or evolving models such as everpresent Λ and an evolving dark dimension.

### Cited Findings
**DESI DR1 (April 2024, arXiv:2404.03002)**
- DESI + CMB + SNe gave 2.5σ (Pantheon+), 3.5σ (Union3) and 3.9σ (DESY5) preference for w0waCDM.
- Best fits (as I recall them; not re-fetched): Pantheon+ w0 = −0.827 ± 0.063, wa = −0.75 (+0.29/−0.25); Union3 w0 = −0.64 ± 0.11, wa = −1.27 (+0.40/−0.34); DESY5 w0 = −0.727 ± 0.067, wa = −1.05 (+0.31/−0.27). — [DESI 2024 VI](https://arxiv.org/pdf/2404.03002)

**DESI DR2 BAO (March 2025, arXiv:2503.14738)**
- DESI + CMB alone gives 3.1σ in favour of dynamical dark energy, or 2.7σ without CMB lensing. "All dataset combinations favor w0 > −1 and wa < 0." — [DESI DR2 Results II](https://arxiv.org/pdf/2503.14738) (via search summary)
- Adding Pantheon+, Union3 or DESY5 gives 2.8σ, 3.8σ and 4.2σ. Pantheon+ is closest to ΛCDM. — [DESI DR2 Results II](https://arxiv.org/pdf/2503.14738); [Cortês & Liddle 2504.15336](https://arxiv.org/html/2504.15336v3)
- Best fits for DESI DR2 + CMB + SN, quoted in a secondary paper's table:
  - Pantheon+: w0 = −0.838 ± 0.055, wa = −0.62 (+0.22/−0.19). The wa value is from my recollection; only w0 is confirmed in the snippet.
  - Union3: w0 = −0.667 ± 0.088, wa ≈ −1.09 (+0.31/−0.27). The wa value is from my recollection.
  - DESY5: w0 = −0.752 ± 0.057, wa = −0.86 (+0.23/−0.20).
  - Source: [2505.18900 (secondary table)](https://arxiv.org/pdf/2505.18900); primary [2503.14738](https://arxiv.org/pdf/2503.14738)
- From my recollection of DR2, flagged as not re-verified here: DESI + CMB alone gives w0 ≈ −0.42 ± 0.21, wa ≈ −1.75 ± 0.58. In ΛCDM, DESI BAO and CMB parameters differ by about 2.3σ. Σmν < 0.064 eV (95%, ΛCDM, DESI + CMB), which pushes against the oscillation minimum of about 0.059 eV.
- Cortês & Liddle argue that the three SN compilations overlap, so the significances should not be treated as independent. A principled combination gives about 3.1σ, and they recommend DESI + CMB alone as "the most secure inference". — [Cortês & Liddle 2504.15336](https://arxiv.org/html/2504.15336v3)
- A model-independent Nature Astronomy analysis finds DR2 "shows a stronger dynamical signal than DR1" across BAO and SN distance probes. — [Nature Astronomy s41550-025-02669-6](https://link.springer.com/article/10.1038/s41550-025-02669-6)

**SN recalibration (Nov 2025)**
- DES-Dovekie, a photometric recalibration of about 1600 DES-SN5YR SNe Ia, reduces the preference to 3.2σ, from 4.2σ for DES-SN5YR. With DESI DR2 + CMB it gives w0 = −0.803 ± 0.054, wa = −0.72 ± 0.21. The authors call this "only a weak preference for evolving dark energy". — [DES Collaboration 2511.07517](https://arxiv.org/html/2511.07517v2)
- Reanalyses of Pantheon+ and Union3.1 give 3.2σ and 3.4σ respectively, which brings the SN samples into closer agreement. — [2511.07517 / follow-ups via search](https://arxiv.org/html/2511.07517v1); [2605.27221](https://arxiv.org/pdf/2605.27221)

**Critical reviews (late 2025 to 2026)**
- DR2 gives about 3σ for most combinations and up to about 3.8σ for some. The preference is "biased by low-redshift DES-SN5Y supernovae". When low-z SNe Ia are excluded, "our analysis no longer requires a dynamical dark energy". — [Is Dark Energy Dynamical in the DESI Era? 2512.10585](https://arxiv.org/html/2512.10585v2)
- "BAO has yet to stabilise". The trend is toward consistency with DR1 full-shape results, which may show no dynamical signal from DESI data alone (revised March 2026). — [2504.04417v4](https://arxiv.org/html/2504.04417v4)
- A 2026 review describes the evidence as "a dataset-dependent indication rather than a settled discovery". — [2606.21826](https://arxiv.org/pdf/2606.21826)
- One 2026 analysis found no statistically significant support for dynamical dark energy or phantom crossing under global Bayesian model comparison, despite local improvements in fit. — [via search summary: Pith citation page](https://pith.science/citations/5a63f770-4f2f-4edb-a9d7-ed36c2c5935c) (secondary; low confidence)

**2026 DESI updates**
- DESI DR2 Results IV (arXiv:2607.27410, submitted 29 July 2026, v3 4 Aug 2026) reports Lyα-forest Alcock-Paczyński full-shape measurements.
  - In ΛCDM: Lyα + BBN gives H0 = 66.5 ± 1.3 km/s/Mpc and Ωm = 0.325 ± 0.018, which is about 1.4σ higher than DESI BAO.
  - In w0wa: 2.7σ for DESI + CMB and 3.2σ with SNe. This is slightly weaker than the DR2 BAO-only headline. — [DESI DR2 Results IV](https://arxiv.org/abs/2607.27410); [validation paper 2607.27411](https://arxiv.org/pdf/2607.27411)
- DES Year 6 results (January 2026) are consistent with w = −1. — [telescoper.blog, 22 Jan 2026](https://telescoper.blog/2026/01/22/dark-energy-survey-year-y6-results-day/) (secondary)
- A full DES multi-probe dynamical dark energy paper appeared in May 2026. — [2605.27221](https://arxiv.org/pdf/2605.27221) (details not retrieved)

**Phantom crossing**
- In the DESI-preferred CPL fits, w crosses −1 near z ≈ 0.4 (another paper says z ~ 0.5). — [search results: 2605.27301, 2609.26517](https://arxiv.org/pdf/2605.27301)
- The best fits favour "w0 > −1, wa < 0, w0 + wa < −1", which is quintom-type behaviour. A single canonical scalar cannot do this, which motivates two-field, non-minimally coupled or modified-gravity models. — [Quintom theory after DESI DR2, 2505.24732](https://arxiv.org/pdf/2505.24732)

**Implications by theory (published interpretations)**
- **Swampland / quintessence.**
  - Single-field quintessence with exponential potentials is strained. Arjona & Nesseris note that "string-inspired quintessence models with exponential potentials are not supported by observations" and that multi-field models are a proposed way out. — [Arjona & Nesseris 2409.14990](https://arxiv.org/html/2409.14990v2)
  - S-dual quintessence rolling near a local maximum is claimed to be compatible with the distance, dS and TCC conjectures and with DESI DR2. — [Anchordoqui, Antoniadis, Lüst 2503.19428](https://arxiv.org/html/2503.19428v3)
  - Tada interprets the DESI signal as a canonical scalar and discusses the swampland implications. — [2404.05722](https://arxiv.org/html/2404.05722v2)
  - A May 2026 analysis puts swampland-motivated priors on the slope. Those priors exclude the ΛCDM limit. — [2605.22362](https://arxiv.org/pdf/2605.22362.pdf); see also [2605.10476](https://arxiv.org/pdf/2605.10476)
- **Dark dimension.** Bedroya, Obied, Vafa & Wu (2507.03090, accepted in PRD) let the radius of the dark dimension evolve. They report "excellent agreement" with DESI + SN, with the dimension expanding in the matter era and shrinking recently. DESI and SN data "independently favor non-zero values of c′ and c … within the expected range suggested by the Swampland criteria". — [2507.03090](https://arxiv.org/html/2507.03090v3); [PRD accepted 10.1103/1rsq-cv2m](https://journals.aps.org/prd/abstract/10.1103/1rsq-cv2m)
  - A 2026 5D Casimir-energy realisation is reported as consistent with DESI BAO. — [2603.19819](https://arxiv.org/html/2603.19819v1)
- **Holographic dark energy.** HDE, agegraphic and Ricci variants have been refit to DESI DR2 combined with Pantheon+, DES-Dovekie, DESY5 and RSD data, and variants with a scale-dependent Barrow exponent are engineered to give phantom crossing. — [2607.09732](https://arxiv.org/abs/2607.09732); [2603.15178](https://arxiv.org/abs/2603.15178); [2607.26089](https://arxiv.org/pdf/2607.26089); [2509.02945](https://arxiv.org/pdf/2509.02945v2)
  - One of these (2509.02945) reports that ACT data favour a quintom path from w > −1 early to w < −1 late.
- **Everpresent Λ.** The authors of Aspects of Everpresent Λ (II) note that "the latest DESI results seem to favor an evolving dark energy" and call this motivation. I found no published fit of everpresent Λ to DESI DR1 or DR2 (see Q3). — [2307.13743](https://arxiv.org/html/2307.13743v2)
- **Sequestering.** It predicts that w ≈ −1 is transient and that the universe will eventually collapse, so a drift of w away from −1 is qualitatively in its spirit. I found no paper confronting it with DESI. — [Kaloper-Padilla 1406.0711](https://www.arxiv.org/abs/1406.0711)

### Inferences
- The robust observational statement as of Dec 2026 is "about 3σ (range 2.7–4.2σ, converging toward ~3–3.2σ after SN recalibration) preference for w0 ≈ −0.7 to −0.85, wa ≈ −0.6 to −1.1 in CPL". The trend from DR2 BAO (Mar 2025) through DES-Dovekie (Nov 2025) to DR2 Lyα full-shape (Jul 2026) is slightly downward or stable, not rising toward 5σ.
- Effect on each theory if the signal holds:
  - Anthropic landscape: survives, since dS vacua can sit alongside a rolling component, but it loses its main selling point that w = −1 exactly.
  - Unimodular gravity and pure CC: disfavoured at about 3σ.
  - Swampland: gains, because it predicts w0 > −1. It must still explain the apparent phantom past, and the leading explanations are multi-field models, coupled dark matter–dark energy, or the claim that the crossing is an artefact of the CPL fit.
  - Everpresent Λ: qualitatively favoured, since it naturally gives fluctuating, sign-changing effective w including "phantom" episodes. Quantitatively untested against DESI.
  - Li-type holographic dark energy: its natural w(z) decreases with time (w falls as Ω_DE grows), which runs opposite to DESI's preferred direction (w rising toward −1 from below). This is my reading of Li's formula, not a published conclusion I retrieved.
- The phantom crossing is the sharpest theoretical problem. Minimally coupled single-field quintessence, which is what the swampland naively favours, cannot cross w = −1. So either the CPL crossing is spurious (a thawing-quintessence fit is often comparable), or new physics is needed: interacting dark sector, non-minimal coupling, a varying-radius dark dimension, or modified gravity.

### Gaps
- I could not open the DESI primary papers. The exact DR2 wa values for the Pantheon+ and Union3 combinations, and the DESI + CMB-only values, are from memory and a secondary table.
- I could not confirm whether DESI published DR2 full-shape (non-Lyα) results in 2026, or any DR3 previews.
- I could not confirm whether Euclid or Rubin cosmology results bearing on w0/wa appeared by late 2026.

---

## Q2. Exact formulas and repeatedly noted numerical coincidences

### Takeaway
Every "coincidence" in the list is a restatement of one fact: ρ_Λ ~ M_P² H0² (Λ ~ H0² ~ 1/t0²), which holds because we live at the epoch when Ω_Λ ~ Ω_m. The mesoscopic numbers follow arithmetically: (2.2 meV)^4, an 88 μm length, 10^-122 in Planck units, and a de Sitter entropy of about 3×10^122. Theories that build ρ_Λ ~ M_P² H² in by construction (everpresent Λ, CKN/holography) "explain" the coincidence.

### Cited Findings
- **Computed (my arithmetic, h = 0.674, Ω_Λ = 0.685, t0 = 13.8 Gyr):**
  - ρ_Λ = 3 Ω_Λ M_P² H0² exactly in flat FRW, with reduced M_P. Numerically, 3 × 0.685 × (2.435×10^18 GeV)² × (1.44×10^-42 GeV)² = 2.52×10^-47 GeV^4 = (2.24 meV)^4.
  - Λc² t0² ≈ 1.86 and H0 t0 ≈ 0.95. So "Λ ~ 1/t0²" holds to within a factor of 2.
  - t0/t_P ≈ 8.1×10^60, so (t_P/t0)² ≈ 1.5×10^-121. This gives Λ l_P² ≈ 2.8×10^-122 ≈ 1.9 (t_P/t0)², the Planck-unit form of "Λ ~ 1/t0²". It is also why everpresent Λ (Λ ~ V^{-1/2} ~ t^-2) lands on the right number.
  - Length scale: ħc/ρ_Λ^{1/4} ≈ 88 μm (the commonly quoted "85 μm"; the value depends on H0 and Ω_Λ). A 2π factor changes it by an order of magnitude, so the statement is order-of-magnitude.
  - de Sitter horizon entropy: S_dS = π R_dS²/l_P² with R_dS = √(3/Λ), so S_dS = 3π/(Λ l_P²) ≈ 3.3×10^122. The number "N_dof ~ 1/(Λ l_P²) ~ 10^122" is this up to 3π. In Banks' and Fischler's proposal, Λ is set by the (finite) dimension of the Hilbert space, ~exp(S_dS). — [Banks 2000, "Cosmological breaking of supersymmetry…" (canonical ref, not re-fetched)](https://arxiv.org/abs/hep-th/0007146)
  - Trans-Planckian censorship (TCC, Bedroya-Vafa 2019) bounds the lifetime of dS at T ≲ H^-1 ln(M_P/H). With today's H0, ln(M_P/H0) ≈ 139, so the bound is roughly 10^2 Hubble times. — [Bedroya & Vafa 2019 (canonical ref, not re-fetched)](https://arxiv.org/abs/1909.11063)
- **Neutrino coincidence.** ρ_Λ^{1/4} ≈ 2.2 meV, compared with:
  - the solar splitting √Δm²_21 ≈ 8.6 meV and the atmospheric splitting √|Δm²_31| ≈ 50 meV (standard oscillation values, not re-fetched);
  - DESI DR2's cosmological bound Σmν < 0.064 eV (95%, ΛCDM; from memory, see Q1).
  - So ρ_Λ^{1/4} is within a factor of about 4–20 of neutrino mass scales. The dark-dimension literature links both to the same Λ^{1/4} tower, and "neutrino dark energy" (mass-varying neutrinos) models exploit the link. I did not retrieve a 2025–2026 source on this specifically.
- **Dark-dimension formula.** The tower scale is m ~ Λ^{1/4} with l ~ λ Λ^{-1/4}, giving a micron-scale dimension. Vafa (press, 2025) says the dimension's size and the dark-energy value are linked, so "changing one changes the other". — [Montero-Vafa-Valenzuela 2205.12293](https://arxiv.org/pdf/2205.12293.pdf); [404 Media coverage](https://404media.co/dark-dimension-hypothesis-study)
- **CKN / holographic.** ρ ≲ M_P²/L², with L = H0^-1, gives ρ ~ M_P² H0², the same formula as above. — [CKN 1999 (canonical ref)](https://arxiv.org/abs/hep-th/9803132); [2611.17374](https://arxiv.org/pdf/2611.17374)
- **Everpresent Λ formula.** Λ ~ ±1/√V (Planck units), with V the past 4-volume, so Λ ~ H² and Ω_Λ ~ O(1) at all times. — [Ahmed-Dodelson-Greene-Sorkin 2004](https://arxiv.org/abs/astro-ph/0209274); [2304.03819](https://arxiv.org/pdf/2304.03819)
- **Dirac large numbers (computed, standard constants):**
  - e²/(4πε0 G m_p m_e) ≈ 2.3×10^39.
  - Age of the universe in atomic time units, t0/(e²/(4πε0 m_e c³)) ≈ 4.6×10^40.
  - t0/t_P ≈ 8×10^60, which is about the square of 10^30 and the square root of 10^122.
  - Number of baryons in the Hubble volume is about 10^78–10^80.
  - Hence 1/(Λ l_P²) ≈ (t0/t_P)² ≈ (10^61)². This "N ~ 10^122 ~ (10^61)²" pattern is the large-numbers form of the coincidence.
- **Padmanabhan's "CosMIn".** He proposed that Λ l_P² ≈ 3 e^{−24π²μ}, with μ ≈ 4π, follows from a conserved "cosmic information" number. I could not re-verify the exact formula this session, so it is in Gaps.

### Inferences
- "Λ ~ H0² ~ 1/t0²", "ρ_Λ ~ M_P² H0²", "10^-122 = (t_P/t0)²" and "S_dS ~ 10^122" are one coincidence, not four. "ρ_Λ^{1/4} ~ m_ν" and "Λ^{-1/4} ~ 85–90 μm" are further restatements in particle or length units. Only the neutrino-scale match involves an independently measured quantity, so it is the only one that could be an independent clue rather than a restatement. Even that match is loose, within a factor of 4–20.

### Gaps
- I could not verify Padmanabhan's CosMIn formula (Λ l_P² = 3 exp(−24π²μ), μ = 4π).
- I found no 2025–2026 primary source quantifying a neutrino-mass/Λ link after DESI's tight Σmν bound.

---

## Q3. Status and latest tests of causal-set everpresent Λ, and of quantum unimodular gravity ("Λ as a clock")

### Takeaway
**Everpresent Λ** has the most striking "prediction" track record: Λ ~ 10^-120 was stated before 1998. Its phenomenology is less settled.
- 2004 and 2018 papers found stochastic realisations that fit SNe and the background as well as ΛCDM.
- The 2023 "Aspects (I/II)" series built more careful models. Some random seeds beat ΛCDM on SNe, but the models "struggle at describing [the] CMB", and the preferred fluctuations are smaller than typical everpresent-Λ fluctuations.
- No DESI DR1/DR2 fit was found as of Dec 2026.

**Quantum unimodular gravity** (Henneaux-Teitelboim, Unruh, Magueijo):
- It provides Λ ↔ 4-volume "time" complementarity.
- Magueijo and collaborators (2021–2023) derived consequences such as a lower bound on Λ from early-universe classicality, and classicality emerging at about 7×10^11 GeV for the observed Λ.
- It remains a theoretical framework without a distinctive late-time observational test.

### Cited Findings
**Everpresent Λ**
- Origin: Sorkin's heuristic argument (1987), developed in the 1990s.
  - Λ is "a stochastic function of cosmic time that will vary from one realization of the scenario to another".
  - It fluctuates around zero with magnitude near the critical density at each epoch.
  - It follows from "basic ingredients in causal set theory": discreteness, number–volume correspondence, and unimodular Λ–V conjugacy.
  - [Das, Nasiri, Yazdi 2023 (I)](https://arxiv.org/html/2304.03819v2)
- Ahmed, Dodelson, Greene & Sorkin (2004, PRD 69, 103523) gave the first phenomenological model. Λ performs a random walk with step size ∝ √(ΔN) and is sourced by the volume of the past. — [astro-ph/0209274](https://arxiv.org/abs/astro-ph/0209274)
- Zwane, Afshordi & Sorkin (2017/2018, CQG) found that everpresent Λ "can fit the current cosmological observations as well as the ΛCDM model". It did not significantly help with ultramassive high-z black holes or the lithium problem. — [1703.06265](https://arxiv.org/abs/1703.06265)
- Das, Nasiri & Yazdi, Aspects of Everpresent Λ (II) (2023):
  - "for a small fraction of seeds Model 1 is capable of producing realizations that fit SN Ia data better than ΛCDM";
  - suppressing Λ near last scattering improves the fit, but the CMB χ² stays well above ΛCDM's.
  - Nasiri's thesis: the model "struggles at describing CMB", and the fluctuations favoured in a model-independent analysis are smaller than typical everpresent-Λ fluctuations.
  - [2307.13743](https://arxiv.org/html/2307.13743v2); [Yazdi talk/slides, U. Toronto](https://www.physics.utoronto.ca/documents/745/Yazdi.pdf)
- Review: causal-set approaches to open cosmology problems, including everpresent Λ, are covered in [2311.14881](https://arxiv.org/pdf/2311.14881).
- As of Dec 2026, multiple searches found no paper fitting everpresent Λ to DESI DR1/DR2 BAO. The 2023 authors themselves cite DESI's evolving-dark-energy hint as motivation. — [search: 2307.13743 text](https://arxiv.org/html/2307.13743v2)

**Quantum unimodular gravity / "Λ as a clock"**
- Henneaux-Teitelboim (1989): Λ is canonically conjugate to the 4-volume time T_Λ. Unruh (1989): unimodular time gives a Schrödinger-type quantum gravity in which Λ plays the role of energy. — [HT 1989](https://doi.org/10.1016/0370-2693(89)91251-3); [Unruh 1989](https://doi.org/10.1103/PhysRevD.40.1048) (canonical refs, not re-fetched)
- Magueijo (2021), "Cosmological time and the constants of nature":
  - cosmological time is effectively the conjugate of the constants of nature;
  - for Λ, the conjugate time "turned out to be Misner's volume time";
  - "depending on the constant(s) dominating the dynamics in each region of phase space, we should employ different times".
  - [2104.11529](https://arxiv.org/pdf/2104.11529); [companion 2110.05920](https://arxiv.org/pdf/2110.05920)
- Alexandre & Magueijo (2021) found that using several clocks at once yields semiclassical states only when effectively one clock is imposed. — [2110.10835](https://arxiv.org/pdf/2110.10835v1)
- Magueijo & co-author (2022), "Lower bound on the cosmological constant from the classicality of the early Universe": Λ and unimodular time are complementary quantum variables. A "perennially quantum" universe would have Λ fixed at zero, so a classical universe requires Λ > 0. For the observed Λ, classicality emerges at about 7×10^11 GeV rather than at the Planck scale. — [Imperial Spiral record](https://spiral.imperial.ac.uk/entities/publication/f8ed355e-8e71-471a-92d6-6008a6cf167c)
- Magueijo (2023), "Evolving laws and cosmological energy", links evolving constants to non-conservation of energy, with unimodular time as one of the clocks. — [2306.08390](https://www.arxiv.org/abs/2306.08390)

### Inferences
- Everpresent Λ is not ruled out, but its viability depends on model choices that are not yet fixed: how Λ responds to the volume, and how it is suppressed at recombination. DESI's ~3σ hint of evolving, possibly phantom-crossing w is qualitatively the kind of signal it produces, since its effective w fluctuates and can cross −1 freely, unlike quintessence. Its generic fluctuation amplitude (|ΔΩ_Λ| ~ O(1) per Hubble time) appears larger than what CMB, BAO and SNe allow.
- The unimodular "Λ as clock" programme turns Λ's value into a question of quantum state and conjugate time. That is conceptually closest to linking Λ with the origin of time. It does not, however, give a number for Λ, and the 2022 classicality argument gives only a lower bound (Λ > 0).

### Gaps
- No DESI-era (2024–2026) test of everpresent Λ was found. It may exist but be absent from the search index.
- I found no Magueijo papers from 2024–2026 on unimodular time; the most recent retrieved is 2023. The "2021–2025" range in the brief could not be confirmed past 2023.

---

## Q4. Which approaches naturally tie Λ to the origin or age of the universe, or to a notion of time?

### Takeaway
Six approaches build in an explicit link between Λ and time:
1. **Everpresent Λ.** Λ ~ V^{-1/2} ~ H² ~ 1/t², which is age-dependent by construction.
2. **Unimodular gravity / Henneaux-Teitelboim / Unruh / Magueijo.** Λ is the conjugate of a 4-volume cosmic time, a quantum clock.
3. **Sequestering.** Λ_eff is fixed by spacetime averages over the whole history of the universe, including its future, and requires a finite (eventually collapsing) universe.
4. **Holographic dark energy.** Λ is set by the horizon size L ~ 1/H or the future event horizon.
5. **The swampland/TCC.** Dark energy must roll and dS must decay within about ln(M_P/H) Hubble times. The evolving dark dimension also ties ρ_DE(t) to a time-varying radius.
6. **The anthropic/landscape route.** This ties Λ to the time at which observers, or galaxies, appear.

Pure unimodular and degravitation approaches leave the value of Λ itself unexplained.

### Cited Findings
- **Everpresent Λ.** Λ fluctuates with magnitude ~ρ_crit at each epoch and is "a stochastic function of cosmic time". The 4-volume (the number of causal-set elements, i.e. the past's "age" in Planck units) sets the scale. — [2304.03819](https://arxiv.org/html/2304.03819v2); [Ahmed et al. 2004](https://arxiv.org/abs/astro-ph/0209274)
- **Unimodular gravity.** The conjugate of Λ is Misner's volume time. Λ and unimodular time are complementary quantum variables, and classicality requires Λ > 0. — [Magueijo 2104.11529](https://arxiv.org/pdf/2104.11529); [Imperial Spiral](https://spiral.imperial.ac.uk/entities/publication/f8ed355e-8e71-471a-92d6-6008a6cf167c)
- **Sequestering.** The curvature of "an old and large universe is not zero, but very small", w ≈ −1 is transient, and "the Universe will collapse in the future". The residual Λ is set by spacetime-volume averages, so the age and lifetime of the universe enter the value. — [1406.0711](https://www.arxiv.org/abs/1406.0711)
- **Holographic dark energy.** ρ_DE ∝ M_P²/L² with L = the Hubble radius or future event horizon (Li 2004). "Agegraphic" dark energy explicitly uses the age of the universe as L. — [CKN](https://arxiv.org/abs/hep-th/9803132); [2607.09732 (HDE / agegraphic / Ricci with DESI DR2)](https://arxiv.org/abs/2607.09732)
- **Swampland, TCC and the dark dimension.**
  - The dS conjecture forbids stable dS, so dark energy must evolve.
  - In the evolving-dark-dimension fits, the radius expands in the matter era and shrinks recently, so ρ_DE(t) tracks a geometric modulus.
  - [2409.14990](https://arxiv.org/html/2409.14990v2); [2507.03090](https://arxiv.org/html/2507.03090v3)
- **Anthropic.** Weinberg's 1987 bound compares ρ_Λ with the matter density at the epoch of galaxy formation, linking Λ to when structure, and hence observers, appear. — [Weinberg 1987 (canonical ref)](https://doi.org/10.1103/PhysRevLett.59.2607)

### Inferences
- The tightest link between Λ and the origin or age of the universe is everpresent Λ (Λ ~ 1/√(age-4-volume)), which is also the only one to have "predicted" the magnitude before observation. Next is the unimodular/HT pair, where Λ is the "energy" conjugate to cosmic time. A bridge between the two exists in the literature: causal-set Λ is unimodular Λ with a discrete 4-volume.
- Sequestering is unusual in tying Λ to the whole history of the universe, future included. It is therefore acausal or global in character, and it predicts a finite lifetime that could in principle connect to DESI's hint of w drifting above −1. No such test was found.
- DESI-type evolving dark energy, if confirmed at ≥5σ, would favour the time-linked approaches over a pure CC. Present data (about 3σ, dataset-dependent) cannot yet discriminate among everpresent Λ, swampland quintessence, holographic or dark-dimension models.

### Gaps
- I found no paper that systematically compares these time-linked approaches against DESI DR2 on common footing.
- I found no 2025–2026 literature connecting sequestering's predicted collapse time to the DESI w0/wa posteriors.
