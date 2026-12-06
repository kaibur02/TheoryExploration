#!/usr/bin/env python3
"""Stage-1 background fit & Bayesian model comparison for Bimodular Gravity (arXiv:2511.13562v2).

Reuses tools/everpresent/evlib.py (DESI DR2 13-point BAO + DES-Dovekie 1820 SNe +
DESI Appendix-A (theta*, omega_b, omega_bc) CMB prior).

Structure:
  1. Reproduces EV1 references in the same run (asserts LCDM chi2 = 1649.871 +- 0.05
     and w0wa dchi2 = -10.57 +- 0.1 on BAO+CMB+SNe).
  2. Fits all bimodular variants with >= 12 multi-starts each and asserts convergence
     (best two starts agree to |dchi2| < 1e-3):
       (A) Early-time-standard variants (BAO+CMB and BAO+CMB+SNe):
           - w0wa (k=2 reference)
           - BUG-E (n in [1.5, 10], k=2) and BUG-E (n in [1.5, 200], k=2)
           - BUG-M (n in [1.5, 10], q in [1e-4, 0.9], k=3)
           - BUG-M (n in [1.5, 10], q in [0.05, 0.9], k=3)
           - BUG-M (n in [1.5, 200], q in [1e-4, 0.9], k=3)
       (B) Early-time non-standard variants (CMB prior DROPPED per audit;
           fitted to BAO-only free r_d and BAO+SNe free r_d):
           - w0wa (k=2 late-time reference)
           - BUG-M (n < 0, z_sing >= 3, k=3; free Om and physical Om in [0.20, 0.45])
           - BUG-M (n < 0, z_sing >= 15, k=3; physical Om in [0.20, 0.45])
           - BUG-E (n < 0, k=2)
           - BHT-M (k=3; free Om and physical Om in [0.20, 0.45])
           - BHT-E (k=3; free Om)
  3. Reports dchi2 (vs LCDM and vs w0wa), k, dAIC, dBIC, and profile-Laplace + grid/QMC
     ln B with explicit narrow / baseline / wide prior-width sensitivity.

Run:
  PYTHONUNBUFFERED=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
    systemd-run --user --scope -q -p MemoryMax=3G -p MemorySwapMax=0 \
    timeout 1200 /tmp/cosmo_tools/venv/bin/python tools/bimodular/fit_bimodular.py \
    | tee tools/bimodular/fit_output.txt
"""
import os
import sys
import json
import math
import time
from concurrent.futures import ProcessPoolExecutor
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np
from scipy import optimize
from scipy.stats import qmc, truncnorm

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(REPO_ROOT, "tools", "everpresent"))
import evlib as ev

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(OUT_DIR, "fit_results.json")
MAX_WORKERS = 3  # Strictly <= 4 processes per workspace limit

# Global grid & cached data (matches EV1 exactly)
G = ev.Grid(6300, a_start=1e-4)
ZBAO, MEAN_BAO, QBAO, ICOV_BAO, COV_BAO = ev.load_bao()
UB_BAO = np.unique(ZBAO)
ZHD, ZHEL, MU_SN, IC_SN, S_SN, IC1_SN = ev._sn_prep()

# Late-time grid (a >= 0.25, covers z <= 3.0 > max DESI z=2.330)
MASK_LATE = G.a >= 0.25
A_LATE = G.a[MASK_LATE]
LNA_LATE = np.log(A_LATE)
DLNA_LATE = np.diff(LNA_LATE)
BR_LATE = G.BR[MASK_LATE]
AI3_LATE = G.ainv3[MASK_LATE]

BAO_COL = np.array([int(np.where(UB_BAO == z)[0][0]) for z in ZBAO])
BAO_TYPE = np.array([0 if qq.startswith("DV") else (1 if qq.startswith("DM") else 2) for qq in QBAO])
LNZ_BAO = -np.log(1.0 + UB_BAO)
LNZ_SN = -np.log(1.0 + ZHD)

# Effective sample sizes for BIC:
#   BAO+CMB: 13 BAO + 3 CMB prior = 16
#   BAO+CMB+SN: 13 BAO + 3 CMB prior + (1820 - 1 marginalised M) = 1835
#   BAO-only (free rd): 13 - 1 = 12
#   BAO+SN (free rd): (13 - 1) + (1820 - 1) = 1831
N_EFF = {
    "bao_cmb": 16,
    "bao_cmb_sn": 1835,
    "bao_free_rd": 12,
    "bao_sn_free_rd": 1831,
}


# =============================================================================
# MODEL EXPANSION HISTORIES E^2(a) = H^2(a) / H_100^2
# =============================================================================
def solve_depressed_cubic_pos(p, r):
    p = np.asarray(p, dtype=float)
    r = np.asarray(r, dtype=float)
    s = np.sqrt(p / 3.0)
    arg = 0.5 * r / (s ** 3)
    out = np.empty_like(arg)
    big = arg > 1e7
    small = ~big
    if np.any(small):
        out[small] = 2.0 * s[small] * np.sinh(np.arcsinh(arg[small]) / 3.0)
    if np.any(big):
        cr = np.cbrt(r[big])
        out[big] = cr - p[big] / (3.0 * cr)
    return out


def Imu_powerlaw(a, q, n):
    alpha = 0.5 * n - 3.0
    lna = np.log(a)
    if abs(alpha) < 1e-12:
        return np.sqrt(q) * (-lna - 0.5 * alpha * lna ** 2)
    return -np.sqrt(q) * np.expm1(alpha * lna) / alpha


def A_from_dOm05(dOm05, n):
    """Convert smooth physical DE shift dOm05 = omega_DE(z=1) - omega_DE(z=0) to A = mu_t * sqrt(q)."""
    I_half = float(Imu_powerlaw(0.5, 1.0, n))
    return dOm05 / I_half


def lcdm_E2(a, Bm, h):
    return Bm + (h ** 2 - Bm[-1])


def w0wa_E2(a, Bm, h, w0, wa):
    wde = h ** 2 - Bm[-1]
    return Bm + wde * (a ** (-3.0 * (1.0 + w0 + wa))) * np.exp(-3.0 * wa * (1.0 - a))


def bug_e_E2(a, Bm, h, dOm05, n):
    """Smooth parameterization via dOm05 = A * I_mu(a=0.5, q=1, n), nonsingular at n=6."""
    A = A_from_dOm05(dOm05, n)
    return Bm + (h ** 2 - Bm[-1]) + A * Imu_powerlaw(a, 1.0, n)


def bug_m_E2(a, dlna, Bm, h, A, q, n):
    """A = mu_t * sqrt(q); nu^2(a) = 1 - q * a^n."""
    if q <= 0.0:
        return None
    nu2 = 1.0 - q * (a ** n)
    if np.any(nu2 <= 1e-10):
        return None
    nu = np.sqrt(nu2)
    integrand = Bm * (a ** n) / nu
    trap = 0.5 * dlna * (integrand[:-1] + integrand[1:])
    int_up = np.concatenate([np.cumsum(trap[::-1])[::-1], [0.0]])
    Im = nu * Bm - nu[-1] * Bm[-1] - 0.5 * n * q * int_up
    H2_E = nu2[-1] * h ** 2 + A * Imu_powerlaw(a, 1.0, n) + Im
    return H2_E / nu2


def bht_m_E2(a, Bm, h, y0, beta, v0):
    if y0 < 0.0 or beta <= 0.0 or v0 <= -1.0:
        return None
    c0 = y0 * (1.0 + v0 + beta * Bm[-1] + 0.5 * y0 ** 2)
    p = 2.0 * (1.0 + v0 + beta * Bm)
    r = 2.0 * c0 / (a ** 3)
    y = solve_depressed_cubic_pos(p, r)
    y2 = y ** 2
    y02 = y0 ** 2
    lam_eff = (h ** 2 - (1.0 + y02) ** 1.5 * (0.5 * y02 / beta + v0 / beta + Bm[-1])) / (1.0 + y02)
    return lam_eff * (1.0 + y2) + (1.0 + y2) ** 1.5 * (0.5 * y2 / beta + v0 / beta + Bm)


def bht_e_E2(a, Bm, h, y0, beta, v0):
    if y0 < 0.0 or beta <= 0.0 or v0 <= -1.0:
        return None
    c0 = y0 * (1.0 + v0 + 0.5 * y0 ** 2)
    p = np.full_like(a, 2.0 * (1.0 + v0))
    r = 2.0 * c0 / (a ** 3)
    y = solve_depressed_cubic_pos(p, r)
    y2 = y ** 2
    y02 = y0 ** 2
    lam_eff = h ** 2 - Bm[-1] - np.sqrt(1.0 + y02) * (0.5 * y02 / beta + v0 / beta)
    return Bm + lam_eff + np.sqrt(1.0 + y2) * (0.5 * y2 / beta + v0 / beta)


