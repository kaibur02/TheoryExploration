#!/usr/bin/env python3
"""
trackA_verify.py -- Symbolic and numerical verification for Track A:
"Beyond linear order: exact nonlinear unimodular clock, modular symplectomorphism,
direct-integral von Neumann algebra, trace convergence, and 4D Stokes reduction."

Run: uv run --with numpy --with scipy --with sympy python3 trackA_verify.py
"""
import json, math
import numpy as np
import sympy as sp
from scipy import integrate as sp_int

OUT = {}
print("=== TRACK A: SYMBOLIC & NUMERICAL VERIFICATION ===\n")

# Symbols (units hbar = c = 1, l_P^2 = G)
Lam, G, T, r, theta, t, Qstar = sp.symbols('Lambda G T r theta t Q_star', positive=True)
Lmin, Lmax = sp.symbols('Lambda_min Lambda_max', positive=True)
pT = Lam / (8 * sp.pi * G)

# Static patch quantities as exact functions of Lambda > 0
ell = sp.sqrt(3 / Lam)
beta = 2 * sp.pi * ell
A_hor = 4 * sp.pi * ell**2
S_dS = A_hor / (4 * G)
V_xi = sp.integrate(4 * sp.pi * r**2, (r, 0, ell))
VolS4 = sp.Rational(8, 3) * sp.pi**2 * ell**4

print("--- 1. Exact de Sitter background functions ---")
print("ell(Lambda)   =", sp.simplify(ell))
print("beta(Lambda)  =", sp.simplify(beta))
print("S_dS(Lambda)  =", sp.simplify(S_dS))
print("V_xi(Lambda)  =", sp.simplify(V_xi))
print("Vol(S^4)      =", sp.simplify(VolS4))
assert sp.simplify(beta * V_xi - VolS4) == 0, "beta * V_xi != Vol(S^4)"
print("CHECK beta*V_xi == Vol(S^4): PASSED\n")

# --- 2. Exact Nonlinear Killing-Time Symplectomorphism (T, pT) -> (tau, Q) ---
print("--- 2. Exact nonlinear Killing-time symplectomorphism (tau, Q) ---")
# First law: dS_dS/dLambda = -beta(Lambda) * dQ/dLambda
dQ_dLam = sp.simplify(-sp.diff(S_dS, Lam) / beta)
assert sp.simplify(dQ_dLam - V_xi / (8 * sp.pi * G)) == 0
Q_Lam = sp.integrate(dQ_dLam, Lam) + Qstar  # = Q_* - sqrt(3)/(G sqrt(Lambda))
tau_var = T / V_xi

# Poisson bracket {f, g} = df/dT * dg/dpT - df/dpT * dg/dT = 8 pi G (df/dT * dg/dLam - df/dLam * dg/dT)
def PB(f, g):
    return sp.simplify(8 * sp.pi * G * (sp.diff(f, T) * sp.diff(g, Lam) - sp.diff(f, Lam) * sp.diff(g, T)))

pb_tau_Q = PB(tau_var, Q_Lam)
dS_dQ = sp.simplify(sp.diff(S_dS, Lam) / sp.diff(Q_Lam, Lam))
HU_lin = sp.simplify(Lam * V_xi / (8 * sp.pi * G))

print("dQ/dLambda         =", dQ_dLam, " == V_xi/(8*pi*G)")
print("Q(Lambda)          =", Q_Lam)
print("tau(T, Lambda)     =", sp.simplify(tau_var))
print("{tau, Q}           =", pb_tau_Q)
print("dS_dS / dQ         =", dS_dQ, " vs -beta =", sp.simplify(-beta))
print("Q(Lam) - Q_star    =", sp.simplify(Q_Lam - Qstar))
print("H_U^(lin)          =", HU_lin, "  (note: Q - Q* = -2 * H_U^(lin) = -ell/G !)")
assert pb_tau_Q == 1
assert sp.simplify(dS_dQ + beta) == 0
assert sp.simplify((Q_Lam - Qstar) + 2 * HU_lin) == 0
print("Limits of Q(Lambda):")
print("  Lambda -> 0+   :", sp.limit(Q_Lam, Lam, 0, '+'))
print("  Lambda -> +oo  :", sp.limit(Q_Lam, Lam, sp.oo))
print("CHECK nonlinear Killing symplectomorphism: PASSED\n")

