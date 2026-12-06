#!/usr/bin/env python3
"""
trackA_verify.py -- Symbolic and numerical verification for Track A:
"Beyond linear order: exact nonlinear unimodular clock, modular symplectomorphism,
direct-integral von Neumann algebra, trace convergence, and 4D Stokes reduction."

Run: uv run --with numpy --with scipy --with sympy python3 trackA_verify.py
"""
import json, math
import sympy as sp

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

# --- 6. Exact 4D Static-Patch Stokes Reduction (4D analogue of Etkin-Rassouli 2601.07911) ---
print("\n--- 6. 4D Static-Patch Stokes Reduction of HT 3-form ---")
r0, Cg = sp.symbols('r_0 C_gauge', real=True)
# A_3 = (r^3/3 - C_gauge) sin(theta) dt ^ dtheta ^ dphi
# Integral over S^2 at radius r gives 4*pi*(r^3/3 - C_gauge) dt
flux_r = 4 * sp.pi * (r**3 / 3 - Cg)
flux_hor = flux_r.subs(r, ell)
flux_wl = -flux_r.subs(r, r0)  # inward orientation at excised worldline tube r = r_0
flux_sum = sp.simplify(flux_hor + flux_wl)
print("Flux on horizon r=ell (outward)  :", flux_hor)
print("Flux on worldline r=r0 (inward)  :", flux_wl)
print("Sum (gauge-invariant, r0 -> 0)   :", sp.limit(flux_sum, r0, 0), " == V_xi =", V_xi)
assert sp.simplify(sp.limit(flux_sum, r0, 0) - V_xi) == 0

# Horizon-regular gauge (required for smoothness at Euclidean bolt r = ell): flux_hor = 0 => C_gauge = ell^3/3
Cg_reg = sp.solve(flux_hor, Cg)[0]
wl_coeff = sp.simplify(sp.limit(flux_wl.subs(Cg, Cg_reg), r0, 0))
print("Horizon-regular gauge C_gauge    =", Cg_reg)
print("Induced worldline clock rate     =", wl_coeff, " == V_xi (inward oriented)!")
assert sp.simplify(wl_coeff - V_xi) == 0

# Euclidean on-shell action check for HT gravity:
# I_E = -(1/16piG) int d^4x sqrt(g) (R - 2*Lam) - (1/8piG) int Lam dA_3_E
# On round S^4: R = 4*Lam, R - 2*Lam = 2*Lam, Vol(S^4) = 24*pi^2/Lam^2
# Bulk EH term: -(1/16piG)*(2*Lam)*Vol(S^4) = -3*pi/(G*Lam) = -S_dS
#Wait: on-shell dA_3_E = sqrt(g) d^4x, so if the HT term is NOT subtracted by a boundary term (fixed T vs fixed Lambda ensemble!),
# let's check BOTH ensembles (fixed Lambda vs fixed T)!
I_EH = sp.simplify(-(1 / (16 * sp.pi * G)) * (2 * Lam) * VolS4)
I_HT_bulk = sp.simplify(-(1 / (8 * sp.pi * G)) * Lam * VolS4)
I_HT_bdy_cancel = sp.simplify(+(1 / (8 * sp.pi * G)) * Lam * VolS4)  # Legendre transform boundary term!
print("I_E (EH bulk on S^4)             =", I_EH, " = -S_dS")
print("I_E (HT topological bulk)        =", I_HT_bulk, " = -S_dS (doubles to -2*S_dS unless Legendre bdy term fixes Lambda!)")
print("I_E (EH + HT_bulk + bdy Legendre)=", sp.simplify(I_EH + I_HT_bulk + I_HT_bdy_cancel), " = -S_dS")
assert sp.simplify(I_EH + S_dS) == 0
assert sp.simplify(I_HT_bulk + S_dS) == 0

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
print(f"1/S_dS                 = {1/S_dS_obs:.4e} (exact nonlinear sigma_Lambda/Lambda_min)")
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
    "sigma_Lambda_over_Lambda_min": 1.0 / S_dS_obs,
    "ell_obs_over_lP": ell_obs / lP,
}
with open(__file__.replace('.py', '_results.json'), 'w') as fh:
    json.dump(OUT, fh, indent=2)
print("\nALL TRACK A CHECKS PASSED.")
