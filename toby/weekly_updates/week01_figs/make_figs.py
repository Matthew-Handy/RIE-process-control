# Figures for Week 1 deck, RHIT palette. Inputs: Session 1 tables (read only).
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(HERE, "..", "..", "analysis", "2026-12-02_session1", "tables")
R, K, G, B, L = "#B50938", "#171717", "#666666", "#315578", "#D8D8D8"
plt.rcParams.update({"font.family": "Arial", "font.size": 15, "axes.edgecolor": G, "axes.labelcolor": K,
                     "xtick.color": K, "ytick.color": K, "axes.spines.top": False, "axes.spines.right": False})
tr = pd.read_csv(os.path.join(T, "A_oes_trend_0p5s.csv"))
t = tr["t_since_icp_on_s"].values
def tmean(x, n=10): return pd.Series(x).rolling(n, min_periods=n).mean().values   # 5 s causal mean
def norm(x):
    m = (t >= 158) & (t <= 188); return x / np.nanmean(x[m])
c = {k: tr[k].astype(float).values for k in tr.columns if k.startswith("oes_")}
sumF = tmean(c["oes_703p4"] + c["oes_685p3"]) / tmean(c["oes_706p9"] + c["oes_750p6"])
fa = tmean(c["oes_703p4"]) / tmean(c["oes_706p9"])
cn = tmean(c["oes_387p2"]) / tmean(c["oes_336p9"])
EV0, EV1 = 188, 226

# ---- F1: the event
fig, ax = plt.subplots(figsize=(9.2, 4.9), dpi=200)
ax.axvspan(EV0, EV1, color=R, alpha=0.13, lw=0)
m = (t >= 20) & (t <= 420)
ax.plot(t[m], norm(fa)[m], color=R, lw=2.4); ax.plot(t[m], norm(cn)[m], color=B, lw=2.4)
ax.axhline(1, color=L, lw=1, zorder=0)
ax.text(425, norm(fa)[m][-1], "F / Ar  -23 %\n(703.4 / 706.9)", color=R, va="center", fontsize=14, fontweight="bold")
ax.text(425, norm(cn)[m][-1], "CN+N2 / N2  +54 %\n(387.2 / 336.9)", color=B, va="center", fontsize=14, fontweight="bold")
ax.annotate("event\n188-226 s", xy=(207, 1.55), ha="center", fontsize=14, color=K, fontweight="bold")
ax.set_xlabel("seconds after ICP on (tool PC clock 11:32:01.7)"); ax.set_ylabel("ratio, normalised to 158-188 s")
ax.set_xlim(20, 420); ax.set_ylim(0.55, 1.75)
fig.subplots_adjust(right=0.76, left=0.1, bottom=0.14, top=0.97); fig.savefig(os.path.join(HERE, "F1_event.png")); plt.close(fig)

# ---- F2: run conditions (bias-only phase + PID drift)
al = pd.read_csv(os.path.join(T, "aligned_1s.csv"))
a = al[(al.t_since_icp_on_s >= -200) & (al.t_since_icp_on_s <= 850)]
ta = a.t_since_icp_on_s.values
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.6, 5.0), dpi=200, sharex=True, gridspec_kw={"height_ratios": [1, 1]})
for ax in (ax1, ax2):
    ax.axvspan(-166, 0, color=L, alpha=0.7, lw=0); ax.axvline(0, color=K, lw=1); ax.axvline(829, color=K, lw=1)
ax1.plot(ta, a.pres2_torr.values * 1000, color=B, lw=2); ax1.axhline(10, color=R, ls="--", lw=1.5)
ax1.text(845, 10, "setpoint\n10 mTorr", color=R, va="center", fontsize=12)
ax1.set_ylabel("pressure (mTorr)"); ax1.set_ylim(0, 14)
ax1.text(-83, 13.6, "bias only\n166 s", ha="center", va="top", fontsize=12, color=K, fontweight="bold")
ax2.plot(ta, a.mfc04_cf4_sccm.values, color=R, lw=2); ax2.plot(ta, a.mfc01_ar_sccm.values, color=G, lw=2)
ax2.text(845, a.mfc04_cf4_sccm.values[-60], "CF4", color=R, fontsize=12, va="center", fontweight="bold")
ax2.text(845, a.mfc01_ar_sccm.values[-60], "Ar", color=G, fontsize=12, va="center", fontweight="bold")
ax2.set_ylabel("flow (sccm)"); ax2.set_xlabel("seconds after ICP on"); ax2.set_ylim(0, 33)
ax2.text(4, 3, "ICP on", fontsize=11); ax2.text(790, 3, "RF off", fontsize=11, ha="right")
fig.subplots_adjust(right=0.86, left=0.12, bottom=0.13, top=0.97, hspace=0.12); fig.savefig(os.path.join(HERE, "F2_conditions.png")); plt.close(fig)
print("flow start/end", a.mfc04_cf4_sccm.values[(ta > 5) & (ta < 15)].mean(), a.mfc04_cf4_sccm.values[(ta > 800) & (ta < 825)].mean(),
      a.mfc01_ar_sccm.values[(ta > 5) & (ta < 15)].mean(), a.mfc01_ar_sccm.values[(ta > 800) & (ta < 825)].mean(),
      "pres mean", a.pres2_torr.values[(ta > 0) & (ta < 829)].mean() * 1000)

