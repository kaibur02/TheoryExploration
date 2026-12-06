#!/usr/bin/env python3
"""Aggregate plain-MC (run_ev1.py npz) and subset-simulation (subset_sim.py / model2.py json) outputs into results_ev1.json
and a text table.   python aggregate.py MC_DIR SS_DIR OUT_JSON"""
import sys, os, json, glob
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
mc_dir, ss_dir, out = sys.argv[1], sys.argv[2], sys.argv[3]
LCD = json.load(open(os.path.join(here, 'lcdm_evidence.json')))
ZL = LCD['Z_laplace']; VBOX = LCD['Vbox']; LTOT = 1649.871
res = dict(Z_LCDM_rel=ZL, mc={}, ss={}, ss_m2={})

# ---------------- plain MC
for f in sorted(glob.glob(os.path.join(mc_dir, 'mc_*.npz')), key=lambda s: float(os.path.basename(s)[3:-4])):
    z = np.load(f); al = float(z['alpha'])
    ngen, ncomp = int(z['n_gen']), int(z['n_comp'])
    cd = z['cand_chi2'] - LTOT; sd = z['sub_chi2'] - LTOT
    ch = z['cand_hess']; ok = np.isfinite(cd) & (np.all(np.isfinite(ch.reshape(len(ch), -1)), axis=1) if len(ch) else np.zeros(0, bool))
    lap = np.zeros(len(cd))
    for i in np.where(ok)[0]:
        Hm = ch[i]; w = np.linalg.eigvalsh(Hm)
        lap[i] = 2 * np.pi / np.sqrt(np.prod(np.maximum(w, 1e-30) / 2)) / VBOX if np.all(w > 0) else np.nan
    wprof = np.exp(-cd[np.isfinite(cd)] / 2)
    L_prof = wprof.sum() / ngen
    L_marg = np.nansum(np.where(ok, np.exp(-cd / 2) * lap, 0.0)) / ngen
    allc = np.concatenate([cd[np.isfinite(cd)], sd[np.isfinite(sd)]])
    r = dict(alpha=al, n_gen=ngen, n_comp=ncomp, p_complete=ncomp / ngen, n_cand=int(len(cd)), n_sub=int(len(sd)),
             best_dchi2=float(allc.min()) if allc.size else None,
             sub_median=float(np.median(sd)) if sd.size else None, sub_p5=float(np.percentile(sd, 5)) if sd.size else None,
             sub_min=float(sd.min()) if sd.size else None,
             frac_lt0=float(np.mean(sd < 0)) if sd.size else None, frac_lt4=float(np.mean(sd < 4)) if sd.size else None,
             n_lt0_all=int(np.sum(allc < 0)), n_lt4_all=int(np.sum(allc < 4)),
             bao_x0_min=float(z['stageA_bao'].min()) if z['stageA_bao'].size else None,
             bao_x0_p1=float(np.percentile(z['stageA_bao'], 1)) if z['stageA_bao'].size else None,
             L_prof_mc=float(L_prof), L_marg_mc=float(L_marg),
             best_list=[float(v) for v in np.sort(allc)[:5]])
    res['mc'][str(al)] = r

# ---------------- subset simulation
EXP10 = np.exp(10.0)       # Delta chi^2 floor assumption for bounds: Delta >= -20  =>  exp(-Delta/2) <= e^10
def summarize(js):
    good = [j for j in js if j.get('L_cond') is not None]
    r = dict(reps=len(js))
    if not good:
        r.update(n_draw=js[0]['n_draw'], n_complete=js[0]['n_complete'], note='no completed history found')
        return r
    crash = bool(good[0].get('crash_mode'))
    conv = [j['c_last'] < 0.0 for j in good]
    # L_uncond per rep: in crash_mode L_cond already includes p_complete (p_c := 1)
    Lu = np.maximum(np.array([j['L_cond'] * (1.0 if crash else j['p_complete']) for j in good]), 1e-300)
    Lub = np.array([sum(j['L_terms'][:-1]) * (1.0 if crash else j['p_complete']) + (1.0 if crash else j['p_complete']) * j['levels'][-1]['P'] * EXP10 for j in good])
    r.update(crash_mode=crash, converged=conv, c_last=[j['c_last'] for j in good], J=[j['J'] for j in good],
             p_complete=[j['p_complete'] for j in good] if not crash else None, p_complete_ss_upper=[j.get('p_complete_ss_upper') for j in good],
             log10_L_uncond=[float(np.log10(v)) for v in Lu], log10_L_uncond_upper=[float(np.log10(v)) for v in Lub],
             L_uncond=float(np.mean(Lu)), L_uncond_min=float(np.min(Lu)), L_uncond_max=float(np.max(Lu)), L_uncond_upper=float(np.max(Lub)),
             F4=[j['F4'] for j in good], F0=[j['F0'] for j in good], n_draw=good[0]['n_draw'], npop=good[0]['npop'], nev=[j['nev'] for j in good])
    if not crash:
        Lc = np.array([j['L_cond'] for j in good]); r['L_cond'] = float(np.mean(Lc))
        r['p_complete_mean'] = float(np.mean([j['p_complete'] for j in good]))
    r['B_uncond'] = r['L_uncond'] / ZL; r['B_uncond_upper'] = r['L_uncond_upper'] / ZL
    return r

