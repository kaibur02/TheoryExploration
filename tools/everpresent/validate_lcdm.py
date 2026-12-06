#!/usr/bin/env python3
"""Validate the background-only likelihood: LCDM and w0waCDM fits vs published DESI DR2 numbers (arXiv:2503.14738).
  /tmp/cosmo_tools/venv/bin/python tools/everpresent/validate_lcdm.py  > tools/everpresent/validate_lcdm_output.txt"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import optimize
import evlib as ev

g = ev.Grid(6300, a_start=1e-4)
res = {}

def parts(h, wb, wbc, w0=-1.0, wa=0.0):
    LAM, tk, rk = ev.de_arrays(g, h, wb, wbc, w0, wa)
    c, p = ev.total_chi2(g, np.atleast_1d(wb), np.atleast_1d(wbc), LAM, tk, rk, parts=True)
    return c[0], {k: float(v[0]) for k, v in p.items()}

def obj(x, which, with_sn, flatde):
    h, wb, wbc = x[:3]
    w0, wa = (-1.0, 0.0) if flatde else (x[3], x[4])
    if not (0.4 < h < 0.95 and 0.015 < wb < 0.03 and 0.05 < wbc < 0.3): return 1e9
    if not flatde and (w0 + wa >= 0 or w0 < -3 or w0 > 1 or wa < -3 or wa > 2): return 1e9
    LAM, tk, rk = ev.de_arrays(g, h, wb, wbc, w0, wa)
    c, p = ev.total_chi2(g, np.array([wb]), np.array([wbc]), LAM, tk, rk, parts=True)
    t = p['bao'][0] + p['cmb'][0] + (p['sn'][0] if with_sn else 0.0)
    return float(t)

def fit(with_sn, flatde, x0):
    best = None
    for s in range(3):
        xs = np.array(x0) * (1 + (0.0 if s == 0 else 0.02) * np.random.default_rng(s).standard_normal(len(x0)))
        r = optimize.minimize(obj, xs, args=(None, with_sn, flatde), method='Nelder-Mead',
                              options=dict(xatol=1e-8, fatol=1e-7, maxiter=8000, maxfev=8000))
        r = optimize.minimize(obj, r.x, args=(None, with_sn, flatde), method='Nelder-Mead',
                              options=dict(xatol=1e-9, fatol=1e-8, maxiter=8000, maxfev=8000))
        if best is None or r.fun < best.fun: best = r
    return best

# --- 1) BAO only, flat LCDM, r_d free (analytic): compare chi2 = 10.2 (11 dof) and Om = 0.2975+-0.0086
zb, mean, q, icov, cov = ev.load_bao()
def bao_only(Om):
    h = 0.68; wbc = Om * h * h
    LAM, tk, rk = ev.lcdm_arrays(g, h, 0.02223, wbc)
    d = ev.post(g, np.array([0.02223]), np.array([wbc]), LAM, tk, rk)
    o = ev.observables(g, np.array([0.02223]), np.array([wbc]), d)
    obs = o['bao'][0] * o['rd'][0]          # distances in Mpc (rd cancels)
    # dist/rd with free rd: model = obs/rd ; find best 1/rd
    k = (obs @ icov @ mean) / (obs @ icov @ obs)
    r = obs * k - mean
    return float(r @ icov @ r)
r = optimize.minimize_scalar(bao_only, bounds=(0.15, 0.5), method='bounded', options=dict(xatol=1e-9))
Om0 = r.x
# 1-sigma from delta chi2 = 1
f = lambda Om: bao_only(Om) - r.fun - 1.0
lo = optimize.brentq(f, 0.15, Om0); hi = optimize.brentq(f, Om0, 0.6)
print('BAO-only flat LCDM (free rd): Om = %.4f (+%.4f -%.4f)  chi2 = %.3f  [DESI DR2: Om=0.2975+-0.0086, chi2=10.2/(13-2) dof]' % (Om0, hi - Om0, Om0 - lo, r.fun))
res['bao_only'] = dict(Om=Om0, sig_lo=Om0 - lo, sig_hi=hi - Om0, chi2=r.fun)

# --- 2) BAO + (theta*, wb, wbc) CMB prior: LCDM and w0wa  (no SN)
L = fit(False, True, [0.68, 0.02223, 0.14208])
c, p = parts(*L.x)
Om = L.x[2] / L.x[0] ** 2
print('LCDM  BAO+CMBprior: h=%.4f wb=%.5f wbc=%.5f Om=%.4f chi2=%.3f (bao %.3f cmb %.3f)  [published DESI+CMB LCDM: Om=0.3027+-0.0036, H0=68.17+-0.28; BAO chi2 at MAP 12.5 (full CMB)]' % (L.x[0], L.x[1], L.x[2], Om, L.fun, p['bao'], p['cmb']))
res['lcdm_bao_cmb'] = dict(x=list(L.x), Om=Om, chi2=L.fun, parts=p)
W = fit(False, False, list(L.x) + [-0.5, -1.5])
cw, pw = parts(*W.x)
Omw = W.x[2] / W.x[0] ** 2
print('w0wa  BAO+CMBprior: h=%.4f Om=%.4f w0=%.3f wa=%.3f chi2=%.3f  dchi2=%.2f (bao %.3f cmb %.3f)  [published DESI+(th*,wb,wbc)CMB: dchi2_MAP=-8.0; Om=0.353+-0.022, H0=63.7+1.7-2.2, w0=-0.43+-0.22, wa=-1.72+-0.64 (posterior means)]' % (W.x[0], Omw, W.x[3], W.x[4], W.fun, W.fun - L.fun, pw['bao'], pw['cmb']))
res['w0wa_bao_cmb'] = dict(x=list(W.x), Om=Omw, chi2=W.fun, dchi2=W.fun - L.fun)

# --- 3) + SNe (DES-Dovekie, M marginalised)
L2 = fit(True, True, list(L.x))
W2 = fit(True, False, list(W.x))
c2, p2 = parts(*L2.x)
print('LCDM  BAO+CMBprior+SN: h=%.4f wb=%.5f wbc=%.5f Om=%.4f chi2=%.3f (bao %.3f cmb %.3f sn %.3f)' % (L2.x[0], L2.x[1], L2.x[2], L2.x[2] / L2.x[0] ** 2, L2.fun, p2['bao'], p2['cmb'], p2['sn']))
c3, p3 = parts(*W2.x)
print('w0wa  BAO+CMBprior+SN: h=%.4f Om=%.4f w0=%.3f wa=%.3f chi2=%.3f dchi2=%.2f  [DESI+CMB+DESY5 published dchi2_MAP=-21.0 (different SN sample/full CMB)]' % (W2.x[0], W2.x[2] / W2.x[0] ** 2, W2.x[3], W2.x[4], W2.fun, W2.fun - L2.fun))
res['lcdm_all'] = dict(x=list(L2.x), chi2=L2.fun, parts=p2, Om=L2.x[2] / L2.x[0] ** 2)
res['w0wa_all'] = dict(x=list(W2.x), chi2=W2.fun, dchi2=W2.fun - L2.fun, parts=p3)
# sensitivity to the rounded theta* mean
ev.MUC[0] = 0.01041
L3 = fit(False, True, list(L.x)); W3 = fit(False, False, list(W.x))
print('[theta* mean = 0.01041 as printed] LCDM chi2 %.3f, w0wa dchi2 %.2f' % (L3.fun, W3.fun - L3.fun))
res['theta_printed_rounded'] = dict(lcdm=L3.fun, dchi2_w0wa=W3.fun - L3.fun)
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'validate_lcdm.json'), 'w'), indent=1, default=float)
