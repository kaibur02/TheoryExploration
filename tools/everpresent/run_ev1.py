#!/usr/bin/env python3
"""Model-1 everpresent-Lambda: generate histories for one (alpha, chunk), evaluate the background-only likelihood
(DESI DR2 BAO + DES-Dovekie SNe + (theta*, omega_b, omega_bc) CMB prior) with per-history nuisance fit (omega_bc, omega_b).

  OMP_NUM_THREADS=1 /tmp/cosmo_tools/venv/bin/python tools/everpresent/run_ev1.py --alpha 0.01 --nseed 20000 --chunk 0 --out X.npz

Stage A (all completed histories): BAO chi2 + theta* at the CMB-prior mean (x0 = (0.14208, 0.02223)); histories passing a loose
prefilter (|theta*/theta*_0 - 1| < 2 %, chi2_BAO < 150) also get chi2_SN.  Stage B (Newton refinement of the 2 nuisance parameters
with a 6-point quadratic stencil, full recomputation of the history at each trial point) is applied to (i) a random subsample
of completed histories (unbiased Delta chi^2 distribution), and (ii) every history with chi2_BAO+chi2_SN - chi2_LCDM(BAO+SN) < --cut.
"""
import argparse, os, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import evlib as ev

WBC0, WB0 = ev.MUC[2], ev.MUC[1]
SIG = np.array([1.22e-3, 1.46e-4])           # prior sigmas of (omega_bc, omega_b) in the CMB prior (stencil scale)
LCDM_BS = 12.390 + 1634.873                  # LCDM BAO+SN chi2 at its joint minimum (validate_lcdm.json)


def chi2_rows(g, alpha, xi, cols, wbc, wb, s0, parts=False, chunk=400):
    """Recompute histories for given columns of xi at nuisance values (wbc, wb) (arrays len(cols)); chi2 (inf if H^2<0 crash)."""
    m = len(cols)
    out = np.full(m, np.inf); P = np.full((m, 5), np.nan)
    for i in range(0, m, chunk):
        sl = slice(i, min(i + chunk, m))
        r = ev.run_m1(g, alpha, xi[:, cols[sl]], wbc[sl], wb[sl], s0mode=s0)
        s = r['surv']
        if s.size == 0: continue
        c, p = ev.total_chi2(g, wb[sl][s], wbc[sl][s], r['LAM'], r['tau_ks'], r['rs_ks'], parts=True)
        out[np.arange(sl.start, sl.stop)[s]] = c
        P[np.arange(sl.start, sl.stop)[s]] = np.stack([p['bao'], p['cmb'], p['sn'], p['h'], p['theta']], 1)
    return (out, P) if parts else out


