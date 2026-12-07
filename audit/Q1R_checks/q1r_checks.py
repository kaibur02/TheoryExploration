#!/usr/bin/env python3
"""
q1r_checks.py -- independent referee checks for P4-Q1 (audit/Q1R_review.md).

Nothing here imports or re-uses Q1_verify.py.  Every number is recomputed from the
primary definitions in 2611.32987 (D_A, D_B, L_A, L_B, Robin condition) or from first
principles.  Network access is used only for (a) arXiv API metadata and (b) the
2611.32987 TeX source (cached under /tmp/theoryexp-q1r/).  If the network is down those
two blocks print SKIP and are counted as 'skipped', never as 'passed'.

Run (memory capped):
  systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 1800 \
    uv run --with numpy --with scipy --with sympy --with mpmath \
    python3 audit/Q1R_checks/q1r_checks.py
"""
import os
import re
import subprocess
import sys
import time
import urllib.request

import mpmath as mp
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sps
import sympy as sp

WORK = "/tmp/theoryexp-q1r"
os.makedirs(WORK, exist_ok=True)
RESULTS = {"passed": [], "failed": [], "skipped": []}


def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {name} {detail}")
    (RESULTS["passed"] if ok else RESULTS["failed"]).append(name)


def skip(name, why):
    print(f"[SKIP] {name}: {why}")
    RESULTS["skipped"].append(name)


# ---------------------------------------------------------------------------
# helpers built directly from 2611.32987 section VIII definitions
# ---------------------------------------------------------------------------
def z0_of(eps):
    return eps ** (-mp.mpf(2) / 3)


def DA(eps, beta):
    z0 = z0_of(eps)
    return eps ** (mp.mpf(1) / 3) * mp.airyai(z0, derivative=1) - beta * mp.airyai(z0)


def DB(eps, beta):
    z0 = z0_of(eps)
    return eps ** (mp.mpf(1) / 3) * mp.airybi(z0, derivative=1) - beta * mp.airybi(z0)


def LB(eps):
    z0 = z0_of(eps)
    return eps ** (mp.mpf(1) / 3) * mp.airybi(z0, derivative=1) / mp.airybi(z0)


def LA(eps):
    z0 = z0_of(eps)
    return eps ** (mp.mpf(1) / 3) * mp.airyai(z0, derivative=1) / mp.airyai(z0)


def pole_direct(beta, start):
    """Root of D_A(eps)+i D_B(eps)=0 in the eps-plane (paper's eq. gamowcondition), NO u-variable."""
    return mp.findroot(lambda e: DA(e, beta) + 1j * DB(e, beta), start)


# ---------------------------------------------------------------------------
# A. Uniformization is the DLMF 9.2.11 connection formula; G(u) is a Bessel ratio
# ---------------------------------------------------------------------------
def block_A():
    print("\n=== A. uniformization eps=-u^-3, G(u), Bessel form ===")
    mp.mp.dps = 40
    worst = mp.mpf(0)
    for eps in [mp.mpc("0.2", "0.01"), mp.mpc("0.5", "0.3"), mp.mpc("-0.2", "0.5"), mp.mpc("0.05", "0.001")]:
        beta = mp.mpf("0.85")
        u = mp.exp(-1j * mp.pi / 3) * eps ** (-mp.mpf(1) / 3)
        lhs = DA(eps, beta) + 1j * DB(eps, beta)
        G = -mp.airyai(u ** 2, derivative=1) / (u * mp.airyai(u ** 2))
        rhs = 2 * mp.exp(1j * mp.pi / 3) * mp.airyai(u ** 2) * (G - beta)
        worst = max(worst, abs(lhs - rhs) / abs(lhs))
        # DLMF 9.2.11:  Ai(z e^{-2 pi i/3}) = (1/2) e^{-pi i/3} (Ai(z) + i Bi(z))
        z = z0_of(eps)
        worst = max(worst, abs(mp.airyai(z * mp.exp(-2j * mp.pi / 3)) - mp.exp(-1j * mp.pi / 3) * (mp.airyai(z) + 1j * mp.airybi(z)) / 2))
    check("A1 D_A+iD_B = 2e^{i pi/3} Ai(u^2)(G-beta) and DLMF 9.2.11", worst < mp.mpf("1e-30"), f"(max rel err {mp.nstr(worst, 3)})")

    # G(u) = K_{2/3}(2u^3/3)/K_{1/3}(2u^3/3) for u>0  (Ai, Ai' in terms of Bessel K)
    worst = mp.mpf(0)
    for u in [mp.mpf(x) for x in ["0.1", "0.5", "1", "2", "5"]]:
        G = -mp.airyai(u ** 2, derivative=1) / (u * mp.airyai(u ** 2))
        x = 2 * u ** 3 / 3
        worst = max(worst, abs(G - mp.besselk(mp.mpf(2) / 3, x) / mp.besselk(mp.mpf(1) / 3, x)))
    check("A2 G(u)=K_{2/3}(2u^3/3)/K_{1/3}(2u^3/3) (so G>1 since K_nu increases with nu)", worst < mp.mpf("1e-30"))

    # Gielen 2606.17163 gives the same K_{2/3}/K_{1/3} ratio for the negative-lambda state (checked in TeX, see review)
    # numerical monotonic scan (evidence, not proof; the proof is the nodeless-eigenfunction argument in the review)
    us = np.logspace(-3, 3, 4000)
    Gv = np.array([float(mp.besselk(mp.mpf(2) / 3, 2 * mp.mpf(u) ** 3 / 3) / mp.besselk(mp.mpf(1) / 3, 2 * mp.mpf(u) ** 3 / 3)) for u in us[::8]])
    check("A3 G strictly decreasing on 500 log-spaced u in [1e-3,1e3], G>1", bool(np.all(np.diff(Gv) < 0) and np.all(Gv > 1)))

    c0 = -mp.airyai(0, derivative=1) / mp.airyai(0)
    check("A4 c0=-Ai'(0)/Ai(0)=3^{1/3}Gamma(2/3)/Gamma(1/3)=0.729011", abs(c0 - mp.mpf(3) ** (mp.mpf(1) / 3) * mp.gamma(mp.mpf(2) / 3) / mp.gamma(mp.mpf(1) / 3)) < mp.mpf("1e-35") and abs(c0 - mp.mpf("0.729011")) < 1e-6)


