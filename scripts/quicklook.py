"""
quicklook.py - first look at process control in the two runs so far.

Session 1 (2026-12-02): PID pressure control ON  -> flows drift up
Session 2 (2026-12-09): PID OFF, fixed flows     -> flows flat

Run from anywhere:   python scripts/quicklook.py
Writes:              output/quicklook_S1_vs_S2.png  and prints a summary table.

Self-check: your numbers should match these (from the earlier analysis):
  S1  ICP on 829 s; PRES2 mean 8.3 mTorr; CF4 25.1 -> 30.5 sccm; 'Ar' 5.54 -> 6.67 sccm
  S2  ICP on 120 s; pressure mean 7.27 mTorr (SD 0.33); CF4 ~25.1, 'Ar' ~5.6 sccm, flat
(Small differences, about 0.05, come from which row counts as the first/last.)
If they do not match, the loader or the time alignment is wrong; fix that first.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from plasmicon_io import load_datalog, load_graph_export, trace, on_periods

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)

# ---------------------------------------------------------------- Session 1
dl = load_datalog(DATA / "session1_2026-12-02_PID_on" / "DATALOG_2026-12-02.csv")
icp = on_periods(dl["ICP_on"])
assert len(icp) == 1, f"expected one ICP period, found {icp}"
s1_on, s1_off = icp[0]
s1 = dl.loc[s1_on - pd.Timedelta("300s"): s1_off + pd.Timedelta("60s")].copy()
s1["t"] = (s1.index - s1_on).total_seconds()
bias = on_periods(dl["BIAS_on"])

# ---------------------------------------------------------------- Session 2
d2 = DATA / "session2_2026-12-09_fixed_flow"
DATE2 = "2026-12-09"
pres = load_graph_export(d2 / "pressureplasmicongraphexport.txt", DATE2)
gas = load_graph_export(d2 / "gasplasmicongraphexport.txt", DATE2)
rf = load_graph_export(d2 / "rfpowergraphplasmiconexport.txt", DATE2)

p2 = trace(pres, "Process Pressure") * 1000.0          # Torr -> mTorr
cf4_2 = trace(gas, "MFC04")
ar_2 = trace(gas, "MFC01")
icp_fwd2 = trace(rf, "RF1 forward")                   # only has points while the ICP is on
s2_on, s2_off = icp_fwd2.index.min(), icp_fwd2.index.max()


def rel(s, t0):
    s = s.loc[t0 - pd.Timedelta("300s"): t0 + pd.Timedelta("900s")]
    return pd.Series(s.values, index=(s.index - t0).total_seconds())


# ---------------------------------------------------------------- summary
def summarise(label, p_mtorr, cf4, ar, t_on, t_off):
    win = slice(t_on, t_off)
    p, c, a = p_mtorr.loc[win], cf4.loc[win], ar.loc[win]
    return {
        "run": label,
        "ICP on (s)": round((t_off - t_on).total_seconds(), 1),
        "P mean (mTorr)": round(p.mean(), 2),
        "P SD": round(p.std(), 2),
        "CF4 first / last (sccm)": f"{c.iloc[0]:.2f} / {c.iloc[-1]:.2f}",
        "'Ar' first / last (sccm)": f"{a.iloc[0]:.2f} / {a.iloc[-1]:.2f}",
        "CF4 change (%)": round(100 * (c.iloc[-1] / c.iloc[0] - 1), 1),
    }


rows = [
    summarise("S1 PID on", dl["PRES2_mTorr"], dl["MFC04_sccm"], dl["MFC01_sccm"], s1_on, s1_off),
    summarise("S2 fixed flow", p2, cf4_2, ar_2, s2_on, s2_off),
]
pd.set_option("display.width", 160)
print(pd.DataFrame(rows).to_string(index=False))
print(f"\nS1 bias on {bias[0][0].time()}  ICP on {s1_on.time()}  (bias-only {(s1_on - bias[0][0]).total_seconds():.0f} s before ICP)")
print(f"S2 ICP on {s2_on.time()} to {s2_off.time()}")

# ---------------------------------------------------------------- figure
fig, ax = plt.subplots(3, 1, figsize=(10, 9), sharex=True)
ax[0].plot(s1["t"], s1["PRES2_mTorr"], lw=0.8, label="S1 PID on")
ax[0].plot(*zip(*rel(p2, s2_on).items()), lw=0.8, label="S2 fixed flow")
ax[0].axhline(10, ls="--", c="grey", lw=0.8, label="S1 setpoint 10 mTorr")
ax[0].set_ylabel("process pressure\nPRES2 (mTorr)")
ax[0].set_ylim(0, 14)
ax[1].plot(s1["t"], s1["MFC04_sccm"], lw=0.8, label="S1")
ax[1].plot(*zip(*rel(cf4_2, s2_on).items()), lw=0.8, label="S2")
ax[1].set_ylabel("CF4 (MFC04, sccm)")
ax[2].plot(s1["t"], s1["MFC01_sccm"], lw=0.8, label="S1")
ax[2].plot(*zip(*rel(ar_2, s2_on).items()), lw=0.8, label="S2")
ax[2].set_ylabel("'Ar' (MFC01, sccm)")
ax[2].set_xlabel("time since ICP on (s)   [S1 ICP on 830 s, S2 ICP on 120 s]")
for a in ax:
    a.axvline(0, c="k", lw=0.6)
    a.grid(alpha=0.3)
    a.legend(fontsize=8, loc="upper left")
ax[0].set_title("Process control, Session 1 (PID on) vs Session 2 (PID off)")
fig.tight_layout()
f = OUT / "quicklook_S1_vs_S2.png"
fig.savefig(f, dpi=120)
print(f"\nfigure written: {f}")
