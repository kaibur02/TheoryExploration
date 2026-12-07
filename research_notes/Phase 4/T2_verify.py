#!/usr/bin/env python3
"""
P4-T2 Verification Script: Escape Routes Around the P4-T1 Global HT No-Go
  Route (a): 4D HT 2-form corner / worldtube edge modes (bulk dLambda = 0)
  Route (b): Charged (2+1)-d membranes (Brown-Teitelboim / Kaloper 2305.02349)

Checks the symbolic identities and numerical examples specified in the T2 note.
The note supplies the continuum reductions and the assumptions of each model.
"""

import json
import math
import os
import time
import numpy as np
import sympy as sp


def levi_civita(perm):
    inv = 0
    for i in range(len(perm)):
        for j in range(i + 1, len(perm)):
            if perm[i] > perm[j]:
                inv += 1
    return -1 if (inv % 2) else 1


def build_so14_generators():
    """Standard defining-rep generators M_{ab} (0 <= a < b <= 4) of so(1,4)."""
    eta = sp.diag(-1, 1, 1, 1, 1)
    gens = []
    names = []
    for a in range(5):
        for b in range(a + 1, 5):
            M = sp.zeros(5, 5)
            for c in range(5):
                for e in range(5):
                    M[c, e] = (1 if c == a else 0) * eta[b, e] - (1 if c == b else 0) * eta[a, e]
            assert (M.T * eta + eta * M) == sp.zeros(5, 5)
            gens.append(M)
            names.append(f"B{b}" if a == 0 else f"R{a}{b}")
    return eta, gens, names


def section1_ht_corner_edge_modes_rank():
    """
    Check the ranks for the specified extension, finite harmonic examples,
    momentum matching, and the S^4 volume used in the Stokes obstruction.
    """
    print("=" * 72)
    print("§1. ROUTE (a): 4D HT CORNER & WORLDTUBE EDGE-MODE RANK (THEOREM A1)")
    print("=" * 72)

    th, ph = sp.symbols("theta phi", real=True)
    G = sp.Symbol("G", positive=True)

    # 1a. Verify Hodge exactness on S^2 for all l = 1..4 harmonics (24 modes):
    #     For Y_{lm}, eta_{lm} = -(1/(l(l+1))) *_{S^2} d Y_{lm}
    #     has components eta_th = +(1/(l(l+1))) (1/sin th) d_ph Y_{lm},
    #                    eta_ph = -(1/(l(l+1))) sin(th) d_th Y_{lm}.
    #     Then (d eta_{lm})_{th ph} = d_th eta_ph - d_ph eta_th = Y_{lm} sin(th).
    monopole_integral = sp.integrate(
        sp.Ynm(0, 0, th, ph).expand(func=True) * sp.sin(th),
        (ph, 0, 2 * sp.pi), (th, 0, sp.pi),
    )
    assert sp.simplify(monopole_integral - 2 * sp.sqrt(sp.pi)) == 0

    higher_exact_checked = 0
    harmonic_integrals = [(0, 0, sp.simplify(monopole_integral))]
    for deg in range(1, 5):
        for m in range(-deg, deg + 1):
            Y = sp.Ynm(deg, m, th, ph).expand(func=True).subs(sp.Abs(sp.sin(th)), sp.sin(th))
            eta_th = sp.diff(Y, ph) / (deg * (deg + 1) * sp.sin(th))
            eta_ph = -sp.sin(th) * sp.diff(Y, th) / (deg * (deg + 1))
            d_eta = sp.diff(eta_ph, th) - sp.diff(eta_th, ph)
            assert sp.simplify(sp.expand_trig(d_eta - Y * sp.sin(th))) == 0, (deg, m)
            I_S2 = sp.integrate(Y * sp.sin(th), (ph, 0, 2 * sp.pi), (th, 0, sp.pi))
            assert sp.simplify(I_S2) == 0, (deg, m, I_S2)
            harmonic_integrals.append((deg, m, sp.Integer(0)))
            higher_exact_checked += 1

    assert higher_exact_checked == 24
    print(
        f"  [PASS] Hodge exactness Y_lm dOmega_2 = d(eta_lm) and vanishing S^2 integral "
        f"verified for all {higher_exact_checked} modes (l = 1..4); l=0 integral = {monopole_integral}."
    )

    # 1b. Exact presymplectic matrix rank for single boundary B = S^2 (27 modes: Lambda, T_R, a_{lm} l=0..4)
    #     Omega_ext = (1/(8 pi G)) dLambda ^ (dT_R - sum_{lm} I_{lm} da_{lm})
    n_harm = len(harmonic_integrals)  # 25
    dim_1bdy = 2 + n_harm
    Om_1bdy = sp.zeros(dim_1bdy, dim_1bdy)
    pref = 1 / (8 * sp.pi * G)
    # Index 0: Lambda, Index 1: T_R, Indices 2..26: a_{lm}
    Om_1bdy[0, 1] = pref
    Om_1bdy[1, 0] = -pref
    for k, (deg, m, I_val) in enumerate(harmonic_integrals):
        Om_1bdy[0, 2 + k] = -pref * I_val
        Om_1bdy[2 + k, 0] = pref * I_val
    assert Om_1bdy + Om_1bdy.T == sp.zeros(dim_1bdy, dim_1bdy)
    rank_1bdy = Om_1bdy.rank()
    nullity_1bdy = dim_1bdy - rank_1bdy
    assert rank_1bdy == 2 and nullity_1bdy == 25
    assert Om_1bdy[1:, 1:].rank() == 0  # Fixed Lambda.
    assert Om_1bdy[:, 1:].rank() == 1  # Contractions with V Lambda = 0.
    # Verify explicitly that every l >= 1 basis vector lies in ker(Om_1bdy)
    for k in range(1, n_harm):
        e_vec = sp.zeros(dim_1bdy, 1)
        e_vec[2 + k, 0] = 1
        assert Om_1bdy * e_vec == sp.zeros(dim_1bdy, 1)
    # Verify gauge shift delta T_R = sqrt(4 pi) delta a_{00} lies in ker(Om_1bdy)
    gauge_vec = sp.zeros(dim_1bdy, 1)
    gauge_vec[1, 0] = 2 * sp.sqrt(sp.pi)
    gauge_vec[2, 0] = 1
    assert sp.simplify(Om_1bdy * gauge_vec) == sp.zeros(dim_1bdy, 1)
    print(
        f"  [PASS] Single-boundary Sigma_R (dim={dim_1bdy}, l=0..4): "
        f"rank(Omega_ext) = {rank_1bdy}, nullity = {nullity_1bdy} (all 24 l>=1 modes + 1 gauge shift in ker)."
    )

    # 1c. Excised worldtube Sigma_{r0} with TWO boundary spheres dSigma = B U (-S^2_{r0}) (52 modes)
    #     Omega_ext = (1/(8 pi G)) dLambda ^ (dT - int_B d alpha_B + int_{S^2_{r0}} d alpha_{r0})
    dim_2bdy = 2 + 2 * n_harm
    Om_2bdy = sp.zeros(dim_2bdy, dim_2bdy)
    Om_2bdy[0, 1] = pref
    Om_2bdy[1, 0] = -pref
    for k, (deg, m, I_val) in enumerate(harmonic_integrals):
        Om_2bdy[0, 2 + k] = -pref * I_val
        Om_2bdy[2 + k, 0] = pref * I_val
        Om_2bdy[0, 2 + n_harm + k] = pref * I_val
        Om_2bdy[2 + n_harm + k, 0] = -pref * I_val
    rank_2bdy = Om_2bdy.rank()
    nullity_2bdy = dim_2bdy - rank_2bdy
    assert rank_2bdy == 2 and nullity_2bdy == 50
    assert Om_2bdy[1:, 1:].rank() == 0
    print(
        f"  [PASS] Two-boundary excised Sigma_r0 (dim={dim_2bdy}, l=0..4 on both spheres): "
        f"rank(Omega_ext) = {rank_2bdy}, nullity = {nullity_2bdy}."
    )

    # 1d. Gluing Sigma_R U_B Sigma_L under continuity constraint Lambda_R = Lambda_L:
    #     Coordinates (Lambda_R, Ttilde_R, Lambda_L, Ttilde_L).
    #     Pullback to (Lambda, T_sum = Ttilde_R + Ttilde_L, T_diff).
    Om_LR = sp.Matrix([
        [0, pref, 0, 0],
        [-pref, 0, 0, 0],
        [0, 0, 0, pref],
        [0, 0, -pref, 0],
    ])
    # Map (Lambda, T_sum, T_diff) -> (Lambda, T_sum/2 + T_diff, Lambda, T_sum/2 - T_diff).
    P_glue = sp.Matrix([
        [1, 0, 0],
        [0, sp.Rational(1, 2), 1],
        [1, 0, 0],
        [0, sp.Rational(1, 2), -1],
    ])
    Om_glued = sp.simplify(P_glue.T * Om_LR * P_glue)
    expected_glued = sp.Matrix([
        [0, pref, 0],
        [-pref, 0, 0],
        [0, 0, 0],
    ])
    assert Om_glued == expected_glued
    assert Om_glued.rank() == 2
    print("  [PASS] Fixed Lambda gives rank 0. Matching Lambda gives dp_T ^ d(Ttilde_R + Ttilde_L), with the relative shift null.")

    # 1e. Closed Euclidean S^4 global-primitive / exact-transition obstruction (E-26):
    #     Vol(S^4) = 24 pi^2 / Lambda^2 > 0, whereas int_{S^3} d alpha_2 = 0.
    ell_s4 = sp.Symbol("ell", positive=True)
    psi_s4, chi_s4 = sp.symbols("psi chi", real=True)
    vol_S4 = sp.integrate(
        ell_s4**4 * sp.sin(psi_s4)**3 * sp.sin(chi_s4)**2 * sp.sin(th),
        (ph, 0, 2 * sp.pi), (th, 0, sp.pi), (chi_s4, 0, sp.pi), (psi_s4, 0, sp.pi),
    )
    assert sp.simplify(vol_S4 - sp.Rational(8, 3) * sp.pi**2 * ell_s4**4) == 0
    Lam0 = 3 / ell_s4**2
    assert sp.simplify(vol_S4 - 24 * sp.pi**2 / Lam0**2) == 0
    print(f"  [PASS] Euclidean S^4 volume = {vol_S4} = 24 pi^2 / Lambda^2, the nonzero flux in the Stokes obstruction.")

    return {
        "higher_harmonic_exact_modes_verified": higher_exact_checked,
        "single_boundary_dim": dim_1bdy,
        "single_boundary_rank": rank_1bdy,
        "single_boundary_nullity": nullity_1bdy,
        "two_boundary_dim": dim_2bdy,
        "two_boundary_rank": rank_2bdy,
        "two_boundary_nullity": nullity_2bdy,
        "glued_rank": int(Om_glued.rank()),
        "fixed_lambda_rank": int(Om_1bdy[1:, 1:].rank()),
        "contraction_rank_at_fixed_lambda_direction": int(Om_1bdy[:, 1:].rank()),
        "S4_volume": str(vol_S4),
    }


