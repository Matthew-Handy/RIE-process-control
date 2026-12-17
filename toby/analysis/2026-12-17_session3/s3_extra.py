"""Extra checks: S1 ramp re-fit, onset of S3 change, rate arithmetic, S2-vs-S3 matched comparison, S2 pressure. Output -> s3_extra_log.txt"""
from s3load import *
from s3_event import fit_ramp, ramp_model  # re-runs s3_event prints; ignore above the marker
print("\n\n######## EXTRA CHECKS ########")
t1 = trend(S1 / "S1_OES-trend.txt", "2026-12-02"); r1 = rel(t1, t1[t1["750.6"] > 5000].index[0]); r1 = r1[(r1.index >= 0) & (r1.index < 820)]
k2 = oes_disk(S2 / "OES_2026-12-09_S2_RUN1.csv"); r2 = rel(k2, k2[k2["750.6"] > 500].index[0]); r2 = r2[(r2.index >= 0) & (r2.index <= 118.5)]
t3 = trend(D3 / "OEStrendviewexporttoclipboard.txt", "2026-12-17"); r3 = rel(t3, t3[t3["750.6"] > 500].index[0]); r3 = r3[(r3.index >= 0) & (r3.index <= 299)]
print("S1 ICP-on in OES trend clock:", t1[t1["750.6"] > 5000].index[0])
print("\n== S1 ramp re-fit (same model, window 150-290 s; bounds start 160-220, end 200-280) ==")
from scipy.optimize import least_squares
def fit_generic(t, y, lo, hi, b_lo, b_hi, tpre, tpost):
    m = (t >= lo) & (t <= hi); t = t[m]; y = y[m]; best = None
    def model(p, t):
        a0, s0, ta, tb, a1, s1 = p; w = np.clip((t - ta) / max(tb - ta, 1e-3), 0, 1)
        return (a0 + s0 * (t - tpre)) * (1 - w) + (a1 + s1 * (t - tpost)) * w
    for ta0 in np.linspace(b_lo[0] + 5, b_hi[0] - 5, 4):
        for tb0 in np.linspace(b_lo[1] + 5, b_hi[1] - 5, 4):
            if tb0 <= ta0: continue
            p0 = [y[t < b_lo[0]].mean(), 0, ta0, tb0, y[t > b_hi[1]].mean() if (t > b_hi[1]).any() else y[-20:].mean(), 0]
            res = least_squares(lambda p: model(p, t) - y, p0, bounds=([-np.inf, -np.inf, b_lo[0], b_lo[1], -np.inf, -np.inf], [np.inf, np.inf, b_hi[0], b_hi[1], np.inf, np.inf]))
            if best is None or res.cost < best.cost: best = res
    a0, s0, ta, tb, a1, s1 = best.x; mid = (ta + tb) / 2
    pre = a0 + s0 * (mid - tpre); post = a1 + s1 * (mid - tpost)
    return ta, tb, (post / pre - 1) * 100
for ch in ["703.4", "685.3", "387.2", "336.9", "439.4", "706.9", "750.6"]:
    ta, tb, pct = fit_generic(r1.index.values, r1[ch].values, 150, 290, (160, 200), (220, 280), 175, 250)
    print(f"  S1 {ch}: ramp {ta:.1f} -> {tb:.1f} s (mid {(ta + tb) / 2:.1f}, {tb - ta:.1f} s long), step {pct:+.1f} %")
r387 = r1["387.2"] / r1["703.4"]; ta, tb, pct = fit_generic(r387.index.values, r387.values, 150, 290, (160, 200), (220, 280), 175, 250); print(f"  S1 387/703: ramp {ta:.1f} -> {tb:.1f}, step {pct:+.1f} %")
r387 = r3["387.2"] / r3["703.4"]; ta, tb, pct = fit_generic(r387.index.values, r387.values, 60, 200, (80, 100), (125, 180), 90, 160); print(f"  S3 387/703: ramp {ta:.1f} -> {tb:.1f}, step {pct:+.1f} %")
r451 = r3["387.2"] / r3["451.0"]; ta, tb, pct = fit_generic(r451.index.values, r451.values, 60, 200, (80, 100), (125, 180), 90, 160); print(f"  S3 387/451: ramp {ta:.1f} -> {tb:.1f}, step {pct:+.1f} %")

