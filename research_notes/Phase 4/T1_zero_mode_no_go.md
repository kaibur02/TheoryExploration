# P4-T1: Structural and No-Go Theorems for a Global Henneaux–Teitelboim Zero-Mode Clock in 4D de Sitter

**Date:** 2026-12-07 | **T1F base commit:** `1d35d20`

**Verification:** [`T1_verify.py`](T1_verify.py), saved stdout [`T1_verify_output.txt`](T1_verify_output.txt), machine-readable summary [`T1_verify_results.json`](T1_verify_results.json).  
**Conventions:** $\hbar = c = 1$, metric signature $(-,+,+,+)$, $\kappa = \sqrt{32\pi G}$, volume 4-form $\boldsymbol{\epsilon} = \sqrt{-g}\,d^4x$, Iyer–Wald 2-form basis $\boldsymbol{\epsilon}_{\mu\nu} \equiv \frac{1}{2!}\epsilon_{\mu\nu\alpha\beta}\,dx^\alpha\wedge dx^\beta$ (with $\epsilon_{\mu\nu\alpha\beta} = \sqrt{-g}\,\tilde\epsilon_{\mu\nu\alpha\beta}$, $\tilde\epsilon_{0123} = +1$), background $\mathrm{dS}_4$ curvature $\Lambda_0 = 3/\ell^2 > 0$, $\beta_0 = 2\pi\ell$, $V_\xi = \frac{4\pi}{3}\ell^3$.  
**Claim labels:** **[ESTABLISHED]** (verified primary arXiv/DOI source checked directly), **[DERIVED HERE]** (proved analytically here and checked by computation with assertions in `T1_verify.py`), **[CONJECTURE]**.

---

## Executive Summary

Phases 1–3 proposed using the global Henneaux–Teitelboim (HT) zero mode as the observer clock in the Chandrasekaran–Longo–Penington–Witten (CLPW) de Sitter static-patch algebra. The referee review separates the results as follows. [P4-T1R review](../../audit/T1R_review.md).

1. **T1. Global background, Taub charge and spectator algebra.** **[ESTABLISHED]** The HT field equations and Iyer–Wald identity imply that a background de Sitter isometry changes the smooth background 3-form by an exact form. **[DERIVED HERE]** The closed-slice Killing fluxes vanish and the two signed boost fluxes cancel. At fixed background $\Lambda_0$, the explicit $\Lambda^{(1)},\Lambda^{(2)}$ terms disappear from the order-$\kappa^2$ global Taub charge in the homogeneous variable $h_{\rm phys}$. The raw fixed-slice clock remains gauge dependent. In a stipulated spectator product with trivial boost action on its HT factor, CLPW ergodicity leaves only the spectator algebra in the boost fixed point. **[CONJECTURE]** The physical reduced HT algebra realizes this tensor product or a direct integral with central $\Lambda$.
2. **T2. Full de Sitter action.** **[DERIVED HERE]** The nonzero $\mathfrak{so}(1,4)$ coadjoint-orbit dimensions are 6 and 8, using published Lorentz normal forms. An autonomous symplectic sector of dimension below six cannot carry a nontrivial infinitesimal action by Hamiltonians modulo constants. A semibounded Stone generator of an actual boost in a full strongly continuous unitary de Sitter action forces the representation to be trivial. A static-subgroup generator alone and an internal clock Hamiltonian commuting with de Sitter are outside both obstructions.
3. **T3. Operator domains.** **[ESTABLISHED]** The full Weyl law requires real-line spectrum, and the minimal momentum has deficiency indices $(1,0)$ on the left half-line and $(1,1)$ on a finite interval. **[DERIVED HERE]** The two HT orderings map to these operators. A separately stipulated full-line auxiliary coupling admits a finite-band CLPW corner.
4. **T4. Linear monopole selection.** **[DERIVED HERE]** A smooth rotation-invariant global primitive gives the signed right-hemisphere HT pairing on the round background. For a specified rotation-equivariant bulk extension, the pure linear $\delta\Lambda$ contribution vanishes on rotations and higher angular modes. The physical horizon charge requires the total constraint and a subregion variational principle.
5. **T5. Frozen bi-unimodular flow.** **[DERIVED HERE]** On Track G's assumed two-pair chart, with $\dot\eta=0$ and independent $X,K$ variations, the unit Killing lapse is non-Hamiltonian as recorded in E-55. The specified frozen flow is Hamiltonian exactly for $N=\beta f(X)$ on the product domain. Allowing $\eta$ to drift permits a Hamiltonian completion of the unit Killing rate. The full gravitational and quantum constraints remain open.

The scoped negatives close E-2 and E-9. The operator-domain result closes E-21. E-1 and E-55 remain open.

## 1. Precise Setup, Definitions, and Explicit Assumptions

### 1.1 Covariant Phase Space of 4D Henneaux–Teitelboim Unimodular Gravity **[ESTABLISHED]**

In the generally covariant Henneaux–Teitelboim (HT) formulation of 4D unimodular gravity **[ESTABLISHED]** (Henneaux & Teitelboim 1989, *Phys. Lett. B* **222**, 195–199, DOI `10.1016/0370-2693(89)91251-3`; differential-form conventions as in Jacobson & Visser `1812.01596` §3.3.3), the Lagrangian 4-form on a 4-manifold $\mathcal{M}$ is
$$\mathbf{L}_{\mathrm{HT}}[g, \Lambda, A_3, \psi] = \frac{1}{16\pi G}(R - 2\Lambda)\,\boldsymbol{\epsilon} + \frac{1}{8\pi G}\,\Lambda\,dA_3 + \mathbf{L}_{\mathrm{matter}}(g, \psi), \tag{1.1}$$
where $\Lambda(x)$ is a scalar field, $A_3$ is a 3-form gauge potential dual to the HT vector density $T^\mu = \frac{1}{3!}\tilde\epsilon^{\mu\nu\rho\sigma}A_{\nu\rho\sigma}$ ($dA_3 = (\partial_\mu T^\mu)\,d^4x$), and $\psi$ denotes matter fields. In addition to $\mathrm{Diff}(\mathcal{M})$, $\mathbf{L}_{\mathrm{HT}}$ is invariant under abelian 2-form gauge transformations
$$\delta_\alpha A_3 = d\alpha_2, \qquad \delta_\alpha g = 0, \qquad \delta_\alpha \Lambda = 0, \qquad \delta_\alpha \psi = 0. \tag{1.2}$$

Varying **(1.1)** yields **[ESTABLISHED]** (Iyer & Wald `gr-qc/9403028`; Jacobson & Visser `1812.01596` §3.3.3):
$$\delta\mathbf{L}_{\mathrm{HT}} = -\frac{1}{16\pi G}\big(G^{\mu\nu} + \Lambda g^{\mu\nu} - 8\pi G\,T^{\mu\nu}\big)\delta g_{\mu\nu}\,\boldsymbol{\epsilon} + \mathbf{E}_\psi\cdot\delta\psi + \frac{1}{8\pi G}\Big[\delta\Lambda\,(dA_3 - \boldsymbol{\epsilon}) - d\Lambda\wedge\delta A_3\Big] + d\boldsymbol{\Theta}_{\mathrm{HT}}(\delta), \tag{1.3}$$
giving the exact equations of motion
$$G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi G\,T_{\mu\nu}, \qquad dA_3 = \boldsymbol{\epsilon}, \qquad d\Lambda = 0, \qquad \mathbf{E}_\psi = 0, \tag{1.4}$$
and the presymplectic potential and current 3-forms
$$\boldsymbol{\Theta}_{\mathrm{HT}}(\delta) = \boldsymbol{\Theta}_{\mathrm{EH}}(\delta) + \boldsymbol{\Theta}_\Lambda(\delta) + \boldsymbol{\Theta}_{\mathrm{matter}}(\delta), \qquad \boldsymbol{\Theta}_\Lambda(\delta) = \frac{\Lambda}{8\pi G}\,\delta A_3, \tag{1.5}$$
$$\boldsymbol{\omega}_\Lambda(\delta_1, \delta_2) = \delta_1\boldsymbol{\Theta}_\Lambda(\delta_2) - \delta_2\boldsymbol{\Theta}_\Lambda(\delta_1) = \frac{1}{8\pi G}\big(\delta_1\Lambda\,\delta_2 A_3 - \delta_2\Lambda\,\delta_1 A_3\big). \tag{1.6}$$

On a connected closed Cauchy slice $\Sigma \cong S^3$ ($\partial\Sigma = \emptyset$), $d\Lambda = 0$ restricts $\Lambda$ to a single spatial constant and $H^3(S^3, \mathbb{R}) \cong \mathbb{R}$ implies that the fixed-slice data of $(A_3, \Lambda)$ modulo internal 2-form gauge are the canonical zero-mode pair **[ESTABLISHED]** (Henneaux & Teitelboim 1989):
$$T_{\mathrm{glob}}(\Sigma) \equiv \int_{\Sigma} A_3, \qquad p_T \equiv \frac{\Lambda}{8\pi G}, \qquad \Omega_\Lambda = \int_{\Sigma}\boldsymbol{\omega}_\Lambda = dp_T \wedge dT_{\mathrm{glob}}, \qquad \{T_{\mathrm{glob}}, p_T\} = 1 \iff \{T_{\mathrm{glob}}, \Lambda\} = 8\pi G. \tag{1.7}$$
Because Lorentzian global $\mathrm{dS}_4 \cong \mathbb{R}_\tau \times S^3$ has $H^4(\mathbb{R} \times S^3, \mathbb{R}) = 0$, the equation $dA_3^{(0)} = \boldsymbol{\epsilon}^{(0)}$ admits globally smooth solutions on $\mathbb{R} \times S^3$ (e.g., $A_3^{(0)} = \ell^4(\sinh\tau + \frac{1}{3}\sinh^3\tau)\sin^2\chi\sin\theta\,d\chi\wedge d\theta\wedge d\phi$).

