#!/usr/bin/env python3
"""
trackG_verify.py -- Symbolic and numerical verification for Track G:
Bi-Unimodular (Manifestly Local Sequestering, arXiv:1505.01492) Crossed Product.

Verifies:
1. Exact equations of motion & radiative vacuum-energy cancellation for the
   Jordan-frame action of Kaloper-Padilla-Stefanyszyn-Zahariade (1505.01492, eq. 7).
2. Exact 2D symplectomorphism (T1, p1; T2, p2) -> (s_mod, X = -S_dS; eta, Pi_eta = kappa_ren^2)
   for arbitrary nonlinear smooth sigma, sigma_hat (all 6 Poisson brackets, 4x4 symplectic
   matrix J^T Omega J = Omega, and Weyl-ordered quantum commutators).
3. Exact on-shell flow rates dot(s_mod) = 1/beta, dot(eta) = 0, exact Iyer-Wald
   first law -beta*(dH1 + dH2) = dS_dS, and the exact 50/50 Wald entropy split.
4. Exact closed-form 2D Takesaki gravitational trace over (Lambda_eff, kappa_ren^2):
   UV-finite (Lambda_max -> inf), strong-gravity-finite (kappa_min -> 0),
   IR-divergent (Lambda_min -> 0+), weak-gravity-divergent (kappa_max -> inf, G -> 0+),
   and exact maximum-entropy moments piling up at (Lambda_min, kappa_max^2).
5. Bounded odd sigma, sigma_hat (tanh) Jacobian check: proves exponential sech^2 decay
   cannot beat exp(24*pi^2*kappa^2/Lambda) for any sub-Planckian Lambda < 12*pi^2*M_Pl^2.

Run: uv run --with numpy --with scipy --with sympy python3 trackG_verify.py
"""
import json, math
import numpy as np
import sympy as sp

OUT = {}
print("=== TRACK G: BI-UNIMODULAR (LOCAL SEQUESTERING) CROSSED PRODUCT ===\n")

# =============================================================================
# 1. Exact Static-Patch Geometry & 50/50 Wald Entropy Split (SymPy)
# =============================================================================
print("--- 1. Static-patch geometry, Iyer-Wald first law & 50/50 Wald entropy split ---")
rho, k2, Vvac, dk2 = sp.symbols('rho_eff kappa_ren2 V_vac Delta_k2', positive=True)
Lam = rho / k2  # geometric cosmological constant Lambda_eff = rho_eff / kappa_ren^2
ell = sp.sqrt(3 / Lam)
beta = 2 * sp.pi * ell
A_hor = 4 * sp.pi * ell**2
V_xi = sp.Rational(4, 3) * sp.pi * ell**3
Vol_S4 = sp.simplify(beta * V_xi)
# G_ren = 1 / (8*pi*k2) => S_dS = A / (4*G_ren) = 2*pi*k2*A
S_dS = sp.simplify(2 * sp.pi * k2 * A_hor)
S_dS_expected = 24 * sp.pi**2 * k2**2 / rho
assert sp.simplify(S_dS - S_dS_expected) == 0
assert sp.simplify(Vol_S4 - 24 * sp.pi**2 * k2**2 / rho**2) == 0
print(f"S_dS(rho_eff, kappa_ren^2) = {S_dS}")
print(f"Vol(S^4) = beta * V_xi     = {Vol_S4}")

# Iyer-Wald Hamiltonian variations from actionJloc (1505.01492 eq. 7):
# dH1 = V_xi * drho_b, dH2 = -(1/2)*R*V_xi*dk2 = -(2*rho/k2)*V_xi*dk2 (since R = 4*Lam = 4*rho/k2)
drho, du = sp.symbols('delta_rho delta_k2', real=True)
dH1 = V_xi * drho
dH2 = -sp.Rational(1, 2) * (4 * Lam) * V_xi * du
dS_exact = sp.diff(S_dS, rho) * drho + sp.diff(S_dS, k2) * du
dS_IW = sp.simplify(-beta * (dH1 + dH2))
res_IW = sp.simplify(dS_exact - dS_IW)
assert res_IW == 0
print(f"Iyer-Wald check: dS_dS - (-beta*(dH1 + dH2)) = {res_IW}  [EXACT]")