print("\n== Onset of the S3 change: first time the 5 s trailing mean leaves the 60-90 s straight-line trend by >4 SD of the residuals (and stays 10 s) ==")
for name, s in [("387.2", r3["387.2"]), ("703.4", r3["703.4"]), ("685.3", r3["685.3"]), ("451.0", r3["451.0"]), ("336.9", r3["336.9"]), ("387/703", r3["387.2"] / r3["703.4"])]:
    sm = s.rolling(10).mean(); base = sm[(sm.index >= 60) & (sm.index <= 90)]
    c = np.polyfit(base.index, base.values, 1); res = base - np.polyval(c, base.index); sd = res.std()
    dev = (sm - np.polyval(c, sm.index)) / sd; a = dev[dev.index > 90]
    b = (a.abs() > 4).rolling(20).sum() == 20
    print(f"  {name}: onset {b.idxmax() - 9.5:.1f} s (trend slope {c[0] / np.polyval(c, 75) * 6000:+.1f} %/min before)")
print("\n== The same for S1 (trend 150-185 s) ==")
for name, s in [("387.2", r1["387.2"]), ("703.4", r1["703.4"]), ("387/703", r1["387.2"] / r1["703.4"])]:
    sm = s.rolling(10).mean(); base = sm[(sm.index >= 150) & (sm.index <= 183)]
    c = np.polyfit(base.index, base.values, 1); sd = (base - np.polyval(c, base.index)).std(); dev = (sm - np.polyval(c, sm.index)) / sd; a = dev[dev.index > 183]
    b = (a.abs() > 4).rolling(20).sum() == 20; print(f"  {name}: onset {b.idxmax() - 9.5:.1f} s")

print("\n== Matched comparison, same wafer and recipe: S2 (no clear) vs S3, means over 105-118 s relative to each run's 60-75 s mean ==")
rows = []
for ch in ["387.2", "703.4", "685.3", "451.0", "336.9", "420.0", "439.4", "750.6", "706.9"]:
    f = lambda r: r[ch][(r.index >= 105) & (r.index <= 118)].mean() / r[ch][(r.index >= 60) & (r.index <= 75)].mean()
    rows.append(dict(ch=ch, S2=round((f(r2) - 1) * 100, 1), S3=round((f(r3) - 1) * 100, 1)))
print(pd.DataFrame(rows).to_string(index=False))
print("\n== Start-up: level at 3-8 s and 60-75 s (counts), S1 / S2 / S3 ==")
for ch in ["750.6", "706.9", "420.0", "451.0", "703.4", "387.2", "336.9", "656.5"]:
    g = lambda r, a, b: r[ch][(r.index >= a) & (r.index <= b)].mean()
    print(f"  {ch}: S1 {g(r1,3,8):.0f} -> {g(r1,60,75):.0f} | S2 {g(r2,3,8):.0f} -> {g(r2,60,75):.0f} | S3 {g(r3,3,8):.0f} -> {g(r3,60,75):.0f}")
print("   time for 750.6 to fall to within 10 percent of its 80-90 s level: S2 %.0f s, S3 %.0f s" % tuple((lambda r: r["750.6"].rolling(4).mean()[lambda s: s < 1.1 * r["750.6"][(r.index >= 80) & (r.index <= 90)].mean()].index[0])(r) for r in (r2, r3)))

print("\n== S2 pressure (graph export) for comparison ==")
raw = pd.read_csv(S2 / "pressureplasmicongraphexport.txt", sep="\t", dtype=str, keep_default_na=False)
cols = [c for c in raw.columns if not c.startswith("Unnamed")]
for j in range(0, len(cols) - 1, 2):
    x, y = raw[cols[j]], raw[cols[j + 1]]; ok = (x != "") & (y != "")
    s = pd.Series([float(v.split()[0]) for v in y[ok]], index=pd.to_datetime("2026-12-09 " + x[ok]))
    w = s["2026-12-09 11:41:48":"2026-12-09 11:43:46"]
    if len(w): print(f"  {cols[j + 1]}: plasma mean {w.mean():.3e} sd {w.std():.1e}")