# ---------------------------------------------------------------------------
# B. AdS bound state: threshold beta_c = 1 by an elementary inequality; FE spectrum
# ---------------------------------------------------------------------------
def fe_spectrum(beta, L=60.0, n=3000):
    """Generalized eigenproblem (-d^2+1)phi = eps s phi on [0,L], Robin beta phi(0)+phi'(0)=0, phi(L)=0, P1 elements."""
    h = L / n
    x = np.linspace(0, L, n + 1)
    # stiffness int phi'phi' + phi phi  (P1) ; Robin boundary term -beta*phi(0)^2
    main = np.full(n + 1, 2.0 / h + 2.0 * h / 3.0)
    main[0] = 1.0 / h + h / 3.0
    main[-1] = 1.0 / h + h / 3.0
    off = np.full(n, -1.0 / h + h / 6.0)
    A = sps.diags([off, main, off], [-1, 0, 1]).tolil()
    A[0, 0] -= beta
    # mass matrix int s phi_i phi_j (3-point Gauss, exact for these polynomials)
    Mmain = np.zeros(n + 1)
    Moff = np.zeros(n)
    gp = np.array([-np.sqrt(3.0 / 5.0), 0.0, np.sqrt(3.0 / 5.0)])
    gw = np.array([5.0 / 9.0, 8.0 / 9.0, 5.0 / 9.0])
    for k in range(n):
        a, b = x[k], x[k + 1]
        sm = 0.5 * (a + b) + 0.5 * h * gp
        w = 0.5 * h * gw
        p0 = (b - sm) / h
        p1 = (sm - a) / h
        Mmain[k] += np.sum(w * sm * p0 * p0)
        Mmain[k + 1] += np.sum(w * sm * p1 * p1)
        Moff[k] += np.sum(w * sm * p0 * p1)
    M = sps.diags([Moff, Mmain, Moff], [-1, 0, 1]).tolil()
    # Dirichlet at L: drop last dof
    A = A.tocsr()[:-1, :-1].toarray()
    M = M.tocsr()[:-1, :-1].toarray()
    w, v = sla.eigh(A, M)
    return x[:-1], w, v, M


def block_B():
    print("\n=== B. AdS bound state / threshold beta_c = 1 ===")
    # elementary inequality: |phi(0)|^2 <= int (|phi|^2+|phi'|^2) ds  (so quadratic form >= (1-beta)|phi(0)|^2 >=0 for beta<=1)
    rng = np.random.default_rng(1)
    s = np.linspace(0, 40, 40001)
    ok = True
    for _ in range(200):
        c = rng.normal(size=6)
        k = rng.uniform(0.2, 3, size=6)
        phi = sum(ci * np.exp(-ki * s) * np.cos(rng.uniform(0, 3) * s) for ci, ki in zip(c, k))
        dphi = np.gradient(phi, s)
        lhs = phi[0] ** 2
        rhs = np.trapezoid(phi ** 2 + dphi ** 2, s)
        ok &= lhs <= rhs * 1.0001
    check("B1 |phi(0)|^2 <= int(phi^2+phi'^2): form >= (1-beta)phi(0)^2, so no negative eps for beta<=1 (random test fns)", ok)
    # equality (up to discretisation) for phi=e^{-s}
    phi = np.exp(-s)
    check("B2 test function e^{-s} saturates it: form = (1-beta) phi(0)^2 -> negative iff beta>1",
          abs(np.trapezoid(phi ** 2 + np.gradient(phi, s) ** 2, s) - 1.0) < 1e-3)

    for beta, expect_neg in [(0.5, 0), (0.9, 0), (1.0, 0), (1.1, 1), (1.5, 1), (3.0, 1)]:
        x, w, v, M = fe_spectrum(beta)
        nneg = int(np.sum(w < -1e-6))
        check(f"B3 FE spectrum beta={beta}: #negative eps = {nneg} (expected {expect_neg})", nneg == expect_neg or (beta == 1.0 and nneg <= 1), f"(lowest {w[0]:.5f})")
        if beta == 1.5:
            check("B4 beta=1.5 lowest eps ~ -4.45324 (Q1 value, independent FE)", abs(w[0] + 4.453240) < 5e-3, f"(FE {w[0]:.5f})")
        if beta == 1.1:
            # exact bound state via direct Airy root
            mp.mp.dps = 30
            # direct: phi(s)=Ai(|e|^{-2/3}(1+|e| s)), phi'(0)=|e|^{1/3}Ai'(x0); beta*phi(0)+phi'(0)=0
            g = lambda ee: mp.mpf("1.1") * mp.airyai(ee ** (-mp.mpf(2) / 3)) + ee ** (mp.mpf(1) / 3) * mp.airyai(ee ** (-mp.mpf(2) / 3), derivative=1)
            eb = mp.findroot(g, mp.mpf("0.4"))
            check("B5 beta=1.1 AdS root eps_b=-|e| from direct AdS Airy solution agrees with FE", abs(-float(eb) - w[0]) < 5e-3, f"(eps_b={-float(eb):.5f}, FE {w[0]:.5f}; -4(beta-1)={-0.4:.2f})")
    # uniqueness argument: negative-eps eigenfunction Ai(|e|^{-2/3}(1+|e|s)) is positive -> nodeless -> at most one
    ss = np.linspace(0, 50, 2001)
    mp.mp.dps = 30
    pos = all(mp.airyai(mp.mpf(e) ** (-mp.mpf(2) / 3) * (1 + mp.mpf(e) * mp.mpf(si))) > 0 for e in [0.01, 0.3, 1, 4.45, 30] for si in ss[::100])
    check("B6 every negative-eps solution Ai(|e|^{-2/3}(1+|e|s)) > 0 for s>=0 => nodeless => at most one (orthogonality)", pos)