# Check exact Jacobian of (T, pT) -> (tau, Q)
J_killing = sp.simplify(sp.Matrix([
    [sp.diff(tau_var, T), sp.diff(tau_var, Lam) * 8 * sp.pi * G],
    [sp.diff(Q_Lam, T),   sp.diff(Q_Lam, Lam) * 8 * sp.pi * G]
]).det())
assert J_killing == 1
print("Symplectic Jacobian det d(tau,Q)/d(T,p_T) =", J_killing)

# --- 3. Exact Nonlinear Modular-Time Symplectomorphism (T, pT) -> (s_tilde, X) ---
print("\n--- 3. Exact nonlinear modular-time symplectomorphism (s_tilde, X) ---")
# Want dX = beta(Lambda) dQ = -dS_dS => X = -S_dS(Lambda)
X_Lam = -S_dS
s_tilde = T / VolS4
pb_s_X = PB(s_tilde, X_Lam)
J_mod = sp.simplify(sp.Matrix([
    [sp.diff(s_tilde, T), sp.diff(s_tilde, Lam) * 8 * sp.pi * G],
    [sp.diff(X_Lam, T),   sp.diff(X_Lam, Lam) * 8 * sp.pi * G]
]).det())
print("X(Lambda)          =", X_Lam, " = -S_dS(Lambda)")
print("s_tilde(T, Lambda) =", sp.simplify(s_tilde), " = T / Vol(S^4(Lambda))")
print("{s_tilde, X}       =", pb_s_X)
print("Jacobian det d(s_tilde,X)/d(T,p_T) =", J_mod)
assert pb_s_X == 1 and J_mod == 1

# Quantum Weyl ordering check on L^2(R_+, dLambda) where T_hat = 8*pi*i*G * d/dLambda:
# Verify [s_tilde_hat, X_hat] f(Lambda) = i * f(Lambda)
f = sp.Function('f')(Lam)
# T_hat f = 8*pi*I*G * f'(Lam)
# Weyl ordered s_tilde_hat = (1/2) * (1/VolS4 * T_hat + T_hat * 1/VolS4)
def T_hat(expr):
    return 8 * sp.pi * sp.I * G * sp.diff(expr, Lam)
def s_hat(expr):
    return sp.Rational(1, 2) * (T_hat(expr) / VolS4 + T_hat(expr / VolS4))
comm_s_X = sp.simplify(s_hat(X_Lam * f) - X_Lam * s_hat(f))
assert sp.simplify(comm_s_X - sp.I * f) == 0
print("Weyl-ordered quantum commutator [s_tilde_hat, X_hat] f =", comm_s_X, " == i*f : PASSED")

# Same check for [tau_hat, Q_hat] f = i*f
def tau_hat(expr):
    return sp.Rational(1, 2) * (T_hat(expr) / V_xi + T_hat(expr / V_xi))
comm_tau_Q = sp.simplify(tau_hat(Q_Lam * f) - Q_Lam * tau_hat(f))
assert sp.simplify(comm_tau_Q - sp.I * f) == 0
print("Weyl-ordered quantum commutator [tau_hat, Q_hat] f     =", comm_tau_Q, " == i*f : PASSED\n")