def collect_ss(pattern, key, group_cfg=True):
    groups = {}
    for f in sorted(glob.glob(os.path.join(ss_dir, pattern))):
        j = json.load(open(f))
        cfg = (j.get('ntot', 6300), j.get('astart', 1e-4), j.get('s0', 'zero'))
        tag = 'base' if cfg == (6300, 1e-4, 'zero') or not group_cfg else 'ntot%d_astart%g_s0%s' % cfg
        groups.setdefault((tag, j['alpha']), []).append(j)
    for (tag, al), js in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1])):
        res[key].setdefault(tag, {})[str(al)] = summarize(js)
collect_ss('ss_m1_*.json', 'ss'); collect_ss('ss_m2_*.json', 'ss_m2', group_cfg=False)
if 'base' not in res['ss_m2'] and res['ss_m2']:
    res['ss_m2'] = {'base': list(res['ss_m2'].values())[0]}

# ---------------- unfinished runs: rigorous-in-form upper bound from the log (L <= sum_j P_{j-1} exp(-c_j/2) + P_J e^10)
import re
def bound_from_log(path):
    q0 = None; Q = []; C = []
    for line in open(path):
        m0 = re.search(r'level0: draws (\d+) completed (\d+) \(p_c=([0-9.e+-]+)\)', line)
        if m0: q0 = float(m0.group(3))
        m = re.search(r'level (\d+): c=([-0-9.e+]+)\s+P\(Delta<c\)=([0-9.e+-]+) \(x P_c ([0-9.e+-]+)\)', line)
        if m: C.append(float(m.group(2))); Q.append(float(m.group(4)))
    if not Q: return None
    Qp = [q0 if q0 is not None else 1.0] + Q[:-1]
    # crash-mode runs report absolute probability in the first column already (p_c := 1)
    return float(sum(qp * np.exp(-c / 2) for qp, c in zip(Qp, C)) + Q[-1] * EXP10), dict(J=len(Q), c_last=C[-1], P_last=Q[-1])
res['unfinished'] = {}
for f in sorted(glob.glob(os.path.join(ss_dir, 'ss_m1_*.log'))):
    if os.path.exists(f.replace('.log', '.json')): continue
    b = bound_from_log(f)
    if b: res['unfinished'][os.path.basename(f)] = dict(L_upper=b[0], **b[1])

# ---------------- alpha-marginalised Bayes factors (log-uniform prior alpha in [1e-3, 1e-1], trapezoid in ln alpha)
# Per alpha we use (i) 'mean' = arithmetic mean over converged replicates (the SS estimator is unbiased in expectation), (ii) 'max' = largest
# replicate (optimistic for the model; subset simulation tends to UNDER-estimate multi-modal rare-event probabilities), (iii) log bounds for
# alphas with no converged run.  Alphas >= 0.02 are not resolved (see note) and excluded from the integral (=> the covered range is reported).
grid = {}
for a in sorted(set(list(res['ss'].get('base', {}).keys()) + [k.split('_')[2] for k in res['unfinished']]), key=float):
    b = res['ss'].get('base', {}).get(a)
    u = [v['L_upper'] for k, v in res['unfinished'].items() if k.split('_')[2] == a]
    ent = {}
    if b and 'L_uncond' in b:
        if min(b['c_last']) > 100:       # stopped far above the likelihood-relevant region: only the bound is meaningful
            ent['mean'] = b['L_uncond']; ent['max'] = b['L_uncond_upper']; ent['bound_only'] = True
        else:
            ent['mean'] = b['L_uncond']; ent['max'] = b['L_uncond_max']
        ent['converged'] = bool(all(b['converged']))
    elif u:
        ent['mean'] = ent['max'] = max(u); ent['bound_only'] = True
    if ent: grid[a] = ent
res['alpha_grid_L'] = grid
bf = {}
sel = [a for a in grid if 1e-3 - 1e-12 <= float(a) <= 0.0151]
if len(sel) > 1:
    x = np.log([float(a) for a in sel])
    for k in ('mean', 'max'):
        y = np.array([(grid[a]['mean'] if grid[a].get('bound_only') else grid[a][k]) for a in sel])   # bound-only alphas (c_last>100) enter with their (negligible) estimate
        bf['L_marg_' + k] = float(np.trapezoid(y, x) / np.log(100.0))
        bf['B_marg_' + k] = bf['L_marg_' + k] / ZL
    bf['alpha_range_covered'] = [float(sel[0]), float(sel[-1])]
# Model 2: alpha-tilde marginal, log-uniform prior on [0.03, 3] (L set to 1e-300 where no completed estimate)
m2 = res['ss_m2'].get('base', {})
if m2:
    xs = sorted(float(a) for a in m2 if 'L_uncond' in m2[a])
    x = np.log(xs); y = np.array([m2[str(a)]['L_uncond'] for a in xs])
    bf['model2_L_marg'] = float(np.trapezoid(y, x) / np.log(100.0)); bf['model2_B_marg'] = bf['model2_L_marg'] / ZL
    bf['model2_alphat_range'] = [xs[0], xs[-1]]
res['alpha_marginal'] = bf
json.dump(res, open(out, 'w'), indent=1, default=float)
print('wrote', out)