def section2_mixed_bc_worldtube_and_unboundedness():
    """
    Check elimination and the isolated wall Legendre transform with the same
    sign, the shared bulk momentum coefficient, and the proposed Q weight.
    """
    print("\n" + "=" * 72)
    print("§2. ROUTE (a): 4D MIXED-BC WORLDTUBE REDUCTION & UNBOUNDED Q(Lambda) (THM A2)")
    print("=" * 72)

    th, ph = sp.symbols("theta phi", real=True)
    N0, r0, G, Lam = sp.symbols("N_0 r_0 G Lambda", positive=True)
    kap_b = sp.Symbol("kappa_b", real=True, nonzero=True)
    a = 8 * sp.pi * G
    # 2a. Eliminate Lambda from mixed boundary action on Gamma_3:
    #     Time-first inner-wall orientation and c0 = 0 as in (2.4).
    sqrt_gam = N0 * r0**2 * sp.sin(th)
    F_comp = sp.Symbol("F_tthph", real=True)
    L_bdy = -Lam * F_comp / a + kap_b * Lam**2 * sqrt_gam / 2
    Lam_sol = sp.solve(sp.diff(L_bdy, Lam), Lam)[0]
    L_eff = sp.simplify(L_bdy.subs(Lam, Lam_sol))
    kap_eff = a**2 * kap_b
    assert sp.simplify(L_eff + F_comp**2 / (2 * kap_eff * sqrt_gam)) == 0
    assert sp.simplify(sp.diff(L_eff, F_comp) + Lam_sol / a) == 0
    print(f"  [PASS] Wall density after elimination (c0=0): L_eff = {L_eff}.")

    # 2b. Use the eliminated density unchanged in the component Legendre transform.
    a_thph_dot = sp.Symbol("adot_thph", real=True)
    dth_atph, dph_atth = sp.symbols("dth_atph dph_atth", real=True)
    F_expr = a_thph_dot - dth_atph + dph_atth
    L_2f = L_eff.subs(F_comp, F_expr)
    pi_thph = sp.simplify(sp.diff(L_2f, a_thph_dot))
    assert sp.simplify(pi_thph + F_expr / (kap_eff * sqrt_gam)) == 0
    # Solve for a_thph_dot in terms of pi_thph:
    p_sym = sp.Symbol("pi_thph", real=True)
    adot_sol = sp.solve(pi_thph - p_sym, a_thph_dot)[0]
    H_dens = sp.simplify((p_sym * adot_sol - L_2f.subs(a_thph_dot, adot_sol)))
    expected_H = -kap_eff * sqrt_gam * p_sym**2 / 2 + p_sym * (dth_atph - dph_atth)
    assert sp.simplify(H_dens - expected_H) == 0
    a_tth, a_tph = [sp.Function(name)(th, ph) for name in ("a_tth", "a_tph")]
    pi = sp.Function("pi")(th, ph)
    H_fields = H_dens.subs({p_sym: pi, dth_atph: sp.diff(a_tph, th), dph_atth: sp.diff(a_tth, ph)})
    assert -sp.diff(H_fields.diff(sp.diff(a_tph, th)), th) == -sp.diff(pi, th)
    assert -sp.diff(H_fields.diff(sp.diff(a_tth, ph)), ph) == sp.diff(pi, ph)
    # After integration by parts on closed S^2, the Lagrange multiplier terms are
    #   -a_tph * d_th(pi_thph) + a_tth * d_ph(pi_thph),
    # yielding secondary Gauss constraints d_th(pi_thph) = 0, d_ph(pi_thph) = 0 => pi_thph = pi_0(t).
    # Verify on an explicit harmonic expansion up to l=2 that all l >= 1 drop out of the symplectic 1-form!
    a00_dot = sp.Symbol("a00_dot", real=True)
    p0 = sp.Symbol("pi_0", real=True)
    alpha_dot_exp = a00_dot * sp.Ynm(0, 0, th, ph).expand(func=True) * sp.sin(th)
    l_syms = []
    for deg in range(1, 3):
        for m in range(-deg, deg + 1):
            sym = sp.Symbol(f"adot_{deg}_{m}", real=True)
            l_syms.append(sym)
            alpha_dot_exp += sym * sp.Ynm(deg, m, th, ph).expand(func=True) * sp.sin(th)
    theta_1form = sp.simplify(
        sp.integrate(p0 * alpha_dot_exp, (ph, 0, 2 * sp.pi), (th, 0, sp.pi))
    )
    assert sp.simplify(theta_1form - 2 * sp.sqrt(sp.pi) * p0 * a00_dot) == 0
    for sym in l_syms:
        assert sp.diff(theta_1form, sym) == 0
    H_red = sp.simplify(
        sp.integrate(H_dens.subs({p_sym: p0, dth_atph: 0, dph_atth: 0}), (ph, 0, 2 * sp.pi), (th, 0, sp.pi))
    )
    wall_volume = 4 * sp.pi * N0 * r0**2
    assert sp.simplify(H_red + kap_eff * wall_volume * p0**2 / 2) == 0
    assert sp.limit(H_red, r0, 0) == 0
    q0_dot = sp.Symbol("q0_dot", real=True)
    flux_fixed_velocity = q0_dot * sqrt_gam / wall_volume
    L_fixed_velocity = sp.integrate(
        L_eff.subs(F_comp, flux_fixed_velocity), (ph, 0, 2 * sp.pi), (th, 0, sp.pi)
    )
    assert sp.simplify(L_fixed_velocity + q0_dot**2 / (2 * kap_eff * wall_volume)) == 0
    # With d_Sigma Lambda = 0, the bulk velocity is dot T + dot q0 for zero outer trace.
    # The wall term cancels the trace velocity exactly, leaving one canonical momentum.
    p, T_dot, volume = sp.symbols("p T_dot V_bulk", real=True)
    L_coupled = p * (T_dot + q0_dot - volume) - p * q0_dot + kap_eff * wall_volume * p**2 / 2
    assert sp.diff(L_coupled, T_dot) == p and sp.diff(L_coupled, q0_dot) == 0
    assert sp.simplify(p * T_dot - L_coupled - (p * volume + H_red.subs(p0, -p))) == 0
    print(
        f"  [PASS] Isolated wall: Gauss constraints, monopole kinetic pairing and H_red = {H_red} "
        "-> 0 at fixed momentum. The coupled trace velocity cancels and pi_0 = -p_T."
    )

    # 2c. Verify unbounded-below static-patch HT energy Q(Lambda) and Takesaki trace divergence
    Qs, q_var, beta0, Lam_min = sp.symbols("Q_star q beta_0 Lambda_min", positive=True)
    Q_Lam = Qs - sp.sqrt(3) / (G * sp.sqrt(Lam))
    assert sp.limit(Q_Lam, Lam, 0, dir="+") == -sp.oo
    assert sp.limit(Q_Lam, Lam, sp.oo) == Qs
    assert sp.simplify(sp.diff(Q_Lam, Lam) - (4 * sp.pi * (sp.sqrt(3 / Lam))**3 / 3) / (8 * sp.pi * G)) == 0
    tr_halfline = sp.integrate(beta0 * sp.exp(-beta0 * q_var), (q_var, -sp.oo, Qs))
    assert tr_halfline == sp.oo
    Q_min = Q_Lam.subs(Lam, Lam_min)
    tr_band = sp.simplify(sp.integrate(beta0 * sp.exp(-beta0 * q_var), (q_var, Q_min, Qs)))
    assert sp.simplify(tr_band - (sp.exp(-beta0 * Q_min) - sp.exp(-beta0 * Qs))) == 0
    print("  [PASS] For the proposed Q, the fixed-beta weight diverges on the full half-line and is finite on a band with Lambda_min > 0.")

    return {
        "worldtube_reduced_symplectic_1form": str(theta_1form),
        "worldtube_reduced_H": str(H_red),
        "worldtube_H_limit_r0_to_0": 0,
        "worldtube_L_at_fixed_q0_velocity": str(L_fixed_velocity),
        "coupled_wall_momentum_relation": "-p_T",
        "Q_limit_Lambda_to_0": "-oo",
        "proposed_fixed_beta_weight_halfline": "oo",
    }


