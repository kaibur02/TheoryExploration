# Track F: Shockwave Scrambling & Heavy-Clock Algebra for the Unimodular Observer Clock

**Status:** Complete (2026-12-06). Symbolic and numerical verification: [`trackF_verify.py`](trackF_verify.py), printed log [`trackF_verify_output.txt`](trackF_verify_output.txt), machine-readable summary [`trackF_verify_results.json`](trackF_verify_results.json).  
**Conventions:** $\hbar = c = 1$, $\ell_{\mathrm{dS}} = \sqrt{3/\Lambda}$, $\beta_{\mathrm{dS}} = 2\pi\ell_{\mathrm{dS}}$, $S_{\mathrm{dS}} = 3\pi/(G_N\Lambda)$. Epistemic labels: **[ESTABLISHED]** (verified primary arXiv source), **[DERIVED HERE]** (proved analytically and verified in `trackF_verify.py`), **[CONJECTURE]**.

---

## Executive Summary of Proved Results

The proposed UOC algebra motivates these tests of a projected linear model and an assumed finite-band clock.

1. **Result F.1 (Projected Linear Shockwave Spectrum):**
   - **$\ell = 0$ (s-wave) survives at $M = 0$ with negative sign (Shapiro time advance):**
     $$\delta_{\ell=0} = -2 G_N e^{\frac{2\pi T}{\beta_{\mathrm{dS}}}} P_U P_V = -\frac{6\pi}{\Lambda S_{\mathrm{dS}}} e^{\frac{2\pi T}{\beta_{\mathrm{dS}}}} P_U P_V < 0.$$
     [DERIVED HERE] In the projected linear pure-de Sitter model the s-wave phase is $-2G_N e^{T/\ell}P_UP_V$ and the dipole source must vanish for inversion. For horizon-scale packets and the adopted Λ the order-one eikonal scale is $282.1\ell$. [CONJECTURE] Pure-dS UOC OTOC trace breakdown, perturbative cyclicity and the full dressed observer constraint require a 4D operator calculation.
   - The ℓ=1 eigenvalue vanishes in pure de Sitter. The projected inverse requires a dipole-free source.
   - Positive ℓ≥2 eigenvalues give a positive quadratic form on identical source profiles. Mixed-source phases can have either sign.
