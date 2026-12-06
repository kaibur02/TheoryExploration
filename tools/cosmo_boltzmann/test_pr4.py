import sys, os
sys.path.insert(0, '/tmp/cosmo_tools/class_public/python')
import numpy as np
from classy import Class
from planckpr4lensing import PlanckPR4LensingMarged

# Inspect how CMBlikes computes logp for PlanckPR4LensingMarged
pr4_dir = '/tmp/cosmo_tools/planck_PR4_lensing/planckpr4lensing/data_pr4'
bp = np.loadtxt(os.path.join(pr4_dir, 'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_bandpowers.dat'))
cov = np.loadtxt(os.path.join(pr4_dir, 'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged_cov.dat'))
corr = np.loadtxt(os.path.join(pr4_dir, 'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged_lensing_fiducial_correction.dat'))
print("Bandpowers (col 0 = bin, col 1 = value):", bp)
print("Fiducial correction:", corr)

# Load window and delta_window
W = np.zeros((9, 2501))
dW = np.zeros((9, 2501))
for i in range(9):
    wi = np.loadtxt(os.path.join(pr4_dir, f'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_window/window{i+1}.dat'))
    W[i, wi[:, 0].astype(int)] = wi[:, 1]
    dwi = np.loadtxt(os.path.join(pr4_dir, f'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1_CMBmarged_lens_delta_window/window{i+1}.dat'))
    dW[i, dwi[:, 0].astype(int)] = dwi[:, 1]

# Compute CLASS fiducial LCDM C_L^pp
c = Class()
c.set({
    'output': 'tCl,pCl,lCl', 'lensing': 'yes', 'l_max_scalars': 2550,
    'h': 0.6736, 'omega_b': 0.02237, 'omega_cdm': 0.1200,
    'A_s': 2.1e-9, 'n_s': 0.9649, 'tau_reio': 0.0544,
    'N_ur': 2.0328, 'N_ncdm': 1, 'm_ncdm': 0.06, 'T_cmb': 2.7255,
    'non linear': 'halofit',
})
c.compute()
cls = c.lensed_cl(2500)
ll = cls['ell']
clpp = cls['pp']
# Check both conventions: [L(L+1)]^2/(2pi) C_L^pp vs L(L+1)/(2pi) C_L^pp
dlpp_L4 = (ll * (ll + 1.0))**2 / (2.0 * np.pi) * clpp
# Check against FFP10_wdipole_lenspotentialCls.dat!
ffp = np.loadtxt(os.path.join(pr4_dir, 'FFP10_wdipole_lenspotentialCls.dat'))
print("FFP10 ell=100 col 5 (PP):", ffp[98, 5], "CLASS [L(L+1)]^2/(2pi) C_L^pp at L=100:", dlpp_L4[100])
# Compute theory bandpower with linear correction:
# cl_th = W @ dlpp + dW @ (dlpp - dlpp_fid) = (W + dW) @ dlpp - dW @ dlpp_fid; wait: corr = dW @ dlpp_fid!
dlpp_fid = np.zeros(2501)
dlpp_fid[ffp[:2499, 0].astype(int)] = ffp[:2499, 5]
print("Compare dW @ dlpp_fid vs corr[:,1]:", np.max(np.abs(dW @ dlpp_fid - corr[:, 1])))
# Wait: check whether corr[:,1] = -(dW @ dlpp_fid) or +(dW @ dlpp_fid) or ratio!
print("dW @ dlpp_fid:", (dW @ dlpp_fid)[:4])
print("corr[:,1]:    ", corr[:4, 1])
print("W @ dlpp_fid: ", (W @ dlpp_fid)[:4])
print("bp[:,1]:      ", bp[:4, 1])
icov = np.linalg.inv(cov)
th_bp = (W + dW) @ dlpp_L4 + corr[:, 1]
th_bp_minus = (W + dW) @ dlpp_L4 - corr[:, 1]
th_bp_nocorr = W @ dlpp_L4
for label, tb in [("W + dW + corr", th_bp), ("W + dW - corr", th_bp_minus), ("W only", th_bp_nocorr)]:
    r = tb - bp[:, 1]
    print(f"{label:15s}: chi2 = {float(r @ icov @ r):.3f} (9 bins)")
c.struct_cleanup(); c.empty()