def refine(g, alpha, xi, cols, s0, x0=None, iters=4):
    m = len(cols)
    x = np.tile([WBC0, WB0], (m, 1)) if x0 is None else x0.copy()
    d = 0.5 * SIG
    f0 = chi2_rows(g, alpha, xi, cols, x[:, 0], x[:, 1], s0)
    active = np.isfinite(f0)
    def stencil(x):
        pts = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1)]
        F = []
        for a, b in pts:
            F.append(chi2_rows(g, alpha, xi, cols, x[:, 0] + a * d[0], x[:, 1] + b * d[1], s0))
        return F
    def derivs(x, f0):
        fp1, fm1, fp2, fm2, fpp = stencil(x)
        g1 = (fp1 - fm1) / (2 * d[0]); g2 = (fp2 - fm2) / (2 * d[1])
        h11 = (fp1 + fm1 - 2 * f0) / d[0] ** 2; h22 = (fp2 + fm2 - 2 * f0) / d[1] ** 2
        h12 = (fpp - fp1 - fp2 + f0) / (d[0] * d[1])
        return np.stack([g1, g2], 1), np.stack([np.stack([h11, h12], 1), np.stack([h12, h22], 1)], 1)
    for it in range(iters):
        idx = np.where(active)[0]
        if idx.size == 0: break
        sub = cols[idx]
        # recompute stencil only on active rows
        grad = np.full((m, 2), np.nan); hess = np.full((m, 2, 2), np.nan)
        fp = []
        for a, b in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1)]:
            fp.append(chi2_rows(g, alpha, xi, sub, x[idx, 0] + a * d[0], x[idx, 1] + b * d[1], s0))
        fp1, fm1, fp2, fm2, fpp = fp; ff = f0[idx]
        g1 = (fp1 - fm1) / (2 * d[0]); g2 = (fp2 - fm2) / (2 * d[1])
        h11 = (fp1 + fm1 - 2 * ff) / d[0] ** 2; h22 = (fp2 + fm2 - 2 * ff) / d[1] ** 2
        h12 = (fpp - fp1 - fp2 + ff) / (d[0] * d[1])
        step = np.zeros((idx.size, 2))
        for j in range(idx.size):
            H = np.array([[h11[j], h12[j]], [h12[j], h22[j]]]); gg = np.array([g1[j], g2[j]])
            if not (np.all(np.isfinite(H)) and np.all(np.isfinite(gg))):
                active[idx[j]] = False; continue
            w, V = np.linalg.eigh(H); w = np.maximum(np.abs(w), 1e-3 * max(np.abs(w).max(), 1e-12))
            st = -(V @ ((V.T @ gg) / w))
            lim = 4 * SIG; st = np.clip(st, -lim, lim)
            step[j] = st
        for damp in (1.0, 0.5, 0.25):
            xn = x[idx] + damp * step
            fn = chi2_rows(g, alpha, xi, sub, xn[:, 0], xn[:, 1], s0)
            ok = fn < ff
            upd = idx[ok]
            x[upd] = xn[ok]; f0[upd] = fn[ok]
            small = np.abs(damp * step[ok]) < 0.05 * SIG
            active[upd[np.all(small, axis=1)]] = False
            idx_rem = ~ok
            if not idx_rem.any(): break
            idx = idx[idx_rem]; sub = cols[idx]; step = step[idx_rem]; ff = f0[idx]
        else:
            active[idx] = False
    # final stencil for Hessian (Laplace evidence)
    fin = np.isfinite(f0)
    hess = np.full((m, 2, 2), np.nan)
    idx = np.where(fin)[0]
    if idx.size:
        sub = cols[idx]; fp = []
        for a, b in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1)]:
            fp.append(chi2_rows(g, alpha, xi, sub, x[idx, 0] + a * d[0], x[idx, 1] + b * d[1], s0))
        fp1, fm1, fp2, fm2, fpp = fp; ff = f0[idx]
        h11 = (fp1 + fm1 - 2 * ff) / d[0] ** 2; h22 = (fp2 + fm2 - 2 * ff) / d[1] ** 2
        h12 = (fpp - fp1 - fp2 + ff) / (d[0] * d[1])
        hess[idx, 0, 0] = h11; hess[idx, 1, 1] = h22; hess[idx, 0, 1] = hess[idx, 1, 0] = h12
    return x, f0, hess


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--alpha', type=float, required=True)
    ap.add_argument('--nseed', type=int, default=10000)
    ap.add_argument('--chunk', type=int, default=0)
    ap.add_argument('--batch', type=int, default=2500)
    ap.add_argument('--ntot', type=int, default=6300)
    ap.add_argument('--astart', type=float, default=1e-4)
    ap.add_argument('--s0', default='zero')
    ap.add_argument('--subsample', type=int, default=300, help='completed histories per batch for unbiased refined Delta chi2')
    ap.add_argument('--cut', type=float, default=150.0)
    ap.add_argument('--out', required=True)
    ap.add_argument('--key', type=int, default=20261207)
    a = ap.parse_args()
    g = ev.Grid(a.ntot, a_start=a.astart)
    t0 = time.time()
    n_gen = n_comp = 0
    cand = dict(id=[], x=[], chi2=[], hess=[], parts=[])
    sub = dict(id=[], x=[], chi2=[], hess=[], parts=[])
    stageA_bao = []          # chi2_BAO at x0 for all completed (histogram)
    for b in range(a.nseed // a.batch):
        xi = np.random.default_rng([a.key, a.chunk, b]).standard_normal((g.Kp + 1, a.batch))
        r = ev.run_m1(g, a.alpha, xi, np.full(a.batch, WBC0), np.full(a.batch, WB0), s0mode=a.s0)
        surv = r['surv']; n_gen += a.batch; n_comp += surv.size
        if surv.size == 0: continue
        keep = []
        for i in range(0, surv.size, 500):
            sl = slice(i, min(i + 500, surv.size))
            d = ev.post(g, np.full(sl.stop - sl.start, WB0), np.full(sl.stop - sl.start, WBC0), r['LAM'][sl], r['tau_ks'][sl], r['rs_ks'][sl])
            o = ev.observables(g, np.full(sl.stop - sl.start, WB0), np.full(sl.stop - sl.start, WBC0), d)
            cb = ev.chi2_bao(o)
            stageA_bao.append(cb)
            ok = (np.abs(o['theta'] / ev.MUC[0] - 1) < 0.02) & (cb < 150)
            if ok.any():
                dd = {k: v[ok] for k, v in d.items()}
                cs = ev.chi2_sn(g, dd, o['tau0'][ok])
                good = (cb[ok] + cs - LCDM_BS) < a.cut + 100
                keep.extend(list(surv[sl][np.where(ok)[0][good]]))
        keep = np.array(keep, dtype=int)
        rng = np.random.default_rng([a.key, a.chunk, b, 99])
        subs = rng.choice(surv, size=min(a.subsample, surv.size), replace=False) if a.subsample else np.array([], int)
        for tag, cols in (('cand', keep), ('sub', subs)):
            if cols.size == 0: continue
            x, f, H = refine(g, a.alpha, xi, cols, a.s0)
            _, P = chi2_rows(g, a.alpha, xi, cols, x[:, 0], x[:, 1], a.s0, parts=True)
            D = cand if tag == 'cand' else sub
            D['id'].append(np.stack([np.full(cols.size, b), cols], 1)); D['x'].append(x); D['chi2'].append(f); D['hess'].append(H); D['parts'].append(P)
        print('[%s a=%g chunk %d] batch %d: completed %d/%d, cand %d, sub %d  [%.0fs]' % (time.strftime('%H:%M:%S'), a.alpha, a.chunk, b, surv.size, a.batch, keep.size, subs.size, time.time() - t0), flush=True)
    def cat(D, k, shape):
        return np.concatenate(D[k]) if D[k] else np.zeros(shape)
    np.savez_compressed(a.out, alpha=a.alpha, chunk=a.chunk, n_gen=n_gen, n_comp=n_comp, ntot=a.ntot, astart=a.astart, s0=a.s0,
                        stageA_bao=np.concatenate(stageA_bao) if stageA_bao else np.zeros(0),
                        cand_id=cat(cand, 'id', (0, 2)), cand_x=cat(cand, 'x', (0, 2)), cand_chi2=cat(cand, 'chi2', (0,)), cand_hess=cat(cand, 'hess', (0, 2, 2)), cand_parts=cat(cand, 'parts', (0, 5)),
                        sub_id=cat(sub, 'id', (0, 2)), sub_x=cat(sub, 'x', (0, 2)), sub_chi2=cat(sub, 'chi2', (0,)), sub_hess=cat(sub, 'hess', (0, 2, 2)), sub_parts=cat(sub, 'parts', (0, 5)))
    print('done %.0fs' % (time.time() - t0))

if __name__ == '__main__':
    main()
