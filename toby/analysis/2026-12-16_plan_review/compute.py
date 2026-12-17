"""Recompute the numbers the Session 3 plan rests on, from raw files only. Prints a log; writes results.json."""
import json, numpy as np, pandas as pd
from scipy.optimize import least_squares
from load import *
R = {}
rng = np.random.default_rng(20261216)
def p(*a): print(*a)

# ---------------- S1 clocks ----------------
d = s1_datalog()
rf1 = d['RF1 output enable flag'].astype(str).str.upper() == 'TRUE'
rf2 = d['RF2 output enable flag'].astype(str).str.upper() == 'TRUE'
T1 = d.index[rf1][0]; TB = d.index[rf2][0]
m4 = d['MFC04 flow measurement [sccm]']
day = d[d.index > pd.Timestamp('2026-12-02 11:20')]
TG = day.index[day['MFC04 flow measurement [sccm]'] > 1][0]
Toff = d.index[d.index > d.index[rf1][-1]][0]
R['S1_clock'] = dict(gas_on=str(TG), bias_on=str(TB), icp_on=str(T1), rf_off=str(Toff),
                     bias_only_s=(T1-TB).total_seconds(), gas_to_icp_s=(T1-TG).total_seconds(),
                     icp_s=(Toff-T1).total_seconds())
p('S1 clocks', R['S1_clock'])

tr = rel(s1_trend(), T1)         # 0.5 s
o1 = rel(oes_disk(next(S1.glob('OES*.csv'))), T1)   # 1.5 s
o1 = o1.drop(columns=[c for c in o1.columns if c.startswith('179.8')])

# ---------------- S1 event size ----------------
def med(df, a, b): return win(df, a, b).median()
pre, post = med(tr, 158, 188), med(tr, 226, 256)
ev = pd.DataFrame({'pre_158_188': pre, 'post_226_256': post, 'delta_counts': post-pre, 'pct': 100*(post/pre-1)})
p('\nS1 event raw channels (Trend 0.5 s, 30 s medians)\n', ev.round(1))
rat = lambda df: pd.DataFrame({'703.4/706.9': df['703.4']/df['706.9'], '685.3/750.6': df['685.3']/df['750.6'],
                               '387.2/336.9': df['387.2']/df['336.9'], '703.4/387.2': df['703.4']/df['387.2'],
                               '439.4/420.0': df['439.4']/df['420.0'], '297.7/420.0': df['297.7']/df['420.0']})
r1 = rat(tr); r1d = rat(o1)
evr = pd.DataFrame({'pre': med(r1,158,188), 'post': med(r1,226,256)}); evr['pct'] = 100*(evr.post/evr.pre-1)
p('\nS1 event ratios\n', evr.round(4))
R['S1_event_raw_pct'] = ev.pct.round(2).to_dict(); R['S1_event_raw_counts'] = ev.delta_counts.round(0).to_dict()
R['S1_event_ratio_pct'] = evr.pct.round(2).to_dict()

# ramp fit: linear drift + ramp between t0 and t1, over 120..300 s
def rampfit(y, lo=120, hi=300):
    y = win(y, lo, hi); t = y.index.values; v = y.values
    def model(q): a, b, A, t0, w = q; return a + b*(t-lo) + A*np.clip((t-t0)/w, 0, 1)
    best = None
    for t0 in (180, 190, 200, 210):
        for w in (10, 25, 40):
            s = least_squares(lambda q: model(q)-v, [v[:20].mean(), 0, v[-20:].mean()-v[:20].mean(), t0, w],
                              bounds=([-np.inf, -np.inf, -np.inf, 130, 2], [np.inf, np.inf, np.inf, 280, 120]))
            if best is None or s.cost < best.cost: best = s
    a, b, A, t0, w = best.x
    return dict(start=round(t0,1), end=round(t0+w,1), mid=round(t0+w/2,1), amp_pct=round(100*A/(a+b*(t0-lo)),1))
