#!/usr/bin/env python3
"""Calibrate / check the fast background pipeline (evlib) against CLASS for flat LCDM.
Writes calibration.json (KSTAR, KDRAG) and a comparison table. Run with the P4-E1 venv:
  /tmp/cosmo_tools/venv/bin/python tools/everpresent/calibrate.py"""
import sys, json, os
sys.path.insert(0, '/tmp/cosmo_tools/class_public_p4e1_vanilla/python')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import evlib as ev
from classy import Class

g = ev.Grid(ntot=6300, a_start=1e-4)

def class_ref(h, wb, wc):
    c = Class()
    c.set({'h': h, 'omega_b': wb, 'omega_cdm': wc, 'N_ur': 2.0328, 'N_ncdm': 1, 'm_ncdm': 0.06, 'T_ncdm': 0.71611, 'output': ''})
    c.compute()
    d = c.get_current_derived_parameters(['z_rec', 'rs_rec', 'z_d', 'rs_d'])
    out = dict(rd=c.rs_drag(), zrec=d['z_rec'], rsrec=d['rs_rec'],
               DM=lambda z: (1 + z) * c.angular_distance(z), Hz=lambda z: c.Hubble(z), c=c)
    return out

def mine(h, wb, wc):
    wbc = wb + wc
    LAM, tk, rk = ev.lcdm_arrays(g, h, wb, wbc)
    d = ev.post(g, np.array([wb]), np.array([wbc]), LAM, tk, rk)
    return d

# 1) integrator check at fixed z (independent of z*/z_d fit formulae)
h, wb, wc = 0.6736, 0.02237, 0.1200
ref = class_ref(h, wb, wc)
d = mine(h, wb, wc)
zr = ref['zrec']
tau0 = d['tau'][0, -1]
rows = []
for z in [0.3, 0.51, 0.934, 1.321, 2.33, zr]:
    dm = (tau0 - ev.interp_rows(g, d['tau'], np.array([-np.log(1 + z)])))[0] * ev.CH
    e = ev.interp_rows(g, d['E'], np.array([-np.log(1 + z)]))[0]
    rows.append((z, dm / ref['DM'](z) - 1, (e * ev.H100 * ev.CKMS) / (ref['Hz'](z) * ev.CKMS) - 1))
print('fixed-z integrator check (mine/CLASS-1): z, D_M, H')
for r in rows: print('  %.3f  %+.2e  %+.2e' % r)
rsr = ev.interp_rows(g, d['rs'], np.array([-np.log(1 + zr)]))[0] * ev.CH
print('rs(z_rec): mine %.4f CLASS %.4f  rel %+.2e' % (rsr, ref['rsrec'], rsr / ref['rsrec'] - 1))
# 2) one-point calibrations + local linear corrections vs CLASS, in the neighbourhood of the CMB prior
#    theta*: reference = Planck 2018 100theta*=1.04110 at its LCDM best fit; its (wb,wbc) dependence from CLASS (rs/DM at z_rec).
#    rd: reference = CLASS rs_drag.
base = (0.02223, 0.14208)
w0 = (0.02237, 0.02237 + 0.1200)
CAL0 = dict(KSTAR=1.0, KDRAG=1.0, wb0=w0[0], wbc0=w0[1], st_b=0.0, st_c=0.0, rd_b=0.0, rd_c=0.0)
ev.CAL.update(CAL0)
def my_obs(h, wb, wbc):
    LAM, tk, rk = ev.lcdm_arrays(g, h, wb, wbc)
    dd = ev.post(g, np.array([wb]), np.array([wbc]), LAM, tk, rk)
    return ev.observables(g, np.array([wb]), np.array([wbc]), dd)
o = my_obs(0.6736, 0.02237, 0.1200 + 0.02237)
r0 = class_ref(0.6736, 0.02237, 0.1200)
KSTAR = 0.0104110 / o['theta'][0]
KDRAG = r0['rd'] / o['rd'][0]
print('raw theta*=%.7f -> KSTAR=%.6f ; raw rd=%.4f CLASS %.4f -> KDRAG=%.6f' % (o['theta'][0], KSTAR, o['rd'][0], r0['rd'], KDRAG))
rng = np.random.default_rng(7)
rows = []
for i in range(14):
    wb = base[0] + rng.uniform(-6e-4, 6e-4); wbc = base[1] + rng.uniform(-5e-3, 5e-3); h = rng.uniform(0.64, 0.72)
    c = class_ref(h, wb, wbc - wb)
    thc = c['rsrec'] / ((1 + c['zrec']) * c['c'].angular_distance(c['zrec']))
    o = my_obs(h, wb, wbc)
    rows.append((wb - w0[0], wbc - w0[1], np.log(o['theta'][0] * KSTAR / (thc * (0.0104110 / (r0['rsrec'] / ((1 + r0['zrec']) * r0['c'].angular_distance(r0['zrec'])))))),
                 np.log(o['rd'][0] * KDRAG / c['rd'])))
rows = np.array(rows)
A = np.stack([rows[:, 0], rows[:, 1]], 1)
cst, *_ = np.linalg.lstsq(A, rows[:, 2], rcond=None)
crd, *_ = np.linalg.lstsq(A, rows[:, 3], rcond=None)
# the fitted ln-ratio mine/CLASS = c.d  =>  correction factor (1 - c.d)
st = -cst; rdc = -crd
res_th = rows[:, 2] - A @ cst; res_rd = rows[:, 3] - A @ crd
print('theta* local slopes  d/dwb %.3f d/dwbc %.4f ; rms residual after linear corr = %.2e (sigma_theta/theta = 2.5e-4; raw rms %.2e)' % (st[0], st[1], res_th.std(), rows[:, 2].std()))
print('rd local slopes  d/dwb %.3f d/dwbc %.4f ; rms residual = %.2e (raw %.2e)' % (rdc[0], rdc[1], res_rd.std(), rows[:, 3].std()))
cal = dict(KSTAR=float(KSTAR), KDRAG=float(KDRAG), wb0=w0[0], wbc0=w0[1], st_b=float(st[0]), st_c=float(st[1]), rd_b=float(rdc[0]), rd_c=float(rdc[1]),
           note='KSTAR: theta*(Planck2018 LCDM bestfit)=0.0104110; KDRAG: rd=CLASS rs_drag at same point; linear terms regress my/CLASS over wb,wbc +-(6e-4,5e-3) with h in 0.64-0.72 (CLASS theta from rs/DM at z_rec)')
json.dump(cal, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'calibration.json'), 'w'), indent=1)
