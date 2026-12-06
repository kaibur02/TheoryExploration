#!/usr/bin/env python3
"""Background-only likelihood + everpresent-Lambda (Model 1 / Model 2) engine for task P4-EV1.

All quantities are in units of H100 = 100 km/s/Mpc / c  (so E^2 = H^2/H100^2, conformal time tau_hat = tau*H100,
V_hat = V*H100^4, Lambda_hat = Lambda/H100^2).  Physical distances are tau_hat * (c/H100) = 2997.92458 Mpc * tau_hat.

Model 1 (Ahmed-Dodelson-Greene-Sorkin astro-ph/0209274, eqs 3-6; restated in Das 2304.03819 eqs 4.4-4.12 and
Das 2307.13743 eqs 2.1-2.4):
    V(t)   = (4 pi/3) int_{t_i}^{t} dt' a^3(t') [ int_{t'}^{t} dt''/a(t'') ]^3 = (4 pi/3) int dtau' a^4(tau') (tau-tau')^3
    S_{i+1} = S_i + alpha sqrt(V_{i+1}-V_i) xi_{i+1},  xi ~ N(0,1) iid
    Lambda_i = 8 pi S_i / V_i,   H^2 = (8 pi G/3)(rho_m + rho_r) + Lambda/3
"""
import os, math
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from functools import lru_cache
from scipy import integrate
from scipy.interpolate import CubicSpline
from scipy.linalg import cho_factor, cho_solve

COSMO_TOOLS_DIR = os.environ.get('COSMO_TOOLS_DIR', '/tmp/cosmo_tools')
CKMS = 299792.458
H100 = 100.0 / CKMS
CH = 1.0 / H100                      # c/H100 in Mpc
# radiation budget (matches the CLASS settings used by P4-E1: T=2.7255 K, N_ur=2.0328, one 0.06 eV ncdm, T_ncdm=0.71611)
OMG = 2.4729792808613565e-05         # omega_gamma (read from CLASS for T=2.7255)
NUR = 2.0328
OMUR = NUR * (7. / 8.) * (4. / 11.) ** (4. / 3.) * OMG
MNU = 0.06
TNU_RATIO = 0.71611
KB_EV = 8.617333262e-5
Y0 = MNU / (KB_EV * TNU_RATIO * 2.7255)    # m / (k T_nu0)
OMNU_REL = (7. / 8.) * TNU_RATIO ** 4 * OMG  # omega of the massless limit of the single ncdm species


def _fd_table():
    x = np.linspace(0, 60, 60001)
    f = 1.0 / (np.exp(x) + 1.0)
    I0 = np.trapezoid(x ** 3 * f, x)
    ys = np.concatenate(([0.0], np.geomspace(1e-4, 1e4, 600)))
    vals = np.array([np.trapezoid(x ** 2 * np.sqrt(x ** 2 + y * y) * f, x) / I0 for y in ys])
    return ys, vals


_YS, _FS = _fd_table()


def nu_factor(a):
    """rho_nu(a)/rho_nu(massless limit): omega_nu(a) = OMNU_REL a^-4 nu_factor(a)."""
    y = Y0 * np.asarray(a)
    return np.interp(y, _YS, _FS)


class Grid:
    """Log-uniform grid a0 -> 1 with ntot cells; recursion/switch-on at node ks (a_start)."""
    def __init__(self, ntot=6300, a0=1e-9, a_start=1e-4, nodes=None, ks=None):
        if nodes is None:
            self.lna = np.linspace(np.log(a0), 0.0, ntot + 1)
            self.a = np.exp(self.lna)
            self.ks = int(round((np.log(a_start) - np.log(a0)) / (self.lna[1] - self.lna[0])))
        else:                                  # arbitrary node array (e.g. the equal-a grid of Das 2304.03819 Sec 4.2)
            self.a = np.asarray(nodes, float); self.lna = np.log(self.a); self.ks = int(ks)
            ntot = self.a.size - 1
        self.ntot = ntot
        self.Dk = np.diff(self.lna)
        self.D = self.Dk[0]
        self.a_start = self.a[self.ks]
        self.Kp = ntot - self.ks
        # Lambda-free, matter-independent part of E^2 and a^-3 factor
        self.BR = (OMG + OMUR) / self.a ** 4 + OMNU_REL * nu_factor(self.a) / self.a ** 4
        self.ainv3 = self.a ** -3
        self.a4 = self.a ** 4

    def E2base(self, wbc):
        """(n, ntot+1) matter+radiation E^2 at all nodes."""
        wbc = np.atleast_1d(wbc)
        return self.BR[None, :] + wbc[:, None] * self.ainv3[None, :]


