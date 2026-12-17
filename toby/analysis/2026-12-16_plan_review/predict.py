"""What should Session 3 look like? Clock coverage, thickness alignment, S1-event injection onto the S2 trace, expected live numbers."""
import json, numpy as np, pandas as pd
from load import *
from compute import T1, TB, TG, T2, tr, o1, s2, r2, call, ruleA, ruleB, rate, local, pooled, R, fits
p = print
# ---- which clock does a B1 run cover? ----
ev0, ev1 = 189.0, 232.0          # S1 ramp start / latest ramp end (ICP clock), from own fits of 703.4, 685.3, 387.2
bias_only, gas_lead_s1, gas_lead_b1 = 166.0, (T1-TG).total_seconds(), R['S2_gas_to_icp_s']
clocks = {
 'ICP-on time': (ev0, ev1),
 'RF energy (20 W x 166 s bias-only counted, 120 W after)': ((20*bias_only+120*ev0)/120, (20*bias_only+120*ev1)/120),
 'gas-on time': (ev0+gas_lead_s1-gas_lead_b1, ev1+gas_lead_s1-gas_lead_b1),
 'any-plasma time (bias-only counted in full)': (ev0+bias_only, ev1+bias_only),
}
p('S1 event mapped to B1/S3 ICP-clock seconds under each "chamber clock":')
for k, (a, b) in clocks.items():
    p(f'  {k:58s} {a:5.0f}-{b:5.0f} s | seconds of trace after window end at 240/270/300/330: {240-b:5.0f} {270-b:5.0f} {300-b:5.0f} {330-b:5.0f}')
R['clock_windows_in_S3'] = {k: [round(a), round(b)] for k, (a, b) in clocks.items()}

# ---- thickness alignment (exploratory; assumes constant 45 nm/min and S1 start 148.6 nm) ----
rt = rate[121]/60
p('\nS1 time at which 76.6 nm would remain (148.6 nm start, S2 rate):', round((148.6-76.6)/rt, 0), 's -> S1 trace from there onward is the thickness-matched preview of S3')
p('S1 blue minima at 105-142 s correspond to remaining oxide', round(148.6-105*rt), 'to', round(148.6-142*rt), 'nm -> in S3 at', round((76.6-(148.6-105*rt))/rt), 'to', round((76.6-(148.6-142*rt))/rt), 's (inside startup transient)')

# ---- S1 event as fractional shape ----
def shape(c, width=None):
    f = fits[c]; return f['amp_pct']/100, f['end']-f['start']
amp = {c: shape(c)[0] for c in ['703.4', '685.3', '387.2']}; wid = {c: shape(c)[1] for c in amp}
p('\nS1 event amplitude (drift-corrected ramp fit) and ramp width s:', amp, wid)

# ---- synthetic S3: S2 trace, extended beyond 120 s under two stated assumptions, times S1 ramp ----
def extend(y, tmax=300, mode='flat'):
    t_new = np.arange(y.index[-1]+1.5, tmax, 1.5)
    last = win(y, 100, 121)
    if mode == 'flat': v = np.full(len(t_new), last.median())
    else:                       # slope of last 40 s continues, decaying with a 60 s time constant
        k = np.polyfit(win(y, 80, 121).index, win(y, 80, 121).values, 1)[0]
        v = last.median() + k*60*(1-np.exp(-(t_new-110)/60))
    return pd.concat([y, pd.Series(v, index=t_new)])
def inject(y, c, onset, width=None, frac=1.0):
    w = wid[c] if width is None else width
    return y*(1+frac*amp[c]*np.clip((y.index.values-onset)/w, 0, 1))
rows = []
for mode in ('flat', 'drift'):
    base = {c: extend(s2[c], mode=mode) for c in ['703.4', '706.9', '685.3', '750.6', '387.2', '336.9']}
    for onset in (60, 70, 80, 90, 100, 110, 130, 150):
        for frac in (1.0, 0.75, 0.5):
            x = inject(base['703.4'], '703.4', onset, frac=frac)/base['706.9']
            c_ = inject(base['703.4'], '703.4', onset, frac=frac)/inject(base['387.2'], '387.2', onset, frac=frac)
            a, b = ruleA(x), ruleB(x)
            rows.append(dict(extension=mode, onset=onset, ramp_end=round(onset+wid['703.4']), size=frac, ruleA_call=a[1], ruleB_call=b[1], ruleC_022=call(c_, 0.22)[1]))
sim = pd.DataFrame(rows); pd.set_option('display.width', 200)
p('\nInjection of the S1 event shape into the S2 trace (S2 extended past 120 s by assumption):\n', sim.to_string(index=False))
sim.to_csv(OUT/'injection_replay.csv', index=False)
p('\nno-event false calls on extended S2 (should be None):', {m: (ruleA(extend(s2["703.4"], mode=m)/extend(s2["706.9"], mode=m))[1], ruleB(extend(s2["703.4"], mode=m)/extend(s2["706.9"], mode=m))[1]) for m in ('flat', 'drift')})
x = r2['703.4/706.9']
p('S2 ratio 703.4/706.9: baseline 30-60', round(win(x,30,60).median(),4), '; 100-120', round(win(x,100,121).median(),4), '=> rule A needs a', round(100*(1-0.9*win(x,30,60).median()/win(x,100,121).median()),1), '% drop from the 100-120 s level; S1 event gave', round(100*amp['703.4'],1), '% raw 703.4,', fits['703.4/706.9']['amp_pct'], '% in the ratio')
x1 = (o1['703.4']/o1['387.2']); p('S1 703.4/387.2: 10-30 s', round(win(x1,10,30).median(),3), '30-60', round(win(x1,30,60).median(),3), 'min of 60-185 s', round(win(x1,60,185).min(),3), '(rule C cutoff 0.22) ; S2 60-120 min', round(win(s2['703.4']/s2['387.2'],60,121).min(),3))

# ---- expected live numbers ----
lvl = {c: win(s2[c], 100, 121).median() for c in ['703.4', '685.3', '387.2', '706.9', '750.6', '336.9', '420.0', '451.0']}
p('\nS2 levels at 100-120 s (counts):', {k: round(v) for k, v in lvl.items()})
p('S1 levels just before its event (158-188 s):', {c: round(win(tr[c],158,188).median()) for c in ['703.4','685.3','387.2','706.9','750.6','336.9','420.0']})
for c in amp: p(f'  {c}: expect {lvl[c]:.0f} -> {lvl[c]*(1+amp[c]):.0f} counts ({100*amp[c]:+.0f} %, {lvl[c]*amp[c]:+.0f} counts) over ~{wid[c]:.0f} s = {lvl[c]*amp[c]/wid[c]:+.0f} counts/s; S1 actual {R["S1_event_raw_counts"][c]:+.0f} counts')
# startup confound: how much do the same channels move in S2 between 30 and 90 s without any clear?
for c in amp: p(f'  startup-only drift in S2 {c}: 10-30 -> 30-60 -> 60-90 -> 90-120 :', [round(win(s2[c],a,b).median()) for a,b in [(10,30),(30,60),(60,90),(90,121)]])
# 20 s block table for the student (S2 actual = "no clear" reference)
blk = pd.DataFrame({c: [win(s2[c], a, a+20).median() for a in range(0, 120, 20)] for c in ['703.4','685.3','387.2','750.6']}, index=[f'{a}-{a+20}' for a in range(0,120,20)]).round(0)
p('\nS2 20 s block medians (the no-clear reference):\n', blk)
blk.to_csv(OUT/'S2_reference_blocks.csv')
json.dump(R, open(OUT/'results.json', 'w'), indent=1, default=str)
