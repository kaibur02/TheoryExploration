#!/usr/bin/env python3
"""Verify the supported diffusion conversions and compare gamma=0 to upstream CLASS."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'

import numpy as np
from scipy.interpolate import CubicSpline

TOOLS = Path(os.environ.get('COSMO_TOOLS_DIR', '/tmp/cosmo_tools'))
CLASS_DIR = Path(os.environ.get('TRACK_E_CLASS_DIR', TOOLS / 'class_public_p4e1'))
UPSTREAM = TOOLS / 'class_public_p4e1_vanilla'
PAR = dict(h=0.6736, omega_b=0.02237, omega_cdm=0.12, A_s=2.1e-9, n_s=0.9649,
           z_reio=7.67, N_ur=2.0328, N_ncdm=1, m_ncdm=0.06, T_cmb=2.7255)
KINDS = ('synchronous', 'newtonian')


def class_factory(path):
    sys.path.insert(0, str(path / 'python'))
    from classy import Class
    return Class


def snapshot(directory, patched, out):
    Class = class_factory(directory)
    data = {}
    for closure, gauge in enumerate(reversed(KINDS), 1):
        c = Class()
        params = dict(PAR, output='tCl,pCl,lCl,mPk,mTk,vTk', gauge=gauge, lensing='yes',
                      l_max_scalars=2520, z_pk='0, 5',
                      **{'non linear': 'halofit', 'P_k_max_1/Mpc': 1.})
        if patched:
            params.update(gamma_udiff=0., udiff_closure=closure)
        c.set(params)
        c.compute()
        for family, values in (('raw', c.raw_cl(2508)), ('lensed', c.lensed_cl(2508)),
                               ('background', c.get_background()), ('thermo', c.get_thermodynamics()),
                               ('transfer', c.get_transfer(5.))):
            data.update({f'{gauge}/{family}/{key}': value for key, value in values.items()})
        data[f'{gauge}/derived'] = [c.h(), c.Omega_m(), c.sigma8(), c.rs_drag(), c.tau_reio()]
        data[f'{gauge}/pk'] = c.get_pk_all(np.geomspace(0.001, 0.5, 20), 0., pk_output='non_linear')
        data[f'{gauge}/pk_linear'] = c.get_pk_all(np.geomspace(0.001, 0.5, 20), 0., pk_output='linear')
        c.struct_cleanup()
        c.empty()
    np.savez(out, **data)


def compare_upstream():
    with TemporaryDirectory(dir=TOOLS, prefix='p4e1-compare-') as scratch:
        outputs = [Path(scratch) / name for name in ('upstream.npz', 'patched.npz')]
        for directory, patched, out in zip((UPSTREAM, CLASS_DIR), ('no', 'yes'), outputs):
            subprocess.run([sys.executable, '-B', __file__, '--snapshot', str(directory), patched,
                            str(out)], check=True)
        with np.load(outputs[0]) as ref, np.load(outputs[1]) as test:
            assert set(ref.files) == set(test.files)
            for key in ref.files:
                np.testing.assert_array_equal(test[key], ref[key], err_msg=key, strict=True)
            return {'compared_arrays': len(ref.files), 'gauges': list(KINDS), 'exact_equality': True}


def growth(Class, gamma):
    c = Class()
    c.set(dict(output='mTk', h=0.6736, omega_b=0.001, omega_cdm=0.44, YHe=0.24, N_ur=0.01,
               N_ncdm=0, gamma_udiff=gamma, udiff_closure=2, gauge='synchronous', z_pk='20, 5'))
    c.compute()
    early, late = c.get_transfer(20.), c.get_transfer(5.)
    k = early['k (h/Mpc)']
    i = np.argmin(np.abs(k - 0.05))
    out = {'k_h_Mpc': float(k[i]),
           'p': float(np.log(late['d_cdm'][i] / early['d_cdm'][i]) / np.log(21 / 6)),
           'phi_ratio': float(late['phi'][i] / early['phi'][i])}
    c.struct_cleanup()
    c.empty()
    return out


def check_conversions(Class, gamma):
    k = 0.002  # 1/Mpc, large enough scales to resolve the gauge correction.
    params = dict(PAR, output='mTk,vTk,mPk', gamma_udiff=gamma, udiff_closure=2, gauge='synchronous',
                  k_output_values=k, z_pk='5', **{'P_k_max_1/Mpc': 1.})
    sync, converted = Class(), Class()
    sync.set(dict(params, get_perturbations_in_current_gauge='yes', matter_source_in_current_gauge='yes'))
    converted.set(params)
    for c in (sync, converted):
        c.compute()

    raw, newt = (c.get_perturbations()['scalar'][0] for c in (sync, converted))
    np.testing.assert_array_equal(raw['tau [Mpc]'], newt['tau [Mpc]'])
    tau, a = raw['tau [Mpc]'], raw['a']
    bg = sync.get_background()
    bg_tau = bg['conf. time [Mpc]']
    aH = a * CubicSpline(bg_tau, bg['H [1/Mpc]'])(tau)
    subset = (a > 0.02) & (a < 0.7)
    alpha = (newt['theta_b'] - raw['theta_b']) / k**2
    delta_shift = -3 * (1 + gamma) * aH * alpha
    np.testing.assert_allclose((newt['delta_cdm'] - raw['delta_cdm'])[subset],
                               delta_shift[subset], rtol=2e-5, atol=1e-11)
    np.testing.assert_allclose(newt['theta_cdm'][subset], (k**2 * alpha)[subset],
                               rtol=1e-11, atol=1e-14)

    # Total-matter comoving density uses the full massive-neutrino density
    # and pressure, and the CDM exchange term in rho_m'.
    raw_t, invariant = (c.get_transfer(5.) for c in (sync, converted))
    k_out = raw_t['k (h/Mpc)'] * sync.h()
    np.testing.assert_array_equal(raw_t['k (h/Mpc)'], invariant['k (h/Mpc)'])
    a5 = 1 / 6
    tau5 = CubicSpline(bg['z'][::-1], bg_tau[::-1])(5.)
    rb, rc, rn, pn = [float(CubicSpline(bg_tau, bg[key])(tau5))
                      for key in ('(.)rho_b', '(.)rho_cdm', '(.)rho_ncdm[0]', '(.)p_ncdm[0]')]
    rho = rb + rc + rn
    theta_rho = rb * raw_t['t_b'] + (rn + pn) * raw_t['t_ncdm[0]']
    expected_shift = (3 * a5 * sync.Hubble(5.) * (1 + gamma * rc / (rho + pn))
                      * theta_rho / rho / k_out**2)
    measured_shift = invariant['d_m'] - raw_t['d_m']
    mask = (k_out > 0.001) & (k_out < 0.02)
    np.testing.assert_allclose(measured_shift[mask], expected_shift[mask], rtol=5e-4, atol=4e-7)

    rho_cb = rb + rc
    delta_cb = (rb * raw_t['d_b'] + rc * raw_t['d_cdm']) / rho_cb
    delta_cb += (3 * a5 * sync.Hubble(5.) * (1 + gamma * rc / rho_cb)
                 * (rb * raw_t['t_b'] / rho_cb) / k_out**2)
    power_m = converted.get_pk_all(k_out[mask], 5., pk_output='linear')
    power_cb = converted.get_pk_all(k_out[mask], 5., pk_output='linear', cdmbar=True)
    cb_ratio = (delta_cb[mask] / invariant['d_m'][mask])**2
    np.testing.assert_allclose(power_cb / power_m, cb_ratio, rtol=2e-4, atol=1e-7)

    result = {'k_1_Mpc': k, 'delta_cdm_max_abs_error': float(np.max(
        np.abs((newt['delta_cdm'] - raw['delta_cdm'] - delta_shift)[subset]))),
        'matter_source_z': 5., 'matter_source_modes': int(mask.sum()),
        'cb_power_ratio_max_abs_error': float(np.max(np.abs(power_cb / power_m - cb_ratio))),
        'matter_shift_max_abs_error': float(np.max(np.abs(measured_shift[mask] - expected_shift[mask])))}
    for c in (sync, converted):
        c.struct_cleanup()
        c.empty()
    return result


def check_guards(Class, gamma):
    from classy import CosmoSevereError

    errors = (
        ({'udiff_closure': 1, 'gauge': 'synchronous'}, 'requires Newtonian gauge'),
        ({'udiff_closure': 2, 'gauge': 'newtonian'}, 'requires Newtonian gauge'),
        ({'udiff_closure': 3}, 'must be 1 or 2'),
        ({'extra_metric_transfer_functions': 'yes'}, 'h cannot be inferred from delta_cdm'),
        ({'nbody_gauge_transfer_functions': 'yes'}, 'N-body gauge transfers are unsupported'),
        ({'ic': 'cdi'}, 'only adiabatic scalar initial conditions'),
        ({'Omega_k': 0.01}, 'requires flat CDM plus Lambda'),
    )
    for override, message in errors:
        c = Class()
        c.set(dict(PAR, output='mTk', gamma_udiff=gamma, **override))
        try:
            c.compute()
        except CosmoSevereError as exc:
            assert message in str(exc), str(exc)
        else:
            raise AssertionError(f'Unsupported setup was accepted: {override}')
        finally:
            c.struct_cleanup()
            c.empty()
    return len(errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gamma', type=float, default=0.001)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--snapshot', nargs=3, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.snapshot:
        directory, patched, out = args.snapshot
        snapshot(Path(directory), patched == 'yes', Path(out))
        return
    if not 0 < abs(args.gamma) <= 0.01:
        parser.error('--gamma must have nonzero magnitude at most 0.01')

    Class = class_factory(CLASS_DIR)
    baseline, coupled = (growth(Class, g) for g in (0., args.gamma))
    measured_shift = coupled['p'] - baseline['p']
    expected_shift = 3 * args.gamma
    assert abs(measured_shift - expected_shift) < 2e-4
    assert abs(coupled['phi_ratio'] - 1) < 2e-3
    results = {
        'gamma_udiff': args.gamma,
        'growth_z_from_to': [20, 5],
        'uncoupled': baseline,
        'closure_2': coupled,
        'growth_exponent_shift': measured_shift,
        'limiting_growth_exponent_shift': expected_shift,
        'conversions': check_conversions(Class, args.gamma),
        'unsupported_inputs_rejected': check_guards(Class, args.gamma),
        'gamma_zero_vs_upstream': compare_upstream(),
    }
    encoded = json.dumps(results, indent=2, allow_nan=False) + '\n'
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end='')


if __name__ == '__main__':
    main()