def section3_membrane_symplectic_splitting():
    """
    Check the oriented jump coefficient and moving-domain HT/charge cancellation
    for an explicit nonspherical graph.
    """
    print("\n" + "=" * 72)
    print("§3. ROUTE (b): CHARGED MEMBRANE JUMP & SYMPLECTIC SPLITTING (THEOREM B1)")
    print("=" * 72)

    r, th, ph = sp.symbols("r theta phi", real=True)
    G = sp.Symbol("G", positive=True)
    q = sp.Symbol("q", real=True)

    # 3a. Consider a general 3-form on a 3D Cauchy slice Sigma = B_R U (Sigma \ B_R):
    #     A_3|_Sigma = f(r, th, ph) sin(th) dr ^ dth ^ dph,
    #     with general non-spherical membrane surface r = R(th, ph).
    #     Parameterize f and R smoothly by two variation parameters (s1, s2):
    s1, s2 = sp.symbols("s1 s2", real=True)
    Lam_m = sp.Function("Lambda_m")(s1, s2)
    Lam_p_free = sp.Symbol("Lambda_p", real=True)
    # Inner side contributes -Lambda_m and exterior side +Lambda_p in
    # the time-first wall convention. The Wess-Zumino term contributes -q.
    wall_variation_coefficient = (-Lam_m + Lam_p_free) / (8 * sp.pi * G) - q
    Lam_p = sp.solve(wall_variation_coefficient, Lam_p_free)[0]
    assert sp.expand(Lam_p - Lam_m) == 8 * sp.pi * G * q

    # Explicit non-constant 3-form density f(r, th, ph; s1, s2) and non-spherical R(th, ph; s1, s2):
    f0 = sp.Function("f0")(s1, s2)
    f1 = sp.Function("f1")(s1, s2)
    f2 = sp.Function("f2")(s1, s2)
    R0 = sp.Function("R0")(s1, s2)
    R1 = sp.Function("R1")(s1, s2)
    R2 = sp.Function("R2")(s1, s2)

    f_dens = (f0 + f1 * r + f2 * r**2 * sp.cos(th)) * sp.sin(th)
    R_surf = R0 + R1 * sp.cos(th) + R2 * sp.sin(th)**2 * sp.cos(2 * ph)
    R_outer = sp.Symbol("R_max", positive=True)

    # Compute the primitive F(r, th, ph) = int_0^r f_dens(r', th, ph) dr'
    # On Sigma_-, int_{Sigma_-} delta A_3 = int_{S^2} dth dph int_0^{R(th,ph)} (d_s f_dens) dr
    # On Sigma_+, int_{Sigma_+} delta A_3 = int_{S^2} dth dph int_{R(th,ph)}^{R_max} (d_s f_dens) dr
    # Charge-coupling canonical momentum contribution from S_q = -q int_W iota^* A_3
    # (matching Kaloper 2305.02349 Eq. 28 with orientation dt^dr^dth^dph on M and dt^dth^dph on W):
    # Pull back each component to (t, theta, phi). Angular graph derivatives
    # enter only the temporal components and leave the radial momentum intact.
    v, R_th, R_ph = sp.symbols("R_dot R_theta R_phi", real=True)
    graph_tangents = sp.Matrix([[1, 0, 0], [v, R_th, R_ph], [0, 1, 0], [0, 0, 1]])
    A_tthph, A_trph, A_tthr = sp.symbols("A_tthph A_trph A_tthr", real=True)
    pullback = (
        A_tthph * graph_tangents[[0, 2, 3], :].det()
        + A_trph * graph_tangents[[0, 1, 3], :].det()
        + A_tthr * graph_tangents[[0, 2, 1], :].det()
        + f_dens.subs(r, R_surf) * graph_tangents[[1, 2, 3], :].det()
    )
    assert sp.simplify(pullback - (A_tthph + R_th * A_trph + R_ph * A_tthr + v * f_dens.subs(r, R_surf))) == 0
    charge_momentum = sp.diff(-q * pullback, v)
    def theta_integrand_angle(s_var):
        df_ds = sp.diff(f_dens, s_var)
        dR_ds = sp.diff(R_surf, s_var)
        int_m = sp.integrate(df_ds, (r, 0, R_surf))
        int_p = sp.integrate(df_ds, (r, R_surf, R_outer))
        q_term = charge_momentum * dR_ds
        return (Lam_m / (8 * sp.pi * G)) * int_m + (Lam_p / (8 * sp.pi * G)) * int_p + q_term

    # Compute exact presymplectic 2-form density Omega_{Lambda+q}(d_s1, d_s2) = d_{s1} Theta(d_{s2}) - d_{s2} Theta(d_{s1})
    # BEFORE even integrating over (th, ph) — it must cancel POINTWISE on S^2!
    Om_ptwise = sp.simplify(
        sp.diff(theta_integrand_angle(s2), s1) - sp.diff(theta_integrand_angle(s1), s2)
    )

    # Expected global HT density: (1/(8 pi G)) (d_{s1} Lam_m * d_{s2} T_dens - d_{s2} Lam_m * d_{s1} T_dens)
    # where T_dens = int_0^{R_max} f_dens dr (completely independent of R_surf!)
    T_dens = sp.integrate(f_dens, (r, 0, R_outer))
    Om_expected = (1 / (8 * sp.pi * G)) * (
        sp.diff(Lam_m, s1) * sp.diff(T_dens, s2) - sp.diff(Lam_m, s2) * sp.diff(T_dens, s1)
    )
    res = sp.simplify(Om_ptwise - Om_expected)
    assert res == 0, f"Symplectic splitting failed: {res}"
    print("  [PASS] Exact pointwise cancellation on non-spherical membrane R(theta, phi):")
    print("         Omega_{Lambda+q} = (1/(8 pi G)) dLambda ^ dT_glob (all delta f ^ delta R and delta R ^ delta R terms cancel identically).")

    return {
        "oriented_lambda_jump": str(sp.expand(Lam_p - Lam_m)),
        "pointwise_symplectic_splitting_residual": 0,
    }


