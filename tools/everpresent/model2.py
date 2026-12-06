#!/usr/bin/env python3
"""Model 2 of everpresent Lambda (Zwane-Afshordi-Sorkin arXiv:1703.06265v4, Sec. 2.2, eqs. 2.9-2.10;
   restated in Das arXiv:2304.03819 Sec. 5.4.1, eq. 5.8, which renames alpha -> alpha_tilde):
   Omega_Lambda(lambda) = tanh(Omega_hat(lambda)),  lambda = ln a,  <Omega_hat(l1) Omega_hat(l2)> = alphat^2 exp(-mu (l1-l2)^2/2),
   Omega_Lambda = rho_L / rho_tot  =>  E^2 = (matter+radiation)/(1 - Omega_Lambda).
Note on parameters vs primary source (1703.06265v4):
  - Kernel (eq. 2.9), alphat normalisation (<Omega_hat^2> = alphat^2), and tanh map (eq. 2.10) match 1703.06265v4.
  - mu is a second free O(1) parameter in 1703.06265v4 (Table 1 best fit: alpha=0.8824, mu=0.9804); default mu=1.108
    here is the fixed value from Das 2304.03819 Fig. 9.
  - a_start (default 1e-4, Omega_Lambda=0 before) and the GP domain [ln a_start, 0] are not stated in 1703.06265v4.
  - Sampled via truncated Karhunen-Loeve expansion on an ngp-point lambda grid (eigenvalues > 1e-9 of the squared-exponential
    kernel) interpolated with a cubic spline; the iid N(0,1) KL coefficients play the role of the 'seed' in subset_sim.py.
  OMP_NUM_THREADS=1 python model2.py --alphat 0.3 --rep 0 --out X.json
"""
import argparse, os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.interpolate import CubicSpline
import evlib as ev
import subset_sim as ss


class M2Evaluator:
    def __init__(self, g, alphat, mu=1.108, ngp=80, tol=1e-9):
        self.g, self.alphat, self.nev = g, alphat, 0
        lam = np.linspace(g.lna[g.ks], 0.0, ngp)
        K = np.exp(-0.5 * mu * (lam[:, None] - lam[None, :]) ** 2)
        w, V = np.linalg.eigh(K)
        keep = w > tol * w.max()
        self.r = int(keep.sum())
        self.basis = V[:, keep] * np.sqrt(w[keep])[None, :]            # (ngp, r)
        self.lam_gp = lam
        self.spl = CubicSpline(lam, self.basis, axis=0)
        self.basis_nodes = self.spl(g.lna[g.ks:])                       # (Kp+1, r)

    def delta(self, xi, x, cut=np.inf, chunk=2000):
        g = self.g; n = x.shape[0]; self.nev += n
        out = np.full(n, np.inf)
        for i in range(0, n, chunk):
            sl = slice(i, min(i + chunk, n))
            oh = self.alphat * (xi[:, sl].T @ self.basis_nodes.T)       # (m, Kp+1)
            wbc, wb = x[sl, 0], x[sl, 1]
            LAM, tk, rk = ev.m2_arrays(g, wbc, wb, oh)
            d = ev.post(g, wb, wbc, LAM, tk, rk)
            # E^2 must be positive: Omega<1 always (tanh) -> ok
            o = ev.observables(g, wb, wbc, d)
            part = ev.chi2_bao(o) + ev.chi2_cmb(o, wb, wbc)
            ok = (part + ss.SN_MIN - ss.LCDM_TOTAL) < cut
            if ok.any():
                dd = {k: v[ok] for k, v in d.items()}
                cs = ev.chi2_sn(g, dd, o['tau0'][ok])
                idx = np.where(ok)[0]
                out[np.arange(sl.start, sl.stop)[idx]] = part[idx] + cs - ss.LCDM_TOTAL
        return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--alphat', type=float, required=True); ap.add_argument('--rep', type=int, default=0)
    ap.add_argument('--npop', type=int, default=3000); ap.add_argument('--p0', type=float, default=0.2)
    ap.add_argument('--nmcmc', type=int, default=10); ap.add_argument('--jmax', type=int, default=60)
    ap.add_argument('--stop', type=float, default=-4.0); ap.add_argument('--mu', type=float, default=1.108)
    ap.add_argument('--ntot', type=int, default=2520); ap.add_argument('--astart', type=float, default=1e-4)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    g = ev.Grid(a.ntot, a_start=a.astart)
    E = M2Evaluator(g, a.alphat, a.mu)
    print('KL rank', E.r, flush=True)
    r = ss.run(a.alphat, a.rep, a.npop, a.p0, a.nmcmc, a.jmax, a.stop, a.ntot, a.astart, 'n/a', log=lambda s: print(s, flush=True), evaluator=E, dim=E.r)
    r['model'] = 2; r['mu'] = a.mu; r['kl_rank'] = E.r
    json.dump(r, open(a.out, 'w'), indent=1)
    print('L_cond', r.get('L_cond'), 'F4', r.get('F4'), 'F0', r.get('F0'))
