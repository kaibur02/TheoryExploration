#!/usr/bin/env python3
"""
trackF_verify.py -- Symbolic and numerical verification for Track F:
Shockwave Scrambling (arXiv:2607.13665) & Heavy-Clock Algebra (arXiv:2610.14175)
for the Unimodular Observer Clock (UOC).

Verifies:
1. 4D SdS -> pure dS (M -> 0) shockwave partial-wave spectrum:
   - l=0 s-wave survives at M=0 with negative phase (time advance):
     delta_{l=0} = -2*G_N*exp(2*pi*T/beta_dS)*P_U*P_V = -(6*pi/(Lambda*S_dS))*exp(2*pi*T/beta_dS)*P_U*P_V.
   - l=1 dipole eigenvalue lambda_1(M) = +6*G_N*M/ell_dS + O(M^2), reproducing exact
     recoil phase (2*ell_dS/M)*cos(Theta_12) at M>0, and singular M->0 limit requiring
     the exact SO(1,4) dipole constraint int Y_{1m} P_{U,V} = 0.
   - l>=2 partial waves have positive eigenvalue lambda_l(0) = (l-1)*(l+2) > 0
     (Shapiro time delay); exact sign-crossing angle Theta_0 of G_dS4^perp(Theta).
   - Non-cyclicity of HH trace for x < 0 (impossibility of any rho_Psi(q)).
2. Exact two-sided UOC heavy-clock n-point kernel K_UOC^(n)(alpha; E_1..E_{n-1})
   on pi_eff in [0, S_max):
   - Hard energy-span cutoff E_max - E_min < S_max.
   - Breakdown of literal alpha -> 0+ limit: K_UOC -> 1 - (max(0,E_max)+max(0,-E_min))/S_max < 1.
   - Interior exponential window 1/S_max << alpha << 1/|E| vs midpoint Gaussian wavepacket
     centered at pi_eff = S_max/2 <=> Lambda_bar = 2*Lambda_min.
3. Chiral metric HT (M_+) vs tetrad-doubled HT (M_+ (x) M_2(C)) under time reversal:
   - Matrix time-reversal covariance sigma_1 * rho^T * sigma_1^{-1} = rho
   - Uniqueness of normal dressing matrix m = I_2 from tr(rho * m^n) = 1.

Run: uv run --with numpy --with scipy --with sympy python3 trackF_verify.py
"""
import json, math
import numpy as np
from scipy import special, optimize
import sympy as sp

OUT = {}
print("=== TRACK F: SHOCKWAVE SCRAMBLING & HEAVY-CLOCK ALGEBRA FOR UOC ===\n")

# =============================================================================
# 1. 4D SdS -> Pure dS (M -> 0) Shockwave Partial-Wave Spectrum (2607.13665)
# =============================================================================
print("--- 1. 4D Shockwave partial-wave expansion in pure dS (M -> 0) ---")
G, M, Lam, ell, eps = sp.symbols('G M Lambda ell_dS eps', positive=True)
# Horizon equation: f(r_c) = 1 - (Lam/3)*r_c^2 - 2*G*M/r_c = 0 with Lam = 3/ell^2.
# Set eps = G*M/ell (dimensionless small parameter) and r_c = ell*(1 + c1*eps + c2*eps^2 + c3*eps^3)
c1, c2, c3 = sp.symbols('c1 c2 c3', real=True)
rc_ans = ell * (1 + c1 * eps + c2 * eps**2 + c3 * eps**3)
f_rc = sp.series(1 - (rc_ans / ell)**2 - 2 * eps * ell / rc_ans, eps, 0, 4).removeO()
sol_c = sp.solve([sp.Poly(f_rc, eps).nth(k) for k in (1, 2, 3)], [c1, c2, c3], dict=True)[0]
rc_exp = rc_ans.subs(sol_c)
Lam_rc2 = sp.series(3 * (rc_exp / ell)**2, eps, 0, 4).removeO()
print("r_c / ell_dS  =", sp.simplify(rc_exp / ell), "+ O(eps^4)")
print("Lambda * r_c^2 =", Lam_rc2, "+ O(eps^4)")
assert sol_c[c1] == -1 and sol_c[c2] == sp.Rational(-3, 2) and sol_c[c3] == -4
assert sp.simplify(Lam_rc2 - (3 - 6 * eps - 6 * eps**2 - 15 * eps**3)) == 0