fits = {}
for c in ['703.4','685.3','387.2','336.9','706.9','750.6','420.0','439.4','297.7','656.5']:
    fits[c] = rampfit(tr[c])
for c in r1.columns: fits[c] = rampfit(r1[c])
p('\nS1 ramp fits (120-300 s, linear drift + ramp)'); [p(' ', k, v) for k, v in fits.items()]
R['S1_ramp_fits'] = fits

# ---------------- trigger rules, own implementation ----------------
def call(x, limit, arm=60, hold=5.0, maxgap=2.0):
    """first time at which x has stayed < limit for >= hold seconds of consecutive samples, t >= arm. Returns (entry, call)."""
    start = None; last = None
    for t, v in x.items():
        if t < arm: continue
        if last is not None and t-last > maxgap: start = None
        last = t
        if np.isfinite(v) and v < limit:
            if start is None: start = t
            if t-start >= hold: return round(start,2), round(t,2)
        else: start = None
    return None, None
def ruleA(x, drop=0.10, **k): return call(x, (1-drop)*win(x,30,60).median(), **k)
def ruleB(x, drop=0.10, **k):
    base = pd.Series([win(x, t-45, t-15).median() if t >= 60 else np.nan for t in x.index], index=x.index)
    return call(x/base, 1-drop, **k)
x1 = r1d['703.4/706.9']; x1 = x1[(x1.index>=0)&(x1.index<829)]
R['S1_ruleA'] = {f'{int(k*100)}%': ruleA(x1, k) for k in (.08,.10,.12,.15)}
R['S1_ruleB'] = {f'{int(k*100)}%': ruleB(x1, k) for k in (.08,.10,.12,.15)}
R['S1_ruleC_0.22'] = call(r1d['703.4/387.2'][(r1d.index>=0)&(r1d.index<829)], 0.22)
p('\nS1 rule A (entry, call)', R['S1_ruleA']); p('S1 rule B', R['S1_ruleB']); p('S1 rule C', R['S1_ruleC_0.22'])
p('S1 baseline 30-60 median ratio', round(win(x1,30,60).median(),5), 'cutoff', round(.9*win(x1,30,60).median(),5))
# later false calls of rule B over the rest of S1 (bare-Si-like phase), re-arming after each call
xs = r1d['703.4/706.9'][(r1d.index>=0)&(r1d.index<829)]
base = pd.Series([win(xs, t-45, t-15).median() if t >= 60 else np.nan for t in xs.index], index=xs.index)
rb = xs/base; p('S1 rule B ratio: min after 260 s', round(rb[rb.index>260].min(),3), 'max', round(rb[rb.index>260].max(),3))

# ---------------- S2 ----------------
g = {}
for f in S2.glob('*.txt'): g.update(graph_export(f))
p('\nS2 graph series:', {k: len(v) for k, v in g.items()})
f1 = g['RF1 forward power in Watts']; f2 = g['RF2 forward power in Watts']
T2 = f1.index[0]
p('S2 RF1 fwd first/last', f1.index[0], f1.index[-1], 'RF2', f2.index[0], f2.index[-1], 'values', f1.unique(), f2.unique())
sp = g['RF1 power setpoint in Watts']; p('S2 setpoint series ends', sp.index[-1], 'so export taken at/after that; fwd last sample at', f1.index[-1])
o2a = oes_disk(next(S2.glob('OES*.csv')))
o2 = rel(o2a, T2)
lit = o2[o2['750.6'] > 5000]
p('S2 OES light: first bright', round(lit.index[0],2), 'last bright', round(lit.index[-1],2), 'next sample', round(o2.index[o2.index>lit.index[-1]][0],2),
  ' -> light duration between', round(lit.index[-1]-lit.index[0],1), 'and', round(lit.index[-1]-lit.index[0]+3.0,1), 's')
