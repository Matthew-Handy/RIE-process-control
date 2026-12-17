"""Agent A, step 1: audit the three raw files, rebuild the timeline and write the tables.

Usage (from anywhere):
    python -P A_01_build_tables.py <raw_dir> <out_dir>
raw_dir = folder with DATALOG_2026-12-02.csv, OES_2026-12-02_S1_RUN1.csv, S1_OES-trend.txt
out_dir = .../analysis/2026-12-02_session1   (tables/ is written inside)

Every number is computed from the raw files; nothing is typed in by hand except
the labels of events that are *inferred* (manual valves and the turbo are not logged).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # scripts dir only (run with -P)

import numpy as np
import pandas as pd

from A_common import (CHANNELS, DATE, LABELS, OESCOLS, PRES1_PLACEHOLDER_MAX,
                      PRES2_HI_CLAMP, PRES2_LO_CLAMP, SCCM_TO_TORR_L_S, hms,
                      load_datalog, load_oes_csv, load_trend, match_rows)

raw_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
T = out_dir / "tables"
T.mkdir(parents=True, exist_ok=True)
D = DATE + " "
K = {}  # key numbers for the report


def ts(s):
    return pd.Timestamp(D + s)


def first_idx(mask):
    """First index where boolean Series is True, else None."""
    m = mask[mask]
    return m.index[0] if len(m) else None


# ----------------------------------------------------------------------------
# 1. Load
# ----------------------------------------------------------------------------
df, dl_cols = load_datalog(raw_dir)
oes, oes_cols = load_oes_csv(raw_dir)
tr, tr_cols, tr_same_time = load_trend(raw_dir)

# ----------------------------------------------------------------------------
# 2. File audit
# ----------------------------------------------------------------------------
def audit(name, idx, nominal, ncols, nan_cells, note):
    dt = pd.Series(idx).diff().dt.total_seconds().dropna()
    return dict(file=name, rows=len(idx), columns=ncols,
                first_timestamp=hms(idx[0], 3), last_timestamp=hms(idx[-1], 3),
                span_s=round((idx[-1] - idx[0]).total_seconds(), 1),
                dt_median_s=round(dt.median(), 4), dt_min_s=round(dt.min(), 4),
                dt_max_s=round(dt.max(), 4),
                gaps_over_1p5x_nominal=int((dt > 1.5 * nominal).sum()),
                duplicate_timestamps=int(pd.Index(idx).duplicated().sum()),
                non_monotonic_steps=int((dt <= 0).sum()),
                nan_cells=int(nan_cells), note=note)


oes_nan_rows = int(df[OESCOLS[0]].isna().sum())
aud = [
    audit("DATALOG_2026-12-02.csv", df.index, 1.0, len(dl_cols),
          df.isna().sum().sum(),
          f"NaN only in the 12 OES columns, {oes_nan_rows} rows each (before the first OES scan of the day)"),
    audit("OES_2026-12-02_S1_RUN1.csv", oes.index, 1.5, len(oes_cols),
          oes.isna().sum().sum(),
          "Log Interval was set to 1000 ms but rows are 1.5 s apart: every 3rd 0.5 s scan"),
    audit("S1_OES-trend.txt", tr.index, 0.5, len(tr_cols),
          tr.isna().sum().sum(),
          f"12 Time/Intensity pairs; all 12 time columns identical: {tr_same_time}; 2567 of 3600 buffer points used"),
]
pd.DataFrame(aud).to_csv(T / "A_file_audit.csv", index=False)
K["datalog_rows"] = len(df)
K["datalog_dt_counts"] = {str(k): int(v) for k, v in
                          pd.Series(df.index).diff().dt.total_seconds().round(1).value_counts().items()}

# ----------------------------------------------------------------------------
# 3. OES validity / freshness in the DATALOG, and cross-check of the three files
# ----------------------------------------------------------------------------
valid = df[OESCOLS].notna().all(axis=1)
changed = df[OESCOLS].diff().abs().sum(axis=1) > 0
fresh = valid & (changed | ~valid.shift(fill_value=False))
df["oes_fresh"] = fresh

# contiguous fresh segments (gaps <= 3.5 s merged)
segs = []
for t in df.index[fresh]:
    if segs and (t - segs[-1][1]).total_seconds() <= 3.5:
        segs[-1][1] = t
        segs[-1][2] += 1
    else:
        segs.append([t, t, 1])
K["oes_fresh_segments_datalog"] = [dict(start=hms(a), end=hms(b), rows=n) for a, b, n in segs]

# match every DATALOG row in the main scan to a trend sample
trA = tr[OESCOLS].values
main0, main1 = tr.index[0] - pd.Timedelta(seconds=15), tr.index[-1] + pd.Timedelta(seconds=25)
idx_list = []
for t, row in df.loc[main0:main1, OESCOLS].iterrows():
    m = match_rows(row.values.astype(float), trA)
    idx_list.append(m[-1] if len(m) == 1 else (-1 if len(m) == 0 else -2))
mt = pd.DataFrame({"time_pc": df.loc[main0:main1].index, "trend_idx": idx_list}).set_index("time_pc")
ok = mt[mt.trend_idx >= 0].copy()
ok["trend_time"] = tr.index.values[ok.trend_idx]
ok["lag_s"] = (ok.index.values - ok.trend_time.values) / np.timedelta64(1, "s")
live = ok[ok.index <= tr.index[-1] + pd.Timedelta(seconds=1)]
steps = live.trend_idx.diff().dropna()
slips = live[(live.trend_idx.diff() != 2) & live.trend_idx.diff().notna()]
df["oes_trend_time"] = pd.NaT
df.loc[live.index, "oes_trend_time"] = live.trend_time

# match every OES CSV row to a trend sample
csv_idx = []
for t, row in oes[OESCOLS].iterrows():
    m = match_rows(row.values.astype(float), trA, abs_tol=0.0051, rel_tol=0)
    csv_idx.append(m[0] if len(m) == 1 else -1)
csv_idx = np.array(csv_idx)
csv_lag = (oes.index.values - tr.index.values[csv_idx]) / np.timedelta64(1, "s")

cross = [
    dict(check="OES CSV rows found in trend export (all 12 channels equal to 0.005)",
         result=f"{int((csv_idx >= 0).sum())} of {len(oes)}"),
    dict(check="trend-sample step between consecutive OES CSV rows",
         result=str({int(k): int(v) for k, v in pd.Series(np.diff(csv_idx)).value_counts().items()})),
    dict(check="OES CSV timestamp minus trend time label [s] (min / median / max)",
         result=f"{csv_lag.min():+.3f} / {np.median(csv_lag):+.3f} / {csv_lag.max():+.3f}"),
    dict(check="DATALOG rows (main scan) found in trend export",
         result=f"{len(live)} of {int(((mt.index >= tr.index[0]) & (mt.index <= tr.index[-1] + pd.Timedelta(seconds=1))).sum())}"),
    dict(check="trend-sample step between consecutive DATALOG rows",
         result=str({int(k): int(v) for k, v in steps.value_counts().items()})),
    dict(check="DATALOG timestamp minus trend time label [s] (min / median / max)",
         result=f"{live.lag_s.min():+.2f} / {live.lag_s.median():+.2f} / {live.lag_s.max():+.2f}"),
    dict(check="DATALOG phase slips (step not equal to 2 trend samples)",
         result="; ".join(f"{hms(t)} (step {int(s)})" for t, s in zip(slips.index, live.trend_idx.diff()[slips.index])) or "none"),
    dict(check="first / last trend sample", result=f"{hms(tr.index[0])} / {hms(tr.index[-1])}"),
    dict(check="first / last OES CSV row", result=f"{hms(oes.index[0], 3)} / {hms(oes.index[-1], 3)}"),
    dict(check="first / last fresh DATALOG OES row of the main scan", result=f"{hms(segs[-1][0])} / {hms(segs[-1][1])}"),
    dict(check="H-beta column identical to CO-related2 column (both left at 179.8 nm)",
         result=str(bool((tr["oes_179p8_a"] == tr["oes_179p8_b"]).all()))),
    dict(check="value x 7 is an integer (OES CSV, |7v - round(7v)| < 0.011)",
         result=f"{float((np.abs(oes[OESCOLS].values * 7 - np.round(oes[OESCOLS].values * 7)) < 0.011).mean()) * 100:.1f} % of cells"),
]
pd.DataFrame(cross).to_csv(T / "A_oes_crosscheck.csv", index=False)
K["oes_trend_first"], K["oes_trend_last"] = hms(tr.index[0]), hms(tr.index[-1])
K["datalog_slips"] = [hms(t) for t in slips.index]

# ----------------------------------------------------------------------------
# 4. Derived columns and time zeros
# ----------------------------------------------------------------------------
df["pres1_valid"] = df.pres1_raw_torr >= 3.0e-5          # gauge range starts at 3.8e-5 Torr
df["pres1_torr"] = df.pres1_raw_torr.where(df.pres1_valid)
df["pres2_at_low_clamp"] = df.pres2_torr <= PRES2_LO_CLAMP
df["pres2_at_high_clamp"] = df.pres2_torr >= PRES2_HI_CLAMP
df["total_flow_sccm"] = df[["mfc01_ar_sccm", "mfc02_sccm", "mfc03_sccm", "mfc04_cf4_sccm"]].sum(axis=1)

t_bias_on = first_idx(df.rf2_bias_enable)                       # first row with RF2 enable TRUE
t_icp_on = first_idx(df.rf1_icp_enable)                         # first row with RF1 enable TRUE
t_rf_off = first_idx(~df.rf1_icp_enable & (df.index > t_icp_on))  # first row with RF1 enable FALSE again
t_rf2_off = first_idx(~df.rf2_bias_enable & (df.index > t_bias_on))
prev = lambda t: df.index[df.index.get_loc(t) - 1]
df["t_since_icp_on_s"] = (df.index - t_icp_on).total_seconds()
df["t_since_bias_on_s"] = (df.index - t_bias_on).total_seconds()
tr["t_since_icp_on_s"] = (tr.index - t_icp_on).total_seconds()
tr["t_since_bias_on_s"] = (tr.index - t_bias_on).total_seconds()
K.update(t_bias_on=hms(t_bias_on), t_icp_on=hms(t_icp_on), t_rf_off=hms(t_rf_off),
         t_rf2_off=hms(t_rf2_off),
         icp_on_duration_s=round((t_rf_off - t_icp_on).total_seconds(), 1),
         bias_on_duration_s=round((t_rf2_off - t_bias_on).total_seconds(), 1),
         bias_only_s=round((t_icp_on - t_bias_on).total_seconds(), 1))

# sub-second light on/off from the 0.5 s trend (750.6 nm channel)
a750 = tr["oes_750p6"]
dark = a750[: ts("11:28:55")]
dark_mu, dark_sd = dark.mean(), dark.std()
t_light_bias = first_idx((a750 > dark_mu + 10 * dark_sd) & (tr.index > ts("11:29:00")))
pre_icp = a750[t_icp_on - pd.Timedelta(seconds=10): t_icp_on - pd.Timedelta(seconds=2)].median()
t_light_icp = first_idx((a750 > 3 * pre_icp) & (tr.index > t_icp_on - pd.Timedelta(seconds=3)))
pre_off = a750[t_rf_off - pd.Timedelta(seconds=10): t_rf_off - pd.Timedelta(seconds=2)].median()
t_light_off = first_idx((a750 < 0.5 * pre_off) & (tr.index > t_rf_off - pd.Timedelta(seconds=3)))
K.update(t_light_bias=hms(t_light_bias), t_light_icp=hms(t_light_icp), t_light_off=hms(t_light_off),
         light_icp_to_off_s=round((t_light_off - t_light_icp).total_seconds(), 1),
         light_bias_to_off_s=round((t_light_off - t_light_bias).total_seconds(), 1))

# ----------------------------------------------------------------------------
# 5. Pump-down milestones
# ----------------------------------------------------------------------------
t_vent_open = first_idx(df.ve05_vent_open)
t_vent_close = first_idx(~df.ve05_vent_open & (df.index > t_vent_open))
t_mech_on = first_idx(df.pump_contactor)
p2 = df.pres2_torr
rough = p2[t_mech_on:]
t_leave_hi = first_idx(rough < PRES2_HI_CLAMP)
# sustained low clamp = first time PRES2 stays at the clamp for >= 60 s
at = (p2 <= PRES2_LO_CLAMP).astype(int)
run60 = at.rolling(60).sum().shift(-59)
t_clamp_sust = first_idx((run60 >= 60) & (df.index > t_mech_on))
t_clamp_first = first_idx((p2 <= PRES2_LO_CLAMP) & (df.index > t_mech_on))
p2med = p2.rolling(31, center=True).median()
# the pre-step bump: last local minimum region before the sustained clamp
w = p2[t_clamp_sust - pd.Timedelta(seconds=90): t_clamp_sust]
bump_peak_t, bump_peak = w.idxmax(), w.max()
pre_bump = p2[t_clamp_sust - pd.Timedelta(seconds=240): t_clamp_sust - pd.Timedelta(seconds=60)]
t_bump_start = first_idx((p2.rolling(5).mean() > pre_bump.median() + 2 * pre_bump.std())
                         & (df.index > t_clamp_sust - pd.Timedelta(seconds=60)))
p1 = df.pres1_torr
# gauge isolation opening = the gas burst seen by PRES2 (first sample above the clamp after the turbo step);
# PRES1 itself leaves its placeholder 1-3 s later
t_p1_first_dev = first_idx((p2 > PRES2_LO_CLAMP) & (df.index > t_clamp_sust + pd.Timedelta(seconds=30)))
t_p1_valid0 = first_idx(df.pres1_valid)
t_p1_valid1 = df.index[df.pres1_valid][-1]
p1v = p1.dropna()
ms = []


def add_ms(name, t, value, note=""):
    ms.append(dict(milestone=name, time_pc=hms(t), min_after_MECH1_start=round((t - t_mech_on).total_seconds() / 60, 2)
                   if t is not None else None, value=value, note=note))


add_ms("Vent valve VE05 opened", t_vent_open, "", "logged; open for %.0f s" % (t_vent_close - t_vent_open).total_seconds())
add_ms("MECH1 start (Pump Contactor TRUE)", t_mech_on, "", "logged")
add_ms("PRES2 leaves the 9.999 Torr clamp", t_leave_hi, "<9.999 Torr", "logged")
for th in [1.0, 0.1, 1e-2, 5e-3, 2e-3, 1e-3]:
    add_ms(f"PRES2 first reading <= {th:g} Torr", first_idx((p2 <= th) & (df.index > t_mech_on)), f"{th:g} Torr",
           "5e-3 Torr is the bottom of the gauge's rated range" if th == 5e-3 else "")
add_ms("PRES2 31-s median <= 1e-3 Torr", first_idx((p2med <= 1e-3) & (df.index > t_mech_on)), "1e-3 Torr", "noise-robust version")
add_ms("PRES2 first single reading at the 5.0e-4 clamp", t_clamp_first, "5.0e-4 Torr", "one sample only (noise)")
add_ms("PRES2 starts to rise (inferred: AV1 closed)", t_bump_start, f"peak {bump_peak:.2e} Torr at {hms(bump_peak_t)}", "inferred")
add_ms("PRES2 pinned at the 5.0e-4 clamp from here (inferred: GV1 opened / turbo started)", t_clamp_sust, "5.0e-4 Torr", "inferred")
add_ms("PRES1 starts to read (gauge isolation opened)", t_p1_first_dev, f"peak {df.pres1_raw_torr[t_p1_first_dev:t_p1_first_dev + pd.Timedelta(seconds=30)].max():.2e} Torr", "logged signature")
for th in [1e-3, 5e-4, 3e-4, 2e-4, 1e-4]:
    add_ms(f"PRES1 <= {th:g} Torr", first_idx((p1 <= th) & (df.index > t_p1_valid0 + pd.Timedelta(seconds=8))), f"{th:g} Torr",
           "SOP base-pressure criterion" if th == 3e-4 else "")
add_ms("PRES1 last valid reading (gauge isolation closed)", t_p1_valid1, f"{p1[t_p1_valid1]:.3e} Torr", "base pressure at hand-off")
t_gas_on = first_idx(df.ve04_open)
add_ms("Gas valves open (recipe start)", t_gas_on, "", "logged")
add_ms("ICP on", t_icp_on, "", "logged")
pd.DataFrame(ms).to_csv(T / "A_pumpdown_milestones.csv", index=False)

# pressure decay law in the last 10 min of PRES1 (P ~ t^-n)
late = p1v[t_p1_valid1 - pd.Timedelta(minutes=10): t_p1_valid1]
tt = (late.index - t_clamp_sust).total_seconds()
n_exp = -np.polyfit(np.log(tt), np.log(late.values), 1)[0]
K.update(t_mech_on=hms(t_mech_on), t_clamp_sust=hms(t_clamp_sust), t_p1_open=hms(t_p1_first_dev),
         t_p1_close=hms(t_p1_valid1), base_pressure_torr=float(p1[t_p1_valid1]),
         rough_min=round((t_clamp_sust - t_mech_on).total_seconds() / 60, 2),
         pres2_median_before_bump_torr=float(pre_bump.median()),
         p1_decay_exponent=round(float(n_exp), 2),
         p1_slope_pct_per_min_at_close=round(float(100 * (late.iloc[-1] / late[late.index[-1] - pd.Timedelta(seconds=60):].iloc[0] - 1)), 2))

# PRES1 single-sample bursts while valid
rel = p1v.pct_change()
bursts = rel[(rel > 0.15) & (rel.index > t_p1_valid0 + pd.Timedelta(seconds=60))]
K["pres1_bursts"] = [dict(time=hms(t), before=float(p1v[:t].iloc[-2]), peak=float(p1v[t])) for t in bursts.index]

# ----------------------------------------------------------------------------
# 6. Etch-period events from signatures
# ----------------------------------------------------------------------------
t_ve01_on = first_idx(df.ve01_open)
t_gas_off_valves = first_idx(~df.ve04_open & (df.index > t_gas_on))
t_mfc04_first = first_idx((df.mfc04_cf4_sccm > 0) & (df.index >= t_gas_on))
t_mfc04_25 = first_idx((df.mfc04_cf4_sccm >= 24.9) & (df.index >= t_gas_on))
t_mfc01_first = first_idx((df.mfc01_ar_sccm > 0) & (df.index >= t_gas_on))
t_rf2_fwd = first_idx(df.rf2_bias_fwd_w > 0)
t_rf1_fwd = first_idx(df.rf1_icp_fwd_w > 0)
t_rf2_ref = df.index[df.rf2_bias_ref_w > 0]
# GV1 signature: pressure at constant flow
pm = p2.rolling(5, center=True).median()
t_fall_start = first_idx((pm < 5.5e-3) & (df.index > t_bias_on + pd.Timedelta(seconds=5)))
t_fall_end = first_idx((pm < 1.5e-3) & (df.index > t_bias_on))
t_rise_start = first_idx((pm > 1.6e-3) & (df.index > t_fall_end + pd.Timedelta(seconds=45)))
t_rise_7 = first_idx((pm > 7.0e-3) & (df.index > t_rise_start))
plateau = df.loc[t_fall_end + pd.Timedelta(seconds=10): t_rise_start - pd.Timedelta(seconds=10)]
t_settle = first_idx((pm > 8.8e-3) & (df.index > t_icp_on))


def match_steps(col):
    s = df[col]
    ch = s.ne(s.shift()) & (df.index > df.index[0])
    return [(t, s.shift()[t], s[t]) for t in df.index[ch]]


# purge plateaus
pur1 = df[(df.mfc01_ar_sccm > 45) & (df.index > t_rf_off)]
pur2 = df[(df.mfc04_cf4_sccm > 45) & (df.index > t_rf_off)]
t_ve01_p_on = first_idx(df.ve01_open & (df.index > t_rf_off + pd.Timedelta(seconds=60)))
t_ve01_p_off = first_idx(~df.ve01_open & (df.index > t_ve01_p_on))
t_ve04_p_on = first_idx(df.ve04_open & (df.index > t_rf_off + pd.Timedelta(seconds=60)))
t_ve04_p_off = first_idx(~df.ve04_open & (df.index > t_ve04_p_on))
t_pur2_step = first_idx((p2 > 0.025) & (df.index > t_ve04_p_on))
t_blip = first_idx((df.mfc01_ar_sccm > 1) & (df.index > t_ve01_p_off))
t_water_on = first_idx(df.water_flow_lpm > 2.0)
pulse = df[(df.index < t_vent_open) & (df.index > ts("06:00:00")) & ((df.mfc01_ar_sccm > 5) | (df.mfc02_sccm > 5))]
t_gas_pulse = pulse.index[0] if len(pulse) else None

t0 = t_icp_on
E = []


def ev(t, event, evidence, basis="logged", unc=1.0, student="", agree="", t_end=None):
    E.append(dict(time_pc=hms(t), time_end_pc=hms(t_end) if t_end is not None else "",
                  t_since_icp_on_s=round((t - t0).total_seconds(), 1),
                  event=event, evidence=evidence, basis=basis, uncertainty_s=unc,
                  student_reported=student, agreement=agree))


ev(df.index[0], "DATALOG starts (PLASMICON auto-logging, new file at midnight)",
   "first row; tool idle, PRES2 = 9.999 Torr (clamp: chamber above gauge range), pump off, water flow ~0", unc=0.5)
ev(t_water_on, "Chiller running: water flow > 2.0 L/min",
   f"Water Flow rises from ~0.001 to {df.water_flow_lpm[t_water_on:t_water_on + pd.Timedelta(minutes=5)].mean():.2f} L/min; temperature falls from 22.55 C to 18.9 C over the next ~20 min",
   student="chamber at atmosphere 09:28-09:31 (photos), chiller off", agree="consistent")
if t_gas_pulse is not None:
    ev(t_gas_pulse, "Flow pulses on MFC01 and MFC02 with all MFC valves closed",
       f"MFC01 peak {df.mfc01_ar_sccm[pulse.index[0]:pulse.index[-1]].max():.1f} sccm, MFC02 peak {df.mfc02_sccm[pulse.index[0]:pulse.index[-1] + pd.Timedelta(seconds=5)].max():.1f} sccm, lasting ~6 s",
       basis="inferred (gas cylinders / manifold opened, lines pressurised)", unc=2)
ev(t_vent_open, "Vent valve VE05 open", f"VE05 TRUE for {(t_vent_close - t_vent_open).total_seconds():.0f} s; MFC02 (N2) flow blip {df.mfc02_sccm[t_vent_close:t_vent_close + pd.Timedelta(seconds=5)].max():.0f} sccm as it closes; PRES2 stays at 9.999 (chamber was already at atmosphere)",
   student="door opened alarm 10:12:51, wafer loaded", agree="consistent (alarm 2-7 s after the vent pulse)", t_end=t_vent_close)
ev(t_mech_on, "MECH1 start (roughing begins)", "Pump Contactor FALSE -> TRUE",
   student="(not stated)", agree="")
ev(t_leave_hi, "PRES2 comes on scale", f"PRES2 < 9.999 Torr; 1 Torr at {hms(first_idx((p2 <= 1) & (df.index > t_mech_on)), 0)}, 10 mTorr at {hms(first_idx((p2 <= 1e-2) & (df.index > t_mech_on)), 0)}")
for a, b, n in segs[:-1]:
    ev(a, "OES values arrive in DATALOG (short scan)", f"{n} fresh 1 s rows, then the last value is held (stale)",
       student="OES scan + background test ~10:30-10:32", agree="consistent", t_end=b)
ev(first_idx((p2med <= 1e-3) & (df.index > t_mech_on)), "Roughing reaches 1 mTorr on PRES2 (31 s median)",
   f"median then flattens near {pre_bump.median() * 1e3:.2f} mTorr; single reading at the 0.5 mTorr clamp at {hms(t_clamp_first, 0)}", unc=30)
ev(t_bump_start, "PRES2 rises (chamber briefly not pumped)",
   f"{pre_bump.median() * 1e3:.2f} -> {bump_peak * 1e3:.2f} mTorr in {(bump_peak_t - t_bump_start).total_seconds():.0f} s",
   basis="inferred (AV1 closed before opening GV1)", unc=5)
ev(t_clamp_sust, "PRES2 drops to the 0.5 mTorr clamp within ~4 s and stays there",
   "PRES2 = 5.0e-4 Torr from here until gas on (%.0f min), except %d samples when the gauge isolation valve opened" % (
       (t_gas_on - t_clamp_sust).total_seconds() / 60, int((p2[t_clamp_sust:t_gas_on - pd.Timedelta(seconds=1)] > PRES2_LO_CLAMP).sum())),
   basis="inferred (GV1 opened and turbo started; neither is logged)", unc=5,
   student="turbo started ~10:51-10:52", agree="DISAGREES by ~3 min unless 10:51 was the turbo reaching NORMAL")
ev(t_p1_first_dev, "Gauge isolation valve opened: PRES1 starts to read",
   f"PRES1 leaves the 5.95e-11 placeholder, overshoots to {df.pres1_raw_torr[t_p1_first_dev:t_p1_first_dev + pd.Timedelta(seconds=30)].max() * 1e3:.0f} mTorr (gas trapped behind the valve: PRES2 also jumps to {p2[t_p1_first_dev - pd.Timedelta(seconds=3):t_p1_first_dev + pd.Timedelta(seconds=3)].max() * 1e3:.1f} mTorr for 3 samples), then decays",
   basis="logged signature", unc=2, student="gauge isolation opened 10:51:21", agree="agrees within ~2 s")
ev(first_idx((p1 <= 3e-4) & (df.index > t_p1_valid0 + pd.Timedelta(seconds=8))), "PRES1 <= 3e-4 Torr (SOP base-pressure criterion)",
   "PRES1 reading", unc=2)
for b in K["pres1_bursts"]:
    ev(ts(b["time"][:8]), "PRES1 burst (single-sample jump, decays in ~10 s)",
       f"{b['before']:.2e} -> {b['peak']:.2e} Torr", basis="logged; cause unknown (operator action? virtual leak?)", unc=1)
ev(t_p1_valid1, "Gauge isolation valve closed: last valid PRES1 = base pressure",
   f"PRES1 = {p1[t_p1_valid1]:.2e} Torr, still falling {abs(K['p1_slope_pct_per_min_at_close']):.1f} %/min; then back to placeholder",
   basis="logged signature", unc=2, student="gauge isolation later closed", agree="consistent")
ev(tr.index[0], "OES scan and disk log start (main scan)",
   "first row of OES CSV, of the trend export, and first fresh OES row in DATALOG",
   unc=0.5, student="OES scan restarted ~11:34 with plasma already on",
   agree="DISAGREES: scan started %.0f s BEFORE bias on and ran without a break" % (t_bias_on - tr.index[0]).total_seconds())
ev(t_gas_on, "Recipe starts: VE04 (CF4) opens, VE01 ('Ar') 1 s later",
   f"VE04 TRUE; VE01 TRUE at {hms(t_ve01_on)}; PRES2 burst to {p2[t_gas_on:t_gas_on + pd.Timedelta(seconds=3)].max() * 1e3:.1f} mTorr for one sample")
ev(t_mfc04_first, "CF4 flow starts", f"MFC04 > 0; reaches 24.9 sccm at {hms(t_mfc04_25, 0)}; PRES2 settles at {p2[t_mfc04_25 + pd.Timedelta(seconds=2):t_bias_on - pd.Timedelta(seconds=1)].mean() * 1e3:.2f} mTorr with CF4 only")
ev(t_mfc01_first, "'Ar' flow reading appears", f"MFC01 reads 0 for {(t_mfc01_first - t_ve01_on).total_seconds():.0f} s after VE01 opened, then {df.mfc01_ar_sccm[t_mfc01_first]:.2f} sccm",
   basis="logged (the 0 reading may be a low-flow cut-off, not zero flow)")
ev(t_bias_on, "BIAS ON (RF2 enable), recipe step 7", f"RF2 enable FALSE -> TRUE between {hms(prev(t_bias_on))} and {hms(t_bias_on)}; forward 20 W at {hms(t_rf2_fwd)}",
   unc=1.0, student="bias on at step 7 before ICP", agree="agrees")
ev(t_light_bias, "First light (bias-only glow)", f"750.6 nm channel {a750[t_light_bias]:.0f} counts (dark {dark_mu:.0f} +/- {dark_sd:.0f}); {a750[t_light_bias + pd.Timedelta(seconds=1)]:.0f} counts 1 s later",
   basis="logged (OES trend, 0.5 s)", unc=0.5, student="plasma visible ~11:32", agree="glow is %.0f s EARLIER than stated (dim, bias only)" % (t_icp_on - t_light_bias).total_seconds())
for t in t_rf2_ref:
    ev(t, "Bias reflected power 1 W (single sample)", "RF2 reflected = 1 W; only non-zero reflected reading of the day")
for col, nm in [("match2_bias_tune_pct", "Bias match TUNE"), ("match2_bias_load_pct", "Bias match LOAD"),
                ("match1_icp_load_pct", "ICP match LOAD"), ("match1_icp_tune_pct", "ICP match TUNE")]:
    for t, a, b in match_steps(col):
        ev(t, f"{nm} capacitor step", f"{col}: {a:.0f} % -> {b:.0f} % (1 % resolution)")
ev(t_fall_start, "Pressure falls at constant flow", f"PRES2 {p2[t_bias_on + pd.Timedelta(seconds=10):t_bias_on + pd.Timedelta(seconds=18)].mean() * 1e3:.1f} -> {plateau.pres2_torr.median() * 1e3:.1f} mTorr by {hms(t_fall_end, 0)} while MFC04 = {plateau.mfc04_cf4_sccm.mean():.2f}, MFC01 = {plateau.mfc01_ar_sccm.mean():.2f} sccm",
   basis="inferred (GV1 being OPENED; not logged)", unc=5, t_end=t_fall_end,
   student="closed GV1 at step 8", agree="pressure history implies GV1 was opened first, then closed")
ev(t_rise_start, "Pressure rises at constant flow", f"PRES2 {plateau.pres2_torr.median() * 1e3:.1f} -> 7.0 mTorr at {hms(t_rise_7, 0)}; {p2[prev(t_icp_on)] * 1e3:.2f} mTorr in the last row before ICP on",
   basis="inferred (GV1 being CLOSED; not logged)", unc=5, t_end=t_icp_on,
   student="pressure read 8.0E-3 vs 1.0E-2 setpoint at ~11:32", agree="agrees (%.2f mTorr)" % (p2[prev(t_icp_on)] * 1e3))
ev(t_icp_on, "ICP ON (RF1 enable), recipe steps 8-14 pass within 1 s; PID starts",
   f"RF1 enable FALSE -> TRUE between {hms(prev(t_icp_on))} and {hms(t_icp_on)}; forward 100 W in the same row; flows start to creep up from the next row",
   unc=1.0, student="plasma visible ~11:32; Pressure Control enabled ~11:32", agree="agrees")
ev(t_light_icp, "ICP ignition seen by OES", f"750.6 nm {a750[t_light_icp - pd.Timedelta(seconds=0.5)]:.0f} -> {a750[t_light_icp]:.0f} -> {a750[t_light_icp + pd.Timedelta(seconds=0.5)]:.0f} counts in consecutive 0.5 s samples",
   basis="logged (OES trend, 0.5 s)", unc=0.5)
for t in slips.index[:1]:
    ev(t, "DATALOG OES sampling phase slip", "one DATALOG row advanced 1 trend sample, the next 3 (normally 2); no data lost in the trend export", unc=1)
ev(t_rf_off, "RF OFF: ICP and bias disabled in the same row (recipe steps 16-17)",
   f"RF1 and RF2 enable TRUE -> FALSE between {hms(prev(t_rf_off))} and {hms(t_rf_off)}; MFC flows drop in the next row",
   unc=1.0, student="plasma off / recipe done 11:46 PC (11:43 phone)", agree="agrees (11:45:51)")
ev(t_light_off, "Light out", f"750.6 nm {a750[t_light_off - pd.Timedelta(seconds=0.5)]:.0f} -> {a750[t_light_off]:.0f} counts", basis="logged (OES trend, 0.5 s)", unc=0.5)
ev(t_gas_off_valves, "Gas valves VE01 and VE04 close (recipe end)", f"MFC04 reading decays to 0 by {hms(first_idx((df.mfc04_cf4_sccm == 0) & (df.index > t_rf_off)), 0)}")
ev(tr.index[-1], "OES scan stopped", "last trend sample and last OES CSV row; DATALOG OES columns hold the last value from here on (stale)", unc=0.5)
ev(t_ve01_p_on, "Ar purge through MFC01", f"VE01 open {hms(t_ve01_p_on, 0)}-{hms(t_ve01_p_off, 0)}; flow > 45 sccm from {hms(pur1.index[0], 0)} to {hms(pur1.index[-1], 0)} ({len(pur1)} s), plateau {pur1.mfc01_ar_sccm.iloc[10:-10].mean():.1f} sccm at {pur1.pres2_torr.iloc[10:-10].mean() * 1e3:.1f} mTorr",
   t_end=t_ve01_p_off, student="Ar purge ~11:48-11:52", agree="DISAGREES by ~4 min (matches the phone clock, 3 min behind)")
if t_blip is not None:
    ev(t_blip, "MFC01 flow blip with VE01 closed", f"{df.mfc01_ar_sccm[t_blip]:.1f} sccm for 2 s", basis="inferred (manifold switched for the line purge)", unc=1)
ev(t_ve04_p_on, "CF4-line Ar purge through MFC04", f"VE04 open {hms(t_ve04_p_on, 0)}-{hms(t_ve04_p_off, 0)}; MFC04 pegged at 50.000 sccm (its full scale: saturated, real Ar flow unknown); PRES2 {pur2.pres2_torr[:t_pur2_step - pd.Timedelta(seconds=20)].iloc[10:].mean() * 1e3:.1f} mTorr",
   t_end=t_ve04_p_off, student="then CF4-line Ar purge", agree="consistent")
ev(t_pur2_step, "Pressure step during the line purge", f"PRES2 {pur2.pres2_torr[:t_pur2_step - pd.Timedelta(seconds=20)].iloc[10:].mean() * 1e3:.1f} -> {pur2.pres2_torr[t_pur2_step + pd.Timedelta(seconds=10):].iloc[:-12].mean() * 1e3:.1f} mTorr with MFC04 still pegged",
   basis="inferred (GV1 closed further, or more Ar through the pegged MFC; cannot tell)", unc=5)
ev(df.index[-1], "DATALOG copy ends", f"last row; Pump Contactor still TRUE, PRES2 at the 0.5 mTorr clamp, so the turbo was still pumping {(df.index[-1] - t_ve04_p_off).total_seconds() / 60:.1f} min after the purge. Turbo STOP is not in this file.",
   unc=0.5, student="then turbo STOP; files copied ~12:04-12:09", agree="copy time consistent; turbo stop not visible")
ev_df = pd.DataFrame(E)
ev_df["_k"] = pd.to_datetime(D + ev_df.time_pc)
ev_df = ev_df.sort_values("_k", kind="stable").drop(columns="_k")
ev_df.to_csv(T / "events.csv", index=False)

# ----------------------------------------------------------------------------
# 7. Phase labels and the aligned 1 s table
# ----------------------------------------------------------------------------
df["phase"] = "idle_chamber_at_atmosphere"
df.loc[t_mech_on:, "phase"] = "roughing_MECH1"
df.loc[t_clamp_sust:, "phase"] = "turbo_pumpdown"
df.loc[t_gas_on:, "phase"] = "gas_on_no_rf"
df.loc[t_bias_on:, "phase"] = "bias_only_plasma"
df.loc[t_icp_on:, "phase"] = "icp_plus_bias_etch"
df.loc[t_rf_off:, "phase"] = "post_etch_pumping"
df.loc[pur1.index[0]:pur1.index[-1], "phase"] = "ar_purge_mfc01"
df.loc[pur1.index[-1] + pd.Timedelta(seconds=0.5):, "phase"] = "post_etch_pumping"
df.loc[pur2.index[0]:pur2.index[-1], "phase"] = "line_purge_mfc04"
df.loc[pur2.index[-1] + pd.Timedelta(seconds=0.5):, "phase"] = "post_purge_pumping"

al = df.copy()
al.loc[~al.oes_fresh, OESCOLS] = np.nan          # held (stale) OES values removed
al["oes_trend_time"] = al.oes_trend_time.map(lambda t: hms(t) if pd.notna(t) else "")
order = (["t_since_icp_on_s", "t_since_bias_on_s", "phase",
          "pres1_torr", "pres1_valid", "pres1_raw_torr", "pres2_torr", "pres2_at_low_clamp", "pres2_at_high_clamp",
          "mfc01_ar_sccm", "mfc02_sccm", "mfc03_sccm", "mfc04_cf4_sccm", "total_flow_sccm",
          "ve01_open", "ve02_open", "ve03_open", "ve04_open", "ve05_vent_open", "pump_contactor",
          "rf1_icp_enable", "rf1_icp_sp_w", "rf1_icp_fwd_w", "rf1_icp_ref_w",
          "rf2_bias_enable", "rf2_bias_sp_w", "rf2_bias_fwd_w", "rf2_bias_ref_w",
          "match1_icp_load_pct", "match1_icp_tune_pct", "match2_bias_load_pct", "match2_bias_tune_pct",
          "water_flow_lpm", "water_temp_c", "substrate_pos_mm_inferred", "substrate_velocity_inferred",
          "oes_fresh", "oes_trend_time"] + OESCOLS)
al = al.loc[ts("09:25:00"):, order]
al.index = al.index.strftime("%Y-%m-%d %H:%M:%S.%f").str[:-5]
al.index.name = "time_pc"
al.to_csv(T / "aligned_1s.csv", float_format="%.7g")

trout = tr[["t_since_icp_on_s", "t_since_bias_on_s"] + OESCOLS].copy()
trout.index = trout.index.strftime("%Y-%m-%d %H:%M:%S.%f").str[:-5]
trout.index.name = "time_pc"
trout.to_csv(T / "A_oes_trend_0p5s.csv", float_format="%.7g")

# channel map
cm = []
dl_by_label = {c[len("OES Channel "):].split(" [")[0]: c for c in dl_cols if c.startswith("OES Channel ")}
csv_by_label = {c.split(" [")[0]: c for c in oes_cols[1:]}
plan = {"Ar 1 reference": 750.3, "F-2": 685.6, "OH-related": 336.9, "F 1 emission": 703.4, "H-alpha": 656.3,
        "CO-related1": 297.5, "SiF candidate": 439.6, "CH-related": 387.4, "Ar": 706.6, "Ar/Siox": 420.0}
for i, (label, nm, col, what, used) in enumerate(CHANNELS, 1):
    cm.append(dict(oes_capture_row=i, stale_label=label, wavelength_set_nm=nm,
                   wavelength_typed_per_addendum_nm=plan.get(label, ""),
                   aligned_column=col, pointed_at_unconfirmed=what, used=used, window_px=7 if used else "as found (1?)",
                   datalog_column=dl_by_label[label], oes_csv_column=csv_by_label[label],
                   trend_columns=f"Time - {label} | Intensity (Counts) - {label}"))
pd.DataFrame(cm).to_csv(T / "channel_map.csv", index=False)

# ----------------------------------------------------------------------------
# 8. Process stability numbers
# ----------------------------------------------------------------------------
S = []


def add(group, metric, value, unit="", note=""):
    S.append(dict(group=group, metric=metric, value=value, unit=unit, note=note))


sec = lambda s: pd.Timedelta(seconds=s)
W = {
    "cf4_only_before_bias": (t_mfc04_25 + sec(2), t_bias_on - sec(1)),
    "bias_only_before_GV1_moves": (t_bias_on + sec(3), t_fall_start - sec(5)),
    "bias_only_GV1_open_plateau": (plateau.index[0], plateau.index[-1]),
    "icp_all": (t_icp_on + sec(1), t_rf_off - sec(1)),
    "icp_first_60s": (t_icp_on + sec(1), t_icp_on + sec(60)),
    "icp_60s_to_end": (t_icp_on + sec(60), t_rf_off - sec(1)),
    "icp_min_1_to_6": (t_icp_on + sec(60), t_icp_on + sec(360)),
    "icp_min_6_to_10": (t_icp_on + sec(360), t_icp_on + sec(600)),
    "icp_min_10_to_end": (t_icp_on + sec(600), t_rf_off - sec(1)),
    "ar_purge_mfc01_plateau": (pur1.index[10], pur1.index[-10]),
    "line_purge_mfc04_before_step": (pur2.index[10], t_pur2_step - sec(20)),
    "line_purge_mfc04_after_step": (t_pur2_step + sec(10), pur2.index[-12]),
}
vars_ = ["pres2_torr", "mfc04_cf4_sccm", "mfc01_ar_sccm", "total_flow_sccm", "rf1_icp_fwd_w", "rf1_icp_ref_w",
         "rf2_bias_fwd_w", "rf2_bias_ref_w", "match1_icp_load_pct", "match1_icp_tune_pct",
         "match2_bias_load_pct", "match2_bias_tune_pct", "water_flow_lpm", "water_temp_c", "oes_750p6"]
ws = []
for name, (a, b) in W.items():
    seg = df.loc[a:b]
    for v in vars_:
        x = seg[v].where(seg.oes_fresh) if v.startswith("oes_") else seg[v]
        ws.append(dict(window=name, start=hms(a, 0), end=hms(b, 0), n=len(seg), variable=v,
                       mean=x.mean(), sd=x.std(), min=x.min(), max=x.max(), first=x.iloc[0], last=x.iloc[-1]))
wsd = pd.DataFrame(ws)
wsd.to_csv(T / "A_window_stats.csv", index=False, float_format="%.6g")
g = lambda w, v, f: float(wsd[(wsd.window == w) & (wsd.variable == v)][f].iloc[0])

icp = df.loc[t_icp_on + sec(1): t_rf_off - sec(1)]
SP = 10.0  # mTorr setpoint (recipe step 9; not logged)
pm_ = icp.pres2_torr * 1e3
add("timing", "MECH1 start", hms(t_mech_on), "PC clock", "Pump Contactor")
add("timing", "roughing time: MECH1 start to PRES2 pinned at 0.5 mTorr clamp", K["rough_min"], "min", "end point coincides with the inferred GV1-open / turbo-start step")
add("timing", "MECH1 start to PRES2 31-s median <= 1 mTorr", round((first_idx((p2med <= 1e-3) & (df.index > t_mech_on)) - t_mech_on).total_seconds() / 60, 2), "min", "roughing pump alone")
add("timing", "PRES2 median just before the turbo step", round(K["pres2_median_before_bump_torr"] * 1e3, 2), "mTorr", "roughing never held the 0.5 mTorr clamp by itself")
add("timing", "turbo phase: inferred turbo start to PRES1 <= 3e-4 Torr", round((first_idx((p1 <= 3e-4) & (df.index > t_p1_valid0 + sec(8))) - t_clamp_sust).total_seconds() / 60, 2), "min", "SOP base criterion")
add("timing", "MECH1 start to PRES1 <= 3e-4 Torr", round((first_idx((p1 <= 3e-4) & (df.index > t_p1_valid0 + sec(8))) - t_mech_on).total_seconds() / 60, 2), "min", "")
add("timing", "MECH1 start to last PRES1 reading (gauge isolated)", round((t_p1_valid1 - t_mech_on).total_seconds() / 60, 2), "min", "")
add("timing", "base pressure (last valid PRES1)", f"{p1[t_p1_valid1]:.3e}", "Torr", "Pirani, lower range limit 3.8e-5 Torr; still falling")
add("timing", "MECH1 start to gas on", round((t_gas_on - t_mech_on).total_seconds() / 60, 2), "min", "")
add("timing", "gas on (VE04 open)", hms(t_gas_on), "PC clock", "")
add("timing", "bias on (RF2 enable row)", hms(t_bias_on), "PC clock", "switch happened in the 1 s before this row")
add("timing", "first light on OES (bias only)", hms(t_light_bias), "PC clock", "0.5 s trend")
add("timing", "ICP on (RF1 enable row)", hms(t_icp_on), "PC clock", "switch happened in the 1 s before this row")
add("timing", "ICP ignition on OES", hms(t_light_icp), "PC clock", "0.5 s trend")
add("timing", "RF off (RF1 and RF2 enable row)", hms(t_rf_off), "PC clock", "switch happened in the 1 s before this row")
add("timing", "light out on OES", hms(t_light_off), "PC clock", "0.5 s trend")
add("timing", "ICP-on duration from enable flags", K["icp_on_duration_s"], "s", "+/- 1 s; = %d min %04.1f s" % divmod(K["icp_on_duration_s"], 60))
add("timing", "ICP-on duration from OES light", K["light_icp_to_off_s"], "s", "+/- 0.5 s")
add("timing", "bias-only interval before ICP (enable flags)", K["bias_only_s"], "s", "")
add("timing", "total plasma time (bias first light to light out)", K["light_bias_to_off_s"], "s", "= %d min %04.1f s" % divmod(K["light_bias_to_off_s"], 60))
add("timing", "recipe step 15 'Do process' length implied", "13:50 (830 s)", "min:s", "measured %.1f s +/- 1 s between enable-flag rows" % K["icp_on_duration_s"])

add("pressure", "setpoint", SP, "mTorr", "recipe step 9; not in the log")
add("pressure", "PRES2 in last row before ICP on (hand-off)", round(float(p2[prev(t_icp_on)] * 1e3), 2), "mTorr", "step 8 'wait == 0.01 Torr' passed here")
for wname, lab in [("icp_all", "whole ICP period"), ("icp_first_60s", "first 60 s"), ("icp_min_1_to_6", "min 1-6"),
                   ("icp_min_6_to_10", "min 6-10"), ("icp_min_10_to_end", "min 10-end")]:
    add("pressure", f"PRES2 mean, {lab}", round(g(wname, "pres2_torr", "mean") * 1e3, 2), "mTorr",
        f"sd {g(wname, 'pres2_torr', 'sd') * 1e3:.2f}, min {g(wname, 'pres2_torr', 'min') * 1e3:.2f}, max {g(wname, 'pres2_torr', 'max') * 1e3:.2f}")
add("pressure", "mean error vs setpoint, whole ICP period", round(float(pm_.mean() - SP), 2), "mTorr", f"{(pm_.mean() / SP - 1) * 100:.0f} %")
add("pressure", "fraction of ICP time within +/-10 % of setpoint", round(float(((pm_ > 9) & (pm_ < 11)).mean() * 100), 1), "%", "")
add("pressure", "fraction of ICP time within +/-5 % of setpoint", round(float(((pm_ > 9.5) & (pm_ < 10.5)).mean() * 100), 1), "%", "")
add("pressure", "maximum PRES2 during ICP", round(float(pm_.max()), 2), "mTorr", "setpoint never reached")
sm = pm_.rolling(31, center=True).median()
add("pressure", "31-s median: highest / lowest during ICP", f"{sm.max():.2f} at {hms(sm.idxmax(), 0)} / {sm.min():.2f} at {hms(sm.idxmin(), 0)}", "mTorr", "")
add("pressure", "31-s median at RF off", round(float(sm.dropna().iloc[-1]), 2), "mTorr", "")
# electrical artifact: PRES1 placeholder dips vs PRES2
p1r = icp.pres1_raw_torr * 1e11
state = p1r < (p1r.median() - 0.004)
hp2 = pm_ - pm_.rolling(121, center=True, min_periods=30).median()
hp1 = p1r - p1r.rolling(121, center=True, min_periods=30).median()
runs = (state != state.shift()).cumsum()[state]
add("pressure", "square dips: PRES2 offset while the isolated PRES1 channel is in its 'low' state", round(float(hp2[state].mean() - hp2[~state].mean()), 2), "mTorr",
    f"{runs.nunique()} episodes, {int(state.sum())} s in total; correlation of high-passed PRES1(isolated) and PRES2 r = {np.corrcoef(hp1, hp2)[0, 1]:.2f}")
add("pressure", "PRES2 short-term noise outside those episodes (high-passed sd)", round(float(hp2[~state].std()), 3), "mTorr", "121-s median removed")
pu = df.loc[W["ar_purge_mfc01_plateau"][0]:W["ar_purge_mfc01_plateau"][1]]
add("pressure", "PRES2 noise reference: Ar purge, PID off, constant 50 sccm (sd)", round(float(pu.pres2_torr.std() * 1e3), 3), "mTorr", f"mean {pu.pres2_torr.mean() * 1e3:.2f} mTorr")
post = df.loc[t_gas_off_valves + sec(5): t_gas_off_valves + sec(125), "pres2_torr"]
add("pressure", "PRES2 in the 2 min after gas valves closed", round(float(post.mean() * 1e3), 2), "mTorr",
    f"{(post > PRES2_LO_CLAMP).mean() * 100:.0f} % of samples above the clamp ({(p2[t_gas_on - sec(1800):t_gas_on - sec(1)] > PRES2_LO_CLAMP).mean() * 100:.0f} % in the 30 min before gas on): zero shifted up or slow desorption")

# effective pumping speed (GV1 proxy) = throughput / pressure
def seff(w):
    return g(w, "total_flow_sccm", "mean") * SCCM_TO_TORR_L_S / g(w, "pres2_torr", "mean")


for wname in ["cf4_only_before_bias", "bias_only_before_GV1_moves", "bias_only_GV1_open_plateau", "icp_min_1_to_6", "icp_min_10_to_end", "ar_purge_mfc01_plateau"]:
    add("pumping", f"throughput / pressure, {wname}", round(seff(wname), 0), "L/s",
        f"{g(wname, 'total_flow_sccm', 'mean'):.1f} sccm at {g(wname, 'pres2_torr', 'mean') * 1e3:.2f} mTorr (mixed gas, reading as logged)")

# flow / pressure over the ICP period, with the read-out offset episodes removed
sq = (icp.total_flow_sccm * SCCM_TO_TORR_L_S / icp.pres2_torr).where(~state)
sqm = sq.rolling(61, center=True, min_periods=20).median()
for lvl in [48, 52, 56]:
    tc = first_idx((sqm > lvl) & (sqm.index > t_icp_on + sec(330)))
    add("pumping", f"flow/pressure (61-s median, offset episodes removed) rises through {lvl} L/s", hms(tc, 0), "PC clock", f"ICP + {(tc - t_icp_on).total_seconds() / 60:.1f} min")
add("pumping", "flow/pressure, median of ICP min 1-6 / min 10.5-13.5", f"{sq[t_icp_on + sec(60):t_icp_on + sec(360)].median():.1f} / {sq[t_icp_on + sec(630):t_icp_on + sec(810)].median():.1f}", "L/s", "two plateaus with a transition between about +6.5 and +10 min; cause not identified")
add("pumping", "pressure expected at RF off if flow/pressure had stayed at its min 1-6 value", round(float(icp.total_flow_sccm.iloc[-1] * SCCM_TO_TORR_L_S / sq[t_icp_on + sec(60):t_icp_on + sec(360)].median() * 1e3), 2), "mTorr", "the PID flow increase alone would have reached the setpoint")
K["seff_lo"] = float(sq[t_icp_on + sec(60):t_icp_on + sec(360)].median()); K["seff_hi"] = float(sq[t_icp_on + sec(630):t_icp_on + sec(810)].median())

# flows and PID
add("flows", "MFC04 (CF4) before PID, bias-only", round(g("bias_only_GV1_open_plateau", "mfc04_cf4_sccm", "mean"), 2), "sccm", "setpoint 25 (not logged)")
add("flows", "MFC01 ('Ar') before PID, bias-only", round(g("bias_only_GV1_open_plateau", "mfc01_ar_sccm", "mean"), 2), "sccm", "setpoint 5 (not logged); 200 sccm controller at 2.8 % of full scale")
add("flows", "MFC04 at ICP on / at RF off", f"{icp.mfc04_cf4_sccm.iloc[0]:.2f} / {icp.mfc04_cf4_sccm.iloc[-1]:.2f}", "sccm", f"+{(icp.mfc04_cf4_sccm.iloc[-1] / 25 - 1) * 100:.1f} % vs 25")
add("flows", "MFC01 at ICP on / at RF off", f"{icp.mfc01_ar_sccm.iloc[0]:.2f} / {icp.mfc01_ar_sccm.iloc[-1]:.2f}", "sccm", f"+{(icp.mfc01_ar_sccm.iloc[-1] / 5 - 1) * 100:.1f} % vs 5")
add("flows", "MFC04 time-average during ICP", round(float(icp.mfc04_cf4_sccm.mean()), 2), "sccm", "")
add("flows", "MFC01 time-average during ICP", round(float(icp.mfc01_ar_sccm.mean()), 2), "sccm", "")
ratio = icp.mfc04_cf4_sccm / icp.mfc01_ar_sccm
add("flows", "CF4/Ar reading ratio at ICP on / at RF off", f"{ratio.iloc[:10].mean():.3f} / {ratio.iloc[-10:].mean():.3f}", "", "nominal 5.0; PID scales both MFCs by nearly the same factor")
for mins in [1, 3, 5, 7, 9, 11, 13]:
    tt_ = t_icp_on + sec(60 * mins)
    add("flows", f"MFC04 / MFC01 at ICP + {mins} min", f"{df.mfc04_cf4_sccm[tt_:].iloc[0]:.2f} / {df.mfc01_ar_sccm[tt_:].iloc[0]:.2f}", "sccm", f"PRES2 31-s median {sm[tt_:].iloc[0]:.2f} mTorr")
# PID identification: Q = c + Kp*e + Ki*integral(e)
fit = df.loc[t_icp_on + sec(2): t_rf_off - sec(2)]
e = SP - fit.pres2_torr.values * 1e3                       # mTorr
dtv = np.r_[1.0, np.diff((fit.index - fit.index[0]).total_seconds())]
ie = np.cumsum(e * dtv) / 60.0                              # mTorr.min
for col, nm in [("mfc04_cf4_sccm", "MFC04"), ("mfc01_ar_sccm", "MFC01")]:
    q = fit[col].values
    A = np.c_[np.ones_like(e), ie]
    c, res, *_ = np.linalg.lstsq(A, q, rcond=None)
    r2 = 1 - ((q - A @ c) ** 2).sum() / ((q - q.mean()) ** 2).sum()
    A2 = np.c_[np.ones_like(e), ie, e]
    c2, *_ = np.linalg.lstsq(A2, q, rcond=None)
    r22 = 1 - ((q - A2 @ c2) ** 2).sum() / ((q - q.mean()) ** 2).sum()
    add("pid", f"{nm}: integral-only fit, flow rise per unit of integrated error", round(float(c[1]), 4), "sccm per (mTorr.min)", f"R2 = {r2:.4f}; rms residual {np.sqrt(((q - A @ c) ** 2).mean()):.3f} sccm")
    add("pid", f"{nm}: with a proportional term added", f"Ki {c2[1]:.4f}, Kp {c2[2]:.4f}", "sccm/(mTorr.min), sccm/mTorr", f"R2 = {r22:.4f}")
    K[f"pid_ki_{nm}"] = float(c[1])
add("pid", "integrated pressure error over the ICP period", round(float(ie[-1]), 2), "mTorr.min", "error = 10 mTorr - PRES2")
add("pid", "time for the flow ramp to add 1 sccm CF4 at 1 mTorr error", round(1 / K["pid_ki_MFC04"], 1), "min", "controller far too slow to settle inside a 14 min step")

# RF and match
add("rf", "ICP forward (RF1), ICP period: min / max", f"{icp.rf1_icp_fwd_w.min():.0f} / {icp.rf1_icp_fwd_w.max():.0f}", "W", "logged in whole watts")
add("rf", "ICP reflected (RF1): max", f"{icp.rf1_icp_ref_w.max():.0f}", "W", "0 means < 1 W (whole-watt log)")
bo = df.loc[t_rf2_fwd: t_rf_off - sec(1)]
add("rf", "bias forward (RF2), bias-on period: min / max", f"{bo.rf2_bias_fwd_w.min():.0f} / {bo.rf2_bias_fwd_w.max():.0f}", "W", "logged in whole watts; DC bias is not logged")
add("rf", "bias reflected (RF2): samples > 0", f"{int((bo.rf2_bias_ref_w > 0).sum())} of {len(bo)}", "rows", "1 W for one sample 7 s after bias on")
for col, nm in [("match1_icp_load_pct", "ICP match load"), ("match1_icp_tune_pct", "ICP match tune"),
                ("match2_bias_load_pct", "bias match load"), ("match2_bias_tune_pct", "bias match tune")]:
    stp = match_steps(col)
    add("match", nm, " -> ".join([f"{stp[0][1]:.0f}"] + [f"{b:.0f} ({hms(t, 0)})" for t, a, b in stp]) if stp else f"{df[col].iloc[0]:.0f} (no change)", "%", "1 % resolution; rest position before the run is the first number")

# water
for wname, lab in [("icp_all", "ICP period")]:
    add("water", f"flow mean / sd / min, {lab}", f"{g(wname, 'water_flow_lpm', 'mean'):.3f} / {g(wname, 'water_flow_lpm', 'sd'):.3f} / {g(wname, 'water_flow_lpm', 'min'):.3f}", "L/min", "limit >= 2.0")
add("water", "temperature at bias on / at RF off", f"{df.water_temp_c[t_bias_on]:.2f} / {df.water_temp_c[t_rf_off]:.2f}", "C", f"rise {df.water_temp_c[t_rf_off] - df.water_temp_c[t_bias_on]:+.2f} C; peak {df.water_temp_c[t_rf_off:].max():.2f} C at {hms(df.water_temp_c[t_rf_off:].idxmax(), 0)}")
add("water", "temperature step size", round(float(np.median(np.abs(df.water_temp_c.diff())[np.abs(df.water_temp_c.diff()) > 0.02])), 3), "C", "readings move in ~0.04-0.12 C steps (sensor / chiller quantisation)")

# OES data quality
tr_dark = tr.loc[: t_gas_on - sec(2), OESCOLS]
tr_icp = tr.loc[t_light_icp: t_rf_off - sec(1.5), OESCOLS]   # from the first ignition sample, so the ignition spike is included
tr_bias = tr.loc[t_light_bias + sec(1): t_light_icp - sec(0.5), OESCOLS]
dq = []
for (label, nm, col, what, used) in CHANNELS:
    x = tr_dark[col]
    ymax = tr_icp[col].max()                                   # whole ICP period, ignition spike included
    y = tr.loc[t_icp_on + sec(60): t_rf_off - sec(1.5), col]   # mean / min / noise: from 60 s after ignition
    hp = y - y.rolling(21, center=True, min_periods=5).median()
    dq.append(dict(stale_label=label, wavelength_nm=nm, column=col, used=used,
                   dark_mean=round(x.mean(), 2), dark_sd=round(x.std(), 2),
                   dark_lag1_autocorr=round(x.autocorr(1), 3),
                   icp_mean=round(y.mean(), 1), icp_min=round(y.min(), 1), icp_max=round(ymax, 1),
                   icp_max_pct_of_65535=round(100 * ymax / 65535, 1),
                   icp_shortterm_sd=round(hp.std(), 2),
                   icp_shortterm_sd_pct=round(100 * hp.std() / y.mean(), 2) if y.mean() > 200 else "",
                   snr_icp_mean_over_dark_sd=round((y.mean() - x.mean()) / x.std(), 1),
                   bias_only_min=round(tr_bias[col].min(), 1), bias_only_max=round(tr_bias[col].max(), 1)))
pd.DataFrame(dq).to_csv(T / "A_oes_data_quality.csv", index=False)
add("oes", "main scan first / last sample", f"{hms(tr.index[0])} / {hms(tr.index[-1])}", "PC clock", "trend 0.5 s; CSV every 3rd sample; DATALOG every 2nd")
add("oes", "OES started before bias on / before ICP on", f"{(t_bias_on - tr.index[0]).total_seconds():.0f} / {(t_icp_on - tr.index[0]).total_seconds():.0f}", "s", "dark baseline available")
add("oes", "OES continued after RF off", round((tr.index[-1] - t_rf_off).total_seconds(), 0), "s", "")
add("oes", "coverage of ICP-on period", "100", "%", f"{len(tr_icp)} trend samples, 0 gaps")
add("oes", "coverage of bias-only period", "100", "%", f"{len(tr_bias)} trend samples, 0 gaps")
add("oes", "750.6 nm minimum during bias-only / during ICP", f"{tr_bias['oes_750p6'].min():.0f} / {tr.loc[t_icp_on + sec(1): t_rf_off - sec(1.5), 'oes_750p6'].min():.0f}", "counts", f"dark {dark_mu:.0f} +/- {dark_sd:.0f}: no plasma drop-out (ICP window starts 1 s after ignition)")
add("oes", "highest value of any channel", f"{tr[OESCOLS].max().max():.0f} ({tr[OESCOLS].max().idxmax()} at {hms(tr[tr[OESCOLS].max().idxmax()].idxmax())})", "counts", f"{100 * tr[OESCOLS].max().max() / 65535:.0f} % of the 65535 saturation level (7 px average: single pixels not visible)")
add("oes", "sample cadence trend / OES CSV / DATALOG", "0.5 / 1.5 / 1.0", "s", "Log Interval 1000 ms gives 1.5 s rows; one new point every 0.5 s and every value is k/7, so each point is one 7-px-averaged scan cycle of <= 0.5 s, not an average of 10 x 500 ms scans")
# ----------------------------------------------------------------------------
# 9. Extra rows, so that every number quoted in the report is computed here
# ----------------------------------------------------------------------------
# 9a. recipe-step durations (step numbers from the recipe photo; boundaries from the log)
steps = [
    ("steps 0-6: valves open, flows set, wait for flows", t_gas_on, t_bias_on, "VE04 open row to RF2 enable row"),
    ("steps 7-8: bias on, 'User closes GV1' wait", t_bias_on, t_icp_on, "RF2 enable row to RF1 enable row"),
    ("steps 9-14: pressure SV, PID on, auto-tune, ICP SV, ICP on", t_icp_on, t_icp_on, "all inside one 1 s log row"),
    ("step 15: 'Do process' (from OES light)", t_light_icp, t_light_off, "0.5 s trend, +/- 0.5 s"),
    ("step 15: 'Do process' (from enable flags)", t_icp_on, t_rf_off, "1 s rows, +/- 1 s"),
    ("steps 16-24: RF off, PID off, flows to 0, valves close", t_rf_off, t_gas_off_valves, "RF enable row to VE04 closed row"),
]
pd.DataFrame([dict(recipe_steps=n, start=hms(a), end=hms(b), duration_s=round((b - a).total_seconds(), 1), boundary=c)
              for n, a, b, c in steps]).to_csv(T / "A_recipe_steps.csv", index=False)
for n, a, b, c in steps:
    add("steps", n, round((b - a).total_seconds(), 1), "s", f"{hms(a)} to {hms(b)}; {c}")
add("steps", "plan rule 0.093 min per nm x 148.6 nm mean thickness", round(0.093 * 148.6 * 60, 0), "s", "= 13 min 49 s: the 13:50 step time matches the plan's rule applied to the mean pre-etch thickness")

# 9b. roughing stall: one-minute medians in the 4 min before the AV1/GV1 step
rm = (p2[t_bump_start - sec(240): t_bump_start - sec(1)] * 1e3).resample("60s").median()
add("timing", "PRES2 one-minute medians in the 4 min before the turbo step (min / max)", f"{rm.min():.2f} / {rm.max():.2f}", "mTorr", "roughing had stopped improving")
add("timing", "PRES2 sd over the same 4 min", round(float(p2[t_bump_start - sec(240): t_bump_start - sec(1)].std() * 1e3), 2), "mTorr", "noise at the bottom of the display range")

# 9c. pressure transients at the two ignitions
pb0 = p2[t_bias_on - sec(4): t_bias_on - sec(1)].mean() * 1e3
pb1 = p2[t_bias_on: t_bias_on + sec(12)]
add("pressure", "bias ignition: PRES2 mean in the 3 s before / minimum in the 12 s after", f"{pb0:.2f} / {pb1.min() * 1e3:.2f} at {hms(pb1.idxmin(), 0)}", "mTorr",
    f"{(pb1.min() * 1e3 / pb0 - 1) * 100:.0f} %; MFC01 flow reading appears in the same second, so cause is ambiguous")
pi1 = p2[t_icp_on: t_icp_on + sec(12)]
add("pressure", "ICP ignition: PRES2 last row before / minimum in the 12 s after / value 11 s after", f"{p2[prev(t_icp_on)] * 1e3:.2f} / {pi1.min() * 1e3:.2f} at {hms(pi1.idxmin(), 0)} / {p2[t_icp_on + sec(11):].iloc[0] * 1e3:.2f}", "mTorr",
    "the dip coincides with read-out offset episode 1 and with GV1 still being closed: not attributable to the gas")

# 9d. correlations of the square dips with other signals (ICP period, 121-s median removed)
wt_ = icp.water_temp_c
hw_ = wt_ - wt_.rolling(121, center=True, min_periods=30).median()
o7_ = icp.oes_750p6
ho_ = o7_ / o7_.rolling(121, center=True, min_periods=30).median() - 1
add("pressure", "correlation of high-passed PRES2 with high-passed water temperature", round(float(np.corrcoef(hw_, hp2)[0, 1]), 2), "", "ICP period")
add("pressure", "correlation of high-passed PRES2 with high-passed 750.6 nm OES", round(float(np.corrcoef(ho_, hp2)[0, 1]), 2), "", "ICP period; real pressure steps would show in the light")
add("pressure", "share of the integrated pressure error contributed by the offset episodes", round(float(100 * state.sum() * abs(hp2[state].mean() - hp2[~state].mean()) / 60 / ie[-1]), 1), "%", "seconds in low state x offset / total integral")
p1all = df.pres1_raw_torr * 1e11
bo_ = p1all[t_bias_on + sec(5): t_icp_on - sec(2)]
add("pressure", "seconds of the isolated-PRES1 'low' state during bias-only", int((bo_ < bo_.median() - 0.004).sum()), "s", "the offset episodes are not specific to the ICP")
lv = {
    "idle, 8 min before gas on": (t_gas_on - sec(480), t_gas_on - sec(5)),
    "VE01+VE04 open, no RF": (t_ve01_on + sec(3), t_bias_on - sec(2)),
    "VE01+VE04 open, ICP min 10.5-13.5": (t_icp_on + sec(630), t_icp_on + sec(810)),
    "all valves closed, after etch": (t_gas_off_valves + sec(5), t_ve01_p_on - sec(10)),
    "VE01 only (Ar purge)": (pur1.index[10], pur1.index[-10]),
    "VE04 only (line purge)": (pur2.index[10], pur2.index[-12]),
}
for nme, (a_, b_) in lv.items():
    add("pressure", f"isolated PRES1 channel median, {nme}", round(float(p1all[a_:b_].median()), 4), "1e-11 'Torr'", "placeholder value; shifts with gas-valve state")
base_ = p1all[t_icp_on + sec(330): t_icp_on + sec(630)].where(~state.reindex(p1all[t_icp_on + sec(330): t_icp_on + sec(630)].index, fill_value=False))
add("pressure", "isolated PRES1 channel outside episodes, ICP +5.5 to +10.5 min: min / max", f"{base_.min():.4f} / {base_.max():.4f}", "1e-11 'Torr'", "flat baseline: the slow PRES2 sag is not the same electrical offset")

# 9e. cold-gas reference: pressure expected from the flows if GV1 stayed where the two no-plasma checks put it
S_cf4 = seff("cf4_only_before_bias")            # CF4 only, before bias
S_ar = seff("ar_purge_mfc01_plateau")           # Ar only, after the etch
add("pumping", "Ar-purge value divided by sqrt(88/40) (molecular-flow scaling to CF4)", round(S_ar / np.sqrt(88.0 / 40.0), 1), "L/s", f"compare {S_cf4:.1f} L/s measured with CF4 only at gas on")
pexp = (icp.mfc04_cf4_sccm / S_cf4 + icp.mfc01_ar_sccm / S_ar) * SCCM_TO_TORR_L_S * 1e3
pobs = pm_.where(~state)
for lab, a_, b_ in [("ICP min 1-6", 60, 360), ("ICP min 10.5-13.5", 630, 810)]:
    po, pe = pobs[t_icp_on + sec(a_): t_icp_on + sec(b_)].median(), pexp[t_icp_on + sec(a_): t_icp_on + sec(b_)].median()
    add("pumping", f"observed / cold-gas expected pressure, {lab}", f"{po:.2f} / {pe:.2f}", "mTorr", f"{(po / pe - 1) * 100:+.0f} % (expected = CF4 flow / {S_cf4:.0f} L/s + Ar flow / {S_ar:.0f} L/s; assumes GV1 fixed)")
add("pumping", "extra flow needed to lift the hand-off pressure to 10 mTorr at the min 1-6 flow/pressure", round(float((SP - p2[prev(t_icp_on)] * 1e3) * 1e-3 * K["seff_lo"] / SCCM_TO_TORR_L_S), 1), "sccm", "CF4 + Ar together")
mol_sio2 = np.pi * 5.0 ** 2 * 148.6e-7 * 2.2 / 60.08          # cm2 x cm x g/cm3 / (g/mol)
add("pumping", "ESTIMATE: SiO2 removed, as a gas flow averaged over the ICP period", round(float(mol_sio2 / K["icp_on_duration_s"] / 7.436e-7), 2), "sccm", "100 mm wafer, 148.6 nm, 2.2 g/cm3 assumed; negligible against 31-37 sccm")

# 9f. PID: is 'integral of error' better than 'straight line in time'?
q4 = fit.mfc04_cf4_sccm.values
tsec = (fit.index - fit.index[0]).total_seconds().values
r2 = lambda A_: 1 - ((q4 - A_ @ np.linalg.lstsq(A_, q4, rcond=None)[0]) ** 2).sum() / ((q4 - q4.mean()) ** 2).sum()
add("pid", "null comparison: MFC04 vs straight line in time", round(float(r2(np.c_[np.ones_like(tsec), tsec])), 4), "R2", "integral-of-error model gives %.4f" % r2(np.c_[np.ones_like(ie), ie]))
blk = pd.DataFrame({"q": q4, "e": e}, index=fit.index).resample("60s").agg({"q": ["first", "last"], "e": "mean"})
blk.columns = ["q0", "q1", "e"]
blk = blk.iloc[:-1]
dq_ = (blk.q1 - blk.q0).values
cc = np.polyfit(blk.e.values, dq_, 1)
add("pid", "one-minute blocks: CF4 flow change per minute vs mean error in that minute", f"slope {cc[0]:.3f}, intercept {cc[1]:+.3f}, r = {np.corrcoef(blk.e, dq_)[0, 1]:.2f}", "sccm/min per mTorr", f"{len(blk)} blocks; this test does not rely on two ramps correlating")

# 9g. do the two brightest Ar channels change slope in the +6.5 to +10 min window? (neutral check for agent B)
for col in ["oes_750p6", "oes_420p0"]:
    out_ = []
    for a_, b_ in [(210, 390), (390, 600), (600, 810)]:
        seg_ = tr.loc[t_icp_on + sec(a_): t_icp_on + sec(b_), col]
        xs_ = (seg_.index - seg_.index[0]).total_seconds() / 60
        out_.append(100 * np.polyfit(xs_, seg_.values, 1)[0] / seg_.mean())
    add("oes", f"{col} slope, ICP +3.5-6.5 / +6.5-10 / +10-13.5 min", " / ".join(f"{v:+.2f}" for v in out_), "% per min", "linear fits to the 0.5 s trend; interpretation is agent B's")

pd.DataFrame(S).to_csv(T / "process_summary.csv", index=False)

K.update(t_gas_on=hms(t_gas_on), t_fall_start=hms(t_fall_start), t_fall_end=hms(t_fall_end),
         t_rise_start=hms(t_rise_start), t_settle=hms(t_settle), t_vent=hms(t_vent_open),
         t_pur1=[hms(pur1.index[0]), hms(pur1.index[-1])], t_pur2=[hms(pur2.index[0]), hms(pur2.index[-1])],
         t_pur2_step=hms(t_pur2_step), t_gas_off=hms(t_gas_off_valves), t_water_on=hms(t_water_on),
         artifact_state_seconds=int(state.sum()), artifact_episodes=int(runs.nunique()),
         artifact_times=[[hms(df.index[0] + (x.index[0] - df.index[0]), 0), hms(x.index[-1], 0)] for _, x in state[state].groupby(runs)])
(T / "A_key_numbers.json").write_text(json.dumps(K, indent=1, default=str))

print(json.dumps(K, indent=1, default=str))
print(pd.DataFrame(S).to_string())
print(ev_df[["time_pc", "t_since_icp_on_s", "event", "basis"]].to_string())