# --- 4. Exact Takesaki Dual Trace & Nonlinear Distribution on [Lambda_min, Lambda_max] ---
print("--- 4. Exact Takesaki dual trace & nonlinear moments ---")
Xmin = -3 * sp.pi / (G * Lmin)
Xmax = -3 * sp.pi / (G * Lmax)
X_sym = sp.Symbol('X', real=True)
Tr_exact = sp.simplify(sp.integrate(sp.exp(-X_sym), (X_sym, Xmin, Xmax)))
print("Tr(P_[Lmin, Lmax]) = int_{Xmin}^{Xmax} e^{-X} dX =", Tr_exact)
assert sp.simplify(Tr_exact - (sp.exp(3*sp.pi/(G*Lmin)) - sp.exp(3*sp.pi/(G*Lmax)))) == 0

Tr_UV_limit = sp.limit(Tr_exact, Lmax, sp.oo)
Tr_IR_limit = sp.limit(Tr_UV_limit, Lmin, 0, '+')
print("UV limit (Lmax -> +oo):", Tr_UV_limit, "  (FINITE!)")
print("IR limit (Lmin -> 0+) :", Tr_IR_limit, "  (ESSENTIAL DIVERGENCE!)")

# Exact moments of S = S_dS on (0, S_max] with p(S) = e^S / (e^{S_max} - 1)
S_sym, Smax = sp.symbols('S S_max', positive=True)
Z_S = sp.exp(Smax) - 1
mean_S = sp.simplify(sp.integrate(S_sym * sp.exp(S_sym), (S_sym, 0, Smax)) / Z_S)
mean_S2 = sp.simplify(sp.integrate(S_sym**2 * sp.exp(S_sym), (S_sym, 0, Smax)) / Z_S)
var_S = sp.simplify(mean_S2 - mean_S**2)
mean_gap = sp.simplify(Smax - mean_S)
print("Exact <S_max - S> =", mean_gap)
print("Exact Var(S)      =", var_S)
# Asymptotic check for S_max -> oo
print("Asymptotic S_max -> oo: <S_max - S> ->", sp.limit(mean_gap, Smax, sp.oo),
      ", Var(S) ->", sp.limit(var_S, Smax, sp.oo))

# --- 4b. Lambda moments with an explicit UV regulator (E-23) ---
# Lambda/Lambda_min = S_max/S on S in [S_min, S_max], p(S) ~ e^S. Unbounded UV support is S_min -> 0.
# Regulator: Lambda <= Lambda_max, i.e. S >= S_min = 3 pi/(G Lambda_max) > 0 (S_min = 1 <=> Lambda_max ~ Planck scale).
def lam_moments(S_hi, S_lo):
    ub = S_hi - S_lo
    pts = [min(ub, 1.0), min(ub, 10.0)] if ub > 10 else None
    def f(k):
        return sp_int.quad(lambda y: (S_hi / (S_hi - y))**k * math.exp(-y), 0, ub,
                           epsabs=0, epsrel=1e-13, limit=400, points=pts)[0]
    Z0 = f(0); m1 = f(1) / Z0; m2 = f(2) / Z0
    return m1, m2, math.sqrt(m2 - m1**2)

m1_20, m2_20, sig_20 = lam_moments(20.0, 1.0)
print(f"Controlled UV (S_max=20, S_min=1): <L/Lmin>={m1_20:.8f}, sigma_L/Lmin={sig_20:.8f} (linear estimate 1/S_max={1/20:.4f})")
assert abs(sig_20 - 0.06384414) < 1e-7          # audit value, now computed here
assert abs(sig_20 - 1/20) > 0.01                 # the old 1/S_max width is NOT the finite-S_max answer
# Large-S_max with fixed regulator: sigma = 1/S + 4/S^2 + O(S^-3) (coefficient fitted, then checked at two more scales)
for Sx in (100.0, 1000.0, 10000.0):
    _, _, sg = lam_moments(Sx, 1.0)
    resid = (sg * Sx - 1.0) * Sx            # -> 4
    print(f"  S_max={Sx:8.0f}: sigma*S_max = {sg*Sx:.8f}, (sigma*S_max-1)*S_max = {resid:.5f}")
    assert abs(resid - 4.0) < 0.25 * (1 + 100.0 / Sx)
    assert abs(sg - 1/Sx) / (1/Sx) < 0.05 + 6.0/Sx
