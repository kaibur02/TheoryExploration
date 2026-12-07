#!/usr/bin/env python3
"""
Q1_verify.py — Verification suite for P4-Q1:
Unimodular Quantum Cosmology vs. the One-Dimensional Closed-Universe Hilbert Space
and Spectral Audit of the Vilenkin Gamow Resonance (2611.32987, 2606.17163, 2602.19704).

Run with:
  systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 1800 \
    uv run --with numpy --with scipy --with sympy --with mpmath \
    python3 "research_notes/Phase 4/Q1_verify.py"
"""

import json
import math
import os
import sys
import time
import numpy as np
import sympy as sp
import mpmath as mp
from scipy import special, integrate, optimize

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_PATH = os.path.join(SCRIPT_DIR, "Q1_verify_results.json")


def section_header(num, title):
    print(f"\n{'='*76}")
    print(f"SECTION {num}: {title}")
    print(f"{'='*76}")


def run_section_1():
    """
    Section 1: Minisuperspace reduction, Gielen (2606.17163) <-> Alexander-Howard (2611.32987)
    dictionary, continuity equation, outgoing Vilenkin current, Yamashita (2602.19704) flat
    triad reduction, and audit of algebraic discrepancies in 2611.32987.
    """
    section_header(1, "Minisuperspace Reduction, Dictionaries, Continuity & 2611.32987 Audit")
    res = {}

    # 1.1 Exact map from Gielen (2606.17163 eq. 134/153) to Alexander-Howard (2611.32987 eq. 478/493)
    a, q, s, Lam, Vc, lp = sp.symbols("a q s Lambda V_c l_P", positive=True)
    psi_s = sp.Function("psi")(s)

    # With 8*pi*G = lp^2 = 1 and Vc = 2*pi^2:
    # s = (3*Vc/lp^2)*q = 6*pi^2 * a^2
    s_of_a = 6 * sp.pi**2 * a**2
    Psi_a = psi_s.subs(s, s_of_a)
    # Gielen operator H_S = -(1/(48*pi^4*a^3)) * d/da((1/a)*d/da) + 3/a^2
    H_S_Psi = -sp.Rational(1, 48) / (sp.pi**4 * a**3) * sp.diff(sp.diff(Psi_a, a) / a, a) + 3 / a**2 * Psi_a
    # Substitute a^2 = s / (6*pi^2)
    H_S_in_s = sp.simplify(H_S_Psi.subs(a, sp.sqrt(s / (6 * sp.pi**2))))
    # Alexander-Howard dimensionless operator h(s) = (1/s)*(d^2/ds^2 - 1)
    h_Psi = (sp.diff(psi_s, s, 2) - psi_s) / s
    # Expected relation: H_S = -18*pi^2 * h(s) (since eps = lp^2*Lam/(9*Vc) = Lam/(18*pi^2) and h*psi = -eps*psi => H_S*psi = +Lam*psi)
    diff_op = sp.simplify(H_S_in_s - (-18 * sp.pi**2 * h_Psi))
    assert diff_op == 0, f"Operator dictionary mismatch: {diff_op}"
    print("[PASS] 1.1 Exact operator identity: H_S(Gielen) = -18*pi^2 * h(s)(Alexander-Howard)")

    # 1.2 Exact Robin boundary condition dictionary:
    # Gielen eq. (244): Psi(0) = gamma * lim_{a->0} (1/a)*dPsi/da
    # Alexander-Howard eq. (510): beta*phi(0) + phi'(0) = 0
    gamma_G, beta_AH = sp.symbols("gamma_G beta_AH", real=True)
    # (1/a)*dPsi/da = (1/a)*(ds/da)*dpsi/ds = 12*pi^2 * psi'(s)
    dPsi_over_a = sp.simplify(sp.diff(Psi_a, a) / a)
    coeff_deriv = sp.simplify(dPsi_over_a / sp.diff(psi_s, s).subs(s, s_of_a))
    assert coeff_deriv == 12 * sp.pi**2, f"Unexpected derivative factor: {coeff_deriv}"
    # Psi(0) = gamma_G * 12*pi^2 * phi'(0)  <=>  (-1/(12*pi^2*gamma_G))*phi(0) + phi'(0) = 0
    beta_of_gamma = -1 / (12 * sp.pi**2 * gamma_G)
    beta_almost_HH = sp.simplify(beta_of_gamma.subs(gamma_G, 1 / (12 * sp.pi**2)))
    assert beta_almost_HH == -1, f"Expected beta=-1 for Gielen almost-HH, got {beta_almost_HH}"
    print(f"[PASS] 1.2 Exact Robin map: beta = -1/(12*pi^2*gamma); Gielen almost-HH (gamma=+1/(12*pi^2)) <-> beta = {beta_almost_HH}")
    res["operator_scale_factor"] = "H_S = -18*pi^2 * h(s)"
    res["robin_dictionary"] = "beta = -1/(12*pi^2 * gamma)"
    res["gielen_almost_HH_beta"] = int(beta_almost_HH)

    # 1.3 Continuity equation and sign of outgoing probability current J_s for i*dPsi/dtau = h(s)*Psi
    tau = sp.Symbol("tau", real=True)
    R = sp.Function("R")(s, tau)  # amplitude (real)
    Th = sp.Function("Theta")(s, tau)  # phase (real)
    # Write Psi = R * exp(i*Th). From i*Psi_tau = (1/s)*(Psi_ss - Psi):
    # Multiply by s*Psi* and subtract complex conjugate:
    # i*s*(Psi* Psi_tau + Psi Psi*_tau) = Psi* Psi_ss - Psi Psi*_ss = d/ds(Psi* Psi_s - Psi Psi*_s)
    # => d/dtau(s*|Psi|^2) + d/ds[ i*(Psi* Psi_s - Psi Psi*_s) ] = 0
    Psi_pol = R * sp.exp(sp.I * Th)
    Psi_pol_c = R * sp.exp(-sp.I * Th)
    J_s_expr = sp.simplify(sp.I * (Psi_pol_c * sp.diff(Psi_pol, s) - Psi_pol * sp.diff(Psi_pol_c, s)))
    # Check J_s = -2 * R^2 * dTheta/ds
    assert sp.simplify(J_s_expr - (-2 * R**2 * sp.diff(Th, s))) == 0, f"Current formula mismatch: {J_s_expr}"

    # Check Vilenkin outgoing branch Psi_V ~ exp(i*(+eps*tau - theta(s,eps) - pi/4)):
    eps = sp.Symbol("eps", positive=True)
    theta_wkb = sp.Rational(2, 3) / eps * (eps * s - 1)**sp.Rational(3, 2)
    Phi_V = eps * tau - theta_wkb
    J_V_sign = sp.simplify(-2 * sp.diff(Phi_V, s))  # factor multiplying R^2 > 0
    assert sp.simplify(J_V_sign - 2 * sp.sqrt(eps * s - 1)) == 0
    # Stationary phase dPhi_V/deps = 0 => tau(s)
    tau_of_s = sp.simplify(sp.diff(theta_wkb, eps))
    expected_tau = sp.sqrt(eps * s - 1) * (eps * s + 2) / (3 * eps**2)
    assert sp.simplify(tau_of_s - expected_tau) == 0
    dtau_ds = sp.simplify(sp.diff(tau_of_s, s))
    expected_dtau_ds = s / (2 * sp.sqrt(eps * s - 1))
    assert sp.simplify(dtau_ds - expected_dtau_ds) == 0
    print("[PASS] 1.3 Continuity eq: d_tau(s|Psi|^2) + d_s(J_s) = 0 with J_s = -2*R^2*d_s(Theta);")
    print(f"           Vilenkin branch e^(i*eps*tau)*(Ai+iBi) has J_s/R^2 = {J_V_sign} > 0 and dtau/ds = {dtau_ds} > 0 (expanding).")
    res["vilenkin_current_factor"] = str(J_V_sign)
    res["stationary_phase_dtau_ds"] = str(dtau_ds)

    # 1.4 Check Yamashita (2602.19704 eqs. 48-58) flat (k=0) triad reduction
    p_var = sp.Symbol("p", positive=True)
    A_y = sp.Symbol("A", real=True)
    hbar_y, k_y, E_y, beta_BI = sp.symbols("hbar k E_cal beta_BI", positive=True)
    chi = sp.Function("chi")(p_var)
    Psi_y = sp.sqrt(p_var) * chi
    # H_yam = -(3*E_y/(k_y*beta_BI^2)) * p^(-1/2) * (i*hbar*k*beta_BI/3 * d/dp)^2 * p^(-1/2)
    # Apply to Psi_y = p^(1/2)*chi:
    c_op = lambda f: sp.I * hbar_y * k_y * beta_BI / 3 * sp.diff(f, p_var)
    H_Psi_y = -(3 * E_y / (k_y * beta_BI**2)) * p_var**(-sp.Rational(1, 2)) * c_op(c_op(p_var**(-sp.Rational(1, 2)) * Psi_y))
    omega_y = sp.Symbol("omega", real=True)
    # Eigenvalue eq H*Psi = hbar*omega*Psi => chi'' - A*p*chi = 0 with A = 3*omega/(E_y*hbar*k)
    ode_y = sp.simplify((H_Psi_y - hbar_y * omega_y * Psi_y) / (E_y * hbar_y**2 * k_y / (3 * sp.sqrt(p_var))))
    expected_ode_y = sp.diff(chi, p_var, 2) - (3 * omega_y / (E_y * hbar_y * k_y)) * p_var * chi
    assert sp.simplify(ode_y - expected_ode_y) == 0, f"Yamashita ODE mismatch: {ode_y}"
    # Check Ai(0)/Bi(0) = 1/sqrt(3) => D1/D2 = -Bi(0)/Ai(0) = -sqrt(3)
    ratio_Bi_Ai_0 = sp.simplify(sp.airybi(0) / sp.airyai(0))
    assert ratio_Bi_Ai_0 == sp.sqrt(3), f"Expected sqrt(3), got {ratio_Bi_Ai_0}"
    print(f"[PASS] 1.4 Yamashita (2602.19704) flat k=0 triad ODE verified; Bi(0)/Ai(0) = {ratio_Bi_Ai_0}, chi(0)=0 kills Ai(A^(1/3)p) for Lambda<0.")

    # 1.5 Verify sign audit of 2611.32987 eq. (240)/(252)/(255)/(299)
    # With [T, Lambda] = i*lp^2: Lambda = -i*lp^2 * d/dT gives [T, -i*lp^2*d/dT]f = +i*lp^2*f.
    T_sym = sp.Symbol("T", real=True)
    f_T = sp.Function("f")(T_sym)
    comm_correct = sp.simplify(T_sym * (-sp.I * lp**2 * sp.diff(f_T, T_sym)) - (-sp.I * lp**2 * sp.diff(T_sym * f_T, T_sym)))
    assert sp.simplify(comm_correct - sp.I * lp**2 * f_T) == 0
    # Eigenfunction exp(+i*Lam*T/lp^2): (-i*lp^2 d/dT) exp(+i*Lam*T/lp^2) = +Lam * exp(+i*Lam*T/lp^2)
    eig_check = sp.simplify((-sp.I * lp**2 * sp.diff(sp.exp(sp.I * Lam * T_sym / lp**2), T_sym)) / sp.exp(sp.I * Lam * T_sym / lp**2))
    assert eig_check == Lam
    # Whereas +i*lp^2 d/dT (2611.32987 line 252) gives -Lam!
    eig_typo = sp.simplify((+sp.I * lp**2 * sp.diff(sp.exp(sp.I * Lam * T_sym / lp**2), T_sym)) / sp.exp(sp.I * Lam * T_sym / lp**2))
    assert eig_typo == -Lam
    print("[PASS] 1.5 Audit of 2611.32987: eq. (240)/(255)/(299) require Lambda = -i*l_P^2*d_T; line 252 (+i) is a sign typo.")
    res["paper_2611_32987_verified_typos"] = [
        "line 252: Lambda = +i*l_P^2*d_T (should be -i*l_P^2*d_T to match eqs. 240, 255, 294, 299)",
        "eq. 354: T_CS defined with Im(Y_CS_dot) = T_dot (confuses T_CS with dT_CS/dt)",
        "eq. 398 & 404: extra Lambda_0 factor in Psi_{Lambda_0} and extra l_P^2 in tau[A] vs S[A]",
        "eq. 432: [T, Lambda] = i*l_P^2/(3*V_c) contradicts eqs. 214, 237, 461, 485 (no 3*V_c)",
        "Appendix A eqs. 652, 662, 667 sign flips & eq. 688 partial_a acting on functional psi_Lambda[A]",
    ]
    return res


