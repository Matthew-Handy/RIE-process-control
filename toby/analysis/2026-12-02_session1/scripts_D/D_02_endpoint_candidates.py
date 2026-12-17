"""D_02: evaluate every OES channel, ratio and combination as an endpoint detector for the 188-226 s event,
ASSUMING (not established) that the event was the oxide clear.

Input: tables/A_oes_trend_0p5s.csv (0.5 s Trend export; the CSV and DATALOG are the same stream, not used).
Outputs: tables_D/D_endpoint_metrics.csv, D_detector_level_rule.csv, D_detector_trend_rule.csv,
         D_plasmicon_raw_threshold.csv; figures_D/D3_event_top_candidates.png, D4_ranking.png, D5_whole_run.png
All detector statistics are CAUSAL (trailing windows only). Thresholds are set on this same run (in-sample).
Run: python D_02_endpoint_candidates.py   (plain python, any folder)
"""
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = r"C:/Users/lingtg/Desktop/NE490 RIE/2026_Winter_Directed_Study/analysis/2026-12-02_session1"
TD, FD = OUT + "/tables_D", OUT + "/figures_D"
d = pd.read_csv(OUT + "/tables/A_oes_trend_0p5s.csv")
d = d[(d.t_since_icp_on_s >= 1) & (d.t_since_icp_on_s <= 828)].reset_index(drop=True)
t = d.t_since_icp_on_s.values
C = {k.replace("oes_", "").replace("p", "."): d[k].values.astype(float) for k in d.columns if k.startswith("oes_") and "179" not in k}

S = {}  # name -> 100*ln(series). Differences are LOG-percent: linear % = 100*(exp(d/100)-1).
#        Columns *_pct below are log-percent; *_linear_pct are ordinary percent. Half-step thresholds are geometric midpoints.
L = lambda x: 100 * np.log(x)
for k, v in C.items():
    S[k] = L(v)
def ratio(a, b): return L(C[a] / C[b])
S["703.4/706.9"] = ratio("703.4", "706.9"); S["685.3/750.6"] = ratio("685.3", "750.6")
S["685.3/706.9"] = ratio("685.3", "706.9"); S["703.4/750.6"] = ratio("703.4", "750.6")
S["(703.4+685.3)/(706.9+750.6)"] = L((C["703.4"] + C["685.3"]) / (C["706.9"] + C["750.6"]))
S["387.2/336.9"] = ratio("387.2", "336.9"); S["387.2/750.6"] = ratio("387.2", "750.6")
S["387.2/420.0"] = ratio("387.2", "420.0"); S["336.9/750.6"] = ratio("336.9", "750.6")
S["656.5/750.6"] = ratio("656.5", "750.6"); S["439.4/420.0"] = ratio("439.4", "420.0")
S["297.7/336.9"] = ratio("297.7", "336.9"); S["706.9/750.6 (control)"] = ratio("706.9", "750.6")
S["387.2/685.3"] = ratio("387.2", "685.3")
S["COMBO ln(387.2/336.9)-ln(703.4/706.9)"] = S["387.2/336.9"] - S["703.4/706.9"]

def m(x, a, b): return float(np.mean(x[(t >= a) & (t < b)]))
def trailing_mean(x, n):  # causal mean of the last n points (n=10 -> 5 s)
    c = np.cumsum(np.insert(x, 0, 0.0))
    out = np.full(len(x), np.nan)
    out[n - 1:] = (c[n:] - c[:-n]) / n
    return out

def ramp_fit(x, lo=120, hi=300):
    sel = (t >= lo) & (t <= hi); tt, y = t[sel], x[sel]
    best = None
    for t1 in np.arange(160, 220, 2.0):
        for t2 in np.arange(t1 + 4, 260, 2.0):
            r = np.clip((tt - t1) / (t2 - t1), 0, 1)
            A = np.c_[np.ones_like(tt), tt - t1, r, np.clip(tt - t2, 0, None)]
            coef, res, *_ = np.linalg.lstsq(A, y, rcond=None)
            sse = float(np.sum((y - A @ coef) ** 2))
            if best is None or sse < best[0]:
                best = (sse, t1, t2, coef[2])
    return best[1], best[2], best[3]

