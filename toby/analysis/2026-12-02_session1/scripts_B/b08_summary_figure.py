"""b08: one-page summary figure (reads tables written by b05, b05b, b06, b07)."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter
from b00_common import *

X = load_trend()
D = load_datalog()
tl = timeline(X, D)
ts = secs(X.index, tl["t_on"])
T_END = tl["icp_seconds"]
fit = pd.read_csv(TAB / "fringe_fit_summary.csv", index_col=0)["value"]
ext = pd.read_csv(TAB / "fringe_extrema_pred_vs_obs.csv")
ef = pd.read_csv(TAB / "ar_ratio_early_fit.csv").iloc[0]
ev = pd.read_csv(TAB / "event_ramp_fits.csv").set_index("series")
EV0, EV1 = EV_ON, EV_END
cols = {"Ar750": "#1f77b4", "Ar707": "#17becf", "Ar420": "#9467bd", "F703": "#ff7f0e", "F685": "#d62728",
        "H656": "#e377c2", "X439": "#8c564b", "CN387": "#2ca02c", "N337": "#7f7f7f", "X298": "#bcbd22"}

fig = plt.figure(figsize=(11, 15.5))
gs = fig.add_gridspec(4, 2, height_ratios=[1.15, 1.0, 1.15, 0.62], hspace=0.38, wspace=0.22, top=0.935, bottom=0.03)

# (1) channels
ax = fig.add_subplot(gs[0, :])
m = (ts >= -30) & (ts <= T_END + 10)
mref = (ts >= 300) & (ts <= 330)
for k in ["Ar750", "Ar420", "F685", "F703", "CN387", "N337", "X439", "X298"]:
    y = pd.Series(X[k].values).rolling(5, center=True, min_periods=1).mean().values
    ax.plot(ts[m] / 60, (y / X[k].values[mref].mean())[m], color=cols[k], lw=1.4, label=f"{WL[k]:.1f} nm")
ax.axvspan(EV0 / 60, EV1 / 60, color="gold", alpha=0.4, lw=0)
ax.axvline(0, color="k", ls="--", lw=1); ax.axvline(T_END / 60, color="k", ls="--", lw=1)
for rate_, lab in ((20.9, "20.9"), (15.0, "15"), (12.7, "12.7")):
    ax.axvline(D0_MEAN / rate_, color="0.4", ls=":", lw=1.2)
    ax.text(D0_MEAN / rate_ + 0.04, 1.62, f"clear if\n{lab} nm/min", fontsize=8, color="0.3")
ax.text(EV0 / 60 - 0.05, 1.62, "event\n3.1-3.8 min", fontsize=9, ha="right", color="#8a6d00", fontweight="bold")
ax.set_ylim(0.55, 1.75); ax.set_xlim(-0.5, T_END / 60 + 0.3)
ax.set_xlabel("time since ICP on (min)   [ICP on 11:32:01.5, RF off 11:45:51 PC clock; plasma 13.83 min]")
ax.set_ylabel("intensity / own level at 5 min"); ax.grid(alpha=0.3); ax.legend(fontsize=8.5, ncol=4, loc="lower center")
ax.set_title("1. Every channel changes character at 3.1-3.8 min; nothing comparable happens later", fontsize=11.5, loc="left")

# (2) ratios
ax = fig.add_subplot(gs[1, 0])
mm = (ts >= 30) & (ts <= T_END - 2)
for (a, b, c) in (("F703", "Ar707", "#ff7f0e"), ("F685", "Ar750", "#d62728"), ("CN387", "N337", "#2ca02c"), ("X439", "Ar420", "#8c564b")):
    q = X[a].values[mm] / X[b].values[mm]
    q = q / q[(ts[mm] >= 60) & (ts[mm] <= 90)].mean()
    e = ev.loc[f"{a}/{b}"]
    ax.plot(ts[mm] / 60, savgol_filter(q, 21, 2), color=c, lw=1.5, label=f"{WL[a]:.0f}/{WL[b]:.0f} nm: {e.change_pct:+.0f} %")
ax.axvspan(EV0 / 60, EV1 / 60, color="gold", alpha=0.4, lw=0)
ax.set_ylim(0.5, 1.75); ax.set_xlabel("time since ICP on (min)"); ax.set_ylabel("ratio / own level at 1.0-1.5 min")
ax.grid(alpha=0.3); ax.legend(fontsize=8.5, loc="center right")
ax.set_title("2. Ratios: F/Ar drops ~21 %, CN/N2 rises ~54 %", fontsize=11.5, loc="left")

# (3) zoom ratio fit
ax = fig.add_subplot(gs[1, 1])
z = (ts >= 20) & (ts <= 300)
ax.plot(ts[z], X["Ar420"].values[z] / X["Ar750"].values[z], color="0.6", lw=0.7, label="measured Ar 420.0 / Ar 750.6")
from b05b_ar_ratio_fringe_fit import model_ratio, keep   # noqa: E402  (re-runs b05b; ~1-2 min)
tt = np.arange(20, 300, 0.5)
ax.plot(tt, np.exp(model_ratio(keep[0].x, tt)), color="#d62728", lw=2, label="thin-film fit to 40-185 s only")
ax.axvspan(EV0, EV1, color="gold", alpha=0.4, lw=0)
ax.axvline(ef.t_clear_s, color="#d62728", ls="--", lw=1.2)
ax.set_xlabel("time since ICP on (s)"); ax.set_ylabel("ratio"); ax.set_ylim(1.05, 1.75); ax.grid(alpha=0.3); ax.legend(fontsize=8.5)
ax.set_title("3. Same-gas blue/red ratio is consistent with thin-film\n   optics (fit shown assumes linear drift; not robust)",
             fontsize=11, loc="left")

# (4) d vs t
ax = fig.add_subplot(gs[2, 0])
used = ext[ext.used_in_fit]
oth = ext[(~ext.used_in_fit) & (ext.type == "min") & ext.t_obs_nearest_s.notna() & (ext.obs_minus_pred_s.abs() < 40)]
for _, r in used.iterrows():
    ax.plot(r.t_obs_nearest_s, r.d_nm, "o", color=cols[r.key], ms=10)
    if r.key == "Ar420":
        ax.text(r.t_obs_nearest_s - 5, r.d_nm - 9, f"{r.wavelength_nm:.0f}", fontsize=8.5, ha="right")
    else:
        ax.text(r.t_obs_nearest_s + 4, r.d_nm + 2, f"{r.wavelength_nm:.0f}", fontsize=8.5)
for _, r in oth.iterrows():
    ax.plot(r.t_obs_nearest_s, r.d_nm, "s", color=cols[r.key], ms=9, mfc="none", mew=1.8)
    ax.text(r.t_obs_nearest_s + 4, r.d_nm + 2, f"{r.wavelength_nm:.0f}", fontsize=8.5)
tt = np.linspace(0, 240, 100)
ax.plot(tt, np.clip((fit.t_c_s - tt) * fit.rate_nm_s, 0, None), color="#d62728", lw=2,
        label=f"line through 5 blue/UV minima: {fit.rate_nm_min:.0f} nm/min")
ax.errorbar(0, D0_MEAN, yerr=3.5, fmt="D", color="k", ms=8, capsize=4, label="F20 before etch: 148.6 nm")
ax.fill_betweenx([0, 9], EV0, EV1, color="gold", alpha=0.6, label="chemistry event 188-226 s")
ax.set_xlim(-8, 240); ax.set_ylim(0, 180); ax.grid(alpha=0.3); ax.legend(fontsize=8.5, loc="upper right")
ax.set_xlabel("time since ICP on (s)"); ax.set_ylabel("oxide thickness at each interference minimum (nm)")
ax.set_title("4. Interference minima arrive in wavelength order\n   (filled = used in fit, open squares = not used)", fontsize=11, loc="left")

# (5) late window
ax = fig.add_subplot(gs[2, 1])
late = (ts >= 240) & (ts <= T_END - 3)
tn = (ts[late] - ts[late].mean()) / np.ptp(ts[late]) * 2
B = np.vstack([tn ** j for j in range(4)]).T
for k in ["Ar750", "Ar420", "CN387"]:
    v = np.log(X[k].values[late])
    r = v - B @ np.linalg.lstsq(B, v, rcond=None)[0]
    ax.plot(ts[late] / 60, 100 * pd.Series(r).rolling(11, center=True, min_periods=1).mean(), color=cols[k], lw=1.1, label=f"{WL[k]:.1f} nm")
v = np.log(X["F685"].values[late] / X["Ar750"].values[late])
r = v - B @ np.linalg.lstsq(B, v, rcond=None)[0]
ax.plot(ts[late] / 60, 100 * pd.Series(r).rolling(21, center=True, min_periods=1).mean() - 2.2, color="#d62728", lw=1.1, label="685/750 ratio (offset -2.2)")
Dw = D.loc[(D.index >= tl["t_on"]) & (D.index <= tl["t_on"] + pd.Timedelta(seconds=T_END))]
pr = np.interp(ts[late], secs(Dw.index, tl["t_on"]), Dw["P2_Torr"].values * 1e3)
ax.plot(ts[late] / 60, pd.Series(pr).rolling(21, center=True, min_periods=1).mean() - 8.0 - 4.2, color="k", lw=1.1, label="pressure - 8 mTorr (offset -4.2)")
for rate_ in (20.9, 15.0, 12.7):
    ax.axvline(D0_MEAN / rate_, color="0.4", ls=":", lw=1.2)
ax.set_ylim(-6.2, 1.8); ax.set_xlabel("time since ICP on (min)"); ax.set_ylabel("residual from smooth drift (%)")
ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="lower left", ncol=2)
ax.set_title("5. After 4 min: only ~1 % common-mode steps that\n   coincide with pressure dips and cancel in F/Ar", fontsize=11, loc="left")

# (6) text
ax = fig.add_subplot(gs[3, :]); ax.axis("off")
txt = (
    "VERDICT (one run, no independent clear time: best-supported hypothesis, NOT a validated endpoint)\n"
    f"- The OES record covers the whole plasma (log started 11:26:44). A sharp multi-channel event occurs {EV0:.0f}-{EV1:.0f} s after ICP on\n"
    "  (11:35:09-11:35:47): F lines -20 to -23 %, 387 nm (CN) +66 %, 337 nm +11 %, 439 nm +11 %; family-wise p < 0.005 against drift + noise.\n"
    f"- Before it, interference minima in five blue/UV channels arrive in wavelength order; their line extrapolates to {fit.d_at_icp_on_nm:.0f} nm at ICP on\n"
    f"  (F20: 148.6 nm) and to zero oxide at {fit.t_c_s:.0f} s. Moderate evidence (p ~ 0.02-0.04, selection made after seeing the data).\n"
    f"- If the event is the clear: etch rate {D0_MEAN/EV1*60:.0f}-{D0_MEAN/EV0*60:.0f} nm/min (148.6 nm / {EV0:.0f}-{EV1:.0f} s), about 3x the 15 nm/min assumed.\n"
    "- Nothing endpoint-like at the times expected for 12.7-20.9 nm/min; the 10.2 min step is ~1 %, common-mode, tied to a pressure dip.\n"
    "- If this reading is right the wafer saw ~10 min of over-etch on bare Si; F20 '0.0 nm' cannot tell an early clear from a late one.\n"
    "- Session 2 test: stop a fresh oxide wafer after 120 s of ICP plasma. Prediction: about 60 nm left (old rates: 107-127 nm)."
)
ax.text(0.0, 1.0, txt, fontsize=9.6, va="top", ha="left", family="DejaVu Sans", linespacing=1.45,
        bbox=dict(boxstyle="round", fc="#f7f7f7", ec="0.6"))
fig.suptitle("Session 1 (2026-12-02) OES endpoint-signal summary: S1_SiO2_10MIN_2026, CF4/'Ar' 25/5 sccm set, ICP 100 W, bias 20 W CW,\n"
             "148.6 nm thermal SiO2 on Si. Channel names in the files are stale; wavelengths shown are the real ones.", fontsize=11.5, y=0.985)
fig.savefig(FIG / "B00_one_page_summary.png", dpi=125, bbox_inches="tight")
plt.close(fig)
print("wrote", FIG / "B00_one_page_summary.png")
