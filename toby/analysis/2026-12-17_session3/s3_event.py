"""Session 3 event analysis: timeline, pre-registered test, ramp fits, ratios. Prints to stdout (saved as s3_event_log.txt)."""
from s3load import *
from scipy.optimize import least_squares
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 400)

d = datalog(D3 / "DATALOG_2026-12-17.csv")
tr = trend(D3 / "OEStrendviewexporttoclipboard.txt", "2026-12-17")
dk = oes_disk(D3 / "OES_2026-12-17_S3_RUN1.csv")

# ---------- timeline ----------
print("== TIMELINE (tool PC clock) ==")
f1 = d["RF1 forward power in Watts [W]"]; f2 = d["RF2 forward power in Watts [W]"]
print("RF1 (ICP) nonzero:", f1[f1 > 1].index[0], "->", f1[f1 > 1].index[-1], " unique", f1[f1 > 1].unique())
print("RF2 (bias) nonzero:", f2[f2 > 1].index[0], "->", f2[f2 > 1].index[-1], " unique", f2[f2 > 1].unique())
print("RF reflected unique:", d["RF1 reflected power in Watts [W]"].unique(), d["RF2 reflected power in Watts [W]"].unique(), "(forward = setpoint echo; reflected always 0: not a measurement)")
on = tr[tr["750.6"] > 500]
T0 = on.index[0]; T1 = on.index[-1]
print("Trend light on:", T0, " last lit sample:", T1, " duration", (T1 - T0).total_seconds())
ond = dk[dk["750.6"] > 500]; print("Disk light on:", ond.index[0], "->", ond.index[-1])
print("Trend step (s) median/max:", np.median(np.diff(tr.index.values).astype(float) / 1e9), np.max(np.diff(tr.index.values).astype(float) / 1e9))
print("Disk step (s) median/max:", np.median(np.diff(dk.index.values).astype(float) / 1e9), np.max(np.diff(dk.index.values).astype(float) / 1e9))
w = tr["2026-12-17 11:23:38":"2026-12-17 11:23:48"]
print("Trend steps around snapshot 11:23:42.8 (max gap s):", np.max(np.diff(w.index.values).astype(float) / 1e9), " 750.6 sample-to-sample max |change| %:", (w["750.6"].pct_change().abs().max() * 100).round(2))
wd = dk["2026-12-17 11:23:36":"2026-12-17 11:23:50"]; print("Disk steps around snapshot:", np.round(np.diff(wd.index.values).astype(float) / 1e9, 2))
for c in ["MFC01 flow measurement [sccm]", "MFC04 flow measurement [sccm]"]:
    s = d[c]; print(c, "first >0.5:", s[s > 0.5].index[0])
for c in ["VE01 Valve (T=Open, F=Closed)", "VE04 Valve (T=Open, F=Closed)"]:
    s = d[c].astype(int); ch = s[s.diff().fillna(0) != 0]; print(c, [(str(t.time())[:8], int(v)) for t, v in ch.items()])
run = d[T0:T1]
p = run["PRES2 Pressure [Torr]"] * 1e3
print("PRES2 during plasma mTorr: mean %.2f sd %.2f min %.2f max %.2f" % (p.mean(), p.std(), p.min(), p.max()))
pr = rel(p.to_frame("p"), T0)["p"]
for a, b in [(0, 30), (30, 60), (60, 90), (90, 120), (120, 150), (150, 200), (200, 250), (250, 300)]:
    print("  P %3d-%3d s: %.2f mTorr (sd %.2f)" % (a, b, pr[(pr.index >= a) & (pr.index < b)].mean(), pr[(pr.index >= a) & (pr.index < b)].std()))
pre = d["2026-12-17 11:21:30":"2026-12-17 11:22:48"]["PRES2 Pressure [Torr]"] * 1e3
print("PRES2 hold before ignition (11:21:30-11:22:48): mean %.2f sd %.2f min %.2f max %.2f" % (pre.mean(), pre.std(), pre.min(), pre.max()))
print("PRES2 linear slope over 30-300 s: %.3f mTorr/min" % (np.polyfit(pr[(pr.index > 30)].index, pr[pr.index > 30].values, 1)[0] * 60))
for c in ["MFC01 flow measurement [sccm]", "MFC04 flow measurement [sccm]", "Water Flow [L/min]"]:
    print(c, "plasma mean %.3f sd %.4f min %.3f max %.3f" % (run[c].mean(), run[c].std(), run[c].min(), run[c].max()))