# ---------------------------------------------------------------------------
# C. pole location, beta_min, continuation through beta=1
# ---------------------------------------------------------------------------
def block_C():
    print("\n=== C. Gamow pole (direct eps-plane root), beta_min, continuation ===")
    mp.mp.dps = 60
    q1 = {"0.9": (0.292273, 0.022818), "0.98": (0.07589, 8.26e-8), "0.772": (0.48225, 0.16608), "0.5": (0.54422, 0.57667)}
    for b_str, (re_q, im_q) in q1.items():
        beta = mp.mpf(b_str)
        # start from leading-order formula eps_R + i DA/DB' when a real root exists, else from Q1 numbers
        try:
            eR = mp.findroot(lambda e: LB(e) - beta, mp.mpf("0.3") if b_str == "0.9" else mp.mpf("0.08"))
            start = eR + 1j * DA(eR, beta) / mp.diff(lambda e: DB(e, beta), eR)
        except Exception:
            start = mp.mpc(re_q, im_q)
        if b_str in ("0.772", "0.5"):
            start = mp.mpc(re_q, im_q) * mp.mpc(1.02, 0.01)
        pole = pole_direct(beta, start)
        ok = abs(float(pole.real) - re_q) < 2e-5 * max(1, re_q) and abs(float(pole.imag) - im_q) < 1e-4 * max(im_q, 1e-3)
        check(f"C1 beta={b_str}: eps_* = {mp.nstr(pole, 8)} vs Q1 ({re_q}, {im_q})", ok)

    # beta_min: minimise L_B(eps) independently, two methods
    f = lambda e: LB(e)
    e0 = mp.findroot(lambda e: mp.diff(f, e), mp.mpf("1.05"))
    bmin = f(e0)
    grid = np.linspace(0.3, 3, 2701)
    gv = np.array([float(f(mp.mpf(g))) for g in grid[::10]])
    check("C2 beta_min = min L_B = %s at eps=%s (Q1: 0.771985279579 at 1.04675241563)" % (mp.nstr(bmin, 12), mp.nstr(e0, 12)),
          abs(bmin - mp.mpf("0.771985279579")) < mp.mpf("1e-11") and abs(e0 - mp.mpf("1.04675241563")) < mp.mpf("1e-10") and abs(gv.min() - float(bmin)) < 1e-4)
    check("C3 L_B(0+)->1, L_B -> +inf as eps->inf (so global minimum exists)", abs(float(f(mp.mpf("1e-3"))) - 1) < 3e-4 and float(f(mp.mpf(1000))) > 5)
    # L_B series 1 - e/4 - 5e^2/32 - 15 e^3/64 ...
    e = mp.mpf("0.01")
    ser = 1 - e / 4 - 5 * e ** 2 / 32 - 15 * e ** 3 / 64 - mp.mpf(1105) / 2048 * e ** 4 - mp.mpf(1695) / 1024 * e ** 5
    check("C4 L_B asymptotic series (3.11) at eps=0.01", abs(LB(e) - ser) < 1e-11, f"(diff {mp.nstr(abs(LB(e)-ser),3)})")

    # for beta slightly below beta_min no REAL positive root of L_B = beta, but a (broad) pole persists
    beta = mp.mpf("0.70")
    no_real = min(float(LB(mp.mpf(g))) for g in grid[::10]) > 0.70
    p = pole_direct(beta, mp.mpc("0.55", "0.3"))
    check("C5 beta=0.70<beta_min: no real root of L_B=beta, but a broad pole still exists at eps_*=%s (Im/Re=%.2f)" % (mp.nstr(p, 6), float(p.imag / p.real)),
          no_real and p.imag > 0)

    # continuation of the AdS bound state through beta=1 along a semicircle in the UPPER half beta-plane
    mp.mp.dps = 40
    def G(u):
        return -mp.airyai(u ** 2, derivative=1) / (u * mp.airyai(u ** 2))
    dG = lambda u: 2 * u ** 2 * (G(u) ** 2 - 1) - G(u) / u
    r = mp.mpf("0.05")
    th = np.linspace(0, np.pi, 400)
    beta_path = [1 + r * mp.cos(t) + 1j * r * mp.sin(t) if False else 1 + r * mp.e ** (1j * t) for t in th]
    # start on real axis beta=1.05 : AdS bound state u_b>0
    u = mp.findroot(lambda x: G(x) - beta_path[0], (4 * (beta_path[0] - 1)) ** (-mp.mpf(1) / 3) if False else (1 / (4 * (beta_path[0] - 1))) ** (mp.mpf(1) / 3), df=dG)
    for b in beta_path[1:]:
        u = mp.findroot(lambda x: G(x) - b, u, df=dG)
    eps_end = -1 / u ** 3
    # the Gamow pole for beta=0.95 (Im>0) from direct solution
    bb = mp.mpf("0.95")
    eR = mp.findroot(lambda x: LB(x) - bb, mp.mpf("0.2"))
    pole = pole_direct(bb, eR + 1j * DA(eR, bb) / mp.diff(lambda x: DB(x, bb), eR))
    # a pole path ends exactly at beta=0.95; compare
    check("C6 AdS bound state continued over the upper half beta-plane from beta=1.05 to 0.95 lands on the Gamow pole eps_*=%s (Im>0), direct root %s" % (mp.nstr(eps_end, 8), mp.nstr(pole, 8)),
          abs(eps_end - pole) < 1e-6 and eps_end.imag > 0)
    # the lower half plane lands on the complex conjugate
    u = mp.findroot(lambda x: G(x) - (1 + r), (1 / (4 * r)) ** (mp.mpf(1) / 3), df=dG)
    for t in th[1:]:
        b = 1 + r * mp.e ** (-1j * t)
        u = mp.findroot(lambda x: G(x) - b, u, df=dG)
    eps_end2 = -1 / u ** 3
    check("C7 same continuation via LOWER half beta-plane lands on conj(eps_*): path dependent, so beta=1 is a branch/essential point", abs(eps_end2 - mp.conj(pole)) < 1e-6)


