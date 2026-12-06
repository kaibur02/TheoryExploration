# TheoryExploration

Deep research into gaps and solutions for scientific theories.

## Current project: Bridging theories of cosmic origin

**Question:** What are the leading theories of the origin of time, space and the universe? Where exactly are they incomplete? And which pairs of theories share a structure that nobody has connected yet? The aim is to find the *smallest bridge* between existing pieces of knowledge and to put forward a candidate theory backed by correct physics, math and data.

**Status:** Complete (first pass), 2026-12-06. Read the final report: [`reports/Bridging theories of cosmic origin.md`](reports/Bridging%20theories%20of%20cosmic%20origin.md). See [`PROGRESS.md`](research_notes/Bridging%20theories%20of%20cosmic%20origin/PROGRESS.md) for the live handover log.

| Stage | Output | State |
|---|---|---|
| 1. Survey the field (6 threads) | `research_notes/Bridging theories of cosmic origin/*.md` | done |
| 2a. Check citations and numbers against arXiv | `fact_check_arxiv.md` | done |
| 2b. Develop and test the bridge theory | `bridge_theory_development.md`, `bridge_calc.py` | done |
| 3. Final report | `reports/Bridging theories of cosmic origin.md` | done |

### Research notes

| File | Covers |
|---|---|
| `quantum_gravity_programs.md` | String theory/AdS-CFT, loop quantum gravity and loop quantum cosmology, causal sets, CDT, asymptotic safety, group field theory, amplitudes; results that recur across approaches (e.g. UV spectral dimension ≈ 2) |
| `early_universe_cosmology.md` | Inflation vs. alternatives, no-boundary/tunneling debate, BGV theorem, ACT DR6 / SPT / BK18 constraints, H0 and S8 tensions, DESI DR2 |
| `emergent_spacetime_holography.md` | Ryu–Takayanagi, islands/Page curve, ER=EPR, Jacobson's thermodynamic gravity, holography for de Sitter space |
| `problem_of_time_arrow.md` | Wheeler–DeWitt, Page–Wootters, thermal time, Janus point, Past Hypothesis, von Neumann algebra (type II) observer results |
| `cosmological_constant_dark_energy.md` | Vacuum-energy problem, unimodular gravity, everpresent Λ, holographic dark energy, swampland, dark dimension, DESI implications |
| `bridge_candidates.md` | A catalogue of 10 cross-theory connections, ranked by how small the remaining gap is |
| `fact_check_arxiv.md` | 70 load-bearing claims checked against primary arXiv sources (VERIFIED / CORRECTED / WRONG) |

The notes take precedence in this order: **`fact_check_arxiv.md` overrides the six survey notes** wherever they disagree. The survey notes were written while arXiv was unreachable, and the fact-check corrects them.

### Conventions
- Each claim is labelled by how strong it is: established / derived in a model / conjecture / philosophical.
- Calculations are reproducible scripts in the notes folder (`python3 bridge_calc.py`).

### Result in one paragraph
The smallest unbuilt link found joins two ideas. In unimodular gravity, the cosmological constant Λ is the "momentum" belonging to a clock that measures elapsed 4-volume of spacetime. In the 2022 de Sitter operator-algebra work (Chandrasekaran–Longo–Penington–Witten), an observer's clock is what makes horizon entropy well defined. At linear order the 4-volume clock works exactly as that observer clock: δ(A/4G) = −β⟨H_U⟩, and the observer algebra is type II₁ precisely when Λ is bounded below. The hoped-for extension fails: the bridge does not produce Sorkin's fluctuating "everpresent Λ", and that model is excluded by DESI DR2 BAO plus CMB data. What survives is a modest, falsifiable candidate. Λ is a conserved quantum number whose conjugate is the observer's clock, which predicts exactly ΛCDM expansion, and the candidate is refuted if evolving dark energy is confirmed at 5σ.

### Suggested next steps
Ranked in the report: a version of the algebra summed over many values of Λ; a 4D analogue of Etkin–Rassouli (arXiv:2601.07911); an extension to expanding (FRW) spacetimes; a full likelihood test, including perturbations, of any revised fluctuating-Λ model.
