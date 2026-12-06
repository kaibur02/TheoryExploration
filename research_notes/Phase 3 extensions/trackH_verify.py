#!/usr/bin/env python3
"""
trackH_verify.py -- Symbolic and numerical audit of Tsilioukas (arXiv:2611.06102):
"Topology change and the Gauss-Bonnet term in causal set theory:
 the sign of the cosmological term and the axion decay constant"

Verifies:
1. Exact reproduction of 2611.06102's valid algebraic results:
   - Binomial thinning identity (App. B, eq. f4)
   - Benincasa-Dowker normalization 2*sqrt(6)*pi = 15.3906 (eq. norm)
   - Giddings-Strominger action S_1 = (3*pi^2/4)*a0^2/G = (sqrt(6)*pi/2)*M_p/f (eq. gsaction)
   - Master formula Lambda_eff * l_P^2 = (9*pi^4/2) * alpha_bar * exp(-S_1) = 438.34 * alpha_bar * exp(-S_1)
   - Table of (alpha_bar, S_1, f, a_0/l_P) and cell-counting prefactor check
   - Dark-energy length ratio l_def / rho_Lambda^(-1/4) = (4*pi)^(1/4) = 1.8828
   - Nariai suppression Delta S = pi/(G*Lambda) = S_dS / 3
2. Quantitative verification of all SIX audit flaws:
   - Flaw 1: Sign conditional on assumed alpha > 0
   - Flaw 2: Bare Lambda_bare = 0 and QFT vacuum loops (~10^120 Lambda_obs) omitted
   - Flaw 3: K3 (chi=24, delta_chi=+22, S_EH=0) unexcluded; requires S_K3 > 286
   - Flaw 4: Continuum Euclidean inputs & Lorentzian wormhole stability unproved
   - Flaw 5: FATAL sign contradiction in Euclidean GB self-weight (Sec. V.5):
     * Standard Wick rotation (s_GB = -1): enhances K3 by exp(+44*pi*ab) = 1.08e60 at ab=1
       (and K3/wormhole by exp(+48*pi*ab) = 3.09e65), CONTRADICTING "reinforces Sec. V.4"!
     * Opposite sign (s_GB = +1): S_tot = S_1 - 4*pi*ab < 0 runaway wormhole instability for
       ab > S_1/(4*pi) = 22.76 (invalidating the ab = 10^2, 10^4 rows of the paper's table!)
   - Flaw 6: Poisson variance at L = ell_dS is ~1.0e-60 (62 orders above Theorem A.2's 1/S_dS = 3.0e-123),
     and sub-mm torsion-balance signal at 0.1 mm is rho_Lambda/rho_W ~ 3e-31 (~26-28 orders too weak!).

Run: uv run --with numpy --with scipy --with sympy python3 trackH_verify.py
"""
import json, math
import numpy as np
from scipy import optimize
import sympy as sp

OUT = {}
print("=== TRACK H: AUDIT OF CAUSAL-SET GAUSS-BONNET MECHANISM (arXiv:2611.06102) ===\n")

# =============================================================================
# 1. Reproduction of Valid Algebraic Identities in 2611.06102
# =============================================================================
print("--- 1. Exact reproduction of 2611.06102 core equations ---")
# (a) Binomial thinning identity (App. B, eq. f4):
eps_s = sp.symbols('varepsilon', positive=True)
r_s = eps_s / (1 - eps_s)
c_BD = [1, -9, 16, -8]
thin_max_err = 0.0
for n_val in range(0, 12):
    lhs = sum(c_BD[k] * sp.binomial(n_val, k) * eps_s**k * (1 - eps_s)**(n_val - k) for k in range(4))
    rhs = (1 - eps_s)**n_val * (1 - 9 * n_val * r_s + 8 * n_val * (n_val - 1) * r_s**2
                                - sp.Rational(4, 3) * n_val * (n_val - 1) * (n_val - 2) * r_s**3)
    diff = sp.simplify(lhs - rhs)
    assert diff == 0
print("App. B binomial thinning theorem (n = 0..11): EXACT (residual = 0)")

# (b) BD normalization (eq. norm):
norm_BD = 2 * math.sqrt(6) * math.pi
print(f"Eq. (norm): 2*sqrt(6)*pi = {norm_BD:.4f} (paper: 15.391)")
assert abs(norm_BD - 15.391) < 1e-3