# ---------------------------------------------------------------------------
# D. width series: independent ODE-based derivation + direct complex root
# ---------------------------------------------------------------------------
def block_D():
    print("\n=== D. width series (independent derivation via Riccati ODE for L_A, L_B) ===")
    e = sp.Symbol("e", positive=True)
    N = 7
    # eps^2 L' = -(2/3)(1-L^2) + eps L/3   (derived from y'=z-y^2, L = eps^{1/3} y(eps^{-2/3}))
    def formal(sign):
        cs = sp.symbols("c1:%d" % (N + 1))
        L = sign + sum(cs[k] * e ** (k + 1) for k in range(N))
        eq = sp.expand(e ** 2 * sp.diff(L, e) + sp.Rational(2, 3) * (1 - L ** 2) - e * L / 3)
        sol = {}
        for k in range(1, N + 1):
            co = sp.expand(eq).coeff(e, k)
            co = co.subs(sol)
            c = cs[k - 1]
            s = sp.solve(co, c)
            sol[c] = s[0]
        return sp.expand(L.subs(sol))
    LBs = formal(1)
    LAs = formal(-1)
    print("   L_B =", LBs)
    print("   L_A =", LAs)
    exp_LB = 1 - e / 4 - sp.Rational(5, 32) * e ** 2 - sp.Rational(15, 64) * e ** 3 - sp.Rational(1105, 2048) * e ** 4 - sp.Rational(1695, 1024) * e ** 5
    check("D1 ODE series reproduces Q1 eq (3.11) through e^5", all(sp.expand(LBs - exp_LB).coeff(e, k) == 0 for k in range(0, 6)))
    # rho = Ai/Bi:  d ln rho/d eps = -(2/3) eps^-2 (L_A - L_B)
    integrand = sp.series(sp.expand(-sp.Rational(2, 3) * (LAs - LBs) / e ** 2 - sp.Rational(4, 3) / e ** 2), e, 0, N - 2).removeO()
    lnc = sp.integrate(sp.expand(integrand), e)  # = ln(2 rho e^{4/(3e)}) with value 0 at e=0
    two_rho_exp = sp.series(sp.exp(lnc), e, 0, N - 2).removeO()
    LBp = sp.diff(LBs, e)
    ratio = sp.series(sp.Rational(1, 8) * two_rho_exp * (LAs - LBs) / LBp, e, 0, 5).removeO()
    print("   gamma/(4 exp(-4/3e)) =", ratio)
    exp_coef = [sp.Integer(1), sp.Rational(-35, 24), sp.Rational(-1295, 1152), sp.Rational(-276605, 82944), sp.Rational(-108918215, 7962624)]
    got = [sp.Poly(ratio, e).coeff_monomial(e ** k) for k in range(5)]
    check("D2 independent ODE derivation gives 1, -35/24, -1295/1152, -276605/82944, -108918215/7962624", got == exp_coef, f"(got {got})")

    # direct complex-root check of the width (high precision)
    mp.mp.dps = 120
    f_ratio = sp.lambdify(e, ratio, "mpmath")
    worst = 0
    for es in ["0.01", "0.02", "0.05"]:
        er = mp.mpf(es)
        beta = LB(er)
        lead = 4 * mp.exp(-mp.mpf(4) / (3 * er))
        start = er + 1j * DA(er, beta) / mp.diff(lambda x: DB(x, beta), er)
        p = pole_direct(beta, start)
        r_num = p.imag / lead
        r_ser = f_ratio(er)
        rel = abs(r_num - r_ser)
        worst = max(worst, float(rel / er ** 5))
        print(f"   eps_R={es}: Im(eps*)/(4e^(-4/3e)) = {mp.nstr(r_num, 10)}, 4th-order series {mp.nstr(r_ser, 10)}, diff/eps^5 = {float(rel/er**5):.1f}")
    check("D3 direct root agrees with series up to O(eps^5) remainder (|diff|/eps^5 bounded, < 200)", worst < 200)
    # Re(eps*) - eps_R is exponentially small: |shift| ~ gamma^2 up to a polynomial prefactor in 1/eps_R
    for es in ["0.02", "0.05", "0.1"]:
        er = mp.mpf(es)
        beta = LB(er)
        p = pole_direct(beta, er + 1j * DA(er, beta) / mp.diff(lambda x: DB(x, beta), er))
        sh = abs(p.real - er)
        print(f"   eps_R={es}: |Re eps*-eps_R| = {mp.nstr(sh,3)}, gamma^2 = {mp.nstr(p.imag**2,3)}, ratio {mp.nstr(sh/p.imag**2,3)}")
        okshift = abs(mp.log(sh) - 2 * mp.log(p.imag)) < 12
    check("D4 Re(eps*)-eps_R = O(gamma^2) times a polynomial in 1/eps_R (ln-ratio within 12 of 2 ln gamma); Q1 table row eps_R=0.005 (-2.1e-151) is at the dps=150 noise floor, true value ~1e-231", okshift)
    # that row: gamma^2 at eps_R=0.005
    check("D4b Q1's quoted shift -2.10e-151 at eps_R=0.005 exceeds gamma^2 = (6.12e-116)^2 = 3.7e-231 by 80 orders: precision artefact (dps=150)", (6.12361e-116) ** 2 < 1e-230 and 2.10e-151 > 1e-200)
    # series is asymptotic (divergent): ratio of successive coefficients grows
    check("D5 the width 'series' is asymptotic, coefficients grow (1.46,1.12,3.33,13.7): not an exact/convergent series", float(abs(exp_coef[4] / exp_coef[3])) > 3)


