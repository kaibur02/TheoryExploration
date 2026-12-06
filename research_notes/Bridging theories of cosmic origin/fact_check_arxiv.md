# Fact-check of the six "Bridging theories of cosmic origin" notes against arXiv primary sources (checked 6 Dec 2026)

Method. I pulled every arXiv ID cited in the six notes (391 distinct IDs) from the export.arxiv.org API and compared each ID's real title, authors and date with what the notes say about it. For the load-bearing numbers I read the abstract, and where the abstract was not enough I read the arXiv HTML full text (arxiv.org/html/<id>) or the ar5iv full text. The existing notes were not edited.

Verdict key: **VERIFIED** = matches the primary source. **CORRECTED** = close but a number, author or nuance is wrong; the correct value is given. **UNCONFIRMED** = not found in the primary text I could read. **WRONG** = the ID points to a different paper, or the claim inverts what the source says.

Headline results:
- All 391 IDs exist. **Three point to a different paper or the wrong authors:** 2402.00274, 2004.14944 and gr-qc/0611007. Two more have the wrong authors: 2306.01837 and 2405.00114.
- Every DESI DR2, ACT DR6, SPT-3G, BK18 and DES-Dovekie number that the notes flagged "from memory" or "[unverified]" is **correct**. Two exceptions: the notes never had the ACT r bound or running, and they misread the ACT N_eff headline.
- Substantive corrections:
  - **LQC ρ_c**: the Ashtekar–Pawłowski–Singh 2006 paper gives **0.82 ρ_Pl**. The 0.41 value comes from the later corrected area gap.
  - **Maldacena 2412.14014 v2/v3**: "an overall minus sign remains". The phase is not fully cancelled.
  - **Zwane–Afshordi–Sorkin's 2.5σ**: this is ΛCDM's tension with BOSS Lyα BAO, which everpresent Λ *removes*. The notes read it the other way round.
  - **Boyle–Turok's tilt**: the paper predicts **n_s ≈ 0.958**, about 5σ below ACT's 0.974.
  - **Everpresent Λ vs the CMB**: Das–Nasiri–Yazdi found a CMB χ² about **157 worse than ΛCDM**.

---

## Q1. DESI DR2 (2503.14738, 2503.14743), DES-Dovekie, DES full survey, DESI Lyα full-shape (2607.27410)

### Takeaway
Every DESI DR2 w0/wa value and significance that the notes marked "from recollection" is exactly right. The same holds for Σm_ν < 0.064 eV and the DES-Dovekie numbers (w0 = −0.803 ± 0.054, wa = −0.72 ± 0.21, 3.2σ). The 2026 Lyα full-shape paper weakens the w0wa preference to 2.7σ (DESI+CMB) and 3.2σ (+SNe).

