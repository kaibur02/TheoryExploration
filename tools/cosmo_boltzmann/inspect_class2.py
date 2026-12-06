import re
for fn, pat in [
    ('/tmp/cosmo_tools/class_public/source/background.c', r'dp_dloga|index_bg_H_prime'),
    ('/tmp/cosmo_tools/class_public/source/perturbations.c', r'metric_continuity\s*=|index_mt_h_prime|index_mt_alpha_prime'),
]:
    lines = open(fn).read().splitlines()
    print(f"=== {fn} ===")
    for i, ln in enumerate(lines, 1):
        if re.search(pat, ln):
            print(f"  L{i}: {ln.rstrip()[:120]}")