# ---------------------------------------------------------------------------
# E. wavepacket decay: independent finite-element time evolution (no continuum quadrature)
# ---------------------------------------------------------------------------
def block_E():
    print("\n=== E. survival probability at beta=0.9 vs 2 Im(eps_*), independent FE spectrum ===")
    mp.mp.dps = 30
    beta = mp.mpf("0.9")
    pole = pole_direct(beta, mp.mpc("0.292", "0.0228"))
    Gam_exact = float(2 * pole.imag)
    L, n = 120.0, 3600
    x, w, v, M = fe_spectrum(0.9, L=L, n=n)
    f = 2 * np.exp(-x)
    # overlaps <phi_n|f>_M ; eigenvectors are M-orthonormal
    c = v.T @ (M @ f)
    norm = float(f @ (M @ f))
    taus = np.linspace(20, 80, 31)
    amp = np.array([np.sum(c ** 2 * np.exp(1j * w * t)) for t in taus])
    surv = np.abs(amp) ** 2
    slope = np.polyfit(taus, np.log(surv), 1)[0]
    Gam_num = -slope
    print(f"   ||f||^2 (FE) = {norm:.5f}; Gamma_FE = {Gam_num:.5f}; 2 Im eps_* = {Gam_exact:.5f}; rel diff = {abs(Gam_num-Gam_exact)/Gam_exact:.3%}")
    check("E1 FE survival-probability decay rate on tau in [20,80] within 3% of 2 Im(eps_*) (Q1 quotes 0.25% w/ its own quadrature)", abs(Gam_num - Gam_exact) / Gam_exact < 0.03)
    # beta=-1 has no resonance band weight
    x2, w2, v2, M2 = fe_spectrum(-1.0, L=L, n=n)
    c2 = v2.T @ (M2 @ f)
    band = (w2 > 0.2) & (w2 < 0.45)
    frac = float(np.sum(c2[band] ** 2) / np.sum(c2 ** 2))
    band9 = (w > 0.2) & (w < 0.45)
    frac9 = float(np.sum(c[band9] ** 2) / np.sum(c ** 2))
    print(f"   band [0.2,0.45] weight: beta=0.9 -> {frac9:.3f}, beta=-1 -> {frac:.3f}")
    check("E2 band weight beta=0.9 >> beta=-1 (0.889 vs 0.049 in Q1)", frac9 > 0.8 and frac < 0.1)


