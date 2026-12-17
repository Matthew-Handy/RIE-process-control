"""C_01: independent recomputation of plasma times, three-file identity, cadence/quantisation,
and the event in raw channels. Inputs: the three raw files only."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from C_00_common import *

raw, out = paths()
T = os.path.join(out, "tables_C")
res = {}
for f in ("DATALOG_2026-12-02.csv", "OES_2026-12-02_S1_RUN1.csv", "S1_OES-trend.txt"):
    res["sha12_" + f] = sha12(os.path.join(raw, f))

tr = load_trend(raw); cs = load_oescsv(raw); dl = load_datalog(raw)
print("rows", len(tr), len(cs), len(dl))
print("trend span", tr.time.iloc[0], tr.time.iloc[-1], "dt unique", np.unique(np.diff(tr.time).astype("timedelta64[ms]").astype(int)))
print("csv span", cs.time.iloc[0], cs.time.iloc[-1], "dt (ms) min/max", np.diff(cs.time).astype("timedelta64[ms]").astype(int).min(), np.diff(cs.time).astype("timedelta64[ms]").astype(int).max())

# ---------- plasma times from DATALOG flags ----------
def first_true(s): return dl.time[s.astype(str).str.upper().eq("TRUE")].iloc[0]
def last_true(s): return dl.time[s.astype(str).str.upper().eq("TRUE")].iloc[-1]
for nm in ("rf1en", "rf2en"):
    print(nm, "first TRUE", first_true(dl[nm]), "last TRUE", last_true(dl[nm]))
for nm in ("rf1fwd", "rf2fwd"):
    on = dl.time[dl[nm] > 0]
    print(nm, "first>0", on.iloc[0], "last>0", on.iloc[-1], "values", sorted(dl[nm].unique())[:6])
# which RF is ICP? the one at 100 W
rf_icp = "rf1" if dl["rf1fwd"].max() >= 99 else "rf2"
rf_bias = "rf2" if rf_icp == "rf1" else "rf1"
t_bias_flag = first_true(dl[rf_bias + "en"]); t_icp_flag = first_true(dl[rf_icp + "en"])
t_off_flag = dl.time[dl.index[dl[rf_icp + "en"].astype(str).str.upper().eq("TRUE")][-1] + 1]
print("ICP is", rf_icp, "bias on flag", t_bias_flag, "ICP on flag", t_icp_flag, "first row after last ICP TRUE", t_off_flag)
# from OES light
w750 = tr["w750p6"].to_numpy()
i_light = np.argmax(w750 > 200); i_icp = np.argmax(w750 > 5000)
i_off = len(w750) - 1 - np.argmax(w750[::-1] > 5000)
print("first light", tr.time[i_light], w750[i_light-1:i_light+3])
print("ICP light", tr.time[i_icp], w750[i_icp-2:i_icp+3])
print("last bright", tr.time[i_off], w750[i_off-1:i_off+3])
t0 = tr.time[i_icp] - pd.Timedelta("0.5s")   # last pre-ICP sample = t0 convention: ICP light appears between
res.update(dict(bias_on_flag=str(t_bias_flag), icp_on_flag=str(t_icp_flag), rf_off_first_row_after=str(t_off_flag),
                first_light=str(tr.time[i_light]), icp_light_first_sample=str(tr.time[i_icp]),
                last_bright_sample=str(tr.time[i_off]),
                icp_duration_from_light_s=float((tr.time[i_off] - tr.time[i_icp]).total_seconds() + 0.5),
                icp_duration_from_flags_s=float((t_off_flag - t_icp_flag).total_seconds()),
                bias_only_s=float((t_icp_flag - t_bias_flag).total_seconds())))

# ---------- are the 3 OES files one stream? ----------
keys = [col(w) for w in USED]
trv = tr[keys].round(2).to_numpy()
# CSV rows vs trend: match by nearest time
ti = pd.Index(tr.time)
idx = ti.get_indexer(cs.time, method="nearest")
d = np.abs(cs[keys].to_numpy() - tr[keys].to_numpy()[idx])
print("CSV vs trend: max abs diff", d.max(), " index step unique", np.unique(np.diff(idx)), "time offset ms", np.unique((cs.time.values - tr.time.values[idx]).astype("timedelta64[ms]").astype(int))[:5])
res["csv_vs_trend_max_abs_diff_counts"] = float(d.max()); res["csv_is_every_nth_trend"] = [int(x) for x in np.unique(np.diff(idx))]
# DATALOG fresh rows
dk = ["d_" + k for k in keys]
m = (dl.time >= tr.time.iloc[0]) & (dl.time <= tr.time.iloc[-1] + pd.Timedelta("1s"))
dls = dl[m].reset_index(drop=True)
# each datalog row should equal some trend sample within the previous 1.2 s
trarr = tr[keys].to_numpy(); tt = tr.time.values
matched = 0; lag = []
for i in range(len(dls)):
    j1 = np.searchsorted(tt, dls.time.values[i]); j0 = max(0, j1 - 4)
    v = dls.loc[i, dk].to_numpy(float)
    dd = np.abs(trarr[j0:j1 + 1] - v).max(axis=1)
    tol = np.maximum(0.006, 6e-6 * np.abs(v).max())   # DATALOG keeps 6 significant digits
    if dd.size and dd.min() < tol:
        matched += 1; jj = j0 + int(np.argmin(dd)); lag.append((dls.time.values[i] - tt[jj]) / np.timedelta64(1, "ms"))
print("DATALOG rows in OES span", len(dls), "matched to a trend sample (<0.006 counts)", matched, "lag ms min/med/max", np.min(lag), np.median(lag), np.max(lag))
res["datalog_rows_in_span"] = int(len(dls)); res["datalog_rows_matched"] = int(matched)

# ---------- cadence / quantisation / noise before vs after the event ----------
tr["t"] = (tr.time - t0).dt.total_seconds()
def seg(a, b): return tr[(tr.t >= a) & (tr.t < b)]
rows = []
for w in USED:
    k = col(w)
    x = tr[k].to_numpy() * 7
    frac7 = np.mean(np.abs(x - np.round(x)) < 0.08)   # trend rounded to 0.01 -> *7 within 0.07
    for name, (a, b) in {"pre 120-185": (120, 185), "post 240-305": (240, 305), "late 500-565": (500, 565)}.items():
        s = seg(a, b)[k].to_numpy()
        hf = np.diff(s, 2) / np.sqrt(6)          # white-noise sd estimate via 2nd difference
        rows.append(dict(wl=w, seg=name, mean=s.mean(), hf_sd=hf.std(), hf_sd_pct=100 * hf.std() / s.mean(),
                         var_over_mean=hf.var() / s.mean(), frac_multiple_of_1_7=frac7))
q = pd.DataFrame(rows); q.to_csv(os.path.join(T, "C_noise_quantisation_before_after.csv"), index=False)
print(q.pivot(index="wl", columns="seg", values="var_over_mean").round(3))
print(q.pivot(index="wl", columns="seg", values="mean").round(0))
print("frac multiples of 1/7:", q.groupby("wl").frac_multiple_of_1_7.first().round(3).to_dict())

# ---------- the event in RAW channels: additive or multiplicative? ----------
dark = dark_levels(tr)
rows = []
for w in USED:
    k = col(w)
    pre = seg(150, 185)[k].mean() - dark[k]; post = seg(230, 265)[k].mean() - dark[k]
    # local linear extrapolation of pre trend to t=247 to remove slope
    s = seg(120, 185); p = np.polyfit(s.t, s[k] - dark[k], 1)
    pre_ex = np.polyval(p, 247.5)
    rows.append(dict(wl=w, dark=dark[k], pre=pre, post=post, delta_counts=post - pre, delta_pct=100 * (post / pre - 1),
                     delta_counts_detrended=post - pre_ex, delta_pct_detrended=100 * (post / pre_ex - 1)))
ev = pd.DataFrame(rows); ev.to_csv(os.path.join(T, "C_event_raw_channels.csv"), index=False)
print(ev.round(2).to_string())
k1, k2 = "w179p8", "w179p8b"
for k in [c for c in tr.columns if c.startswith("w179")]:
    print(k, "pre", seg(150, 185)[k].mean().round(2), "post", seg(230, 265)[k].mean().round(2), "dark", round(dark[k], 2), "late", seg(500, 565)[k].mean().round(2))

res["t0_icp_convention"] = str(t0)
json.dump(res, open(os.path.join(T, "C_basics.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