def r0_of(wb):
    return 3.0 * wb / (4.0 * OMG)


def prestart(g, wbc, wb):
    """Pure matter+radiation evolution from a0 to a_start. Returns tau, rs, I[4], V at node ks, each (n,) (I: (4,n))."""
    wbc = np.atleast_1d(wbc).astype(float)
    wb = np.atleast_1d(wb).astype(float)
    n = wbc.size
    ks = g.ks
    a = g.a[:ks + 1]
    E = np.sqrt(g.BR[None, :ks + 1] + wbc[:, None] * g.ainv3[None, :ks + 1])
    f = 1.0 / (a[None, :] * E)
    R0 = r0_of(wb)[:, None]
    cs = 1.0 / np.sqrt(3.0 * (1.0 + R0 * a[None, :]))
    dtau = 0.5 * g.Dk[None, :ks] * (f[:, :-1] + f[:, 1:])
    drs = 0.5 * g.Dk[None, :ks] * (cs[:, :-1] * f[:, :-1] + cs[:, 1:] * f[:, 1:])
    tau0 = f[:, 0]
    tau = np.concatenate([tau0[:, None], tau0[:, None] + np.cumsum(dtau, axis=1)], axis=1)
    rs0 = cs[:, 0] * f[:, 0]
    rs = rs0 + np.sum(drs, axis=1)
    a4 = (a ** 4)[None, :]
    I = np.empty((4, n))
    for j in range(4):
        w = a4 * tau ** j
        I[j] = a[0] ** 4 * tau0 ** (j + 1) / (5 + j) + np.sum(0.5 * (w[:, :-1] + w[:, 1:]) * dtau, axis=1)
    tks = tau[:, -1]
    V = (4 * np.pi / 3) * (tks ** 3 * I[0] - 3 * tks ** 2 * I[1] + 3 * tks * I[2] - I[3])
    return tks, rs, I, V


def run_m1(g, alpha, xi, wbc, wb, s0mode='zero', compact=32):
    """Evolve Model-1 histories.  xi: (Kp+1, n) standard normals (row 0 = S0 draw, row r+1 = step ks+r -> ks+r+1).
    wbc, wb: (n,) arrays.  Returns dict with survivors' LAM (ns, Kp+1) [Lambda_hat at nodes ks..ntot], tau_ks, rs_ks,
    surv (indices into the input), and bookkeeping (n, n_surv, crash step histogram)."""
    wbc = np.asarray(wbc, float); wb = np.asarray(wb, float)
    n = wbc.size
    tau, rs, I, V = prestart(g, wbc, wb)
    tau_ks, rs_ks = tau.copy(), rs.copy()
    ks, Kp, D = g.ks, g.Kp, g.D
    if s0mode == 'zero':
        S = np.zeros(n)
    elif s0mode == 'walk':
        S = alpha * np.sqrt(V) * xi[0]
    else:
        raise ValueError(s0mode)
    lam = 8 * np.pi * S / V
    LAM = np.empty((Kp + 1, n)); LAM[0] = lam
    dead = np.zeros(n, bool)
    crash_step = np.full(n, -1, dtype=np.int32)
    final_depth = np.zeros(n)             # for crashes detected at the final node: how negative E^2/B is (guides subset simulation)
    idx = np.arange(n)
    wbc_a, wb_a = wbc.copy(), wb.copy()
    R0 = r0_of(wb_a)
    BRk, ai3, a4 = g.BR, g.ainv3, g.a4
    a = g.a
    for r in range(Kp):
        k = ks + r
        ak, ak1 = a[k], a[k + 1]
        E2L = BRk[k] + wbc_a * ai3[k] + lam / 3.0
        E2R = BRk[k + 1] + wbc_a * ai3[k + 1] + lam / 3.0
        bad = (E2L <= 0) | (E2R <= 0)
        if bad.any():
            dead[idx[bad]] = True
            crash_step[idx[bad]] = r
            E2L = np.where(bad, 1.0, E2L); E2R = np.where(bad, 1.0, E2R)
        fL = 1.0 / (ak * np.sqrt(E2L)); fR = 1.0 / (ak1 * np.sqrt(E2R))
        dtau = 0.5 * g.Dk[k] * (fL + fR)
        tau1 = tau + dtau
        a4k, a4k1 = a4[k], a4[k + 1]
        I0 = I[0] + 0.5 * dtau * (a4k + a4k1)
        I1 = I[1] + 0.5 * dtau * (a4k * tau + a4k1 * tau1)
        I2 = I[2] + 0.5 * dtau * (a4k * tau ** 2 + a4k1 * tau1 ** 2)
        I3 = I[3] + 0.5 * dtau * (a4k * tau ** 3 + a4k1 * tau1 ** 3)
        I = np.stack([I0, I1, I2, I3])
        tau = tau1
        V1 = (4 * np.pi / 3) * (tau ** 3 * I0 - 3 * tau ** 2 * I1 + 3 * tau * I2 - I3)
        dV = np.maximum(V1 - V, 0.0)
        V = V1
        S = S + alpha * np.sqrt(dV) * xi[r + 1][idx]
        lam = 8 * np.pi * S / V
        LAM[r + 1, idx] = lam
        if compact and (r % compact == compact - 1) and bad.size and dead[idx].any():
            keep = ~dead[idx]
            idx = idx[keep]
            tau = tau[keep]; I = I[:, keep]; V = V[keep]; S = S[keep]; lam = lam[keep]
            wbc_a = wbc_a[keep]; wb_a = wb_a[keep]
        if idx.size == 0:
            break
    # final node check
    if idx.size:
        E2f = BRk[ks + Kp] + wbc_a * ai3[ks + Kp] + lam / 3.0
        badf = E2f <= 0
        if badf.any():
            dead[idx[badf]] = True; crash_step[idx[badf]] = Kp
            final_depth[idx[badf]] = -E2f[badf] / (BRk[ks + Kp] + wbc_a[badf] * ai3[ks + Kp])
    surv = np.where(~dead)[0]
    out = dict(n=n, surv=surv, LAM=LAM[:, surv].T.copy(), tau_ks=tau_ks[surv], rs_ks=rs_ks[surv],
               crash_step=crash_step, dead=dead, final_depth=final_depth)
    return out


