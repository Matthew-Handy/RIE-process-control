"""b07: offline prototypes of endpoint algorithms on this ONE run (task 6).

All filters are causal (use only past samples), so each could run online.
  A  level:      smoothed ratio falls X % below its own early reference, held P s, after an arming delay
  B  derivative: trailing-window slope of the log ratio beyond S %/min, held P s
  D  optical:    'fringe stop' - the blue Ar line has been rising (after its interference minimum)
                 and then stops rising for P s
  V  vote:       at least 2 of {A, B, D} have fired
There is no independent clear time, so 'trigger relative to the event' is NOT accuracy.
The useful outputs are: does the rule fire once, how much margin it has, how sensitive
the trigger time is to its parameters, and whether drift alone would fire it.
"""
import itertools
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from b00_common import *

X = load_trend()
D = load_datalog()
tl = timeline(X, D)
t_on = tl["t_on"]
ts_all = secs(X.index, t_on)
T_END = tl["icp_seconds"]
m = (ts_all >= 0.5) & (ts_all <= T_END - 1)
ts = ts_all[m]
DT = 0.5
out = []
P = out.append
# EV_ON, EV_END come from b00_common (188, 226 s)


def chan(k):
    return X[k].values[m]


def ratio(a, b):
    return chan(a) / chan(b)


def cma(y, sec):
    """causal moving average over the trailing `sec` seconds"""
    nwin = max(1, int(round(sec / DT)))
    return pd.Series(y).rolling(nwin, min_periods=1).mean().values


def cslope(y, sec):
    """causal slope of log(y) over the trailing window, % per minute"""
    nwin = max(3, int(round(sec / DT)))
    ly = np.log(y)
    x = np.arange(nwin) * DT
    x = x - x.mean()
    den = (x ** 2).sum()
    sl = np.full(len(y), np.nan)
    sw = np.lib.stride_tricks.sliding_window_view(ly, nwin)
    sl[nwin - 1:] = (sw @ x) / den
    return sl * 6000.0


def first_persist(cond, t, persist_s, t_arm):
    """first time at which cond has been continuously true for persist_s, considering only t >= t_arm"""
    need = max(1, int(round(persist_s / DT)))
    run = 0
    for i in range(len(t)):
        if t[i] < t_arm or not cond[i] or np.isnan(cond[i]):
            run = 0
            continue
        run += 1
        if run >= need:
            return float(t[i])
    return np.nan


# ----------------------------------------------------------------- A: level drop / rise vs own reference
def algo_level(y, direction, X_pct, smooth_s=5.0, persist_s=5.0, t_arm=60.0, ref_s=30.0, t=ts):
    ys = cma(y, smooth_s)
    mref = (t >= t_arm) & (t < t_arm + ref_s)
    ref = ys[mref].mean()
    rel = 100 * (ys / ref - 1)
    cond = (rel <= -X_pct) if direction < 0 else (rel >= X_pct)
    return first_persist(cond, t, persist_s, t_arm + ref_s), rel


# ----------------------------------------------------------------- B: slope
def algo_slope(y, direction, S_pct_min, win_s=15.0, persist_s=5.0, t_arm=60.0, t=ts):
    sl = cslope(y, win_s)
    cond = (sl <= -S_pct_min) if direction < 0 else (sl >= S_pct_min)
    cond = np.where(np.isnan(sl), False, cond)
    return first_persist(cond, t, persist_s, t_arm), sl


# ----------------------------------------------------------------- D: fringe stop on a blue/UV channel
def algo_fringe_stop(y, rise_pct_min=3.0, rise_hold_s=20.0, stop_pct_min=0.5, win_s=20.0, persist_s=5.0, t_arm=60.0, t=ts):
    sl = cslope(cma(y, 3.0), win_s)
    rising = np.where(np.isnan(sl), False, sl >= rise_pct_min)
    t_rise = first_persist(rising, t, rise_hold_s, t_arm)          # the post-minimum rise has been seen
    if not np.isfinite(t_rise):
        return np.nan, sl
    stopped = np.where(np.isnan(sl), False, sl <= stop_pct_min)
    return first_persist(stopped, t, persist_s, t_rise), sl


SIGS = {
    "F703/Ar707": (ratio("F703", "Ar707"), -1),
    "F685/Ar750": (ratio("F685", "Ar750"), -1),
    "F685/Ar707": (ratio("F685", "Ar707"), -1),
    "CN387/N337": (ratio("CN387", "N337"), +1),
    "CN387/Ar750": (ratio("CN387", "Ar750"), +1),
    "X439/Ar420": (ratio("X439", "Ar420"), +1),
}

