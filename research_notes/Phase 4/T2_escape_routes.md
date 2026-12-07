# P4-T2: Escape Routes Around the Global HT No-Go — 4D HT 2-Form Corner Edge Modes vs. Charged $(2+1)$-d Membranes in $\mathrm{dS}_4$

**Date:** 2026-12-07 (Australia/Perth) | **Base commits:** T2 `8ae6b1a`, T2F `447b086`

**Verification:** [`T2_verify.py`](T2_verify.py), saved stdout [`T2_verify_output.txt`](T2_verify_output.txt), machine-readable summary [`T2_verify_results.json`](T2_verify_results.json).

**Conventions:** $\hbar = c = 1$, metric signature $(-,+,+,+)$, $M_{\mathrm{Pl}}^2 = (8\pi G)^{-1}$, time-first spacetime orientation $(t, r, \theta, \phi)$ / $(\tau, \chi, \theta, \phi)$ / $(\eta, u, \theta, \phi)$ with $\boldsymbol{\epsilon} = \sqrt{-g}\,d^4x$, background $\mathrm{dS}_4$ curvature $\Lambda_0 = 3H_0^2 = 3/\ell^2 > 0$, $\beta_0 = 2\pi\ell$, $V_\xi = \frac{4\pi}{3}\ell^3$, and Iyer–Wald 2-form basis $\boldsymbol{\epsilon}_{\mu\nu} \equiv \frac{1}{2!}\epsilon_{\mu\nu\alpha\beta}\,dx^\alpha\wedge dx^\beta$ matching [P4-T1](T1_zero_mode_no_go.md).  
**Claim labels (per `AGENTS.md`):** **[ESTABLISHED]** (verified primary arXiv/DOI source checked directly), **[DERIVED HERE]** (derived here and verified by computation with assertions in `T2_verify.py`), **[CONJECTURE]** (everything else, including quantum algebra identifications not constructed from the full reduced theory).

---


## Executive Summary

T2 tests two minimal relaxations of the smooth 4D Henneaux–Teitelboim (HT) model in [P4-T1](T1_zero_mode_no_go.md). The revision follows [the independent T2 referee report](../../audit/T2R_review.md).

- **Route (a), HT corner and mixed worldtube. [DERIVED HERE]** The specified extension on a connected slice has one dressed monopole pair when its variations are independent, and rank zero at fixed $\Lambda$. The isolated Lorentzian top form also has one pair with no local modes. For the coupled action the wall momentum is the bulk momentum with opposite sign. The magnitude of the quadratic wall energy vanishes in the shrinking-tube limit at fixed momentum.
- **Route (b), minimal charged membrane. [DERIVED HERE]** At fixed charge the direct $A_3$–embedding cross terms cancel in the displayed presymplectic sectors. A spherical positive-tension Israel wall with regular interior has no radially stable static solution. The charged probe has an equivariant moment map on closed slices. **[ESTABLISHED]** The fixed-background normal variable has $m^2=-3/R_0^2$, and a pure-point flux energy cannot realize the full real-line Weyl pair.
- **[RETRACTED: a finite fixed-curvature probe exponent disproves universal G→0 suppression, transition amplitudes and temperatures alone do not imply automatic superselection, and linear mode counts do not establish coadjoint orbits, 2026-12-07]** T2 originally asserted all three conclusions here. See §§3.3–3.4.

These are obstructions to the two specific implementations. **[CONJECTURE]** A general 4D no-go for $\Lambda$-driven observer clocks would require a physical reduced metric/HT algebra and boost action. Static-only couplings, finite corners, continuous HT offsets and nonminimal or stabilized defects remain outside the demonstrated obstructions.

---

## 1. Setup, Scope of T1 Obstructions, and Assumptions

### 1.1 Conventions and Bulk HT Action **[ESTABLISHED]**

