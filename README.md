# TheoryExploration

**Can a team of AI research agents do honest cosmology?** This repository is one long attempt to find out:
four phases of research into where time, space and the universe come from, with every derivation checked by a
script, every claim labelled, an independent audit of its own work, and its negative results kept in plain sight.

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-uv%20%2B%20numpy%20%2F%20scipy%20%2F%20sympy-3776ab)
![Data](https://img.shields.io/badge/data-DESI%20DR2%20%C2%B7%20Planck%20%C2%B7%20DES-6a4ce2)
![Status](https://img.shields.io/badge/status-paused%20after%20Phase%204-lightgrey)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/media/bayes-factor-dark.png">
  <img src="docs/media/bayes-factor-light.png" alt="Bar chart on a log scale: everpresent Lambda model 1 has a Bayes factor against LCDM of about 4e-11 to 1.2e-10, model 2 about 1e-4, both inside the decisive-evidence region">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/media/citation-audit-dark.png">
  <img src="docs/media/citation-audit-light.png" alt="Segmented bar of 503 citations: 387 match the source, 25 mismatch, 10 overstated, 81 could not be checked automatically">
</picture>

<sub>Both charts are drawn from numbers in the project's own notes by
[`tools/readme-charts/make_charts.py`](tools/readme-charts/make_charts.py).</sub>

### How the work was done

```mermaid
flowchart LR
  lit[Read the literature<br/>arXiv IDs verified] --> derive[Derive a connection]
  derive --> verify["*_verify.py<br/>sympy / numerics / real data"]
  verify --> label{Label every claim}
  label --> est[ESTABLISHED]
  label --> der[DERIVED HERE]
  label --> con[CONJECTURE]
  der --> referee[Independent referee<br/>a different model]
  referee -->|errors found| errata[ERRATA.md<br/>RETRACTED in place]
  errata --> derive
```

## Why it matters

Most of the conversation about AI and science is either hype or dismissal. This is a worked example with the
receipts: what agents got right (routine derivations, a likelihood pipeline that reproduces DESI's published
fits), what they got wrong (80 corrections, 35 citations that did not say what was claimed), and how much of the
value came from the checking rather than the generating. For cosmology itself it leaves clearly documented
negative results, including what appears to be the first test of everpresent Λ against DESI 2025 data that
properly averages over its random histories, so nobody needs to walk these routes again blind.

## Why open source

Research by AI agents is only worth anything if someone else can check it. Every number here can be re-run with
one `uv` command, every citation can be followed, and every retraction is left where it happened. Publishing
the code, the audit and the errata together is the point: it lets physicists judge the results, and lets
people building research agents see exactly where they fail.

## What's next

The project is paused at the end of Phase 4. These are the open follow-ups, from
[`HANDOVER.md`](HANDOVER.md):

- **Harden and write up EV1.** A full-CMB check of the best everpresent-Λ histories, then more replicates or
  annealed importance sampling to tame the scatter in the deep tail, then a short paper-style write-up.
- **Human expert review.** Find a cosmologist willing to referee EV1 and, if it holds, take responsibility as
  an author. Nothing here has been reviewed by a human physicist yet.
- **Track E.** Test δQ = 0 and Q ∝ ρ_de with massive neutrinos (Σm_ν).
- **CLASS physics.** Independent nonzero evolution in a second gauge, early-time precision and BBN yields.
- **Operator algebras (Tracks F and G).** Constraints, physical dressing, observables and the 4D trace.
- **Send the arXiv 2611.32987 typos to its authors.**

This repository is actively maintained: corrections are logged in [`ERRATA.md`](ERRATA.md) as they are found,
and issues pointing out errors are especially welcome.

---

Read [`HANDOVER.md`](HANDOVER.md) first if you are picking up this project to continue the work.

**Audit status (2026-12-07).** The audit reproduced the classical calculations, the linear de Sitter first-law match, and fits or saved fit evaluations from the current code. The 4D observer algebra, its physical trace and positive Λ floor remain conjectural. The proposed finite nonlinear spreads on the audited unbounded Λ supports were withdrawn. The everpresent-Λ penalties are sampled results, Track D significances are synthetic Fisher scenarios, and Track E significance depends on the current likelihood approximation (since refit on the validated Phase 4 pipeline, see below). See [ERRATA.md](ERRATA.md) and the [audit reports](audit/).

## In plain language: what we found, and does it matter?

*Written 2026-12-07, when the project was paused after Phase 4. AI agents did all of this work. No human physicist has reviewed it.*

**The question.** The project looked for connections between published ideas about where time, space and the universe come from, then tried to prove or test those connections. Most of the ideas involve the cosmological constant (Λ), the "dark energy" that makes the universe's expansion speed up.

**What we found:**

1. **Our own earlier work needed many corrections.** An independent audit of Phases 1–3 logged 80 corrections in [`ERRATA.md`](ERRATA.md). Of 503 citations checked, 35 did not match or overstated what the cited paper says; these were corrected in the text. No fabricated references were found, but 81 could not be checked automatically. The routine calculations held up. The more ambitious claims were downgraded to unproven conjectures, or withdrawn.
2. **The project's central idea did not survive.** That idea was to use Λ as the "clock" for an observer in a de Sitter universe. We proved obstructions to the specific versions we built, and independent reviewers confirmed them. Whether *every* version fails is still unproven.
3. **"Everpresent Λ" fits current data very poorly.** This is a proposal from causal-set theory in which Λ fluctuates randomly over cosmic history. We tested it against the latest data (DESI 2025 galaxy surveys, supernovae and a summary of CMB data), averaging over all the random histories the model allows. The data favour the standard model (ΛCDM) over it by odds of roughly 10 billion to 1. It is not strictly ruled out: a very rare lucky history can fit. An earlier study had already found this model disfavoured by CMB data. Ours is, as far as we could find, the first such test with DESI 2025 data that averages properly over the random histories.
4. **The other models we tested do no better than the standard model:**
   - **Bimodular gravity (2025).** To our knowledge, this is its first comparison with real data. No version beat ΛCDM.
   - **A matter-to-Λ energy-transfer model.** It gives a small improvement in fit that is not statistically significant. It is also a known model that others have already published on.
5. **The rest were theory checks:**
   - **Vacuum-energy "sequestering".** Its quantised version cannot by itself guarantee the small observed Λ, under an assumption we state.
   - **Unimodular quantum cosmology.** Most of what we derived was already known. We did confirm five typos in a recent paper (arXiv 2611.32987).

**Impact.** Nothing here changes our understanding of the origin of time, space or the universe. Of the models tested, none fits the data better than the standard ΛCDM model. Two things have some value:
- clearly documented negative results, so others need not repeat these routes;
- reproducible, validated analysis code. The likelihood code reproduces DESI's published fits.

**Is anything worth publishing?**
- **Everpresent-Λ test (EV1): possibly, as a short paper.** It is modest and incremental: it confirms and sharpens an existing conclusion with newer data. First it would need two things:
  - a full-CMB check of the best-fitting histories, plus tighter estimates for the rare cases;
  - review by a human expert, who would take responsibility as an author.
- **Bimodular-gravity fit: at most a brief note.** Its value is that it is the first data comparison for that model. It has been checked by the project manager but not yet by an independent referee.
- **Typos in arXiv 2611.32987:** better sent to the paper's authors than published.
- **Everything else: not significant enough to publish on its own.** It is either known, negative for constructions only we proposed, or a reproduction of published results.

## Project Status (2026-12-07)

| Phase | Report | Research Notes & Scripts | State |
|---|---|---|---|
| **Phase 1: Bridging theories of cosmic origin** | [`reports/Bridging theories of cosmic origin.md`](reports/Bridging%20theories%20of%20cosmic%20origin.md) | `research_notes/Bridging theories of cosmic origin/` (`bridge_calc.py`, `fact_check_arxiv.md`, 6 survey notes) | **done — audited** |
| **Phase 2: Unimodular observer clock proofs** | [`reports/Unimodular observer clock proofs.md`](reports/Unimodular%20observer%20clock%20proofs.md) | `research_notes/Unimodular observer clock proofs/` (`A_theorem_proof.md`–`D_data_falsifiers.md`, `track{A,B,C,D}_verify.py`) | **done — audited** |
| **Phase 3: Perturbation likelihoods, scrambling, bi-unimodular sequestering & GB audit** | [`reports/Phase 3 extensions.md`](reports/Phase%203%20extensions.md) | `research_notes/Phase 3 extensions/` (`E_cmb_perturbation_likelihood.md`–`H_causal_set_gb_audit.md`, `track{E,F,G,H}_verify.py`) + [`tools/`](tools/README.md) | **done — audited** |
| **Phase 4: Audit and pivot** | [`reports/Phase 4 audit and pivot.md`](reports/Phase%204%20audit%20and%20pivot.md) | `research_notes/Phase 4/` (L1, E2/E3, T1, EV1, D1, B1 notes and verifiers), [`audit/`](audit/), `tools/everpresent/`, `tools/bimodular/` | **partial — T2 in progress** |

## Summary of Results

### Phase 4 — Audit and pivot
The audit and literature check (L1) moved the project away from a 4D global zero-mode observer clock. The [Phase 4 report](reports/Phase%204%20audit%20and%20pivot.md) has the details; the results are mostly negative:
- **T1 [DERIVED HERE]:** scoped no-go for a global HT zero-mode clock in the stated pure-global setting, after referee review and fixes. Physical centrality and tensor splitting stay [CONJECTURE]. Localized observers and edge modes (T2) are in progress.
- **EV1 [DERIVED HERE]:** everpresent Λ against DESI DR2 BAO + DES-Dovekie SNe + the CMB prior has seed-marginalised B ≈ 4·10⁻¹¹–1.2·10⁻¹⁰, decisively disfavoured but not excluded; B is an order-of-magnitude statement.
- **E3 [DERIVED HERE]:** Closure 2 gives Δχ² = −6.51 and −4.63 (with DES-Dovekie) against matched linear ΛCDM, below 3σ. [ESTABLISHED] It is published interacting-vacuum ΛCDM, so this is a reproduction.
- **B1a [DERIVED HERE]:** bimodular gravity has no sensible variant that beats ΛCDM by both AIC and BIC on DESI DR2 + DES-Dovekie. This is a background-level negative; Stage 2 was not run.
- **Audit [DERIVED HERE]:** the citation inventory has 503 rows: 387 OK, 25 MISMATCH, 10 OVERSTATED and 81 UNCHECKABLE.

### Phase 1 — Finding the smallest unbuilt bridge
[DERIVED HERE] With the background volume held fixed in $H_U$, the linear de Sitter entropy variation matches the CLPW observer-energy coefficient. [CONJECTURE] The HT zero mode realizes the 4D observer representation, modular action and trace. [RETRACTED: the earlier summary gave the full sampled penalty as a bound, 2026-12-07, see ERRATA E-6] The Phase 4 seed-marginalised test (EV1) replaces that penalty with a Bayes factor B ≈ 10⁻¹⁰ against ΛCDM (disfavoured, not excluded). The quick/full sampled BAO minima were Δχ² = +79.39615/+86.58095 (80/327 histories after cuts); joint penalties were +559.40335/+753.44571. The [Phase 1 report](reports/Bridging%20theories%20of%20cosmic%20origin.md) gives the sampling settings.

### Phase 2 — Classical clock maps, FRW, horizon thermodynamics, and Fisher scenarios
- **Track A [DERIVED HERE]:** Classical canonical maps, the integral for an assumed entropy weight, and the $+3\pi Gm^2$ split between the prescribed pure-dS and SdS horizon deformations. [CONJECTURE] Physical trace and 4D observer action.
- **Track B [DERIVED HERE]:** Flat FRW horizon identities and conditional clock and slow-roll estimates. [CONJECTURE] The inflationary clock handover and resulting algebra type.
- **Track C:** [ESTABLISHED] Jacobson–Visser’s causal-diamond first law; [DERIVED HERE] independent de Sitter geometric reproduction and local 3-form relations. The original local-sequestering formula is superseded.
- **Track D [DERIVED HERE]:** Area-entropy cancellation and a calibrated background fit. For the DES-Dovekie scenario, the synthetic DR3, five-year DESI + SO + Rubin, Euclid and combined calculations give conditional $3.49\sigma$, $5.05\sigma$, $6.24\sigma$ and $8.23\sigma$.

### Phase 3 — Perturbation likelihoods, shockwave scrambling, bi-unimodular algebra & GB audit
- **Track E [DERIVED HERE]:** The Phase 3 numbers (Closure 2 Δχ² of −4.55 and −3.11, local 2.13σ and 1.76σ equivalents, Closure 1 penalty of about +1688) came from the earlier likelihood and are superseded by the Phase 4 refit on the validated pipeline. With matched linear matter, Closure 1 has γ < 4.3·10⁻⁷ (95%, CMB+PR4+DESI) and a penalty of about +1668 at γ = 0.00107. Closure 2 gives Δχ² = −6.51 and −4.63 (nominal ΔBIC −0.01 and +3.19, one extra parameter), below 3σ. [ESTABLISHED] Closure 2 is published interacting-vacuum ΛCDM. Nonlinear modelling and significance calibration remain open.
- **Track F [DERIVED HERE]:** The linear projected Green function has zeros near $32.89^\circ$ and $144.15^\circ$. The negative s-wave and finite-band kernel survive with their stated assumptions. [CONJECTURE] The physical trace and tetrad doubling.
- **Track G [DERIVED HERE]:** The assumed two-pair classical symplectic map and fixed-density Wald split survive. [CONJECTURE] The physical algebra, universal weak-gravity floor and quantum radiative stability.
- **Track H [DERIVED HERE]:** Conditional Poisson arithmetic and a sign-dependent bare Euclidean Gauss–Bonnet weight. [CONJECTURE] The effective cosmological sign, instability and laboratory reach.

## Conventions & Reproducibility
- Claims are explicitly tagged: **[ESTABLISHED]**, **[DERIVED HERE]**, or **[CONJECTURE]**.
- [ERRATA.md](ERRATA.md) records December 7 changes to earlier notes. The companion verification outputs retain their original wording.
- All symbolic and numerical checks are reproducible via `uv`:
  ```bash
  uv run --with numpy --with scipy --with sympy python3 "research_notes/Bridging theories of cosmic origin/bridge_calc.py" --quick
  for t in A B C D; do
    uv run --with numpy --with scipy --with sympy python3 "research_notes/Unimodular observer clock proofs/track${t}_verify.py"
  done
  for t in E F G H; do
    uv run --with numpy --with scipy --with sympy python3 "research_notes/Phase 3 extensions/track${t}_verify.py"
  done
  ```
  *(For Track E's live modified-`CLASS` + `CAMB` + Planck/PR4/DESI/Dovekie check, rebuild the patched Boltzmann environment via `bash tools/cosmo_boltzmann/setup_cosmo_tools.sh` — see [`tools/README.md`](tools/README.md) for the full tool catalog and exact pinned upstream commits.)*

## License

[MIT](LICENSE). Data products used by the scripts (DESI, Planck, DES, Pantheon+) remain under their own terms and are downloaded, not redistributed.
