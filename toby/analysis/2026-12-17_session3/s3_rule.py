"""Causal endpoint-rule replay on Sessions 1, 2, 3. Output -> s3_rule_log.txt.
All rules use only past samples (trailing mean, running minimum). Thresholds were chosen AFTER seeing all three runs (in-sample)."""
from s3load import *
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)

def runs():
    out = {}
    t1 = trend(S1 / "S1_OES-trend.txt", "2026-12-02"); t0 = t1[t1["750.6"] > 5000].index[0]
    out["S1 trend"] = rel(t1, t0)
    k1 = oes_disk(S1 / "OES_2026-12-02_S1_RUN1.csv"); k1 = k1.loc[:, ~k1.columns.duplicated()]; out["S1 disk"] = rel(k1, k1[k1["750.6"] > 5000].index[0])
    k2 = oes_disk(S2 / "OES_2026-12-09_S2_RUN1.csv"); out["S2 disk"] = rel(k2, k2[k2["750.6"] > 500].index[0])
    t3 = trend(D3 / "OEStrendviewexporttoclipboard.txt", "2026-12-17"); out["S3 trend"] = rel(t3, t3[t3["750.6"] > 500].index[0])
    k3 = oes_disk(D3 / "OES_2026-12-17_S3_RUN1.csv"); out["S3 disk"] = rel(k3, k3[k3["750.6"] > 500].index[0])
    for k in out:
        r = out[k]; lit = r[r["750.6"] > 5000].index
        out[k] = r[(r.index >= 0) & (r.index <= lit[-1] - 3.0)]  # drop the shut-off edge
    return out
R = runs()
TRUTH = {"S1": (189.0, 226.0), "S2": None, "S3": (101.0, 133.0)}  # ramp start/end from piecewise fits (S1: 16 Dec review; S3: s3_event.py)

def signal(r, kind):
    if kind == "387/703": return r["387.2"] / r["703.4"]
    if kind == "387/451": return r["387.2"] / r["451.0"]
    if kind == "703/706.9 (inv)": return r["706.9"] / r["703.4"]
    if kind == "387 raw": return r["387.2"]
    if kind == "1/703 raw": return 1.0 / r["703.4"]
    if kind == "750.6/451": return r["750.6"] / r["451.0"]

def rule(r, kind="387/703", arm=45.0, smooth=5.0, rise=0.30, confirm=5.0, flat_win=10.0, flat_frac=0.03):
    """START flag: smoothed signal >= (1+rise) x running minimum since arming, held for `confirm` s.
    DONE flag: after START, change of smoothed signal over the last `flat_win` s < flat_frac (ramp finished), held `confirm` s."""
    s = signal(r, kind).dropna(); dt = np.median(np.diff(s.index)); n = max(1, int(round(smooth / dt)))
    sm = s.rolling(n, min_periods=n).mean()
    a = sm[sm.index >= arm]
    if a.empty: return None, None, None
    rmin = a.cummin()
    cond = a >= (1 + rise) * rmin
    def held(b, hold):
        st = None
        for t, v in b.items():
            if v:
                if st is None: st = t
                if t - st >= hold: return t
            else: st = None
        return None
    t_start = held(cond, confirm)
    t_done = None
    if t_start is not None:
        k = max(1, int(round(flat_win / dt)))
        ch = (a / a.shift(k) - 1).abs()
        b = (ch < flat_frac) & (a.index > t_start)
        t_done = held(b[b.index > t_start], confirm)
    return t_start, t_done, ((a / rmin).max() - 1) * 100  # largest causal rise above the running minimum

print("== Signal levels: max rise of each candidate above its running minimum (arm 45 s, 5 s trailing mean), percent ==")
rows = []
for kind in ["387/703", "387/451", "703/706.9 (inv)", "387 raw", "1/703 raw", "750.6/451"]:
    row = {"signal": kind}
    for k, r in R.items():
        if kind in ("387/451", "750.6/451") and k.startswith("S1"): row[k] = np.nan; continue
        row[k] = rule(r, kind)[2]
    rows.append(row)
print(pd.DataFrame(rows).set_index("signal").round(1).to_string())
print("(S2 has no clear: its number is the largest false excursion. S1 has no 451 nm channel.)")

print("\n== Rule replay: START = +rise over running min held 5 s; DONE = START and <3 % change over last 10 s held 5 s ==")
rows = []
for kind, rise in [("387/703", 0.20), ("387/703", 0.30), ("387/703", 0.50), ("387 raw", 0.20), ("387 raw", 0.30), ("703/706.9 (inv)", 0.08), ("703/706.9 (inv)", 0.12), ("387/451", 0.30), ("750.6/451", 0.08)]:
    for k, r in R.items():
        if kind in ("387/451", "750.6/451") and k.startswith("S1"): continue
        ts, td, mx = rule(r, kind, rise=rise)
        tr_ = TRUTH[k[:2]]
        rows.append(dict(signal=kind, rise_pct=rise * 100, run=k, start_flag_s=ts, done_flag_s=td,
                         start_minus_ramp_start=None if (ts is None or tr_ is None) else ts - tr_[0],
                         start_minus_ramp_end=None if (ts is None or tr_ is None) else ts - tr_[1],
                         done_minus_ramp_end=None if (td is None or tr_ is None) else td - tr_[1]))
T = pd.DataFrame(rows); print(T.round(1).to_string(index=False)); T.round(2).to_csv(HERE / "s3_rule_replay.csv", index=False)

print("\n== Sensitivity of the proposed rule (387/703): arm time x smoothing x rise; START flag time (s) ==")
rows = []
for arm in [20, 30, 45, 60]:
    for sm in [3, 5, 10]:
        for rise in [0.15, 0.20, 0.30, 0.40, 0.50]:
            row = dict(arm=arm, smooth=sm, rise=rise)
            for k in ["S1 disk", "S2 disk", "S3 disk"]:
                row[k] = rule(R[k], "387/703", arm=arm, smooth=sm, rise=rise)[0]
            rows.append(row)
S = pd.DataFrame(rows); print(S.round(1).to_string(index=False)); S.to_csv(HERE / "s3_rule_sensitivity.csv", index=False)

print("\n== Pre-event wander of 387/703 (5 s trailing mean): max rise above running min BEFORE the ramp start (arm 20/45 s) ==")
for k, r in R.items():
    s = signal(r, "387/703"); dt = np.median(np.diff(s.index)); sm = s.rolling(max(1, int(round(5 / dt)))).mean()
    end = TRUTH[k[:2]][0] - 3 if TRUTH[k[:2]] else 1e9
    for arm in [20, 45]:
        a = sm[(sm.index >= arm) & (sm.index <= end)]
        print(f"  {k}, arm {arm}: {((a / a.cummin()).max() - 1) * 100:.1f} %")
print("\n== S1 bias-only phase check (before ICP on) is outside the rule: arming is counted from ICP on. ==")
