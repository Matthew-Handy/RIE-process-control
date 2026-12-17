"""b05: thin-film interference (task 4).

(A) expected fringe periods / extrema / modulation bounds per channel;
(B) model-free extrema of each channel in the first minutes of ICP plasma;
(C) do the blue/UV minima fall on ONE thickness-vs-time line?  regression,
    extrapolation to d = 0 (compare with the chemistry event) and to t = 0
    (compare with the F20 thickness), wavelength-label permutation test and a
    Monte-Carlo 'arbitrary transient' null;
(D) late-clear template test + periodogram in the post-event window.
"""
import itertools
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter, argrelextrema, lombscargle
from b00_common import *

rng = np.random.default_rng(20261202)
X = load_trend()
D = load_datalog()
tl = timeline(X, D)
ts = secs(X.index, tl["t_on"])
T_END = tl["icp_seconds"]
out = []
P = out.append

# ---------------------------------------------------------------- (A) theory
rows = []
for k in USED:
    wl = WL[k]
    ex = r_extrema(wl, 160.0)
    rmin = min(e[2] for e in ex if e[1] == "min")
    rb = float(refl(wl, 0.0))
    rows.append({
        "key": k, "wavelength_nm": wl, "n_SiO2": float(n_sio2(wl)[0]),
        "period_nm_normal": fringe_period(wl, 0), "period_nm_30deg": fringe_period(wl, 30),
        "period_nm_60deg": fringe_period(wl, 60),
        "fringes_in_148.6nm": D0_MEAN / fringe_period(wl, 0),
        "R_bareSi": rb, "R_min": rmin, "R_at_148.6nm": float(refl(wl, D0_MEAN)),
        "max_swing_pct_g1": 100 * ((1 + rb) / (1 + rmin) - 1),
        "extrema_below_149nm": "; ".join(f"{t} at {d:.1f} nm" for d, t, _ in ex if d < 149.0),
        "period_min_at_10.75nm/min": fringe_period(wl, 0) / 10.75,
        "period_min_at_15nm/min": fringe_period(wl, 0) / 15.0,
        "period_min_at_45nm/min": fringe_period(wl, 0) / 45.0,
    })
TH = pd.DataFrame(rows)
TH.to_csv(TAB / "fringe_theory.csv", index=False, float_format="%.4g")
P("=== (A) thin-film theory, vacuum/SiO2/Si, normal incidence ===")
P(TH[["key", "wavelength_nm", "period_nm_normal", "period_nm_30deg", "period_nm_60deg", "fringes_in_148.6nm",
      "R_bareSi", "R_min", "R_at_148.6nm", "max_swing_pct_g1", "extrema_below_149nm"]].round(3).to_string())

# ---------------------------------------------------------------- (B) observed extrema
W0, W1 = 20.0, 230.0      # search window, s after ICP on (pressure settles by ~25 s)


def extrema_times(y, t, win=31, order=20, lo=W0, hi=W1):
    ys = savgol_filter(y, win, 2)
    m = (t >= lo) & (t <= hi)
    tt, yy = t[m], ys[m]
    mi = [(float(tt[i]), "min") for i in argrelextrema(yy, np.less, order=order)[0]]
    ma = [(float(tt[i]), "max") for i in argrelextrema(yy, np.greater, order=order)[0]]
    return sorted(mi + ma)


def sg_extremum_near(y, t, t0, typ, win=41, tol=15.0):
    """Location of the SG-smoothed extremum of the given type nearest to t0 (within tol)."""
    cand = [tt for tt, ty in extrema_times(y, t, win) if ty == typ and abs(tt - t0) <= tol]
    return min(cand, key=lambda v: abs(v - t0)) if cand else np.nan


