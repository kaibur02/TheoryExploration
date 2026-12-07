# P4-Q1: Unimodular Quantum Cosmology vs. the One-Dimensional Closed-Universe Hilbert Space and Spectral Audit of the Vilenkin Gamow Resonance

**Date:** 2026-12-07 (Australia/Perth) | **Base commit:** `36ff0af` (task specified `73eaf9f`; HEAD includes `36ff0af` G2R review)  
**Scope:** Candidate 5 of [`D1_next_directions.md`](D1_next_directions.md), connecting to the scoped 4D $\Lambda$-clock obstructions of [`T1_zero_mode_no_go.md`](T1_zero_mode_no_go.md) and [`T2_escape_routes.md`](T2_escape_routes.md).  
**Verification:** [`Q1_verify.py`](Q1_verify.py), saved stdout [`Q1_verify_output.txt`](Q1_verify_output.txt), machine-readable results [`Q1_verify_results.json`](Q1_verify_results.json).  
**Conventions:** Metric signature $(-,+,+,+)$, $c = 1$, $\kappa = 8\pi G = \ell_{\mathrm{Pl}}^2$ (in $\hbar = 1$ units matching `2611.32987` and `2606.17163`, with unit 3-sphere comoving volume $V_c = 2\pi^2$ when matching `2606.17163`). Dimensionless closed-FRW minisuperspace variables follow `2611.32987` §VIII: $s = \frac{3V_c}{\ell_{\mathrm{Pl}}^2} a^2 \in (0,\infty)$, $\varepsilon = \frac{\ell_{\mathrm{Pl}}^2 \Lambda}{9 V_c}$, $\tau = \frac{9 V_c}{\ell_{\mathrm{Pl}}^4} T$.  
**Claim labels (per `AGENTS.md`):** **[ESTABLISHED]** (verified primary source checked via `https://export.arxiv.org/api/query` and primary TeX on 2026-12-07), **[DERIVED HERE]** (proved analytically here and verified with computational assertions in `Q1_verify.py`), **[CONJECTURE]** (everything else, including open full-superspace quantum-gravity statements).

---

## Executive Summary

1. **Literature Gate (`2611.32987` and primary sources): PASS WITH CRITICAL CAVEATS.** Every arXiv ID used in this note was verified via `export.arxiv.org`, and the full LaTeX sources of Alexander & Howard (`2611.32987v1`), Gielen (`2606.17163v1`), Yamashita (`2602.19704v3`), and Alexandre–Isichei–Magueijo (`2304.00666v2`) were audited directly **[ESTABLISHED]**. One correction to [`D1_next_directions.md`](D1_next_directions.md): Yamashita (`2602.19704v3`) quantizes a **spatially flat ($k=0$)** triad model in non-covariant unimodular gravity, not a closed ($k=+1$) universe **[ESTABLISHED]**. Inside `2611.32987v1`, the core closed-FRW Gamow-pole calculation (§VIII) is mathematically real and sign-consistent in its narrow regime, but the paper contains a representation disconnect ($k=0$ connection in §VII vs. $k=+1$ metric in §VIII), five verified sign/factor/notation typos (`Q1_verify.py` §1.5), and omits the AdS bound-state threshold, extreme fine-tuning, and absence of narrow resonances across standard boundary conditions.
2. **Question 1 — Does unimodular time evade the 1D closed-universe Hilbert space? NO in topology-summing / factorizing gravity; YES only in fixed-topology CQG (or fixed-$\omega_0$ non-covariant UG).** **[DERIVED HERE]** One must separate two distinct 1D claims:
   - *Level A (zero-dof minisuperspace CQG, `2606.17163` §3.1):* Fixed-$\Lambda$ pure-gravity minisuperspace has 0 physical degrees of freedom, so $\dim\mathcal{H}_{\mathrm{phys}} = 1$ (Klein–Gordon positive norm) or $2$ (group averaging). Promoting $\Lambda$ to a canonical variable conjugate to 4-volume $T$ adds 1 global degree of freedom and lifts $\mathcal{H}_{\mathrm{CQG}}$ to $\infty$-D (`2606.17163` §3.2, `2602.19704`, `2611.32987`) — just as adding *any* single matter scalar field does.
   - *Level B (nonperturbative GPI / baby-universe / holographic 1D theorem, `2002.08950`, `2501.02632`, `2602.03835`, `2602.05939`):* Adding covariant Henneaux–Teitelboim (HT) unimodular time $(T,\Lambda)$ to a topology-summing path integral does **not** evade the 1D theorem. In our unimodular extension of the Marolf–Maxfield / Harlow topological model (`Q1_verify.py` §5), the $M$-state unimodular Gram matrix has full rank $M$ in fixed-topology CQG and in ensemble BUFT (where all universe-creation operators $\hat Z(T)$ commute, $[\hat Z(T_i), \hat Z(T_j)] = 0$, giving only classical statistics over $\alpha$-sectors per `2602.05939`), but collapses to **exact rank 1** in every fixed $\alpha$-sector, with vanishing Harlow Cauchy–Schwarz variance ($1.54\times 10^{-14}$). Evading Level B requires either forbidding topology change (fixed-topology CQG or non-covariant fixed-volume-form UG) or adding a localized/entangled observer — which P4-T1/T2 showed the global 4D HT zero mode cannot supply.