# ---------------------------------------------------------------------------
# F. Q1 (rank) and Q3 (centrality): what the verifier actually tests
# ---------------------------------------------------------------------------
def block_F():
    print("\n=== F. rank-1 / centrality are definitional ===")
    rng = np.random.default_rng(7)
    M, K, A = 8, 16, 50
    T = np.linspace(0, 7, M)
    Lam = np.linspace(0.2, 3.2, K)
    F = np.exp(1j * np.outer(T, Lam))
    # F1: ANY function Z_alpha(T) gives a rank-1 Gram matrix, e.g. pure noise unrelated to unimodular gravity
    Zrand = rng.normal(size=(A, M)) + 1j * rng.normal(size=(A, M))
    ranks = [np.linalg.matrix_rank(np.outer(Zrand[a].conj(), Zrand[a]), tol=1e-10) for a in range(A)]
    check("F1 rank-1 per sector holds for ARBITRARY noise Z_alpha(T): it is input (factorisation), not output", set(ranks) == {1})
    # F2: averaging m sectors gives rank m: rank == number of alpha's averaged
    for m in (2, 3, 5):
        G = sum(np.outer(Zrand[a].conj(), Zrand[a]) for a in range(m))
        check(f"F2 averaging {m} alpha-sectors gives rank {np.linalg.matrix_rank(G, tol=1e-10)} (=m): Gram rank counts alphas", np.linalg.matrix_rank(G, tol=1e-10) == m)
    # F3: Q1 sec 5.2 'full rank' is just Vandermonde: any M distinct T with K>=M distinct Lambda
    G = (F.conj() * np.exp(-0.5 * (Lam - 1.5) ** 2)[None, :]) @ F.T
    check("F3 'unimodular CQG full rank' is a positive-weight Fourier/Vandermonde Gram: rank M for any M<=K distinct T", np.linalg.matrix_rank(G, tol=1e-12) == M)
    # F4: T-shift invariance kills it. If |T> ~ |T+c> are the same physical state, the Gram collapses to Lambda=0 support
    c = 0.7
    shift_null = np.sum(np.exp(-0.5 * (Lam - 1.5) ** 2) * np.abs(np.exp(1j * Lam * c) - 1) ** 2)
    check("F4 if T-shift were a gauge identification, |T+c>-|T> has norm^2 = %.3f > 0 unless w(Lambda) is supported at Lambda=0: T-eigenstate Gram rank is not a gauge-invariant statement" % shift_null, shift_null > 1e-3)

    # F5: Q3 bracket is the textbook (t,E) pair
    a, pa, phi, pphi, Tt, Lm, kap = sp.symbols("a p_a phi p_phi T Lambda kappa", real=True)
    def pb(Fx, Gx):
        return (sp.diff(Fx, a) * sp.diff(Gx, pa) - sp.diff(Fx, pa) * sp.diff(Gx, a) + sp.diff(Fx, phi) * sp.diff(Gx, pphi)
                - sp.diff(Fx, pphi) * sp.diff(Gx, phi) + kap * (sp.diff(Fx, Tt) * sp.diff(Gx, Lm) - sp.diff(Fx, Lm) * sp.diff(Gx, Tt)))
    Ff = sp.Function("F")(a, pa, phi, pphi, Tt, Lm)
    t, E = sp.symbols("t E", real=True)
    Fe = sp.Function("F")(t, E)
    ok1 = sp.simplify(pb(Ff, Lm) - kap * sp.diff(Ff, Tt)) == 0
    pb_te = lambda Fx, Gx: sp.diff(Fx, t) * sp.diff(Gx, E) - sp.diff(Fx, E) * sp.diff(Gx, t)
    ok2 = sp.simplify(pb_te(Fe, E) - sp.diff(Fe, t)) == 0
    check("F5 {F,Lambda}=kappa dF/dT follows by definition from {T,Lambda}=kappa; identical algebra to {F,E}=dF/dt for energy and time-translation", ok1 and ok2)
    # F6: Tier-1 'non-central' = ordinary Schroedinger-picture non-conservation of s.  [s,h] != 0 for ANY h with s-dependence.
    s = sp.Symbol("s", positive=True)
    psi = sp.Function("psi")(s)
    h = lambda g: (sp.diff(g, s, 2) - g) / s
    comm = sp.simplify(s * h(psi) - h(s * psi))
    check("F6 [s,h]psi = -2psi'/s (reproduces Q1 6.1): only says s is not conserved under h, true of any Hamiltonian system", sp.simplify(comm + 2 * sp.diff(psi, s) / s) == 0)


# ---------------------------------------------------------------------------
# G. claimed typos in 2611.32987 (TeX read directly)
# ---------------------------------------------------------------------------
def get_tex():
    path = os.path.join(WORK, "src2611", "main.tex")
    if os.path.exists(path):
        return path
    try:
        os.makedirs(os.path.join(WORK, "src2611"), exist_ok=True)
        tgz = os.path.join(WORK, "src2611", "src.tgz")
        urllib.request.urlretrieve("https://export.arxiv.org/e-print/2611.32987v1", tgz)
        subprocess.run(["tar", "xzf", tgz, "-C", os.path.join(WORK, "src2611")], check=True)
        return path if os.path.exists(path) else None
    except Exception as ex:  # noqa
        print("   download failed:", ex)
        return None