obs_rows = []
for k in USED:
    y = X[k].values
    ys41 = savgol_filter(y, 41, 2)
    resid41 = y - ys41
    for (t0, typ) in extrema_times(y, ts, 41):
        # (1) the extremum must exist for every smoothing window from 10 to 30 s
        found = [sg_extremum_near(y, ts, t0, typ, win) for win in (21, 31, 41, 61)]
        if not np.all(np.isfinite(found)):
            continue
        tv = float(np.median(found))
        # (2) significance of the curvature: local quadratic over +-25 s, t-statistic of the x^2 term
        m = (ts >= tv - 25) & (ts <= tv + 25)
        xx = ts[m] - tv
        Aq = np.vstack([xx ** 2, xx, np.ones_like(xx)]).T
        pq, *_ = np.linalg.lstsq(Aq, y[m], rcond=None)
        rq = y[m] - Aq @ pq
        cov = np.linalg.inv(Aq.T @ Aq) * rq.var(ddof=3)
        tstat = pq[0] / np.sqrt(cov[0, 0])
        # (3) noise uncertainty of the location: residual bootstrap around the SG-41 smooth
        bt = []
        for _ in range(200):
            yb = ys41 + rng.choice(resid41, size=len(y), replace=True)
            tb = sg_extremum_near(yb, ts, tv, typ, 41, tol=25.0)
            if np.isfinite(tb):
                bt.append(tb)
        # (4) systematic: a multiplicative baseline tilt of +-0.1 %/s (6 %/min) moves shallow extrema
        sh = []
        for s_ in (-1e-3, 1e-3):
            tb = sg_extremum_near(y * np.exp(s_ * (ts - tv)), ts, tv, typ, 41, tol=40.0)
            sh.append(tb - tv if np.isfinite(tb) else np.nan)
        obs_rows.append({"key": k, "wavelength_nm": WL[k], "type": typ, "t_s": tv,
                         "t_sd_noise_s": float(np.std(bt)) if len(bt) > 20 else np.nan,
                         "boot_found_frac": len(bt) / 200.0,
                         "t_spread_smoothing_s": float(np.ptp(found)),
                         "t_shift_tilt_minus_s": sh[0], "t_shift_tilt_plus_s": sh[1],
                         "curvature_counts_per_s2": pq[0], "depth_over_noise": abs(tstat)})
OBS = pd.DataFrame(obs_rows)
OBS = OBS[OBS["depth_over_noise"] > 5].reset_index(drop=True)   # |t| of curvature > 5
P("\n=== (B) observed extrema, 20-230 s after ICP on (present for all 10-30 s smoothing windows; curvature |t| > 5; column depth_over_noise = |t|) ===")
P(OBS.round(2).to_string())

EV0, EV1 = EV_ON, EV_END    # chemistry-event window (b00_common), s after ICP on
OBS["t_shift_tilt_minus_s"] = OBS["t_shift_tilt_minus_s"].fillna(20.0)
OBS["t_shift_tilt_plus_s"] = OBS["t_shift_tilt_plus_s"].fillna(-20.0)
OBS["t_sd_noise_s"] = OBS["t_sd_noise_s"].fillna(5.0)
# map: last minimum before the event  <->  first R minimum above d = 0 (quarter-wave-like)
d_qw = {k: [d for d, t, _ in r_extrema(WL[k], 160.0) if t == "min"][0] for k in USED}
d_hw = {k: ([d for d, t, _ in r_extrema(WL[k], 160.0) if t == "max"] or [np.nan])[0] for k in USED}
# Selection rule: per channel, the MOST SIGNIFICANT minimum (largest curvature |t|) between 20 s and the
# event onset. (A first version took the LAST minimum; that picks up a marginal wiggle of the 656.5 nm
# channel at 187 s, 1 s before the event. Both versions give the same five blue/UV minima.)
lastmin = {}
MULTI = []
for k in USED:
    s = OBS[(OBS.key == k) & (OBS.type == "min") & (OBS.t_s < EV0)]
    if len(s):
        lastmin[k] = s.sort_values("depth_over_noise").iloc[-1]
        if len(s) > 1:
            MULTI.append((k, [(round(float(a_), 1), round(float(b_), 1)) for a_, b_ in zip(s.t_s, s.depth_over_noise)]))
BLUE = ["X298", "N337", "CN387", "Ar420", "X439"]
RED = ["H656", "F685", "F703", "Ar707", "Ar750"]
P("")
P("most significant minimum before the event, per channel, vs the thickness of the first reflectance minimum:")
for k_, lst in MULTI:
    P(f"  note: {k_} has more than one qualifying minimum before the event (time s, |t|): {lst}; the most significant is used")
for k in USED:
    if k in lastmin:
        P(f"  {k:6s} {WL[k]:6.1f} nm  d_min(theory) {d_qw[k]:6.1f} nm   t_min(obs) {lastmin[k].t_s:6.1f} s "
          f"(noise sd {lastmin[k].t_sd_noise_s:.1f}, tilt shift {lastmin[k].t_shift_tilt_minus_s:+.1f}/{lastmin[k].t_shift_tilt_plus_s:+.1f})")

# ---------------------------------------------------------------- (C) one line d(t)?
kb = [k for k in BLUE if k in lastmin]
dq = np.array([d_qw[k] for k in kb])
tq = np.array([lastmin[k].t_s for k in kb])
# t = t_c - d / r  ->  linear in d
A = np.vstack([np.ones_like(dq), dq]).T
coef, rss, *_ = np.linalg.lstsq(A, tq, rcond=None)
t_c, slope = coef
rate = -1.0 / slope
rss0 = float(np.sum((A @ coef - tq) ** 2))
d_at_ton = -t_c / slope                     # thickness on the fitted line at t = 0 (ICP on)
P(f"\n=== (C) blue/UV minima regression t_min = t_c - d_min/rate  (n = {len(kb)}) ===")
P(f"rate = {rate:.3f} nm/s = {rate*60:.1f} nm/min ; fringes end (d = 0) at t_c = {t_c:.1f} s = {t_c/60:.2f} min ; "
  f"extrapolated d(t=0) = {d_at_ton:.1f} nm ; rms residual = {np.sqrt(rss0/len(kb)):.1f} s")