# ---------------------------------------------------------------- observables
def zstar_HS(wb, wm):   # Hu & Sugiyama 1996
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763); g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    return 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)


def zdrag_EH(wb, wm):   # Eisenstein & Hu 1998
    b1 = 0.313 * wm ** -0.419 * (1 + 0.607 * wm ** 0.674); b2 = 0.238 * wm ** 0.223
    return 1291 * wm ** 0.251 / (1 + 0.659 * wm ** 0.828) * (1 + b1 * wb ** b2)


def post(g, wb, wbc, LAM, tau_ks, rs_ks):
    """Distances from Lambda_hat at nodes ks..ntot (piecewise constant per cell).  Returns dict of arrays on nodes:
    tau (n,Kp+1), rs (n,Kp+1), E (n,Kp+1) (E at node with that node's own Lambda)."""
    wbc = np.atleast_1d(wbc)[:, None]; wb = np.atleast_1d(wb)
    ks, Kp, D = g.ks, g.Kp, g.D
    a = g.a[ks:]
    B = g.BR[None, ks:] + wbc * g.ainv3[None, ks:]
    E2L = B[:, :-1] + LAM[:, :-1] / 3.0
    E2R = B[:, 1:] + LAM[:, :-1] / 3.0
    fL = 1.0 / (a[None, :-1] * np.sqrt(E2L)); fR = 1.0 / (a[None, 1:] * np.sqrt(E2R))
    R0 = r0_of(wb)[:, None]
    cs = 1.0 / np.sqrt(3.0 * (1.0 + R0 * a[None, :]))
    dtau = 0.5 * g.Dk[None, ks:] * (fL + fR)
    drs = 0.5 * g.Dk[None, ks:] * (cs[:, :-1] * fL + cs[:, 1:] * fR)
    n = B.shape[0]
    tau = np.concatenate([tau_ks[:, None], tau_ks[:, None] + np.cumsum(dtau, axis=1)], axis=1)
    rs = np.concatenate([rs_ks[:, None], rs_ks[:, None] + np.cumsum(drs, axis=1)], axis=1)
    E = np.sqrt(B + LAM / 3.0)
    return dict(tau=tau, rs=rs, E=E)


def _interp_nodes(g, arr, lna_t):
    """Linear interpolation in ln a of node array (n, Kp+1).
    lna_t 1-D with len == n and kind 'rows' -> per-row targets (use interp_rows); otherwise common targets."""
    x = (np.asarray(lna_t) - g.lna[g.ks]) / g.D
    i0 = np.clip(np.floor(x).astype(int), 0, g.Kp - 1)
    w = x - i0
    return arr[:, i0] * (1 - w)[None, :] + arr[:, i0 + 1] * w[None, :]