def section4_israel_junction_and_no_static_membrane():
    """
    Check junction identities, critical-point curvature and sample roots,
    plus entropy series for separately specified stationary geometries.
    """
    print("\n" + "=" * 72)
    print("§4. ROUTE (b): ISRAEL JUNCTION & NO STABLE STATIC MEMBRANE (THEOREM B2)")
    print("=" * 72)

    G, T, Hp, Hm, R = sp.symbols("G T H_p H_m R", positive=True)
    q, Rdot, tau = sp.symbols("q Rdot tau", real=True)
    sig = 4 * sp.pi * G * T
    dH2 = Hp**2 - Hm**2

    # 4a. Pure dS4 interior / exterior (Mp = 0): exact Israel junction
    #     beta_- - beta_+ = sig R,  beta_-^2 - beta_+^2 = dH2 R^2
    bm_0 = sp.Rational(1, 2) * (sig + dH2 / sig) * R
    bp_0 = sp.Rational(1, 2) * (-sig + dH2 / sig) * R
    assert sp.simplify(bm_0 - bp_0 - sig * R) == 0
    assert sp.simplify(bm_0**2 - bp_0**2 - dH2 * R**2) == 0

    Heff2_in = Hm**2 + sp.Rational(1, 4) * (sig + dH2 / sig)**2
    Heff2_out = Hp**2 + sp.Rational(1, 4) * (sig - dH2 / sig)**2
    assert sp.simplify(Heff2_in - Heff2_out) == 0
    # Verify exact Lorentzian trajectory R(tau) = (1/H_eff) cosh(H_eff tau) satisfies Rdot^2 + 1 = H_eff^2 R^2
    Heff = sp.Symbol("H_eff", positive=True)
    R_traj = sp.cosh(Heff * tau) / Heff
    assert sp.simplify(sp.diff(R_traj, tau)**2 + 1 - Heff**2 * R_traj**2) == 0
    assert sp.diff(R_traj, tau, 2) == Heff**2 * R_traj
    for H, beta in [(Hm, bm_0), (Hp, bp_0)]:
        assert sp.simplify((1 - H**2 * R**2 + Heff2_in * R**2 - 1) - beta**2) == 0
    # Check G -> 0 probe limit with dH2 = 8 pi G q / 3:
    Heff2_q = Heff2_in.subs({dH2: 8 * sp.pi * G * q / 3, Hm: sp.Symbol("H_0", positive=True)})
    H0 = sp.Symbol("H_0", positive=True)
    Heff2_probe = sp.limit(Heff2_q, G, 0)
    assert sp.simplify(Heff2_probe - (H0**2 + q**2 / (9 * T**2))) == 0
    print(f"  [PASS] Cosh trajectory and junction identities with signed beta; probe limit H_eff^2 -> {Heff2_probe}.")

    # 4b. General regular-interior SdS exterior (M_- = 0, M_+ >= 0):
    #     beta_- = A/R^2 + B R, where A = G M_+ / sig >= 0, B = (sig + dH2/sig)/2 in R.
    #     V_eff(R) = 1 - H_-^2 R^2 - g(R)^2, g(R) = A/R^2 + B R.
    A = sp.Symbol("A", nonnegative=True)
    B = sp.Symbol("B", real=True)
    g_R = A / R**2 + B * R
    V_eff = 1 - Hm**2 * R**2 - g_R**2
    dV = sp.diff(V_eff, R)
    d2V = sp.diff(V_eff, R, 2)
    # Verify exact identity d2V = -2 Hm^2 - 2 (g')^2 - 2 g g''
    gp = sp.diff(g_R, R)
    gpp = sp.diff(g_R, R, 2)
    assert sp.simplify(d2V - (-2 * Hm**2 - 2 * gp**2 - 2 * g_R * gpp)) == 0
    assert sp.simplify(gpp - 6 * A / R**4) == 0
    C = Hm**2 + B**2
    assert sp.simplify(d2V + 2 * dV / R + 12 * A**2 / R**6 + 6 * C) == 0
    assert V_eff.subs({A: 0, B: 0, Hm: 0}) == 1
    # General beta identities imply f_+-V=beta_+^2 and f_--V=beta_-^2.
    fp = 1 - 2 * sig * A / R - Hp**2 * R**2
    beta_p = g_R - sig * R
    assert sp.factor((fp - V_eff - beta_p**2).subs(B, (sig + dH2 / sig) / 2)) == 0
    # One exact static wall with B=0 on the (+,+) junction branch.
    R_static = sp.sqrt(sp.Rational(2, 3))
    A_static = R_static**3 / sp.sqrt(2)
    V_static = {Hm: 1, R: R_static, A: A_static, B: 0}
    sigma_static = sp.Rational(1, 2)
    beta_m_static = g_R.subs(V_static)
    beta_p_static = beta_m_static - sigma_static * R_static
    f_m_static = (1 - Hm**2 * R**2).subs(V_static)
    f_p_static = fp.subs(sig, sigma_static).subs({**V_static, Hp: sp.sqrt(1 - sigma_static**2)})
    assert beta_m_static.is_positive and beta_p_static.is_positive
    assert sp.simplify(beta_m_static - sp.sqrt(f_m_static)) == 0
    assert sp.simplify(beta_p_static**2 - f_p_static) == 0
    assert sp.simplify(V_eff.subs(V_static)) == sp.simplify(dV.subs(V_static)) == 0
    assert sp.simplify(d2V.subs(V_static)) == -12
    # Also verify exact exterior mass formula M_+(R, Rdot) and its G -> 0 limit:
    #   From beta_- = G M_+/(sig R^2) + (1/2)(sig + dH2/sig) R = sqrt(1 - Hm^2 R^2 + Rdot^2):
    beta_rad = sp.sqrt(1 - Hm**2 * R**2 + Rdot**2)
    Mp_exact = sp.simplify(
        (sig * R**2 / G) * (beta_rad - sp.Rational(1, 2) * (sig + (8 * sp.pi * G * q / 3) / sig) * R)
    )
    Mp_expected = 4 * sp.pi * T * R**2 * beta_rad - sp.Rational(4, 3) * sp.pi * q * R**3 - 8 * sp.pi**2 * G * T**2 * R**3
    assert sp.simplify(Mp_exact - Mp_expected) == 0
    assert sp.simplify(sp.limit(Mp_exact, G, 0) - (4 * sp.pi * T * R**2 * beta_rad - sp.Rational(4, 3) * sp.pi * q * R**3)) == 0

    # Numerical sweep over a 3-by-4-by-7 grid in (H_-, A, B).
    # The roots test V'=0. They need not satisfy V=0 or the junction branch.
    max_d2V_crit = -1e30
    crit_points_found = 0
    for Hm_v in [0.1, 0.5, 1.0]:
        for A_v in [0.0, 0.02, 0.1, 0.5]:
            for B_v in [-2.0, -0.5, -0.1, 0.0, 0.1, 0.5, 2.0]:
                # Solve dV = -2 Hm^2 R - 2 (A/R^2 + B R)(-2A/R^3 + B) = 0 -> polynomial in R:
                # Hm^2 R^6 + B^2 R^6 - A B R^3 - 2 A^2 = 0 (quadratic in x = R^3!)
                c2 = Hm_v**2 + B_v**2
                c1 = -A_v * B_v
                c0_p = -2.0 * A_v**2
                disc = c1**2 - 4 * c2 * c0_p
                for sgn in [+1.0, -1.0]:
                    x_root = (-c1 + sgn * math.sqrt(disc)) / (2 * c2)
                    if x_root > 1e-12:
                        R_star = x_root ** (1.0 / 3.0)
                        g_v = A_v / R_star**2 + B_v * R_star
                        gp_v = -2.0 * A_v / R_star**3 + B_v
                        gpp_v = 6.0 * A_v / R_star**4
                        dV_v = -2.0 * Hm_v**2 * R_star - 2.0 * g_v * gp_v
                        assert abs(dV_v) < 1e-10
                        d2V_v = -2.0 * Hm_v**2 - 2.0 * gp_v**2 - 2.0 * g_v * gpp_v
                        assert d2V_v < 0.0
                        max_d2V_crit = max(max_d2V_crit, d2V_v)
                        crit_points_found += 1
    assert crit_points_found > 0 and max_d2V_crit < 0.0
    print(
        f"  [PASS] V'' + 2 V'/R = -12 A^2/R^6 - 6 C and degenerate V = 1; "
        f"{crit_points_found} sampled V'=0 roots (max V'' = {max_d2V_crit:.4f})."
    )
    print("  [PASS] Exact (+,+) static wall with V=V'=0, f_±>0 and V''=-12.")

    # 4c. O(G) entropy comparison between separate stationary geometries.
    ell_p, m = sp.symbols("ell_p m", positive=True)
    # SdS horizon equation: 1 - 2 G m / r_h - r_h^2 / ell_p^2 = 0
    g_eps = sp.Symbol("g_eps", positive=True)
    c1, c2 = sp.symbols("c1 c2")
    rh_ans = ell_p + c1 * g_eps + c2 * g_eps**2
    sds_poly = sp.series(rh_ans - 2 * g_eps * m - rh_ans**3 / ell_p**2, g_eps, 0, 3).removeO()
    sol_c = sp.solve(
        [sp.diff(sds_poly, g_eps).subs(g_eps, 0), sp.diff(sds_poly, g_eps, 2).subs(g_eps, 0)],
        [c1, c2], dict=True,
    )[0]
    rh_ser = rh_ans.subs(sol_c)
    S_sds_ser = sp.series(sp.pi * rh_ser**2 / g_eps, g_eps, 0, 2).removeO()
    S_sds_expected = sp.pi * ell_p**2 / g_eps - 2 * sp.pi * ell_p * m - 2 * sp.pi * g_eps * m**2
    assert sp.simplify(S_sds_ser - S_sds_expected) == 0

    # Nonlinear Killing-energy shift Delta Q = m => ell = ell_p - G m => S_GH = pi ell_p^2/G - 2 pi ell_p m + pi G m^2
    S_Q_ser = sp.expand(sp.pi * (ell_p - g_eps * m)**2 / g_eps)
    quad_split_Q = sp.simplify(S_Q_ser - S_sds_ser)
    assert sp.simplify(quad_split_Q - 3 * sp.pi * g_eps * m**2) == 0

    # Discrete fixed-Delta-Lambda jump (Lambda_p + 8 pi G q with m_eff = q V_xi = ell_p^3 Delta_Lambda / (6 G)):
    Lam_p = 3 / ell_p**2
    dLam_m = 6 * g_eps * m / ell_p**3
    S_dLam_ser = sp.series(3 * sp.pi / (g_eps * (Lam_p + dLam_m)), g_eps, 0, 2).removeO()
    S_dLam_expected = sp.pi * ell_p**2 / g_eps - 2 * sp.pi * ell_p * m + 4 * sp.pi * g_eps * m**2
    assert sp.simplify(S_dLam_ser - S_dLam_expected) == 0
    quad_split_dLam = sp.simplify(S_dLam_ser - S_sds_ser)
    assert sp.simplify(quad_split_dLam - 6 * sp.pi * g_eps * m**2) == 0
    print(
        f"  [PASS] Stationary entropy comparisons with matched linear terms: S_Q - S_SdS = {quad_split_Q}, "
        f"S_(fixed dLambda) - S_SdS = {quad_split_dLam}."
    )

    return {
        "probe_limit_Heff2": str(Heff2_probe),
        "critical_points_tested": crit_points_found,
        "max_d2V_at_critical_points": round(max_d2V_crit, 6),
        "signed_static_example_d2V": int(d2V.subs(V_static)),
        "exact_quadratic_split_Q_vs_SdS": str(quad_split_Q),
        "exact_quadratic_split_dLambda_vs_SdS": str(quad_split_dLam),
    }