# ---- defaults and their results
P("=== default settings ===")
defaults = []
for nm, (y, dirn) in SIGS.items():
    X0 = 8.0 if dirn < 0 else (20.0 if nm.startswith("CN") else 6.0)
    tA, rel = algo_level(y, dirn, X0)
    pre = rel[(ts >= 90) & (ts <= EV_ON - 5)]
    post = rel[(ts >= EV_END + 5) & (ts <= EV_END + 35)]
    worst_pre = pre.min() if dirn < 0 else pre.max()
    S0 = 15.0 if not nm.startswith("CN") else 25.0
    tB, sl = algo_slope(y, dirn, S0)
    slpre = sl[(ts >= 75) & (ts <= EV_ON - 5)]
    slpost = sl[(ts >= EV_END + 20)]
    slev = sl[(ts >= EV_ON) & (ts <= EV_END + 10)]
    defaults.append({
        "signal": nm, "A_threshold_pct": X0 * dirn, "A_trigger_s": tA,
        "A_trigger_clock": (t_on + pd.Timedelta(seconds=tA)).strftime("%H:%M:%S") if np.isfinite(tA) else "none",
        "A_pre_event_worst_pct": worst_pre, "A_post_event_level_pct": post.mean(),
        "A_margin_signal_over_threshold": abs(post.mean()) / X0, "A_margin_threshold_over_pre_noise": X0 / max(abs(worst_pre), 1e-9),
        "B_threshold_pct_min": S0 * dirn, "B_trigger_s": tB,
        "B_trigger_clock": (t_on + pd.Timedelta(seconds=tB)).strftime("%H:%M:%S") if np.isfinite(tB) else "none",
        "B_peak_slope_event": slev.min() if dirn < 0 else slev.max(),
        "B_worst_slope_pre": slpre.min() if dirn < 0 else slpre.max(),
        "B_worst_slope_post": slpost.min() if dirn < 0 else slpost.max(),
    })
DF = pd.DataFrame(defaults)
DF["B_margin_peak_over_threshold"] = DF.B_peak_slope_event.abs() / DF.B_threshold_pct_min.abs()
DF["B_margin_threshold_over_worst_other"] = DF.B_threshold_pct_min.abs() / np.maximum(DF.B_worst_slope_pre.abs(), DF.B_worst_slope_post.abs())
DF.to_csv(TAB / "algo_defaults.csv", index=False, float_format="%.4g")
pd.set_option("display.width", 260, "display.max_columns", 30)
P("A = level (smooth 5 s, arm 60 s, reference = mean over 60-90 s, persistence 5 s); B = slope (15 s trailing window, arm 60 s, persistence 5 s)")
P(DF.round(2).T.to_string())

tD420, slD = algo_fringe_stop(chan("Ar420"))
tD337, _ = algo_fringe_stop(chan("N337"))
tD298, _ = algo_fringe_stop(chan("X298"))
P(f"\nD (fringe stop): Ar420 trigger at {tD420:.1f} s; N337 at {tD337:.1f} s; X298 at {tD298:.1f} s  "
  f"(rise >= 3 %/min held 20 s, then slope <= 0.5 %/min held 5 s; 20 s slope window)")

# vote of A (F703/Ar707), B (F703/Ar707), D (Ar420)
tA = DF[DF.signal == "F703/Ar707"].A_trigger_s.iloc[0]
tB = DF[DF.signal == "F703/Ar707"].B_trigger_s.iloc[0]
trig = sorted([v for v in (tA, tB, tD420) if np.isfinite(v)])
tV = trig[1] if len(trig) >= 2 else np.nan
P(f"V (2-of-3 vote: A and B on F703/Ar707, D on Ar420): {tV:.1f} s = {(t_on + pd.Timedelta(seconds=tV)).strftime('%H:%M:%S')}")
P(f"reference: F channels start falling at {EV_ON:.0f} s and stop at ~{EV_END:.0f} s; fringe-line d = 0 at 196 s; "
  "blue/UV channel maxima at 200-212 s.")

