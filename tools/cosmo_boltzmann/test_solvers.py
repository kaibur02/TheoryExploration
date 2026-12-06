import sys, os, time, math
sys.path.insert(0, '/tmp/cosmo_tools/class_public/python')
sys.path.insert(0, '/tmp/cosmo_tools/planck-lite-py')
import numpy as np
import camb
from classy import Class
from planck_lite_py import PlanckLitePy
from planckpr4lensing import PlanckPR4LensingMarged

# 1. Test PlanckLitePy
pl = PlanckLitePy(data_directory='/tmp/cosmo_tools/planck-lite-py/data', year=2018, spectra='TTTEEE', use_low_ell_bins=True)

# 2. Test PlanckPR4LensingMarged directly via cobaya CMBlikes loader
pr4_dir = '/tmp/cosmo_tools/planck_PR4_lensing/planckpr4lensing/data_pr4'
# Inspect bandpowers, cov, window, fiducial correction
bp_data = np.loadtxt(os.path.join(pr4_dir, 'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_bandpowers.dat'))
cov_pr4 = np.loadtxt(os.path.join(pr4_dir, 'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged_cov.dat'))
corr_fid = np.loadtxt(os.path.join(pr4_dir, 'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged_lensing_fiducial_correction.dat'))
print(f"PR4 lensing: {len(bp_data)} bins, cov shape {cov_pr4.shape}, corr_fid shape {corr_fid.shape}")
# Load window matrices for the 9 bins
w_dir = os.path.join(pr4_dir, 'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_window')
dw_dir = os.path.join(pr4_dir, 'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged_lens_delta_window')
print("Window files:", sorted(os.listdir(w_dir))[:5], "total:", len(os.listdir(w_dir)))
w0 = np.loadtxt(os.path.join(w_dir, 'window1.dat'))
print("window1 shape:", w0.shape, "first rows:", w0[:3])

# 3. Test DES-Dovekie SN loader (SNANA whitespace format)
sn_dir = '/tmp/cosmo_tools/DES-SN5YR/4_DISTANCES_COVMAT'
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
print(f"DES-Dovekie SNe: {len(zHD_sn)} SNe, z in [{zHD_sn.min():.4f}, {zHD_sn.max():.4f}], inv_cov shape {icov_sn.shape}")

# 4. Cross-check CLASS vs CAMB at fiducial LCDM and Closure 1 (gamma_d = +0.001)
h, wb, wc, As, ns, tau = 0.6736, 0.02237, 0.1200, 2.10e-9, 0.9649, 0.0544
Tcmb = 2.7255

def run_class(h, wb, wc, As, ns, tau, gamma_d=0.0, closure=2, lmax=2550, need_pk=False):
    c = Class()
    pars = {
        'output': 'tCl,pCl,lCl' + (',mPk' if need_pk else ''),
        'lensing': 'yes',
        'l_max_scalars': lmax,
        'h': h,
        'omega_b': wb,
        'A_s': As,
        'n_s': ns,
        'tau_reio': tau,
        'N_ur': 2.0328,
        'N_ncdm': 1,
        'm_ncdm': 0.06,
        'T_cmb': Tcmb,
        'non linear': 'halofit',
    }
    if need_pk:
        pars['P_k_max_1/Mpc'] = 1.0
    pars['omega_cdm'] = wc
    pars['gamma_udiff'] = gamma_d
    pars['udiff_closure'] = closure
    if closure == 1:
        pars['gauge'] = 'newtonian'
    else:
        pars['gauge'] = 'synchronous'
    c.set(pars)
    c.compute()
    cls = c.lensed_cl(lmax)
    ll = cls['ell']
    fac = ll * (ll + 1) / (2.0 * np.pi) * (Tcmb * 1e6)**2
    Dltt = cls['tt'] * fac
    Dlte = cls['te'] * fac
    Dlee = cls['ee'] * fac
    # Lensing potential C_L^{pp}: CLASS returns cl['pp'] = C_L^{phi phi} (dimensionless)
    Clpp = cls['pp']
    rd = c.rs_drag()
    sig8 = c.sigma8() if need_pk else float('nan')
    bg = c.get_background()
    c.struct_cleanup()
    c.empty()
    return ll, Dltt, Dlte, Dlee, Clpp, rd, sig8

t0 = time.time()
ll, tt_0, te_0, ee_0, pp_0, rd_0, s8_0 = run_class(h, wb, wc, As, ns, tau, gamma_d=0.0, closure=2, need_pk=True)
t1 = time.time()
_, tt_c1, te_c1, ee_c1, pp_c1, rd_c1, s8_c1 = run_class(h, wb, wc, As, ns, tau, gamma_d=0.001, closure=1, need_pk=True)
t2 = time.time()
_, tt_c2, te_c2, ee_c2, pp_c2, rd_c2, s8_c2 = run_class(h, wb, wc, As, ns, tau, gamma_d=0.001, closure=2, need_pk=True)
t3 = time.time()

print(f"\nTiming: LCDM={t1-t0:.2f}s, Closure1={t2-t1:.2f}s, Closure2={t3-t2:.2f}s")
print(f"LCDM:     rd={rd_0:.3f} Mpc, sigma8={s8_0:.4f}, logL_Planck={pl.loglike(tt_0[2:], te_0[2:], ee_0[2:]):.2f}")
print(f"Closure1 (gd=+0.001): rd={rd_c1:.3f} Mpc, sigma8={s8_c1:.4f}, logL_Planck={pl.loglike(tt_c1[2:], te_c1[2:], ee_c1[2:]):.2f}")
print(f"Closure2 (gd=+0.001): rd={rd_c2:.3f} Mpc, sigma8={s8_c2:.4f}, logL_Planck={pl.loglike(tt_c2[2:], te_c2[2:], ee_c2[2:]):.2f}")
print(f"Closure1 vs LCDM: C_L^pp ratio at L=100: {pp_c1[100]/pp_0[100]:.4f}, L=400: {pp_c1[400]/pp_0[400]:.4f}")
print(f"Closure2 vs LCDM: C_L^pp ratio at L=100: {pp_c2[100]/pp_0[100]:.4f}, L=400: {pp_c2[400]/pp_0[400]:.4f}")

# Cross-check LCDM against CAMB 2.0.5!
cp = camb.CAMBparams()
cp.set_cosmology(H0=h*100, ombh2=wb, omch2=wc, mnu=0.06, omk=0, tau=tau)
cp.InitPower.set_params(As=As, ns=ns)
cp.set_for_lmax(2550, lens_potential_accuracy=1)
res = camb.get_results(cp)
powers = res.get_cmb_power_spectra(cp, CMB_unit='muK', raw_cl=False)
tot = powers['total']
tt_camb = tot[:2551, 0]
rel_diff_tt = np.max(np.abs(tt_camb[30:2000] - tt_0[30:2000]) / tt_0[30:2000])
print(f"\nCross-check CLASS vs CAMB (LCDM): max rel diff TT (l=30..2000) = {rel_diff_tt:.4f}, CAMB logL_Planck = {pl.loglike(tot[2:2551,0], tot[2:2551,3], tot[2:2551,1]):.2f}")