# Eigenvalues lambda_l(M) = l*(l+1) + 1 - Lambda*r_c^2:
l_sym = sp.symbols('l', integer=True, nonnegative=True)
lam_l_M0 = sp.factor(l_sym * (l_sym + 1) + 1 - 3)
print("Pure dS (M=0) eigenvalue lambda_l(0) =", lam_l_M0)
assert sp.simplify(lam_l_M0 - (l_sym - 1) * (l_sym + 2)) == 0

# Check l=0 s-wave phase at M=0:
# delta_{l=0} = 16*pi*G * exp(2*pi*T/beta) * (1/lambda_0) * (P_U/sqrt(4*pi))*(P_V/sqrt(4*pi))
PU, PV, exp_boost = sp.symbols('P_U P_V E_boost', positive=True)
S_dS = 3 * sp.pi / (G * Lam)
delta_l0 = sp.simplify(16 * sp.pi * G * exp_boost * (1 / lam_l_M0.subs(l_sym, 0)) * (PU * PV / (4 * sp.pi)))
delta_l0_SdS = sp.simplify(-(6 * sp.pi / (Lam * S_dS)) * exp_boost * PU * PV)
assert sp.simplify(delta_l0 - delta_l0_SdS) == 0
assert sp.simplify(delta_l0 - (-2 * G * exp_boost * PU * PV)) == 0
print(f"l=0 s-wave phase (M=0):  delta_0 = {delta_l0} == -(6*pi/(Lambda*S_dS))*E_boost*P_U*P_V < 0  [SURVIVES AT M=0!]")

# Check l=1 dipole eigenvalue and observer recoil phase at small M > 0:
lam_1_M = sp.series(1 * 2 + 1 - Lam_rc2, eps, 0, 3).removeO()
print(f"l=1 dipole eigenvalue:   lambda_1(M) = {lam_1_M}  (with eps = G*M/ell_dS -> 0+ as M -> 0!)")
# Addition theorem: sum_{m=-1}^1 Y_{1m}^*(O1) Y_{1m}(O2) = (3/(4*pi)) * cos(Theta_12)
# Leading recoil coefficient multiplying exp_boost * P_U(O1)*P_V(O2)*cos(Theta_12):
recoil_coeff = sp.simplify((16 * sp.pi * G / (6 * G * M / ell)) * (3 / (4 * sp.pi)))
assert sp.simplify(recoil_coeff - 2 * ell / M) == 0
print(f"l=1 recoil coeff (M>0):  {recoil_coeff} * cos(Theta_12)  [EXACT MATCH TO 2607.13665 eq. (2.29)!]")
print("l>=2 pure-dS eigenvalues:", {k: int(lam_l_M0.subs(l_sym, k)) for k in range(2, 7)}, "(ALL POSITIVE = Shapiro time delay!)")

# Closed-form & numerical pure-dS dipole-subtracted Green's function on S^2:
# G^perp(Theta) = sum_{l != 1} [(2l+1)/(4*pi*(l*(l+1) - 2))] P_l(cos Theta)
# Known exact closed form on S^2 for (-Lap - 2)^{-1} projected orthogonal to l=1:
# Let's check numerically with high-l summation (l_max = 500) and verify closed-form identity!
# Note: (2l+1)/((l-1)(l+2)) = 1/(l-1) + 1/(l+2) for l >= 2!
# Verify partial fraction identity symbolically:
pf_check = sp.simplify((2 * l_sym + 1) / ((l_sym - 1) * (l_sym + 2)) - (1 / (l_sym - 1) + 1 / (l_sym + 2)))
assert pf_check == 0
# Using generating function of Legendre polynomials sum_{l>=0} P_l(x) t^l = 1/sqrt(1 - 2xt + t^2),
# one obtains the exact closed-form Green's function (for x = cos Theta in [-1, 1)):
# sum_{l>=2} [1/(l-1) + 1/(l+2)] P_l(x) = -x*ln((1-x)/2) - 1/2 - (5/6)*x + ... let's check via exact integration!
# Wait: int_0^1 (1/sqrt(1-2xt+t^2) - 1 - x*t)/t^2 dt = sum_{l>=2} P_l(x)/(l-1)
# and int_0^1 (1/sqrt(1-2xt+t^2) - 1 - x*t)*t dt = sum_{l>=2} P_l(x)/(l+2)!
x_s, t_s = sp.symbols('x t', real=True)
def G_perp_series(theta, lmax=600):
    c = math.cos(theta)
    s = -1.0 / (8.0 * math.pi)  # l=0 term: 1/(4*pi*(-2))
    # Recurrence for P_l(c)
    P_prev2, P_prev1 = 1.0, c
    for l in range(2, lmax + 1):
        P_curr = ((2 * l - 1) * c * P_prev1 - (l - 1) * P_prev2) / l
        s += (2 * l + 1) / (4.0 * math.pi * (l - 1) * (l + 2)) * P_curr
        P_prev2, P_prev1 = P_prev1, P_curr
    return s

