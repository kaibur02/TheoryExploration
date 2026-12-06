# P4-T2: Escape Routes Around the Global HT No-Go — 4D HT 2-Form Corner Edge Modes vs. Charged $(2+1)$-d Membranes in $\mathrm{dS}_4$

**Date:** 2026-12-07 (Australia/Perth) | **Base commit:** `8ae6b1a`  
**Verification:** [`T2_verify.py`](T2_verify.py), saved stdout [`T2_verify_output.txt`](T2_verify_output.txt), machine-readable summary [`T2_verify_results.json`](T2_verify_results.json).  
**Conventions:** $\hbar = c = 1$, metric signature $(-,+,+,+)$, $M_{\mathrm{Pl}}^2 = (8\pi G)^{-1}$, time-first spacetime orientation $(t, r, \theta, \phi)$ / $(\tau, \chi, \theta, \phi)$ / $(\eta, u, \theta, \phi)$ with $\boldsymbol{\epsilon} = \sqrt{-g}\,d^4x$, background $\mathrm{dS}_4$ curvature $\Lambda_0 = 3H_0^2 = 3/\ell^2 > 0$, $\beta_0 = 2\pi\ell$, $V_\xi = \frac{4\pi}{3}\ell^3$, and Iyer–Wald 2-form basis $\boldsymbol{\epsilon}_{\mu\nu} \equiv \frac{1}{2!}\epsilon_{\mu\nu\alpha\beta}\,dx^\alpha\wedge dx^\beta$ matching [P4-T1](T1_zero_mode_no_go.md).  
**Claim labels (per `AGENTS.md`):** **[ESTABLISHED]** (verified primary arXiv/DOI source checked directly), **[DERIVED HERE]** (derived here and verified by computation with assertions in `T2_verify.py`), **[CONJECTURE]** (everything else, including quantum algebra identifications not constructed from the full reduced theory).

---

## Executive Summary

[P4-T1](T1_zero_mode_no_go.md) (after referee review [`audit/T1R_review.md`](../../audit/T1R_review.md)) established scoped obstructions against using the pure global 4D Henneaux–Teitelboim (HT) zero mode as a Chandrasekaran–Longo–Penington–Witten (CLPW) observer clock under assumption **(A2)** (smooth fields with bulk $d\Lambda = 0$ and unbroken 2-form gauge symmetry $\delta_\alpha A_3 = d\alpha_2$). Here we test the two minimal relaxations of **(A2)**:

1. **Route (a) — 4D HT 2-form corner / worldtube edge modes (breaking $\delta_\alpha A_3 = d\alpha_2$ on $\mathcal{B} \cong S^2$ or an excised timelike worldtube $\Gamma_{r_0} \cong \mathbb{R}\times S^2_{r_0}$ while retaining bulk $d\Lambda = 0$):** **NEGATIVE.**
   - **[DERIVED HERE]** *(Theorem A1):* On any connected spatial slice $\Sigma_R$ with one boundary $\mathcal{B} \cong S^2$ or two boundaries $\partial\Sigma_{r_0} = \mathcal{B}\cup(-S^2_{r_0})$, bulk $d\Lambda = 0$ locks $\delta\Lambda$ to the $\ell = 0$ monopole. By Hodge exactness on $S^2$ (checked explicitly for all 24 modes $\ell = 1,\dots,4$), every $\ell \ge 1$ mode of $\alpha_2|_{\mathcal{B}}$ and $\alpha_2|_{S^2_{r_0}}$ lies strictly in $\ker(\Omega_\Lambda^{\mathrm{ext}})$, collapsing the HT extended presymplectic form to **exact rank 2**: $\Omega_\Lambda^{\mathrm{ext}} = dp_T \wedge d\widetilde{T}_R$. Gluing $\Sigma_R \cup_{\mathcal{B}} \Sigma_L$ with continuity $\Lambda_R = \Lambda_L$ recovers T1's global pair $dp_T \wedge dT_{\mathrm{glob}}$.
   - **[DERIVED HERE]** *(Theorem A2):* Imposing the 4D analogue of Etkin–Rassouli's (`2601.07911`) mixed boundary condition on a timelike worldtube $\Gamma_3 \cong \mathbb{R}_t\times S^2_{r_0}$ yields a $(2+1)$-d topological 2-form gauge theory ($F_3 = d_\Gamma\alpha_2$) whose exact Dirac–Bergmann reduction has **zero local degrees of freedom** and **strictly rank-2** reduced phase space ($H_{\mathrm{red}} \propto \kappa_b N_0 r_0^2 \pi_0^2 \to 0$ as $r_0 \to 0$ at fixed $\kappa_b$).
   - **Verdict for Route (a):** Still obstructed by T1's autonomous symplectic dimension bound ($\dim = 2 < 6$) and $\ell \ge 1$ horizon-supertranslation / recoil requirements (`2511.00622`, `2601.07910`). Without an external IR floor $\Lambda \ge \Lambda_{\min} > 0$ (or an extrinsic worldtube defect $\kappa_b\Lambda^2$), the static-patch HT energy $Q(\Lambda) = Q_* - \sqrt{3}/(G\sqrt{\Lambda}) \in (-\infty, Q_*)$ is **unbounded below**, its CLPW Takesaki trace diverges, and at best a **Type $\mathrm{II}_\infty$** static-boost algebra is plausibly obtained **[CONJECTURE]**.

2. **Route (b) — Charged $(2+1)$-d membranes (Brown–Teitelboim 1987/1988; Kaloper `2305.02349`), breaking $d\Lambda = 0$ across the membrane worldvolume $\mathcal{W}$ ($\Lambda_+ - \Lambda_- = 8\pi G q$):** **NEGATIVE as a $\Lambda$-clock; PARTIAL / UNSTABLE as a mechanical matter observer.**
   - **[DERIVED HERE]** *(Theorem B1 — Fixed-charge symplectic splitting):* At fixed quantized membrane charge $q$ ($\delta q = 0 \implies \delta\Lambda_+ = \delta\Lambda_- = \delta\Lambda$), the gauge-variant $\delta A_3 \wedge \delta X$ cross-terms between the moving-boundary HT potential and the $-q\int_{\mathcal{W}}\iota^*A_3$ charge coupling **cancel pointwise identically** on a general non-spherical membrane $R(\theta,\phi)$. Thus the continuous HT zero mode $(p_T, T_{\mathrm{glob}})$ **decouples symplectically** from the membrane's Nambu–Goto embedding modes $(X^i, \Pi_i^{\mathrm{NG}})$.
   - **[DERIVED HERE]** *(Theorem B2 — No stable static spherical membrane):* From the exact Lorentzian Israel junction equations for a spherical charged membrane separating regular $\mathrm{dS}_4(H_-, M_- = 0)$ from $\mathrm{SdS}_4(H_+, M_+ \ge 0)$, for $M_+ = 0$ the unique trajectory is the expanding/contracting $\mathrm{dS}_3$ hyperboloid $R(\tau) = R_0\cosh(H_{\mathrm{eff}}\tau)$, and for **all** $\mathcal{T} > 0$, $H_-^2 \ge 0$, $M_+ \ge 0$, and **any** $q \in \mathbb{R}$, every critical point of $V_{\mathrm{eff}}(R)$ satisfies $V_{\mathrm{eff}}''(R_*) < 0$ strictly. No stable stationary spherical membrane exists.
   - **[DERIVED HERE]** *(Theorems B3–B4 — Probe $\mathfrak{so}(1,4)$ algebra vs. universal tachyonic instability):* In the $G \to 0$ probe limit around the $\mathrm{dS}_3$ membrane $X^1 = \ell\cos\chi_0$ ($\cot\chi_0 = q\ell/(3\mathcal{T})$), the 10 gauge-invariant charges $Q_\xi = Q_\xi^{\mathrm{NG}} + q\int_{\mathcal{S}_t}\iota^*\boldsymbol{\omega}_\xi$ vanish on the background ($Q_\xi^{(0)} = 0$) and obey the exact $\mathfrak{so}(1,4)$ Poisson algebra with zero central extension (all 100 Komar equivariance pairs and 45 canonical brackets checked). A *deformable* membrane ($\ell \ge 1$) evades T1's $\dim \ge 6$ and $\ell \ge 1$ obstructions (rigid $\ell=0$ has $\dim = 2 < 6$; dipole $\ell \le 1$ has $\dim = 8$; full shape has $\dim = \infty$), and a *single* membrane inside a fixed-$\Lambda_+$ static patch has a lower-bounded static-patch Killing Hamiltonian $H_{\mathrm{static}}[R,\Pi_R] \ge -q V_\xi$. **However**, (i) the clock variable is the membrane's mechanical Nambu–Goto embedding, not $\Lambda$; (ii) the membrane has no static equilibrium (it collapses to $r=0$ or exits the horizon $r=\ell$ in finite proper time); and (iii) its exact quadratic $\mathrm{dS}_3$ normal-mode action has the **[ESTABLISHED]** tachyonic mass $m_{\mathrm{eff}}^2 = -3 H_{\mathrm{eff}}^2 < 0$ for all $(q, \mathcal{T})$ (unstable $\ell=0,1$ modes at the throat; all $\ell \ge 2$ tachyonic after horizon crossing).
   - **[DERIVED HERE]** *(Multi-membrane nucleation & discrete $\Lambda$-steps):* From the exact closed-form Kaloper (`2305.02349v2` Eq. 37) bounce action, we verify exact all-orders detailed balance $S_{\mathrm{bounce}}(\Lambda_-\!\to\!\Lambda_+) - S_{\mathrm{bounce}}(\Lambda_+\!\to\!\Lambda_-) = S_{\mathrm{GH}}(\Lambda_-) - S_{\mathrm{GH}}(\Lambda_+)$ and both the Coleman–De Luccia Eq. (38) and small-$\Lambda$ Eq. (44) limits. Discrete $\Lambda$-nucleation fails as a CLPW clock because: (i) tunneling amplitudes $e^{-S_{\mathrm{bounce}}/2} \sim e^{-c/G}$ vanish non-perturbatively as $G\to 0$, leaving $\Lambda_n$ as a classical superselection center $\ell^\infty(\mathcal{L}_+)$ with distinct modular temperatures $\beta_n$; (ii) discrete steps $n\in\mathbb{Z}$ have a compact conjugate phase $S^1$, not a continuous real-line clock $p\in\mathbb{R}$; and (iii) the flux spectrum is **unbounded below**—both through transitions into $\Lambda_n < 0$ AdS crunching sinks (`2305.02349` §6) and, even restricted to $\Lambda > 0$ for Kaloper's incommensurate two-species discretuum, via $\inf \Lambda_{n_1,n_2} = 0^+ \implies \inf Q = -\infty$ and diverging Gibbons–Hawking weight $\sum_{\Lambda_n > 0} e^{S_{\mathrm{GH}}(\Lambda_n)} = \infty$.

**Bottom line:** Neither route produces a physically admissible 4D unimodular ($\Lambda$-driven) Type $\mathrm{II}_1$ observer clock.

---

## 1. Setup, Scope of T1 Obstructions, and Assumptions

### 1.1 Conventions and Bulk HT Action **[ESTABLISHED]**