# uncertainty: noise + per-channel random tilt systematic (uniform within the +-0.1 %/s shifts)
bs = []
for _ in range(5000):
    tb = np.array([lastmin[k].t_s + rng.normal(0, lastmin[k].t_sd_noise_s)
                   + rng.uniform(min(lastmin[k].t_shift_tilt_minus_s, lastmin[k].t_shift_tilt_plus_s),
                                 max(lastmin[k].t_shift_tilt_minus_s, lastmin[k].t_shift_tilt_plus_s)) for k in kb])
    # optical-constant systematic: +-3 % on every d_min (common) and +-2 nm independent
    db = dq * (1 + rng.normal(0, 0.03)) + rng.normal(0, 2.0, size=len(dq))
    c = np.linalg.lstsq(np.vstack([np.ones_like(db), db]).T, tb, rcond=None)[0]
    bs.append((c[0], -1 / c[1], -c[0] / c[1]))
bs = np.array(bs)
ci = lambda v: tuple(np.percentile(v, [2.5, 50, 97.5]))
P(f"95 % intervals (noise + baseline-tilt + optical-constant systematics; n = {len(kb)} points, treat as rough):")
P("  t_c  s      : %.0f [%.0f, %.0f]" % (ci(bs[:, 0])[1], ci(bs[:, 0])[0], ci(bs[:, 0])[2]))
P("  rate nm/min : %.1f [%.1f, %.1f]" % (60 * ci(bs[:, 1])[1], 60 * ci(bs[:, 1])[0], 60 * ci(bs[:, 1])[2]))
P("  d(t=0) nm   : %.0f [%.0f, %.0f]   (F20 pre-etch mean 148.6, range 145-152)" % (ci(bs[:, 2])[1], ci(bs[:, 2])[0], ci(bs[:, 2])[2]))

# permutation of wavelength labels among the five minima
stat_perm = []
for perm in itertools.permutations(range(len(kb))):
    dp = dq[list(perm)]
    c = np.linalg.lstsq(np.vstack([np.ones_like(dp), dp]).T, tq, rcond=None)[0]
    r_ = float(np.sum((np.vstack([np.ones_like(dp), dp]).T @ c - tq) ** 2))
    stat_perm.append((r_, c[1]))
stat_perm = np.array(stat_perm)
# statistic: RSS, restricted to physically meaningful sign (thickness decreasing with time)
ok = stat_perm[:, 1] < 0
rank = int(np.sum((stat_perm[:, 0] <= rss0 + 1e-9) & ok))
p_perm = rank / len(stat_perm)
from scipy.stats import spearmanr
rho = spearmanr(dq, tq).statistic
rho_all = [spearmanr(dq[list(p)], tq).statistic for p in itertools.permutations(range(len(kb)))]
p_rho = float(np.mean(np.array(rho_all) <= rho + 1e-12))
P(f"label-permutation test (120 permutations): RSS rank {rank}/120 -> p = {p_perm:.4f} (floor 1/120 = 0.0083); "
  f"Spearman rho(d_min, t_min) = {rho:.2f}, exact one-sided p = {p_rho:.4f}")
P("  note: 420.0/439.4 are near-duplicates in wavelength, so the effective number of distinct labels is ~4.")

# Monte-Carlo 'arbitrary transient' null: five minima at independent uniform times in [40, 180] s.
# How often do they (i) give a positive rate, (ii) extrapolate to d=0 inside the independently
# observed chemistry-event window (EV0..EV1), and (iii) extrapolate to d(t=0) within +-20 % of F20?
N = 200000
tm = rng.uniform(40, 180, size=(N, len(kb)))
dm = dq - dq.mean()
sl = (tm - tm.mean(1, keepdims=True)) @ dm / np.sum(dm ** 2)
ic = tm.mean(1) - sl * dq.mean()
res = tm - (ic[:, None] + sl[:, None] * dq[None, :])
rms = np.sqrt((res ** 2).mean(1))
d0n = -ic / sl
c1 = sl < 0
c2 = c1 & (ic >= EV0) & (ic <= EV1)
c3 = c2 & (d0n >= 0.8 * D0_MEAN) & (d0n <= 1.2 * D0_MEAN)
c4 = c3 & (rms <= np.sqrt(rss0 / len(kb)))
P(f"Monte-Carlo null (minima uniform in 40-180 s): P(rate>0) = {c1.mean():.3f}; & t_c in event window = {c2.mean():.4f}; "
  f"& d(0) within +-20 % of F20 = {c3.mean():.4f}; & rms residual <= observed = {c4.mean():.5f}")