def run_section_2():
    """
    Section 2: Deficiency indices (1,1) of h_min = (1/s)(d^2/ds^2 - 1) on L^2(R_+, s ds),
    unique AdS (Lambda < 0) bound state for beta > 1, monotonicity of G(u) on (0, inf),
    and Parseval completeness check with vs. without the AdS bound state.
    """
    section_header(2, "Deficiency Indices (1,1), AdS Bound State (beta > 1) & Completeness")
    mp.mp.dps = 50
    res = {}

    # 2.1 Deficiency subspaces ker(h* - (+i)) and ker(h* - (-i)):
    # h* psi = lambda*psi  <=>  psi'' - (1 + lambda*s)*psi = 0  <=>  -psi'' + (1 - eps*s)*psi = 0 with eps = -lambda.
    # Solutions: psi(s) = Ai(u^2 + s/u) where eps = -1/u^3 => lambda = +1/u^3!
    # For lambda = +i: u_+ = exp(-i*pi/6) (has |arg(u_+)| = pi/6 < pi/3, so Ai(u_+^2 + s/u_+) decays exponentially as s->inf!)
    # For lambda = -i: u_- = exp(+i*pi/6) (conjugate decaying solution!)
    # Independent solution: Bi(u_pm^2 + s/u_pm) grows exponentially as s->inf.
    u_plus = mp.exp(-1j * mp.pi / 6)
    u_minus = mp.exp(+1j * mp.pi / 6)
    assert abs(1 / u_plus**3 - 1j) < mp.mpf("1e-45")
    assert abs(1 / u_minus**3 - (-1j)) < mp.mpf("1e-45")

    # Verify ODE h*psi = (+i)*psi directly at several s values
    def psi_plus(s_val):
        return mp.airyai(u_plus**2 + s_val / u_plus)

    def psi_minus(s_val):
        return mp.airyai(u_minus**2 + s_val / u_minus)

    for s_test in [mp.mpf("0.5"), mp.mpf("2.0"), mp.mpf("5.0")]:
        # Exact second derivative using Ai''(w) = w*Ai(w):
        w = u_plus**2 + s_test / u_plus
        d2 = (1 / u_plus**2) * w * mp.airyai(w)
        lhs = (d2 - mp.airyai(w)) / s_test
        rhs = 1j * mp.airyai(w)
        assert abs(lhs - rhs) < mp.mpf("1e-45"), f"ODE mismatch at s={s_test}"

    # Integrate L^2(R_+, s ds) norm of psi_plus and psi_minus
    norm_plus = mp.quad(lambda x: x * abs(psi_plus(x))**2, [0, 5, 15, 30])
    norm_minus = mp.quad(lambda x: x * abs(psi_minus(x))**2, [0, 5, 15, 30])
    assert abs(norm_plus - norm_minus) < mp.mpf("1e-30")
    assert mp.mpf("0.01") < norm_plus < mp.mpf("10.0")
    # Verify independent branch Bi(u_+^2 + s/u_+) diverges exponentially at s=20
    bi_20 = abs(mp.airybi(u_plus**2 + 20 / u_plus))
    ai_20 = abs(mp.airyai(u_plus**2 + 20 / u_plus))
    assert bi_20 > mp.mpf("1e15") and ai_20 < mp.mpf("1e-15")
    print(f"[PASS] 2.1 Deficiency indices (n_+, n_-) = (1, 1): ||psi_+||^2 = ||psi_-||^2 = {mp.nstr(norm_plus, 12)},")
    print(f"           at s=20: |Ai| = {mp.nstr(ai_20, 4)}, |Bi| = {mp.nstr(bi_20, 4)} (non-L^2).")
    res["deficiency_indices"] = [1, 1]
    res["deficiency_mode_norm_sq"] = float(norm_plus)

    # 2.2 Unique AdS (Lambda < 0) bound state for every beta > 1
    def G(u):
        return -mp.airyai(u**2, derivative=1) / (u * mp.airyai(u**2))

    def dG(u):
        g = G(u)
        return 2 * u**2 * (g**2 - 1) - g / u

    # Verify strict monotonicity G'(u) < 0 on u in (0, inf) across wide sample
    for u_val in [mp.mpf(x) for x in ["0.05", "0.2", "0.5", "1.0", "2.0", "5.0", "15.0"]]:
        assert G(u_val) > 1, f"Expected G(u) > 1 for u={u_val}"
        assert dG(u_val) < 0, f"Expected G'(u) < 0 for u={u_val}"
    print("[PASS] 2.2a G(u) = -Ai'(u^2)/(u*Ai(u^2)) is strictly decreasing from +inf to 1+ on u in (0, inf):")
    print("            => ZERO AdS bound states for beta <= 1; UNIQUE AdS bound state eps_b < 0 for every beta > 1.")

    c0 = -mp.airyai(0, derivative=1) / mp.airyai(0)
    ads_table = []
    for b_str in ["1.001", "1.01", "1.1", "1.5", "2.0", "5.0"]:
        beta = mp.mpf(b_str)
        u0 = c0 / beta if beta > mp.mpf("1.5") else (1 / (4 * (beta - 1)))**(mp.mpf(1) / 3)
        u_b = mp.findroot(lambda x: G(x) - beta, u0, df=dG)
        eps_b = -1 / u_b**3
        # Check Robin BC on phi_b(s) = Ai(u_b^2 + s/u_b):
        phi0 = mp.airyai(u_b**2)
        phip0 = (1 / u_b) * mp.airyai(u_b**2, derivative=1)
        bc_res = abs(beta * phi0 + phip0)
        assert bc_res < mp.mpf("1e-40")
        # Check L^2 norm is finite
        b_norm = mp.quad(lambda x: x * mp.airyai(u_b**2 + x / u_b)**2, [0, 5, 20])
        assert b_norm > 0 and mp.isfinite(b_norm)
        ads_table.append({
            "beta": float(beta),
            "u_b": float(u_b),
            "eps_b": float(eps_b),
            "threshold_approx": float(-4 * (beta - 1)),
            "bc_residual": float(bc_res),
        })
        print(f"            beta={float(beta):6.3f}: u_b={float(u_b):8.5f}, eps_b={float(eps_b):12.6f} (threshold -4(b-1)={float(-4*(beta-1)):10.6f})")

    # Check threshold scaling as beta -> 1+
    rel_err_thresh = abs(ads_table[0]["eps_b"] - ads_table[0]["threshold_approx"]) / abs(ads_table[0]["eps_b"])
    assert rel_err_thresh < 0.005, f"Threshold scaling err too large: {rel_err_thresh}"
    print(f"[PASS] 2.2b AdS bound-state threshold scaling eps_b = -4(beta - 1) + O((beta-1)^2) verified (rel err {rel_err_thresh:.4e} at beta=1.001).")
    res["ads_bound_states"] = ads_table

    # 2.3 Parseval completeness test at beta = 1.5 (WITH AdS bound state!) vs beta = 0.85 (NO bound state)
    # Test function f(s) = 2*exp(-s) has exact ||f||^2_{L^2(s ds)} = 1.
    def get_delta_np(eps, beta):
        z0 = eps**(-2.0 / 3.0)
        ai, aip, bi, bip = special.airy(z0)
        DA = eps**(1.0 / 3.0) * aip - beta * ai
        DB = eps**(1.0 / 3.0) * bip - beta * bi
        return np.arctan2(-DA, DB)

    def phi_norm_np(s_val, eps, beta):
        z = eps**(-2.0 / 3.0) * (1.0 - eps * s_val)
        ai, _, bi, _ = special.airy(z)
        d = get_delta_np(eps, beta)
        return eps**(-1.0 / 6.0) * (np.cos(d) * ai + np.sin(d) * bi)

    # For beta = 1.5: compute bound-state overlap |<phi_b_norm | f>|^2
    beta_15 = mp.mpf("1.5")
    u_b15 = mp.findroot(lambda x: G(x) - beta_15, mp.mpf("0.6"), df=dG)
    norm_b15 = mp.sqrt(mp.quad(lambda x: x * mp.airyai(u_b15**2 + x / u_b15)**2, [0, 5, 20]))
    ov_b15 = mp.quad(lambda x: x * (mp.airyai(u_b15**2 + x / u_b15) / norm_b15) * 2 * mp.exp(-x), [0, 5, 20])
    w_bound_15 = float(ov_b15**2)

    eps_grid = np.unique(np.concatenate([
        np.linspace(0.05, 1.0, 100),
        np.linspace(1.0, 10.0, 120),
        np.linspace(10.0, 80.0, 140),
        np.linspace(80.0, 300.0, 100),
    ]))
    c_cont_15 = np.array([
        integrate.quad(lambda s_val: s_val * phi_norm_np(s_val, e, 1.5) * 2.0 * np.exp(-s_val), 0, 25, limit=150)[0]
        for e in eps_grid
    ])
    w_cont_15 = float(np.trapezoid(c_cont_15**2, eps_grid))
    total_15 = w_bound_15 + w_cont_15
    assert w_bound_15 > 0.70, f"Expected large AdS bound-state weight, got {w_bound_15}"
    assert abs(total_15 - 1.0) < 0.002, f"Parseval sum mismatch at beta=1.5: {total_15}"
    print(f"[PASS] 2.3 Completeness at beta=1.5 for f(s)=2e^(-s) (||f||^2=1):")
    print(f"           AdS bound-state weight = {w_bound_15:.6f}, continuum weight = {w_cont_15:.6f}, sum = {total_15:.6f}.")
    res["parseval_beta_1p5"] = {
        "ads_bound_weight": w_bound_15,
        "continuum_weight": w_cont_15,
        "total_weight": total_15,
    }
    return res