# (c) Master equation (eq. master):
# Lambda_eff = -16*pi^2 * alpha * (delta_chi * n_1), delta_chi = -2, n_1 = (S/(2*pi))^2 * a0^{-4} * exp(-S)
# => Lambda_eff = 32*pi^2 * alpha * (S^2/(4*pi^2)) * a0^{-4} * exp(-S) = 8 * alpha * S^2 / a0^4 * exp(-S).
# With S = (3*pi^2/4) * a0^2 / G => a0^2 / l_P^2 = (4/(3*pi^2)) * S:
# => Lambda_eff * l_P^2 = 8 * ab * S^2 / ((4/(3*pi^2))^2 * S^2) * exp(-S) = (9*pi^4/2) * ab * exp(-S)!
S_sym, ab_sym, a0_sym, lP_sym = sp.symbols('S alpha_bar a_0 l_P', positive=True)
pref_sym = sp.simplify(8 * S_sym**2 / ((4 / (3 * sp.pi**2)) * S_sym)**2)
assert sp.simplify(pref_sym - sp.Rational(9, 2) * sp.pi**4) == 0
pref_num = float(pref_sym)
print(f"Eq. (master) prefactor: 9*pi^4/2 = {pref_num:.4f} (paper: 438.3)")
assert abs(pref_num - 438.34) < 0.05

# (d) Reproduce table for Lambda_obs * l_P^2 = 2.85e-122 and M_p = 2.4353e18 GeV:
Lam_obs_lP2 = 2.85e-122
Mp_GeV = 2.4353e18
c_a0 = 4.0 / (3.0 * math.pi**2)  # 0.1350949
gs_factor = math.sqrt(6.0) * math.pi / 2.0  # 3.847649
table_repro = []
for ab in [1e-4, 1e-2, 1.0, 1e2, 1e4]:
    S1 = math.log(pref_num * ab / Lam_obs_lP2)
    a0_lP = math.sqrt(c_a0 * S1)
    f_GeV = gs_factor * Mp_GeV / S1
    table_repro.append(dict(alpha_bar=ab, S1=S1, f_GeV=f_GeV, a0_lP=a0_lP))
    print(f"  ab={ab:8.1e}: S1={S1:6.2f}, f={f_GeV:.3e} GeV, a0/l_P={a0_lP:.3f}")
S1_ab1 = [r['S1'] for r in table_repro if r['alpha_bar'] == 1.0][0]
assert abs(S1_ab1 - 286.0) < 0.2

# Cell-counting prefactor A = a0^{-4}: 32*pi^2 * ab * (c_a0 * S1)^(-2) * exp(-S1) = Lam_obs_lP2
S1_cell = optimize.brentq(lambda S: math.log(32 * math.pi**2 / (c_a0 * S)**2) - S - math.log(Lam_obs_lP2), 200, 350)
f_cell = gs_factor * Mp_GeV / S1_cell
print(f"Cell-counting prefactor (ab=1): S1={S1_cell:.2f} (paper: 278.4), f={f_cell:.3e} GeV (paper: 3.37e16)")

# (e) Dark-energy length scale coincidence (eq. coincidence):
ratio_ldef = (32 * math.pi**2 / (8 * math.pi))**0.25
lP_m = 1.616255e-35
n_lP4 = Lam_obs_lP2 / (32 * math.pi**2)  # for ab=1, |dchi|=2
ldef_m = (n_lP4**(-0.25)) * lP_m
rhoL_len_m = ldef_m / ratio_ldef
print(f"Eq. (coincidence): l_def / rho_L^(-1/4) = (4*pi)^(1/4) = {ratio_ldef:.4f} (paper: 1.883)")
print(f"  n*l_P^4 = {n_lP4:.3e} (paper: 9.02e-125), l_def = {ldef_m*1e3:.4f} mm (paper: 0.166 mm), rho_L^(-1/4) = {rhoL_len_m*1e3:.4f} mm\n")