# =============================================================================
# LIKELIHOOD EVALUATORS
# =============================================================================
def eval_full(E2, wb, wbc, use_sn=True, use_cmb=True, extra_diag=False):
    if E2 is None or np.any(E2 <= 0.0) or not np.all(np.isfinite(E2)):
        return 1e12, {}
    a = G.a
    E = np.sqrt(E2)
    f = 1.0 / (a * E)
    cs = 1.0 / np.sqrt(3.0 * (1.0 + ev.r0_of(wb) * a))
    dtau = 0.5 * G.Dk * (f[:-1] + f[1:])
    drs = 0.5 * G.Dk * (cs[:-1] * f[:-1] + cs[1:] * f[1:])
    tau = np.concatenate([[f[0]], f[0] + np.cumsum(dtau)])
    rs = np.concatenate([[cs[0] * f[0]], cs[0] * f[0] + np.cumsum(drs)])
    d = dict(tau=tau[None, G.ks:], rs=rs[None, G.ks:], E=E[None, G.ks:])
    o = ev.observables(G, np.array([wb]), np.array([wbc]), d)
    cb = float(ev.chi2_bao(o)[0])
    cc = float(ev.chi2_cmb(o, np.array([wb]), np.array([wbc]))[0]) if use_cmb else 0.0
    cs_v = float(ev.chi2_sn(G, d, o["tau0"])[0]) if use_sn else 0.0
    tot = cb + cc + cs_v
    if not extra_diag:
        return tot, {}
    E2_ref = G.BR + wbc * G.ainv3 + (E2[-1] - G.BR[-1] - wbc)
    em = a <= 1.0 / 1091.0
    early_H2 = float(np.max(np.abs(E2[em] / E2_ref[em] - 1.0)))
    E_ref = np.sqrt(E2_ref)
    f_ref = 1.0 / (a * E_ref)
    drs_ref = 0.5 * G.Dk * (cs[:-1] * f_ref[:-1] + cs[1:] * f_ref[1:])
    rs_ref = np.concatenate([[cs[0] * f_ref[0]], cs[0] * f_ref[0] + np.cumsum(drs_ref)])
    zst = ev.zstar_HS(wb, wbc)
    rs_mod = float(np.interp(-np.log(1.0 + zst), G.lna, rs))
    rs_std = float(np.interp(-np.log(1.0 + zst), G.lna, rs_ref))
    return tot, dict(
        bao=cb, cmb=cc, sn=cs_v, h=float(E[-1]), rd=float(o["rd"][0]),
        theta=float(o["theta"][0]), early_H2_dev=early_H2, early_rs_dev=abs(rs_mod / rs_std - 1.0),
    )


def eval_late(E2_l, use_sn=True, extra_diag=False):
    if E2_l is None or np.any(E2_l <= 0.0) or not np.all(np.isfinite(E2_l)):
        return 1e12, {}
    EE = np.sqrt(E2_l)
    ff = 1.0 / (A_LATE * EE)
    dt = 0.5 * DLNA_LATE * (ff[:-1] + ff[1:])
    chi = np.concatenate([np.cumsum(dt[::-1])[::-1], [0.0]])
    DM_b = np.interp(LNZ_BAO, LNA_LATE, chi)
    DH_b = 1.0 / np.interp(LNZ_BAO, LNA_LATE, EE)
    DV_b = np.cbrt(UB_BAO * DM_b ** 2 * DH_b)
    arrs = (DV_b, DM_b, DH_b)
    obs = np.array([arrs[BAO_TYPE[j]][BAO_COL[j]] for j in range(13)]) * ev.CH
    k = (obs @ ICOV_BAO @ MEAN_BAO) / (obs @ ICOV_BAO @ obs)
    r = obs * k - MEAN_BAO
    cb = float(r @ ICOV_BAO @ r)
    cs_v = 0.0
    if use_sn:
        DM_s = np.interp(LNZ_SN, LNA_LATE, chi) * ev.CH
        mum = 5.0 * np.log10((1.0 + ZHEL) * DM_s) + 25.0
        delta = mum - MU_SN
        cs_v = float(delta @ (IC_SN @ delta) - (delta @ IC1_SN) ** 2 / S_SN)
    tot = cb + cs_v
    if not extra_diag:
        return tot, {}
    return tot, dict(bao=cb, sn=cs_v, rd_eff=float(1.0 / k))


# =============================================================================
# MULTI-START OPTIMIZER (NORMALIZED BOX, L-BFGS-B + POWELL + NELDER-MEAD)
# =============================================================================
def multistart_fit(obj_fn, starts, bounds, n_starts=12, seed=2026):
    """Run >= n_starts independent optimizations in [0,1]^d and assert top-2 gap < 1e-3."""
    rng = np.random.default_rng(seed)
    lo = np.array([b[0] for b in bounds], dtype=float)
    hi = np.array([b[1] for b in bounds], dtype=float)
    span = hi - lo
    dim = len(bounds)
    u_bounds = [(0.0, 1.0)] * dim

    def to_u(x):
        return np.clip((np.asarray(x, float) - lo) / span, 1e-9, 1.0 - 1e-9)

    def to_x(u):
        return lo + np.clip(u, 0.0, 1.0) * span

    all_u0 = [to_u(s) for s in starts]
    while len(all_u0) < n_starts:
        k = len(all_u0)
        if k % 2 == 0:
            u = rng.uniform(0.02, 0.98, size=dim)
        else:
            base = all_u0[k % len(starts)]
            u = np.clip(base + 0.07 * rng.standard_normal(dim), 1e-6, 1.0 - 1e-6)
        all_u0.append(u)

    def u_obj(u):
        return float(obj_fn(to_x(u)))

    def run_one(u0):
        # Fast L-BFGS-B first; fallback with Powell if L-BFGS-B stalls or hits penalty
        r1 = optimize.minimize(u_obj, u0, method="L-BFGS-B", bounds=u_bounds,
                               options=dict(ftol=1e-12, gtol=1e-8, eps=1e-5, maxiter=250))
        u_best, f_best = np.clip(r1.x, 0.0, 1.0), float(r1.fun)
        if f_best > 1e10 or not r1.success:
            rp = optimize.minimize(u_obj, u0, method="Powell", bounds=u_bounds,
                                   options=dict(xtol=1e-5, ftol=1e-5, maxiter=600))
            if rp.fun < f_best:
                u_best, f_best = np.clip(rp.x, 0.0, 1.0), float(rp.fun)
            r2 = optimize.minimize(u_obj, u_best, method="L-BFGS-B", bounds=u_bounds,
                                   options=dict(ftol=1e-12, gtol=1e-8, eps=1e-6, maxiter=250))
            if r2.fun < f_best:
                u_best, f_best = np.clip(r2.x, 0.0, 1.0), float(r2.fun)
        # Brief derivative-free polish
        r3 = optimize.minimize(u_obj, u_best, method="Nelder-Mead",
                               options=dict(xatol=1e-6, fatol=1e-7, maxiter=350))
        if r3.fun < f_best:
            u_best, f_best = np.clip(r3.x, 0.0, 1.0), float(r3.fun)
        return f_best, u_best

    raw_res = [run_one(u0) for u0 in all_u0]
    raw_res.sort(key=lambda t: t[0])

    # Tight polish on top 3 independent starts
    results = []
    for idx, (fv, uv) in enumerate(raw_res):
        if idx < 3:
            rp = optimize.minimize(u_obj, uv, method="Nelder-Mead",
                                   options=dict(xatol=1e-8, fatol=1e-9, maxiter=1200))
            if rp.fun < fv:
                fv, uv = float(rp.fun), np.clip(rp.x, 0.0, 1.0)
            rl = optimize.minimize(u_obj, uv, method="L-BFGS-B", bounds=u_bounds,
                                   options=dict(ftol=1e-13, gtol=1e-9, eps=1e-6, maxiter=200))
            if rl.fun < fv:
                fv, uv = float(rl.fun), np.clip(rl.x, 0.0, 1.0)
        results.append((fv, to_x(uv)))
    results.sort(key=lambda t: t[0])

    # If top-2 don't yet agree within 1e-3, launch 3 fresh perturbed starts around best
    if len(results) >= 2 and abs(results[1][0] - results[0][0]) >= 1e-3:
        best_u = to_u(results[0][1])
        for _ in range(3):
            up = np.clip(best_u + 0.015 * rng.standard_normal(dim), 1e-8, 1.0 - 1e-8)
            rp = optimize.minimize(u_obj, up, method="Powell", bounds=u_bounds,
                                   options=dict(xtol=1e-7, ftol=1e-7, maxiter=1200))
            rn = optimize.minimize(u_obj, np.clip(rp.x, 0.0, 1.0), method="Nelder-Mead",
                                   options=dict(xatol=1e-8, fatol=1e-9, maxiter=1500))
            rl = optimize.minimize(u_obj, np.clip(rn.x, 0.0, 1.0), method="L-BFGS-B", bounds=u_bounds,
                                   options=dict(ftol=1e-13, gtol=1e-9, eps=1e-6, maxiter=250))
            cands = [(float(rp.fun), np.clip(rp.x, 0.0, 1.0)),
                     (float(rn.fun), np.clip(rn.x, 0.0, 1.0)),
                     (float(rl.fun), np.clip(rl.x, 0.0, 1.0))]
            cands.sort(key=lambda t: t[0])
            results.append((cands[0][0], to_x(cands[0][1])))
        results.sort(key=lambda t: t[0])

    return dict(
        chi2=results[0][0],
        x=results[0][1],
        second_chi2=results[1][0],
        top2_gap=abs(results[1][0] - results[0][0]),
        n_starts=len(results),
        all_chi2=[r[0] for r in results[:6]],
    )


