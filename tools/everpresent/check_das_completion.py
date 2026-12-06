#!/usr/bin/env python3
"""Cross-check of our Model-1 recursion against Das (arXiv:2304.03819, Sec 5.1 / Fig 2): with Omega_m h^2 = 0.14, S0=0,
V0 from matter+radiation, start z~1e4 (a=1e-4), equal steps in a (n=10000), 10000 seeds, the numbers of runs
completing without an H^2<0 crash are 9990, 3228, 535 for alpha = 0.005, 0.01, 0.012.
Also reports completion fractions on log-a grids of several resolutions (convergence).
  OMP_NUM_THREADS=1 /tmp/cosmo_tools/venv/bin/python tools/everpresent/check_das_completion.py"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import evlib as ev

NSEED = int(os.environ.get('NSEED', 10000)); BATCH = 2500
out = {}
def frac(g, alpha, wbc=0.14, wb=0.0222, s0='zero', key=1):
    ncomp = 0; n = 0
    for b in range(NSEED // BATCH):
        xi = np.random.default_rng([key, b]).standard_normal((g.Kp + 1, BATCH))
        r = ev.run_m1(g, alpha, xi, np.full(BATCH, wbc), np.full(BATCH, wb), s0mode=s0)
        ncomp += r['surv'].size; n += BATCH
    return ncomp, n

def tau_nodes(dtau_mpc, wbc=0.14):
    """grid with constant conformal-time step (Das Fig 3 uses constant Delta tau); log nodes before a=1e-4."""
    gl = ev.Grid(6300)
    E = np.sqrt(gl.BR + wbc * gl.ainv3); f = 1 / (gl.a * E)
    tau = np.concatenate([[f[0]], f[0] + np.cumsum(0.5 * gl.Dk * (f[:-1] + f[1:]))]) * ev.CH
    t1 = np.interp(np.log(1e-4), gl.lna, tau)
    ts = np.arange(t1, tau[-1], dtau_mpc)
    an = np.exp(np.interp(ts, tau, gl.lna)); an[0] = 1e-4; an = np.append(an, 1.0)
    pre = np.exp(np.linspace(np.log(1e-9), np.log(1e-4), 1501))
    return ev.Grid(nodes=np.concatenate([pre, an[1:]]), ks=1500)

t = time.time()
print('Published (Das 2304.03819 Fig 2, 10000 seeds, Om h^2=0.14, S0=0, a_start=1e-4): completed 9990, 3228, 535 for alpha=0.005, 0.01, 0.012')
print('constant-conformal-time-step grids (start a=1e-4, S0=0), completed fractions for alpha = 0.005, 0.01, 0.012:')
out['dtau'] = {}
for dt in [2.0, 1.0, 0.5]:
    g = tau_nodes(dt); row = []
    for al in [0.005, 0.01, 0.012]:
        c, n = frac(g, al); row.append(c / n)
    out['dtau'][str(dt)] = row
    print('  dtau=%.1f Mpc (%d steps)  frac = %s   [%.0fs]' % (dt, g.Kp, np.round(row, 4), time.time() - t))
print('  published fractions                              = [0.999  0.3228 0.0535]')
# equal-a grid: reported for completeness (coarse early cells; does not reproduce)
pre = np.exp(np.linspace(np.log(1e-9), np.log(1e-4), 1500 + 1))
gd = ev.Grid(nodes=np.concatenate([pre, np.arange(1, 10001) * 1e-4]), ks=1500)
row = [frac(gd, al)[0] / NSEED for al in [0.005, 0.01, 0.012]]
out['equal_a_n10000'] = row
print('equal-a grid n=10000 (a=i/n): frac = %s' % np.round(row, 4))
print('log-a grids (start a=1e-4, S0=0), completed fraction:')
for ntot in [900, 1800, 3600, 6300, 12600]:
    g = ev.Grid(ntot, a_start=1e-4)
    row = []
    for al in [0.005, 0.01, 0.012]:
        c, n = frac(g, al); row.append(c / n)
    print('  ntot=%5d (%.0f steps/e-fold after start)  frac(0.005,0.01,0.012) = %s' % (ntot, g.Kp / np.log(1e4), np.round(row, 4)))
    out['log_%d' % ntot] = row
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_das_completion.json'), 'w'), indent=1)
