"""b01: parse the three raw records independently, check that they are the SAME
data stream (not replicates), derive plasma on/off times, and write tidy
derived tables (tables_B/). Raw files are not modified."""
import numpy as np
import pandas as pd
from b00_common import *

X = load_trend()
L = load_oeslog()
D = load_datalog()
tl = timeline(X, D)

lines = []
P = lines.append
P("=== b01 load / align ===")
P(f"trend : {len(X)} points, {X.index[0].time()} .. {X.index[-1].time()}, dt unique = "
  f"{np.unique(np.diff(X.index.values).astype('timedelta64[ms]').astype(int))} ms")
dl = np.diff(L.index.values).astype("timedelta64[ms]").astype(float) / 1000
P(f"disk log: {len(L)} rows, {L.index[0].time()} .. {L.index[-1].time()}, dt median {np.median(dl):.3f} s "
  f"(min {dl.min():.3f}, max {dl.max():.3f}); gaps > 2 s: {(dl > 2).sum()}")
dd = np.diff(D.index.values).astype("timedelta64[ms]").astype(float) / 1000
P(f"datalog : {len(D)} rows, {D.index[0]} .. {D.index[-1]}, dt median {np.median(dd):.3f} s, gaps > 2 s: {(dd > 2).sum()}")

# --- is the disk log a subset of the trend? match each disk row to nearest trend point
idx = X.index.get_indexer(L.index, method="nearest")
dtm = (L.index - X.index[idx]).total_seconds()
diff = np.abs(L[USED].values - X[USED].values[idx])
P(f"disk log vs trend: nearest-point time offset median {np.median(dtm):+.3f} s; "
  f"max |value difference| over used channels = {diff.max():.3f} counts "
  f"(trend export rounds to 0.01) -> disk log = every {np.median(np.diff(idx)):.0f}rd trend point")
# --- datalog OES columns: sample-and-hold of the same stream
w = D[DAY + " 11:33:00": DAY + " 11:45:00"]
rep = np.mean(np.diff(w["oes_Ar750"].values) == 0)
vals = set(np.round(X["Ar750"].values, 1))
frac_in = np.mean([round(v, 1) in vals for v in w["oes_Ar750"].values])
P(f"datalog OES: {100*rep:.1f} % consecutive repeats; {100*frac_in:.1f} % of its 750.6 nm values are exact trend values "
  f"-> sample-held copy, NOT an independent measurement")
oes_ok = D[[c for c in D.columns if c.startswith("oes_")]].dropna(how="all")
P(f"datalog OES columns non-NaN from {oes_ok.index[0].time()} to {oes_ok.index[-1].time()}")

P("--- timeline (PC clock) ---")
for k, v in tl.items():
    P(f"{k:18s} {v}")
P(f"bias-only (RF2 only) phase: {(tl['icp_on_datalog'] - tl['bias_on_datalog']).total_seconds():.0f} s")
P(f"ICP + bias plasma duration: {tl['icp_seconds']:.1f} s = {tl['icp_seconds']/60:.2f} min")
P(f"minimum mean rate if oxide cleared exactly at RF off: {D0_MEAN/(tl['icp_seconds']/60):.2f} nm/min "
  f"(thickest point 152 nm: {152/(tl['icp_seconds']/60):.2f})")

# --- write derived tables
t_on = tl["t_on"]
Xo = X.copy()
Xo.insert(0, "t_since_icp_on_s", secs(X.index, t_on))
Xo.columns = ["t_since_icp_on_s"] + [f"{k}_{WL[k]:.1f}nm" for k in X.columns]
Xo.to_csv(TAB / "oes_trend_0p5s_realnames.csv", float_format="%.2f")
proc_cols = ["P2_Torr", "MFC1_sccm", "MFC4_sccm", "RF1_fwd", "RF1_refl", "RF2_fwd", "RF2_refl",
             "M1_load", "M1_tune", "M2_load", "M2_tune", "throttle_pos", "water_C", "water_Lmin",
             "VE01", "VE04", "RF1_en", "RF2_en"]
Pw = D.loc[DAY + " 11:25:00": DAY + " 11:50:00", proc_cols].copy()
Pw.insert(0, "t_since_icp_on_s", secs(Pw.index, t_on))
Pw.to_csv(TAB / "process_1s_window.csv", float_format="%.5g")
pd.DataFrame([{"key": k, "stale_name": n, "wavelength_nm": v[1], "working_label": v[2]}
              for n, v in CHMAP.items() for k in [v[0]]]).to_csv(TAB / "channel_map.csv", index=False)
pd.Series({k: str(v) for k, v in tl.items()}).to_csv(TAB / "timeline_B.csv", header=["value"])

(TAB / "b01_log.txt").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