In 4D Henneaux–Teitelboim (HT) unimodular gravity (Henneaux & Teitelboim 1989, DOI `10.1016/0370-2693(89)91251-3`; Jacobson & Visser, §3.3.3, discuss variable $\Lambda$ and cite HT), the bulk Lagrangian 4-form is
$$\mathbf{L}_{\mathrm{HT}}[g,\Lambda,A_3,\psi] = \frac{1}{16\pi G}(R - 2\Lambda)\,\boldsymbol{\epsilon} + \frac{1}{8\pi G}\,\Lambda\,dA_3 + \mathbf{L}_{\mathrm{matter}}(g,\psi), \tag{1.1}$$
with equations of motion $G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi G T_{\mu\nu}$, $dA_3 = \boldsymbol{\epsilon}$, and $d\Lambda = 0$, and abelian 2-form gauge symmetry $\delta_\alpha A_3 = d\alpha_2$. The HT presymplectic potential and current 3-forms used below follow by varying (1.1)
$$\boldsymbol{\Theta}_\Lambda(\delta) = \frac{\Lambda}{8\pi G}\,\delta A_3, \qquad \boldsymbol{\omega}_\Lambda(\delta_1,\delta_2) = \frac{1}{8\pi G}\big(\delta_1\Lambda\,\delta_2 A_3 - \delta_2\Lambda\,\delta_1 A_3\big). \tag{1.2}$$
On vacuum $\mathrm{dS}_4$ ($\Lambda_0 = 3 H_0^2 = 3/\ell^2$), every Killing vector $\xi \in \mathfrak{so}(1,4)$ admits the globally smooth Komar 2-form $\boldsymbol{\omega}_\xi \equiv \frac{1}{2\Lambda_0}\nabla^\mu\xi^\nu\,\boldsymbol{\epsilon}^{(0)}_{\mu\nu}$ satisfying $d\boldsymbol{\omega}_\xi = +\iota_\xi\boldsymbol{\epsilon}^{(0)}$ and $\mathcal{L}_\xi A_3^{(0)} = d(\boldsymbol{\omega}_\xi + \iota_\xi A_3^{(0)})$ **[DERIVED HERE]** (P4-T1 Lemma 1.1 and T2 verifier §5). **[ESTABLISHED]** The gravitational Noether 2-form is from [Iyer–Wald, §4](https://arxiv.org/abs/gr-qc/9403028v1).

### 1.2 Which P4-T1 Obstructions Are Scoped vs. Open

Following [`audit/T1R_review.md`](../../audit/T1R_review.md) and [P4-T1](T1_zero_mode_no_go.md):

| T1 Result | Scoped statement (post-T1R/T1F) | What an escape route must overcome |
|---|---|---|
| **T1.1** (Global background, Taub & spectator) | Closed-slice background fluxes vanish; $P_R/P_L$ boost fluxes cancel; explicit $\Lambda^{(1)},\Lambda^{(2)}$ drop out of order-$\kappa^2$ global Taub charges; trivial bulk fixed point in stipulated spectator product **(A4)**. | Break the $P_R/P_L$ cancellation (via a one-sided subregion boundary or localized object/membrane) and supply a physical bulk–clock coupling. |
| **T1.2A/2B** (Full $\mathrm{SO}_0(1,4)$) | Autonomous symplectic sector with $\dim M < 6$ carries only the trivial infinitesimal $\mathfrak{so}(1,4)$ action; semibounded boost Stone generator in a full unitary $\mathrm{SO}_0(1,4)$ rep is trivial (static subgroup & commuting internal clock lie outside). | Either achieve $\dim M \ge 6$ (with non-semibounded boost / group frame as in `2511.00622v3`) or restrict to the static subgroup / an internal clock commuting with $\mathrm{SO}_0(1,4)$. |
| **T1.3** (Domains & CLPW corner) | For the proposed additive Hamiltonian, $Q(\Lambda) \in (-\infty, Q_*)$ gives deficiency indices $(1,0)$ (no self-adjoint Weyl clock) and divergent Takesaki trace $\int_{-\infty}^{Q_*}\beta_0 e^{-\beta_0 q}\,dq = \infty$; a finite-band CLPW corner $[Q_{\min},Q_*]$ works *if* an IR floor $\Lambda_{\min} > 0$ and coupling **(A4′)** are supplied. | Supply a **lower-bounded** clock Hamiltonian (so $e^{-\beta_0 q}$ is integrable on the spectrum without an ad-hoc IR cutoff). |
| **T1.4** (Linear monopole selection) | **[DERIVED HERE]** The smooth linear $\delta\Lambda$ pairing on round $\mathrm{dS}_4$ selects only $\ell = 0$ for T1's prescribed rotation-equivariant extension. **[ESTABLISHED]** The horizon observer of Klinger et al. uses higher multipoles. [Klinger et al., §§3.6, 5](https://arxiv.org/abs/2601.07910v1). | For that horizon construction, supply nondegenerate $\ell\ge 1$ degrees of freedom and their dynamics. |

### 1.3 Explicit Assumptions for P4-T2

- **(R-a)** *Route (a) scope:* We isolate the **HT 3-form sector's own** extended phase space $\Omega_\Lambda^{\mathrm{ext}}$ on a connected subregion $\Sigma_R$ (with boundary $\mathcal{B} \cong S^2$ or excised $\partial\Sigma_{r_0} = \mathcal{B}\cup(-S^2_{r_0})$) or timelike worldtube $\Gamma_3 \cong \mathbb{R}_t\times S^2_{r_0}$, retaining the bulk HT equation $d\Lambda = 0$ on-shell. The metric corner phase space is outside this reduction.
- **(R-b)** *Route (b) scope:* We study the minimal thin-wall charged $(2+1)$-d membrane in linear HT gravity, using Kaloper's Eq. (28) as the published specialization of the Brown–Teitelboim mechanism with $\mathcal{T} > 0$ and fixed charge $q$ per membrane species. We explicitly separate (i) the $G\to 0$ probe limit on fixed $\mathrm{dS}_4$, (ii) the backreacting spherical Israel-junction spacetime with regular de Sitter interior ($M_- = 0, M_+ \ge 0$), and (iii) non-perturbative multi-membrane nucleation.

---

## 2. Route (a): 4D HT 2-Form Corner and Worldtube Edge Modes ($d\Lambda = 0$)

### 2.1 Theorem A1 (Rank of the Specified HT Corner Extension) **[DERIVED HERE]**

We choose an abelian extension motivated by the Donnelly–Freidel and Speranza constructions **[ESTABLISHED]** (Donnelly & Freidel `1601.04744v2` §§2–3; Speranza `1706.05061v2` §2) to the 4D HT 3-form on a connected spatial slice $\Sigma_R$ with nonempty closed boundary $\partial\Sigma_R$ (either the single bifurcation 2-sphere $\partial\Sigma_R = \mathcal{B} \cong S^2$, or an excised static-patch slice $\Sigma_{r_0} = \{r \in [r_0, \ell]\}$ with $\partial\Sigma_{r_0} = \mathcal{B} \cup (-S^2_{r_0})$).

Introduce the corner 2-form $\alpha_2$ on $\partial\Sigma_R$. In the bulk expression below, use any smooth extension of $\alpha_2$. Under the diagonal gauge transformation $\Delta_\lambda A_3=d\lambda_2$, $\Delta_\lambda\alpha_2=\lambda_2|_{\partial\Sigma_R}$, $\Delta_\lambda\Lambda=0$, the integral $\int_\Sigma(A_3-d\alpha_2)$ is invariant by Stokes and depends only on the boundary value of $\alpha_2$. Additional surface shifts act on $\alpha_2$ at fixed $(A_3,\Lambda)$. Using the on-shell bulk equation $d\Lambda=0$ on $\Sigma_R$, the extended presymplectic potential is
$$\Theta_\Lambda^{\mathrm{ext}}(\delta) = \frac{1}{8\pi G}\int_{\Sigma_R}\Lambda\,\delta(A_3 - d\alpha_2) = \frac{1}{8\pi G}\int_{\Sigma_R}\Lambda\,\delta A_3 - \frac{1}{8\pi G}\int_{\partial\Sigma_R}\Lambda\,\delta\alpha_2. \tag{2.1}$$

**Statement.** On a fixed connected slice, with the extension (2.1) and bulk $d\Lambda=0$,
$$\Omega_\Lambda^{\rm ext}=dp_T\wedge d\widetilde T_R,\qquad
p_T=\frac{\Lambda}{8\pi G},\qquad
\widetilde T_R=\int_{\Sigma_R}A_3-\int_{\partial\Sigma_R}\alpha_2. \tag{2.2}$$
1. The rank is two when both differentials are independent, and zero on a fixed-$\Lambda$ boundary phase space. For two boundary components, only the signed difference of the integrals enters.
2. Every spherical harmonic of degree $\ell\ge 1$ is null, separately on each component of the boundary.
3. $\Omega_\Lambda^{\rm ext}(\delta,V)=\delta p_T\,V\widetilde T_R-(Vp_T)\delta\widetilde T_R$. The rank-one statement applies to $Vp_T=0$, including diffeomorphisms acting on the constant scalar without a compensating $\Lambda$ shift. **[RETRACTED: spatial constancy permits $V=\partial_{p_T}$, whose contraction supplies a second direction together with $V=\partial_{\widetilde T_R}$, 2026-12-07]** The earlier rank-one claim for all vectors preserving $d\Lambda=0$ was too broad.
4. Matching $p_{T,R}=p_{T,L}$ pulls back the two forms to $dp_T\wedge d(\widetilde T_R+\widetilde T_L)$, with opposite shifts of $\widetilde T_R,\widetilde T_L$ null. Identifying the interface representatives of $\alpha_2$ under the gluing map cancels their oppositely oriented integrals. For a closed glued slice this restores the bare bulk coordinate $T_{\rm glob}$.

**Proof.** On connected $\Sigma_R$, every on-shell linearized perturbation satisfies $d(\delta\Lambda) = 0$, so $\delta\Lambda$ is spatially constant over $\Sigma_R$ and $\partial\Sigma_R$ and factors out of both integrals in $\delta\Theta_\Lambda^{\mathrm{ext}}$:
$$\Omega_\Lambda^{\mathrm{ext}}(\delta_1,\delta_2) = \frac{1}{8\pi G}\left[\delta_1\Lambda\,\delta_2\!\left(\int_{\Sigma_R}A_3 - \int_{\partial\Sigma_R}\alpha_2\right) - (1\leftrightarrow 2)\right] = dp_T \wedge d\widetilde{T}_R.$$
By Hodge decomposition on $S^2$ **[ESTABLISHED]** ([Afshar, Esmaeili & Sheikh-Jabbari, §1.1 and Appendix A.1](https://arxiv.org/abs/1801.07752v3)), $\Omega^2(S^2) = \mathcal{H}^2(S^2) \oplus d_{S^2}\Omega^1(S^2)$ with $\dim\mathcal{H}^2(S^2) = b_2(S^2) = 1$ spanned by the $\ell = 0$ area form $d\Omega_2$. For every $\ell \ge 1$, $\Delta_{S^2} Y_{\ell m} = -\ell(\ell+1)Y_{\ell m}$ implies that the smooth 1-form
$$\eta_{\ell m} \equiv -\frac{1}{\ell(\ell+1)}\,*_{S^2} d_{S^2} Y_{\ell m} = \frac{1}{\ell(\ell+1)}\left(\frac{\partial_\phi Y_{\ell m}}{\sin\theta}\,d\theta - \sin\theta\,\partial_\theta Y_{\ell m}\,d\phi\right) \tag{2.3}$$
satisfies $d_{S^2}\eta_{\ell m} = Y_{\ell m}\sin\theta\,d\theta\wedge d\phi$, so $\int_{S^2} Y_{\ell m}\,d\Omega_2 = \int_{S^2} d_{S^2}\eta_{\ell m} = 0$ by Stokes' theorem. Hence $\widetilde{T}_R = T_R - \sqrt{4\pi}\,a_{00}$ (for single boundary $\mathcal{B}$) or $\widetilde{T}_{r_0} = T_{\Sigma_{r_0}} - \sqrt{4\pi}\,(a_{00}^{\mathcal{B}} - a_{00}^{r_0})$ (for two boundaries $\mathcal{B}\cup(-S^2_{r_0})$) is completely independent of all $a_{\ell m}$ with $\ell \ge 1$. On the truncated basis through $\ell = 4$, `T2_verify.py` §1 checks **(2.3)** for all 24 modes $\ell = 1,\dots,4$ and computes exact symbolic matrix ranks:
- single boundary $\Sigma_R$ (27 modes: $\Lambda, T_R$, plus 25 harmonics $\ell=0..4$): $\operatorname{rank}(\Omega_\Lambda^{\mathrm{ext}}) = 2$, nullity $= 25$;
- two-boundary excised $\Sigma_{r_0}$ (52 modes): $\operatorname{rank}(\Omega_\Lambda^{\mathrm{ext}}) = 2$, nullity $= 50$;
- gluing $\Sigma_R\cup_{\mathcal{B}}\Sigma_L$: pulling back $\Omega_R^{\mathrm{ext}} + \Omega_L^{\mathrm{ext}}$ to $\Lambda_R = \Lambda_L$ yields $\operatorname{rank} = 2$ with opposite shifts of $\widetilde{T}_R$ and $\widetilde{T}_L$ in the kernel.


The same matrices give rank zero on fixed-$\Lambda$ variations and a one-dimensional image of contractions with $Vp_T=0$. The gluing rank test implements momentum matching. Cancellation of the interface integrals additionally uses the representative matching in item 4.

**Euclidean $S^4$ and ERRATA E-26. [DERIVED HERE]** The integral $\int_{S^4}\epsilon=24\pi^2/\Lambda^2\ne0$ and Stokes exclude a smooth global primitive. For smooth hemispherical primitives, the equatorial difference is closed with integral $\mathrm{Vol}(S^4)$ in the orientation of the first hemisphere's boundary. Its nonzero real de Rham class excludes a single global exact transition $d\alpha_2$. **[RETRACTED: real de Rham data do not determine integral gerbe data or the Euclidean ensemble and action, 2026-12-07]** The previous identification with a specific 2-gerbe and implication for the full Euclidean Legendre weight are withdrawn. The bulk summand $\Lambda(dA_3-\epsilon)/(8\pi G)$ vanishes on shell in each patch. The patching terms, boundary action and ensemble remain open.

### 2.2 Theorem A2 (One Lorentzian Bulk-Plus-Wall Variational Principle) **[DERIVED HERE]**

**[ESTABLISHED]** The 2D Euclidean AdS JT mixed action and its on-shell reduction are Etkin–Rassouli Eqs. (2.26) and (2.24). Fuentealba–Troncoso treat BF boundary electrodynamics for $p\ge0$. The action below is a separate Lorentzian model of the 4D HT sector on a fixed metric. [Etkin–Rassouli, §2.1](https://arxiv.org/abs/2601.07911v1), [Fuentealba–Troncoso, §§2–3](https://arxiv.org/abs/2309.15923v2).

Take $M=I_t\times\Sigma_{r_0}$ with an inner timelike wall $\Gamma=I_t\times S^2_{r_0}$ and a fixed outer boundary $\Gamma_o$. Use orientation $dt\wedge dr\wedge d\theta\wedge d\phi$, future-minus-past cap orientation, outward normal $-\partial_r$ on $\Gamma$ and $+\partial_r$ on $\Gamma_o$ up to positive normalization. Then $\Gamma$ has the time-first orientation, and $\Gamma_o$ has its opposite. In this calculation the metric is held fixed. Set $a=8\pi G$, $D=N_0r_0^2\sin\theta$ and $\kappa_b\ne0$. Choose $c_0=0$ as part of the model. The $\Lambda$-dependent bulk terms and the wall term are
$$S_\Lambda=\frac{1}{a}\int_M\Lambda(dA_3-\epsilon)
-\frac{1}{a}\int_\Gamma\Lambda\,\iota^*A_3
+\frac{\kappa_b}{2}\int_\Gamma\Lambda^2\,D\,dt\,d\theta\,d\phi. \tag{2.4}$$

Fix the pullback of $A_3$ on both time caps, with compatible corner data, and fix $\iota_o^*A_3=0$ on the outer boundary. Allow $\delta\Lambda$ and $\delta\iota^*A_3$ on the inner wall away from its endpoints. In $\Lambda d\delta A_3=d(\Lambda\delta A_3)-d\Lambda\wedge\delta A_3$, the inner surface variation cancels the explicit $-\Lambda\delta\iota^*A_3/a$. The bulk gives $d\Lambda=0$ and $dA_3=\epsilon$. The remaining wall condition is $F/D=a\kappa_b\Lambda$, where $\iota^*A_3=F\,dt\wedge d\theta\wedge d\phi$. Here $F/D$ is the coefficient relative to the oriented Lorentzian volume form. With $\eta\wedge *\eta=\langle\eta,\eta\rangle\epsilon_\Gamma$, one has $*\epsilon_\Gamma=-1$ and $*\iota^*A_3=-F/D$.

For the real gauge group, quotient by shifts $A_3\mapsto A_3+d\lambda_2$ with vanishing pullback of $\lambda_2$ on the caps and outer boundary and $d_\Gamma(\iota^*\lambda_2)=0$ on the inner wall. These preserve the action and boundary data, and the closed wall restriction has zero spatial period by its cap value. Quotient the remaining allowed null directions of the fixed-metric HT form. The wall trace admits a primitive $\iota^*A_3=d_\Gamma\alpha_2$ on $I\times S^2$. Its representative is defined up to a closed two-form, including an arbitrary choice of the initial period of $\alpha_2$. Endpoint variations in (2.4) fix the bulk $A_3$ pullbacks. They do not introduce a free wall endpoint pair.

**Isolated wall calculation.** Treat the same trace density $-\Lambda F/a+\kappa_b D\Lambda^2/2$ in (2.4) as a standalone theory with variable $\alpha_2$, fixed spatial $\alpha_2$ at time endpoints, and small gauge shifts $\alpha_2\mapsto\alpha_2+d_\Gamma\lambda_1$ preserving the endpoint data. The component $F=\dot\alpha_{\theta\phi}-\partial_\theta\alpha_{t\phi}+\partial_\phi\alpha_{t\theta}$ yields
$$L_{\rm eff}=-\frac{F^2}{2a^2\kappa_b D},\qquad
\pi=-\frac{F}{a^2\kappa_b D}=-\frac{\Lambda}{a},\qquad
\mathcal H=-\frac{a^2\kappa_b D}{2}\pi^2+\pi(\partial_\theta\alpha_{t\phi}-\partial_\phi\alpha_{t\theta}).$$
**[RETRACTED: the previous Legendre transform reversed the eliminated Lorentzian component sign, 2026-12-07]** The earlier positive quadratic Hamiltonian for $\kappa_b>0$ is withdrawn. The Lorentzian Hodge star leaves the sign of this component Legendre transform unchanged.

The temporal components have zero primary momenta. Their variation imposes $d_{S^2}\pi=0$ after integrating by parts on the closed sphere, with $\pi$ the scalar momentum conjugate to the spatial top form. The small gauge shifts remove exact top forms. With $q_0=\int_{S^2}\alpha_2=2\sqrt{\pi}\,a_{00}$, the isolated potential is $\Theta_{\rm iso}=\pi_0\delta q_0$, and the equations make $\pi_0$ time independent. This is one real pair for the specified group, with no local modes. A periodic $q_0$ would require an additional compact gauge identification. For $W=\int_{S^2}D\,d\theta\,d\phi=4\pi N_0r_0^2$ the reduced isolated energy is
$$H_{\rm iso}=-\frac{a^2\kappa_bW}{2}\pi_0^2=-2\pi a^2\kappa_b N_0r_0^2\pi_0^2. \tag{2.5}$$
Its magnitude goes to zero at fixed finite $\pi_0,\kappa_b$ and bounded lapse. At fixed nonzero $\dot q_0$, the corresponding reduced Lagrangian is $-\dot q_0^2/(2a^2\kappa_b W)$ and instead scales as $1/(N_0r_0^2)$.

**Coupled reduction.** Integrating $\Lambda dA_3$ by parts gives $-d\Lambda\wedge A_3$ and a boundary term, whose inner-wall part cancels the explicit wall coupling. Its time caps give the on-shell endpoint potential $\Theta_{\rm cap}=p_T\delta T$ with $T=\int_{\Sigma_{r_0}}A_3$. Equivalently, imposing $d_{\Sigma}\Lambda=0$, the bulk coefficient of $dt$ in $\int_\Sigma dA_3$ is $\dot T+\int_{S^2_{r_0}}F\,d\theta\,d\phi=\dot T+\dot q_0$ by spatial Stokes and the fixed outer trace. The explicit wall coupling cancels $p_T\dot q_0$. Writing $\mathcal V(t)=\int_\Sigma\iota_{\partial_t}\epsilon$, the reduced action and Hamiltonian are
$$S_{\rm red}=\int_I\left[p_T\dot T-p_T\mathcal V+\frac{a^2\kappa_bW}{2}p_T^2\right]dt,\qquad
H_{\rm red}=p_T\mathcal V-\frac{a^2\kappa_bW}{2}p_T^2.$$
The equations give $\dot p_T=0$ and $\dot T=\mathcal V-a^2\kappa_bWp_T$. The wall condition gives $\dot q_0=a^2\kappa_bWp_T$ and $\pi_0=-p_T$. Thus the wall adds no independent canonical pair. The two-form $\delta p_T\wedge\delta T$ compares allowed initial data across choices of cap data. Within a given boundary-value variation the cap pullbacks are fixed. The shrinking statement concerns only the quadratic wall contribution at fixed $p_T$. The prescribed metric, foliation and outer/cap data do not determine a physical metric/HT boost.

### 2.3 Conditional Static Hamiltonian and Weight

**[ESTABLISHED]** Jacobson–Visser Eq. (5.2) is a matter first law for $\xi=L\partial_t$ with a minus sign for the sum of the area and volume terms. Extracting the additive HT boost at unit central lapse would require specifying the separate terms, normalization, ensemble and boundary action. [Jacobson–Visser, §§3.3.3 and 5.1](https://arxiv.org/abs/1812.01596v3).

**[CONJECTURE]** Suppose a separate physical coupling gives an additive boost with $dQ/d\Lambda=V_\xi(\Lambda)/a$. **[DERIVED HERE]** For this proposed $Q$, integration gives $Q=Q_*-\sqrt{3}/(G\sqrt{\Lambda})$ with image $(-\infty,Q_*)$, and $\int_{-\infty}^{Q_*}\beta_0 e^{-\beta_0 Q}\,dQ=\infty$ at fixed $\beta_0>0$. Restricting to $\Lambda\ge\Lambda_{\min}>0$ gives a finite weight. [T1's finite-band CLPW construction](T1_zero_mode_no_go.md) still requires its auxiliary coupling **(A4′)**. **[RETRACTED: the first law and a divergent scalar weight do not construct a physical HT boost, trace or factor, 2026-12-07]** The former Type $\mathrm{II}_\infty$ inference for the one-sided HT model is withdrawn.

**[ESTABLISHED]** The covariant observer/frame construction of Chen–Xu, the horizon multipoles of Klinger–Kudler-Flam–Satishchandran, and the dynamical metric corners of Chandrasekaran–Flanagan and Bonifacio et al. use their own phase spaces and symmetry requirements. The absence of HT higher multipoles tests (2.1) and those requirements when imposed. [Chen–Xu, §§5–6](https://arxiv.org/abs/2511.00622v3), [Klinger et al., §§3.6, 5](https://arxiv.org/abs/2601.07910v1), [Chandrasekaran–Flanagan, §7](https://arxiv.org/abs/2601.07915v1), [Bonifacio et al., §§2–3](https://arxiv.org/abs/2610.28719v1).

---

## 3. Route (b): Charged $(2+1)$-d Membranes in $\mathrm{dS}_4$ (Brown–Teitelboim / Kaloper `2305.02349`)

### 3.1 Action, Jump Condition, and Theorem B1 (Symplectic Splitting at Fixed Charge)

**[ESTABLISHED]** Brown–Teitelboim introduced the charged membrane mechanism with a quadratic four-form contribution. The fixed geometrical step used here is the linear HT specialization. Let $\mathcal W$ have tension $\mathcal T>0$ and charge $q$, and separate $\mathcal M_-$ from $\mathcal M_+$. Take time-first orientations $dt\wedge dr\wedge d\theta\wedge d\phi$ in the bulk and $dt\wedge d\theta\wedge d\phi$ on the wall, with the normal pointing from $\mathcal M_-$ to $\mathcal M_+$. [Brown–Teitelboim 1987](https://doi.org/10.1016/0370-2693(87)91190-7), [Kaloper, Eqs. (28), (34), (36)](https://arxiv.org/abs/2305.02349v2).

**[DERIVED HERE]** In the conventions of (1.1) the action is

$$S = \int_{\mathcal{M}\setminus\mathcal{W}}\left[\frac{1}{16\pi G}(R - 2\Lambda)\,\boldsymbol{\epsilon} + \frac{1}{8\pi G}\,\Lambda\,dA_3\right] - \frac{1}{8\pi G}\int_{\mathcal{W}} d^3\xi\sqrt{-\gamma}\,[K] - \mathcal{T}\int_{\mathcal{W}} d^3\xi\sqrt{-\gamma} - q\int_{\mathcal{W}}\iota^* A_3, \tag{3.1}$$
where $[K]=K_+-K_-$ and $\gamma_{ab}=g_{\mu\nu}\partial_aX^\mu\partial_bX^\nu$. **[ESTABLISHED]** Kaloper's dual variables are obtained after integration by parts. In his linear case $\Delta\Lambda_{\rm Kaloper}=M_{\rm Pl}^2\mathcal Q_{\mathcal A}/2$ and $\Lambda_{\rm here}=\Lambda_{\rm Kaloper}/M_{\rm Pl}^2$. Combining with (3.2) gives $q=M_{\rm Pl}^2\mathcal Q_{\mathcal A}/2$. **[RETRACTED: one extra power of $M_{\rm Pl}^2$ was inserted in converting the jump, 2026-12-07]** T2 formerly printed $q=M_{\rm Pl}^4\mathcal Q_{\mathcal A}/2$. [Kaloper, Eqs. (28), (34), (36)](https://arxiv.org/abs/2305.02349v2).

Varying **(3.1)** with respect to $A_3$: because the induced boundary orientation on $\partial\mathcal{M}_- = -\mathcal{W}$ has $\iota_{\partial_r}(dt\wedge dr\wedge d\theta\wedge d\phi) = -dt\wedge d\theta\wedge d\phi$, Stokes' theorem yields
$$d\Lambda = 0 \quad \text{on }\mathcal{M}_\pm, \qquad \Lambda_+ - \Lambda_- = 8\pi G q \quad \text{across }\mathcal{W}. \tag{3.2}$$
Thus $q > 0$ lowers the cosmological constant inside the bubble ($\Lambda_- < \Lambda_+$).

#### Theorem B1 (Exact Symplectic Splitting at Fixed Charge $q$) **[DERIVED HERE]**

*On a fixed Cauchy slice $\Sigma_t = \Sigma_- \cup_{\mathcal{S}_t} \Sigma_+$ intersected by a smooth closed membrane $\mathcal{S}_t = \mathcal{W}\cap\Sigma_t$ given by $r = R(t,\theta,\phi)$, with fixed quantized membrane charge $q$ ($\delta q = 0 \implies \delta\Lambda_+ = \delta\Lambda_- \equiv \delta\Lambda$), the combined HT + membrane-charge presymplectic 2-form splits identically:*
$$\Omega_{\Lambda + q + \mathrm{NG}} = \frac{1}{8\pi G}\,d\Lambda \wedge dT_{\mathrm{glob}} + \int_{\mathcal{S}_t} d^2\sigma\,\delta\Pi_i^{\mathrm{NG}}\wedge\delta X^i, \qquad T_{\mathrm{glob}} \equiv \int_{\Sigma_t} A_3. \tag{3.3}$$
*Every gauge-variant $\delta A_3 \wedge \delta R$ cross-term and every $\delta R \wedge \delta R$ term cancels pointwise identically on $S^2$.*

**Proof.** Fix the outer boundary data and use one smooth representative of $A_3$ near the wall, so both sides use the common pullback. Write $A_3|_{\Sigma_t}=f(r,\theta,\phi)\sin\theta\,dr\wedge d\theta\wedge d\phi$. With all components evaluated at the graph, the wall pullback is
$$\iota^*A_3=(A_{t\theta\phi}+\dot R f(R,\theta,\phi)\sin\theta
+A_{tr\phi}\partial_\theta R+A_{t\theta r}\partial_\phi R)\,dt\wedge d\theta\wedge d\phi.$$
The angular terms are independent of $\dot R$, so the charge coupling $-q\int_{\mathcal{W}}\iota^* A_3$ shifts the radial canonical momentum by $\pi_R^{(q)} = -q\,f(R,\theta,\phi)\sin\theta$. The total HT + charge presymplectic potential is therefore
$$\Theta_{\Lambda+q}(\delta) = \frac{\Lambda_-}{8\pi G}\int_{\Sigma_-}\delta A_3 + \frac{\Lambda_+}{8\pi G}\int_{\Sigma_+}\delta A_3 - q\int_{S^2} f(R,\theta,\phi)\sin\theta\,\delta R\,d\theta\,d\phi.$$
At fixed $q$, set $p_T=\Lambda_-/a$ and $p_+=p_T+q$. Varying the lower limit of the exterior integral gives $-f(R,\theta,\phi)\sin\theta\,\delta R$ in its density. Hence the displayed potential is exactly
$$\Theta_{\Lambda+q}=p_T\,\delta\int_\Sigma A_3+q\,\delta\int_{\Sigma_+}A_3.$$
The second term has zero exterior variation at fixed $q$. This cancels the moving-domain $\delta A_3\wedge\delta R$ terms pointwise. The two-parameter computation in §3 of the verifier implements the oriented jump, the graph pullback and this cancellation. Adding the mechanical Nambu–Goto potential gives (3.3).

**Scope.** Equation (3.3) is the presymplectic form of the displayed HT, charge and Nambu–Goto sectors before gravitational boundary terms and matching constraints are reduced. The Hamiltonian may depend on both sets of variables. **[RETRACTED: the partial presymplectic splitting does not establish a physical product after the metric and junction reduction, 2026-12-07]** The previous physical decoupling inference is withdrawn.

---

### 3.2 Exact Israel Junction Dynamics and Theorem B2 (No Stable Static Spherical Membrane)

Consider a spherical charged membrane $r = R(\tau)$ ($\tau$ = proper time on $\mathcal{W}$) separating a regular $\mathrm{dS}_4$ interior ($f_-(r) = 1 - H_-^2 r^2$, $M_- = 0$) from a Schwarzschild–de Sitter exterior ($f_+(r) = 1 - \frac{2GM_+}{r} - H_+^2 r^2$, $M_+ \ge 0$), with $\Delta H^2 \equiv H_+^2 - H_-^2 = \frac{8\pi G q}{3}$ and $\sigma \equiv 4\pi G\mathcal{T} > 0$. The Israel junction condition (Israel 1966, DOI `10.1007/BF02710419`; Blau–Guendelman–Guth 1987, DOI `10.1103/PhysRevD.35.1747`; Kaloper `2305.02349v2` Eqs. 34–35 **[ESTABLISHED]**) reads
$$\beta_- - \beta_+ = \sigma R, \qquad \beta_\pm \equiv \zeta_\pm\sqrt{f_\pm(R) + \dot{R}^2}, \qquad \zeta_\pm \in \{+1,-1\}. \tag{3.4}$$
Using $\beta_-^2 - \beta_+^2 = f_- - f_+ = \frac{2GM_+}{R} + \Delta H^2 R^2$ gives the exact algebraic solution
$$\beta_- = \frac{A}{R^2} + B R, \qquad \beta_+ = \frac{A}{R^2} + (B - \sigma)R, \qquad A \equiv \frac{G M_+}{\sigma} \ge 0, \qquad B \equiv \frac{1}{2}\!\left(\sigma + \frac{\Delta H^2}{\sigma}\right) \in \mathbb{R}. \tag{3.5}$$
Squaring $\beta_-$ yields the exact radial equation of motion and exterior mass formula **[DERIVED HERE]** (`T2_verify.py` §4):
$$\dot{R}^2 + V_{\mathrm{eff}}(R) = 0, \qquad V_{\mathrm{eff}}(R) \equiv 1 - H_-^2 R^2 - \left(\frac{A}{R^2} + B R\right)^2, \tag{3.6}$$
$$M_+(R,\dot{R}) = 4\pi\mathcal{T} R^2\,\zeta_-\sqrt{1 - H_-^2 R^2 + \dot{R}^2} - \frac{4\pi q}{3} R^3 - 8\pi^2 G\mathcal{T}^2 R^3. \tag{3.7}$$

**Vacuum bubble, $M_+=0$. [DERIVED HERE]** For $H_{\rm eff}>0$ the proper-time equation $\ddot R=H_{\rm eff}^2R$ together with the first integral and the signs of (3.5) gives
$$R(\tau)=R_0\cosh[H_{\rm eff}(\tau-\tau_0)],\qquad R_0=H_{\rm eff}^{-1},\qquad
H_{\rm eff}^2=H_-^2+\frac14\left(\sigma+\frac{\Delta H^2}{\sigma}\right)^2
=H_+^2+\frac14\left(\sigma-\frac{\Delta H^2}{\sigma}\right)^2. \tag{3.8}$$
The temporal Israel equation gives the acceleration on regular branches, with the vacuum trajectory continued smoothly through turning points. The constant radius $R_0$ solves the squared first integral by itself but fails the acceleration equation. The radius agrees with the published **[ESTABLISHED]** junction radius in Kaloper Eq. (42) and in the fixed-curvature probe limit gives $H_{\rm eff}^2\to H_0^2+q^2/(9\mathcal T^2)$. For positive $H_\pm^2$, $R_0\le\min(\ell_-,\ell_+)$, with equality on a side where its signed $\beta$ vanishes. For example, $\Delta H^2=\sigma^2$ gives exterior equality. On a branch lying in the chosen exterior static patch at the throat with $R_0<\ell_+$, the expanding trajectory reaches $R=\ell_+$ at proper time $R_0\operatorname{arccosh}(\ell_+/R_0)$ after the throat. [Kaloper, Eqs. (34)–(35), (42)](https://arxiv.org/abs/2305.02349v2).

#### Theorem B2 (Radial Instability of Physical Static Spherical Walls) **[DERIVED HERE]**

For pure positive tension with $M_-=0$, $H_-^2\ge0$, $H_+^2\ge0$ and $M_+\ge0$, a timelike wall static in the two static coordinate systems requires $V=V'=0$, $f_\pm(R_*)>0$ and the signs in the unsquared equation (3.4). Set $C=H_-^2+B^2$. The expanded $V=1-A^2/R^4-2AB/R-CR^2$ gives the exact identity
$$V''+\frac{2V'}R=-\frac{12A^2}{R^6}-6C.$$
Thus $V''(R_*)<0$ for either sign of $B$. The sole degenerate choice $A=C=0$ has $V=1$ and gives no trajectory. The proper-time equation $\ddot R=-V'/2$ gives $\delta\ddot R=-V''(R_*)\delta R/2$ on the regular static branch, so the static wall is radially unstable. The verifier also samples 63 roots of $V'=0$, with largest sampled curvature $-0.1200$. These are checks of the critical-point identity. The static conditions are imposed separately on physical solutions. **[ESTABLISHED]** Garriga–Megevand exhibit an unstable static critical wall with regular dS interior and SdS exterior. [Garriga–Megevand, §§II, V](https://arxiv.org/abs/hep-th/0404097).

**[RETRACTED: the $B\ge0$ proof missed cases with $H_-=g'=0$, signed horizon branches were unspecified, and the $M_->0$ scan was not reproducible in T2, 2026-12-07]** The curvature identity above replaces the case argument. The demonstrated radial result takes $M_-=0$.

**Stationary entropy comparison. [DERIVED HERE]** At fixed exterior radius $\ell_+$ and assigned positive mass $m$, the SdS cosmological-horizon series is $S_{\rm SdS}=\pi\ell_+^2/G-2\pi\ell_+m-2\pi Gm^2+O(G^2)$. A separate pure dS geometry with assigned $\delta\Lambda=6Gm/\ell_+^3$ matches the linear term and gives $S_{\rm dS}-S_{\rm SdS}=6\pi Gm^2+O(G^2)$. Assigning instead $\delta Q=m$ for the proposed $Q$ in §2.3 gives $\ell=\ell_+-Gm$ and a difference $3\pi Gm^2+O(G^2)$. **[RETRACTED: matching separate stationary series does not compute a wall evolution, and the vacuum-bubble branch already has $M_+=0$, 2026-12-07]** The earlier dynamical entropy interpolation is withdrawn.

---

### 3.3 Probe-Limit $\mathfrak{so}(1,4)$ Algebra, Normal Modes and Static-Patch Hamiltonian

To test T1 Theorems 2A, 2B, and 4 directly where the full $\mathrm{SO}_0(1,4)$ isometry group is unbroken by the background, take the probe limit $G \to 0$ at fixed $(q, \mathcal{T}, \ell)$ ($\Delta\Lambda = 8\pi G q \to 0$, fixed background $\mathrm{dS}_4(\Lambda_0)$ with $dA_3^{(0)} = \boldsymbol{\epsilon}^{(0)}$):
$$S_{\mathrm{mem}}[X] = -\mathcal{T}\int_{\mathcal{W}} d^3\xi\sqrt{-\gamma} - q\int_{\mathcal{W}}\iota^* A_3^{(0)}. \tag{3.9}$$
In ambient $\mathbb{R}^{1,4}$ ($-(X^0)^2 + \sum_{i=1}^4(X^i)^2 = \ell^2$), the $O(1,3)$-symmetric $\mathrm{dS}_3$ background membrane sits on the hyperplane $X^1 = \ell\cos\chi_0$ of radius $R_0 = \ell\sin\chi_0$, parametrized in time-first coordinates $(\eta, u, \theta, \phi)$ ($u = \chi_0$ on $\mathcal{W}$) by $X^0 = \ell\sin u\sinh\eta$, $X^1 = \ell\cos u$, $\vec{X}_\perp = \ell\sin u\cosh\eta\,\vec{n}(\theta,\phi)$, with background EOM
$$q = \frac{3\mathcal{T}}{\ell}\cot\chi_0 \iff H_{\mathrm{eff}}^2 \equiv \frac{1}{R_0^2} = \frac{1}{\ell^2} + \frac{q^2}{9\mathcal{T}^2}. \tag{3.10}$$

#### Theorem B3 (Charged Probe Moment Map on Closed Slices) **[DERIVED HERE]**

Fix $F_4^{(0)}=dA_3^{(0)}=\epsilon^{(0)}$ and vary the membrane on a closed spatial slice $S=\mathcal S_t\cong S^2$. This is the fixed-background variational problem (3.9). Under an infinitesimal Killing transformation $\xi$, the Wess–Zumino potential $-qX^*\iota_\xi A_3^{(0)}$ and the Noether boundary term $-qX^*(\omega_\xi+\iota_\xi A_3^{(0)})$ give the improved charge
$$Q_\xi=J_\xi+qI_\xi,\qquad J_\xi=\int_S p_\mu\,\xi^\mu(X),\qquad I_\xi=\int_S X^*\omega_\xi, \tag{3.11}$$
where $p_\mu$ is the kinetic Nambu–Goto momentum density. Define transgression of a $k$-form $\alpha$ by
$$\tau(\alpha)(v_1,\ldots,v_{k-2})=\int_S X^*\iota_{v_{k-2}}\cdots\iota_{v_1}\alpha.$$
At fixed background, the canonical potential is $\int_S p_\mu\delta X^\mu-q\,\tau(A_3^{(0)})$. Stokes on the closed sphere gives $\delta\tau(A_3^{(0)})=\tau(F_4^{(0)})$, so the kinetic-variable symplectic form is
$$\Omega=\Omega_{\rm cot}-q\,\tau(F_4^{(0)}),\qquad
\iota_{v_\xi}\Omega=-\delta J_\xi-q\,\tau(\iota_\xi F_4^{(0)})=-\delta Q_\xi.$$
Here $v_\xi$ is the cotangent lift of the action of $\xi$ on $X$, and the last equality follows from $d\omega_\xi=\iota_\xi F_4^{(0)}$.

The lifted isometries preserve the membrane constraints $p\cdot\partial_iX=0$ and $g^{-1}(p,p)+\mathcal T^2\det h_{ij}=0$, where $h_{ij}$ is the induced spatial metric. On the regular timelike constraint surface the lifted variations are tangent. The moment-map identity then makes $Q_\xi$ constant along null reparametrization directions, so the bracket descends to the regular probe quotient. Equivariance $\mathcal L_\eta\omega_\xi=\omega_{[\eta,\xi]}$ together with the cotangent lift gives $\{Q_\xi,Q_\eta\}=v_\eta Q_\xi=Q_{[\eta,\xi]}$ in the stated convention, with zero central term. Equivalently, the flux contribution to the bracket is
$$q\int_S X^*(\mathcal L_\eta\omega_\xi-\mathcal L_\xi\omega_\eta+\iota_\xi\iota_\eta F_4^{(0)})
=q\int_S X^*(\omega_{[\eta,\xi]}-d\,\iota_\xi\omega_\eta)
=qI_{[\eta,\xi]}.$$
The verifier checks $d\omega_\xi$, 100 Komar equivariance pairs and the canonical and flux contributions for each of the 45 distinct brackets. The closed-slice and constraint arguments supply the continuum reduction. **[RETRACTED: the old 45-pair test contained only the canonical brackets and omitted the flux term, 2026-12-07]** The former verification claim for the charged bracket has been replaced by the two contributions above.

On (3.10), the verifier computes the $B_1$ contribution $J_{B_1}=-4\pi\mathcal T\ell^3\sin^2\chi_0\cos\chi_0\cosh^3\eta$ and its cancellation against $qI_{B_1}$ using the membrane equation. The other nine generators form three vector triplets under the unbroken transverse $\mathrm{SO}(3)$. Their charges vanish on its invariant background. Perturbations can carry nonzero charges.

**[RETRACTED: the harmonic count gives linear Cauchy data and does not establish nonlinear closure or realization of 6D or 8D coadjoint orbits, 2026-12-07]** The original rigid and dipole orbit interpretations and the full-shape coadjoint-orbit claims are withdrawn. For a scalar normal perturbation, each real harmonic has two linear Cauchy data, giving $2(L_{\max}+1)^2$ data through degree $L_{\max}$. Four solutions in the $\ell=0,1$ sectors translate the background by broken isometries and represent collective coordinates. Higher normal harmonics describe changes of shape at linear order.

#### Theorem B4 (Probe Normal Modes and Static-Patch Energy Bound) **[DERIVED HERE]**

1. *Expanding **(3.9)** to second order in normal displacements $z = \phi(\eta,\theta,\phi)$ around the charged $\mathrm{dS}_3$ membrane **(3.10)** (`T2_verify.py` §6; cf. Garriga & Vilenkin 1991, DOI `10.1103/PhysRevD.44.1007`, and 1992, DOI `10.1103/PhysRevD.45.3469` **[ESTABLISHED]**) gives the exact quadratic action*
   $$S_{\mathrm{mem}}^{(2)}[\phi] = \frac{\mathcal{T}}{2}\int_{\mathrm{dS}_3} d^3\xi\sqrt{-\gamma^{(0)}}\left[-\gamma^{(0)ab}\partial_a\phi\,\partial_b\phi + 3 H_{\mathrm{eff}}^2\,\phi^2\right] \implies m_{\mathrm{eff}}^2 = -3 H_{\mathrm{eff}}^2 < 0, \tag{3.12}$$
   *The thin-wall mass $m_{\mathrm{eff}}^2 = -3 H_{\mathrm{eff}}^2$ is **[ESTABLISHED]** in Garriga & Vilenkin's covariant normal-displacement theory and reproduced here for the fixed-background 3-form coupling. It depends on $(q,\mathcal{T})$ through $H_{\mathrm{eff}}^2$. Decomposing $\phi(\eta,\Omega) = \sum_{\ell m}\phi_{\ell m}(\eta)Y_{\ell m}(\Omega)$ gives*
   $$\ddot\phi_{\ell m} + 2\tanh\eta\,\dot\phi_{\ell m} + \left(\frac{\ell(\ell+1)}{\cosh^2\eta} - 3\right)\phi_{\ell m} = 0. \tag{3.13}$$
   *The exact mode pairs and constant Wronskians $W_\ell \equiv \cosh^2\eta\,(\phi_\ell\dot{\tilde\phi}_\ell - \dot\phi_\ell\tilde\phi_\ell)$ verified in `T2_verify.py` §6 are:*
   - *$\ell = 0$ (broken boost $B_1$): $\phi_0^{\mathrm{gold}} = \sinh\eta$, $\tilde\phi_0 = 2\cosh\eta - \operatorname{sech}\eta$ ($W_0 = -1$); coefficient of $\phi_{00}$ in (3.13) at the throat $-3$.*
   - *$\ell = 1$ (broken rotations $R_{1i}$): $\phi_1^{\mathrm{gold}} = \cosh\eta$, $\tilde\phi_1 = \cosh\eta(\tanh\eta - \frac{1}{3}\tanh^3\eta)$ ($W_1 = +1$); coefficient at the throat $-1$.*
   - *$\ell = 2$ (quadrupole): $\phi_2^{\mathrm{dec}} = \operatorname{sech}^3\eta$, $\tilde\phi_2 = \operatorname{sech}^3\eta\big(\frac{3}{8}\eta + \frac{1}{4}\sinh 2\eta + \frac{1}{32}\sinh 4\eta\big)$ ($W_2 = +1$); coefficient at the throat $+3$ and a late growing solution $\tilde\phi_2\sim e^\eta$. In this variable the coefficient becomes negative when $\cosh\eta>\sqrt{\ell(\ell+1)/3}$.*
   *The linear broken Noether charges $Q_{B_1}^{(1)} \propto \cosh^2\eta(\cosh\eta\,\phi_0 - \sinh\eta\,\dot\phi_0)$ ($\ell = 0$) and $Q_{R_{1i}}^{(1)} \propto \cosh^2\eta(\sinh\eta\,\phi_{1i} - \cosh\eta\,\dot\phi_{1i})$ ($\ell = 1$) are exactly conserved on-shell (`T2_verify.py` §6).*

**[RETRACTED: symmetry displacements are collective data and the sign of the normal-mode coefficient is variable dependent and not tied to the ambient horizon, 2026-12-07]** The previous universal physical instability and horizon-triggered shape-growth claims are withdrawn. The growing late normal solution scales as $e^\eta$, the same order as the background wall radius $R_0\cosh\eta$. These probe checks leave the relative and nonlinear behavior of shape observables and the coupled metric–membrane spectrum open.

2. **Static energy. [DERIVED HERE]** In the static patch take $f(r)=1-r^2/\ell^2$ and the gauge $A_3^{(0)}=-r^3\sin\theta\,dt\wedge d\theta\wedge d\phi/3$, smooth at the origin. For an oriented timelike spherical wall at $0<R<\ell$, the charge contribution to the Legendre transform is $-4\pi q R^3/3$, and
   $$H_{\rm static}(R,P_R)=\sqrt{f(R)\left[(4\pi\mathcal T R^2)^2+f(R)P_R^2\right]}-\frac{4\pi q}{3}R^3
     \ \ge\ \min(0,-q V_\xi),\qquad V_\xi=\frac{4\pi}{3}\ell^3. \tag{3.14}$$
   The bound follows from the nonnegative Nambu–Goto energy and $0\le V(R)\le V_\xi$. The same argument applies to timelike radial graphs with the same orientation and interior volume. The endpoint values of $U(R)=H_{\rm static}(R,0)$ are limits $U(0)=0$ and $U(\ell)=-qV_\xi$. At $R_0=(\ell^{-2}+q^2/(9\mathcal T^2))^{-1/2}$, $U(R_0)=0$ for $q>0$ and $U(R_0)=8\pi|q|R_0^3/3$ for $q<0$. For $q=0$ the quoted $R_0$ lies at the patch endpoint. The stationary equation for $x=R/\ell$ is
   $$\frac{2-3x^2}{x\sqrt{1-x^2}}=\frac{q\ell}{\mathcal T},\qquad
   \frac{d}{dx}\frac{2-3x^2}{x\sqrt{1-x^2}}
   =\frac{x^2-2}{x^2(1-x^2)^{3/2}}<0.$$
   The left side runs from $+\infty$ to $-\infty$. Since the factor relating $U'$ to the difference of the two sides is positive in the patch, the sole interior stationary point is a maximum. **[RETRACTED: negative charge invalidates the former positive lower bound $-qV_\xi$ and the charge-independent zero at $R_0$, 2026-12-07]**

   **[RETRACTED: the critical static wall and its separatrices contradict the unconditional collapse-or-exit claim, and CLPW does not impose a stable membrane as an algebraic axiom, 2026-12-07]** At conserved energy the spherical probe moves on an allowed component $U(R)\le H_{\rm static}$. Turning points, critical separatrices and endpoints depend on energy, the sign of radial momentum and the static patch branch. For example, with energy above the barrier there is no interior turning point. An inward or outward initial velocity then selects the corresponding endpoint of the patch. **[ESTABLISHED]** A static worldline is part of CLPW's realization. [CLPW, §§2.1, 2.4](https://arxiv.org/abs/2206.10780v5).

---

### 3.4 Nucleation Exponents, Flux Lattices and Weyl Covariance

**[ESTABLISHED]** In the linear HT model, nucleation of one species changes the geometrical cosmological constant by a fixed step $\Lambda_+-\Lambda_-=8\pi Gq$. Use the signed vacuum branch $\beta_\pm$ from (3.5) with $A=0$. Then $\zeta_j(1-H_j^2R_0^2)^{3/2}=\beta_j^3$. **[DERIVED HERE]** Integrating the signed caps in Kaloper Eq. (37) gives the exponent for the parent $+$ and daughter $-$
$$B_{+\to-}=2\pi^2R_0^3\mathcal T+\frac{\pi}{2G}
\left(\frac{1-\beta_+^3}{H_+^2}-\frac{1-\beta_-^3}{H_-^2}\right). \tag{3.15}$$
[Kaloper, Eqs. (34)–(38)](https://arxiv.org/abs/2305.02349v2).

**Shared-saddle detailed balance. [ESTABLISHED]** Given a common classical dS/dS saddle, $B_{i\to j}=I_{\rm inst}-I_i=I_{\rm inst}+S_i$. Consequently (3.15) gives the published identity,
$$B_{-\to+}-B_{+\to-}=S_{\rm GH}(\Lambda_-)-S_{\rm GH}(\Lambda_+), \tag{3.16}$$
with $\beta'_+=-\beta_-$ and $\beta'_-=-\beta_+$ under reversal. The exponential part of the ratio is $e^{S_+-S_-}$. **[RETRACTED: the exact ratio of full rates also depends on fluctuation prefactors and rate normalizations, 2026-12-07]** The full expression includes $\mathcal P_{-\to+}/\mathcal P_{+\to-}$, left unspecified here. Equation (3.16) applies to the shared dS/dS saddle and leaves AdS terminals outside its scope. [Céspedes et al., Eqs. (1.1)–(1.4)](https://arxiv.org/abs/2307.13614v2), [Garriga, nucleation prefactors](https://arxiv.org/abs/hep-ph/9308280v1).

**Four scalings.** The verifier evaluates (3.15) under the following assumptions.

1. **Flat weak-gravity limit, Kaloper Eq. (38). [ESTABLISHED]** For fixed positive pressure difference $q=\Delta\rho_{\rm vac}>0$ and fixed $\mathcal T$, take $H_-^2=\varepsilon\to0$ with $H_+^2=\varepsilon+8\pi Gq/3$, then $G\to0$. On the small-cap branch the exponent approaches $27\pi^2\mathcal T^4/(2q^3)$. [Coleman–De Luccia](https://doi.org/10.1103/PhysRevD.21.3305), [Kaloper, Eq. (38)](https://arxiv.org/abs/2305.02349v2).
2. **Small parent curvature with vanishing step. [DERIVED HERE]** At fixed $G,\mathcal T$ and $0<\delta<1$, let $H_+^2=h^2$, $H_-^2=(1-\delta)h^2$, so $q=3\delta h^2/(8\pi G)\to0$. The parent-pole branch gives
   $$B=\frac{\pi}{Gh^2}-\frac{1}{8\pi G^3\mathcal T^2}+O(h^2), \tag{3.17}$$
   reproducing the constant in Kaloper's **[ESTABLISHED]** approximate Eq. (44) on this path. [Kaloper, Eqs. (41)–(44)](https://arxiv.org/abs/2305.02349v2).
3. **Small parent curvature at fixed positive step. [DERIVED HERE]** At fixed $G,\mathcal T,D_H=\Delta H^2>0$ and $0<Q_K=D_H/\sigma^2<1$, $H_-^2=h^2-D_H$ becomes negative before $h=0$. For the regular AdS daughter cap, $\beta_->0$, $\beta_+<0$ near the limit, and
   $$B=\frac{\pi}{Gh^2}-\frac{\pi(2-Q_K)}{G\sigma^2(1-Q_K)^2}+O(h^2).$$
   **[RETRACTED: the previous dS/dS substitution sent the charge to zero and did not reproduce the Eq. (44) constant at fixed positive step, 2026-12-07]** The finite term reduces to the Eq. (44) value as $Q_K\to0$.
4. **Probe weak gravity at fixed parent curvature. [DERIVED HERE]** Keep $H_+=H>0$, $q$ and $\mathcal T$ fixed with $H_-^2=H^2-8\pi Gq/3$. The two cap terms in parentheses in (3.15) agree at $G=0$ and their difference is $O(G)$. With $H=\mathcal T=q/(3\mathcal T)=1$ the computed limit is $\pi^2(3\sqrt2-4)>0$, finite. **[RETRACTED: a finite exponent at fixed nonzero $q$ and $H$ contradicts universal $e^{-c/G}$ suppression, 2026-12-07]** The example has a curvature gap tending to zero and is specific to the stated scaling. Semiclassical suppression as $\hbar\to0$ is a separate limit.

**Fixed offset and observable algebra.** Assume a fixed real HT offset $\Lambda_{\rm off}$ and independent integer flux numbers, with $\Lambda_{\boldsymbol n}=\Lambda_{\rm off}+\sum_i n_i\Delta\Lambda_i$ and $n_i\in\mathbb Z$. Each $\Delta\Lambda_i=8\pi Gq_i$ is fixed at the specified $G$. **[ESTABLISHED]** Kaloper uses the incommensurate two-species linear lattice in Eq. (47). Treating every integer label as available gives the arithmetic lattice. The physically reachable labels from an initial vacuum depend on allowed branches, rates and boundary conditions. **[RETRACTED: suppression in a limit and unequal de Sitter temperatures do not prove the required algebraic assumptions, 2026-12-07]** The earlier automatic flux superselection and direct application of T1 Eq. (2.10) are withdrawn. **[CONJECTURE]** A physical superselection result would require a reduced observable algebra in which flux spectral projections are central. For example, a stipulated block-diagonal algebra makes them central by definition. A kinematic algebra containing shifts may instead connect distinct labels. T1's intertwiner argument assumes common modular data and a restriction on off-diagonal entries, neither of which follows from the temperatures. [Kaloper, Eq. (47)](https://arxiv.org/abs/2305.02349v2), [P4-T1, §2.3](T1_zero_mode_no_go.md).

**Full Weyl obstruction. [ESTABLISHED]** If the clock energy $Q$ is pure point on a nonzero separable Hilbert space, full Weyl covariance would translate its spectral projections by every real shift. One eigenvector would generate an uncountable orthogonal family at distinct translated eigenvalues, even for a dense pure-point spectrum. The bilateral one-species flux shifts are Fourier dual to a circle, and two independent labels to a two-torus. Restriction to positive vacua or to a reachable subset can remove the bilateral shifts. The obstruction concerns the literal full real-line Weyl pair with pure-point energy. Periodic and approximate clocks and continuous HT offsets lie outside it. [CLPW, §2.4](https://arxiv.org/abs/2206.10780v5), [Galapon, §VII](https://arxiv.org/abs/quant-ph/9908033), [P4-T1, Theorem 3](T1_zero_mode_no_go.md).

**Vacuum labels and weights. [DERIVED HERE]** A nonzero unrestricted one-species step gives a ladder unbounded below in $\Lambda$. Its positive part at any fixed offset always has a least positive element. **[ESTABLISHED]** For two steps with irrational ratio, the integer linear lattice is dense, as in Kaloper's Eq. (47). The fractional parts of multiples of the ratio are dense modulo one, and the independent other integer supplies the integral part. There are then distinct positive levels tending to zero. **[DERIVED HERE]** For the proposed $Q$ of §2.3, along this sequence $Q\to-\infty$. On the entire positive arithmetic lattice with counting measure the candidate sum $\sum_{\Lambda_{\boldsymbol n}>0}\exp(3\pi/(G\Lambda_{\boldsymbol n}))$ diverges because its terms grow without bound along that sequence. The finite simulator example with offset $0.3$, steps $1$ and $\sqrt2$, $G=1$ and $|n_i|\le1000$ gives $\min\Lambda\simeq5.77\times10^{-4}$ and $\min(Q-Q_*)\simeq-72.12$. [Kaloper, Eq. (47), §6](https://arxiv.org/abs/2305.02349v2).

**[ESTABLISHED]** Kaloper treats negative-$\Lambda$ bubbles as dynamical sinks in his model, with collapse conditional on matter and reheating. Witten's tentative no-boundary sum for vacua with localized observers uses weights $e^{A_\alpha/(4G)-\beta_\alpha m}$. **[RETRACTED: neither a divergent candidate counting sum nor a decay exponent establishes an operator trace, factor type or a de Sitter boost on AdS, 2026-12-07]** A postulated product over independent finite factors has a center and permits independently normalized sector traces. Infinite total weight for a chosen trace on that product leaves the center intact. A physical trace and sector weights require the physical algebra and ensemble. [Kaloper, §6](https://arxiv.org/abs/2305.02349v2), [Witten, §4.2 and Eqs. (4.9)–(4.12)](https://arxiv.org/abs/2308.03663v3).

---

## 4. Scope of the Results

**[RETRACTED: the former overall verdict inferred a physical clock algebra and general dynamical or thermodynamic failure from model-specific calculations, 2026-12-07]**

**[DERIVED HERE]** The specified HT corner adds no independent higher multipoles. The isolated top form has the same local mode count, with a vanishing fixed-momentum quadratic energy magnitude on a shrinking tube. At fixed charge the direct $A_3$–embedding cross terms cancel. A regular-interior spherical positive-tension Israel wall supplies no radially stable static support. **[ESTABLISHED]** The probe normal variable has the known negative mass squared, and a pure-point flux energy cannot furnish the literal real-line Weyl pair. These are obstructions to the two specific implementations.

**[CONJECTURE]** A no-go covering all 4D $\Lambda$-driven observer clocks would need a physical reduced metric/HT algebra and boost action. Static-only couplings, finite corners, continuous HT offsets and nonminimal or stabilized defects remain outside the demonstrated obstructions.

---

## 5. Verified References

| Reference | Verified Identifier | Role in P4-T2 |
|---|---|---|
| Israel (1966), *Nuovo Cim. B* **44**, 1 | DOI `10.1007/BF02710419` | Thin-shell Israel junction conditions |
| Coleman & De Luccia (1980), *Phys. Rev. D* **21**, 3305 | DOI `10.1103/PhysRevD.21.3305` | Gravitational vacuum decay & flat-space bounce limit |
| Blau, Guendelman & Guth (1987), *Phys. Rev. D* **35**, 1747 | DOI `10.1103/PhysRevD.35.1747` | False-vacuum bubble junction dynamics in SdS |
| Brown & Teitelboim (1987), *Phys. Lett. B* **195**, 177 | DOI `10.1016/0370-2693(87)91190-7` | Dynamical neutralization of $\Lambda$ by charged membranes |
| Brown & Teitelboim (1988), *Nucl. Phys. B* **297**, 787 | DOI `10.1016/0550-3213(88)90559-7` | Historical follow-up. The referee verified the DOI and could not access its full text. |
| Henneaux & Teitelboim (1989), *Phys. Lett. B* **222**, 195 | DOI `10.1016/0370-2693(89)91251-3` | Covariant 4D HT unimodular action |
| Garriga & Vilenkin (1991), *Phys. Rev. D* **44**, 1007 | DOI `10.1103/PhysRevD.44.1007` | Covariant domain-wall perturbation theory ($m_{\mathrm{eff}}^2 = -3H_{\mathrm{eff}}^2$) |
| Garriga & Vilenkin (1992), *Phys. Rev. D* **45**, 3469 | DOI `10.1103/PhysRevD.45.3469` | Quantum fluctuations on domain walls and vacuum bubbles |
| Iyer & Wald (1994), *Phys. Rev. D* **50**, 846 | [`gr-qc/9403028v1`](https://arxiv.org/abs/gr-qc/9403028v1) | Covariant phase space and gravitational Noether 2-form |
| Donnelly & Freidel (2016) | [`1601.04744v2`](https://arxiv.org/abs/1601.04744v2) | Extended subregion phase space and corner edge modes |
| Speranza (2018) | [`1706.05061v2`](https://arxiv.org/abs/1706.05061v2) | Local phase space and edge modes in diffeomorphism-invariant theories |
| Jacobson & Visser (2019) | [`1812.01596v3`](https://arxiv.org/abs/1812.01596v3) | Variable-$\Lambda$ discussion and causal-diamond matter first law (§§3.3.3, 5.1) |
| Chandrasekaran, Longo, Penington & Witten (2022) | [`2206.10780v5`](https://arxiv.org/abs/2206.10780v5) | CLPW Type $\mathrm{II}_1$ static-patch observer algebra |
| Kaloper (2023) | [`2305.02349v2`](https://arxiv.org/abs/2305.02349v2) | Unimodular gravity with charged membranes: action (Eq. 28), junctions (Eqs. 34–35, 42), bounce (Eqs. 37–38, 44), incommensurate discretuum (Eq. 47) |
| Witten (2023) | [`2308.03663v3`](https://arxiv.org/abs/2308.03663v3) | Tentative no-boundary weights for vacua with localized observers (§4.2) |
| Fuentealba & Troncoso (2023) | [`2309.15923v2`](https://arxiv.org/abs/2309.15923v2) | $p$-form electrodynamics ($p\ge 0$) as edge modes of BF theory |
| Chen & Xu (2025) | [`2511.00622v3`](https://arxiv.org/abs/2511.00622v3) | Covariant $\mathrm{SO}_0(1,d)$ de Sitter observer QRF |
| Klinger, Kudler-Flam & Satishchandran (2026) | [`2601.07910v1`](https://arxiv.org/abs/2601.07910v1) | Horizon boost supertranslations, $\ell \ge 1$ multipole/binding observer requirements |
| Etkin & Rassouli (2026) | [`2601.07911v1`](https://arxiv.org/abs/2601.07911v1) | 2D Euclidean HT JT mixed boundary conditions and $(0+1)$-d $U(1)/\mathbb{R}$ boundary clock |
| Chandrasekaran & Flanagan (2026) | [`2601.07915v1`](https://arxiv.org/abs/2601.07915v1) | Metric null-surface corner edge modes and Type $\mathrm{II}_\infty$ subregion algebras |
| Bonifacio, Hinterbichler, Law & Lochab (2026) | [`2610.28719v1`](https://arxiv.org/abs/2610.28719v1) | EFT of $\mathrm{dS}_D$ horizon edge modes from metric diffeomorphism jets |

### Reproduction

Run from the repository root. The script writes JSON beside itself and sends its verification narration to stdout.

```bash
systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 \
  timeout 1800 nice -n 10 ionice -c3 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  uv run --no-project --with numpy --with scipy --with sympy python3 -u \
  "research_notes/Phase 4/T2_verify.py" > "research_notes/Phase 4/T2_verify_output.txt" 2>&1
nice -n 10 ionice -c3 bash tools/run_all_verify.sh
```

---

## Record updates T2F (for manager to merge)

### JOURNAL entry

- 2026-12-07 — **P4-T2**, base `8ae6b1a`. Tested the specified HT corner/worldtube and charged membrane routes in the T2 note and verifier.
- 2026-12-07 — **P4-T2R**, base `cc6cb6c`. The independent report exposed the wall sign flip, missing flux bracket, and overbroad dynamical and flux conclusions. [T2R](../../audit/T2R_review.md).
- 2026-12-07 — **P4-T2F**, base `447b086`. Corrected the action, charged bracket, membrane dynamics and flux limits, and marked retractions in the note. The seven capped T2 sections and nine repository checks passed. Files were the T2 note, verifier, stdout and JSON.

### HANDOVER Phase 4 table row

```markdown
| **P4-T2 / T2R / T2F escape routes around T1** | `research_notes/Phase 4/T2_escape_routes.md`, `T2_verify.py` and outputs, `audit/T2R_review.md` | **done.** [DERIVED HERE] Scoped HT corner/worldtube and minimal charged-membrane obstructions. Corrected Lorentzian wall sign, verified charged probe brackets, and found a finite fixed-curvature weak-gravity exponent. [ESTABLISHED] Pure-point flux excludes full Weyl covariance. [CONJECTURE] General 4D no-go. E-26 remains open. |
```

### ERRATA status note

- **E-26 — needs-new-work (2026-12-07). [DERIVED HERE]** The nonzero $S^4$ flux excludes a smooth global primitive and a single exact transition across $S^3$. The Lorentzian tube contributes $-2\pi(8\pi G)^2\kappa_bN_0r_0^2p_T^2$ and adds no independent HT pair in the specified reduction. Its fixed-momentum contribution vanishes in the shrinking limit. The Euclidean patching action, ensemble and any Legendre term still need a derivation.