In 4D Henneaux–Teitelboim (HT) unimodular gravity (Henneaux & Teitelboim 1989, DOI `10.1016/0370-2693(89)91251-3`; Iyer & Wald `gr-qc/9403028`; Jacobson & Visser `1812.01596v3` §3.3.3), the bulk Lagrangian 4-form is
$$\mathbf{L}_{\mathrm{HT}}[g,\Lambda,A_3,\psi] = \frac{1}{16\pi G}(R - 2\Lambda)\,\boldsymbol{\epsilon} + \frac{1}{8\pi G}\,\Lambda\,dA_3 + \mathbf{L}_{\mathrm{matter}}(g,\psi), \tag{1.1}$$
with equations of motion $G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi G T_{\mu\nu}$, $dA_3 = \boldsymbol{\epsilon}$, and $d\Lambda = 0$, abelian 2-form gauge symmetry $\delta_\alpha A_3 = d\alpha_2$, and HT presymplectic potential and current 3-forms
$$\boldsymbol{\Theta}_\Lambda(\delta) = \frac{\Lambda}{8\pi G}\,\delta A_3, \qquad \boldsymbol{\omega}_\Lambda(\delta_1,\delta_2) = \frac{1}{8\pi G}\big(\delta_1\Lambda\,\delta_2 A_3 - \delta_2\Lambda\,\delta_1 A_3\big). \tag{1.2}$$
On vacuum $\mathrm{dS}_4$ ($\Lambda_0 = 3 H_0^2 = 3/\ell^2$), every Killing vector $\xi \in \mathfrak{so}(1,4)$ admits the globally smooth Komar 2-form $\boldsymbol{\omega}_\xi \equiv \frac{1}{2\Lambda_0}\nabla^\mu\xi^\nu\,\boldsymbol{\epsilon}^{(0)}_{\mu\nu}$ satisfying $d\boldsymbol{\omega}_\xi = +\iota_\xi\boldsymbol{\epsilon}^{(0)}$ and $\mathcal{L}_\xi A_3^{(0)} = d(\boldsymbol{\omega}_\xi + \iota_\xi A_3^{(0)})$ **[ESTABLISHED]** (`gr-qc/9403028`, `1812.01596v3`, P4-T1 Lemma 1.1).

### 1.2 Which P4-T1 Obstructions Are Scoped vs. Open

Following [`audit/T1R_review.md`](../../audit/T1R_review.md) and [P4-T1](T1_zero_mode_no_go.md):

| T1 Result | Scoped statement (post-T1R/T1F) | What an escape route must overcome |
|---|---|---|
| **T1.1** (Global background, Taub & spectator) | Closed-slice background fluxes vanish; $P_R/P_L$ boost fluxes cancel; explicit $\Lambda^{(1)},\Lambda^{(2)}$ drop out of order-$\kappa^2$ global Taub charges; trivial bulk fixed point in stipulated spectator product **(A4)**. | Break the $P_R/P_L$ cancellation (via a one-sided subregion boundary or localized object/membrane) and supply a physical bulk–clock coupling. |
| **T1.2A/2B** (Full $\mathrm{SO}_0(1,4)$) | Autonomous symplectic sector with $\dim M < 6$ carries only the trivial infinitesimal $\mathfrak{so}(1,4)$ action; semibounded boost Stone generator in a full unitary $\mathrm{SO}_0(1,4)$ rep is trivial (static subgroup & commuting internal clock lie outside). | Either achieve $\dim M \ge 6$ (with non-semibounded boost / group frame as in `2511.00622v3`) or restrict to the static subgroup / an internal clock commuting with $\mathrm{SO}_0(1,4)$. |
| **T1.3** (Domains & CLPW corner) | $Q(\Lambda) \in (-\infty, Q_*)$ gives deficiency indices $(1,0)$ (no self-adjoint Weyl clock) and divergent Takesaki trace $\int_{-\infty}^{Q_*}\beta_0 e^{-\beta_0 q}\,dq = \infty$; a finite-band CLPW corner $[Q_{\min},Q_*]$ works *if* an IR floor $\Lambda_{\min} > 0$ and coupling **(A4′)** are supplied. | Supply a **lower-bounded** clock Hamiltonian (so $e^{-\beta_0 q}$ is integrable on the spectrum without an ad-hoc IR cutoff). |
| **T1.4** (Linear monopole selection) | Smooth linear $\delta\Lambda$ pairing on round $\mathrm{dS}_4$ selects only $\ell = 0$ for the prescribed rotation-equivariant extension; full horizon edge-mode/recoil algebras require $\ell \ge 1$ multipoles (`2601.07910v1` §§3.6, 5). | Supply non-degenerate $\ell \ge 1$ degrees of freedom (dipole recoil + higher multipoles / rotational kinetic energy + binding energy). |

### 1.3 Explicit Assumptions for P4-T2

- **(R-a)** *Route (a) scope:* We isolate the **HT 3-form sector's own** extended phase space $\Omega_\Lambda^{\mathrm{ext}}$ on a connected subregion $\Sigma_R$ (with boundary $\mathcal{B} \cong S^2$ or excised $\partial\Sigma_{r_0} = \mathcal{B}\cup(-S^2_{r_0})$) or timelike worldtube $\Gamma_3 \cong \mathbb{R}_t\times S^2_{r_0}$, retaining the bulk HT equation $d\Lambda = 0$ on-shell. Einstein–Hilbert metric corner edge modes (`2601.07910v1`, `2601.07915v1`, `2610.28719v1`) are treated separately and contrasted explicitly.
- **(R-b)** *Route (b) scope:* We study the minimal thin-wall charged $(2+1)$-d membrane action of Brown–Teitelboim (1987, 1988) and Kaloper (`2305.02349v2` Eq. 28) with $\mathcal{T} > 0$ and fixed charge $q$ per membrane species. We explicitly separate (i) the $G\to 0$ probe limit on fixed $\mathrm{dS}_4$, (ii) the backreacting spherical Israel-junction spacetime with regular de Sitter interior ($M_- = 0, M_+ \ge 0$), and (iii) non-perturbative multi-membrane nucleation.

---

## 2. Route (a): 4D HT 2-Form Corner and Worldtube Edge Modes ($d\Lambda = 0$)

### 2.1 Theorem A1 (Exact Rank-2 Collapse of the Extended HT Corner Presymplectic Form) **[DERIVED HERE]**

Apply the Donnelly–Freidel / Speranza extended subregion phase-space construction **[ESTABLISHED]** (Donnelly & Freidel `1601.04744v2` §§2–3; Speranza `1706.05061v2` §2) to the 4D HT 3-form on a connected spatial slice $\Sigma_R$ with nonempty closed boundary $\partial\Sigma_R$ (either the single bifurcation 2-sphere $\partial\Sigma_R = \mathcal{B} \cong S^2$, or an excised static-patch slice $\Sigma_{r_0} = \{r \in [r_0, \ell]\}$ with $\partial\Sigma_{r_0} = \mathcal{B} \cup (-S^2_{r_0})$).

Introduce the 2-form Stueckelberg / corner edge mode $\alpha_2$ on $\partial\Sigma_R$ via the dressed 3-form $\widetilde{A}_3 \equiv A_3 - d\alpha_2$. Under internal 2-form gauge transformations $\Delta_\lambda A_3 = d\lambda_2$, $\Delta_\lambda \alpha_2 = \lambda_2|_{\partial\Sigma_R}$, $\Delta_\lambda \Lambda = 0$, the dressed field $\widetilde{A}_3$ is strictly invariant, while physical corner symmetries shift $\alpha_2$ at fixed $(A_3, \Lambda)$. Using Stokes' theorem and the on-shell bulk equation $d\Lambda = 0$ on $\Sigma_R$, the extended presymplectic potential is
$$\Theta_\Lambda^{\mathrm{ext}}(\delta) = \frac{1}{8\pi G}\int_{\Sigma_R}\Lambda\,\delta(A_3 - d\alpha_2) = \frac{1}{8\pi G}\int_{\Sigma_R}\Lambda\,\delta A_3 - \frac{1}{8\pi G}\int_{\partial\Sigma_R}\Lambda\,\delta\alpha_2. \tag{2.1}$$

**Statement.** *On-shell of bulk $d\Lambda = 0$ on connected $\Sigma_R$:*
1. *The extended presymplectic 2-form $\Omega_\Lambda^{\mathrm{ext}} = \delta\Theta_\Lambda^{\mathrm{ext}}$ collapses identically to a **rank-2** 2-form:*
   $$\Omega_\Lambda^{\mathrm{ext}} = dp_T \wedge d\widetilde{T}_R, \qquad p_T \equiv \frac{\Lambda}{8\pi G}, \qquad \widetilde{T}_R \equiv \int_{\Sigma_R} A_3 - \int_{\partial\Sigma_R} \alpha_2. \tag{2.2}$$
2. *Decomposing $\alpha_2|_{\mathcal{B}} = \sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell} a_{\ell m}\,Y_{\ell m}(\theta,\phi)\,d\Omega_2$ (and similarly on $S^2_{r_0}$ when excised), **every $\ell \ge 1$ edge mode lies strictly in $\ker(\Omega_\Lambda^{\mathrm{ext}})$**.*
3. *For **any** vector field $V$ on the extended HT phase space preserving $d\Lambda = 0$ (including all horizon boost supertranslations $\chi_f$ and $\mathrm{Diff}(S^2)$ corner symmetries), the HT pairing $\Omega_\Lambda^{\mathrm{ext}}(\delta, V) = \delta p_T\cdot \delta_V\widetilde{T}_R$ has **at most rank 1** as a functional of the symmetry parameter.*
4. *Gluing $\Sigma_R$ and $\Sigma_L$ across $\mathcal{B}$ under the continuity constraint $p_{T,R} - p_{T,L} = 0$ kills the relative combination $\widetilde{T}_R - \widetilde{T}_L$ and reduces $\Omega_R^{\mathrm{ext}} + \Omega_L^{\mathrm{ext}}$ back to T1's global pair $dp_T \wedge dT_{\mathrm{glob}}$.*