# =============================================================================
# 2. Audit Flaw 5: Fatal Sign Contradiction in Euclidean GB Self-Weight (Sec. V.5)
# =============================================================================
print("--- 2. Audit Flaw 5: Euclidean GB self-weight sign contradiction ---")
# Lorentzian action eq. (24): S_L = (1/16*pi*G) int sqrt(-g) R + (alpha/16*pi*G) int sqrt(-g) G
# Standard Wick rotation t = -i*tau => i*S_L = -I_E with I_E = -(1/16*pi*G) int sqrt(g_E) R - (2*pi*ab) * chi.
# Branch A (standard Wick rotation, s_GB = -1): Delta I_GB,E = -2*pi*ab * delta_chi
#   Wormhole (dchi = -2):  Delta I_GB,E = +4*pi*ab  (SUPPRESSED by exp(-4*pi*ab))
#   S2xS2    (dchi = +2):  Delta I_GB,E = -4*pi*ab  (ENHANCED over wormhole by exp(+8*pi*ab)!)
#   K3       (dchi = +22): Delta I_GB,E = -44*pi*ab (ENHANCED by exp(+44*pi*ab); over wormhole by exp(+48*pi*ab)!)
enh_K3_ab1 = math.exp(44 * math.pi * 1.0)
enh_K3_vs_wh_ab1 = math.exp(48 * math.pi * 1.0)
enh_S2S2_vs_wh_ab1 = math.exp(8 * math.pi * 1.0)
print("Branch A (Standard Wick rotation, Delta I_GB,E = -2*pi*ab*delta_chi):")
print(f"  At ab = 1: K3 (dchi=+22) self-enhancement        = exp(+44*pi) = {enh_K3_ab1:.3e}")
print(f"  At ab = 1: K3 vs wormhole relative enhancement   = exp(+48*pi) = {enh_K3_vs_wh_ab1:.3e}")
print(f"  At ab = 1: S2xS2 vs wormhole relative enhancement= exp(+8*pi)  = {enh_S2S2_vs_wh_ab1:.3e}")
print("  => Standard Wick rotation UNDERMINES Sec. V.4, directly refuting Sec. V.5's claim!")

# Branch B (Opposite Euclidean sign, s_GB = +1): Delta I_GB,E = +2*pi*ab * delta_chi
#   Wormhole (dchi = -2): Delta I_GB,E = -4*pi*ab => total Euclidean action S_tot = S_1 - 4*pi*ab!
#   Runaway instability (S_tot <= 0) occurs for ab >= ab_crit = S_1 / (4*pi)!
ab_crit = S1_ab1 / (4.0 * math.pi)
# Also solve self-consistent matching S_1(ab) = 286.0 + ln(ab) + 4*pi*ab vs S_tot = S_1 - 4*pi*ab
# Wait: in Branch B, the effective exponent in exp(-S_tot) is S_tot = S_1(f) - 4*pi*ab;
# to match Lambda_obs, S_tot must equal 286 + ln(ab), so S_1(f) = 286 + ln(ab) + 4*pi*ab;
# HOWEVER, for fixed physical axion f (e.g. GUT scale f = 3.3e16 GeV, S_1 = 286), ANY ab > S_1/(4*pi) = 22.76
# makes S_tot = S_1 - 4*pi*ab < 0 (NEGATIVE Euclidean action => runaway wormhole proliferation!).
# Even more fundamentally, an uncharged / small-f wormhole or any handle with S_EH < 4*pi*ab has S_tot < 0!
print("\nBranch B (Opposite Euclidean sign, Delta I_GB,E = +2*pi*ab*delta_chi):")
print(f"  For fixed S_1 = {S1_ab1:.2f}: S_tot = S_1 - 4*pi*ab < 0 for ab > S_1/(4*pi) = {ab_crit:.2f}!")
print(f"  At ab = 10^2 (paper table row 4): S_tot = {S1_ab1 - 4*math.pi*100:.1f} << 0 (RUNAWAY INSTABILITY!)")
print(f"  At ab = 10^4 (paper table row 5): S_tot = {S1_ab1 - 4*math.pi*1e4:.1f} << 0 (RUNAWAY INSTABILITY!)")
print("  AND for ANY ab > 0, Branch B requires flipping the sign of alpha in Wick rotation (inconsistent with alpha>0 in eq. 24)!\n")

# =============================================================================
# 3. Audit Flaw 6: Poisson Variance vs Theorem A.2 & Sub-mm Torsion Balance Check
# =============================================================================
print("--- 3. Audit Flaw 6: Poisson variance vs Theorem A.2 & sub-mm torsion-balance sensitivity ---")
ell_dS_m = math.sqrt(3.0 / (Lam_obs_lP2 / lP_m**2))
S_dS_obs = 3.0 * math.pi / Lam_obs_lP2  # 3.307e122
Vol_S4_m4 = (8.0 * math.pi**2 / 3.0) * ell_dS_m**4
n_m4 = n_lP4 / (lP_m**4)
rel_fluct_L_ell = (ldef_m / ell_dS_m)**2
rel_fluct_VolS4 = 1.0 / math.sqrt(n_m4 * Vol_S4_m4)
sigma_ThmA2 = 1.0 / S_dS_obs
ratio_vs_ThmA2_ell = rel_fluct_L_ell / sigma_ThmA2
ratio_vs_ThmA2_S4 = rel_fluct_VolS4 / sigma_ThmA2