2. **Theorem F.2 (Exact Closed-Form Pure-$\mathrm{dS}_4$ Dipole-Subtracted Shockwave Green's Function) [DERIVED HERE]:** Summing all $\ell \neq 1$ partial waves yields the exact closed-form pure-$\mathrm{dS}_4$ Green's function on $S^2$ (`trackF_verify.py` §1, max error $1.96 \times 10^{-5}$ vs. 800-mode sum):
   $$G_{\mathrm{dS}_4}^\perp(\Theta) = -\frac{6\cos\Theta\ln\sin(\Theta/2) + 4\cos\Theta + 3}{12\pi}.$$
   For positive point-source momentum product, $G_{\mathrm{dS}_4}^\perp(\Theta)$ changes sign at two angles ($\Theta_1 = 32.89^\circ$ and $\Theta_2 = 144.15^\circ$): small-angle scattering ($\Theta < 32.89^\circ$) and **antipodal** scattering ($\Theta > 144.15^\circ$, $G^\perp(\pi) = +\frac{1}{12\pi} > 0$) experience **positive** Shapiro time delay, while the equatorial band ($32.89^\circ < \Theta < 144.15^\circ$, $G^\perp(\pi/2) = -\frac{1}{4\pi} < 0$) has the negative sign. The pure s-wave contribution is also negative.
3. **F.3 (Conditional Finite-Band Heavy-Clock Kernel) [DERIVED HERE]:** On the assumed band $\pi_{\mathrm{eff}} \equiv S_{\max} - S_{\mathrm{dS}}(\Lambda) \in [0, S_{\max})$, Han & Hu's exponential heavy-clock $n$-point kernel (`2610.14175` §4) becomes (`trackF_verify.py` §2):
   $$K_{\mathrm{UOC}}^{(n)}(\alpha; E_1, \dots, E_{n-1}) = \frac{e^{-\alpha L} - e^{-\alpha U}}{1 - e^{-\alpha S_{\max}}}\,\mathbf{1}_{L < U}, \qquad L = \max(0, E_{\max}), \quad U = \min(S_{\max}, S_{\max} + E_{\min}).$$
   [DERIVED HERE] The assumed finite-band clock kernel integrates over the common allowed interval. Include the zero excursion in $\Omega=\{0,E_1,\ldots,E_{n-1}\}$: a nonempty interval requires $\max\Omega-\min\Omega<S_{\max}$. The uniform limit is $\max(0,U-L)/S_{\max}$. A normalized state supported in a specified common interior interval recovers that kernel exactly.
4. [CONJECTURE] Signed tetrad orientation realizes Han–Hu’s doubled observer algebra. The two classical signs supply no physical off-diagonal matrix units by themselves. The faithful $2\times2$ calculation is conditional on those units and the assumed dressing. In Han–Hu their construction uses $H_{\rm obs}=|\pi|$.

---

## 1. Shockwave Scrambling in Pure $\mathrm{dS}_4$ UOC vs. Point-Mass Observer (Theorems F.1–F.2)

In Cui & Kolchmeyer ([arXiv:2607.13665](https://arxiv.org/abs/2607.13665) §2.1, eq. (2.28)) **[ESTABLISHED]**, early-time and late-time QFT operators separated by $T \to \infty$ (with $G_N e^{2\pi T/\beta_c}$ fixed) create null shockwaves $P_U(\Omega), P_V(\Omega)$ on the past and future cosmological horizons of 4D Schwarzschild–de Sitter (SdS) with mass $M$, interacting via the eikonal S-matrix $S = e^{i\delta}$:
$$\delta = 16\pi G_N e^{\frac{2\pi T}{\beta_c}} \int_{S^2} d\Omega\, P_V(\Omega)\,\frac{1}{-\nabla_{S^2}^2 + 1 - \Lambda r_c^2}\, P_U(\Omega). \tag{F.1}$$
Expanding $P_{U,V}(\Omega) = \sum_{\ell=0}^\infty \sum_{m=-\ell}^\ell P_{U,V;\ell m} Y_{\ell m}(\Omega)$ (with $P_{U,00} = P_U/\sqrt{4\pi}$), each partial wave $\ell$ carries eigenvalue $\lambda_\ell(M) = \ell(\ell+1) + 1 - \Lambda r_c^2$.

### F.1 Linear Partial-Wave Spectrum [DERIVED HERE]

*Solving the SdS cosmological horizon condition $1 - \frac{\Lambda}{3}r_c^2 - \frac{2G_N M}{r_c} = 0$ in powers of $\epsilon \equiv G_N M/\ell_{\mathrm{dS}} \ll 1$ gives (`trackF_verify.py` §1):*
$$\frac{r_c}{\ell_{\mathrm{dS}}} = 1 - \epsilon - \frac{3}{2}\epsilon^2 - 4\epsilon^3 + O(\epsilon^4), \qquad \Lambda r_c^2 = 3 - 6\epsilon - 6\epsilon^2 - 15\epsilon^3 + O(\epsilon^4). \tag{F.2}$$
*Consequently, in the pure-$\mathrm{dS}_4$ UOC limit ($M \to 0$, $\Lambda r_c^2 \to 3$, $\beta_c \to \beta_{\mathrm{dS}}$):*
1. **$\ell = 0$ (s-wave, negative time advance):** $\lambda_0(0) = -2$, yielding
   $$\delta_{\ell=0} = -2 G_N e^{\frac{2\pi T}{\beta_{\mathrm{dS}}}} P_U P_V = -\frac{6\pi}{\Lambda S_{\mathrm{dS}}} e^{\frac{2\pi T}{\beta_{\mathrm{dS}}}} P_U P_V < 0. \tag{F.3}$$
   [DERIVED HERE] In the projected linear pure-de Sitter model the s-wave phase is $-2G_N e^{T/\ell}P_UP_V$ and the dipole source must vanish for inversion. For horizon-scale packets and the adopted Λ the order-one eikonal scale is $282.1\ell$. [CONJECTURE] Pure-dS UOC OTOC trace breakdown, perturbative cyclicity and the full dressed observer constraint require a 4D operator calculation.
2. **$\ell = 1$ (dipole, singular $M \to 0$ limit):** $\lambda_1(M) = +6\epsilon + 6\epsilon^2 + O(\epsilon^3) \to 0^+$. At $M > 0$, the addition theorem $\sum_{m=-1}^1 Y_{1m}^*(\Omega_1)Y_{1m}(\Omega_2) = \frac{3}{4\pi}\cos\Theta_{12}$ yields the exact recoil coefficient $\frac{16\pi G_N}{6 G_N M/\ell_{\mathrm{dS}}}\frac{3}{4\pi} = \frac{2\ell_{\mathrm{dS}}}{M}$ at leading order in small $M$, as in `2607.13665` Eq. (2.32). At $M = 0$ (UOC), $(-\nabla_{S^2}^2 - 2)$ has the 3D kernel $\mathrm{span}\{Y_{1m}\}$ generating $SO(1,4)$ boosts of the static patch; finiteness of the linearized constraint forces the exact **$SO(1,4)$ zero-dipole constraint**
   $$\int_{S^2} d\Omega\,Y_{1m}(\Omega)\,P_U(\Omega) = 0, \qquad \int_{S^2} d\Omega\,Y_{1m}(\Omega)\,P_V(\Omega) = 0 \qquad (m = -1, 0, +1). \tag{F.4}$$
   Cui–Kolchmeyer derive recoil with a small observer radius and large mass in dS units, and analyze their algebra in a near-Nariai dimensionally reduced model. The pure-dS linear dipole condition leaves observer backreaction and trace properties open.
3. **Higher harmonics:** The eigenvalues $(\ell-1)(\ell+2)$ are positive for ℓ≥2. A mixed-source phase can have either sign.

### Theorem F.2 (Exact Pure-$\mathrm{dS}_4$ Dipole-Subtracted Shockwave Green's Function) [DERIVED HERE]

*On the projected dipole-free subspace **(F.4)**, the exact Green's function $G_{\mathrm{dS}_4}^\perp(\Theta) = \sum_{\ell \neq 1} \frac{2\ell+1}{4\pi(\ell-1)(\ell+2)} P_\ell(\cos\Theta)$ solving $(-\nabla_{S^2}^2 - 2) G_{\mathrm{dS}_4}^\perp(\Theta) = \delta^{(2)}(\Omega) - \frac{3}{4\pi}\cos\Theta$ with $\int_{S^2} G_{\mathrm{dS}_4}^\perp \cos\Theta\,d\Omega = 0$ evaluates in closed form (`trackF_verify.py` §1, exact ODE residual $= 0$, verified against 800-mode sum to $1.96 \times 10^{-5}$):*
$$G_{\mathrm{dS}_4}^\perp(\Theta) = -\frac{6\cos\Theta\ln\sin(\Theta/2) + 4\cos\Theta + 3}{12\pi}. \tag{F.5}$$
*Its sign structure across $\Theta \in (0, \pi]$ exhibits **two** exact zeros at $\Theta_1 = 32.886^\circ$ and $\Theta_2 = 144.146^\circ$:*
- *$0 < \Theta < 32.89^\circ$ (collinear / small-angle):* $G_{\mathrm{dS}_4}^\perp > 0$ ($\sim -\frac{1}{2\pi}\ln(\Theta/2)$, positive Shapiro time delay from $\ell \ge 2$).
- *$32.89^\circ < \Theta < 144.15^\circ$ (equatorial band):* $G_{\mathrm{dS}_4}^\perp < 0$ ($G^\perp(\pi/2) = -\frac{1}{4\pi}$, negative time advance).
- *$144.15^\circ < \Theta \le 180^\circ$ (antipodal cap):* $G_{\mathrm{dS}_4}^\perp > 0$ again ($G^\perp(\pi) = +\frac{1}{12\pi} > 0$, because quadrupole $P_2(-1) = +1$ overcomes the s-wave once the $\ell = 1$ dipole is removed!).

---

## 2. Heavy-Clock Semiclassical Correlators on UOC's Finite Band (Theorem F.3)

In Han & Hu ([arXiv:2610.14175](https://arxiv.org/abs/2610.14175) §3–4) **[ESTABLISHED]**, a point-mass observer clock has semi-infinite momentum $\pi \in [0, \infty)$, and the $n$-point correlator of dressed operators $A_{j,+} = \Pi_+ e^{-i\hat\tau\hat H} a_j e^{i\hat\tau\hat H} \Pi_+$ in the heavy-clock state $f_\alpha(\pi) = \alpha e^{(1-\alpha)\pi}$ involves the kernel $K_\alpha^{(n)}(E_1, \dots, E_{n-1}) = \int_0^\infty d\pi\,\alpha e^{-\alpha\pi}\prod_{k=1}^{n-1}\chi_{[0,\infty)}(\pi - E_k) = e^{-\alpha\max(0, E_{\max})}$, which converges pointwise to $1$ as $\alpha \to 0^+$, recovering all bulk QFT $n$-point correlators $\langle\Psi_0|a_1 \cdots a_n|\Psi_0\rangle$.

In exact nonlinear UOC (Phase 2 Theorem A.2), however, the modular clock momentum $X(\Lambda) = -S_{\mathrm{dS}}(\Lambda)$ on $\Lambda \in [\Lambda_{\min}, \infty)$ is bounded on **both** sides:
$$\pi_{\mathrm{eff}} \equiv X + S_{\max} = S_{\max} - S_{\mathrm{dS}}(\Lambda) \in [0, S_{\max}), \qquad S_{\max} = S_{\mathrm{dS}}(\Lambda_{\min}) = \frac{3\pi}{G_N\Lambda_{\min}} < \infty. \tag{F.6}$$
Replacing $\Pi_+ = \chi_{[0,\infty)}(\hat\pi)$ by the two-sided UOC projector $\Pi_{\mathrm{UOC}} = \chi_{[0, S_{\max})}(\hat\pi_{\mathrm{eff}})$ inserts $\chi_{[0, S_{\max})}(\hat\pi_{\mathrm{eff}} - \hat H)$ between every adjacent pair $(a_j, a_{j+1})$.

### Theorem F.3 (Exact Two-Sided UOC Heavy-Clock Kernel & Optimal Interior States) [DERIVED HERE]

*For any normalized clock distribution $p(\pi_{\mathrm{eff}})$ on $[0, S_{\max})$ (with $\mathrm{Tr}_{\mathrm{UOC}}(1) = 1$, $p(\pi_{\mathrm{eff}}) = \frac{e^{-\pi_{\mathrm{eff}}}}{1 - e^{-S_{\max}}}\varrho(\pi_{\mathrm{eff}})$), the $n$-point dressed correlator kernel is*
$$K_{\mathrm{UOC}}^{(n)}(E_1, \dots, E_{n-1}) = \int_0^{S_{\max}} p(\pi_{\mathrm{eff}})\prod_{k=1}^{n-1}\chi_{[0, S_{\max})}(\pi_{\mathrm{eff}} - E_k)\,d\pi_{\mathrm{eff}} = \mathbf{1}_{L < U}\int_L^U p(\pi_{\mathrm{eff}})\,d\pi_{\mathrm{eff}}, \tag{F.7}$$
*where $E_{\max} \equiv \max\{0,E_1,\ldots,E_{n-1}\}$, $E_{\min} \equiv \min\{0,E_1,\ldots,E_{n-1}\}$, $L \equiv \max(0, E_{\max})$, and $U \equiv \min(S_{\max}, S_{\max} + E_{\min})$. For the normalized exponential heavy-clock state $p_\alpha(\pi_{\mathrm{eff}}) = \frac{\alpha e^{-\alpha\pi_{\mathrm{eff}}}}{1 - e^{-\alpha S_{\max}}}$ (`trackF_verify.py` §2):*
$$K_{\mathrm{UOC}}^{(n)}(\alpha; E_1, \dots, E_{n-1}) = \begin{cases} \dfrac{e^{-\alpha L} - e^{-\alpha U}}{1 - e^{-\alpha S_{\max}}}, & L < U, \\[6pt] 0, & L \ge U. \end{cases} \tag{F.8}$$
*Consequently:*
1. [DERIVED HERE] The assumed finite-band clock kernel integrates over the common allowed interval. Include the zero excursion in $\Omega=\{0,E_1,\ldots,E_{n-1}\}$: a nonempty interval requires $\max\Omega-\min\Omega<S_{\max}$. The uniform limit is $\max(0,U-L)/S_{\max}$. A normalized state supported in a specified common interior interval recovers that kernel exactly.
2. For the exponential family, nonzero excursions reduce the uniform-limit kernel:
   $$K_{\alpha\to0^+}=\frac{\max(0,U-L)}{S_{\max}}.$$
   A state supported wholly in the common interior interval gives unit kernel for those excursions.
3. **Interior window vs. midpoint Gaussian state ($\bar\Lambda = 2\Lambda_{\min}$):** At finite $S_{\max} \gg 1$ and perturbative modular energies $|E_k| \ll S_{\max}$:
   - Choosing an exponential state in the **interior window** $\frac{1}{S_{\max}} \ll \alpha \ll \frac{1}{|E_{\max}| + |E_{\min}|}$ suppresses the upper-wall error exponentially ($e^{-\alpha(S_{\max} + E_{\min})} \ll 1$) while keeping lower-wall error $\approx \alpha\max(0, E_{\max}) \ll 1$ and the Lorentzian clock-time FWHM $\Delta\tilde s_{\mathrm{FWHM}} = \alpha \ll 1$ (note: unlike `2610.14175`, where $f_\alpha(\hat\pi)$ is unbounded on $[0,\infty)$ and requires a spectral cutoff $f_\alpha^{(n)}$, in UOC $f_\alpha(\hat\pi_{\mathrm{eff}})$ is automatically a bounded element of $\mathcal{M}_{\mathrm{UOC}}$; however, its GNS wavepacket $\psi_\alpha(\pi_{\mathrm{eff}}) = \sqrt{p_\alpha}$ still has a divergent variance $\langle\tilde s^2\rangle = \infty$ due to the step discontinuity at $\pi_{\mathrm{eff}} = 0$).
   - The midpoint $\pi=S_{\max}/2$ maps to $\Lambda=2\Lambda_{\min}$. For interior excursions the sharply truncated Gaussian can give a small pointwise deficit. Bounding a full correlator requires spectral-tail control.
     $$\bar S_{\mathrm{dS}} = \frac{S_{\max}}{2} \iff \bar\Lambda = 2\Lambda_{\min}. \tag{F.9}$$
     [RETRACTED: sharp truncation gives divergent clock-time and Λ moments, 2026-12-07, see ERRATA E-53] The endpoint jumps make the clock-time second moment divergent. Positive density at the upper wall and the simple Λ pole give divergent first and second Λ moments. $2\Lambda_{\min}$ is the image of the band center. The pointwise kernel deficit in the audited $\pm5$ example has $\log_{10}(1-K)=-543.61688562$ by stable tail evaluation.
     **[DERIVED HERE]** (`trackF_verify.py` §2, mpmath and float64 `log_ndtr` agree) For $S_{\max}=10^4$, $\sigma_\pi=\sqrt{S_{\max}}=100$, $E\in[-5,5]$ the sharp state has $\log_{10}(1-K)=-543.616885620$; the earlier $-543.5795$ came from a tail approximation. The wall density is $e^{-1250}$; the clock-time wall term grows as $1/\epsilon$ and the Λ moments as $\ln(1/\delta)$ and $1/\delta$ (asserted with mpmath window integrals). **Regulated state:** $\psi=Ne^{-(\pi-\mu)^2/4\sigma^2}\sin(\pi\,\pi/S_{\max})$ vanishes at both walls. It gives $\Delta\tilde s=5.005\times10^{-3}$, $\Delta\pi\,\Delta\tilde s=0.500000$ (finite, minimum-uncertainty to 6 digits), $\langle\Lambda\rangle/\Lambda_{\min}=2.0008$, $\sigma_\Lambda/\Lambda_{\min}=0.04003$ (delta method $4\sigma_\pi/S_{\max}=0.03996$), and kernel deficit $\log_{10}(1-K)=-549.4936$. **Changed conclusions:** finite time resolution and finite Λ spread hold only for the tapered state, not the sharp one; the pointwise kernel statement is unchanged in order of magnitude. A full correlator still needs control of its high modular-energy tail ([CONJECTURE]).

---

## 3. Time-Reversal Symmetry: Chiral Metric HT vs. Tetrad-Doubled HT (Theorem F.4)

In Han & Hu ([arXiv:2610.14175](https://arxiv.org/abs/2610.14175) §5–7) **[ESTABLISHED]**, the single-orientation clock $\hat H_{\mathrm{obs}} = +\hat\pi$ ($\pi \ge 0$) breaks time-reversal $\mathcal{T}: (\hat\tau, \hat\pi) \mapsto (\hat\tau, -\hat\pi)$. Restoring time reversal requires $\hat H_{\mathrm{obs}} = |\hat\pi|$ (summing forward $\Pi_+$ and backward $\Pi_-$ clock orientations), yielding $\mathcal{M} \cong \mathcal{M}_+ \bar\otimes M_2(\mathbb{C})$ with time-reversal anti-unitary $\tilde{\mathcal{T}} = \theta \otimes (\sigma_1 K_{\mathbb{C}^2})$.

### F.4 Metric and Tetrad Realizations [CONJECTURE]

1. A fixed time orientation motivates a one-branch metric construction. Its physical observable algebra remains to be derived.
2. [CONJECTURE] Signed tetrad orientation realizes Han–Hu’s doubled observer algebra. The two classical signs supply no physical off-diagonal matrix units by themselves. The faithful $2\times2$ calculation is conditional on those units and the assumed dressing. In Han–Hu their construction uses $H_{\rm obs}=|\pi|$.
   - Assume the matrix factor for this calculation.
   - Imposing normality in the assumed matrix algebra ($[m, m^\dagger] = 0$) and linearity of the bulk dressing map $\tilde{\mathcal{W}}_m(a) = A_+ \otimes m$ forces $\mathrm{tr}(\rho m^2) - (\mathrm{tr}(\rho m))^2 = p_1(1-p_1)(\lambda_1 - \lambda_2)^2 = 0 \implies m = \mathbb{I}_2$ conditionally.
   - Time-reversal-invariant heavy-clock states satisfy $\rho = \sigma_1\rho^\top\sigma_1^{-1} \implies \rho = \begin{pmatrix} 1/2 & b \\ \bar b & 1/2 \end{pmatrix}$ with $|b| < 1/2$, preserving both the Type $\mathrm{II}_1$ trace invariance $\Omega(\Theta(\mathcal{O})) = \Omega(\mathcal{O})$ and time-reversal covariance $\Theta(\mathcal{W}(a)) = \mathcal{W}(\vartheta_0(a))$.

---

## 4. Summary Verdict for Track F

| Question | Exact Result (Track F) |
|---|---|
| Pure-dS UOC trace breakdown | **[CONJECTURE]**. The projected phase and eikonal scale are calculated. |
| Angular sign for positive point-source momentum product in pure-$\mathrm{dS}_4$ shockwaves ($\ell \neq 1$) | $G_{\mathrm{dS}_4}^\perp(\Theta) = -\frac{6\cos\Theta\ln\sin(\Theta/2) + 4\cos\Theta + 3}{12\pi}$: positive time delay for $\Theta < 32.89^\circ$ and $\Theta > 144.15^\circ$; negative time advance for $32.89^\circ < \Theta < 144.15^\circ$. |
| Finite-band kernel | **[DERIVED HERE]** for the assumed clock. [RETRACTED: sharp truncation gives divergent clock-time and Λ moments, 2026-12-07, see ERRATA E-53] The endpoint jumps make the clock-time second moment divergent. Positive density at the upper wall and the simple Λ pole give divergent first and second Λ moments. $2\Lambda_{\min}$ is the image of the band center. The pointwise kernel deficit in the audited $\pm5$ example has $\log_{10}(1-K)=-543.61688562$ by stable tail evaluation. |
| Time-reversal realization | **[CONJECTURE]**. The matrix identity assumes physical inter-orientation operators. |
