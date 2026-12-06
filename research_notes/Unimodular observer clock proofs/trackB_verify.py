#!/usr/bin/env python3
"""
trackB_verify.py -- Symbolic and numerical verification for Track B:
"FRW & Inflation Extension: extended FRW apparent-horizon first law, Hayward identity,
inflaton vs unimodular clocks, non-eternal e-fold ceiling vs TCC & scrambling time,
and unimodular classicality lower bound on Lambda."

Run: uv run --with numpy --with scipy --with sympy python3 trackB_verify.py
"""
import json, math
import numpy as np
from scipy import integrate
import sympy as sp

OUT = {}
print("=== TRACK B: SYMBOLIC & NUMERICAL VERIFICATION ===\n")

# =============================================================================
# 1. Exact FRW Extended Apparent-Horizon First Law & Hayward Identity (SymPy)
# =============================================================================
print("--- 1. Exact FRW apparent-horizon first law & Hayward unified first law ---")
H, G, eps, rho_m, p_m, Lam = sp.symbols('H G epsilon rho_m p_m Lambda', positive=True)
d_rhom, d_Lam = sp.symbols('delta_rhom delta_Lambda', real=True)

R_H = 1 / H
A_H = 4 * sp.pi * R_H**2
S_H = A_H / (4 * G)          # = pi / (G H^2)
V_H = sp.Rational(4, 3) * sp.pi * R_H**3
beta_H = 2 * sp.pi / H

# Friedmann: H^2 = (8*pi*G/3)*rho_m + Lam/3
# => dH = (1/(2H)) * ((8*pi*G/3)*d_rhom + d_Lam/3)
dH = (sp.Rational(8, 3) * sp.pi * G * d_rhom + sp.Rational(1, 3) * d_Lam) / (2 * H)
dS_H = sp.simplify(sp.diff(S_H, H) * dH)
rhs_first_law = sp.simplify(-beta_H * V_H * (d_rhom + d_Lam / (8 * sp.pi * G)))
print("delta S_H (from Friedmann) =", dS_H)
print("-beta_H * V_H * (drho + dLam/8piG) =", rhs_first_law)
assert sp.simplify(dS_H - rhs_first_law) == 0
print("CHECK FRW extended first law: PASSED")

# Exact Hayward unified first law dE_MS = W dV_H - T_Hay dS_H along FRW evolution
# dot(H) = -eps * H^2 => dot(R_H) = eps
# rho_tot = 3 H^2 / (8 pi G);  rho_tot + p_tot = -dot(H)/(4 pi G) = eps H^2 / (4 pi G)
rho_tot = 3 * H**2 / (8 * sp.pi * G)
p_tot = eps * H**2 / (4 * sp.pi * G) - rho_tot
W = sp.simplify((rho_tot - p_tot) / 2)
E_MS = R_H / (2 * G)
dE_dt = sp.simplify(sp.diff(E_MS, H) * (-eps * H**2))
dV_dt = sp.simplify(sp.diff(V_H, H) * (-eps * H**2))
dS_dt = sp.simplify(sp.diff(S_H, H) * (-eps * H**2))
T_Hay = (H / (2 * sp.pi)) * (1 - eps / 2)

hayward_resid = sp.simplify(dE_dt - (W * dV_dt - T_Hay * dS_dt))
print("dE_MS/dt               =", dE_dt)
print("W dV_H/dt              =", sp.simplify(W * dV_dt))
print("T_Hay dS_H/dt          =", sp.simplify(T_Hay * dS_dt))
print("Hayward residual       =", hayward_resid)
assert hayward_resid == 0
print("CHECK exact Hayward unified first law for arbitrary eps(t): PASSED\n")

# =============================================================================
# 2. Slow-Roll Entropy Production, Non-Eternal Bound, TCC & Scrambling Time
# =============================================================================
print("--- 2. Slow-roll entropy rate, non-eternal bound, TCC & scrambling time ---")
# dS_H / dN = (dS_H/dt)/H = 2*eps*S_H
dS_dN = sp.simplify(dS_dt / H)
P_zeta = G * H**2 / (sp.pi * eps)  # standard slow-roll curvature power spectrum
assert sp.simplify(dS_dN - 2 * eps * S_H) == 0
assert sp.simplify(dS_dN - 2 / P_zeta) == 0
print("dS_H / dN =", dS_dN, " == 2*eps*S_H == 2/P_zeta : PASSED")