def interp_rows(g, arr, lna_t):
    x = (np.asarray(lna_t) - g.lna[g.ks]) / g.D
    i0 = np.clip(np.floor(x).astype(int), 0, g.Kp - 1)
    w = x - i0
    r = np.arange(arr.shape[0])
    return arr[r, i0] * (1 - w) + arr[r, i0 + 1] * w


# ---------------------------------------------------------------- data
@lru_cache(maxsize=1)
def load_bao():
    d = os.path.join(COSMO_TOOLS_DIR, 'desi_bao_dr2')
    stem = 'desi_gaussian_bao_ALL_GCcomb'
    rows = np.loadtxt(os.path.join(d, stem + '_mean.txt'), dtype=[('z', float), ('mean', float), ('quantity', 'U12')])
    cov = np.loadtxt(os.path.join(d, stem + '_cov.txt'))
    assert rows.shape == (13,) and cov.shape == (13, 13)
    zs = rows['z']
    q = rows['quantity']
    return zs, rows['mean'].astype(float), q, np.linalg.inv(cov), cov


@lru_cache(maxsize=1)
def load_sn():
    sn_dir = os.path.join(COSMO_TOOLS_DIR, 'DES-SN5YR', '4_DISTANCES_COVMAT')
    rows = []
    with open(os.path.join(sn_dir, 'DES-Dovekie_HD.csv')) as fh:
        for line in fh:
            if line.startswith('SN:'):
                p = line.split(); rows.append((float(p[3]), float(p[4]), float(p[5])))
    zHD, zHEL, mu = np.array(rows).T
    npz = np.load(os.path.join(sn_dir, 'STAT+SYS.npz'))
    n = int(npz[npz.files[0]][0])
    ic = np.zeros((n, n)); ic[np.triu_indices(n)] = npz[npz.files[1]]
    il = np.tril_indices(n, -1); ic[il] = ic.T[il]
    return zHD, zHEL, mu, ic, float(ic.sum()), ic.sum(axis=1)


# CMB compression prior, DESI DR2 (arXiv:2503.14738) Appendix A eqs. A1, A2.  Printed mean theta* = 0.01041 is rounded;
# we use 0.010411 (their eq. 16 / Planck 100theta*=1.04110) -- see note.  Switch with THETA_MEAN.
THETA_MEAN = 0.010411
MUC = np.array([THETA_MEAN, 0.02223, 0.14208])
CC = 1e-9 * np.array([[0.006621, 0.12444, -1.1929], [0.12444, 21.344, -94.001], [-1.1929, -94.001, 1488.4]])
ICC = np.linalg.inv(CC)

# calibration constants of the approximate z*, z_drag + integration pipeline (set by calibrate.py; defaults = 1.0)
CAL = dict(KSTAR=1.0, KDRAG=1.0, wb0=0.02223, wbc0=0.14208, st_b=0.0, st_c=0.0, rd_b=0.0, rd_c=0.0)
try:
    import json
    _p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'calibration.json')
    if os.path.exists(_p):
        CAL.update({k: v for k, v in json.load(open(_p)).items() if k in CAL})
except Exception:
    pass


def cal_factors(wb, wbc):
    """multiplicative calibration of r_* (so theta*) and r_d: constant fixed at one point + local linear terms in (wb, wbc)."""
    db = wb - CAL['wb0']; dc = wbc - CAL['wbc0']
    return (CAL['KSTAR'] * (1 + CAL['st_b'] * db + CAL['st_c'] * dc),
            CAL['KDRAG'] * (1 + CAL['rd_b'] * db + CAL['rd_c'] * dc))


def observables(g, wb, wbc, d, zs=None):
    """d = post() output.  Returns dict: DVrs/DMrs/DHrs for the 13 DESI entries (vector 'bao'), theta, rd, h, mu-model pieces."""
    wb = np.atleast_1d(wb); wbc = np.atleast_1d(wbc)
    tau, rs, E = d['tau'], d['rs'], d['E']
    zbao, _, qbao, _, _ = load_bao()
    wm = wbc + 0.0   # CMB-prior omega_bc enters the fit formulae (massless-nu approx; absorbed in calibration)
    zst = zstar_HS(wb, wm); zd = zdrag_EH(wb, wm)
    ks_, kd_ = cal_factors(wb, wbc)
    rstar = ks_ * interp_rows(g, rs, -np.log(1 + zst))
    rd = kd_ * CH * interp_rows(g, rs, -np.log(1 + zd))
    tau0 = tau[:, -1]
    DMst = tau0 - interp_rows(g, tau, -np.log(1 + zst))
    theta = rstar / DMst
    ub = np.unique(zbao)
    lnz = -np.log(1 + ub)
    DM = tau0[:, None] - _interp_nodes(g, tau, lnz)          # (n, nz) in c/H100 units
    DH = 1.0 / _interp_nodes(g, E, lnz)
    DV = np.cbrt(ub[None, :] * DM ** 2 * DH)
    out = np.empty((tau.shape[0], 13))
    for j, (z, qq) in enumerate(zip(zbao, qbao)):
        c = int(np.where(ub == z)[0][0])
        src = DV if qq.startswith('DV') else (DM if qq.startswith('DM') else DH)
        out[:, j] = src[:, c] * CH / rd
    return dict(bao=out, theta=theta, rd=rd, h=E[:, -1], tau0=tau0, rstar=rstar)