d = datalog(D3 / "DATALOG_2026-12-17.csv"); p = d["PRES2 Pressure [Torr]"]["2026-12-17 11:22:50":"2026-12-17 11:24:48"] * 1e3
print(f"  S3 first 120 s of plasma: mean {p.mean():.2f} mTorr sd {p.std():.2f}")
d1 = datalog(S1 / "DATALOG_2026-12-02.csv"); p = d1["PRES2 Pressure [Torr]"]["2026-12-02 11:32:02":"2026-12-02 11:35:50"] * 1e3; print(f"  S1 first 228 s after ICP on: mean {p.mean():.2f} mTorr sd {p.std():.2f}")

print("\n== Rate arithmetic ==")
m = pd.read_csv(WS / "data" / "2026-12-09_W2_before_after_map.csv"); th = m["after_nm"].values
print(f"  W2 before today (9 Dec after-map): mean {th.mean():.1f}, min {th.min():.1f}, max {th.max():.1f} nm; S2 removed mean {m['removed_nm'].mean():.1f} nm in 120-123 s -> {m['removed_nm'].mean() / 120 * 60:.1f} to {m['removed_nm'].mean() / 123 * 60:.1f} nm/min")
for lab, (a, b) in {"ramp fit 101-133 s": (101, 133), "onset-to-flat 96-140 s": (96, 140)}.items():
    print(f"  S3 {lab}: mean/mid {th.mean() / ((a + b) / 2) * 60:.1f} nm/min; thinnest/start {th.min() / a * 60:.1f}; thickest/end {th.max() / b * 60:.1f}; extreme pairings {th.min() / b * 60:.1f} to {th.max() / a * 60:.1f}")
print(f"  S3 if the S2 rate (45.2 nm/min) held: mean clear at {th.mean() / 45.2 * 60:.0f} s -> observed midpoint 117 s is {117 - th.mean() / 45.2 * 60:.0f} s late; = dead time, or a rate {(th.mean() / 117 * 60) / 45.2 * 100 - 100:+.0f} % lower")
print(f"  W2 both runs: {m['before_nm'].mean():.1f} nm in 120 + 117 s -> {m['before_nm'].mean() / 237 * 60:.1f} nm/min average")
for t in (145.0, 148.6, 152.0):
    print(f"  S1 {t} nm: clear midpoint 207.5 s -> {t / 207.5 * 60:.1f} nm/min (ramp 189-226 s: {t / 226 * 60:.1f} to {t / 189 * 60:.1f})")
print(f"  time ratio S3/S1 midpoints {117 / 207.5:.3f}; thickness ratio {th.mean() / 148.6:.3f}")
print(f"  ramp length / midpoint: S3 {32 / 117 * 100:.0f} %, S1 {37 / 207.5 * 100:.0f} %; W2 thickness spread (max-min)/mean {(th.max() - th.min()) / th.mean() * 100:.0f} %")
print(f"  silicon exposure after local clear in S3: {300 - 133} to {300 - 101} s")
print("\n== Does a start-up delay shared by every run explain the 15 s? ==")
for dd in (0, 10, 15, 20):
    print(f"  dead time {dd} s in both runs: S2 steady rate {90.4 / (120 - dd) * 60:.1f} nm/min -> S3 mean clear predicted at {dd + 76.6 * (120 - dd) / 90.4:.1f} s (observed 117)")
print(f"  line through S1 and S3 points: {(148.6 - 76.6) / (207.5 - 117) * 60:.1f} nm/min, offset {117 - 76.6 * (207.5 - 117) / (148.6 - 76.6):.1f} s -> predicts S2 removal in 120 s = {(120 - 20.7) * 47.7 / 60:.1f} nm (measured 90.4)")