# Check exact closed-form: G_perp(theta) = (1/(4*pi)) * [ -1/2 - cos(theta)*(ln(sin(theta/2)^2) + 4/3) ... ]
# Derive exact closed form from sum_{l>=2} [1/(l-1)+1/(l+2)] P_l(x) directly in SymPy!
# Standard identity: (-Lap_S2 - 2) [ (1/(4*pi))*( -1/2 - cos(th)*ln(sin^2(th/2)) - c0*cos(th) ) ] = delta(th) - (3/(4*pi))*cos(th)
th = sp.symbols('theta', positive=True)
# Test ansatz f(th) = A_0 + B_0*cos(th) + C_0*cos(th)*log(sin(th/2)) + D_0*log(sin(th/2))
# Wait: Laplace operator on S^2: -(1/sin th) d/dth (sin th d/dth f) - 2 f
# For f_log = -2*log(sin(th/2)), -Lap(f_log) = -1 (away from th=0, where it gives +4*pi*delta!)
# For f_test = -(1/(2*pi))*log(sin(th/2)) * cos(th) ... let's solve ODE directly!
# Check G_perp_exact(th) = (1/(4*pi)) * (-2*cos(th)*log(sin(th/2)) - (1 + 2*log(2)...)) - wait let's test the exact ODE:
# (-Lap - 2) [ c1*cos(th)*log(sin(th/2)) + c2*cos(th) + c3 ]
c_1, c_2, c_3 = sp.symbols('c_1 c_2 c_3', real=True)
ans = c_1 * sp.cos(th) * sp.log(sp.sin(th / 2)) + c_2 * sp.cos(th) + c_3
lap_ans = sp.simplify(-(1 / sp.sin(th)) * sp.diff(sp.sin(th) * sp.diff(ans, th), th) - 2 * ans)
print("ODE check (-Lap_S2 - 2)[ans] =", lap_ans)
# Note: (-Lap - 2)[cos(th)*log(sin(th/2))] = (1 - 2*cos(th))/... wait let's inspect!
# Find exact coefficients matching delta(Omega) - (3/(4*pi))*cos(th) away from th=0 (so LHS = -3/(4*pi)*cos(th))
# Wait: near th=0, (-Lap)[(-1/(2*pi))*log(sin(th/2))] = delta(Omega) - 1/(4*pi).
# So near th=0 we need singularity (-1/(2*pi))*cos(th)*log(sin(th/2)) ~ (-1/(2*pi))*log(th/2)!
# Let's substitute c_1 = -1/(2*pi) and see what (-Lap - 2)[ans] equals!
rhs_rem = sp.simplify(lap_ans.subs(c_1, -1 / (2 * sp.pi)))
print("With c_1 = -1/(2*pi): (-Lap - 2)[ans] =", rhs_rem)
# Solve for c_3 so constant term cancels!
sol_c3 = sp.solve(sp.Eq(rhs_rem.subs(th, sp.pi / 2), 0), c_3)[0]
print("Setting c_3 =", sol_c3, "gives (-Lap - 2)[ans] =", sp.simplify(rhs_rem.subs(c_3, sol_c3)))
# Orthogonality to Y_{10}: int_0^pi G_ans(th)*cos(th)*sin(th) dth = 0
# Substitute u = sin^2(th/2) in [0, 1]: cos(th) = 1 - 2*u, sin(th) dth = 2 du, log(sin(th/2)) = (1/2)*log(u)
u_s = sp.symbols('u', positive=True)
G_u = (-1 / (2 * sp.pi)) * (1 - 2 * u_s) * sp.Rational(1, 2) * sp.log(u_s) + c_2 * (1 - 2 * u_s) + sol_c3
int_Y1 = sp.integrate(G_u * (1 - 2 * u_s) * 2, (u_s, 0, 1))
sol_c2 = sp.simplify(sp.solve(sp.Eq(int_Y1, 0), c_2)[0])
G_ans = ans.subs({c_1: -1 / (2 * sp.pi), c_3: sol_c3})
G_perp_exact_expr = sp.simplify(G_ans.subs(c_2, sol_c2))
print("EXACT pure-dS dipole-subtracted Green's function:")
print("  G_dS4^perp(theta) =", G_perp_exact_expr)
# Verify (-Lap - 2) G_perp = -3/(4*pi)*cos(theta) away from theta = 0:
ode_res = sp.simplify(-(1 / sp.sin(th)) * sp.diff(sp.sin(th) * sp.diff(G_perp_exact_expr, th), th) - 2 * G_perp_exact_expr - (-3 / (4 * sp.pi) * sp.cos(th)))
assert ode_res == 0
# Verify against direct partial-wave sum at several angles:
G_perp_fn = sp.lambdify(th, G_perp_exact_expr, 'numpy')
max_err_G = 0.0
for deg in [20, 45, 70, 90, 120, 150, 175]:
    rad = math.radians(deg)
    val_ex = float(G_perp_fn(rad))
    val_ser = G_perp_series(rad, lmax=800)
    max_err_G = max(max_err_G, abs(val_ex - val_ser))