P(f"observed: t_c = {t_c:.0f} s in [{EV0:.0f}, {EV1:.0f}]? {EV0 <= t_c <= EV1};  d(0) = {d_at_ton:.0f} nm within +-20 % of 148.6? "
  f"{0.8*D0_MEAN <= d_at_ton <= 1.2*D0_MEAN}")

# leave-one-out prediction of each minimum from the other four
P("leave-one-out: predict each channel's minimum time from the other four")
for i, k in enumerate(kb):
    mm = np.arange(len(kb)) != i
    c = np.linalg.lstsq(np.vstack([np.ones(mm.sum()), dq[mm]]).T, tq[mm], rcond=None)[0]
    P(f"  {k:6s} predicted {c[0] + c[1]*dq[i]:6.1f} s, observed {tq[i]:6.1f} s, error {tq[i]-(c[0]+c[1]*dq[i]):+5.1f} s")

# ---- robustness of the selection: regression through ALL last-minima found by the rule (blue/UV + red)
ka = [k for k in USED if k in lastmin]
da = np.array([d_qw[k] for k in ka]); ta = np.array([lastmin[k].t_s for k in ka])
ca = np.linalg.lstsq(np.vstack([np.ones_like(da), da]).T, ta, rcond=None)[0]
rssa = float(np.sum((ca[0] + ca[1] * da - ta) ** 2))
P(f"ALL {len(ka)} last-minima found by the rule ({', '.join(ka)}): rate = {-60/ca[1]:.1f} nm/min, d = 0 at {ca[0]:.0f} s, "
  f"d(t=0) = {-ca[0]/ca[1]:.0f} nm, rms residual {np.sqrt(rssa/len(ka)):.1f} s")
perm_rss = []
for _ in range(20000):
    dp = rng.permutation(da)
    c_ = np.linalg.lstsq(np.vstack([np.ones_like(dp), dp]).T, ta, rcond=None)[0]
    perm_rss.append((float(np.sum((c_[0] + c_[1] * dp - ta) ** 2)), c_[1]))
perm_rss = np.array(perm_rss)
p_all = (1 + np.sum((perm_rss[:, 0] <= rssa + 1e-9) & (perm_rss[:, 1] < 0))) / (len(perm_rss) + 1)
P(f"  label permutation over all {len(ka)} minima (20000 random permutations): p = {p_all:.5f}  "
  "(not independent evidence: near-duplicate wavelengths share nearly the same minimum, and the red minima sit in the start-up transient)")
red_only = [k for k in RED if k in lastmin]
if len(red_only) >= 3:
    dr = np.array([d_qw[k] for k in red_only]); tr_ = np.array([lastmin[k].t_s for k in red_only])
    cr = np.linalg.lstsq(np.vstack([np.ones_like(dr), dr]).T, tr_, rcond=None)[0]
    P(f"  red minima alone ({', '.join(red_only)}): slope gives {-60/cr[1]:.0f} nm/min, d = 0 at {cr[0]:.0f} s (three points spanning only "
      f"{np.ptp(dr):.0f} nm: no leverage on their own)")
fit_all = {"all_minima_n": len(ka), "all_minima_rate_nm_min": -60 / ca[1], "all_minima_t_c_s": ca[0],
           "all_minima_d0_nm": -ca[0] / ca[1], "all_minima_rms_s": np.sqrt(rssa / len(ka)), "all_minima_perm_p": p_all}
# ---- what order would a GROWING film give? first R minimum ABOVE the starting thickness, per channel
grow = {k: min([d for d, t_, _ in r_extrema(WL[k], 400.0) if t_ == "min" and d > D0_MEAN + 1] or [np.nan]) - D0_MEAN for k in kb}
order_grow = sorted(kb, key=lambda k: grow[k])
order_obs = sorted(kb, key=lambda k: lastmin[k].t_s)
order_etch = sorted(kb, key=lambda k: -d_qw[k])
P("order of the five blue/UV minima in time: observed " + " < ".join(order_obs) + "; etching predicts " + " < ".join(order_etch)
  + "; a film GROWING from 148.6 nm would give " + " < ".join(order_grow)
  + " (added thickness to first minimum: " + ", ".join(f"{k} {grow[k]:.0f} nm" for k in order_grow) + ")")

# other predicted extrema given the fitted line (not used in the fit)
P("out-of-sample predictions from the fitted line (not used in the fit):")
pred_rows = []
for k in USED:
    for d, typ, _ in r_extrema(WL[k], 160.0):
        tp = t_c + slope * d
        if tp < 0:
            continue
        s = OBS[(OBS.key == k) & (OBS.type == typ)]
        if len(s):
            j = (s.t_s - tp).abs().idxmin()
            to = float(s.loc[j, "t_s"])
        else:
            to = np.nan
        used = (k in kb and typ == "min" and abs(d - d_qw[k]) < 0.1)
        pred_rows.append({"key": k, "wavelength_nm": WL[k], "type": typ, "d_nm": d, "t_pred_s": tp, "t_obs_nearest_s": to,
                          "obs_minus_pred_s": to - tp, "used_in_fit": used})