rows, lev_rows, trd_rows, raw_rows = [], [], [], []
EV0, EV1 = 188.0, 226.0
for name, x in S.items():
    step = m(x, 226, 256) - m(x, 158, 188)
    sgn = np.sign(step) if step != 0 else 1
    # noise: residual of a quadratic over 128-185 s, on 0.5 s points and on the causal 5 s mean
    sel = (t >= 128) & (t < 185)
    p = np.polyfit(t[sel], x[sel], 2)
    r05 = x[sel] - np.polyval(p, t[sel])
    x5 = trailing_mean(x, 10)
    sel5 = sel & ~np.isnan(x5)
    r5 = x5[sel5] - np.polyval(p, t[sel5])
    ac1 = float(np.corrcoef(r05[:-1], r05[1:])[0, 1])
    t1, t2, rstep = ramp_fit(x)
    pre_slope = np.polyfit(t[(t >= 120) & (t < 185)], x[(t >= 120) & (t < 185)], 1)[0] * 60
    post_slope = np.polyfit(t[(t >= 260) & (t <= 828)], x[(t >= 260) & (t <= 828)], 1)[0] * 60
    rows.append(dict(series=name, step_linear_pct=round(100 * (np.exp(step / 100) - 1), 1),
                     ramp_step_linear_pct=round(100 * (np.exp(rstep / 100) - 1), 1),
                     step_pct=round(step, 1), ramp_step_pct=round(rstep, 1), ramp_start_s=t1, ramp_end_s=t2,
                     noise_0p5s_pct=round(float(np.std(r05)), 2), noise_5s_pct=round(float(np.std(r5)), 2),
                     lag1_autocorr=round(ac1, 2), snr_5s=round(abs(step) / float(np.std(r5)), 1),
                     pre_slope_pct_per_min=round(pre_slope, 2), post_slope_pct_per_min=round(post_slope, 2),
                     pre_drift_same_sign_as_step=bool(np.sign(pre_slope) == sgn),
                     minutes_of_post_drift_equal_to_step=round(abs(step) / max(abs(post_slope), 1e-9), 1),
                     post_drift_same_sign_as_step=bool(np.sign(post_slope) == sgn)))

    # ---- detector A: level vs armed reference (5 s causal mean), threshold = 50 % of the event step
    for t_arm in [60, 90, 120, 150]:
        ref = m(x, t_arm - 10, t_arm)
        stat = sgn * (x5 - ref)
        h = 0.5 * abs(step)
        after = (t >= t_arm)
        cross = t[after & (stat > h)]
        first = float(cross[0]) if len(cross) else np.nan
        # drift-only test: re-arm at 300 s with a new reference and see whether drift alone reaches h by 828 s
        ref2 = m(x, 290, 300); stat2 = sgn * (x5 - ref2)
        c2 = t[(t >= 300) & (stat2 > h)]
        lev_rows.append(dict(series=name, t_arm_s=t_arm, threshold_pct=round(h, 1), first_trigger_s=first,
                             fires_before_188s=bool(first < EV0) if first == first else False,
                             delay_from_ramp_start_s=round(first - EV0, 1) if first == first else np.nan,
                             delay_from_ramp_end_s=round(first - EV1, 1) if first == first else np.nan,
                             rearmed_300s_drift_only_trigger_s=float(c2[0]) if len(c2) else np.nan))

    # ---- detector B: deviation from a trailing 60 s linear trend (offline, causal), sign-matched, in noise units
    z = np.full(len(t), np.nan)
    for i in range(len(t)):
        if t[i] < 75 or np.isnan(x5[i]):
            continue
        w = (t >= t[i] - 70) & (t < t[i] - 10)
        q = np.polyfit(t[w], x[w], 1)
        res_sd = np.std(x[w] - np.polyval(q, t[w])) / np.sqrt(10) * 2.0  # 5 s mean SD, x2 allowance for autocorrelation
        z[i] = sgn * (x5[i] - np.polyval(q, t[i] - 2.25)) / res_sd
    nullmask = ((t >= 75) & (t < 185)) | ((t >= 300) & (t <= 828))
    null_max = float(np.nanmax(z[nullmask]))
    null_max_startup = float(np.nanmax(z[(t >= 75) & (t < 185)]))
    null_max_late = float(np.nanmax(z[(t >= 300) & (t <= 828)]))
    ev_max = float(np.nanmax(z[(t >= 185) & (t < 260)]))
    h = 1.0 * null_max
    cross = t[(t >= 185) & (t < 300) & (z > h)]
    # one-sided CUSUM on the same z (k = 1), threshold = null max of CUSUM
    cs = np.zeros(len(t));
    for i in range(1, len(t)):
        zi = 0.0 if np.isnan(z[i]) else z[i]
        cs[i] = max(0.0, cs[i - 1] + zi - 1.0)
    cs_null = float(cs[nullmask].max()); cs_ev = float(cs[(t >= 185) & (t < 260)].max())
    ccross = t[(t >= 185) & (t < 300) & (cs > cs_null)]
    trd_rows.append(dict(series=name, z_event_max=round(ev_max, 1), z_null_max=round(null_max, 1),
                         z_null_max_startup_75_185=round(null_max_startup, 1), z_null_max_late_300_828=round(null_max_late, 1),
                         separation_ratio=round(ev_max / null_max, 2) if null_max > 0 else np.nan,
                         first_trigger_s=float(cross[0]) if len(cross) else np.nan,
                         cusum_event_max=round(cs_ev, 1), cusum_null_max=round(cs_null, 1),
                         cusum_separation=round(cs_ev / cs_null, 2) if cs_null > 0 else np.nan,
                         cusum_first_trigger_s=float(ccross[0]) if len(ccross) else np.nan))

    # ---- what PLASMICON Wait For can do: one raw 0.5 s sample against a constant (no smoothing, no hold)
    lvl_pre, lvl_post = m(x, 158, 188), m(x, 226, 256)
    for frac in [0.5, 0.75]:
        T = lvl_pre + frac * (lvl_post - lvl_pre)
        crossed = sgn * (x - T) > 0
        pre = int(np.sum(crossed & (t >= 60) & (t < 185)))
        first = t[(t >= 60) & crossed]
        late_back = int(np.sum(~crossed & (t >= 260)))  # samples after the event that fall back across
        raw_rows.append(dict(series=name, threshold_fraction_of_step=frac, threshold_level_pct_vs_pre=round(frac * step, 1),
                             raw_samples_crossing_60_185s=pre, first_raw_crossing_after_60s=float(first[0]) if len(first) else np.nan,
                             samples_after_260s_back_across=late_back))

