#!/usr/bin/env python3
"""
P4-G2F checks for quantised local sequestering.

Symbolic checks cover the integrated equations, formal S^4 identities, local
quadratic flux matching, and Killing-form integrals on the assumed chart.
Numerical checks cover the free-sector toy response, finite shifts and folds,
the C3 counterexample, and the generic and near-linear S^4 responses.

Run:
  systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 1800 \
    uv run --no-project --with numpy --with scipy --with sympy --with mpmath \
    python3 "research_notes/Phase 4/G2_verify.py"
"""
import json
import os
import time
from bisect import bisect_left, bisect_right

import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 60  # 60 decimal digits for 10^-122 hierarchy checks

# Physical reference constants (GeV units, Planck 2018 / PDG rounded benchmarks)
MPL_GEV = mp.mpf("2.4353e18")          # reduced Planck mass M_Pl = (8 pi G)^(-1/2)
RHO_OBS_GEV4 = mp.mpf("2.5e-47")       # observed dark energy density ~ (2.24 meV)^4


def section1_actions_and_s4_constraints():
    """Verify KPSZ (1505.01492), graviton loops & GB (1606.04958), and S^4 identity."""
    print("=" * 72)
    print("§1. EXACT FIELD EQUATIONS, GRAVITON LOOPS & S^4 CONSISTENCY")
    print("=" * 72)

    k2, dk2, rho_b, Vvac, tau_tr = sp.symbols(
        "kappa2 Delta_k2 rho_b V_vac tau_tr", real=True
    )
    k2_ren, mu4, Mpl2, Om4, R_avg = sp.symbols(
        "kappa_ren2 mu4 M_Pl2 Omega_4 R_avg", positive=True
    )
    Phi1, Phi2 = sp.symbols("Phi_1 Phi_2", real=True)
    sp1, sp2 = sp.symbols("sigma_p sigma_hat_p", nonzero=True)
    ell = sp.Symbol("ell", positive=True)

    # 1a. KPSZ (1505.01492 Eq. 7-9): vary local scalar zero modes in S_global directly
    sig_f = sp.Function("sigma")
    sigh_f = sp.Function("sigma_hat")
    S_glob_kpsz = (
        (k2 + dk2) / 2 * Om4 * R_avg
        - (rho_b + Vvac) * Om4
        + sig_f(rho_b / mu4) * Phi1
        + sigh_f(k2 / Mpl2) * Phi2
    )
    eom_rhob = sp.diff(S_glob_kpsz, rho_b)
    eom_k2 = sp.diff(S_glob_kpsz, k2)
    def sub_sigp(expr):
        out = expr
        for atom in list(out.atoms(sp.Subs)):
            if "sigma_hat" in str(atom.expr):
                out = out.subs(atom, sp2)
            elif "sigma" in str(atom.expr):
                out = out.subs(atom, sp1)
        return out
    Om4_sol = sp.solve(sub_sigp(eom_rhob), Om4)[0]
    R_avg_sol = sp.simplify(sp.solve(sub_sigp(eom_k2).subs(Om4, Om4_sol), R_avg)[0])
    Delta_Lam = sp.simplify(sp.Rational(1, 4) * k2_ren * R_avg_sol)
    Delta_Lam_expected = -(mu4 / 2) * (k2_ren * sp2 / (Mpl2 * sp1)) * (Phi2 / Phi1)
    assert sp.simplify(Delta_Lam - Delta_Lam_expected) == 0

    # Einstein trace average: -k2_ren * R_avg = -4*(rho_b + Vvac) + tau_tr
    trace_equation = -k2_ren * R_avg + 4 * (rho_b + Vvac) - tau_tr
    rho_b_sol = sp.solve(trace_equation.subs(R_avg, R_avg_sol), rho_b)[0]
    assert sp.simplify(rho_b_sol - (tau_tr / 4 + Delta_Lam - Vvac)) == 0
    print(f"  [PASS] 1505.01492 Eq. (9) (direct variation): Delta_Lambda = {Delta_Lam}")

    # 1b. Graviton loops in 1505.01492 (1606.04958 Eqs. (5)–(7)): direct variation of S_grav
    M, a0, a1, a2, k2_pos = sp.symbols("M a_0 a_1 a_2 k2_pos", positive=True)
    V_grav = a0 * M**4 + a1 * M**6 / k2_pos + a2 * M**8 / k2_pos**2
    S_grav = (
        (k2_pos / 2) * Om4 * R_avg
        - (rho_b + V_grav) * Om4
        + sig_f(rho_b / mu4) * Phi1
        + sigh_f(k2_pos / Mpl2) * Phi2
    )
    Om4_g = sp.solve(sub_sigp(sp.diff(S_grav, rho_b)), Om4)[0]
    R_avg_g = sp.simplify(sp.solve(sub_sigp(sp.diff(S_grav, k2_pos)).subs(Om4, Om4_g), R_avg)[0])
    # Vacuum Einstein trace average gives rho_eff = rho_b + V_grav = (1/4)*k2_pos*R_avg_g
    rho_eff_grav = sp.expand(sp.Rational(1, 4) * k2_pos * R_avg_g)
    expected_grav = (
        -(mu4 / 2) * (k2_pos * sp2 / (Mpl2 * sp1)) * (Phi2 / Phi1)
        - sp.Rational(1, 2) * a1 * M**6 / k2_pos
        - a2 * M**8 / k2_pos**2
    )
    assert sp.simplify(rho_eff_grav - expected_grav) == 0
    assert sp.diff(rho_eff_grav, a0) == 0  # a0*M^4 cancels
    assert sp.simplify(sp.diff(rho_eff_grav, a1) + M**6 / (2 * k2_pos)) == 0
    assert sp.simplify(sp.diff(rho_eff_grav, a2) + M**8 / k2_pos**2) == 0
    print(f"  [PASS] 1606.04958 Eq. (7) (direct variation): rho_eff = {rho_eff_grav} (a0 cancels; a1, a2 leak)")

    # 1c. Exact S^4 geometry and flux-consistency identity for 1505.01492:
    # On round S^4 of radius ell: R = 12/ell^2, Vol(S^4) = 8*pi^2*ell^4/3, Lam_eff = 3/ell^2
    Lam_eff = 3 / ell**2
    R_s4 = 4 * Lam_eff
    Vol_s4 = sp.Rational(8, 3) * sp.pi**2 * ell**4
    assert sp.simplify(Vol_s4 - 24 * sp.pi**2 / Lam_eff**2) == 0
    assert sp.simplify(Vol_s4 * R_s4**2 - 384 * sp.pi**2) == 0

    Phi1_s4 = sp.simplify((mu4 / sp1) * Vol_s4)
    Phi2_s4 = sp.simplify(-(Mpl2 / (2 * sp2)) * Vol_s4 * R_s4)
    # Check exact dimensionless S^4 consistency identity (independent of ell and k2_ren!):
    s4_ratio = sp.simplify((sp2**2 / sp1) * (Phi2_s4**2 / Phi1_s4))
    s4_expected = 96 * sp.pi**2 * Mpl2**2 / mu4
    assert sp.simplify(s4_ratio - s4_expected) == 0
    assert sp.diff(s4_ratio, ell) == 0 and sp.diff(s4_ratio, k2_ren) == 0
    print(f"  [PASS] Exact S^4 consistency identity: (sigma_hat'^2/sigma')*(Phi2^2/Phi1) = {s4_ratio}")

    # 1d. Gauss-Bonnet graviton-loop sequestering (1606.04958 Eqs. (8), (10), (12)–(13)) on S^4:
    # On maximally symmetric 4D dS/S^4: R_{abcd} = (1/ell^2)(g_{ac}g_{bd} - g_{ad}g_{bc})
    # Compute R_GB = R_{abcd}^2 - 4 R_{ab}^2 + R^2 explicitly in orthonormal frame
    g_diag = [1, 1, 1, 1]
    R_riem = np.zeros((4, 4, 4, 4), dtype=object)
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    R_riem[a, b, c, d] = (
                        (1 if a == c else 0) * (1 if b == d else 0)
                        - (1 if a == d else 0) * (1 if b == c else 0)
                    ) / ell**2
    Kretschmann = sum(
        R_riem[a, b, c, d]**2
        for a in range(4) for b in range(4) for c in range(4) for d in range(4)
    )
    Ric = [[sum(R_riem[c, a, c, b] for c in range(4)) for b in range(4)] for a in range(4)]
    Ric2 = sum(Ric[a][b]**2 for a in range(4) for b in range(4))
    R_scal = sum(Ric[a][a] for a in range(4))
    R_GB = sp.simplify(Kretschmann - 4 * Ric2 + R_scal**2)
    assert sp.simplify(R_GB - 24 / ell**4) == 0
    assert sp.simplify(R_GB - R_scal**2 / 6) == 0
    int_RGB_s4 = sp.simplify(Vol_s4 * R_GB)
    assert sp.simplify(int_RGB_s4 - 64 * sp.pi**2) == 0  # 32*pi^2 * chi(S^4), chi(S^4)=2

    theta, rgb_avg, residual_sq = sp.symbols("theta R_GB_avg residual_sq", real=True)
    S_gb = (
        Om4 * (Mpl2 * R_avg / 2 + theta * rgb_avg - rho_b - Vvac)
        + sig_f(rho_b / mu4) * Phi1
        + sigh_f(theta) * Phi2
    )
    vol_gb = sp.solve(sub_sigp(sp.diff(S_gb, rho_b)), Om4)[0]
    rgb_gb = sp.solve(sp.diff(S_gb, theta).subs(Om4, vol_gb), rgb_avg)[0]
    rgb_gb = rgb_gb.subs(sp.diff(sigh_f(theta), theta), sp2)
    rgb_from_trace = (R_GB / R_scal**2) * 16 * residual_sq / Mpl2**2
    Delta_Lam_GB_sq = sp.solve(rgb_gb - rgb_from_trace, residual_sq)[0]
    assert sp.simplify(Delta_Lam_GB_sq + 3 * Mpl2**2 * mu4 * sp2 * Phi2 / (8 * sp1 * Phi1)) == 0
    V = sp.Symbol("V")
    theta_f = sp.Function("theta")(V)
    topological_eq = sp.diff(sigh_f(theta_f), theta_f) * Phi2 + int_RGB_s4
    assert sp.solve(sp.diff(topological_eq, V), sp.diff(theta_f, V)) == [0]
    # On S^4, Phi2 * sp2 = -int R_GB = -64*pi^2 => Delta_Lam_GB^2 = 24*pi^2*Mpl2^2*mu4/(sp1*Phi1)
    Delta_Lam_GB_sq_s4 = sp.simplify(Delta_Lam_GB_sq.subs(Phi2, -int_RGB_s4 / sp2))
    assert sp.simplify(Delta_Lam_GB_sq_s4 - 24 * sp.pi**2 * Mpl2**2 * mu4 / (sp1 * Phi1)) == 0
    print(f"  [PASS] 1606.04958 GB on S^4: R_GB = {R_GB}, int R_GB = {int_RGB_s4} = 32*pi^2*chi(S^4)")
    print(f"         Delta_Lambda_GB^2(S^4) = {Delta_Lam_GB_sq_s4}\n")

    return {
        "Delta_Lambda_1505": str(Delta_Lam),
        "graviton_loop_leakage_1606": str(rho_eff_grav),
        "S4_consistency_rhs": str(s4_expected),
        "R_GB_S4": str(R_GB),
        "int_R_GB_S4": str(int_RGB_s4),
        "Delta_Lambda_GB_sq_S4": str(Delta_Lam_GB_sq_s4),
    }