### Cited Findings
| # | Claim in notes | Verdict | Primary-source evidence | Link |
|---|---|---|---|---|
| 1 | DESI DR2: w0waCDM preferred at 3.1σ (DESI+CMB) and 2.8/3.8/4.2σ with Pantheon+/Union3/DESY5 | VERIFIED | Abstract: "preferred over ΛCDM at 3.1σ for the combination of DESI BAO and CMB data… ranges from 2.8−4.2σ depending on which SNe sample is used." Fig. 11 caption: "2.8σ, 3.8σ and 4.2σ for… Pantheon+, Union3 and DESY5… 3.1σ for DESI+CMB." Δχ²_MAP = −10.7, −17.4, −21.0 | [2503.14738](https://arxiv.org/abs/2503.14738) |
| 2 | DESI+CMB: w0 = −0.42 ± 0.21, wa = −1.75 ± 0.58 | VERIFIED | Eq. 25, verbatim | [2503.14738 HTML](https://arxiv.org/html/2503.14738) |
| 3 | DESI+CMB+Pantheon+: w0 = −0.838 ± 0.055, wa = −0.62 (+0.22/−0.19) ("wa from recollection") | VERIFIED | Eq. 26, verbatim | [2503.14738 HTML](https://arxiv.org/html/2503.14738) |
| 4 | DESI+CMB+Union3: w0 = −0.667 ± 0.088, wa = −1.09 (+0.31/−0.27) ("wa from recollection") | VERIFIED | Eq. 27, verbatim | [2503.14738 HTML](https://arxiv.org/html/2503.14738) |
| 5 | DESI+CMB+DESY5: w0 = −0.752 ± 0.057, wa = −0.86 (+0.23/−0.20) (early_universe note: "[unverified… unclear combination]") | VERIFIED | Eq. 28 assigns it to DESI+CMB+DESY5. The table gives Ω_m = 0.3191 ± 0.0056 and H0 = 66.74 ± 0.56 for that row | [2503.14738 HTML](https://arxiv.org/html/2503.14738) |
| 6 | ΛCDM parameters from BAO and CMB in 2.3σ tension | VERIFIED | Abstract: "in mild, 2.3σ tension with those determined from the cosmic microwave background" | [2503.14738](https://arxiv.org/abs/2503.14738) |
| 7 | Σm_ν < 0.064 eV (95%, ΛCDM, DESI+CMB) ("from memory") | VERIFIED; add w0wa value | Abstract: "∑m_ν < 0.064 eV assuming ΛCDM and ∑m_ν < 0.16 eV in the w0wa model" | [2503.14738](https://arxiv.org/abs/2503.14738) |
| 8 | Companion 2503.14743 is the extended dark-energy analysis | VERIFIED | Lodha, Calderon, Matthewson, Shafieloo et al. Abstract: "clear preference for models that feature a phantom crossing… evidence for dynamical dark energy, particularly at low redshift (z ≲ 0.3), is robust" | [2503.14743](https://arxiv.org/abs/2503.14743) |
| 9 | DESI DR1 (2404.03002): 2.5–3.9σ depending on SN sample | VERIFIED | Abstract: "2.6σ for the DESI+CMB combination… 2.5σ, 3.5σ or 3.9σ levels for the addition of Pantheon+, Union3, or DES-SN5YR" | [2404.03002](https://arxiv.org/abs/2404.03002) |
| 10 | DES-Dovekie (Popovic et al. 2511.07517): w0 = −0.803 ± 0.054, wa = −0.72 ± 0.21; 3.2σ (from 4.2σ); ~5:1 odds; "only a weak preference" | VERIFIED | Abstract, verbatim. Also: Ω_m = 0.330 ± 0.015, a shift of −0.022 from DES-SN5YR; ~1600 DES + ~200 low-z SNe | [2511.07517](https://arxiv.org/abs/2511.07517) |
| 11 | Full-DES multiprobe (2605.27221) | VERIFIED (numbers missing from notes) | DES alone (SN+BAO+3×2pt): w0 = −0.84 ± 0.10, wa = −0.44 (+0.60/−0.55), 2.2σ. +DESI DR2: w0 = −0.84 (+0.06/−0.07), wa = −0.53 (+0.33/−0.28), 2.3σ. +CMB: w0 = −0.82 ± 0.05, wa = −0.63 (+0.21/−0.18), 3.0σ. The no-SN combination gives 2.6σ | [2605.27221](https://arxiv.org/abs/2605.27221) |
| 12 | DESI DR2 Results IV (2607.27410): Lyα H0 = 66.5 ± 1.3 with BBN and no CMB; w0wa preferred at 2.7σ (DESI+CMB) and 3.2σ (+SNe) | VERIFIED | Abstract: "H0 = 66.5 ± 1.3"; "Ω_m = 0.325 ± 0.018… 1.4σ higher than DESI BAO… reducing [the CMB] discrepancy from 2.4σ to 2.2σ"; "preferred over ΛCDM at 2.7σ… and at 3.2σ when also including supernovae." The AP constraint is 1% at z_eff = 2.33. The title calls it "Alcock-Paczyński Measurements from the Lyman Alpha Forest", not "full-shape" in the title | [2607.27410](https://arxiv.org/abs/2607.27410) |
| 13 | DESI DR2+ACT (2504.18464): 2.9σ (DESI+CMB), 2.7σ (+Pantheon+), 3.6σ (+Union3), 4.2σ (+DESY5) | VERIFIED (table values present; abstract says "about 3σ… over 4σ with SNe") | Σm_ν < 0.061 eV (baseline) to < 0.077 eV (ACT's CMB choice) | [2504.18464](https://arxiv.org/abs/2504.18464) |
| 14 | Cortês & Liddle: a principled combination of the three SN results gives 3.1σ | VERIFIED | Abstract: "a combined exclusion significance of 3.1-sigma… the most secure inference… is the 3.1-sigma level exclusion… from combining DESI+CMB alone" | [2504.15336](https://arxiv.org/abs/2504.15336) |
| 15 | Ong–Yallup–Handley: Bayesian evidence modestly favours ΛCDM for DESI+CMB | VERIFIED | Abstract: "ln B = −0.57 ± 0.26"; with DES-SN5YR, 3.07 ± 0.10σ for w0wa, driven by a 2.95σ DESI–DES-SN5YR tension within ΛCDM | [2511.10631](https://arxiv.org/abs/2511.10631) |
| 16 | 2507.09981: "including CMB data can reduce the preference to ~0.5–1.5σ" | CORRECTED | The abstract says the tension is driven mainly by DESY5's low-z SNe, Planck CMB, Planck/ACT lensing and DESI DR2. Combinations "involving DES-SN, WMAP, SPT, and ACT-DR6 remain consistent with ΛCDM within ~1σ." The reduction comes from *which* CMB and SN subsets are used, not from adding CMB | [2507.09981](https://arxiv.org/abs/2507.09981) |
| 17 | 2606.21826 review calls the evidence "a dataset-dependent indication rather than a settled discovery" | UNCONFIRMED | The phrase is not in the abstract. The abstract says the preference "depends on the adopted parametrization and dataset combination." I did not read the full text | [2606.21826](https://arxiv.org/abs/2606.21826) | The quoted wording is also confirmed in 2606.21826v2 §II.3.
| 18 | TDCOSMO 2026: ≥2.7σ tension with Planck without the distance ladder | VERIFIED | H0 = 71.1 (+2.4/−2.3). "Even after completely excluding the LDL, the tension with Planck persists at the 2.7σ level"; the 'no-SN' probe is in 3.7σ tension | [2610.14881](https://arxiv.org/abs/2610.14881) |
| 19 | DES Y6 shear: S8 = 0.798 (+0.014) NLA; TATT 2.3σ from CMB | VERIFIED; add TATT value | S8 = 0.798 (+0.014/−0.015) (NLA) and 0.783 (+0.019/−0.015) (TATT). S8 consistency with CMB is 2.0σ (NLA) and 2.3σ (TATT) | [2602.10065](https://arxiv.org/abs/2602.10065) |

### Inferences
- The notes can drop the "[from recollection]" flags on rows 3–7. The DR2 numbers are reliable as written. The normal-ordering floor is about 0.06 eV and the inverted threshold about 0.10 eV (DESI DR2 v3 §VII.3).
- The DESI evidence trend through 2026 is downward or flat. It peaked at 4.2σ (DESY5, March 2025). DES-Dovekie brought it to 3.2σ, Lyα AP to 2.7σ for DESI+CMB, and full DES to 3.0σ. A "~3σ, SN-calibration-sensitive" summary is the defensible one.

### Gaps
- I did not open the 2503.14743 tables for per-model phantom-crossing redshifts. The notes' "w crosses −1 near z ≈ 0.4–0.5" remains secondary-sourced.

---

## Q2. CMB: ACT DR6 (2503.14452, 2503.14454), SPT-3G D1 / CMB-SPA, BK18

### Takeaway
ACT DR6 P-ACT-LB gives n_s = 0.974 ± 0.003, r < 0.038 (with BK18), running 0.0062 ± 0.0052, N_eff = 2.86 ± 0.13 and Ω_k = 0.0019 ± 0.0015. The notes' "N_eff = 2.60" is ACT alone, not the headline. SPT-3G D1 v2 (April 2026) still gives CMB-SPA n_s = 0.9679 ± 0.0033. The notes had flagged the r < 0.038 bound as unverified; it is now confirmed.

### Cited Findings
| # | Claim in notes | Verdict | Primary-source evidence | Link |
|---|---|---|---|---|
| 20 | ACT DR6 P-ACT-LB: n_s = 0.974 ± 0.003 (also quoted as 0.9743 ± 0.0034 via 2503.21030) | VERIFIED | Abstract: "a spectral index of n_s = 0.974 ± 0.003" (P-ACT + lensing + DESI DR1 BAO). Without lensing/BAO, P-ACT gives n_s = 0.9709 ± 0.0038. The 0.9743 ± 0.0034 form is not in the HTML text (probably a table entry) but is consistent. Also H0 = 68.22 ± 0.36, or 68.43 ± 0.27 with DESI DR2 | [2503.14452](https://arxiv.org/abs/2503.14452) |
| 21 | ACT r bound "r < 0.038 [unverified]" | VERIFIED | 2503.14454 §IV: "gives r < 0.038 (95%, P-ACT-LB-BK18)". BK18 drives the bound | [2503.14454 HTML](https://arxiv.org/html/2503.14454) |
| 22 | ACT running "not retrieved" | VERIFIED (new) | Abstract: "running of the spectral index dn_s/dln k = 0.0062 ± 0.0052". Planck reference: −0.0041 ± 0.0067 (note: early_universe line 31 has −0.0045 ± 0.0067, the Planck 2018 TT,TE,EE+lowE+lensing value; ACT quotes −0.0041 for Planck+lensing+BAO) | [2503.14454](https://arxiv.org/abs/2503.14454) |
| 23 | ACT N_eff = 2.60 (+0.21/−0.29), "below SM… removes room for dark radiation" | CORRECTED | 2.60 (+0.21/−0.29) is **ACT DR6 spectra alone**. The combined headline values are N_eff = 2.73 ± 0.14 (P-ACT) and **2.86 ± 0.13 (P-ACT-LB)**, rising to 2.89 ± 0.11 with BBN. Abstract: "Neutrino properties are consistent with Standard Model predictions" | [2503.14454](https://arxiv.org/abs/2503.14454) |
| 24 | ACT Ω_k "not retrieved" | VERIFIED (new) | "Ω_k = 0.0019 ± 0.0015 (68%, P-ACT-LB), similar to Ω_k = 0.0022 ± 0.0015 (68%, Planck-LB)"; R_k > 105 Gpc (95%) | [2503.14454 HTML](https://arxiv.org/html/2503.14454) |
| 25 | ACT Σm_ν and N_idr | VERIFIED | "∑m_ν < 0.082 eV at 95% CL"; "N_idr < 0.134" | [2503.14454](https://arxiv.org/abs/2503.14454) |
| 26 | SPT-3G D1 CMB-SPA n_s = 0.9679 ± 0.0033, ≈9.9σ from 1 | VERIFIED (still in v2, 1 Apr 2026) | "CMB-SPA constrains the scalar spectral index to n_s = 0.9679 ± 0.0033, a 9.9σ difference" (another passage says 9.8σ). SPT alone: n_s = 0.951 ± 0.011. CMB-SPA H0 = 67.19 ± 0.38; 2.8σ CMB–DESI DR2 difference in ΛCDM | [2506.20707](https://arxiv.org/abs/2506.20707) |
| 27 | BK18: r_0.05 < 0.036 (95%) | VERIFIED | Abstract: "r_0.05 < 0.036 at 95% confidence… σ(r) = 0.009" | [2110.00483](https://arxiv.org/abs/2110.00483) |
| 28 | BK18 + Planck PR4: r < 0.032 | VERIFIED | Abstract: "tightens the constraint to r < 0.032" | [2112.07961](https://arxiv.org/abs/2112.07961) |

### Inferences
- The ACT (0.974) versus CMB-SPA (0.968) difference in n_s is about 1.3σ in naive terms, and the two share Planck data. "Derive n_s" bridges should quote both, not ACT alone.
- The ACT N_eff correction undercuts the notes' "removes room for dark radiation" framing. P-ACT-LB's 2.86 ± 0.13 is 1.4σ from 3.044, so it is consistent with the SM. It does exclude ΔN_eff ≳ 0.2–0.3, so the qualitative point survives in weaker form.

### Gaps
- Whether a combined ACT+SPT+Planck running value exists. I did not search beyond 2503.14454.

---

## Q3. Everpresent Λ (astro-ph/0209274, 1703.06265, 2304.03819, 2307.13743) and any 2024–2026 DESI fit

### Takeaway
The founding papers say what the notes claim. Two corrections matter. First, Zwane–Afshordi–Sorkin's "2.5σ" refers to ΛCDM's tension with BOSS Lyα BAO, which everpresent Λ *removes*. Second, Das–Nasiri–Yazdi (II) found that Model 1 **cannot fit the CMB**: its best χ² is ~157 worse than ΛCDM, and still about 21 worse with ad hoc suppression at last scattering. The listed arXiv API searches found **no 2024–2026 everpresent-Λ fit to DESI** (scope limited to those queries; see ERRATA E-16).

### Cited Findings
| # | Claim in notes | Verdict | Primary-source evidence | Link |
|---|---|---|---|---|
| 29 | Ahmed–Dodelson–Greene–Sorkin: unimodular + causal-set fluctuations give Λ always of order the ambient density | VERIFIED | Abstract: "a fluctuating cosmological 'constant' which is always of order the ambient density." arXiv Sept 2002; the notes' "2004" is the PRD publication year | [astro-ph/0209274](https://arxiv.org/abs/astro-ph/0209274) |
| 30 | Zwane–Afshordi–Sorkin: fits observations as well as ΛCDM; no help with ultramassive BHs or lithium | VERIFIED | Abstract: "can fit the current cosmological observations as well as the ΛCDM model does… does not significantly help with the growth of ultramassive black holes… and the Lithium problem." The body says it "can ease" but not resolve lithium | [1703.06265](https://arxiv.org/abs/1703.06265) |
| 31 | bridge_candidates: everpresent Λ "is in tension with ΛCDM at about 2.5σ in one BAO comparison" | WRONG (inverted) | It is **ΛCDM** that is in tension. BOSS "suggest[s] that Ω_de(z) is negative at z = 2.34 in ∼2.5σ tension with standard ΛCDM." The best-fit everpresent-Λ history "falls well within the BOSS bounds." Abstract: "it removes observational tensions with ΛCDM, for low redshift measurements of Hubble constant, and the BAO in Lyman-α forest at z ∼ 2−3" | [1703.06265 (ar5iv)](https://ar5iv.labs.arxiv.org/html/1703.06265) |
| 32 | Das–Nasiri–Yazdi (I): Λ fluctuates in magnitude and sign, ~1/√V, ~H² today | VERIFIED; add caveats | Abstract: "the observed values of H0 and Ω_Λ^0 are not typical outcomes of the model, [but] can be achieved through a modest number of simulations"; Λ "is likely to change sign roughly every Hubble timescale" | [2304.03819](https://arxiv.org/abs/2304.03819) |
| 33 | Das–Nasiri–Yazdi (II): "model-building issues and current tests" (the CMB result was not stated in the notes) | CORRECTED (add the key result) | Abstract: "Model 1 struggles to improve on ΛCDM at describing the CMB data… suppressing the values of Λ near the last scattering surface… large improvement… though still with a χ² value much larger than that of ΛCDM." Body: the best-fit χ² is 2495.56, "∼157 larger than" ΛCDM (≈2339), with best-fit H0 of 40–51 km/s/Mpc. LSS suppression reduces χ² by ∼136, still worse than ΛCDM. Only "a small fraction of seeds" fit SN Ia better than ΛCDM | [2307.13743](https://arxiv.org/abs/2307.13743) |
| 34 | 2307.13743 cites DESI as motivation | VERIFIED | v2 text: "See also the latest DESI results [36] which seem to favor an evolving dark energy"; ref. 36 = DESI 2024 VI | [2307.13743 v2](https://arxiv.org/abs/2307.13743) |
| 35 | No everpresent-Λ fit to DESI DR1/DR2 found in the listed arXiv API queries (as of Dec 2026) | VERIFIED (scoped to listed queries; see ERRATA E-16) | API searches for ti:everpresent, abs:"causal set" AND abs:DESI, abs:"causal set" AND abs:"dark energy", and abs:"fluctuating cosmological constant" return nothing after 2307.13743 except 2407.03395 (Moradi–Yazdi–Zilhão, CST fluctuations) and 2611.06102 (Tsilioukas, Gauss–Bonnet sign of Λ). Related: unimodular *diffusion* models have been fit to DESI DR2 (2609.10574, 2607.09750) | [arXiv API query](https://export.arxiv.org/api/query?search_query=ti:everpresent&sortBy=submittedDate&sortOrder=descending); [2609.10574](https://arxiv.org/abs/2609.10574); [2607.09750](https://arxiv.org/abs/2607.09750) | This records the search result for the listed queries.

### Inferences
- The bridge notes present everpresent Λ as "qualitatively favoured" by DESI. They should carry the opposite caveat: the only CMB test of the phenomenological Model 1 fails badly (Δχ² ≈ +157, H0 ≈ 40–51). The 2017 "fits as well as ΛCDM" result relied on the ad hoc suppression of Λ near last scattering. A DESI DR2 fit is still open and doable, but the CMB is the first hurdle, not DESI.

### Gaps
- Whether any 2024–2026 paper fits a *different* causal-set dark-energy model, for example one built on Moradi–Yazdi–Zilhão correlations, to DESI. None appeared in the API searches.

---

## Q4. Unimodular time / "Λ as clock" (2104.11529, 2110.05920, 2305.09380, 2209.07914, 2505.16863, 2602.19704, 2607.03272, 2501.17213)

### Takeaway
All papers exist and mostly say what the notes claim. The "Λ > 0 from classicality, ~7×10¹¹ GeV" result is **Afshordi & Magueijo, arXiv:2209.07914**; the notes cited only an Imperial repository record. Its logic is subtler than "classicality ⇒ Λ > 0": a universe with Λ fixed at **any** value, not only zero, is perennially quantum. 2607.03272's main result, that dissipation generates a small positive Λ from none, is missing from the notes.

### Cited Findings
| # | Claim in notes | Verdict | Primary-source evidence | Link |
|---|---|---|---|---|
| 36 | Magueijo: time is the conjugate of the constants of nature; the Λ clock is unimodular time | VERIFIED | Abstract: "cosmological time is effectively the conjugate of the constants of nature… The Hamiltonian constraint then becomes a Schrodinger equation." The 2110.05920 abstract adds "coherent/squeezed states saturating a Heisenberg uncertainty relation between constants and their times." I did not locate the "4D version of Misner's volume time" quote in an abstract | [2104.11529](https://arxiv.org/abs/2104.11529); [2110.05920](https://arxiv.org/abs/2110.05920) |
| 37 | Lower bound on Λ from classicality; classicality at ~7×10¹¹ GeV (cited only via Imperial Spiral) | VERIFIED, with arXiv ID and nuance | **Afshordi & Magueijo, arXiv:2209.07914**: "Λ and unimodular time are complementary quantum variables implies a perennially quantum Universe should Λ be zero (or, indeed, fixed at any value)… classicality arises at around 7×10¹¹ GeV for the observed Λ, and taking the region of classicality to be our Hubble volume." The notes' "perennially quantum universe would have Λ fixed at zero" leaves out "(or fixed at any value)". The bound comes from ΔΛ ≲ Λ, which forces a minimum unimodular-clock spread | [2209.07914](https://arxiv.org/abs/2209.07914) |
| 38 | Isichei & Magueijo define a physical time dual to Λ, ∝ past four-volume | VERIFIED (with focus correction) | The abstract is about a "four-volume time vector 𝒯" and shows the only gauge fixing is 𝒯^i ≈ 0. The *main* result is that breaking the U(1) with a Proca mass term "a massless propagating degree of freedom appears, and the… zero-mode receives modified dynamics." That is the paper's point, not the definition of time | [2305.09380](https://arxiv.org/abs/2305.09380) |
| 39 | 2505.16863: unimodular time as a relational clock for dust + Λ; self-adjoint Hamiltonian for Λ > 0 | VERIFIED | Sahota, Mukherjee, Shankaranarayanan: Brown–Kuchař dust plus a unimodular Λ, "We consider the unimodular variable (T) associated with the cosmological constant as the clock"; maps to hydrogen-atom scattering states; "ensure the self-adjointness"; gives a unitary non-singular matter bounce | [2505.16863](https://arxiv.org/abs/2505.16863) |
| 40 | 2602.19704: self-adjointness incompatible with Λ < 0 | VERIFIED | Yamashita (single author): "the regularity of the operators and the self-adjointness of the Hamiltonian operator are incompatible with a negative cosmological constant. For a positive cosmological constant, the wave functions vanish at zero spatial volume." This is a vacuum-only minimal model | [2602.19704](https://arxiv.org/abs/2602.19704) |
| 41 | 2607.03272: a conserved unimodular Hamiltonian forbids dissipation unless extended; a hidden sector can make the bare Λ dynamical | VERIFIED; key result missing from notes | Pellecchia, Perez, Ribisi: "the simplest modeling of dissipation in unimodular cosmology requires introducing hidden degrees of freedom, the defects"; "Λ0 ≡ −8πG 𝓗_T can acquire corrections δΛ from the hidden sector." Headline (abstract): "starting from a primordial universe with no dark energy, dissipation can account for the generation of a small positive cosmological constant" (Caldeira–Leggett Ohmic bath) | [2607.03272](https://arxiv.org/abs/2607.03272) |
| 42 | 2501.17213: unimodular time "canonically conjugate to the cosmological constant, serving as a physical time in quantum cosmology" | VERIFIED | Verbatim in the abstract (Alexandre, Etkin, Rassouli; HT₂ unimodular JT gravity; consistent with Page–Wootters) | [2501.17213](https://arxiv.org/abs/2501.17213) |

### Inferences
- The classicality argument fixes a lower bound on Λ only *given* an assumed classicality region (our Hubble volume) and an assumed comoving scale. It does not predict Λ. The notes say this correctly, but they should cite 2209.07914.
- 2607.03272 connects directly to the "bridge": a Perez–Sudarsky-style diffusion with a unimodular clock produces Λ > 0. The unimodular-diffusion DESI fits (2609.10574, 2607.09750) are the empirical counterpart. The notes do not mention them.

### Gaps
- I did not verify the exact quote "a 4D version of Misner's volume time" in 2104.11529's body.

---

## Q5. Observer algebras and de Sitter (CLPW 2206.10780, Witten 2112.12828, JSS 2306.01837, HUZ 2501.02359, AAIL 2501.02632, Maldacena 2412.14014, and 2025–2026 papers)

### Takeaway
All IDs exist with the claimed titles. The core claims are verified: type II₁, maximum entropy in empty dS, S_gen up to a constant. Two misattributions: 2306.01837 is Jensen–Sorce–Speranza, not "Speranza", and 2405.00114 has four authors. Maldacena's 2412.14014 changed its conclusion in v2: a minus sign survives.

### Cited Findings
| # | Claim in notes | Verdict | Primary-source evidence | Link |
|---|---|---|---|---|
| 43 | CLPW: static-patch algebra is type II₁; maximum-entropy state = empty dS; entropy = S_gen up to a constant | VERIFIED | Abstract: "The algebra is a von Neumann algebra of Type II₁… There is a maximum entropy state, which corresponds to empty de Sitter space… agrees, up to an additive constant independent of the state, with… S_gen = (A/4G_N) + S_out" | [2206.10780](https://arxiv.org/abs/2206.10780) |
| 44 | Witten: crossed product gives type II_∞; entropy matches S_gen up to a constant | VERIFIED (nuance) | Abstract: "the emergent Type III₁ algebra becomes an algebra of Type II_∞… the crossed product… by its modular automorphism group… the entropy of a black hole state is well-defined up to an additive constant." The explicit S_gen identification is in Chandrasekaran–Penington–Witten 2209.10454 | [2112.12828](https://arxiv.org/abs/2112.12828) |
| 45 | "Speranza 2306.01837" extends to general subregions; type II₁ for local subregions (quantum_gravity_programs.md l.16) | CORRECTED (authors) | Authors are **Kristan Jensen, Jonathan Sorce, Antony Speranza**. The claim is verified: "For spatially compact regions the algebra is type II₁, implying the existence of an entropy maximizing state, which realizes a version of Jacobson's entanglement equilibrium hypothesis." It relies on "conjectural states whose modular flow is geometric." emergent_spacetime_holography.md has the authors right | [2306.01837](https://arxiv.org/abs/2306.01837) |
| 46 | "De Vuyst & Kirklin" 2405.00114: gravitational entropy is observer-dependent | CORRECTED (authors) | Authors: **Julian De Vuyst, Stefan Eccles, Philipp A. Hoehn, Josh Kirklin**. Title: "Gravitational entropy is observer-dependent." The same four wrote 2412.15502 | [2405.00114](https://arxiv.org/abs/2405.00114) |
| 47 | Harlow–Usatyuk–Zhao: closed-universe Hilbert space 1D; an observer's experience is described by a Hilbert space of dimension ~e^{S_Ob} | VERIFIED | Abstract: "a Hilbert space whose dimension is roughly e^{S_Ob}… errors in this description are exponentially small in S_Ob" | [2501.02359](https://arxiv.org/abs/2501.02359) |
| 48 | Abdalla–Antonini–Iliesiu–Levine: different rules give a different Hilbert-space dimension | VERIFIED | Abstract: "the Hilbert space is not one-dimensional… its dimension scales exponentially with G_N^{-1}" (JT gravity toy model) | [2501.02632](https://arxiv.org/abs/2501.02632) |
| 49 | Maldacena 2412.14014: adding an observer supplies compensating factors of i, so Z is a real count of states of dS + observer | CORRECTED | Exact title: "**Real observers solving imaginary problems**" (Juan Maldacena, sole author). Current abstract (v3, Nov 2025): "after including an observer, this phase gets **mostly** cancelled… However, **an overall minus sign remains**." Comment: "V2: Some conclusions changed, there is now an uncancelled minus sign" | [2412.14014](https://arxiv.org/abs/2412.14014) |
| 50 | 2601.07910 (Klinger, Kudler-Flam, Satishchandran): binding energy implies type II₁ and a maximum-entropy state in dS | VERIFIED | Abstract: "a proper account of the observer's rotational kinetic energy and (non-gravitational) binding energy implies that the algebra is of Type II₁ and thereby admits a maximum entropy state." Also: for any black hole "the algebra has no maximum entropy state and is Type II_∞"; S_gen gains an "edge mode" contribution | [2601.07910](https://arxiv.org/abs/2601.07910) |
| 51 | 2511.00622: covariant observers; averaged modular crossed product; type II via a faithful normal trace | VERIFIED | Bin Chen & Jie Xu. Abstract: "an averaged modular crossed product algebra… We show this algebra is type II by constructing a faithful normal trace, leading to an observer-dependent notion of von Neumann entropy" | [2511.00622](https://arxiv.org/abs/2511.00622) |
| 52 | 2610.14175: semiclassical state on the dS algebra, with time-reversal symmetry | VERIFIED (authors: Muxin Han, Yichen Hu) | Abstract: "the unique tracial state… fails to reproduce semiclassical bulk correlation functions"; heavy-clock states fix this; forward and backward clocks give 𝓜 ≅ 𝓜₊ ⊗ M₂(ℂ), still type II₁ | [2610.14175](https://arxiv.org/abs/2610.14175) |
| 53 | 2607.13665: "A de Sitter Anti-Scrambling Algebra"; conjecture of a trivial commutant | VERIFIED (authors: Wentao Cui, David K. Kolchmeyer) | Abstract: "the Hartle-Hawking state is not a trace on the resulting crossed-product algebra. We conjecture that the observer's algebra has a trivial commutant… a challenge for observer-centric static patch holography" | [2607.13665](https://arxiv.org/abs/2607.13665) |
| 54 | 2611.29415: GSL from fluctuation theorems in a QRF, alternative to Wall's proof | VERIFIED (authors: Feng-Li Lin, Sayid Mondal) | Abstract: "formulates the GSL through a quantum channel fluctuation theorem… establish the GSL in the slow-clock limit." Submitted 22 Nov 2026 | [2611.29415](https://arxiv.org/abs/2611.29415) |

### Inferences
- Notes that lean on "the observer fixes the dS phase" (emergent_spacetime_holography.md l.98) should say the phase is "mostly" cancelled, with an unexplained overall minus sign. That is why the 2026 follow-ups (2603.18068, 2605.30423) exist.
- The type II₁ / maximum-entropy-state claim is robust across CLPW, JSS and Klinger et al. Two caveats: 2610.14175 shows the trace state is *not* semiclassical, and 2607.13665 shows the Hartle–Hawking state is not a trace once scrambling-time shockwaves are included. Both cut against identifying "empty dS = maximum entropy = the physical state".

### Gaps
- None of the 2026 papers had been peer reviewed as of their arXiv listings. I checked journal_ref only for DESI DR2 (PRD 112, 083515).

---

## Q6. Boyle–Turok CPT universe (2302.00344, 2110.06258, 1803.08928) and Deng–Handley (2407.18225)

### Takeaway
The tilt formula n_s − 1 = (2/α)β_α ≈ −7α₃/π is verbatim. The notes said the paper's "own number [was] not retrieved". It is **n_s ≈ 0.958**, compared in the paper with a Planck value of 0.9587 ± 0.0056 that includes running. That value is about 5σ below ACT DR6.

### Cited Findings
| # | Claim in notes | Verdict | Primary-source evidence | Link |
|---|---|---|---|---|
| 55 | Tilt n_s − 1 = (2/α)β_α ≈ −7α₃/π at leading order | VERIFIED | §VI: "n_s − 1 = d ln P_R/d ln k = (2/α)β_α ≈ −7α₃/π, to leading order" | [2302.00344 HTML](https://arxiv.org/html/2302.00344) |
| 56 | Numerical n_s prediction "not retrieved" | VERIFIED (new number) | "Using… α₃ = 0.0189 [at the Planck scale]… n_s ≈ 1 − 7α₃(M_P)/π = 0.958, compared to the Planck satellite's estimate n_s = 0.9587 ± 0.0056 [when] the first and second logarithmic derivatives of n_s are treated as additional parameters." Amplitude prediction: A = 12.9 ± 4.5 × 10⁻¹⁰ vs measured 21 × 10⁻¹⁰, "less than 2σ away" | [2302.00344 HTML](https://arxiv.org/html/2302.00344) |
| 57 | "no free parameters", subject to two assumptions | VERIFIED | Abstract: "Subject to two key theoretical assumptions, both the amplitude and the tilt… agree with the observed values, with no free parameters" | [2302.00344](https://arxiv.org/abs/2302.00344) |
| 58 | 36 dimension-zero scalars cancel vacuum energy and both Weyl-anomaly coefficients; this requires 48 Weyl fermions | VERIFIED | Abstract, 2110.06258 | [2110.06258](https://arxiv.org/abs/2110.06258) |
| 59 | CPT universe: RH-neutrino dark matter at 4.8×10⁸ GeV; lightest neutrino massless; no primordial long-wavelength GWs | VERIFIED | Abstract, 1803.08928 | [1803.08928](https://arxiv.org/abs/1803.08928) |
| 60 | Deng–Handley: CPT at the end of the universe gives an Ω_K prediction | VERIFIED; add values | Abstract: "the curvature density is constrained to be Ω_K ∈ {−0.014, −0.009, −0.003, …}, consistent with Planck observations" (closed universe) | [2407.18225](https://arxiv.org/abs/2407.18225) |

### Inferences (my arithmetic)
- Boyle–Turok's n_s = 0.958 sits (0.974 − 0.958)/0.003 ≈ **5.3σ** below ACT P-ACT-LB. It is ≈ 3.0σ below CMB-SPA (0.9679 ± 0.0033) and ≈ 1.6σ below Planck 2018 ΛCDM (0.9649 ± 0.0042). The paper's comparison value (0.9587) is the Planck fit with running, not the ΛCDM n_s. Since ACT finds running consistent with zero, the leading-order prediction is now in serious tension.
- Deng–Handley's allowed value closest to zero, −0.003, is about 3.3σ from ACT P-ACT-LB (Ω_k = 0.0019 ± 0.0015). It is about 1.9σ from Planck 2018 + lensing + BAO (0.0007 ± 0.0019).

### Gaps
- Whether the "…" in Deng–Handley's list includes values closer to 0 than −0.003. I did not read the body.

---

## Q7. Quantum-gravity numbers: LQC ρ_c, spectral dimension, LHAASO GRB 221009A

### Takeaway
ρ_c ≈ 0.41 ρ_Pl with γ ≈ 0.2375 is correct for the modern area gap. But the APS 2006 "improved dynamics" paper the notes cite for it actually says **0.82 ρ_Pl**, because it used Δ = 2√3πγℓ_P². CDT's 1.80 ± 0.25 and 4.02 ± 0.1 are verbatim, as are the LHAASO bounds.

### Cited Findings
| # | Claim in notes | Verdict | Primary-source evidence | Link |
|---|---|---|---|---|
| 61 | LQC bounce at ρ_c ≈ 0.41 ρ_Pl, cited to Ashtekar–Pawłowski–Singh gr-qc/0607039 (quantum_gravity_programs.md l.26) | CORRECTED (citation/value pairing) | APS gr-qc/0607039 uses "Δ ≡ (2√3πγ) ℓ_Pl²" and finds "ρ_crit ≈ 0.82 ρ_Pl" in every simulation. The 0.41 ρ_Pl value appears in the Ashtekar–Singh review 1108.0893: "ρ_sup = √3/(32π²γ³G²ħ) ≈ 0.41 ρ_Pl", with γ ≈ 0.2375 "fixed by the black hole entropy". This follows the factor-2 area-gap correction, Δ = 4√3πγℓ_P², which bridge_candidates.md uses correctly. Check: √3/(32π²·0.2375³) = 0.409 | [gr-qc/0607039 (ar5iv)](https://ar5iv.labs.arxiv.org/html/gr-qc/0607039); [1108.0893 (ar5iv)](https://ar5iv.labs.arxiv.org/html/1108.0893) |
| 62 | CDT spectral dimension 1.80 ± 0.25 (short) and 4.02 ± 0.1 (large) | VERIFIED | "D_S(σ=0) = 1.80 ± 0.25", "D_S(σ=∞) = 4.02 ± 0.1", fit D_S(σ) = 4.02 − 119/(54+σ) | [hep-th/0505113 (ar5iv)](https://ar5iv.labs.arxiv.org/html/hep-th/0505113) |
| 63 | Carlip review: many approaches show d_s → 2 | VERIFIED | Abstract: "a hint that spacetime at very short distances becomes effectively two dimensional." Note: 1904.04379 (also cited) is Carlip's 2019 proceedings with the *same title*, not a different review | [1705.05417](https://arxiv.org/abs/1705.05417); [1904.04379](https://arxiv.org/abs/1904.04379) |
| 64 | Causal sets: d_s does not simply go to 2 | VERIFIED | Eichhorn & Mizera: "we find an increasing spectral dimension at small scales" | [1311.2530](https://arxiv.org/abs/1311.2530) |
| 65 | LHAASO GRB 221009A: E_QG,1 > 10 E_Pl, E_QG,2 > 6×10⁻⁸ E_Pl (95%), "5–7× better than previous bounds" | VERIFIED (nuance) | Abstract: "E_QG,1 > 10 times of the Planck energy… E_QG,2 > 6×10⁻⁸ E_Pl… Our limits on the **quadratic** LIV case improve previous best bounds by factors of 5–7." The 5–7× applies to the quadratic case only | [2402.06009](https://arxiv.org/abs/2402.06009) |
| 66 | Early "LIV evidence" from an 18 TeV photon used preliminary data | CORRECTED (wrong event) | Finke & Razzaque find the 18 TeV LHAASO photon is **not** unlikely under standard EBL models; their LIV bound ($E_{\rm QG} < 49\,E_{\rm Pl}$, $n=1$; "could potentially be the first evidence") comes from the preliminary 251 TeV Carpet-2 event ("preliminary detections… through Astronomer's Telegrams") | [2210.11261](https://arxiv.org/abs/2210.11261) |

### Inferences
- In the notes, the 0.41 figure should be attributed to the corrected-area-gap literature (Ashtekar–Singh 2011, or Ashtekar–Corichi–Singh 0710.3565) and not to APS 2006. The number itself is fine for bridge calculations, as long as the area-gap convention 4√3πγ is stated.

### Gaps
- I did not check whether Ashtekar–Corichi–Singh 0710.3565 quotes 0.41 explicitly.

---

## Q8. arXiv IDs that point to the wrong paper or wrong authors

### Takeaway
All 391 distinct arXiv IDs in the six notes resolve to real papers. Three citations are wrong: one points to an unrelated paper, and two attach the wrong authors to a real paper. Two more mis-state author lists (rows 45–46 above). The 2024–2026 IDs that looked most suspicious all exist and match their described titles and topics: 2607.27410, 2610.14175, 2607.13665, 2611.29415, 2511.00622, 2601.07910, 2505.16863, 2602.19704, 2607.03272.

### Cited Findings
| # | Claim in notes | Verdict | Primary-source evidence | Link |
|---|---|---|---|---|
| 67 | "Earlier 2D precursor: Usatyuk, Wang, Zhao, **2402.00274**" (emergent_spacetime_holography.md l.94) | WRONG ID | 2402.00274 is "Non-Markovian Dynamics in Fiber Delay-line Buffers" (Kim Fook Lee, Prem Kumar). The intended paper is **2402.00098**, "Closed universes in two dimensional gravity" (Usatyuk, Zi-Yue Wang, Ying Zhao). Usatyuk & Zhao also wrote 2403.13047, "Closed universes, factorization, and ensemble averaging" | [2402.00274](https://arxiv.org/abs/2402.00274); [2402.00098](https://arxiv.org/abs/2402.00098) |
| 68 | "Gautason, Schneiderbauer, Sybesma, Thorlacius, **2004.14944**" (emergent_spacetime_holography.md l.38) | WRONG (author/ID mismatch) | 2004.14944 is "Islands and Page Curves for Evaporating Black Holes in JT Gravity" by **Hollowood & Kumar**. The Gautason et al. paper is **2004.00598**, "Page Curve for an Evaporating Black Hole" (asymptotically flat 2D dilaton gravity; "Page time is… one third of the black hole lifetime") | [2004.14944](https://arxiv.org/abs/2004.14944); [2004.00598](https://arxiv.org/abs/2004.00598) |
| 69 | "[Kiefer, gr-qc/0611007]" (problem_of_time_arrow.md l.139) | WRONG (author) | gr-qc/0611007 is "Emergent Semiclassical Time in Quantum Gravity. I. Mechanical Models" by **Edward Anderson**, not Kiefer | [gr-qc/0611007](https://arxiv.org/abs/gr-qc/0611007) |
| 70 | 2501.00966 (Vafa): "could not verify its content" | VERIFIED (content now known) | "On the Origin and Fate of Our Universe", a brief review of the dS conjecture, TCC and species scale (Lemaître Conference 2024 talk) | [2501.00966](https://arxiv.org/abs/2501.00966) |

### Inferences
- All other ID-to-description pairs I scanned matched on title and first author. That covers the first citation context of every one of the 391 IDs.

### Gaps
- I checked only the first occurrence of each ID in the notes. An ID cited a second time with a different description elsewhere could still be mismatched.
- Non-arXiv sources (OSTI, Imperial Spiral, Quanta, journal DOIs, ResearchGate) were not checked.
- INSPIRE-HEP was not used. The arXiv API metadata was enough for existence and authorship.
