#!/usr/bin/env python3
"""Track E likelihood and opt-in diffusion profiles using the P4-E1 inputs."""
import argparse
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'

import sys, time, math, json
from functools import lru_cache
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
COSMO_TOOLS_DIR = os.environ.get('COSMO_TOOLS_DIR', '/tmp/cosmo_tools')
sys.path.insert(0, os.path.join(os.environ.get('TRACK_E_CLASS_DIR', os.path.join(COSMO_TOOLS_DIR, 'class_public_p4e1')), 'python'))
sys.path.insert(0, os.path.join(COSMO_TOOLS_DIR, 'planck-lite-py'))
import numpy as np
from scipy import optimize
from scipy.interpolate import CubicSpline
from scipy.linalg import cho_factor, cho_solve
import pybobyqa
from classy import Class, CosmoComputationError
from cobaya.likelihoods.planck_2018_lowl.EE import EE
from planck_lite_py import PlanckLitePy
from planckpr4lensing import PlanckPR4Lensing, PlanckPR4LensingMarged

Tcmb = 2.7255
BAO_DATA = Path(COSMO_TOOLS_DIR) / 'desi_bao_dr2'
BAO_STEM = 'desi_gaussian_bao_ALL_GCcomb'


@lru_cache(maxsize=1)
def load_bao():
    rows = np.loadtxt(BAO_DATA / (BAO_STEM + '_mean.txt'),
                      dtype=[('z', float), ('mean', float), ('quantity', 'U12')])
    covariance = np.loadtxt(BAO_DATA / (BAO_STEM + '_cov.txt'))
    if (rows.shape != (13,) or covariance.shape != (13, 13)
            or not np.allclose(covariance, covariance.T, rtol=0, atol=1e-12)):
        raise ValueError('Unexpected DESI DR2 vector or covariance')
    return rows, cho_factor(covariance, lower=True)


def bao_chi2(c):
    rows, covariance = load_bao()
    predictions = {}
    rd = c.rs_drag()
    for z in np.unique(rows['z']):
        dm = (1 + z) * c.angular_distance(z)
        dh = 1 / c.Hubble(z)
        predictions[z] = dict(DM_over_rs=dm / rd, DH_over_rs=dh / rd,
                              DV_over_rs=np.cbrt(z * dm**2 * dh) / rd)
    residual = np.array([predictions[z][quantity] for z, _, quantity in rows]) - rows['mean']
    return float(residual @ cho_solve(covariance, residual))


@lru_cache(maxsize=1)
def load_cmb():
    high = PlanckLitePy(data_directory=os.path.join(COSMO_TOOLS_DIR, 'planck-lite-py', 'data'),
                        year=2018, spectra='TTTEEE', use_low_ell_bins=False)
    low = EE(packages_path=COSMO_TOOLS_DIR)
    if low.probEE.shape != (3000, 28):
        raise ValueError('Unexpected Planck 2018 SimAll EE table')
    return high, low, PlanckPR4Lensing(), PlanckPR4LensingMarged()


@lru_cache(maxsize=1)
def load_sn():
    # DES-Dovekie 1820 SNe Ia (STAT+SYS inverse covariance)
    sn_dir = os.path.join(COSMO_TOOLS_DIR, 'DES-SN5YR', '4_DISTANCES_COVMAT')
    rows_sn = []
    with open(os.path.join(sn_dir, 'DES-Dovekie_HD.csv')) as fh:
        for line in fh:
            if line.startswith('SN:'):
                parts = line.split()
                rows_sn.append((float(parts[3]), float(parts[4]), float(parts[5])))
    zHD_sn, zHEL_sn, mu_sn = np.array(rows_sn).T
    sn_npz = np.load(os.path.join(sn_dir, 'STAT+SYS.npz'))
    n_sn = int(sn_npz[sn_npz.files[0]][0])
    icov_sn = np.zeros((n_sn, n_sn))
    icov_sn[np.triu_indices(n_sn)] = sn_npz[sn_npz.files[1]]
    il = np.tril_indices(n_sn, -1)
    icov_sn[il] = icov_sn.T[il]
    C_sn_sum = float(np.sum(icov_sn))
    icov_sn_ones = icov_sn.sum(axis=1)
    z_grid_sn = np.linspace(0.0, 1.25, 120)
    z_grid_sn[0] = 1e-6

    return zHD_sn, zHEL_sn, mu_sn, icov_sn, C_sn_sum, icov_sn_ones, z_grid_sn


