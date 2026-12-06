#!/usr/bin/env python3
"""Validate subset simulation against brute-force Monte Carlo drawn from the SAME prior (xi iid N(0,1), (omega_bc, omega_b) uniform in the box):
count completed histories with Delta chi^2 < c for a few moderate c and compare with the subset-simulation P_c * P(Delta<c).
   python check_ss_vs_mc.py ALPHA NDRAW SS_JSON"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import evlib as ev, subset_sim as ss
al = float(sys.argv[1]); nd = int(sys.argv[2]); ssj = json.load(open(sys.argv[3]))
g = ev.Grid(6300); E = ss.Evaluator(g, al)
rng = np.random.default_rng(424242)
cs = [3000.0, 1650.0, 840.0, 475.0, 250.0]
cnt = np.zeros(len(cs), int); ncomp = 0; ndr = 0
CMAX = max(cs)
while ndr < nd:
    B = 2500
    xi = rng.standard_normal((g.Kp, B)); x = np.stack([rng.uniform(*ss.BOX[0], B), rng.uniform(*ss.BOX[1], B)], 1)
    d = E.delta(xi, x, cut=CMAX)
    ndr += B; ncomp += 0
    for i, c in enumerate(cs): cnt[i] += np.sum(d < c)
print('alpha', al, 'draws', ndr)
lv = ss_levels = ssj['levels']
cl = np.array([l['c'] for l in lv]); Pl = np.array([l['P'] for l in lv])
pc = ssj['p_complete']
for c, k in zip(cs, cnt):
    P = np.exp(np.interp(c, cl[::-1], np.log(Pl)[::-1])) * pc if cl.min() < c < cl.max() else float('nan')
    print('c=%7.1f  MC count %d / %d = %.3e +- %.1e ; SS P_c*P(Delta<c) = %.3e  (expected count %.1f)' % (c, k, ndr, k / ndr, np.sqrt(max(k, 1)) / ndr, P, P * ndr))