3. **Question 2 — Spectral and Gamow-resonance audit (`2611.32987` vs. `2606.17163`, `2304.00666`).** **[DERIVED HERE]** The closed-FRW unimodular operator $\hat h(s) = \frac{1}{s}(\partial_s^2 - 1)$ on $L^2(\mathbb{R}_+, s\,ds)$ (`2611.32987` §VIII, exact multiple $-\frac{1}{18\pi^2}\hat H_S$ of Gielen `2606.17163`) has deficiency indices $(1,1)$ and a $U(1)$ family of Robin self-adjoint extensions $\beta\phi(0)+\phi'(0)=0$ ($\beta = -\frac{1}{12\pi^2\gamma}$ in Gielen's notation). Via the exact uniformizing map $\varepsilon = -u^{-3}$, $w(s) = u^2 + s/u$, the entire pole equation $D_A(\varepsilon) + i D_B(\varepsilon) = 0$ reduces to the single-valued odd meromorphic equation $G(u) \equiv -\frac{\mathrm{Ai}'(u^2)}{u\,\mathrm{Ai}(u^2)} = \beta$ satisfying the Riccati ODE $G'(u) = 2u^2(G^2 - 1) - G/u$ and mirror symmetry $\varepsilon_*(-\beta) = -\overline{\varepsilon_*(\beta)}$ (`Q1_verify.py` §§2–3):
   - **What holds up:** In the narrow window $\beta = L_B(\varepsilon_R) = 1 - \frac{1}{4}\varepsilon_R + O(\varepsilon_R^2)$ ($0 < \varepsilon_R \ll 1$), a genuine second-sheet Gamow resonance pole exists at $\varepsilon_* = \varepsilon_R + i\gamma_G$, with exact NLO/NNLO asymptotic width $\gamma_G(\varepsilon_R) = 4e^{-4/(3\varepsilon_R)}(1 - \frac{35}{24}\varepsilon_R - \frac{1295}{1152}\varepsilon_R^2 - \frac{276605}{82944}\varepsilon_R^3 - \frac{108918215}{7962624}\varepsilon_R^4 + O(\varepsilon_R^5))$ (verified to $2.2\times 10^{-10}$ at $\varepsilon_R=0.005$ in 150-digit arithmetic). Direct unitary wavepacket evolution at $\beta = 0.90$ (`Q1_verify.py` §4) confirms strict norm conservation together with exponential survival decay at rate $\Gamma_{\mathrm{num}} = 0.045753$ vs. $2\operatorname{Im}\varepsilon_* = 0.045637$ (rel. diff. $2.53\times 10^{-3}$), fulfilling the open wavepacket test posed in `2611.32987` §IX and reconciling `2611.32987`, `2606.17163`, and `2304.00666` (pure outgoing Vilenkin has nonzero boundary current $J_s(0) = 2\varepsilon^{1/3}/\pi > 0$ and cannot satisfy any real Robin BC).
   - **What fails or is severely restricted:** The narrow Gamow resonance is **not** a generic feature of closed de Sitter or Vilenkin's wavefunction. It is the **analytic continuation across threshold $\beta_c = +1$ of a unique $L^2$-normalizable Anti-de Sitter ($\Lambda < 0$) bound state** that exists for every $\beta > 1$ ($\varepsilon_b = -4(\beta - 1) + O((\beta-1)^2)$). Obtaining a sub-Planckian de Sitter resonance ($\varepsilon_R \ll 1$) requires fine-tuning the attractive Robin wall at $a=0$ to $1 - \beta = \frac{1}{4}\varepsilon_R$ ($\sim 10^{-120}$ for today's $\Lambda$, $\sim 10^{-10}$ for inflation); overshooting $\beta > 1$ by any amount turns it into an AdS bound state. For **all** $\beta < \beta_{\min} \approx 0.771985$ — including **DeWitt ($\beta = \infty$)**, **Neumann ($\beta = 0$)**, and **Gielen's almost-Hartle–Hawking ($\beta = -1$)** — $L_B(\varepsilon) = \beta$ has **no** real positive root: DeWitt and Neumann poles lie strictly on the positive imaginary axis ($\operatorname{Re}\varepsilon_* = 0$), Gielen's $\beta = -1$ sends the fundamental pole to $\varepsilon_* = 0$ with zero right-half-plane narrow poles (confirmed by wavepacket evolution), and all higher branches $n \ge 2$ remain strictly overdamped ($\min\operatorname{Im}/\operatorname{Re} \ge 1.59$). Even inside $(\beta_{\min}, 1)$, the upper root $\varepsilon_{R,2}$ of $L_B(\varepsilon) = \beta$ is an anti-resonance ($L_B' > 0$, no Gamow pole).
4. **Question 3 — Centrality/superselection of $\Lambda$ and the "origin of time".** **[DERIVED HERE]** In any closed-universe HT theory (with or without matter/observers), the global zero-point shift $T[\Sigma] \mapsto T[\Sigma] + c$ ($A_3 \mapsto A_3 + c\,\omega_\Sigma$) is generated canonically by $\Lambda/\kappa$: $\{F, \Lambda\} = \kappa\,\partial F/\partial T$ (`Q1_verify.py` §6). Consequently:
   - In the **anchored-$T_0$** minisuperspace algebra $\mathcal{A}_{\mathrm{rel}}$, $[\hat s, \hat h_\beta]\psi = -\frac{2}{s}\psi' \neq 0$, so $\hat\Lambda$ is **not** central.
   - In the **shift-invariant** physical algebra $\mathcal{A}_{\mathrm{phys}}^{\mathrm{shift}}$ (containing all metric/matter/observer observables and all relational 4-volume *differences* $\Delta T = T(\Sigma_2) - T(\Sigma_1)$, which satisfy $\{\Delta T, \Lambda\} = 0$), **$\Lambda$ is strictly central and superselected**.
   - **Origin-of-time implication:** Coherent superpositions across $\Lambda$ and non-trivial unimodular clock evolution require breaking the global shift symmetry $T \mapsto T + c$ — which, while $d\Lambda = 0$ holds, requires *already presupposing* an anchored origin of 4-volume $T[\Sigma_0] = 0$ (or an external $T$-clock). Thus pure global unimodular time cannot explain an origin of time without circularly assuming a distinguished $T = 0$ boundary (or breaking $d\Lambda = 0$ via $A_3$-coupled sources).

---

## 1. Gate: Verified Sources and Full-Text Audit of `2611.32987`

### 1.1 Verified Primary Sources **[ESTABLISHED]**

All arXiv IDs cited in this note were queried directly via `https://export.arxiv.org/api/query` on 2026-12-07; full LaTeX sources were downloaded and read for the core quartet (`2611.32987`, `2606.17163`, `2602.19704`, `2304.00666`) and key sections of `2602.03835` and `2602.05939`.

| arXiv ID | Authors (Year) | Title / Role in Audit | Checked |
|---|---|---|---|
| [`2611.32987v1`](https://arxiv.org/abs/2611.32987) | Alexander & Howard (2026-11-24) | *The Cosmological Constant as a Clock and the Vilenkin Wavefunction as a Resonance* — primary audit target | API + full TeX |
| [`2606.17163v1`](https://arxiv.org/abs/2606.17163) | Gielen (2026-06-15) | *Boundary conditions and Hilbert spaces in no-roll quantum cosmology* — closed-FRW 1D vs. $\infty$-D & Robin self-adjoint extensions | API + full TeX |
| [`2602.19704v3`](https://arxiv.org/abs/2602.19704) | Yamashita (2026-02-23) | *Unimodular quantum cosmology in the connection representation: A minimal model* — **spatially flat ($k=0$)** non-covariant UG in triad $p$-rep | API + full TeX |
| [`2304.00666v2`](https://arxiv.org/abs/2304.00666) | Alexandre, Isichei & Magueijo (2023) | *Unitary and Vilenkin's wave functions* — failure of unimodular unitarity for Vilenkin's complex connection contour | API + full TeX |
| [`2602.03835v2`](https://arxiv.org/abs/2602.03835) | Harlow (2026-02-03) | *Observers, $\alpha$-parameters, and the Hartle-Hawking state* — CQG vs. BUFT vs. Averaged Holography & rank-1 Gram proof | API + TeX §§2–3 |
| [`2602.05939v3`](https://arxiv.org/abs/2602.05939) | Zhao (2026-02-05) | *"It from Bit": The Hartle-Hawking state and quantum mechanics for de Sitter observers* — abelian BUFT vs. bulk observer QM | API + TeX §2 |
| [`2002.08950v1`](https://arxiv.org/abs/2002.08950) | Marolf & Maxfield (2020) | *Transcending the ensemble: baby universes, spacetime wormholes, and the order and disorder of black hole information* | API |
| [`2501.02632v2`](https://arxiv.org/abs/2501.02632) | Abdalla, Antonini, Iliesiu & Levine (2025) | *The gravitational path integral from an observer's point of view* | API |
| [`2602.02682v1`](https://arxiv.org/abs/2602.02682) | Abdalla, Antonini, Bousso, Iliesiu, Levine & Shahbazi-Moghaddam (2026) | *Consistent Evaluation of the No-Boundary Proposal* | API |
| [`2602.13387v4`](https://arxiv.org/abs/2602.13387) | Nomura & Ugajin (2026) | *Physical Predictions in Closed Quantum Gravity* | API |
| [`2610.10667v1`](https://arxiv.org/abs/2610.10667) | Geng (2026) | *Closed Universe, Quantum Entanglement and Observers* | API |
| [`2602.22153v1`](https://arxiv.org/abs/2602.22153) | Blommaert & Chen (2026) | *Time in gravitational subregions and in closed universes* (York time crossed product) | API |
| [`2412.01907v3`](https://arxiv.org/abs/2412.01907) | Gielen & Neves (2024) | *Low-curvature quantum corrections from unitary evolution of de Sitter space* | API |
| [`2610.03479v2`](https://arxiv.org/abs/2610.03479) | Gielen & Ried (2026) | *Unimodular boundary time for Regge calculus* | API |
| [`2308.03663v3`](https://arxiv.org/abs/2308.03663) | Witten (2023) | *A Background Independent Algebra in Quantum Gravity* | API |
| [`2511.00622v3`](https://arxiv.org/abs/2511.00622) | Chen & Xu (2025) | *An algebra for covariant observers in de Sitter space* | API |
| [`2601.07910v1`](https://arxiv.org/abs/2601.07910) | Klinger, Kudler-Flam & Satishchandran (2026) | *Generalized Entropy is von Neumann Entropy II: The complete symmetry group and edge modes* | API |
| [`gr-qc/9403010v1`](https://arxiv.org/abs/gr-qc/9403010) | Vilenkin (1994) | *Approaches to Quantum Cosmology* | API |
| [`2005.03381v3`](https://arxiv.org/abs/2005.03381) | Magueijo (2020) | *Equivalence of the Chern-Simons state and the Hartle-Hawking and Vilenkin wave-functions* | API |
| [`hep-th/9503073v2`](https://arxiv.org/abs/hep-th/9503073) | Feinberg & Peleg (1995) | *Self-Adjoint Wheeler-DeWitt Operators, the Problem of Time and the Wave Function of the Universe* | API |
| [`1801.05782v2`](https://arxiv.org/abs/1801.05782) | Gryb & Thébault (2018) | *Superpositions of the cosmological constant allow for singularity resolution and unitary evolution in quantum cosmology* | API |

### 1.2 Exact Summary of `2611.32987v1` (Alexander & Howard, Nov 24, 2026) **[ESTABLISHED]**

From direct reading of `/tmp/theoryexp-q1/2611.32987/main.tex`, `2611.32987v1` makes four linked claims:

1. **The $\Lambda$–$T$ conjugate pair and covariant Schrödinger equation (§§II–IV):** Starting from the self-dual ($\gamma = i$) Holst action plus the Henneaux–Teitelboim term $\frac{1}{\kappa}\int\Lambda(d\mathcal{T} - \sqrt{-g}\,d^4x)$, the spatial components $T^a$ enforce $\partial_a\Lambda = 0$, leaving the global canonical pair $\{T[\Sigma], \Lambda\} = \kappa$ where $T[\Sigma] = \int_\Sigma d^3r\,T^0$ obeys $\dot T = \int_\Sigma N\sqrt{q}\,d^3r$ (elapsed 4-volume). Quantizing via $\hat E^a_i = \ell_{\mathrm{Pl}}^2\delta/\delta A^i_a$ and $\hat\Lambda = -i\ell_{\mathrm{Pl}}^2\delta/\delta T^0$ (assuming $[\hat\Lambda, \hat E] = 0$ and $\det\hat E \neq 0$) turns $\hat{\mathcal{H}}\Psi = 0$ into a Tomonaga–Schwinger-like Schrödinger equation:
   $$i\ell_{\mathrm{Pl}}^2\,\partial_T \Psi[A,T] = \hat h(\mathbf{r})\Psi[A,T], \qquad \hat h(\mathbf{r}) \equiv \frac{1}{2\det\hat E}\,\epsilon_{ijk}\hat E^a_i\hat E^b_j\hat F^k_{ab}(\mathbf{r}). \tag{1.1}$$
2. **Stationary Kodama states, Chern–Simons clock, and flat minisuperspace unitarity (§§V–VII):** For fixed $\Lambda$, $\Psi_\Lambda[A,T] = e^{i\Lambda T/\ell_{\mathrm{Pl}}^2}\exp(-\frac{3}{2\Lambda\ell_{\mathrm{Pl}}^2} Y_{\mathrm{CS}}[A])$ formally solves (1.1) with $\hat h\psi_\Lambda = -\Lambda\psi_\Lambda$ and annihilates the vector and Gauss constraints. On-shell of self-duality, $\dot Y_{\mathrm{CS}} = -\frac{2i\Lambda^2}{3}\dot T$, so $T_{\mathrm{CS}}[A] = -\frac{3}{2\Lambda^2}\operatorname{Im} Y_{\mathrm{CS}}$ tracks $T$, and narrow Gaussian $\Lambda$-packets peak on $T = T_{\mathrm{CS}}[A]$. In **spatially flat ($k=0$)** minisuperspace ($A^i_a = i\dot a\delta^i_a$, $u = \dot a^3 V_c \in \mathbb{R}$), $\psi_\Lambda(u) = e^{3iu/(\Lambda\ell_{\mathrm{Pl}}^2)}$ obeys $\int_{\mathbb{R}} du\,\psi_\Lambda^*\psi_{\Lambda'} = \frac{2\pi\ell_{\mathrm{Pl}}^2\Lambda^2}{3}\delta(\Lambda-\Lambda')$, yielding a $T$-independent norm $\int du\,|\Psi(u,T)|^2 = \frac{2\pi\ell_{\mathrm{Pl}}^2}{3}\int \Lambda^2 d\Lambda\,|\mathcal{A}(\Lambda)|^2$.
3. **Vilenkin/Hartle–Hawking boundary conditions and the Gamow resonance (§VIII):** Switching to **closed ($k=+1$)** minisuperspace in the **metric** variable $q = a^2$ (dimensionless $s = \frac{3V_c}{\ell_{\mathrm{Pl}}^2}q$, $\varepsilon = \frac{\ell_{\mathrm{Pl}}^2\Lambda}{9V_c}$, $\tau = \frac{9V_c}{\ell_{\mathrm{Pl}}^4}T$), the equation becomes $i\partial_\tau\Psi = \hat h(s)\Psi$ with $\hat h(s) = \frac{1}{s}(\partial_s^2 - 1)$ on $L^2(\mathbb{R}_+, s\,ds)$. Imposing a real Robin boundary condition $\beta\phi(0) + \phi'(0) = 0$ ($\beta\in\mathbb{R}$) yields self-adjoint scattering eigenstates $\phi_\varepsilon(s) = \varepsilon^{-1/6}[\cos\delta(\varepsilon)\mathrm{Ai}(z) + \sin\delta(\varepsilon)\mathrm{Bi}(z)]$ ($z = \varepsilon^{-2/3}(1-\varepsilon s)$) with $\tan\delta(\varepsilon) = -D_A(\varepsilon)/D_B(\varepsilon)$, where $D_A = \varepsilon^{1/3}\mathrm{Ai}'(z_0) - \beta\mathrm{Ai}(z_0)$ and $D_B = \varepsilon^{1/3}\mathrm{Bi}'(z_0) - \beta\mathrm{Bi}(z_0)$ ($z_0 = \varepsilon^{-2/3}$). The purely outgoing Vilenkin branch $g_V(s;\varepsilon) = \mathrm{Ai}(z) + i\mathrm{Bi}(z)$ cannot satisfy any real Robin condition at real $\varepsilon > 0$. Continuing to complex $\varepsilon_*$ via $D_A(\varepsilon_*) + i D_B(\varepsilon_*) = 0$ about a real root $\beta = L_B(\varepsilon_R) \equiv \varepsilon_R^{1/3}\mathrm{Bi}'(z_0)/\mathrm{Bi}(z_0)$ ($0 < \varepsilon_R \ll 1$) yields a Gamow pole $\varepsilon_* = \varepsilon_R + i\gamma_G$ with leading width
   $$\gamma_G = 4\exp\!\left(-\frac{4}{3\varepsilon_R}\right)\big[1 + O(\varepsilon_R)\big] = 4\exp\!\left(-\frac{12 V_c}{\ell_{\mathrm{Pl}}^2\Lambda_R}\right)\big[1 + O(\varepsilon_R)\big], \tag{1.2}$$
   giving an exponentially decaying resonance contribution $\Psi_G(s,\tau) \propto e^{i\varepsilon_R\tau}e^{-\gamma_G\tau}[\mathrm{Ai}(z_*) + i\mathrm{Bi}(z_*)]$ with probability decay rate $\Gamma = 2\gamma_G$.
4. **Hilbert space and scope (§§I, VIII–IX):** Physical states are normalizable wavepackets over real $\Lambda > 0$ evolving unitarily in $T$, while $\Psi_G$ is placed in a rigged Hilbert space as a generalized resonance pole rather than a Hilbert-space eigenstate. Section IX explicitly concedes that unitarity and resonance behavior are **not** established on full superspace, that local gauge-invariant observables (citing Harlow `2602.03835`) remain open, and that Kuchař's foliation/causality critique is unresolved.

### 1.3 Gate Audit: Concrete Gaps and Algebraic Errors Found in `2611.32987v1` **[DERIVED HERE]**

The Gate verdict is **PASS WITH CRITICAL CAVEATS**: §VIII's Gamow pole (1.2) is mathematically genuine in its narrow regime (so Questions 1–3 merit full analysis), but our audit identifies both a structural disconnect and five verified algebraic errors (`Q1_verify.py` §1.5):

1. **Representation disconnect (§VII vs. §VIII):** Sections V–VII establish unitarity only for **spatially flat ($k=0$)** minisuperspace in the **real connection** variable $u = \dot a^3 V_c \in \mathbb{R}$ (reproducing Parseval unitarity of Alexandre–Isichei–Magueijo `2304.00666` §III on the real Hartle–Hawking contour). Section VIII abruptly switches to **closed ($k=+1$)** minisuperspace in the **metric ($q=a^2$)** representation (identical to Gielen `2606.17163`), never relating the Chern–Simons–Kodama functional to the Robin parameter $\beta$ or resolving `2304.00666`'s complex-connection obstruction for Vilenkin.
2. **Verified typos/inconsistencies inside `2611.32987v1`:**
   - *Sign typo in $\hat\Lambda$ (p. 4, TeX line 252):* Writes $\hat\Lambda = +i\ell_{\mathrm{Pl}}^2\partial_T$, contradicting eq. (240) ($\hat\Lambda = -i\ell_{\mathrm{Pl}}^2\delta/\delta T^0$) and eqs. (245), (255), (294), (299), all of which require $\hat\Lambda = -i\ell_{\mathrm{Pl}}^2\partial_T$ (`Q1_verify.py` §1.5).
   - *Notation error in $T_{\mathrm{CS}}$ (TeX eq. 354):* Defines $T_{\mathrm{CS}}[A] \equiv -\frac{3}{2\Lambda^2}\operatorname{Im}\dot Y_{\mathrm{CS}} = \dot T$, conflating $T_{\mathrm{CS}}$ with its time derivative $\dot T_{\mathrm{CS}}$.
   - *Factor typos in wavepacket expansion (TeX eqs. 398, 404):* Writes $\Lambda_0^2$ instead of $\Lambda_0$ in $\Psi_{\Lambda_0}$ and inserts an extra $\ell_{\mathrm{Pl}}^2$ in the denominator of $\tau[A] = \frac{3i}{2\ell_{\mathrm{Pl}}^2\Lambda_0^2}Y_{\mathrm{CS}}$ relative to $S[A] = \frac{3}{2\Lambda_0^2}\operatorname{Re}Y_{\mathrm{CS}}$ on the same line.
   - *Inconsistent minisuperspace commutator (TeX eq. 432):* Writes $[\hat T, \hat\Lambda] = \frac{i\ell_{\mathrm{Pl}}^2}{3 V_c}$ (incorrectly dividing by $3V_c$ by analogy with $[\hat{\dot a}, \hat a^2]$), contradicting eqs. (214), (237), (461), and (485), which all use $[\hat T, \hat\Lambda] = i\ell_{\mathrm{Pl}}^2$.
   - *Appendix A errors (TeX eqs. 652, 662, 667, 688):* Sign flips in the self-dual bracket and functional derivative of $Y_{\mathrm{CS}}$, and eq. (688) applies a spacetime derivative $\partial_a$ to the functional $\psi_\Lambda[A]$ instead of using the Bianchi identity $\mathcal{D}_a B^{ai} = 0$ and small-gauge invariance of $Y_{\mathrm{CS}}$.
3. **Correction to [`D1_next_directions.md`](D1_next_directions.md) Candidate 5:** D1 grouped Yamashita (`2602.19704`) with closed-FRW models. In fact, `2602.19704v3` treats a **spatially flat ($k=0$)** homogeneous isotropic model without matter in **non-covariant** unimodular gravity (fixed $\det e^I_\mu = -\alpha$) and quantizes in the signed triad variable $p = V_o^{2/3}\operatorname{sign}(\det e)a^2 \in (-\infty,\infty)$, where regularity of $\hat c = \frac{i\hbar k\beta}{3}\partial_p$ at $p=0$ forces $\chi(0)=0$ (`Q1_verify.py` §1.4), eliminating the exponentially decaying $\Lambda < 0$ Airy branch $\mathrm{Ai}(A^{1/3}|p|)$ because $\mathrm{Ai}(0) \neq 0$ **[ESTABLISHED]**.

---

## 2. Question 1: Does Unimodular Time Evade the 1D Closed-Universe Hilbert Space?

### 2.1 Separating Two Logically Distinct "1D Closed Universe" Arguments

The 2026 literature contains **two completely different** derivations of $\dim\mathcal{H}_{\mathrm{closed}} = 1$, resting on inequivalent physical assumptions:

- **Level A — Zero-degree-of-freedom minisuperspace canonical quantization (CQG) (`2606.17163` §3.1) [ESTABLISHED]:**
  In closed ($k=+1$) pure-gravity minisuperspace with **fixed** $\Lambda > 0$, there is 1 canonical pair $(a, p_a)$ and 1 first-class Hamiltonian constraint $H_{\mathrm{WDW}} \approx 0$, leaving $2(1) - 2(1) = 0$ physical degrees of freedom (the unique classical solution is $\mathrm{dS}_4(\Lambda)$). The 2nd-order WDW equation has a 2D solution space $\mathrm{span}\{\mathrm{Ai}(z), \mathrm{Bi}(z)\}$. Under the Klein–Gordon current inner product (`2606.17163` eq. 188), $J[\mathrm{Ai}+i\mathrm{Bi}] > 0$ and $J[\mathrm{Ai}-i\mathrm{Bi}] < 0$; restricting to positive norm leaves $\dim\mathcal{H}_{\mathrm{phys}} = 1$ (Vilenkin's state), while positive-definite group averaging gives $\dim\mathcal{H}_{\mathrm{phys}} = 2$. As Gielen (`2606.17163` §3.1) explicitly notes, this 1D space is a **minisuperspace zero-dof artifact**: adding *any* dynamical matter or graviton degree of freedom immediately makes $\mathcal{H}_{\mathrm{CQG}}$ infinite-dimensional even at fixed $\Lambda$.
- **Level B — Nonperturbative Gravitational Path Integral (GPI) / Baby-Universe / Holographic 1D Theorem (`2002.08950`, `2501.02632`, `2602.03835`, `2602.05939`, `2602.13387`, `2610.10667`) [ESTABLISHED]:**
  Even when the classical phase space has infinitely many local degrees of freedom, summing over **all** spacetime topologies (including disconnected caps and baby-universe wormholes) defines a bosonic multi-universe inner product $[J'_1\dots J'_{N'} | J_1\dots J_M]_{\mathrm{BUFT}}$ in which universe-creation operators $\hat Z(J)$ mutually commute: $[\hat Z(J), \hat Z(J')] = 0$. Diagonalizing $\hat Z(J)|\alpha] = Z_\alpha(J)|\alpha]$ decomposes the path integral into an ensemble over **$\alpha$-sectors** (`2602.03835` §§2.2–3.1):
  $$\aleph^{-1}[J'_1\dots J'_{N'} | J_1\dots J_M] = \sum_\alpha p_\alpha\,Z_\alpha(J'_1)^*\cdots Z_\alpha(J'_{N'})^*\,Z_\alpha(J_1)\cdots Z_\alpha(J_M). \tag{2.1}$$
  Under **Averaged Holography (AH)** — interpreting each fixed $\alpha$-sector as a factorizing holographic theory with inner product $\langle\!\langle J'|J\rangle\!\rangle_\alpha = Z_\alpha(J')^* Z_\alpha(J)$ — bosonic symmetry of 2-universe states enforces the exact Cauchy–Schwarz identity (`2602.03835` eq. 277)
  $$\overline{\langle\!\langle \psi|\psi\rangle\!\rangle\langle\!\langle \phi|\phi\rangle\!\rangle - |\langle\!\langle \psi|\phi\rangle\!\rangle|^2} = \aleph^{-1}[\psi\phi|\psi\phi] - \aleph^{-1}[\psi\phi|\phi\psi] = 0, \tag{2.2}$$
  forcing the Gram matrix to have **rank 1** in every $\alpha$-sector ($\dim\mathcal{H}_\alpha = 1$). Meanwhile, in **BUFT** without $\alpha$-projection, $\mathcal{H}_{\mathrm{BUFT}} = \bigoplus_\alpha \mathbb{C}|\alpha]$ is large, but as Zhao (`2602.05939` §2.1) emphasizes, its operator algebra is **abelian** and encodes only classical probabilities over $\alpha$-sectors rather than quantum mechanics inside a single universe.

### 2.2 Theorem 1 (Unimodular Extension of the Closed-Universe Gram Matrix) **[DERIVED HERE]**

**Assumptions:** Consider covariant Henneaux–Teitelboim unimodular gravity with bulk action $S_{\mathrm{HT}} = S_{\mathrm{grav}+\mathrm{matter}}[g,\psi;\Lambda] + \frac{1}{\kappa}\int_{\mathcal{M}}\Lambda\,dA_3$ on closed spatial slices $\Sigma_i$ labeled by unimodular boundary time $T_i = \int_{\Sigma_i} A_3$ (together with metric/matter data, suppressed for clarity). On each connected spacetime component $\mathcal{M}_c$ with outgoing boundaries $\{T_a^{\mathrm{out}}\}$ and incoming boundaries $\{T_b^{\mathrm{in}}\}$, integrating out $A_3$ enforces $d\Lambda = 0$ on $\mathcal{M}_c$, leaving a constant $\Lambda_c$ per connected component and boundary phase $\exp\!\left(\frac{i}{\kappa}\Lambda_c(\sum_a T_a^{\mathrm{out}} - \sum_b T_b^{\mathrm{in}})\right)$.

**Statement:** For any finite family of $M$ distinct unimodular boundary-time states $\{|T_1\rangle,\dots,|T_M\rangle\}$ (or arbitrary continuous wavepackets $|\psi\rangle = \int dT\,\psi(T)|T\rangle$):
1. **Fixed-$\Lambda$ minisuperspace CQG:** $\mathrm{rank}(G_{\mathrm{CQG,fixed}\,\Lambda}) = 1$ (positive KG norm; $2$ under group averaging), reproducing Gielen `2606.17163` §3.1.
2. **Unimodular CQG (fixed cylinder topology $\Sigma\times I$, no wormholes):**
   $$G_{\mathrm{CQG,UG}}(T_i, T_j) = \int d\Lambda\,w(\Lambda)\,e^{i\Lambda(T_j - T_i)/\kappa} \qquad (w(\Lambda) > 0)$$
   is a positive-definite Toeplitz kernel of **full rank $M$** ($\to\infty$ as $M\to\infty$), lifting Level A to $\mathcal{H}_{\mathrm{CQG,UG}} \cong L^2(\sigma(\hat h_\beta))$.
3. **Unimodular BUFT (sum over all topologies, ensemble over $\alpha$):** Because closed universes with boundary labels $T_i$ remain bosonic under permutation of connected spatial components, the universe-creation operators $\hat Z(T)$ (and their Fourier duals $\hat Z(\Lambda) = \int\frac{dT}{2\pi} e^{-i\Lambda T/\kappa}\hat Z(T)$) satisfy
   $$[\hat Z(T_i), \hat Z(T_j)] = 0 \qquad \forall\,T_i, T_j \in \mathbb{R}. \tag{2.3}$$
   The 1-universe Gram matrix $G_{\mathrm{BUFT}}(T_i, T_j) = \sum_\alpha p_\alpha Z_\alpha(T_i)^* Z_\alpha(T_j)$ generically has full rank $M$, but lives inside the **abelian** baby-universe algebra (classical ensemble over $\alpha$-sectors).
4. **Fixed $\alpha$-sector (Averaged Holography with wormholes):** Inside **every** fixed $\alpha$-sector (whether $\Lambda$ is a global coupling fixed across all components, $Z_\alpha(T) = e^{i\Lambda_\alpha T/\kappa} z_\alpha$, or an independent bulk integration constant per connected component, $Z_\alpha(T) = \int d\Lambda\,e^{i\Lambda T/\kappa} Z_\alpha(\Lambda)$), the Gram matrix is an exact outer product:
   $$G_\alpha(T_i, T_j) = Z_\alpha(T_i)^* Z_\alpha(T_j) \implies \mathrm{rank}(G_\alpha) = 1, \tag{2.4}$$
   and the Harlow Cauchy–Schwarz variance (2.2) vanishes identically for all unimodular wavepackets $|\psi\rangle, |\phi\rangle$. Thus **covariant unimodular time $(T, \Lambda)$ does NOT evade the Level-B 1D closed-universe theorem**.

**Verification (`Q1_verify.py` §5):** For $M = 8$ unimodular times, $K = 16$ positive $\Lambda_k$ modes, and $N_\alpha = 200$ random $\alpha$-sectors:
- $\mathrm{rank}(G_{\mathrm{CQG,fixed}\,\Lambda}) = 1$ ($\sigma_2 = 8.17\times 10^{-16}$);
- $\mathrm{rank}(G_{\mathrm{CQG,UG}}) = 8/8$ ($\sigma_8 = 2.26\times 10^{-4}$);
- $\mathrm{rank}(G_{\mathrm{BUFT}}) = 8/8$ with rotated-basis commutator $\max_{i,j}\|[\hat Z(T_i),\hat Z(T_j)]\|_\infty = 1.1\times 10^{-14}$;
- $\mathrm{rank}(G_\alpha) = 1$ across all $200/200$ $\alpha$-sectors ($\max_\alpha \sigma_2 = 5.02\times 10^{-14}$), and unit-normalized wavepacket Cauchy–Schwarz variance $= 1.54\times 10^{-14}$. $\blacksquare$

### 2.3 Summary Matrix of Assumptions

| Framework / Assumptions | $\dim\mathcal{H}_{\mathrm{closed}}$ | Why / Connection to T1–T2 |
|---|---|---|
| Fixed-$\Lambda$ minisuperspace CQG (`2606.17163` §3.1) | $1$ (KG) or $2$ (GA) | 0 physical classical dof |
| Unimodular CQG, fixed topology $\Sigma\times I$ (`2606.17163` §3.2, `2611.32987`) | $\infty$ | Frees 1 global canonical pair $(T,\Lambda)$; **no** topology sum |
| Non-covariant UG with fixed background volume density $\omega_0$ (`2602.19704`) | $\infty$ | Breaks $\mathrm{Diff}(\mathcal{M}) \to \mathrm{TDiff}(\mathcal{M})$; fixed manifold $\omega_0$ forbids wormholes by fiat |
| Covariant HT + topology-changing wormholes, BUFT ensemble | $\infty$ (abelian) | Classical probability distribution over $\alpha$-sectors (`2602.05939`); $[\hat Z(T),\hat Z(T')]=0$ |
| Covariant HT + wormholes + fixed $\alpha$-sector (AH) | **$1$** | Exact rank-1 Gram matrix (2.4); unimodular $T$ fails to evade `2002.08950`/`2602.03835` |
| Closed universe + localized/entangled observer (`2602.03835`, `2602.05939`, `2610.10667`, `2602.22153`) | $> 1$ (effective) | Requires localized observer / Goldstone / York-time clock; **not** supplied by pure global 4D HT zero mode (P4-T1/T2 **[DERIVED HERE]**) |

---

## 3. Question 2: Spectral Audit of Closed-FRW Unimodular Cosmology and the Vilenkin Gamow Resonance

### 3.1 Exact Dictionary Between `2606.17163` and `2611.32987`, Continuity Equation, and Pure-Vilenkin Flux **[DERIVED HERE]**

Setting $8\pi G = \ell_{\mathrm{Pl}}^2 = 1$ and $V_c = 2\pi^2$ (unit $S^3$), the closed-FRW Wheeler–DeWitt operator in the Halliwell $N = 1/a$ factor ordering (`2606.17163` eq. 153) maps identically under $s = \frac{3V_c}{\ell_{\mathrm{Pl}}^2}a^2 = 6\pi^2 a^2$, $\varepsilon = \frac{\ell_{\mathrm{Pl}}^2\Lambda}{9V_c} = \frac{\Lambda}{18\pi^2}$, $\tau = \frac{9V_c}{\ell_{\mathrm{Pl}}^4}T = 18\pi^2 T$ to the dimensionless unimodular operator of `2611.32987` eq. (493) (`Q1_verify.py` §1.1–1.2):
$$\hat H_S^{\mathrm{(Gielen)}} = -\frac{1}{48\pi^4 a^3}\frac{d}{da}\!\left(\frac{1}{a}\frac{d}{da}\right) + \frac{3}{a^2} = -18\pi^2\,\hat h(s), \qquad \hat h(s) = \frac{1}{s}\!\left(\frac{d^2}{ds^2} - 1\right), \tag{3.1}$$
acting on $L^2(\mathbb{R}_+, s\,ds)$ (since $\int_0^\infty da\,a^3|\Psi|^2 \propto \int_0^\infty ds\,s|\Psi|^2$). The Robin boundary conditions $\Psi(0) = \gamma\lim_{a\to 0}\frac{1}{a}\Psi'(a)$ (`2606.17163` eq. 244) and $\beta\phi(0) + \phi'(0) = 0$ (`2611.32987` eq. 510) are related by the exact inversion
$$\beta = -\frac{1}{12\pi^2\,\gamma}. \tag{3.2}$$
In particular:
- **DeWitt** ($\Psi(0)=0$): $\gamma = 0 \iff \beta = \infty$;
- **Neumann** ($\phi'(0)=0$): $\gamma = \infty \iff \beta = 0$;
- **Gielen's "almost Hartle–Hawking"** (`2606.17163` eq. 275): $\gamma = +\frac{1}{12\pi^2} \iff \beta = -1$;
- **Alexander–Howard's narrow Gamow window** (`2611.32987` §VIII): $\beta = 1 - \frac{1}{4}\varepsilon_R + O(\varepsilon_R^2) \iff \gamma \approx -\frac{1}{12\pi^2}$ (**opposite sign** to Gielen's almost-HH!).

For the time-dependent equation $i\partial_\tau\Psi = \hat h(s)\Psi$, writing $\Psi = R\,e^{i\Theta}$ yields the exact continuity equation (`Q1_verify.py` §1.3)
$$\partial_\tau\!\big(s|\Psi|^2\big) + \partial_s J_s = 0, \qquad J_s \equiv i\big(\Psi^*\partial_s\Psi - \Psi\partial_s\Psi^*\big) = -2 R^2\,\partial_s\Theta. \tag{3.3}$$
Because the gravitational conformal-factor kinetic term carries the opposite sign to non-relativistic quantum mechanics, the stationary solution $\Psi_\varepsilon(s,\tau) = e^{+i\varepsilon\tau}\phi_\varepsilon(s)$ (solving $\hat h\phi_\varepsilon = -\varepsilon\phi_\varepsilon$, i.e. $-\phi'' + (1-\varepsilon s)\phi = 0$) has **outgoing (expanding)** WKB phase $\Theta_V = +\varepsilon\tau - \theta(s,\varepsilon) - \frac{\pi}{4}$ with $\theta(s,\varepsilon) = \frac{2}{3\varepsilon}(\varepsilon s - 1)^{3/2}$:
- $g_V(s;\varepsilon) = \mathrm{Ai}(z) + i\mathrm{Bi}(z) \sim \frac{i}{\sqrt{\pi}(-z)^{1/4}}e^{-i(\theta+\pi/4)}$ gives positive probability current $J_s/R^2 = +2\sqrt{\varepsilon s - 1} > 0$ and expanding stationary-phase trajectory $\frac{d\tau}{ds} = \frac{s}{2\sqrt{\varepsilon s - 1}} > 0$ (`Q1_verify.py` §1.3).
- Evaluating (3.3) for $g_V(s;\varepsilon)$ at **every** $s \ge 0$ using the exact Airy Wronskian $W\{\mathrm{Ai},\mathrm{Bi}\} = \frac{1}{\pi}$ gives the constant nonzero boundary flux (`Q1_verify.py` §4.3):
  $$J_s[g_V](0) = J_s[g_V](\infty) = \frac{2\varepsilon^{1/3}}{\pi} > 0. \tag{3.4}$$
  Every real Robin boundary condition $\beta\phi(0) + \phi'(0) = 0$ enforces $J_s(0) = 0$, proving quantitatively why the pure outgoing Vilenkin state cannot be a real-$\varepsilon$ eigenstate of any self-adjoint extension (`2606.17163`, `2611.32987`) — the metric-representation counterpart of the non-Hermiticity found in the connection representation by `2304.00666`.

### 3.2 Exact Uniformization, Deficiency Indices $(1,1)$, and the AdS ($\Lambda < 0$) Bound State for $\beta > 1$ **[DERIVED HERE]**

Introduce the **uniformizing complex variable** $u \in \mathbb{C}\setminus\{0\}$ defined by
$$\varepsilon = -\frac{1}{u^3}, \qquad u = e^{-i\pi/3}\,\varepsilon^{-1/3} \quad (\arg\varepsilon \in (-\pi,\pi)), \qquad w(s) \equiv u^2 + \frac{s}{u} = e^{-2i\pi/3}\,z(s). \tag{3.5}$$
By the exact Airy connection formula $\mathrm{Ai}(z) + i\mathrm{Bi}(z) = 2 e^{i\pi/3}\mathrm{Ai}(e^{-2i\pi/3}z)$ (verified to $1.1\times 10^{-49}$ in `Q1_verify.py` §3.1):
$$g_V(s;\varepsilon) = 2 e^{i\pi/3}\,\mathrm{Ai}\!\left(u^2 + \frac{s}{u}\right), \qquad D_A(\varepsilon) + i D_B(\varepsilon) = 2 e^{i\pi/3}\,\mathrm{Ai}(u^2)\,\big[G(u) - \beta\big], \tag{3.6}$$
where $G(u)$ is a **single-valued, odd, real-analytic meromorphic function** on all of $\mathbb{C}\setminus\{0\}$ obeying an exact Riccati ODE (`Q1_verify.py` §3.1):
$$G(u) \equiv -\frac{\mathrm{Ai}'(u^2)}{u\,\mathrm{Ai}(u^2)}, \qquad G'(u) = 2u^2\big(G(u)^2 - 1\big) - \frac{G(u)}{u}, \qquad G(-u) = -G(u), \qquad G(\bar u) = \overline{G(u)}. \tag{3.7}$$

The entire Riemann surface and spectral theory of $\hat h_\beta$ now collapse to elementary geometry in the single complex $u$-plane:
1. **Physical sheet of the resolvent $(\hat h_\beta + \varepsilon)^{-1}$:** Since $\mathrm{Ai}(u^2 + s/u) \in L^2(\mathbb{R}_+, s\,ds)$ iff $\operatorname{Re}((s/u)^{3/2}) > 0 \iff |\arg u| < \pi/3$, the open wedge $\mathcal{S}_{\mathrm{phys}} = \{|\arg u| < \pi/3\}$ maps bijectively onto the cut plane $\mathbb{C}\setminus[0,\infty)$.
   - **Deficiency indices:** Setting $\varepsilon = \mp i$ gives $u_\pm = e^{\mp i\pi/6} \in \mathcal{S}_{\mathrm{phys}}$ with finite norm $\|\psi_\pm\|_{L^2(s\,ds)}^2 = 0.0140409791125$, while the independent $\mathrm{Bi}$ branch diverges exponentially ($|\mathrm{Bi}(s=20)| = 1.24\times 10^{19}$ vs. $|\mathrm{Ai}(s=20)| = 2.86\times 10^{-21}$), confirming $(n_+, n_-) = (1, 1)$ (`Q1_verify.py` §2.1).
2. **Exact AdS ($\Lambda < 0$) bound-state classification:** Real negative $\varepsilon = -u^{-3} < 0$ corresponds to the positive real ray $u \in (0,\infty) \subset \mathcal{S}_{\mathrm{phys}}$. On $(0,\infty)$, $G(u)$ decreases strictly ($G'(u) < 0$) from $+\infty$ as $u\to 0^+$ (with $G(u) \sim c_0/u$, $c_0 = -\mathrm{Ai}'(0)/\mathrm{Ai}(0) \approx 0.729011$) to $1^+$ as $u\to\infty$ ($G(u) = 1 + \frac{1}{4u^3} - \frac{5}{32u^6} + \dots$). Therefore (`Q1_verify.py` §2.2):
   - For **every $\beta \le 1$**, $\hat h_\beta$ has **zero** negative-$\Lambda$ bound states: $\sigma(\hat h_\beta) = (-\infty, 0]$ ($\Lambda \ge 0$ purely continuous, with no $\Lambda < 0$ eigenstates).
   - For **every $\beta > 1$**, $\hat h_\beta$ has a **unique** $L^2(\mathbb{R}_+, s\,ds)$-normalizable **Anti-de Sitter ($\Lambda < 0$) bound state** $\phi_b(s) = \mathrm{Ai}(u_b^2 + s/u_b)$ at $\varepsilon_b = -u_b^{-3} < 0$, obeying the threshold law
     $$\varepsilon_b(\beta) = -4(\beta - 1) + O\big((\beta - 1)^2\big) \qquad (\beta \to 1^+). \tag{3.8}$$
   At $\beta = 1.001$, $\varepsilon_b = -0.0040100$ (within $0.25\%$ of $-4(\beta-1) = -0.004$); at $\beta = 1.5$, $\varepsilon_b = -4.453240$ and for the unit-normalized test state $f(s) = 2 e^{-s}$, Parseval completeness requires the AdS bound state: $|\langle\hat\phi_b|f\rangle|^2 = 0.717727$, continuum $\int_0^\infty |\langle\phi_\varepsilon|f\rangle|^2 d\varepsilon = 0.282164$, sum $= 0.999891$ (`Q1_verify.py` §2.3).
3. **Second (Gamow outgoing) sheet $\mathcal{S}_{\mathrm{out}}$:** Crossing the positive real continuum $\varepsilon > 0$ ($\arg u = -\pi/3$) from the physical lower half-plane into $\mathcal{S}_{\mathrm{out}} = \{-\pi < \arg u < -\pi/3\}$ enters the unphysical sheet where $g_V(s;\varepsilon) = 2e^{i\pi/3}\mathrm{Ai}(u^2+s/u)$ is purely outgoing and diverges exponentially as $s\to\infty$. Writing the self-adjoint scattering eigenstate as $\phi_\varepsilon(s) = \varepsilon^{-1/6}[\cos\delta\,\mathrm{Ai}(z) + \sin\delta\,\mathrm{Bi}(z)]$ (which obeys exact $\langle\phi_\varepsilon|\phi_{\varepsilon'}\rangle = \delta(\varepsilon-\varepsilon')$) yields the unitary scattering matrix (`Q1_verify.py` §3.2):
   $$S(\varepsilon) = e^{-2i\delta(\varepsilon)} = -\frac{D_A(\varepsilon) - i D_B(\varepsilon)}{D_A(\varepsilon) + i D_B(\varepsilon)}, \qquad |S(\varepsilon)| = 1 \;\; (\varepsilon > 0). \tag{3.9}$$
   Its poles on $\mathcal{S}_{\mathrm{out}}$ are precisely the solutions of $G(u_*) = \beta$, with positive real part ($\operatorname{Re}\varepsilon_* > 0, \operatorname{Im}\varepsilon_* > 0$) **only** in the sub-wedge $-\frac{\pi}{2} < \arg u_* < -\frac{\pi}{3}$.

### 3.3 Exact NLO/NNLO Gamow Width and Complete Pole Map Across All Robin Extensions **[DERIVED HERE]**

From the odd/Schwarz symmetries $G(-u) = -G(u)$ and $G(\bar u) = \overline{G(u)}$, any pole $u_*(\beta)$ satisfies $G(-\overline{u_*(\beta)}) = -\beta$, yielding the **exact mirror symmetry** (`Q1_verify.py` §3.5b):
$$\varepsilon_*(-\beta) = -\overline{\varepsilon_*(\beta)}. \tag{3.10}$$

1. **Exact asymptotic Gamow width for $0 < \varepsilon_R \ll 1$ (`Q1_verify.py` §3.3):** Expanding $L_A(\varepsilon)$, $L_B(\varepsilon)$, and $\mathrm{Ai}(z_0)/\mathrm{Bi}(z_0)$ via the exact Airy asymptotic series (or Riccati ODE (3.7)) gives
   $$L_B(\varepsilon) = 1 - \frac{1}{4}\varepsilon - \frac{5}{32}\varepsilon^2 - \frac{15}{64}\varepsilon^3 - \frac{1105}{2048}\varepsilon^4 - \frac{1695}{1024}\varepsilon^5 + O(\varepsilon^6), \tag{3.11}$$
   $$\gamma_G(\varepsilon_R) = 4\,e^{-\frac{4}{3\varepsilon_R}}\!\left(1 - \frac{35}{24}\varepsilon_R - \frac{1295}{1152}\varepsilon_R^2 - \frac{276605}{82944}\varepsilon_R^3 - \frac{108918215}{7962624}\varepsilon_R^4 + O(\varepsilon_R^5)\right), \tag{3.12}$$
   while the real-part shift $\operatorname{Re}\varepsilon_* - \varepsilon_R$ is exponentially suppressed, $O(e^{-8/(3\varepsilon_R)}) = O(\gamma_G^2)$. Every perturbative correction in (3.12) is negative, so `2611.32987`'s leading formula $4 e^{-4/(3\varepsilon_R)}$ systematically overestimates the exact width (by $16.4\%$ at $\varepsilon_R = 0.10$ and $51.9\%$ at $\varepsilon_R = 0.30$):

   | $\varepsilon_R$ | $\beta = L_B(\varepsilon_R)$ | Exact $\operatorname{Im}\varepsilon_*$ | $\operatorname{Re}\varepsilon_* - \varepsilon_R$ | $\frac{\operatorname{Im}\varepsilon_*}{4e^{-4/(3\varepsilon_R)}}$ | $O(\varepsilon_R^4)$ eq. (3.12) | Abs. err. |
   |---:|---:|---:|---:|---:|---:|---:|
   | $0.005$ | $0.998746$ | $6.12361\times 10^{-116}$ | $-2.10\times 10^{-151}$ | $0.99267980$ | $0.99267980$ | $2.21\times 10^{-10}$ |
   | $0.010$ | $0.997484$ | $4.89438\times 10^{-58}$ | $-3.19\times 10^{-111}$ | $0.98530077$ | $0.98530078$ | $7.30\times 10^{-9}$ |
   | $0.020$ | $0.994936$ | $4.32539\times 10^{-29}$ | $-6.23\times 10^{-54}$ | $0.97035456$ | $0.97035481$ | $2.50\times 10^{-7}$ |
   | $0.050$ | $0.987076$ | $9.69222\times 10^{-12}$ | $-5.00\times 10^{-20}$ | $0.92373950$ | $0.92377066$ | $3.12\times 10^{-5}$ |
   | $0.100$ | $0.973119$ | $5.41799\times 10^{-6}$ | $-3.88\times 10^{-9}$ | $0.83631843$ | $0.83822264$ | $1.90\times 10^{-3}$ |
   | $0.200$ | $0.939982$ | $3.18597\times 10^{-3}$ | $-3.29\times 10^{-4}$ | $0.62586206$ | $0.61480344$ | $1.11\times 10^{-2}$ |
   | $0.300$ | $0.900292$ | $2.26135\times 10^{-2}$ | $-8.33\times 10^{-3}$ | $0.48139883$ | $0.26049010$ | $2.21\times 10^{-1}$ |

2. **Global minimum of $L_B(\varepsilon)$ and anti-resonance upper branch (`Q1_verify.py` §3.4):** On $\varepsilon \in (0,\infty)$, $L_B(\varepsilon)$ attains a strict global minimum at
   $$\varepsilon_{\min} = 1.04675241563, \qquad \beta_{\min} = L_B(\varepsilon_{\min}) = 0.771985279579. \tag{3.13}$$
   Consequently:
   - For **all** $\beta < \beta_{\min}$ (including Neumann $\beta = 0$ and Gielen's almost-HH $\beta = -1$), `2611.32987` eq. (544) ($\beta = L_B(\varepsilon_R)$) has **no real positive solution**.
   - For $\beta \in (\beta_{\min}, 1)$, $L_B(\varepsilon) = \beta$ has **two** real roots $\varepsilon_{R,1} < \varepsilon_{\min} < \varepsilon_{R,2}$. Only the lower root has $L_B'(\varepsilon_{R,1}) < 0$ (positive Wigner delay $\tau_W = 2\delta'(\varepsilon) > 0$, genuine Gamow pole). The upper root has $L_B'(\varepsilon_{R,2}) > 0$ and $D_A/D_B' < 0$ (falling phase shift, anti-resonance, no Gamow pole; e.g. at $\beta = 0.90$, $\varepsilon_{R,1} = 0.300725$ has $D_A/D_B' = +0.026974$, whereas $\varepsilon_{R,2} = 2.811737$ has $D_A/D_B' = -6.772277$).
3. **Complete pole anatomy across all $\beta \in \mathbb{R}\cup\{\infty\}$ (`Q1_verify.py` §3.5–3.6):**
   - **DeWitt ($\beta = \infty$, $\phi(0)=0$):** Infinite tower strictly on the **positive imaginary axis** ($\operatorname{Re}\varepsilon_n = 0$), at zeros $\mathrm{Ai}(-a_n) = 0$: $\varepsilon_n^{(\mathrm{DW})} = +i\,a_n^{-3/2}$ ($\operatorname{Im}\varepsilon_{1..4} = 0.27971,\; 0.12099,\; 0.07709,\; 0.05656$). No oscillatory de Sitter resonance.
   - **Neumann ($\beta = 0$, $\phi'(0)=0$):** Infinite tower strictly on the **positive imaginary axis** ($\operatorname{Re}\varepsilon_n = 0$), at zeros $\mathrm{Ai}'(-a'_n) = 0$: $\varepsilon_n^{(\mathrm{Neu})} = +i\,(a'_n)^{-3/2}$ ($\operatorname{Im}\varepsilon_{1..4} = 0.97246,\; 0.17082,\; 0.09450,\; 0.06536$).
   - **Fundamental branch ($n = 1$) across $\beta$:**
     - $\beta > 1$: unique physical AdS bound state $\varepsilon_b < 0$;
     - $\beta \in (0, 1)$: unique narrow-able Gamow pole in the upper-right quadrant ($\varepsilon_* = 0.07589 + 8.26\times 10^{-8}i$ at $\beta=0.98$; $0.29227 + 0.02282i$ at $\beta=0.90$; $0.48225 + 0.16608i$ at $\beta=0.772$; $0.54422 + 0.57667i$ at $\beta=0.50$). Requiring $\operatorname{Im}\varepsilon_*/\operatorname{Re}\varepsilon_* < 0.1$ restricts $\beta \gtrsim 0.89$;
     - $\beta \in (-1, 0)$: moves into the **upper-left quadrant** ($\operatorname{Re}\varepsilon_* < 0$) by (3.10);
     - $\beta = -1$ (**Gielen's almost-HH**): the fundamental pole escapes to $\varepsilon_* = 0$ ($u \to \infty$); **zero** narrow poles exist anywhere in $\operatorname{Re}\varepsilon > 0$.
   - **Higher branches ($n = 2, 3, 4,\dots$):** Start at Neumann $u = -i\sqrt{a'_n}$ ($\beta = 0$), arc modestly into $\operatorname{Re}\varepsilon > 0$ for $\beta > 0$, and terminate at DeWitt $u = -i\sqrt{a_{n-1}}$ as $\beta \to +\infty$, remaining strictly **overdamped** everywhere ($\min_{\beta\ge 0}(\operatorname{Im}\varepsilon_*/\operatorname{Re}\varepsilon_*) = 1.593,\; 2.831,\; 3.934$ for $n = 2, 3, 4$).
   - **Gamow spatial catastrophe:** At $\beta = 0.90$, $|g_V(s;\varepsilon_*)|$ grows by $6.10\times 10^7$ between $s = 10$ and $s = 120$, matching the predicted $\exp(+\alpha s^{3/2})$ exponent ($\alpha_{\mathrm{num}} = 0.014131$ vs. $\alpha_{\mathrm{pred}} = \operatorname{Re}(-i\frac{2}{3}\sqrt{\varepsilon_*}) = 0.014059$), confirming $\Psi_G \notin L^2(\mathbb{R}_+, s\,ds)$.

### 3.4 Unitary Wavepacket Evolution vs. Gamow Decay (Fulfilling `2611.32987` §IX's Open Test) **[DERIVED HERE]**

To test whether the Gamow pole governs actual unitary dynamics — the explicit open test posed in `2611.32987` §IX — we evolve the unit-normalized under-barrier initial state $f(s) = 2 e^{-s}$ ($\|f\|_{L^2(s\,ds)}^2 = 1$) via the exact continuum spectral decomposition $\Psi(s,\tau) = \int_0^\infty d\varepsilon\,c(\varepsilon)\,e^{i\varepsilon\tau}\phi_\varepsilon(s)$ (`Q1_verify.py` §4):

- **At $\beta = 0.90$ (narrow Gamow pole $\varepsilon_* = 0.292273 + 0.022818i$, $2\operatorname{Im}\varepsilon_* = 0.045637$):**
  - Norm is conserved to machine precision ($\|\Psi(\tau)\|^2 = 0.999835$ across $\tau \in [0, 100]$, max drift $< 10^{-14}$).
  - The spectral density $|c(\varepsilon)|^2$ exhibits a sharp Breit–Wigner peak at $\varepsilon = 0.29417$, carrying $88.9\%$ of the total norm inside $[0.20, 0.45]$.
  - The survival probability $|A(\tau)|^2 = |\langle f|\Psi(\tau)\rangle|^2$ decays exponentially across two decades ($|A(0)|^2 = 0.9997 \to |A(40)|^2 = 0.1638 \to |A(100)|^2 = 0.01061$), with log-linear fit on $\tau\in[20,80]$ yielding $\Gamma_{\mathrm{num}} = 0.045753$, matching $2\operatorname{Im}\varepsilon_* = 0.045637$ to **$0.25\%$** (the residual is the standard $\varepsilon = 0$ threshold branch-cut interference).
- **At $\beta = -1.0$ (Gielen's almost-Hartle–Hawking extension):**
  - The spectral density has **no** resonance peak (only $4.9\%$ weight in $[0.20, 0.45]$), and $|A_{\mathrm{HH}}(\tau=10)|^2 = 4.40\times 10^{-4}$ (vs. $0.6262$ at $\beta = 0.90$).

### 3.5 Physical Verdict on `2611.32987`'s Resonance Interpretation

1. **Mathematical reconciliation (`2611.32987`, `2606.17163`, `2304.00666`):** All three papers are mutually consistent in metric minisuperspace. The pure outgoing Vilenkin state carries nonzero boundary current (3.4) and cannot be a real-$\varepsilon$ self-adjoint eigenstate (`2606.17163`, `2304.00666`); instead, it appears as the second-sheet pole of $S(\varepsilon)$ (`2611.32987`), which governs transient unitary escape of under-barrier wavepackets at the Vilenkin rate $\Gamma = 2\gamma_G \approx 8\exp(-S_{\mathrm{dS}}(\Lambda_R))$ (since $\frac{12 V_c}{\ell_{\mathrm{Pl}}^2\Lambda_R} = \frac{24\pi^2}{8\pi G\Lambda_R} = \frac{3\pi}{G\Lambda_R} = S_{\mathrm{dS}}$ for unit $S^3$).
2. **Physical limitation (fine-tuned attractive Robin wall vs. "creation from nothing"):** Unlike Vilenkin's original proposal ("creation from $a=0$ nothing"), this resonance requires an **attractive Robin wall** $\phi'(0)/\phi(0) = -\beta$ tuned to $1 - \beta = \frac{1}{4}\varepsilon_R$ just below the AdS bound-state threshold $\beta_c = +1$ (a $10^{-120}$ tuning for today's $\Lambda$, or $10^{-10}$ for inflation), plus an initial wavepacket already prepared behind the barrier. Standard quantum-cosmology boundary conditions (DeWitt $\beta=\infty$, Neumann $\beta=0$, and Gielen's almost-HH $\beta=-1$) possess **no** narrow de Sitter Gamow resonance at all.

---

## 4. Question 3: Is $\Lambda$ Central or Superselected, and What Does That Imply for an "Origin of Time"?

### 4.1 Three-Tier Algebraic Classification **[DERIVED HERE]**

Whether $\hat\Lambda$ is central (superselected) depends strictly on **which observable algebra** is admitted (`Q1_verify.py` §6):

1. **Tier 1 — Anchored-$T_0$ minisuperspace relational algebra $\mathcal{A}_{\mathrm{rel}}$ ($\hat\Lambda$ is NOT central):**
   In the reduced minisuperspace Hilbert space $\mathcal{H} = L^2(\mathbb{R}_+, s\,ds)$ with fixed absolute unimodular time $T = T_0$, the spatial-area operator $\hat s$ does not commute with $\hat h_\beta = -\hat\Lambda/(18\pi^2)$ (`Q1_verify.py` §6.1):
   $$[\hat s, \hat h_\beta]\psi(s) = -\frac{2}{s}\psi'(s) \neq 0. \tag{4.1}$$
   Hence $\mathcal{A}_{\mathrm{rel}} = \mathcal{B}(\mathcal{H})$ is a Type $\mathrm{I}_\infty$ factor with trivial center $\mathbb{C}\mathbf{1}$; observables $\hat O_s(T_0) = e^{-i\hat h_\beta T_0}\hat s\,e^{+i\hat h_\beta T_0}$ have nonzero off-diagonal matrix elements $\langle\Lambda'|\hat O_s(T_0)|\Lambda\rangle \neq 0$, and $\Lambda$-superpositions are coherent.
   - *Hidden assumption:* Anchoring $T = T_0$ explicitly **breaks** the global 3-form shift symmetry $A_3 \mapsto A_3 + c\,\omega_\Sigma$ ($\int_\Sigma\omega_\Sigma = 1$), i.e., $T[\Sigma] \mapsto T[\Sigma] + c$ ($c\in\mathbb{R}$).

2. **Tier 2 — Global shift-invariant physical algebra $\mathcal{A}_{\mathrm{phys}}^{\mathrm{shift}}$ ($\hat\Lambda$ IS strictly central / superselected):**
   In covariant Henneaux–Teitelboim gravity on a closed universe — **even with arbitrary matter fields $(\phi, p_\phi)$ and localized clocks/observers** — $A_3$ enters the action solely through $dA_3$. Consequently, the constant zero-point shift $T[\Sigma] \mapsto T[\Sigma] + c$ leaves every metric, matter, and observer field invariant and is generated canonically by $\Lambda/\kappa$. For any phase-space function $F(a, p_a, \phi, p_\phi, T, \Lambda)$ (`Q1_verify.py` §6.2):
   $$\{F, \Lambda\} = \kappa\,\frac{\partial F}{\partial T}. \tag{4.2}$$
   Therefore, **every** observable invariant under changing the arbitrary fiducial zero point of 4-volume ($\partial F/\partial T = 0$) — including **every** metric/matter correlation $a(\phi_0)$ and **every** relational 4-volume *difference* $\Delta T(\phi_1, \phi_2) = T(\phi_2) - T(\phi_1)$ between two physically specified hypersurfaces — satisfies
   $$\{F, \Lambda\} = 0 \quad \text{and} \quad \{\Delta T(\phi_1,\phi_2), \Lambda\} = \kappa - \kappa = 0. \tag{4.3}$$
   Upon quantization, $\hat\Lambda$ commutes with every operator in $\mathcal{A}_{\mathrm{phys}}^{\mathrm{shift}}$: **$\hat\Lambda \in \mathcal{Z}(\mathcal{A}_{\mathrm{phys}}^{\mathrm{shift}})$ is strictly central and superselected**. In particular, in pure minisuperspace without matter, $\mathcal{A}_{\mathrm{rel}}^{\mathbb{R}_T} = L^\infty(\sigma(\hat h_\beta))$ is purely abelian and completely frozen.

3. **Tier 3 — 4D de Sitter observer algebras (P4-T1/T2) and topology-summing BUFT/AH:**
   - In 4D $\mathrm{dS}_4$ static-patch gravity with global $d\Lambda = 0$, P4-T1 and P4-T2 showed (in their scoped implementations) that the global HT zero mode drops out of the 10 second-order $\mathrm{SO}_0(1,4)$ Taub charges, cancels between $P_R$ and $P_L$, and even with 2-form corner edge modes has symplectic rank 2 ($\ell = 0$ only), failing the $\dim\ge 6$ and $\ell \ge 1$ observer requirements of `2511.00622` and `2601.07910`. Within a single static patch dressed to an external localized observer, $\Lambda$ enters only as a central superselection parameter (`2308.03663` **[ESTABLISHED]**; full reduced algebra remains **[CONJECTURE]** per T1F).
   - In topology-summing BUFT/AH (§2.2), $[\hat Z(T), \hat Z(T')] = 0$ makes the entire closed-universe boundary algebra abelian, absorbing $\Lambda$ into classical $\alpha$-parameters.

### 4.2 Implications for an "Origin of Time" Statement **[DERIVED HERE]** (with full-theory extension **[CONJECTURE]**)

Theorem (4.2)–(4.3) exposes a sharp **structural circularity** in claims that global unimodular 4-volume provides an "origin of time":
1. To keep $\hat\Lambda$ **non-central** (so that $e^{i\Lambda T/\ell_{\mathrm{Pl}}^2}$ generates observable interference and dynamical evolution in $T$ rather than an unobservable global phase per superselection sector), one **must break** the zero-point shift symmetry $T \mapsto T + c$.
2. While $d\Lambda = 0$ holds (no charged membranes or $A_3$-coupled matter sources), the **only** way to break $T \mapsto T + c$ is to anchor $T[\Sigma_0] \equiv 0$ on a distinguished physical initial hypersurface $\Sigma_0$ (a beginning-of-time boundary, such as a finite-past-volume big bang) or to reference an external laboratory clock outside the closed universe.
   - Note that in closed de Sitter space, classical global solutions $a(t) = H^{-1}\cosh(Ht)$ bounce smoothly with **infinite** past 4-volume ($\int_{-\infty}^t a^3 dt' = \infty$), offering no intrinsic finite $T = 0$ origin; and the self-adjoint Schrödinger equation $i\partial_\tau\Psi = \hat h_\beta\Psi$ of `2606.17163` / `2611.32987` is itself strictly $\tau$-translation invariant ($\tau \mapsto \tau + c$), so its Robin wall at $a = 0$ does not fix an origin of $\tau$ either (packets bounce off $a = 0$ at arbitrary $\tau_{\mathrm{bounce}} \in \mathbb{R}$).
   - Even when the Gamow resonance of §3 decays as $e^{-\gamma_G\tau}$, observing that decay requires knowing the elapsed unimodular time $\tau - \tau_0$ since an externally prepared under-barrier state at $\tau_0$.
3. Conversely, if $T \mapsto T + c$ is respected as a symmetry of a closed spacetime with no external clock or distinguished past boundary, $\Lambda$ is **strictly superselected**, and global unimodular time reduces to a book-keeping integral of 4-volume differences $\Delta T$ measured *between* events already timed by an internal matter/geometric clock (e.g. a scalar field $\phi$, York extrinsic curvature `2602.22153`, or a localized observer). Breaking superselection dynamically without an anchored $T = 0$ boundary requires breaking $d\Lambda = 0$ (e.g. Brown–Teitelboim charged membranes or unimodular diffusion), which already moves beyond pure global unimodular gravity.

---

## 5. Reproduction Commands

```bash
systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 1800 \
  uv run --with numpy --with scipy --with sympy --with mpmath \
  python3 "research_notes/Phase 4/Q1_verify.py" \
  | tee "research_notes/Phase 4/Q1_verify_output.txt"
```

All 6 sections pass in ~15s (`Q1_verify_results.json`: `"status": "ALL_PASSED"`).

---

## Record updates (for manager to merge)

### HANDOVER.md

Add row to Phase 4 table:

| **P4-Q1 unimodular quantum cosmology vs. 1D closed universe** | `research_notes/Phase 4/Q1_unimodular_quantum_cosmology.md`, `Q1_verify.py` | **done (scoped negative / spectral audit).** Gate passed with caveats: verified 21 arXiv IDs and audited `2611.32987v1` full TeX (5 typos + $k=0$/$k=+1$ disconnect; `2602.19704v3` is flat $k=0$). **[DERIVED HERE]** (1) Unimodular $T$ lifts fixed-$\Lambda$ minisuperspace CQG (`2606.17163`) to $\infty$-D, but does **not** evade the topology-summing / fixed-$\alpha$ 1D closed-universe theorem (`2002.08950`, `2602.03835`, `2602.05939`): rank collapses to 1 in every $\alpha$-sector. (2) Exact uniformization $\varepsilon = -u^{-3}$ proves `2611.32987`'s narrow Gamow resonance is the analytic continuation across $\beta_c=1$ of a unique AdS ($\Lambda<0$) bound state ($\beta>1$), with exact NLO/NNLO width $\gamma_G = 4e^{-4/(3\varepsilon_R)}(1-\frac{35}{24}\varepsilon_R-\frac{1295}{1152}\varepsilon_R^2+\dots)$ and confirmed unitary wavepacket decay ($\Gamma_{\mathrm{num}}$ matches $2\operatorname{Im}\varepsilon_*$ to $0.25\%$ at $\beta=0.90$), but requires fine-tuning $1-\beta = \frac{1}{4}\varepsilon_R$ and vanishes for DeWitt ($\beta=\infty$), Neumann ($\beta=0$), and Gielen's almost-HH ($\beta=-1$). (3) In any global shift-invariant HT+matter algebra ($T\mapsto T+c$), $\{F,\Lambda\}=\kappa\partial_T F=0$ makes $\Lambda$ strictly central/superselected, so non-trivial unimodular time evolution presupposes an anchored $T=0$ boundary or $d\Lambda\neq 0$. |

### JOURNAL.md

```markdown
## 2026-12-07 — P4-Q1, unimodular quantum cosmology vs. 1D closed universe and Vilenkin Gamow resonance audit
- Base `36ff0af` (task prompt `73eaf9f`). Verified 21 arXiv IDs via `export.arxiv.org` and audited the full LaTeX sources of `2611.32987v1` (Alexander–Howard), `2606.17163v1` (Gielen), `2602.19704v3` (Yamashita; spatially flat $k=0$, correcting D1's grouping), and `2304.00666v2` (Alexandre–Isichei–Magueijo), plus `2602.03835v2` and `2602.05939v3`.
- Gate audit of `2611.32987v1`: §VIII's Gamow pole is mathematically real in its narrow regime, but the paper has a $k=0$ connection (§VII) vs. $k=+1$ metric (§VIII) disconnect and five verified sign/factor typos (`Q1_verify.py` §1.5).
- **[DERIVED HERE]** Question 1: Separated Level A (zero-dof minisuperspace CQG, `2606.17163` §3.1) from Level B (topology-summing GPI / fixed $\alpha$-sector, `2002.08950`, `2602.03835`, `2602.05939`). In a unimodular Marolf–Maxfield/Harlow toy model (`Q1_verify.py` §5), the $M$-state unimodular Gram matrix has full rank $M$ in fixed-topology CQG and ensemble BUFT (with commuting $[\hat Z(T_i),\hat Z(T_j)]=0$), but collapses to exact rank 1 across all 200 fixed $\alpha$-sectors (Cauchy–Schwarz variance $1.54\times 10^{-14}$). Covariant unimodular time does not evade the Level-B 1D theorem without forbidding topology change or adding an independent observer.
- **[DERIVED HERE]** Question 2: Exact uniformization $\varepsilon=-u^{-3}$ maps `2611.32987`'s closed-FRW pole equation to $G(u)=-\mathrm{Ai}'(u^2)/(u\,\mathrm{Ai}(u^2))=\beta$ with Riccati ODE $G'=2u^2(G^2-1)-G/u$ and mirror symmetry $\varepsilon_*(-\beta)=-\overline{\varepsilon_*(\beta)}$ (`Q1_verify.py` §§2–3). Proved: (i) unique $L^2$-normalizable AdS ($\Lambda<0$) bound state for all $\beta>1$ ($\varepsilon_b\approx -4(\beta-1)$, verified via Parseval completeness at $\beta=1.5$); (ii) exact asymptotic width $\gamma_G=4e^{-4/(3\varepsilon_R)}(1-\frac{35}{24}\varepsilon_R-\frac{1295}{1152}\varepsilon_R^2-\frac{276605}{82944}\varepsilon_R^3-\frac{108918215}{7962624}\varepsilon_R^4+\dots)$ verified to $2.2\times 10^{-10}$ at $\varepsilon_R=0.005$ (150 digits); (iii) global minimum $\beta_{\min}=L_B(1.04675)=0.771985$ below which no real positive root exists (DeWitt $\beta=\infty$ and Neumann $\beta=0$ poles are purely imaginary; Gielen's almost-HH $\beta=-1$ sends the fundamental pole to $\varepsilon_*=0$; higher branches $n\ge 2$ have $\min\operatorname{Im}/\operatorname{Re}\ge 1.59$); (iv) direct unitary wavepacket evolution at $\beta=0.90$ matches $2\operatorname{Im}\varepsilon_*$ to $0.25\%$ while conserving norm, versus zero resonance at $\beta=-1.0$, reconciling `2611.32987`, `2606.17163`, and `2304.00666`.
- **[DERIVED HERE]** Question 3: Proved $\{F,\Lambda\}=\kappa\,\partial_T F$, so $\Lambda$ is non-central in the anchored-$T_0$ minisuperspace algebra ($[\hat s,\hat h_\beta]\psi=-2\psi'/s\neq 0$) but strictly central/superselected in the global shift-invariant algebra $T\mapsto T+c$ (including all relational 4-volume differences $\Delta T$). Non-trivial unimodular time evolution therefore presupposes an anchored $T=0$ boundary or $d\Lambda\neq 0$.
- Added `research_notes/Phase 4/Q1_unimodular_quantum_cosmology.md`, `Q1_verify.py`, `Q1_verify_output.txt`, and `Q1_verify_results.json`. No other files modified.
```