# Divergence as the regulator is removed (S_min -> 0): analytic Ei forms for the raw moments at S_max=20.
from scipy.special import expi
def raw_moments_Ei(S_hi, S_lo):
    Z = math.exp(S_hi) - math.exp(S_lo)
    M1 = S_hi * (expi(S_hi) - expi(S_lo)) / Z
    M2 = S_hi**2 * (math.exp(S_lo)/S_lo - math.exp(S_hi)/S_hi + (expi(S_hi) - expi(S_lo))) / Z
    return M1, M2
M1a, M2a = raw_moments_Ei(20.0, 1e-4)
M1b, M2b = raw_moments_Ei(20.0, 1e-8)
M1c, M2c = raw_moments_Ei(20.0, 1.0)
assert abs(M1c - m1_20) < 1e-9 and abs(M2c - m2_20) < 1e-8      # closed form agrees with quadrature
print(f"  S_min=1e-4: <L/Lmin>={M1a:.6g}, <(L/Lmin)^2>={M2a:.6g};  S_min=1e-8: {M1b:.6g}, {M2b:.6g}")
# logarithmic growth of the mean: dM1 = (S_max/Z) ln(1e4); growth of the second moment: dM2 = S_max^2 (1/S_lo - 1/S_lo')/Z
assert abs((M1b - M1a) - 20.0 * math.log(1e4) / (math.exp(20.0) - 1)) < 0.01 * (M1b - M1a)
assert abs((M2b - M2a) - 20.0**2 * (1e8 - 1e4) / (math.exp(20.0) - 1)) < 0.01 * (M2b - M2a)
print("  mean grows ~ ln(1/S_min); second raw moment grows ~ 1/S_min: no finite Lambda sigma on UV-unbounded support  : PASSED")
SIGMA_REG = {"S_max=20,S_min=1": sig_20}

# Check general power-law measure mu(Lambda) = Lambda^alpha dLambda
# Canonical measures:
#   dX = (3*pi/G) * Lambda^{-2} dLambda     => alpha = -2 (UV convergent)
#   dQ = (sqrt(3)/(2G)) * Lambda^{-3/2} dL  => alpha = -3/2 (UV convergent)
#   dp_T = (1/8piG) dLambda                 => alpha = 0 (UV divergent!)
print("\nMeasure exponents alpha in int Lambda^alpha exp(3*pi/(G*Lambda)) dLambda:")
for name, alpha_val in [("dX (modular canonical)", -2),
                        ("dQ (Killing canonical)", sp.Rational(-3, 2)),
                        ("dp_T (HT raw momentum)", 0)]:
    uv_conv = (alpha_val < -1)
    print(f"  {name:24s}: alpha = {str(alpha_val):4s} -> IR (L->0+): DIVERGES; UV (L->oo): {'CONVERGES' if uv_conv else 'DIVERGES'}")

# Exact dX vs dQ relative shift from perturbative operator of Killing energy omega
# Q_new = Q + omega => sqrt(3)/(G sqrt(Lam_new)) = sqrt(3)/(G sqrt(Lam)) - omega
# => Lam_new / Lam = (1 - G * omega * sqrt(Lam/3))^{-2} = (1 - (beta*omega)/(2*S_dS))^{-2}
omega = sp.Symbol('omega', real=True)
eps = sp.Symbol('eps', real=True) # eps = beta * omega / S_dS = O(G)
Lam_new = Lam * (1 - eps / 2)**(-2)
S_new = sp.simplify(3 * sp.pi / (G * Lam_new))
dS_exact = sp.simplify(S_new - S_dS)
dS_series = sp.series(dS_exact.subs(eps, beta * omega / S_dS), G, 0, 3)
print("\n--- 5. Exact nonlinear shift under finite Killing energy injection omega ---")
print("Exact S_dS(Lam_new) - S_dS(Lam) =", sp.simplify(dS_exact.subs(eps, beta * omega / S_dS)))
print("Expansion in G:", dS_series)
# Notice: S_new - S_dS = -beta*omega + (beta*omega)^2 / (4 * S_dS)  EXACTLY!
check_exact_quad = sp.simplify(dS_exact.subs(eps, beta * omega / S_dS) - (-beta * omega + (beta * omega)**2 / (4 * S_dS)))
assert check_exact_quad == 0
print("EXACT IDENTITY (terminates at 2nd order!): delta S_dS = -beta*omega + (beta*omega)^2 / (4*S_dS) : PASSED!")