def profile_calibration(low_ee, ee, smooth_components):
    # In x = A_planck^-2 the high-l and lensing bandpowers are affine,
    # so their Gaussian chi-square is quadratic. SimAll is constant
    # between the tabulation boundaries of its 28 multipoles.
    x_min, x_max = np.array([1.015, 0.985])**-2
    step = 0.02
    left, center, right = [sum(smooth_components(x**-0.5))
                           for x in (1 - step, 1, 1 + step)]
    quadratic = (left + right - 2 * center) / (2 * step**2)
    linear = (right - left) / (2 * step)

    def smooth(x):
        return quadratic * (x - 1)**2 + linear * (x - 1) + ((x**-0.5 - 1) / 0.0025)**2

    optimum = optimize.minimize_scalar(smooth, bounds=(x_min, x_max), method='bounded',
                                       options={'xatol': 1e-9}).x
    scaled_ee = ee[low_ee._lmin:low_ee._lmax + 1] / low_ee._stepEE
    if np.any(scaled_ee < 0):
        return None
    nrows = low_ee.probEE.shape[0]
    grid = [np.arange(int(value * x_min) + 1, min(int(value * x_max), nrows) + 1) / value
            for value in scaled_ee if value > 0]
    edges = np.unique(np.concatenate(([x_min], *grid, [x_max])))
    lower, upper = edges[:-1], edges[1:]
    indices = (0.5 * (lower + upper)[:, None] * scaled_ee).astype(int)
    valid = np.all(indices < nrows, axis=1)
    if not np.any(valid):
        return None
    low = -2 * low_ee.probEE[np.minimum(indices, nrows - 1), np.arange(scaled_ee.size)].sum(axis=1)
    low[~valid] = np.inf
    # Stay on the selected side of a jump after converting back to A_planck.
    margin = np.minimum(1e-12, (upper - lower) / 4)
    candidates = np.clip(optimum, lower + margin, upper - margin)
    return float(candidates[np.argmin(smooth(candidates) + low)]**-0.5)


def model_parameters(theta, closure, gamma, nl):
    th100, wb, wc, ln10As, ns, zre = theta
    pars = {
        'output': 'tCl,pCl,lCl,mPk',
        'P_k_max_1/Mpc': 1.0,
        'lensing': 'yes',
        'l_max_scalars': 2520,
        '100*theta_s': float(th100),
        'omega_b': float(wb),
        'omega_cdm': float(wc),
        'A_s': math.exp(ln10As) * 1e-10,
        'n_s': float(ns),
        'z_reio': float(zre),
        'N_ur': 2.0328,
        'N_ncdm': 1,
        'm_ncdm': 0.06,
        'T_cmb': Tcmb,
        'gamma_udiff': float(gamma),
        'udiff_closure': int(closure),
        'gauge': 'newtonian' if closure == 1 else 'synchronous',
    }
    if nl:
        pars['non linear'] = nl
    return pars


