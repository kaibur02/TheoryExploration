# TheoryExploration

Deep research into gaps and solutions for scientific theories, with symbolically and numerically verified derivations and reproducible scripts.

Read [`HANDOVER.md`](HANDOVER.md) first if you are picking up this project to continue the work.

## Project Status (2026-12-06)

| Phase | Report | Research Notes & Scripts | State |
|---|---|---|---|
| **Phase 1: Bridging theories of cosmic origin** | [`reports/Bridging theories of cosmic origin.md`](reports/Bridging%20theories%20of%20cosmic%20origin.md) | `research_notes/Bridging theories of cosmic origin/` (`bridge_calc.py`, `fact_check_arxiv.md`, 6 survey notes) | **done** |
| **Phase 2: Unimodular observer clock proofs** | [`reports/Unimodular observer clock proofs.md`](reports/Unimodular%20observer%20clock%20proofs.md) | `research_notes/Unimodular observer clock proofs/` (`A_theorem_proof.md`–`D_data_falsifiers.md`, `track{A,B,C,D}_verify.py`) | **done** |
| **Phase 3: Perturbation likelihoods, scrambling, bi-unimodular algebra & GB audit** | [`reports/Phase 3 extensions.md`](reports/Phase%203%20extensions.md) | `research_notes/Phase 3 extensions/` (`E_cmb_perturbation_likelihood.md`–`H_causal_set_gb_audit.md`, `track{E,F,G,H}_verify.py`) | **done** |
| **Phase 4: $f\sigma_8$/$S_8$ growth tests, dual IR/weak-gravity bounds & 4D multi-wave scrambling** | Planned | See [`HANDOVER.md`](HANDOVER.md) Tracks I–L | **ready to start** |

## Summary of Results

### Phase 1 — Finding the smallest unbuilt bridge
Surveying quantum gravity, early-universe cosmology, emergent spacetime, the problem of time, and dark energy turned up one minimal unbuilt structural link: in Henneaux–Teitelboim (HT) unimodular gravity, $\Lambda$ is conjugate to elapsed 4-volume time, and at linear order in 4D de Sitter space this 4-volume clock works as a Chandrasekaran–Longo–Penington–Witten (CLPW) observer clock ($\delta(A/4G) = -\beta\langle H_U\rangle$, Type $\mathrm{II}_1$ when $\Lambda$ is bounded below). The hoped-for extension to Sorkin's fluctuating "everpresent $\Lambda$" fails: the maximum-entropy spread is $\sigma_\Lambda/\Lambda = 1/S_{\mathrm{dS}} \approx 3 \times 10^{-123}$, and everpresent-$\Lambda$ Model 1 is excluded by DESI DR2 BAO + CMB ($\Delta\chi^2 \ge 87$ on BAO alone).

### Phase 2 — Rigorous proofs beyond linear order, FRW/inflation, unification, and forecasts
- **Track A (Exact nonlinear proof & direct-integral algebra):** Proved exact nonlinear Killing and modular symplectomorphisms $(\tilde s, X) = (T/\mathrm{Vol}(S^4), -S_{\mathrm{dS}})$ reproducing the nonlinear Baum–Hawking / Witten weight $e^{-X}dX = \frac{3\pi}{G\Lambda^2}e^{3\pi/G\Lambda}d\Lambda$ to all orders, with closed-form trace $e^{S(\Lambda_{\min})} - e^{S(\Lambda_{\max})}$ (UV-finite, IR-divergent, strictly forcing $\Lambda_{\min} > 0$). Found the exact $+3\pi G m^2$ $O(G)$ split vs. Schwarzschild–de Sitter and derived the 4D Stokes worldline reduction generalizing Etkin–Rassouli (`2601.07911`).
- **Track B (FRW & inflation):** Proved the exact FRW apparent-horizon extended first law and Hayward unified identity; showed single-patch unimodular smearing ($\sim 10^{98}$) forces an inflaton $\to$ unimodular two-clock handover closing Chen–Penington's Type $\mathrm{II}_\infty$ algebra into Type $\mathrm{II}_1$; proved $N_{\mathrm{tot}} < S_{\mathrm{dS}}/2$ (does not imply TCC) alongside the exact scrambling–TCC identity $N_{\mathrm{scr}} = \ln S_H = 2 N_{\mathrm{TCC}} + \ln(8\pi^2)$; and reproduced Afshordi–Magueijo's comoving classicality scale ($T_{\mathrm{cl}} \approx 3.1 \times 10^{11}\text{ GeV}$).
- **Track C (Unified $\Lambda \leftrightarrow \text{volume}$ pattern):** Unified HT unimodular gravity, Chernyavsky–Hajian 3-form charges, Kastor–Ray–Traschen black-hole chemistry, Jacobson–Visser causal diamonds, and bi-unimodular local sequestering under one Iyer–Wald 3-form presymplectic current, and proved the exact de Sitter causal-diamond first law across all $R \in (0, \ell]$.
- **Track D (GSL resolution & DESI/Euclid forecasts):** Proved that $\dot\Lambda$ cancels identically in $\dot H$ and $\dot S_H$ for FRW matter-to-$\Lambda$ diffusion (`2607.03272`), resolving the static-patch GSL tension; fit 1-parameter unimodular diffusion to the calibrated DESI DR2 + CMB prior; and forecast that on the recalibrated DES-Dovekie signal ($w_0 = -0.803, w_a = -0.72$), DESI DR3 reaches $3.49\sigma$, while DESI 5-year + Simons Observatory + Rubin ($5.05\sigma$), Euclid CLOE ($6.24\sigma$), and their combination ($8.23\sigma$, $\mathrm{FoM} = 969$) decisively falsify UOC/$\Lambda$CDM.

