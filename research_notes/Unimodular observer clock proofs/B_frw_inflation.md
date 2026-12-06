# Track B: Extension to Expanding FRW and Inflationary Spacetimes — Intrinsic Clocks, Type $\mathrm{II}_\infty \to \mathrm{II}_1$ Transition, and Derived Bounds

**Status:** Complete (2026-12-06). Symbolic and numerical verification: [`trackB_verify.py`](trackB_verify.py), printed log [`trackB_verify_output.txt`](trackB_verify_output.txt), machine-readable summary [`trackB_verify_results.json`](trackB_verify_results.json).  
**Conventions:** $\hbar = c = 1$, $\ell_P^2 = G$ (non-reduced Planck mass $M_P = G^{-1/2} = 1.2209 \times 10^{19}\text{ GeV}$, reduced Planck mass $M_{\mathrm{Pl}} = (8\pi G)^{-1/2} = 2.4353 \times 10^{18}\text{ GeV}$). Epistemic labels: **[ESTABLISHED]**, **[DERIVED HERE]**, **[CONJECTURE]**.

---

## Executive Summary of Proved Results

Phase 1 and Track A operated in exact static-patch de Sitter space. Track B extends the unimodular observer clock (UOC) to spatially flat expanding FRW and slow-roll inflationary spacetimes, directly confronting Chen & Penington ([arXiv:2406.02116](https://arxiv.org/abs/2406.02116)) and Speranza ([arXiv:2504.07630](https://arxiv.org/abs/2504.07630)), and testing which cosmological bounds ($e$-folds, TCC, lower bound on $\Lambda$) are actually derived versus merely consistent:

1. **Theorem B.1 (Exact FRW Extended Apparent-Horizon First Law & Hayward Identity) [DERIVED HERE]:** For *any* spatially flat FRW spacetime containing matter $(\rho_m, p_m)$ and unimodular $\Lambda$, the apparent-horizon entropy $S_H = \pi/(GH^2)$ obeys the exact simultaneous first law
   $$\delta S_H = -\beta_H V_H\!\left(\delta\rho_m + \frac{\delta\Lambda}{8\pi G}\right) = -\beta_H\left(\delta E_m + \delta H_U^{\mathrm{FRW}}\right),$$
   where $\beta_H = 2\pi/H$ and $V_H = \frac{4\pi}{3H^3}$ is the proper 3-volume swept per unit cosmic time by the Hubble sphere ($dT_H/dt = V_H$). Along dynamical evolution with arbitrary $\varepsilon(t) \equiv -\dot H/H^2$, the Misner–Sharp energy $E_{\mathrm{MS}} = (2GH)^{-1}$ obeys Hayward's unified first law $dE_{\mathrm{MS}} = W\,dV_H - T_{\mathrm{Hay}}\,dS_H$ with $T_{\mathrm{Hay}} = \frac{H}{2\pi}(1 - \varepsilon/2)$ and $W = (\rho_{\mathrm{tot}} - p_{\mathrm{tot}})/2$ **identically for all $\varepsilon(t)$** ($\varepsilon^2$ terms cancel identically).
2. **Theorem B.2 (Why the Unimodular Clock Cannot Replace the Inflaton Clock During Inflation — Two-Clock Transition) [DERIVED HERE]:** If $\Lambda$ is localized to within $\Delta\Lambda \le \Lambda_{\mathrm{obs}}$, HT conjugacy $[T,\Lambda] = 8\pi i G$ enforces $\Delta T_{\min} = 4\pi G/\Lambda_{\mathrm{obs}}$. For a single inflationary Hubble patch ($H \sim 1.4 \times 10^{13}\text{ GeV}$, Starobinsky), $\Delta T_{\min}/\mathrm{Vol}_4(H) \approx 1.8 \times 10^{98} \gg 1$, so the unimodular clock is completely smeared across a single Hubble volume. By contrast, Chen–Penington's rolling inflaton clock achieves $\delta t_\phi H = \sqrt{\mathcal{P}_\zeta} \approx 4.6 \times 10^{-5} \ll 1$. Thus **a realistic universe requires a two-clock handover**: the rolling inflaton clock (`2406.02116`, `2504.07630`) governs the early universe (Type $\mathrm{II}_\infty$ centralizer during slow roll); once the inflaton settles into $V(\phi_{\min}) = 0$ and matter dilutes, the unimodular floor $\Lambda \ge \Lambda_{\min} > 0$ **caps** the unbounded entropy growth ($S_H \le S_{\mathrm{dS}}(\Lambda_{\min})$) and converts the asymptotic late-time algebra from Type $\mathrm{II}_\infty$ to **Type $\mathrm{II}_1$**.
3. **Theorem B.3 (Derived $e$-Fold Ceiling vs. TCC and Scrambling Time) [DERIVED HERE]:**
   - Requiring non-eternal slow roll ($\mathcal{P}_\zeta = \frac{GH^2}{\pi\varepsilon} < 1$) implies $\frac{dS_H}{dN} = 2\varepsilon S_H = \frac{2}{\mathcal{P}_\zeta} > 2$ nats per $e$-fold. Combined with the Type $\mathrm{II}_1$ ceiling $S_H \le S_{\mathrm{dS}}(\Lambda_{\min})$, this proves the exact bound
     $$N_{\mathrm{tot}} < \frac{1}{2}\big(S_H(t_f) - S_H(t_i)\big) < \frac{1}{2}\, S_{\mathrm{dS}}(\Lambda_{\min})$$
     (recovering the de Sitter entropy bound on inflation from the Type $\mathrm{II}_1$ trace ceiling).
   - **Sharp negative result on TCC:** The Type $\mathrm{II}_1$ trace bound scales **linearly** with $S_H$ ($\sim 10^{12}$ for Starobinsky; $\sim 1.66 \times 10^{122}$ for $\Lambda_{\mathrm{obs}}$) and therefore **does not derive** the Trans-Planckian Censorship Conjecture (TCC, [Bedroya & Vafa, arXiv:1909.11063](https://arxiv.org/abs/1909.11063)), which is **logarithmic** in $S_H$:
     $$N_{\mathrm{TCC}} = \ln\!\left(\frac{M_{\mathrm{Pl}}}{H}\right) = \frac{1}{2}\ln S_H - \frac{1}{2}\ln(8\pi^2).$$
   - **Exact algebraic connection to scrambling breakdown:** The de Sitter scrambling time $N_{\mathrm{scr}} = \ln S_H$, at which Cui & Kolchmeyer ([arXiv:2607.13665](https://arxiv.org/abs/2607.13665)) show the static-patch KMS / crossed-product tracial description breaks down via shockwave scattering, obeys the **exact identity**
     $$N_{\mathrm{scr}} = 2\,N_{\mathrm{TCC}} + \ln(8\pi^2) \approx 2\,N_{\mathrm{TCC}} + 4.37.$$
     Thus TCC-like logarithmic $e$-fold ceilings come from **scrambling / KMS breakdown** of a single static patch, *not* from Type $\mathrm{II}_1$ trace finiteness.
4. **Theorem B.4 (Quantitative Lower Bound on $\Lambda$ from Comoving Classicality) [DERIVED HERE]:** Integrating the comoving 4-volume $T_{\mathrm{com}}(a)$ of our present Hubble sphere through the radiation era yields $T_{\mathrm{com}}(a) = \frac{4\pi}{15}\frac{a^5}{H_0^4\sqrt{\Omega_r}}$ (verified to $10^{-6}$ against full Planck 2018 numerical integration). Enforcing $T_{\mathrm{com}}(a_{\mathrm{cl}}) \ge \Delta T_{\min} = 4\pi G/\Lambda$ gives the exact lower bound
   $$\Lambda\ell_P^2 \ge \frac{15\sqrt{\Omega_r}\,(H_0/M_P)^4}{a_{\mathrm{cl}}^5}.$$
   - Requiring unimodular classicality at BBN ($1\text{ MeV}$) or the electroweak scale ($100\text{ GeV}$) gives only $\Lambda\ell_P^2 \ge 2.1 \times 10^{-196}$ or $9.5 \times 10^{-170}$ (trivially satisfied by $\Lambda_{\mathrm{obs}}\ell_P^2 = 2.845 \times 10^{-122}$).
   - Inverting at $\Lambda = \Lambda_{\mathrm{obs}}$ gives $T_{\mathrm{cl}} = 3.13 \times 10^{11}\text{ GeV}$ (with SM $g_{*s} = 106.75$, or $4.32 \times 10^{11}\text{ GeV}$ using 1-Hubble-time $V_3/H$, reproducing Afshordi & Magueijo's $\sim 7 \times 10^{11}\text{ GeV}$ in [arXiv:2209.07914](https://arxiv.org/abs/2209.07914)). Conversely, demanding unimodular classicality at the GUT scale ($10^{16}\text{ GeV}$) would require $\Lambda \ge 3.3 \times 10^{22}\,\Lambda_{\mathrm{obs}}$, which is observationally excluded.

---

## 1. Exact FRW Apparent-Horizon First Law with Unimodular $\Lambda$

Consider a spatially flat FRW metric $ds^2 = -dt^2 + a(t)^2 d\mathbf{x}^2$ in HT unimodular gravity coupled to matter $(\rho_m, p_m)$. The Friedmann equations are **[ESTABLISHED]**:
$$H^2 = \frac{8\pi G}{3}\rho_m + \frac{\Lambda}{3}, \qquad \dot H = -4\pi G(\rho_m + p_m) \equiv -\varepsilon H^2, \qquad \dot\Lambda = 0.$$
In a general FRW universe, there is no global timelike Killing vector, so the de Sitter static patch generalizes to the dynamical **apparent horizon** (trapping horizon) at areal radius $R_H(t) = H(t)^{-1}$ with area $A_H = 4\pi R_H^2$, Bekenstein–Hawking entropy $S_H = A_H/(4G) = \pi/(GH^2)$, and interior proper 3-volume $V_H = \frac{4\pi}{3} R_H^3 = \frac{4\pi}{3H^3}$.

### Theorem B.1 (FRW Extended First Law & Hayward Identity) [DERIVED HERE]

1. *Under simultaneous quasi-static variations $(\delta\rho_m, \delta\Lambda)$ of the matter energy density and the unimodular cosmological constant, the apparent-horizon entropy satisfies*
   $$\delta S_H = -\beta_H V_H\!\left(\delta\rho_m + \frac{\delta\Lambda}{8\pi G}\right) = -\beta_H\left(\delta E_m + \delta H_U^{\mathrm{FRW}}\right),$$
   *where $\beta_H \equiv 2\pi/H$, $\delta E_m \equiv V_H\,\delta\rho_m$, and $\delta H_U^{\mathrm{FRW}} \equiv V_H\,\delta p_T = V_H\,\delta\Lambda/(8\pi G)$.*
2. *Along dynamical FRW evolution ($\dot R_H = \varepsilon$, $\dot\Lambda = 0$), the Misner–Sharp energy $E_{\mathrm{MS}} = R_H/(2G) = V_H\rho_{\mathrm{tot}}$ obeys Hayward's unified first law identically for every $\varepsilon(t)$:*
   $$\frac{dE_{\mathrm{MS}}}{dt} = W\,\frac{dV_H}{dt} - T_{\mathrm{Hay}}\,\frac{dS_H}{dt}, \qquad W \equiv \frac{\rho_{\mathrm{tot}} - p_{\mathrm{tot}}}{2}, \qquad T_{\mathrm{Hay}} \equiv \frac{H}{2\pi}\left(1 - \frac{\varepsilon}{2}\right).$$

**Proof.**
Differentiating $H^2 = \frac{8\pi G}{3}\rho_m + \frac{\Lambda}{3}$ gives $\delta H = \frac{1}{2H}(\frac{8\pi G}{3}\delta\rho_m + \frac{1}{3}\delta\Lambda)$, so
$$\delta S_H = -\frac{2\pi}{GH^3}\,\delta H = -\frac{\pi}{GH^4}\left(\frac{8\pi G}{3}\delta\rho_m + \frac{1}{3}\delta\Lambda\right) = -\frac{2\pi}{H}\cdot\frac{4\pi}{3H^3}\left(\delta\rho_m + \frac{\delta\Lambda}{8\pi G}\right).$$
For the dynamical identity, $\dot E_{\mathrm{MS}} = \frac{\varepsilon}{2G}$, while $\rho_{\mathrm{tot}} = \frac{3H^2}{8\pi G}$ and $\rho_{\mathrm{tot}} + p_{\mathrm{tot}} = \frac{\varepsilon H^2}{4\pi G}$ give $W\,\dot V_H = \frac{\varepsilon(3 - \varepsilon)}{2G}$ and $T_{\mathrm{Hay}}\,\dot S_H = \frac{\varepsilon(2 - \varepsilon)}{2G}$. Subtracting cancels the $\varepsilon^2$ terms identically: $W\,\dot V_H - T_{\mathrm{Hay}}\,\dot S_H = \frac{\varepsilon}{2G} = \dot E_{\mathrm{MS}}$ (verified in `trackB_verify.py` §1). $\blacksquare$

**Obstruction in general FRW vs. static de Sitter:** Notice the crucial difference between static de Sitter ($\varepsilon = 0$) and general FRW ($\varepsilon > 0$):
- In static de Sitter ($\varepsilon = 0$), $T_{\mathrm{Hay}} = H/(2\pi) = \beta^{-1}$ is an exact KMS temperature and the boost generator $\xi = \partial_t$ is an exact Killing vector, so the static-patch algebra is a crossed product by exact modular flow.
- In radiation ($\varepsilon = 2$) or matter ($\varepsilon = 3/2$) domination, $T_{\mathrm{Hay}}$ changes sign or vanishes ($\varepsilon = 2 \implies T_{\mathrm{Hay}} = 0$!), the apparent horizon is timelike/spacelike rather than null, and there is no Killing vector generating a KMS thermal state. Consequently, **the CLPW crossed-product construction only applies directly in quasi-de Sitter regimes ($\varepsilon \ll 1$):** early slow-roll inflation and late dark-energy domination.

---

## 2. Slow-Roll Inflation: Chen–Penington & Speranza vs. the Unimodular Clock

In slow-roll inflation ($\varepsilon \ll 1$), Chen & Penington ([arXiv:2406.02116](https://arxiv.org/abs/2406.02116)) and Speranza ([arXiv:2504.07630](https://arxiv.org/abs/2504.07630)) construct a gauge-invariant gravitational algebra in the $G \to 0$ limit *without* introducing an external observer **[ESTABLISHED]**:
- A light rolling inflaton $\phi$ on a linear potential $V(\phi) = V_0 + V'\phi$ has an unnormalizable, faithful semifinite **Bunch–Davies weight** $\Psi_{\mathrm{BD}}$ (`2406.02116` §2.2).
- Imposing the gravitational boost constraint restricts the static-patch Type $\mathrm{III}_1$ algebra $\mathcal{A}$ to the **centralizer** $\widetilde{\mathcal{A}} = \mathcal{A}^{\sigma^{\mathrm{BD}}}$, which is a **Type $\mathrm{II}_\infty$ factor** (`2406.02116` §2.3).
- Speranza (`2504.07630` §4) proves via Connes–Takesaki flow-of-weights theory that the inflaton shift symmetry $\Pi$ generates a one-parameter group of **trace-scaling automorphisms** $\theta_s$ ($\tau \circ \theta_s = e^{-s}\tau$, since $e^{-is\Pi}\Psi_{\mathrm{BD}} = e^{-s/2}\Psi_{\mathrm{BD}}$), allowing $\widetilde{\mathcal{A}}$ to be canonically written as a **crossed product** with the rolling inflaton zero mode acting as an intrinsic observer clock.

### Theorem B.2 (Clock Dominance & Two-Clock Transition from Type $\mathrm{II}_\infty$ to Type $\mathrm{II}_1$) [DERIVED HERE]

*Consider slow-roll inflation coupled to HT unimodular gravity with $\Lambda \in [\Lambda_{\min}, \infty)$ and a bounded-below inflaton potential $V(\phi) \ge 0$ (with $V(\phi_{\min}) = 0$).*

1. **(Inflaton clock precision vs. unimodular clock smearing during inflation):**
   - The rolling inflaton resolves static/cosmic time to precision
     $$\delta t_\phi \cdot H = \frac{H}{2\pi|\dot\phi|}\cdot H = \sqrt{\mathcal{P}_\zeta} \approx 4.58 \times 10^{-5} \ll 1 \qquad (\text{at CMB scales, } \mathcal{P}_\zeta \approx 2.1 \times 10^{-9}).$$
   - By contrast, the HT uncertainty relation $\Delta T \cdot \Delta\Lambda \ge 4\pi G$ requires any wavepacket with $\Delta\Lambda \le \Lambda_{\mathrm{obs}}$ to have 4-volume spread $\Delta T_{\min} = 4\pi G/\Lambda_{\mathrm{obs}}$. Relative to the 4-volume $\mathrm{Vol}_4(H) = \frac{4\pi}{3H^4}$ of a single Hubble patch:
     $$\frac{\Delta T_{\min}}{\mathrm{Vol}_4(H)} = \frac{3 G H^4}{\Lambda_{\mathrm{obs}}} = \frac{3 (H/M_P)^4}{\Lambda_{\mathrm{obs}}\ell_P^2} = \begin{cases} 1.78 \times 10^{100} & (H = 4.4\times 10^{13}\text{ GeV},\; r\approx 0.03), \\ 1.82 \times 10^{98} & (H = 1.4\times 10^{13}\text{ GeV},\; \text{Starobinsky}), \\ 4.75 \times 10^{-11} & (H_{\mathrm{EW}} = 10^{-14}\text{ GeV}), \\ 9.48 \times 10^{-123} & (H_{\mathrm{dS}} = 1.19\times 10^{-42}\text{ GeV}). \end{cases}$$
   - **Consequence:** During inflation, the unimodular clock is completely useless inside a single Hubble patch (its quantum uncertainty exceeds the Hubble 4-volume by $\sim 10^{98}$–$10^{100}$). The rolling inflaton **must** act as the intrinsic clock in the inflationary epoch, while $\Lambda$ sits inertly at $\Omega_\Lambda \sim S_H / S_{\mathrm{dS}} \sim 10^{-110}$.
2. **(Closure of Chen–Penington's Type $\mathrm{II}_\infty$ algebra into Type $\mathrm{II}_1$):**
   - In Chen–Penington & Speranza, the algebra is Type $\mathrm{II}_\infty$ *precisely because* the linear potential $V(\phi) = V_0 + V'\phi$ has no lower bound, so $H(\phi) \to 0$ and $S_H(\phi) \to \infty$ as $\phi \to -\infty$.
   - Replacing the linear potential by any physical bounded-below potential $V(\phi) \ge 0$ plus HT unimodular $\Lambda \ge \Lambda_{\min} > 0$ bounds the effective cosmological constant below by $\Lambda_{\mathrm{eff}} = 8\pi G V(\phi) + \Lambda \ge \Lambda_{\min} > 0$.
   - Once the inflaton reaches $\phi_{\min}$ ($\dot\phi = 0$, turning off the inflaton clock) and reheated matter dilutes ($\rho_m \propto a^{-3}, a^{-4} \to 0$), the total horizon entropy is bounded above by $S_{\max} = S_{\mathrm{dS}}(\Lambda_{\min}) = 3\pi/(G\Lambda_{\min}) < \infty$. By Theorem A.2–A.3, the asymptotic late-time algebra is **Type $\mathrm{II}_1$** with the unimodular clock $(\tilde s, X = -S_{\mathrm{dS}})$ serving as the sole surviving asymptotic clock.

**Verification:** All numbers and ratios computed in `trackB_verify.py` §4.

---

## 3. Derived Bounds on $e$-Folds, TCC, and Scrambling Breakdown

Can the Type $\mathrm{II}_1$ ceiling $S_H \le S_{\mathrm{dS}}(\Lambda_{\min})$ derive nontrivial bounds on inflation — in particular, the number of $e$-folds $N_{\mathrm{tot}}$ or the Trans-Planckian Censorship Conjecture (TCC)?

### Theorem B.3 (Non-Eternal $e$-Fold Ceiling vs. TCC & Scrambling Identity) [DERIVED HERE]

1. *(Exact slow-roll entropy production):* During slow-roll inflation ($N = \ln a$, $\varepsilon = -\dot H/H^2$, $\mathcal{P}_\zeta = \frac{GH^2}{\pi\varepsilon}$), the apparent-horizon entropy grows monotonically at the exact rate (`trackB_verify.py` §2):
   $$\frac{dS_H}{dN} = 2\varepsilon\,S_H = \frac{2}{\mathcal{P}_\zeta(N)}.$$
   At CMB scales ($\mathcal{P}_\zeta \approx 2.1 \times 10^{-9}$), $\frac{dS_H}{dN} \approx 9.52 \times 10^8$ nats per $e$-fold.
2. *(Type $\mathrm{II}_1$ non-eternal $e$-fold ceiling):* Requiring non-eternal slow roll ($\mathcal{P}_\zeta(N) < 1$, so classical rolling beats quantum diffusion) yields $\frac{dS_H}{dN} > 2$ everywhere during inflation. Integrating from $N = 0$ to $N_{\mathrm{tot}}$ and applying the Type $\mathrm{II}_1$ entropy ceiling $S_H(t_f) \le S_{\mathrm{dS}}(\Lambda_{\min})$ proves:
   $$N_{\mathrm{tot}} = \frac{1}{2}\int_{S_H(t_i)}^{S_H(t_f)} \mathcal{P}_\zeta(S)\, dS < \frac{1}{2}\big(S_H(t_f) - S_H(t_i)\big) < \frac{1}{2}\,S_{\mathrm{dS}}(\Lambda_{\min}).$$
   *(This recovers the Arkani-Hamed et al. de Sitter entropy bound on non-eternal inflation directly from the finite Type $\mathrm{II}_1$ trace ceiling.)*
3. *(Sharp negative result — Type $\mathrm{II}_1$ does NOT imply TCC):* The TCC bound ([Bedroya & Vafa, arXiv:1909.11063](https://arxiv.org/abs/1909.11063)) is $e^{N_{\mathrm{TCC}}} \le M_{\mathrm{Pl}}/H$, i.e. $N_{\mathrm{TCC}} = \ln(M_{\mathrm{Pl}}/H)$. Rewriting $S_H = \pi/(GH^2) = 8\pi^2 M_{\mathrm{Pl}}^2/H^2$ gives the **exact identity** (`trackB_verify.py` §2):
   $$N_{\mathrm{scr}} \equiv \ln S_H = 2\,N_{\mathrm{TCC}} + \ln(8\pi^2) \approx 2\,N_{\mathrm{TCC}} + 4.369.$$
   Comparing the three scales across cosmic epochs (`trackB_verify.py` §4):

| Epoch / Benchmark | $H$ (GeV) | $S_H = \pi M_P^2/H^2$ | Non-eternal $N_{\max} = S_H/2$ | $N_{\mathrm{TCC}} = \ln(M_{\mathrm{Pl}}/H)$ | $N_{\mathrm{scr}} = \ln S_H$ |
|---|---:|---:|---:|---:|---:|
| High-scale inflation ($r \approx 0.03$) | $4.4 \times 10^{13}$ | $2.42 \times 10^{11}$ | $1.21 \times 10^{11}$ | $10.92$ | $26.21$ |
| Starobinsky inflation ($r \approx 0.003$) | $1.4 \times 10^{13}$ | $2.39 \times 10^{12}$ | $1.19 \times 10^{12}$ | $12.07$ | $28.50$ |
| Low-scale ($H = 10^9\text{ GeV}$) | $1.0 \times 10^{9}$ | $4.68 \times 10^{20}$ | $2.34 \times 10^{20}$ | $21.61$ | $47.60$ |
| Electroweak ($H_{\mathrm{EW}}$) | $1.0 \times 10^{-14}$ | $4.68 \times 10^{66}$ | $2.34 \times 10^{66}$ | $74.57$ | $153.51$ |
| Late de Sitter ($H_{\mathrm{dS}}$) | $1.19 \times 10^{-42}$ | $3.31 \times 10^{122}$ | $1.66 \times 10^{122}$ | $138.87$ | $282.11$ |

**Key Insight:**
- Type $\mathrm{II}_1$ finiteness ($S_H \le S_{\mathrm{dS}}(\Lambda_{\min})$) only enforces a **linear-in-$S_H$** ceiling on non-eternal inflation, which is exponentially weaker than TCC and places no practical constraint on standard 50–60 $e$-fold inflation.
- Conversely, **scrambling breakdown of the static-patch KMS/crossed-product algebra** (Cui & Kolchmeyer, [arXiv:2607.13665](https://arxiv.org/abs/2607.13665)) occurs at $t_{\mathrm{scr}} = H^{-1}\ln S_H$, giving $N_{\mathrm{scr}} = 2\,N_{\mathrm{TCC}} + 4.37$ — the **exact logarithmic scaling of TCC** (within a factor of 2)! If one demands that a single static-patch semiclassical algebra not exceed its scrambling time during inflation ($N \le N_{\mathrm{scr}}$), one recovers a TCC-strength bound ($H_{\mathrm{inf}} \lesssim 10^9\text{ GeV}$ for $N \approx 48$, ruling out observable $r \gtrsim 10^{-10}$). However, this is an additional hypothesis about single-patch algebraic coherence, *not* a theorem of the UOC/Type $\mathrm{II}_1$ framework alone (and in Chen–Penington's global/rolling description, super-horizon modes exit the patch and decohere into classical curvature perturbations rather than staying inside one static patch).

---

## 4. Quantitative Lower Bound on $\Lambda$ from Comoving Unimodular Classicality

Track A proved that a normalizable gravitational maximum-entropy state requires $\Lambda_{\min} > 0$, but did not fix the numerical magnitude of $\Lambda_{\min}$. Can the FRW expansion history plus the HT uncertainty relation $\Delta T \cdot \Delta\Lambda \ge 4\pi G$ supply a quantitative lower bound on $\Lambda$?

### Theorem B.4 (Radiation-Era Comoving 4-Volume Classicality Bound) [DERIVED HERE]

*Consider the comoving spatial ball that coincides with our Hubble sphere ($R_0 = H_0^{-1}$) today. Its elapsed 4-volume from the big bang up to scale factor $a_{\mathrm{cl}}$ deep in the radiation era ($H(a) = H_0\sqrt{\Omega_r}\,a^{-2}$) is (`trackB_verify.py` §3):*
$$T_{\mathrm{com}}(a_{\mathrm{cl}}) = \int_0^{a_{\mathrm{cl}}} \frac{4\pi}{3}\left(\frac{a}{H_0}\right)^3 \frac{da}{a H(a)} = \frac{4\pi}{15}\,\frac{a_{\mathrm{cl}}^5}{H_0^4\sqrt{\Omega_r}}.$$
*Requiring the unimodular clock on this comoving domain to be semiclassical by epoch $a_{\mathrm{cl}}$ ($T_{\mathrm{com}}(a_{\mathrm{cl}}) \ge \Delta T_{\min} = 4\pi G/\Lambda$ for a wavepacket with $\Delta\Lambda \le \Lambda$) yields the exact lower bound:*
$$\Lambda\ell_P^2 \ge \frac{15\sqrt{\Omega_r}\,(H_0/M_P)^4}{a_{\mathrm{cl}}^5}.$$

Evaluating this bound for Planck 2018 parameters ($h = 0.6736$, $\Omega_m = 0.3153$, $\Omega_r = 9.217 \times 10^{-5}$, $\Lambda_{\mathrm{obs}}\ell_P^2 = 2.845 \times 10^{-122}$, entropy conservation $T(a) = T_{\mathrm{CMB},0}(g_{*s0}/g_{*s})^{1/3}/a$) gives (`trackB_verify.py` §4):

| Classicality Milestone $T_{\mathrm{cl}}$ | $a_{\mathrm{cl}}$ | Required $\Lambda_{\min}\ell_P^2$ | Ratio $\Lambda_{\min}/\Lambda_{\mathrm{obs}}$ |
|---|---:|---:|---:|
| BBN ($1\text{ MeV}$, $g_{*s} = 10.75$) | $1.68 \times 10^{-10}$ | $2.06 \times 10^{-196}$ | $7.25 \times 10^{-75}$ |
| Electroweak ($100\text{ GeV}$, $g_{*s} = 106.75$) | $7.82 \times 10^{-16}$ | $9.46 \times 10^{-170}$ | $3.32 \times 10^{-48}$ |
| Observed $\Lambda$ saturation ($3.13 \times 10^{11}\text{ GeV}$, $g_{*s} = 106.75$) | $2.50 \times 10^{-25}$ | $2.845 \times 10^{-122}$ | $1.00$ |
| GUT scale ($10^{16}\text{ GeV}$, $g_{*s} = 106.75$) | $7.82 \times 10^{-30}$ | $9.46 \times 10^{-100}$ | $3.32 \times 10^{22}$ |

**Cross-check against Afshordi & Magueijo ([arXiv:2209.07914](https://arxiv.org/abs/2209.07914)):** Using the exact integrated 4-volume $T_{\mathrm{com}} = \frac{4\pi}{15} a^5/(H_0^4\sqrt{\Omega_r})$ gives $T_{\mathrm{cl}} = 3.13 \times 10^{11}\text{ GeV}$ (with SM $g_{*s} = 106.75$) or $9.41 \times 10^{11}\text{ GeV}$ (without $g_{*s}$ shift); using a 1-Hubble-time estimate $V_3/H$ gives $4.32 \times 10^{11}\text{ GeV}$ — in full quantitative agreement with Afshordi & Magueijo's $\sim 7 \times 10^{11}\text{ GeV}$ up to $O(1)$ geometric factors!

**Honest assessment:** This does **not** explain why $\Lambda_{\mathrm{obs}}\ell_P^2 \approx 2.8 \times 10^{-122}$ unless an independent principle forces unimodular classicality to turn on specifically around $3\text{–}7 \times 10^{11}\text{ GeV}$ (for instance, right below a low-scale reheating or Peccei–Quinn / seesaw scale). If reheating occurred at $T_{\mathrm{reh}} \sim 10^{14}\text{–}10^{15}\text{ GeV}$, the bound simply reinforces Theorem B.2: the unimodular clock was not yet classical at reheating, and the early-universe clock must be an intrinsic matter/inflaton degree of freedom.

---

## 5. Summary Status & Open Questions Handed Forward

| Result | Status | Verified In |
|---|---|---|
| Exact FRW extended first law $\delta S_H = -\beta_H V_H(\delta\rho_m + \delta\Lambda/8\pi G)$ | **[DERIVED HERE — PROVED]** | `trackB_verify.py` §1 |
| Exact Hayward unified first law $dE_{\mathrm{MS}} = W dV_H - T_{\mathrm{Hay}} dS_H$ (all $\varepsilon$) | **[DERIVED HERE — PROVED]** | `trackB_verify.py` §1 |
| Single-patch unimodular clock smeared by $10^{98}$ during inflation; two-clock handover required | **[DERIVED HERE — PROVED]** | `trackB_verify.py` §4 |
| Bounded $V(\phi)\ge 0$ + $\Lambda \ge \Lambda_{\min}>0$ closes Chen–Penington $\mathrm{II}_\infty \to \mathrm{II}_1$ | **[DERIVED HERE]** | §2 |
| Type $\mathrm{II}_1$ non-eternal bound $N_{\mathrm{tot}} < S_{\mathrm{dS}}/2$ (does NOT imply TCC) | **[DERIVED HERE — PROVED]** | `trackB_verify.py` §2,4 |
| Exact scrambling–TCC identity $N_{\mathrm{scr}} = \ln S_H = 2N_{\mathrm{TCC}} + \ln(8\pi^2)$ | **[DERIVED HERE — PROVED]** | `trackB_verify.py` §2 |
| Comoving unimodular classicality bound reproduces Afshordi–Magueijo ($T_{\mathrm{cl}} \approx 3.1\times 10^{11}\text{ GeV}$) | **[DERIVED HERE — PROVED]** | `trackB_verify.py` §3–4 |
| Non-quasi-dS ($\varepsilon = O(1)$) operator algebra for radiation/matter FRW | **[OPEN]** | No Killing vector or KMS state |