# Relation between N_TCC = ln(M_Pl / H) (reduced M_Pl = 1/sqrt(8*pi*G)) and N_scr = ln(S_H):
M_Pl_red = 1 / sp.sqrt(8 * sp.pi * G)
N_TCC = sp.log(M_Pl_red / H)
N_scr = sp.log(S_H)
diff_scr_2TCC = sp.simplify(sp.expand_log(N_scr - 2 * N_TCC, force=True))
print("N_scr - 2 * N_TCC =", diff_scr_2TCC, "=", float(diff_scr_2TCC))
assert sp.simplify(diff_scr_2TCC - sp.log(8 * sp.pi**2)) == 0
print("CHECK N_scr = 2*N_TCC + ln(8*pi^2) : PASSED\n")

# =============================================================================
# 3. Exact Radiation-Era Comoving 4-Volume Integral (SymPy)
# =============================================================================
print("--- 3. Exact radiation-era comoving 4-volume & classicality bound ---")
a_cl, H0, Or, a_var = sp.symbols('a_cl H_0 Omega_r a', positive=True)
# In radiation era: H(a) = H0 * sqrt(Or) / a^2, dt = da / (a H) = a da / (H0 sqrt(Or))
# Comoving Hubble sphere of radius R(a) = a / H0 has 3-volume V3(a) = (4*pi/3)*(a/H0)^3
# Elapsed 4-volume from 0 to a_cl: int_0^{a_cl} V3(a) dt
T_com_rad = sp.integrate(sp.Rational(4, 3) * sp.pi * (a_var / H0)**3 * a_var / (H0 * sp.sqrt(Or)), (a_var, 0, a_cl))
print("Exact radiation-era T_com(a_cl) =", T_com_rad)
assert sp.simplify(T_com_rad - 4 * sp.pi * a_cl**5 / (15 * H0**4 * sp.sqrt(Or))) == 0
# Condition T_com(a_cl) >= 4*pi*G / Lambda => Lambda >= 15 * G * H0^4 * sqrt(Or) / a_cl^5
Lam_min_rad = sp.simplify(4 * sp.pi * G / T_com_rad)
print("Unimodular classicality bound Lambda_min(a_cl) =", Lam_min_rad)
print("CHECK radiation-era T_com = (4*pi/15) a_cl^5 / (H0^4 sqrt(Or)): PASSED\n")

# =============================================================================
# 4. Numerical Evaluations (Planck 2018 LCDM + Inflation Benchmarks)
# =============================================================================
print("--- 4. Numerical evaluations (Planck 2018 + inflation benchmarks) ---")
c_SI    = 299792458.0
G_SI    = 6.67430e-11
hbar_SI = 1.054571817e-34
kB_SI   = 1.380649e-23
eV_J    = 1.602176634e-19
GeV_J   = 1e9 * eV_J
Mpc     = 3.0856775814913673e22

lP      = math.sqrt(hbar_SI * G_SI / c_SI**3)      # m
MP_GeV  = math.sqrt(hbar_SI * c_SI**5 / G_SI) / GeV_J             # non-reduced ~1.2209e19 GeV
MPl_GeV = MP_GeV / math.sqrt(8 * math.pi)                         # reduced ~2.4354e18 GeV
T_CMB_K = 2.7255
T_CMB_GeV = kB_SI * T_CMB_K / GeV_J                               # ~2.3486e-13 GeV

# Planck 2018 base LCDM
h0 = 0.6736
Om0 = 0.3153
Neff = 3.044
omg_g = 2.4728e-5
omg_r = omg_g * (1 + 0.22710731766 * Neff)
Or0 = omg_r / h0**2
OL0 = 1.0 - Om0 - Or0
H0_SI = h0 * 100e3 / Mpc
H0_GeV = hbar_SI * H0_SI / GeV_J
Lam_obs = 3 * OL0 * H0_SI**2 / c_SI**2  # m^-2
Lam_obs_Pl = Lam_obs * lP**2            # dimensionless Lambda * l_P^2
H_dS_GeV = H0_GeV * math.sqrt(OL0)
S_dS_obs = 3 * math.pi / Lam_obs_Pl

print(f"M_P (non-red) = {MP_GeV:.4e} GeV ; M_Pl (reduced) = {MPl_GeV:.4e} GeV")
print(f"H0            = {H0_GeV:.4e} GeV ; H_dS = {H_dS_GeV:.4e} GeV")
print(f"Lambda_obs*lP^2 = {Lam_obs_Pl:.4e} ; S_dS(Lambda_obs) = {S_dS_obs:.4e}")