# ---- sensitivity sweeps
P("\n=== sensitivity: trigger time (s after ICP on) vs parameters ===")
sweepA = []
for nm in ("F703/Ar707", "F685/Ar750", "CN387/N337"):
    y, dirn = SIGS[nm]
    Xs = (2, 3, 5, 8, 10, 12, 15, 18, 20, 25, 30) if dirn < 0 else (5, 10, 20, 30, 40, 50, 55, 60)
    for Xp, sm, ps, arm in itertools.product(Xs, (2, 5, 10, 20), (0.5, 5, 10), (30, 60, 120)):
        t_, _ = algo_level(y, dirn, Xp, sm, ps, arm)
        sweepA.append({"signal": nm, "X_pct": Xp, "smooth_s": sm, "persist_s": ps, "arm_s": arm, "trigger_s": t_})
SA = pd.DataFrame(sweepA)
SA["class"] = np.where(SA.trigger_s.isna(), "no trigger", np.where(SA.trigger_s < EV_ON, "premature (< 188 s)",
                       np.where(SA.trigger_s <= EV_END + 15, "in event (188-241 s)", "late (> 241 s, drift)")))
SA.to_csv(TAB / "algo_sweep_level.csv", index=False, float_format="%.2f")
for nm in SA.signal.unique():
    s = SA[SA.signal == nm]
    P(f"A level, {nm}: {len(s)} settings -> " + "; ".join(f"{k}: {v}" for k, v in s["class"].value_counts().items()))
    piv = s[(s.persist_s == 5) & (s.arm_s == 60)].pivot(index="X_pct", columns="smooth_s", values="trigger_s")
    P("   trigger_s for persistence 5 s, arming 60 s (rows = threshold %, columns = smoothing s):")
    P("   " + piv.round(0).to_string().replace("\n", "\n   "))
sweepB = []
for nm in ("F703/Ar707", "F685/Ar750", "CN387/N337"):
    y, dirn = SIGS[nm]
    for Sp, w, ps, arm in itertools.product((3, 5, 8, 10, 15, 20, 30, 40, 50, 60, 80), (8, 15, 30), (0.5, 5, 10), (30, 60, 120)):
        t_, _ = algo_slope(y, dirn, Sp, w, ps, arm)
        sweepB.append({"signal": nm, "S_pct_min": Sp, "win_s": w, "persist_s": ps, "arm_s": arm, "trigger_s": t_})
SB = pd.DataFrame(sweepB)
SB["class"] = np.where(SB.trigger_s.isna(), "no trigger", np.where(SB.trigger_s < EV_ON, "premature (< 188 s)",
                       np.where(SB.trigger_s <= EV_END + 15, "in event (188-241 s)", "late (> 241 s)")))
SB.to_csv(TAB / "algo_sweep_slope.csv", index=False, float_format="%.2f")
for nm in SB.signal.unique():
    s = SB[SB.signal == nm]
    P(f"B slope, {nm}: {len(s)} settings -> " + "; ".join(f"{k}: {v}" for k, v in s["class"].value_counts().items()))
    piv = s[(s.persist_s == 5) & (s.arm_s == 60)].pivot(index="S_pct_min", columns="win_s", values="trigger_s")
    P("   trigger_s for persistence 5 s, arming 60 s (rows = slope threshold %/min, columns = window s):")
    P("   " + piv.round(0).to_string().replace("\n", "\n   "))
sweepD = []
for ch, rp, hold, stop, w, ps in itertools.product(("Ar420", "N337"), (2, 3, 5), (10, 20, 30), (0, 0.5, 1.5), (10, 20, 30), (3, 5, 10)):
    t_, _ = algo_fringe_stop(chan(ch), rp, hold, stop, w, ps)
    sweepD.append({"channel": ch, "rise_pct_min": rp, "rise_hold_s": hold, "stop_pct_min": stop, "win_s": w, "persist_s": ps, "trigger_s": t_})
SD = pd.DataFrame(sweepD)
SD.to_csv(TAB / "algo_sweep_fringe_stop.csv", index=False, float_format="%.2f")
for ch in ("Ar420", "N337"):
    s = SD[SD.channel == ch]
    q = s.trigger_s.dropna()
    P(f"D fringe stop, {ch}: {len(s)} settings; no trigger {s.trigger_s.isna().sum()}; premature (<188 s) {(q < EV_ON).sum()}; "
      f"in 188-241 s {((q >= EV_ON) & (q <= EV_END + 15)).sum()}; later {(q > EV_END + 15).sum()}; median {q.median():.0f} s, IQR {q.quantile(.25):.0f}-{q.quantile(.75):.0f}")