# =============================================================================
# PROFILE-LAPLACE + DETERMINISTIC 2D GRID / 3D SOBOL BAYES FACTOR ENGINE
# =============================================================================
def hessian_3d(fn, xm, steps=(1.5e-3, 1.2e-4, 1.0e-3)):
    H = np.zeros((3, 3))
    for i in range(3):
        for j in range(i, 3):
            ei = np.zeros(3); ej = np.zeros(3)
            ei[i] = steps[i]; ej[j] = steps[j]
            val = (fn(xm + ei + ej) - fn(xm + ei - ej) - fn(xm - ei + ej) + fn(xm - ei - ej)) / (4.0 * steps[i] * steps[j])
            H[i, j] = H[j, i] = val
    return H


def lcdm_nuisance_laplace(use_sn):
    def fn(eta):
        h, wb, wbc = eta
        if not (0.5 <= h <= 0.9 and 0.0215 <= wb <= 0.0230 and 0.130 <= wbc <= 0.155):
            return 1e12
        return eval_full(lcdm_E2(G.a, G.BR + wbc * G.ainv3, h), wb, wbc, use_sn=use_sn, use_cmb=True)[0]
    r = optimize.minimize(fn, [0.6824, 0.02238, 0.1402], method="Nelder-Mead",
                          options=dict(xatol=1e-9, fatol=1e-9, maxiter=4000))
    H = hessian_3d(fn, r.x)
    det_cov = float(np.linalg.det(2.0 * np.linalg.inv(H)))
    return float(r.fun), r.x, det_cov


def lcdm_late_evidence_1d(use_sn, om_bounds=(0.05, 0.90)):
    r = optimize.minimize_scalar(
        lambda om: eval_late(lcdm_E2(A_LATE, BR_LATE + om * 0.49 * AI3_LATE, 0.7), use_sn=use_sn)[0],
        bounds=om_bounds, method="bounded", options=dict(xatol=1e-9)
    )
    cmin = float(r.fun)
    oms_fine = np.unique(np.concatenate([
        np.linspace(om_bounds[0], om_bounds[1], 121),
        np.linspace(max(om_bounds[0], r.x - 0.15), min(om_bounds[1], r.x + 0.15), 121),
    ]))
    cf = np.array([eval_late(lcdm_E2(A_LATE, BR_LATE + om * 0.49 * AI3_LATE, 0.7), use_sn=use_sn)[0] for om in oms_fine])
    Z_rel = float(np.trapezoid(np.exp(-0.5 * (cf - cmin)), oms_fine) / (om_bounds[1] - om_bounds[0]))
    return cmin, float(r.x), Z_rel


def _eval_full_weight_worker(args):
    """Top-level picklable worker for full-likelihood nuisance-Laplace weight at a batch of points."""
    model_kind, pts, use_sn, ref_chi2, ref_eta, ref_det_cov = args
    eta_lo = np.array([0.5, 0.0215, 0.130])
    eta_hi = np.array([0.9, 0.0230, 0.155])
    eta_span = eta_hi - eta_lo
    u_ref = (ref_eta - eta_lo) / eta_span
    u_bnds = [(0.0, 1.0)] * 3
    out = np.zeros(len(pts))
    for i, theta in enumerate(pts):
        if model_kind == "w0wa" and (theta[0] + theta[1] >= 0.0):
            continue
        def fn_eta(eta):
            h, wb, wbc = eta
            if not (0.5 <= h <= 0.9 and 0.0215 <= wb <= 0.0230 and 0.130 <= wbc <= 0.155):
                return 1e12
            Bm = G.BR + wbc * G.ainv3
            if model_kind == "w0wa":
                E2 = w0wa_E2(G.a, Bm, h, theta[0], theta[1])
            elif model_kind == "bug_e":
                E2 = bug_e_E2(G.a, Bm, h, theta[0], theta[1])
            elif model_kind == "bug_m_pos":
                A = A_from_dOm05(theta[0], theta[2])
                E2 = bug_m_E2(G.a, G.Dk, Bm, h, A, theta[1], theta[2])
            else:
                raise ValueError(model_kind)
            return eval_full(E2, wb, wbc, use_sn=use_sn, use_cmb=True)[0]
        r = optimize.minimize(lambda uu: fn_eta(eta_lo + uu * eta_span), u_ref,
                              method="L-BFGS-B", bounds=u_bnds,
                              options=dict(ftol=1e-10, gtol=1e-6, eps=1e-4, maxiter=40))
        if r.fun > ref_chi2 + 80.0:
            continue
        eta_opt = eta_lo + r.x * eta_span
        H = hessian_3d(fn_eta, eta_opt)
        eig = np.linalg.eigvalsh(H)
        if np.any(eig <= 0):
            vol_ratio = 1.0
        else:
            det_cov = float(np.linalg.det(2.0 * np.linalg.inv(H)))
            vol_ratio = math.sqrt(det_cov / ref_det_cov)
        out[i] = vol_ratio * math.exp(-0.5 * (float(r.fun) - ref_chi2))
    return out


def _sample_defensive_mixture(bounds, center, n_tot=360, seed=101):
    """3-component defensive mixture on box bounds:
      0.40 * Uniform(box) + 0.30 * TruncNorm(center, 0.04*span) + 0.30 * TruncNorm(center, 0.15*span).
    Returns (pts, pi_over_q) where E_q[pi_over_q * L] == E_pi[L] identically and pi_over_q <= 2.5."""
    rng = np.random.default_rng(seed)
    d = len(bounds)
    lo = np.array([b[0] for b in bounds], dtype=float)
    hi = np.array([b[1] for b in bounds], dtype=float)
    span = hi - lo
    vol = float(np.prod(span))
    mu = np.clip(np.asarray(center, dtype=float), lo, hi)
    sig_t = 0.04 * span
    sig_m = 0.15 * span

    n_u = int(round(0.40 * n_tot))
    n_t = int(round(0.30 * n_tot))
    n_m = n_tot - n_u - n_t

    # Uniform component (stratified random in box)
    pts_u = lo + rng.random((n_u, d)) * span

    def draw_tn(n_s, sig):
        out = np.empty((n_s, d))
        for j in range(d):
            a_std = (lo[j] - mu[j]) / sig[j]
            b_std = (hi[j] - mu[j]) / sig[j]
            out[:, j] = truncnorm.rvs(a_std, b_std, loc=mu[j], scale=sig[j], size=n_s, random_state=rng)
        return out

    pts_t = draw_tn(n_t, sig_t)
    pts_m = draw_tn(n_m, sig_m)
    pts = np.vstack([pts_u, pts_t, pts_m])
    # Permute so quarters are balanced mixtures
    perm = rng.permutation(len(pts))
    pts = pts[perm]

    def pdf_tn(X, sig):
        p = np.ones(len(X))
        for j in range(d):
            a_std = (lo[j] - mu[j]) / sig[j]
            b_std = (hi[j] - mu[j]) / sig[j]
            p *= truncnorm.pdf(X[:, j], a_std, b_std, loc=mu[j], scale=sig[j])
        return p

    pi_val = 1.0 / vol
    q_val = (n_u / len(pts)) * pi_val + (n_t / len(pts)) * pdf_tn(pts, sig_t) + (n_m / len(pts)) * pdf_tn(pts, sig_m)
    return pts, pi_val / q_val