**Proof.** On connected $\Sigma_R$, every on-shell linearized perturbation satisfies $d(\delta\Lambda) = 0$, so $\delta\Lambda$ is spatially constant over $\Sigma_R$ and $\partial\Sigma_R$ and factors out of both integrals in $\delta\Theta_\Lambda^{\mathrm{ext}}$:
$$\Omega_\Lambda^{\mathrm{ext}}(\delta_1,\delta_2) = \frac{1}{8\pi G}\left[\delta_1\Lambda\,\delta_2\!\left(\int_{\Sigma_R}A_3 - \int_{\partial\Sigma_R}\alpha_2\right) - (1\leftrightarrow 2)\right] = dp_T \wedge d\widetilde{T}_R.$$
By Hodge decomposition on $S^2$ **[ESTABLISHED]** ([Afshar, Esmaeili & Sheikh-Jabbari, §1.1 and Appendix A.1](https://arxiv.org/abs/1801.07752v3)), $\Omega^2(S^2) = \mathcal{H}^2(S^2) \oplus d_{S^2}\Omega^1(S^2)$ with $\dim\mathcal{H}^2(S^2) = b_2(S^2) = 1$ spanned by the $\ell = 0$ area form $d\Omega_2$. For every $\ell \ge 1$, $\Delta_{S^2} Y_{\ell m} = -\ell(\ell+1)Y_{\ell m}$ implies that the smooth 1-form
$$\eta_{\ell m} \equiv -\frac{1}{\ell(\ell+1)}\,*_{S^2} d_{S^2} Y_{\ell m} = \frac{1}{\ell(\ell+1)}\left(\frac{\partial_\phi Y_{\ell m}}{\sin\theta}\,d\theta - \sin\theta\,\partial_\theta Y_{\ell m}\,d\phi\right) \tag{2.3}$$
satisfies $d_{S^2}\eta_{\ell m} = Y_{\ell m}\sin\theta\,d\theta\wedge d\phi$, so $\int_{S^2} Y_{\ell m}\,d\Omega_2 = \int_{S^2} d_{S^2}\eta_{\ell m} = 0$ by Stokes' theorem. Hence $\widetilde{T}_R = T_R - \sqrt{4\pi}\,a_{00}$ (for single boundary $\mathcal{B}$) or $\widetilde{T}_{r_0} = T_{\Sigma_{r_0}} - \sqrt{4\pi}\,(a_{00}^{\mathcal{B}} - a_{00}^{r_0})$ (for two boundaries $\mathcal{B}\cup(-S^2_{r_0})$) is completely independent of all $a_{\ell m}$ with $\ell \ge 1$. On the truncated basis through $\ell = 4$, `T2_verify.py` §1 checks **(2.3)** for all 24 modes $\ell = 1,\dots,4$ and computes exact symbolic matrix ranks:
- single boundary $\Sigma_R$ (27 modes: $\Lambda, T_R$, plus 25 harmonics $\ell=0..4$): $\operatorname{rank}(\Omega_\Lambda^{\mathrm{ext}}) = 2$, nullity $= 25$;
- two-boundary excised $\Sigma_{r_0}$ (52 modes): $\operatorname{rank}(\Omega_\Lambda^{\mathrm{ext}}) = 2$, nullity $= 50$;
- gluing $\Sigma_R\cup_{\mathcal{B}}\Sigma_L$: pulling back $\Omega_R^{\mathrm{ext}} + \Omega_L^{\mathrm{ext}}$ to $\Lambda_R = \Lambda_L$ yields $\operatorname{rank} = 2$ with $\widetilde{T}_R - \widetilde{T}_L$ in the kernel.

Claim (3) follows immediately from **(2.2)** because $\delta_V\Lambda = 0 \implies \Omega_\Lambda^{\mathrm{ext}}(\delta, V) = \delta p_T \cdot \delta_V \widetilde{T}_R$, which is always a scalar multiple of the single 1-form $\delta p_T$ regardless of bulk extension choices (strengthening T1 Theorem 4's extension-dependent linear monopole selection rule). $\blacksquare$

**Remark on Euclidean $S^4$ and ERRATA E-26 `[DERIVED HERE]`:** On closed Euclidean $S^4$, `T2_verify.py` §1 verifies $\int_{S^4}\boldsymbol{\epsilon} = \frac{8\pi^2}{3}\ell^4 = \frac{24\pi^2}{\Lambda^2} \neq 0$, whereas $\int_{S^4} dA_3 = 0$ for any smooth global 3-form. Gluing two hemispheres $S^4 = D^4_+ \cup_{S^3} D^4_-$ therefore requires a closed, **non-exact** transition 3-form $A_3^+ - A_3^- = \omega_3$ on the equator $S^3$ with $[\omega_3] \in H^3(S^3, \mathbb{R}) \cong \mathbb{R}$ and $\int_{S^3}\omega_3 = \mathrm{Vol}(S^4)$ (a nontrivial 2-gerbe), *not* an exact 2-form edge mode $d\alpha_2$ (which satisfies $\int_{S^3} d\alpha_2 = 0$). On-shell of $dA_3 = \boldsymbol{\epsilon}$ on each hemisphere, the bulk HT term $\int \frac{\Lambda}{8\pi G}(dA_3 - \boldsymbol{\epsilon})$ vanishes identically, confirming that no Legendre cancellation in $I_E$ arises automatically from 2-form corner modes on $S^4$.

### 2.2 Theorem A2 (4D Mixed Boundary Conditions on a Timelike Worldtube $\Gamma_3 \cong \mathbb{R}_t\times S^2_{r_0}$) **[DERIVED HERE]**

Could a **dynamical boundary action** on a timelike stretched horizon or excised worldtube $\Gamma_3 \cong \mathbb{R}_t\times S^2_{r_0}$ ($ds_{\Gamma_3}^2 = -N_0^2 dt^2 + r_0^2 d\Omega_2^2$, $\sqrt{-\gamma} = N_0 r_0^2\sin\theta$) supply richer edge modes—as Etkin & Rassouli (`2601.07911v1` §2.1, Eqs. (2.23)–(2.26) **[ESTABLISHED]**) do in 2D AdS$_2$ HT gravity, or Fuentealba & Troncoso (`2309.15923v2` §§2–3, Eqs. 4–16 **[ESTABLISHED]**) do for $(p+1)$-form BF theories with $p \ge 0$?

Form the exact 4D analogue of Etkin–Rassouli's mixed boundary action (`2601.07911v1` Eq. (2.26)):
$$S_{\mathrm{bdy}}^{\mathrm{mixed}} = -\frac{1}{8\pi G}\int_{\Gamma_3} \Lambda\,\iota^* A_3 + \frac{\kappa_b}{2}\int_{\Gamma_3} \Lambda^2\,\boldsymbol{\epsilon}_{\Gamma_3} + c_0\int_{\Gamma_3}\Lambda\,\boldsymbol{\epsilon}_{\Gamma_3}, \tag{2.4}$$
where $\iota^* A_3 = A_{t\theta\phi}\,dt\wedge d\theta\wedge d\phi$ is a top 3-form on $\Gamma_3$. Varying $S_{\mathrm{HT}} + S_{\mathrm{bdy}}^{\mathrm{mixed}}$ on-shell cancels $\int_{\Gamma_3}\frac{\Lambda}{8\pi G}\delta A_3$ and enforces the mixed boundary condition $*_{\Gamma_3} A_3|_{\Gamma_3} = 8\pi G(\kappa_b\Lambda + c_0)$.

**Statement.** *Writing $A_3|_{\Gamma_3} = A_3^{(0)}|_{\Gamma_3} + d_{\Gamma_3}\alpha_2$ (absorbing $c_0$ into $A_3^{(0)}$) and eliminating $\Lambda$ via the mixed boundary condition yields a $(2+1)$-d **topological 2-form gauge theory** on $\Gamma_3$ with field strength $F_3 = d_{\Gamma_3}\alpha_2$, whose exact Dirac–Bergmann Hamiltonian reduction has:*
1. ***Zero local propagating degrees of freedom** (secondary Gauss constraints $\partial_\theta\pi^{\theta\phi} \approx 0$, $\partial_\phi\pi^{\theta\phi} \approx 0$ enforce $\pi^{\theta\phi} = \pi_0(t)$ constant on $S^2$ and generate 1-form gauge shifts $\delta\alpha_2 = d_{S^2}\lambda_1$ killing all $\ell \ge 1$ modes);*
2. ***Strictly 2-dimensional reduced phase space** $(q_0, \pi_0)$ with $q_0(t) = \int_{S^2}\alpha_{\theta\phi}\,d\theta\,d\phi = \sqrt{4\pi}\,a_{00}(t)$ and reduced Hamiltonian*
   $$H_{\mathrm{red}} = 2\pi\,(8\pi G)^2\kappa_b N_0 r_0^2\,\pi_0^2 = 128\pi^3 G^2 \kappa_b N_0 r_0^2\,\pi_0^2; \tag{2.5}$$
3. ***Vanishing worldline limit:** $\lim_{r_0\to 0} H_{\mathrm{red}} = 0$ at fixed $\kappa_b$, so obtaining a finite $(0+1)$-d worldline clock action by shrinking $\Gamma_{r_0} \to 0$ requires an extrinsic singular tuning $\kappa_b \propto r_0^{-2} \to \infty$.*

**Proof.** Explicitly verified symbolically in `T2_verify.py` §2: solving $\partial_\Lambda L_{\mathrm{bdy}} = 0$ gives $\Lambda = \frac{F_{t\theta\phi}}{8\pi G \kappa_b \sqrt{-\gamma}}$ (at $c_0 = 0$) and $L_{\mathrm{eff}} = -\frac{F_{t\theta\phi}^2}{2\kappa_{\mathrm{eff}}\sqrt{-\gamma}}$ with $\kappa_{\mathrm{eff}} = (8\pi G)^2\kappa_b$ (positive kinetic sign $L_{2\text{-form}} = +\frac{F_{t\theta\phi}^2}{2\kappa_{\mathrm{eff}}\sqrt{-\gamma}}$ in Lorentzian signature with $F_{t\theta\phi} = \dot\alpha_{\theta\phi} - \partial_\theta\alpha_{t\phi} + \partial_\phi\alpha_{t\theta}$). Canonical momenta are $\pi^{\theta\phi} = \frac{F_{t\theta\phi}}{\kappa_{\mathrm{eff}}\sqrt{-\gamma}}$ and primary constraints $\pi^{t\theta} \approx 0$, $\pi^{t\phi} \approx 0$. Legendre transformation gives the Hamiltonian density
$$\mathcal{H} = \frac{1}{2}\kappa_{\mathrm{eff}} N_0 r_0^2\sin\theta\,(\pi^{\theta\phi})^2 + \pi^{\theta\phi}(\partial_\theta\alpha_{t\phi} - \partial_\phi\alpha_{t\theta}),$$
whose integration by parts on closed $S^2$ yields $-a_{t\phi}\partial_\theta\pi^{\theta\phi} + a_{t\theta}\partial_\phi\pi^{\theta\phi}$, enforcing $\partial_\theta\pi^{\theta\phi} = \partial_\phi\pi^{\theta\phi} = 0 \implies \pi^{\theta\phi} = \pi_0(t)$. Expanding $\dot\alpha_{\theta\phi}$ in spherical harmonics through $\ell = 2$ confirms that all $\ell \ge 1$ modes drop identically from $\int_{S^2}\pi_0\dot\alpha_{\theta\phi}\,d\theta\,d\phi = 2\sqrt{\pi}\,\pi_0\dot a_{00}$, leaving **(2.5)** with $\lim_{r_0\to 0} H_{\mathrm{red}} = 0$. $\blacksquare$

**Structural contrast with 2D HT JT (`2601.07911v1`), BF electrodynamics (`2309.15923v2`), and 4D metric edge modes (`2601.07910v1`, `2601.07915v1`, `2610.28719v1`):**
- In $D$ spacetime dimensions, HT gravity is a $p = -1$ abelian BF coupling ($B_0 = \Lambda$, $C_{D-1} = A_{D-1}$), outside Fuentealba & Troncoso's $p \ge 0$ electrodynamics (`2309.15923v2` §2–3 **[ESTABLISHED]**). On a $(D-1)$-dimensional boundary $\Gamma_{D-1} = \mathbb{R}\times S^{D-2}$, a $(D-2)$-form gauge field $\alpha_{D-2}$ always has a top-form field strength $F_{D-1} = d_\Gamma\alpha_{D-2}$ and therefore **zero local degrees of freedom** (only the $\ell = 0$ mode).
- In $D = 2$ (Etkin & Rassouli `2601.07911v1` §§2, 4 **[ESTABLISHED]**), $S^{D-2} = S^0$ has no $\ell \ge 1$ angular harmonics and $\mathfrak{so}(1,2)$ has a 2D boost coadjoint orbit (T1 §3), so that rank-2 boundary particle on $U(1)/\mathbb{R}$ is sufficient.
- In $D = 4$, Einstein–Hilbert metric corner edge modes (`2601.07910v1` §2, `2601.07915v1` §§5–7, `2610.28719v1` §§2–3 **[ESTABLISHED]**) have a **local** area-density conjugate $\frac{1}{4G}\sqrt{q(\Omega)}$ carrying all $\ell \ge 0$ harmonics (and even then yield **Type $\mathrm{II}_\infty$** in `2601.07915v1` §7 without a positive-energy observer). The 4D HT 3-form corner sector carries only $\ell = 0$.

### 2.3 Route (a) Scorecard

- **Symplectic structure:** $\Omega_\Lambda^{\mathrm{ext}} = dp_T \wedge d\widetilde{T}_R$ (exact rank 2; $\ell = 0$ only; all $\ell \ge 1$ modes in kernel) **[DERIVED HERE]**.
- **What plays the clock and what plays $\Lambda$:** $p_T = \frac{\Lambda}{8\pi G}$ is the spatially constant cosmological constant; the dressed monopole flux $\widetilde{T}_R = \int_{\Sigma_R} A_3 - \int_{\partial\Sigma_R}\alpha_2$ (or $q_0(t) = \int_{S^2}\alpha_2$ on $\Gamma_3$) plays the clock variable.
- **Boundedness below of the clock Hamiltonian:**
  - *Pure HT subregion without extrinsic boundary defect:* The single-patch extended first law (`1812.01596v3` Eq. 5.2 **[ESTABLISHED]**) fixes the sign $\delta H_{\mathrm{HT},R} = +\frac{V_\xi}{8\pi G}\delta\Lambda$, integrating to $Q(\Lambda) = Q_* - \frac{\sqrt{3}}{G\sqrt{\Lambda}} \in (-\infty, Q_*)$ for $\Lambda > 0$. This is **bounded above and unbounded below** ($\lim_{\Lambda\to 0^+} Q(\Lambda) = -\infty$), and its CLPW Takesaki trace $\int_{-\infty}^{Q_*}\beta_0 e^{-\beta_0 q}\,dq = +\infty$ **diverges** (`T2_verify.py` §2 **[DERIVED HERE]**). Lower-boundedness requires an ad-hoc external IR floor $\Lambda \ge \Lambda_{\min} > 0$.
  - *With extrinsic mixed boundary term **(2.4)** ($\kappa_b > 0$):* $H_{\mathrm{red}} \propto \kappa_b r_0^2 \pi_0^2 \ge 0$ is bounded below, but it is an extrinsic boundary defect on a fixed finite-radius worldtube (vanishing as $r_0 \to 0$) rather than the bulk static-patch boost generator, and still has rank 2 ($\ell = 0$ only).
- **Plausible algebra type `[CONJECTURE]`:**
  - *Glued two-sided spacetime ($\Lambda_R = \Lambda_L$):* Reverts to T1's global pair; trivial bulk fixed point $\mathbb{C}\mathbf{1}\bar\otimes\mathcal{A}_{\mathrm{HT}}$ under T1's spectator hypothesis **(A4)**.
  - *One-sided subregion ($\Sigma_R$, static boost $\xi_{\mathrm{static}}$ only, assuming an auxiliary full-line coupling as in T1 §4):* **Type $\mathrm{II}_\infty$** at best on $\Lambda > 0$ (divergent trace on $(-\infty, Q_*]$); a **Type $\mathrm{II}_1$** corner requires imposing an external IR floor $\Lambda_{\min} > 0$ by hand AND still fails the full $\mathrm{SO}_0(1,4)$ ($\dim \ge 6$) and $\ell \ge 1$ horizon-supertranslation/recoil obstructions (`2511.00622v3`, `2601.07910v1`).

---

## 3. Route (b): Charged $(2+1)$-d Membranes in $\mathrm{dS}_4$ (Brown–Teitelboim / Kaloper `2305.02349`)

### 3.1 Action, Jump Condition, and Theorem B1 (Symplectic Splitting at Fixed Charge)

Now relax bulk $d\Lambda = 0$ by introducing a dynamical charged $(2+1)$-d membrane $\mathcal{W}$ of tension $\mathcal{T} > 0$ and 3-form charge $q$ separating interior $\mathcal{M}_-$ and exterior $\mathcal{M}_+$ (Brown & Teitelboim 1987, DOI `10.1016/0370-2693(87)91190-7`; 1988, DOI `10.1016/0550-3213(88)90559-7`; Kaloper `2305.02349v2` §4, Eqs. 28–29 **[ESTABLISHED]**). In our T1 normalization ($M_{\mathrm{Pl}}^2 = (8\pi G)^{-1}$, time-first orientation $dt\wedge dr\wedge d\theta\wedge d\phi$ on $\mathcal{M}$ and $dt\wedge d\theta\wedge d\phi$ on $\mathcal{W}$, unit outward normal $n^\mu$ from $\mathcal{M}_-$ to $\mathcal{M}_+$), the action for linear HT gravity coupled to one membrane is
$$S = \int_{\mathcal{M}\setminus\mathcal{W}}\left[\frac{1}{16\pi G}(R - 2\Lambda)\,\boldsymbol{\epsilon} + \frac{1}{8\pi G}\,\Lambda\,dA_3\right] - \frac{1}{8\pi G}\int_{\mathcal{W}} d^3\xi\sqrt{-\gamma}\,[K] - \mathcal{T}\int_{\mathcal{W}} d^3\xi\sqrt{-\gamma} - q\int_{\mathcal{W}}\iota^* A_3, \tag{3.1}$$
where $[K] = K_+ - K_-$ and $\gamma_{ab} = g_{\mu\nu}\partial_a X^\mu\partial_b X^\nu$. (Matching Kaloper `2305.02349v2` Eqs. 28, 34 gives $q = \frac{M_{\mathrm{Pl}}^4\mathcal{Q}_{\mathcal{A}}}{2}$ and $\Lambda_{\mathrm{here}} = \Lambda_{\mathrm{Kaloper}}/M_{\mathrm{Pl}}^2$.)

Varying **(3.1)** with respect to $A_3$: because the induced boundary orientation on $\partial\mathcal{M}_- = -\mathcal{W}$ has $\iota_{\partial_r}(dt\wedge dr\wedge d\theta\wedge d\phi) = -dt\wedge d\theta\wedge d\phi$, Stokes' theorem yields
$$d\Lambda = 0 \quad \text{on }\mathcal{M}_\pm, \qquad \Lambda_+ - \Lambda_- = 8\pi G q \quad \text{across }\mathcal{W}. \tag{3.2}$$
Thus $q > 0$ lowers the cosmological constant inside the bubble ($\Lambda_- < \Lambda_+$).

#### Theorem B1 (Exact Symplectic Splitting at Fixed Charge $q$) **[DERIVED HERE]**

*On a fixed Cauchy slice $\Sigma_t = \Sigma_- \cup_{\mathcal{S}_t} \Sigma_+$ intersected by a smooth closed membrane $\mathcal{S}_t = \mathcal{W}\cap\Sigma_t$ given by $r = R(t,\theta,\phi)$, with fixed quantized membrane charge $q$ ($\delta q = 0 \implies \delta\Lambda_+ = \delta\Lambda_- \equiv \delta\Lambda$), the combined HT + membrane-charge presymplectic 2-form splits identically:*
$$\Omega_{\Lambda + q + \mathrm{NG}} = \frac{1}{8\pi G}\,d\Lambda \wedge dT_{\mathrm{glob}} + \int_{\mathcal{S}_t} d^2\sigma\,\delta\Pi_i^{\mathrm{NG}}\wedge\delta X^i, \qquad T_{\mathrm{glob}} \equiv \int_{\Sigma_t} A_3. \tag{3.3}$$
*Every gauge-variant $\delta A_3 \wedge \delta R$ cross-term and every $\delta R \wedge \delta R$ term cancels pointwise identically on $S^2$.*

**Proof.** On $\Sigma_t$, write $A_3|_{\Sigma_t} = f(r,\theta,\phi)\sin\theta\,dr\wedge d\theta\wedge d\phi$. Pulling back to $\mathcal{W}$ ($r = R(t,\theta,\phi)$) gives $\iota^* A_3 = (A_{t\theta\phi} + \dot{R}\,f(R,\theta,\phi)\sin\theta)\,dt\wedge d\theta\wedge d\phi$, so the charge coupling $-q\int_{\mathcal{W}}\iota^* A_3$ shifts the radial canonical momentum by $\pi_R^{(q)} = -q\,f(R,\theta,\phi)\sin\theta$. The total HT + charge presymplectic potential is therefore
$$\Theta_{\Lambda+q}(\delta) = \frac{\Lambda_-}{8\pi G}\int_{\Sigma_-}\delta A_3 + \frac{\Lambda_+}{8\pi G}\int_{\Sigma_+}\delta A_3 - q\int_{S^2} f(R,\theta,\phi)\sin\theta\,\delta R\,d\theta\,d\phi.$$
Taking the exterior variation $\Omega_{\Lambda+q}(\delta_1,\delta_2) = \delta_1\Theta_{\Lambda+q}(\delta_2) - \delta_2\Theta_{\Lambda+q}(\delta_1)$: (i) the moving-boundary Leibniz terms at $r = R(\theta,\phi)$ yield $\frac{\Lambda_- - \Lambda_+}{8\pi G}(\delta_1 R\,\delta_2 f - \delta_2 R\,\delta_1 f)\sin\theta = -q(\delta_1 R\,\delta_2 f - \delta_2 R\,\delta_1 f)\sin\theta$; (ii) the $-q f(R)\delta R$ variation yields $+q(\delta_1 R\,\delta_2 f - \delta_2 R\,\delta_1 f)\sin\theta$ plus $-q\,\partial_r f\,(\delta_1 R\,\delta_2 R - \delta_2 R\,\delta_1 R) = 0$; and (iii) $\delta\Lambda_+ = \delta\Lambda_- = \delta\Lambda$ combines $\int_{\Sigma_-} + \int_{\Sigma_+}$ into $\int_{\Sigma_t}\delta A_3 = \delta T_{\mathrm{glob}}$. `T2_verify.py` §3 verifies this pointwise cancellation symbolically to exact zero residual on an explicit non-constant 3-form $f(r,\theta,\phi)$ and an explicit non-spherical ($\ell = 0,1,2$) deformed membrane $R(\theta,\phi)$. $\blacksquare$

**Consequence:** In any fixed-$N$ membrane sector, the continuous HT zero mode $(p_T, T_{\mathrm{glob}})$ **decouples symplectically** from the membrane's dynamical embedding modes $(X^i, \Pi_i^{\mathrm{NG}})$. Any nontrivial clock or $\ell \ge 1$ multipole dynamics carried by a single membrane belongs to its **mechanical Nambu–Goto sector**, not to the continuous HT mode.

---

### 3.2 Exact Israel Junction Dynamics and Theorem B2 (No Stable Static Spherical Membrane)

Consider a spherical charged membrane $r = R(\tau)$ ($\tau$ = proper time on $\mathcal{W}$) separating a regular $\mathrm{dS}_4$ interior ($f_-(r) = 1 - H_-^2 r^2$, $M_- = 0$) from a Schwarzschild–de Sitter exterior ($f_+(r) = 1 - \frac{2GM_+}{r} - H_+^2 r^2$, $M_+ \ge 0$), with $\Delta H^2 \equiv H_+^2 - H_-^2 = \frac{8\pi G q}{3}$ and $\sigma \equiv 4\pi G\mathcal{T} > 0$. The Israel junction condition (Israel 1966, DOI `10.1007/BF02710419`; Blau–Guendelman–Guth 1987, DOI `10.1103/PhysRevD.35.1747`; Kaloper `2305.02349v2` Eqs. 34–35 **[ESTABLISHED]**) reads
$$\beta_- - \beta_+ = \sigma R, \qquad \beta_\pm \equiv \zeta_\pm\sqrt{f_\pm(R) + \dot{R}^2}, \qquad \zeta_\pm \in \{+1,-1\}. \tag{3.4}$$
Using $\beta_-^2 - \beta_+^2 = f_- - f_+ = \frac{2GM_+}{R} + \Delta H^2 R^2$ gives the exact algebraic solution
$$\beta_- = \frac{A}{R^2} + B R, \qquad \beta_+ = \frac{A}{R^2} + (B - \sigma)R, \qquad A \equiv \frac{G M_+}{\sigma} \ge 0, \qquad B \equiv \frac{1}{2}\!\left(\sigma + \frac{\Delta H^2}{\sigma}\right) \in \mathbb{R}. \tag{3.5}$$
Squaring $\beta_-$ yields the exact radial equation of motion and exterior mass formula **[DERIVED HERE]** (`T2_verify.py` §4):
$$\dot{R}^2 + V_{\mathrm{eff}}(R) = 0, \qquad V_{\mathrm{eff}}(R) \equiv 1 - H_-^2 R^2 - \left(\frac{A}{R^2} + B R\right)^2, \tag{3.6}$$
$$M_+(R,\dot{R}) = 4\pi\mathcal{T} R^2\,\zeta_-\sqrt{1 - H_-^2 R^2 + \dot{R}^2} - \frac{4\pi q}{3} R^3 - 8\pi^2 G\mathcal{T}^2 R^3. \tag{3.7}$$

- **Vacuum bubble ($M_+ = 0$, $A = 0$):** Equation **(3.6)** reduces to $\dot{R}^2 + 1 = H_{\mathrm{eff}}^2 R^2$, with unique solution
  $$R(\tau) = R_0\cosh(H_{\mathrm{eff}}\tau), \qquad R_0 = H_{\mathrm{eff}}^{-1}, \qquad H_{\mathrm{eff}}^2 \equiv H_-^2 + \frac{1}{4}\!\left(\sigma + \frac{\Delta H^2}{\sigma}\right)^2 = H_+^2 + \frac{1}{4}\!\left(\sigma - \frac{\Delta H^2}{\sigma}\right)^2, \tag{3.8}$$
  matching Kaloper `2305.02349v2` Eq. (42) **[ESTABLISHED]** and approaching $H_{\mathrm{eff}}^2 \to H_0^2 + \frac{q^2}{9\mathcal{T}^2}$ in the $G\to 0$ probe limit (`T2_verify.py` §4). The membrane worldvolume is exact $\mathrm{dS}_3$ of radius $R_0 < \min(\ell_-,\ell_+)$; it starts at throat radius $R_0$ and crosses the static-patch cosmological horizon in finite proper time $\tau_* = R_0\operatorname{arccosh}(\ell_+/R_0)$. Because $\Lambda_+ \neq \Lambda_-$, this backreacting background breaks global $\mathrm{SO}_0(1,4)$ down to the 6-dimensional intrinsic isometry group $\mathrm{SO}_0(1,3)$ of the $\mathrm{dS}_3$ wall.

#### Theorem B2 (No Stable Static Spherical Membrane with Regular Interior) **[DERIVED HERE]**

*For every $\mathcal{T} > 0$, $H_-^2 \ge 0$, $M_- = 0$, $M_+ \ge 0$, and **any** charge $q \in \mathbb{R}$ (positive, zero, or negative), every critical point $R_* > 0$ of $V_{\mathrm{eff}}(R)$ in **(3.6)** satisfies $V_{\mathrm{eff}}''(R_*) < 0$ strictly. Consequently, no stable static spherical charged membrane with a regular de Sitter interior exists.*

**Proof.** Set $g(R) \equiv A/R^2 + B R$ with $A \ge 0$. Direct differentiation (`T2_verify.py` §4) gives
$$V_{\mathrm{eff}}'(R) = -2 H_-^2 R - 2 g(R)g'(R), \qquad V_{\mathrm{eff}}''(R) = -2 H_-^2 - 2\big(g'(R)\big)^2 - 2 g(R)g''(R), \qquad g''(R) = \frac{6A}{R^4} \ge 0.$$
- *Case 1 ($B \ge 0$):* $g(R) \ge 0$ and $g''(R) \ge 0$ for all $R > 0$, while $H_-^2$ and $g'(R)^2$ cannot both vanish unless $A = B = H_- = 0$ (excluded by $\sigma > 0$ when $B \ge 0$ and $H_- > 0$; at $A=0$, $V_{\mathrm{eff}}'' = -2(H_-^2+B^2) < 0$). Hence $V_{\mathrm{eff}}''(R) < 0$ everywhere.
- *Case 2 ($B < 0$):* $g'(R) = -2A/R^3 + B < 0$ strictly for all $R > 0$. At any critical point $V_{\mathrm{eff}}'(R_*) = 0$, we must have $g(R_*) = -H_-^2 R_*/g'(R_*) \ge 0$. Since $g''(R_*) \ge 0$ and $(g'(R_*))^2 > 0$, it follows again that $V_{\mathrm{eff}}''(R_*) = -2 H_-^2 - 2(g'(R_*))^2 - 2 g(R_*)g''(R_*) < 0$ strictly.

`T2_verify.py` §4 confirms this symbolically and across 63 numerical critical points spanning both signs of $B$ ($\max V_{\mathrm{eff}}''(R_*) = -0.1200 < 0$). $\blacksquare$

*(Scope note: This excludes regular-interior spherical thin-wall bubbles. Pre-existing interior black holes $M_- > 0$ are outside vacuum $\mathrm{dS}_4$; a coarse numerical scan in our scratch check also found no stable equilibrium for $M_- > 0$.)*

**Horizon entropy $O(G)$ interpolation `[DERIVED HERE]`:** While a localized sub-horizon bubble ($R < \ell_+$) remains inside $P_R$, the exterior geometry is $\mathrm{SdS}_4(\Lambda_+, M_+)$ and its cosmological horizon entropy expands as $S_{\mathrm{SdS}}(M_+) = \frac{\pi\ell_+^2}{G} - 2\pi\ell_+ M_+ - 2\pi G M_+^2 + O(G^2)$. Once a membrane expands out through the horizon, the patch transitions to pure $\mathrm{dS}_4(\Lambda_-)$ with $\Delta\Lambda = 8\pi G q$ ($m_{\mathrm{eff}} = q V_{\xi,+}$), shifting the entropy to $S_{\mathrm{GH}} = \frac{\pi\ell_+^2}{G} \pm 2\pi\ell_+ m_{\mathrm{eff}} + 4\pi G m_{\mathrm{eff}}^2 + O(G^2)$ (differing from SdS by $+6\pi G m_{\mathrm{eff}}^2$, vs. $+3\pi G m^2$ at fixed nonlinear Killing energy $\Delta Q = m$; both verified symbolically in `T2_verify.py` §4). Thus a charged membrane behaves as a localized SdS matter shell while inside the patch and produces a discrete $\Lambda$-shift only after leaving the patch.

---

### 3.3 Probe-Limit $\mathfrak{so}(1,4)$ Algebra, Tachyonic Spectrum, and Static-Patch Hamiltonian

To test T1 Theorems 2A, 2B, and 4 directly where the full $\mathrm{SO}_0(1,4)$ isometry group is unbroken by the background, take the probe limit $G \to 0$ at fixed $(q, \mathcal{T}, \ell)$ ($\Delta\Lambda = 8\pi G q \to 0$, fixed background $\mathrm{dS}_4(\Lambda_0)$ with $dA_3^{(0)} = \boldsymbol{\epsilon}^{(0)}$):
$$S_{\mathrm{mem}}[X] = -\mathcal{T}\int_{\mathcal{W}} d^3\xi\sqrt{-\gamma} - q\int_{\mathcal{W}}\iota^* A_3^{(0)}. \tag{3.9}$$
In ambient $\mathbb{R}^{1,4}$ ($-(X^0)^2 + \sum_{i=1}^4(X^i)^2 = \ell^2$), the $O(1,3)$-symmetric $\mathrm{dS}_3$ background membrane sits on the hyperplane $X^1 = \ell\cos\chi_0$ of radius $R_0 = \ell\sin\chi_0$, parametrized in time-first coordinates $(\eta, u, \theta, \phi)$ ($u = \chi_0$ on $\mathcal{W}$) by $X^0 = \ell\sin u\sinh\eta$, $X^1 = \ell\cos u$, $\vec{X}_\perp = \ell\sin u\cosh\eta\,\vec{n}(\theta,\phi)$, with background EOM
$$q = \frac{3\mathcal{T}}{\ell}\cot\chi_0 \iff H_{\mathrm{eff}}^2 \equiv \frac{1}{R_0^2} = \frac{1}{\ell^2} + \frac{q^2}{9\mathcal{T}^2}. \tag{3.10}$$

#### Theorem B3 (Exact Probe $\mathfrak{so}(1,4)$ Charge Algebra and Phase-Space Dimensions) **[DERIVED HERE]**

1. *Under $\xi \in \mathfrak{so}(1,4)$, the gauge-dependent piece $\iota_\xi A_3^{(0)}$ cancels between $\boldsymbol{\Theta}_q(\delta_\xi) = -q\,\iota^*(\iota_\xi A_3^{(0)})$ and the Noether boundary term $\mathbf{B}_\xi = -q\,\iota^*(\boldsymbol{\omega}_\xi + \iota_\xi A_3^{(0)})$, yielding the 10 manifestly 2-form gauge-invariant Noether charges*
   $$Q_\xi = \int_{\mathcal{S}_t}\Big(\boldsymbol{\Theta}_{\mathrm{NG}}(\delta_\xi) + q\,\iota^*\boldsymbol{\omega}_\xi\Big). \tag{3.11}$$
2. *Across all $10\times 10 = 100$ pairs ($600$ components) of $\mathfrak{so}(1,4)$ Killing vectors, the Komar 2-forms obey exact equivariance $\mathcal{L}_{\xi_A}\boldsymbol{\omega}_{\xi_B} = \boldsymbol{\omega}_{[\xi_A,\xi_B]}$ (`T2_verify.py` §5), and the canonical Nambu–Goto momenta obey $\{Q_{\xi_A}^{\mathrm{NG}}, Q_{\xi_B}^{\mathrm{NG}}\} = -Q_{[\xi_A,\xi_B]}^{\mathrm{NG}}$ (45 pairs verified), giving the exact $\mathfrak{so}(1,4)$ Poisson algebra $\{Q_\xi, Q_\eta\} = -Q_{[\xi,\eta]}$ with zero central extension.*
3. *On the background $\mathrm{dS}_3$ membrane **(3.10)**, the time-dependent Nambu–Goto boost charge $Q_{B_1}^{\mathrm{NG}} = -4\pi\mathcal{T}\ell^3\sin^2\chi_0\cos\chi_0\cosh^3\eta$ cancels $+q\int_{S^2(\eta)}\boldsymbol{\omega}_{B_1}$ identically, leaving $Q_\xi^{(0)} = 0$ for all $\xi \in \mathfrak{so}(1,4)$.*
4. *Truncating normal deformations to spherical harmonics $\ell \le L_{\max}$ yields phase-space dimension $\dim = 2(L_{\max}+1)^2$:*
   - *Rigid spherical ($L_{\max} = 0$): $\dim = 2 < 6$ (still obstructed by T1 Thm 2A and lacks $\ell \ge 1$).*
   - *Dipole-deformable ($L_{\max} = 1$): $\dim = 8 \ge 6$ (contains the 4 Goldstone modes of $\mathrm{SO}_0(1,4)/\mathrm{SO}_0(1,3)$ and their 4 conjugates; linear charges commute in the $\mathfrak{iso}(1,3)$ contraction).*
   - *Full deformable membrane ($L_{\max} = \infty$): $\dim = \infty$, carrying all $\ell \ge 0$ multipoles and 6D/8D $\mathrm{SO}_0(1,4)$ coadjoint orbits.*

#### Theorem B4 (Universal Tachyonic $\mathrm{dS}_3$ Spectrum vs. Single-Membrane Static-Patch Energy Bound) **[DERIVED HERE]**

1. *Expanding **(3.9)** to second order in normal displacements $z = \phi(\eta,\theta,\phi)$ around the charged $\mathrm{dS}_3$ membrane **(3.10)** (`T2_verify.py` §6; cf. Garriga & Vilenkin 1991, DOI `10.1103/PhysRevD.44.1007`, and 1992, DOI `10.1103/PhysRevD.45.3469` **[ESTABLISHED]**) gives the exact quadratic action*
   $$S_{\mathrm{mem}}^{(2)}[\phi] = \frac{\mathcal{T}}{2}\int_{\mathrm{dS}_3} d^3\xi\sqrt{-\gamma^{(0)}}\left[-\gamma^{(0)ab}\partial_a\phi\,\partial_b\phi + 3 H_{\mathrm{eff}}^2\,\phi^2\right] \implies m_{\mathrm{eff}}^2 = -3 H_{\mathrm{eff}}^2 < 0, \tag{3.12}$$
   *The thin-wall mass $m_{\mathrm{eff}}^2 = -3 H_{\mathrm{eff}}^2$ is **[ESTABLISHED]** in Garriga & Vilenkin's covariant normal-displacement theory and reproduced here for the fixed-background 3-form coupling. It depends on $(q,\mathcal{T})$ through $H_{\mathrm{eff}}^2$. Decomposing $\phi(\eta,\Omega) = \sum_{\ell m}\phi_{\ell m}(\eta)Y_{\ell m}(\Omega)$ gives*
   $$\ddot\phi_{\ell m} + 2\tanh\eta\,\dot\phi_{\ell m} + \left(\frac{\ell(\ell+1)}{\cosh^2\eta} - 3\right)\phi_{\ell m} = 0. \tag{3.13}$$
   *The exact mode pairs and constant Wronskians $W_\ell \equiv \cosh^2\eta\,(\phi_\ell\dot{\tilde\phi}_\ell - \dot\phi_\ell\tilde\phi_\ell)$ verified in `T2_verify.py` §6 are:*
   - *$\ell = 0$ (broken boost $B_1$): $\phi_0^{\mathrm{gold}} = \sinh\eta$, $\tilde\phi_0 = 2\cosh\eta - \operatorname{sech}\eta$ ($W_0 = -1$); throat frequency $\omega_0^2(0) = -3 < 0$ (tachyonic).*
   - *$\ell = 1$ (broken rotations $R_{1i}$): $\phi_1^{\mathrm{gold}} = \cosh\eta$, $\tilde\phi_1 = \cosh\eta(\tanh\eta - \frac{1}{3}\tanh^3\eta)$ ($W_1 = +1$); throat frequency $\omega_1^2(0) = -1 < 0$ (tachyonic).*
   - *$\ell = 2$ (quadrupole): $\phi_2^{\mathrm{dec}} = \operatorname{sech}^3\eta$, $\tilde\phi_2 = \operatorname{sech}^3\eta\big(\frac{3}{8}\eta + \frac{1}{4}\sinh 2\eta + \frac{1}{32}\sinh 4\eta\big)$ ($W_2 = +1$); oscillatory at the throat ($\omega_2^2(0) = +3 > 0$), turning tachyonic for $\cosh\eta > \sqrt{2}$ with growing branch $\tilde\phi_2 \sim e^{+\eta}$. In general, every $\ell \ge 2$ becomes tachyonic for $\cosh\eta > \sqrt{\ell(\ell+1)/3}$.*
   *The linear broken Noether charges $Q_{B_1}^{(1)} \propto \cosh^2\eta(\cosh\eta\,\phi_0 - \sinh\eta\,\dot\phi_0)$ ($\ell = 0$) and $Q_{R_{1i}}^{(1)} \propto \cosh^2\eta(\sinh\eta\,\phi_{1i} - \cosh\eta\,\dot\phi_{1i})$ ($\ell = 1$) are exactly conserved on-shell (`T2_verify.py` §6).*

2. *Conversely, in static-patch coordinates $(t, r, \theta, \phi)$ ($f(r) = 1 - r^2/\ell^2$) with the smooth-at-$r=0$ background 3-form $A_3^{(0)} = -\frac{r^3}{3}\sin\theta\,dt\wedge d\theta\wedge d\phi$ ($dA_3^{(0)} = +\boldsymbol{\epsilon}^{(0)}$, Cartesian pullback $r^3\sin\theta\,d\theta\wedge d\phi = x^1 dx^2\wedge dx^3 + \text{cyc}$ verified in `T2_verify.py` §6), the exact static-patch Killing Hamiltonian of a **single** spherical membrane $r = R(t) \in [0,\ell]$ is*
   $$H_{\mathrm{static}}(R, P_R) = \sqrt{f(R)\Big[(4\pi\mathcal{T} R^2)^2 + f(R)\,P_R^2\Big]} - \frac{4\pi q}{3} R^3 \ge -\frac{4\pi q}{3}\ell^3 = -q V_\xi, \tag{3.14}$$
   *and the same lower bound $-q V_\xi$ holds for arbitrary non-spherical deformations $R(\theta,\phi) \in [0,\ell]$ (since the Nambu–Goto energy density is pointwise nonnegative and the interior Killing volume is bounded by $V_\xi$). Its static potential $U(R) \equiv H_{\mathrm{static}}(R,0) = 4\pi\mathcal{T} R^2\sqrt{1-R^2/\ell^2} - \frac{4\pi q}{3}R^3$ vanishes at the nucleation radius $R_0 = (\ell^{-2} + q^2/(9\mathcal{T}^2))^{-1/2}$, has a **unique unstable barrier maximum** $R_{\mathrm{peak}} \in (0, R_0)$ ($U''(R_{\mathrm{peak}}) < 0$), and has **no local minimum** in $(0,\ell)$, falling monotonically to $U(\ell) = -q V_\xi$ at the horizon.*

**Physical synthesis of Theorems B1–B4:** A single deformable charged membrane confined to a fixed-$\Lambda_+$ static patch **does** have an infinite-dimensional symplectic phase space, all $\ell \ge 0$ multipoles, and a lower-bounded static-patch Killing Hamiltonian $H_{\mathrm{static}} \ge -q V_\xi$. Yet it fails as a physically admissible unimodular observer clock for **two** decisive reasons:
1. By Theorem B1, the dynamical clock degree of freedom is the membrane's mechanical Nambu–Goto embedding $(X^i,\Pi_i^{\mathrm{NG}})$ at fixed $\Lambda_+$, **not** $\Lambda$ or the HT zero mode;
2. By Theorems B2 and B4, it has **no stable stationary equilibrium** inside the static patch (no bound-state worldline as required by CLPW `2206.10780v5` and KKFS `2601.07910v1` §5): subcritical membranes collapse to $r = 0$, while supercritical membranes accelerate outward across the horizon $r = \ell$ in finite proper time and undergo tachyonic $\mathrm{dS}_3$ shape growth ($m_{\mathrm{eff}}^2 = -3 H_{\mathrm{eff}}^2$).

---

### 3.4 Multi-Membrane Nucleation, Discrete $\Lambda$-Steps, and Discretuum Divergence

Now consider the dynamical Brown–Teitelboim / Kaloper (`2305.02349v2` §§5–6 **[ESTABLISHED]**) regime in which quantum membrane nucleation changes $\Lambda$ in discrete steps $\Lambda_+ \to \Lambda_- = \Lambda_+ - 8\pi G q$.

Using $\beta_- = \frac{1}{2}(\sigma + \frac{\Delta H^2}{\sigma})R_0$ and $\beta_+ = \frac{1}{2}(-\sigma + \frac{\Delta H^2}{\sigma})R_0$ from **(3.5)**, note that $\zeta_j(1 - H_j^2 R_0^2)^{3/2} = \beta_j^3$ identically for both branch signs $\zeta_j = \pm 1$. Evaluating Kaloper `2305.02349v2` Eq. (37) in closed form gives **[DERIVED HERE]** (`T2_verify.py` §7):
$$S_{\mathrm{bounce}}(\Lambda_+ \to \Lambda_-) = 2\pi^2 R_0^3\mathcal{T} + \frac{\pi}{2G}\left(\frac{1 - \beta_+^3}{H_+^2} - \frac{1 - \beta_-^3}{H_-^2}\right). \tag{3.15}$$
`T2_verify.py` §7 verifies symbolically from **(3.15)** three exact properties:
1. **Detailed balance of the shared classical saddle [ESTABLISHED]** ([Céspedes, de Alwis, Muia & Quevedo, Eqs. (1.1)–(1.4)](https://arxiv.org/abs/2307.13614v2)). Reversing the transition ($\Lambda_+ \leftrightarrow \Lambda_-$, normal reversed so $(\beta_+,\beta_-)\mapsto(-\beta_-,-\beta_+)$) yields
   $$S_{\mathrm{bounce}}(\Lambda_- \to \Lambda_+) - S_{\mathrm{bounce}}(\Lambda_+ \to \Lambda_-) = \frac{\pi}{G H_-^2} - \frac{\pi}{G H_+^2} = S_{\mathrm{GH}}(\Lambda_-) - S_{\mathrm{GH}}(\Lambda_+), \tag{3.16}$$
   so $\frac{\Gamma(\Lambda_-\to\Lambda_+)}{\Gamma(\Lambda_+\to\Lambda_-)} = \exp\big(S_{\mathrm{GH}}(\Lambda_+) - S_{\mathrm{GH}}(\Lambda_-)\big) < 1$ for $\Lambda_+ > \Lambda_- > 0$.
2. **Flat-space Coleman–De Luccia / Kaloper Eq. (38) limit** ($H_\pm \to 0, G \to 0$ at fixed $q,\mathcal{T}$): $S_{\mathrm{bounce}} \to \frac{27\pi^2\mathcal{T}^4}{2q^3}$.
3. **Small-$\Lambda_+$ Kaloper Eq. (44) pole** ($|Q_K| < 1$, $H_+ = h \to 0$ with $H_- = h\sqrt{1-\delta}$):
   $$S_{\mathrm{bounce}} = \frac{\pi}{G h^2} - \frac{1}{8\pi G^3\mathcal{T}^2} + O(h^2) = S_{\mathrm{GH}}(\Lambda_+) - \frac{64\pi^2 M_{\mathrm{Pl}}^6}{\mathcal{T}^2} + O(H_+^2), \tag{3.17}$$
   reproducing both the leading pole and the subleading constant of Kaloper `2305.02349v2` Eq. (44) identically.

**Why discrete $\Lambda$-nucleation cannot serve as a CLPW Type $\mathrm{II}_1$ observer clock:**
1. **Non-perturbative decoupling ($G \to 0$):** Because $S_{\mathrm{bounce}} = O(G^{-1})$ in **(3.17)** (or $O(G^0)$ in the flat-space limit with $O(G^{-1})$ gravitational action scaling when $\mathcal{T}, q$ scale gravitationally, and always non-perturbative in the $1/G$ semiclassical expansion), the tunneling amplitudes $e^{-S_{\mathrm{bounce}}/2}$ vanish to all orders in perturbative quantum gravity—the exact regime in which CLPW (`2206.10780v5`) construct the static-patch crossed product. Consequently, at perturbative order, the discrete flux levels $\Lambda_n$ form **classical superselection sectors** (center $\ell^\infty(\mathcal{L}_+)$) with pairwise distinct Gibbons–Hawking inverse temperatures $\beta_n = 2\pi\sqrt{3/\Lambda_n}$, directly triggering T1 Eq. (2.10)'s distinct-rate intertwiner obstruction (`T1_zero_mode_no_go.md` §2.3).
2. **No continuous clock conjugate:** Even if discrete flux number $n \in \mathbb{Z}$ is quantized on $\ell^2(\mathbb{Z})$ with membrane creation/annihilation shift unitaries $U_\pm |n\rangle = |n\pm 1\rangle$, its canonical conjugate is a compact phase $\theta \in S^1$, not an unbounded real-line clock time $p \in \mathbb{R}$ capable of generating continuous modular dressing $e^{ip H_{\mathrm{bulk}}}$ (the discrete-dual analogue of T1 Theorem 3's periodic wrapping).
3. **Unboundedness below and IR trace divergence:**
   - Across the full Brown–Teitelboim / Kaloper flux ladder $\Lambda_n = \Lambda_0 - n\,\Delta\Lambda$ ($n \in \mathbb{Z}$), $\Lambda_n$ is **unbounded below** and steps into $\Lambda_n < 0$ AdS$_4$ crunching terminal sinks (`2305.02349v2` §6 **[ESTABLISHED]**).
   - Even if $\Lambda < 0$ sinks are excised by hand, a single-species ladder has an arbitrary fine-tuned floor $\Lambda_{\min} > 0$ and discrete energy gaps, whereas Kaloper's generic **two-species incommensurate discretuum** $\Lambda_{n_1,n_2} = \Lambda_{\mathrm{QFT}} + n_1\Delta\Lambda_1 + n_2\Delta\Lambda_2$ ($\Delta\Lambda_2/\Delta\Lambda_1 \notin \mathbb{Q}$, `2305.02349v2` Eq. 47 **[ESTABLISHED]**) is dense in $(0,\infty)$ with $\inf \mathcal{L}_+ = 0^+$. Thus $Q(\Lambda_{n_1,n_2}) = Q_* - \frac{\sqrt{3}}{G\sqrt{\Lambda_{n_1,n_2}}}$ is **unbounded below** ($\inf Q = -\infty$) and the detailed-balance equilibrium weight **(3.16)** diverges: $\sum_{\Lambda_{n_1,n_2} > 0} e^{S_{\mathrm{GH}}(\Lambda_{n_1,n_2})} = +\infty$. `T2_verify.py` §7 illustrates this explicitly for $\omega = \sqrt{2}$ (at $N_{\max} = 1000$: $\min\Lambda = 5.77\times 10^{-4}$, $\min(Q - Q_*) = -72.12$, $\max S_{\mathrm{GH}} = 1.63\times 10^4$, diverging monotonically with $N_{\max}$).

### 3.5 Route (b) Scorecard

We report the two physically distinct regimes of Route (b) separately:

| Criterion | Route (b-I): Single dynamical membrane ($N = 1$, fixed $\Lambda_+$) | Route (b-II): Multi-membrane discrete $\Lambda$-nucleation (`2305.02349v2`) |
|---|---|---|
| **Symplectic structure** | $\Omega_{\Lambda+\mathrm{mem}} = dp_T\wedge dT_{\mathrm{glob}} + \int_{S^2} d^2\sigma\,\delta\Pi_i^{\mathrm{NG}}\wedge\delta X^i$ (HT zero mode decouples; membrane phase space $\dim = \infty$, or $2(L_{\max}+1)^2$ truncated) **[DERIVED HERE]**. | Piecewise-constant discrete flux ladder $\Lambda_n \in \mathcal{L}$; transitions $n\to n\pm 1$ are non-perturbative Euclidean instantons (quantum conjugate to $n\in\mathbb{Z}$ is compact $S^1$, not $\mathbb{R}$) **[ESTABLISHED]** / **[DERIVED HERE]**. |
| **Clock vs. $\Lambda$** | **Clock:** mechanical Nambu–Goto embedding $(X^i,\Pi_i^{\mathrm{NG}})$; **$\Lambda$:** fixed $\Lambda_+$ outside, $\Lambda_- = \Lambda_+ - 8\pi G q$ inside (continuous $\delta\Lambda$ decouples). | **$\Lambda$:** discrete flux label $\Lambda_n$; **no continuous real-line clock** conjugate to $\Lambda_n$ (only discrete nucleation jumps / compact phase). |
| **Clock Hamiltonian bounded below?** | **Yes for $H_{\mathrm{static}}$** inside $R\in[0,\ell]$ ($H_{\mathrm{static}} \ge -q V_\xi$), **but no stable static equilibrium** ($V_{\mathrm{eff}}''(R_*) < 0$ everywhere) and **tachyonic $\mathrm{dS}_3$ normal modes** ($m_{\mathrm{eff}}^2 = -3 H_{\mathrm{eff}}^2 < 0$) **[DERIVED HERE]**. | **No:** $\Lambda_n$ steps into $\Lambda < 0$ AdS sinks; even on $\mathcal{L}_+ = \{\Lambda > 0\}$, two-species incommensurate discretuum has $\inf Q = -\infty$ and $\sum e^{S_{\mathrm{GH}}} = \infty$ **[DERIVED HERE]**. |
| **Plausible algebra type `[CONJECTURE]`** | Cannot furnish a stationary CLPW Type $\mathrm{II}_1$ observer algebra without external stabilization (collapses to $r=0$ or exits horizon in finite proper time). | **Perturbative $G\to 0$:** direct sum over superselection sectors $\bigoplus_n \mathcal{A}_n$ with center $\ell^\infty(\mathcal{L}_+)$ (Type $\mathrm{III}_1$ without external observer; Type $\mathrm{II}_\infty$ under $\mathrm{Tr}(\mathbf{1}_n) = e^{S_{\mathrm{GH}}(\Lambda_n)}$ with external observer as in `2308.03663v3`). **Non-perturbative:** unstable / decaying toward $\Lambda\to 0^+$ (infinite trace) and $\Lambda < 0$ AdS sinks; not Type $\mathrm{II}_1$. |

---

## 4. Comparative Synthesis Against T1 and Literature Benchmarks

| Model / Construction | Symplectic dim & multipoles | What plays clock vs. $\Lambda$ | Clock $H$ bounded below? | Escapes T1.1–T1.4? | Plausible algebra type |
|---|---|---|---|---|---|
| **Pure global 4D HT** ([P4-T1](T1_zero_mode_no_go.md)) | Rank 2 ($\ell=0$ only) | $T_{\mathrm{glob}}$ vs. $\Lambda$ (decouples from global boost) | No ($Q \in (-\infty, Q_*)$) | Baseline obstructed | Trivial bulk fixed point under **(A4)** **[DERIVED HERE]**; central $\Lambda$ **[CONJECTURE]** |
| **Route (a): 4D HT 2-form corner / worldtube edge modes ($d\Lambda = 0$)** *(this work)* | **Rank 2 ($\ell = 0$ only)**; all $\ell \ge 1$ in $\ker(\Omega_\Lambda^{\mathrm{ext}})$ **[DERIVED HERE]** | $\widetilde{T}_R$ (or $q_0$) vs. constant $\Lambda$ | No for bulk $Q(\Lambda)$; yes only for extrinsic $\kappa_b\Lambda^2$ on finite $r_0$ | Breaks $P_R/P_L$ only if one-sided; **fails** $\dim\ge 6$, $\ell\ge 1$, lower bound | **Type $\mathrm{II}_\infty$** at best on static boost alone ($\Lambda>0$); Type $\mathrm{II}_1$ needs ad-hoc $\Lambda_{\min}$ + drops $\ell\ge 1$ **[CONJECTURE]** |
| **Route (b-I): Single charged membrane ($N=1$, fixed $\Lambda_+$)** *(this work)* | $\dim = \infty$ (all $\ell\ge 0$); exact probe $\mathfrak{so}(1,4)$ algebra **[DERIVED HERE]** | Mechanical NG embedding $(X^i,\Pi_i^{\mathrm{NG}})$ vs. fixed $\Lambda_\pm$ | $H_{\mathrm{static}} \ge -q V_\xi$, **but no static eq.** ($V_{\mathrm{eff}}''<0$) & $m_{\mathrm{eff}}^2 = -3 H_{\mathrm{eff}}^2$ | Evades $\dim\ge 6$ & $\ell\ge 1$ via **NG mechanics** (not $\Lambda$); **fails stability** | No stationary CLPW Type $\mathrm{II}_1$ algebra (collapses or exits horizon) **[CONJECTURE]** |
| **Route (b-II): Multi-membrane discrete $\Lambda$-nucleation** (`2305.02349v2` + *this work*) | Discrete $\Lambda_n$ ladder; non-perturbative instantons | No continuous real-line clock; discrete $\Lambda_n$ steps | **No** ($\Lambda < 0$ AdS sinks; $\inf Q = -\infty$ on dense $\mathcal{L}_+$) | **Fails** continuity, $G\to 0$ coupling, lower bound, stability | Superselection direct sum $\bigoplus_n \mathcal{A}_n$ at $G\to 0$; infinite-trace / decaying non-perturbatively **[CONJECTURE]** |
| *Benchmark:* 2D HT JT (`2601.07911v1`) **[ESTABLISHED]** | Rank 2 (no $\ell\ge 1$ on $S^0$; $\dim\mathcal{O}_{\mathfrak{so}(1,2)} = 2$) | Boundary $U(1)/\mathbb{R}$ phase $\varphi$ vs. $\Lambda_b$ (mixed BC) | Yes ($H \propto \Lambda_b^2$ on $\mathrm{AdS}_2$ boundary) | 2D only (no 4D obstructions) | $(0+1)$-d boundary Schwarzian + particle on $U(1)/\mathbb{R}$ **[ESTABLISHED]** |
| *Benchmark:* 4D metric horizon edge modes (`2601.07915v1`, `2610.28719v1`) **[ESTABLISHED]** | $\infty$-D (all $\ell \ge 0$ via local $\sqrt{q(\Omega)}/4G$) | Boost / null-translation corner charges (fixed $\Lambda$) | No (unbounded area fluctuations) | Evades $\ell \ge 1$ via metric, not HT | **Type $\mathrm{II}_\infty$** (`2601.07915v1` §7) **[ESTABLISHED]** |
| *Benchmark:* Localized matter observer (`2206.10780v5`, `2511.00622v3`, `2601.07910v1`) **[ESTABLISHED]** | $\ge 6$-D (or $\infty$-D with rigid-body / binding energy) | Localized matter energy $q \ge 0$ + multipoles (fixed $\Lambda$) | Yes ($q \ge 0$ + binding energy) | Outside HT; satisfies all 4D constraints | **Type $\mathrm{II}_1$** (with positive energy & binding model in `2601.07910v1` §5) **[ESTABLISHED]** |

### Overall Verdict

Neither minimal relaxation of P4-T1's assumption **(A2)** rescues the 4D Henneaux–Teitelboim cosmological constant as a physically admissible CLPW Type $\mathrm{II}_1$ observer clock:
- **Route (a)** is blocked by a **kinematic/symplectic rank obstruction**: as long as bulk $d\Lambda = 0$ holds on a connected static patch, breaking 2-form gauge invariance on $\mathcal{B}$ or $\Gamma_{r_0}$—even with Etkin–Rassouli mixed boundary terms—produces a strictly **rank-2** ($\ell = 0$) HT phase space whose bulk Killing energy $Q(\Lambda) \in (-\infty, Q_*)$ is unbounded below.
- **Route (b)** is blocked by a **dynamical/thermodynamic obstruction**: breaking $d\Lambda = 0$ via charged $(2+1)$-d membranes decouples the continuous HT zero mode at fixed charge, shifts all $\dim \ge 6$ and $\ell \ge 1$ structure into the membrane's unstable Nambu–Goto mechanics ($V_{\mathrm{eff}}'' < 0$, $m_{\mathrm{eff}}^2 = -3 H_{\mathrm{eff}}^2$), and—once multi-membrane nucleation is turned on—yields non-perturbatively suppressed discrete jumps into an unbounded-below, decaying flux landscape rather than a stationary Type $\mathrm{II}_1$ clock.

---

## 5. Verified References (All arXiv IDs & DOIs Checked 2026-12-07)

| Reference | Verified Identifier | Role in P4-T2 |
|---|---|---|
| Israel (1966), *Nuovo Cim. B* **44**, 1 | DOI `10.1007/BF02710419` | Thin-shell Israel junction conditions |
| Coleman & De Luccia (1980), *Phys. Rev. D* **21**, 3305 | DOI `10.1103/PhysRevD.21.3305` | Gravitational vacuum decay & flat-space bounce limit |
| Blau, Guendelman & Guth (1987), *Phys. Rev. D* **35**, 1747 | DOI `10.1103/PhysRevD.35.1747` | False-vacuum bubble junction dynamics in SdS |
| Brown & Teitelboim (1987), *Phys. Lett. B* **195**, 177 | DOI `10.1016/0370-2693(87)91190-7` | Dynamical neutralization of $\Lambda$ by charged membranes |
| Brown & Teitelboim (1988), *Nucl. Phys. B* **297**, 787 | DOI `10.1016/0550-3213(88)90559-7` | Charged membrane nucleation & bounce action |
| Henneaux & Teitelboim (1989), *Phys. Lett. B* **222**, 195 | DOI `10.1016/0370-2693(89)91251-3` | Covariant 4D HT unimodular action |
| Garriga & Vilenkin (1991), *Phys. Rev. D* **44**, 1007 | DOI `10.1103/PhysRevD.44.1007` | Covariant domain-wall perturbation theory ($m_{\mathrm{eff}}^2 = -3H_{\mathrm{eff}}^2$) |
| Garriga & Vilenkin (1992), *Phys. Rev. D* **45**, 3469 | DOI `10.1103/PhysRevD.45.3469` | Quantum fluctuations on domain walls and vacuum bubbles |
| Iyer & Wald (1994), *Phys. Rev. D* **50**, 846 | [`gr-qc/9403028v1`](https://arxiv.org/abs/gr-qc/9403028v1) | Covariant phase space and Komar 2-form |
| Donnelly & Freidel (2016) | [`1601.04744v2`](https://arxiv.org/abs/1601.04744v2) | Extended subregion phase space and corner edge modes |
| Speranza (2018) | [`1706.05061v2`](https://arxiv.org/abs/1706.05061v2) | Local phase space and edge modes in diffeomorphism-invariant theories |
| Jacobson & Visser (2019) | [`1812.01596v3`](https://arxiv.org/abs/1812.01596v3) | HT 3-form covariant phase space and extended static-patch first law (§§3.3.3, 5.1) |
| Chandrasekaran, Longo, Penington & Witten (2022) | [`2206.10780v5`](https://arxiv.org/abs/2206.10780v5) | CLPW Type $\mathrm{II}_1$ static-patch observer algebra |
| Kaloper (2023) | [`2305.02349v2`](https://arxiv.org/abs/2305.02349v2) | Unimodular gravity with charged membranes: action (Eq. 28), junctions (Eqs. 34–35, 42), bounce (Eqs. 37–38, 44), incommensurate discretuum (Eq. 47) |
| Witten (2023) | [`2308.03663v3`](https://arxiv.org/abs/2308.03663v3) | Background-independent observer algebra across vacua with different $\Lambda$ |
| Fuentealba & Troncoso (2023) | [`2309.15923v2`](https://arxiv.org/abs/2309.15923v2) | $p$-form electrodynamics ($p\ge 0$) as edge modes of BF theory |
| Chen & Xu (2025) | [`2511.00622v3`](https://arxiv.org/abs/2511.00622v3) | Covariant $\mathrm{SO}_0(1,d)$ de Sitter observer QRF |
| Klinger, Kudler-Flam & Satishchandran (2026) | [`2601.07910v1`](https://arxiv.org/abs/2601.07910v1) | Horizon boost supertranslations, $\ell \ge 1$ multipole/binding observer requirements |
| Etkin & Rassouli (2026) | [`2601.07911v1`](https://arxiv.org/abs/2601.07911v1) | 2D Euclidean HT JT mixed boundary conditions and $(0+1)$-d $U(1)/\mathbb{R}$ boundary clock |
| Chandrasekaran & Flanagan (2026) | [`2601.07915v1`](https://arxiv.org/abs/2601.07915v1) | Metric null-surface corner edge modes and Type $\mathrm{II}_\infty$ subregion algebras |
| Bonifacio, Hinterbichler, Law & Lochab (2026) | [`2610.28719v1`](https://arxiv.org/abs/2610.28719v1) | EFT of $\mathrm{dS}_D$ horizon edge modes from metric diffeomorphism jets |

### Reproduction

```bash
systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 \
  timeout 1800 nice -n 10 ionice -c3 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  uv run --no-project --with numpy --with scipy --with sympy python3 -u \
  "research_notes/Phase 4/T2_verify.py" > "research_notes/Phase 4/T2_verify_output.txt" 2>&1
```

---

## Record updates (for manager to merge)

*(Per task instructions, `HANDOVER.md`, `JOURNAL.md`, and `ERRATA.md` were not edited directly.)*

### Proposed `HANDOVER.md` Phase 4 table row
`| **P4-T2 escape routes around T1** | research_notes/Phase 4/T2_escape_routes.md, T2_verify.py | **done: negative (for HT/Λ clock).** [DERIVED HERE] Route (a) 4D HT 2-form corner/worldtube edge modes ($d\Lambda=0$) collapse to exact symplectic rank 2 ($\ell=0$ only; all $\ell\ge 1$ in $\ker\Omega_\Lambda^{\mathrm{ext}}$; mixed-BC worldtube reduces to topological $(2+1)$-d 2-form with $H_{\mathrm{red}}\propto r_0^2\to 0$; $Q(\Lambda)$ unbounded below $\implies$ at best Type $\mathrm{II}_\infty$ without external $\Lambda_{\min}$). Route (b) charged membranes (`2305.02349`): fixed-$q$ HT mode decouples symplectically from NG mechanics; no stable static spherical membrane with $M_-=0, M_+\ge 0$ ($V_{\mathrm{eff}}''<0$ everywhere); probe $\mathrm{dS}_3$ modes carry exact $\mathfrak{so}(1,4)$ algebra and all $\ell\ge 0$ but are universally tachyonic ($m_{\mathrm{eff}}^2=-3H_{\mathrm{eff}}^2$); multi-membrane discrete $\Lambda$-nucleation is non-perturbatively suppressed, unbounded below (AdS sinks + dense $\mathcal{L}_+$ IR divergence), and obeys exact detailed balance $S_{\mathrm{GH}}$. Clarifies E-26 (open). |`

### Proposed `JOURNAL.md` entry
```markdown
## 2026-12-07 — P4-T2, escape routes around the T1 global HT no-go (Gemini)
- Base `8ae6b1a`. Tested both minimal relaxations of T1's assumption (A2): (a) 4D HT 2-form corner/worldtube edge modes with bulk $d\Lambda=0$, and (b) Brown–Teitelboim / Kaloper (`2305.02349v2`) charged $(2+1)$-d membranes breaking $d\Lambda=0$.
- **[DERIVED HERE]** Route (a) Theorem A1–A2: Hodge exactness on $S^2$ ($\ell=1..4$, 24 modes) puts all $\ell\ge 1$ modes of $\alpha_2|_{\mathcal{B}}$ and $\alpha_2|_{S^2_{r_0}}$ strictly in $\ker\Omega_\Lambda^{\mathrm{ext}}$, collapsing single-boundary (27 modes) and two-boundary (52 modes) HT corner forms to exact rank 2; gluing $\Lambda_R=\Lambda_L$ recovers T1's global pair; the 4D analogue of Etkin–Rassouli's (`2601.07911v1`) mixed BC on $\Gamma_3=\mathbb{R}\times S^2_{r_0}$ reduces by Dirac constraints to a rank-2 topological 2-form with $H_{\mathrm{red}}\propto r_0^2\to 0$; bulk $Q(\Lambda)\to -\infty$ as $\Lambda\to 0^+$ (divergent Takesaki trace, at best Type $\mathrm{II}_\infty$ without external $\Lambda_{\min}$).
- **[DERIVED HERE]** Route (b) Theorems B1–B4: At fixed $q$, $\delta A_3\wedge\delta R$ cross-terms cancel pointwise on a non-spherical membrane, decoupling $(p_T,T_{\mathrm{glob}})$ from Nambu–Goto modes. Exact Israel junctions prove $V_{\mathrm{eff}}''(R_*)<0$ at every critical point for all $\mathcal{T}>0, H_-^2\ge 0, M_-=0, M_+\ge 0, q\in\mathbb{R}$ (no stable static spherical membrane). In the probe limit, all 100 Komar equivariance pairs and 45 canonical brackets verify exact $\mathfrak{so}(1,4)$ charges with $Q_\xi^{(0)}=0$, and a single fixed-$\Lambda_+$ membrane has $H_{\mathrm{static}}\ge -qV_\xi$ and all $\ell\ge 0$, but its $\mathrm{dS}_3$ normal modes are universally tachyonic ($m_{\mathrm{eff}}^2=-3H_{\mathrm{eff}}^2$; exact $\ell=0,1,2$ Wronskians checked) and it exits the horizon or collapses. Multi-membrane nucleation satisfies exact all-orders detailed balance from Kaloper Eq. (37) (CDL Eq. 38 and small-$\Lambda$ Eq. 44 limits verified), vanishes as $e^{-c/G}$ perturbatively (superselection center $\ell^\infty$), and is unbounded below (AdS sinks + diverging $\sum e^{S_{\mathrm{GH}}}$ on an incommensurate discretuum).
- Verdict: negative for a 4D unimodular/$\Lambda$-driven CLPW Type $\mathrm{II}_1$ clock. Added `research_notes/Phase 4/T2_escape_routes.md`, `T2_verify.py`, `T2_verify_output.txt`, and `T2_verify_results.json`; all 7 sections of `T2_verify.py` (80.5s) and `bash tools/run_all_verify.sh` passed.
```

### Proposed `ERRATA.md` status note (E-26)
- **E-26** — Append status note (keep **needs-new-work** if Euclidean ensemble construction remains of interest, or **closed as negative for 2-form corner/shrinking-worldtube route**):
  - Status note (P4-T2, 2026-12-07): **[DERIVED HERE]** On closed $S^4$, $\mathrm{Vol}(S^4)=24\pi^2/\Lambda^2\neq 0$ forbids both a global smooth $A_3$ and an exact 2-form gluing $d\alpha_2$ across $S^3$ (requiring a nontrivial 2-gerbe class $[\omega_3]\in H^3(S^3)$), and on-shell $\int \Lambda(dA_3-\boldsymbol{\epsilon})=0$ gives no automatic Legendre cancellation. On a Lorentzian excised worldtube $\Gamma_{r_0}$, the 4D mixed-BC Hamiltonian $H_{\mathrm{red}}=128\pi^3 G^2\kappa_b N_0 r_0^2\pi_0^2 \to 0$ as $r_0\to 0$ unless $\kappa_b$ is singularly tuned as $r_0^{-2}$.