In the Iyer–Wald decomposition **[ESTABLISHED]**, for a field-independent diffeomorphism generator $\xi^\mu$, the Noether current $\mathbf{J}_\xi^{\mathrm{HT}} = \boldsymbol{\Theta}_{\mathrm{HT}}(\mathcal{L}_\xi) - \iota_\xi\mathbf{L}_{\mathrm{HT}} = \mathbf{C}_\xi^{\mathrm{HT}} + d\mathbf{Q}_\xi^{\mathrm{HT}}$ splits off-shell by Cartan's identity (see the substitution below).
$$\mathbf{C}_\xi^{\mathrm{HT}} = \left[\frac{1}{8\pi G}\big(G^\mu{}_\nu + \Lambda\delta^\mu{}_\nu\big) - T^\mu{}_\nu\right]\xi^\nu\,\boldsymbol{\epsilon}_\mu - \frac{1}{8\pi G}\,d\Lambda \wedge \iota_\xi A_3, \tag{1.8}$$
$$\mathbf{Q}_\xi^{\mathrm{HT}} = \mathbf{Q}_\xi^{\mathrm{EH}} + \mathbf{Q}_\xi^{(\mathrm{top})} = -\frac{1}{16\pi G}\nabla^\mu\xi^\nu\,\boldsymbol{\epsilon}_{\mu\nu} + \frac{\Lambda}{8\pi G}\,\iota_\xi A_3 \qquad (\text{plus matter terms}). \tag{1.9}$$
*(Check: $\mathbf{J}_\xi^{(\mathrm{top})} = \frac{\Lambda}{8\pi G}(\mathcal{L}_\xi A_3 - \iota_\xi dA_3) = \frac{\Lambda}{8\pi G}d(\iota_\xi A_3) = d(\frac{\Lambda}{8\pi G}\iota_\xi A_3) - \frac{1}{8\pi G}d\Lambda\wedge\iota_\xi A_3$.)*

### 1.2 Linearized Gravity on $\mathrm{dS}_4$ and All 10 $\mathrm{SO}_0(1,4)$ Taub Constraints **[ESTABLISHED]**

Embed $\mathrm{dS}_4$ in $\mathbb{R}^{1,4}$ with $\eta = \mathrm{diag}(-1,1,1,1,1)$ as $-(X^0)^2 + \sum_{i=1}^4 (X^i)^2 = \ell^2$ ($\Lambda_0 = 3/\ell^2 > 0$). In global coordinates $(\tau, \chi, \theta, \phi)$ with $\chi \in [0,\pi]$, $\theta \in [0,\pi]$, $\phi \in [0,2\pi)$:
$$ds^2_{(0)} = \ell^2\big(-d\tau^2 + \cosh^2\tau\,(d\chi^2 + \sin^2\chi\,d\Omega_2^2)\big), \qquad \sqrt{-g^{(0)}} = \ell^4\cosh^3\tau\sin^2\chi\sin\theta. \tag{1.10}$$
The connected isometry group is the 10-dimensional simple Lie group $\mathrm{SO}_0(1,4)$, generated by 4 boosts $B_b = M_{0b}$ ($b = 1,\dots,4$) and 6 spatial rotations $R_{ab} = M_{ab}$ ($1 \le a < b \le 4$). The right static patch $P_R$ ($X^1 > |X^0|$) intersects the $\tau = 0$ Cauchy slice $S^3$ in the hemisphere $\Sigma_R = \{\chi \in [0, \pi/2]\}$, bounded by the bifurcation 2-sphere $\mathcal{B} = \{\tau = 0, \chi = \pi/2\} \cong S^2$; the antipodal left static patch $P_L$ intersects $\tau = 0$ in $\Sigma_L = \{\chi \in [\pi/2, \pi]\}$, so $S^3 = \Sigma_R \cup_{\mathcal{B}} \Sigma_L$ with $\partial\Sigma_R = +\mathcal{B}$ and $\partial\Sigma_L = -\mathcal{B}$. The static-patch boost Killing vector normalized to proper time along the center worldline $\chi = 0$ is
$$\xi_{\mathrm{static}} \equiv \frac{1}{\ell} B_1 = \frac{1}{\ell}\big(\cos\chi\,\partial_\tau - \sin\chi\tanh\tau\,\partial_\chi\big), \tag{1.11}$$
which is future-directed timelike on $P_R$, past-directed timelike on $P_L$, and vanishes on $\mathcal{B}$.

Expanding around vacuum $\mathrm{dS}_4$ in $\kappa = \sqrt{32\pi G}$ (De Vuyst, Eccles, Höhn & Kirklin `2411.19931` §§2.4, 5.2; Chen & Xu `2511.00622` §§1, 5; Higuchi 1991, DOIs `10.1088/0264-9381/8/11/009`, `10.1088/0264-9381/8/11/010` **[ESTABLISHED]**):
$$g_{\mu\nu} = g^{(0)}_{\mu\nu} + \kappa h_{\mu\nu} + \frac{1}{2}\kappa^2 k_{\mu\nu} + O(\kappa^3), \qquad \Lambda = \Lambda_0 + \kappa\Lambda^{(1)} + \frac{1}{2}\kappa^2\Lambda^{(2)} + O(\kappa^3), \tag{1.12}$$
with $O(\kappa^0)$ matter fields $\psi$ (so $8\pi G T_{\mu\nu} = \frac{1}{4}\kappa^2 T^{(0)}_{\mu\nu} + O(\kappa^3)$), integrability of a linearized solution $(h_{\mu\nu}, \psi)$ on the compact Cauchy slice $S^3$ requires the vanishing of all **10 second-order Taub (linearization-instability) charges** (`2411.19931v3` Eqs. (2.15), (2.17)–(2.20)) **[ESTABLISHED]**. Write $G_2[h,h]$ for the coefficient of $\kappa^2$ with $k=0$ in (1.12), which is half the second derivative denoted $G^{(2)}$ by De Vuyst et al. Their $-2G^{(2)}$ then equals $-4G_2$. In pure Einstein gravity with fixed $\Lambda_0$ ($\Lambda^{(1)} = \Lambda^{(2)} = 0$), these are
$$\mathcal{Q}_\xi^{\mathrm{Taub}}[h, \psi] = \int_{S^3} \big(-4 G_2{}^\alpha{}_\nu[h, h] + T^{(0)\alpha}{}_\nu[\psi]\big)\xi^\nu\,\boldsymbol{\epsilon}^{(0)}_\alpha = 0 \qquad \forall\,\xi \in \mathfrak{so}(1,4). \tag{1.13}$$
For $\xi = \xi_{\mathrm{static}}$, the total matter+graviton boost generator splits as $H_{\mathrm{bulk}} \equiv \mathcal{Q}_{\xi_{\mathrm{static}}}^{\mathrm{Taub}} = H_R - H_L$, which upon quantization on the Bunch–Davies Hilbert space $\mathcal{H}_0$ equals $\beta_0^{-1} H_{\mathrm{mod}}$, where $H_{\mathrm{mod}} = -\ln\Delta_{\Psi_{\mathrm{dS}}}$ is the modular Hamiltonian of the static-patch Type $\mathrm{III}_1$ QFT+graviton algebra $\mathcal{A}_0$ **[ESTABLISHED]** (CLPW `2206.10780` §§2.2–2.4).

### 1.3 What "Observer Clock" Means in CLPW **[ESTABLISHED]**

In CLPW (`2206.10780` §§2.4, 2.6, 3, Eqs. (20)–(25), (57)–(60); Witten `2112.12828` §3.1 **[ESTABLISHED]**), an **observer clock** turning the Type $\mathrm{III}_1$ static-patch algebra $\mathcal{A}_0$ into a Type $\mathrm{II}_1$ factor consists of:
1. A quantum degree of freedom $(\mathcal{H}_{\mathrm{obs}}, \mathcal{A}_{\mathrm{obs}})$ with a self-adjoint Hamiltonian $H_{\mathrm{obs}}$ that is **bounded below** (e.g., $H_{\mathrm{obs}} = q \ge 0$ on $\mathcal{H}_{\mathrm{obs}} = L^2(\mathbb{R}_+)$);
2. A non-trivial **additive coupling** to the static-patch boost constraint, $\widehat{H} = H_{\mathrm{bulk}} + H_{\mathrm{obs}}$ (arising physically because the localized observer sits in $P_R$ and *not* symmetrically in $P_L$, so its energy contributes to $H_R$ without canceling against $H_L$);
3. Prior to imposing the spectral lower bound $q \ge 0$, a **conjugate clock time** $p = -i\,d/dq$ on the unconstrained dilation $L^2(\mathbb{R}_q)$ that shifts linearly under $H_{\mathrm{obs}}$ ($e^{i t H_{\mathrm{obs}}} p e^{-i t H_{\mathrm{obs}}} = p - t$), allowing bulk operators to be gravitationally dressed as $e^{i p H_{\mathrm{bulk}}} a e^{-i p H_{\mathrm{bulk}}}$ to form the Type $\mathrm{II}_\infty$ crossed product $\mathcal{A}_{\mathrm{cr}} = (\mathcal{A}_0 \bar\otimes \mathcal{B}(L^2(\mathbb{R})))^{H_{\mathrm{bulk}} + q} = \mathcal{A}_0 \rtimes_\sigma \mathbb{R}$;
4. **Spectral projection** by $\Pi_+ = \mathbf{1}_{[0,\infty)}(q) \in \mathcal{A}_{\mathrm{cr}}$, yielding the compressed Type $\mathrm{II}_1$ algebra $\widehat{\mathcal{A}} = \Pi_+ \mathcal{A}_{\mathrm{cr}} \Pi_+ = (\mathcal{A}_0 \bar\otimes \mathcal{B}(L^2(\mathbb{R}_+)))^{\widehat H}$ with finite trace $\mathrm{Tr}(\Pi_+) < \infty$ (via the Takesaki weight $\int_0^\infty \beta_0 dq\,e^{-\beta_0 q} = 1$).

### 1.4 Explicit Assumptions