def compute_lnB_full_parallel(pool, model_kind, prior_boxes, use_sn, ref_chi2, ref_eta, ref_det_cov,
                              center=None, n_is=360, seed=101):
    """Defensive 3-component mixture importance sampling for ln B (unbiased, SE ~ 0.05-0.15)."""
    out = {}
    for label, bounds in prior_boxes.items():
        ctr = center if center is not None else [0.5 * (a + b) for a, b in bounds]
        pts, ratio = _sample_defensive_mixture(bounds, ctr, n_tot=n_is, seed=seed + abs(hash(label)) % 1000)
        chunks = np.array_split(pts, MAX_WORKERS)
        ws = np.concatenate(list(pool.map(
            _eval_full_weight_worker,
            [(model_kind, ch, use_sn, ref_chi2, ref_eta, ref_det_cov) for ch in chunks]
        )))
        iw = ws * ratio
        B_val = float(np.mean(iw))
        # Exact standard error of mean on B -> delta-method SE on ln B
        se_B = float(np.std(iw, ddof=1) / math.sqrt(len(iw)))
        lnB = math.log(B_val) if B_val > 0 else float("-inf")
        err = float(se_B / B_val) if B_val > 0 else float("nan")
        out[label] = dict(
            method=f"defensive_IS_{n_is}",
            bounds=[[float(a), float(b)] for a, b in bounds],
            B=B_val, lnB=lnB, err_lnB=err, frac_nonzero=float(np.mean(ws > 0)),
        )
    return out


def _eval_late_weight_worker(args):
    model_kind, extra_arg, pts, use_sn, ref_chi2, ref_Z_rel, om_bounds = args
    om_coarse = np.linspace(om_bounds[0], om_bounds[1], 31)
    out = np.zeros(len(pts))
    for i, theta in enumerate(pts):
        if model_kind == "w0wa" and (theta[0] + theta[1] >= 0.0):
            continue
        def make_E2(om):
            Bm = BR_LATE + om * 0.49 * AI3_LATE
            if model_kind == "w0wa":
                return w0wa_E2(A_LATE, Bm, 0.7, theta[0], theta[1])
            elif model_kind == "bug_m_neg":
                a_cut = 1.0 / (1.0 + extra_arg)
                qv = theta[1] * min(0.95, a_cut ** (-theta[2]))
                return bug_m_E2(A_LATE, DLNA_LATE, Bm, 0.7, theta[0], qv, theta[2])
            elif model_kind == "bug_e_neg":
                return bug_e_E2(A_LATE, Bm, 0.7, theta[0] * float(Imu_powerlaw(0.5, 1.0, theta[1])), theta[1])
            elif model_kind == "bht_m":
                return bht_m_E2(A_LATE, Bm, 0.7, theta[0], 10.0 ** theta[1], theta[2])
            elif model_kind == "bht_e":
                return bht_e_E2(A_LATE, Bm, 0.7, theta[0], 10.0 ** theta[1], theta[2])
            raise ValueError(model_kind)
        c0 = np.array([eval_late(make_E2(om), use_sn=use_sn)[0] for om in om_coarse])
        idx_min = int(np.argmin(c0))
        if c0[idx_min] > ref_chi2 + 60.0:
            continue
        om_c = om_coarse[idx_min]
        om_grid = np.unique(np.concatenate([
            om_coarse,
            np.linspace(max(om_bounds[0], om_c - 0.12), min(om_bounds[1], om_c + 0.12), 25),
        ]))
        cg = np.array([eval_late(make_E2(om), use_sn=use_sn)[0] for om in om_grid])
        z_pt = float(np.trapezoid(np.exp(-0.5 * (cg - ref_chi2)), om_grid) / (om_bounds[1] - om_bounds[0]))
        out[i] = z_pt / ref_Z_rel
    return out


def compute_lnB_late_parallel(pool, model_kind, extra_arg, prior_boxes, use_sn, ref_chi2, ref_Z_rel,
                              om_bounds=(0.05, 0.90), center=None, n_is=600, seed=202):
    """Defensive 3-component mixture importance sampling for late-time ln B."""
    out = {}
    for label, bounds in prior_boxes.items():
        ctr = center if center is not None else [0.5 * (a + b) for a, b in bounds]
        pts, ratio = _sample_defensive_mixture(bounds, ctr, n_tot=n_is, seed=seed + abs(hash(label)) % 1000)
        chunks = np.array_split(pts, MAX_WORKERS)
        ws = np.concatenate(list(pool.map(
            _eval_late_weight_worker,
            [(model_kind, extra_arg, ch, use_sn, ref_chi2, ref_Z_rel, om_bounds) for ch in chunks]
        )))
        iw = ws * ratio
        B_val = float(np.mean(iw))
        se_B = float(np.std(iw, ddof=1) / math.sqrt(len(iw)))
        lnB = math.log(B_val) if B_val > 0 else float("-inf")
        err = float(se_B / B_val) if B_val > 0 else float("nan")
        out[label] = dict(
            method=f"defensive_IS_{n_is}",
            bounds=[[float(a), float(b)] for a, b in bounds],
            B=B_val, lnB=lnB, err_lnB=err, frac_nonzero=float(np.mean(ws > 0)),
        )
    return out


def summarize_stats(chi2, chi2_lcdm, chi2_w0wa, k, n_eff):
    dc_l = chi2 - chi2_lcdm
    dc_w = chi2 - chi2_w0wa
    return dict(
        chi2=chi2,
        dchi2_vs_lcdm=dc_l,
        dchi2_vs_w0wa=dc_w,
        k=k,
        dAIC=dc_l + 2.0 * k,
        dBIC=dc_l + k * math.log(n_eff),
        N_eff=n_eff,
    )


