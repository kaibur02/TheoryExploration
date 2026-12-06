#!/usr/bin/env python3
"""
High-precision, noise-tolerant, warm-started Track E likelihood fits & profile-chi2 scans.
Fixes all 4 numerical/statistical issues in run_trackE_parallel.py:
  1. Exact CubicSpline interpolation for DES-Dovekie SNe (eliminates +0.659 linear-interp bias; exact to 2.7e-5).
  2. Profiled Planck calibration nuisance calPlanck (1.000 +- 0.0025 prior) on every evaluation.
  3. z_reio parameterization (eliminates CLASS tau_reio shooting jitter) + noise-tolerant BOBYQA
     (objfun_has_noise=True) warm-started from the best known points with Stage-3 polish.
  4. Strictly self-consistent best-fit parameter reporting across all datasets.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'

import sys, time, math, json
from concurrent.futures import ProcessPoolExecutor, as_completed
COSMO_TOOLS_DIR = os.environ.get('COSMO_TOOLS_DIR', '/tmp/cosmo_tools')
sys.path.insert(0, os.path.join(COSMO_TOOLS_DIR, 'class_public', 'python'))
sys.path.insert(0, os.path.join(COSMO_TOOLS_DIR, 'planck-lite-py'))
import numpy as np
from scipy import optimize
from scipy.interpolate import CubicSpline
import pybobyqa
from classy import Class
from planck_lite_py import PlanckLitePy
from planckpr4lensing import PlanckPR4LensingMarged

Tcmb = 2.7255
_CTX = None

def get_ctx():
    global _CTX
    if _CTX is not None:
        return _CTX
    pl_like = PlanckLitePy(data_directory=os.path.join(COSMO_TOOLS_DIR, 'planck-lite-py', 'data'),
                           year=2018, spectra='TTTEEE', use_low_ell_bins=True)
    pr4_like = PlanckPR4LensingMarged()

    # DESI DR2 BAO (13 measurements)
    zB_bao = 0.295; DV_B, sDV_B = 7.942, 0.075
    bao_rows = [
        (0.510, 13.588, 0.167, 21.863, 0.425, -0.459),
        (0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
        (0.934, 21.576, 0.152, 17.641, 0.193, -0.416),
        (1.321, 27.601, 0.318, 14.176, 0.221, -0.434),
        (1.484, 30.512, 0.760, 12.817, 0.516, -0.500),
        (2.330, 38.988, 0.531,  8.632, 0.101, -0.431),
    ]
    zs_bao = np.array([r[0] for r in bao_rows])
    dvec_bao = [DV_B]; Cb = np.zeros((13, 13)); Cb[0, 0] = sDV_B**2
    for k, (z, dm, sdm, dh, sdh, rho) in enumerate(bao_rows):
        i = 1 + 2 * k; dvec_bao += [dm, dh]
        Cb[i, i] = sdm**2; Cb[i + 1, i + 1] = sdh**2
        Cb[i, i + 1] = Cb[i + 1, i] = rho * sdm * sdh
    dvec_bao = np.array(dvec_bao)
    iCb_bao = np.linalg.inv(Cb)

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

    _CTX = (pl_like, pr4_like, zB_bao, zs_bao, dvec_bao, iCb_bao,
            zHD_sn, zHEL_sn, mu_sn, icov_sn, C_sn_sum, icov_sn_ones, z_grid_sn)
    return _CTX

def eval_model(theta, closure=2, gamma_fixed=None, nl='halofit', need_pk=False):
    (pl_like, pr4_like, zB_bao, zs_bao, dvec_bao, iCb_bao,
     zHD_sn, zHEL_sn, mu_sn, icov_sn, C_sn_sum, icov_sn_ones, z_grid_sn) = get_ctx()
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

    As = math.exp(ln10As) * 1e-10
    c = Class()
    pars = {
        'output': 'tCl,pCl,lCl' + (',mPk' if need_pk else ''),
        'lensing': 'yes',
        'l_max_scalars': 2520,
        '100*theta_s': float(th100),
        'omega_b': float(wb),
        'omega_cdm': float(wc),
        'A_s': float(As),
        'n_s': float(ns),
        'z_reio': float(zre),
        'N_ur': 2.0328,
        'N_ncdm': 1,
        'm_ncdm': 0.06,
        'T_cmb': Tcmb,
        'gamma_udiff': float(gd),
        'udiff_closure': int(closure),
        'gauge': 'newtonian' if closure == 1 else 'synchronous',
    }
    if nl:
        pars['non linear'] = nl
    if need_pk:
        pars['P_k_max_1/Mpc'] = 1.0
    try:
        c.set(pars)
        c.compute()
        tau = float(c.tau_reio())
        cls = c.lensed_cl(2508)
        ll = cls['ell']
        fac = ll * (ll + 1.0) / (2.0 * np.pi) * (Tcmb * 1e6)**2
        tt, te, ee = (cls['tt'] * fac)[2:], (cls['te'] * fac)[2:], (cls['ee'] * fac)[2:]

        # Profile over Planck calibration calPlanck (1.000 +- 0.0025 Gaussian prior)
        def f_cal(cal):
            pl_like.calPlanck = cal
            return -2.0 * float(pl_like.loglike(tt, te, ee, ellmin=2)) + ((cal - 1.0) / 0.0025)**2
        rcal = optimize.minimize_scalar(f_cal, bounds=(0.985, 1.015), method='bounded', options={'xatol': 1e-6})
        cal_best = float(rcal.x)
        pl_like.calPlanck = cal_best
        chi2_pl = -2.0 * float(pl_like.loglike(tt, te, ee, ellmin=2))
        chi2_cal = ((cal_best - 1.0) / 0.0025)**2
        pl_like.calPlanck = 1.0

        chi2_tau = ((tau - 0.0544) / 0.0073)**2
        dlpp = (ll[:2501] * (ll[:2501] + 1.0))**2 / (2.0 * np.pi) * cls['pp'][:2501]
        chi2_lens = -2.0 * float(pr4_like.log_likelihood({'pp': dlpp}))

        rd = c.rs_drag()
        DM_B = (1.0 + zB_bao) * c.angular_distance(zB_bao)
        DH_B = 1.0 / c.Hubble(zB_bao)
        obs_bao = np.empty(13)
        obs_bao[0] = (zB_bao * DM_B**2 * DH_B)**(1.0 / 3.0) / rd
        for k, z in enumerate(zs_bao):
            obs_bao[1 + 2 * k] = (1.0 + z) * c.angular_distance(float(z)) / rd
            obs_bao[2 + 2 * k] = (1.0 / c.Hubble(float(z))) / rd
        db = obs_bao - dvec_bao
        chi2_bao = float(db @ iCb_bao @ db)

        # Exact CubicSpline DA(z) interpolation for DES-Dovekie 1820 SNe (exact to 2.7e-5!)
        DA_grid = np.array([c.angular_distance(float(z)) for z in z_grid_sn])
        DA_sn = CubicSpline(z_grid_sn, DA_grid)(zHD_sn)
        mu_mod = 5.0 * np.log10((1.0 + zHD_sn) * (1.0 + zHEL_sn) * DA_sn) + 25.0
        delta_sn = mu_mod - mu_sn
        chi2_sn = float(delta_sn @ (icov_sn @ delta_sn)) - (float(delta_sn @ icov_sn_ones)**2) / C_sn_sum

        sig8 = float(c.sigma8()) if need_pk else float('nan')
        Om_m = float(c.Omega_m())
        h_val = float(c.h())
        S8 = sig8 * math.sqrt(Om_m / 0.3) if need_pk else float('nan')
        c.struct_cleanup(); c.empty()
        return dict(
            chi2_pl=chi2_pl, chi2_cal=chi2_cal, calPlanck=cal_best,
            chi2_tau=chi2_tau, chi2_lens=chi2_lens,
            chi2_bao=chi2_bao, chi2_sn=chi2_sn,
            rd=float(rd), h=h_val, Om_m=Om_m, sigma8=sig8, S8=S8,
            theta100=float(th100), wb=float(wb), wc=float(wc),
            ln10As=float(ln10As), ns=float(ns), z_reio=float(zre), tau=tau, gamma_d=float(gd),
        )
    except Exception:
        try:
            c.struct_cleanup(); c.empty()
        except Exception:
            pass
        return None

SC_6 = np.array([0.0005, 0.0002, 0.0020, 0.020, 0.006, 0.7])
LB_6 = np.array([1.0380, 0.0205, 0.1050, 2.900, 0.930, 5.0])
UB_6 = np.array([1.0460, 0.0245, 0.1350, 3.200, 1.000, 11.5])

def run_job(job):
    tag, ds, closure, free_gamma, gd_init, gd_scale, gd_bounds, nl, x_start, rhobeg, rhoend, maxfun = job
    def total_chi2(res):
        c2 = res['chi2_pl'] + res['chi2_cal'] + res['chi2_tau'] + res['chi2_lens']
        if 'BAO' in ds: c2 += res['chi2_bao']
        if 'SN' in ds:  c2 += res['chi2_sn']
        return c2

    t0 = time.time()
    if not free_gamma:
        x0 = np.array(x_start[:6], dtype=float)
        sc = SC_6.copy()
        lb, ub = (LB_6 - x0) / sc, (UB_6 - x0) / sc
        def obj(u):
            r = eval_model(x0 + u * sc, closure=closure, gamma_fixed=gd_init, nl=nl, need_pk=False)
            return total_chi2(r) if r is not None else 1e9
        sol = pybobyqa.solve(obj, np.zeros(6), bounds=(lb, ub), rhobeg=rhobeg, rhoend=rhoend,
                             maxfun=maxfun, objfun_has_noise=True, scaling_within_bounds=False)
        th_best = x0 + sol.x * sc
        res_best = eval_model(th_best, closure=closure, gamma_fixed=gd_init, nl=nl, need_pk=True)
    else:
        x0 = np.append(np.array(x_start[:6], dtype=float), gd_init)
        sc = np.append(SC_6, gd_scale)
        lb, ub = (np.append(LB_6, gd_bounds[0]) - x0) / sc, (np.append(UB_6, gd_bounds[1]) - x0) / sc
        def obj(u):
            r = eval_model(x0 + u * sc, closure=closure, gamma_fixed=None, nl=nl, need_pk=False)
            return total_chi2(r) if r is not None else 1e9
        sol = pybobyqa.solve(obj, np.zeros(7), bounds=(lb, ub), rhobeg=rhobeg, rhoend=rhoend,
                             maxfun=maxfun, objfun_has_noise=True, scaling_within_bounds=False)
        th_best = x0 + sol.x * sc
        res_best = eval_model(th_best, closure=closure, gamma_fixed=None, nl=nl, need_pk=True)

    res_best['chi2_tot'] = total_chi2(res_best)
    res_best['nfev'] = int(sol.nf)
    res_best['elapsed_s'] = round(time.time() - t0, 1)
    return tag, res_best

if __name__ == '__main__':
    t_all = time.time()
    # Warm-start from prior fits if available; otherwise start from Planck 2018 fiducial seeds
    seed_candidates = [
        os.path.join(COSMO_TOOLS_DIR, 'trackE_full_fits.json'),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), 'trackE_clean_fits.json'),
    ]
    seed_path = next((p for p in seed_candidates if os.path.exists(p)), None)
    if seed_path is not None:
        with open(seed_path) as fh:
            old = json.load(fh)
        def seed_from(rec):
            zre = rec.get('z_reio', max(5.5, min(10.5, 7.65 + (rec['tau'] - 0.0544) * 95.0)))
            return [rec['theta100'], rec['wb'], rec['wc'], rec['ln10As'], rec['ns'], zre]

        s_cmb_l = seed_from(old['global_fits']['A_CMB_LCDM'])
        s_cmb_c = seed_from(old['global_fits']['A_CMB_C2'])
        s_bao_l = seed_from(old['global_fits']['A_CMBBAO_LCDM'])
        s_bao_c = seed_from(old['global_fits']['A_CMBBAO_C2'])
        s_all_l = seed_from(old['global_fits']['A_CMBBAOSN_LCDM'])
        s_all_c = seed_from(old['global_fits']['A_CMBBAOSN_C2'])
    else:
        fid = [1.0411, 0.02237, 0.1200, 3.044, 0.9649, 7.67]
        s_cmb_l = s_cmb_c = s_bao_l = s_bao_c = s_all_l = s_all_c = fid

    stage1_jobs = [
        ("A_CMB_LCDM",         "CMB",        2, False, 0.0,     0.0005, (-0.01,0.01), "halofit", s_cmb_l, 0.25, 2e-4, 130),
        ("A_CMB_C2",           "CMB",        2, True,  -0.0004, 0.0005, (-0.01,0.01), "halofit", s_cmb_c, 0.25, 2e-4, 150),
        ("A_CMBBAO_LCDM",      "CMB+BAO",    2, False, 0.0,     0.0005, (-0.01,0.01), "halofit", s_bao_l, 0.25, 2e-4, 130),
        ("A_CMBBAO_C2",        "CMB+BAO",    2, True,  0.00067, 0.0005, (-0.01,0.01), "halofit", s_bao_c, 0.25, 2e-4, 150),
        ("A_CMBBAOSN_LCDM",    "CMB+BAO+SN", 2, False, 0.0,     0.0005, (-0.01,0.01), "halofit", s_all_l, 0.25, 2e-4, 130),
        ("A_CMBBAOSN_C2",      "CMB+BAO+SN", 2, True,  0.00060, 0.0005, (-0.01,0.01), "halofit", s_all_c, 0.25, 2e-4, 150),
        ("A_CMB_LCDM_lin",     "CMB",        1, False, 0.0,     1e-5,   (0.0, 1e-3),  "",        s_cmb_l, 0.25, 2e-4, 130),
        ("A_CMBBAOSN_LCDM_lin","CMB+BAO+SN", 1, False, 0.0,     1e-5,   (0.0, 1e-3),  "",        s_all_l, 0.25, 2e-4, 130),
    ]
    out = {}
    print("=== STAGE 1: WARM-STARTED HIGH-PRECISION GLOBAL MINIMA (8 jobs, 10 workers) ===", flush=True)
    with ProcessPoolExecutor(max_workers=10) as ex:
        futs = [ex.submit(run_job, j) for j in stage1_jobs]
        for f in as_completed(futs):
            tag, res = f.result()
            out[tag] = res
            print(f"  {tag:22s}: chi2={res['chi2_tot']:8.3f} | gd={res['gamma_d']:+.5f}, H0={res['h']*100:.2f}, Om={res['Om_m']:.4f}, s8={res['sigma8']:.4f}, cal={res['calPlanck']:.5f} | pl={res['chi2_pl']:.2f}, lens={res['chi2_lens']:.2f}, bao={res['chi2_bao']:.2f}, sn={res['chi2_sn']:.2f} (nfev={res['nfev']}, {res['elapsed_s']}s)", flush=True)

    stage2_jobs = []
    for ptag, ds, ref_key, grid in [
        ("P_C2_CMB",        "CMB",        "A_CMB_C2",        [-0.0008, -0.0004, 0.0, 0.0004, 0.0008, 0.00107]),
        ("P_C2_CMBBAO",     "CMB+BAO",    "A_CMBBAO_C2",     [-0.0004, 0.0, 0.00025, 0.00045, 0.00065, 0.0009, 0.00107]),
        ("P_C2_CMBBAOSN",   "CMB+BAO+SN", "A_CMBBAOSN_C2",   [-0.0004, 0.0, 0.00025, 0.00045, 0.00065, 0.0009, 0.00107]),
    ]:
        r0 = out[ref_key]
        x0 = [r0['theta100'], r0['wb'], r0['wc'], r0['ln10As'], r0['ns'], r0['z_reio']]
        for gv in grid:
            if abs(gv) < 1e-9:
                continue  # reuse converged global LCDM directly!
            stage2_jobs.append((f"{ptag}:{gv:+.5f}", ds, 2, False, gv, 0.0, (-0.01,0.01), "halofit", x0, 0.20, 3e-4, 95))

    for ptag, ds, ref_key, grid in [
        ("P_C1_CMB",      "CMB",        "A_CMB_LCDM_lin",      [2e-7, 5e-7, 1e-6, 2e-6, 5e-6, 1.07e-3]),
        ("P_C1_CMBBAOSN", "CMB+BAO+SN", "A_CMBBAOSN_LCDM_lin", [2e-7, 5e-7, 1e-6, 2e-6, 5e-6, 1.07e-3]),
    ]:
        r0 = out[ref_key]
        x0 = [r0['theta100'], r0['wb'], r0['wc'], r0['ln10As'], r0['ns'], r0['z_reio']]
        for gv in grid:
            stage2_jobs.append((f"{ptag}:{gv:.2e}", ds, 1, False, gv, 0.0, (0.0,1e-2), "", x0, 0.20, 3e-4, 95))

    print(f"\n=== STAGE 2: HIGH-PRECISION PROFILE SCANS ({len(stage2_jobs)} jobs, 10 workers) ===", flush=True)
    profiles = {}
    with ProcessPoolExecutor(max_workers=10) as ex:
        futs = [ex.submit(run_job, j) for j in stage2_jobs]
        for f in as_completed(futs):
            tag, res = f.result()
            group, _ = tag.split(':')
            profiles.setdefault(group, []).append(res)
            print(f"  {tag:28s}: chi2={res['chi2_tot']:8.3f} | H0={res['h']*100:.2f}, s8={res['sigma8']:.4f}, pl={res['chi2_pl']:.2f}, lens={res['chi2_lens']:.2f}, bao={res['chi2_bao']:.2f}, sn={res['chi2_sn']:.2f} (nfev={res['nfev']}, {res['elapsed_s']}s)", flush=True)

    # Insert exact global LCDM (gd=0) into Closure 2 profiles
    profiles["P_C2_CMB"].append(out["A_CMB_LCDM"])
    profiles["P_C2_CMBBAO"].append(out["A_CMBBAO_LCDM"])
    profiles["P_C2_CMBBAOSN"].append(out["A_CMBBAOSN_LCDM"])

    # Stage 3: Polish any global C2 fit if a profile point beat it!
    polish_jobs = []
    for gkey, pkey, ds in [
        ("A_CMB_C2",        "P_C2_CMB",      "CMB"),
        ("A_CMBBAO_C2",     "P_C2_CMBBAO",   "CMB+BAO"),
        ("A_CMBBAOSN_C2",   "P_C2_CMBBAOSN", "CMB+BAO+SN"),
    ]:
        best_p = min(profiles[pkey], key=lambda r: r['chi2_tot'])
        if best_p['chi2_tot'] < out[gkey]['chi2_tot'] - 0.02:
            print(f"  [POLISH] {gkey}: profile beat global ({best_p['chi2_tot']:.3f} < {out[gkey]['chi2_tot']:.3f}) -> polishing!", flush=True)
            x0 = [best_p['theta100'], best_p['wb'], best_p['wc'], best_p['ln10As'], best_p['ns'], best_p['z_reio']]
            polish_jobs.append((gkey, ds, 2, True, best_p['gamma_d'], 0.00025, (-0.01,0.01), "halofit", x0, 0.12, 1e-4, 110))
    if polish_jobs:
        with ProcessPoolExecutor(max_workers=len(polish_jobs)) as ex:
            for tag, res in ex.map(run_job, polish_jobs):
                if res['chi2_tot'] < out[tag]['chi2_tot']:
                    out[tag] = res
                    print(f"  [POLISHED] {tag:20s}: chi2={res['chi2_tot']:8.3f} | gd={res['gamma_d']:+.5f}, H0={res['h']*100:.2f}, s8={res['sigma8']:.4f}", flush=True)

    summary = {"global_fits": out, "profiles": {}}
    print("\n=== SUMMARY OF CLEAN HIGH-PRECISION CONSTRAINTS ===", flush=True)
    for grp, lcdm_key, c2_key in [
        ("P_C2_CMB",      "A_CMB_LCDM",      "A_CMB_C2"),
        ("P_C2_CMBBAO",   "A_CMBBAO_LCDM",   "A_CMBBAO_C2"),
        ("P_C2_CMBBAOSN", "A_CMBBAOSN_LCDM", "A_CMBBAOSN_C2"),
    ]:
        pts = sorted(profiles[grp], key=lambda r: r['gamma_d'])
        c0 = out[lcdm_key]['chi2_tot']
        c2_best = out[c2_key]['chi2_tot']
        gd_b = out[c2_key]['gamma_d']
        # Fit quadratic to profile points + exact global minimum
        all_pts = pts + [out[c2_key]]
        near = [p for p in all_pts if abs(p['gamma_d'] - gd_b) <= 0.00075]
        xs = np.array([p['gamma_d'] for p in near]); ys = np.array([p['chi2_tot'] for p in near])
        poly = np.polyfit(xs, ys, 2)
        sig = math.sqrt(1.0 / poly[0]) if poly[0] > 0 else float('nan')
        gd_min_quad = -poly[1] / (2 * poly[0])
        p_td = [p for p in pts if abs(p['gamma_d'] - 0.00107) < 1e-6][0]
        print(f"[{grp}] global gd={gd_b:+.5f} (quad={gd_min_quad:+.5f}) +- {sig:.5f} ({gd_b/sig:+.2f}s), chi2_LCDM={c0:.3f}, chi2_C2={c2_best:.3f}, dchi2={c2_best-c0:+.3f}; at gd=+0.00107: dchi2={p_td['chi2_tot']-c0:+.3f}")
        summary["profiles"][grp] = dict(
            points=pts, gamma_d_best=float(gd_b), gamma_d_quad=float(gd_min_quad),
            sigma=float(sig), dchi2_best=float(c2_best - c0), dchi2_at_0p00107=float(p_td['chi2_tot'] - c0)
        )

    for grp, lcdm_key in [("P_C1_CMB", "A_CMB_LCDM_lin"), ("P_C1_CMBBAOSN", "A_CMBBAOSN_LCDM_lin")]:
        pts = [out[lcdm_key]] + sorted(profiles[grp], key=lambda r: r['gamma_d'])
        c0 = out[lcdm_key]['chi2_tot']
        gvs = np.array([p['gamma_d'] for p in pts])
        dcs = np.array([p['chi2_tot'] - c0 for p in pts])
        idx_min = int(np.argmin(dcs))
        dcs_rel = dcs - dcs[idx_min]
        gd_95_1s = float(np.interp(2.706, dcs_rel[idx_min:], gvs[idx_min:]))
        gd_95_2s = float(np.interp(3.841, dcs_rel[idx_min:], gvs[idx_min:]))
        p_td = pts[-1]
        print(f"[{grp}] Closure 1 upper bound: gd < {gd_95_1s:.2e} (95% 1-sided, dchi2=2.71), < {gd_95_2s:.2e} (dchi2=3.84); at gd=+0.00107: dchi2={p_td['chi2_tot']-c0:+.1f}!")
        summary["profiles"][grp] = dict(
            points=pts, gd_95_1sided=gd_95_1s, gd_95_dchi2_3p84=gd_95_2s, dchi2_at_0p00107=float(p_td['chi2_tot'] - c0)
        )

    print(f"\nTotal parallel runtime: {time.time() - t_all:.1f}s")
    out_path = os.path.join(COSMO_TOOLS_DIR, 'trackE_clean_fits.json')
    with open(out_path, 'w') as fh:
        json.dump(summary, fh, indent=2)