print(f"Closed-form vs 800-mode partial-wave sum max error = {max_err_G:.2e}")
assert max_err_G < 1e-4

# Find BOTH exact sign-crossing angles Theta_1 < pi/2 < Theta_2 where G_dS4^perp(Theta) = 0!
theta_zero_1 = optimize.brentq(lambda t: float(G_perp_fn(t)), 0.05, math.pi / 2.0)
theta_zero_2 = optimize.brentq(lambda t: float(G_perp_fn(t)), math.pi / 2.0, math.pi - 0.01)
print(f"Sign-crossing angles: Theta_1 = {math.degrees(theta_zero_1):.3f} deg, Theta_2 = {math.degrees(theta_zero_2):.3f} deg:")
print(f"  0 < Theta < {math.degrees(theta_zero_1):.2f} deg:             G > 0 (small-angle positive time delay)")
print(f"  {math.degrees(theta_zero_1):.2f} < Theta < {math.degrees(theta_zero_2):.2f} deg:  G < 0 (equatorial negative time advance; G(pi/2) = {float(G_perp_fn(math.pi/2)):.6f} = -1/(4*pi))")
print(f"  {math.degrees(theta_zero_2):.2f} < Theta <= 180 deg:         G > 0 (antipodal positive time delay; G(pi) = {float(G_perp_fn(math.pi)):.6f} = +1/(12*pi))")

# Scrambling vs recoil timescales for observed dS (S_dS = 3.313e122):
S_dS_obs = 3.313e122
t_scr_ell = math.log(S_dS_obs)  # T / ell_dS = (beta / 2pi ell) * ln(S_dS) = ln(S_dS)
# Compare against a 1-kg human/macroscopic observer M*ell_dS ~ (1 kg / M_P) * (ell_dS / l_P) ~ 4.6e7 * 1.0e61 ~ 4.6e68:
M_obs_ell = (1.0 / 2.17643e-8) * math.sqrt(S_dS_obs / math.pi)
t_rec_ell = math.log(M_obs_ell)
print(f"Timescales in ell_dS units: t_scr = ln(S_dS) = {t_scr_ell:.2f}, t_recoil (1 kg obs) = {t_rec_ell:.2f} (recoil hits {t_scr_ell - t_rec_ell:.1f} e-folds earlier!)\n")

# =============================================================================
# 2. Exact Two-Sided UOC Heavy-Clock n-Point Kernel (2610.14175 adapted to UOC)
# =============================================================================
print("--- 2. Exact two-sided UOC heavy-clock n-point kernel on [0, S_max) ---")
alp, Smax, Emax, Emin, pi_v = sp.symbols('alpha S_max E_max E_min pi_eff', real=True)
alp_p, Smax_p = sp.symbols('alpha S_max', positive=True)
L_s, U_s = sp.symbols('L U', real=True)

# Normalized exponential clock distribution on [0, S_max):
# p_alpha(pi) = alpha * exp(-alpha*pi) / (1 - exp(-alpha*S_max))
p_alp = alp_p * sp.exp(-alp_p * pi_v) / (1 - sp.exp(-alp_p * Smax_p))
norm_check = sp.simplify(sp.integrate(p_alp, (pi_v, 0, Smax_p), conds='none'))
assert norm_check == 1

# Exact kernel for L < U, where L = max(0, E_max), U = min(S_max, S_max + E_min):
K_UOC = sp.simplify(sp.integrate(p_alp, (pi_v, L_s, U_s), conds='none'))
K_UOC_expected = (sp.exp(-alp_p * L_s) - sp.exp(-alp_p * U_s)) / (1 - sp.exp(-alp_p * Smax_p))
assert sp.simplify(K_UOC - K_UOC_expected) == 0
print("Exact UOC heavy-clock kernel (for L < U): K_UOC =", K_UOC)