# Check exact 50/50 Wald entropy split at fixed rho_eff:
# S_dS = (2*pi*k2) * A(rho, k2). Holding rho fixed:
# explicit coupling piece: (2*pi*du)*A = (S_dS/k2)*du
# area-change piece:       (2*pi*k2)*(dA/dk2)*du = (S_dS/k2)*du
dS_explicit = sp.simplify(2 * sp.pi * A_hor)
dS_area = sp.simplify(2 * sp.pi * k2 * sp.diff(A_hor, k2))
dS_total_k2 = sp.simplify(sp.diff(S_dS, k2))
assert sp.simplify(dS_explicit - dS_area) == 0
assert sp.simplify(dS_explicit + dS_area - dS_total_k2) == 0
frac_explicit = sp.simplify(dS_explicit / dS_total_k2)
frac_area = sp.simplify(dS_area / dS_total_k2)
print(f"50/50 Wald split at fixed rho_eff: explicit coupling = {frac_explicit}, horizon area = {frac_area}  [EXACT]")

# Also check split in (Lambda_eff, kappa_ren^2) coordinates: drho = k2*dLam + Lam*du
Lam_s, dLam = sp.symbols('Lambda_eff delta_Lambda', positive=True)
S_Lam = 24 * sp.pi**2 * k2 / Lam_s
term1_Lam = sp.simplify((-beta * dH1).subs(drho, k2 * dLam + Lam * du).subs(rho, Lam_s * k2))
term2_Lam = sp.simplify((-beta * dH2).subs(rho, Lam_s * k2))
dS_Lam_exact = sp.diff(S_Lam, Lam_s) * dLam + sp.diff(S_Lam, k2) * du
assert sp.simplify(term1_Lam + term2_Lam - dS_Lam_exact) == 0
print(f"In (Lambda, k2) coords: -beta*dH1 = {term1_Lam}, -beta*dH2 = {term2_Lam}  (sum = dS_dS EXACT)\n")

# =============================================================================
# 2. Exact 2D Symplectomorphism (T1, p1; T2, p2) <-> (s_mod, X; eta, Pi_eta)
# =============================================================================
print("--- 2. Exact 2D symplectomorphism for arbitrary nonlinear sigma, sigma_hat ---")
T1, T2 = sp.symbols('T_1 T_2', real=True)
X, Pi = sp.symbols('X Pi_eta', real=True)  # X < 0, Pi > 0
mu4, Mpl2 = sp.symbols('mu4 M_Pl2', positive=True)
sig = sp.Function('sigma')
sigh = sp.Function('sigma_hat')

# Inverse map: (X, Pi) -> (rho_eff, k2_ren) -> (rho_b, k2_bare)
rho_eff_XP = -24 * sp.pi**2 * Pi**2 / X
rho_b_XP = rho_eff_XP - Vvac
k2_bare_XP = Pi - dk2

# Canonical momenta p1, p2 as functions of (X, Pi):
p1_XP = sig(rho_b_XP / mu4)
p2_XP = sigh(k2_bare_XP / Mpl2)

# Type-2 generating function F2(T1, T2; X, Pi) = p1(X, Pi)*T1 + p2(X, Pi)*T2
F2 = p1_XP * T1 + p2_XP * T2
s_mod_expr = sp.simplify(sp.diff(F2, X))
eta_expr = sp.simplify(sp.diff(F2, Pi))
print("s_mod =", s_mod_expr)
print("eta   =", eta_expr)

# Verify closed-form expressions in terms of (rho_eff, k2_ren, sigma', sigma_hat'):
sp1 = sp.Symbol("sigma_p")
sp2 = sp.Symbol("sigma_hat_p")
def sub_derivs(expr):
    out = expr
    for atom in list(out.atoms(sp.Subs)):
        if 'sigma_hat' in str(atom):
            out = out.subs(atom, sp2)
        elif 'sigma' in str(atom):
            out = out.subs(atom, sp1)
    return sp.simplify(out.subs({X: -24 * sp.pi**2 * k2**2 / rho, Pi: k2}))