def eval_model(theta, closure=2, gamma_fixed=None, nl='halofit', need_pk=False,
               datasets='CMB+BAO', lensing='conditioned'):
    pl_like, low_ee, pr4, pr4_marged = load_cmb()
    if gamma_fixed is None:
        th100, wb, wc, ln10As, ns, zre, gd = theta
    else:
        th100, wb, wc, ln10As, ns, zre = theta
        gd = gamma_fixed

    if not (1.035 < th100 < 1.050 and 0.019 < wb < 0.026 and 0.09 < wc < 0.16
            and 2.7 < ln10As < 3.4 and 0.90 < ns < 1.04 and 4.5 < zre < 12.5):
        return None
    if closure == 1 and gd < 0.0:
        return None
    if abs(gd) > 0.02:
        return None

    c = Class()
    pars = model_parameters((th100, wb, wc, ln10As, ns, zre), closure, gd, nl)
    try:
        c.set(pars)
        c.compute()
        tau = float(c.tau_reio())
        cls = c.lensed_cl(2508)
        ll = cls['ell']
        ell_product = ll * (ll + 1.0)
        fac = ell_product / (2.0 * np.pi) * (Tcmb * 1e6)**2
        dls = {key: cls[key] * fac for key in ('tt', 'te', 'ee')}
        dls['pp'] = ell_product**2 / (2.0 * np.pi) * cls['pp']
        tt, te, ee = (dls[key][2:] for key in ('tt', 'te', 'ee'))
        chi2_lens_marged = -2.0 * float(pr4_marged.log_likelihood({'pp': dls['pp']}))

        def smooth_components(cal):
            pl_like.calPlanck = cal
            chi2_high = -2.0 * float(pl_like.loglike(tt, te, ee, ellmin=2))
            chi2_lensing = (chi2_lens_marged if lensing == 'marged' else
                            -2.0 * float(pr4.log_likelihood(dls, A_planck=cal)))
            return chi2_high, chi2_lensing

        cal_best = profile_calibration(low_ee, dls['ee'], smooth_components)
        if cal_best is None:
            return None
        chi2_pl, chi2_lens = smooth_components(cal_best)
        chi2_low_ee = -2.0 * float(low_ee.log_likelihood(dls['ee'], calib=cal_best))
        chi2_cal = ((cal_best - 1.0) / 0.0025)**2

        chi2_bao = bao_chi2(c) if 'BAO' in datasets else 0.0
        chi2_sn = 0.0
        if 'SN' in datasets:
            zHD, zHEL, mu, icov, norm, icov_ones, z_grid = load_sn()
            DA_grid = np.array([c.angular_distance(float(z)) for z in z_grid])
            DA = CubicSpline(z_grid, DA_grid)(zHD)
            mu_model = 5.0 * np.log10((1.0 + zHD) * (1.0 + zHEL) * DA) + 25.0
            delta = mu_model - mu
            chi2_sn = float(delta @ (icov @ delta)) - float(delta @ icov_ones)**2 / norm

        sig8 = float(c.sigma8()) if need_pk else float('nan')
        Om_m = float(c.Omega_m())
        h_val = float(c.h())
        S8 = sig8 * math.sqrt(Om_m / 0.3) if need_pk else float('nan')
        return dict(
            chi2_pl=chi2_pl, chi2_cal=chi2_cal, calPlanck=cal_best,
            chi2_low_ee=chi2_low_ee, chi2_lens=chi2_lens, chi2_lens_marged=chi2_lens_marged,
            chi2_bao=chi2_bao, chi2_sn=chi2_sn,
            rd=float(c.rs_drag()), h=h_val, Om_m=Om_m, sigma8=sig8, S8=S8,
            theta100=float(th100), wb=float(wb), wc=float(wc),
            ln10As=float(ln10As), ns=float(ns), z_reio=float(zre), tau=tau, gamma_d=float(gd),
        )
    except CosmoComputationError:
        if gamma_fixed == 0:
            raise
        return None
    finally:
        c.struct_cleanup()
        c.empty()


SC_6 = np.array([0.0005, 0.0002, 0.0020, 0.020, 0.006, 0.7])
LB_6 = np.array([1.0380, 0.0205, 0.1050, 2.900, 0.930, 5.0])
UB_6 = np.array([1.0460, 0.0245, 0.1350, 3.200, 1.000, 11.5])