M = pd.DataFrame(rows); LV = pd.DataFrame(lev_rows); TR = pd.DataFrame(trd_rows); RW = pd.DataFrame(raw_rows)
M = M.merge(TR, on="series")
M.to_csv(TD + "/D_endpoint_metrics.csv", index=False)
LV.to_csv(TD + "/D_detector_level_rule.csv", index=False)
TR.to_csv(TD + "/D_detector_trend_rule.csv", index=False)
RW.to_csv(TD + "/D_plasmicon_raw_threshold.csv", index=False)
pd.set_option("display.width", 250)
print(M.sort_values("separation_ratio", ascending=False).to_string())
print(LV[LV.t_arm_s.isin([60, 120])].to_string())
print(RW.to_string())

# ---------------------------------------------------------------- figures
top = ["387.2/336.9", "COMBO ln(387.2/336.9)-ln(703.4/706.9)", "703.4/706.9", "685.3/750.6", "387.2", "703.4",
       "439.4/420.0", "656.5/750.6", "706.9/750.6 (control)"]
fig, axs = plt.subplots(3, 3, figsize=(15, 11), sharex=True)
for ax, name in zip(axs.flat, top):
    x = S[name]; x5 = trailing_mean(x, 10)
    base = m(x, 158, 188)
    ax.plot(t, x - base, lw=0.5, color="0.6", label="0.5 s")
    ax.plot(t, x5 - base, lw=1.3, color="C0", label="5 s trailing mean")
    ax.axvspan(EV0, EV1, color="orange", alpha=0.2)
    step = m(x, 226, 256) - base
    ax.axhline(0.5 * step, color="r", ls="--", lw=0.8, label="50 % of step")
    tr = TR[TR.series == name].iloc[0]
    if tr.first_trigger_s == tr.first_trigger_s:
        ax.axvline(tr.first_trigger_s, color="g", lw=1, label=f"trend rule fires {tr.first_trigger_s:.0f} s")
    ax.set_xlim(40, 420)
    ax.set_title(f"{name}\nstep {100*(np.exp(step/100)-1):+.0f} % (linear), separation {tr.separation_ratio}", fontsize=8)
    ax.set_ylabel("100 ln(x / 158-188 s mean)")
    ax.legend(fontsize=6)