PR = pd.DataFrame(pred_rows)
PR.to_csv(TAB / "fringe_extrema_pred_vs_obs.csv", index=False, float_format="%.2f")
P(PR.round(1).to_string())
OBS.to_csv(TAB / "fringe_observed_extrema.csv", index=False, float_format="%.3f")

fit = {"t_c_s": t_c, "rate_nm_s": rate, "rate_nm_min": rate * 60, "d_at_icp_on_nm": d_at_ton,
       "t_c_lo": ci(bs[:, 0])[0], "t_c_hi": ci(bs[:, 0])[2], "rate_lo_nm_min": 60 * ci(bs[:, 1])[0],
       "rate_hi_nm_min": 60 * ci(bs[:, 1])[2], "d0_lo": ci(bs[:, 2])[0], "d0_hi": ci(bs[:, 2])[2],
       "perm_p_rss": p_perm, "spearman_rho": rho, "spearman_p": p_rho,
       "mc_null_p_all3": float(c3.mean()), "mc_null_p_all4": float(c4.mean())}
fit.update(fit_all)
pd.Series(fit).to_csv(TAB / "fringe_fit_summary.csv", header=["value"], float_format="%.5g")

# amplitude ('g') implied by each channel: observed rise from last minimum to pre-event level
P("\nimplied wafer-view factor g from min -> pre-clear rise (confounded by emission trends; indicative only):")
for k in kb + ["Ar750"]:
    y = savgol_filter(X[k].values, 31, 2)
    if k == "Ar750":
        tmin = OBS[(OBS.key == k) & (OBS.type == "min")].t_s.min()
        dmin = d_qw[k]
    else:
        tmin, dmin = lastmin[k].t_s, d_qw[k]
    t2 = 180.0   # just before the chemistry event
    obs = np.interp(t2, ts, y) / np.interp(tmin, ts, y)
    d2 = max(0.0, (t_c - t2) * rate)
    R1, R2 = float(refl(WL[k], dmin)), float(refl(WL[k], d2))
    g = (obs - 1) / (R2 - obs * R1) if (R2 - obs * R1) > 0 else np.nan
    P(f"  {k:6s} observed x{obs:.3f} between t={tmin:.0f} s (d~{dmin:.0f} nm) and 180 s (d~{d2:.0f} nm); "
      f"theory for g=1 x{(1+R2)/(1+R1):.3f}; implied g = {g:.2f}")

# ---------------------------------------------------------------- figures
cols = {"Ar750": "#1f77b4", "Ar707": "#17becf", "Ar420": "#9467bd", "F703": "#ff7f0e", "F685": "#d62728",
        "H656": "#e377c2", "X439": "#8c564b", "CN387": "#2ca02c", "N337": "#7f7f7f", "X298": "#bcbd22"}

# Fig B05: expectation
fig, axs = plt.subplots(2, 2, figsize=(13, 10))
d = np.linspace(0, 160, 641)
ax = axs[0, 0]
for k in ["X298", "N337", "CN387", "Ar420", "X439", "F703", "Ar750"]:
    ax.plot(d, refl(WL[k], d), color=cols[k], lw=1.8, label=f"{WL[k]:.1f} nm (period {fringe_period(WL[k]):.0f} nm)")
ax.axvline(D0_MEAN, color="k", ls="--", lw=1); ax.text(D0_MEAN - 1, 0.03, "F20 start\n148.6 nm", ha="right", fontsize=9)
ax.invert_xaxis(); ax.set_xlabel("oxide thickness remaining (nm)  -> etching proceeds to the right")
ax.set_ylabel("reflectance of SiO2 / Si, normal incidence"); ax.set_ylim(0, 0.7); ax.grid(alpha=0.3)
ax.legend(fontsize=8.5, ncol=2, loc="upper center"); ax.set_title("(a) What the wafer reflects as the oxide thins", fontsize=11)
ax = axs[0, 1]
ang = np.linspace(0, 80, 81)
for k in ["Ar420", "X439", "F703", "Ar750"]:
    ax.plot(ang, [fringe_period(WL[k], a) for a in ang], color=cols[k], lw=1.8, label=f"{WL[k]:.1f} nm")