# Compare with Schwarzschild-de Sitter (point-mass observer of energy m at r=0) at O(G):
# Horizon solves 1 - 2*G*m/r_c - r_c^2/ell^2 = 0
m = sp.Symbol('m', positive=True)
rc_ansatz = ell + sp.Symbol('c1')*G + sp.Symbol('c2')*G**2
f_sds = sp.series(1 - 2*G*m/rc_ansatz - rc_ansatz**2/ell**2, G, 0, 3).removeO()
c1_sol = sp.solve(sp.expand(f_sds).coeff(G, 1), sp.Symbol('c1'))[0]
c2_sol = sp.solve(sp.expand(f_sds.subs(sp.Symbol('c1'), c1_sol)).coeff(G, 2), sp.Symbol('c2'))[0]
rc_exp = ell + c1_sol*G + c2_sol*G**2
dS_sds = sp.series(sp.pi*(rc_exp**2 - ell**2)/G, G, 0, 2).removeO()
print("SdS horizon r_c = ell + c1*G + c2*G^2 :", rc_exp)
print("SdS delta S_hor (up to O(G))          :", sp.simplify(dS_sds))
print("UOC delta S_hor (exact)               :", sp.simplify(-beta*m + sp.pi*G*m**2))
print("Difference (UOC - SdS) at O(G)        :", sp.simplify((-beta*m + sp.pi*G*m**2) - dS_sds))
assert sp.simplify((-beta*m + sp.pi*G*m**2) - dS_sds - 3*sp.pi*G*m**2) == 0
print("CHECK UOC vs SdS O(G) split (+3*pi*G*m^2): PASSED!")

# Also check nonlinear horizon temperature shift and Nariai-like ceiling:
# Q(Lam_new) <= Q_star requires omega < sqrt(3)/(G*sqrt(Lam)) = 2*S_dS/beta = ell/G!
print("Maximum possible Killing energy injection before Lam -> oo: omega_max = ell/G = 2*S_dS/beta")

# --- 6. Oriented local flux / Stokes calculation with explicit conventions (E-9, E-25, E-26, E-38) ---
print("\n--- 6. Oriented HT 3-form flux on the static patch (explicit orientation) ---")
# Conventions: coordinates (t, r, theta, phi) = x0..x3; orientation of the patch P is dt^dr^dtheta^dphi;
# volume form eps = sqrt(-g) dt^dr^dtheta^dphi with sqrt(-g) = r^2 sin(theta) (f * 1/f = 1).
# Boundary orientation: outward-normal-first, i.e. (n, e1, e2, e3) positive in P.
from sympy import LeviCivita
th = theta
ph = sp.Symbol('phi', real=True)
r0 = sp.Symbol('r_0', positive=True)
X4 = [t, r, th, ph]
def d3(A):
    """Exterior derivative of a 3-form given as a fully antisymmetric array A[i][j][k]; returns component (dA)_{0123}."""
    idx = (0, 1, 2, 3)
    tot = 0
    for pos, i in enumerate(idx):
        rest = [k for k in idx if k != i]
        tot += (-1)**pos * sp.diff(A[rest[0]][rest[1]][rest[2]], X4[i])
    return sp.simplify(tot)