def section5_probe_so14_charge_algebra():
    """
    Check Komar equivariance, the background B1 cancellation, the cotangent
    term and the flux contribution to each bracket modulo a spatial exact form.
    """
    print("\n" + "=" * 72)
    print("§5. ROUTE (b): CHARGED PROBE so(1,4) MOMENT MAP (THEOREM B3)")
    print("=" * 72)

    tau, chi, th, ph = sp.symbols("tau chi theta phi", real=True)
    ell = sp.Symbol("ell", positive=True)
    coords = [tau, chi, th, ph]
    eta_M, gens, names = build_so14_generators()

    X = sp.Matrix([
        ell * sp.sinh(tau),
        ell * sp.cosh(tau) * sp.cos(chi),
        ell * sp.cosh(tau) * sp.sin(chi) * sp.cos(th),
        ell * sp.cosh(tau) * sp.sin(chi) * sp.sin(th) * sp.cos(ph),
        ell * sp.cosh(tau) * sp.sin(chi) * sp.sin(th) * sp.sin(ph),
    ])
    J = X.jacobian(coords)
    g = sp.simplify(J.T * eta_M * J)
    g_inv = sp.simplify(g.inv())
    sqrt_neg_g = ell**4 * sp.cosh(tau)**3 * sp.sin(chi)**2 * sp.sin(th)
    Lambda0 = 3 / ell**2

    KVs = [sp.simplify(g_inv * J.T * eta_M * M * X) for M in gens]
    omegas = []
    for M in gens:
        nab_dn = sp.simplify(-J.T * eta_M * M * J)
        assert sp.simplify(nab_dn + nab_dn.T) == sp.zeros(4, 4)
        nab_up = sp.simplify(g_inv * nab_dn * g_inv)
        om = sp.zeros(4, 4)
        for a in range(4):
            for b in range(a + 1, 4):
                s_val = sum(
                    levi_civita((m, n, a, b)) * nab_up[m, n]
                    for m in range(4) for n in range(4)
                    if len({m, n, a, b}) == 4
                )
                om[a, b] = sp.trigsimp(sp.simplify(sp.Rational(1, 2) * sqrt_neg_g * s_val / Lambda0))
                om[b, a] = -om[a, b]
        omegas.append(om)

    # 5a. Verify d(omega_i) = iota_{KV_i} eps (40 components)
    komar_d_checked = 0
    for xi, om in zip(KVs, omegas):
        for a in range(4):
            for b in range(a + 1, 4):
                for c in range(b + 1, 4):
                    d_om = sp.diff(om[b, c], coords[a]) - sp.diff(om[a, c], coords[b]) + sp.diff(om[a, b], coords[c])
                    m = ({0, 1, 2, 3} - {a, b, c}).pop()
                    ieps = xi[m] * sqrt_neg_g * levi_civita((m, a, b, c))
                    assert sp.simplify(sp.expand_trig(d_om - ieps)) == 0
                    komar_d_checked += 1
    assert komar_d_checked == 40

    # 5b. Verify ALL 100 pairs (600 components) of L_{xi_i} omega_j = omega_{[xi_i, xi_j]}
    def mat_to_vec(M):
        return sp.Matrix([M[a, b] for a in range(5) for b in range(a + 1, 5)])

    basis_inv = sp.Matrix.hstack(*[mat_to_vec(M) for M in gens]).inv()
    pairs_checked = 0
    comps_checked = 0
    flux_pairs_checked = 0
    for i in range(10):
        xi = KVs[i]
        for j in range(10):
            comm_M = -(gens[i] * gens[j] - gens[j] * gens[i])
            coeffs = basis_inv * mat_to_vec(comm_M)
            om_comm = sum((coeffs[k] * omegas[k] for k in range(10) if coeffs[k] != 0), sp.zeros(4, 4))
            om_j = omegas[j]
            for a in range(4):
                for b in range(a + 1, 4):
                    lie_ab = sum(
                        xi[c] * sp.diff(om_j[a, b], coords[c])
                        + om_j[c, b] * sp.diff(xi[c], coords[a])
                        + om_j[a, c] * sp.diff(xi[c], coords[b])
                        for c in range(4)
                    )
                    res = sp.cancel((lie_ab - om_comm[a, b]).rewrite(sp.exp))
                    assert res == 0, f"Equivariance failed ({names[i]}, {names[j]}) ({a},{b}): {res}"
                    if i < j:
                        # The magnetic correction to {Q_i,Q_j}/q is
                        # L_j omega_i - L_i omega_j + i_i i_j epsilon.
                        # After using the reverse equivariance identity, the
                        # residual must be -d(i_i omega_j), which integrates to
                        # zero on a closed spatial membrane slice.
                        flux_ab = sqrt_neg_g * sum(
                            KVs[j][m] * xi[n] * levi_civita((m, n, a, b))
                            for m in range(4) for n in range(4)
                            if len({m, n, a, b}) == 4
                        )
                        primitive_a = sum(xi[c] * om_j[c, a] for c in range(4))
                        primitive_b = sum(xi[c] * om_j[c, b] for c in range(4))
                        d_primitive_ab = sp.diff(primitive_b, coords[a]) - sp.diff(primitive_a, coords[b])
                        flux_res = sp.cancel((flux_ab - lie_ab + d_primitive_ab).rewrite(sp.exp))
                        assert flux_res == 0, (names[i], names[j], a, b)
                    comps_checked += 1
            if i < j:
                flux_pairs_checked += 1
            pairs_checked += 1
    assert pairs_checked == 100 and comps_checked == 600
    print(f"  [PASS] Exact Komar equivariance L_{{xi_A}} omega_{{xi_B}} = omega_{{[xi_A,xi_B]}} verified across all {pairs_checked} pairs ({comps_checked} components).")

    # 5c. Exact background charge cancellation Q_{B1}^{(0)} = Q_{B1}^NG + q int_{S^2(eta)} omega_{B1} = 0 on dS3 wall
    #     Use time-first orientation (eta, u, th, ph) matching (tau, chi, th, ph) and (t, r, th, ph),
    #     with S_mem = -T int sqrt(-gamma) - q int_W iota^* A_3 => Q_xi = Q_xi^NG + q int_{S^2} iota^* omega_xi.
    u, eta, chi0, T = sp.symbols("u eta chi0 T", positive=True)
    # On dS3 slice X^1 = ell cos(chi0), in (eta, u, th, ph): X^0 = ell sin(u) sinh(eta), X^1 = ell cos(u)
    X_u = sp.Matrix([
        ell * sp.sin(u) * sp.sinh(eta),
        ell * sp.cos(u),
        ell * sp.sin(u) * sp.cosh(eta) * sp.sin(th) * sp.cos(ph),
        ell * sp.sin(u) * sp.cosh(eta) * sp.sin(th) * sp.sin(ph),
        ell * sp.sin(u) * sp.cosh(eta) * sp.cos(th),
    ])
    u_coords = [eta, u, th, ph]
    Ju = X_u.jacobian(u_coords)
    gu = sp.simplify(Ju.T * eta_M * Ju)
    gu_inv = sp.simplify(gu.inv())
    sqrt_gu = ell**4 * sp.sin(u)**3 * sp.cosh(eta)**2 * sp.sin(th)
    M_B1 = gens[0]
    nab_dn_u = sp.simplify(-Ju.T * eta_M * M_B1 * Ju)
    nab_up_u = sp.simplify(gu_inv * nab_dn_u * gu_inv)
    # (omega_{B1})_{th, ph} in time-first (eta, u, th, ph) orientation
    om_B1_thph = sp.trigsimp(sp.simplify(
        sp.Rational(1, 2) * sqrt_gu * sum(
            levi_civita((m, n, 2, 3)) * nab_up_u[m, n]
            for m in range(4) for n in range(4) if len({m, n, 2, 3}) == 4
        ) / Lambda0
    ))
    int_om_B1 = sp.integrate(om_B1_thph.subs(u, chi0), (ph, 0, 2 * sp.pi), (th, 0, sp.pi))
    # NG canonical momentum on u = chi0: pi_A^NG = T R0 cosh^2(eta) sin(th) (eta_M d_eta X)_A
    R0 = ell * sp.sin(chi0)
    dX_eta = sp.diff(X_u.subs(u, chi0), eta)
    pi_NG = T * R0 * sp.cosh(eta)**2 * sp.sin(th) * (eta_M * dX_eta)
    delta_B1_X = M_B1 * X_u.subs(u, chi0)
    Q_B1_NG = sp.integrate((pi_NG.T * delta_B1_X)[0], (ph, 0, 2 * sp.pi), (th, 0, sp.pi))
    q_eom = 3 * T * sp.cos(chi0) / (ell * sp.sin(chi0))
    Q_B1_tot = sp.simplify(Q_B1_NG + q_eom * int_om_B1)
    assert Q_B1_tot == 0
    print(f"  [PASS] Background dS3 membrane: Q_B1^NG = {sp.simplify(Q_B1_NG)} cancels +q int omega_B1 exactly -> Q_B1^(0) = 0.")

    # 5d. Cotangent contribution to the moment-map bracket. The separate
    # flux check above completes the charged bracket on a closed slice.
    x_vars = sp.symbols("x0:5", real=True)
    p_vars = sp.symbols("p0:5", real=True)
    xv = sp.Matrix(x_vars)
    pv = sp.Matrix(p_vars)
    Q_ng = [(pv.T * (M * xv))[0] for M in gens]
    pb_checked = 0
    for i in range(10):
        for j in range(i + 1, 10):
            # Canonical PB {f, g} = sum_a (df/dx_a dg/dp_a - df/dp_a dg/dx_a)
            pb_ij = sum(
                sp.diff(Q_ng[i], x_vars[a]) * sp.diff(Q_ng[j], p_vars[a])
                - sp.diff(Q_ng[i], p_vars[a]) * sp.diff(Q_ng[j], x_vars[a])
                for a in range(5)
            )
            # With delta_eta x = {x, Q_eta} = +xi_eta(x), we have {Q_xi, Q_eta} = L_eta Q_xi = Q_{[eta, xi]} = +Q_{[M_xi, M_eta]}
            comm_M = gens[i] * gens[j] - gens[j] * gens[i]
            coeffs = basis_inv * mat_to_vec(comm_M)
            Q_comm = sum(coeffs[k] * Q_ng[k] for k in range(10) if coeffs[k] != 0)
            assert sp.simplify(pb_ij - Q_comm) == 0
            pb_checked += 1
    assert pb_checked == flux_pairs_checked == 45
    print(
        f"  [PASS] {pb_checked} cotangent brackets and {flux_pairs_checked} flux contributions: "
        "the charged bracket residual is an exact pulled-back form on the closed slice."
    )

    return {
        "komar_exterior_deriv_components": komar_d_checked,
        "komar_equivariance_pairs": pairs_checked,
        "komar_equivariance_components": comps_checked,
        "background_Q_B1_total": 0,
        "canonical_PB_pairs_verified": pb_checked,
        "charged_flux_bracket_pairs_verified_mod_exact": flux_pairs_checked,
    }