ax.set_xlabel("viewing angle from the wafer normal (deg)"); ax.set_ylabel("oxide removed per fringe (nm)")
ax.grid(alpha=0.3); ax.legend(fontsize=9); ax.set_title("(b) Fringe period vs viewing angle (n_SiO2 ~ 1.46-1.47)", fontsize=11)
# (c) predicted (1+gR) time series: early-clear fit vs late-clear scenarios
tgrid = np.arange(0, T_END, 1.0)
scen = {f"early clear (fit): {rate*60:.0f} nm/min, d=0 at {t_c/60:.1f} min": np.clip((t_c - tgrid) * rate, 0, None),
        "late clear: 15 nm/min, d=0 at 9.9 min": np.clip(D0_MEAN - 15 / 60 * tgrid, 0, None),
        "late clear: 10.75 nm/min, d=0 at RF off": np.clip(D0_MEAN - 10.75 / 60 * tgrid, 0, None)}
for ax, k in zip(axs[1], ["Ar420", "Ar750"]):
    y = pd.Series(X[k].values).rolling(11, center=True, min_periods=1).mean().values
    m = (ts >= 5) & (ts <= T_END - 2)
    ax.plot(ts[m] / 60, y[m] / np.interp(300, ts, y), color="k", lw=1.3, label="measured (normalised at 5 min)")
    for (lab, dd), ls, c in zip(scen.items(), ["-", "--", ":"], ["#d62728", "#1f77b4", "#2ca02c"]):
        for g, lw in ((1.0, 1.6), (0.5, 0.9)):
            f = 1 + g * refl(WL[k], dd)
            ax.plot(tgrid / 60, f / f[300], ls=ls, color=c, lw=lw, label=f"{lab}, g={g:g}" if g == 1.0 else None)
    ax.set_ylim(0.72, 1.3); ax.set_xlabel("time since ICP on (min)"); ax.set_ylabel("relative intensity")
    ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="lower right")
    ax.set_title(f"({'c' if k=='Ar420' else 'd'}) {WL[k]:.1f} nm: measured vs optics-only predictions (1 + g R)\n"
                 "thin lines g = 0.5; plasma brightness itself is NOT modelled", fontsize=10)
fig.suptitle("Thin-film interference expectations for 148.6 nm SiO2 on Si (Session 1, 2026-12-02)", fontsize=13)
fig.tight_layout()
fig.savefig(FIG / "B05_fringe_expectation.png", dpi=130)
plt.close(fig)

# Fig B03: zoom on first 5 minutes with extrema and predictions
fig, axs = plt.subplots(5, 2, figsize=(13, 16), sharex=True)
order = ["X298", "H656", "N337", "F685", "CN387", "F703", "Ar420", "Ar707", "X439", "Ar750"]
for ax, k in zip(axs.ravel(), order):
    m = (ts >= -5) & (ts <= 300)
    y = X[k].values
    ys = savgol_filter(y, 31, 2)
    ax.plot(ts[m], y[m], color="0.75", lw=0.6)
    ax.plot(ts[m], ys[m], color=cols[k], lw=1.6)
    mm = (ts >= 25) & (ts <= 300)
    lo, hi = ys[mm].min(), ys[mm].max()
    ax.set_ylim(lo - 0.12 * (hi - lo), hi + 0.25 * (hi - lo))
    for _, r in OBS[OBS.key == k].iterrows():
        ax.plot(r.t_s, np.interp(r.t_s, ts, ys), "v" if r.type == "min" else "^", color="k", ms=8, mfc="none", mew=1.6)
    for dd_, typ, _ in r_extrema(WL[k], 160.0):
        tp = t_c + slope * dd_
        if tp > 0:
            ax.axvline(tp, color="#d62728", ls=":" if typ == "max" else "--", lw=1.3)
            ax.text(tp + 1.5, hi + 0.17 * (hi - lo), f"R {typ}\n{dd_:.0f} nm", color="#d62728", fontsize=7.5, va="center")
    ax.axvline(t_c, color="#d62728", lw=1.6)
    ax.axvspan(EV0, EV1, color="gold", alpha=0.3, lw=0)
    ax.set_title(f"{WL[k]:.1f} nm  [{LABEL[k].split(' (')[0]}]  fringe period {fringe_period(WL[k]):.0f} nm", fontsize=10)
    ax.grid(alpha=0.3); ax.set_ylabel("counts")
for ax in axs[-1]:
    ax.set_xlabel("time since ICP on (s)")
fig.suptitle("First 5 minutes: measured traces (grey raw, colour 15 s smoothing), observed extrema (triangles)\n"
             "red dashed / dotted = interference minima / maxima predicted by ONE line d(t) fitted to the five blue/UV minima\n"
             f"({rate*60:.0f} nm/min, zero oxide at {t_c:.0f} s = solid red line); gold band = chemistry event",
             fontsize=11.5)
fig.tight_layout(rect=(0, 0, 1, 0.985))
fig.savefig(FIG / "B03_zoom_event_and_fringes.png", dpi=125)
plt.close(fig)

