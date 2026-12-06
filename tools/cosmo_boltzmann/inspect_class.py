import re

for fn in ['/tmp/cosmo_tools/class_public/source/background.c',
           '/tmp/cosmo_tools/class_public/source/perturbations.c',
           '/tmp/cosmo_tools/class_public/include/background.h',
           '/tmp/cosmo_tools/class_public/source/input.c']:
    lines = open(fn).read().splitlines()
    print(f"=== {fn} ===")
    for i, ln in enumerate(lines, 1):
        if re.search(r'rho_cdm|delta_cdm|Omega0_cdm|index_bg_rho_lambda', ln):
            print(f"  L{i}: {ln.rstrip()[:115]}")
