"""b02: per-channel characterization (task 1) + correlation heat map + all-channels
figure + comparison of channel levels with the archived full spectra (line-identity
sanity check; reads the archive, never writes to it)."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from b00_common import *

X = load_trend()
D = load_datalog()
tl = timeline(X, D)
t_on, t_off = tl["t_on"], tl["t_off"]
ts = secs(X.index, t_on)

# analysis phases (seconds since ICP on)
PH = {
    "dark":      (-315.0, -195.0),   # 11:26:46 .. 11:28:46, no gas, no RF
    "bias_only": (-150.0, -10.0),    # RF2 20 W only, GV1 being closed by hand
    "icp_early": (30.0, 180.0),      # after ignition transient, before the ~3.4 min event
    "icp_late":  (240.0, 825.0),     # after the event, to RF off
}
EVENT_S = (EV_ON, EV_END)  # multi-channel event window (b00_common)


def hp_sigma(y):
    """Point-to-point noise: robust sd of second differences / sqrt(6) (insensitive
    to linear drift)."""
    d2 = y[2:] - 2 * y[1:-1] + y[:-2]
    return 1.4826 * np.median(np.abs(d2 - np.median(d2))) / np.sqrt(6.0)


rows = []
for k in USED + ["unused_a"]:
    y = X[k].values
    r = {"key": k, "wavelength_nm": WL[k], "working_label": LABEL[k]}
    for ph, (a, b) in PH.items():
        m = (ts >= a) & (ts <= b)
        r[f"{ph}_mean"] = y[m].mean()
        r[f"{ph}_noise_sd"] = hp_sigma(y[m])
    m = (ts >= 30) & (ts <= 825)
    r["icp_min"], r["icp_max"] = y[m].min(), y[m].max()
    m0 = (ts >= 0) & (ts <= 825)
    r["peak_incl_ignition"] = y[m0].max()
    r["sat_margin_x"] = SAT / y[m0].max()          # window-average; peak pixel is higher
    ml = (ts >= PH["icp_late"][0]) & (ts <= PH["icp_late"][1])
    tt, yy = ts[ml], y[ml]
    p1 = np.polyfit(tt, yy, 1)
    r["late_slope_pct_per_min"] = 100 * p1[0] * 60 / yy.mean()
    r["late_total_change_pct"] = 100 * (np.polyval(p1, tt[-1]) - np.polyval(p1, tt[0])) / np.polyval(p1, tt[0])
    res3 = yy - np.polyval(np.polyfit(tt - tt.mean(), yy, 3), tt - tt.mean())
    r["late_resid_sd_cubic"] = res3.std()
    r["late_snr_point"] = yy.mean() / r["icp_late_noise_sd"]
    r["late_lag1_acf_resid"] = acf(res3, 1)[1]
    ne, tau = n_eff(res3)
    r["late_n"], r["late_n_eff"], r["late_tau_points"] = len(res3), ne, tau
    # shot-noise-like scaling check: noise^2 - dark^2 vs signal
    r["noise_excess_var_per_count"] = (r["icp_late_noise_sd"] ** 2 - r["dark_noise_sd"] ** 2) / max(yy.mean(), 1)
    me = (ts >= 150) & (ts <= 180)
    ma = (ts >= 228) & (ts <= 258)
    r["event_change_pct"] = 100 * (y[ma].mean() / y[me].mean() - 1)   # level 30 s after vs 30 s before
    rows.append(r)
T = pd.DataFrame(rows)
T["usable"] = np.where(T["key"].str.startswith("unused"), "no (no light at 179.8 nm)",
                       np.where(T["late_snr_point"] > 50, "yes", "marginal"))
T.to_csv(TAB / "channel_characterization.csv", index=False, float_format="%.4g")
pd.set_option("display.width", 250, "display.max_columns", 40)
print(T[["key", "wavelength_nm", "dark_mean", "dark_noise_sd", "bias_only_mean", "icp_early_mean", "icp_late_mean",
         "icp_late_noise_sd", "late_snr_point", "peak_incl_ignition", "sat_margin_x"]].round(2).to_string())
print(T[["key", "late_slope_pct_per_min", "late_total_change_pct", "late_resid_sd_cubic", "late_lag1_acf_resid",
         "late_n", "late_n_eff", "late_tau_points", "noise_excess_var_per_count", "event_change_pct"]].round(3).to_string())

# ---- archive spectra: 7-px window averages at today's channel positions --------
ARCH = {
    "2026-09-14 baseline? (100 ms)": ROOT / "RIE_OES_SOP_Fall_Archive/Wafer_1_data/Mid Backside Run.csv",
    "2026-09-17 Lab3 start (N2-rich, 100 ms)": ROOT / "RIE_OES_SOP_Fall_Archive/Lab 3/analysis_generated/extracted/Wafer 2/Wafer2_after_start.csv",
    "2026-09-17 Lab3 end (100 ms)": ROOT / "RIE_OES_SOP_Fall_Archive/Lab 3/analysis_generated/extracted/Wafer 2/Wafer2_end.csv",
}
comp = pd.DataFrame(index=USED)
comp["wavelength_nm"] = [WL[k] for k in USED]
for name, fp in ARCH.items():
    try:
        s = pd.read_csv(fp, skiprows=6)
        wl = s.iloc[:, 0].values.astype(float)
        it = s.iloc[:, 1].values.astype(float)
        vals = []
        for k in USED:
            i = int(np.argmin(np.abs(wl - WL[k])))
            vals.append(it[i - 3:i + 4].mean())
        comp[name] = vals
        comp[name + " /Ar750"] = np.array(vals) / vals[0]
    except Exception as e:  # pragma: no cover
        print("archive read failed", fp, e)
for lab, (a, b) in {"today t=+120..150 s": (120, 150), "today t=+300..330 s": (300, 330), "today t=+795..825 s": (795, 825)}.items():
    m = (ts >= a) & (ts <= b)
    v = X.loc[m, USED].mean().values
    comp[lab] = v
    comp[lab + " /Ar750"] = v / v[0]
comp.to_csv(TAB / "channel_levels_vs_archive_spectra.csv", float_format="%.4g")
print(comp.round(3).to_string())

# ---- correlation heat maps (late window): raw and detrended ---------------------
ml = (ts >= PH["icp_late"][0]) & (ts <= PH["icp_late"][1])
tt = ts[ml]
raw = X.loc[ml, USED]
det = raw.copy()
for k in USED:
    det[k] = raw[k].values - np.polyval(np.polyfit(tt - tt.mean(), raw[k].values, 3), tt - tt.mean())
det_s = det.rolling(21, center=True, min_periods=5).mean()      # 10 s smoothing: slow wiggles / steps
det_f = det - det_s                                              # fast part: scan-to-scan noise
C = {"raw (drift dominated)": raw.corr(), "cubic-detrended, 10 s smoothed (steps/wiggles)": det_s.corr(),
     "cubic-detrended, fast part (< 10 s)": det_f.corr()}
fig, axs = plt.subplots(1, 3, figsize=(19, 6.6))
labs = [f"{k}\n{WL[k]:.1f}" for k in USED]
for ax, (ttl, c) in zip(axs, C.items()):
    im = ax.imshow(c.values, vmin=-1, vmax=1, cmap="RdBu_r")
    ax.set_xticks(range(len(USED))); ax.set_xticklabels(labs, rotation=90, fontsize=9)
    ax.set_yticks(range(len(USED))); ax.set_yticklabels(labs, fontsize=9)
    for i in range(len(USED)):
        for j in range(len(USED)):
            ax.text(j, i, f"{c.values[i, j]:.2f}", ha="center", va="center", fontsize=7.5,
                    color="w" if abs(c.values[i, j]) > 0.6 else "k")
    ax.set_title(ttl, fontsize=11)
fig.colorbar(im, ax=axs, shrink=0.8, label="Pearson r")
fig.suptitle("Session 1 (2026-12-02): channel correlations, ICP+240 s .. RF off (after the 3.4 min event)", fontsize=13)
fig.savefig(FIG / "B04_correlation_heatmap.png", dpi=130, bbox_inches="tight")
plt.close(fig)
for ttl, c in C.items():
    c.to_csv(TAB / f"corr_{ttl.split(' ')[0].replace(',', '')}_{'fast' if 'fast' in ttl else ('smooth' if 'smoothed' in ttl else 'raw')}.csv", float_format="%.3f")

# ---- Figure B01: all channels, normalised, vs time since ICP on ------------------
cols = {"Ar750": "#1f77b4", "Ar707": "#17becf", "Ar420": "#9467bd", "F703": "#ff7f0e", "F685": "#d62728",
        "H656": "#e377c2", "X439": "#8c564b", "CN387": "#2ca02c", "N337": "#7f7f7f", "X298": "#bcbd22"}
fig, axs = plt.subplots(3, 1, figsize=(11, 13), sharex=True, gridspec_kw={"height_ratios": [1.25, 1.25, 0.8]})
m = (ts >= -200) & (ts <= 850)
mref = (ts >= 300) & (ts <= 330)
grp = [["Ar750", "Ar707", "Ar420", "F703", "F685"], ["H656", "X439", "CN387", "N337", "X298"]]
for ax, g in zip(axs[:2], grp):
    for k in g:
        y = pd.Series(X[k].values).rolling(5, center=True, min_periods=1).mean().values   # 2.5 s smoothing for display
        ax.plot(ts[m] / 60, (y / X[k].values[mref].mean())[m], color=cols[k], lw=1.3, label=f"{WL[k]:.1f} nm  [{LABEL[k].split(' (')[0]}]")
    ax.set_ylim(0.55, 1.75)
    ax.set_ylabel("intensity / its own level at 5.0-5.5 min", fontsize=11)
    ax.axvspan(EVENT_S[0] / 60, EVENT_S[1] / 60, color="gold", alpha=0.35, lw=0)
    ax.axvline(0, color="k", ls="--", lw=1); ax.axvline(tl["icp_seconds"] / 60, color="k", ls="--", lw=1)
    ax.axvline(-165 / 60, color="gray", ls=":", lw=1)
    ax.grid(alpha=0.3); ax.legend(fontsize=9, ncol=2, loc="upper right")
axs[0].set_title("Session 1 (2026-12-02): all used OES channels, normalised (2.5 s smoothing)\n"
                 "dashed = ICP on 11:32:01.5 / RF off 11:45:51 (PC clock); dotted = bias-only on; gold = multi-channel event 3.1-3.8 min",
                 fontsize=11)
w = D.loc[(D.index >= t_on - pd.Timedelta(seconds=200)) & (D.index <= t_on + pd.Timedelta(seconds=850))]
tw = secs(w.index, t_on) / 60
ax = axs[2]
ax.plot(tw, w["P2_Torr"] * 1e3, color="k", lw=0.8, label="PRES2 pressure (mTorr)")
ax.plot(tw, w["MFC4_sccm"] / 3, color="#d62728", lw=1.2, label="CF4 flow / 3 (sccm)")
ax.plot(tw, w["MFC1_sccm"] * 1.5, color="#1f77b4", lw=1.2, label="MFC01 'Ar' flow x 1.5 (sccm)")
ax.step(tw, w["M1_load"] - 34, color="#2ca02c", lw=1.2, where="post", label="ICP match load % - 34")
ax.step(tw, w["M1_tune"] - 28, color="#9467bd", lw=1.2, where="post", label="ICP match tune % - 28")
ax.axvspan(EVENT_S[0] / 60, EVENT_S[1] / 60, color="gold", alpha=0.35, lw=0)
ax.axvline(0, color="k", ls="--", lw=1); ax.axvline(tl["icp_seconds"] / 60, color="k", ls="--", lw=1)
ax.set_ylim(0, 12); ax.set_ylabel("process variables (scaled)", fontsize=11)
ax.set_xlabel("time since ICP on (min)", fontsize=12)
ax.legend(fontsize=8.5, ncol=3, loc="lower center"); ax.grid(alpha=0.3)
ax.set_xlim(-3.4, 14.2)
fig.tight_layout()
fig.savefig(FIG / "B01_all_channels_normalized.png", dpi=130)
plt.close(fig)
print("wrote figures B01, B04 and tables")
