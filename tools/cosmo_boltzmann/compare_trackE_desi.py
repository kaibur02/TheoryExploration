#!/usr/bin/env python3
"""Compare a P4-E1 LCDM fit against the verified DESI DR2 paper and VAC products."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from run_trackE_clean import BAO_DATA, BAO_STEM, FIT_KEYS, Class, bao_chi2, model_parameters
import numpy as np
from cobaya.conventions import Const
from cobaya.likelihoods.bao.desi_dr2.desi_bao_all import desi_bao_all


VAC = 'https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params'
DATASET = 'desi-bao-all_planck2018-lowl-TT-clik_planck2018-lowl-EE-clik_'
REFERENCES = {
    'cam': ('planck-NPIPE-highl-CamSpec-TTTEEE',
            '7867c93c487b668d9474630d8822640b8d26fa8ce6efeeb3fde0c9950cbe57fa',
            'ff31a9a51f401a5897e10fd5ee375ec6d2c93fdfe62c4ef4ffbd45bc6d3923ce'),
    'plik': ('planck2018-highl-plik-TTTEEE',
             '0335a05497fd48f34bb86e49c2e24701058252cc31bee1055ed4771391fed879',
             'd9d1a556b275b99121d423da2ad1e23994bcc9ef838fbcae1cc0ff56bfa09eed'),
}
SOURCE_KEYS = {'H0': 'H0', 'omegam': 'Omega_m', 'sigma8': 'sigma8', 'chi2__BAO': 'chi2_bao'}


def read_verified(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f'Unexpected SHA-256 for {path}')
    return data.decode()


def read_references(directory):
    references = {}
    for tag, (high_ell, stats_digest, min_digest) in REFERENCES.items():
        source = f'base/{DATASET}{high_ell}_planck-act-dr6-lensing'
        stats = read_verified(directory / f'desi_{tag}_p4e1.margestats', stats_digest)
        minimum = read_verified(directory / f'desi_{tag}_p4e1.minimum', min_digest)
        posterior, map_fit = {}, {}
        for row in stats.splitlines():
            cols = row.split()
            if not cols or cols[0] not in ('H0', 'omegam', 'sigma8'):
                continue
            value, symmetric, upper, lower = re.match(
                r'([\d.]+)(?:\\pm ([\d.]+)|\^\{\+([\d.]+)\}_\{-([\d.]+)\})',
                ' '.join(cols[1:])).groups()
            posterior[SOURCE_KEYS[cols[0]]] = {
                'mean': float(value), 'plus': float(symmetric or upper), 'minus': float(symmetric or lower),
            }
        for row in minimum.splitlines():
            cols = row.split()
            if len(cols) > 2 and cols[2] in SOURCE_KEYS and cols[0].isdigit():
                map_fit[SOURCE_KEYS[cols[2]]] = float(cols[1])
        assert len(posterior) == 3 and len(map_fit) == 4
        references[tag] = {
            'posterior': posterior, 'map': map_fit,
            'posterior_url': f'{VAC}/cobaya/{source}/chain.margestats',
            'map_url': f'{VAC}/iminuit/{source}/bestfit.minimum',
            'posterior_sha256': stats_digest, 'map_sha256': min_digest,
        }

    # Table 5 and Eq. (21) identify the baseline posterior.
    assert references['cam']['posterior']['H0'] == dict(mean=68.17, plus=.28, minus=.28)
    assert references['cam']['posterior']['Omega_m'] == dict(mean=.3027, plus=.0036, minus=.0036)
    return references


class BAOProvider:
    """Expose CLASS distances in the units expected by Cobaya."""
    def __init__(self, cosmo):
        self.cosmo = cosmo

    def get_param(self, name):
        assert name == 'rdrag'
        return self.cosmo.rs_drag()

    def get_angular_diameter_distance(self, z):
        return np.atleast_1d(self.cosmo.angular_distance(z))

    def get_Hubble(self, z, units):
        factor = Const.c_km_s if units == 'km/s/Mpc' else 1.
        return np.atleast_1d(self.cosmo.Hubble(z)) * factor


class PinnedDESIBAO(desi_bao_all):
    # Setup already verifies the supplied files against pinned checksums.
    install_options = {}


def compare_bao(fit):
    reference = PinnedDESIBAO(info={
        'path': str(BAO_DATA),
        'rs_fid': 1.,
        'measurements_file': BAO_STEM + '_mean.txt',
        'cov_file': BAO_STEM + '_cov.txt',
    })
    c = Class()
    c.set(model_parameters([fit[key] for key in FIT_KEYS], 2, 0., 'halofit'))
    try:
        c.compute()
        reference.initialize_with_provider(BAOProvider(c))
        reported = bao_chi2(c)
        cobaya = -2 * float(reference.logp())
    finally:
        c.struct_cleanup()
        c.empty()
    np.testing.assert_allclose(reported, fit['chi2_bao'], rtol=0, atol=1e-10)
    np.testing.assert_allclose(reported, cobaya, rtol=0, atol=1e-10)
    return cobaya


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fit', type=Path)
    parser.add_argument('reference_dir', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    fit = json.loads(args.fit.read_text())['fit']
    assert fit['gamma_d'] == 0.0, 'The DESI comparison requires fixed-gamma ΛCDM'
    refs = read_references(args.reference_dir)
    measured = {'H0': fit['h'] * 100, 'Omega_m': fit['Om_m'],
                'sigma8': fit['sigma8'], 'chi2_bao': fit['chi2_bao']}
    for comparison in refs.values():
        differences = {}
        for key, stats in comparison['posterior'].items():
            delta = measured[key] - stats['mean']
            scale = stats['plus'] if delta >= 0 else stats['minus']
            differences[key] = delta / scale
        comparison['offsets_in_posterior_68pct_widths'] = differences
        comparison['bao_chi2_offset_from_map'] = measured['chi2_bao'] - comparison['map']['chi2_bao']
    result = {
        'table_5': 'https://arxiv.org/html/2503.14738v3#S6.T5',
        'bao_only_paper_chi2': 10.2,
        'track_e_best_fit': measured,
        'cobaya_bao_chi2_at_track_e_best_fit': compare_bao(fit),
        'desi_dr2': refs,
    }
    encoded = json.dumps(result, indent=2, allow_nan=False) + '\n'
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end='')
    for tag, comparison in refs.items():
        offsets = comparison['offsets_in_posterior_68pct_widths']
        assert all(abs(delta) <= 1.1 for delta in offsets.values()), (tag, offsets)


if __name__ == '__main__':
    main()