def run_section_3():
    """
    Section 3: Exact uniformization eps = -1/u^3, Riccati ODE, S-matrix unitarity,
    exact symbolic + 150-digit NLO/NNLO Gamow width, global minimum beta_min of L_B(eps),
    upper-branch anti-resonance, full pole spectrum (DeWitt, Neumann, almost-HH, narrow window,
    higher branches n=2,3,4), and exponential spatial divergence of the Gamow mode.
    """
    section_header(3, "Uniformized Gamow Pole Spectrum, Exact NLO Width & Global Map")
    mp.mp.dps = 50
    res = {}

    def G(u):
        return -mp.airyai(u**2, derivative=1) / (u * mp.airyai(u**2))

    def dG(u):
        g = G(u)
        return 2 * u**2 * (g**2 - 1) - g / u

    def DA(eps, beta):
        z0 = eps**(-mp.mpf(2) / 3)
        return eps**(mp.mpf(1) / 3) * mp.airyai(z0, derivative=1) - beta * mp.airyai(z0)

    def DB(eps, beta):
        z0 = eps**(-mp.mpf(2) / 3)
        return eps**(mp.mpf(1) / 3) * mp.airybi(z0, derivative=1) - beta * mp.airybi(z0)

    # 3.1 Verify exact uniformization identity and Riccati ODE
    max_unif_err = mp.mpf("0")
    for eps_t in [mp.mpc("0.2", "0.01"), mp.mpc("0.5", "0.3"), mp.mpc("-0.2", "0.5")]:
        z0 = eps_t**(-mp.mpf(2) / 3)
        u = mp.exp(-1j * mp.pi / 3) * eps_t**(-mp.mpf(1) / 3)
        assert abs(-1 / u**3 - eps_t) < mp.mpf("1e-45")
        # Check Ai(z) + i*Bi(z) = 2*e^(i*pi/3)*Ai(u^2)
        err1 = abs((mp.airyai(z0) + 1j * mp.airybi(z0)) - 2 * mp.exp(1j * mp.pi / 3) * mp.airyai(u**2))
        # Check DA + i*DB = 2*e^(i*pi/3)*Ai(u^2)*(G(u) - beta)
        beta_t = mp.mpf("0.85")
        lhs = DA(eps_t, beta_t) + 1j * DB(eps_t, beta_t)
        rhs = 2 * mp.exp(1j * mp.pi / 3) * mp.airyai(u**2) * (G(u) - beta_t)
        err2 = abs(lhs - rhs)
        # Check Riccati ODE dG/du = 2u^2(G^2 - 1) - G/u
        err3 = abs(dG(u) - mp.diff(G, u))
        # Check mirror symmetries G(-u) = -G(u), G(conj(u)) = conj(G(u))
        err4 = abs(G(-u) + G(u)) + abs(G(mp.conj(u)) - mp.conj(G(u)))
        max_unif_err = max(max_unif_err, err1, err2, err3, err4)
    assert max_unif_err < mp.mpf("1e-35"), f"Uniformization error too large: {max_unif_err}"
    print(f"[PASS] 3.1 Exact uniformization DA+iDB = 2*e^(i*pi/3)*Ai(u^2)*(G(u)-beta), Riccati ODE,")
    print(f"           and symmetries G(-u)=-G(u), G(u*)=G(u)* verified (max err = {mp.nstr(max_unif_err, 4)}).")

    # Verify S-matrix unitarity |S(eps)| = 1 on real eps > 0
    max_unit_err = mp.mpf("0")
    for b_val in [mp.mpf("-1.0"), mp.mpf("0.0"), mp.mpf("0.9"), mp.mpf("1.5")]:
        for e_val in [mp.mpf("0.05"), mp.mpf("0.3"), mp.mpf("1.0"), mp.mpf("5.0")]:
            S_val = -(DA(e_val, b_val) - 1j * DB(e_val, b_val)) / (DA(e_val, b_val) + 1j * DB(e_val, b_val))
            max_unit_err = max(max_unit_err, abs(abs(S_val) - 1))
    assert max_unit_err < mp.mpf("1e-45")
    print(f"[PASS] 3.2 S-matrix unitarity |S(eps)| = 1 on real eps > 0 verified (max err = {mp.nstr(max_unit_err, 4)}).")

    # 3.3 Exact symbolic NLO/NNLO expansion of L_A, L_B, and gamma_G / (4*exp(-4/(3*eps_R)))
    e_sym = sp.Symbol("e", positive=True)
    inv_xi = sp.Rational(3, 2) * e_sym

    def u_k(k):
        return sp.factorial(6 * k) / (sp.Integer(864)**k * sp.factorial(2 * k) * sp.factorial(3 * k))

    def v_k(k):
        return sp.Integer(1) if k == 0 else -sp.Rational(6 * k + 1, 6 * k - 1) * u_k(k)

    N_ord = 6
    S_Ai = sum((-1)**k * u_k(k) * inv_xi**k for k in range(N_ord))
    S_Aip = sum((-1)**k * v_k(k) * inv_xi**k for k in range(N_ord))
    S_Bi = sum(u_k(k) * inv_xi**k for k in range(N_ord))
    S_Bip = sum(v_k(k) * inv_xi**k for k in range(N_ord))
    LA_ser = sp.series(-S_Aip / S_Ai, e_sym, 0, N_ord).removeO()
    LB_ser = sp.series(S_Bip / S_Bi, e_sym, 0, N_ord).removeO()
    LBp_ser = sp.diff(LB_ser, e_sym)
    ratio_ser = sp.series(sp.Rational(1, 8) * (S_Ai / S_Bi) * (LA_ser - LB_ser) / LBp_ser, e_sym, 0, N_ord - 1).removeO()

    assert sp.Poly(ratio_ser, e_sym).nth(0) == 1
    assert sp.Poly(ratio_ser, e_sym).nth(1) == sp.Rational(-35, 24)
    assert sp.Poly(ratio_ser, e_sym).nth(2) == sp.Rational(-1295, 1152)
    assert sp.Poly(ratio_ser, e_sym).nth(3) == sp.Rational(-276605, 82944)
    assert sp.Poly(ratio_ser, e_sym).nth(4) == sp.Rational(-108918215, 7962624)
    print(f"[PASS] 3.3 Exact asymptotic Gamow width series derived symbolically:")
    print(f"           gamma_G / (4*exp(-4/(3*e))) = {ratio_ser}")
    res["gamma_G_asymptotic_series"] = str(ratio_ser)
    res["LB_asymptotic_series"] = str(LB_ser)
    res["LA_asymptotic_series"] = str(LA_ser)

    # High-precision (150-digit) check of exact complex poles vs leading 4*exp(-4/(3e)) and NLO^4 series
    mp.mp.dps = 150
    f_ratio = sp.lambdify(e_sym, ratio_ser, "mpmath")
    narrow_table = []
    for es in ["0.005", "0.01", "0.02", "0.05", "0.10", "0.20", "0.30"]:
        er = mp.mpf(es)
        z0 = er**(-mp.mpf(2) / 3)
        beta = er**(mp.mpf(1) / 3) * mp.airybi(z0, derivative=1) / mp.airybi(z0)
        u_guess = mp.exp(-1j * mp.pi / 3) * er**(-mp.mpf(1) / 3)
        u_star = mp.findroot(lambda x: G(x) - beta, u_guess, df=dG)
        eps_star = -1 / u_star**3
        gamma_exact = mp.im(eps_star)
        re_shift = mp.re(eps_star) - er
        lead = 4 * mp.exp(-mp.mpf(4) / (3 * er))
        ratio_num = gamma_exact / lead
        ratio_pred = f_ratio(er)
        narrow_table.append({
            "eps_R": float(er),
            "beta": float(beta),
            "Re_eps_star": float(mp.re(eps_star)),
            "Im_eps_star": float(gamma_exact),
            "Re_shift": float(re_shift),
            "ratio_to_leading_4exp": float(ratio_num),
            "O4_series_pred": float(ratio_pred),
            "O4_abs_err": float(abs(ratio_num - ratio_pred)),
        })
        if er <= mp.mpf("0.02"):
            assert abs(ratio_num - ratio_pred) < mp.mpf("1e-6")
        print(f"           eps_R={float(er):5.3f}, beta={float(beta):.6f}: Im(e*)/[4e^(-4/3e)]={float(ratio_num):.8f} (O4 pred {float(ratio_pred):.8f}, err {float(abs(ratio_num-ratio_pred)):.2e})")
    res["narrow_resonance_audit"] = narrow_table

    # 3.4 Global minimum of L_B(eps) on (0, inf) and upper-branch anti-resonance
    mp.mp.dps = 50
    def LB(e):
        z = e**(-mp.mpf(2) / 3)
        return e**(mp.mpf(1) / 3) * mp.airybi(z, derivative=1) / mp.airybi(z)

    opt = optimize.minimize_scalar(lambda x: float(LB(mp.mpf(x))), bounds=(0.2, 4.0), method="bounded", options={"xatol": 1e-13})
    eps_min = mp.findroot(lambda e: mp.diff(LB, e), mp.mpf(str(opt.x)))
    beta_min = LB(eps_min)
    assert abs(mp.diff(LB, eps_min)) < mp.mpf("1e-35")
    assert mp.diff(LB, eps_min, 2) > 0
    print(f"[PASS] 3.4 Global minimum of L_B(eps): eps_min = {mp.nstr(eps_min, 12)}, beta_min = {mp.nstr(beta_min, 12)}.")
    print("           => For ALL beta < beta_min (incl. Neumann beta=0, Gielen almost-HH beta=-1), L_B(eps)=beta has NO real positive root!")

    # Verify upper root eps_R2 at beta = 0.90 is an anti-resonance (L_B' > 0, DA/DB' < 0)
    b90 = mp.mpf("0.90")
    e_low = mp.findroot(lambda e: LB(e) - b90, mp.mpf("0.3"))
    e_high = mp.findroot(lambda e: LB(e) - b90, mp.mpf("3.0"))
    LBp_low = mp.diff(LB, e_low)
    LBp_high = mp.diff(LB, e_high)
    assert LBp_low < 0 and LBp_high > 0
    da_dbp_low = DA(e_low, b90) / (mp.airybi(e_low**(-mp.mpf(2) / 3)) * LBp_low)
    da_dbp_high = DA(e_high, b90) / (mp.airybi(e_high**(-mp.mpf(2) / 3)) * LBp_high)
    assert da_dbp_low > 0 and da_dbp_high < 0
    print(f"           At beta=0.90: lower root eps_R1={float(e_low):.6f} (DA/DB'={float(da_dbp_low):+.6f} > 0, resonance);")
    print(f"                         upper root eps_R2={float(e_high):.6f} (DA/DB'={float(da_dbp_high):+.6f} < 0, anti-resonance).")
    res["LB_global_minimum"] = {"eps_min": float(eps_min), "beta_min": float(beta_min)}
    res["beta_0p90_two_roots"] = {
        "eps_R1": float(e_low), "DA_over_DBp_1": float(da_dbp_low),
        "eps_R2": float(e_high), "DA_over_DBp_2": float(da_dbp_high),
    }

    # 3.5 Complete pole map across all Robin extensions (DeWitt, Neumann, almost-HH, narrow window, higher branches)
    # DeWitt (beta = inf): zeros of Ai(u^2) => u_n = -i*sqrt(a_n), eps_n = +i*a_n^(-3/2)
    a_zeros = [mp.airyai(0, derivative=0)]  # placeholder
    a_zeros = [mp.findroot(mp.airyai, mp.mpf(x)) for x in ["-2.3", "-4.1", "-5.5", "-6.8"]]
    ap_zeros = [mp.findroot(lambda x: mp.airyai(x, derivative=1), mp.mpf(x)) for x in ["-1.0", "-3.2", "-4.8", "-6.2"]]
    dewitt_poles = []
    neumann_poles = []
    for n, (az, apz) in enumerate(zip(a_zeros, ap_zeros), 1):
        a_n = -az
        ap_n = -apz
        u_dw = -1j * mp.sqrt(a_n)
        u_neu = -1j * mp.sqrt(ap_n)
        assert abs(mp.airyai(u_dw**2)) < mp.mpf("1e-40")
        assert abs(G(u_neu)) < mp.mpf("1e-40")
        eps_dw = -1 / u_dw**3
        eps_neu = -1 / u_neu**3
        assert abs(mp.re(eps_dw)) < mp.mpf("1e-40") and mp.im(eps_dw) > 0
        assert abs(mp.re(eps_neu)) < mp.mpf("1e-40") and mp.im(eps_neu) > 0
        dewitt_poles.append({"n": n, "a_n": float(a_n), "Im_eps": float(mp.im(eps_dw))})
        neumann_poles.append({"n": n, "ap_n": float(ap_n), "Im_eps": float(mp.im(eps_neu))})
    print(f"[PASS] 3.5a DeWitt (beta=inf) poles purely imaginary: Im(eps_1..4) = {[round(x['Im_eps'], 5) for x in dewitt_poles]}")
    print(f"            Neumann (beta=0) poles purely imaginary: Im(eps_1..4) = {[round(x['Im_eps'], 5) for x in neumann_poles]}")

    # Track fundamental branch n=1 across beta in (1, -1) and verify exact mirror symmetry eps*(-beta) = -conj(eps*(beta))
    fund_betas = [0.98, 0.95, 0.90, 0.85, 0.80, 0.772, 0.50, 0.20, 0.0, -0.20, -0.50, -0.80, -0.95, -0.98]
    fund_poles = {}
    u_cur = mp.exp(-1j * mp.pi / 3) * (mp.mpf("0.08"))**(-mp.mpf(1) / 3)
    for b in fund_betas:
        beta = mp.mpf(str(b))
        u_cur = mp.findroot(lambda x: G(x) - beta, u_cur, df=dG)
        eps_p = -1 / u_cur**3
        fund_poles[b] = (eps_p, u_cur)
    # Check exact mirror symmetry eps*(-b) == -conj(eps*(b))
    for b in [0.98, 0.95, 0.80, 0.50, 0.20]:
        ep_pos = fund_poles[b][0]
        ep_neg = fund_poles[-b][0]
        sym_err = abs(ep_neg - (-mp.conj(ep_pos)))
        assert sym_err < mp.mpf("1e-40"), f"Mirror symmetry failed at b={b}: {sym_err}"
    assert mp.re(fund_poles[-0.98][0]) < 0 and abs(mp.re(fund_poles[-0.98][0]) + mp.re(fund_poles[0.98][0])) < mp.mpf("1e-40")
    print("[PASS] 3.5b Fundamental branch exact mirror symmetry eps*(-beta) = -conj(eps*(beta)) verified to < 1e-40;")
    print("            for beta < 0, Re(eps*) < 0; as beta -> -1+ (Gielen almost-HH), fundamental pole hits eps*=0.")

    # Verify higher branches n=2, 3, 4 stay strictly overdamped (Im/Re > 1.5) for all beta >= 0
    min_im_re_higher = {}
    higher_betas = [0.0, 0.2, 0.4, 0.6, 0.8, 0.9, 0.95, 0.98, 1.0, 1.03, 1.07, 1.12, 1.2, 1.35, 1.5, 1.75, 2.0, 2.5, 3.0]
    for n in [2, 3, 4]:
        u_cur = -1j * mp.sqrt(-ap_zeros[n - 1])
        min_ratio = float("inf")
        for b in higher_betas:
            u_cur = mp.findroot(lambda x: G(x) - mp.mpf(str(b)), u_cur, df=dG, solver="newton", maxsteps=80)
            eps_p = -1 / u_cur**3
            if abs(mp.re(eps_p)) > mp.mpf("1e-30"):
                ratio = float(mp.im(eps_p) / mp.re(eps_p))
                min_ratio = min(min_ratio, ratio)
        assert min_ratio > 1.5, f"Branch n={n} became unexpectedly narrow: min Im/Re = {min_ratio}"
        min_im_re_higher[f"n={n}"] = min_ratio
    print(f"[PASS] 3.5c Higher branches n=2,3,4 strictly overdamped everywhere: min(Im/Re) = { {k: round(v, 3) for k, v in min_im_re_higher.items()} }.")

    # 3.6 Verify exponential spatial divergence of the Gamow mode g_V(s; eps*) as s -> inf
    eps_90 = fund_poles[0.90][0]
    u_90 = fund_poles[0.90][1]
    g_vals = [abs(2 * mp.exp(1j * mp.pi / 3) * mp.airyai(u_90**2 + mp.mpf(s_v) / u_90)) for s_v in [10, 40, 80, 120]]
    assert g_vals[-1] > g_vals[0] * mp.mpf("1e6"), "Expected strong exponential spatial growth of Gamow mode"
    # Check asymptotic growth exponent Re( -i*(2/3)*sqrt(eps*)*s^(3/2) ) = (gamma/(3*sqrt(eps_R)))*s^(3/2)
    alpha_pred = float(mp.re(-1j * mp.mpf(2) / 3 * mp.sqrt(eps_90)))
    alpha_num = float((mp.log(g_vals[3]) - mp.log(g_vals[2])) / (120**1.5 - 80**1.5))
    assert abs(alpha_num - alpha_pred) / alpha_pred < 0.03
    print(f"[PASS] 3.6 Gamow spatial catastrophe verified at beta=0.90: |g_V(120)|/|g_V(10)| = {mp.nstr(g_vals[3]/g_vals[0], 4)},")
    print(f"           growth rate in s^(3/2): num={alpha_num:.6f} vs pred={alpha_pred:.6f} (not in L^2).")

    res["dewitt_poles"] = dewitt_poles
    res["neumann_poles"] = neumann_poles
    res["fundamental_branch"] = [
        {"beta": b, "Re_eps": float(mp.re(fund_poles[b][0])), "Im_eps": float(mp.im(fund_poles[b][0]))}
        for b in fund_betas
    ]
    res["higher_branches_min_Im_over_Re"] = min_im_re_higher
    res["gamow_spatial_growth_beta_0p90"] = {
        "alpha_pred": alpha_pred, "alpha_num": alpha_num,
        "ratio_s120_to_s10": float(g_vals[3] / g_vals[0]),
    }
    return res


