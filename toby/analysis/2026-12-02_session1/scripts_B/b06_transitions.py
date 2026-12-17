"""b06: transition detection with drift-aware, family-wise statistics (task 3).

Series: 10 channels + 14 ratios, log scale, 30 s after ICP on .. RF off.
Methods (all implemented here in numpy; the 'ruptures' package is not installed):
  1. local matched filters scanned over time: STEP (level jump, common local slope)
     and KINK (slope change, continuous), half-windows 15 s and 30 s;
  2. smoothed derivative (Savitzky-Golay, 20 s);
  3. CUSUM of standardised residuals (late window);
  4. piecewise-linear segmentation: exact optimal partitioning (the optimum PELT
     finds) and greedy binary segmentation, penalty inflated for autocorrelation;
  5. Bayesian online changepoint detection (Adams & MacKay) on 5 s slopes.
Nulls: the nuisance is smooth drift + slow wiggles, so surrogates are
  (a) cubic drift + AR(1) residual bootstrap and (b) cubic drift + circular
  block bootstrap (60 s blocks, same blocks for every channel so cross-channel
  correlation is kept), both built from the post-event window 240 s .. RF off.
  Family-wise threshold = 95th percentile of the MAXIMUM statistic over all
  series x times x window lengths.
Also: timing of the ~3.4 min event per series (ramp fit + block bootstrap), and
process correlates of the late-window steps.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter
from scipy.special import gammaln
from b00_common import *
from b04_ratios import RATIOS  # noqa: E402  (re-runs b04, cheap)

rng = np.random.default_rng(1202)
X = load_trend()
D = load_datalog()
tl = timeline(X, D)
t_on = tl["t_on"]
ts_all = secs(X.index, t_on)
T_END = tl["icp_seconds"]
out = []
P = out.append

m = (ts_all >= 30) & (ts_all <= T_END - 3)
ts = ts_all[m]
S = {}
for k in USED:
    S[k] = np.log(X[k].values[m])
for name, a, b, _ in RATIOS:
    S[name] = np.log(X[a].values[m] / X[b].values[m])
NAMES = list(S)
n = len(ts)
DT = 0.5
LATE0 = 240.0
late = ts >= LATE0

# ------------------------------------------------------------------ matched filters
def scan_filters(y, W):
    """Return (step_z, kink_z) arrays (NaN at the edges). Local model on [tau-W, tau+W):
       step: y = a + b*x + delta*H(x)     -> delta / se
       kink: y = a + b*x + kappa*max(x,0) -> kappa / se     (x = t - tau)"""
    w = int(round(W / DT))
    x = (np.arange(-w, w)) * DT + DT / 2
    H = (x > 0).astype(float)
    R = np.maximum(x, 0.0)
    step = np.full(len(y), np.nan)
    kink = np.full(len(y), np.nan)
    for design, outarr in ((np.vstack([np.ones_like(x), x, H]).T, step), (np.vstack([np.ones_like(x), x, R]).T, kink)):
        pinv = np.linalg.pinv(design)
        hat = design @ pinv
        cvar = np.linalg.inv(design.T @ design)[2, 2]
        dof = 2 * w - 3
        # sliding windows
        Y = np.lib.stride_tricks.sliding_window_view(y, 2 * w)       # (n-2w+1, 2w)
        coef = Y @ pinv[2]
        res = Y - Y @ hat.T
        s2 = (res ** 2).sum(1) / dof
        z = coef / np.sqrt(s2 * cvar)
        outarr[w:w + len(z)] = z
    return step, kink


def all_stats(Sd):
    """dict name -> dict of z arrays for W in (15, 30)."""
    res = {}
    for nm, y in Sd.items():
        d = {}
        for W in (15, 30):
            st, kk = scan_filters(y, W)
            d[("step", W)] = st
            d[("kink", W)] = kk
        res[nm] = d
    return res


obs = all_stats(S)

# ------------------------------------------------------------------ surrogates (nulls)
tn = (ts[late] - ts[late].mean()) / (ts[late].max() - ts[late].min()) * 2
B = np.vstack([tn ** j for j in range(4)]).T
resid = {nm: S[nm][late] - B @ np.linalg.lstsq(B, S[nm][late], rcond=None)[0] for nm in USED}   # channels only
nl = late.sum()
Rm = np.vstack([resid[k] for k in USED]).T              # (nl, 10)
phi = np.array([acf(Rm[:, j], 1)[1] for j in range(len(USED))])
innov = Rm[1:] - Rm[:-1] * phi[None, :]


def surrogate(kind):
    """length-n multichannel log series = AR(1)/block-bootstrap noise (drift-free: the filters
    remove any local linear trend, and the cubic drift curvature over 60 s is negligible)."""
    if kind == "ar1":
        e = innov[rng.integers(0, len(innov), size=n)]            # joint resampling keeps cross-correlation
        x = np.zeros((n, len(USED)))
        x[0] = Rm[rng.integers(0, nl)]
        for i in range(1, n):
            x[i] = phi * x[i - 1] + e[i]
    else:
        blk = 120
        starts = rng.integers(0, nl, size=int(np.ceil(n / blk)))
        idx = np.concatenate([(s + np.arange(blk)) % nl for s in starts])[:n]
        x = Rm[idx]
    Sd = {k: x[:, j] for j, k in enumerate(USED)}
    for name, a, b, _ in RATIOS:
        Sd[name] = Sd[a] - Sd[b]
    return Sd


NSUR = 200
null = {"ar1": [], "block": []}
null_series = {"ar1": [], "block": []}
for kind in null:
    for _ in range(NSUR):
        st = all_stats(surrogate(kind))
        per = {nm: max(np.nanmax(np.abs(v)) for v in st[nm].values()) for nm in NAMES}
        null[kind].append(max(per.values()))
        null_series[kind].append(per)
thr = {k: float(np.percentile(v, 95)) for k, v in null.items()}
P("=== matched-filter scan: family-wise 95 % thresholds on max |z| over 24 series x time x {step,kink} x {15,30 s} ===")
P(f"AR(1)-residual-bootstrap null: {thr['ar1']:.2f};  60 s block-bootstrap null (keeps this run's own slow wiggles): {thr['block']:.2f}")
P(f"lag-1 autocorrelation of cubic-detrended late residuals per channel: " + ", ".join(f"{k} {p:+.2f}" for k, p in zip(USED, phi)))
ne_rows = []
for j, k in enumerate(USED):
    ne, tau = n_eff(Rm[:, j])
    ne_rows.append(f"{k} n={nl} n_eff={ne:.0f} (tau={tau:.1f} pts)")
P("effective sample size (late window): " + "; ".join(ne_rows))

# ------------------------------------------------------------------ list of detections
det = []
for nm in NAMES:
    for (kind, W), z in obs[nm].items():
        az = np.abs(np.nan_to_num(z))
        # local maxima above the AR(1) family-wise threshold, at least 25 s apart
        order = np.argsort(-az)
        taken = []
        for i in order:
            if az[i] < thr["ar1"]:
                break
            if all(abs(ts[i] - ts[j]) > 25 for j in taken):
                taken.append(i)
                det.append({"series": nm, "filter": kind, "W_s": W, "t_s": ts[i], "z": z[i],
                            "exceeds_block_null": az[i] > thr["block"]})
DET = pd.DataFrame(det)
DET["clock"] = [(t_on + pd.Timedelta(seconds=float(t))).strftime("%H:%M:%S") for t in DET.t_s]
DET.to_csv(TAB / "matched_filter_detections.csv", index=False, float_format="%.3f")
# cluster detections in time (20 s bins)
DET["bin"] = (DET.t_s // 20) * 20
cl = DET.groupby("bin").agg(n_det=("z", "size"), n_series=("series", "nunique"), max_abs_z=("z", lambda v: np.abs(v).max()),
                            n_exceed_block=("exceeds_block_null", "sum")).reset_index()
cl["clock"] = [(t_on + pd.Timedelta(seconds=float(t))).strftime("%H:%M:%S") for t in cl.bin]
P("\ndetections above the AR(1) family-wise threshold, clustered in 20 s bins (t = s after ICP on):")
P(cl.to_string())
cl.to_csv(TAB / "matched_filter_clusters.csv", index=False, float_format="%.3f")

# per-series maximum and empirical family-wise p-value
rows = []
for nm in NAMES:
    best = None
    for (kind, W), z in obs[nm].items():
        i = int(np.nanargmax(np.abs(z)))
        if best is None or abs(z[i]) > abs(best[3]):
            best = (kind, W, ts[i], z[i])
    # second strongest feature outside the event window (t > 240 s)
    best2 = None
    for (kind, W), z in obs[nm].items():
        zz = np.where(ts > LATE0 + 30, np.abs(np.nan_to_num(z)), 0)
        i = int(np.argmax(zz))
        if best2 is None or zz[i] > abs(best2[3]):
            best2 = (kind, W, ts[i], z[i])
    p_fw_ar = (1 + np.sum(np.array(null["ar1"]) >= abs(best[3]))) / (NSUR + 1)
    p_fw_bl = (1 + np.sum(np.array(null["block"]) >= abs(best[3]))) / (NSUR + 1)
    p2_ar = (1 + np.sum(np.array(null["ar1"]) >= abs(best2[3]))) / (NSUR + 1)
    p2_bl = (1 + np.sum(np.array(null["block"]) >= abs(best2[3]))) / (NSUR + 1)
    rows.append({"series": nm, "best_filter": f"{best[0]}{best[1]}", "t_best_s": best[2], "z_best": best[3],
                 "p_fw_ar1": p_fw_ar, "p_fw_block": p_fw_bl,
                 "late_best_filter": f"{best2[0]}{best2[1]}", "t_late_best_s": best2[2], "z_late_best": best2[3],
                 "late_p_fw_ar1": p2_ar, "late_p_fw_block": p2_bl})
MF = pd.DataFrame(rows)
MF.to_csv(TAB / "matched_filter_per_series.csv", index=False, float_format="%.4g")
pd.set_option("display.width", 250, "display.max_columns", 30)
P("\nper-series strongest feature (whole window) and strongest feature after 270 s; empirical family-wise p (floor 1/201 = 0.005):")
P(MF.round(3).to_string())

# ------------------------------------------------------------------ event timing: ramp fit
def ramp_fit(t, y, t1grid, t2min=4.0, t2max=250.0):
    """y = a + b*(t - t1) for t < t1 ; linear ramp from t1 to t2 by amount D ; then a + D + c*(t - t2).
    Grid search on (t1, t2); linear in (a, b, D, c)."""
    best = (np.inf, None)
    for t1 in t1grid:
        for t2 in np.arange(t1 + t2min, t2max + 0.1, 2.0):
            f1 = np.where(t < t1, t - t1, 0.0)
            f2 = np.clip((t - t1) / (t2 - t1), 0, 1)
            f3 = np.where(t > t2, t - t2, 0.0)
            A = np.vstack([np.ones_like(t), f1, f2, f3]).T
            co, *_ = np.linalg.lstsq(A, y, rcond=None)
            r = y - A @ co
            rss = r @ r
            if rss < best[0]:
                best = (rss, (t1, t2, co, r))
    return best


mw = (ts >= 120) & (ts <= 300)
tw = ts[mw]
t1grid = np.arange(160.0, 222.1, 2.0)
ev_rows = []
EVSER = USED + ["F685/Ar750", "F703/Ar707", "F685/Ar707", "CN387/Ar750", "CN387/N337", "X439/Ar420", "N337/Ar750",
                "H656/Ar750", "Ar420/Ar750", "Ar707/Ar750"]
for nm in EVSER:
    y = S[nm][mw]
    rss, (t1, t2, co, r) = ramp_fit(tw, y, t1grid)
    # null model without a ramp: single straight line + quadratic
    A0 = np.vstack([np.ones_like(tw), tw - tw.mean(), (tw - tw.mean()) ** 2]).T
    r0 = y - A0 @ np.linalg.lstsq(A0, y, rcond=None)[0]
    # block bootstrap (20 s blocks) of residuals -> CI on t1, t2, amplitude
    bt = []
    fit = y - r
    blk = 40
    for _ in range(60):
        starts = rng.integers(0, len(r), size=int(np.ceil(len(r) / blk)))
        idx = np.concatenate([(s + np.arange(blk)) % len(r) for s in starts])[:len(r)]
        _, (b1, b2, bco, _) = ramp_fit(tw, fit + r[idx], t1grid[::2])
        bt.append((b1, b2, bco[2]))
    bt = np.array(bt)
    ev_rows.append({"series": nm, "onset_s": t1, "onset_lo": np.percentile(bt[:, 0], 2.5), "onset_hi": np.percentile(bt[:, 0], 97.5),
                    "end_s": t2, "end_lo": np.percentile(bt[:, 1], 2.5), "end_hi": np.percentile(bt[:, 1], 97.5),
                    "mid_s": 0.5 * (t1 + t2), "duration_s": t2 - t1,
                    "change_pct": 100 * (np.exp(co[2]) - 1), "change_lo": 100 * (np.exp(np.percentile(bt[:, 2], 2.5)) - 1),
                    "change_hi": 100 * (np.exp(np.percentile(bt[:, 2], 97.5)) - 1),
                    "slope_before_pct_min": 100 * co[1] * 60, "slope_after_pct_min": 100 * co[3] * 60,
                    "resid_sd_pct": 100 * r.std(), "change_over_resid_sd": abs(co[2]) / r.std(),
                    "rss_ratio_vs_smooth_quadratic": rss / (r0 @ r0)})
EV = pd.DataFrame(ev_rows)
EV["onset_clock"] = [(t_on + pd.Timedelta(seconds=float(t))).strftime("%H:%M:%S") for t in EV.onset_s]
EV["end_clock"] = [(t_on + pd.Timedelta(seconds=float(t))).strftime("%H:%M:%S") for t in EV.end_s]
EV.to_csv(TAB / "event_ramp_fits.csv", index=False, float_format="%.4g")
P("\n=== the ~3.4 min event: ramp fit per series on 120-300 s (log scale), 95 % block-bootstrap intervals ===")
P(EV.round(2).to_string())
big = EV[EV.change_over_resid_sd > 8]
P(f"series with |change| > 8 residual sd: {len(big)} of {len(EV)}; onset median {big.onset_s.median():.0f} s "
  f"(range {big.onset_s.min():.0f}-{big.onset_s.max():.0f}); end median {big.end_s.median():.0f} s (range {big.end_s.min():.0f}-{big.end_s.max():.0f})")

# ------------------------------------------------------------------ segmentation (2 s bins)
def binned(y, t, w=4):
    k = len(y) // w
    return y[:k * w].reshape(k, w).mean(1), t[:k * w].reshape(k, w).mean(1)


def seg_cost_matrix(y, t, minlen):
    """cost[i, j] = RSS of a straight-line fit to y[i:j] (j exclusive), via prefix sums."""
    N = len(y)
    c1 = np.concatenate([[0], np.cumsum(np.ones(N))]); cx = np.concatenate([[0], np.cumsum(t)])
    cy = np.concatenate([[0], np.cumsum(y)]); cxx = np.concatenate([[0], np.cumsum(t * t)])
    cxy = np.concatenate([[0], np.cumsum(t * y)]); cyy = np.concatenate([[0], np.cumsum(y * y)])

    def cost(i, j):
        nn = c1[j] - c1[i]; sx = cx[j] - cx[i]; sy = cy[j] - cy[i]
        sxx = cxx[j] - cxx[i]; sxy = cxy[j] - cxy[i]; syy = cyy[j] - cyy[i]
        den = nn * sxx - sx * sx
        b = (nn * sxy - sx * sy) / den
        a = (sy - b * sx) / nn
        return max(syy - a * sy - b * sxy, 0.0)
    return cost


def optimal_partition(y, t, pen, minlen=8):
    N = len(y)
    cost = seg_cost_matrix(y, t, minlen)
    F = np.full(N + 1, np.inf); F[0] = -pen
    last = np.zeros(N + 1, dtype=int)
    for j in range(minlen, N + 1):
        best, arg = np.inf, 0
        for i in range(0, j - minlen + 1):
            if i != 0 and i < minlen:
                continue
            v = F[i] + cost(i, j) + pen
            if v < best:
                best, arg = v, i
        F[j], last[j] = best, arg
    cps, j = [], N
    while j > 0:
        i = last[j]
        if i > 0:
            cps.append(i)
        j = i
    return sorted(cps)


def binseg(y, t, pen, minlen=8):
    cost = seg_cost_matrix(y, t, minlen)
    segs, cps = [(0, len(y))], []
    while True:
        best = (0, None, None)
        for (i, j) in segs:
            if j - i < 2 * minlen:
                continue
            c0 = cost(i, j)
            for k in range(i + minlen, j - minlen + 1):
                g = c0 - cost(i, k) - cost(k, j)
                if g > best[0]:
                    best = (g, k, (i, j))
        if best[1] is None or best[0] < pen:
            break
        g, k, (i, j) = best
        segs.remove((i, j)); segs += [(i, k), (k, j)]
        cps.append(k)
    return sorted(cps)


SEGSER = ["Ar750", "Ar420", "F685", "F703", "CN387", "N337", "X439", "X298", "H656", "Ar707",
          "F685/Ar750", "F703/Ar707", "F685/Ar707", "CN387/Ar750", "CN387/N337", "X439/Ar420", "Ar420/Ar750", "Ar707/Ar750"]
seg_rows = []
P("\n=== piecewise-linear segmentation (2 s bins; penalty = 3 params x sigma^2 x log(n) x tau_int; min segment 16 s) ===")
for nm in SEGSER:
    yb, tb = binned(S[nm], ts, 4)
    # noise variance of 2 s bins from second differences (robust), autocorrelation inflation from the late residuals
    d2 = yb[2:] - 2 * yb[1:-1] + yb[:-2]
    s2 = (1.4826 * np.median(np.abs(d2 - np.median(d2)))) ** 2 / 6.0
    lb = tb >= LATE0
    tnb = (tb[lb] - tb[lb].mean()) / np.ptp(tb[lb]) * 2
    Bb = np.vstack([tnb ** j for j in range(4)]).T
    rb = yb[lb] - Bb @ np.linalg.lstsq(Bb, yb[lb], rcond=None)[0]
    _, tau = n_eff(rb)
    pen = 3 * s2 * np.log(len(yb)) * max(tau, 1.0)
    cp_op = optimal_partition(yb, tb, pen)
    cp_bs = binseg(yb, tb, pen)
    seg_rows.append({"series": nm, "tau_int_bins": tau, "n_cp_optimal": len(cp_op),
                     "cp_optimal_s": " ".join(f"{tb[i]:.0f}" for i in cp_op),
                     "n_cp_binseg": len(cp_bs), "cp_binseg_s": " ".join(f"{tb[i]:.0f}" for i in cp_bs)})
    P(f"{nm:12s} tau_int {tau:5.1f} bins | optimal partitioning: {seg_rows[-1]['cp_optimal_s'] or '-'} | binary segmentation: {seg_rows[-1]['cp_binseg_s'] or '-'}")
SEG = pd.DataFrame(seg_rows)
SEG.to_csv(TAB / "segmentation_changepoints.csv", index=False)
allcp = np.array([float(v) for r in seg_rows for v in r["cp_optimal_s"].split()])
hist, edges = np.histogram(allcp, bins=np.arange(30, T_END + 20, 20))
P("optimal-partitioning changepoints pooled over series, per 20 s bin (bins with >= 4 series):")
for h, e in zip(hist, edges[:-1]):
    if h >= 4:
        P(f"  {e:5.0f}-{e+20:5.0f} s ({(t_on + pd.Timedelta(seconds=float(e))).strftime('%H:%M:%S')}): {h} changepoints")

# ------------------------------------------------------------------ CUSUM (late window) + SG derivative
P("\n=== CUSUM of standardised cubic-detrended residuals, late window (max |CUSUM| / sqrt(n)); block-bootstrap p ===")
cus_rows = []
for nm in ["Ar750", "Ar420", "F685", "F703", "CN387", "N337", "X439", "F685/Ar750", "F703/Ar707", "CN387/N337", "X439/Ar420", "Ar420/Ar750"]:
    y = S[nm][late]
    r = y - B @ np.linalg.lstsq(B, y, rcond=None)[0]
    z = r / r.std()
    cs = np.cumsum(z) / np.sqrt(len(z))
    i = int(np.argmax(np.abs(cs)))
    stat = abs(cs[i])
    nb = []
    for _ in range(300):
        starts = rng.integers(0, len(r), size=int(np.ceil(len(r) / 120)))
        idx = np.concatenate([(s + np.arange(120)) % len(r) for s in starts])[:len(r)]
        rr = r[idx]
        rr = rr - B @ np.linalg.lstsq(B, rr, rcond=None)[0]
        nb.append(np.max(np.abs(np.cumsum(rr / rr.std()) / np.sqrt(len(rr)))))
    p = (1 + np.sum(np.array(nb) >= stat)) / 301
    cus_rows.append({"series": nm, "max_cusum": stat, "t_s": ts[late][i], "p_block": p})
    P(f"{nm:12s} max|CUSUM| {stat:6.2f} at {ts[late][i]:5.0f} s  block-bootstrap p = {p:.3f}")
pd.DataFrame(cus_rows).to_csv(TAB / "cusum_late.csv", index=False, float_format="%.4g")
P("  (a detrended residual always has a CUSUM excursion; p is NOT family-wise corrected over the 12 series: multiply by 12.)")

P("\n=== smoothed derivative (SG 20 s, %/min): extreme slopes; robust z vs the late-window slope distribution ===")
der_rows = []
for nm in USED + ["F685/Ar750", "F703/Ar707", "CN387/N337", "X439/Ar420", "Ar420/Ar750"]:
    dy = savgol_filter(S[nm], 41, 2, deriv=1, delta=DT) * 6000.0       # % per min
    med = np.median(dy[late]); mad = 1.4826 * np.median(np.abs(dy[late] - med))
    z = (dy - med) / mad
    i = int(np.argmax(np.abs(z)))
    zl = np.where(ts > LATE0 + 30, np.abs(z), 0); j = int(np.argmax(zl))
    der_rows.append({"series": nm, "t_max_s": ts[i], "slope_pct_min": dy[i], "robust_z": z[i],
                     "late_t_max_s": ts[j], "late_slope_pct_min": dy[j], "late_robust_z": z[j],
                     "late_median_slope": med, "late_mad": mad})
DER = pd.DataFrame(der_rows)
DER.to_csv(TAB / "derivative_extremes.csv", index=False, float_format="%.4g")
P(DER.round(2).to_string())

# ------------------------------------------------------------------ Bayesian online changepoint (5 s slopes)
def bocpd(x, hazard=1 / 40.0, mu0=0.0, kappa0=0.05, alpha0=1.0, beta0=None):
    """Adams & MacKay 2007, Normal-Gamma conjugate, constant hazard. Returns run-length MAP and P(r_t < 3)."""
    if beta0 is None:
        beta0 = np.var(x)
    T = len(x)
    Rl = np.zeros((T + 1, T + 1)); Rl[0, 0] = 1
    mu = np.array([mu0]); ka = np.array([kappa0]); al = np.array([alpha0]); be = np.array([beta0])
    pcp = np.zeros(T)
    for t_ in range(T):
        df = 2 * al
        scale = np.sqrt(be * (ka + 1) / (al * ka))
        zt = (x[t_] - mu) / scale
        logp = gammaln((df + 1) / 2) - gammaln(df / 2) - 0.5 * np.log(df * np.pi) - np.log(scale) - (df + 1) / 2 * np.log1p(zt ** 2 / df)
        pred = np.exp(logp)
        growth = Rl[t_, :t_ + 1] * pred * (1 - hazard)
        cp = np.sum(Rl[t_, :t_ + 1] * pred * hazard)
        Rl[t_ + 1, 1:t_ + 2] = growth
        Rl[t_ + 1, 0] = cp
        Rl[t_ + 1] /= Rl[t_ + 1].sum()
        mu_n = (ka * mu + x[t_]) / (ka + 1)
        be_n = be + ka * (x[t_] - mu) ** 2 / (2 * (ka + 1))
        mu = np.concatenate([[mu0], mu_n]); ka = np.concatenate([[kappa0], ka + 1])
        al = np.concatenate([[alpha0], al + 0.5]); be = np.concatenate([[beta0], be_n])
        pcp[t_] = Rl[t_ + 1, :3].sum()
    return pcp


P("\n=== Bayesian online changepoint detection on 5 s slopes (%/min), hazard 1/200 s ===")
boc_rows = []
for nm in ["F685/Ar750", "F703/Ar707", "CN387/N337", "CN387/Ar750", "X439/Ar420", "Ar420/Ar750", "Ar750", "Ar420", "F685", "CN387", "N337"]:
    yb, tb = binned(S[nm], ts, 10)
    sl = np.diff(yb) / 5.0 * 6000.0
    pcp = bocpd(sl)
    tt = tb[1:]
    idx = np.where(pcp > 0.5)[0]
    # group consecutive bins
    groups = []
    for i in idx:
        if groups and i - groups[-1][-1] <= 2:
            groups[-1].append(i)
        else:
            groups.append([i])
    times = [f"{tt[g[0]]:.0f}" for g in groups]
    boc_rows.append({"series": nm, "changepoints_s(P>0.5)": " ".join(times)})
    P(f"{nm:12s} run-length resets (P(r<3 bins) > 0.5) first detected at: {' '.join(times) or '-'}")
pd.DataFrame(boc_rows).to_csv(TAB / "bocpd_changepoints.csv", index=False)
P("  (online detection lags the true change by 1-3 bins = 5-15 s by construction.)")

# ------------------------------------------------------------------ late steps: sizes and process correlates
P("\n=== late-window step-like features: size per channel (30 s local step fit) and process correlates ===")
Dw = D.loc[(D.index >= t_on) & (D.index <= t_on + pd.Timedelta(seconds=T_END))]
tpz = secs(Dw.index, t_on)
pres = np.interp(ts, tpz, Dw["P2_Torr"].values * 1e3)
cf4 = np.interp(ts, tpz, Dw["MFC4_sccm"].values)
# candidate times = late clusters with the most series
cand = cl[(cl.bin > LATE0)].sort_values("n_series", ascending=False).head(4).bin.values
step_rows = []
for c0 in sorted(cand):
    # refine time: median t of detections in the bin
    tt0 = float(DET[(DET.bin == c0)].t_s.median())
    i0 = int(np.argmin(np.abs(ts - tt0)))
    row = {"t_s": tt0, "clock": (t_on + pd.Timedelta(seconds=tt0)).strftime("%H:%M:%S")}
    w = 60
    for nm in USED + ["F685/Ar750", "F703/Ar707", "CN387/N337", "X439/Ar420", "Ar420/Ar750"]:
        seg = S[nm][i0 - w:i0 + w]
        x = (np.arange(-w, w)) * DT + DT / 2
        A = np.vstack([np.ones_like(x), x, (x > 0).astype(float)]).T
        co = np.linalg.lstsq(A, seg, rcond=None)[0]
        row[nm] = 100 * co[2]
    row["P_before_mTorr"] = pres[i0 - 60:i0].mean(); row["P_after_mTorr"] = pres[i0:i0 + 60].mean()
    row["P_min_within_30s"] = pres[i0 - 60:i0 + 60].min()
    row["dCF4dt_sccm_min"] = (cf4[i0 + 60] - cf4[i0 - 60]) / 60 * 60
    step_rows.append(row)
ST = pd.DataFrame(step_rows)
ST.to_csv(TAB / "late_steps.csv", index=False, float_format="%.3f")
P(ST.round(2).T.to_string())
# lagged correlation of mid-band residuals with pressure
ml_ = late
def midres(v):
    r = v - B @ np.linalg.lstsq(B, v, rcond=None)[0]
    return pd.Series(r).rolling(21, center=True, min_periods=5).mean().values
pm = midres(np.log(pres[ml_]))
P("lagged correlation (mid-band, 10 s smoothed, late window) between channel residual and pressure residual; lag > 0 = OES follows pressure:")
for nm in ["Ar750", "Ar420", "CN387", "N337", "F685", "Ar420/Ar750", "F685/Ar750"]:
    v = midres(S[nm][ml_])
    best = max(((np.corrcoef(v[max(0, L):len(v) + min(0, L)], pm[max(0, -L):len(pm) - max(0, L)])[0, 1], L * DT)
                for L in range(-80, 81, 4)), key=lambda q: abs(q[0]))
    r0 = np.corrcoef(v, pm)[0, 1]
    P(f"  {nm:12s} r(lag 0) = {r0:+.2f}; strongest r = {best[0]:+.2f} at lag {best[1]:+.0f} s")
# periodicity of the steps: autocorrelation of |kink z| pooled over bright channels
pool = np.nanmean([np.abs(obs[k][("step", 15)]) for k in ["Ar750", "Ar420", "CN387", "N337", "X439"]], axis=0)
pl = pool[late]; pl = np.nan_to_num(pl - np.nanmean(pl))
ac = acf(pl, 700)
lags = np.arange(len(ac)) * DT
i = 120 + int(np.argmax(ac[120:]))
P(f"autocorrelation of the pooled |step z| trace (late window): largest peak beyond 60 s at lag {lags[i]:.0f} s (r = {ac[i]:.2f})"
  " -> the three visible steps are spaced ~215 s apart, but three events cannot establish a period.")

# ------------------------------------------------------------------ figures
cols = {"Ar750": "#1f77b4", "Ar707": "#17becf", "Ar420": "#9467bd", "F703": "#ff7f0e", "F685": "#d62728",
        "H656": "#e377c2", "X439": "#8c564b", "CN387": "#2ca02c", "N337": "#7f7f7f", "X298": "#bcbd22"}
segmap = {r["series"]: [float(v) for v in r["cp_optimal_s"].split()] for r in seg_rows}

# B02: key ratios with smoothed trend and changepoints
KEY = [("F685/Ar750", "#d62728"), ("F703/Ar707", "#ff7f0e"), ("CN387/N337", "#2ca02c"), ("X439/Ar420", "#8c564b"),
       ("Ar420/Ar750", "#9467bd"), ("Ar707/Ar750", "#17becf")]
fig, axs = plt.subplots(len(KEY) + 1, 1, figsize=(11, 16), sharex=True)
for ax, (nm, c) in zip(axs, KEY):
    y = np.exp(S[nm])
    ax.plot(ts / 60, y, color="0.78", lw=0.5)
    ax.plot(ts / 60, np.exp(savgol_filter(S[nm], 41, 2)), color=c, lw=1.6)
    for cp in segmap.get(nm, []):
        ax.axvline(cp / 60, color="k", ls=":", lw=1.0)
    ax.axvspan(EV_ON / 60, EV_END / 60, color="gold", alpha=0.35, lw=0)
    cls = [r[3] for r in RATIOS if r[0] == nm][0]
    a_, b_ = [(r[1], r[2]) for r in RATIOS if r[0] == nm][0]
    e = EV[EV.series == nm]
    txt = f"  event: {e.change_pct.iloc[0]:+.0f} % over {e.onset_s.iloc[0]:.0f}-{e.end_s.iloc[0]:.0f} s" if len(e) else ""
    ax.set_title(f"{WL[a_]:.1f} / {WL[b_]:.1f} nm   ({cls}){txt}", fontsize=10, loc="left")
    ax.grid(alpha=0.3); ax.set_ylabel("ratio")
ax = axs[-1]
z = np.nanmax([np.abs(obs[nm][k]) for nm in NAMES for k in obs[nm]], axis=0)
ax.semilogy(ts / 60, z, color="k", lw=0.9, label="max |z| over 24 series x 4 matched filters")
ax.axhline(thr["ar1"], color="#1f77b4", ls="--", label=f"family-wise 95 % null, AR(1) surrogates ({thr['ar1']:.1f})")
ax.axhline(thr["block"], color="#d62728", ls="--", label=f"family-wise 95 % null, 60 s block bootstrap ({thr['block']:.1f})")
ax.axvspan(EV_ON / 60, EV_END / 60, color="gold", alpha=0.35, lw=0)
ax.set_ylabel("max |z|"); ax.set_xlabel("time since ICP on (min)", fontsize=12); ax.grid(alpha=0.3, which="both"); ax.legend(fontsize=8.5, loc="upper right")
ax.set_xlim(0, T_END / 60 + 0.1)
fig.suptitle("Key ratios (grey raw 0.5 s, colour 20 s smoothing); dotted = piecewise-linear changepoints (optimal partitioning)\n"
             "gold = multi-channel event 188-226 s after ICP on (11:35:09-11:35:47 PC clock)", fontsize=11.5)
fig.tight_layout()
fig.savefig(FIG / "B02_key_ratios_changepoints.png", dpi=125)
plt.close(fig)

# B08: zoom on late step features with pressure
fig, axs = plt.subplots(4, 1, figsize=(11, 12), sharex=True)
ml2 = ts >= 230
for k in ["Ar750", "Ar420", "CN387", "N337", "X439"]:
    r = S[k][late] - B @ np.linalg.lstsq(B, S[k][late], rcond=None)[0]
    axs[0].plot(ts[late] / 60, 100 * pd.Series(r).rolling(11, center=True, min_periods=1).mean(), color=cols[k], lw=1.1, label=f"{WL[k]:.1f} nm")
axs[0].set_ylabel("residual from cubic drift (%)"); axs[0].legend(fontsize=8.5, ncol=5, loc="lower center"); axs[0].set_ylim(-1.6, 1.6)
axs[0].set_title("(a) Bright single channels after removing a cubic drift (5 s smoothing): common step-like features", fontsize=10, loc="left")
for nm, c in (("Ar420/Ar750", "#9467bd"), ("F685/Ar750", "#d62728"), ("F703/Ar707", "#ff7f0e"), ("CN387/N337", "#2ca02c")):
    r = S[nm][late] - B @ np.linalg.lstsq(B, S[nm][late], rcond=None)[0]
    axs[1].plot(ts[late] / 60, 100 * pd.Series(r).rolling(21, center=True, min_periods=1).mean(), color=c, lw=1.1, label=nm)
axs[1].set_ylabel("residual from cubic drift (%)"); axs[1].legend(fontsize=8.5, ncol=4, loc="lower center"); axs[1].set_ylim(-1.6, 1.6)
axs[1].set_title("(b) Ratios, same treatment (10 s smoothing): do the steps survive?", fontsize=10, loc="left")
axs[2].plot(ts[late] / 60, pres[late], color="0.6", lw=0.6)
axs[2].plot(ts[late] / 60, pd.Series(pres[late]).rolling(31, center=True, min_periods=1).mean(), color="k", lw=1.3)
axs[2].set_ylabel("PRES2 (mTorr)")
axs[2].set_title("(c) Process pressure (set point 10 mTorr was never reached; PID kept raising the flows)", fontsize=10, loc="left")
dcf = savgol_filter(cf4, 61, 2, deriv=1, delta=DT) * 60
axs[3].plot(ts[late] / 60, dcf[late], color="#d62728", lw=1.2)
axs[3].set_ylabel("d(CF4 flow)/dt (sccm/min)"); axs[3].set_xlabel("time since ICP on (min)", fontsize=12)
axs[3].set_title("(d) Rate at which the PID was adding CF4", fontsize=10, loc="left")
for ax in axs:
    ax.grid(alpha=0.3)
    for _, r in ST.iterrows():
        ax.axvline(r.t_s / 60, color="gold", lw=2.5, alpha=0.7)
    for rate_, lab in ((15.0, "15"), (12.7, "12.7"), (20.9, "20.9")):
        tc_ = D0_MEAN / rate_
        ax.axvline(tc_, color="#1f77b4", ls="--", lw=1)
for rate_, lab in ((15.0, "15 nm/min"), (12.7, "12.7 nm/min"), (20.9, "20.9 nm/min")):
    axs[0].text(D0_MEAN / rate_ + 0.05, 1.25, f"clear if\n{lab}", color="#1f77b4", fontsize=8)
fig.suptitle("Post-event window: small (~1 %) common-mode steps (gold) vs historical-rate clear times (blue dashed)", fontsize=12)
fig.tight_layout()
fig.savefig(FIG / "B08_late_window_steps.png", dpi=125)
plt.close(fig)

(TAB / "b06_log.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