# ---- F3: channel map strip
ch = [(297.7, "N2", "297.7"), (336.9, "N2", "336.9"), (387.2, "CN+N2", "387.2"), (420.0, "Ar", "420.0"),
      (439.4, "none", "439.4"), (656.5, "H", "656.5"), (685.3, "F", "685.3"), (703.4, "F", "703.4"),
      (706.9, "Ar", "706.9"), (750.6, "Ar", "750.6")]
col = {"Ar": B, "F": R, "N2": G, "CN+N2": G, "H": "#9A6A00", "none": "#BBBBBB"}
name = {"Ar": "Ar I", "F": "F I", "N2": "N2 band", "CN+N2": "CN + N2 band", "H": "H-alpha", "none": "no line"}
fig, ax = plt.subplots(figsize=(11.0, 3.6), dpi=200)
ax.hlines(0, 280, 770, color=K, lw=1.5)
lev = {297.7: 1.0, 336.9: 1.9, 387.2: 1.0, 420.0: 1.9, 439.4: 1.0, 656.5: 1.0, 685.3: 1.0, 703.4: 1.9, 706.9: 2.8, 750.6: 1.0}
for w, k, lab in ch:
    ax.vlines(w, 0, lev[w] - 0.2, color=col[k], lw=2.2); ax.plot(w, 0, "o", color=col[k], ms=9, zorder=3)
    ha = "right" if w == 703.4 else ("left" if w == 706.9 else "center")
    dx = -1.5 if w == 703.4 else (1.5 if w == 706.9 else 0)
    ax.text(w + dx, lev[w] - 0.12, f"{lab}\n{name[k]}", ha=ha, va="bottom", fontsize=12.5, color=col[k], fontweight="bold")
ax.set_ylim(-0.5, 3.9); ax.set_xlim(280, 780); ax.set_yticks([]); ax.spines["left"].set_visible(False)
ax.set_xlabel("stored channel wavelength (nm)")
fig.subplots_adjust(left=0.02, right=0.98, bottom=0.2, top=0.98); fig.savefig(os.path.join(HERE, "F3_channels.png")); plt.close(fig)

# ---- F4: three candidates, event close-up
fig, axs = plt.subplots(1, 3, figsize=(11.2, 3.6), dpi=200, sharex=True)
specs = [("(703.4+685.3)/(706.9+750.6)", sumF, R, 195.3, "trend rule fires 195 s", None),
         ("703.4/706.9", fa, R, 196.3, "trend rule fires 196 s", None),
         ("387.2/336.9", cn, B, 213.8, "fixed level fires 214 s", 1.24)]
for ax, (lab, y, colr, fire, ftxt, thr) in zip(axs, specs):
    mm = (t >= 100) & (t <= 330); yn = norm(y)
    ax.axvspan(EV0, EV1, color=colr, alpha=0.12, lw=0); ax.plot(t[mm], yn[mm], color=colr, lw=2.4)
    ax.axvline(fire, color=K, lw=1.2, ls="--")
    if thr: ax.axhline(thr, color=G, lw=1.2, ls=":")
    ax.set_title(lab, fontsize=13.5, color=K, fontweight="bold")
    ax.text(0.97, 0.93 if thr is None else 0.07, ftxt, transform=ax.transAxes, ha="right", va="top" if thr is None else "bottom", fontsize=11.5, color=K)
    ax.set_xlabel("s after ICP on", fontsize=13)
axs[0].set_ylabel("normalised", fontsize=13)
fig.subplots_adjust(left=0.06, right=0.99, bottom=0.2, top=0.88, wspace=0.28); fig.savefig(os.path.join(HERE, "F4_candidates.png")); plt.close(fig)
print("done")