def run_job(job):
    tag, ds, closure, free_gamma, gd_init, gd_scale, gd_bounds, nl, x_start, rhobeg, rhoend, maxfun = job
    def total_chi2(res):
        c2 = res['chi2_pl'] + res['chi2_cal'] + res['chi2_low_ee'] + res['chi2_lens']
        if 'BAO' in ds: c2 += res['chi2_bao']
        if 'SN' in ds:  c2 += res['chi2_sn']
        return c2

    t0 = time.time()
    if not free_gamma:
        x0 = np.array(x_start[:6], dtype=float)
        sc = SC_6.copy()
        lb, ub = (LB_6 - x0) / sc, (UB_6 - x0) / sc
        def obj(u):
            r = eval_model(x0 + u * sc, closure=closure, gamma_fixed=gd_init, nl=nl, need_pk=False, datasets=ds)
            return total_chi2(r) if r is not None else 1e9
        sol = pybobyqa.solve(obj, np.zeros(6), bounds=(lb, ub), rhobeg=rhobeg, rhoend=rhoend,
                             maxfun=maxfun, objfun_has_noise=True, scaling_within_bounds=False)
        th_best = x0 + sol.x * sc
        res_best = eval_model(th_best, closure=closure, gamma_fixed=gd_init, nl=nl, need_pk=True, datasets=ds)
    else:
        x0 = np.append(np.array(x_start[:6], dtype=float), gd_init)
        sc = np.append(SC_6, gd_scale)
        lb, ub = (np.append(LB_6, gd_bounds[0]) - x0) / sc, (np.append(UB_6, gd_bounds[1]) - x0) / sc
        def obj(u):
            r = eval_model(x0 + u * sc, closure=closure, gamma_fixed=None, nl=nl, need_pk=False, datasets=ds)
            return total_chi2(r) if r is not None else 1e9
        sol = pybobyqa.solve(obj, np.zeros(7), bounds=(lb, ub), rhobeg=rhobeg, rhoend=rhoend,
                             maxfun=maxfun, objfun_has_noise=True, scaling_within_bounds=False)
        th_best = x0 + sol.x * sc
        res_best = eval_model(th_best, closure=closure, gamma_fixed=None, nl=nl, need_pk=True, datasets=ds)

    if res_best is None:
        raise RuntimeError(f'{tag}: no valid point returned by the optimizer')
    res_best['chi2_tot'] = total_chi2(res_best)
    res_best['optimizer_status'] = sol.msg
    res_best['optimizer_flag'] = int(sol.flag)
    res_best['nfev'] = int(sol.nf)
    res_best['elapsed_s'] = round(time.time() - t0, 1)
    return tag, res_best

FIT_KEYS = ('theta100', 'wb', 'wc', 'ln10As', 'ns', 'z_reio')