for c in [x for x in d.columns if x.startswith("MATCH")]:
    s = d["2026-12-17 11:20:00":"2026-12-17 11:29:00"][c]; ch = s[s.diff().fillna(0) != 0]
    print(c, "start", s.iloc[0], "changes:", [(str(t.time())[:10], v) for t, v in ch.items()])
print("Throttle column unique during day:", d["Throttle Valve Reported Position"].unique()[:5])

# ---------- pre-registered rule ----------
print("\n== PRE-REGISTERED CRITERIA (as written: 703.4 >=15 % below its 70 s value AND 387.2 >=30 % above its minimum, both lasting >=30 s) ==")
def prereg(df, t0, label, ref_win=(67.5, 72.5), smooth_s=5.0, startup=20.0):
    r = rel(df, t0); r = r[(r.index >= 0) & (r.index <= (T1 - T0).total_seconds() if label.startswith("S3") else r.index >= 0)]
    dt = np.median(np.diff(r.index)); n = max(1, int(round(smooth_s / dt)))
    f = r["703.4"].rolling(n, min_periods=1).mean(); c = r["387.2"].rolling(n, min_periods=1).mean()  # trailing (causal) mean
    ref = r["703.4"][(r.index >= ref_win[0]) & (r.index <= ref_win[1])].mean()
    cs = c[c.index >= startup]; cmin_run = cs.cummin()  # causal running minimum after start-up
    condF = f <= 0.85 * ref
    condC = cs >= 1.30 * cmin_run
    both = (condF.reindex(cs.index) & condC)
    def first_sustained(b, hold=30.0):
        idx = b.index.values; v = b.values
        start = None
        for i in range(len(v)):
            if v[i]:
                if start is None: start = idx[i]
                if idx[i] - start >= hold: return start, idx[i]
            else: start = None
        return None, None
    out = {}
    for nm, b in [("703.4", condF[condF.index >= 70]), ("387.2", condC[condC.index >= 70]), ("both", both[both.index >= 70])]:
        s, e = first_sustained(b); out[nm] = (s, e)
    print(f"{label}: 703.4 ref(70 s)={ref:.0f}; 387.2 min={cs.min():.0f} at {cs.idxmin():.1f} s; smoothing {n} samples")
    for k, (s, e) in out.items(): print(f"   {k}: condition first true (start of a >=30 s stretch) at {s} s; confirmed (30 s held) at {e} s")
    fl = f[(f.index > 250) & (f.index < 298)].mean(); cl = c[(c.index > 250) & (c.index < 298)].mean()
    print(f"   end-of-run levels: 703.4 {fl:.0f} ({(fl/ref-1)*100:+.1f} % vs 70 s); 387.2 {cl:.0f} ({(cl/cs.min()-1)*100:+.1f} % vs min); max 387.2 {c.max() if False else cs.max():.0f} ({(cs.max()/cs.min()-1)*100:+.1f} %) at {cs.idxmax():.1f} s")
    return out
for sm in [0.5, 5.0]:
    print(f"-- smoothing {sm} s --")
    prereg(tr, T0, "S3 trend 0.5 s", smooth_s=sm)
    prereg(dk, T0, "S3 disk 1.5 s", smooth_s=sm, ref_win=(66, 74))

# ---------- ramp fits ----------
print("\n== RAMP FITS (S3, trend): level+slope before, linear ramp ta->tb, level+slope after; fit window 60-200 s ==")
r3 = rel(tr, T0)
def ramp_model(p, t):
    a0, s0, ta, tb, a1, s1 = p
    pre = a0 + s0 * (t - 90.0); post = a1 + s1 * (t - 150.0)
    w = np.clip((t - ta) / max(tb - ta, 1e-3), 0, 1)
    return pre * (1 - w) + post * w