def three_form(a):
    """A = a(r,theta) dt^dtheta^dphi as an antisymmetric array."""
    A = [[[0]*4 for _ in range(4)] for _ in range(4)]
    for perm in [(0,2,3),(2,3,0),(3,0,2),(0,3,2),(3,2,0),(2,0,3)]:
        sgn = LeviCivita(*[ (0,2,3).index(q) for q in perm ])
        A[perm[0]][perm[1]][perm[2]] = sgn * a
    return A
eps_0123 = r**2 * sp.sin(th)
a_new = (ell**3 - r**3) / 3 * sp.sin(th)          # horizon-vanishing primitive (a(ell) = 0)
a_old = (r**3 / 3 - ell**3 / 3) * sp.sin(th)      # the previous (sign-flipped) primitive
dA_new = d3(three_form(a_new)); dA_old = d3(three_form(a_old))
print("d(A3_new)_{t r th ph} / eps_{t r th ph} =", sp.simplify(dA_new / eps_0123))
print("d(A3_old)_{t r th ph} / eps_{t r th ph} =", sp.simplify(dA_old / eps_0123))
assert sp.simplify(dA_new - eps_0123) == 0        # corrected primitive: dA3 = +eps
assert sp.simplify(dA_old + eps_0123) == 0        # previous primitive had the opposite sign: dA3 = -eps

# Stokes: integral of eps over P = flux of A3 through boundary faces, with outward-normal-first orientation.
t1, t2 = sp.symbols('t_1 t_2', real=True)
vol_P = sp.integrate(sp.integrate(sp.integrate(eps_0123, (ph, 0, 2*sp.pi)), (th, 0, sp.pi)), (r, r0, ell)) * (t2 - t1)
# Orientation sign of a radial face: (n, t, th, ph) with n = +/- d_r compared with (t, r, th, ph)
perm_sign = LeviCivita(1, 0, 2, 3)                # swapping the order of (r,t) -> -1
sign_outer = +1 * perm_sign                        # n = +d_r  -> induced orientation -(t,th,ph)
sign_inner = -1 * perm_sign                        # n = -d_r  -> induced orientation +(t,th,ph)
assert sign_outer == -1 and sign_inner == +1
a_r = lambda rr: sp.integrate(sp.integrate(a_new.subs(r, rr), (ph, 0, 2*sp.pi)), (th, 0, sp.pi))
flux_outer = sign_outer * a_r(ell) * (t2 - t1)     # r = ell (horizon face)
flux_inner = sign_inner * a_r(r0) * (t2 - t1)      # r = r0 (excised worldline tube)
# t = const faces: pullback of A3 (which carries dt) vanishes since A_{r th ph} = 0
assert three_form(a_new)[1][2][3] == 0
print("Flux through r=ell face (outer, outward normal) :", sp.simplify(flux_outer))
print("Flux through r=r0 tube (inner, normal -d_r)     :", sp.simplify(flux_inner))
assert sp.simplify(flux_outer + flux_inner - vol_P) == 0
print("Stokes: int_P dA3 = int_{dP} A3 =", sp.simplify(vol_P), ": PASSED with orientation dt^dr^dOmega")
# Rate per unit t on the tube as r0 -> 0 equals V_xi (with the horizon-vanishing primitive)
rate_wl = sp.limit(sp.simplify(flux_inner / (t2 - t1)), r0, 0)
print("Worldline-tube rate (per unit t, r0 -> 0)       :", rate_wl, " == V_xi =", V_xi)
assert sp.simplify(rate_wl - V_xi) == 0
# The primitive with the opposite sign would give dA3 = -eps and the opposite boundary relation:
flux_old = sign_inner * sp.integrate(sp.integrate(a_old.subs(r, r0), (ph, 0, 2*sp.pi)), (th, 0, sp.pi)) * (t2 - t1) \
         + sign_outer * sp.integrate(sp.integrate(a_old.subs(r, ell), (ph, 0, 2*sp.pi)), (th, 0, sp.pi)) * (t2 - t1)