for ax in axs[-1]:
    ax.set_xlabel("s after ICP on")
fig.suptitle("D3. Endpoint candidates around the 188-226 s event (orange). Session 1, one run; event NOT validated as the clear.", fontsize=10)
fig.tight_layout(rect=[0, 0, 1, 0.96]); fig.savefig(FD + "/D3_event_top_candidates.png", dpi=120)

fig, ax = plt.subplots(figsize=(11, 7))
mm = M.sort_values("separation_ratio")
ax.barh(mm.series, mm.separation_ratio, color=["C2" if v > 1.5 else ("C1" if v > 1 else "C3") for v in mm.separation_ratio])
ax.axvline(1, color="k", lw=0.8)
for i, (s, st, snr) in enumerate(zip(mm.separation_ratio, mm.step_pct, mm.snr_5s)):
    ax.text(max(s, 0) + 0.03, i, f"step {100*(np.exp(st/100)-1):+.0f} %, SNR(5 s) {snr:.0f}", va="center", fontsize=7)
ax.set_xlabel("separation ratio = largest trend-deviation score in the event / largest anywhere else (75-185 s and 300-828 s)")
ax.set_title("D4. Which series stand out from their own start-up and drift (in-sample, one run). >1: event beats every other wiggle.", fontsize=9)
fig.tight_layout(); fig.savefig(FD + "/D4_ranking.png", dpi=120)

fig, axs = plt.subplots(2, 1, figsize=(13, 8), sharex=True)
for name in ["703.4/706.9", "685.3/750.6", "387.2/336.9", "COMBO ln(387.2/336.9)-ln(703.4/706.9)", "706.9/750.6 (control)"]:
    axs[0].plot(t, trailing_mean(S[name], 10) - m(S[name], 158, 188), lw=1, label=name)
for name in ["750.6", "336.9", "387.2", "703.4", "656.5"]:
    axs[1].plot(t, trailing_mean(S[name], 10) - m(S[name], 158, 188), lw=1, label=name)
for ax in axs:
    ax.axvspan(EV0, EV1, color="orange", alpha=0.2); ax.legend(fontsize=7); ax.set_ylabel("100 ln(x / 158-188 s mean)")
axs[1].set_xlabel("s after ICP on")
axs[0].set_title("D5. Whole ICP step: ratios (top) and raw channels (bottom), 5 s trailing means", fontsize=10)
fig.tight_layout(); fig.savefig(FD + "/D5_whole_run.png", dpi=120)