# Fig B06: thickness-vs-time line
fig, ax = plt.subplots(figsize=(8.5, 6.5))
for k in kb:
    lo_ = min(lastmin[k].t_shift_tilt_minus_s, lastmin[k].t_shift_tilt_plus_s)
    hi_ = max(lastmin[k].t_shift_tilt_minus_s, lastmin[k].t_shift_tilt_plus_s)
    ax.errorbar(lastmin[k].t_s, d_qw[k], xerr=[[abs(lo_) + lastmin[k].t_sd_noise_s], [hi_ + lastmin[k].t_sd_noise_s]], yerr=0.03 * d_qw[k] + 2,
                fmt="o", color=cols[k], ms=9, capsize=3, label=f"{WL[k]:.1f} nm minimum (used in fit)")
for k in RED:
    if k in lastmin:
        ax.plot(lastmin[k].t_s, d_qw[k], "s", color=cols[k], ms=8, mfc="none", mew=1.8,
                label=f"{WL[k]:.1f} nm minimum (not used; inside ignition transient)")
s = OBS[(OBS.key == "N337") & (OBS.type == "max") & (OBS.t_s < 100)]
if len(s):
    ax.plot(s.t_s.iloc[0], d_hw["N337"], "^", color=cols["N337"], ms=9, mfc="none", mew=1.8, label="336.9 nm maximum (not used)")
tt = np.linspace(0, 240, 50)
ax.plot(tt, np.clip((t_c - tt) * rate, 0, None), color="#d62728", lw=2, label=f"fit: {rate*60:.0f} nm/min, d=0 at {t_c:.0f} s, d(0)={d_at_ton:.0f} nm")
ax.fill_betweenx([0, 8], EV0, EV1, color="gold", alpha=0.5, label="chemistry event (F down, CN up), independent")
ax.errorbar(0, D0_MEAN, yerr=[[3.6], [3.4]], fmt="D", color="k", ms=8, capsize=4, label="F20 pre-etch 148.6 nm (145-152), independent")
ax.set_xlabel("time since ICP on (s)", fontsize=12); ax.set_ylabel("oxide thickness at the extremum, from thin-film theory (nm)", fontsize=11)
ax.set_xlim(-8, 240); ax.set_ylim(0, 185); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="upper right")
ax.set_title("Do the fringe minima fall on one thickness-vs-time line?\n(hypothesis-generating: one run, no ground-truth clear time)", fontsize=11)
fig.tight_layout()
fig.savefig(FIG / "B06_thickness_vs_time_from_extrema.png", dpi=130)
plt.close(fig)

# ---------------------------------------------------------------- (D) late window
P("\n=== (D) late window (240 s .. RF off): is there a fringe pattern of a LATE clear? ===")
ml = (ts >= 240) & (ts <= T_END - 5)
tL = ts[ml]
tn = (tL - tL.mean()) / (tL.max() - tL.min()) * 2
logY = {k: np.log(X[k].values[ml]) for k in USED}
B = np.vstack([tn ** j for j in range(4)]).T           # cubic nuisance per channel


def joint_alpha(Tc_s, Ys):
    """Least-squares amplitude alpha of the optics template log(1+R_k(d(t))) - shared across channels -
    after projecting out a cubic polynomial per channel. Returns alpha, RSS reduction."""
    num = den = 0.0
    dd = np.clip(D0_MEAN * (1 - tL / Tc_s), 0, None)
    for k in USED:
        f = np.log1p(refl(WL[k], dd))
        f = f - B @ np.linalg.lstsq(B, f, rcond=None)[0]
        y = Ys[k] - B @ np.linalg.lstsq(B, Ys[k], rcond=None)[0]
        num += f @ y
        den += f @ f
    return num / den, num ** 2 / den


Tcs = np.arange(5.0, 14.01, 0.25) * 60
al = np.array([joint_alpha(T, logY) for T in Tcs])
# null: cubic fit + circular block bootstrap of residuals (same blocks for all channels, 60 s blocks)
resid = {k: logY[k] - B @ np.linalg.lstsq(B, logY[k], rcond=None)[0] for k in USED}
fitc = {k: B @ np.linalg.lstsq(B, logY[k], rcond=None)[0] for k in USED}
n = len(tL)
blk = 120                     # 60 s blocks (0.5 s points)
nullmax, nullal = [], []
for _ in range(300):
    starts = rng.integers(0, n, size=int(np.ceil(n / blk)))
    idx = np.concatenate([(s + np.arange(blk)) % n for s in starts])[:n]
    Ys = {k: fitc[k] + resid[k][idx] for k in USED}
    a_ = np.array([joint_alpha(T, Ys) for T in Tcs[::2]])
    nullal.append(a_[:, 0])
    nullmax.append(np.max(np.abs(a_[:, 0])))
nullal = np.array(nullal)
thr = np.percentile(nullmax, 95)
P(f"shared template amplitude alpha (~g for small g) over T_clear = 5..14 min: min {al[:,0].min():+.4f}, max {al[:,0].max():+.4f}; "
  f"family-wise 95 % null |alpha| (block bootstrap, 60 s blocks, max over T_clear) = {thr:.4f}")