assert sp.simplify(flux_old + vol_P) == 0
print("Previous primitive: boundary flux = -Vol(P) (sign error detected)  : PASSED")
# Closed S^4: a smooth global primitive would give int dA3 = 0, but Vol(S^4) > 0.
assert VolS4.is_positive
print("Closed S^4: Vol(S^4) =", sp.simplify(VolS4), "> 0, so no smooth global A3 exists (Stokes); only patched / excised local primitives.")
print("Scope: [DERIVED HERE] local oriented flux identity only. The 4D worldline clock action is [CONJECTURE]; Etkin-Rassouli (2601.07911) is the 2D JT precedent.")

# Euclidean on-shell arithmetic (E-26): only the Einstein-Hilbert value is derived here.
# On round S^4: R = 4*Lam, Vol(S^4) = 24*pi^2/Lam^2, I_EH = -(1/16 pi G) int (R - 2 Lam) = -S_dS.
I_EH = sp.simplify(-(1 / (16 * sp.pi * G)) * (2 * Lam) * VolS4)
print("I_E (EH bulk on S^4) =", I_EH, " = -S_dS")
assert sp.simplify(I_EH + S_dS) == 0
print("HT boundary/Legendre ensemble for the Euclidean saddle weight: [CONJECTURE] (needs an action with flux patches or excision; not computed).")

# Numerical numbers for observed universe
c_SI = 299792458.0
G_SI = 6.67430e-11
hbar_SI = 1.054571817e-34
lP = math.sqrt(hbar_SI * G_SI / c_SI**3)
Lam_obs = 1.0890e-52  # m^-2 (from Phase 1 Planck 2018)
S_dS_obs = 3 * math.pi / (Lam_obs * lP**2)
ell_obs = math.sqrt(3 / Lam_obs)
omega_max_GeV = (ell_obs / lP) * (math.sqrt(hbar_SI * c_SI**5 / G_SI) / 1.602176634e-10) # Planck energy * ell/lP
print("\n--- 7. Numerical values for observed Lambda_obs = 1.0890e-52 m^-2 ---")
print(f"S_dS(Lambda_obs)       = {S_dS_obs:.4e}")
print(f"1/S_dS                 = {1/S_dS_obs:.4e} (leading term of sigma_Lambda/Lambda_min = 1/S + 4/S^2 with a finite UV cutoff; diverges if Lambda_max = oo)")
print(f"ell_obs / l_P          = {ell_obs/lP:.4e}")
print(f"omega_max = ell/G      = {omega_max_GeV:.4e} GeV  (note: = 2*M_dS_Nariai * 3*sqrt(3)/2)")
print(f"2nd-order correction to delta S for 1 GeV particle: (beta*omega)^2/(4*S_dS) ~ {(2*math.pi*ell_obs/(hbar_SI*c_SI/1.602176634e-10))**2 / (4*S_dS_obs):.3e}")

OUT = {
    "symplectic_check_killing": True,
    "symplectic_check_modular": True,
    "weyl_commutator_check": True,
    "exact_quadratic_dS_identity": "delta S_dS = -beta*omega + (beta*omega)^2 / (4*S_dS)",
    "trace_formula": "exp(3*pi/(G*Lambda_min)) - exp(3*pi/(G*Lambda_max))",
    "S_dS_obs": S_dS_obs,
    "sigma_Lambda_over_Lambda_min_leading_1_over_S_requires_UV_cutoff": 1.0 / S_dS_obs,
    "sigma_Lambda_over_Lambda_min_Smax20_Smin1": SIGMA_REG["S_max=20,S_min=1"],
    "sigma_Lambda_unbounded_UV": "divergent (mean ~ ln(1/S_min), second moment ~ 1/S_min)",
    "stokes_orientation": "dt^dr^dOmega, outward-normal-first; A3=(l^3-r^3)/3 sin(th) dt^dth^dph has dA3=+eps",
    "ell_obs_over_lP": ell_obs / lP,
}
with open(__file__.replace('.py', '_results.json'), 'w') as fh:
    json.dump(OUT, fh, indent=2)
print("\nALL TRACK A CHECKS PASSED.")