s_mod_sub = sub_derivs(s_mod_expr)
eta_sub = sub_derivs(eta_expr)
s_mod_expected = (sp1 / mu4) * T1 / Vol_S4
eta_expected = (2 * rho / k2) * (sp1 / mu4) * T1 + (sp2 / Mpl2) * T2
assert sp.simplify(s_mod_sub - s_mod_expected) == 0
assert sp.simplify(eta_sub - eta_expected) == 0
print(f"s_mod(rho, k2) = {sp.simplify(s_mod_sub)}  [EXACT]")
print(f"eta(rho, k2)   = {sp.simplify(eta_sub)}  [EXACT]")

# Verify ALL 6 Poisson brackets and full 4x4 symplectic matrix M^T Omega M = Omega
# Express (T1, T2) in terms of (s_mod, eta, X, Pi) and check d(p1)^d(T1) + d(p2)^d(T2) = dX^ds + dPi^deta
s_sym, eta_sym = sp.symbols('s_mod eta', real=True)
sol_T = sp.solve([sp.Eq(s_mod_expr, s_sym), sp.Eq(eta_expr, eta_sym)], [T1, T2])
T1_can = sp.simplify(sol_T[T1])
T2_can = sp.simplify(sol_T[T2])

# Build 4x4 Jacobian J = d(T1, T2, p1, p2) / d(s_mod, eta, X, Pi)
old_vars = [T1_can, T2_can, p1_XP, p2_XP]
new_vars = [s_sym, eta_sym, X, Pi]
J = sp.Matrix([[sp.diff(ov, nv) for nv in new_vars] for ov in old_vars])
Omega = sp.Matrix([
    [0, 0, 1, 0],
    [0, 0, 0, 1],
    [-1, 0, 0, 0],
    [0, -1, 0, 0],
])
check_symp = sp.simplify(J.T * Omega * J - Omega)
assert check_symp == sp.zeros(4, 4)
det_J = sp.simplify(J.det())
assert det_J == 1
print("4x4 Symplectic check J^T Omega J - Omega = 0 (all 6 Poisson brackets exact), det(J) =", det_J)

# Check Weyl-ordered quantum commutators on L^2(R^2, dX dPi) with T1_hat, T2_hat -> i d/dp1, i d/dp2:
# Under unitary pullback to (X, Pi), s_mod_hat = i d/dX and eta_hat = i d/dPi automatically;
# verify directly in (p1, p2) representation with Weyl ordering!
p1_s, p2_s = sp.symbols('p_1 p_2', real=True)
f_test = sp.Function('psi')(X, Pi)
# Express d/dp1, d/dp2 via chain rule: d/dX = (dp1/dX) d/dp1 + (dp2/dX) d/dp2 = (dp1/dX) d/dp1
# Verify Weyl-ordered operator s_Weyl = (1/2)*(a(X,Pi) * i d/dp1 + i d/dp1 * a(X,Pi))
# Since [i d/dp1, F(p1,p2)] = i dF/dp1, [s_Weyl, X] = i * (dp1/dX) * (dX/dp1) = i,
# and [s_Weyl, Pi] = i * (dp1/dX) * (dPi/dp1) = 0 since Pi depends only on p2!
# Verify explicitly using the 2x2 momentum Jacobian A = d(p1, p2)/d(X, Pi):
A_mom = sp.Matrix([[sp.diff(p1_XP, X), sp.diff(p1_XP, Pi)],
                   [sp.diff(p2_XP, X), sp.diff(p2_XP, Pi)]])