@lru_cache(maxsize=1)
def _sn_prep():
    zHD, zHEL, mu, ic, s, ic1 = load_sn()
    return zHD, zHEL, mu, ic, s, ic1


def chi2_bao(o):
    _, mean, _, icov, _ = load_bao()
    r = o['bao'] - mean[None, :]
    return np.einsum('ij,jk,ik->i', r, icov, r)


def chi2_cmb(o, wb, wbc):
    wb = np.atleast_1d(wb); wbc = np.atleast_1d(wbc)
    dc = np.stack([o['theta'] - MUC[0], wb - MUC[1], wbc - MUC[2]], axis=1)
    return np.einsum('ij,jk,ik->i', dc, ICC, dc)


def chi2_sn(g, d, tau0):
    """Marginalised over the absolute-magnitude offset M analytically."""
    zHD, zHEL, mu, ic, s, ic1 = _sn_prep()
    tau = d['tau']
    DM = (tau0[:, None] - _interp_nodes(g, tau, -np.log(1 + zHD))) * CH          # Mpc
    mum = 5 * np.log10((1 + zHEL)[None, :] * DM) + 25.0
    delta = mum - mu[None, :]
    t = delta @ ic
    return np.einsum('ij,ij->i', t, delta) - (delta @ ic1) ** 2 / s


def total_chi2(g, wb, wbc, LAM, tau_ks, rs_ks, parts=False):
    d = post(g, wb, wbc, LAM, tau_ks, rs_ks)
    o = observables(g, wb, wbc, d)
    cb = chi2_bao(o); cc = chi2_cmb(o, wb, wbc); cs = chi2_sn(g, d, o['tau0'])
    if parts:
        return cb + cc + cs, dict(bao=cb, cmb=cc, sn=cs, h=o['h'], theta=o['theta'], rd=o['rd'])
    return cb + cc + cs


def lcdm_arrays(g, h, wb, wbc):
    """Lambda_hat arrays (constant) for flat LCDM with free h; returns LAM, tau_ks, rs_ks.  omega_Lambda = h^2 - E2base(a=1)."""
    h = np.atleast_1d(h); wb = np.atleast_1d(wb); wbc = np.atleast_1d(wbc)
    B1 = g.BR[-1] + wbc
    lam = 3.0 * (h ** 2 - B1)
    LAM = np.repeat(lam[:, None], g.Kp + 1, axis=1)
    tk, rk, I, V = prestart(g, wbc, wb)
    return LAM, tk, rk


def de_arrays(g, h, wb, wbc, w0, wa):
    """CPL dark energy (flat): rho_DE/rho_DE0 = a^{-3(1+w0+wa)} exp(-3 wa (1-a)); Lambda_hat/3 = omega_DE f(a)."""
    h = np.atleast_1d(h); wbc = np.atleast_1d(wbc)
    B1 = g.BR[-1] + wbc
    wde = h ** 2 - B1
    a = g.a[g.ks:]
    f = a[None, :] ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a[None, :]))
    LAM = 3.0 * wde[:, None] * f
    tk, rk, I, V = prestart(g, wbc, np.atleast_1d(wb))
    return LAM, tk, rk


def m2_arrays(g, wbc, wb, omega_hat):
    """Model 2: Omega_Lambda(a) = tanh(omega_hat) = rho_L/rho_tot, E^2 = B/(1-Omega_Lambda).  omega_hat: (n, Kp+1)."""
    wbc = np.atleast_1d(wbc)
    B = g.BR[None, g.ks:] + wbc[:, None] * g.ainv3[None, g.ks:]
    Om = np.tanh(omega_hat)
    LAM = 3.0 * B * Om / (1.0 - Om)
    tk, rk, I, V = prestart(g, wbc, np.atleast_1d(wb))
    return LAM, tk, rk