def section2_sharp_conditions():
    """Check inverse derivatives and the positive-curvature flux constraints."""
    print("\n§2. SHARP CONJUGATE CONDITIONS IN THE FORMAL S^4 PROXY")
    x, mu4, q, mpl2, k2, ell = sp.symbols("x mu4 q M_Pl2 K ell", positive=True)
    sigma = sp.Function("sigma")(x)
    sigma_p = sp.diff(sigma, x)
    v1_p = mu4 / sigma_p
    v1_pp = sp.simplify(sp.diff(v1_p, x) / sigma_p)
    assert sp.simplify(v1_pp + mu4 * sp.diff(sigma, x, 2) / sigma_p**3) == 0

    n, m = sp.symbols("n m", integer=True)
    assert sp.simplify(sp.exp(sp.I * n * q * m * (2 * sp.pi / q))) == 1

    sigma_1, sigma_2 = sp.symbols("sigma_p sigma_hat_p", positive=True)
    phi_1, phi_2 = sp.symbols("Phi_1 Phi_2", real=True)
    rho_eff = sp.Symbol("rho_eff", positive=True)
    volume = 8 * sp.pi**2 * ell**4 / 3
    curvature = 12 / ell**2
    fluxes = sp.solve(
        [volume - sigma_1 * phi_1 / mu4, volume * curvature + 2 * sigma_2 * phi_2 / mpl2],
        [phi_1, phi_2],
    )
    flux_1 = sp.simplify(fluxes[phi_1].subs(ell, sp.sqrt(3 * k2 / rho_eff)))
    flux_2 = sp.simplify(fluxes[phi_2].subs(ell, sp.sqrt(3 * k2 / rho_eff)))
    assert sp.simplify(flux_1 - 24 * sp.pi**2 * mu4 * k2**2 / (sigma_1 * rho_eff**2)) == 0
    assert sp.simplify(flux_2 + 48 * sp.pi**2 * mpl2 * k2 / (sigma_2 * rho_eff)) == 0
    # A prescribed first flux determines at most one positive rho_eff per momentum pair.
    positive_flux = sp.Symbol("positive_flux", positive=True)
    assert len(sp.solve(flux_1 - positive_flux, rho_eff)) == 1
    assert sp.simplify(sp.diff(flux_1, rho_eff)).is_negative
    print("  [PASS] Eq. (2.5) from Eq. (1.3). First flux injective on the positive branch.")

    # Illustrate incompatibility at one V; the countable union is an analytic argument.
    charge = mp.mpf("0.5")
    x_n, y_n = mp.atanh(-charge), mp.atanh(charge)
    substitutions = {mu4: 1, mpl2: 1, k2: y_n, sigma_1: mp.sech(x_n)**2,
                     sigma_2: mp.sech(y_n)**2, rho_eff: mp.mpf("0.123456789")}
    m_1 = float(flux_1.evalf(subs=substitutions)) * float(charge / (2 * mp.pi))
    m_2 = float(flux_2.evalf(subs=substitutions)) * float(charge / (2 * mp.pi))
    assert abs(m_1 - round(m_1)) > 1e-3 and abs(m_2 - round(m_2)) > 1e-3
    print(f"  [PASS] Illustration at one vacuum energy: m1={m_1:.6f}, m2={m_2:.6f}.")
    return {
        "V1_prime": str(v1_p),
        "V1_double_prime": str(v1_pp),
        "required_fluxes_formal_S4": [str(flux_1), str(flux_2)],
        "illustrative_flux_over_period": [m_1, m_2],
    }


def check_free_momentum_response():
    """Select sectors by the trace/flux mismatch in Eq. (1.4), following G2R C5."""
    def sigma(x):
        return x + mp.tanh(x) / 2

    def sigma_prime(x):
        return 1 + mp.sech(x)**2 / 2

    def inverse_sigma(p):
        return mp.findroot(lambda x: sigma(x) - p, p)

    q = mp.mpf("1e-3")
    origin = 3 * q / 10
    # mu^4 = M_Pl^2 = K_ren = sigma_hat' = 1, tau_bar = 0.
    phi_2_over_phi_1 = -mp.mpf("0.002")
    c = -phi_2_over_phi_1 / 2

    def flux_mismatch(x, v):
        trace_residual = x + v
        flux_residual = c / sigma_prime(x)
        return abs(trace_residual - flux_residual) * sigma_prime(x)

    ns = range(-4000, 4001)
    momenta = [origin + n * q for n in ns]
    used_sectors = set()
    worst_error, largest_step, nearest_max_fraction = mp.mpf(0), mp.mpf(0), mp.mpf(0)
    for i in range(-30, 31):
        v = mp.mpf(i) / 10
        # Since sigma' >= 1, sites with z > c + 2*q have mismatch > 2*q.
        # The upper neighbour of the continuum root has mismatch < 2*q:
        # its separation in x is <= q and the secant of z*sigma' is < 2 there.
        positive_start = bisect_right(momenta, sigma(-v))
        candidate_end = bisect_right(momenta, sigma(c + 2*q - v))
        candidates = [(ns[k], inverse_sigma(momenta[k])) for k in range(positive_start, candidate_end)]
        n, x_lattice = min(candidates, key=lambda pair: flux_mismatch(pair[1], v))
        assert flux_mismatch(x_lattice, v) < 2*q

        x_cont = mp.findroot(lambda x: x + v - c / sigma_prime(x), -v)
        assert flux_mismatch(x_cont, v) < mp.mpf("1e-54")
        j = bisect_left(momenta, sigma(x_cont))
        assert 0 < j < len(momenta)
        nearby = [(ns[k], inverse_sigma(momenta[k])) for k in (j - 1, j)]
        lower, upper = nearby[0][1], nearby[1][1]
        assert lower <= x_cont <= upper
        step = upper - lower
        nearest_max_fraction = max(nearest_max_fraction, min(x_cont - lower, upper - x_cont) / step)
        assert n in (nearby[0][0], nearby[1][0])
        error = abs((x_lattice + v) - (x_cont + v))
        assert x_lattice + v > 0 and error <= step
        assert mp.almosteq(sigma(x_lattice), origin + n * q)
        used_sectors.add(n)
        worst_error = max(worst_error, error)
        largest_step = max(largest_step, step)

    assert len(used_sectors) == 61
    assert nearest_max_fraction <= mp.mpf("0.5")
    assert worst_error < largest_step < mp.mpf("0.00101")
    print(f"  [PASS] C5 free-sector toy: {len(used_sectors)} sectors, worst residual error "
          f"{mp.nstr(worst_error, 6)}, largest bracketing step {mp.nstr(largest_step, 6)}.")
    return {
        "sampled_v_range": [-3, 3],
        "sectors_used": len(used_sectors),
        "maximum_residual_error": float(worst_error),
        "maximum_local_step": float(largest_step),
        "maximum_nearest_endpoint_fraction": float(nearest_max_fraction),
    }