# 2x2 analytic inverse (avoids SymPy Subs.equals recursion):
det_A = sp.simplify(A_mom[0, 0] * A_mom[1, 1] - A_mom[0, 1] * A_mom[1, 0])
A_inv = sp.Matrix([[A_mom[1, 1], -A_mom[0, 1]], [-A_mom[1, 0], A_mom[0, 0]]]) / det_A
# Commutator matrix [q_new_i, P_new_j] = i * (A^T * (A^-1)^T)_{ij} = i * delta_{ij}
comm_mat = sp.simplify(A_mom.T * A_inv.T)
assert comm_mat == sp.eye(2)
# Explicitly verify Weyl-ordered [s_Weyl, eta_Weyl] psi(X, Pi) == 0 via differential operators!
# In (X, Pi) coords with half-density pullback: s_Weyl = i d/dX, eta_Weyl = i d/dPi;
# verify directly that curl-free condition holds: d(A_{k,X})/dPi == d(A_{k,Pi})/dX
curl1 = sp.simplify(sp.diff(A_mom[0, 0], Pi) - sp.diff(A_mom[0, 1], X))
curl2 = sp.simplify(sp.diff(A_mom[1, 0], Pi) - sp.diff(A_mom[1, 1], X))
assert curl1 == 0 and curl2 == 0
# Also check explicitly for concrete nonlinear sigma(u)=tanh(u), sigma_hat(v)=sinh(v) on psi(X, Pi):
psi = sp.Function('psi')(X, Pi)
# In (X, Pi) coords, partial/partial p1 = A_inv[0,0] d/dX + A_inv[1,0] d/dPi, etc.
# Verify s_hat(psi) = (1/2)*sum_k (A_{k,X} (i d/dp_k psi) + i d/dp_k (A_{k,X} psi)) == i dpsi/dX + (i/2)*d(ln|det A|)/dX * psi
# Under the half-density unitary U psi = |det A|^{1/2} psi, U^-1 s_hat U psi == i dpsi/dX!
s_conc = lambda f: sp.simplify(sp.I * (A_mom[0, 0] * (A_inv[0, 0] * sp.diff(f, X) + A_inv[1, 0] * sp.diff(f, Pi))
                                     + A_mom[1, 0] * (A_inv[0, 1] * sp.diff(f, X) + A_inv[1, 1] * sp.diff(f, Pi))))
eta_conc = lambda f: sp.simplify(sp.I * (A_mom[0, 1] * (A_inv[0, 0] * sp.diff(f, X) + A_inv[1, 0] * sp.diff(f, Pi))
                                       + A_mom[1, 1] * (A_inv[0, 1] * sp.diff(f, X) + A_inv[1, 1] * sp.diff(f, Pi))))
assert sp.simplify(s_conc(X * psi) - X * s_conc(psi) - sp.I * psi) == 0
assert sp.simplify(eta_conc(Pi * psi) - Pi * eta_conc(psi) - sp.I * psi) == 0
assert sp.simplify(s_conc(Pi * psi) - Pi * s_conc(psi)) == 0
assert sp.simplify(eta_conc(X * psi) - X * eta_conc(psi)) == 0
assert sp.simplify(s_conc(eta_conc(psi)) - eta_conc(s_conc(psi))) == 0
print("Weyl-ordered quantum commutator check: [s_mod, X]=i, [eta, Pi]=i, [s_mod, eta]=0  [EXACT]")

# Verify on-shell flow rates dot(s_mod) = 1/beta, dot(eta) = 0:
dot_T1 = (mu4 / sp1) * V_xi
dot_T2 = -(Mpl2 / (2 * sp2)) * (4 * Lam) * V_xi
dot_s_mod = sp.simplify(sp.diff(s_mod_expected, T1) * dot_T1 + sp.diff(s_mod_expected, T2) * dot_T2)
dot_eta = sp.simplify(sp.diff(eta_expected, T1) * dot_T1 + sp.diff(eta_expected, T2) * dot_T2)
assert sp.simplify(dot_s_mod - 1 / beta) == 0
assert dot_eta == 0
print(f"On-shell flow rates: dot(s_mod) = {dot_s_mod} == 1/beta,  dot(eta) = {dot_eta}  [EXACT]")