R['S2_light'] = dict(first_bright=round(lit.index[0],2), last_bright=round(lit.index[-1],2))
pp = (g['Process Pressure'].groupby(level=0).mean()*1000); pp.index = (pp.index-T2).total_seconds()
p('S2 pressure mTorr: -10..0', round(win(pp,-10,0).mean(),2), '0..10', round(win(pp,0,10).mean(),2), '30..60', round(win(pp,30,60).mean(),2),
  '90..120', round(win(pp,90,120).mean(),2), 'whole', round(win(pp,0,120).mean(),2), 'sd', round(win(pp,0,120).std(),2))
p('S2 pressure after 120:', win(pp,118,126).round(2).to_dict())
mf = g['MFC04 flow measurement'].groupby(level=0).mean(); mf.index = (mf.index-T2).total_seconds()
p('S2 CF4 flow first >1 sccm at', mf[mf>1].index[0], ' >24.9 at', mf[mf>24.9].index[0], ' drops <24 at', mf[(mf<24)&(mf.index>0)].index[0])
R['S2_gas_to_icp_s'] = -float(mf[mf>1].index[0]); R['S2_flow_off_after_icp_s'] = float(mf[(mf<24)&(mf.index>0)].index[0])

s2 = o2[(o2.index>=0)&(o2.index<120.6)]
r2 = rat(s2)
tab = pd.DataFrame({f'{a}-{b}': med(s2, a, b) for a, b in [(2,10),(10,30),(30,60),(60,90),(90,120)]})
p('\nS2 raw medians by window\n', tab.round(0))
tabr = pd.DataFrame({f'{a}-{b}': med(r2, a, b) for a, b in [(10,30),(30,60),(60,90),(90,120)]})
p('\nS2 ratio medians\n', tabr.round(4))
p('S1 ratio medians same windows\n', pd.DataFrame({f'{a}-{b}': med(r1d, a, b) for a, b in [(10,30),(30,60),(60,90),(90,120),(120,158)]}).round(4))
p('S1 raw medians\n', pd.DataFrame({f'{a}-{b}': med(o1, a, b) for a, b in [(10,30),(30,60),(60,90),(90,120),(120,158),(158,188),(226,256)]}).round(0))
R['S2_raw_medians'] = tab.round(0).to_dict(); R['S2_ratio_medians'] = tabr.round(4).to_dict()
# local slopes in last 60 s, %/min of level
sl = {}
for c in s2.columns:
    w = win(s2[c], 60, 120.6); k = np.polyfit(w.index, w.values, 1); sl[c] = round(100*k[0]*60/w.mean(), 1)
for c in r2.columns:
    w = win(r2[c], 60, 120.6); k = np.polyfit(w.index, w.values, 1); sl[c] = round(100*k[0]*60/w.mean(), 1)
p('\nS2 slope 60-120 s, % of level per minute', sl); R['S2_slope_pct_per_min_60_120'] = sl
# short-term noise (successive differences) %
nz = {c: round(100*np.std(np.diff(win(s2[c],60,120.6)))/np.sqrt(2)/win(s2[c],60,120.6).mean(), 2) for c in s2.columns}
nz.update({c: round(100*np.std(np.diff(win(r2[c],60,120.6)))/np.sqrt(2)/win(r2[c],60,120.6).mean(), 2) for c in r2.columns})
p('S2 sample-to-sample noise %', nz); R['S2_noise_pct'] = nz

