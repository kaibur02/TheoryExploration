import sys, os, math
sys.path.insert(0, '/tmp/cosmo_tools/class_public/python')
sys.path.insert(0, '/tmp/cosmo_tools/planck-lite-py')
import numpy as np
from classy import Class
from planckpr4lensing import PlanckPR4LensingMarged

# 1. Verify PlanckPR4LensingMarged exact bandpower formula vs official Cobaya class
pr4_dir = '/tmp/cosmo_tools/planck_PR4_lensing/planckpr4lensing/data_pr4'
# Read dataset file to check exact normalization (cl_lensing_unit: L(L+1)/(2pi) or [L(L+1)]^2/(2pi)?)
with open(os.path.join(pr4_dir, 'pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1.dataset')) as f:
    print("=== PR4 dataset config ===")
    print(f.read())

# 2. Verify Closure 2 exact matter-era growth exponent p = 1 + 3*gamma_d and constant Phi!
def check_closure2_growth(gd=0.01):
    c = Class()
    c.set({
        'output': 'mTk',
        'h': 0.6736, 'omega_b': 1e-3, 'omega_cdm': 0.44, 'YHe': 0.24,
        'N_ur': 0.01, 'N_ncdm': 0,
        'gamma_udiff': gd, 'udiff_closure': 2, 'gauge': 'synchronous',
        'z_pk': '20, 10, 5, 2',
    })
    c.compute()
    # Compare delta_cdm and phi at k ~ 0.05 Mpc^-1 across z = 20 -> 5 (pure matter era)
    t20 = c.get_transfer(z=20.0)
    t10 = c.get_transfer(z=10.0)
    t5  = c.get_transfer(z=5.0)
    idx = np.argmin(np.abs(t10['k (h/Mpc)'] - 0.05))
    k_val = t10['k (h/Mpc)'][idx]
    d20, d10, d5 = abs(t20['d_cdm'][idx]), abs(t10['d_cdm'][idx]), abs(t5['d_cdm'][idx])
    p_meas = math.log(d5 / d20) / math.log(21.0 / 6.0)
    p_pred = 1.0 + 3.0 * gd
    # Also check Newtonian potential phi (CLASS outputs phi in transfer if requested, or check a^2 * rho_c * delta_c!)
    # Check a^2 * rho_c * delta_c invariance: ratio (a5/a20)^(-1-3*gd) * (d5/d20)
    phi_ratio = ((6.0 / 21.0)**(1.0 + 3.0 * gd)) * (d5 / d20)
    print(f"Closure 2 growth test (gamma_d={gd}, k={k_val:.4f} h/Mpc, z=20->5):")
    print(f"  Measured growth exponent p = {p_meas:.6f} vs exact 1+3*gamma_d = {p_pred:.6f} (err={abs(p_meas-p_pred):.2e})")
    print(f"  Matter-era potential ratio Phi(z=5)/Phi(z=20) = {phi_ratio:.6f} (exact = 1.000000!)")
    c.struct_cleanup(); c.empty()

check_closure2_growth(0.0)
check_closure2_growth(0.01)
check_closure2_growth(-0.01)

# 3. Verify gauge invariance at gamma_d = 0 between Newtonian (udiff_closure=1) and Synchronous (udiff_closure=2)
def get_cl(closure):
    c = Class()
    c.set({
        'output': 'tCl,pCl,lCl', 'lensing': 'yes', 'l_max_scalars': 2550,
        'h': 0.6736, 'omega_b': 0.02237, 'omega_cdm': 0.1200,
        'A_s': 2.1e-9, 'n_s': 0.9649, 'tau_reio': 0.0544,
        'N_ur': 2.0328, 'N_ncdm': 1, 'm_ncdm': 0.06, 'T_cmb': 2.7255,
        'gamma_udiff': 0.0, 'udiff_closure': closure,
        'gauge': 'newtonian' if closure == 1 else 'synchronous',
    })
    c.compute()
    cls = c.lensed_cl(2550)
    c.struct_cleanup(); c.empty()
    return cls

c1_0 = get_cl(1)
c2_0 = get_cl(2)
rel_gauge_tt = np.max(np.abs(c1_0['tt'][2:] - c2_0['tt'][2:]) / c2_0['tt'][2:])
rel_gauge_pp = np.max(np.abs(c1_0['pp'][2:1000] - c2_0['pp'][2:1000]) / c2_0['pp'][2:1000])
print(f"\nGauge invariance check at gamma_d=0 (Newtonian vs Synchronous): max rel diff TT={rel_gauge_tt:.2e}, PP={rel_gauge_pp:.2e}")
