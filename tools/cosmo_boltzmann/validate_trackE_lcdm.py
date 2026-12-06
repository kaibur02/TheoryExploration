#!/usr/bin/env python3
"""Fit only the gamma_udiff=0 P4-E1 likelihood and record its best-fit point."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import time

from run_trackE_clean import COSMO_TOOLS_DIR, run_job


STARTS = (
    (1.0421, 0.02236, 0.1177, 3.037, 0.971, 7.3),
    (1.0411, 0.02237, 0.1200, 3.044, 0.965, 7.7),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=Path(COSMO_TOOLS_DIR) / 'trackE_lcdm_validation.json')
    parser.add_argument('--maxfun', type=int, default=145)
    parser.add_argument('--starts', type=int, choices=(1, 2), default=2)
    parser.add_argument('--seed', type=float, nargs=6, metavar='COORD',
                        help='replace the first start in the order shown in fit_coordinates')
    parser.add_argument('--rho-beg', type=float, default=0.35)
    args = parser.parse_args()
    if args.maxfun < 20:
        parser.error('--maxfun must be at least 20')

    seeds = (tuple(args.seed) if args.seed else STARTS[0], *STARTS[1:])[:args.starts]
    jobs = [(f'start_{i}', 'CMB+BAO', 2, False, 0.0, 0.0, (0., 0.),
             'halofit', seed, args.rho_beg, 3e-4, args.maxfun)
            for i, seed in enumerate(seeds, 1)]
    start = time.monotonic()
    with ProcessPoolExecutor(max_workers=args.starts) as pool:
        fits = dict(pool.map(run_job, jobs))
    best = min(fits, key=lambda tag: fits[tag]['chi2_tot'])
    results = {
        'pipeline': 'P4-E1',
        'likelihood': ['Planck 2018 plik-lite TTTEEE (ell >= 30)',
                       'Planck 2018 SimAll EE (2 <= ell <= 29)',
                       'Planck PR4 lensing (CMB-conditioned)',
                       'DESI DR2 BAO (released 13-element vector)'],
        'nonlinear': 'halofit',
        'fit_coordinates': ['100*theta_s', 'omega_b', 'omega_cdm', 'ln(10^10 A_s)', 'n_s', 'z_reio'],
        'maxfun_per_start': args.maxfun,
        'rho_beg': args.rho_beg,
        'best_start': best,
        'fit': fits[best],
        'optimizer_runs': {tag: {
            'start': seed, 'chi2_tot': fits[tag]['chi2_tot'], 'nfev': fits[tag]['nfev'],
            'status': fits[tag]['optimizer_status'], 'flag': fits[tag]['optimizer_flag'],
        } for tag, seed in zip(fits, seeds, strict=True)},
        'elapsed_s': round(time.monotonic() - start, 1),
    }
    encoded = json.dumps(results, indent=2, allow_nan=False) + '\n'
    args.output.write_text(encoded)
    print(encoded, end='')


if __name__ == '__main__':
    main()