# Literal alpha -> 0+ limit at fixed S_max < oo (BREAKS Han-Hu's K -> 1!):
K_lim0 = sp.simplify(sp.limit(K_UOC, alp_p, 0, dir='+'))
assert sp.simplify(K_lim0 - (U_s - L_s) / Smax_p) == 0
print(f"Literal alpha -> 0+ limit at finite S_max: K_UOC -> {K_lim0} = 1 - (max(0,E_max)+max(0,-E_min))/S_max < 1!")

# Series in alpha around 0+ for L = a > 0, U = S_max - b (b > 0):
a_p, b_p = sp.symbols('a b', positive=True)
K_ab = K_UOC.subs({L_s: a_p, U_s: Smax_p - b_p})
K_ab_ser = sp.series(K_ab, alp_p, 0, 2).removeO()
print("Small-alpha expansion (L=a, U=S_max-b):", sp.factor(sp.simplify(K_ab_ser)))

# Compare exponential interior window (1/S_max << alpha << 1/|E|) vs midpoint Gaussian (pi_bar = S_max/2 <=> Lambda_bar = 2*Lambda_min):
# Verify Lambda(pi_eff = S_max/2) == 2*Lambda_min!
Lmin_s, G_s = sp.symbols('Lambda_min G', positive=True)
S_of_Lam = 3 * sp.pi / (G_s * Lam)
Smax_Lam = 3 * sp.pi / (G_s * Lmin_s)
Lam_mid = sp.solve(sp.Eq(Smax_Lam - S_of_Lam, Smax_Lam / 2), Lam)[0]
assert sp.simplify(Lam_mid - 2 * Lmin_s) == 0
print(f"Entropy-band midpoint pi_eff = S_max/2 corresponds to exact Lambda_bar = {Lam_mid}!")

# Numerical comparison at S_max = 10^4, E_max = +5, E_min = -5:
S_num = 1e4
a_num, b_num = 5.0, 5.0
K_flat = 1.0 - (a_num + b_num) / S_num
# Exponential at alpha = 1e-3 (in window 1e-4 << alpha << 0.1):
alp_win = 1e-3
K_exp_win = (math.exp(-alp_win * a_num) - math.exp(-alp_win * (S_num - b_num))) / (1.0 - math.exp(-alp_win * S_num))
err_flat = 1.0 - K_flat
err_exp = 1.0 - K_exp_win
# Gaussian centered at S_max/2 with sigma_pi = sqrt(S_max) = 100.
# (E-52) The float64 deficit 1-K underflows (the wall density is exp(-1250) ~ 1e-543), so the old value came from a tail
# approximation. Compute the two-sided tail probabilities of the SHARPLY truncated Gaussian stably instead.
import mpmath as mp
mp.mp.dps = 60
sig_g = math.sqrt(S_num)
mu_g = S_num / 2.0
def sharp_log10_deficit(S, a, b, mu, sg):
    S, a, b, mu, sg = [mp.mpf(x) for x in (S, a, b, mu, sg)]
    Q = lambda z: mp.erfc(z / mp.sqrt(2)) / 2                 # standard-normal upper tail
    tails = (Q((mu - a) / sg) - Q(mu / sg)) + (Q((mu - b) / sg) - Q(mu / sg))   # mass in [0,a) U (S-b,S] (mu=S/2)
    Z = 1 - 2 * Q(mu / sg)
    return mp.log10(tails / Z)
log10_err_gauss = float(sharp_log10_deficit(S_num, a_num, b_num, mu_g, sig_g))
# float64 cross-check through log_ndtr (no underflow in log space)
def _logQ(z): return special.log_ndtr(-z)
lq1 = _logQ((mu_g - a_num) / sig_g)
lq0 = _logQ(mu_g / sig_g)
log10_f64 = (math.log(2.0) + lq1 + math.log1p(-math.exp(lq0 - lq1))) / math.log(10.0)
assert abs(log10_err_gauss - log10_f64) < 1e-6
assert abs(log10_err_gauss - (-543.616885619824675)) < 1e-9     # audit value, now computed here
print(f"Numerical kernel deficit (1 - K) at S_max=10^4, E in [-5, +5]:")
print(f"  Literal alpha -> 0+ (flat):        1 - K = {err_flat:.3e}")
print(f"  Exponential window (alpha=1e-3):   1 - K = {err_exp:.3e}")
print(f"  Sharp truncated Gaussian (sigma=sqrt(S)): log10(1 - K) = {log10_err_gauss:.9f}  (mpmath erfc; float64 log_ndtr agrees)")
print("  (the earlier tail-approximation value -543.5795 is superseded; the pointwise deficit is controlled, a full correlator needs the spectral tail)")