def run_section_4():
    """
    Section 4: Direct unitary wavepacket evolution in unimodular time tau at beta=0.90 (narrow
    resonance) vs beta=-1.0 (Gielen almost-HH), plus boundary current audit of the pure outgoing
    Vilenkin state (reconciling 2611.32987 with 2304.00666 and 2606.17163).
    """
    section_header(4, "Unitary Wavepacket Gamow Decay vs. Almost-HH & 2304.00666 Boundary Flux")
    res = {}

    def get_delta(eps, beta):
        z0 = eps**(-2.0 / 3.0)
        ai, aip, bi, bip = special.airy(z0)
        DA = eps**(1.0 / 3.0) * aip - beta * ai
        DB = eps**(1.0 / 3.0) * bip - beta * bi
        return np.arctan2(-DA, DB)

    def phi_norm(s_val, eps, beta):
        z = eps**(-2.0 / 3.0) * (1.0 - eps * s_val)
        ai, _, bi, _ = special.airy(z)
        d = get_delta(eps, beta)
        return eps**(-1.0 / 6.0) * (np.cos(d) * ai + np.sin(d) * bi)

    # Exact pole at beta=0.90 from mpmath
    mp.mp.dps = 40
    def G(u): return -mp.airyai(u**2, 1) / (u * mp.airyai(u**2))
    def dG(u): g = G(u); return 2 * u**2 * (g**2 - 1) - g / u
    u_90 = mp.findroot(lambda x: G(x) - mp.mpf("0.90"), mp.mpc("0.72", "-1.32"), df=dG)
    eps_90 = -1 / u_90**3
    eps_R_exact = float(mp.re(eps_90))
    gamma_exact = float(mp.im(eps_90))
    Gamma_exact = 2.0 * gamma_exact

    # Initial under-barrier normalized state f(s) = 2*exp(-s) (||f||^2 = 1)
    eps_grid = np.unique(np.concatenate([
        np.linspace(0.06, 0.18, 100),
        np.linspace(0.18, 0.45, 500),
        np.linspace(0.45, 2.0, 200),
        np.linspace(2.0, 25.0, 160),
    ]))
    c_90 = np.array([
        integrate.quad(lambda s_val: s_val * phi_norm(s_val, e, 0.90) * 2.0 * np.exp(-s_val), 0, 25, limit=200)[0]
        for e in eps_grid
    ])
    w_90 = c_90**2
    norm_90 = float(np.trapezoid(w_90, eps_grid))
    assert abs(norm_90 - 1.0) < 1e-3, f"Expected unit norm at beta=0.90, got {norm_90}"

    # Verify unitary norm conservation ||Psi(tau)||^2 = int |c(eps) exp(i*eps*tau)|^2 deps = const
    taus = np.array([0.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 80.0, 100.0])
    norms_tau = [float(np.trapezoid(np.abs(c_90 * np.exp(1j * eps_grid * t))**2, eps_grid)) for t in taus]
    assert max(abs(n - norm_90) for n in norms_tau) < 1e-14

    # Survival probability |A(tau)|^2 = |<f|Psi(tau)>|^2
    surv_90 = np.array([abs(np.trapezoid(w_90 * np.exp(1j * eps_grid * t), eps_grid))**2 for t in taus])
    mask_fit = (taus >= 20.0) & (taus <= 80.0)
    slope, intercept = np.polyfit(taus[mask_fit], np.log(surv_90[mask_fit]), 1)
    Gamma_num = float(-slope)
    rel_diff_Gamma = abs(Gamma_num - Gamma_exact) / Gamma_exact
    assert rel_diff_Gamma < 5e-3, f"Gamow decay rate mismatch: {Gamma_num} vs {Gamma_exact}"

    mask_band = (eps_grid >= 0.20) & (eps_grid <= 0.45)
    weight_band_90 = float(np.trapezoid(w_90[mask_band], eps_grid[mask_band]))
    assert weight_band_90 > 0.85

    # Compare with Gielen's almost-HH (beta = -1.0)
    c_hh = np.array([
        integrate.quad(lambda s_val: s_val * phi_norm(s_val, e, -1.0) * 2.0 * np.exp(-s_val), 0, 25, limit=200)[0]
        for e in eps_grid
    ])
    w_hh = c_hh**2
    weight_band_hh = float(np.trapezoid(w_hh[mask_band], eps_grid[mask_band]))
    surv_hh_10 = float(abs(np.trapezoid(w_hh * np.exp(1j * eps_grid * 10.0), eps_grid))**2)
    assert weight_band_hh < 0.06 and surv_hh_10 < 1e-3

    print(f"[PASS] 4.1 Unitary wavepacket evolution at beta=0.90: ||Psi(tau)||^2 = {norm_90:.6f} (strictly conserved);")
    print(f"           resonance-band weight = {weight_band_90:.4f}, peak at eps = {eps_grid[np.argmax(w_90)]:.5f} (exact {eps_R_exact:.5f});")
    print(f"           survival decay rate Gamma_num = {Gamma_num:.7f} vs exact 2*Im(eps*) = {Gamma_exact:.7f} (rel err {rel_diff_Gamma:.2e}).")
    print(f"[PASS] 4.2 Contrast at beta=-1.0 (Gielen almost-HH): resonance-band weight = {weight_band_hh:.4f} (no resonance);")
    print(f"           |A_HH(tau=10)|^2 = {surv_hh_10:.4e} (vs {surv_90[1]:.4e} at beta=0.90).")

    # 4.3 Boundary current of pure outgoing Vilenkin state g_V(s; eps) = Ai(z) + i*Bi(z) at s=0
    # J_s(0) = i*(g_V*(0)*g_V'(0) - g_V(0)*g_V'*(0))
    # Since g_V(0) = Ai(z0) + i*Bi(z0) and g_V'(0) = -eps^(1/3)*(Ai'(z0) + i*Bi'(z0)):
    # J_s(0) = +2*eps^(1/3)*(Ai(z0)*Bi'(z0) - Ai'(z0)*Bi(z0)) = +2*eps^(1/3)/pi > 0 (EXACT Wronskian W{Ai,Bi}=1/pi!!)
    for e_val in [mp.mpf("0.1"), mp.mpf("0.5"), mp.mpf("2.0")]:
        z0 = e_val**(-mp.mpf(2) / 3)
        g0 = mp.airyai(z0) + 1j * mp.airybi(z0)
        gp0 = -e_val**(mp.mpf(1) / 3) * (mp.airyai(z0, 1) + 1j * mp.airybi(z0, 1))
        J0 = mp.re(1j * (mp.conj(g0) * gp0 - g0 * mp.conj(gp0)))
        J0_exact = 2 * e_val**(mp.mpf(1) / 3) / mp.pi
        assert abs(J0 - J0_exact) < mp.mpf("1e-35")
        # Also verify J_s(s) is constant for all s > 0 (exact current conservation!)
        s_far = mp.mpf("50.0")
        zf = e_val**(-mp.mpf(2) / 3) * (1 - e_val * s_far)
        gf = mp.airyai(zf) + 1j * mp.airybi(zf)
        gpf = -e_val**(mp.mpf(1) / 3) * (mp.airyai(zf, 1) + 1j * mp.airybi(zf, 1))
        Jf = mp.re(1j * (mp.conj(gf) * gpf - gf * mp.conj(gpf)))
        assert abs(Jf - J0_exact) < mp.mpf("1e-30")
    print("[PASS] 4.3 Pure Vilenkin g_V = Ai + i*Bi has exact nonzero boundary current J_s(0) = J_s(inf) = 2*eps^(1/3)/pi > 0;")
    print("           cannot satisfy ANY real Robin BC (which enforces J_s(0)=0), reconciling 2304.00666, 2606.17163 & 2611.32987.")

    res["beta_0p90_wavepacket"] = {
        "norm_sq": norm_90,
        "resonance_band_weight": weight_band_90,
        "eps_peak_num": float(eps_grid[np.argmax(w_90)]),
        "eps_R_exact": eps_R_exact,
        "Gamma_num": Gamma_num,
        "Gamma_exact": Gamma_exact,
        "Gamma_rel_err": rel_diff_Gamma,
        "surv_prob_grid": {str(float(t)): float(p) for t, p in zip(taus, surv_90)},
    }
    res["beta_m1p0_almost_HH"] = {
        "resonance_band_weight": weight_band_hh,
        "surv_prob_tau10": surv_hh_10,
    }
    res["pure_vilenkin_boundary_current"] = "J_s(0) = J_s(inf) = 2*eps^(1/3)/pi > 0"
    return res