# ---- would drift alone fire the level rule?  (run the rule on the post-event data as if it were a new run)
P("\n=== drift-only check: start the same rules at 240 s (after the event) and see whether they fire in the next 9.7 min ===")
ml = ts >= 240
for nm in ("F703/Ar707", "F685/Ar750", "CN387/N337"):
    y, dirn = SIGS[nm]
    for Xp in ((5, 8, 12, 20) if dirn < 0 else (10, 20, 40)):
        t_, _ = algo_level(y[ml], dirn, Xp, 5, 5, 0.0, 30.0, t=ts[ml] - 240)
        P(f"A level {nm}, threshold {Xp:>2d} %: " + (f"fires {t_:.0f} s after its start (drift only)" if np.isfinite(t_) else "does not fire"))
    for Sp in (5, 8, 15):
        t_, _ = algo_slope(y[ml], dirn, Sp, 15, 5, 30.0, t=ts[ml] - 240)
        P(f"B slope {nm}, threshold {Sp:>2d} %/min: " + (f"fires {t_:.0f} s after its start (false trigger)" if np.isfinite(t_) else "does not fire"))

# ---- absolute-level rules that PLASMICON's Wait-For expression could evaluate (no filter, no latch)
P("\n=== absolute-threshold expressions (what a PLASMICON 'Wait For expression' could do; raw 0.5 s samples, no smoothing) ===")
for nm, K, dirn in (("F703/Ar707", 0.70, -1), ("F685/Ar750", 0.125, -1), ("CN387/N337", 0.68, +1)):
    y, _ = SIGS[nm]
    pre = y[(ts >= 60) & (ts <= EV_ON)]
    post = y[(ts >= EV_END + 5)]
    cond = (y < K) if dirn < 0 else (y > K)
    t_first = first_persist(cond, ts, 0.5, 60.0)
    P(f"{nm} {'<' if dirn < 0 else '>'} {K}: pre-event range {pre.min():.3f}-{pre.max():.3f}, post-event range {post.min():.3f}-{post.max():.3f}; "
      f"first true sample after a 60 s wait: {t_first:.1f} s ({(t_on + pd.Timedelta(seconds=t_first)).strftime('%H:%M:%S')})")
P("  these numbers are from ONE run; an absolute ratio level is not known to repeat between runs (nitrogen level, PID flows, window state).")

# ----------------------------------------------------------------- figure B09
fig, axs = plt.subplots(4, 1, figsize=(11, 14), sharex=True)
ax = axs[0]
for nm, c in (("F703/Ar707", "#ff7f0e"), ("F685/Ar750", "#d62728")):
    y, dirn = SIGS[nm]
    t_, rel = algo_level(y, dirn, 8.0)
    ax.plot(ts / 60, rel, color=c, lw=1.4, label=f"{nm}: trigger {t_:.0f} s")
    ax.axvline(t_ / 60, color=c, ls="--", lw=1.2)
ax.axhline(-8, color="k", ls=":", lw=1.2); ax.text(13.7, -7.2, "threshold -8 %", ha="right", fontsize=9)
ax.axvspan(60 / 60, 90 / 60, color="0.85", lw=0); ax.text(1.02, 3, "reference\nwindow", fontsize=8)
ax.set_ylim(-45, 8); ax.set_ylabel("change vs own 60-90 s level (%)")
ax.set_title("A. Level rule on F/Ar ratios (5 s causal smoothing, 5 s persistence). Note the continued fall after the event: drift", fontsize=10, loc="left")
ax = axs[1]
for nm, c, S0 in (("F703/Ar707", "#ff7f0e", -15), ("CN387/N337", "#2ca02c", 25)):
    y, dirn = SIGS[nm]
    t_, sl = algo_slope(y, dirn, abs(S0))
    ax.plot(ts / 60, sl, color=c, lw=1.2, label=f"{nm}: threshold {S0:+d} %/min, trigger {t_:.0f} s")
    ax.axvline(t_ / 60, color=c, ls="--", lw=1.2)
    ax.axhline(S0, color=c, ls=":", lw=1.2)
