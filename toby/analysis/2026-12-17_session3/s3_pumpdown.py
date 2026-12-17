"""Pump-down comparison 2026-12-02 vs 2026-12-16/17 from the PLASMICON DATALOGs. Output -> s3_pumpdown_log.txt + fig5.
PRES2 = 'Process Pressure' (reads 9.999 Torr when vented, clamps at 5.0e-4 Torr). PRES1 = 'Vacuum Pressure' (only live while Gauge Isolation is open; ~6e-11 otherwise)."""
from s3load import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
A = datalog(S1 / "DATALOG_2026-12-02.csv"); B = datalog(D3 / "DATALOG_2026-12-16.csv"); C = datalog(D3 / "DATALOG_2026-12-17.csv")
P1, P2 = "PRES1 Pressure [Torr]", "PRES2 Pressure [Torr]"
def pump_start(d):
    s = d["Pump Contactor"].astype(int); ch = s[s.diff() == 1]; return ch.index[0]
def first_below(s, thr, hold=10):
    b = (s < thr).rolling(hold).sum() == hold
    return b.idxmax() - pd.Timedelta(seconds=hold - 1) if b.any() else None
def gv_open(d, t0):
    """Roughing -> turbo changeover seen as PRES2 collapsing to its 5e-4 clamp within a few seconds."""
    p = d[P2][t0:]; drop = p[(p <= 5.01e-4) & (p.shift(8) > 9e-4)]
    return drop.index[0] if len(drop) else None
rows = []
for nm, d in [("2026-12-02", A), ("2026-12-16", B)]:
    t0 = pump_start(d); tg = gv_open(d, t0)
    print(f"== {nm}: pump contactor on {t0.time()}; PRES2 collapse to clamp (turbo/GV1 changeover) {tg.time()} = +{(tg - t0).total_seconds() / 60:.1f} min; PRES2 just before: {d[P2][tg - pd.Timedelta('90s'):tg - pd.Timedelta('30s')].mean():.2e} Torr")
    rough = d[P2][t0:tg - pd.Timedelta("20s")]
    for thr in [1, 1e-1, 2e-2, 1e-2, 5e-3, 3e-3, 2.5e-3, 2e-3, 1.5e-3, 1e-3]:
        t = first_below(rough, thr); rows.append(dict(day=nm, level_Torr=thr, gauge="PRES2 on MECH1 only", minutes=None if t is None else round((t - t0).total_seconds() / 60, 1)))
    on = d[P1][d[P1] > 1e-7]
    if len(on):
        seg = (on.index.to_series().diff().dt.total_seconds() > 5).cumsum()
        for k, g in on.groupby(seg.values):
            if len(g) < 20: continue
            print(f"   PRES1 live {g.index[0].time()} -> {g.index[-1].time()} (+{(g.index[0] - t0).total_seconds() / 60:.1f} to +{(g.index[-1] - t0).total_seconds() / 60:.1f} min); last 10 s mean {g.iloc[-10:].mean():.2e} Torr")
            for thr in [1e-3, 5e-4, 3e-4, 2e-4, 1e-4]:
                t = first_below(g, thr, 5); rows.append(dict(day=nm, level_Torr=thr, gauge="PRES1 (turbo)", minutes=None if t is None else round((t - t0).total_seconds() / 60, 1)))
            both = pd.DataFrame({"P1": g, "P2": d[P2].reindex(g.index)})
            print("   both gauges live, 1-min means:"); print(both.resample("1min").mean().map(lambda v: f"{v:.2e}").to_string())
T = pd.DataFrame(rows).pivot_table(index=["gauge", "level_Torr"], columns="day", values="minutes", aggfunc="first").sort_index(ascending=[True, False])
print("\nMinutes from MECH1 start to stay below each level (blank = never reached in that phase):"); print(T.to_string()); T.to_csv(HERE / "s3_pumpdown_times.csv")
# plateau statistics
t0 = pump_start(B)
for a, b in [(30, 45), (45, 60), (60, 71)]:
    s = B[P2][t0 + pd.Timedelta(minutes=a):t0 + pd.Timedelta(minutes=b)]; print(f"12-16 PRES2 +{a}-{b} min: mean {s.mean():.2e} sd {s.std():.1e} min {s.min():.2e} max {s.max():.2e}")