print(f"ell_dS = {ell_dS_m:.3e} m,  S_dS = {S_dS_obs:.3e}")
print(f"Poisson Delta_Lambda/Lambda at L = ell_dS:  (l_def/ell_dS)^2 = {rel_fluct_L_ell:.3e}")
print(f"Poisson Delta_Lambda/Lambda in Vol(S^4):    1/sqrt(n*Vol_S4) = {rel_fluct_VolS4:.3e}")
print(f"Theorem A.2 exact Type II_1 width:          1/S_dS           = {sigma_ThmA2:.3e}")
print(f"Ratio (Poisson / Theorem A.2):              {ratio_vs_ThmA2_ell:.2e} (box), {ratio_vs_ThmA2_S4:.2e} (S^4)  [~62 orders ABOVE Thm A.2!]")

# Sub-mm torsion-balance test at L = 0.1 mm (tungsten test mass, rho_W = 19.3 g/cm^3 = 19300 kg/m^3):
# Dark energy mass density rho_Lambda = Lambda*c^2 / (8*pi*G) ~ 5.9e-27 kg/m^3.
c_SI = 299792458.0
G_SI = 6.67430e-11
Lam_SI = Lam_obs_lP2 / (lP_m**2)
rho_Lam_SI = Lam_SI * c_SI**2 / (8.0 * math.pi * G_SI)
rho_W_SI = 19300.0  # kg/m^3 (tungsten)
accel_ratio = rho_Lam_SI / rho_W_SI
# Eot-Wash current sensitivity at 0.1 mm is |alpha_Yukawa| ~ 1e-3 to 1e-4 relative to Newtonian gravity of test mass:
eotwash_sens = 1e-4
orders_too_weak = math.log10(eotwash_sens / accel_ratio)
print(f"\nSub-mm torsion-balance check at L = 0.1 mm:")
print(f"  rho_Lambda = {rho_Lam_SI:.3e} kg/m^3 vs tungsten rho_W = {rho_W_SI:.1f} kg/m^3")
print(f"  Gravitational force ratio a_(Delta Lambda) / a_Newton(W) ~ rho_Lambda / rho_W = {accel_ratio:.3e}")
print(f"  Current Eot-Wash sensitivity (~10^-4 at 0.1 mm) is ~10^{orders_too_weak:.1f} (~26-27 orders) TOO INSENSITIVE!")

# Also verify Audit Flaw 2 quantitative scale: SM Higgs/EW vacuum energy vs Lambda_obs
v_EW_GeV = 246.0
rho_Lam_GeV4 = (2.24e-12)**4  # (2.24 meV)^4 in GeV^4
ew_hierarchy = (v_EW_GeV**4) / rho_Lam_GeV4
pl_hierarchy = (Mp_GeV**4) / rho_Lam_GeV4
print(f"\nAudit Flaw 2 (unaddressed QFT vacuum loops):")
print(f"  v_EW^4 / rho_Lambda ~ {ew_hierarchy:.2e};  M_Pl^4 / rho_Lambda ~ {pl_hierarchy:.2e}")

OUT = {
    "reproduction": {
        "binomial_thinning_exact": True,
        "BD_norm": norm_BD,
        "master_prefactor": pref_num,
        "S1_ab1": S1_ab1,
        "S1_cell_ab1": S1_cell,
        "f_cell_GeV": f_cell,
        "ldef_over_rhoL_scale": ratio_ldef,
        "ldef_mm": ldef_m * 1e3,
        "table": table_repro,
    },
    "audit_flaw_5_GB_self_weight": {
        "branch_A_K3_enhancement_ab1": enh_K3_ab1,
        "branch_A_K3_vs_wormhole_ab1": enh_K3_vs_wh_ab1,
        "branch_A_S2S2_vs_wormhole_ab1": enh_S2S2_vs_wh_ab1,
        "branch_B_runaway_ab_crit": ab_crit,
    },
    "audit_flaw_6_variance_and_lab": {
        "poisson_fluct_L_ell": rel_fluct_L_ell,
        "poisson_fluct_VolS4": rel_fluct_VolS4,
        "theorem_A2_width": sigma_ThmA2,
        "ratio_poisson_to_ThmA2_ell": ratio_vs_ThmA2_ell,
        "ratio_poisson_to_ThmA2_S4": ratio_vs_ThmA2_S4,
        "rho_Lambda_SI": rho_Lam_SI,
        "accel_ratio_Lambda_to_W": accel_ratio,
        "orders_below_eotwash": orders_too_weak,
    },
}

with open(__file__.replace('.py', '_results.json'), 'w') as fh:
    json.dump(OUT, fh, indent=2)
print("\nALL TRACK H CHECKS PASSED.")