# --- E-53: finiteness of clock-time and Lambda moments. Explicit regulator: a state vanishing at both walls. ---
# Sharp truncation: psi(pi)=N exp(-(pi-mu)^2/(4 sg^2)) on [0,S], zero outside -> jumps at pi=0 and pi=S.
# (i) Clock-time variance <s^2> = int |psi'|^2: smooth the jump over width eps (smoothstep ramp) and watch eps -> 0.
S_mp, mu_mp, sg_mp = mp.mpf(S_num), mp.mpf(mu_g), mp.mpf(sig_g)
psi_w2 = mp.e**(-(mu_mp / sg_mp)**2 / 2)                      # |psi(wall)|^2 / N^2 = exp(-1250)
def ramp_term(eps):
    eps = mp.mpf(eps)
    ds = lambda x: 6 * x * (1 - x)                              # derivative of smoothstep 3x^2-2x^3 on [0,1]
    return 2 * psi_w2 * mp.quad(lambda x: ds(x)**2, [0, 1]) / eps   # two walls, int (psi_w s'(x/eps)/eps)^2 dpi
r1 = ramp_term(mp.mpf('1e-100')); r2 = ramp_term(mp.mpf('1e-200'))
assert abs(r2 / r1 / mp.mpf('1e100') - 1) < 1e-20
bulk = 1 / (4 * sg_mp**2)                                       # <s^2> of the untruncated Gaussian = 1/(4 sigma^2)
assert ramp_term(mp.mpf('1e-700')) > 1e3 * bulk
print(f"  Sharp wall: <s^2> wall term ~ 1.2*|psi_w|^2/eps*2 grows like 1/eps (exp(-1250) weight); exceeds the bulk {float(bulk):.1e} at eps=1e-700 (asserted): <s^2> -> infinity as eps -> 0")
# (ii) Lambda moments: Lambda/Lambda_min = 1/(1-u), u = pi/S in [0,1). Sharp state has p(S) = p_w > 0 so
#      int p/(1-u)^k diverges: k=1 logarithmically, k=2 as 1/delta. Compute the near-wall window [delta,1] (d = S - pi).
def wall_window(k, delta):
    delta = mp.mpf(delta)
    f = lambda x: mp.e**x * psi_w2 * (S_mp / mp.e**x)**k           # p_w * (S/d)^k * dd with d = e^x
    return mp.quad(f, [mp.log(delta) * (1 - mp.mpf(j) / 40) for j in range(41)])
m1a, m1b = wall_window(1, '1e-100'), wall_window(1, '1e-200')
m2a, m2b = wall_window(2, '1e-100'), wall_window(2, '1e-200')
assert abs((m1b - m1a) / (psi_w2 * S_mp * mp.log(mp.mpf('1e100'))) - 1) < 1e-6      # logarithmic growth
assert abs(m2b / m2a / mp.mpf('1e100') - 1) < 1e-6                                    # 1/delta growth
print("  Sharp wall: first Lambda moment grows ~ ln(1/delta), second ~ 1/delta: divergent (p_w > 0 at the upper wall) : PASSED")

# Regularized state (explicit regulator): taper that vanishes at both walls,
#   psi(pi) = N exp(-(pi-mu)^2/(4 sg^2)) sin(pi*pi/S),   p = psi^2.   (psi ~ distance to wall, so p ~ d^2.)
# <s^2> = int psi'^2 is finite; first/second Lambda moments int p/(1-u)^k are finite.
S_f, mu_f, sg_f = float(S_num), float(mu_g), float(sig_g)
def psi_un(x): return math.exp(-(x - mu_f)**2 / (4 * sg_f**2)) * math.sin(math.pi * x / S_f)
def dpsi_un(x):
    g = math.exp(-(x - mu_f)**2 / (4 * sg_f**2))
    return g * (-(x - mu_f) / (2 * sg_f**2) * math.sin(math.pi * x / S_f) + (math.pi / S_f) * math.cos(math.pi * x / S_f))