def section3_lattice_and_wgc():
    """Compute inverse spectra, local normalisation, and conditional WGC arithmetic."""
    print("\n§3. LATTICE RESOLUTION AND CONDITIONAL WGC STEP")
    response = check_free_momentum_response()
    x = sp.Symbol("x", real=True)
    a, alpha, mu4, q, p = sp.symbols("a alpha mu4 q p", positive=True)
    power = sp.Symbol("P", positive=True)
    families = {}
    examples = [
        ("power_law", a*x**power, (p/a)**(1/power), sp.sqrt(abs(x)/(power-1))),
        ("exp_increasing", a*sp.exp(alpha*x), sp.log(p/a)/alpha, 1/sp.sqrt(alpha)),
        ("exp_decreasing", a*sp.exp(-alpha*x), -sp.log(p/a)/alpha, 1/sp.sqrt(alpha)),
        ("sinh", a*sp.sinh(alpha*x), sp.asinh(p/a)/alpha, 1/sp.sqrt(alpha*abs(sp.tanh(alpha*x)))),
        ("tanh", a*sp.tanh(alpha*x), sp.atanh(p/a)/alpha, 1/sp.sqrt(2*alpha*abs(sp.tanh(alpha*x)))),
        ("arctan", a*sp.atan(alpha*x), sp.tan(p/a)/alpha,
         sp.sqrt((1+alpha**2*x**2)/(2*alpha**2*abs(x)))),
    ]
    x_pos = sp.Symbol("x_pos", positive=True)
    expected_convex = {
        "power_law": (False,), "exp_increasing": (False, False),
        "exp_decreasing": (True, True), "sinh": (True, False),
        "tanh": (False, True), "arctan": (False, True),
    }
    for name, sigma, inverse, expected_ratio in examples:
        args = {a: 2, alpha: 1, power: 3}
        first, second = sp.diff(sigma, x), sp.diff(sigma, x, 2)
        abs_ratio_sq = abs(first / second)
        ratio_difference = (abs_ratio_sq - expected_ratio**2).subs(x, x_pos)
        ratio_difference = sp.simplify(ratio_difference.subs(power, 3) if name == "power_law" else ratio_difference)
        assert ratio_difference == 0, name
        convex_points = (1,) if name == "power_law" else (-1, 1)
        curvature = -mu4 * second / first**3
        convex = tuple(bool(curvature.subs(args | {mu4: 1, x: point}) > 0) for point in convex_points)
        assert convex == expected_convex[name]
        if name == "power_law":
            negative_curvature = (-mu4 * sp.diff(a*x**3, x, 2) / sp.diff(a*x**3, x)**3).subs(x, -1)
            assert negative_curvature.is_positive
        p_at_x = sigma.subs(args | {x: sp.Rational(1, 4)})
        assert abs((inverse.subs(args).subs(p, p_at_x) - sp.Rational(1, 4)).evalf(40)) < 1e-35
        signed_slope = sp.diff(mu4 * inverse, p)
        assert abs((signed_slope.subs(args).subs(p, p_at_x) -
                    mu4 / first.subs(args | {x: sp.Rational(1, 4)})).subs(mu4, 1).evalf(40)) < 1e-35
        families[name] = {"inverse": str(inverse), "signed_slope": str(signed_slope),
                          "sqrt_abs_derivative_ratio": str(expected_ratio),
                          "convex_at_test_points": dict(zip(map(str, convex_points), convex))}

    assert sp.limit(examples[3][3].subs(x, x_pos), x_pos, sp.oo) == 1 / sp.sqrt(alpha)
    assert sp.limit(examples[4][3].subs(x, x_pos), x_pos, sp.oo) == 1 / sp.sqrt(2 * alpha)
    atan_ratio_sq = sp.simplify(examples[5][3].subs(x, x_pos)**2)
    critical = sp.solve(sp.diff(atan_ratio_sq, x_pos), x_pos)
    assert critical == [1 / alpha] and atan_ratio_sq.subs(x_pos, critical[0]) == 1 / alpha
    assert sp.diff(atan_ratio_sq, x_pos, 2).is_positive
    for bound, inverse in [(sp.Integer(1), sp.atanh(p)), (sp.pi/2, sp.tan(p))]:
        assert sp.limit(inverse, p, bound, dir="-") == sp.oo
        allowed = [n for n in range(-10, 11) if abs(n / 3) < float(bound)]
        assert max(allowed) < 10 and len(allowed) <= sp.floor(6 * bound) + 1
    origin = sp.Rational(1, 7)
    sample_charge = sp.Rational(2, 7)
    positive_levels = [origin + n * sample_charge for n in range(-5, 6) if origin + n * sample_charge > 0]
    assert min(positive_levels) == origin
    exp_inverse = examples[1][2]
    exp_step = sp.expand_log(exp_inverse.subs(p, p + q) - exp_inverse, force=True)
    assert sp.simplify(exp_step - sp.log(1 + q/p)/alpha) == 0
    assert sp.simplify(sp.limit(exp_step/q, q, 0) - sp.diff(exp_inverse, p)) == 0
    print("  [PASS] Inverse spectra, leading steps, curvature signs and bounded-family floors.")

    # Work on the convex branch. Orient lambda so the potential has a -b*lambda term.
    s1, minus_s2 = sp.symbols("sigma_p minus_sigma_pp", positive=True)
    p_shift, lam, q_phys, mpl, tension, gamma, muv = sp.symbols(
        "delta_p lambda Q_phys M_Pl tension gamma_wgc M_UV", positive=True
    )
    inverse_slope = mu4 / s1
    inverse_curvature = mu4 * minus_s2 / s1**3
    z_eff = sp.simplify(1 / inverse_curvature)
    taylor = inverse_slope * p_shift + inverse_curvature * p_shift**2 / 2
    normalised = sp.expand(taylor.subs(p_shift, -2 * sp.sqrt(z_eff) * lam))
    b = -normalised.coeff(lam)
    assert normalised.coeff(lam, 2) == 2
    assert sp.simplify(abs(normalised.subs(lam, -q_phys/2)) - (b*q_phys/2 + q_phys**2/2)) == 0
    leading_step = b * q_phys / 2
    assert sp.simplify(leading_step.subs(q_phys, q / sp.sqrt(z_eff)) - inverse_slope * q) == 0
    assert sp.simplify(leading_step / q_phys - sp.sqrt(mu4 * s1 / minus_s2)) == 0

    # KW v3 Eq. (26), evaluated at the expansion point lambda=0 with c1*M_UV^2=b.
    c1 = sp.Symbol("c_1", positive=True)
    kw_source = 2 * mpl**2 * muv**2 * q_phys * (c1 - 4 * lam / muv**2) / (3 * tension**2)
    q_kw = sp.simplify(kw_source.subs({lam: 0, c1: b / muv**2, tension: mpl * q_phys / gamma}))
    assert sp.simplify(q_kw - 4 * gamma**2 * sp.sqrt(mu4*s1/minus_s2) / (3*q_phys)) == 0

    # Solve the equality limits of KW v3 Eqs. (40), (15), then evaluate the
    # exact forward step of a convex exponential inverse at the benchmark charge.
    g_newton = 1 / (8 * sp.pi * mpl**2)
    charges = {
        "Eq40": sp.solve(q_phys * mpl - muv**3, q_phys)[0],
        "Eq15": sp.solve(muv**3 - q_phys / sp.sqrt(g_newton), q_phys)[0],
    }
    assert sp.simplify(charges["Eq40"] / charges["Eq15"] - sp.sqrt(8 * sp.pi)) == 0
    test_inverse = -mu4 * sp.log(p)
    curvature_at_one = sp.diff(test_inverse, p, 2).subs(p, 1)
    assert sp.diff(test_inverse, p, 3).subs(p, 1) != 0
    leading_at_one = leading_step.subs({s1: 1, minus_s2: 1})
    benchmarks = {}
    for label, cutoff in (("1_GeV", mp.mpf(1)), ("1_TeV", mp.mpf(1000)),
                          ("1e10_GeV", mp.mpf("1e10")), ("M_Pl", MPL_GEV)):
        row = {}
        for equation, charge in charges.items():
            q_star = sp.lambdify((muv, mpl), charge, "mpmath")(cutoff, MPL_GEV)
            drho = sp.lambdify((mu4, q_phys), leading_at_one, "mpmath")(cutoff**4, q_star)
            bare_step = q_star / mp.sqrt(sp.lambdify(mu4, curvature_at_one, "mpmath")(cutoff**4))
            exact_step = cutoff**4 * mp.log1p(bare_step)
            relative_error = abs(exact_step / drho - 1)
            assert 0 < relative_error < bare_step
            if label == "M_Pl":
                assert relative_error > mp.mpf("0.08")  # formal extrapolation
            else:
                assert relative_error < mp.mpf("1e-8")
            row[equation] = {
                "leading_step_GeV4": float(drho),
                "log10_gap_over_rho_obs": float(mp.log10(drho / RHO_OBS_GEV4)),
                "relative_error_vs_exact_convex_exponential_step": float(relative_error),
            }
        benchmarks[label] = row
        suffix = " (formal extrapolation)" if label == "M_Pl" else ""
        print(f"  [PASS] Conditional KW v3, {label}: log10(step/rho_obs) = "
              f"{row['Eq40']['log10_gap_over_rho_obs']:.2f} (Eq. 40), "
              f"{row['Eq15']['log10_gap_over_rho_obs']:.2f} (Eq. 15){suffix}.")
    return {"free_momentum_toy": response, "families": families,
            "Z_eff_convex": str(z_eff), "q_KW_formula": str(q_kw), "wgc_benchmarks": benchmarks}


