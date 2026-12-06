#!/usr/bin/env python3
"""Prior-averaged likelihood of flat LCDM under the same likelihood and the same nuisance prior as subset_sim.py:
   Z_LCDM = E_prior[exp(-(chi2 - chi2_min)/2)],  prior = U(h in [0.5,0.9]) x U(omega_bc, omega_b in BOX).
Computed by Laplace (numerical Hessian) and checked by brute-force grid quadrature."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import optimize
import evlib as ev
from subset_sim import BOX, LCDM_TOTAL

g = ev.Grid(6300)
def chi2(h, wb, wbc):
    h = np.atleast_1d(h); wb = np.atleast_1d(wb); wbc = np.atleast_1d(wbc)
    LAM, tk, rk = ev.lcdm_arrays(g, h, wb, wbc)
    return ev.total_chi2(g, wb, wbc, LAM, tk, rk)
v = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'validate_lcdm.json')))
x0 = np.array(v['lcdm_all']['x'])
f = lambda x: float(chi2(*x)[0])
r = optimize.minimize(f, x0, method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-9, maxiter=4000))
xm, fm = r.x, r.fun
print('LCDM min chi2 = %.4f at h=%.5f wb=%.5f wbc=%.5f  (stored %.4f)' % (fm, *xm, LCDM_TOTAL))
d = np.array([2e-3, 1.5e-4, 1.2e-3])
H = np.zeros((3, 3))
for i in range(3):
    for j in range(3):
        ei = np.zeros(3); ej = np.zeros(3); ei[i] = d[i]; ej[j] = d[j]
        H[i, j] = (f(xm + ei + ej) - f(xm + ei - ej) - f(xm - ei + ej) + f(xm - ei - ej)) / (4 * d[i] * d[j])
print('Hessian eig', np.linalg.eigvalsh(H))
sig = np.sqrt(np.diag(np.linalg.inv(H / 2) ) )   # 1-sigma of exp(-chi2/2): cov = 2 H^-1
cov = 2 * np.linalg.inv(H)
print('1-sigma (h, wb, wbc):', np.sqrt(np.diag(cov)))
Vh = 0.4; Vbox = (BOX[0, 1] - BOX[0, 0]) * (BOX[1, 1] - BOX[1, 0])
Zlap = (2 * np.pi) ** 1.5 * np.sqrt(np.linalg.det(cov)) / (Vh * Vbox) * np.exp(-(fm - LCDM_TOTAL) / 2)
print('Z_LCDM (Laplace) = %.4e  (prior volume h:%.2f, box:%.3e)' % (Zlap, Vh, Vbox))
# brute-force grid over +-6 sigma (posterior is far inside the prior)
s = np.sqrt(np.diag(cov)); n = 21
gh = np.linspace(-6, 6, n); tot = 0.0; cell = np.prod(12 * s / (n - 1))
H1, W1, W2 = np.meshgrid(xm[0] + gh * s[0], xm[1] + gh * s[1], xm[2] + gh * s[2], indexing='ij')
c = chi2(H1.ravel(), W1.ravel(), W2.ravel())
Zgrid = np.sum(np.exp(-(c - LCDM_TOTAL) / 2)) * cell / (Vh * Vbox)
print('Z_LCDM (grid +-6 sigma) = %.4e' % Zgrid)
json.dump(dict(chi2_min=fm, x=list(xm), hessian=H.tolist(), sigma=list(np.sqrt(np.diag(cov))), Z_laplace=Zlap, Z_grid=Zgrid, Vh=Vh, Vbox=Vbox, box=BOX.tolist()),
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lcdm_evidence.json'), 'w'), indent=1)
