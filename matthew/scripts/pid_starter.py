"""
pid_starter.py - starting point for the PID project (see the brief, section 7).

Session 1 is the only run with the PLASMICON pressure controller (PID) switched on.
It ran for about 14 minutes with a 10 mTorr setpoint, never got there, and pushed
both gas flows up by ~20 %. Nobody has recorded the controller settings or knows
their units. This script pulls out the part of the log you need and stops there.
The model fitting is yours.

Run:     python matthew/scripts/pid_starter.py
Writes:  matthew/output/pid_window_session1.csv   (one row per second while the PID was on)
         output/pid_window_session1.png

Things to know about the data:
  * The PID was enabled by the recipe at the same moment the ICP came on and disabled
    right after RF off, so "ICP on" = "PID on" here.
  * The setpoint (10 mTorr) is from the recipe; it is not in the log.
  * MFC *setpoints* are not logged either, only the measured flows. The MFCs follow
    their setpoints within a second or so, so the measured flow is a fair stand-in
    for the controller output.
  * PRES2 is good to roughly 1 mTorr at this pressure and jumps by ~0.6 mTorr when the
    RF matching network is busy. The controller sees those jumps too.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from plasmicon_io import load_datalog, on_periods

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / "data"
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)

SETPOINT_MTORR = 10.0

dl = load_datalog(DATA / "session1_2026-12-02_PID_on" / "DATALOG_2026-12-02.csv")
(t_on, t_off), = on_periods(dl["ICP_on"])
w = dl.loc[t_on:t_off, ["PRES2_mTorr", "MFC04_sccm", "MFC01_sccm"]].copy()

w["t_s"] = (w.index - t_on).total_seconds()
w["error_mTorr"] = SETPOINT_MTORR - w["PRES2_mTorr"]                 # positive = pressure too low
dt_min = w["t_s"].diff().fillna(0) / 60.0
w["int_error_mTorr_min"] = (w["error_mTorr"] * dt_min).cumsum()      # running integral of the error
w["ratio_CF4_to_Ar"] = w["MFC04_sccm"] / w["MFC01_sccm"]

w.to_csv(OUT / "pid_window_session1.csv", index_label="time")
print(f"PID window {t_on.time()} to {t_off.time()}  ({len(w)} rows)")
print(w[["t_s", "PRES2_mTorr", "error_mTorr", "int_error_mTorr_min", "MFC04_sccm", "MFC01_sccm"]]
      .iloc[::120].round(3).to_string(index=False))

fig, ax = plt.subplots(3, 1, figsize=(9, 8), sharex=True)
ax[0].plot(w["t_s"], w["PRES2_mTorr"], lw=0.7)
ax[0].axhline(SETPOINT_MTORR, ls="--", c="grey", lw=0.8)
ax[0].set_ylabel("PRES2 (mTorr)")
ax[1].plot(w["t_s"], w["int_error_mTorr_min"], lw=0.9, c="C2")
ax[1].set_ylabel("integral of error\n(mTorr x min)")
ax[2].plot(w["t_s"], w["MFC04_sccm"], lw=0.9, label="CF4 (MFC04)")
ax[2].plot(w["t_s"], w["MFC01_sccm"] * 4.5, lw=0.9, label="Ar (MFC01) x 4.5")
ax[2].set_ylabel("flow (sccm)")
ax[2].set_xlabel("seconds since PID on")
ax[2].legend(fontsize=8)
for a in ax:
    a.grid(alpha=0.3)
ax[0].set_title("Session 1: what the PID saw (pressure) and what it did (flows)")
fig.tight_layout()
fig.savefig(OUT / "pid_window_session1.png", dpi=120)
print(f"\nwrote {OUT / 'pid_window_session1.csv'} and the .png")

# ---------------------------------------------------------------------------
# Your turn. Some starting points (not the only way in):
#   1. Plot MFC04 against int_error_mTorr_min. Straight line? What slope?
#   2. Try flow = F0 + Kp*error + Ki*integral (np.linalg.lstsq or scipy.optimize).
#      Is Kp really ~0? Does a deadband (ignore |error| < d) fit better?
#   3. Both flows move together. Is the controller output a multiplier on the
#      setpoints, a % of MFC full scale (MFC01 = 200 sccm, MFC04 = 50 sccm), or sccm?
#   4. Turn what you find into the numbers you expect to see in the gear window
#      (Kc, Ti, Td, Deadband) under each unit guess. Write them down before lab.
# ---------------------------------------------------------------------------