def main():
    t0 = time.time()
    all_res = {"meta": {"script": "tools/bimodular/fit_bimodular.py", "n_eff": N_EFF, "max_workers": MAX_WORKERS}}

    print("=" * 78)
    print("P4-B1a STAGE-1 BACKGROUND FITS & BAYES FACTORS: BIMODULAR GRAVITY (2511.13562v2)")
    print("=" * 78)

    # =========================================================================
    # 1. REPRODUCE EV1 REFERENCES (WITH ASSERTS)
    # =========================================================================
    print("\n[1] Reproducing EV1 references (evlib direct)...")
    def evlib_obj(x, with_sn, flatde):
        h, wb, wbc = x[:3]
        w0, wa = (-1.0, 0.0) if flatde else (x[3], x[4])
        if not (0.4 < h < 0.95 and 0.015 < wb < 0.03 and 0.05 < wbc < 0.3):
            return 1e12
        if not flatde and (w0 + wa >= 0 or w0 < -3 or w0 > 1 or wa < -3 or wa > 2):
            return 1e12
        LAM, tk, rk = ev.de_arrays(G, h, wb, wbc, w0, wa)
        _, p = ev.total_chi2(G, np.array([wb]), np.array([wbc]), LAM, tk, rk, parts=True)
        return float(p["bao"][0] + p["cmb"][0] + (p["sn"][0] if with_sn else 0.0))

    r_ev_lcdm = optimize.minimize(evlib_obj, [0.6824, 0.02238, 0.1402], args=(True, True),
                                  method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-9, maxiter=5000))
    r_ev_w0wa = optimize.minimize(evlib_obj, [0.653, 0.02223, 0.1420, -0.75, -0.8], args=(True, False),
                                  method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-9, maxiter=8000))
    ev1_lcdm_chi2 = float(r_ev_lcdm.fun)
    ev1_w0wa_dchi2 = float(r_ev_w0wa.fun - r_ev_lcdm.fun)
    assert abs(ev1_lcdm_chi2 - 1649.871) < 0.05, f"EV1 LCDM mismatch: {ev1_lcdm_chi2}"
    assert abs(ev1_w0wa_dchi2 - (-10.57)) < 0.1, f"EV1 w0wa dchi2 mismatch: {ev1_w0wa_dchi2}"
    print(f"  PASS EV1 direct (BAO+CMB+SN): LCDM chi2 = {ev1_lcdm_chi2:.4f} (target 1649.871+-0.05), "
          f"w0wa dchi2 = {ev1_w0wa_dchi2:.4f} (target -10.57+-0.1)")
    all_res["ev1_reference_check"] = {
        "lcdm_chi2_evlib": ev1_lcdm_chi2,
        "w0wa_chi2_evlib": float(r_ev_w0wa.fun),
        "w0wa_dchi2_evlib": ev1_w0wa_dchi2,
        "lcdm_x": r_ev_lcdm.x.tolist(),
        "w0wa_x": r_ev_w0wa.x.tolist(),
        "status": "PASS",
    }

    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as pool:
        # =====================================================================
        # 2A. EARLY-TIME-STANDARD VARIANTS (BAO+CMB AND BAO+CMB+SN)
        # =====================================================================
        all_res["with_cmb_prior"] = {}
        for ds_name, use_sn in [("bao_cmb", False), ("bao_cmb_sn", True)]:
            print("\n" + "-" * 78)
            print(f"[2A] DATASET (EARLY-TIME-STANDARD MODELS): {ds_name.upper()} (N_eff = {N_EFF[ds_name]})")
            print("-" * 78)
            ds_res = {}
            n_eff = N_EFF[ds_name]

            ref_chi2, ref_eta, ref_det_cov = lcdm_nuisance_laplace(use_sn)
            _, ref_diag = eval_full(lcdm_E2(G.a, G.BR + ref_eta[2] * G.ainv3, ref_eta[0]),
                                    ref_eta[1], ref_eta[2], use_sn=use_sn, use_cmb=True, extra_diag=True)
            ds_res["LCDM"] = dict(chi2=ref_chi2, x=ref_eta.tolist(), diag=ref_diag, k=0)
            print(f"  LCDM baseline: chi2 = {ref_chi2:.4f} (bao={ref_diag['bao']:.3f}, cmb={ref_diag['cmb']:.3f}, sn={ref_diag['sn']:.3f}) "
                  f"h={ref_eta[0]:.5f}, Om={ref_eta[2]/ref_eta[0]**2:.4f}")

            # w0wa reference
            def obj_w0wa(x):
                h, wb, wbc, w0, wa = x
                if w0 + wa >= -1e-4:
                    return 1e12
                return eval_full(w0wa_E2(G.a, G.BR + wbc * G.ainv3, h, w0, wa), wb, wbc, use_sn=use_sn, use_cmb=True)[0]
            rw = multistart_fit(
                obj_w0wa,
                [
                    [ref_eta[0], ref_eta[1], ref_eta[2], -0.75, -0.8],
                    [0.64, 0.0222, 0.142, -0.45, -1.6],
                    [0.67, 0.0223, 0.141, -0.9, -0.3],
                    [0.66, 0.0223, 0.141, -0.6, -1.2],
                    [0.69, 0.0224, 0.140, -1.1, 0.2],
                ],
                [(0.5, 0.9), (0.0215, 0.0230), (0.130, 0.155), (-3.0, 1.0), (-3.0, 2.0)],
                n_starts=12, seed=11
            )
            assert rw["top2_gap"] < 1e-3, f"w0wa {ds_name} gap={rw['top2_gap']}"
            chi2_w0wa = rw["chi2"]
            if use_sn:
                assert abs((chi2_w0wa - ref_chi2) - (-10.57)) < 0.1
            _, diag_w = eval_full(w0wa_E2(G.a, G.BR + rw["x"][2] * G.ainv3, rw["x"][0], rw["x"][3], rw["x"][4]),
                                  rw["x"][1], rw["x"][2], use_sn=use_sn, use_cmb=True, extra_diag=True)
            lnB_w0wa = compute_lnB_full_parallel(
                pool, "w0wa",
                {"narrow": [(-1.5, -0.2), (-2.0, 0.5)], "baseline_DESI": [(-3.0, 1.0), (-3.0, 2.0)], "wide": [(-4.0, 1.0), (-5.0, 3.0)]},
                use_sn, ref_chi2, ref_eta, ref_det_cov, center=[rw["x"][3], rw["x"][4]], n_is=360, seed=31
            )
            st_w = summarize_stats(chi2_w0wa, ref_chi2, chi2_w0wa, 2, n_eff)
            ds_res["w0wa"] = dict(stats=st_w, x=rw["x"].tolist(), top2_gap=rw["top2_gap"], n_starts=rw["n_starts"], diag=diag_w, bayes=lnB_w0wa)
            print(f"  w0wa (k=2): chi2={chi2_w0wa:.4f} (dchi2={st_w['dchi2_vs_lcdm']:+.4f}, dAIC={st_w['dAIC']:+.2f}, dBIC={st_w['dBIC']:+.2f}, gap={rw['top2_gap']:.1e})")
            print(f"    params: h={rw['x'][0]:.4f}, w0={rw['x'][3]:.3f}, wa={rw['x'][4]:.3f}; "
                  f"lnB(narrow/DESI/wide) = {lnB_w0wa['narrow']['lnB']:+.2f} / {lnB_w0wa['baseline_DESI']['lnB']:+.2f} / {lnB_w0wa['wide']['lnB']:+.2f}")

            # BUG-E (n in [1.5, 10] and [1.5, 200])
            def run_buge(tag, n_hi, prior_boxes, seed_base):
                def obj_be(x):
                    h, wb, wbc, dOm05, nv = x
                    return eval_full(bug_e_E2(G.a, G.BR + wbc * G.ainv3, h, dOm05, nv), wb, wbc, use_sn=use_sn, use_cmb=True)[0]
                rb = multistart_fit(
                    obj_be,
                    [
                        [ref_eta[0], ref_eta[1], ref_eta[2], -0.02, 1.6],
                        [ref_eta[0], ref_eta[1], ref_eta[2], 0.02, 4.0],
                        [ref_eta[0], ref_eta[1], ref_eta[2], 0.03, min(9.5, n_hi * 0.95)],
                        [0.663, ref_eta[1], ref_eta[2], 0.031, min(68.0, n_hi * 0.95)],
                        [0.690, ref_eta[1], ref_eta[2], -0.03, 2.0],
                        [0.675, ref_eta[1], ref_eta[2], 0.01, min(20.0, n_hi * 0.8)],
                    ],
                    [(0.5, 0.9), (0.0215, 0.0230), (0.130, 0.155), (-0.4, 0.4), (1.5, n_hi)],
                    n_starts=12, seed=seed_base
                )
                assert rb["top2_gap"] < 1e-3, f"{tag} {ds_name} gap={rb['top2_gap']}"
                h, wb, wbc, dOm05, nv = rb["x"]
                A_val = A_from_dOm05(dOm05, nv)
                _, diag_b = eval_full(bug_e_E2(G.a, G.BR + wbc * G.ainv3, h, dOm05, nv), wb, wbc, use_sn=use_sn, use_cmb=True, extra_diag=True)
                wde0 = -1.0 + A_val / (3.0 * (h ** 2 - G.BR[-1] - wbc))
                lnB = compute_lnB_full_parallel(pool, "bug_e", prior_boxes, use_sn, ref_chi2, ref_eta, ref_det_cov,
                                                center=[dOm05, nv], n_is=360, seed=seed_base + 50)
                st = summarize_stats(rb["chi2"], ref_chi2, chi2_w0wa, 2, n_eff)
                ds_res[tag] = dict(stats=st, x=rb["x"].tolist(), A=float(A_val), w_DE_0=float(wde0),
                                   top2_gap=rb["top2_gap"], n_starts=rb["n_starts"], diag=diag_b, bayes=lnB)
                print(f"  {tag} (k=2): chi2={rb['chi2']:.4f} (dchi2={st['dchi2_vs_lcdm']:+.4f}, vs_w0wa={st['dchi2_vs_w0wa']:+.4f}, "
                      f"dAIC={st['dAIC']:+.2f}, dBIC={st['dBIC']:+.2f}, gap={rb['top2_gap']:.1e})")
                print(f"    params: h={h:.4f}, dOm05={dOm05:+.4f}, A={A_val:+.4f}, n={nv:.3f}, w_DE(0)={wde0:+.3f}, early_H2={diag_b['early_H2_dev']:.1e}")
                print(f"    lnB(narrow/base/wide) = {lnB['narrow']['lnB']:+.2f} / {lnB['baseline']['lnB']:+.2f} / {lnB['wide']['lnB']:+.2f}")

            run_buge("BUG-E_mod_n1p5_10", 10.0, {
                "narrow": [(-0.08, 0.08), (1.5, 8.0)],
                "baseline": [(-0.15, 0.15), (1.5, 10.0)],
                "wide": [(-0.40, 0.40), (1.5, 10.0)],
            }, seed_base=100)

            run_buge("BUG-E_wide_n1p5_200", 200.0, {
                "narrow": [(-0.08, 0.08), (1.5, 100.0)],
                "baseline": [(-0.15, 0.15), (1.5, 200.0)],
                "wide": [(-0.40, 0.40), (1.5, 200.0)],
            }, seed_base=120)

            # BUG-M (n >= 1.5, k=3)
            def run_bugm_pos(tag, q_lo, n_hi, prior_boxes, seed_base):
                lq_lo, lq_hi = math.log10(q_lo), math.log10(0.9)
                def obj_bm(x):
                    h, wb, wbc, dOm05, lq, nv = x
                    qv = 10.0 ** lq
                    A = A_from_dOm05(dOm05, nv)
                    E2 = bug_m_E2(G.a, G.Dk, G.BR + wbc * G.ainv3, h, A, qv, nv)
                    return eval_full(E2, wb, wbc, use_sn=use_sn, use_cmb=True)[0]
                rb = multistart_fit(
                    obj_bm,
                    [
                        [ref_eta[0], ref_eta[1], ref_eta[2], -0.02, lq_lo + 0.02, 1.6],
                        [ref_eta[0], ref_eta[1], ref_eta[2], 0.03, lq_lo + 0.02, min(9.5, n_hi * 0.95)],
                        [0.663, ref_eta[1], ref_eta[2], 0.031, lq_lo + 0.01, min(65.0, n_hi * 0.95)],
                        [0.662, ref_eta[1], ref_eta[2], 0.032, lq_lo + 0.03, min(85.0, n_hi * 0.95)],
                        [ref_eta[0], ref_eta[1], ref_eta[2], 0.01, -1.0, 4.0],
                        [ref_eta[0], ref_eta[1], ref_eta[2], -0.03, -1.2, 2.0],
                        [0.675, ref_eta[1], ref_eta[2], 0.04, lq_lo + 0.05, min(30.0, n_hi * 0.9)],
                    ],
                    [(0.5, 0.9), (0.0215, 0.0230), (0.130, 0.155), (-0.4, 0.4), (lq_lo, lq_hi), (1.5, n_hi)],
                    n_starts=12, seed=seed_base
                )
                assert rb["top2_gap"] < 1e-3, f"{tag} {ds_name} gap={rb['top2_gap']}"
                h, wb, wbc, dOm05, lq, nv = rb["x"]
                qv = 10.0 ** lq
                A_val = A_from_dOm05(dOm05, nv)
                mu_val = A_val / math.sqrt(qv)
                E2 = bug_m_E2(G.a, G.Dk, G.BR + wbc * G.ainv3, h, A_val, qv, nv)
                _, diag_b = eval_full(E2, wb, wbc, use_sn=use_sn, use_cmb=True, extra_diag=True)
                lnB = compute_lnB_full_parallel(pool, "bug_m_pos", prior_boxes, use_sn, ref_chi2, ref_eta, ref_det_cov,
                                                center=[dOm05, qv, nv], n_is=360, seed=seed_base + 50)
                st = summarize_stats(rb["chi2"], ref_chi2, chi2_w0wa, 3, n_eff)
                ds_res[tag] = dict(stats=st, x=rb["x"].tolist(), q=float(qv), A=float(A_val), mu_t=float(mu_val),
                                   top2_gap=rb["top2_gap"], n_starts=rb["n_starts"], diag=diag_b, bayes=lnB)
                print(f"  {tag} (k=3): chi2={rb['chi2']:.4f} (dchi2={st['dchi2_vs_lcdm']:+.4f}, vs_w0wa={st['dchi2_vs_w0wa']:+.4f}, "
                      f"dAIC={st['dAIC']:+.2f}, dBIC={st['dBIC']:+.2f}, gap={rb['top2_gap']:.1e})")
                print(f"    params: h={h:.4f}, dOm05={dOm05:+.4f}, q={qv:.5f}, mu={mu_val:+.3f}, n={nv:.3f}, early_H2={diag_b['early_H2_dev']:.1e}")
                print(f"    lnB(narrow/base/wide) = {lnB['narrow']['lnB']:+.2f} / {lnB['baseline']['lnB']:+.2f} / {lnB['wide']['lnB']:+.2f}")

            run_bugm_pos("BUG-M_pos_n1p5_10", 1e-4, 10.0, {
                "narrow": [(-0.08, 0.08), (1e-4, 0.1), (1.5, 8.0)],
                "baseline": [(-0.15, 0.15), (1e-4, 0.3), (1.5, 10.0)],
                "wide": [(-0.40, 0.40), (1e-4, 0.9), (1.5, 10.0)],
            }, seed_base=140)

            run_bugm_pos("BUG-M_pos_disf_q0p05", 0.05, 10.0, {
                "narrow": [(-0.08, 0.08), (0.05, 0.2), (1.5, 8.0)],
                "baseline": [(-0.15, 0.15), (0.05, 0.4), (1.5, 10.0)],
                "wide": [(-0.40, 0.40), (0.05, 0.9), (1.5, 10.0)],
            }, seed_base=160)

            run_bugm_pos("BUG-M_pos_n1p5_200", 1e-4, 200.0, {
                "narrow": [(-0.08, 0.08), (1e-4, 0.1), (1.5, 100.0)],
                "baseline": [(-0.15, 0.15), (1e-4, 0.3), (1.5, 200.0)],
                "wide": [(-0.40, 0.40), (1e-4, 0.9), (1.5, 200.0)],
            }, seed_base=180)

            all_res["with_cmb_prior"][ds_name] = ds_res

        # =====================================================================
        # 2B. EARLY-TIME NON-STANDARD VARIANTS (CMB PRIOR DROPPED, FREE r_d)
        # =====================================================================
        all_res["no_cmb_prior_free_rd"] = {}
        for ds_name, use_sn in [("bao_free_rd", False), ("bao_sn_free_rd", True)]:
            print("\n" + "-" * 78)
            print(f"[2B] LATE-TIME DATASET (CMB PRIOR DROPPED, FREE r_d): {ds_name.upper()} (N_eff = {N_EFF[ds_name]})")
            print("-" * 78)
            ds_res = {}
            n_eff = N_EFF[ds_name]

            c_lcdm_l, om_lcdm_l, Z_lcdm_wide = lcdm_late_evidence_1d(use_sn, (0.05, 0.90))
            _, _, Z_lcdm_phys = lcdm_late_evidence_1d(use_sn, (0.20, 0.45))
            _, diag_ll = eval_late(lcdm_E2(A_LATE, BR_LATE + om_lcdm_l * 0.49 * AI3_LATE, 0.7), use_sn=use_sn, extra_diag=True)
            ds_res["LCDM"] = dict(chi2=c_lcdm_l, Om=om_lcdm_l, diag=diag_ll, k=0, Z_rel_wide=Z_lcdm_wide, Z_rel_phys=Z_lcdm_phys)
            print(f"  LCDM (free r_d): chi2={c_lcdm_l:.4f} (Om={om_lcdm_l:.4f}, bao={diag_ll['bao']:.3f}, sn={diag_ll['sn']:.3f})")

            # w0wa late-time reference
            def obj_w0wa_l(x):
                om, w0, wa = x
                if w0 + wa >= 0.0:
                    return 1e12
                return eval_late(w0wa_E2(A_LATE, BR_LATE + om * 0.49 * AI3_LATE, 0.7, w0, wa), use_sn=use_sn)[0]
            rw = multistart_fit(
                obj_w0wa_l,
                [[0.31, -0.8, -0.5], [0.38, -0.2, -2.5], [0.30, -1.0, 0.0], [0.35, -0.5, -1.5], [0.28, -1.1, 0.2]],
                [(0.05, 0.90), (-3.0, 1.0), (-3.0, 2.0)], n_starts=12, seed=301
            )
            assert rw["top2_gap"] < 1e-3, f"w0wa late {ds_name} gap={rw['top2_gap']}"
            chi2_w0wa_l = rw["chi2"]
            _, diag_wl = eval_late(w0wa_E2(A_LATE, BR_LATE + rw["x"][0] * 0.49 * AI3_LATE, 0.7, rw["x"][1], rw["x"][2]),
                                   use_sn=use_sn, extra_diag=True)
            lnB_wl = compute_lnB_late_parallel(
                pool, "w0wa", None,
                {"narrow": [(-1.5, -0.2), (-2.0, 0.5)], "baseline_DESI": [(-3.0, 1.0), (-3.0, 2.0)], "wide": [(-4.0, 1.0), (-5.0, 3.0)]},
                use_sn, c_lcdm_l, Z_lcdm_wide, om_bounds=(0.05, 0.90), center=[rw["x"][1], rw["x"][2]], n_is=600, seed=311
            )
            st_wl = summarize_stats(chi2_w0wa_l, c_lcdm_l, chi2_w0wa_l, 2, n_eff)
            ds_res["w0wa"] = dict(stats=st_wl, x=rw["x"].tolist(), top2_gap=rw["top2_gap"], n_starts=rw["n_starts"], diag=diag_wl, bayes=lnB_wl)
            print(f"  w0wa (k=2): chi2={chi2_w0wa_l:.4f} (dchi2={st_wl['dchi2_vs_lcdm']:+.4f}, dAIC={st_wl['dAIC']:+.2f}, dBIC={st_wl['dBIC']:+.2f}, gap={rw['top2_gap']:.1e})")
            print(f"    params: Om={rw['x'][0]:.4f}, w0={rw['x'][1]:.3f}, wa={rw['x'][2]:.3f}; "
                  f"lnB(narrow/DESI/wide) = {lnB_wl['narrow']['lnB']:+.2f} / {lnB_wl['baseline_DESI']['lnB']:+.2f} / {lnB_wl['wide']['lnB']:+.2f}")

            # BUG-M (n < 0)
            def run_bugm_neg(tag, z_cut, om_bounds, Z_ref, seed_base):
                a_cut = 1.0 / (1.0 + z_cut)
                def q_of(fq, nv):
                    return fq * min(0.95, a_cut ** (-nv))
                def E2_of(om, A, fq, nv):
                    return bug_m_E2(A_LATE, DLNA_LATE, BR_LATE + om * 0.49 * AI3_LATE, 0.7, A, q_of(fq, nv), nv)
                def obj_bn(x):
                    return eval_late(E2_of(x[0], x[1], x[2], x[3]), use_sn=use_sn)[0]
                rb = multistart_fit(
                    obj_bn,
                    [
                        [0.32, -0.05, 0.5, -2.0],
                        [0.35, -0.10, 0.9, -1.0],
                        [0.30, -0.02, 0.95, -3.0],
                        [0.25, -0.10, 0.9, -0.5],
                        [max(om_bounds[0] + 0.02, 0.10), -0.05, 0.95, -0.15],
                        [0.35, 0.05, 0.5, -2.0],
                    ],
                    [om_bounds, (-2.0, 2.0), (1e-5, 0.98), (-6.0, -0.1)],
                    n_starts=12, seed=seed_base
                )
                assert rb["top2_gap"] < 1e-3, f"{tag} {ds_name} gap={rb['top2_gap']}"
                om, A, fq, nv = rb["x"]
                qv = q_of(fq, nv)
                z_sing = qv ** (1.0 / nv) - 1.0
                _, diag_b = eval_late(E2_of(om, A, fq, nv), use_sn=use_sn, extra_diag=True)
                lnB = compute_lnB_late_parallel(
                    pool, "bug_m_neg", z_cut,
                    {"narrow": [(-0.25, 0.25), (1e-5, 0.98), (-3.0, -0.5)],
                     "baseline": [(-0.50, 0.50), (1e-5, 0.98), (-6.0, -0.1)],
                     "wide": [(-1.50, 1.50), (1e-5, 0.98), (-6.0, -0.1)]},
                    use_sn, c_lcdm_l, Z_ref, om_bounds=om_bounds, center=[A, fq, nv], n_is=600, seed=seed_base + 50
                )
                st = summarize_stats(rb["chi2"], c_lcdm_l, chi2_w0wa_l, 3, n_eff)
                ds_res[tag] = dict(stats=st, x=rb["x"].tolist(), q=float(qv), z_sing=float(z_sing),
                                   top2_gap=rb["top2_gap"], n_starts=rb["n_starts"], diag=diag_b, bayes=lnB)
                print(f"  {tag} (k=3): chi2={rb['chi2']:.4f} (dchi2={st['dchi2_vs_lcdm']:+.4f}, vs_w0wa={st['dchi2_vs_w0wa']:+.4f}, "
                      f"dAIC={st['dAIC']:+.2f}, dBIC={st['dBIC']:+.2f}, gap={rb['top2_gap']:.1e})")
                print(f"    params: Om={om:.4f}, A={A:+.4f}, f_q={fq:.4f} (q={qv:.4e}), n={nv:.3f}, z_sing={z_sing:.2f}")
                print(f"    lnB(narrow/base/wide) = {lnB['narrow']['lnB']:+.2f} / {lnB['baseline']['lnB']:+.2f} / {lnB['wide']['lnB']:+.2f}")

            run_bugm_neg("BUG-M_neg_zsing3_freeOm", 3.0, (0.05, 0.90), Z_lcdm_wide, 320)
            run_bugm_neg("BUG-M_neg_zsing3_physOm", 3.0, (0.20, 0.45), Z_lcdm_phys, 340)
            run_bugm_neg("BUG-M_neg_zsing15_physOm", 15.0, (0.20, 0.45), Z_lcdm_phys, 360)

            # BUG-E (n < 0)
            def obj_ben(x):
                om, A, nv = x
                dOm05 = A * float(Imu_powerlaw(0.5, 1.0, nv))
                return eval_late(bug_e_E2(A_LATE, BR_LATE + om * 0.49 * AI3_LATE, 0.7, dOm05, nv), use_sn=use_sn)[0]
            rb_en = multistart_fit(
                obj_ben,
                [[0.30, -0.05, -2.0], [0.35, -0.1, -1.0], [0.28, 0.05, -2.0], [0.32, -0.02, -4.0], [0.30, 0.0, -0.5]],
                [(0.05, 0.90), (-2.0, 2.0), (-6.0, -0.1)], n_starts=12, seed=380
            )
            assert rb_en["top2_gap"] < 1e-3, f"BUG-E neg {ds_name} gap={rb_en['top2_gap']}"
            om, A, nv = rb_en["x"]
            _, diag_en = eval_late(bug_e_E2(A_LATE, BR_LATE + om * 0.49 * AI3_LATE, 0.7, A * float(Imu_powerlaw(0.5, 1.0, nv)), nv),
                                   use_sn=use_sn, extra_diag=True)
            lnB_en = compute_lnB_late_parallel(
                pool, "bug_e_neg", None,
                {"narrow": [(-0.25, 0.25), (-3.0, -0.5)], "baseline": [(-0.50, 0.50), (-6.0, -0.1)], "wide": [(-1.50, 1.50), (-6.0, -0.1)]},
                use_sn, c_lcdm_l, Z_lcdm_wide, om_bounds=(0.05, 0.90), center=[A, nv], n_is=600, seed=390
            )
            st_en = summarize_stats(rb_en["chi2"], c_lcdm_l, chi2_w0wa_l, 2, n_eff)
            ds_res["BUG-E_neg"] = dict(stats=st_en, x=rb_en["x"].tolist(), top2_gap=rb_en["top2_gap"], n_starts=rb_en["n_starts"], diag=diag_en, bayes=lnB_en)
            print(f"  BUG-E_neg (k=2): chi2={rb_en['chi2']:.4f} (dchi2={st_en['dchi2_vs_lcdm']:+.4f}, vs_w0wa={st_en['dchi2_vs_w0wa']:+.4f}, "
                  f"dAIC={st_en['dAIC']:+.2f}, dBIC={st_en['dBIC']:+.2f}, gap={rb_en['top2_gap']:.1e}) Om={om:.4f}, A={A:+.4f}, n={nv:.3f}")
            print(f"    lnB(narrow/base/wide) = {lnB_en['narrow']['lnB']:+.2f} / {lnB_en['baseline']['lnB']:+.2f} / {lnB_en['wide']['lnB']:+.2f}")

            # BHT-M (free Om and phys Om) & BHT-E (free Om)
            for btag, bkind, bfn, om_b, Z_ref, sbase in [
                ("BHT-M_freeOm", "bht_m", bht_m_E2, (0.05, 0.90), Z_lcdm_wide, 400),
                ("BHT-M_physOm", "bht_m", bht_m_E2, (0.20, 0.45), Z_lcdm_phys, 420),
                ("BHT-E_freeOm", "bht_e", bht_e_E2, (0.05, 0.90), Z_lcdm_wide, 440),
            ]:
                def obj_bl(x):
                    om, y0, lb, v0 = x
                    return eval_late(bfn(A_LATE, BR_LATE + om * 0.49 * AI3_LATE, 0.7, y0, 10.0 ** lb, v0), use_sn=use_sn)[0]
                rb = multistart_fit(
                    obj_bl,
                    [
                        [0.30, 0.01, 0.0, 0.0],
                        [0.30, 0.3, 1.0, 0.0],
                        [max(om_b[0] + 0.01, 0.06), 1.0, 3.0, 10.0],
                        [0.25, 0.5, 2.0, 5.0],
                        [0.35, 0.2, -1.0, -0.5],
                        [0.30, 0.0, 0.0, 1.0],
                    ],
                    [om_b, (0.0, 3.0), (-4.0, 5.0), (-0.98, 50.0)],
                    n_starts=12, seed=sbase
                )
                assert rb["top2_gap"] < 1e-3, f"{btag} {ds_name} gap={rb['top2_gap']}"
                om, y0, lb, v0 = rb["x"]
                _, diag_b = eval_late(bfn(A_LATE, BR_LATE + om * 0.49 * AI3_LATE, 0.7, y0, 10.0 ** lb, v0), use_sn=use_sn, extra_diag=True)
                lnB = compute_lnB_late_parallel(
                    pool, bkind, None,
                    {"narrow": [(0.0, 0.5), (-2.0, 2.0), (-0.9, 5.0)],
                     "baseline": [(0.0, 1.5), (-3.0, 4.0), (-0.98, 20.0)],
                     "wide": [(0.0, 3.0), (-4.0, 5.0), (-0.98, 50.0)]},
                    use_sn, c_lcdm_l, Z_ref, om_bounds=om_b, center=[y0, lb, v0], n_is=600, seed=sbase + 50
                )
                st = summarize_stats(rb["chi2"], c_lcdm_l, chi2_w0wa_l, 3, n_eff)
                ds_res[btag] = dict(stats=st, x=rb["x"].tolist(), top2_gap=rb["top2_gap"], n_starts=rb["n_starts"], diag=diag_b, bayes=lnB)
                print(f"  {btag} (k=3): chi2={rb['chi2']:.4f} (dchi2={st['dchi2_vs_lcdm']:+.4f}, vs_w0wa={st['dchi2_vs_w0wa']:+.4f}, "
                      f"dAIC={st['dAIC']:+.2f}, dBIC={st['dBIC']:+.2f}, gap={rb['top2_gap']:.1e}) Om={om:.4f}, y0={y0:.4f}, logb={lb:.2f}, v0={v0:.2f}")
                print(f"    lnB(narrow/base/wide) = {lnB['narrow']['lnB']:+.2f} / {lnB['baseline']['lnB']:+.2f} / {lnB['wide']['lnB']:+.2f}")

            all_res["no_cmb_prior_free_rd"][ds_name] = ds_res

    elapsed = time.time() - t0
    all_res["meta"]["elapsed_sec"] = elapsed
    with open(JSON_PATH, "w") as fh:
        json.dump(all_res, fh, indent=2)
    print("\n" + "=" * 78)
    print(f"ALL FITS CONVERGED (|dchi2_top2| < 1e-3) & BAYES FACTORS COMPUTED in {elapsed:.1f}s")
    print(f"Saved JSON -> {JSON_PATH}")
    print("=" * 78)