# Inflationary & cosmological scale benchmarks: H -> S_H, N_non_eternal, N_TCC, N_scr, clock precision
P_zeta_CMB = 2.1e-9  # Planck 2018 A_s
benchmarks = [
    ("High-scale inflation (r~0.03)", 4.4e13),
    ("Starobinsky inflation (r~0.003)", 1.4e13),
    ("TCC-compatible 45 e-folds", 1.0e9),
    ("Electroweak scale H_EW", 1.0e-14),
    ("Late de Sitter (H_dS)", H_dS_GeV),
]
print("\nScale benchmarks (S_H, non-eternal N_max=S_H/2, N_TCC=ln(M_Pl/H), N_scr=ln(S_H)):")
bench_out = []
for name, H_val in benchmarks:
    S_val = math.pi * (MP_GeV / H_val)**2
    N_ne  = 0.5 * S_val
    N_tcc = math.log(MPl_GeV / H_val)
    N_scr_val = math.log(S_val)
    # Single-Hubble-patch unimodular clock fractional uncertainty if Delta Lambda <= Lambda_obs:
    # Delta T_min / Vol_4(H) = (4*pi*G/Lam_obs) / (4*pi/(3*H^4)) = 3*G*H^4 / Lam_obs = 3*(H/M_P)^4 / Lam_obs_Pl
    dT_over_VH = 3 * (H_val / MP_GeV)**4 / Lam_obs_Pl
    print(f"  {name:34s}: H={H_val:.2e} GeV | S_H={S_val:.2e} | N_ne={N_ne:.2e} | N_TCC={N_tcc:6.2f} | N_scr={N_scr_val:6.2f} | dT_min/Vol4(H)={dT_over_VH:.2e}")
    bench_out.append(dict(name=name, H_GeV=H_val, S_H=S_val, N_non_eternal=N_ne, N_TCC=N_tcc, N_scr=N_scr_val, dT_min_over_Vol4H=dT_over_VH))

# Inflaton clock resolution in Hubble units at CMB scales: dt_phi * H = sqrt(P_zeta)
dt_phi_H = math.sqrt(P_zeta_CMB)
print(f"\nInflaton clock precision at CMB scales: delta_t_phi * H = sqrt(P_zeta) = {dt_phi_H:.3e} << 1")
print(f"Entropy growth rate at CMB scales: dS_H/dN = 2/P_zeta = {2/P_zeta_CMB:.3e} nats/e-fold")

# Exact numerical integral of T_com(a) in Planck-2018 LCDM + radiation
# T_com(a) in units of H0^-4: (4*pi/3) * int_0^a a'^3 da' / (a' E(a')) = (4*pi/3) * int_0^a a'^2 da' / E(a')
def E_lcdm(a):
    return math.sqrt(Or0 / a**4 + Om0 / a**3 + OL0)

def T_com_H0units(a_target):
    val, _ = integrate.quad(lambda a: (4 * math.pi / 3) * a**2 / E_lcdm(a), 0.0, a_target, epsabs=0, epsrel=1e-11)
    return val

# Compare exact analytic radiation-era formula vs full numerical integral at a_cl
# Condition T_com(a_cl) * (c/H0)^4 = 4*pi*l_P^2 / Lam_obs
# => T_com_H0units(a_cl) = 4*pi*l_P^2 * (H0/c)^4 / Lam_obs = (4*pi / (3*OL0)) * (H0_SI*lP/c)^2 = (4*pi/(3*OL0)) * (H0_GeV/MP_GeV)^2
target_Tcom_H0 = (4 * math.pi) * (H0_GeV / MP_GeV)**2 / (3 * OL0)
# Analytic radiation estimate: (4*pi/15) * a^5 / sqrt(Or0) = target
a_cl_analytic = (15 * math.sqrt(Or0) * target_Tcom_H0 / (4 * math.pi))**(1/5)
T_cl_analytic_GeV = T_CMB_GeV / a_cl_analytic
# Check full integral at a_cl_analytic
T_com_at_acl = T_com_H0units(a_cl_analytic)
# Also check using 1-Hubble-time estimate V3(a)/H(a) (without the 1/5 factor, closer to Afshordi-Magueijo):
a_cl_no5 = (3 * math.sqrt(Or0) * target_Tcom_H0 / (4 * math.pi))**(1/5)
T_cl_no5_GeV = T_CMB_GeV / a_cl_no5
# Note also g_*(T) entropy conservation: T(a) = T_CMB0 * (g_*s0 / g_*s(T))^(1/3) / a
# With g_*s0 = 3.938 and SM high-T g_*s = 106.75: factor = (3.938/106.75)^(1/3) = 0.3329
g_factor = (3.938 / 106.75)**(1/3)
T_cl_SM_GeV = T_cl_analytic_GeV * g_factor
T_cl_no5_SM_GeV = T_cl_no5_GeV * g_factor