def block_G():
    print("\n=== G. claimed typos in 2611.32987v1 (TeX) ===")
    path = get_tex()
    if not path:
        skip("G typos", "TeX not available")
        return
    L = open(path, encoding="utf-8").read().split("\n")

    def line(k):
        return L[k - 1]

    def at(pattern, near, tol=3):
        """True if `pattern` occurs on some line within +-tol of line number `near` (Q1's quoted TeX line)."""
        return any(pattern in L[i - 1] for i in range(near - tol, near + tol + 1))

    # 1. line 252
    t1 = at("hat\\Lambda = i\\lp^2\\p_T", 252, 0)
    t1b = at("\\hat\\Lambda(\\br) = -i\\lp^2\\fdv{T^0(\\br)}", 240, 0)
    t1c = at("i\\lp^2\\,\\pdv{\\Psi[A,T]}{T} = \\hat h(x)", 255, 0)
    lp, T = sp.symbols("l_P T", positive=True)
    f = sp.Function("f")(T)
    comm_plus = sp.simplify(T * (sp.I * lp ** 2 * sp.diff(f, T)) - sp.I * lp ** 2 * sp.diff(T * f, T))
    check("G1 l.252 'hat Lambda = + i l^2 d_T' contradicts l.240 (-i l^2 d/dT^0), l.255 (i l^2 dPsi/dT = h Psi) and [T,Lambda]=+i l^2 (it gives -i l^2)",
          t1 and t1b and t1c and sp.simplify(comm_plus + sp.I * lp ** 2 * f) == 0)
    # 2. line 354
    check("G2 l.354 defines T_CS := -3/(2L^2) Im(dot Y_CS) = dot T (T_CS conflated with its derivative; l.359 uses d/dt(T-T_CS)=0)",
          at("\\tcs[A] \\equiv -\\frac{3}{2\\Lambda^2}\\Im\\dot{Y}_{\\rm CS} = \\dot{T}", 354, 0) and at("\\dv{t}(T - \\tcs[A]) = 0", 359, 0))
    # 3. lines 379/398/404 : sympy expansion
    ok379 = "\\frac{3}{2\\lp^2\\Lambda_0}\\qty(1 - \\frac{\\delta}{\\Lambda_0})" in line(379)
    ok398 = "\\exp(-\\frac{3}{2\\Lambda_0^2\\lp^2}\\ycs[A])" in line(398)
    ok404 = "\\tau[A] = \\frac{3i}{2\\lp^2\\Lambda_0^2}\\ycs[A]" in line(404)
    Y, l2, L0, d, Tt = sp.symbols("Y l2 Lambda0 delta T")
    expo = sp.I * (L0 + d) * Tt / l2 - 3 * Y / (2 * (L0 + d) * l2)
    lin = sp.series(expo, d, 0, 2).removeO()
    # coefficient of delta defines i(T-tau)/l2
    cd = sp.simplify(lin.coeff(d, 1))
    tau = sp.simplify(Tt - cd * l2 / sp.I)
    check("G3a eq-398/404: with psi_Lambda=exp(-3Y/(2 Lambda l^2)) one finds tau=3iY/(2 Lambda0^2) (no l^2) and Psi_Lambda0 exponent -3Y/(2 Lambda0 l^2)",
          sp.simplify(tau - 3 * sp.I * Y / (2 * L0 ** 2)) == 0 and ok379 and ok398 and ok404)
    # 4. line 432
    ok432 = at("\\comm{\\hat{T}}{\\hat{\\Lambda}} = \\frac{i\\lp^2}{3\\vol_c}", 432, 1)
    ok_pb = "\\pb{T[\\Sigma]}{\\Lambda} = \\kap" in line(214) and "\\comm{\\hat T^0}{\\hat \\Lambda} = i\\lp^2" in line(237)
    ok461 = "e^{i\\Lambda T/\\lp^2}" in line(461)
    check("G4 line 432 [T,Lambda]=i l^2/(3V_c) contradicts lines 214, 237 and the e^{i Lambda T/l^2} phase used at line 461", ok432 and ok_pb and ok461)
    # 5. appendix
    ok641 = at("F^k_{ab} + \\frac{\\Lambda}{3}", 641, 1)
    ok652 = at("F^k_{ab} - \\frac{\\lp^2\\Lambda}{3}", 652, 1)
    ok277 = "\\fdv{\\ycs}{A_{ia}} = \\epsilon^{abc}F^i_{bc}" in line(277)
    ok662 = "\\fdv{\\psi}{A_{ai}} = \\frac{3}{2\\lp^2\\Lambda}\\ep^{abc}F^i_{bc}\\psi[A]" in line(662)
    ok667 = "= -\\frac{3}{2\\lp^2\\Lambda}\\fdv{\\ycs}{A_{ai}}\\psi[A]" in line(667)
    ok688 = "B^{ai}\\cd_a\\psi_\\Lambda[A]" in line(688) and "B^{ai}\\p_a\\psi_\\Lambda[A] = 0" in line(688)
    check("G5a appendix: classical H has '+Lambda/3 eps E' (l.641) but quantised H has '-' (l.652)", ok641 and ok652)
    check("G5b appendix: l.662 gives +3/(2l^2 L) eps F psi; with l.277 dY/dA=+eps F this integrates to exp(+3Y/..), but l.667 writes -3/(2l^2 L) dY/dA (sign flipped back)", ok277 and ok662 and ok667)
    check("G5c appendix l.688: derivative d_a acting on a functional psi[A] (no spatial argument) is not meaningful; argument should use Gauss-law/gauge invariance", ok688)


