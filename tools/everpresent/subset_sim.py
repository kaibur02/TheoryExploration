#!/usr/bin/env python3
"""Subset simulation (multilevel splitting with preconditioned-Crank-Nicolson MCMC) for the seed-marginalised likelihood of
Model-1 everpresent Lambda.

State = (xi: iid N(0,1) driving noise of one history, x = (omega_bc, omega_b) uniform on a box).  Response
  Delta = chi2_total(xi, x; alpha) - chi2_LCDM,min     (BAO + SN + CMB prior; H^2<0 crash -> +inf)
We estimate  L(alpha) = E_{xi,x}[ exp(-Delta/2) ]  (crash -> 0), the prior-predictive likelihood relative to the LCDM maximum, with the
nuisance box-prior marginalised too, plus  F(c) = P(Delta < c)  for c = 4, 0.
  OMP_NUM_THREADS=1 python subset_sim.py --alpha 0.01 --rep 0 --out X.json
"""
import argparse, os, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import evlib as ev

LCDM_TOTAL = 1649.871                 # joint LCDM minimum (validate_lcdm.json: BAO+SN+CMB prior)
SN_MIN = 1594.0                       # safe lower bound of the SN chi2 for ANY smooth history (LCDM-min 1634.9 minus 40)
BOX = np.array([[0.130, 0.155], [0.0215, 0.0230]])   # prior box for (omega_bc, omega_b)
SIGX = np.array([1.22e-3, 1.46e-4])


class Evaluator:
    def __init__(self, g, alpha, s0='zero', crash_mode=False):
        self.g, self.alpha, self.s0 = g, alpha, s0
        self.nev = 0
        self.crash_mode = crash_mode   # if True, crashed histories get a finite response 1e9 + 1e8*(1 - crash_step/Kp) (later crash = 'closer')

    def delta(self, xi, x, cut=np.inf, chunk=500):
        """xi: (Kp, n) (rows = steps ks->ks+1 ...), x: (n,2).  Returns Delta (inf if crash or if provably >= cut)."""
        g = self.g; n = x.shape[0]; self.nev += n
        out = np.full(n, np.inf)
        xi_full = None
        for i in range(0, n, chunk):
            sl = slice(i, min(i + chunk, n)); m = sl.stop - sl.start
            xs = np.concatenate([np.zeros((1, m)), xi[:, sl]], axis=0)
            r = ev.run_m1(g, self.alpha, xs, x[sl, 0], x[sl, 1], s0mode=self.s0)
            s = r['surv']
            if self.crash_mode:
                cr = np.where(r['dead'])[0]
                psi = 1e9 + 1e8 * (1.0 - r['crash_step'][cr] / g.Kp)
                fin = r['crash_step'][cr] >= g.Kp            # crash at the very last node: order by how far E^2(a=1) is below zero
                dep = r['final_depth'][cr][fin]
                psi[fin] = 1e9 + 3e4 * dep / (1.0 + dep)
                out[np.arange(sl.start, sl.stop)[cr]] = psi
            if s.size == 0: continue
            wbc = x[sl, 0][s]; wb = x[sl, 1][s]
            LAM, tk, rk = r['LAM'], r['tau_ks'], r['rs_ks']
            d = ev.post(g, wb, wbc, LAM, tk, rk)
            o = ev.observables(g, wb, wbc, d)
            part = ev.chi2_bao(o) + ev.chi2_cmb(o, wb, wbc)
            ok = (part + SN_MIN - LCDM_TOTAL) < cut
            if ok.any():
                dd = {k_: v[ok] for k_, v in d.items()}
                cs = ev.chi2_sn(g, dd, o['tau0'][ok])
                idx = np.where(ok)[0]
                out[np.arange(sl.start, sl.stop)[s][idx]] = part[idx] + cs - LCDM_TOTAL
        return out