print("\n--- Unimodular classicality scale for present comoving Hubble sphere ---")
print(f"Target T_com(a_cl) * H0^4       = {target_Tcom_H0:.4e}")
print(f"a_cl (exact integral 4pi/15)    = {a_cl_analytic:.4e} (numerical ratio check: {T_com_at_acl/target_Tcom_H0:.6f})")
print(f"T_cl (no g_* shift)             = {T_cl_analytic_GeV:.3e} GeV")
print(f"T_cl (with SM g_*s=106.75)      = {T_cl_SM_GeV:.3e} GeV")
print(f"T_cl (1-Hubble-time V3/H, SM g*)= {T_cl_no5_SM_GeV:.3e} GeV  (cf. Afshordi-Magueijo 2209.07914: ~7e11 GeV!)")

# Inverse table: Lambda_min(T_cl) in Planck units for cosmological milestones (with SM g_*s factor)
milestones = [
    ("BBN (1 MeV)", 1e-3, 10.75),
    ("Electroweak (100 GeV)", 1e2, 106.75),
    ("Unimodular classicality (SM)", T_cl_SM_GeV, 106.75),
    ("GUT scale (10^16 GeV)", 1e16, 106.75),
]
print("\nLower bound Lambda_min * l_P^2 required for comoving-patch unimodular classicality at T_cl:")
mile_out = []
for name, T_GeV, gs in milestones:
    a_m = (T_CMB_GeV / T_GeV) * (3.938 / gs)**(1/3)
    # Lambda_min * l_P^2 = 15 * sqrt(Or0) * (H0/MP)^4 / a_m^5 * ... wait check exact formula!
    # T_com = (4*pi/15) * a^5 / (H0^4 * sqrt(Or0))  [units of 1/H0^4 * (1/H0)^0 -> wait: GeV^-4]
    # 4*pi*G / T_com = 4*pi / (MP^2 * T_com) => (Lambda_min / MP^2) = 4*pi / (MP^4 * T_com)
    # = 15 * sqrt(Or0) * (H0/MP)^4 / a_m^5
    Lam_min_Pl = 15 * math.sqrt(Or0) * (H0_GeV / MP_GeV)**4 / (a_m**5)
    print(f"  {name:30s}: a={a_m:.2e} -> Lambda_min*l_P^2 >= {Lam_min_Pl:.3e}  (ratio to Lambda_obs: {Lam_min_Pl/Lam_obs_Pl:.2e})")
    mile_out.append(dict(name=name, T_GeV=T_GeV, a=a_m, Lam_min_lP2=Lam_min_Pl, ratio_to_obs=Lam_min_Pl/Lam_obs_Pl))

# Also check present-day T_com(a=1) vs causal past V4 from Phase 1
T_com_today = T_com_H0units(1.0)
print(f"\nPresent-day comoving Hubble-sphere 4-volume T_com(a=1) = {T_com_today:.5f} H0^-4 (vs causal past V4 = 0.12287 H0^-4)")

OUT = {
    "checks": {
        "frw_extended_first_law": True,
        "hayward_unified_first_law": True,
        "slow_roll_dS_dN": True,
        "N_scr_vs_2N_TCC": float(diff_scr_2TCC),
        "rad_Tcom_exact": True,
    },
    "classicality": {
        "a_cl": a_cl_analytic,
        "T_cl_no_gstar_GeV": T_cl_analytic_GeV,
        "T_cl_SM_GeV": T_cl_SM_GeV,
        "T_cl_1Hubble_SM_GeV": T_cl_no5_SM_GeV,
    },
    "benchmarks": bench_out,
    "milestones": mile_out,
    "T_com_today_H0units": T_com_today,
}
with open(__file__.replace('.py', '_results.json'), 'w') as fh:
    json.dump(OUT, fh, indent=2)
print("\nALL TRACK B CHECKS PASSED.")