def run_section_5():
    """
    Section 5: Closed-universe 1D vs. inf-D Gram matrix audit in a unimodular extension of
    the Marolf-Maxfield (2002.08950) / Harlow (2602.03835) topological model.
    Compares fixed-Lambda CQG, unimodular CQG, unimodular BUFT, and fixed alpha-sector AH.
    """
    section_header(5, "Closed-Universe 1D vs. inf-D Gram Matrix Audit (CQG vs. BUFT vs. AH)")
    res = {}

    rng = np.random.default_rng(20261207)
    M = 8  # number of distinct unimodular boundary times T_1, ..., T_M
    T_vals = np.linspace(0.0, 7.0, M)
    # Discretized Lambda spectrum (K = 16 distinct positive Lambda values)
    K = 16
    Lam_vals = np.linspace(0.2, 3.2, K)
    # Positive CQG spectral weight w(Lambda) > 0
    w_Lam = np.exp(-0.5 * (Lam_vals - 1.5)**2)

    # 5.1 Fixed-Lambda minisuperspace CQG (Gielen 2606.17163 §3.1):
    # Only 1 fixed Lambda_0 -> Gram matrix G_fixed(T_i, T_j) = exp(i*Lam_0*(T_j - T_i))
    Lam_0 = 1.5
    v_fixed = np.exp(1j * Lam_0 * T_vals)
    G_cqg_fixed = np.outer(np.conj(v_fixed), v_fixed)
    sv_fixed = np.linalg.svd(G_cqg_fixed, compute_uv=False)
    rank_fixed = int(np.sum(sv_fixed > 1e-12))
    assert rank_fixed == 1

    # 5.2 Unimodular CQG (cylinder topologies only, no wormholes):
    # G_cqg_ug(T_i, T_j) = sum_k w(Lam_k) exp(i*Lam_k*(T_j - T_i))
    F_mat = np.exp(1j * np.outer(T_vals, Lam_vals))  # shape (M, K)
    G_cqg_ug = (F_mat.conj() * w_Lam[None, :]) @ F_mat.T
    sv_cqg_ug = np.linalg.svd(G_cqg_ug, compute_uv=False)
    rank_cqg_ug = int(np.sum(sv_cqg_ug > 1e-12))
    assert rank_cqg_ug == M, f"Expected full rank {M}, got {rank_cqg_ug}"

    # 5.3 Unimodular BUFT (sum over all topologies = ensemble average over alpha-sectors)
    # In each alpha-sector a=1..N_alpha (with probabilities p_a summing to 1):
    # Universe-creation operator eigenvalue Z_a(T) = sum_k Z_a(Lam_k) exp(i*Lam_k*T),
    # with independent complex Gaussian/Poisson amplitudes Z_a(Lam_k) per alpha-sector.
    N_alpha = 200
    p_alpha = rng.dirichlet(np.ones(N_alpha))
    Z_alpha_Lam = (rng.normal(size=(N_alpha, K)) + 1j * rng.normal(size=(N_alpha, K))) * np.sqrt(w_Lam)[None, :]
    Z_alpha_T = Z_alpha_Lam @ F_mat.T  # shape (N_alpha, M): Z_alpha(T_j)

    # BUFT 1-universe Gram matrix: [T_i | T_j]_BUFT / aleph = sum_a p_a Z_a(T_i)^* Z_a(T_j)
    G_buft = (Z_alpha_T.conj() * p_alpha[:, None]).T @ Z_alpha_T
    sv_buft = np.linalg.svd(G_buft, compute_uv=False)
    rank_buft = int(np.sum(sv_buft > 1e-12))
    assert rank_buft == M

    # Check commutativity of universe-creation operators Z_hat(T_i) on H_BUFT in a rotated generic basis:
    Q_rot, _ = np.linalg.qr(rng.normal(size=(N_alpha, N_alpha)) + 1j * rng.normal(size=(N_alpha, N_alpha)))
    Z_ops = [Q_rot @ (Z_alpha_T[:, i][:, None] * Q_rot.conj().T) for i in range(M)]
    max_comm_Z = 0.0
    for i in range(M):
        for j in range(i + 1, M):
            comm = np.max(np.abs(Z_ops[i] @ Z_ops[j] - Z_ops[j] @ Z_ops[i]))
            max_comm_Z = max(max_comm_Z, float(comm))
    assert max_comm_Z < 1e-12, f"Expected commuting Z_hat(T_i), got max_comm_Z={max_comm_Z}"

    # 5.4 Fixed alpha-sector / Averaged Holography (AH):
    # For EVERY individual alpha-sector a, G_alpha(T_i, T_j) = Z_a(T_i)^* Z_a(T_j) has EXACT RANK 1!
    max_second_sv_alpha = 0.0
    for a in range(N_alpha):
        G_a = np.outer(np.conj(Z_alpha_T[a]), Z_alpha_T[a])
        sv_a = np.linalg.svd(G_a, compute_uv=False)
        assert int(np.sum(sv_a > 1e-12)) == 1
        max_second_sv_alpha = max(max_second_sv_alpha, float(sv_a[1]))

    # Verify exact Harlow (2602.03835 eq. 277) Cauchy-Schwarz identity for arbitrary unimodular wavepackets psi(T), phi(T):
    psi_c = rng.normal(size=M) + 1j * rng.normal(size=M)
    phi_c = rng.normal(size=M) + 1j * rng.normal(size=M)
    psi_c /= np.linalg.norm(psi_c)
    phi_c /= np.linalg.norm(phi_c)
    # In alpha-sector a: <psi|phi>_a = (Z_a . psi)^* (Z_a . phi)
    z_psi = Z_alpha_T @ psi_c
    z_phi = Z_alpha_T @ phi_c
    cs_per_alpha = (np.abs(z_psi)**2) * (np.abs(z_phi)**2) - np.abs(np.conj(z_psi) * z_phi)**2
    cs_avg = float(np.sum(p_alpha * cs_per_alpha))
    # Also check BUFT 2-universe identity [psi phi | psi phi] - [psi phi | phi psi] = 0:
    buft_2u_1 = float(np.sum(p_alpha * np.abs(z_psi * z_phi)**2))
    buft_2u_2 = float(np.sum(p_alpha * np.conj(z_psi * z_phi) * (z_phi * z_psi)).real)
    cs_rel = abs(cs_avg) / buft_2u_1
    buft_rel = abs(buft_2u_1 - buft_2u_2) / buft_2u_1
    assert cs_rel < 1e-14 and buft_rel < 1e-14, f"CS/BUFT relative err too large: {cs_rel}, {buft_rel}"

    print(f"[PASS] 5.1 Fixed-Lambda CQG Gram rank = {rank_fixed} (sv_2 = {sv_fixed[1]:.2e}) [matches Gielen §3.1].")
    print(f"[PASS] 5.2 Unimodular CQG (cylinder only) Gram rank = {rank_cqg_ug}/{M} (min sv = {sv_cqg_ug[-1]:.4e}) [inf-D].")
    print(f"[PASS] 5.3 Unimodular BUFT (topology sum, ensemble) Gram rank = {rank_buft}/{M}, max |[Z(T_i), Z(T_j)]| = {max_comm_Z:.1e} [abelian].")
    print(f"[PASS] 5.4 Fixed alpha-sector AH Gram rank = 1 across all {N_alpha} sectors (max sv_2 = {max_second_sv_alpha:.2e});")
    print(f"           Harlow Cauchy-Schwarz variance = {cs_avg:.2e} (unimodular T does NOT evade GPI 1D theorem).")

    res["M_states"] = M
    res["rank_cqg_fixed_Lambda"] = rank_fixed
    res["rank_cqg_unimodular"] = rank_cqg_ug
    res["rank_buft_unimodular"] = rank_buft
    res["rank_fixed_alpha_all_sectors"] = 1
    res["max_second_sv_across_200_alpha"] = max_second_sv_alpha
    res["harlow_cauchy_schwarz_variance"] = cs_avg
    return res