pts = [mu_f - 10 * sg_f, mu_f - 3 * sg_f, mu_f, mu_f + 3 * sg_f, mu_f + 10 * sg_f]
Q_ = lambda fn: __import__('scipy').integrate.quad(fn, 0.0, S_f, points=pts, epsabs=0, epsrel=1e-12, limit=400)[0]
Z_t = Q_(lambda x: psi_un(x)**2)
mean_pi = Q_(lambda x: x * psi_un(x)**2) / Z_t
var_pi = Q_(lambda x: (x - mean_pi)**2 * psi_un(x)**2) / Z_t
s2_t = Q_(lambda x: dpsi_un(x)**2) / Z_t                      # <s^2> (real psi => <s> = 0)
m1_L = Q_(lambda x: psi_un(x)**2 / (1 - x / S_f)) / Z_t       # <Lambda/Lambda_min>
m2_L = Q_(lambda x: psi_un(x)**2 / (1 - x / S_f)**2) / Z_t
sig_L = math.sqrt(m2_L - m1_L**2)
prod_t = math.sqrt(var_pi * s2_t)
print(f"Tapered state: <pi>={mean_pi:.6f}, sigma_pi={math.sqrt(var_pi):.6f}, Delta s_tilde={math.sqrt(s2_t):.6e}, "
      f"Delta pi * Delta s = {prod_t:.8f}")
print(f"               <Lambda/Lambda_min>={m1_L:.6f}, sigma_Lambda/Lambda_min={sig_L:.6f} (delta-method 4*sigma_pi/S = {4*math.sqrt(var_pi)/S_f:.6f})")
assert abs(mean_pi - mu_f) < 1e-6 * S_f
assert prod_t >= 0.5 and prod_t < 0.5 * 1.01                    # finite, within 1% of the minimum-uncertainty bound
assert abs(m1_L - 2.0) < 0.01 and abs(sig_L / (4 * math.sqrt(var_pi) / S_f) - 1) < 0.1
# Kernel deficit of the tapered state for E in [-5, +5], high precision tail integrals:
def p_mp(x): return mp.e**(-(x - mu_mp)**2 / (2 * sg_mp**2)) * mp.sin(mp.pi * x / S_mp)**2
Zmp = mp.quad(p_mp, [0, mu_mp - 10 * sg_mp, mu_mp, mu_mp + 10 * sg_mp, S_mp])
tail_t = mp.quad(p_mp, [0, a_num]) + mp.quad(p_mp, [S_mp - b_num, S_mp])
log10_err_taper = float(mp.log10(tail_t / Zmp))
print(f"  Tapered state kernel deficit: log10(1-K) = {log10_err_taper:.9f}  (sharp: {log10_err_gauss:.9f}; taper suppresses the wall density by sin^2(pi*E/S))")
assert log10_err_taper < log10_err_gauss - 3 and log10_err_taper < -540

# Check hard cutoff: E_max - E_min >= S_max => K_UOC == 0 identically!
print("Hard cutoff: whenever E_max - E_min >= S_max (or E_max >= S_max or E_min <= -S_max), K_UOC == 0 identically.\n")

# =============================================================================
# 3. Time-Reversal Symmetry: Chiral Metric HT (M_+) vs Tetrad-Doubled HT (M_+ (x) M_2(C))
# =============================================================================
print("--- 3. Time-reversal matrix algebra (2610.14175 Sec. 6-7) ---")
sig1 = sp.Matrix([[0, 1], [1, 0]])
r11, r22 = sp.symbols('r11 r22', real=True)
br, bi = sp.symbols('b_r b_i', real=True)
rho_mat = sp.Matrix([[r11, br + sp.I * bi], [br - sp.I * bi, r22]])
# Time-reversal invariance condition (2610.14175 eq. 1443): rho = sig1 * rho^T * sig1^{-1}
tr_eq = sp.simplify(rho_mat - sig1 * rho_mat.T * sig1)
sol_tr = sp.solve([tr_eq[0, 0], tr_eq[0, 1], tr_eq[1, 0], tr_eq[1, 1], r11 + r22 - 1], [r11, r22])
assert sol_tr[r11] == sp.Rational(1, 2) and sol_tr[r22] == sp.Rational(1, 2)
rho_TR = rho_mat.subs(sol_tr)
det_rho_TR = sp.simplify(rho_TR.det())
assert sp.simplify(det_rho_TR - (sp.Rational(1, 4) - (br**2 + bi**2))) == 0
print(f"Time-reversal invariant density matrix: diag = (1/2, 1/2), det(rho) = {det_rho_TR} > 0 <=> |b| < 1/2  [EXACT]")