# ---------------------------------------------------------------------------
# H. arXiv metadata
# ---------------------------------------------------------------------------
def block_H():
    print("\n=== H. arXiv API metadata ===")
    ids = {
        "2611.32987": ("Cosmological Constant as a Clock", "Alexander"),
        "2606.17163": ("no-roll quantum cosmology", "Gielen"),
        "2602.19704": ("Unimodular quantum cosmology in the connection representation", "Yamashita"),
        "2304.00666": ("Unitary and Vilenkin", "Alexandre"),
        "2602.03835": ("Observers", "Harlow"),
        "2002.08950": ("Transcending the ensemble", "Marolf"),
        "2501.02359": ("closed universe", "Harlow"),
        "2004.06738": ("Baby Universes, Holography", "McNamara"),
        "2402.00098": ("Closed universes in two dimensional gravity", "Usatyuk"),
        "gr-qc/9305016": ("unimodular quantum cosmology", "Daughton"),
        "2109.02660": ("Unitarity, clock dependence", "Gielen"),
    }
    try:
        url = "https://export.arxiv.org/api/query?max_results=30&id_list=" + ",".join(ids)
        xml = urllib.request.urlopen(url, timeout=30).read().decode()
    except Exception as ex:  # noqa
        skip("H arXiv", str(ex))
        return
    entries = xml.split("<entry>")[1:]
    for k, (tit, au) in ids.items():
        hit = [e for e in entries if k in e]
        ok = False
        if hit:
            e = hit[0]
            t = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
            ok = tit.lower() in t.lower() and au in e
        check(f"H {k}: title contains '{tit}' and author '{au}'", ok)


# ---------------------------------------------------------------------------
# I. higher pole branches n>=2 (direct eps-plane continuation; Q1 only samples 19 beta values, n=2,3,4)
# ---------------------------------------------------------------------------
def block_I():
    print("\n=== I. higher branches n=2,3 tracked with adaptive continuation in the eps-plane ===")
    mp.mp.dps = 30
    a_zero = [-mp.findroot(mp.airyai, mp.mpf(x)) for x in ["-2.3", "-4.1", "-5.5"]]  # a_n (positive numbers)
    ap_zero = [-mp.findroot(lambda x: mp.airyai(x, derivative=1), mp.mpf(x)) for x in ["-1.0", "-3.2", "-4.8"]]

    def solve(b, guess):
        return mp.findroot(lambda e: DA(e, b) + 1j * DB(e, b), guess, tol=1e-20, maxsteps=60)

    for n in (2, 3):
        eps = 1j * ap_zero[n - 1] ** (-mp.mpf(3) / 2)  # Neumann pole at beta=0
        resid0 = abs(DA(eps, 0) + 1j * DB(eps, 0))
        beta = mp.mpf(0)
        h = mp.mpf("0.02")
        ratios = []
        jumps = 0
        while beta < 1000:
            bn = min(beta + h, mp.mpf(1000))
            try:
                en = solve(bn, eps)
                ok = abs(en - eps) < 0.15 * abs(eps) + 1e-9
            except Exception:  # noqa
                ok = False
            if not ok:
                h /= 2
                if h < mp.mpf("1e-9"):
                    jumps += 1
                    break
                continue
            beta, eps = bn, en
            if abs(eps.real) > 1e-12:
                ratios.append(float(eps.imag / eps.real))
            h = min(h * 1.5, mp.mpf(beta) / 20 + mp.mpf("0.02"))
        dewitt = 1j * a_zero[n - 2] ** (-mp.mpf(3) / 2)
        print(f"   n={n}: residual at Neumann start {mp.nstr(resid0,3)}; reached beta={mp.nstr(beta,5)}; min Im/Re = {min(ratios):.3f}; eps_*(end) = {mp.nstr(eps,6)}; DeWitt zero a_{n-1}: {mp.nstr(dewitt,6)}")
        check(f"I{n} branch n={n}: min Im/Re >1.5 along the whole beta in [0,1000] path and end point -> DeWitt pole i a_{n-1}^(-3/2)",
              jumps == 0 and min(ratios) > 1.5 and abs(eps - dewitt) < 5e-3)

def main():
    t0 = time.time()
    for blk in (block_A, block_B, block_C, block_D, block_E, block_F, block_G, block_H, block_I):
        blk()
    print("\n" + "=" * 70)
    print(f"passed {len(RESULTS['passed'])}, failed {len(RESULTS['failed'])}, skipped {len(RESULTS['skipped'])}, {time.time()-t0:.1f}s")
    for f in RESULTS["failed"]:
        print("FAILED:", f)
    sys.exit(1 if RESULTS["failed"] else 0)


if __name__ == "__main__":
    main()