- **(A1) Bulk modular data.** The static-patch algebra $\mathcal A_0$ on $\mathcal H_0$ is a Type $\mathrm{III}_1$ factor with nontrivial boost flow $\sigma_t=\operatorname{Ad}(e^{itH_{\rm bulk}})$ and scalar fixed point. Ergodicity is a hypothesis on the chosen action. CLPW establish the observer-free scalar fixed point in their setup. **[ESTABLISHED]** [CLPW, §§2.3–2.4](https://arxiv.org/abs/2206.10780v5).
- **(A2) Global classical setup.** Smooth HT fields and smooth 2-form gauge transformations on $\mathbb{R}\times S^3$, with $d\Lambda=0$ and no membranes or subregion boundaries in the global charge calculation.
- **(A3) Perturbation scheme.** Vacuum $\mathrm{dS}_4(\Lambda_0)$ at zeroth order, matter starting at order $\kappa^0$ in the stress tensor, and the compact-slice integrability constraints of (1.12). The operator fixed-point model below imposes the boost and can be further restricted by other constraints.
- **(A4) Stipulated spectator model.** Hold $\Lambda_0$ fixed in the bulk background. Add a spectator algebra $\mathcal A_{\rm HT}$ on which the boost acts as the identity, so that the total action on $\mathcal A_0\bar\otimes\mathcal A_{\rm HT}$ is $\sigma_t\otimes{\rm id}$. If one models a fluctuating HT pair, $\Lambda_0$ is a background parameter. Restriction to an exact $\Lambda$ eigenspace cannot retain an operator shifting that eigenvalue. The variable-background models of §2.3 have their own explicit hypotheses.
- **(A4′) Stipulated subregion coupling.** For §4 only, posit a single-patch coupling $C=H_{\rm bulk}+Q(\hat\Lambda)$ or use $X(\hat\Lambda)$ in the corresponding modular units. This is a separate postulate about the bulk and clock action.

---

## 2. Theorem 1: Background lemma, classical Taub identity and conditional algebra

### 2.1 Background lemma and fixed-slice gauge dependence

### Lemma 1.1 (Exact Komar-Potential Pure-Gauge Identity on $\mathrm{dS}_4$) **[ESTABLISHED]**

*For every $\mathrm{dS}_4$ Killing vector $\xi \in \mathfrak{so}(1,4)$, define the globally smooth 2-form*
$$\boldsymbol{\omega}_\xi \equiv -\frac{8\pi G}{\Lambda_0}\,\mathbf{Q}_\xi^{\mathrm{EH}} = \frac{1}{2\Lambda_0}\,\nabla^\mu\xi^\nu\,\boldsymbol{\epsilon}^{(0)}_{\mu\nu}. \tag{2.1}$$
*Then everywhere on $\mathrm{dS}_4$:*
$$d\boldsymbol{\omega}_\xi = +\iota_\xi\boldsymbol{\epsilon}^{(0)}, \tag{2.2}$$
*and therefore, on-shell of the HT volume equation $dA_3^{(0)} = \boldsymbol{\epsilon}^{(0)}$, the Lie derivative of $A_3^{(0)}$ along **every** $\mathrm{dS}_4$ isometry is an exact 3-form (an infinitesimal 2-form gauge transformation **(1.2)**):*
$$\mathcal{L}_\xi A_3^{(0)} = d\big(\boldsymbol{\omega}_\xi + \iota_\xi A_3^{(0)}\big) \qquad \forall\,\xi \in \mathfrak{so}(1,4). \tag{2.3}$$

**Proof.** On vacuum $\mathrm{dS}_4$, $R_{\mu\nu}^{(0)} = \Lambda_0 g_{\mu\nu}^{(0)}$, $R^{(0)} = 4\Lambda_0$, and $\mathbf{L}_{\mathrm{EH}+\Lambda_0} = \frac{R^{(0)} - 2\Lambda_0}{16\pi G}\boldsymbol{\epsilon}^{(0)} = +\frac{\Lambda_0}{8\pi G}\boldsymbol{\epsilon}^{(0)}$. Because $\xi$ is a background Killing vector ($\mathcal{L}_\xi g^{(0)} = 0$), $\boldsymbol{\Theta}_{\mathrm{EH}}(\mathcal{L}_\xi) = 0$, while on-shell $\mathbf{C}_\xi^{\mathrm{EH}+\Lambda_0} = 0$. Hence the Iyer–Wald Noether identity $\mathbf{J}_\xi^{\mathrm{EH}+\Lambda_0} = \boldsymbol{\Theta}_{\mathrm{EH}}(\mathcal{L}_\xi) - \iota_\xi\mathbf{L}_{\mathrm{EH}+\Lambda_0} = \mathbf{C}_\xi^{\mathrm{EH}+\Lambda_0} + d\mathbf{Q}_\xi^{\mathrm{EH}}$ reduces identically to
$$d\mathbf{Q}_\xi^{\mathrm{EH}} = -\frac{\Lambda_0}{8\pi G}\,\iota_\xi\boldsymbol{\epsilon}^{(0)} \implies d\!\left(-\frac{8\pi G}{\Lambda_0}\mathbf{Q}_\xi^{\mathrm{EH}}\right) = +\iota_\xi\boldsymbol{\epsilon}^{(0)}.$$
By Cartan's magic formula and $dA_3^{(0)} = \boldsymbol{\epsilon}^{(0)}$, $\mathcal{L}_\xi A_3^{(0)} = \iota_\xi dA_3^{(0)} + d(\iota_\xi A_3^{(0)}) = \iota_\xi\boldsymbol{\epsilon}^{(0)} + d(\iota_\xi A_3^{(0)}) = d(\boldsymbol{\omega}_\xi + \iota_\xi A_3^{(0)})$. The Iyer–Wald and HT inputs used here are given by the primary sources. [Iyer–Wald](https://arxiv.org/abs/gr-qc/9403028), [Jacobson–Visser, §3.3.3](https://arxiv.org/abs/1812.01596v3).

All 40 exterior-derivative components of **(2.2)** across all 10 $\mathfrak{so}(1,4)$ Killing vectors are verified symbolically to zero residual in `T1_verify.py` §1. $\blacksquare$

### Lemma 1.2 (Closed-slice background pairing and opposite hemisphere shifts) **[DERIVED HERE]**

*On every closed Cauchy slice $\Sigma \cong S^3$ of global $\mathrm{dS}_4$ and for every $\xi \in \mathfrak{so}(1,4)$:*
1. $\displaystyle\int_{\Sigma} \iota_\xi\boldsymbol{\epsilon}^{(0)} = 0$ *and* $\displaystyle\Omega_\Lambda(\delta, \mathcal{L}_\xi) = \int_{\Sigma}\boldsymbol{\omega}_\Lambda(\delta, \mathcal{L}_\xi) = 0$ *for every linearized on-shell variation $\delta$.*
2. *The pair **(1.7)** evaluated on the background is an infinitesimal $\mathrm{SO}_0(1,4)$ singlet:* $\mathcal{L}_\xi \Lambda = 0$ *and* $\mathcal{L}_\xi T_{\mathrm{glob}} = 0$.
3. *Splitting $S^3 = \Sigma_R \cup_{\mathcal{B}} \Sigma_L$ at $\tau = 0$, the half-patch volumes $T_R = \int_{\Sigma_R} A_3$ and $T_L = \int_{\Sigma_L} A_3$ satisfy $T_{\mathrm{glob}} = T_R + T_L$, while their difference $T_{\mathrm{diff}} \equiv \frac{1}{2}(T_R - T_L)$ lies in the **gauge kernel** of $\Omega_\Lambda$ and shifts purely by a 2-form gauge transformation under $\xi_{\mathrm{static}}$:*
   $$\mathcal{L}_{\xi_{\mathrm{static}}} T_R = +\int_{\mathcal{B}}\boldsymbol{\omega}_{\xi_{\mathrm{static}}} = +V_\xi = +\frac{4\pi}{3}\ell^3, \qquad \mathcal{L}_{\xi_{\mathrm{static}}} T_L = -V_\xi, \qquad \mathcal{L}_{\xi_{\mathrm{static}}} T_{\mathrm{glob}} = 0. \tag{2.4}$$

**Proof.** Integrating **(2.2)** over $\Sigma \cong S^3$ with $\partial\Sigma = \emptyset$ yields $\int_\Sigma \iota_\xi\boldsymbol{\epsilon}^{(0)} = \int_\Sigma d\boldsymbol{\omega}_\xi = 0$ by Stokes' theorem (also verified directly by 3D integration over $S^3$ for all 10 Killing vectors in `T1_verify.py` §1). Since $d\Lambda = 0 \implies \mathcal{L}_\xi\Lambda = 0$, **(1.6)** and **(2.3)** give
$$\Omega_\Lambda(\delta, \mathcal{L}_\xi) = \frac{\delta\Lambda}{8\pi G}\int_\Sigma \mathcal{L}_\xi A_3^{(0)} = \frac{\delta\Lambda}{8\pi G}\int_\Sigma d\big(\boldsymbol{\omega}_\xi + \iota_\xi A_3^{(0)}\big) = 0,$$
and $\mathcal{L}_\xi T_{\mathrm{glob}} = \int_\Sigma \mathcal{L}_\xi A_3^{(0)} = 0$. For (3), since $\delta\Lambda$ is spatially constant on connected $S^3$, $\Omega_\Lambda = \frac{1}{8\pi G}\,d\Lambda \wedge d(T_R + T_L)$ is independent of $dT_{\mathrm{diff}}$. Under a 2-form gauge transformation $\delta_\alpha A_3 = d\alpha_2$ with $\int_{\mathcal{B}}\alpha_2 = c$, Stokes' theorem on $\partial\Sigma_R = +\mathcal{B}$ and $\partial\Sigma_L = -\mathcal{B}$ gives $\delta_\alpha T_R = +c$, $\delta_\alpha T_L = -c$, $\delta_\alpha T_{\mathrm{glob}} = 0$. By **(2.3)** and $\xi_{\mathrm{static}}|_{\mathcal{B}} = 0$, $\mathcal{L}_{\xi_{\mathrm{static}}} A_3^{(0)} = d\alpha_2^{(\xi_{\mathrm{static}})}$ with $\int_{\mathcal{B}}\alpha_2^{(\xi_{\mathrm{static}})} = \int_{\mathcal{B}}\boldsymbol{\omega}_{\xi_{\mathrm{static}}} = +\frac{4\pi}{3}\ell^3 = +V_\xi$ (`T1_verify.py` §1). These opposite shifts are internal 2-form gauge shifts on the smooth global background. A subregion boundary prescription can change which gauge transformations are allowed at the cut. $\blacksquare$

**[RETRACTED: the background gauge identity does not determine the reduced action on the perturbed fixed-slice clock, 2026-12-07]** The earlier inference that the raw perturbed pair is a reduced singlet, that its brackets with all Taub charges vanish, or that the physical algebra has central $\Lambda$ is withdrawn.

**[DERIVED HERE]** For a fixed closed slice, $\delta_\alpha T_\Sigma=\int_\Sigma d\alpha_2=0$. A generic normal diffeomorphism gives $\delta_\zeta T_\Sigma=\int_\Sigma\iota_\zeta\epsilon$ by Cartan's identity. At first order, for a fixed background Killing field before compensating gauge or choosing a relational slice, $\delta_\xi T_\Sigma^{(1)}=\int_\Sigma\iota_\xi\delta\epsilon$. For example, take $h=\mathcal L_\zeta g_0$ with $\zeta=\tau\cos\chi\,\partial_\tau$ near $\tau=0$ and a smooth time cutoff away from the slice. There $\delta\epsilon=\cos\chi\,\epsilon_0$, giving boost flux $4\pi\ell^3\int_0^\pi\cos^2\chi\sin^2\chi\,d\chi=\pi^2\ell^3/2$. The fixed-slice counterexample is checked in §1 of the verifier.

### 2.2 Lemma 1.3 (Explicit second-order Taub charge at fixed $\Lambda_0$) **[DERIVED HERE]**

In (1.12) define $a=\Lambda^{(1)}/\Lambda_0$ and write
$$h_{\mu\nu}=h^{\rm phys}_{\mu\nu}-a\,g^{(0)}_{\mu\nu}. \tag{2.5}$$
The variable $h^{\rm phys}$ solves the homogeneous linearized Einstein equation $E^{(1)}[h^{\rm phys}]=0$. In that variable the pointwise identity and global Taub charge are
$$G_2[h,h]+\Lambda^{(1)}h=G_2[h^{\rm phys},h^{\rm phys}]-\frac{(\Lambda^{(1)})^2}{\Lambda_0}g^{(0)}, \tag{2.6}$$
$$C_\xi^{\rm tot}=\int_{S^3}\big(-4G_2{}^\alpha{}_\nu[h^{\rm phys},h^{\rm phys}]+T^{(0)\alpha}{}_\nu\big)\xi^\nu\boldsymbol{\epsilon}^{(0)}_\alpha=0. \tag{2.7}$$
The explicit multipliers $\Lambda^{(1)},\Lambda^{(2)}$ drop out for all ten Killing fields at this order. This identity is at fixed $\Lambda_0$ and leaves the reduced symplectic form and the reduced status of $T_\Sigma$ open.

**Proof.**
*(1)* For any constant $c > 0$ and any metric $g_{\mu\nu}$, Christoffel symbols $\Gamma^\rho_{\mu\nu}[c g] = \Gamma^\rho_{\mu\nu}[g]$ are strictly scale-invariant, so $R_{\mu\nu}[c g] = R_{\mu\nu}[g]$, $R[c g] = c^{-1}R[g]$, and $G_{\mu\nu}[c g] = G_{\mu\nu}[g]$. Setting $c(\kappa) = 1 - \kappa a$ with $a \equiv \Lambda^{(1)}/\Lambda_0$ and $g(\kappa) = g^{(0)} + \kappa h^{\mathrm{phys}}$, we have $c(\kappa)g(\kappa) = g^{(0)} + \kappa h + \frac{1}{2}\kappa^2(-2 a h^{\mathrm{phys}})$. Expanding the exact identity $G_{\mu\nu}[c(\kappa)g(\kappa)] = G_{\mu\nu}[g(\kappa)]$ to order $\kappa^2$ gives
$$G_{2\mu\nu}[h, h] + G^{(1)}_{\mu\nu}[-a h^{\mathrm{phys}}] = G_{2\mu\nu}[h^{\mathrm{phys}}, h^{\mathrm{phys}}].$$
Since $G^{(1)}_{\mu\nu}[h^{\mathrm{phys}}] = -\Lambda_0 h^{\mathrm{phys}}_{\mu\nu}$, the second term is $+a\Lambda_0 h^{\mathrm{phys}}_{\mu\nu} = +\Lambda^{(1)} h^{\mathrm{phys}}_{\mu\nu}$. Moving it to the right and adding $\Lambda^{(1)} h_{\mu\nu} = \Lambda^{(1)} h^{\mathrm{phys}}_{\mu\nu} - a\Lambda^{(1)} g^{(0)}_{\mu\nu}$ cancels $\Lambda^{(1)} h^{\mathrm{phys}}_{\mu\nu}$ identically, proving **(2.6)**. (Verified component-by-component on an explicit propagating 4D transverse-traceless graviton wave in `T1_verify.py` §2, where $G_2[h^{\mathrm{phys}}, h^{\mathrm{phys}}] \neq 0$.)

*(2)* Because the $A_3$ equation of motion $d\Lambda = 0$ holds to all orders in $\kappa$, the topological constraint term $-\frac{1}{8\pi G}d\Lambda\wedge\iota_\xi A_3$ in **(1.8)** vanishes identically at every order. For the metric equation $E_{\mu\nu} \equiv G_{\mu\nu} + \Lambda g_{\mu\nu} - \frac{1}{4}\kappa^2 T_{\mu\nu} = 0$, the background and first-order equations $E^{(0)}_{\mu\nu} = 0$ and $E^{(1)}_{\mu\nu} = 0$ hold on-shell (note $G^{(1)}[-a g^{(0)}] = 0$, so $E^{(1)}_{\mu\nu}[h] + \Lambda^{(1)} g^{(0)}_{\mu\nu} = E^{(1)}_{\mu\nu}[h^{\mathrm{phys}}] = 0$). Therefore, at order $\kappa^2$, all contractions involving $E^{(0)}$ or $E^{(1)}$ with perturbed $g^{\alpha\mu}$ or $\boldsymbol{\epsilon}_\alpha$ vanish, leaving solely $g^{(0)\alpha\mu} E^{(2)}_{\mu\nu}\xi^\nu\boldsymbol{\epsilon}^{(0)}_\alpha = 0$, where by **(2.6)**:
$$E^{(2)}_{\mu\nu} = E^{(1)}_{\mu\nu}\!\left[\tfrac{1}{2}k\right] + G_{2\mu\nu}[h^{\mathrm{phys}}, h^{\mathrm{phys}}] - \frac{1}{4}T^{(0)}_{\mu\nu} + \left(\frac{1}{2}\Lambda^{(2)} - \frac{(\Lambda^{(1)})^2}{\Lambda_0}\right)g^{(0)}_{\mu\nu}.$$
Multiplying by $-4$, raising $\mu$ with $g^{(0)\alpha\mu}$, contracting with $\xi^\nu\boldsymbol{\epsilon}^{(0)}_\alpha$, and integrating over closed $S^3$: the linear term $E^{(1)\alpha}{}_\nu[\frac{1}{2}k]\xi^\nu\boldsymbol{\epsilon}^{(0)}_\alpha = d\mathbf{B}_\xi[\frac{1}{2}k]$ integrates to $0$ by Stokes' theorem (`2411.19931v3` Eq. (2.15) **[ESTABLISHED]**), and the cosmological-constant term $\left(-2\Lambda^{(2)} + 4(\Lambda^{(1)})^2/\Lambda_0\right)\int_{S^3}\iota_\xi\boldsymbol{\epsilon}^{(0)}$ vanishes identically by Lemma 1.2! This gives (2.7). The verifier computes (2.6) on a nontrivial planar TT wave and the ten signed background fluxes separately.

**Patch boundary term.** **[ESTABLISHED]** For a linear variation $p$ with the background boost $\xi$ and bifurcation cut held fixed, the integrated linearized Einstein term is the oriented Iyer–Wald charge $\int_{\partial\Sigma}(\delta_p Q_\xi^{\rm EH}-\iota_\xi\Theta_{\rm EH}(p))$. At $\mathcal B$, $\xi=0$, so only $\delta_p Q_\xi^{\rm EH}$ contributes. The single-patch first law with future-directed unit central Killing time has sign $-T_{\rm GH}\delta(A/4G)=\delta H_{\rm matter}+V_\xi\delta\Lambda/(8\pi G)$. [Jacobson–Visser, Eq. (5.2)](https://arxiv.org/abs/1812.01596v3), [De Vuyst et al., Eqs. (2.15), (2.17)](https://arxiv.org/abs/2411.19931v3).

For $\Lambda^{(1)}=0$, take $p=\kappa^2 k/2$ and $\delta\Lambda=\kappa^2\Lambda^{(2)}/2$. In the linear response to the order-$\kappa^2$ source, with its quadratic metric and matter parts denoted $H_R,H_L$ in future-directed conventions, this gives
$$-T_{\rm GH}\,\delta_p(A_{\mathcal B}/4G)=H_R+\frac{V_\xi}{8\pi G}\delta\Lambda,\qquad
-T_{\rm GH}\,\delta_p(A_{\mathcal B}/4G)=H_L+\frac{V_\xi}{8\pi G}\delta\Lambda. \tag{2.8}$$
Here $\delta_p A_{\mathcal B}$ is the first differential of the area at the fixed cut applied to $p$. **[RETRACTED: the linear boundary charge of $k/2$ omits terms quadratic in $h$ and terms from moving the cut, 2026-12-07]** The earlier identification with the full second-order perturbed area is withdrawn. **[DERIVED HERE]** With the global Killing vector $\xi_{\rm static}$, the two oriented cut charges cancel, and the explicit $\delta\Lambda$ terms are proportional to the computed signed fluxes $+V_\xi,-V_\xi$. The global cancellation follows without any convention for a full second-order area. §2 of the verifier also checks the sign in (2.8) for a uniform linear rescaling.

### 2.3 Conditional algebra comparisons

1. **[DERIVED HERE]** In (A4), the boost generator is stipulated to be $H_{\rm bulk}\otimes 1$. The fixed point is
   $$(\mathcal A_0\bar\otimes\mathcal A_{\rm HT})^{\sigma\otimes{\rm id}}=\mathcal A_0^\sigma\bar\otimes\mathcal A_{\rm HT}=\mathbb C\,1\bar\otimes\mathcal A_{\rm HT}\quad\text{under (A1)}. \tag{2.9}$$
   The spectator product has no dressed copy of the static-patch matter algebra in this fixed point. A surviving HT conjugate in the spectator factor would still obstruct centrality of its momentum there.
2. **[DERIVED HERE]** Take a measurable decomposable algebra over $(\mathcal I,\mu)$, with factor fibers $\mathcal A_0(\lambda)$ and measurable fiberwise boost unitaries $e^{it(H_{\rm bulk}(\lambda)+f(\lambda))}$. With scalar fixed points almost everywhere, its boost fixed point is $L^\infty(\mathcal I,\mu)$. For any stipulated measurable decomposable family of factors, including dressed factors if independently constructed, the center of the direct integral is $L^\infty(\mathcal I,\mu)$.
3. **[DERIVED HERE]** For a countable family with pairwise distinct rates $\beta_j^{-1}$, use one common $\mathcal A_0$ satisfying (A1) and the same modular implementer $H_{\rm mod}$ in every block. Allow off-diagonal entries only in $\mathcal A_0$. With $C=\bigoplus_j\beta_j^{-1}H_{\rm mod}$,
   $$(\mathcal A_0\bar\otimes\mathcal B(\ell^2(\{j\})))^C=\mathbb C\,1\otimes\ell^\infty(\{j\}). \tag{2.10}$$

**Proof.**
*(1)* By the stipulation (A4), $U_t \equiv e^{i t C_{\xi_{\mathrm{static}}}^{\mathrm{tot}}} = e^{i t H_{\mathrm{bulk}}} \otimes \mathbf{1}_{\mathcal{H}_{\mathrm{HT}}}$. Let $X \in (\mathcal{A}_0 \bar\otimes \mathcal{A}_{\mathrm{HT}})^C$. For every normal linear functional $\phi \in (\mathcal{A}_{\mathrm{HT}})_*$, the Tomiyama right slice map $R_\phi : \mathcal{A}_0 \bar\otimes \mathcal{A}_{\mathrm{HT}} \to \mathcal{A}_0$ satisfies $e^{i t H_{\mathrm{bulk}}} R_\phi(X) e^{-i t H_{\mathrm{bulk}}} = R_\phi(U_t X U_t^*) = R_\phi(X)$ for all $t \in \mathbb{R}$. By ergodicity **(A1)**, $R_\phi(X) \in \mathcal{A}_0^{H_{\mathrm{bulk}}} = \mathbb{C}\cdot\mathbf{1}_{\mathcal{H}_0}$, so $R_\phi(X) = c(\phi)\,\mathbf{1}_{\mathcal{H}_0}$ for a scalar $c(\phi) \in \mathbb{C}$. Fix any normal state $\psi_0 \in (\mathcal{A}_0)_*$ ($\psi_0(\mathbf{1}) = 1$) and set $b \equiv L_{\psi_0}(X) \in \mathcal{A}_{\mathrm{HT}}$ using the left slice map. Then for all $\phi \in (\mathcal{A}_{\mathrm{HT}})_*$, $\phi(b) = (\psi_0 \otimes \phi)(X) = \psi_0(R_\phi(X)) = c(\phi)$. Hence for every pair of normal functionals $\psi \in (\mathcal{A}_0)_*$, $\phi \in (\mathcal{A}_{\mathrm{HT}})_*$:
$$(\psi \otimes \phi)(X) = \psi(R_\phi(X)) = c(\phi)\,\psi(\mathbf{1}) = \psi(\mathbf{1})\,\phi(b) = (\psi \otimes \phi)(\mathbf{1}_{\mathcal{H}_0} \otimes b).$$
Because normal product functionals separate points of $\mathcal{A}_0 \bar\otimes \mathcal{A}_{\mathrm{HT}}$, $X = \mathbf{1}_{\mathcal{H}_0} \otimes b$. This gives (2.9) under (A1). In general set $B=\mathcal A_0^\sigma$. Every right slice of an invariant element lies in $B$, hence the element commutes with $B'\otimes 1$. It also commutes with $1\otimes\mathcal A_{\rm HT}'$, giving membership in $B\bar\otimes\mathcal A_{\rm HT}$ by the tensor commutation theorem. The reverse inclusion is fixed pointwise.

*(2)* The scalar fiber shifts cancel in unitary conjugation. Fixed elements are fiberwise fixed almost everywhere, using a countable dense set of times and strong continuity. Central elements in the decomposable factor algebra are exactly fiberwise scalars.

*(3)* For (2.10), write $X = (X_{jk})$ with $X_{jk} \in \mathcal{A}_0$. Commutation with $e^{i t C}$ gives $e^{i t H_{\mathrm{mod}}/\beta_j} X_{jk} e^{-i t H_{\mathrm{mod}}/\beta_k} = X_{jk}$ for all $t \in \mathbb{R}$. Therefore $X_{jk}^* X_{jk} = e^{i t H_{\mathrm{mod}}/\beta_k}(X_{jk}^* X_{jk})e^{-i t H_{\mathrm{mod}}/\beta_k} \in \mathcal{A}_0^{H_{\mathrm{mod}}} = \mathbb{C}\mathbf{1}$, and similarly $X_{jk} X_{jk}^* \in \mathbb{C}\mathbf{1}$. If $X_{jk} \neq 0$ for some $j \neq k$ ($\beta_j \neq \beta_k$), then $W \equiv \|X_{jk}\|^{-1} X_{jk} \in \mathcal{A}_0$ is unitary and satisfies
$$W^*\sigma_{t/\beta_j}(W) = W^* e^{i t H_{\mathrm{mod}}/\beta_j} W e^{-i t H_{\mathrm{mod}}/\beta_j} = e^{i t (\beta_k^{-1} - \beta_j^{-1}) H_{\mathrm{mod}}} \in \mathcal{A}_0 \qquad \forall\,t \in \mathbb{R},$$
since $\sigma_s(\mathcal{A}_0) = \mathcal{A}_0$. Because $\beta_k^{-1} \neq \beta_j^{-1}$, this forces $e^{i s H_{\mathrm{mod}}} \in \mathcal{A}_0$ for all $s \in \mathbb{R}$. Since $e^{i s H_{\mathrm{mod}}}$ commutes with $H_{\mathrm{mod}}$, ergodicity **(A1)** forces $e^{i s H_{\mathrm{mod}}} \in \mathbb{C}\mathbf{1}$ for all $s$, contradicting non-triviality of $H_{\mathrm{mod}}$ on the Type $\mathrm{III}_1$ factor $\mathcal{A}_0$. Thus $X_{jk} = 0$ for all $j \neq k$, and $X_{jj} \in \mathcal{A}_0^{H_{\mathrm{mod}}} = \mathbb{C}\mathbf{1}$, proving **(2.10)**. (A finite-dimensional matrix-algebra verification of the off-diagonal intertwiner vanishing is checked in `T1_verify.py` §2.)

§2 of the verifier computes product and decomposable fixed-point examples, and a distinct-rate block comparison. The finite-dimensional bulk example has a nonscalar centralizer, so the scalar conclusion in (2.9) and (2.10) uses the analytic ergodicity hypothesis. A larger intertwiner space can contain off-diagonal invariants. For example, in the standard modular representation the projection onto an invariant cyclic vector intertwines any two rescalings, and the hypothesis $X_{jk}\in\mathcal A_0$ excludes that projection in the ergodic nontrivial case.

**[CONJECTURE]** The physical HT algebra realizes a spectator product or a decomposable factor family with $\Lambda$ generating its center. This needs reduced or gauge-fixed canonical variables, a specified slicing and perturbative scaling of the HT pair, and the induced action of the constraints on the HT algebra. **[ESTABLISHED]** Witten compares vacua with different effective $\Lambda$ using localized observers and proposes a common entropy normalization. [Witten, §§2, 3.1, 4.2](https://arxiv.org/abs/2308.03663v3).

---

## 3. Theorem 2: Symplectic Coadjoint-Orbit and Unitary Boost-Spectrum Obstructions for Full $\mathrm{SO}_0(1,4)$

### Theorem 2A (Autonomous symplectic sector with a full infinitesimal de Sitter action) **[DERIVED HERE]**

Let $(M,\omega)$ be a connected symplectic sector with an action of $\mathfrak g=\mathfrak{so}(1,4)$ defined intrinsically on $M$. Here an infinitesimal **Hamiltonian** action requires globally defined Hamiltonians $H_\xi$ generating the action vector fields. A **projective** Hamiltonian action means a Lie algebra homomorphism into $C^\infty(M)/\mathbb R$ with the Poisson bracket, so chosen linear representatives can have a constant bracket defect. Apply the argument componentwise for disconnected $M$, with locally constant defects. If $\dim M<6$, the action is trivial.

**[ESTABLISHED]** The bracket defect is a Lie algebra 2-cocycle by the Jacobi identity. Whitehead vanishing $H^2(\mathfrak g,\mathbb R)=0$ allows a shift by constants to obtain an infinitesimally equivariant moment map $\mu$. Perfectness, equivalently $H^1(\mathfrak g,\mathbb R)=0$, fixes the remaining constants. These statements start with Hamiltonians. Completeness and group equivariance require an integrated action. §3 of the verifier computes both cohomology dimensions. [Chevalley–Eilenberg, §§21, 24](https://doi.org/10.1090/S0002-9947-1948-0024908-8).

**Orbit dimensions.** **[RETRACTED: seven rank cases describe families with continuous parameters, 2026-12-07]** The earlier count of seven conjugacy classes is withdrawn.

**[ESTABLISHED]** The Lorentz normal form in ambient dimension five splits a Lorentzian 3-plane and a spacelike rotation plane. The former block is zero, a boost, a spatial rotation or a size-three null block. This decomposition accounts for mixed blocks. [Mars–Peón-Nieto, Theorem 2.6 and §3](https://arxiv.org/abs/2012.11999).

**[DERIVED HERE]** Identify adjoint and coadjoint orbits with the nondegenerate Killing form. In the table $a,b,c$ are real, with nonzero coefficients where indicated. These are continuous normal-form families for dimension counting. Magnitudes can distinguish orbits, and signs may split connected-group classes.

| Block form | Condition | Centralizer dimension | Orbit dimension |
|---|---|---:|---:|
| $aB_1$ | $a\ne0$ | 4 | 6 |
| $aB_1+bR_{23}$ | $ab\ne0$ | 2 | 8 |
| $bR_{12}$ | $b\ne0$ | 4 | 6 |
| $bR_{12}+cR_{34}$ | $b\ne0,\ c=\pm b$ | 4 | 6 |
| $bR_{12}+cR_{34}$ | $bc\ne0,\ b^2\ne c^2$ | 2 | 8 |
| $a(B_1+R_{12})$ | $a\ne0$ | 4 | 6 |
| $a(B_1+R_{12})+bR_{34}$ | $ab\ne0$ | 2 | 8 |

For a boost or null block, the internal centralizer in the Lorentzian 3-plane has dimension one. The orthogonal 2-plane supplies one more. Its zero block permits two mixed maps into the one-dimensional kernel of the 3-plane block. A nonzero orthogonal rotation has disjoint complex spectrum from the 3-plane boost or null block, so the mixed maps vanish. A single spatial rotation commutes with the Lorentz algebra on its 3D kernel. Two distinct nonzero frequencies have one commuting rotation per plane, and equal absolute frequencies define an orthogonal complex structure with spatial centralizer $\mathfrak u(2)$. §3 checks commutator ranks in the parameter families, including both relative signs at equal absolute frequencies. The minimum nonzero orbit dimension is six, attained by a pure boost. The published real nilpotent minimum also equals six. **[ESTABLISHED]** [Okuda, Table 1](https://arxiv.org/abs/1402.6796).

For any $p\in M$, infinitesimal equivariance gives $d\mu_p(\xi_M(p))=\operatorname{ad}^*_\xi\mu(p)$ up to the action convention. If $\mu(p)\ne0$, this image contains the orbit tangent space of dimension at least six. Thus $\mu=0$ when $\dim M<6$, and every action vector field vanishes. The dimension test applies to an autonomous 2D HT or 4D Track G sector only if it is asked to carry the full action intrinsically. For comparison, §3 computes a two-dimensional boost orbit in $\mathfrak{so}(1,2)^*$.

### Theorem 2B (Quantum Unitary Boost-Spectrum Obstruction) **[DERIVED HERE]**

*Let $U : \mathrm{SO}_0(1,d) \to \mathcal{U}(\mathcal{H})$ ($d \ge 2$) be **any** strongly continuous unitary representation on a Hilbert space $\mathcal{H}$, and let $\hat B_1$ be the self-adjoint Stone generator of the static-patch boost $U(\exp(t B_1)) = e^{i t \hat B_1}$. Then:*
1. *(Exact spectral symmetry):* $\mathrm{spec}(\hat B_1) = -\mathrm{spec}(\hat B_1)$.
2. *(No semi-bounded boost generator):* If $\hat B_1$ is bounded **either below or above**, then $\hat B_1 = 0$ and $U$ is the **trivial representation** ($U(g) = \mathbf{1}_{\mathcal{H}}$ for all $g \in \mathrm{SO}_0(1,d)$).

**Proof.** Inside the connected subgroup $\mathrm{SO}_0(1,2) \subseteq \mathrm{SO}_0(1,d)$ generated by $\{B_1, B_2, R_{12}\}$, set $E_\pm \equiv B_2 \pm R_{12}$. Direct calculation (`T1_verify.py` §4) gives the exact identities
$$\mathrm{Ad}\!\big(\exp(\pi R_{12})\big)(B_1) = -B_1, \qquad [B_1, E_\pm] = \pm E_\pm, \qquad [E_+, E_-] = 2 B_1, \qquad \mathrm{Ad}\!\big(\exp(s E_\pm)\big)(B_1) = B_1 \mp s E_\pm \quad (s \in \mathbb{R}). \tag{3.3}$$
*(1)* Setting $V_\pi \equiv U(\exp(\pi R_{12})) \in \mathcal{U}(\mathcal{H})$, the first identity implies $V_\pi e^{i t \hat B_1} V_\pi^{-1} = e^{-i t \hat B_1}$ for all $t \in \mathbb{R}$, hence $V_\pi \hat B_1 V_\pi^{-1} = -\hat B_1$ as self-adjoint operators, so $\mathrm{spec}(\hat B_1) = -\mathrm{spec}(\hat B_1)$.

*(2)* Suppose $\hat B_1$ is bounded below ($\hat B_1 \ge c$) or above ($\hat B_1 \le C$). By (1), $\hat B_1$ is bounded **both** above and below, so $\|\hat B_1\| = M < \infty$. Setting $W_s \equiv U(\exp(s E_+)) \in \mathcal{U}(\mathcal{H})$, the identity $W_s e^{i t \hat B_1} W_s^{-1} = e^{i t (\hat B_1 - s \hat E_+)}$ implies that on the dense Gårding domain $\mathcal{D}_G \subset \mathcal{H}$ of smooth vectors,
$$s\,\hat E_+ \psi = \big(\hat B_1 - W_s \hat B_1 W_s^{-1}\big)\psi \qquad \forall\,\psi \in \mathcal{D}_G,\; s \in \mathbb{R}\setminus\{0\}.$$
Because $W_s$ is **unitary**, $\|W_s \hat B_1 W_s^{-1}\| = \|\hat B_1\| = M$, so for every $\psi \in \mathcal{D}_G$ and every $s \neq 0$:
$$\|\hat E_+ \psi\| \le \frac{2 M}{|s|}\,\|\psi\| \xrightarrow{|s|\to\infty} 0.$$
Hence $\hat E_+ = 0$. The identical argument with $E_-$ gives $\hat E_- = 0$. Since $[E_+, E_-] = 2 B_1$, $\hat B_1 = 0$ on $\mathcal{D}_G$ and hence everywhere. Because $\mathfrak{so}(1,d)$ ($d \ge 2$) is simple and $\ker(dU)$ is a non-zero ideal containing $B_1$, $\ker(dU) = \mathfrak{so}(1,d)$, so $U(g) = \mathbf{1}_{\mathcal{H}}$ for all $g \in \mathrm{SO}_0(1,d)$. $\blacksquare$

§4 computes the adjoint identities that enter this proof. The spectral step uses Stone's theorem and the dense smooth-vector domain. The matrix example there checks why unitarity matters: a defining-representation boost has finite matrix norm, and conjugation by a null rotation does not preserve it.

**Scope of 2A and 2B.** A generator of the static subgroup alone and an internal clock Hamiltonian commuting with the full de Sitter action are outside these obstructions. In particular, the bounded-above HT multiplication energies $Q$ and $X$ are excluded only as nontrivial Stone generators of an actual boost in a full unitary action. The 2A dimension bound concerns the autonomous symplectic sector, allowing the possibility that the full action mixes that sector with other variables.

**[ESTABLISHED]** Chen–Xu construct a Type II algebra with an ideal group-valued frame $L^2(G)$, $G=\mathrm{SO}_0(1,d)$. Left multiplication implements the full de Sitter action. Right multiplication by the reference boost translates the observer's proper-time coordinate and commutes with the left action. A spectral restriction on the right clock is discussed as a further proposal; the ideal frame construction does not implement a positive-energy Type $\mathrm{II}_1$ clock. [Chen–Xu, §§3, 5–6](https://arxiv.org/abs/2511.00622v3).

---

## 4. Theorem 3: Pauli / Deficiency-Index Obstruction on the Positive-$\Lambda$ HT Hilbert Space (Closing E-21)

Now grant the relaxed ad-hoc subregion assumption **(A4′)** (using the static time subgroup and postulating $H_{\mathrm{HT}} = Q(\hat\Lambda)$ or $X(\hat\Lambda)$ on $\mathcal{H}_{\mathrm{HT}} = L^2(\mathbb{R}_+, d\Lambda)$). Track A Theorems A.1–A.2 constructed the classical symplectomorphisms $(\tau, Q)$ with $Q(\Lambda) = Q_* - \sqrt{3}/(G\sqrt{\Lambda}) \in (-\infty, Q_*)$ and $(\tilde s, X)$ with $X(\Lambda) = -3\pi/(G\Lambda) \in (-\infty, 0)$, and asserted formal Weyl-ordered commutators $[\hat\tau_{\mathrm{formal}}, Q(\hat\Lambda)] = i$, $[\hat{\tilde s}_{\mathrm{formal}}, X(\hat\Lambda)] = i$. ERRATA **E-21** flagged that bounded-above spectra preclude a Weyl representation. The domain computation fixes the scope of that obstruction.

### Theorem 3 (Published operator theory and its application to the two HT orderings)

1. **[ESTABLISHED]** *(Full Weyl translation):* Let $\hat H$ be any self-adjoint operator on a non-zero Hilbert space $\mathcal{H}$ whose spectrum is a proper subset $\mathrm{spec}(\hat H) \subsetneq \mathbb{R}$ (in particular $Q(\hat\Lambda)$ with spectrum $(-\infty, Q_*]$, $X(\hat\Lambda)$ with spectrum $(-\infty, 0]$, or any IR-cut-off restriction $[Q_{\min}, Q_*]$ or $[-S_{\max}, 0]$). There exists **no** self-adjoint operator $\hat\tau$ on $\mathcal{H}$ obeying the Weyl canonical commutation relation (corresponding to $[\hat\tau, \hat H] = +i$, i.e. $e^{i s \hat H}\hat\tau e^{-i s \hat H} = \hat\tau + s$)
   $$e^{i s \hat H} e^{i u \hat\tau} e^{-i s \hat H} = e^{+i s u} e^{i u \hat\tau} \qquad \forall\,s, u \in \mathbb{R}. \tag{4.1}$$
2. **[DERIVED HERE]** *(HT coordinate change):* The unitary map $U_K : L^2(\mathbb{R}_+, d\Lambda) \to L^2((-\infty, Q_*), dy)$ defined by $(U_K^{-1}\psi)(\Lambda) = \sqrt{\frac{V_\xi(\Lambda)}{8\pi G}}\,\psi(Q(\Lambda))$ transforms the Weyl-ordered symmetric differential operator $\hat\tau_{\mathrm{formal}} = \frac{1}{2}(V_\xi(\hat\Lambda)^{-1}\hat T + \hat T V_\xi(\hat\Lambda)^{-1})$ (with $\hat T = 8\pi i G\,\partial_\Lambda$, domain $C_c^\infty(\mathbb{R}_+)$) into $A_0 = i\,\frac{d}{dy}$ on $C_c^\infty(-\infty, Q_*)$. **[ESTABLISHED]** Its von Neumann deficiency indices are
   $$(n_+, n_-) = (1, 0), \tag{4.2}$$
   so $\hat\tau_{\mathrm{formal}}$ admits **no self-adjoint extension whatsoever** on $L^2(\mathbb{R}_+, d\Lambda)$. The identical result $(n_+, n_-) = (1, 0)$ holds for the modular clock $\hat{\tilde s}_{\mathrm{formal}}$ mapped to $i\,d/dX$ on $(-\infty, 0)$.
3. **[ESTABLISHED]** *(Finite-interval extensions):* Restricting to an IR-cut-off band $\Lambda \in [\Lambda_{\min}, \infty)$ ($Q \in [Q_{\min}, Q_*]$, width $L = Q_* - Q_{\min} > 0$) changes the deficiency indices to $(n_+, n_-) = (1, 1)$, yielding a $U(1)$ family of self-adjoint extensions $\hat\tau_\theta$ ($\psi(Q_*) = e^{i\theta}\psi(Q_{\min})$). However, every $\hat\tau_\theta$ has **discrete** spectrum $\{-\frac{2\pi n + \theta}{L} : n \in \mathbb{Z}\}$ and generates periodic wrapping $y \mapsto (y - u) \bmod L$ rather than real translation, violating $e^{i u \hat\tau_\theta} Q e^{-i u \hat\tau_\theta} = Q-u$. **[DERIVED HERE]** For $0<u<L$ the difference of the multiplication functions is exactly $L$ on the wrapped subinterval and zero elsewhere.

**[ESTABLISHED]** The Weyl spectral-translation condition and the momentum extension classification are standard (Galapon `quant-ph/9908033`, §VII; Bonneau–Faraut–Valent `quant-ph/0103153`, §§5.2–5.3). The HT-specific Jacobian and application are computed in `T1_verify.py` §5.

**Proof.**
*(1)* Rewriting **(4.1)** yields $e^{i u \hat\tau} e^{i s \hat H} e^{-i u \hat\tau} = e^{i s(\hat H - u)}$ for all $s, u \in \mathbb{R}$, hence $e^{i u \hat\tau} \hat H e^{-i u \hat\tau} = \hat H - u\cdot\mathbf{1}$. Since unitary conjugation preserves the spectrum, $\mathrm{spec}(\hat H) - u = \mathrm{spec}(\hat H)$ for every $u \in \mathbb{R}$. Because $\mathrm{spec}(\hat H) \neq \emptyset$, this forces $\mathrm{spec}(\hat H) = \mathbb{R}$, contradicting $\mathrm{spec}(\hat H) \subsetneq \mathbb{R}$.

*(2)* Since $dQ/d\Lambda = V_\xi(\Lambda)/(8\pi G) > 0$, $Q$ is a diffeomorphism $(0,\infty) \xrightarrow{\sim} (-\infty, Q_*)$. The square-root Jacobian makes $U_K$ unitary. Direct symbolic differentiation (`T1_verify.py` §5) verifies $U_K \hat\tau_{\mathrm{formal}} U_K^{-1}\psi = i\psi'$. Both original HT commutators are formal identities on the common domain $C_c^\infty(0,\infty)$. Under the reflection $x=Q_*-y$, $i\,d/dy$ maps to $-i\,d/dx$ on $(0,\infty)$. The minimal closure has zero trace at the finite endpoint. The adjoint $A_0^* = i\,d/dy$ acts on $H^1(-\infty, Q_*)$, and its deficiency subspaces $\ker(A_0^* \mp i) = \{\psi \in L^2(-\infty, Q_*) : i\psi' = \pm i\psi\}$ are spanned by $\psi_\pm(y) = e^{\pm y}$. Direct integration (`T1_verify.py` §5) gives
$$\|\psi_+\|^2 = \int_{-\infty}^{Q_*} e^{2y}\,dy = \frac{1}{2}e^{2 Q_*} < \infty \implies n_+ = 1, \qquad \|\psi_-\|^2 = \int_{-\infty}^{Q_*} e^{-2y}\,dy = \infty \implies n_- = 0.$$
Since $n_+ \neq n_-$, von Neumann's theorem implies no self-adjoint extension exists. Replacing $(V_\xi, Q)$ by $(\mathrm{Vol}(S^4), X)$ gives the identical unitary map to $i\,d/dX$ on $(-\infty, 0)$ with $\|\psi_+\|^2 = 1/2$, $\|\psi_-\|^2 = \infty$, i.e. $(1, 0)$.

*(3)* On $[Q_{\min}, Q_*]$, both $e^{\pm y}$ are square-integrable, giving $(n_+, n_-) = (1, 1)$ and quasi-periodic extensions $\hat\tau_\theta$ with $e^{i u \hat\tau_\theta}\psi(y) = e^{i\theta k}\psi(Q_{\min}+((y-Q_{\min}-u)\bmod L))$. Here $k$ is the integer with $y-u-kL$ in the band. The phase cancels upon conjugating multiplication by $y$. The symbolic wrapping check gives the exact jump. A Fourier-basis computation (`T1_verify.py` §5, $L = 2.0$, $121$ modes, packet centered at $y_0 = 0.20$, shift $u = 0.50$) gives $\langle e^{i u \hat\tau_0} Q e^{-i u \hat\tau_0}\rangle = +1.7000$ vs. Weyl prediction $0.2000 - 0.5000 = -0.3000$ (violation rounding to $2.0000$). $\blacksquare$

**[RETRACTED: the domain obstruction does not exclude an auxiliary CLPW corner, 2026-12-07]** The earlier use of T3 as a standalone obstruction to such a corner is withdrawn.

**[ESTABLISHED]** CLPW first form the crossed product with an auxiliary full-line $q$ and then compress by a spectral projection. **[DERIVED HERE]** Under the separately stipulated coupling $C=H_{\rm bulk}+q$, take the full-line auxiliary multiplication operator and project to any finite band $a\le q\le b$ with $a<b$. Its projection lies in the crossed product and has trace
$$\operatorname{Tr}(\mathbf 1_{[a,b]}(q))=\int_a^b\beta_0 e^{-\beta_0 q}\,dq=e^{-\beta_0 a}-e^{-\beta_0 b}.$$
The corner is Type $\mathrm{II}_1$ under the CLPW bulk hypotheses. The whole upper-bounded half-line has infinite trace for this sign of the coupling. §5 computes both integrals. This auxiliary construction allows the finite band without a physical de Sitter continuation outside it. The coupling remains a postulate under (A4′). [CLPW, §2.4 and Eq. (2.23)](https://arxiv.org/abs/2206.10780v5).

---

## 5. Theorem 4: Linear monopole selection for the HT presymplectic contribution

**[RETRACTED: the time-independent static primitive is singular at the worldline and the omitted inner Stokes flux cancels its monopole pairing, 2026-12-07]** The earlier horizon-charge and recoil conclusions drawn from that computation are withdrawn. **[DERIVED HERE]** For the old primitive $(\ell^3-r^3)\,dt\wedge d\Omega/3$ on $\epsilon\le r\le\ell$ at $t=0$, the oriented outer contraction tends to zero and the inner contraction contributes $-4\pi(\ell^3-\epsilon^3)/3$. This cancels the bulk boost flux even as $\epsilon\to0$, consistent with $\mathcal L_{\partial_t}A_3=0$ on the annulus. Its contraction's shrinking-sphere flux stays nonzero, proving the failure of smooth extension at $r=0$.

### Smooth representative and specified extension **[DERIVED HERE]**

Use global $y=X^0/\ell=\sinh\tau$ and $n=(X^1,\ldots,X^4)/(\ell\sqrt{1+y^2})\in S^3$. With the round unit volume form $\nu_3$ oriented as $\sin^2\chi\,d\chi\wedge d\Omega$, fix the background representative
$$A_3^{(0)}=\ell^4(y+y^3/3)\nu_3,\qquad
dA_3^{(0)}=\ell^4(1+y^2)\,dy\wedge\nu_3=\epsilon^{(0)}. \tag{5.1}$$
This global form is smooth at both centers and through the bifurcation sphere. For example, at the north center $n^1=\sqrt{1-|x|^2}$ and $x=(n^2,n^3,n^4)$, the density of $\nu_3$ is $(1-|x|^2)^{-1/2}$ in oriented Cartesian coordinates. Near the equator its density in $\chi$ and a smooth sphere chart is $\sin^2\chi$ times the smooth $S^2$ density. Work on $\Sigma_R=\{y=0,\ 0\le\chi\le\pi/2\}$, with the bifurcation cut fixed. Use (5.1) as the gauge or allow smooth 2-form gauge variations whose contracted corner contribution has zero integral. Every smooth gauge shift meets that corner condition for the boost extensions below because their vector fields vanish at the cut.

Use horizon profile $f\in C^\infty(S^2)$, its angular average $\bar f$, and the linear rotation-equivariant extension
$$\chi_f=\big[\bar f+\eta(r)(f-\bar f)\big]\xi_{\rm static},\qquad
r=\ell\sqrt{1+y^2}\sin\chi,$$
where $\eta$ is a smooth radial cutoff, zero near the center and equal to one near $r=\ell$. In the open patch $\xi_{\rm static}=\partial_t$. For a spatial rotation $Y$, the background form is invariant, $\mathcal L_Y A_3^{(0)}=0$, so its pairing vanishes in this representative. For a boost extension, $\mathcal L_{\chi_f}\Lambda_0=0$ and Cartan's identity gives the linear HT piece
$$\Omega_{\Lambda,R}(\delta,\mathcal L_{\chi_f})=
\frac{\delta\Lambda}{8\pi G}\left(\int_{\Sigma_R}\iota_{\chi_f}\epsilon^{(0)}
+\int_{\mathcal B}\iota_{\chi_f}A_3^{(0)}\right)
=\frac{\delta\Lambda}{8\pi G}V_\xi\,\bar f. \tag{5.3}$$
The boundary contraction vanishes with $\chi_f|_{\mathcal B}=0$. The bulk integral uses $\xi_{\rm static}^y|_{y=0}=\cos\chi/\ell$ and $\ell^3\cos\chi\sin^2\chi\,d\chi=r^2\,dr$ on the slice. Each higher harmonic integrates to zero at every radius. The constant profile $f=1$ gives the right-hemisphere value $+V_\xi\,\delta\Lambda/(8\pi G)$. The verifier computes $dA_3^{(0)}$, regular chart densities, the smooth pairing and annular cancellation, all three rotations, and angular integrals through harmonic degree four.

**[DERIVED HERE]** The horizon profile alone leaves this HT piece undetermined. Adding a smooth interior monopole $b(r)\xi_{\rm static}$ supported away from the cut and center leaves the same horizon data and shifts (5.3) by $4\pi\delta\Lambda\int b(r)r^2dr/(8\pi G)$. For a smooth step $F$ rising from zero to one inside the patch, $b(r)=\ell^3F'(r)/r^2$ has shift integral $\ell^3$. The selection rule concerns the pure linear $\delta\Lambda$ source on the round background with the specified extension.

**[ESTABLISHED]** KKFS derive horizon charge–flux constraints and edge-mode dressing in perturbative Einstein gravity. Their $\ell=1$ momentum and $\ell>1$ mass multipoles have distinct roles, and the binding-energy model uses rigid-body and trace-integrability assumptions. CLPW discuss rotation-invariant observables and rotation dressing. Etkin–Rassouli construct a $U(1)$ phase mode in $\mathrm{AdS}_2$ with mixed boundary conditions. [KKFS, Theorem 2.1, §§3.6 and 5](https://arxiv.org/abs/2601.07910v1), [CLPW, §2.6](https://arxiv.org/abs/2206.10780v5), [Etkin–Rassouli, §§2–4](https://arxiv.org/abs/2601.07911v1).

**[CONJECTURE]** A physical HT horizon charge or recoil statement would require specifying the subregion variational principle and deriving the total gravitational constraint with its boundary terms. The linear HT pairing alone leaves KKFS's physical algebra, all recoil sectors, and effective worldline modes open.

---

## 6. Theorem 5: Killing lapse on the assumed chart $(s_{\rm mod},X;\eta,K)$ with $\dot\eta=0$ and independent $X,K$ variations

**[ESTABLISHED]** The local sequestering action and the four-form field equations on the nondegenerate branch are
$$\mathbf L_{\rm KPSZ}=(\kappa^2R/2-\rho_b-\mathcal L_m)\epsilon
 +\sigma(\rho_b/\mu^4)dA_3+\hat\sigma(\kappa^2/M_{\rm Pl}^2)d\hat A_3. \tag{6.1}$$
Variation gives $d\rho_b=d\kappa^2=0$, $dA_3=(\mu^4/\sigma')\epsilon$, and $d\hat A_3=-(M_{\rm Pl}^2R/2\hat\sigma')\epsilon$, where the coupling derivatives are nonzero. On the closed de Sitter background each four-form is a constant times the volume form, so the established Komar/Cartan identity of Lemma 1.1 applies to each background potential. [Kaloper et al., Eq. (7) and following equations](https://arxiv.org/abs/1505.01492v2).

**[DERIVED HERE]** Use the stipulated Track G chart $(s_{\rm mod},X;\eta,K)$ with $\omega_{\rm bi}=dX\wedge ds_{\rm mod}+dK\wedge d\eta$, on the product domain $X<0,K>0$. Set $X=-24\pi^2K^2/\rho_{\rm eff}$, $K=\kappa_{\rm ren}^2$, and $\ell^2=3K/\rho_{\rm eff}$. Then $\beta=2\pi\ell=\sqrt{-X/(2K)}$. For the vector field $v_N=(N/\beta)\partial_{s_{\rm mod}}$ with $\dot\eta=\dot X=\dot K=0$ and $N(X,K)>0$,
$$\iota_{v_N}\omega_{\rm bi}=-(N/\beta)dX,\qquad
d(\iota_{v_N}\omega_{\rm bi})=-\partial_K(N/\beta)\,dK\wedge dX. \tag{6.2}$$
The unit Killing lapse gives
$$d(\iota_{v_1}\omega_{\rm bi})=-\frac{1}{2K\beta}\,dK\wedge dX\ne0. \tag{6.3}$$
Track G and E-55 already record the non-closure and modular-lapse remedy. With independent variations, the derivative in (6.2) vanishes exactly when $N/\beta$ is constant on each connected fixed-$X$ fiber. Hence all admissible lapses in this family are
$$N(X,K)=\beta(X,K)f(X),\quad f>0,\qquad H(X)=\int^X f(x)\,dx. \tag{6.4}$$
The modular lapse $N=\beta$ gives $H=X$. On a fixed-$K$ sector, unit Killing time has Hamiltonian $H=-2\sqrt{-2KX}$ as a function of $X$. On the full chart, the same function gives $\dot s_{\rm mod}=\partial_X H=1/\beta$ and $\dot\eta=\partial_K H=-\sqrt{-2X/K}$ under $\iota_v\omega_{\rm bi}=-dH$. This Hamiltonian completion shows exactly where the frozen-coordinate requirement enters. §7 checks the contractions, derivatives and both Hamiltonian examples. [Track G](../Phase%203%20extensions/G_biunimodular_sequestering.md), [E-55](../../ERRATA.md#e-55--the-frozen-coordinate-proves-the-assumed-full-quantum-modular-constraint).

**[CONJECTURE]** Applying this calculation to the full reduced gravitational or quantum modular constraint requires deriving the chart and the flow with matter, metric and boundary terms, and specifying a common matter algebra over the family of geometries. The orbit and Weyl results retain their independent hypotheses from §§3–4.

---

## 7. Scope and open constructions

The negative within the pure-global spectator model comes from the explicit charge cancellation and the stipulated boost fixed point. The operator-domain result leaves the finite auxiliary corner of §4 available. A physical subregion construction with edge variables or a localized boundary, coupled bulk and clock variables, or a larger intertwiner algebra needs its own constraint and representation. E-25's signed Stokes correction stands subject to its excision and domain prescription. E-26's Euclidean HT ensemble and worldline action remain open.

---

## 8. Proposed ERRATA dispositions

| Entry | Disposition | Basis |
|---|---|---|
| E-2 | Close as a scoped negative | In the stipulated pure-global spectator model the boost has no additive HT clock term and the CLPW fixed point contains no dressed patch matter algebra. |
| E-9 | Close as a scoped negative | The first-law coefficient is physical and the two signed terms cancel in the global boost. An independent local variational principle and representation lie outside this closure. |
| E-21 | Close | Retain the formal common-domain commutator and record the negative full Weyl and half-line extension results. |
| E-1 | Keep open | Conservation and the background singlet survive. The physical center and reduced global conjugate are unresolved. |
| E-55 | Keep open | The frozen-flow and restricted lapse calculations leave the full quantum modular constraint unresolved. |

### Reproduction

```bash
systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 \
  timeout 1800 nice -n 10 ionice -c3 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  UV_CACHE_DIR=/tmp/theoryexp-t1f/uv-cache \
  uv run --no-project --with numpy --with scipy --with sympy python3 \
  'research_notes/Phase 4/T1_verify.py' > 'research_notes/Phase 4/T1_verify_output.txt' 2>&1
bash tools/run_all_verify.sh
```

The repository suite runs independently of the T1 verifier.

---

## 9. Verified References (All arXiv IDs & DOIs Checked 2026-12-07)

| Reference | Identifier | Role in P4-T1 |
|---|---|---|
| Henneaux & Teitelboim (1989), *Phys. Lett. B* **222**, 195–199 | DOI `10.1016/0370-2693(89)91251-3` | Covariant 4D HT unimodular action & zero-mode pair $(T, \Lambda)$ |
| Higuchi (1991), *Class. Quant. Grav.* **8**, 1961 & 1983 | DOI `10.1088/0264-9381/8/11/009`, `010` | Quantum linearization instabilities of $\mathrm{dS}_4$ |
| Iyer & Wald (1994), *Phys. Rev. D* **50**, 846 | `gr-qc/9403028` | Covariant phase space, Komar charge $\mathbf{Q}_\xi^{\mathrm{EH}}$, Noether identity |
| Kaloper, Padilla, Stefanyszyn & Zahariade (2015) | `1505.01492` | Jordan-frame bi-unimodular local sequestering action (Eq. 7) |
| Jacobson & Visser (2019) | `1812.01596` (§3.3.3) | HT 3-form in covariant phase space and varying-$\Lambda$ first law |
| Witten (2022), *Gravity and the Crossed Product* | `2112.12828` (§3.1) | Crossed product and Takesaki trace |
| Chandrasekaran, Longo, Penington & Witten (2022) | `2206.10780` (§§2.4, 2.6, 3) | CLPW Type $\mathrm{II}_1$ static-patch algebra, ergodic boost, $\Pi_+$ projection |
| Banihashemi, Jacobson, Svesko & Visser (2022) | `2208.11706` | Shrinking York worldtube boundary in de Sitter |
| Kaloper (2023) | `2305.02349` | Unimodular gravity with charged $(2+1)$-d membranes |
| Witten (2023), *Background-Independent Algebra* | `2308.03663` (§3) | Localized observer algebra in de Sitter vacua with different effective $\Lambda$, and a proposed common entropy normalization (§4.2) |
| Chen & Penington (2024) | `2406.02116` | Rolling-scalar cosmological clock crossed product |
| De Vuyst, Eccles, Höhn & Kirklin (2025), *JHEP* **05**, 211 | `2411.19931` (§§2.4, 5.2) | Covariant phase space Taub charges and linearization instabilities |
| Speranza (2025) | `2504.07630` | Intrinsic cosmological observer |
| Chen & Xu (v3) | [2511.00622v3](https://arxiv.org/abs/2511.00622v3) | Ideal group-valued frame and Type II algebra, with clock restriction discussed separately |
| Klinger, Kudler-Flam & Satishchandran (2026) | `2601.07910` (§§2.4, 3.6, 5) | Horizon boost supertranslations, edge modes, multipole observer |
| Etkin & Rassouli (2026), *JHEP* **08**, 193 | `2601.07911` (§§2, 3.2, 4) | 2D HT JT boundary clock (mixed BCs + $U(1)$ phase mode) |
| Blommaert & Chen (2026) | `2602.22153` | York-time subregion/closed-universe clocks |
| Mars & Peón-Nieto | [2012.11999](https://arxiv.org/abs/2012.11999) | Complete Lorentz normal form |
| Okuda | [1402.6796](https://arxiv.org/abs/1402.6796) | Minimum nonzero real nilpotent orbit |
| Chevalley & Eilenberg | [DOI](https://doi.org/10.1090/S0002-9947-1948-0024908-8) | Whitehead vanishing for semisimple Lie algebras |
| Bonneau, Faraut & Valent | [quant-ph/0103153](https://arxiv.org/abs/quant-ph/0103153) | Momentum domains and self-adjoint extensions |
| Galapon | [quant-ph/9908033](https://arxiv.org/abs/quant-ph/9908033) | Spectral translation under the full Weyl law |

---

## Record updates T1F (for manager to merge)

### ERRATA.md

**E-2** — Append the resolution and replace the status line.

- Resolution: P4-T1F **[DERIVED HERE]**. In the stipulated pure-global HT spectator model the order-$\kappa^2$ global boost has no explicit additive HT clock term, and with the stipulated trivial HT boost action the CLPW boost fixed point contains only the spectator algebra. The coefficient match and lower bound therefore fail to produce a dressed patch matter algebra in this model. Subregion or coupled constructions and larger observable algebras remain open.
- Status: **done (scoped negative)**. Date: 2026-12-07.

**E-9** — Append the resolution and replace the status line.

- Resolution: P4-T1F **[ESTABLISHED]** for the single-patch extended first-law coefficient and **[DERIVED HERE]** for its cancellation between the two signed terms of the pure-global boost. The entropy variation alone does not identify a CLPW clock in four dimensions. A new local variational principle and quantum representation would be a separate construction. This closure uses the global cancellation.
- Status: **done (scoped negative)**. Date: 2026-12-07.

**E-21** — Append the resolution and replace the status line.

- Resolution: P4-T1F **[DERIVED HERE]** for the HT Jacobian transformation, preserving the formal commutators on the common compactly supported smooth test domain. **[ESTABLISHED]** Weyl translation requires real-line spectrum, and the transformed minimal operator $i\,d/dy$ on each left half-line has deficiency indices $(1,0)$ and no self-adjoint extension. Finite-interval extensions have indices $(1,1)$ and wrap instead of implementing the Weyl law. The auxiliary finite-band CLPW corner is compatible with these results.
- Status: **done**. Date: 2026-12-07.

**E-1** — Append the status note and retain the existing status line.

- Status note (P4-T1F, 2026-12-07): **needs-new-work**. **[ESTABLISHED]** HT conservation and the closed-slice background singlet survive. **[DERIVED HERE]** Explicit multiplier cancellation in the classical Taub charge at fixed background and a gauge-dependent fixed-slice clock example. **[CONJECTURE]** Physical centrality of $\Lambda$ and the reduced status of its global conjugate await a reduced symplectic calculation.

**E-55** — Append the status note and retain the existing status line.

- Status note (P4-T1F, 2026-12-07): **needs-new-work**. **[DERIVED HERE]** On the assumed two-pair chart with independent $X,K$ and frozen $\eta$, the unit Killing lapse is non-Hamiltonian and the admissible lapses are $N=\beta f(X)$, extending the classification of the non-closure recorded by Track G and E-55. The full quantum modular constraint, boundary symplectic structure and common matter algebra remain open.

### JOURNAL.md

## 2026-12-07 — P4-T1F, required T1 referee fixes
- Base `1d35d20`. Scoped the global Taub and spectator claims, corrected the orbit and Weyl arguments, replaced the singular patch primitive, and stated the frozen-flow assumptions. **[DERIVED HERE]** The smooth linear pairing selects the monopole for the prescribed extension; the old annular pairing cancels against its inner flux.
- Updated `research_notes/Phase 4/T1_zero_mode_no_go.md`, `T1_verify.py`, `T1_verify_output.txt` and `T1_verify_results.json`. Proposed closing E-2 and E-9 as scoped negatives and E-21 as the operator-domain result, with E-1 and E-55 open.