def run_profiles(workers, out_path, c2_nl):
    # Historical coordinates are warm starts only. All baselines are reoptimised.
    with (Path(__file__).resolve().parent / 'trackE_clean_fits.json').open() as fh:
        historical = json.load(fh)['global_fits']

    datasets = {'CMB': 'CMB', 'CMBBAO': 'CMB+BAO', 'CMBBAOSN': 'CMB+BAO+SN'}
    grids = {
        'CMB': [-0.0008, -0.0004, 0.0004, 0.0008, 0.00107],
        'CMBBAO': [-0.0004, 0.00025, 0.00045, 0.00065, 0.0009, 0.00107],
        'CMBBAOSN': [-0.0004, 0.00025, 0.00045, 0.00065, 0.0009, 0.00107],
    }
    c1_grid = [2e-7, 5e-7, 1e-6, 2e-6, 5e-6, 1.07e-3]
    t0 = time.monotonic()
    jobs = []
    for key, ds in datasets.items():
        lcdm = [historical[f'A_{key}_LCDM'][name] for name in FIT_KEYS]
        c2 = historical[f'A_{key}_C2']
        c2_seed = [c2[name] for name in FIT_KEYS]
        jobs.extend([
            (f'{key}/C1/LCDM', ds, 1, False, 0., 0., (0., 0.), '', lcdm, 0.25, 2e-4, 130),
            (f'{key}/C2/LCDM', ds, 2, False, 0., 0., (0., 0.), c2_nl, lcdm, 0.25, 2e-4, 130),
            (f'{key}/C2/free', ds, 2, True, c2['gamma_d'], 0.0005, (-0.01, 0.01),
             c2_nl, c2_seed, 0.25, 2e-4, 150),
        ])

    def run_batch(pool, batch):
        results = {}
        for future in as_completed(pool.submit(run_job, job) for job in batch):
            tag, fit = future.result()
            results[tag] = fit
            print(f"{tag}: chi2={fit['chi2_tot']:.4f}, nfev={fit['nfev']}", flush=True)
        return results

    with ProcessPoolExecutor(max_workers=workers) as pool:
        global_fits = run_batch(pool, jobs)
        jobs = []
        for key, ds in datasets.items():
            for closure, grid, nl, seed_type in ((1, c1_grid, '', 'LCDM'), (2, grids[key], c2_nl, 'free')):
                group = f'{key}/C{closure}'
                seed = [global_fits[f'{group}/{seed_type}'][name] for name in FIT_KEYS]
                jobs.extend((f'{group}/{gamma:+.2e}', ds, closure, False, gamma, 0., (0., 0.),
                             nl, seed, 0.20, 3e-4, 95) for gamma in grid)
        points = run_batch(pool, jobs)

        # Restart any C2 free fit that was beaten by a fixed-gamma point.
        polish = []
        for key, ds in datasets.items():
            group = f'{key}/C2'
            best_point = min((fit for tag, fit in points.items() if tag.startswith(group + '/')),
                             key=lambda fit: fit['chi2_tot'])
            if best_point['chi2_tot'] < global_fits[f'{group}/free']['chi2_tot'] - 0.02:
                seed = [best_point[name] for name in FIT_KEYS]
                polish.append((f'{group}/free', ds, 2, True, best_point['gamma_d'],
                               0.00025, (-0.01, 0.01), c2_nl, seed, 0.12, 1e-4, 110))
        for tag, fit in run_batch(pool, polish).items():
            if fit['chi2_tot'] < global_fits[tag]['chi2_tot']:
                global_fits[tag] = fit

    profiles = {}
    for key in datasets:
        for closure in (1, 2):
            group = f'{key}/C{closure}'
            baseline = global_fits[f'{group}/LCDM']
            grid = [baseline] + [fit for tag, fit in points.items() if tag.startswith(group + '/')]
            profiles[group] = [
                dict(point, delta_chi2_vs_lcdm=point['chi2_tot'] - baseline['chi2_tot'])
                for point in sorted(grid, key=lambda fit: fit['gamma_d'])
            ]
    summary = {'pipeline': 'P4-E1', 'lensing': 'conditioned',
               'closure_2_nonlinear': c2_nl or 'linear', 'global_fits': global_fits,
               'profiles': profiles, 'elapsed_s': round(time.monotonic() - t0, 1)}
    out_path.write_text(json.dumps(summary, indent=2, allow_nan=False) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profiles', action='store_true', required=True,
                        help='explicitly run the deferred Closure 1/2 fits and profiles')
    parser.add_argument('--workers', type=int, choices=range(1, 11), default=4)
    parser.add_argument('--output', type=Path,
                        default=Path(COSMO_TOOLS_DIR) / 'trackE_p4_profiles.json')
    parser.add_argument('--closure2-nonlinear', choices=('linear', 'halofit'), default='linear',
                        help='Halofit for interacting CDM is an exploratory option')
    args = parser.parse_args()
    run_profiles(args.workers, args.output, '' if args.closure2_nonlinear == 'linear' else 'halofit')