for T, (a_, _) in zip(Tcs[::4], al[::4]):
    P(f"  T_clear {T/60:5.2f} min ({D0_MEAN/(T/60):5.1f} nm/min): alpha = {a_:+.4f}")
P("  caveat: a cubic nuisance per channel absorbs most of a fringe whose period is comparable to the 10 min window; "
  "this test is only sensitive to the curvature change (kink) at the clear and to the faster UV fringes.")
pd.DataFrame({"T_clear_min": Tcs / 60, "rate_nm_min": D0_MEAN / (Tcs / 60), "alpha": al[:, 0]}).to_csv(
    TAB / "late_clear_template_alpha.csv", index=False, float_format="%.5f")

# sensitivity of that test: inject a synthetic late clear with g = 0.3 into surrogates
P("injection test (does the method see a late-clear fringe of wafer-view factor g added to drift + bootstrap noise?):")
inj_rows = []
for ginj in (0.05, 0.1, 0.2, 0.3):
    for Tinj in (8 * 60, 10 * 60, 12 * 60, 13.5 * 60):
        dd = np.clip(D0_MEAN * (1 - tL / Tinj), 0, None)
        hits = []
        for _ in range(60):
            starts = rng.integers(0, n, size=int(np.ceil(n / blk)))
            idx = np.concatenate([(s + np.arange(blk)) % n for s in starts])[:n]
            Ys = {k: fitc[k] + resid[k][idx] + np.log1p(ginj * refl(WL[k], dd)) for k in USED}
            a_ = np.array([joint_alpha(T, Ys)[0] for T in Tcs[::2]])
            hits.append(np.max(np.abs(a_)) > thr)
        inj_rows.append({"g": ginj, "T_clear_min": Tinj / 60, "detected_pct": 100 * np.mean(hits)})
        P(f"  g = {ginj:.2f}, injected clear at {Tinj/60:4.1f} min: detected in {100*np.mean(hits):3.0f} % of surrogates")
pd.DataFrame(inj_rows).to_csv(TAB / "late_clear_injection_power.csv", index=False)

# periodogram of cubic-detrended residuals (late window)
fig, axs = plt.subplots(1, 2, figsize=(13, 5))
periods = np.linspace(20, 600, 400)
om = 2 * np.pi / periods
for k in ["Ar420", "X439", "Ar750", "F703", "N337", "X298"]:
    r = resid[k] - resid[k].mean()
    pg = lombscargle(tL, r, om, normalize=True)
    axs[0].plot(periods, pg, color=cols[k], lw=1.2, label=f"{WL[k]:.1f} nm")
# null band for 420: block bootstrap destroys long periods, so use AR(1) surrogates
r = resid["Ar420"] - resid["Ar420"].mean()
# AR(1) on 10 s means to capture slow correlation
phi = acf(r, 1)[1]
sim = []
for _ in range(300):
    e = rng.normal(0, r.std() * np.sqrt(1 - phi ** 2), n)
    x = np.zeros(n)
    for i in range(1, n):
        x[i] = phi * x[i - 1] + e[i]
    x = x - B @ np.linalg.lstsq(B, x, rcond=None)[0]
    sim.append(lombscargle(tL, x - x.mean(), om, normalize=True))
axs[0].plot(periods, np.percentile(sim, 95, axis=0), "k--", lw=1, label="95 % AR(1) null (420 nm, pointwise)")
axs[0].set_xlabel("period (s)"); axs[0].set_ylabel("normalised Lomb-Scargle power"); axs[0].grid(alpha=0.3)
axs[0].legend(fontsize=8); axs[0].set_title("(a) Periodogram of cubic-detrended residuals, 240 s .. RF off\n"
                                           "expected fringe periods at 10.75-21 nm/min are 290-1440 s: not resolvable in 585 s", fontsize=10)
axs[1].plot(Tcs / 60, al[:, 0], "o-", color="#1f77b4", ms=3, label="fitted shared amplitude alpha")
axs[1].axhspan(-thr, thr, color="0.85", label="family-wise 95 % null band")
axs[1].axhline(0, color="k", lw=0.8)
axs[1].set_xlabel("assumed late clear time T_clear (min after ICP on)"); axs[1].set_ylabel("template amplitude alpha (~ wafer-view factor g)")
axs[1].grid(alpha=0.3); axs[1].legend(fontsize=8.5)
axs[1].set_title("(b) Late-clear optics template (all 10 channels, cubic drift removed)\nearly-window amplitudes suggest g ~ 0.3-1 if the fibre sees the wafer", fontsize=10)
fig.tight_layout()
fig.savefig(FIG / "B07_late_window_fringe_tests.png", dpi=130)
plt.close(fig)

(TAB / "b05_log.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