def section6_quadratic_modes_and_static_hamiltonian():
    """
    Check the quadratic probe action, sample modes and conserved linear
    charges, and the static-patch Legendre transform and barrier identities.
    """
    print("\n" + "=" * 72)
    print("§6. ROUTE (b): TACHYONIC dS3 MODES & STATIC HAMILTONIAN (THEOREM B4)")
    print("=" * 72)

    z, eta, th, ph = sp.symbols("z eta theta phi", real=True)
    ell, chi0, T, q, eps = sp.symbols("ell chi0 T q eps", positive=True)
    R0 = ell * sp.sin(chi0)

    # 6a. Exact expansion of S_mem[phi] in Gaussian normal coordinates around X^1 = ell cos(chi0)
    a_out = sp.sin(chi0 + z / ell) / sp.sin(chi0)
    phi_val = sp.Symbol("phi_val", real=True)
    grad_sq = sp.Symbol("grad_phi_sq", real=True)
    F_out = sp.integrate(a_out**3, (z, 0, eps * phi_val))
    L_dens = (
        -T * (a_out.subs(z, eps * phi_val))**3 * sp.sqrt(1 + eps**2 * grad_sq / (a_out.subs(z, eps * phi_val))**2)
        + q * F_out
    )
    L_ser = sp.series(L_dens, eps, 0, 3).removeO()
    L1 = sp.simplify(sp.diff(L_ser, eps).subs(eps, 0))
    L2 = sp.simplify(sp.Rational(1, 2) * sp.diff(L_ser, eps, 2).subs(eps, 0))
    q_eom = 3 * T * sp.cos(chi0) / (ell * sp.sin(chi0))
    assert sp.simplify(L1.subs(q, q_eom)) == 0
    L2_on = sp.trigsimp(sp.simplify(L2.subs(q, q_eom)))
    Heff2 = 1 / R0**2
    assert sp.trigsimp(sp.simplify(L2_on - sp.Rational(1, 2) * T * (-grad_sq + 3 * Heff2 * phi_val**2))) == 0
    print("  [PASS] Quadratic membrane action: L^(2) = (T/2)[-(nabla phi)^2 + 3 H_eff^2 phi^2] => m_eff^2 = -3 H_eff^2 < 0.")

    # 6b. Exact mode solutions & Wronskians for l = 0, 1, 2 on dS3
    def mode_ode(f, l_val):
        expr = (
            sp.diff(f, eta, 2) + 2 * sp.tanh(eta) * sp.diff(f, eta)
            + (l_val * (l_val + 1) / sp.cosh(eta)**2 - 3) * f
        )
        return sp.cancel(expr.rewrite(sp.exp))

    # l = 0: Goldstone boost mode sinh(eta) & conjugate
    phi0_g = sp.sinh(eta)
    phi0_c = 2 * sp.cosh(eta) - 1 / sp.cosh(eta)
    assert mode_ode(phi0_g, 0) == 0 and mode_ode(phi0_c, 0) == 0
    W0 = sp.cancel((sp.cosh(eta)**2 * (phi0_g * sp.diff(phi0_c, eta) - sp.diff(phi0_g, eta) * phi0_c)).rewrite(sp.exp))
    assert W0 == -1

    # l = 1: Goldstone rotation/tilt mode cosh(eta) & conjugate
    phi1_g = sp.cosh(eta)
    phi1_c = sp.cosh(eta) * (sp.tanh(eta) - sp.tanh(eta)**3 / 3)
    assert mode_ode(phi1_g, 1) == 0 and mode_ode(phi1_c, 1) == 0
    W1 = sp.cancel((sp.cosh(eta)**2 * (phi1_g * sp.diff(phi1_c, eta) - sp.diff(phi1_g, eta) * phi1_c)).rewrite(sp.exp))
    assert W1 == 1

    # l = 2: Exact decaying mode sech^3(eta) & growing conjugate
    phi2_d = 1 / sp.cosh(eta)**3
    int_cosh4 = sp.Rational(3, 8) * eta + sp.Rational(1, 4) * sp.sinh(2 * eta) + sp.Rational(1, 32) * sp.sinh(4 * eta)
    assert sp.cancel((sp.diff(int_cosh4, eta) - sp.cosh(eta)**4).rewrite(sp.exp)) == 0
    phi2_g = phi2_d * int_cosh4
    assert mode_ode(phi2_d, 2) == 0
    assert mode_ode(phi2_g, 2) == 0
    W2 = sp.cancel((sp.cosh(eta)**2 * (phi2_d * sp.diff(phi2_g, eta) - sp.diff(phi2_d, eta) * phi2_g)).rewrite(sp.exp))
    assert W2 == 1

    # Check frequency-squared at throat eta = 0: omega_l^2(0) = l(l+1) - 3
    throat_w2 = {f"l={lv}": lv * (lv + 1) - 3 for lv in (0, 1, 2, 3)}
    assert throat_w2["l=0"] == -3 and throat_w2["l=1"] == -1 and throat_w2["l=2"] == 3
    print(f"  [PASS] Exact l=0,1,2 modes & constant Wronskians ({W0}, {W1}, {W2}) verified; throat w_l^2(0) = {throat_w2}.")

    # 6c. Conserved linear broken Noether charges Q_{B1}^{(1)} (l=0) and Q_{R1i}^{(1)} (l=1)
    f0_t = sp.Function("phi_0")(eta)
    f1_t = sp.Function("phi_1")(eta)
    Q_B1_lin = sp.cosh(eta)**2 * (sp.cosh(eta) * f0_t - sp.sinh(eta) * sp.diff(f0_t, eta))
    dQ_B1 = sp.simplify(sp.diff(Q_B1_lin, eta).subs(sp.diff(f0_t, eta, 2), -2 * sp.tanh(eta) * sp.diff(f0_t, eta) + 3 * f0_t))
    assert dQ_B1 == 0
    Q_R1_lin = sp.cosh(eta)**2 * (sp.sinh(eta) * f1_t - sp.cosh(eta) * sp.diff(f1_t, eta))
    dQ_R1 = sp.simplify(
        sp.diff(Q_R1_lin, eta).subs(
            sp.diff(f1_t, eta, 2),
            -2 * sp.tanh(eta) * sp.diff(f1_t, eta) + (3 - 2 / sp.cosh(eta)**2) * f1_t,
        )
    )
    assert dQ_R1 == 0
    print("  [PASS] Linear broken charges Q_B1^(1) (l=0) and Q_R1i^(1) (l=1) are exactly conserved on-shell.")

    # 6d. Exact smooth static potential A_3^{(0)} = -(r^3/3) sin(th) dt ^ dth ^ dph and static-patch Hamiltonian H_static
    t_s, r_s, x1, x2, x3 = sp.symbols("t r x1 x2 x3", real=True)
    # Check smooth Cartesian pullback of r^3 sin(th) dth ^ dph = x1 dx2^dx3 + x2 dx3^dx1 + x3 dx1^dx2
    # In spherical coords: x1 = r sin(th) cos(ph), x2 = r sin(th) sin(ph), x3 = r cos(th)
    xs = [r_s * sp.sin(th) * sp.cos(ph), r_s * sp.sin(th) * sp.sin(ph), r_s * sp.cos(th)]
    cart_2form_thph = sum(
        xs[a] * (sp.diff(xs[(a + 1) % 3], th) * sp.diff(xs[(a + 2) % 3], ph)
                 - sp.diff(xs[(a + 1) % 3], ph) * sp.diff(xs[(a + 2) % 3], th))
        for a in range(3)
    )
    assert sp.simplify(sp.trigsimp(cart_2form_thph - r_s**3 * sp.sin(th))) == 0
    # Check dA_3 = +r^2 sin(th) dt ^ dr ^ dth ^ dph:
    # For A = A_coeff(r) sin(th) dt ^ dth ^ dph, dA = -A_coeff'(r) sin(th) dt ^ dr ^ dth ^ dph
    A_st_coeff = -r_s**3 / 3
    assert sp.simplify(-sp.diff(A_st_coeff, r_s) - r_s**2) == 0

    # On the timelike patch f>0 and |Rdot|<f, both square-root energies are positive.
    R = sp.Symbol("R", positive=True)
    Rdot, charge = sp.symbols("Rdot charge", real=True)
    fR = 1 - R**2 / ell**2
    charge_energy = -sp.Rational(4, 3) * sp.pi * charge * R**3
    L_st = -4 * sp.pi * T * R**2 * sp.sqrt(fR - Rdot**2 / fR) - charge_energy
    p_expr = sp.simplify(sp.diff(L_st, Rdot))
    H_st = p_expr * Rdot - L_st
    H_rad_from_L = sp.simplify(H_st - charge_energy)
    H_rad_from_H = sp.sqrt(fR * ((4 * sp.pi * T * R**2)**2 + fR * p_expr**2))
    assert sp.simplify(H_rad_from_L**2 - H_rad_from_H**2) == 0

    # Effective static potential U(R) = H_static(R, 0) = 4 pi T R^2 sqrt(1 - R^2/ell^2) - (4 pi q / 3) R^3
    U_R = 4 * sp.pi * T * R**2 * sp.sqrt(1 - R**2 / ell**2) + charge_energy
    R0_nuc = 1 / sp.sqrt(1 / ell**2 + q**2 / (9 * T**2))
    U_R0_plus = sp.simplify(U_R.subs({R: R0_nuc, charge: q}))
    U_R0_minus = sp.simplify(U_R.subs({R: R0_nuc, charge: -q}))
    assert U_R0_plus == 0
    assert sp.simplify(U_R0_minus - 8 * sp.pi * q * R0_nuc**3 / 3) == 0
    U_hor = sp.simplify(U_R.subs(R, ell))
    V_xi = sp.Rational(4, 3) * sp.pi * ell**3
    assert sp.simplify(U_hor + charge * V_xi) == 0
    assert sp.limit(U_R, R, 0, dir="+") == 0

    # Factor U' into a positive multiplier and a strictly decreasing function.
    x = sp.Symbol("x", positive=True)
    barrier_fn = (2 - 3 * x**2) / (x * sp.sqrt(1 - x**2))
    assert sp.simplify(U_R.diff(R).subs(R, ell * x) - 4 * sp.pi * T * ell * x**2 * (barrier_fn - charge * ell / T)) == 0
    assert sp.simplify(barrier_fn.diff(x) - (x**2 - 2) / (x**2 * (1 - x**2)**sp.Rational(3, 2))) == 0
    barrier_num, barrier_den = sp.fraction(barrier_fn)
    assert (barrier_num.subs(x, 0), barrier_num.subs(x, 1)) == (2, -1)
    assert barrier_den.subs(x, 0) == barrier_den.subs(x, 1) == 0
    print(
        "  [PASS] Static-patch Legendre identity and sign-dependent endpoint energies. "
        "The stationary-condition function decreases from +oo to -oo, giving one interior maximum for any charge."
    )

    return {
        "m_eff_squared": "-3 * H_eff^2",
        "wronskians_l0_l1_l2": [int(W0), int(W1), int(W2)],
        "throat_omega_sq": throat_w2,
        "linear_broken_charges_conserved": True,
        "static_potential_horizon_limit": str(U_hor),
        "static_potential_R0_positive_charge": str(U_R0_plus),
        "static_potential_R0_negative_charge": str(U_R0_minus),
        "barrier_function_derivative": str(sp.factor(barrier_fn.diff(x))),
    }