def run(alpha, rep, npop=3000, p0=0.2, nmcmc=10, jmax=60, stop=-4.0, ntot=6300, astart=1e-4, s0='zero', key=777, nmax_draw=6_000_000,
        log=print, evaluator=None, dim=None, crash_mode=False):
    g = ev.Grid(ntot, a_start=astart)
    E = Evaluator(g, alpha, s0, crash_mode) if evaluator is None else evaluator
    rng = np.random.default_rng([key, rep, int(alpha * 1e6)])
    Kp = g.Kp if dim is None else dim
    t0 = time.time()
    # ---- level 0: i.i.d. prior draws until npop completed histories
    X, XI, D = [], [], []
    ndraw = 0; ncomp = 0
    while ncomp < npop and ndraw < nmax_draw:
        B = 2500
        xi = rng.standard_normal((Kp, B))
        x = np.stack([rng.uniform(*BOX[0], B), rng.uniform(*BOX[1], B)], 1)
        d = E.delta(xi, x, cut=np.inf)
        ok = np.isfinite(d)           # in crash_mode every draw is kept (finite penalty response)
        ndraw += B; ncomp += ok.sum()
        if ok.any():
            XI.append(xi[:, ok]); X.append(x[ok]); D.append(d[ok])
    if ncomp == 0:
        return dict(alpha=alpha, rep=rep, n_draw=ndraw, n_complete=0, L_cond=None, p_complete_upper=3.0 / ndraw)
    xi = np.concatenate(XI, axis=1)[:, :npop] if ncomp >= npop else np.concatenate(XI, axis=1)
    x = np.concatenate(X)[:xi.shape[1]]; dl = np.concatenate(D)[:xi.shape[1]]
    N = dl.size
    pc = 1.0 if crash_mode else ncomp / ndraw
    if crash_mode:
        ndraw = N
    log('[%s] alpha=%g rep=%d level0: draws %d completed %d (p_c=%.3e) Delta quantiles(0,20,50)= %s' % (time.strftime('%H:%M:%S'), alpha, rep, ndraw, ncomp, pc, np.round(np.percentile(dl, [0, 20, 50]), 1)))
    levels = []; P = 1.0; L_terms = []
    beta = 0.2; sx = 0.5
    for j in range(1, jmax + 1):
        c = np.quantile(dl, p0)
        # band term (population at level j-1 distributed as prior|Delta<c_{j-1}): contributions with Delta >= c_j
        L_terms.append(P * np.mean(np.exp(-dl / 2) * (dl >= c)))
        order = np.argsort(dl)
        ns = int(np.ceil(p0 * N))
        seeds = order[:ns]
        P *= p0
        levels.append(dict(j=j, c=float(c), P=P))
        # regenerate population from seeds
        pick = seeds[np.arange(N) % ns]
        xi = xi[:, pick].copy(); x = x[pick].copy(); dl = dl[pick].copy()
        acc_hist = []
        for step in range(nmcmc):
            if step % 2 == 0:       # pCN on xi
                zeta = rng.standard_normal(xi.shape)
                xi_p = np.sqrt(1 - beta ** 2) * xi + beta * zeta
                x_p = x
            else:                   # random walk on x
                xi_p = xi
                x_p = x + sx * SIGX[None, :] * rng.standard_normal(x.shape)
                inb = np.all((x_p >= BOX[:, 0]) & (x_p <= BOX[:, 1]), axis=1)
            d_p = E.delta(xi_p, x_p, cut=c) if step % 2 == 0 else np.where(inb, E.delta(xi_p, np.where(inb[:, None], x_p, x), cut=c), np.inf)
            acc = d_p < c
            xi = np.where(acc[None, :], xi_p, xi) if step % 2 == 0 else xi
            x = np.where(acc[:, None], x_p, x)
            dl = np.where(acc, d_p, dl)
            ar = acc.mean(); acc_hist.append(ar)
            if step % 2 == 0:
                beta = float(np.clip(beta * (1.25 if ar > 0.45 else (0.7 if ar < 0.2 else 1.0)), 1e-3, 1.0))
            else:
                sx = float(np.clip(sx * (1.25 if ar > 0.45 else (0.7 if ar < 0.2 else 1.0)), 1e-3, 10.0))
        levels[-1].update(beta=beta, sx=sx, acc=float(np.mean(acc_hist)), c_next=None)
        log('[%s] alpha=%g rep=%d level %d: c=%.2f  P(Delta<c)=%.3e (x P_c %.3e)  acc=%.2f beta=%.3f  Delta pop min/med=%.2f/%.2f  evals=%d [%.0fs]' % (
            time.strftime('%H:%M:%S'), alpha, rep, j, c, P, P * pc, np.mean(acc_hist), beta, dl.min(), np.median(dl), E.nev, time.time() - t0))
        if c < stop:
            break
    J = len(levels)
    L_terms.append(P * np.mean(np.exp(-dl / 2)))
    L_cond = float(np.sum(L_terms))
    # upper bound if the run stopped before c reached the likelihood-relevant region (Delta ~ O(10)): remaining mass bounded by
    # P_J * exp(-min(dl)/2)  (pessimistic: all remaining samples sit at the population minimum)
    tail_bound = float(P * np.exp(-dl.min() / 2))
    # F(c) estimates
    cs = np.array([l['c'] for l in levels]); Ps = np.array([l['P'] for l in levels])
    p_complete_ss = None
    if crash_mode:
        fin = [l for l in levels if l['c'] < 1e9]
        # P(complete): probability at the first level whose threshold lies below the crash penalty (levels are p0-quantiles)
        j0 = next((i for i, l in enumerate(levels) if l['c'] < 1e9), None)
        p_complete_ss = float(levels[j0 - 1]['P'] if j0 and j0 > 0 else 1.0) if j0 is not None else None
    def F(cut):
        if cut < cs.min() or cut > cs.max(): return None
        return float(np.exp(np.interp(cut, cs[::-1], np.log(Ps)[::-1])) * pc)
    return dict(alpha=alpha, rep=rep, n_draw=ndraw, n_complete=int(ncomp), p_complete=pc, crash_mode=crash_mode, p_complete_ss_upper=p_complete_ss, L_cond=L_cond, L_uncond=L_cond * pc,
                L_terms=[float(t) for t in L_terms], tail_bound_cond=tail_bound, levels=levels, J=J, c_last=float(cs[-1]),
                F4=F(4.0), F0=F(0.0), npop=N, p0=p0, nmcmc=nmcmc, ntot=ntot, astart=astart, s0=s0, nev=E.nev, seconds=time.time() - t0)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--alpha', type=float, required=True); ap.add_argument('--rep', type=int, default=0)
    ap.add_argument('--npop', type=int, default=3000); ap.add_argument('--p0', type=float, default=0.2)
    ap.add_argument('--nmcmc', type=int, default=10); ap.add_argument('--jmax', type=int, default=60)
    ap.add_argument('--stop', type=float, default=-4.0)
    ap.add_argument('--ntot', type=int, default=6300); ap.add_argument('--astart', type=float, default=1e-4); ap.add_argument('--s0', default='zero')
    ap.add_argument('--nmax-draw', type=int, default=6_000_000)
    ap.add_argument('--crash-mode', action='store_true')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    r = run(a.alpha, a.rep, a.npop, a.p0, a.nmcmc, a.jmax, a.stop, a.ntot, a.astart, a.s0, nmax_draw=a.nmax_draw, crash_mode=a.crash_mode, log=lambda s: print(s, flush=True))
    json.dump(r, open(a.out, 'w'), indent=1)
    print('L_cond', r.get('L_cond'), 'F4', r.get('F4'), 'F0', r.get('F0'))
