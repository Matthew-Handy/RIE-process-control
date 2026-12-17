"""Agent A, step 2: figures. Reads only the tables written by A_01_build_tables.py.

Usage:
    python -P A_02_figures.py <out_dir>
out_dir = .../analysis/2026-12-02_session1   (reads tables/, writes figures/)

Conventions: 7 in wide so text stays legible on a phone; one y-axis per panel
(no twin axes); panels stacked on a shared time axis; fixed colour order
blue / orange / aqua / yellow; text in ink colours only; event markers are thin
dark vertical lines.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

out_dir = Path(sys.argv[1])
T, F = out_dir / "tables", out_dir / "figures"
F.mkdir(exist_ok=True)

W = 7.0
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
SHADE = "#8a8984"
plt.rcParams.update({
    "figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF,
    "font.size": 11, "axes.titlesize": 11.5, "axes.labelsize": 11, "axes.titleweight": "bold",
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "text.color": INK, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.8,
    "legend.frameon": False, "legend.fontsize": 10, "axes.titlelocation": "left",
    "font.family": "DejaVu Sans",
})
FS = 9.5   # annotation size

al = pd.read_csv(T / "aligned_1s.csv", parse_dates=["time_pc"]).set_index("time_pc")
tr = pd.read_csv(T / "A_oes_trend_0p5s.csv", parse_dates=["time_pc"]).set_index("time_pc")
K = json.loads((T / "A_key_numbers.json").read_text())
dq = pd.read_csv(T / "A_oes_data_quality.csv")
D = "2026-12-02 "
ts = lambda s: pd.Timestamp(D + s)
t_mech, t_turbo, t_iso_open, t_iso_close = ts(K["t_mech_on"]), ts(K["t_clamp_sust"]), ts(K["t_p1_open"]), ts(K["t_p1_close"])
t_gas, t_bias, t_icp, t_off = ts(K["t_gas_on"]), ts(K["t_bias_on"]), ts(K["t_icp_on"]), ts(K["t_rf_off"])
t_oes0, t_oes1 = ts(K["oes_trend_first"]), ts(K["oes_trend_last"])
t_p1a, t_p2a = ts(K["t_pur1"][0]), ts(K["t_pur2"][0])
art = [(ts(a), ts(b)) for a, b in K["artifact_times"]]
mk = lambda t: (t - t_icp).total_seconds() / 60   # minutes since ICP on


def vlines(axes, xs):
    for x in xs:
        for a in axes:
            a.axvline(x, color=INK, lw=0.9, alpha=0.5, zorder=1)


def toplabel(ax, x, text, ha="center", dy=4):
    ax.annotate(text, xy=(x, 1.0), xycoords=("data", "axes fraction"), xytext=(0, dy),
                textcoords="offset points", ha=ha, va="bottom", fontsize=FS, color=INK2)


def note(ax, xy, text, off, arrow=True, **kw):
    ax.annotate(text, xy=xy, xytext=off, textcoords="offset points", fontsize=FS, color=INK,
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8) if arrow else None, **kw)


def save(fig, name):
    fig.savefig(F / name, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


# =============================================================================
# Fig 1: session overview (09:25 onward; 00:00-09:25 is flat and omitted)
# =============================================================================
s = al.loc[ts("09:25:00"):]
fig, ax = plt.subplots(5, 1, figsize=(W, 13), sharex=True,
                       gridspec_kw=dict(height_ratios=[2.3, 1.3, 1.1, 1.5, 1.2], hspace=0.17))
a = ax[0]
a.semilogy(s.index, s.pres2_torr, color=BLUE, label="PRES2 (process gauge)")
a.semilogy(s.index, s.pres1_torr, color=ORANGE, label="PRES1 (vacuum gauge,\nisolation valve open)")
a.axhline(5e-4, color=SHADE, lw=0.9)
a.axhline(1e-2, color=SHADE, lw=0.9)
a.text(ts("09:27:00"), 1.25e-2, "10 mTorr setpoint", fontsize=FS, color=INK2)
a.text(ts("09:27:00"), 2.7e-4, "0.5 mTorr = PRES2 floor", fontsize=FS, color=INK2)
a.set_ylim(5e-5, 20)
a.set_ylabel("Pressure (Torr)")
a.legend(loc="upper right", bbox_to_anchor=(0.93, 0.9), fontsize=9.5)
a = ax[1]
a.plot(s.index, s.mfc04_cf4_sccm, color=BLUE, label="MFC04 (CF4)")
a.plot(s.index, s.mfc01_ar_sccm, color=ORANGE, label="MFC01 ('Ar')")
a.plot(s.index, s.mfc02_sccm, color=AQUA, label="MFC02 (N2)")
a.set_ylabel("Flow (sccm)")
a.legend(loc="upper left", fontsize=9.5)
a = ax[2]
a.plot(s.index, s.rf1_icp_fwd_w, color=BLUE, label="ICP forward")
a.plot(s.index, s.rf2_bias_fwd_w, color=ORANGE, label="Bias forward")
a.set_ylabel("RF power (W)")
a.set_ylim(-5, 115)
a.legend(loc="upper left", fontsize=9.5)
a = ax[3]
a.semilogy(s.index, s.oes_750p6.clip(lower=10), color=BLUE)
a.set_ylabel("OES 750.6 nm (counts)")
a.set_ylim(10, 1e5)
a.text(ts("09:27:00"), 4e4, "DATALOG OES column, fresh samples\nonly (dark level drawn at 10)", fontsize=FS, color=INK2, va="top")
a = ax[4]
a.plot(s.index, s.water_temp_c, color=BLUE)
a.set_ylabel("Water (°C)")
a.text(ts("09:44:00"), 21.5, "flow 0 -> 2.5 L/min at 09:35:58,\nthen 2.4-2.6 L/min", fontsize=FS, color=INK2, va="center")
a.xaxis.set_major_locator(mdates.MinuteLocator(byminute=[0, 30]))
a.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
a.set_xlabel("PC clock, 2026-12-02")
a.set_xlim(ts("09:25:00"), ts("12:08:00"))
marks = [(ts(K["t_water_on"]), "chiller on 09:35:58"), (ts(K["t_vent"]), "vent valve pulse 10:12:44"),
         (t_mech, "MECH1 on 10:16:24"), (t_turbo, "GV1 open / turbo start 10:48:23\n     (inferred)"),
         (t_iso_open, "gauge isolation opened 10:51:22"), (t_iso_close, "gauge isolation closed 11:18:30"),
         (t_gas, "gas on 11:28:57, bias on 11:29:16"), (t_icp, "ICP on 11:32:02"), (t_off, "RF off 11:45:51"),
         (t_p1a, "Ar purge 11:52:58-11:56:10"), (t_p2a, "CF4-line purge 11:57:15-12:00:03")]
vlines(ax, [m[0] for m in marks])
stag = [0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 2]
for k, (x, lab) in enumerate(marks):
    ax[0].annotate(str(k + 1), xy=(x, 1.0), xycoords=("data", "axes fraction"), xytext=(0, 6 + 17 * stag[k]),
                   textcoords="offset points", ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold",
                   bbox=dict(boxstyle="circle,pad=0.2", fc=SURF, ec=INK2, lw=0.8))
key = ["%d   %s" % (k + 1, lab) for k, (_, lab) in enumerate(marks)]
fig.text(0.125, 0.058, "\n".join(key[:6]), fontsize=FS, color=INK, va="top", ha="left", linespacing=1.45)
fig.text(0.56, 0.058, "\n".join(key[6:]), fontsize=FS, color=INK, va="top", ha="left", linespacing=1.45)
fig.suptitle("Session 1: one pump-down, one 13 min 50 s etch", x=0.125, y=0.955, ha="left", fontsize=12.5, fontweight="bold")
save(fig, "A_fig1_day_overview.png")

# =============================================================================
# Fig 2: pump-down curve
# =============================================================================
p = al.loc[t_mech - pd.Timedelta(minutes=1): t_gas + pd.Timedelta(seconds=20)]
tm = (p.index - t_mech).total_seconds() / 60
m = lambda t: (t - t_mech).total_seconds() / 60
fig, a = plt.subplots(figsize=(W, 6.6))
a.semilogy(tm, p.pres2_torr, color=BLUE, label="PRES2 process gauge (rated 5e-3 to 10 Torr)")
a.semilogy(tm, p.pres1_torr, color=ORANGE, label="PRES1 vacuum gauge (Pirani)")
for yv, lab in [(5e-3, "5e-3: PRES2 rated minimum"), (5e-4, "5e-4: SOP turbo start = PRES2 floor"), (3e-4, "3e-4: SOP base pressure")]:
    a.axhline(yv, color=SHADE, lw=0.9)
    a.text(73.5, yv * 1.1 if yv != 3e-4 else yv * 0.62, lab, fontsize=9, color=INK2, ha="right")
pts = [(0.55, 1.0, "1 Torr\n0.6 min", (12, 6)),
       (3.25, 1e-2, "10 mTorr\n3.3 min", (10, 12)),
       (27.77, 1e-3, "1 mTorr\n27.8 min", (-52, 34)),
       (m(t_turbo), 5e-4, "floor, 32.0 min\n(GV1 open / turbo\nstart, inferred)", (-112, -62)),
       (m(ts("10:58:51")), 3e-4, "3e-4 Torr\n42.5 min", (-34, -58)),
       (m(t_iso_close), K["base_pressure_torr"], "gauge isolated,\n9.7e-5 Torr, 62.1 min", (-78, -46))]
for x, y, lab, off in pts:
    a.plot([x], [y], "o", ms=8, color=INK, mec=SURF, mew=2, zorder=5)
    note(a, (x, y), lab, off)
note(a, (m(t_iso_open) + 0.15, 2.0e-2), "gauge isolation opened,\n35.0 min: PRES1 starts\nat 26 mTorr", (16, 14))
note(a, (m(t_gas), 6e-3), "gas on\n72.6 min", (-44, 34))
a.set_xlim(-1, 74)
a.set_ylim(1.5e-5, 20)
a.set_xlabel("Minutes since MECH1 start (10:16:23.7)")
a.set_ylabel("Pressure (Torr)")
a.legend(loc="upper right", fontsize=9.5)
a.set_title("Pump-down: 32 min roughing, 30 min turbo, 9.7e-5 Torr", pad=10)
save(fig, "A_fig2_pumpdown.png")

# =============================================================================
# Fig 3: plasma-period panel stack
# =============================================================================
e = al.loc[ts("11:28:30"):ts("11:46:30")]
x = e.t_since_icp_on_s / 60
fig, ax = plt.subplots(7, 1, figsize=(W, 16), sharex=True,
                       gridspec_kw=dict(hspace=0.27, height_ratios=[1.25, 1.25, 1.7, 1.1, 1.6, 1.1, 1.1]))
a = ax[0]
a.plot(x, e.mfc04_cf4_sccm, color=BLUE)
a.axhline(25, color=INK, lw=1.0)
a.text(6.0, 24.85, "setpoint 25", fontsize=FS, color=INK2, va="top", ha="left")
a.set_ylim(22, 32)
a.set_ylabel("MFC04 CF4 (sccm)")
note(a, (13.8, 30.5), "30.5", (-30, 4), arrow=False)
a.set_title("Flows: PID added ~21 %, still ramping at RF off", pad=36)
a = ax[1]
a.plot(x, e.mfc01_ar_sccm, color=ORANGE)
a.axhline(5, color=INK, lw=1.0)
a.text(6.0, 5.04, "setpoint 5", fontsize=FS, color=INK2, va="bottom", ha="left")
a.set_ylim(4.4, 7.0)
a.set_ylabel("MFC01 'Ar' (sccm)")
note(a, (13.8, 6.67), "6.67", (-32, 4), arrow=False)
note(a, (-1.6, 5.57), "5.57 before the PID starts", (0, 16), arrow=False)
a = ax[2]
a.plot(x, e.pres2_torr * 1e3, color=BLUE, lw=1.0, alpha=0.55, label="PRES2, 1 s")
a.plot(x, (e.pres2_torr * 1e3).rolling(31, center=True).median(), color=BLUE, lw=2.2, label="31 s median")
a.axhline(10, color=INK, lw=1.0)
a.text(6.0, 10.08, "setpoint 10 mTorr", fontsize=FS, color=INK2, va="bottom", ha="left")
a.set_ylim(0, 11.6)
a.set_ylabel("Pressure (mTorr)")
a.legend(loc="lower center", ncol=2, fontsize=9.5)
a.set_title("Pressure: 8.1 at hand-off, never reached 10 mTorr")
a = ax[3]
a.plot(x, e.rf1_icp_fwd_w, color=BLUE, label="ICP forward")
a.plot(x, e.rf2_bias_fwd_w, color=ORANGE, label="bias forward")
a.plot(x, e.rf1_icp_ref_w + e.rf2_bias_ref_w, color=AQUA, label="reflected (both)")
a.set_ylim(-5, 118)
a.set_ylabel("RF power (W)")
a.legend(loc="center", ncol=1, fontsize=9.5, bbox_to_anchor=(0.55, 0.55))
a.set_title("RF: 100 W / 20 W forward, reflected < 1 W")
a = ax[4]
for col, c, lab, lw in [("match1_icp_load_pct", BLUE, "ICP load", 1.8), ("match1_icp_tune_pct", ORANGE, "ICP tune", 1.8),
                        ("match2_bias_load_pct", AQUA, "bias load", 4.0), ("match2_bias_tune_pct", YELLOW, "bias tune", 1.6)]:
    a.step(x, e[col], where="post", color=c, label=lab, lw=lw)
note(a, (14.5, 43), "43", (5, -4), arrow=False)
note(a, (14.5, 38), "38", (5, -4), arrow=False)
note(a, (14.5, 33), "33 (both)", (5, -4), arrow=False)
a.set_ylim(30.5, 51)
a.set_ylabel("Capacitor (%)")
a.legend(loc="upper center", ncol=4, fontsize=9, columnspacing=1.0, handlelength=1.6)
a.set_title("Match: ICP 44/37 -> 43/38 % by +3 min, then still")
a = ax[5]
a.plot(x, e.water_temp_c, color=BLUE)
a.set_ylabel("Water temp (°C)")
a.set_ylim(18.8, 19.25)
a.set_title("Water: +0.24 °C over the run; flow 2.51 ± 0.03 L/min")
a = ax[6]
a.plot(x, e.water_flow_lpm, color=BLUE, lw=1.2)
a.axhline(2.0, color=INK, lw=1.0)
a.text(6.0, 2.02, "minimum allowed 2.0", fontsize=FS, color=INK2, va="bottom", ha="left")
a.set_ylim(1.9, 2.7)
a.set_ylabel("Water flow (L/min)")
a.set_xlabel("Minutes since ICP on (11:32:01.7)")
a.set_xlim(-3.6, 17.8)
a.xaxis.set_major_locator(plt.MultipleLocator(2))
vlines(ax, [mk(t_gas), mk(t_bias), 0, mk(t_off)])
toplabel(ax[0], mk(t_bias) + 0.3, "gas, bias on\n11:28:57 / 11:29:16", ha="right")
toplabel(ax[0], 0.15, "ICP on\n11:32:02", ha="left")
toplabel(ax[0], mk(t_off), "RF off\n11:45:51")
save(fig, "A_fig3_plasma_stack.png")

# =============================================================================
# Fig 4: PID / pressure detail
# =============================================================================
i = al.loc[t_icp + pd.Timedelta(seconds=2): t_off - pd.Timedelta(seconds=2)]
xi = (i.t_since_icp_on_s / 60).values
err = (10 - i.pres2_torr * 1e3).values
dt = np.r_[1.0, np.diff(i.t_since_icp_on_s.values)]
ie = np.cumsum(err * dt) / 60
fig, ax = plt.subplots(5, 1, figsize=(W, 14.5), sharex=True,
                       gridspec_kw=dict(hspace=0.28, height_ratios=[1.7, 1.0, 1.3, 1.4, 1.4]))
for s0, s1 in art:
    for aa in ax[:2]:
        aa.axvspan(mk(s0), mk(s1 + pd.Timedelta(seconds=1)), color=YELLOW, alpha=0.28, lw=0)
a = ax[0]
a.plot(xi, i.pres2_torr * 1e3, color=BLUE, lw=1.0, alpha=0.6, label="PRES2, 1 s")
a.plot(xi, (i.pres2_torr * 1e3).rolling(31, center=True).median(), color=BLUE, lw=2.2, label="31 s median")
a.axhline(10, color=INK, lw=1.0)
a.text(13.75, 10.04, "setpoint 10 mTorr", fontsize=FS, color=INK2, va="bottom", ha="right")
a.set_ylim(6.3, 10.6)
a.set_ylabel("Pressure (mTorr)")
a.legend(loc="lower left", ncol=2, fontsize=9.5)
a.set_title("PRES2 vs setpoint (yellow: read-out offset episodes)")
a = ax[1]
a.plot(xi, i.pres1_raw_torr * 1e11, color=ORANGE, lw=1.4)
a.set_ylabel("PRES1 channel\n(1e-11 'Torr')")
a.set_ylim(5.935, 5.9495)
a.set_title("Isolated PRES1 channel: same dips, so electrical")
a = ax[2]
a.plot(xi, ie, color=BLUE)
a.set_ylabel("∫(10 − P) dt (mTorr·min)")
note(a, (xi[-1], ie[-1]), f"{ie[-1]:.1f}", (-14, -15), arrow=False)
a.text(3.15, 17.5, "vertical lines: ICP match\nsteps (+2.4, +3.0 min)", fontsize=FS, color=INK2, va="center")
a.set_title("Integrated error keeps growing: loop never closes")
a = ax[3]
A = np.c_[np.ones(len(ie)), ie]
c4 = np.linalg.lstsq(A, i.mfc04_cf4_sccm.values, rcond=None)[0]
a.plot(xi, i.mfc04_cf4_sccm, color=BLUE, lw=3.2, alpha=0.45, label="MFC04 measured")
a.plot(xi, A @ c4, color=INK, lw=1.1, label=f"model: {c4[0]:.2f} + {c4[1]:.3f} × ∫error")
a.set_ylabel("MFC04 CF4 (sccm)")
a.legend(loc="upper left", fontsize=9.5)
a.set_title("CF4 flow tracks the integral of the error (R² 0.996)")
a = ax[4]
q = i.total_flow_sccm * (760 / 60000) / i.pres2_torr
a.plot(xi, q, color=BLUE, lw=1.0, alpha=0.5, label="1 s")
a.plot(xi, q.rolling(31, center=True).median(), color=BLUE, lw=2.2, label="31 s median")
a.set_ylabel("Flow ÷ pressure (L/s)")
a.set_ylim(38, 70)
a.legend(loc="upper left", ncol=2, fontsize=9.5)
a.set_title("Flow ÷ pressure: 45 -> 59 L/s between +6.5 and +10 min")
a.set_xlabel("Minutes since ICP on (11:32:01.7)")
a.set_xlim(0, 13.9)
a.xaxis.set_major_locator(plt.MultipleLocator(2))
vlines(ax, [mk(ts("11:34:28.7")), mk(ts("11:34:59.7"))])
save(fig, "A_fig4_pid_pressure.png")

# =============================================================================
# Fig 5: GV1 hand-off zoom (gas on to ICP + 1 min)
# =============================================================================
z = al.loc[ts("11:28:45"):ts("11:33:05")]
zt = tr.loc[ts("11:28:45"):ts("11:33:05")]
xz = z.t_since_icp_on_s
fig, ax = plt.subplots(4, 1, figsize=(W, 12), sharex=True,
                       gridspec_kw=dict(hspace=0.26, height_ratios=[1.8, 1.2, 1.0, 1.5]))
a = ax[0]
a.plot(xz, z.pres2_torr * 1e3, color=BLUE)
a.axhline(10, color=INK, lw=1.0)
a.text(-100, 10.08, "step 8 waits for 10 mTorr", fontsize=FS, color=INK2, va="bottom", ha="center")
a.set_ylim(0, 11.6)
a.set_ylabel("PRES2 (mTorr)")
note(a, (-178, 6.64), "6.6 mTorr, CF4 only:\nGV1 already throttled", (10, 26))
note(a, (-70, 1.05), "1.0 mTorr:\nGV1 fully open", (-30, 34))
note(a, (-1, 8.12), "8.1 mTorr when\nthe recipe\nmoved on", (-88, -30))
a.set_title("Pressure at constant flow traces GV1 (inferred)", pad=22)
a = ax[1]
a.plot(xz, z.mfc04_cf4_sccm, color=BLUE, label="MFC04 (CF4)")
a.plot(xz, z.mfc01_ar_sccm, color=ORANGE, label="MFC01 ('Ar')")
a.set_ylabel("Flow (sccm)")
a.legend(loc="center right", fontsize=9.5)
note(a, (-176, 0.3), "MFC01 reads 0\nfor 18 s", (26, 22), ha="center")
a.set_title("Flows: steady 25.1 / 5.57 sccm throughout")
a = ax[2]
a.plot(xz, z.rf1_icp_fwd_w, color=BLUE, label="ICP forward")
a.plot(xz, z.rf2_bias_fwd_w, color=ORANGE, label="bias forward")
a.set_ylabel("RF power (W)")
a.set_ylim(-5, 118)
a.legend(loc="center left", bbox_to_anchor=(0.25, 0.6), fontsize=9.5)
a.set_title("RF: bias alone for 166 s before the ICP")
a = ax[3]
a.semilogy(zt.t_since_icp_on_s, zt.oes_750p6.clip(lower=10), color=BLUE)
a.set_ylabel("OES 750.6 nm (counts)")
a.set_ylim(10, 6e4)
note(a, (-150, 2800), "bias-only glow: 3,000,\nfalling to 250 counts", (24, 16))
note(a, (8, 17300), "ICP:\n17,000", (8, -30), arrow=False)
a.set_title("OES: light from the first second of bias")
a.set_xlabel("Seconds since ICP on (11:32:01.7)")
a.set_xlim(-197, 63)
vlines(ax, [(t_gas - t_icp).total_seconds(), (t_bias - t_icp).total_seconds(), 0])
toplabel(ax[0], (t_gas - t_icp).total_seconds() + 2, "gas on", ha="right")
toplabel(ax[0], (t_bias - t_icp).total_seconds(), " bias on", ha="left")
toplabel(ax[0], 0, "ICP on")
save(fig, "A_fig5_gv1_handoff.png")

# =============================================================================
# Fig 6: data quality
# =============================================================================
fig = plt.figure(figsize=(W, 14.5))
gs = fig.add_gridspec(4, 1, height_ratios=[1.8, 1.0, 1.6, 1.4], hspace=0.45)
a = fig.add_subplot(gs[0])
rows = [("ICP on, 830 s", t_icp, t_off, ORANGE), ("Bias on, 995 s", t_bias, t_off, ORANGE),
        ("Gas valves open", t_gas, ts(K["t_gas_off"]), ORANGE),
        ("DATALOG OES columns (fresh), 1.0 s rows", t_oes0, t_oes1, BLUE),
        ("OES disk log CSV, 1.5 s rows", t_oes0, t_oes1, BLUE),
        ("OES Trend export, 0.5 s samples", t_oes0, t_oes1, BLUE)]
for k, (lab, s0, s1, c) in enumerate(rows):
    a.barh(k, (s1 - s0).total_seconds() / 60, left=mk(s0), height=0.32, color=c)
    a.text(mk(s0), k + 0.23, lab, va="bottom", ha="left", fontsize=FS, color=INK)
a.set_yticks([])
a.set_xlim(-6.2, 17)
a.set_ylim(-0.5, 6.0)
a.grid(axis="y", visible=False)
vlines([a], [0, mk(t_off)])
a.set_xlabel("Minutes since ICP on (11:32:01.7)")
a.set_title("Coverage: all three OES records span the plasma\n(11:26:44.5 to 11:48:07.5)")

a = fig.add_subplot(gs[1])
dtr = pd.Series(tr.index).diff().dt.total_seconds()
seg = al.loc[t_oes0:t_oes1]
dal = pd.Series(seg.index).diff().dt.total_seconds()
csv_s = (tr.index[::3] - t_icp).total_seconds()
a.plot(csv_s[1:] / 60, np.diff(csv_s), color=ORANGE, lw=1.8, label="OES CSV (1.5 s)")
a.plot((seg.index - t_icp).total_seconds() / 60, dal, color=AQUA, lw=1.4, label="DATALOG (1.0 s)")
a.plot((tr.index - t_icp).total_seconds() / 60, dtr, color=BLUE, lw=1.8, label="Trend (0.5 s)")
a.set_ylim(0, 2.4)
a.set_xlim(-6.2, 17)
a.set_ylabel("Row spacing (s)")
a.set_xlabel("Minutes since ICP on")
a.legend(loc="upper center", ncol=3, fontsize=9, columnspacing=1.0, handlelength=1.6)
a.set_title("Sampling: no gaps or slow-down in any file")

used = dq[dq.used].sort_values("icp_max", ascending=True)
a = fig.add_subplot(gs[2])
yy = np.arange(len(used))
a.barh(yy, used.icp_max, height=0.55, color=BLUE)
for k, (_, r) in enumerate(used.iterrows()):
    a.text(r.icp_max + 900, k, f"{r.icp_max:,.0f} ({r.icp_max_pct_of_65535:.0f} %)", va="center", fontsize=FS, color=INK)
a.set_yticks(yy)
a.set_yticklabels([f"{r.wavelength_nm:.1f} nm" for _, r in used.iterrows()], fontsize=10, color=INK)
a.axvline(65535, color=INK, lw=1.2)
a.text(64500, 1.0, "saturation\n65,535", ha="right", va="center", fontsize=FS, color=INK2)
a.set_xlim(0, 70000)
a.set_ylim(-0.6, len(used) - 0.4)
a.grid(axis="y", visible=False)
a.set_xlabel("Highest 0.5 s sample with ICP on (counts, 7 px average)")
a.xaxis.set_major_locator(plt.MultipleLocator(20000))
a.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
a.set_title("Headroom: peak is 60 % of saturation (ignition spike)")

a = fig.add_subplot(gs[3])
allc = dq.drop_duplicates("wavelength_nm").sort_values("wavelength_nm")
xx = np.arange(len(allc))
a.errorbar(xx, allc.dark_mean, yerr=allc.dark_sd, fmt="o", ms=8, color=BLUE, mec=SURF, mew=2, ecolor=BLUE, elinewidth=2, capsize=0)
a.axhline(0, color=INK, lw=1.0)
a.set_xticks(xx)
a.set_xticklabels([f"{w:.0f}" for w in allc.wavelength_nm], fontsize=10)
a.set_ylabel("Dark level (counts)")
a.set_xlabel("Channel wavelength (nm); 180 = the two unused channels")
a.set_ylim(-25, 80)
a.grid(axis="x", visible=False)
a.set_title("Dark level before gas: mean ± 1 sd per 0.5 s sample")
save(fig, "A_fig6_data_quality.png")
