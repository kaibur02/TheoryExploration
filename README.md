# TheoryExploration

Deep research into gaps and solutions for scientific theories, with symbolically and numerically verified derivations and reproducible scripts.

Read [`HANDOVER.md`](HANDOVER.md) first if you are picking up this project to continue the work.

## Project Status (2026-12-06)

| Phase | Report | Research Notes & Scripts | State |
|---|---|---|---|
| **Phase 1: Bridging theories of cosmic origin** | [`reports/Bridging theories of cosmic origin.md`](reports/Bridging%20theories%20of%20cosmic%20origin.md) | `research_notes/Bridging theories of cosmic origin/` (`bridge_calc.py`, `fact_check_arxiv.md`, 6 survey notes) | **done** |
| **Phase 2: Unimodular observer clock proofs** | [`reports/Unimodular observer clock proofs.md`](reports/Unimodular%20observer%20clock%20proofs.md) | `research_notes/Unimodular observer clock proofs/` (`A_theorem_proof.md`–`D_data_falsifiers.md`, `track{A,B,C,D}_verify.py`) | **done** |
| **Phase 3: Perturbation likelihoods, scrambling & bi-unimodular algebra** | Planned | See [`HANDOVER.md`](HANDOVER.md) Tracks E–H | **ready to start** |

## Summary of Results

### Phase 1 — Finding the smallest unbuilt bridge
Surveying quantum gravity, early-universe cosmology, emergent spacetime, the problem of time, and dark energy turned up one minimal unbuilt structural link: in Henneaux–Teitelboim (HT) unimodular gravity, $\Lambda$ is conjugate to elapsed 4-volume time, and at linear order in 4D de Sitter space this 4-volume clock works as a Chandrasekaran–Longo–Penington–Witten (CLPW) observer clock ($\delta(A/4G) = -\beta\langle H_U\rangle$, Type $\mathrm{II}_1$ when $\Lambda$ is bounded below). The hoped-for extension to Sorkin's fluctuating "everpresent $\Lambda$" fails: the maximum-entropy spread is $\sigma_\Lambda/\Lambda = 1/S_{\mathrm{dS}} \approx 3 \times 10^{-123}$, and everpresent-$\Lambda$ Model 1 is excluded by DESI DR2 BAO + CMB ($\Delta\chi^2 \ge 87$ on BAO alone).

### Phase 2 — Rigorous proofs beyond linear order, FRW/inflation, unification, and forecasts
- **Track A (Exact nonlinear proof & direct-integral algebra):** Proved exact nonlinear Killing and modular symplectomorphisms $(\tilde s, X) = (T/\mathrm{Vol}(S^4), -S_{\mathrm{dS}})$ reproducing the nonlinear Baum–Hawking / Witten weight $e^{-X}dX = \frac{3\pi}{G\Lambda^2}e^{3\pi/G\Lambda}d\Lambda$ to all orders, with closed-form trace $e^{S(\Lambda_{\min})} - e^{S(\Lambda_{\max})}$ (UV-finite, IR-divergent, strictly forcing $\Lambda_{\min} > 0$). Found the exact $+3\pi G m^2$ $O(G)$ split vs. Schwarzschild–de Sitter and derived the 4D Stokes worldline reduction generalizing Etkin–Rassouli (`2601.07911`).
- **Track B (FRW & inflation):** Proved the exact FRW apparent-horizon extended first law and Hayward unified identity; showed single-patch unimodular smearing ($\sim 10^{98}$) forces an inflaton $\to$ unimodular two-clock handover closing Chen–Penington's Type $\mathrm{II}_\infty$ algebra into Type $\mathrm{II}_1$; proved $N_{\mathrm{tot}} < S_{\mathrm{dS}}/2$ (does not imply TCC) alongside the exact scrambling–TCC identity $N_{\mathrm{scr}} = \ln S_H = 2 N_{\mathrm{TCC}} + \ln(8\pi^2)$; and reproduced Afshordi–Magueijo's comoving classicality scale ($T_{\mathrm{cl}} \approx 3.1 \times 10^{11}\text{ GeV}$).
- **Track C (Unified $\Lambda \leftrightarrow \text{volume}$ pattern):** Unified HT unimodular gravity, Chernyavsky–Hajian 3-form charges, Kastor–Ray–Traschen black-hole chemistry, Jacobson–Visser causal diamonds, and bi-unimodular local sequestering under one Iyer–Wald 3-form presymplectic current, and proved the exact de Sitter causal-diamond first law across all $R \in (0, \ell]$.
- **Track D (GSL resolution & DESI/Euclid forecasts):** Proved that $\dot\Lambda$ cancels identically in $\dot H$ and $\dot S_H$ for FRW matter-to-$\Lambda$ diffusion (`2607.03272`), resolving the static-patch GSL tension; fit 1-parameter unimodular diffusion to the calibrated DESI DR2 + CMB prior; and forecast that on the recalibrated DES-Dovekie signal ($w_0 = -0.803, w_a = -0.72$), DESI DR3 reaches $3.49\sigma$, while DESI 5-year + Simons Observatory + Rubin ($5.05\sigma$), Euclid CLOE ($6.24\sigma$), and their combination ($8.23\sigma$, $\mathrm{FoM} = 969$) decisively falsify UOC/$\Lambda$CDM.

## Conventions & Reproducibility
- Claims are explicitly tagged: **[ESTABLISHED]**, **[DERIVED HERE]**, or **[CONJECTURE]**.
- In Phase 1 notes, `fact_check_arxiv.md` overrides the six earlier survey notes wherever they disagree.
- All symbolic and numerical checks are reproducible via `uv`:
  ```bash
  uv run --with numpy --with scipy --with sympy python3 "research_notes/Bridging theories of cosmic origin/bridge_calc.py" --quick
  for t in A B C D; do
    uv run --with numpy --with scipy --with sympy python3 "research_notes/Unimodular observer clock proofs/track${t}_verify.py"
  done
  ```