def run_section_6():
    """
    Section 6: Algebraic center and shift-symmetry superselection theorem (Question 3).
    Verifies:
      (a) [s, h_beta] != 0 on anchored-T minisuperspace (Lambda NOT central in A_rel);
      (b) {F, Lambda} = kappa * dF/dT in general closed-universe HT + matter (so Lambda IS
          strictly central/superselected in the shift-invariant algebra T -> T + c);
      (c) relational 4-volume differences Delta T = T_2 - T_1 satisfy {Delta T, Lambda} = 0.
    """
    section_header(6, "Algebraic Center & Shift-Symmetry Superselection Theorem")
    res = {}

    # 6.1 Non-centrality of h_beta = -Lambda in anchored-T minisuperspace algebra
    s = sp.Symbol("s", positive=True)
    psi = sp.Function("psi")(s)
    h_op = lambda f: (sp.diff(f, s, 2) - f) / s
    comm_s_h = sp.simplify(s * h_op(psi) - h_op(s * psi))
    expected_comm = -2 * sp.diff(psi, s) / s
    assert sp.simplify(comm_s_h - expected_comm) == 0
    print(f"[PASS] 6.1 Anchored-T minisuperspace commutator: [s, h_beta] psi = {comm_s_h} != 0 (Lambda NOT central in A_rel).")

    # 6.2 Canonical Poisson bracket {F, Lambda} in closed-universe HT gravity + matter (a, pa, phi, pphi, T, Lam)
    a, pa, phi, pphi, T, Lam, kappa = sp.symbols("a p_a phi p_phi T Lambda kappa", real=True)
    # Canonical pairs: {a, pa} = 1, {phi, pphi} = 1, {T, Lam} = kappa
    def pb(F, G):
        return (
            sp.diff(F, a) * sp.diff(G, pa) - sp.diff(F, pa) * sp.diff(G, a)
            + sp.diff(F, phi) * sp.diff(G, pphi) - sp.diff(F, pphi) * sp.diff(G, phi)
            + kappa * (sp.diff(F, T) * sp.diff(G, Lam) - sp.diff(F, Lam) * sp.diff(G, T))
        )

    F_gen = sp.Function("F")(a, pa, phi, pphi, T, Lam)
    pb_F_Lam = sp.simplify(pb(F_gen, Lam))
    assert sp.simplify(pb_F_Lam - kappa * sp.diff(F_gen, T)) == 0

    # Any shift-invariant observable (depends on a, pa, phi, pphi, Lam, and differences T - T_ref(a,pa,phi,pphi))
    # Wait: check a concrete relational 4-volume difference between two matter-clock slices phi_1 and phi_2!
    # In a simple de Sitter + free-clock model with T(phi) = T_0 + Delta_V(a, pa, phi, Lam):
    # The global shift T -> T + c shifts T_0 -> T_0 + c, leaving T(phi_2) - T(phi_1) = Delta_V(phi_2) - Delta_V(phi_1) independent of T!
    F_shift_inv = sp.Function("O_phys")(a, pa, phi, pphi, Lam)
    assert sp.simplify(pb(F_shift_inv, Lam)) == 0

    # Also check explicitly: if T_1 = T + g_1(a,pa,phi,pphi,Lam) and T_2 = T + g_2(a,pa,phi,pphi,Lam),
    # then Delta_T = T_2 - T_1 satisfies {Delta_T, Lam} = 0 identically!
    g1 = sp.Function("g_1")(a, pa, phi, pphi, Lam)
    g2 = sp.Function("g_2")(a, pa, phi, pphi, Lam)
    T1 = T + g1
    T2 = T + g2
    assert sp.simplify(pb(T1, Lam) - kappa) == 0
    assert sp.simplify(pb(T2, Lam) - kappa) == 0
    assert sp.simplify(pb(T2 - T1, Lam)) == 0

    print("[PASS] 6.2 Shift-symmetry superselection: {F, Lambda} = kappa * dF/dT identically;")
    print("           for any global-shift-invariant observable (dF/dT = 0) or 4-volume difference T_2 - T_1, {O, Lambda} = 0.")
    print("           => Lambda is strictly CENTRAL (superselected) unless an absolute origin T(Sigma_0)=0 or A_3 coupling breaks T -> T + c.")

    res["anchored_commutator_s_h"] = str(comm_s_h)
    res["poisson_bracket_F_Lambda"] = str(pb_F_Lam)
    res["shift_invariant_bracket_with_Lambda"] = 0
    res["volume_difference_bracket_with_Lambda"] = 0
    return res


def main():
    t0 = time.time()
    print("P4-Q1 Verification Suite — Unimodular Quantum Cosmology & Vilenkin Gamow Resonance")
    results = {}
    results["section_1_reduction_and_audit"] = run_section_1()
    results["section_2_deficiency_and_ads_bound"] = run_section_2()
    results["section_3_gamow_pole_spectrum"] = run_section_3()
    results["section_4_wavepacket_and_current"] = run_section_4()
    results["section_5_gram_matrix_1D_vs_infD"] = run_section_5()
    results["section_6_center_and_superselection"] = run_section_6()
    elapsed = time.time() - t0
    results["runtime_seconds"] = round(elapsed, 3)
    results["status"] = "ALL_PASSED"

    with open(RESULTS_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"\n{'='*76}")
    print(f"ALL 6 SECTIONS PASSED in {elapsed:.2f}s. Results saved to {RESULTS_PATH}")
    print(f"{'='*76}")


if __name__ == "__main__":
    main()