# 66.52 s claim
x2 = r2['703.4/706.9']; cut = 0.9*win(x1,30,60).median()
armed = x2[x2.index>=60]
p('\nS1-derived cutoff', round(cut,5), '| S2 ratio first armed samples', armed.iloc[:6].round(4).to_dict())
p('S2 ratio range 30-120 s', round(win(x2,30,120).min(),4), round(win(x2,30,120).max(),4), ' fraction of 60-120 samples below cutoff', round((armed<cut).mean(),3))
p('fixed cutoff on S2 (entry, call)', call(x2, cut), '| arming at 30 s instead ->', call(x2, cut, arm=30), '| arm 10 ->', call(x2, cut, arm=10))
R['S2_fixed_cutoff_call'] = call(x2, cut); R['S2_fixed_cutoff_call_arm30'] = call(x2, cut, arm=30)
R['S2_ruleA'] = ruleA(x2); R['S2_ruleB'] = ruleB(x2)
p('S2 rule A', R['S2_ruleA'], 'rule B', R['S2_ruleB'])

# 451/420
q = pd.DataFrame({'451/420': s2['451.0']/s2['420.0'], '451/750.6': s2['451.0']/s2['750.6'], '439.4/420': s2['439.4']/s2['420.0'],
                  '387.2/420': s2['387.2']/s2['420.0'], '297.7/420': s2['297.7']/s2['420.0']})
p('\nS2 blue ratios medians\n', pd.DataFrame({f'{a}-{b}': med(q, a, b) for a, b in [(2,10),(10,30),(30,60),(60,90),(90,120)]}).round(4))
p('S2 corr(451,420) 30-120:', round(np.corrcoef(win(s2['451.0'],30,121), win(s2['420.0'],30,121))[0,1],4))
p('S2 first samples 420/451 (ceiling 65535):', s2[['420.0','451.0','439.4']].iloc[:4].round(0).to_dict('list'))
gx = g.get('OES Channel Ar/Siox'); p('S2 PLASMICON graph 420 max', gx.max(), '| empty graph series:', [k for k, v in g.items() if len(v)==0])
# S1 proxy: do the blue channels move together through the S1 event?
p('S1 blue-channel event % (raw):', {c: R['S1_event_raw_pct'][c] for c in ['420.0','439.4','297.7','387.2','336.9']})
p('S1 439.4/420 and 297.7/420 event %:', {c: R['S1_event_ratio_pct'][c] for c in ['439.4/420.0','297.7/420.0']})

# ---------------- leak conversion ----------------
v = g['Vacuum Pressure'].groupby(level=0).mean()
w = v.loc['2026-12-09 11:30:30':'2026-12-09 11:31:20']
k = np.polyfit((w.index-w.index[0]).total_seconds(), w.values, 1)[0]
sccm = 760*1e-3/60
p('\nPRES1 rise', k, 'Torr/s; x20 L =', k*20, 'Torr L/s; 1 sccm(0C) =', sccm, 'Torr L/s ->', k*20/sccm, 'sccm (per 20 L);', k/sccm, 'sccm per litre; with 293 K gas:', k*20/sccm*273.15/293.15)
R['leak'] = dict(rise_torr_per_s=k, sccm_if_20L=k*20/sccm, sccm_per_litre=k/sccm, frac_of_30p7_sccm_if_20L=k*20/sccm/30.7)
p('range of the rise window:', w.iloc[0], w.iloc[-1], 'max of spike', v.loc['2026-12-09 11:30:00':'2026-12-09 11:33:00'].max())

# ---------------- rate and clear times ----------------
m = pd.read_csv(MAP)
rem = m.removed_nm.values; aft = m.after_nm.values; bef = m.before_nm.values
plan = [0,1,4,5,7]
for lab, idx in [('nine', list(range(9))), ('plan5', plan), ('edge4', [2,3,6,8])]:
    x = rem[idx]; p(f'\nremoved {lab}: mean {x.mean():.2f} sd {x.std(ddof=1):.2f} sem {x.std(ddof=1)/np.sqrt(len(x)):.2f} range {x.min():.2f}-{x.max():.2f}; after mean {aft[idx].mean():.2f} sd {aft[idx].std(ddof=1):.2f}')
rate = {}
for dur in (120, 121, 122):
    rate[dur] = rem.mean()/dur*60