### Phase 3 — Perturbation likelihoods, shockwave scrambling, bi-unimodular algebra & GB audit
- **Track E (Full CMB+lensing+BAO+SNe perturbation likelihoods):** Derived both exact curl-free ($\partial_{[\mu}Q_{\nu]} = 0$) unimodular diffusion perturbation closures, corrected Track D's baryon-scaling erratum, and ran full modified-`CLASS` fits (cross-checked against `CAMB 2.0.5`) to real **Planck 2018 TT+TE+EE + Planck PR4 NPIPE Lensing + DESI DR2 BAO + DES-Dovekie 1,820 SNe Ia**. **Closure 1** (covariant local-scalar, $w_{\mathrm{eff}} = c_{s,\mathrm{eff}}^2 = \gamma_d$) is crushed to $\gamma_d < 3.59 \times 10^{-7}$ (95% CL; Track D's $\gamma_d = +0.00107$ ruled out by $\Delta\chi^2 = +1691$, $> 41\sigma$). **Closure 2** (synchronous-homogeneous $\delta\rho_\Lambda|_{\mathrm{sync}} = 0$, $p_+ = 1+3\gamma_d$, constant matter-era $\Phi$) improves CMB+PR4+DESI simultaneously ($\Delta\chi^2 = -6.61$, $+2.69\sigma$, $H_0 \to 68.90$), is weakened by DES-Dovekie SNe to $\Delta\chi^2 = -3.96$ ($+2.01\sigma$, disfavoured by BIC $\Delta\mathrm{BIC} = +3.85$), and predicts a testable $+2.2\%$ boost in $\sigma_8$ ($0.805 \to 0.823$).
- **Track F (Shockwave scrambling & heavy-clock algebra):** Proved that pure-$\mathrm{dS}_4$ UOC ($M = 0$) retains Cui–Kolchmeyer's (`2607.13665`) negative s-wave phase $\delta_{\ell=0} = -2G_N e^{2\pi T/\beta_{\mathrm{dS}}} P_U P_V < 0$ (breaking non-perturbative OTOC trace cyclicity at $t_{\mathrm{scr}} \approx 282.1\,\ell_{\mathrm{dS}}$ while preserving the all-orders perturbative trace), replaces early $\ell = 1$ observer recoil with the exact $SO(1,4)$ zero-dipole constraint, and has dipole-subtracted Green's function $G_{\mathrm{dS}_4}^\perp(\Theta) = -\frac{6\cos\Theta\ln\sin(\Theta/2)+4\cos\Theta+3}{12\pi}$ with two sign zeros ($32.89^\circ, 144.15^\circ$). Derived the exact two-sided UOC heavy-clock $n$-point kernel (`2610.14175`) on $[0, S_{\max})$ (hard cutoff $E_{\max} - E_{\min} < S_{\max}$, breakdown of literal $\alpha \to 0^+$, exponential recovery at midpoint $\bar\Lambda = 2\Lambda_{\min}$) and separated chiral metric HT ($\mathcal{M}_+$) from time-reversal-doubled tetrad HT ($\mathcal{M}_+ \bar\otimes M_2(\mathbb{C})$).
- **Track G (Bi-unimodular local sequestering crossed product):** Corrected Track C's Jordan-frame erratum (`1505.01492` eq. (7)), proved the exact 2D symplectomorphism $(T_1, p_1; T_2, p_2) \mapsto (s_{\mathrm{mod}}, X=-S_{\mathrm{dS}};\; \eta, \Pi_\eta=\kappa_{\mathrm{ren}}^2)$ ($\dot s_{\mathrm{mod}} = 1/\beta$, $\dot\eta = 0$, exact 50/50 Wald entropy split), showed unconstrained quantization yields Type $\mathrm{II}_\infty$, and proved that restoring Type $\mathrm{II}_1$ requires superselection/compactification of $\eta$ **plus** BOTH $\Lambda_{\mathrm{eff}} \ge \Lambda_{\min} > 0$ AND a weak-gravity floor $G_{\mathrm{ren}} \ge G_{\min} > 0$, with matter-loop sequestering surviving iff the cutoff is placed on the IR flux ratio $|\int\hat F_4/\int F_4| \ge r_{\min} > 0$.
- **Track H (Causal-set Gauss–Bonnet audit):** Audited Tsilioukas (`2611.06102`), reproducing valid combinatorics/instanton algebra while documenting six decisive flaws — including a fatal §V.5 Euclidean GB self-weight sign contradiction ($K3$ enhanced by $10^{60}$ under standard Wick rotation vs. runaway wormhole instability for $\bar\alpha > 22.76$ under the opposite sign), a 62-order variance excess over Theorem A.2, and 26.5-order sub-mm lab unobservability.

## Conventions & Reproducibility
- Claims are explicitly tagged: **[ESTABLISHED]**, **[DERIVED HERE]**, or **[CONJECTURE]**.
- In Phase 1 notes, `fact_check_arxiv.md` overrides the six earlier survey notes wherever they disagree; Phase 3 Track G/E record minor errata to Phase 2 Track C/D.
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
  *(For Track E's live modified-`CLASS` + `CAMB` + Planck/PR4/DESI/Dovekie check, run `trackE_verify.py` with the external Boltzmann venv described in its header.)*