def fit_ramp(t, y, lo=60, hi=200):
    m = (t >= lo) & (t <= hi); t = t[m]; y = y[m]
    best = None
    for ta0 in [90, 100, 105]:
        for tb0 in [125, 135, 145]:
            p0 = [y[t < 90].mean(), 0, ta0, tb0, y[t > 160].mean(), 0]
            res = least_squares(lambda p: ramp_model(p, t) - y, p0, bounds=([-np.inf, -np.inf, 70, 100, -np.inf, -np.inf], [np.inf, np.inf, 130, 190, np.inf, np.inf]))
            if best is None or res.cost < best.cost: best = res
    J = best.jac; dof = len(t) - 6; s2 = 2 * best.cost / dof
    try: cov = np.linalg.inv(J.T @ J) * s2; se = np.sqrt(np.diag(cov))
    except Exception: se = np.full(6, np.nan)
    return best.x, se, np.sqrt(s2)
rows = []
chs = ["703.4", "685.3", "387.2", "336.9", "451.0", "439.4", "420.0", "656.5", "700.6", "297.7", "706.9", "750.6"]
for ch in chs:
    x, se, rms = fit_ramp(r3.index.values, r3[ch].values)
    a0, s0, ta, tb, a1, s1 = x
    pre_at = a0 + s0 * ((ta + tb) / 2 - 90); post_at = a1 + s1 * ((ta + tb) / 2 - 150)
    rows.append(dict(ch=ch, t_start=ta, se_start=se[2], t_end=tb, se_end=se[3], t_mid=(ta + tb) / 2, dur=tb - ta, step_counts=post_at - pre_at, step_pct=(post_at / pre_at - 1) * 100, pre_slope_pct_min=s0 / a0 * 6000, post_slope_pct_min=s1 / a1 * 6000, rms=rms))
rf = pd.DataFrame(rows).set_index("ch").round(2); print(rf.to_string()); rf.to_csv(HERE / "s3_ramp_fits.csv")
# simple level comparison
print("\n== LEVELS (S3 trend): medians 70-90 s vs 150-170 s vs 270-298 s, and noise (SD of 0.5 s first differences / sqrt2) ==")
lv = []
for ch in chs + ["F703-bg700", "703/706.9", "685/750.6", "387/337", "451/750.6", "387/703", "387/451"]:
    if ch == "F703-bg700": s = r3["703.4"] - r3["700.6"]
    elif ch == "703/706.9": s = r3["703.4"] / r3["706.9"]
    elif ch == "685/750.6": s = r3["685.3"] / r3["750.6"]
    elif ch == "387/337": s = r3["387.2"] / r3["336.9"]
    elif ch == "451/750.6": s = r3["451.0"] / r3["750.6"]
    elif ch == "387/703": s = r3["387.2"] / r3["703.4"]
    elif ch == "387/451": s = r3["387.2"] / r3["451.0"]
    else: s = r3[ch]
    m = lambda a, b: s[(s.index >= a) & (s.index < b)].median()
    A, B, C = m(70, 90), m(150, 170), m(270, 298)
    nz = s[(s.index >= 70) & (s.index < 90)].diff().std() / np.sqrt(2)
    lv.append(dict(ch=ch, pre=A, post=B, end=C, change_pct=(B / A - 1) * 100, late_drift_pct=(C / B - 1) * 100, noise=nz, step_over_noise=abs(B - A) / nz))
lv = pd.DataFrame(lv).set_index("ch"); print(lv.round(3).to_string()); lv.round(4).to_csv(HERE / "s3_levels.csv")

# ---------- late window: is there a second event at 150-300 s? ----------
print("\n== LATE WINDOW 150-298 s: largest change between adjacent 20 s means (percent) ==")
late = r3[(r3.index >= 150) & (r3.index < 298)]
b = late.groupby((late.index // 20) * 20).mean()
print((b.pct_change().abs().max() * 100).round(2).to_string())
print("net change 150-170 -> 278-298 (%):"); print(((b.iloc[-1] / b.iloc[0] - 1) * 100).round(2).to_string())