t0a = pump_start(A)
for a, b in [(20, 25), (25, 30), (30, 32)]:
    s = A[P2][t0a + pd.Timedelta(minutes=a):t0a + pd.Timedelta(minutes=b)]; print(f"12-02 PRES2 +{a}-{b} min: mean {s.mean():.2e} sd {s.std():.1e}")
print("\n12-16 after the changeover (turbo pumping): PRES2 10-min means, with PRES1 where live")
x = B[P2]["2026-12-16 15:39":"2026-12-16 17:20"].resample("10min").agg(["mean", "min", "max"]); print(x.map(lambda v: f"{v:.2e}").to_string())
print("PRES2 at clamp from", B[P2]["2026-12-16 16:00":][lambda s: s > 5.01e-4].index[-1], "onwards (last sample above clamp)")
print("\n12-17 overnight: PRES2 unique values 00:00-11:00:", C[P2][:"2026-12-17 11:00"].unique(), "; PRES1 live samples overnight:", int((C[P1][:"2026-12-17 11:00"] > 1e-7).sum()))
g = C[P1]["2026-12-17 11:09:20":"2026-12-17 11:20:08"]; g = g[g > 1e-7]  # trims the switch-on/off glitches
print("12-17 PRES1 after Gauge Isolation opened:", g.index[0].time(), f"{g.iloc[0]:.2e}", "->", g.index[-1].time(), f"{g.iloc[-1]:.2e}", "; change over last 2 min: %.1f %%/min" % ((g.iloc[-10:].mean() / g.iloc[-130:-120].mean() - 1) * 50))
for thr in [3e-4, 1e-4, 5e-5]:
    print(f"   below {thr:g} at {first_below(g, thr, 5).time()}")
print("hours of pumping before the run: MECH1 start 12-16 14:26:24 -> gas on 12-17 11:20:29 =", round((pd.Timestamp('2026-12-17 11:20:29') - pd.Timestamp('2026-12-16 14:26:24')).total_seconds() / 3600, 1), "h")
# figure
fig, ax = plt.subplots(figsize=(9, 5))
for nm, d, col, end in [("2 Dec", A, "#1f77b4", "62min"), ("16 Dec", B, "#d62728", "95min")]:
    t0 = pump_start(d); p = d[P2][t0:t0 + pd.Timedelta(end)]; ax.semilogy((p.index - t0).total_seconds() / 60, p, color=col, lw=1.6, label=f"{nm}: Process Pressure (PRES2)")
    g = d[P1][t0:t0 + pd.Timedelta(end)]; g = g[g > 1e-7]; ax.semilogy((g.index - t0).total_seconds() / 60, g, color=col, lw=1.2, ls="--", label=f"{nm}: Vacuum Pressure (PRES1, gauge open)")
ax.axhline(1e-3, color="k", lw=0.8, ls=":"); ax.text(1, 1.07e-3, "1e-3 Torr", fontsize=9)
ax.axhline(5e-4, color="gray", lw=0.8, ls=":"); ax.text(1, 3.7e-4, "PRES2 display floor 5e-4", fontsize=9, color="gray")
ax.set_ylim(5e-5, 2e-2); ax.set_xlim(0, 95); ax.set_xlabel("Minutes after mechanical pump start"); ax.set_ylabel("Pressure (Torr)")
ax.set_title("Pump-down: 2 Dec vs 16 Dec (same gauge). 16 Dec stalls near 2e-3 Torr on the mechanical pump")
ax.annotate("turbo takes over\n(2 Dec, 32 min)", xy=(32, 5.2e-4), xytext=(22, 2.2e-4), fontsize=9, arrowprops=dict(arrowstyle="->")); ax.annotate("turbo takes over\n(16 Dec, 73 min)", xy=(72.8, 5.2e-4), xytext=(60, 2.2e-4), fontsize=9, arrowprops=dict(arrowstyle="->")); ax.legend(fontsize=9, loc="upper right"); ax.grid(alpha=0.3, which="both"); fig.tight_layout(); fig.savefig(HERE / "fig5_pumpdown_1202_vs_1216.png", dpi=150)
