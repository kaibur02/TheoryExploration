# P4-B1a — Bimodular Gravity (Hallam–Magueijo, arXiv:2511.13562v2): Source Equations & Stage-1 Background Fit to DESI DR2 + DES-Dovekie SNe + CMB Prior

**Date:** 2026-12-07 (Australia/Perth) | **Base commit:** `87f9fdb` | **Status:** **done** (Stage-1 background test; **NO-GO** for Stage 2 linear stability / CLASS)  
**Verification & code:** [B1_verify.py](file:///mnt/data/Projects/TheoryExploration-repo/research_notes/Phase%204/B1_verify.py) ([output](file:///mnt/data/Projects/TheoryExploration-repo/research_notes/Phase%204/B1_verify_output.txt), [JSON](file:///mnt/data/Projects/TheoryExploration-repo/research_notes/Phase%204/B1_verify_results.json)); [fit_bimodular.py](file:///mnt/data/Projects/TheoryExploration-repo/tools/bimodular/fit_bimodular.py) ([output](file:///mnt/data/Projects/TheoryExploration-repo/tools/bimodular/fit_output.txt), [JSON](file:///mnt/data/Projects/TheoryExploration-repo/tools/bimodular/fit_results.json)).

---

## 0. Executive Summary & Stage-1 Gate Verdict

**[DERIVED HERE]** We verified every homogeneous FLRW equation of Hallam & Magueijo ([arXiv:2511.13562v2](https://arxiv.org/abs/2511.13562v2)), derived the exact action-consistent coupling to ordinary matter and radiation for both WEP-preserving metric couplings (matter metric $\hat g_{\mu\nu}$ and Einstein metric $g_{\mu\nu}$), audited pre-recombination standardness, and ran converged ($\ge 12$ starts, $|\Delta\chi^2_{\text{top-2}}| < 10^{-3}$) background fits and defensive importance-sampling Bayes factors ($\ln B$) against DESI DR2 BAO, DES-Dovekie SNe, and the DESI Appendix-A $(\theta_\star, \omega_b, \omega_{bc})$ CMB prior (reusing `tools/everpresent/evlib.py`).

**Headline result — Stage-1 Gate Verdict: NO-GO.** No model variant defined in `2511.13562v2` satisfies the Stage-1 gate ($\Delta\chi^2 \le -4$ vs $\Lambda$CDM, $\Delta\mathrm{AIC} < 0$, and a physically sensible best fit):

1. **BUG-M ($n < 0$, the paper's phantom-to-quintessence branch, Fig. 1):** Early-time physics is **non-standard / singular** ($\nu^2(a) = 1 - q a^n$ vanishes at $z_{\rm sing} = q^{1/n} - 1$ prior to recombination), so the CMB prior and $r_d$ calibration are **invalid and dropped**. On late-time BAO-only (free $r_d$), $\Delta\chi^2 = -2.35$ ($k = 3$, $\Delta\mathrm{AIC} = +3.65 > 0$, $\ln B = -2.77 \pm 0.28$). On BAO + SNe (free $r_d$), unconstrained fits hit an unphysical $\Omega_m = 0.123$ with a metric singularity at $z_{\rm sing} = 3.90$ ($\Delta\chi^2 = -6.69$, $\Delta\mathrm{AIC} = -0.69$, $\Delta\mathrm{BIC} = +15.85$, $\ln B = -1.21 \pm 0.34$); requiring non-singularity merely back to JWST/reionization ($z_{\rm sing} \ge 15$) with physical $\Omega_m \in [0.20, 0.45]$ gives $\Delta\chi^2 = -5.67$, **$\Delta\mathrm{AIC} = +0.33 > 0$**, $\Delta\mathrm{BIC} = +16.86$, $\ln B = -1.64 \pm 0.33$.
2. **BUG-M ($n > 0$, early-time standard for $n \ge 1.5$):** For moderate exponents ($n \in [1.5, 10]$), any genuine disformal coupling $q > 0$ **degrades** the fit monotonically because $-\frac{n q a^n}{3(1-qa^n)} < 0$ drives $\hat w_{\rm DE}(0)$ phantom (opposite to DESI+SNe). At $q \ge 0.05$: $\Delta\chi^2 = -0.23$, $\Delta\mathrm{AIC} = +5.77$, $\ln B = -6.64 \pm 0.17$ (BAO+CMB+SNe). Allowing $q \to 10^{-4}$ collapses onto BUG-E with diverging Lagrange multipliers $|\lambda_{1,2}| \to \infty$ ($\Delta\chi^2 = -4.08$, $\Delta\mathrm{AIC} = +1.92 > 0$). Allowing extreme exponents ($n \le 200$) finds a pathological cliff at **$n = 133.5$, $q = 0.661$, $h = 0.858$** ($\Delta\chi^2 = -8.47$, $\Delta\mathrm{AIC} = -2.47$, $\Delta\mathrm{BIC} = +14.07$) that fits a wiggle strictly below $z = 0.05$, jumps $H(z)$ from $65.7$ to $85.8\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ below the lowest SN ($z_{\min} = 0.025$), gives zero improvement on BAO+CMB without SNe ($\Delta\chi^2 = -3.43$ at $n = 1.5$, $\Delta\mathrm{AIC} = +2.57$), and destroys spacetime at a future metric-signature singularity $\nu^2 = 0$ in **35.5 Myr** ($a_{\rm sing} = 1.0031$).
3. **BUG-E ($n > 0$, Einstein-frame matter coupling — no bimetric phantom crossing):** On BAO+CMB without SNe, $\Delta\chi^2 = -3.43$, $\Delta\mathrm{AIC} = +0.57 > 0$ (at $n = 1.5$). On BAO+CMB+SNe, moderate $n \in [1.5, 10]$ gives $\Delta\chi^2 = -4.09$ at the boundary $n = 10$ ($\Delta\mathrm{AIC} = -0.09$, $\Delta\mathrm{BIC} = +10.94$, $\ln B = -1.36 \pm 0.14$). Extending to $n \le 200$ locates a sharp low-$z$ cliff at **$n = 67.74$** ($\Delta\chi^2 = -7.51$, $\Delta\mathrm{AIC} = -3.51$, $\Delta\mathrm{BIC} = +7.52$, $\ln B = +1.34 \pm 0.17$ on linear $n \in [1.5, 200]$), which is physically unviable: $w_{\rm DE}(z) = -1.000$ for all $z \ge 0.2$, rockets to $w_{\rm DE}(0) = +0.061$ solely to fit the 141 SNe at $z < 0.05$ ($\Delta\chi^2 = -0.52$ on BAO+CMB alone), has no phantom crossing, and sends $\rho_{\rm DE} \to 0$ (future Big Crunch) at $a = 1.080$ (+8.0% expansion, $\sim 1.1\text{ Gyr}$ from today).
4. **BHT / BDUG (BHT-M and BHT-E):** Both exhibit **non-standard early-time physics** whenever the scalar is active ($G_{\rm eff}(z_*)$ shift in BHT-M; early cold dust $\Delta\omega_m = c_0/\beta$ in BHT-E), so the CMB prior is dropped. On late-time BAO-only and BAO+SNe (free $r_d$), **BHT-E** collapses identically to $\Lambda$CDM ($\Delta\chi^2 = 0.000$, $\Delta\mathrm{AIC} = +6.00$). **BHT-M** improves BAO+SNe by $\Delta\chi^2 = -6.77$ only at an unphysical $\Omega_m = 0.058, y_0 = 1.25$ ($G_{\rm eff}/G = 4.1$, ruled out by CMB); restricting to physical $\Omega_m \in [0.20, 0.45]$ gives $\Delta\chi^2 = -5.20$, $\Delta\mathrm{AIC} = +0.80 > 0$, $\ln B = -1.67 \pm 0.21$ (and $\Delta\chi^2 = -1.15$, $\Delta\mathrm{AIC} = +4.85$ on BAO-only).

Nothing in any physically sensible regime reaches $3\sigma$ ($\Delta\chi^2 \le -9$) or positive Bayesian evidence ($\ln B > 0$). We recommend **not** proceeding to Stage 2 (linear stability / CLASS) for the models defined in `2511.13562v2`.

---

## 1. Source Verification & Homogeneous FLRW Equations (`[ESTABLISHED]`)

**Primary source verification (`[ESTABLISHED]`):** Queried `https://export.arxiv.org/api/query?id_list=2511.13562` on 2026-12-07 and downloaded the full LaTeX source (`main.tex`) and compiled PDF of `arXiv:2511.13562v2`:
- **Authors:** James Hallam (ICG Portsmouth & Imperial College London) and João Magueijo (Imperial College London).
- **Title:** *Bimodular Gravity: Vacuum Evolution with a Frame-Dependent Phantom Crossing*.
- **Dates / metadata:** v1 published 2025-11-17, v2 updated 2026-06-23 (`gr-qc`, cross-listed `astro-ph.CO`, `hep-th`; 25 pages, 1 figure).
- **Conventions (`[ESTABLISHED]`, §1 p. 2):** Signature $(-+++)$, $c = 1$, $M_{\rm Pl}^2 \equiv (8\pi G)^{-1} = 1$, canonical kinetic term $X \coloneqq -\tfrac{1}{2} g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi$.

### 1.1 Disformal Bimetric Framework & General FLRW Equations (`[ESTABLISHED]`)

Gravity is described by an Einstein metric $g_{\mu\nu}$ and a disformally related matter metric $\hat g_{\mu\nu}$ mediated by a biscalar $\phi$ with disformal coupling $B(\phi) > 0$ (specialized to constant $B > 0$ from §3.1.1 onward) and Lorentzian-signature domain $1 - 2BX > 0$:
$$\hat g_{\mu\nu} = g_{\mu\nu} + B(\phi)\partial_\mu\phi\partial_\nu\phi \quad \text{[eq. (2.5)]}, \qquad \hat g^{\mu\nu} = g^{\mu\nu} - \frac{B}{1-2BX}\partial^\mu\phi\partial^\nu\phi \quad \text{[eq. (2.6)]},$$
$$\sqrt{-\hat g} = \sqrt{-g}\sqrt{1-2BX} \quad \text{[eq. (2.7)]}, \qquad \nu \coloneqq \frac{\sqrt{-\hat g}}{\sqrt{-g}} = \sqrt{1-2BX} \quad \text{[eq. (2.8)]}.$$
The vacuum bimetric action with general unimodular constraint functionals $\mathcal{C}_1[g], \mathcal{C}_2[\hat g]$ and two Lagrange multipliers $\lambda_1, \lambda_2$ is [eq. (3.1)]:
$$S = \int d^4x \left[\frac{1}{2}\sqrt{-g}\,R[g] + \sqrt{-\hat g}\,\hat X - \lambda_1\mathcal{C}_1[g] - \lambda_2\mathcal{C}_2[\hat g]\right], \qquad \hat X \coloneqq -\frac{1}{2}\hat g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi = \frac{X}{\nu^2}.$$

**Spatially flat FLRW ansatz (`[ESTABLISHED]`, §4.1, eqs. 4.1–4.7):**
$$ds^2 = -N(t)^2 dt^2 + a(t)^2 d\mathbf{x}^2 \quad \text{[eq. (4.1)]}, \qquad d\hat s^2 = -\hat N(t)^2 dt^2 + \hat a(t)^2 d\mathbf{x}^2 \quad \text{[eq. (4.3)]},$$
$$\hat N(t)^2 \coloneqq N(t)^2 - B(\phi)\dot\phi^2, \qquad \hat a(t) \equiv a(t), \qquad \nu = \frac{\hat N}{N} \quad \text{[eq. (4.4)]},$$
$$d\tau \coloneqq N dt, \quad d\hat\tau \coloneqq \hat N dt = \nu d\tau \quad \text{[eq. (4.5)]}, \qquad H \coloneqq \frac{1}{a}\frac{da}{d\tau}, \quad \hat H \coloneqq \frac{1}{a}\frac{da}{d\hat\tau}, \quad H = \nu \hat H \quad \text{[eqs. (4.6)–(4.7)]}.$$

**General vacuum FLRW minisuperspace action & equations (`[ESTABLISHED]`, §4.2, eqs. 4.8–4.13; primes denote $d/d\hat\tau$):**
$$S = \int dt \left[ -3\frac{a\dot a^2}{N} + \frac{1}{2} a^3\frac{\dot\phi^2}{\hat N} - \lambda_1(Na^3 - \mathcal{C}_1) - \lambda_2(\hat N a^3 - \mathcal{C}_2) \right] \quad \text{[eq. (4.8)]},$$
$$3H^2 = \lambda_1 + \frac{1}{\nu}(\hat X + \lambda_2) \quad \text{[eq. (4.10)]},$$
$$\frac{d\hat H}{d\hat\tau} = \frac{B\hat H}{\nu^2}\frac{dX}{d\hat\tau} + \frac{\hat X}{\nu}\left[B(\hat X - \lambda_2) - \frac{1}{\nu^2}\right] \quad \text{[eq. (4.11)]},$$
$$a^3 \phi'\left[1 + B(\hat X + \lambda_2)\right] = C \quad \text{[eqs. (4.12)–(4.13)]},$$
where $C$ is a scalar-charge integration constant.

### 1.2 Matter Coupling & Observational Frame (`[ESTABLISHED]`, §§2, 2.2, 4.3.3, 6)

- **Matter omission in the paper:** Hallam & Magueijo explicitly neglect ordinary matter ($S_{\rm m} = 0$) in all derivations (§2 p. 2, §6 p. 19).
- **Two WEP-preserving matter couplings [eq. (2.12)]:**
  $$S_{\rm m} = S_{\rm m}[\tilde g_{\mu\nu}, \psi_{\rm m}], \qquad \tilde g_{\mu\nu} = g_{\mu\nu} \quad\text{or}\quad \tilde g_{\mu\nu} = \hat g_{\mu\nu}.$$
  The paper states that $\tilde g_{\mu\nu} = \hat g_{\mu\nu}$ is the natural bimetric choice and is explicitly motivated by the frame-dependent phantom crossing (§§2.2, 4.3.3, 6).
- **Observational frame dictionary (`[ESTABLISHED]` from eqs. 2.12, 4.1–4.7, 4.26):**
  - Because $\hat a(t) \equiv a(t)$ [eq. (4.4)], cosmological redshift is $1 + z = a_0/a = 1/a$ in **both** frames.
  - When matter couples to $\hat g_{\mu\nu}$ (matter frame), photons, baryons, clocks, and rulers follow $\hat g_{\mu\nu}$ ($d\hat s^2 = -d\hat\tau^2 + a^2 d\mathbf{x}^2$), so comoving distances $D_M(z) = \int_0^z dz'/\hat H(z')$, Hubble distances $D_H(z) = 1/\hat H(z)$, luminosity distances $D_L(z) = (1+z)D_M(z)$, and the sound horizon $r_s(z) = \int_z^\infty c_s(z')/\hat H(z')\,dz'$ are all measured using the **matter-frame Hubble rate $\hat H(a) = H(a)/\nu(a)$**.
  - When matter couples to $g_{\mu\nu}$ (Einstein frame), the same observational formulae use the **Einstein-frame Hubble rate $H(a)$**.

### 1.3 Model Variants Defined in `2511.13562v2` (`[ESTABLISHED]`)

The paper formulates four actions that collapse on shell to **two** classically distinct theories:

| Variant in `2511.13562v2` | Constraint sector & classical equivalence | Vacuum FLRW equations (printed eq. nos.) | Vacuum free parameters | Phantom crossing? |
|---|---|---|---|---|
| **BUG** (§3.1, §4.3) | Fixed densities $\sqrt{-g}=\varepsilon_1(x)$, $\sqrt{-\hat g}=\varepsilon_2(x)$ [eqs. (3.2)–(3.3)]; $\nu(x)=\varepsilon_2/\varepsilon_1$ prescribed [eq. (3.4)]; balance law $\nabla_\mu\lambda_1 = -\nu\nabla_\mu\lambda_2$ [eq. (3.17)]; non-propagating scalar. | $\phi' = \sigma\sqrt{(1-\nu^2)/(B\nu^2)}$ [eq. (4.16)]; $\lambda_{1,2}$ reconstructed [eqs. (4.18)–(4.19)]; $\frac{dH^2}{da} = -\mu\frac{\sqrt{1-\nu^2(a)}}{a^4}$ [eq. (4.23)] with $\mu \coloneqq \sigma C/\sqrt{B}$; $E^2(a) = 1 + \Gamma\int_a^1 \frac{\sqrt{1-\nu^2(\bar a)}}{\bar a^4}d\bar a$ [eq. (4.25)], $\Gamma \coloneqq \mu/H_0^2$; $\widehat E^2(a) = E^2(a)/\nu^2(a)$ [eq. (4.26)]. | Arbitrary function $\nu(a)$ + amplitude $\Gamma$ (+ $H_0$). For the paper's **power-law ansatz** $\nu^2(a) = 1 - q a^n$ ($0<qa^n<1$, eq. 4.33): $(\Gamma, q, n)$ [eqs. (4.34)–(4.35)]; $B$ drops out of $E^2(a)$. | **No** in Einstein frame ($w_{\rm BUG}+1$ has sign of $\Gamma$, eq. 4.30); **Yes** in matter frame ($\widehat w_{\rm BUG} = w_{\rm BUG} + \frac{1}{3}\frac{d\ln\nu^2}{d\ln a}$, eq. 4.28) when $\Gamma n > 0$: $n<0, \Gamma<0$ gives phantom$\to$quintessence; $n>0, \Gamma>0$ gives quintessence$\to$phantom (§4.3.4). |
| **DBUG / Stueckelberg completion** (§5) | Pullbacks $\mathcal{E}_i[Z] = \bar\epsilon_i(Z)\det(\partial_\mu Z^A)$ [eqs. (5.1)–(5.4)]. Restores full diff invariance; unitary gauge $Z^A = x^A$ [eq. (5.7)] reproduces BUG exactly [eqs. (5.6)–(5.12)]. | Identical to BUG on shell. | Identical to BUG. | Identical to BUG. |
| **BHT** (§3.2, §4.4) | HT vector densities $\sqrt{-g}=\partial_\mu\tau_1^\mu$, $\sqrt{-\hat g}=\partial_\mu\tau_2^\mu$ [eqs. (3.22), (3.24)] $\Rightarrow \lambda_1 = \Lambda$, $\lambda_2 = V_0$ independent constants [eqs. (3.23), (3.30)–(3.31), (4.41)]; propagating k-essence scalar $K = X/\nu - \nu V_0$ [eq. (3.33)] with $c_s^2 = \nu^2 N/D$ [eqs. (3.36)–(3.37)]. | $3\nu^2\hat H^2 = \Lambda + \frac{1}{\nu}(\frac{1}{2}\phi'^2 + V_0)$ [eq. (4.42)]; $\hat H' = B\nu^2\hat H\phi'\phi'' - \frac{\phi'^2}{2\nu}(1 + BV_0 + \frac{B}{2}\phi'^2)$ [eq. (4.43)]; $\phi'' = -3\hat H\phi' N/D$ [eqs. (4.44), (4.47)], $N = 1 + B(V_0+\frac{1}{2}\phi'^2)$, $D = 1 + B(V_0+\frac{3}{2}\phi'^2)$ [eq. (4.46)]; $a' = a\hat H$ [eq. (4.45)]. *(Typo noted: eq. (4.48) prints `$A$` in place of `$N$`.)* | $(\Lambda, V_0, B, C)$ (healthy ghost/gradient-free branch requires $B>0, N>0, D>0$, §3.2.4). | **No** on the healthy branch: $\hat H' \le 0 \Rightarrow \widehat w_{\rm BHT} + 1 \ge 0$ [eqs. (4.48)–(4.51)]. |
| **BDUG** (§3.3) | Auxiliary vectors $\nabla_\mu V_1^\mu = 1, \hat\nabla_\mu V_2^\mu = 1$ [eqs. (3.41)–(3.43)]. Classically identical to BHT on shell. | Identical to BHT on shell. | Identical to BHT. | Identical to BHT. |

**Exact $\Lambda$CDM limits (`[ESTABLISHED]`):**
- **BUG:** $\nu(a) \equiv 1$ ($q \to 0$) reduces $\hat g_{\mu\nu} = g_{\mu\nu}$, $X = 0$, $H^2(a) = H_0^2$ (de Sitter in vacuum; $\Lambda$CDM with matter).
- **BHT:** Frozen scalar $C = 0$ ($\phi' \equiv 0$, $\nu \equiv 1$) gives $3H^2 = \Lambda + V_0$ (de Sitter in vacuum; $\Lambda$CDM with matter).

---

## 2. Exact Action-Consistent Matter Coupling (`[DERIVED HERE]`)

Because `2511.13562v2` sets $S_{\rm m} = 0$, testing the theory against cosmological data requires adding $S_{\rm m}[\tilde g_{\mu\nu}, \psi_{\rm m}]$ [eq. (2.12)] to the minisuperspace action [eq. (4.8)] and varying consistently. Every equation below is derived directly from the action and verified to identically zero symbolic residual in [B1_verify.py](file:///mnt/data/Projects/TheoryExploration-repo/research_notes/Phase%204/B1_verify.py).

For a perfect fluid (baryons + CDM + photons + massless & 0.06 eV massive neutrinos, matching `evlib.py`), define $B_{\rm m}(a) \coloneqq \rho_{\rm m}(a)/(3 H_{100}^2) = (\omega_\gamma + \omega_{\rm ur})a^{-4} + \omega_\nu(a) + \omega_{bc}a^{-3}$. Since $\hat a = a$, minimal coupling gives standard scale-factor conservation $\frac{d\rho_{\rm m}}{d\ln a} + 3(\rho_{\rm m} + p_{\rm m}) = 0$ in whichever metric matter couples to.

### 2.1 Coupling to the Matter Metric $\hat g_{\mu\nu}$ (`BUG-M` and `BHT-M`)

Varying $S_{\rm m}[\hat g_{\mu\nu}, \psi_{\rm m}]$ yields $\delta S_{\rm m} = \int dt \left(-a^3 \hat\rho_{\rm m}\delta\hat N + 3\hat N a^2 \hat p_{\rm m}\delta a\right)$. Since $\partial\hat N/\partial N = 1/\nu$ and $\partial\hat N/\partial\dot\phi = -B\dot\phi/\hat N$, $\hat\rho_{\rm m}$ enters both the Friedmann and biscalar variations in the exact combination $\lambda_2 + \hat\rho_{\rm m}$:
$$3H^2 = \lambda_1 + \frac{1}{\nu}\left(\hat X + \lambda_2 + \hat\rho_{\rm m}\right), \qquad a^3 \phi'\left[1 + B(\hat X + \lambda_2 + \hat\rho_{\rm m})\right] = C.$$

- **BUG-M** (power-law $\nu^2(a) = 1 - q a^n$, **$k = 3$** extra parameters $(\tilde\mu, q, n)$, with $\tilde\mu \equiv \mu/H_{100}^2$, $A \equiv \tilde\mu\sqrt{q}$; $B$ cancels identically from the Raychaudhuri equation and balance law $\frac{d\lambda_1}{da} + \nu\frac{d\lambda_2}{da} = 0$):
  $$\frac{dH^2}{da} = -\mu\frac{\sqrt{1-\nu^2(a)}}{a^4} + \frac{1}{3}\nu(a)\frac{d\hat\rho_{\rm m}}{da}, \qquad \hat E^2(a) \equiv \frac{\hat H^2(a)}{H_{100}^2} = \frac{1}{\nu^2(a)}\left[\nu^2(1) h^2 + A\,I_\mu(a;n) + I_{\rm m}(a)\right],$$
  where $I_\mu(a;n) = \int_a^1 \bar a^{n/2-4}d\bar a = -\operatorname{expm1}[(\tfrac{n}{2}-3)\ln a]/(\tfrac{n}{2}-3)$ (smoothly $\ln(1/a)$ at $n=6$), and integrating $I_{\rm m}(a) = \int_a^1 \nu(\bar a)(-dB_{\rm m}/d\bar a)\,d\bar a$ by parts gives the machine-precision form:
  $$I_{\rm m}(a) = \nu(a) B_{\rm m}(a) - \nu(1) B_{\rm m}(1) - \frac{nq}{2}\int_{\ln a}^0 \frac{B_{\rm m}(\bar a)\,\bar a^n}{\nu(\bar a)}\,d\ln\bar a.$$
- **BHT-M** ($\lambda_1 = \Lambda, \lambda_2 = V_0$, **$k = 3$** extra parameters $(y_0, \beta, v_0)$ with $y(a) \equiv \sqrt{B}\phi'(a)$, $\beta \equiv 3 B H_{100}^2 > 0$, $v_0 \equiv B V_0 > -1$, $\nu = (1+y^2)^{-1/2}$):
  $$y(a)\left[1 + v_0 + \beta B_{\rm m}(a) + \frac{1}{2}y(a)^2\right] = \frac{c_0}{a^3}, \qquad c_0 = y_0\left(1 + v_0 + \beta B_{\rm m}(1) + \frac{1}{2}y_0^2\right),$$
  $$\hat E^2(a) = \lambda_{\rm eff}(1 + y^2) + (1 + y^2)^{3/2}\left(\frac{y^2}{2\beta} + \frac{v_0}{\beta} + B_{\rm m}(a)\right),$$
  with $\lambda_{\rm eff}$ fixed by $\hat E^2(1) = h^2$. The depressed cubic has a unique analytic real root $y(a) \ge 0$ via Cardano's hyperbolic formula for all $v_0 > -1, \beta > 0, c_0 \ge 0$.

### 2.2 Coupling to the Einstein Metric $g_{\mu\nu}$ (`BUG-E` and `BHT-E`)

When $S_{\rm m} = S_{\rm m}[g_{\mu\nu}, \psi_{\rm m}]$, matter does not couple to $\phi$ or $\hat N$, and observables use $E_{\rm E}^2(a) = H^2(a)/H_{100}^2$:
- **BUG-E** (power-law $\nu^2 = 1 - q a^n$, **$k = 2$** extra parameters $(A, n)$ since $\tilde\mu$ and $\sqrt{q}$ enter only via $A \equiv \tilde\mu\sqrt{q}$):
  $$E_{\rm E}^2(a) = B_{\rm m}(a) + \left(h^2 - B_{\rm m}(1)\right) + A\,I_\mu(a;n).$$
  For $n \neq 6$, this is algebraically equivalent to $\Lambda$CDM plus a single constant-$w$ component ($w_X = -n/6$) of arbitrary sign, with no phantom crossing ($w_{\rm DE} + 1$ has the sign of $A$). In fits we use the globally smooth amplitude $\Delta\Omega_{0.5} \equiv A\,I_\mu(0.5; n) = \omega_{\rm DE}(z=1) - \omega_{\rm DE}(z=0)$ (nonsingular across $n = 6$).
- **BHT-E** (**$k = 3$** extra parameters $(y_0, \beta, v_0)$, $v_0 > -1$):
  $$y(a)\left(1 + v_0 + \frac{1}{2}y(a)^2\right) = \frac{c_0}{a^3}, \qquad E_{\rm E}^2(a) = B_{\rm m}(a) + \lambda_{\rm eff} + \sqrt{1 + y^2}\left(\frac{y^2}{2\beta} + \frac{v_0}{\beta}\right).$$
  Symbolically verified in `B1_verify.py`: $\rho_{\rm DE} + p_{\rm DE} = \frac{y^2}{B\sqrt{1+y^2}}(1 + v_0 + \frac{1}{2}y^2) \ge 0$ on the healthy branch, so BHT-E is strictly non-phantom and transitions smoothly from early cold dust ($y \propto a^{-1}$, $\rho_\phi \sim \frac{c_0}{\beta}a^{-3}$, $c_s^2 \to 0$) to late-time kination ($\propto a^{-6}$) plus $\Lambda + V_0$.

---

## 3. Implementation Verification & Pre-Recombination Audit (`[DERIVED HERE]`)

All checks run via `OMP_NUM_THREADS=1 /tmp/cosmo_tools/venv/bin/python "research_notes/Phase 4/B1_verify.py"` (saved in [B1_verify_output.txt](file:///mnt/data/Projects/TheoryExploration-repo/research_notes/Phase%204/B1_verify_output.txt) and [B1_verify_results.json](file:///mnt/data/Projects/TheoryExploration-repo/research_notes/Phase%204/B1_verify_results.json), exit code 0, zero warnings):

1. **Symbolic verification:** Zero symbolic residuals for eqs. (2.6)–(2.8), (3.17), (3.36)–(3.37), (4.10)–(4.12), (4.18)–(4.23), (4.43)–(4.48) (with `A`$\to$`N` in eq. 4.48), plus all matter-coupled Friedmann, biscalar, Raychaudhuri, balance-law, and energy-conservation identities for `BUG-M`, `BUG-E`, `BHT-M`, and `BHT-E`.
2. **Exact $\Lambda$CDM limits & quadrature accuracy:** Maximum relative error against flat $\Lambda$CDM across all 6301 grid nodes ($a \in [10^{-9}, 1]$) is $2.2\times 10^{-16}$ (`BUG-M`), $0.0$ (`BUG-E`), $4.4\times 10^{-16}$ (`BHT-M`), and $2.2\times 10^{-16}$ (`BHT-E`). Smoothness across $n = 6$: $5.3\times 10^{-11}$. `BUG-M` integration-by-parts quadrature agrees with adaptive `scipy.integrate.quad` to $3.3\times 10^{-8}$. Reproduces EV1's $\Lambda$CDM $\chi^2 = 1649.870859$ to $1.7\times 10^{-11}$.
3. **Reproduction of `2511.13562v2` Figure 1 ($q = 0.02, n = -2, \Gamma = -0.10$):**
   - Matter-frame phantom-to-quintessence crossing: **$a_\star = 0.584813$ ($z_\star = 0.7099$)**, reproducing the paper caption's $a_\star \simeq 0.585$ to $|a_\star - 0.585| = 1.87\times 10^{-4}$ (all 3 printed digits).
   - Endpoints match `buggy.png`: $w_{\rm BUG}(0.4) = -1.2128$, $w_{\rm BUG}(1.0) = -1.0047$ (strictly phantom); $\widehat w_{\rm BUG}(0.4) = -1.1175$, $\widehat w_{\rm BUG}(1.0) = -0.9911$ (crosses $-1$). Vacuum `bug_m_E2` matches analytic eq. (4.35)/$\nu^2$ to $5.6\times 10^{-16}$.
   - Note: for these exact Fig. 1 parameters, the metric hits $\nu^2 = 0$ at $a_{\rm sing} = \sqrt{0.02} = 0.1414$ ($z_{\rm sing} = 6.07$).

### 3.1 Pre-Recombination ($z \ge 1090$) Standardness Audit & CMB-Prior Validity

| Variant | Early-time ($z \ge 1090$) behaviour | `evlib` CMB prior $(\theta_\star, \omega_b, \omega_{bc})$ & $r_d$ calibration valid? | Action taken in Stage-1 fits |
|---|---|---|---|
| **BUG-M ($n < 0$)** | $\nu^2 = 1 - q a^n$ vanishes at $z_{\rm sing} = q^{1/n} - 1$ before recombination ($z_{\rm sing} = 6.07$ for Fig. 1); $\mu$-integral grows faster than $a^{-3}$ (faster than radiation for $n < -2$). | **NO (singular / non-standard)** | **Flagged & CMB prior DROPPED**; fitted to late-time BAO-only & BAO+SNe (free $r_d$). |
| **BUG-E ($n < 0$)** | Underlying $\nu^2$ singular at $z_{\rm sing}$ and $a^{n/2-3}$ diverges faster than matter/radiation. | **NO (non-standard)** | **Flagged & CMB prior DROPPED**; fitted to late-time BAO-only & BAO+SNe (free $r_d$). |
| **BUG-E / BUG-M ($n > 0$)** | For $n \to 0^+$, $a^{n/2-3} \to a^{-3}$ and $\nu(a_*) < 1$: at $n=0.1$, $|\delta H^2/H^2|_{z\ge 1090} = 4.6\times 10^{-2}$ (non-standard). For **$n \ge 1.5$**: $|\delta H^2/H^2|_{z\ge 1090} \le 1.9\times 10^{-4}$ (and $\le 10^{-9}$ for $n \ge 8$). | **YES for $n \ge 1.5$** (invalid for $n \ll 1$) | Fitted to BAO+CMB and BAO+CMB+SNe with $n \ge 1.5$ (and verified `early_H2_dev` $\le 2\times 10^{-4}$ at every best fit). |
| **BHT-M** | During matter domination $y(z_*) \simeq \frac{c_0}{\beta\omega_{bc}(1+a_{\rm eq}/a_*)} \gtrsim y_0/4.1$, shifting $G_{\rm eff}(z_*)/G = (1+y_*^2)^{3/2}$ (e.g. at $y_0=0.3, \beta=10$: $y_*/y_0 = 1.32$, $|\delta H^2/H^2| = 0.24$). | **NO when active** ($y_0 \gtrsim 0.05$) | **Flagged & CMB prior DROPPED**; fitted to late-time BAO-only & BAO+SNe (free $r_d$). *(Exploratory check with CMB prior collapses identically to $\Lambda$CDM, $y_0=0, \Delta\chi^2 = 0.000$.)* |
| **BHT-E** | At $a \ll 1$, $y \sim (2c_0)^{1/3}a^{-1}$ gives extra cold dust $\rho_\phi \sim (c_0/\beta)a^{-3}$ with $c_s^2 \to 0$ (verified asymptotic ratio $0.999996$ at $z=1090$, shifting early $\omega_m$ by $c_0/\beta$, $|\delta H^2/H^2| = 0.54$ at $y_0=0.1,\beta=1$). | **NO when active** | **Flagged & CMB prior DROPPED**; fitted to late-time BAO-only & BAO+SNe (free $r_d$). *(Exploratory check with CMB prior gives $\Delta\chi^2 = -0.23$.)* |

---

## 4. Stage-1 Background Fits & Bayesian Model Comparison (`[DERIVED HERE]`)

Executed via:
```bash
PYTHONUNBUFFERED=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  systemd-run --user --scope -q -p MemoryMax=3G -p MemorySwapMax=0 timeout 1200 \
  /tmp/cosmo_tools/venv/bin/python tools/bimodular/fit_bimodular.py | tee tools/bimodular/fit_output.txt
```
followed by `--refine-bayes` (3-component defensive mixture importance sampling centered on each converged MAP, strictly unbiased with bounded weights $\pi/q \le 2.5$, `n_is = 250` for full and `400` for late-time, giving $\mathrm{SE}(\ln B) \approx 0.07\text{--}0.40$ with zero `nan`s).

### 4.1 EV1 Reference Reproduction & Convergence Check

- **EV1 direct (`evlib.de_arrays`, BAO+CMB+SNe):** $\Lambda$CDM $\chi^2 = \mathbf{1649.8709}$ (target $1649.871 \pm 0.05$, PASS); $w_0w_a$ $\Delta\chi^2 = \mathbf{-10.5653}$ (target $-10.57 \pm 0.1$, PASS). Smooth-trapezoid $w_0w_a$ gives $\Delta\chi^2 = -10.5463$ (difference $0.019$ from `evlib`'s piecewise-constant-per-cell `LAM`, well inside $\pm 0.1$).
- **Convergence:** Every variant was fitted with $12$ independent starts (up to $15$ if needed) in normalized box coordinates (`L-BFGS-B` + `Powell` + `Nelder-Mead` top-3 polish). **All** 26 model/dataset fits converged with $|\Delta\chi^2_{\text{top-2}}| < 4\times 10^{-4}$ (25 of 26 below $10^{-11}$).
- **Information criteria:** $\Delta\mathrm{AIC} = \Delta\chi^2 + 2k$, $\Delta\mathrm{BIC} = \Delta\chi^2 + k\ln N_{\rm eff}$, with $N_{\rm eff} = 16$ (BAO+CMB: $13+3$), $1835$ (BAO+CMB+SNe: $13+3+1819$ after analytic $M$ marginalisation), $12$ (BAO free $r_d$: $13-1$), and $1831$ (BAO+SNe free $r_d$: $12+1819$).
- **Nuisance priors for $\ln B$:** Shared EV1 box $h \in [0.5, 0.9]$, $\omega_b \in [0.0215, 0.0230]$, $\omega_{bc} \in [0.130, 0.155]$ (marginalised via 3D Laplace; prior volume cancels in $B = Z_{\rm model}/Z_{\Lambda\mathrm{CDM}}$); for late-time models, uniform $\Omega_m \in [0.05, 0.90]$ (`freeOm`) or $[0.20, 0.45]$ (`physOm`), integrated by 1D quadrature.

### 4.2 Part A: Early-Time-Standard Variants (BAO + CMB Prior, and + DES-Dovekie SNe)

**Explicit extra-parameter priors (uniform on listed boxes):**
- `w0wa` $(w_0, w_a)$ with $w_0+w_a<0$: narrow $[-1.5,-0.2]\times[-2.0,0.5]$; baseline (DESI) $[-3,1]\times[-3,2]$; wide $[-4,1]\times[-5,3]$.
- `BUG-E_mod` $(\Delta\Omega_{0.5}, n)$: narrow $[-0.08,0.08]\times[1.5,8]$; baseline $[-0.15,0.15]\times[1.5,10]$; wide $[-0.40,0.40]\times[1.5,10]$.
- `BUG-E_wide` $(\Delta\Omega_{0.5}, n)$: narrow $[-0.08,0.08]\times[1.5,100]$; baseline $[-0.15,0.15]\times[1.5,200]$; wide $[-0.40,0.40]\times[1.5,200]$.
- `BUG-M_pos_n1p5_10` $(\Delta\Omega_{0.5}, q, n)$: narrow $[-0.08,0.08]\times[10^{-4},0.1]\times[1.5,8]$; baseline $[-0.15,0.15]\times[10^{-4},0.3]\times[1.5,10]$; wide $[-0.40,0.40]\times[10^{-4},0.9]\times[1.5,10]$.
- `BUG-M_pos_disf_q0p05` $(\Delta\Omega_{0.5}, q, n)$: narrow $[-0.08,0.08]\times[0.05,0.2]\times[1.5,8]$; baseline $[-0.15,0.15]\times[0.05,0.4]\times[1.5,10]$; wide $[-0.40,0.40]\times[0.05,0.9]\times[1.5,10]$.
- `BUG-M_pos_n1p5_200` $(\Delta\Omega_{0.5}, q, n)$: narrow $[-0.08,0.08]\times[10^{-4},0.1]\times[1.5,100]$; baseline $[-0.15,0.15]\times[10^{-4},0.3]\times[1.5,200]$; wide $[-0.40,0.40]\times[10^{-4},0.9]\times[1.5,200]$.

#### Table A1: BAO + CMB Prior ($N_{\rm eff} = 16$; $\Lambda$CDM $\chi^2 = 14.7614$, $h = 0.6838$, $\Omega_m = 0.2992$)

| Model | $k$ | $\chi^2_{\min}$ | $\Delta\chi^2$ vs $\Lambda$CDM | $\Delta\chi^2$ vs $w_0w_a$ | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ | $\ln B$ (narrow / baseline / wide) | Best-fit summary & top-2 gap |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **$w_0w_a$ (ref)** | 2 | 7.0672 | $-7.694$ | $0.000$ | $-3.69$ | $-2.15$ | $+0.54\pm 0.17$ / $-1.10\pm 0.22$ / $-1.67\pm 0.23$ | $h=0.638, w_0=-0.45, w_a=-1.62$ ($2.8\times 10^{-14}$) |
| **BUG-E ($n\in[1.5,10]$)** | 2 | 11.3310 | $-3.430$ | $+4.264$ | $+0.57$ | $+2.11$ | $-0.45\pm 0.08$ / $-1.25\pm 0.13$ / $-2.29\pm 0.19$ | $n=1.50, A=-0.015, w_{\rm DE}(0)=-1.015$ ($1.2\times 10^{-13}$) |
| **BUG-E ($n\in[1.5,200]$)** | 2 | 11.3310 | $-3.430$ | $+4.264$ | $+0.57$ | $+2.11$ | $-0.09\pm 0.07$ / $-0.11\pm 0.08$ / $-0.51\pm 0.11$ | Same min $n=1.50$ ($1.7\times 10^{-13}$) |
| **BUG-M ($n\in[1.5,10], q\ge 10^{-4}$)** | 3 | 11.3326 | $-3.429$ | $+4.265$ | $+2.57$ | $+4.89$ | $-0.90\pm 0.11$ / $-2.24\pm 0.14$ / $-4.14\pm 0.31$ | $q\to 10^{-4}, n=1.50, \tilde\mu=-1.49$ ($5.7\times 10^{-13}$) |
| **BUG-M ($n\in[1.5,10], q\ge 0.05$)** | 3 | 12.2289 | $-2.533$ | $+5.162$ | $+3.47$ | $+5.79$ | $-1.89\pm 0.11$ / $-2.86\pm 0.21$ / $-5.26\pm 0.41$ | $q=0.050, n=1.50, \tilde\mu=-0.057$ ($8.4\times 10^{-13}$) |
| **BUG-M ($n\in[1.5,200], q\ge 10^{-4}$)** | 3 | 11.3326 | $-3.429$ | $+4.265$ | $+2.57$ | $+4.89$ | $-0.12\pm 0.08$ / $-0.12\pm 0.09$ / $-0.42\pm 0.18$ | Same min $q\to 10^{-4}, n=1.50$ ($3.9\times 10^{-13}$) |

*(Note: in `BUG-E/M` with $n \in [1.5, 200]$ on BAO+CMB, $\ln B \approx -0.1$ arises because $a^{n/2-3}$ vanishes at all BAO redshifts $z \ge 0.295$ for $n \gtrsim 30$, making the model observationally indistinguishable from $\Lambda$CDM over $>80\%$ of the linear $n$ prior.)*

#### Table A2: BAO + CMB Prior + DES-Dovekie SNe ($N_{\rm eff} = 1835$; $\Lambda$CDM $\chi^2 = 1649.8709$, $h = 0.6824$, $\Omega_m = 0.3010$)

| Model | $k$ | $\chi^2_{\min}$ | $\Delta\chi^2$ vs $\Lambda$CDM | $\Delta\chi^2$ vs $w_0w_a$ | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ | $\ln B$ (narrow / baseline / wide) | Best-fit summary & physical status |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **$w_0w_a$ (ref)** | 2 | 1639.3246 | $-10.546$ | $0.000$ | $-6.55$ | $+4.48$ | $+0.81\pm 0.16$ / $-1.03\pm 0.22$ / $-1.83\pm 0.28$ | $h=0.673, w_0=-0.82, w_a=-0.63$ ($6.8\times 10^{-13}$) |
| **BUG-E ($n\in[1.5,10]$)** | 2 | 1645.7808 | $-4.090$ | $+6.456$ | $-0.09$ | $+10.94$ | $-0.78\pm 0.09$ / $-1.36\pm 0.14$ / $-1.90\pm 0.21$ | Boundary $n=10.0, A=+0.0725, w_{\rm DE}(0)=-0.923$; no crossing ($1.6\times 10^{-12}$) |
| **BUG-E ($n\in[1.5,200]$)** | 2 | 1642.3657 | $-7.505$ | $+3.041$ | $-3.51$ | $+7.52$ | $+1.71\pm 0.12$ / $+1.34\pm 0.17$ / $+0.51\pm 0.31$ | **Pathological cliff:** $n=67.74, w_{\rm DE}(0)=+0.061$, $\rho_{\rm DE}=0$ at $a=1.080$ ($1.6\times 10^{-12}$) |
| **BUG-M ($n\in[1.5,10], q\ge 10^{-4}$)** | 3 | 1645.7871 | $-4.084$ | $+6.463$ | $+1.92$ | $+18.46$ | $-2.40\pm 0.15$ / $-3.83\pm 0.22$ / $-6.59\pm 0.24$ | Collapses to $q\to 10^{-4}$ ($\lambda_{1,2}\to\infty$), $n=10.0$ ($1.1\times 10^{-12}$) |
| **BUG-M ($n\in[1.5,10], q\ge 0.05$)** | 3 | 1649.6379 | $-0.233$ | $+10.313$ | $+5.77$ | $+22.31$ | $-6.16\pm 0.18$ / $-6.64\pm 0.17$ / $-7.59\pm 0.75$ | Disfavoured by data ($q=0.050, n=10.0$, $8.6\times 10^{-12}$) |
| **BUG-M ($n\in[1.5,200], q\ge 10^{-4}$)** | 3 | 1641.3959 | $-8.475$ | $+2.071$ | $-2.47$ | $+14.07$ | $+1.97\pm 0.16$ / $+1.48\pm 0.23$ / $+1.08\pm 0.29$ | **Extreme pathology:** $n=133.5, q=0.661, h=0.858$, $\nu^2=0$ in **35.5 Myr** ($4.0\times 10^{-4}$) |

**Physical diagnosis of the extreme-$n$ optima (`BUG-E` at $n = 67.7$ and `BUG-M` at $n = 133.5$):**
- **BUG-E ($n = 67.74$):** $\rho_{\rm DE}(z)/\rho_{\rm DE}(0)$ is flat at $1.103$ ($w_{\rm DE} = -1.000$) for all $z \ge 0.2$, then plunges in the last $\sim 1\text{ Gyr}$ ($z < 0.05$) to $w_{\rm DE}(0) = +0.061$. The improvement comes almost exclusively from the 141 DES-Dovekie SNe at $z < 0.05$ ($\Delta\chi^2_{\rm SN} = -7.08$, $\Delta\chi^2_{\rm BAO} = -1.46$, $\Delta\chi^2_{\rm CMB} = +1.03$; on BAO+CMB alone $n = 67.7$ yields only $\Delta\chi^2 = -0.52$). Because $E_{\rm E}^2(a) = B_{\rm m}(a) + (\omega_{\rm DE0} + \Delta\omega) - \Delta\omega\,a^{30.87}$ with $\Delta\omega = +0.0308$, $\rho_{\rm DE}$ crosses zero at $a = 1.0798$ (+8.0% expansion, $\sim 1.1\text{ Gyr}$ from today). Moreover, `BUG-E` couples matter to $g_{\mu\nu}$ (no bimetric coupling or phantom crossing) and requires an ad-hoc externally prescribed density ratio $\varepsilon_2/\varepsilon_1 = \sqrt{1 - q a^{67.7}}$.
- **BUG-M ($n = 133.5, q = 0.661, h = 0.858$):** For all $z \ge 0.1$, $\nu(z) = 1.0000$ (pure $\Lambda$CDM). Between $z = 0.05$ and $z = 0.01$, $\hat H(z)$ dips to $65.7\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ (fitting low-$z$ SNe) and then rockets up to **$H_0 = 85.76\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$** entirely below the lowest SN redshift ($z_{\min} = 0.025$), hitting a spacetime metric-signature singularity $\nu^2 = 1 - q a^n = 0$ at $a_{\rm sing} = 1.00310$ (**+0.31% expansion, $\sim 35.5\text{ Myr}$ in the future**). Meanwhile, for all moderate exponents ($n \le 10$), increasing $q > 0$ monotonically worsens $\chi^2$ (`q >= 0.05` has $\ln B \le -6.16$, decisively disfavoured).

### 4.3 Part B: Early-Time Non-Standard Variants (CMB Prior DROPPED, Free $r_d$)

**Explicit extra-parameter priors (uniform on listed boxes):**
- `BUG-M (n < 0)` parameterized via $(A, f_q, n)$ with $q = f_q \min(0.95, (1+z_{\rm cut})^n)$ so $\nu^2 > 0$ for all $z \le z_{\rm cut}$: narrow $[-0.25,0.25]\times[10^{-5},0.98]\times[-3,-0.5]$; baseline $[-0.50,0.50]\times[10^{-5},0.98]\times[-6,-0.1]$; wide $[-1.50,1.50]\times[10^{-5},0.98]\times[-6,-0.1]$.
- `BUG-E (n < 0)` $(A, n)$: narrow $[-0.25,0.25]\times[-3,-0.5]$; baseline $[-0.50,0.50]\times[-6,-0.1]$; wide $[-1.50,1.50]\times[-6,-0.1]$.
- `BHT-M / BHT-E` $(y_0, \log_{10}\beta, v_0)$: narrow $[0,0.5]\times[-2,2]\times[-0.9,5]$; baseline $[0,1.5]\times[-3,4]\times[-0.98,20]$; wide $[0,3]\times[-4,5]\times[-0.98,50]$.

#### Table B1: BAO-Only, Free $r_d$ ($N_{\rm eff} = 12$; $\Lambda$CDM $\chi^2 = 10.2810$, $\Omega_m = 0.2959$)

| Model | $k$ | $\chi^2_{\min}$ | $\Delta\chi^2$ vs $\Lambda$CDM | $\Delta\chi^2$ vs $w_0w_a$ | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ | $\ln B$ (narrow / baseline / wide) | Best-fit summary & top-2 gap |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **$w_0w_a$ (ref)** | 2 | 5.6186 | $-4.663$ | $0.000$ | $-0.66$ | $+0.31$ | $-0.41\pm 0.12$ / $-1.50\pm 0.17$ / $-2.01\pm 0.17$ | $\Omega_m=0.385, w_0=-0.18, w_a=-2.71$ ($1.5\times 10^{-14}$) |
| **BUG-M ($n<0, z_{\rm sing}\ge 3$, free $\Omega_m$)** | 3 | 7.9357 | $-2.345$ | $+2.317$ | $+3.65$ | $+5.11$ | $-1.80\pm 0.17$ / $-2.77\pm 0.28$ / $-4.02\pm 0.58$ | $\Omega_m=0.350, n=-4.23, z_{\rm sing}=3.02$ ($8.0\times 10^{-14}$) |
| **BUG-M ($n<0, z_{\rm sing}\ge 3$, phys $\Omega_m$)** | 3 | 7.9357 | $-2.345$ | $+2.317$ | $+3.65$ | $+5.11$ | $-1.97\pm 0.19$ / $-3.25\pm 0.37$ / $-3.53\pm 0.46$ | Identical optimum ($5.9\times 10^{-14}$) |
| **BUG-M ($n<0, z_{\rm sing}\ge 15$, phys $\Omega_m$)** | 3 | 8.9499 | $-1.331$ | $+3.331$ | $+4.67$ | $+6.12$ | $-1.85\pm 0.15$ / $-3.05\pm 0.30$ / $-3.60\pm 0.38$ | $\Omega_m=0.207, n=-0.10, z_{\rm sing}=18.6$ ($3.0\times 10^{-14}$) |
| **BUG-E ($n<0$)** | 2 | 9.7295 | $-0.552$ | $+4.111$ | $+3.45$ | $+4.42$ | $-1.42\pm 0.12$ / $-2.12\pm 0.19$ / $-3.61\pm 0.24$ | $\Omega_m=0.678, A=-0.534, n=-0.10$ ($2.0\times 10^{-14}$) |
| **BHT-M (free $\Omega_m$)** | 3 | 8.3903 | $-1.891$ | $+2.772$ | $+4.11$ | $+5.56$ | $-1.48\pm 0.16$ / $-1.59\pm 0.16$ / $-2.45\pm 0.23$ | Unphysical $\Omega_m=0.062, y_0=1.12$ ($1.6\times 10^{-14}$) |
| **BHT-M (phys $\Omega_m$)** | 3 | 9.1358 | $-1.145$ | $+3.517$ | $+4.85$ | $+6.31$ | $-1.77\pm 0.18$ / $-2.26\pm 0.19$ / $-2.78\pm 0.26$ | $\Omega_m=0.200, y_0=0.374$ ($3.5\times 10^{-13}$) |
| **BHT-E (free $\Omega_m$)** | 3 | 10.2810 | $0.000$ | $+4.663$ | $+6.00$ | $+7.45$ | $-1.92\pm 0.14$ / $-1.42\pm 0.12$ / $-1.39\pm 0.13$ | Exact $\Lambda$CDM ($y_0 = 0$, $4.6\times 10^{-14}$) |

#### Table B2: BAO + DES-Dovekie SNe, Free $r_d$ ($N_{\rm eff} = 1831$; $\Lambda$CDM $\chi^2 = 1645.3095$, $\Omega_m = 0.3045$)

| Model | $k$ | $\chi^2_{\min}$ | $\Delta\chi^2$ vs $\Lambda$CDM | $\Delta\chi^2$ vs $w_0w_a$ | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ | $\ln B$ (narrow / baseline / wide) | Best-fit summary & physical status |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **$w_0w_a$ (ref)** | 2 | 1638.1184 | $-7.191$ | $0.000$ | $-3.19$ | $+7.83$ | $+0.00\pm 0.11$ / $-1.72\pm 0.16$ / $-2.45\pm 0.17$ | $\Omega_m=0.313, w_0=-0.84, w_a=-0.53$ ($1.4\times 10^{-12}$) |
| **BUG-M ($n<0, z_{\rm sing}\ge 3$, free $\Omega_m$)** | 3 | 1638.6239 | $-6.686$ | $+0.505$ | $-0.69$ | $+15.85$ | $-0.52\pm 0.22$ / $-1.21\pm 0.34$ / $-2.32\pm 0.57$ | Unphysical $\Omega_m=0.123, n=-0.10, z_{\rm sing}=3.90$ ($6.8\times 10^{-13}$) |
| **BUG-M ($n<0, z_{\rm sing}\ge 3$, phys $\Omega_m$)** | 3 | 1638.9889 | $-6.321$ | $+0.870$ | $-0.32$ | $+16.22$ | $-0.43\pm 0.21$ / $-1.96\pm 0.40$ / $-1.92\pm 0.51$ | Singularity at $z_{\rm sing}=4.22$ ($\Omega_m=0.200, n=-0.25$, $2.3\times 10^{-13}$) |
| **BUG-M ($n<0, z_{\rm sing}\ge 15$, phys $\Omega_m$)** | 3 | 1639.6365 | $-5.673$ | $+1.518$ | $+0.33$ | $+16.86$ | $-0.57\pm 0.18$ / $-1.64\pm 0.33$ / $-2.40\pm 0.46$ | Hits singularity wall $f_q=0.98, z_{\rm sing}=18.6$; $\Delta\mathrm{AIC}>0$ ($1.1\times 10^{-12}$) |
| **BUG-E ($n<0$)** | 2 | 1641.3751 | $-3.935$ | $+3.257$ | $+0.07$ | $+11.09$ | $-0.20\pm 0.14$ / $-1.04\pm 0.19$ / $-2.69\pm 0.24$ | Unphysical $\Omega_m=0.900$ boundary ($4.5\times 10^{-13}$) |
| **BHT-M (free $\Omega_m$)** | 3 | 1638.5432 | $-6.766$ | $+0.425$ | $-0.77$ | $+15.77$ | $-0.48\pm 0.21$ / $-0.25\pm 0.25$ / $-1.31\pm 0.39$ | Unphysical $\Omega_m=0.058, y_0=1.25$ ($G_{\rm eff}/G=4.1$, $6.8\times 10^{-13}$) |
| **BHT-M (phys $\Omega_m$)** | 3 | 1640.1133 | $-5.196$ | $+1.995$ | $+0.80$ | $+17.34$ | $-1.40\pm 0.21$ / $-1.67\pm 0.21$ / $-2.54\pm 0.26$ | $\Omega_m=0.200, y_0=0.401$; $\Delta\mathrm{AIC}>0$ ($1.1\times 10^{-12}$) |
| **BHT-E (free $\Omega_m$)** | 3 | 1645.3095 | $0.000$ | $+7.191$ | $+6.00$ | $+22.54$ | $-2.56\pm 0.16$ / $-1.78\pm 0.14$ / $-1.60\pm 0.14$ | Exact $\Lambda$CDM ($y_0 = 0$, $1.4\times 10^{-12}$) |

*(In `BHT-E`, $\ln B$ moves from $-2.56$ to $-1.60$ on the wider $\log_{10}\beta \le 5$ prior because $\rho_\phi \propto 1/\beta \to 0$ renders the high-$\beta$ sub-volume indistinguishable from $\Lambda$CDM, pushing $B \to 1$ from below.)*

---

## 5. Stage-1 Gate Assessment & Physical Conclusions (`[DERIVED HERE]`)

The Stage-1 gate requires: **$\Delta\chi^2 \le -4$ vs $\Lambda$CDM, $\Delta\mathrm{AIC} < 0$, AND a physically sensible best fit.**

- **Gate Verdict: NO-GO.** Every variant fails at least one gate criterion:
  1. **BUG-M ($n < 0$, phantom-to-quintessence branch):** Cannot even reach recombination without a metric-signature singularity $\nu^2 = 0$; on late-time BAO-only, $\Delta\chi^2 = -2.35$ ($\Delta\mathrm{AIC} = +3.65$); on late-time BAO+SNe, it only reaches $\Delta\mathrm{AIC} < 0$ by placing a metric-signature singularity right behind DESI Ly$\alpha$ ($z_{\rm sing} \approx 3.9\text{--}4.2$, destroying the universe at $z \ge 4$). Requiring non-singularity back to $z_{\rm sing} \ge 15$ already drives $\Delta\mathrm{AIC} = +0.33 > 0$ ($\ln B = -1.64 \pm 0.33$).
  2. **BUG-M ($n > 0$):** Any physical disformal coupling $q \ge 0.05$ with moderate $n \le 10$ worsens the fit ($\Delta\chi^2 = -0.23$, $\Delta\mathrm{AIC} = +5.77$, $\ln B = -6.64$). Its only $\Delta\mathrm{AIC} < 0$ point is the extreme pathological cliff $n = 133.5, q = 0.661, H_0 = 85.8\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ that destroys spacetime in $35.5\text{ Myr}$ ($a_{\rm sing} = 1.0031$) and gives no improvement on BAO+CMB without SNe.
  3. **BUG-E ($n > 0$):** Moderate $n \in [1.5, 10]$ gives $\Delta\chi^2 = -4.09$ at the $n=10$ boundary ($\Delta\mathrm{AIC} = -0.09$, $\Delta\mathrm{BIC} = +10.94$, $\ln B = -1.36 \pm 0.14$) with no improvement on BAO+CMB ($\Delta\mathrm{AIC} = +0.57$) and no phantom crossing. Unrestricted $n \le 200$ gives $\Delta\chi^2 = -7.51$ only at an unphysical $n = 67.7$ step-cliff localized strictly at $z < 0.05$ ($w_{\rm DE}(0) = +0.061$, $\rho_{\rm DE} \to 0$ in $\sim 1.1\text{ Gyr}$, $\Delta\chi^2 = -0.52$ on BAO+CMB).
  4. **BHT-M and BHT-E (and BDUG):** Non-standard early-time physics when active; on late-time data without CMB prior, BHT-E collapses to $\Lambda$CDM ($\Delta\chi^2 = 0.000$) and BHT-M fails $\Delta\mathrm{AIC} < 0$ once $\Omega_m$ is physically bounded ($\Omega_m \in [0.20, 0.45]$: $\Delta\mathrm{AIC} = +0.80$, $\ln B = -1.67$).

**Why bimodular gravity as formulated in `2511.13562v2` fails DESI DR2 (`[DERIVED HERE]`):** The frame-dependent phantom crossing of BUG relies on $\frac{d\ln\nu^2}{d\ln a} > 0$ at late times ($z \lesssim 1$), which for the paper's power-law ansatz $\nu^2(a) = 1 - q a^n$ forces $n < 0$. That same $n < 0$ inevitably drives $\nu^2(a) \to 0$ (a metric-signature singularity) at $z_{\rm sing} = q^{1/n} - 1 \sim O(\text{few})$, colliding directly with high-$z$ observations and pre-recombination physics. Conversely, $n > 0$ preserves early-time standardness ($\nu \to 1$ as $a \to 0$) but flips the sign of the matter-frame crossing to quintessence-to-phantom, which DESI + DES-Dovekie SNe strongly disfavour ($\ln B \le -6.2$ for $q \ge 0.05$). **Stage 2 (linear perturbation stability and CLASS Boltzmann implementation) should NOT be launched** unless a future theoretical paper derives a non-singular, early-time-standard $\nu(a)$ (with a localized dip returning to $\nu \to 1$ as $a \to 0$) from first principles rather than an ad-hoc power law **[CONJECTURE]**.

---

## Record updates (for manager to merge)

### Proposed `HANDOVER.md` table row (Phase 4)
```markdown
| **P4-B1a bimodular gravity: background fit** | `research_notes/Phase 4/B1_bimodular_desi_test.md`, `tools/bimodular/` | **done — NO-GO for Stage 2.** Source equations of `2511.13562v2` verified symbolically (including Fig. 1 crossing $a_\star = 0.5848$ vs $0.585$) and coupled consistently to matter/radiation (`BUG-M/E`, `BHT-M/E`). Early-time audit flags `BUG-M/E` ($n<0$), `BHT-M`, and `BHT-E` as pre-recombination non-standard (CMB prior dropped). All $\ge 12$-start fits converged ($|\Delta\chi^2_{\text{top-2}}| < 4\times 10^{-4}$). No variant passes the gate ($\Delta\chi^2 \le -4$, $\Delta\mathrm{AIC} < 0$, physically sensible best fit): `BUG-M` ($n<0$) hits its $\nu^2=0$ metric singularity at $z_{\rm sing} \approx 3\text{--}4$ (and has $\Delta\mathrm{AIC} > 0$ once $z_{\rm sing} \ge 15$); `BUG-M` ($n>0$) is monotonically degraded by disformal $q>0$ ($\ln B \le -6.2$ for $q \ge 0.05$, $n\le 10$); `BUG-E/M` unrestricted $n \le 200$ only improves via pathological $z<0.05$ cliffs ($n=68\text{--}134$) crashing in $35\text{ Myr}\text{--}1.1\text{ Gyr}$; `BHT-E` collapses to $\Lambda$CDM and `BHT-M` requires unphysical $\Omega_m = 0.058$. Linear stability (B1b) and CLASS are cancelled. |
```

### Proposed `JOURNAL.md` entry
```markdown
## 2026-12-07 — P4-B1a, bimodular gravity (2511.13562v2) source equations & Stage-1 DESI DR2 background test (Gemini)
- Base commit `87f9fdb`. Verified `arXiv:2511.13562v2` (Hallam & Magueijo, v2 2026-06-23) via arXiv API and full LaTeX/PDF; checked all vacuum FLRW equations of BUG/DBUG and BHT/BDUG symbolically in SymPy (noting a harmless typo `A` for `N` in eq. 4.48) and reproduced Fig. 1's matter-frame phantom crossing $a_\star = 0.584813$ vs printed $0.585$ (`B1_verify.py`).
- **[DERIVED HERE]** Derived exact action-consistent matter+radiation couplings for both WEP-preserving metric choices (`BUG-M`, `BUG-E`, `BHT-M`, `BHT-E`; all symbolic residuals zero, exact $\Lambda$CDM limits $< 5\times 10^{-16}$). Early-time ($z \ge 1090$) audit showed `BUG-M/E` ($n<0$, metric singularity at $z_{\rm sing}=q^{1/n}-1$), `BHT-M` ($G_{\rm eff}(z_*)$ shift), and `BHT-E` (early cold dust $(c_0/\beta)a^{-3}$) violate pre-recombination standardness, so the `evlib` CMB prior was dropped for them (fitted to BAO-only & BAO+SNe with free $r_d$), while `BUG-E/M` ($n \ge 1.5$) is early-time standard ($|\delta H^2/H^2| \le 2\times 10^{-4}$).
- **[DERIVED HERE]** Reused `tools/everpresent/evlib.py` (`tools/bimodular/fit_bimodular.py`): reproduced EV1 references ($\Lambda$CDM $\chi^2 = 1649.8709$, $w_0w_a$ $\Delta\chi^2 = -10.5653$), ran $\ge 12$-start fits across all variants (all converged to $|\Delta\chi^2_{\text{top-2}}| < 4\times 10^{-4}$), and computed $\Delta\mathrm{AIC}$, $\Delta\mathrm{BIC}$, and defensive-IS $\ln B$ across narrow/baseline/wide priors.
- **Gate verdict: NO-GO.** `BUG-M` ($n<0$) hits $\nu^2=0$ at $z_{\rm sing} \approx 3.9\text{--}4.2$ ($\Delta\mathrm{AIC}=+0.33 > 0$, $\ln B = -1.64$ once $z_{\rm sing} \ge 15$); `BUG-M` ($n>0$) is degraded by any finite $q$ ($\ln B = -6.64$ for $q \ge 0.05, n \le 10$); `BUG-E/M` at unrestricted $n \le 200$ only improves via pathological $z<0.05$ cliffs ($n=67.7$ / $133.5$, zero BAO+CMB gain, future crunch/singularity in $1.1\text{ Gyr}$ / $35.5\text{ Myr}$); `BHT-E` collapses to $\Lambda$CDM ($\Delta\chi^2=0.000$) and `BHT-M` fails $\Delta\mathrm{AIC}<0$ for physical $\Omega_m \in [0.20,0.45]$ ($\Delta\mathrm{AIC}=+0.80, \ln B=-1.67$). Stage 2 (linear stability / CLASS) is not warranted.
- Files: `research_notes/Phase 4/B1_bimodular_desi_test.md`, `research_notes/Phase 4/B1_verify.py` (`_output.txt`, `_results.json`), `tools/bimodular/fit_bimodular.py` (`fit_output.txt`, `fit_results.json`). `HANDOVER.md`/`JOURNAL.md`/`ERRATA.md` untouched per task rules.
```