def check_c3_counterexample():
    """Bound every root while showing that the projection onto v folds."""
    x = sp.Symbol("x", real=True)
    sigma_prime = 1 + sp.sin(100 * x) / 2
    slope_range = sp.calculus.util.function_range(sigma_prime, x, sp.S.Reals)
    minimum, maximum = slope_range.start, slope_range.end
    assert (minimum, maximum) == (sp.Rational(1, 2), sp.Rational(3, 2))
    c = sp.Rational(1, 10)
    v_of_x = c / sigma_prime - x
    derivative = sp.diff(v_of_x, x)
    dv_at_zero = derivative.subs(x, 0)
    dv_at_pi = derivative.subs(x, sp.pi / 100)
    assert dv_at_zero < 0 < dv_at_pi
    root_lower = mp.mpf(str(c / maximum))
    root_upper = mp.mpf(str(c / minimum))
    numeric_v = sp.lambdify(x, v_of_x, "mpmath")
    grid = [root_lower + (root_upper - root_lower) * i / 400 for i in range(401)]
    bracketed = [(left, right) for left, right in zip(grid, grid[1:])
                 if numeric_v(left) * numeric_v(right) < 0]
    roots = [mp.findroot(numeric_v, bracket, solver="bisect", tol=mp.mpf("1e-50"), maxsteps=200)
             for bracket in bracketed]
    assert len(roots) == 5
    for root, (left, right) in zip(roots, bracketed):
        assert root_lower <= left < root < right <= root_upper
        assert abs(numeric_v(root)) < mp.mpf("1e-48")
    # At x=pi/100, -sigma''/sigma'=50. This point alone violates the sufficient bound.
    uniqueness_lower_bound = (c / minimum * (-sp.diff(sigma_prime, x)/sigma_prime)).subs(x, sp.pi/100)
    assert uniqueness_lower_bound > 1
    print(f"  [PASS] C3: sigma' in [{minimum}, {maximum}], dv/dx changes sign, "
          f"{len(roots)} distinct bracketed roots at v=0.")
    return {"sigma_prime_range": [float(minimum), float(maximum)],
            "dv_dx_at_0_and_pi_over_100": [float(dv_at_zero), float(dv_at_pi)],
            "roots_at_v_0": [mp.nstr(root, 12) for root in roots],
            "uniqueness_factor_lower_bound": float(uniqueness_lower_bound)}


def check_finite_shift_ratios():
    """Solve both positive branches and compare the residual and derivative ratios."""
    results = {}
    c = mp.mpf("0.001")
    def first(x):
        return 1 + mp.sech(x)**2 / 2

    start_v, end_v = mp.mpf("-1"), mp.mpf("1")
    for exponent in (1, 2):
        def solve(v):
            z = mp.findroot(lambda z: z**exponent * first(z - v) - c, c**(1/mp.mpf(exponent)))
            assert abs(z**exponent * first(z - v) - c) < mp.mpf("1e-55")
            return z

        z_start, z_end = solve(start_v), solve(end_v)
        x_start, x_end = z_start - start_v, z_end - end_v
        predicted = (first(x_start) / first(x_end))**(1/mp.mpf(exponent))
        assert abs(z_end / z_start - predicted) < mp.mpf("1e-50")
        # On the regular branch x(v) decreases. Its image spans zero, the
        # maximum of sigma', and the minimum occurs at a largest-|x| endpoint.
        assert x_end < 0 < x_start
        slope_ratio = first(mp.mpf(0)) / min(first(x_start), first(x_end))
        z_at_x_zero = (c / first(mp.mpf(0)))**(1/mp.mpf(exponent))
        assert start_v < z_at_x_zero < end_v
        z_min = solve(z_at_x_zero)
        computed_amplification = max(z_start, z_end) / z_min
        assert abs(computed_amplification**exponent - slope_ratio) < mp.mpf("1e-50")
        results[f"exponent_{exponent}"] = {
            "finite_residual_ratio": float(z_end / z_start),
            "max_over_min_on_reachable_range": float(computed_amplification),
        }
    print("  [PASS] B1 and B3 finite shifts and amplification on the actual cutoff branch image.")
    return results


def check_s4_crossover():
    """Independently solve both flux equations at a fixed reference geometry."""
    results = {}
    with mp.workdps(170):
        lam0 = mp.mpf("1e-122")
        shift = mp.mpf("1e-130")
        for label, curvature_ratio in (("generic", mp.mpf(1)), ("near_linear", mp.mpf("1e-128"))):
            # sigma'=exp(x), sigma_hat'=exp(curvature_ratio*(K-1)).
            # In log-flux equations u=log(Lambda/Lambda0), K=kappa_ren^2, and mu^4=M_Pl^2=1.
            def solve(v):
                def flux_conditions(u, k):
                    return (2*u + k*lam0*mp.exp(u) - v, u + curvature_ratio*(k - 1))

                return mp.findroot(flux_conditions, (mp.mpf(0), mp.mpf(1)), tol=mp.mpf("1e-164"))

            u_plus, k_plus = solve(lam0 + shift)
            u_minus, k_minus = solve(lam0 - shift)
            du_dv = (u_plus - u_minus) / (2 * shift)
            dk_dv = (k_plus - k_minus) / (2 * shift)
            expected_du = 1 / (2 + lam0 * (1 - 1 / curvature_ratio))
            expected_dk = -expected_du / curvature_ratio
            assert abs(du_dv / expected_du - 1) < mp.mpf("1e-16")
            assert abs(dk_dv / expected_dk - 1) < mp.mpf("1e-16")
            if label == "generic":
                assert abs(dk_dv + mp.mpf("0.5")) < mp.mpf("1e-16")
            else:
                assert abs(lam0 * dk_dv - 1) < mp.mpf("3e-6")
            results[label] = {"sigma_hat_derivative_ratio": float(curvature_ratio),
                              "dlogLambda_dV": float(du_dv), "dK_dV": float(dk_dv),
                              "Lambda_times_dK_dV": float(lam0 * dk_dv)}
    print("  [PASS] Formal S^4 finite differences: dK/dV is order one for generic curvature "
          "and approaches 1/Lambda only deep in the near-linear regime.")
    return results