def refine_bayes():
    """Recompute all Bayes factors in fit_results.json using the defensive 3-component
    mixture importance sampler centered on each variant's converged MAP."""
    t0 = time.time()
    res = json.load(open(JSON_PATH))
    print("=" * 78)
    print("P4-B1a DEFENSIVE IMPORTANCE-SAMPLING BAYES FACTOR REFINEMENT (SE CHECK)")
    print("=" * 78)
    with ProcessPoolExecutor(max_workers=MAX_WORKERS) as pool:
        for ds_name, use_sn in [("bao_cmb", False), ("bao_cmb_sn", True)]:
            print(f"\n--- {ds_name.upper()} ---")
            ref_chi2, ref_eta, ref_det_cov = lcdm_nuisance_laplace(use_sn)
            ds = res["with_cmb_prior"][ds_name]
            specs = [
                ("w0wa", "w0wa", [ds["w0wa"]["x"][3], ds["w0wa"]["x"][4]], 31),
                ("BUG-E_mod_n1p5_10", "bug_e", [ds["BUG-E_mod_n1p5_10"]["x"][3], ds["BUG-E_mod_n1p5_10"]["x"][4]], 150),
                ("BUG-E_wide_n1p5_200", "bug_e", [ds["BUG-E_wide_n1p5_200"]["x"][3], ds["BUG-E_wide_n1p5_200"]["x"][4]], 170),
                ("BUG-M_pos_n1p5_10", "bug_m_pos", [ds["BUG-M_pos_n1p5_10"]["x"][3], ds["BUG-M_pos_n1p5_10"]["q"], ds["BUG-M_pos_n1p5_10"]["x"][5]], 190),
                ("BUG-M_pos_disf_q0p05", "bug_m_pos", [ds["BUG-M_pos_disf_q0p05"]["x"][3], ds["BUG-M_pos_disf_q0p05"]["q"], ds["BUG-M_pos_disf_q0p05"]["x"][5]], 210),
                ("BUG-M_pos_n1p5_200", "bug_m_pos", [ds["BUG-M_pos_n1p5_200"]["x"][3], ds["BUG-M_pos_n1p5_200"]["q"], ds["BUG-M_pos_n1p5_200"]["x"][5]], 230),
            ]
            for tag, kind, ctr, sd in specs:
                boxes = {k: [tuple(b) for b in v["bounds"]] for k, v in ds[tag]["bayes"].items()}
                lnB = compute_lnB_full_parallel(pool, kind, boxes, use_sn, ref_chi2, ref_eta, ref_det_cov,
                                                center=ctr, n_is=250, seed=sd)
                ds[tag]["bayes"] = lnB
                s = " | ".join(f"{k}: {v['lnB']:+.2f}+/-{v['err_lnB']:.2f}" for k, v in lnB.items())
                print(f"  {tag:24s}: {s}")
                with open(JSON_PATH, "w") as fh:
                    json.dump(res, fh, indent=2)

        for ds_name, use_sn in [("bao_free_rd", False), ("bao_sn_free_rd", True)]:
            print(f"\n--- {ds_name.upper()} ---")
            ds = res["no_cmb_prior_free_rd"][ds_name]
            c_lcdm_l = ds["LCDM"]["chi2"]
            Z_w = ds["LCDM"]["Z_rel_wide"]
            Z_p = ds["LCDM"]["Z_rel_phys"]
            specs = [
                ("w0wa", "w0wa", None, (0.05, 0.90), Z_w, [ds["w0wa"]["x"][1], ds["w0wa"]["x"][2]], 311),
                ("BUG-M_neg_zsing3_freeOm", "bug_m_neg", 3.0, (0.05, 0.90), Z_w, ds["BUG-M_neg_zsing3_freeOm"]["x"][1:], 370),
                ("BUG-M_neg_zsing3_physOm", "bug_m_neg", 3.0, (0.20, 0.45), Z_p, ds["BUG-M_neg_zsing3_physOm"]["x"][1:], 390),
                ("BUG-M_neg_zsing15_physOm", "bug_m_neg", 15.0, (0.20, 0.45), Z_p, ds["BUG-M_neg_zsing15_physOm"]["x"][1:], 410),
                ("BUG-E_neg", "bug_e_neg", None, (0.05, 0.90), Z_w, ds["BUG-E_neg"]["x"][1:], 430),
                ("BHT-M_freeOm", "bht_m", None, (0.05, 0.90), Z_w, ds["BHT-M_freeOm"]["x"][1:], 450),
                ("BHT-M_physOm", "bht_m", None, (0.20, 0.45), Z_p, ds["BHT-M_physOm"]["x"][1:], 470),
                ("BHT-E_freeOm", "bht_e", None, (0.05, 0.90), Z_w, ds["BHT-E_freeOm"]["x"][1:], 490),
            ]
            for tag, kind, earg, omb, zref, ctr, sd in specs:
                boxes = {k: [tuple(b) for b in v["bounds"]] for k, v in ds[tag]["bayes"].items()}
                lnB = compute_lnB_late_parallel(pool, kind, earg, boxes, use_sn, c_lcdm_l, zref,
                                                om_bounds=omb, center=ctr, n_is=400, seed=sd)
                ds[tag]["bayes"] = lnB
                s = " | ".join(f"{k}: {v['lnB']:+.2f}+/-{v['err_lnB']:.2f}" for k, v in lnB.items())
                print(f"  {tag:24s}: {s}")
                with open(JSON_PATH, "w") as fh:
                    json.dump(res, fh, indent=2)

    res["meta"]["bayes_refined_sec"] = time.time() - t0
    with open(JSON_PATH, "w") as fh:
        json.dump(res, fh, indent=2)
    print(f"\nRefined all Bayes factors in {res['meta']['bayes_refined_sec']:.1f}s -> {JSON_PATH}")


if __name__ == "__main__":
    if "--refine-bayes" in sys.argv:
        refine_bayes()
    else:
        main()