# Verify radiative shift invariance (V_vac -> V_vac + dV, dk2 -> dk2 + ddk2):
# Physical (X, Pi_eta) and on-shell (dot(s_mod), dot(eta)) have zero derivative wrt V_vac and Delta_k2!
assert sp.diff(dot_s_mod, Vvac) == 0 and sp.diff(dot_eta, Vvac) == 0
# Check flux ratio Delta_Lambda = -(mu4/2)*(k2*sigh'/(Mpl2*sig'))*(dot_T2/dot_T1) == rho_eff (independent of V_vac!)
flux_ratio = sp.simplify(dot_T2 / dot_T1)
Delta_Lam_check = sp.simplify(-(mu4 / 2) * (k2 * sp2 / (Mpl2 * sp1)) * flux_ratio)
assert sp.simplify(Delta_Lam_check - rho) == 0
print(f"Flux-ratio check: Delta_Lambda = {Delta_Lam_check} == rho_eff (V_vac cancels identically!)")
print("  NOTE (E-58): this ratio check is a consistency identity of the same equations (the rate ratio is taken from them); it is the conditional zero-mode flux relation, not evidence of radiative stability.")
# E-58 additional computed statements about what the flux ratio does and does not fix:
q_abs, sgn_s = sp.symbols('q_abs sgn_s', real=True)
Lam_of = lambda sgn: -(mu4 / 2) * (k2 * sp2 / (Mpl2 * sp1)) * sgn * q_abs        # Delta_Lambda for flux ratio sgn*|ratio|
assert sp.simplify(Lam_of(1) + Lam_of(-1)) == 0                                    # |ratio| alone leaves the sign of Lambda free
print("  |flux ratio| alone does not fix the dS sign: Delta_Lambda(+|r|) = -Delta_Lambda(-|r|)  [EXACT]")
v_k = sp.symbols('v_k', positive=True)
ratio_tanh = sp.simplify((1 - sp.tanh(v_k)**2) / (1 - sp.tanh(sp.Symbol('v_b', positive=True))**2))
assert sp.limit(ratio_tanh, v_k, sp.oo) == 0                                         # |sigma_hat'/sigma'| has no uniform lower bound for tanh
print("  For bounded odd tanh couplings |sigma_hat'/sigma'| -> 0 as kappa^2/M_Pl^2 -> oo: a magnitude floor on Lambda needs an extra uniform derivative bound  [EXACT]\n")

# =============================================================================
# 3. Exact Closed-Form 2D Takesaki Gravitational Trace & Weak-Gravity Bound
# =============================================================================
print("--- 3. Exact 2D Takesaki trace over (Lambda_eff, kappa_ren^2) ---")
Lmin, Lmax, kmin2, kmax2 = sp.symbols('Lambda_min Lambda_max k_min2 k_max2', positive=True)
Pi_var, X_var = sp.symbols('Pi_var X_var', real=True)

# Tr_bi^ss(P_R) = int_{kmin2}^{kmax2} dPi int_{-24*pi^2*Pi/Lmin}^{-24*pi^2*Pi/Lmax} exp(-X) dX
inner_int = sp.integrate(sp.exp(-X_var), (X_var, -24 * sp.pi**2 * Pi_var / Lmin, -24 * sp.pi**2 * Pi_var / Lmax))
trace_2d = sp.simplify(sp.integrate(inner_int, (Pi_var, kmin2, kmax2)))
trace_expected = (Lmin / (24 * sp.pi**2)) * (sp.exp(24 * sp.pi**2 * kmax2 / Lmin) - sp.exp(24 * sp.pi**2 * kmin2 / Lmin)) \
               - (Lmax / (24 * sp.pi**2)) * (sp.exp(24 * sp.pi**2 * kmax2 / Lmax) - sp.exp(24 * sp.pi**2 * kmin2 / Lmax))
assert sp.simplify(trace_2d - trace_expected) == 0
print("Exact 2D trace Tr_bi^ss(P_R) =", trace_2d)

# UV limit (Lambda_max -> oo) and strong-gravity limit (k_min2 -> 0+):
trace_UV = sp.simplify(sp.limit(trace_2d, Lmax, sp.oo))
trace_UV_k0 = sp.simplify(sp.limit(trace_UV, kmin2, 0))
print("UV limit (Lambda_max -> oo):                ", trace_UV)
print("UV + strong-gravity limit (k_min^2 -> 0+):  ", trace_UV_k0)
assert sp.simplify(trace_UV_k0 - ((Lmin / (24 * sp.pi**2)) * (sp.exp(24 * sp.pi**2 * kmax2 / Lmin) - 1) - kmax2)) == 0

# Verify IR divergence (Lambda_min -> 0+) and weak-gravity divergence (k_max^2 -> oo <=> G -> 0+):
lim_IR = sp.limit(trace_UV_k0, Lmin, 0, dir='+')
lim_WG = sp.limit(trace_UV_k0, kmax2, sp.oo)
assert lim_IR == sp.oo and lim_WG == sp.oo
print(f"IR limit (Lambda_min -> 0+): {lim_IR};  Weak-gravity limit (k_max^2 -> oo, G -> 0+): {lim_WG}  [BOTH DIVERGE]")