def section4_schemeB_radiative_stability_and_bifurcations():
    """Check fixed-flux derivatives, roots, stability bounds, and the formal S^4 response."""
    print("=" * 72)
    print("§4. SCHEME B (QUANTISED FLUXES): EXACT SHIFTS, FOLDS & STABILITY")
    print("=" * 72)

    # 4a. Symbolic implicit differentiation for Regime B1 (1505.01492 fixed k2_ren) and B3 (1606.04958 GB):
    V, mu4, C = sp.symbols("V_vac mu4 C", positive=True)
    tau_bar = sp.Symbol("tau_bar", real=True)
    DL = sp.Function("Delta_Lambda")(V)
    sig = sp.Function("sigma")
    x_arg = (DL + tau_bar - V) / mu4

    # Regime B1: DL * sigma'(x_arg) = C
    u_sym = sp.Symbol("u")
    sig_p_expr = sp.Subs(sp.diff(sig(u_sym), u_sym), u_sym, x_arg)
    eq_B1 = DL * sig_p_expr - C
    deq_B1 = sp.diff(eq_B1, V)
    dDL_dV_sol = sp.simplify(sp.solve(deq_B1, sp.diff(DL, V))[0])
    # Replace Subs derivatives with symbols sp1, sp2
    sp1, sp2, DL_s = sp.symbols("sigma_p sigma_pp Delta_Lambda", real=True)
    subs_map = {
        sp.Subs(sp.diff(sig(u_sym), u_sym), u_sym, x_arg): sp1,
        sp.Subs(sp.diff(sig(u_sym), u_sym, 2), u_sym, x_arg): sp2,
        DL: DL_s,
    }
    dDL_dV_clean = sp.simplify(dDL_dV_sol.subs(subs_map))
    eps_sig = (DL_s / mu4) * (sp2 / sp1)
    assert sp.simplify(dDL_dV_clean - eps_sig / (1 + eps_sig)) == 0
    print(f"  [PASS] Regime B1 (1505.01492, fixed k2_ren): d(Delta_Lambda)/d(V_vac) = {dDL_dV_clean}")

    # Regime B3 (1606.04958 GB): DL^2 * sigma'(x_arg) = C_GB
    eq_B3 = DL**2 * sig_p_expr - C
    deq_B3 = sp.diff(eq_B3, V)
    dDL_dV_GB = sp.simplify(sp.solve(deq_B3, sp.diff(DL, V))[0].subs(subs_map))
    assert sp.simplify(dDL_dV_GB - (eps_sig / 2) / (1 + eps_sig / 2)) == 0
    print(f"  [PASS] Regime B3 (1606.04958 GB):           d(Delta_Lambda)/d(V_vac) = {dDL_dV_GB}")

    # 4b. High-precision (60-digit) exact finite-shift verification at realistic hierarchy c = 10^-122!
    c3 = check_c3_counterexample()
    finite_ratios = check_finite_shift_ratios()
    c_val = mp.mpf("1e-122")  # Illustrative hierarchy c = C / mu^4.
    schemeB_num = {}

    # (i) Exponential: sigma(x) = exp(x) => z * exp(z - v) = c => z = W(c * exp(v))
    # Exact check that z * exp(z - v) - c == 0 for v = 1, 100, 280, 300, -10
    exp_results = {}
    for v_num in [-10, 0, 1, 100, 280, 300]:
        v_mp = mp.mpf(v_num)
        z_exact = mp.lambertw(c_val * mp.exp(v_mp))
        res = abs(z_exact * mp.exp(z_exact - v_mp) - c_val)
        assert res < mp.mpf("1e-50") * c_val
        exp_results[f"v={v_num}"] = {
            "z": mp.nstr(z_exact, 10),
            "log10_z_over_c": float(mp.log10(z_exact / c_val)),
        }
    # Verify catastrophic blow-up at v = 300 (> ln(1/c) = 280.915):
    z_300 = mp.lambertw(c_val * mp.exp(mp.mpf(300)))
    assert z_300 > mp.mpf("10.0")  # jumped from 10^-122 to > 10!
    v_crit_exp = float(mp.log(1 / c_val))
    print(f"  [PASS] Scheme B exp(x) (c=1e-122): v=1 => z/c = {mp.nstr(mp.lambertw(c_val*mp.e)/c_val, 6)}; "
          f"v_crit = ln(1/c) = {v_crit_exp:.2f}; v=300 => z = {mp.nstr(z_300, 6)} (>123 dex explosion!)")
    schemeB_num["exp"] = {"v_crit": v_crit_exp, "points": exp_results}

    # (ii) Tanh: sigma(x) = tanh(x) => g(z) = z * sech^2(z - v) = c
    # Positive v blow-up AND negative v saddle-node bifurcation (fold catastrophe)!
    # At fold (v < 0): g'(z) = 0 => 2*z*tanh(z - v) = 1 AND z*sech^2(z - v) = c
    # Solve exact fold point (z_fold, v_fold):
    # Let w = z - v > 0: z = 1 / (2*tanh(w)) => sech^2(w) / (2*tanh(w)) = c => sinh(2w) = 1/c!
    # Check algebra: 2*tanh(w)*cosh^2(w) = 2*sinh(w)*cosh(w) = sinh(2w) = 1/c! EXACT!
    w_sym = sp.Symbol("w", positive=True)
    assert sp.simplify(2 * sp.tanh(w_sym) * sp.cosh(w_sym)**2 - sp.sinh(2 * w_sym)) == 0
    w_fold = mp.mpf("0.5") * mp.asinh(1 / c_val)
    z_fold_tanh = mp.mpf("0.5") / mp.tanh(w_fold)
    v_fold_tanh = z_fold_tanh - w_fold  # negative!
    # Verify exact fold equations g(z_fold) = c and g'(z_fold) = 0 (i.e. 1 + eps_sig = 0):
    g_fold = z_fold_tanh * mp.sech(z_fold_tanh - v_fold_tanh)**2
    gp_fold = mp.sech(z_fold_tanh - v_fold_tanh)**2 * (1 - 2 * z_fold_tanh * mp.tanh(z_fold_tanh - v_fold_tanh))
    assert abs(g_fold - c_val) < mp.mpf("1e-50") * c_val
    assert abs(gp_fold) < mp.mpf("1e-50") * c_val
    # Verify that for v = v_fold - 1, max_{z>0} g(z) < c (NO real solution exists!):
    v_past = v_fold_tanh - 1
    z_at_max = mp.findroot(lambda z: 2 * z * mp.tanh(z - v_past) - 1, mp.mpf("0.5"))
    assert z_at_max > 0 and abs(2 * z_at_max * mp.tanh(z_at_max - v_past) - 1) < mp.mpf("1e-50")
    max_g_past = z_at_max * mp.sech(z_at_max - v_past)**2
    assert max_g_past < c_val
    # Also solve exact small root at v = +1 and v = +200 (> (1/2)*ln(1/c) = 140.46):
    z_tanh_v1 = mp.findroot(lambda z: z * mp.sech(z - 1)**2 - c_val, c_val * mp.cosh(1)**2)
    z_tanh_v200 = mp.findroot(
        lambda z: z * mp.sech(z - 200)**2 - c_val,
        mp.mpf(200) - mp.mpf("0.5") * mp.log(4 * 200 / c_val),
    )
    assert abs(z_tanh_v1 * mp.sech(z_tanh_v1 - 1)**2 - c_val) < mp.mpf("1e-50") * c_val
    assert abs(z_tanh_v200 * mp.sech(z_tanh_v200 - 200)**2 - c_val) < mp.mpf("1e-50") * c_val
    assert z_tanh_v200 > mp.mpf("50")
    z_tanh_v10 = mp.findroot(lambda z: z * mp.sech(z - 10)**2 - c_val, c_val * mp.cosh(10)**2)
    assert abs(z_tanh_v10 * mp.sech(z_tanh_v10 - 10)**2 / c_val - 1) < mp.mpf("1e-50")
    assert abs(z_tanh_v10 / (c_val * mp.cosh(10)**2) - 1) < mp.mpf("1e-50")
    print(f"  [PASS] Scheme B tanh(x) (c=1e-122): v=1 => z/c = {mp.nstr(z_tanh_v1/c_val, 6)}; "
          f"v=200 => z = {mp.nstr(z_tanh_v200, 6)}; exact fold at v_fold = {mp.nstr(v_fold_tanh, 8)} (no real root for v < v_fold!)")
    schemeB_num["tanh"] = {
        "v_fold_exact": float(v_fold_tanh),
        "z_fold_exact": float(z_fold_tanh),
        "z_over_c_v1": float(z_tanh_v1 / c_val),
        "z_at_v200": float(z_tanh_v200),
        "log10_amplification_at_v10": float(mp.log10(z_tanh_v10 / c_val)),
    }

    # (iii) Arctan: sigma(x) = atan(x) => z / (1 + (z - v)^2) = c
    # Exact quadratic: c*z^2 - (2*c*v + 1)*z + c*(1 + v^2) = 0
    z_s, v_s, c_s = sp.symbols("z v c", real=True)
    quad_atan = sp.expand(c_s * (1 + (z_s - v_s)**2) - z_s)
    roots_atan = sp.solve(quad_atan, z_s)
    assert all(sp.simplify(quad_atan.subs(z_s, root)) == 0 for root in roots_atan)
    disc_atan = sp.factor(sp.discriminant(quad_atan, z_s))
    assert sp.simplify(disc_atan - (1 + 4 * c_s * v_s - 4 * c_s**2)) == 0
    v_fold_atan_sym = sp.solve(disc_atan, v_s)[0]
    assert sp.simplify(v_fold_atan_sym - (c_s - 1 / (4 * c_s))) == 0
    # Numerical check at c = 1e-122, v = 10^60 (formal large-shift example):
    v_big = mp.mpf("1e60")
    disc_big = 1 + 4 * c_val * v_big - 4 * c_val**2
    # Use stable rationalized form for z_- = 2*c*(1+v^2) / (1 + 2*c*v + sqrt(disc)):
    z_atan_big = 2 * c_val * (1 + v_big**2) / (1 + 2 * c_val * v_big + mp.sqrt(disc_big))
    assert abs(z_atan_big / (1 + (z_atan_big - v_big)**2) - c_val) < mp.mpf("1e-50") * c_val
    assert abs(z_atan_big - mp.mpf("1e-2")) / mp.mpf("1e-2") < mp.mpf("1e-50")  # amplified by 10^120!
    print(f"  [PASS] Scheme B atan(x) (c=1e-122): exact disc = {disc_atan}, v_fold = c - 1/(4c); "
          f"at v=1e60 => z = {mp.nstr(z_atan_big, 6)} (120 dex amplification!)")
    schemeB_num["arctan"] = {
        "discriminant": str(disc_atan),
        "v_fold_formula": str(v_fold_atan_sym),
        "z_at_v1e60": float(z_atan_big),
        "log10_amplification_v1e60": float(mp.log10(z_atan_big / c_val)),
    }

    # (iv) Power law: sigma(x) = x^3 => 3 * z * (z - v)^2 = c
    # At v = 1: z ~ c/3 = 3.33e-123; at v = 0 (critical point sigma'(0)=0): z = (c/3)^(1/3) = approximately 1.494e-41
    z_pow_v1 = mp.findroot(lambda z: 3 * z * (z - 1)**2 - c_val, c_val / 3)
    z_pow_v0 = (c_val / 3)**(mp.mpf(1) / 3)
    assert abs(3 * z_pow_v1 * (z_pow_v1 - 1)**2 - c_val) < mp.mpf("1e-50") * c_val
    assert abs(3 * z_pow_v0**3 - c_val) < mp.mpf("1e-50") * c_val
    spike_dex = float(mp.log10(z_pow_v0 / z_pow_v1))
    assert spike_dex > 81.0
    print(f"  [PASS] Scheme B x^3 (c=1e-122): v=1 => z = {mp.nstr(z_pow_v1, 5)}; "
          f"v=0 critical spike => z = {mp.nstr(z_pow_v0, 5)} (+{spike_dex:.2f} dex spike!)")
    schemeB_num["power_law_p3"] = {
        "z_v1": mp.nstr(z_pow_v1, 10),
        "z_v0_spike": mp.nstr(z_pow_v0, 10),
        "spike_dex": round(spike_dex, 3),
    }

    # (v) An example satisfying the sufficient global uniqueness condition: sigma(x) = c0*x + eps*tanh(x), 0 < eps < c0
    # Here sigma'(x) = c0 + eps*sech^2(x) in [c0, c0 + eps] for ALL x in R!
    c0_s, eps_s, x_s = sp.symbols("c_0 epsilon x", positive=True)
    sig_glob = c0_s * x_s + eps_s * sp.tanh(x_s)
    sp_glob = sp.simplify(sp.diff(sig_glob, x_s))
    spp_glob = sp.simplify(sp.diff(sig_glob, x_s, 2))
    assert sp.limit(sp_glob, x_s, sp.oo) == c0_s
    assert sp_glob.subs(x_s, 0) == c0_s + eps_s
    # Exact supremum of |sigma''/sigma'| for c0=1, eps=0.5:
    # Let t = tanh(x) in (-1, 1): |sigma''/sigma'| = 2*eps*|t|*(1-t^2) / (c0 + eps*(1-t^2))
    t_s = sp.Symbol("t", positive=True)
    f_t = 2 * sp.Rational(1, 2) * t_s * (1 - t_s**2) / (1 + sp.Rational(1, 2) * (1 - t_s**2))
    # Critical point in (0, 1):
    crit_t = [r for r in sp.solve(sp.diff(f_t, t_s), t_s) if r.is_real and 0 < r < 1]
    assert len(crit_t) == 1
    assert f_t.subs(t_s, 0) == f_t.subs(t_s, 1) == 0
    logderiv_max = f_t.subs(t_s, crit_t[0])
    assert logderiv_max > 0
    sup_logderiv = mp.mpf(str(logderiv_max.evalf(65)))
    m1 = mp.mpf(str(sp.limit(sp_glob.subs({c0_s: 1, eps_s: sp.Rational(1, 2)}), x_s, sp.oo)))
    m2 = mp.mpf(str(sp_glob.subs({c0_s: 1, eps_s: sp.Rational(1, 2), x_s: 0})))
    uniqueness_factor = mp.mpf("0.1") / m1 * sup_logderiv
    assert 0 < uniqueness_factor < 1
    assert c_val / m1 * sup_logderiv < uniqueness_factor
    print(f"  [PASS] Global uniqueness test for x+0.5*tanh(x): (c/m1)*sup(-sigma''/sigma') "
          f"= {mp.nstr(uniqueness_factor, 7)} < 1 at c=0.1.")
    # Check exact numerical solution across V_vac / mu^4 from -10^100 to +10^100!
    c0_v, eps_v = mp.mpf("1.0"), mp.mpf("0.5")
    z_ref = mp.findroot(lambda z: z * (c0_v + eps_v * mp.sech(z)**2) - c_val, c_val / (c0_v + eps_v))
    max_ratio_seen = mp.mpf("1.0")
    min_ratio_seen = mp.mpf("10.0")
    for v_test in [mp.mpf("-1e100"), mp.mpf("-1e60"), mp.mpf("-10"), mp.mpf("0"), mp.mpf("1"), mp.mpf("1e60"), mp.mpf("1e100")]:
        z_t = mp.findroot(
            lambda z: z * (c0_v + eps_v * mp.sech(z - v_test)**2) - c_val,
            c_val / (c0_v + eps_v * mp.sech(-v_test)**2),
        )
        assert abs(z_t * (c0_v + eps_v * mp.sech(z_t - v_test)**2) - c_val) < mp.mpf("1e-50") * c_val
        assert c_val / m2 - c_val * mp.eps <= z_t <= c_val / m1 + c_val * mp.eps
        r_t = z_t / z_ref
        max_ratio_seen = max(max_ratio_seen, r_t)
        min_ratio_seen = min(min_ratio_seen, r_t)
        assert mp.mpf("1.0") / (1 + eps_v / c0_v) - mp.mpf("1e-30") <= r_t <= (1 + eps_v / c0_v) + mp.mpf("1e-30")
    print(f"  [PASS] Global-stability class sigma(x)=x+0.5*tanh(x): sup|sigma''/sigma'| = {mp.nstr(sup_logderiv, 7)};")
    print(f"         across v in [-1e100, +1e100], z(v)/z(0) in [{mp.nstr(min_ratio_seen, 6)}, {mp.nstr(max_ratio_seen, 6)}] subset [1/1.5, 1.5]")
    # Check collision with 1604.04000 Eq. (34) (sigma'/sigma > 0 globally) vs finite-interval compatibility:
    # For sigma(x) = c0*x + eps*tanh(x) + d0 with c0=1, eps=0.5, d0=10: sigma(x) < 0 at x = -20 < -d0/c0
    d0_val = mp.mpf("10.0")
    x_neg_test = -d0_val / c0_v - mp.mpf("5.0")
    sig_at_neg = c0_v * x_neg_test + eps_v * mp.tanh(x_neg_test) + d0_val
    sp_at_neg = c0_v + eps_v * mp.sech(x_neg_test)**2
    assert sig_at_neg < 0 and sp_at_neg > 0 and (sp_at_neg / sig_at_neg) < 0
    # On finite interval [-5, 5], d0 = 10 gives sigma(x) > 0 and sigma'/sigma > 0 everywhere on [-5, 5]:
    assert (c0_v * (-5) + eps_v * mp.tanh(-5) + d0_val) > 0
    print("  [PASS] 1604.04000 Eq. (34) collision verified: global sigma'>=m1>0 forces sigma'/sigma < 0 for x < -sigma(0)/m1 (finite interval OK with offset)")

    schemeB_num["global_stable_class"] = {
        "sup_abs_logderiv_eps05": float(sup_logderiv),
        "uniqueness_factor_at_c_0_1": float(uniqueness_factor),
        "min_ratio_across_1e100": float(min_ratio_seen),
        "max_ratio_across_1e100": float(max_ratio_seen),
        "analytic_bound_M": float(m2 / m1),
    }

    # 4c. Regime B2: Coupled S^4 equations (I) & (II) at fixed (Phi_1, Phi_2):
    #   (I)  Lam_eff^2 * sigma'(x) = A1,   x = (k2_ren * Lam_eff - V_vac)/mu4
    #   (II) Lam_eff * sigma_hat'(y) = A2, y = (k2_ren - dk2)/Mpl2
    Lam_f = sp.Function("Lam_eff")(V)
    K_f = sp.Function("K_ren")(V)
    A1, A2, Mpl2, dk2_s = sp.symbols("A_1 A_2 M_Pl2 dk2", positive=True)
    sig_h = sp.Function("sigma_hat")
    x_s4 = (K_f * Lam_f - V) / mu4
    y_s4 = (K_f - dk2_s) / Mpl2
    sp1_s4 = sp.Subs(sp.diff(sig(u_sym), u_sym), u_sym, x_s4)
    sp2_s4 = sp.Subs(sp.diff(sig_h(u_sym), u_sym), u_sym, y_s4)
    eq1_s4 = sp.diff(Lam_f**2 * sp1_s4 - A1, V)
    eq2_s4 = sp.diff(Lam_f * sp2_s4 - A2, V)
    sol_s4 = sp.solve([eq1_s4, eq2_s4], [sp.diff(Lam_f, V), sp.diff(K_f, V)])

    L_s, K_s, sh1, sh2 = sp.symbols("Lam_eff K_ren sh_p sh_pp", real=True)
    def replace_s4_derivs(expr):
        out = expr
        for atom in list(out.atoms(sp.Subs)):
            s_str = str(atom.expr)
            if "sigma_hat" in s_str:
                out = out.subs(atom, sh2 if ", 2)" in s_str else sh1)
            elif "sigma" in s_str:
                out = out.subs(atom, sp2 if ", 2)" in s_str else sp1)
        return sp.simplify(out.subs({Lam_f: L_s, K_f: K_s}))
    dL_dV_s4 = replace_s4_derivs(sol_s4[sp.diff(Lam_f, V)])
    dK_dV_s4 = replace_s4_derivs(sol_s4[sp.diff(K_f, V)])

    # Check exact expressions and the linear-sigma_hat limit (sh2 -> 0):
    dL_over_L = sp.simplify(dL_dV_s4 / L_s)
    denom_expected = 2 + (K_s * L_s / mu4) * (sp2 / sp1) * (1 - (Mpl2 / K_s) * (sh1 / sh2))
    assert sp.simplify(dL_over_L - (sp2 / (sp1 * mu4)) / denom_expected) == 0
    assert sp.simplify(dK_dV_s4 - (-Mpl2 * (sh1 / sh2) * dL_over_L)) == 0

    lim_dK_linear_sh = sp.limit(dK_dV_s4, sh2, 0)
    lim_dL_linear_sh = sp.limit(dL_dV_s4, sh2, 0)
    assert sp.simplify(lim_dK_linear_sh - 1 / L_s) == 0
    assert lim_dL_linear_sh == 0
    print("  [PASS] Formal S^4 coupled derivatives agree with Eq. (4.5).")
    print(f"         Linear sigma_hat limit (sh'' -> 0): d(K_ren)/dV -> {lim_dK_linear_sh} (formal near-linear limit)")

    crossover = check_s4_crossover()

    return {
        "regime_B1_dDL_dV": str(dDL_dV_clean),
        "regime_B3_GB_dDL_dV": str(dDL_dV_GB),
        "regime_B2_linear_sh_dK_dV": str(lim_dK_linear_sh),
        "finite_cutoff_ratios": finite_ratios,
        "C3_counterexample": c3,
        "formal_S4_crossover": crossover,
        "numeric_c_1e_122": schemeB_num,
    }