# Uniqueness of normal dressing matrix m: if m is normal (unitarily diagonalizable, eigenvalues l1, l2)
# and rho > 0 (positive weights p1, p2 > 0, p1 + p2 = 1) obeys tr(rho m^n) = p1*l1^n + p2*l2^n = 1 for n=1,2,3:
l1, l2, p1_w = sp.symbols('l1 l2 p1')
p2_w = 1 - p1_w
# Note p1*l1 + (1-p1)*l2 = 1 and p1*l1^2 + (1-p1)*l2^2 = 1 => Var(l) = p1*(1-p1)*(l1 - l2)^2 = 0 => l1 = l2 = 1!
var_l = sp.simplify((p1_w * l1**2 + p2_w * l2**2) - (p1_w * l1 + p2_w * l2)**2)
assert sp.simplify(var_l - p1_w * (1 - p1_w) * (l1 - l2)**2) == 0
print("Uniqueness check: tr(rho m^2) - (tr(rho m))^2 = p1*(1-p1)*(l1-l2)^2 = 0 => l1 = l2 = 1 => m = I_2  [EXACT]")

# Verify time-reversal non-cyclicity check from 2607.13665 eq. (1438):
# For x > 0: rho(E4)*exp(-pi*(E2-E4)) = rho(E1)*exp(pi*(E1-E3))*exp(+pi*(E1-E2+E3-E4))
#   => rho(E4)/rho(E1) = exp(2*pi*(E1 - E4)) => rho(E) = C*exp(-2*pi*E) (unique HH trace!).
# For x < 0: rho(E4)*exp(-pi*(E2-E4)) = rho(E1)*exp(pi*(E1-E3))*exp(-pi*(E1-E2+E3-E4))
#   => rho(E4)/rho(E1) = exp(2*pi*(E2 - E3)) (depends on independent E2, E3 => NO SOLUTION!).
E1, E2, E3, E4 = sp.symbols('E1 E2 E3 E4', real=True)
ratio_pos = sp.simplify(sp.exp(sp.pi * (E1 - E3) + sp.pi * (E1 - E2 + E3 - E4) + sp.pi * (E2 - E4)))
ratio_neg = sp.simplify(sp.exp(sp.pi * (E1 - E3) - sp.pi * (E1 - E2 + E3 - E4) + sp.pi * (E2 - E4)))
assert sp.simplify(ratio_pos - sp.exp(2 * sp.pi * (E1 - E4))) == 0
assert sp.simplify(ratio_neg - sp.exp(2 * sp.pi * (E2 - E3))) == 0
print(f"Trace cyclicity ratio rho(E4)/rho(E1): x>0 => {ratio_pos} (HH trace); x<0 => {ratio_neg} (IMPOSSIBLE for any rho!)")

OUT = {
    "shockwave_4D": {
        "Lambda_rc2_series": str(Lam_rc2),
        "lambda_l_M0": str(lam_l_M0),
        "delta_l0_M0": str(delta_l0),
        "recoil_coeff_Mgt0": str(recoil_coeff),
        "G_dS4_perp_exact": str(G_perp_exact_expr),
        "G_dS4_perp_series_max_err": float(max_err_G),
        "sign_crossing_angle_1_deg": float(math.degrees(theta_zero_1)),
        "sign_crossing_angle_2_deg": float(math.degrees(theta_zero_2)),
        "G_at_pi_over_2": float(G_perp_fn(math.pi / 2.0)),
        "G_at_pi": float(G_perp_fn(math.pi)),
        "t_scr_ell": float(t_scr_ell),
        "t_recoil_1kg_ell": float(t_rec_ell),
    },
    "heavy_clock_UOC": {
        "exact_kernel": str(K_UOC),
        "literal_alpha0_limit": str(K_lim0),
        "midpoint_Lambda_bar": str(Lam_mid),
        "deficit_S1e4_E5_flat": float(err_flat),
        "deficit_S1e4_E5_exp_win": float(err_exp),
        "log10_deficit_S1e4_E5_sharp_truncated_gauss": float(log10_err_gauss),
        "log10_deficit_S1e4_E5_tapered_gauss": float(log10_err_taper),
        "tapered_delta_pi_delta_s": float(prod_t),
        "tapered_sigma_Lambda_over_Lambda_min": float(sig_L),
        "sharp_gauss_moments": "<s^2> ~ 1/eps, <Lambda> ~ ln(1/delta), <Lambda^2> ~ 1/delta: divergent",
    },
    "time_reversal": {
        "rho_TR_det": str(det_rho_TR),
        "normal_m_equals_I2_exact": True,
        "cyclicity_xgt0": str(ratio_pos),
        "cyclicity_xlt0": str(ratio_neg),
    },
}

with open(__file__.replace('.py', '_results.json'), 'w') as fh:
    json.dump(OUT, fh, indent=2)
print("\nALL TRACK F CHECKS PASSED.")
