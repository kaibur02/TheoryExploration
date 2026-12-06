#!/usr/bin/env python3
"""Second cross-check with Das (arXiv:2304.03819 Sec 5.1, Fig 2): Omega_m h^2 = 0.14, S0 = 0, start a=1e-4.
Published: zero-DE universe has H0 = 37.7 km/s/Mpc and H0^4 V = 0.033; the H0 distribution of completed runs has its peak 7.9, 3.44, 2.74
standard deviations below 72 km/s/Mpc for alpha = 0.005, 0.01, 0.012.   Our values are printed for the same quantities."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import evlib as ev
g = ev.Grid(6300)
wbc, wb = 0.14, 0.0222
B = 2500
out = {}
# alpha = 0: zero-DE universe
xi = np.zeros((g.Kp + 1, 1))
r = ev.run_m1(g, 0.0, xi, np.array([wbc]), np.array([wb]))
d = ev.post(g, np.array([wb]), np.array([wbc]), r['LAM'], r['tau_ks'], r['rs_ks'])
# V_hat at a=1 from the recursion needs I_j; recompute with a quick separate pass: use H0 and tau0 ; V = (4pi/3) int a^4 (tau0-tau')^3 dtau'
tau = np.concatenate([[0.0], d['tau'][0] - 0.0]) if False else d['tau'][0]
a = g.a[g.ks:]; dt = np.diff(tau)
V = (4 * np.pi / 3) * np.sum(0.5 * (a[:-1] ** 4 * (tau[-1] - tau[:-1]) ** 3 + a[1:] ** 4 * (tau[-1] - tau[1:]) ** 3) * dt)
V0 = 0  # pre-start volume negligible? add it
tk, rk, I, Vs = ev.prestart(g, np.array([wbc]), np.array([wb]))
# full V at a=1 = integral over all tau' from 0: pre-start part contributes (4pi/3) int_0^{tks} a^4 (tau0-tau')^3 dtau' ~ small; include via nodes
E = d['E'][0]
H0 = E[-1] * 100
H04V = V * E[-1] ** 4     # (H V^(1/4))^4 : dimensionless since V in 1/H100^4 and H0 in H100
print('zero-DE universe: H0 = %.2f km/s/Mpc (published 37.7), H0^4 V = %.4f (published 0.033; V excludes a<1e-4 piece)' % (H0, H04V))
out['zeroDE'] = dict(H0=float(H0), H04V=float(H04V))
for al in [0.005, 0.01, 0.012]:
    hs = []
    for b in range(4):
        xi = np.random.default_rng([5, b]).standard_normal((g.Kp + 1, B))
        r = ev.run_m1(g, al, xi, np.full(B, wbc), np.full(B, wb))
        s = r['surv']
        if s.size == 0: continue
        for i in range(0, s.size, 500):
            sl = slice(i, i + 500)
            E2 = g.BR[-1] + wbc + r['LAM'][sl, -1] / 3
            hs.append(np.sqrt(E2) * 100)
    h = np.concatenate(hs)
    hist, edges = np.histogram(h, bins=np.arange(0, 120, 1.0)); mode = 0.5 * (edges[np.argmax(hist)] + edges[np.argmax(hist) + 1])
    # sd about the mode, robust: sd of the central distribution via MAD
    mad = 1.4826 * np.median(np.abs(h - np.median(h)))
    print('alpha=%.3f: completed %d  H0 mean %.2f median %.2f mode %.1f sd %.2f (MAD-sd %.2f) ; (72 - mode)/sd = %.2f / %.2f' % (al, h.size, h.mean(), np.median(h), mode, h.std(), mad, (72 - mode) / h.std(), (72 - mode) / mad))
    out[str(al)] = dict(n=int(h.size), mean=float(h.mean()), median=float(np.median(h)), mode=float(mode), sd=float(h.std()), z72=float((72 - mode) / h.std()))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_das_h0.json'), 'w'), indent=1)