def section5_phase_space_holonomy_and_gb_symplectomorphism():
    """Verify exact closed-loop Killing holonomy for 1505.01492 and 1606.04958 (restating non-closure on the reduced chart)."""
    print("=" * 72)
    print("§5. PHASE-SPACE HOLONOMY (1505.01492 & 1606.04958, STOKES CHECK OF E-55 / T1 THM 5)")
    print("=" * 72)

    # 5a. 1505.01492 (KPSZ) Killing-form holonomy around rectangular (X, K) plaquette
    # Coordinates (s, X, eta, K), omega = dX ^ ds + dK ^ deta.
    # v_1 = (1/beta) d/ds, beta = sqrt(-X/(2K)), so alpha_1 = i_{v_1} omega = -(1/beta) dX = -sqrt(2K/(-X)) dX.
    # d(alpha_1) = -d/dK(sqrt(2K/(-X))) dK ^ dX = -(1/sqrt(-2KX)) dK ^ dX = +(1/sqrt(-2KX)) dX ^ dK.
    X, K = sp.symbols("X K", real=True)
    S1, S2, K1, K2 = sp.symbols("S_1 S_2 K_1 K_2", positive=True)
    # Use S = -X > 0: alpha_1 = +sqrt(2K/S) dS (since dX = -dS, -sqrt(2K/S)*(-dS) = +sqrt(2K/S) dS).
    S_var = sp.Symbol("S", positive=True)
    K_var = sp.Symbol("K_var", positive=True)
    alpha_S = sp.sqrt(2 * K_var / S_var)  # coefficient of dS in alpha_1 = alpha_S dS + 0 dK

    # Counterclockwise loop in (S, K) plane around D = [S1, S2] x [K1, K2] (S2 > S1, K2 > K1):
    # Leg 1: S: S1 -> S2 at K = K1
    # Leg 2: K: K1 -> K2 at S = S2 (0 contribution since dS = 0)
    # Leg 3: S: S2 -> S1 at K = K2
    # Leg 4: K: K2 -> K1 at S = S1 (0 contribution)
    line_int = sp.simplify(
        sp.integrate(alpha_S.subs(K_var, K1), (S_var, S1, S2))
        + sp.integrate(alpha_S.subs(K_var, K2), (S_var, S2, S1))
    )
    # Stokes' theorem on oriented (S, K) plane (dS ^ dK):
    # d(alpha_S dS) = (d alpha_S / dK) dK ^ dS = -(d alpha_S / dK) dS ^ dK
    curl_SK = sp.simplify(-sp.diff(alpha_S, K_var))
    area_int = sp.simplify(sp.integrate(sp.integrate(curl_SK, (S_var, S1, S2)), (K_var, K1, K2)))
    assert sp.simplify(line_int - area_int) == 0
    H_kpsz_expected = -2 * sp.sqrt(2) * (sp.sqrt(K2) - sp.sqrt(K1)) * (sp.sqrt(S2) - sp.sqrt(S1))
    assert sp.simplify(line_int - H_kpsz_expected) == 0
    # Check small-plaquette limit: dS = S2 - S1, dK = K2 - K1 => H ~ -(1/sqrt(2*K1*S1)) * dS * dK
    dS_s, dK_s = sp.symbols("dS dK", positive=True)
    H_small = sp.series(
        sp.series(line_int.subs({S2: S1 + dS_s, K2: K1 + dK_s}), dS_s, 0, 2).removeO(),
        dK_s, 0, 2,
    ).removeO()
    assert sp.simplify(H_small - (-dS_s * dK_s / sp.sqrt(2 * K1 * S1))) == 0
    print(f"  [PASS] 1505.01492 Killing holonomy (Stokes verified): H_KPSZ = {H_kpsz_expected}")
    print(f"         Small-plaquette leading term: {H_small}")

    # 5b. 1606.04958 (Gauss-Bonnet): derive Wald entropy from Riemann tensor contraction!
    # L = (Mpl2/2)*R + theta*(R_{abcd}^2 - 4 R_{ab}^2 + R^2)
    # On dS_4 in orthonormal frame (eta = diag(-1, 1, 1, 1)), R_{abcd} = (1/ell^2)(eta_{ac}eta_{bd} - eta_{ad}eta_{bc})
    # P^{abcd} = dL / dR_{abcd} = (Mpl2/4)(eta^{ac}eta^{bd}-eta^{ad}eta^{bc})
    #   + theta*[2 R^{abcd} - 2*(eta^{ac}R^{bd}-eta^{ad}R^{bc}-eta^{bc}R^{ad}+eta^{bd}R^{ac}) + R*(eta^{ac}eta^{bd}-eta^{ad}eta^{bc})]
    ell, Mpl2, theta, rho = sp.symbols("ell M_Pl2 theta rho_eff", positive=True)
    eta = [-1, 1, 1, 1]
    R_up = np.zeros((4, 4, 4, 4), dtype=object)
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    R_up[a, b, c, d] = (
                        (eta[a] if a == c else 0) * (eta[b] if b == d else 0)
                        - (eta[a] if a == d else 0) * (eta[b] if b == c else 0)
                    ) / ell**2
    Ric_up = [[(3 * eta[a] / ell**2 if a == b else 0) for b in range(4)] for a in range(4)]
    R_sc = 12 / ell**2

    # Binormal to bifurcation S^2 in (0, 1) plane: eps_{01} = 1, eps_{10} = -1 (eps_{ab} eps^{ab} = -2)
    eps_bi = np.zeros((4, 4), dtype=object)
    eps_bi[0, 1] = 1
    eps_bi[1, 0] = -1
    norm_eps = sum(eta[a] * eta[b] * eps_bi[a, b]**2 for a in range(4) for b in range(4))
    assert norm_eps == -2

    P_contr = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    if eps_bi[a, b] == 0 or eps_bi[c, d] == 0:
                        continue
                    gac = eta[a] if a == c else 0
                    gbd = eta[b] if b == d else 0
                    gad = eta[a] if a == d else 0
                    gbc = eta[b] if b == c else 0
                    P_eh = (Mpl2 / 4) * (gac * gbd - gad * gbc)
                    P_gb = theta * (
                        2 * R_up[a, b, c, d]
                        - 2 * (gac * Ric_up[b][d] - gad * Ric_up[b][c] - gbc * Ric_up[a][d] + gbd * Ric_up[a][c])
                        + R_sc * (gac * gbd - gad * gbc)
                    )
                    P_contr += (P_eh + P_gb) * eps_bi[a, b] * eps_bi[c, d]
    A_hor = 4 * sp.pi * ell**2
    S_wald_GB = sp.simplify(-2 * sp.pi * P_contr * A_hor)
    S_wald_expected = 8 * sp.pi**2 * Mpl2 * ell**2 + 64 * sp.pi**2 * theta
    assert sp.simplify(S_wald_GB - S_wald_expected) == 0
    S_wald_rho = sp.simplify(S_wald_GB.subs(ell, sp.sqrt(3 * Mpl2 / rho)))
    assert sp.simplify(S_wald_rho - (24 * sp.pi**2 * Mpl2**2 / rho + 64 * sp.pi**2 * theta)) == 0
    print(f"  [PASS] 1606.04958 exact Wald entropy from Riemann contraction: S_Wald = {S_wald_rho}")

    # 5c. Exact Iyer-Wald first law & two-pair symplectomorphism for 1606.04958:
    radius = sp.Symbol("r", nonnegative=True)
    lapse = sp.sqrt(1 - radius**2/ell**2)
    spatial_volume_per_dr = 4 * sp.pi * radius**2 / lapse
    V_xi = sp.integrate(sp.simplify(lapse * spatial_volume_per_dr), (radius, 0, ell))
    assert sp.simplify(V_xi - sp.Rational(4, 3) * sp.pi * ell**3) == 0
    beta_ell = 2 * sp.pi * ell
    drho, dth = sp.symbols("delta_rho delta_theta", real=True)
    # Static-patch variations for the coefficients of the vacuum and GB terms.
    dH1_gb = V_xi * drho
    dH2_gb = -(24 / ell**4) * V_xi * dth
    dS_iw_gb = sp.simplify((-beta_ell * (dH1_gb + dH2_gb)).subs(ell, sp.sqrt(3 * Mpl2 / rho)))
    dS_exact_gb = sp.diff(S_wald_rho, rho) * drho + sp.diff(S_wald_rho, theta) * dth
    assert sp.simplify(dS_iw_gb - dS_exact_gb) == 0
    print("  [PASS] 1606.04958 Iyer-Wald first law: -beta*(dH1 + dH2) = dS_Wald [EXACT]")

    # Exact two-pair symplectomorphism (T1, p1; T2, p2) -> (s_mod, X_GB; eta_GB, theta)
    T1, T2, X_gb, th_sym = sp.symbols("T_1 T_2 X_GB theta_s", real=True)
    mu4_s, Vvac_s = sp.symbols("mu4 V_vac", positive=True)
    sig_f = sp.Function("sigma")
    sigh_f = sp.Function("sigma_hat")
    # X_GB = -24*pi^2*Mpl2^2/rho - 64*pi^2*theta => rho = -24*pi^2*Mpl2^2 / (X_GB + 64*pi^2*theta)
    rho_of_Xth = -24 * sp.pi**2 * Mpl2**2 / (X_gb + 64 * sp.pi**2 * th_sym)
    p1_gb = sig_f((rho_of_Xth - Vvac_s) / mu4_s)
    p2_gb = sigh_f(th_sym)
    F2_gb = p1_gb * T1 + p2_gb * T2
    s_gb = sp.simplify(sp.diff(F2_gb, X_gb))
    eta_gb = sp.simplify(sp.diff(F2_gb, th_sym))
    s_s, eta_s = sp.symbols("s_mod eta_GB", real=True)
    sol_T_gb = sp.solve([sp.Eq(s_gb, s_s), sp.Eq(eta_gb, eta_s)], [T1, T2])
    old_gb = [sp.simplify(sol_T_gb[T1]), sp.simplify(sol_T_gb[T2]), p1_gb, p2_gb]
    new_gb = [s_s, eta_s, X_gb, th_sym]
    J_gb = sp.Matrix([[sp.diff(ov, nv) for nv in new_gb] for ov in old_gb])
    Omega4 = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
    assert sp.simplify(J_gb.T * Omega4 * J_gb - Omega4) == sp.zeros(4, 4)
    assert sp.simplify(J_gb.det()) == 1

    # Check on-shell rates dot(s_mod) = 1/beta, dot(eta_GB) = 0:
    sp1_s, sp2_s = sp.symbols("sp1_s sp2_s", nonzero=True)
    def sub_d(expr):
        out = expr
        for at in list(out.atoms(sp.Subs)):
            if "sigma_hat" in str(at):
                out = out.subs(at, sp2_s)
            elif "sigma" in str(at):
                out = out.subs(at, sp1_s)
        out = out.subs(sp.diff(sigh_f(th_sym), th_sym), sp2_s)
        return sp.simplify(out.subs({X_gb: -24 * sp.pi**2 * Mpl2**2 / rho - 64 * sp.pi**2 * th_sym}))
    s_gb_sub = sub_d(s_gb)
    eta_gb_sub = sub_d(eta_gb)
    V_xi_rho = V_xi.subs(ell, sp.sqrt(3 * Mpl2 / rho))
    beta_rho = beta_ell.subs(ell, sp.sqrt(3 * Mpl2 / rho))
    dot_T1_gb = (mu4_s / sp1_s) * V_xi_rho
    dot_T2_gb = -(1 / sp2_s) * (24 / (3 * Mpl2 / rho)**2) * V_xi_rho
    dot_s_gb = sp.simplify(sp.diff(s_gb_sub, T1) * dot_T1_gb + sp.diff(s_gb_sub, T2) * dot_T2_gb)
    dot_eta_gb = sp.simplify(sp.diff(eta_gb_sub, T1) * dot_T1_gb + sp.diff(eta_gb_sub, T2) * dot_T2_gb)
    assert sp.simplify(dot_s_gb - 1 / beta_rho) == 0
    assert dot_eta_gb == 0
    print("  [PASS] 1606.04958 two-pair symplectomorphism: J^T Omega J = Omega, det(J) = 1, dot(s)=1/beta, dot(eta)=0")

    # 5d. Persistent Killing non-integrability & exact holonomy in 1606.04958!
    # beta(X_GB, theta) = sqrt(-(X_GB + 64*pi^2*theta) / (2*Mpl2))
    # alpha_GB = -(1/beta) dX_GB  =>  d(alpha_GB) = -d(1/beta)/dtheta dtheta ^ dX_GB
    S_eh = sp.Symbol("S_EH", positive=True)
    X_gb_neg = -S_eh - 64 * sp.pi**2 * th_sym
    beta_Xth = sp.sqrt(-(X_gb + 64 * sp.pi**2 * th_sym) / (2 * Mpl2))
    d_inv_beta_dth = sp.simplify(sp.diff(1 / beta_Xth, th_sym).subs(X_gb, X_gb_neg))
    # Differentiate at fixed X_GB, where dS_EH/dtheta = -64*pi^2.
    beta_Seh = sp.sqrt(S_eh / (2 * Mpl2))
    expected_deriv = sp.simplify(32 * sp.pi**2 / (beta_Seh * S_eh))
    assert sp.simplify(d_inv_beta_dth - expected_deriv) == 0
    # So d(alpha_GB) = -d(1/beta)/dtheta dtheta ^ dX_GB = -(32*pi^2 / (beta * S_EH)) dtheta ^ dX_GB != 0!
    # Exact holonomy around rectangular plaquette in (S_EH, theta): [S1, S2] x [th1, th2]:
    # In (S_EH, theta) coords: X_GB = -S_EH - 64*pi^2*theta => dX_GB = -dS_EH - 64*pi^2*dtheta
    # => alpha_GB = -(1/beta(S_EH)) * (-dS_EH - 64*pi^2*dtheta) = +(1/beta(S_EH)) dS_EH + (64*pi^2/beta(S_EH)) dtheta
    th1, th2 = sp.symbols("theta_1 theta_2", real=True)
    alpha_S_gb = 1 / sp.sqrt(S_var / (2 * Mpl2))
    alpha_th_gb = 64 * sp.pi**2 / sp.sqrt(S_var / (2 * Mpl2))
    # Counterclockwise loop in (S_EH, theta):
    # Leg 1: S1->S2 at th1; Leg 2: th1->th2 at S2; Leg 3: S2->S1 at th2; Leg 4: th2->th1 at S1
    line_int_gb = sp.simplify(
        sp.integrate(alpha_S_gb, (S_var, S1, S2))
        + alpha_th_gb.subs(S_var, S2) * (th2 - th1)
        + sp.integrate(alpha_S_gb, (S_var, S2, S1))
        + alpha_th_gb.subs(S_var, S1) * (th1 - th2)
    )
    # Stokes: d(alpha_GB) = d(alpha_th_gb)/dS dS ^ dtheta
    curl_Sth_gb = sp.simplify(sp.diff(alpha_th_gb, S_var) - sp.diff(alpha_S_gb, th_sym))
    area_int_gb = sp.simplify(sp.integrate(sp.integrate(curl_Sth_gb, (S_var, S1, S2)), (th_sym, th1, th2)))
    assert sp.simplify(line_int_gb - area_int_gb) == 0
    H_gb_expected = 64 * sp.pi**2 * sp.sqrt(2 * Mpl2) * (th2 - th1) * (1 / sp.sqrt(S2) - 1 / sp.sqrt(S1))
    assert sp.simplify(line_int_gb - H_gb_expected) == 0
    print(f"  [PASS] 1606.04958 persistent Killing non-integrability: d(alpha_GB) = -(32*pi^2/(beta*S_EH)) dtheta ^ dX_GB")
    print(f"         Exact holonomy (Stokes verified): H_GB = {H_gb_expected}\n")

    return {
        "H_KPSZ_plaquette": str(line_int),
        "H_KPSZ_small_plaquette": str(H_small),
        "S_Wald_GB": str(S_wald_rho),
        "GB_symplectomorphism_detJ": int(sp.simplify(J_gb.det())),
        "GB_d_inv_beta_dtheta": str(d_inv_beta_dth),
        "H_GB_plaquette": str(line_int_gb),
    }


def main():
    t0 = time.time()
    results = {}
    results["section1_actions_and_s4"] = section1_actions_and_s4_constraints()
    results["section2_quantisation_schemes"] = section2_sharp_conditions()
    results["section3_schemeA_wgc"] = section3_lattice_and_wgc()
    results["section4_schemeB_stability"] = section4_schemeB_radiative_stability_and_bifurcations()
    results["section5_holonomy_and_gb"] = section5_phase_space_holonomy_and_gb_symplectomorphism()
    results["status"] = "PASS"
    results["elapsed_seconds"] = round(time.time() - t0, 3)

    out_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(out_dir, "G2_verify_results.json")
    with open(json_path, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2)

    print("=" * 72)
    print(f"ALL P4-G2F CHECKS PASSED in {results['elapsed_seconds']}s.")
    print("=" * 72)


if __name__ == "__main__":
    main()