p('rate nm/min (nine sites) for 120/121/122 s:', {k: round(v,2) for k, v in rate.items()})
R['S2_rate'] = dict(nine_mean_removed=rem.mean(), sd=rem.std(ddof=1), sem=rem.std(ddof=1)/3, rate_120=rate[120], rate_122=rate[122],
                    plan5_rate_120=rem[plan].mean()/2)
# is removal correlated with before thickness or after? (reading-error diagnostic)
p('corr(removed, before)', round(np.corrcoef(rem, bef)[0,1],2), 'corr(removed, after)', round(np.corrcoef(rem, aft)[0,1],2), 'corr(before, after)', round(np.corrcoef(bef, aft)[0,1],2))
local = 120*aft/rem; pooled = 120*aft/rem.mean()
p('local clear s', local.round(1), 'range', local.min().round(1), local.max().round(1), 'mean', local.mean().round(1))
p('pooled clear s', pooled.round(1), 'range', pooled.min().round(1), pooled.max().round(1), 'mean', pooled.mean().round(1))
R['clear_local'] = local.round(1).tolist(); R['clear_pooled'] = pooled.round(1).tolist()
# Monte Carlo: per-reading error sigma (nm) on before and after; common rate factor; duration; mix of local/pooled model
def mc(sig, fsd, n=40000, model='local', flo=None):
    b = bef + rng.normal(0, sig, (n, 9)); a = aft + rng.normal(0, sig, (n, 9))
    dur = rng.uniform(120, 122, (n, 1))
    f = rng.normal(1, fsd, (n, 1)) if flo is None else rng.uniform(flo[0], flo[1], (n, 1))
    f = np.clip(f, 0.4, None)
    r = (b-a)/dur if model == 'local' else np.repeat(((b-a).mean(1, keepdims=True))/dur, 9, 1)
    t = a/(r*f)
    return t
out = {}
for lab, sig, fsd, model in [('readings only 2nm local', 2, 0, 'local'), ('readings only 2nm pooled', 2, 0, 'pooled'), ('readings 4nm local', 4, 0, 'local'),
                             ('2nm + rate sd10% local', 2, .10, 'local'), ('2nm + rate sd20% local', 2, .20, 'local'), ('2nm + rate sd20% pooled', 2, .20, 'pooled')]:
    t = mc(sig, fsd, model=model); first, last, mean = t.min(1), t.max(1), t.mean(1)
    q = lambda z: [round(float(v),0) for v in np.percentile(z, [2.5, 50, 97.5])]
    out[lab] = dict(first=q(first), mean=q(mean), last=q(last), width=q(last-first), p_last_gt_188=round(float((last>188).mean()),3), p_last_gt_150=round(float((last>150).mean()),3), p_first_lt_60=round(float((first<60).mean()),3))
    p(lab, out[lab])
R['clear_mc'] = out
for f in (0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3):
    p(f'rate x{f}: local {local.min()/f:.0f}-{local.max()/f:.0f} mean {local.mean()/f:.0f} | pooled {pooled.min()/f:.0f}-{pooled.max()/f:.0f} | Si exposure at 270 s: {270-local.max()/f:.0f}-{270-local.min()/f:.0f} s; at 240: {240-local.max()/f:.0f}-{240-local.min()/f:.0f}; at 300: {300-local.max()/f:.0f}-{300-local.min()/f:.0f}')
# S1 consistency
p('\nS1 148.6 nm at S2 rate -> clear', round(148.6/rate[120]*60,1), 'to', round(148.6/rate[122]*60,1), 's; range 145-152 nm ->', round(145/rate[120]*60), round(152/rate[122]*60))
for tclr in (188, 207, 226): p(f' if S1 cleared at {tclr} s: ICP-only rate {148.6/tclr*60:.1f} nm/min; ratio to S2 {148.6/tclr*60/rate[121]:.2f}')
json.dump(R, open(OUT/'results.json', 'w'), indent=1, default=str)