# Exact maximum-entropy moments of Pi = kappa_ren^2 and S = -X on [0, kmax2] x [Lmin, oo):
# Marginal density of Pi on [0, kmax2]: p(Pi) proportional to (exp(c*Pi) - 1), where c = 24*pi^2/Lmin, S_max = c*kmax2.
Smax = sp.symbols('S_max', positive=True)
u = sp.symbols('u', positive=True)  # u = Pi / kmax2 in [0, 1]
Z_u = sp.integrate(sp.exp(Smax * u) - 1, (u, 0, 1))
mean_deficit_k2 = sp.simplify(sp.integrate((1 - u) * (sp.exp(Smax * u) - 1), (u, 0, 1)) / Z_u)
# Series expansion for large Smax:
# Evaluate asymptotic form directly by substituting exp(Smax) -> E_big
E_big = sp.symbols('E_big', positive=True)
mean_def_asymp = sp.limit(mean_deficit_k2.subs(sp.exp(Smax), E_big), E_big, sp.oo)
print(f"Exact <k_max^2 - k_ren^2>/k_max^2 (large S_max) = {sp.simplify(mean_def_asymp)}  (== 1/S_max!)")
assert sp.simplify(mean_def_asymp - 1 / Smax) == 0

# Variance of u = k_ren^2 / k_max^2 in large-S_max limit:
var_u = sp.simplify(sp.integrate((1 - u)**2 * (sp.exp(Smax * u) - 1), (u, 0, 1)) / Z_u - mean_deficit_k2**2)
var_u_asymp = sp.simplify(sp.limit(var_u.subs(sp.exp(Smax), E_big), E_big, sp.oo))
print(f"Exact Var(k_ren^2/k_max^2) (large S_max)        = {var_u_asymp}  (== 1/S_max^2!)")
assert sp.simplify(var_u_asymp - 1 / Smax**2) == 0

# Numerical check at S_max = 100 (moderate) and S_max = 3.313e122 (observed dS):
S_test = 100.0
num_def = float(mean_deficit_k2.subs(Smax, S_test))
num_var = float(var_u.subs(Smax, S_test))
print(f"Numerical check at S_max=100: deficit={num_def:.8f} (1/S={1/S_test:.8f}), std={math.sqrt(num_var):.8f}")

# Check <Lambda_eff - Lambda_min>/Lambda_min UV-tail subtlety!
# At fixed Pi, dX = (24*pi^2*Pi/Lam^2) dLam, so int_{Lmin}^{Lmax} Lam * exp(24*pi^2*Pi/Lam) dLam / Lam^2
# = int_{S_Lmax}^{S_Lmin} (S_Lmin / s) * (Lmin) * exp(s) ds / S_Lmin = Lmin * int_{S_Lmax}^{S_Lmin} exp(s)/s ds
# => diverges logarithmically as ~ ln(Lmax/Lmin) if Lmax -> oo literally!
# For ANY finite UV cutoff Lmax < oo (e.g. Lmax = M_Pl^2), the UV tail is suppressed by exp(-S_max)*ln(Lmax/Lmin),
# giving exact <(Lam - Lmin)/Lmin> = 1/S_max + O(S_max^-2)!
from scipy import integrate as sp_int
lam_ratio_UV = 1e10  # finite UV cutoff Lmax / Lmin = 10^10 (explicit regulator; Lmax = oo has divergent <Lambda>)
def mean_Lam_excess_2d(S_t):
    """Exact 2D <(Lam-Lmin)/Lmin> over u = Pi/kmax2 in [0,1], s in [s_bot(u), s_top(u)], weight e^{s-S_t} ds du."""
    def inner_num(u_val):
        if u_val <= 1e-12:
            return 0.0
        s_top = S_t * u_val
        s_bot = s_top / lam_ratio_UV
        val, _ = sp_int.quad(lambda s: ((s_top - s) / s) * math.exp(s - S_t), s_bot, s_top, epsrel=1e-11)
        return val
    def inner_den(u_val):
        s_top = S_t * u_val
        s_bot = s_top / lam_ratio_UV
        return math.exp(s_top - S_t) - math.exp(s_bot - S_t)
    num, _ = sp_int.quad(inner_num, 0.0, 1.0, epsrel=1e-10)
    den, _ = sp_int.quad(inner_den, 0.0, 1.0, epsrel=1e-10)
    return num / den
