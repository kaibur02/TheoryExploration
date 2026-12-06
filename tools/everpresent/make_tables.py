#!/usr/bin/env python3
"""Print the markdown tables used in research_notes/Phase 4/EV1_everpresent_lambda.md from results_ev1.json."""
import json, sys
r = json.load(open(sys.argv[1]))
ZL = r['Z_LCDM_rel']
def f(x, d=2):
    return '—' if x is None else ('%.*e' % (d, x))
print('### Plain Monte Carlo (stage A + refined nuisance fit)')
print('| alpha | generated | completed (p_c) | median dchi2 | 5th pct | best dchi2 (all) | # dchi2<4 / <0 | frac<4 (subsample) |')
print('|---|---|---|---|---|---|---|---|')
for a, m in r['mc'].items():
    print('| %s | %d | %d (%.3g) | %s | %s | %s | %d / %d | %s |' % (a, m['n_gen'], m['n_comp'], m['p_complete'],
          '%.3g' % m['sub_median'] if m['sub_median'] is not None else '—', '%.3g' % m['sub_p5'] if m['sub_p5'] is not None else '—',
          '%.1f' % m['best_dchi2'] if m['best_dchi2'] is not None else '—', m['n_lt4_all'], m['n_lt0_all'],
          '%.3g' % m['frac_lt4'] if m['frac_lt4'] is not None else '—'))
print()
print('### Subset simulation (Model 1, baseline settings)')
print('| alpha | reps | L_uncond mean [min, max] | B = L/Z_LCDM | P(dchi2<4) | P(dchi2<0) | c_last |')
print('|---|---|---|---|---|---|---|')
for a, s in r['ss'].get('base', {}).items():
    if 'L_uncond' not in s:
        print('| %s | %d | no completed history | | | | |' % (a, s['reps'])); continue
    F4 = [x for x in s['F4'] if x]; F0 = [x for x in s['F0'] if x]
    print('| %s | %d | %s [%s, %s] | %s | %s | %s | %s |' % (a, s['reps'], f(s['L_uncond']), f(s['L_uncond_min']), f(s['L_uncond_max']),
          f(s['L_uncond'] / ZL), f(sum(F4) / len(F4)) if F4 else '—', f(sum(F0) / len(F0)) if F0 else '—', ', '.join('%.1f' % c for c in s['c_last'])))
for tag, tab in r['ss'].items():
    if tag == 'base': continue
    print(); print('### sensitivity:', tag)
    for a, s in tab.items():
        if 'L_uncond' in s: print('| %s | reps %d | L_uncond %s | B %s | c_last %s | p_c %s |' % (a, s['reps'], f(s['L_uncond']), f(s['L_uncond'] / ZL), s['c_last'], s.get('p_complete')))
print(); print('### Model 2 (alpha-tilde grid, mu = 1.108)')
for tag, tab in r['ss_m2'].items():
    for a, s in tab.items():
        if 'L_uncond' in s:
            F4 = [x for x in s['F4'] if x]; F0 = [x for x in s['F0'] if x]
            print('| %s | reps %d | L %s (min %s, max %s) | B %s | F4 %s | F0 %s | c_last %s |' % (a, s['reps'], f(s['L_uncond']), f(s['L_uncond_min']), f(s['L_uncond_max']), f(s['L_uncond'] / ZL), f(sum(F4) / len(F4)) if F4 else '-', f(sum(F0) / len(F0)) if F0 else '-', ['%.1f' % c for c in s['c_last']]))
print()
print('unfinished runs (upper bounds):')
for k, v in r.get('unfinished', {}).items(): print('-', k, 'L <= %.2e (c_last %.1f after %d levels)' % (v['L_upper'], v['c_last'], v['J']))
print()
print('alpha-marginal:', json.dumps(r.get('alpha_marginal', {})))