def section7_bounce_action_detailed_balance_and_discretuum():
    """
    Check the signed-cap shared-saddle exponent identity, four prescribed
    limits and finite boxes of a two-species flux lattice.
    """
    print("\n" + "=" * 72)
    print("§7. ROUTE (b): SHARED-SADDLE EXPONENT, BOUNCE LIMITS & FLUX EXAMPLE")
    print("=" * 72)

    G, T, q, Hp, Hm = sp.symbols("G T q H_p H_m", positive=True)
    sig = 4 * sp.pi * G * T
    dH2 = Hp**2 - Hm**2
    Heff2 = Hm**2 + sp.Rational(1, 4) * (sig + dH2 / sig)**2
    R0 = 1 / sp.sqrt(Heff2)
    bm = sp.Rational(1, 2) * (sig + dH2 / sig) * R0
    bp = sp.Rational(1, 2) * (-sig + dH2 / sig) * R0

    # Exact closed form of Kaloper Eq. (37) using zeta_j (1 - H_j^2 R_0^2)^(3/2) = beta_j^3
    assert sp.simplify(1 - Hm**2 * R0**2 - bm**2) == 0
    assert sp.simplify(1 - Hp**2 * R0**2 - bp**2) == 0
    S_fwd = 2 * sp.pi**2 * R0**3 * T + sp.pi / (2 * G) * ((1 - bp**3) / Hp**2 - (1 - bm**3) / Hm**2)
    S_rev = 2 * sp.pi**2 * R0**3 * T + sp.pi / (2 * G) * ((1 - (-bm)**3) / Hm**2 - (1 - (-bp)**3) / Hp**2)

    S_GH_p = sp.pi / (G * Hp**2)
    S_GH_m = sp.pi / (G * Hm**2)
    assert sp.simplify((S_rev - S_fwd) - (S_GH_m - S_GH_p)) == 0
    print("  [PASS] Shared dS/dS saddle: B(- -> +) - B(+ -> -) = S_GH(-) - S_GH(+), at classical exponent order.")

    # Limit 1: Flat-space Coleman-De Luccia / Kaloper Eq. (38)
    eps = sp.Symbol("eps", positive=True)
    S_cdl = sp.limit(sp.limit(S_fwd.subs({Hp: sp.sqrt(eps + 8 * sp.pi * G * q / 3), Hm: sp.sqrt(eps)}), eps, 0), G, 0)
    assert sp.simplify(S_cdl - sp.Rational(27, 2) * sp.pi**2 * T**4 / q**3) == 0
    print(f"  [PASS] Flat-space CDL / Kaloper Eq. (38) limit: S_bounce -> {S_cdl}.")

    # Limit 2: small parent curvature with fixed fractional curvature drop.
    h, delta = sp.symbols("h delta", positive=True)
    S_small = sp.simplify(sp.series(S_fwd.subs({Hp: h, Hm: h * sp.sqrt(1 - delta)}), h, 0, 1).removeO())
    expected_kal44 = sp.pi / (G * h**2) - 1 / (8 * sp.pi * G**3 * T**2)
    assert sp.simplify(S_small - expected_kal44) == 0
    print(f"  [PASS] Small h at fixed fractional drop (q -> 0): B = {S_small} + O(h^2).")

    # Limit 3: fixed positive step D, with the regular AdS daughter cap.
    # Use the same cap expression with H_-^2 = h^2 - D. On 0<Q_K<1 the
    # exterior sign is negative and the interior sign positive.
    sigma, Q_K = sp.symbols("sigma Q_K", positive=True)
    D = Q_K * sigma**2
    b = sigma * (1 + Q_K) / 2
    d = sigma * (1 - Q_K) / 2
    # Use a positive d for the parent-cap limit before substituting its value.
    d_pos = sp.Symbol("d", positive=True)
    parent_cap = (1 + (d_pos / sp.sqrt(h**2 + d_pos**2))**3) / h**2
    parent_constant = sp.limit(parent_cap - 2 / h**2, h, 0, dir="+").subs(d_pos, d)
    daughter_constant = (1 - (b / d)**3) / (-D)
    wall_constant = 2 * sp.pi**2 * (sigma / (4 * sp.pi * G)) / d**3
    fixed_step_constant = sp.factor(wall_constant + sp.pi * (parent_constant - daughter_constant) / (2 * G))
    assert sp.simplify(fixed_step_constant + sp.pi * (2 - Q_K) / (G * sigma**2 * (1 - Q_K)**2)) == 0
    assert sp.simplify(sp.limit(fixed_step_constant, Q_K, 0) + 2 * sp.pi / (G * sigma**2)) == 0
    print(f"  [PASS] Fixed positive step into AdS (0<Q_K<1): B - pi/(G h^2) -> {fixed_step_constant}.")

    # Limit 4: fixed H, q and T at weak gravity. With b=q/(3T),
    # H_-^2=H^2-2 sigma b and the two caps coincide at sigma=0.
    H, b = sp.symbols("H b", positive=True)
    probe_radius = 1 / sp.sqrt(H**2 + (b - sigma / 2)**2)
    probe_bp = (b - sigma / 2) * probe_radius
    probe_bm = (b + sigma / 2) * probe_radius
    cap_difference = (1 - probe_bp**3) / H**2 - (1 - probe_bm**3) / (H**2 - 2 * sigma * b)
    assert cap_difference.subs(sigma, 0) == 0
    B_probe = 2 * sp.pi**2 * (
        T * probe_radius.subs(sigma, 0)**3 + T * cap_difference.diff(sigma).subs(sigma, 0)
    )
    probe_example = sp.simplify(B_probe.subs({H: 1, b: 1, T: 1}))
    assert sp.simplify(probe_example - sp.pi**2 * (3 * sp.sqrt(2) - 4)) == 0
    assert probe_example.is_positive
    print(f"  [PASS] Fixed-curvature weak-gravity example H=T=q/(3T)=1: B -> {probe_example} (finite).")

    # Numerical check of two-species incommensurate discretuum Lambda_{n1,n2} = Lambda_0 + n1*d1 + n2*d2 > 0
    # with d1 = 1.0, d2 = sqrt(2), Lambda_0 = 0.3, G = 1 (units where 3 pi / G = 3 pi):
    d1, d2, Lam_init = 1.0, math.sqrt(2.0), 0.3
    min_Lams = []
    min_Qs = []
    max_log_weights = []
    for Nmax in [10, 50, 200, 1000]:
        n1 = np.arange(-Nmax, Nmax + 1)
        # For each n1, find closest integer n2 making Lam_init + n1*d1 + n2*d2 > 0
        n2_cand = np.ceil(-(Lam_init + n1 * d1) / d2).astype(int)
        mask = np.abs(n2_cand) <= Nmax
        vals = Lam_init + n1[mask] * d1 + n2_cand[mask] * d2
        vals = vals[vals > 0.0]
        lam_min_N = float(np.min(vals))
        Q_min_N = -math.sqrt(3.0) / math.sqrt(lam_min_N)  # Q_* = 0, G = 1
        log_w_max = 3.0 * math.pi / lam_min_N
        min_Lams.append((Nmax, lam_min_N))
        min_Qs.append((Nmax, Q_min_N))
        max_log_weights.append((Nmax, log_w_max))

    # Check monotone extrema on these four finite boxes.
    for i in range(len(min_Lams) - 1):
        assert min_Lams[i + 1][1] < min_Lams[i][1]
        assert min_Qs[i + 1][1] < min_Qs[i][1]
        assert max_log_weights[i + 1][1] > max_log_weights[i][1]
    assert min_Lams[-1][1] < 1e-3
    assert min_Qs[-1][1] < -50.0
    assert max_log_weights[-1][1] > 1e4
    print(
        f"  [PASS] Finite flux boxes (omega=sqrt(2)): at N_max=1000, "
        f"min(Lambda) = {min_Lams[-1][1]:.6f}, min(Q - Q_*) = {min_Qs[-1][1]:.2f}, "
        f"max(S_GH) = {max_log_weights[-1][1]:.1f}."
    )

    return {
        "shared_de_sitter_saddle_exponent_identity": True,
        "cdl_limit": str(S_cdl),
        "small_parent_curvature_fixed_fraction_expansion": str(S_small),
        "fixed_step_ads_daughter_constant": str(fixed_step_constant),
        "fixed_curvature_probe_exponent_example": str(probe_example),
        "discretuum_scaling": [
            {
                "N_max": nmax,
                "min_Lambda": round(lam_v, 8),
                "min_Q_minus_Qstar": round(q_v, 4),
                "max_S_GH": round(lw_v, 2),
            }
            for (nmax, lam_v), (_, q_v), (_, lw_v) in zip(min_Lams, min_Qs, max_log_weights)
        ],
    }


def main():
    t0 = time.time()
    results = {}
    results["section1_corner_rank"] = section1_ht_corner_edge_modes_rank()
    results["section2_worldtube_mixed_bc"] = section2_mixed_bc_worldtube_and_unboundedness()
    results["section3_membrane_symplectic"] = section3_membrane_symplectic_splitting()
    results["section4_israel_junction"] = section4_israel_junction_and_no_static_membrane()
    results["section5_probe_so14_algebra"] = section5_probe_so14_charge_algebra()
    results["section6_tachyonic_modes_hamiltonian"] = section6_quadratic_modes_and_static_hamiltonian()
    results["section7_bounce_detailed_balance"] = section7_bounce_action_detailed_balance_and_discretuum()

    elapsed = round(time.time() - t0, 2)
    results["all_checks_passed"] = True
    results["elapsed_seconds"] = elapsed

    out_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(out_dir, "T2_verify_results.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("\n" + "=" * 72)
    print(f"ALL 7 SECTIONS OF P4-T2 VERIFICATION PASSED ({elapsed:.2f}s).")
    print(f"Saved JSON summary beside the script: {os.path.basename(json_path)}")
    print("=" * 72)


if __name__ == "__main__":
    main()