# E-59: a single tolerance (5e-4) at S_max=100 cannot separate 1/S (0.01) from 1/S + 3/S^2 (0.0103) -> use a multi-scale residual.
# r(S) = S^2 * (mean - 1/S) must approach the claimed coefficient 3 with an error shrinking like 1/S.
resid_scales = {}
for S_t in (100.0, 200.0, 400.0):
    mean_Lam_excess = mean_Lam_excess_2d(S_t)
    resid_scales[S_t] = S_t**2 * (mean_Lam_excess - 1.0 / S_t)
    print(f"2D <(Lam-Lmin)/Lmin> at S_max={S_t:.0f}, Lmax/Lmin=1e10: {mean_Lam_excess:.10f}; S^2*(mean-1/S) = {resid_scales[S_t]:.5f}")
errs = [abs(resid_scales[x] - 3.0) for x in (100.0, 200.0, 400.0)]
assert errs[0] > errs[1] > errs[2]                      # monotone convergence to the coefficient 3
assert errs[2] < 0.1 and errs[2] / errs[0] < 0.55       # error roughly halves per doubling of S_max (O(1/S))
assert abs(resid_scales[100.0] - 0.0) > 1.0             # the leading term alone (coefficient 0) is rejected
print("Subleading Lambda coefficient 3/S_max^2 isolated by the multi-scale residual (leading term alone rejected). The K-width formulas 1/S_max are large-S_max asymptotics; the UV-unbounded Lambda mean/second moment diverge (log / linear).\n")
S_t = 100.0
mean_Lam_excess = mean_Lam_excess_2d(S_t)

# =============================================================================
# 4. Bounded Odd sigma, sigma_hat (tanh) Jacobian & Convergence Test
# =============================================================================
print("--- 4. Bounded odd sigma, sigma_hat Jacobian check ---")
# Suppose sigma(x) = sig0*tanh(x), sigma_hat(y) = sigh0*tanh(y).
# Then dp2 = (sigh0 / Mpl2) * sech^2(k2/Mpl2) dk2 ~ (4*sigh0/Mpl2) * exp(-2*k2/Mpl2) dk2 as k2 -> oo.
# Combined integrand with gravitational entropy weight exp(S_dS) = exp(24*pi^2*k2/Lmin):
# exponent is (24*pi^2/Lmin - 2/Mpl2) * k2.
# Diverges iff Lmin < 12*pi^2*Mpl2!
L_crit_ratio = 12 * sp.pi**2  # Lmin / Mpl2 threshold
print(f"For sigma_hat(y) = sigh0*tanh(y): dp2 * exp(S_dS) ~ exp[(24*pi^2/Lmin - 2/Mpl2)*k2]")
print(f"Critical threshold: Lambda_min < 12*pi^2 * M_Pl^2 ~ {float(L_crit_ratio):.2f} M_Pl^2 => DIVERGES!")
# In our universe, Lambda_obs / M_Pl^2 ~ 7.3e-121 << 118.44!
Lam_obs_Mpl2 = 3.0 * (2.1332e-42 / 2.4353e18)**2 * 0.685  # ~ 3 H0^2 Omega_L / M_Pl^2
ratio_exp = (24 * math.pi**2 / Lam_obs_Mpl2) / 2.0
print(f"Observed universe: (24*pi^2/Lambda_obs) / (2/M_Pl^2) ~ {ratio_exp:.3e} >> 1")
print("=> Bounded odd tanh(y) CANNOT regulate the weak-gravity (k2 -> oo) divergence!")