ax.set_ylim(-70, 100); ax.set_ylabel("trailing 15 s slope (%/min)")
ax.set_title("B. Derivative rule (15 s causal slope, 5 s persistence, armed at 60 s)", fontsize=10, loc="left")
ax = axs[2]
y = chan("Ar420")
ax.plot(ts / 60, slD, color="#9467bd", lw=1.2, label=f"Ar 420.0 slope; 'rise then stop' trigger {tD420:.0f} s")
ax.axhline(3, color="k", ls=":", lw=1); ax.axhline(0.5, color="k", ls=":", lw=1)
ax.axvline(tD420 / 60, color="#9467bd", ls="--", lw=1.2)
ax.set_ylim(-25, 15); ax.set_ylabel("trailing 20 s slope (%/min)")
ax.set_title("D. Optical 'fringe stop' rule on the blue Ar line: rising >= 3 %/min for 20 s, then <= 0.5 %/min for 5 s", fontsize=10, loc="left")
ax = axs[3]
for nm, c in (("F703/Ar707", "#ff7f0e"), ("CN387/N337", "#2ca02c")):
    y, _ = SIGS[nm]
    ax.plot(ts / 60, y, color=c, lw=0.8, label=nm + " (raw 0.5 s samples)")
ax.axhline(0.70, color="k", ls=":", lw=1.2)
ax.text(13.7, 0.71, "example absolute threshold 0.70 (both ratios cross it during the event)", ha="right", fontsize=8.5)
ax.set_ylabel("ratio"); ax.set_xlabel("time since ICP on (min)", fontsize=12)
ax.set_title("What a PLASMICON 'Wait For expression' would see (no smoothing, no self-reference)", fontsize=10, loc="left")
for ax in axs:
    ax.axvspan(EV_ON / 60, EV_END / 60, color="gold", alpha=0.35, lw=0)
    ax.axvline(tV / 60, color="k", lw=1.0, alpha=0.6)
    ax.grid(alpha=0.3); ax.legend(fontsize=8.5, loc="lower right" if ax is not axs[1] else "upper right")
axs[0].set_xlim(0, T_END / 60 + 0.1)
fig.suptitle("Endpoint-rule prototypes on Session 1 (one run, no ground-truth clear time: hypothesis generation, not validation)\n"
             "gold = event 188-226 s; dashed = each rule's trigger; thin black = 2-of-3 vote", fontsize=11.5)
fig.tight_layout()
fig.savefig(FIG / "B09_algorithm_trigger_demo.png", dpi=125)
plt.close(fig)

# sensitivity heat maps
fig, axs = plt.subplots(1, 3, figsize=(16, 5.2))
for ax, (tab, nm, row, col, ttl) in zip(axs, (
        (SA, "F703/Ar707", "X_pct", "smooth_s", "A level rule, 703.4/706.9 nm\nrows: threshold (%), columns: smoothing (s)"),
        (SB, "F703/Ar707", "S_pct_min", "win_s", "B slope rule, 703.4/706.9 nm\nrows: threshold (%/min), columns: window (s)"),
        (SB, "CN387/N337", "S_pct_min", "win_s", "B slope rule, 387.2/336.9 nm\nrows: threshold (%/min), columns: window (s)"))):
    s = tab[(tab.signal == nm) & (tab.persist_s == 5) & (tab.arm_s == 60)]
    piv = s.pivot(index=row, columns=col, values="trigger_s")
    im = ax.imshow(piv.values, aspect="auto", cmap="viridis", vmin=60, vmax=300)
    ax.set_xticks(range(piv.shape[1])); ax.set_xticklabels(piv.columns)
    ax.set_yticks(range(piv.shape[0])); ax.set_yticklabels(piv.index)
    for i in range(piv.shape[0]):
        for j in range(piv.shape[1]):
            v = piv.values[i, j]
            ax.text(j, i, "none" if np.isnan(v) else f"{v:.0f}", ha="center", va="center",
                    color="k" if (np.isnan(v) or v >= 220) else "w", fontsize=9)
    ax.set_xlabel(col); ax.set_ylabel(row); ax.set_title(ttl, fontsize=10)
fig.colorbar(im, ax=axs, shrink=0.85, label="trigger time (s after ICP on); event = 188-226 s")
fig.suptitle("Sensitivity of the trigger time to rule parameters (persistence 5 s, arming 60 s)", fontsize=12)
fig.savefig(FIG / "B10_algorithm_sensitivity.png", dpi=125, bbox_inches="tight")
plt.close(fig)

pd.Series({"A_F703_Ar707_s": tA, "B_F703_Ar707_s": tB, "D_Ar420_s": tD420, "D_N337_s": tD337, "vote_s": tV}).to_csv(
    TAB / "algo_trigger_summary.csv", header=["value"], float_format="%.2f")
(TAB / "b07_log.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