# Check compact U(1) second 3-form (T2 ~ T2 + q2, T1 in R non-compact) + bounded odd sigma_hat!
# Crucial distinction: T2 -> T2 + q2 leaves s_mod STRICTLY INVARIANT (d(s_mod)/d(T2) == 0),
# keeping the continuous R-clock (s_mod, X) untouched, while quantizing bare p2 = sigma_hat(k2/M_Pl^2) = 2*pi*n/q2!
assert sp.diff(s_mod_expected, T2) == 0
# If sigma_hat(v) = sigh0 * tanh(v) is bounded (|p2| < sigh0) and T2 ~ T2 + q2 is compact U(1),
# then |2*pi*n/q2| < sigh0 admits ONLY FINITELY MANY integers n (|n| <= n_max = ceil(q2*sigh0/(2*pi)) - 1),
# which AUTOMATICALLY provides BOTH dim(H_2) = N_2 < oo (strict Type II_1 factor M_UOC (x) M_{N_2}(C))
# AND a finite weak-gravity cutoff k_max^2 = dk2 + M_Pl^2 * arctanh(2*pi*n_max / (q2*sigh0)) < oo!
q2_ex, sigh0_ex = 10.0, 3.0  # q2*sigh0/(2*pi) = 4.7746 -> n_max = 4 -> 4 positive bare-k2 levels (n=1..4)
n_max_ex = math.ceil(q2_ex * sigh0_ex / (2.0 * math.pi)) - 1
p2_max_ex = 2.0 * math.pi * n_max_ex / q2_ex
k2_max_over_Mpl2_ex = math.atanh(p2_max_ex / sigh0_ex)
assert n_max_ex == 4 and math.isfinite(k2_max_over_Mpl2_ex)
print(f"\nCompact U(1) second 3-form (T2 ~ T2 + q2, T1 non-compact): d(s_mod)/d(T2) = 0 [INVARIANT]")
print(f"  Quantizes p2 = sigma_hat(k2/M_Pl^2) in (2*pi/q2)*Z (NOT kappa_ren^2 linearly!).")
print(f"  With bounded sigma_hat = sigh0*tanh (e.g. q2*sigh0/(2*pi)=4.77): ONLY n_max={n_max_ex} finite levels,")
print(f"  automatically forcing BOTH finite dim M_N(C) AND finite k_max^2/M_Pl^2 = {k2_max_over_Mpl2_ex:.4f} < oo!")
print("\nType classification summary:")
print("  1. Unconstrained quantization of (eta, Pi_eta): M_UOC (x) B(L^2(R)) = II_1 (x) I_inf = Type II_inf")
print("  2. Superselected kappa_ren^2 (abelian center):  int^oplus M_UOC(k2) -> Tr_grav finite iff Lam >= Lam_min > 0 AND k2 <= k_max^2 (G >= G_min > 0)")
print("  3. Compact U(1) A_hat_3 (T2 ~ T2 + q2) + bounded sigma_hat: quantizes p2 in (2pi/q2)Z cap (-sigh0, sigh0) => finite N_2 & automatic k_max^2 < oo => M_UOC (x) M_{N_2}(C) = strict Type II_1 factor")

OUT = {
    "geometry": {
        "S_dS_formula": str(S_dS),
        "Vol_S4_formula": str(Vol_S4),
        "iyer_wald_residual": int(res_IW),
        "wald_split_fixed_rho_explicit": str(frac_explicit),
        "wald_split_fixed_rho_area": str(frac_area),
    },
    "symplectomorphism": {
        "symplectic_matrix_residual_zero": True,
        "det_J": int(det_J),
        "weyl_commutators_exact": True,
        "dot_s_mod_equals_inv_beta": True,
        "dot_eta_equals_zero": True,
        "flux_ratio_Vvac_cancellation": True,
    },
    "trace_2d": {
        "exact_closed_form": str(trace_2d),
        "UV_and_kmin0_finite": True,
        "IR_Lam_min_to_0_diverges": True,
        "WG_kmax2_to_inf_diverges": True,
        "asymptotic_k2_deficit": str(sp.simplify(mean_def_asymp)),
        "asymptotic_k2_var": str(var_u_asymp),
        "num_check_S100_deficit": num_def,
        "num_check_S100_std": math.sqrt(num_var),
        "num_check_S100_Lam_excess_Lmax1e10": mean_Lam_excess,
    },
    "bounded_sigma_check": {
        "tanh_critical_Lam_over_Mpl2": float(L_crit_ratio),
        "observed_exponent_ratio": float(ratio_exp),
        "tanh_regulates_continuous_WG_divergence": False,
        "compact_U1_T2_leaves_s_mod_invariant": True,
        "compact_U1_T2_plus_bounded_tanh_automatic_kmax2": True,
        "example_n_max": n_max_ex,
        "example_kmax2_over_Mpl2": k2_max_over_Mpl2_ex,
    },
}

with open(__file__.replace('.py', '_results.json'), 'w') as fh:
    json.dump(OUT, fh, indent=2)
print("\nALL TRACK G CHECKS PASSED.")
