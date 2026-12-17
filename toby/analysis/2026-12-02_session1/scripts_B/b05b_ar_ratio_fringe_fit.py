"""b05b: species-matched optics test with the two argon channels (420.0 / 750.6 nm).

Dividing two lines of the same gas removes most of the plasma-brightness changes
and leaves (i) the wafer-reflection ratio (1 + g R420(d)) / (1 + g R750(d)) and
(ii) whatever slow change the Ar 420/750 excitation ratio has (and any nitrogen
band inside the 420 window).

EARLY window (40-185 s, i.e. BEFORE the chemistry event):
    fit rate, clear time t_c, wafer-view factor g, level and a linear drift.
    t_c is an extrapolation from data that end before the event -> independent check.
LATE window (240 s .. RF off):
    for an assumed late clear time T_clear (oxide 148.6 nm at ICP on, constant rate),
    fit the amplitude of the predicted fringe ratio on top of a linear / quadratic drift.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import least_squares
from b00_common import *

rng = np.random.default_rng(77)
X = load_trend()
D = load_datalog()
tl = timeline(X, D)
ts = secs(X.index, tl["t_on"])
T_END = tl["icp_seconds"]
out = []
P = out.append
dgrid = np.linspace(0, 400, 4001)
RT = {k: refl(WL[k], dgrid) for k in USED}


def R_of(k, d):
    return np.interp(d, dgrid, RT[k])


def model_ratio(p, t, ka="Ar420", kb="Ar750"):
    logC, s, g, r, tc = p
    d = np.clip(r * (tc - t), 0, None)
    return logC + s * (t - 120.0) + np.log1p(g * R_of(ka, d)) - np.log1p(g * R_of(kb, d))


def fit_early(t, y, ka="Ar420", kb="Ar750", starts=None):
    best = None
    if starts is None:
        starts = [(np.mean(y), 0.0, g0, r0, tc0) for g0 in (0.3, 0.7) for r0 in (0.5, 0.8, 1.1) for tc0 in (180, 210, 260)]
    for p0 in starts:
        res = least_squares(lambda p: model_ratio(p, t, ka, kb) - y, p0,
                            bounds=([-5, -5e-3, 0.0, 0.2, 150.0], [5, 5e-3, 1.5, 3.0, 600.0]))
        if best is None or res.cost < best.cost:
            best = res
    return best


P("=== EARLY window: species-matched Ar ratio fits, data 40-185 s only (before the chemistry event) ===")
rows = []
m = (ts >= 40) & (ts <= 185)
t = ts[m]
for ka, kb in (("Ar420", "Ar750"), ("Ar420", "Ar707")):
    y = np.log(X[ka].values[m] / X[kb].values[m])
    b = fit_early(t, y, ka, kb)
    r_ = b.fun
    # smooth-alternative: cubic polynomial (4 parameters, no physics)
    pc = np.polyfit(t - 120, y, 3)
    rc = y - np.polyval(pc, t - 120)
    # block bootstrap (15 s blocks)
    bs = []
    fitv = y - r_
    blk = 30
    for _ in range(150):
        st = rng.integers(0, len(r_), size=int(np.ceil(len(r_) / blk)))
        idx = np.concatenate([(s + np.arange(blk)) % len(r_) for s in st])[:len(r_)]
        bb = fit_early(t, fitv + r_[idx], ka, kb, starts=[b.x, b.x * np.array([1, 1, 0.7, 1.15, 1.1])])
        bs.append(bb.x)
    bs = np.array(bs)
    q = lambda j: np.percentile(bs[:, j], [2.5, 97.5])
    rows.append({"pair": f"{ka}/{kb}", "g": b.x[2], "g_lo": q(2)[0], "g_hi": q(2)[1],
                 "rate_nm_min": 60 * b.x[3], "rate_lo": 60 * q(3)[0], "rate_hi": 60 * q(3)[1],
                 "t_clear_s": b.x[4], "t_clear_lo": q(4)[0], "t_clear_hi": q(4)[1],
                 "d_at_icp_on_nm": b.x[3] * b.x[4], "drift_pct_min": 6000 * b.x[1],
                 "rms_resid_pct": 100 * r_.std(), "rms_resid_cubic_pct": 100 * rc.std()})
    P(f"{ka}/{kb}: g = {b.x[2]:.2f} [{q(2)[0]:.2f}, {q(2)[1]:.2f}]; rate = {60*b.x[3]:.1f} nm/min [{60*q(3)[0]:.1f}, {60*q(3)[1]:.1f}]; "
      f"extrapolated clear t_c = {b.x[4]:.0f} s [{q(4)[0]:.0f}, {q(4)[1]:.0f}]; d(t=0) = {b.x[3]*b.x[4]:.0f} nm; "
      f"baseline drift {6000*b.x[1]:+.1f} %/min; rms residual {100*r_.std():.2f} % (a 4-parameter cubic gives {100*rc.std():.2f} %)")
    if ka == "Ar420" and kb == "Ar750":
        keep = (b, t, y)
EF = pd.DataFrame(rows)
EF.to_csv(TAB / "ar_ratio_early_fit.csv", index=False, float_format="%.4g")
P("  caveats: 5 free parameters on a smooth 145 s curve; the drift term and g trade off; the intervals are statistical only.")
P("  the fit is a consistency check of the fringe hypothesis, not a proof (see the robustness sweep below).")

# ----------------------------------------------------------------- robustness of the early fit
P("")
P("=== robustness of the 420.0/750.6 early fit: window start, window end, drift term ===")


def model_gen(p, t, drift):
    """drift: 0 = constant level, 1 = linear, 2 = quadratic (in log ratio)."""
    logC, g, r, tc = p[0], p[1], p[2], p[3]
    d = np.clip(r * (tc - t), 0, None)
    base = logC
    if drift >= 1:
        base = base + p[4] * (t - 120.0)
    if drift >= 2:
        base = base + p[5] * (t - 120.0) ** 2
    return base + np.log1p(g * R_of("Ar420", d)) - np.log1p(g * R_of("Ar750", d))


def fit_gen(t, y, drift, tc_fixed=None):
    best = None
    lo = [-5, 0.0, 0.2, 150.0] + [-5e-3] * min(drift, 1) + [-5e-5] * (drift == 2)
    hi = [5, 1.5, 3.0, 600.0] + [5e-3] * min(drift, 1) + [5e-5] * (drift == 2)
    for g0 in (0.3, 0.8):
        for r0 in (0.5, 0.8, 1.2):
            for tc0 in ((180, 210, 260, 400) if tc_fixed is None else (tc_fixed,)):
                p0 = [np.mean(y), g0, r0, tc0] + [0.0] * drift
                if tc_fixed is None:
                    res = least_squares(lambda p: model_gen(p, t, drift) - y, p0, bounds=(lo, hi))
                else:
                    def f(q):
                        p = list(q[:3]) + [tc_fixed] + list(q[3:])
                        return model_gen(p, t, drift) - y
                    q0 = p0[:3] + p0[4:]
                    res = least_squares(f, q0, bounds=(lo[:3] + lo[4:], hi[:3] + hi[4:]))
                if best is None or res.cost < best.cost:
                    best = res
    return best


rob = []
for t0 in (40, 60, 80, 100):
    for t1 in (170, 185):
        for drift in (0, 1, 2):
            mm = (ts >= t0) & (ts <= t1)
            tt_, yy_ = ts[mm], np.log(X["Ar420"].values[mm] / X["Ar750"].values[mm])
            b_ = fit_gen(tt_, yy_, drift)
            g_, r_r, tc_ = b_.x[1], b_.x[2], b_.x[3]
            rob.append({"start_s": t0, "end_s": t1, "drift_order": drift, "g": g_, "rate_nm_min": 60 * r_r, "t_clear_s": tc_,
                        "d_at_icp_on_nm": r_r * tc_, "rms_pct": 100 * b_.fun.std(),
                        "at_bound": bool(g_ > 1.49 or g_ < 0.01 or tc_ > 599 or tc_ < 151 or r_r > 2.99)})
ROB = pd.DataFrame(rob)
ROB.to_csv(TAB / "ar_ratio_early_fit_robustness.csv", index=False, float_format="%.4g")
pd.set_option("display.width", 200)
P(ROB.round(2).to_string())
ok_ = ROB[~ROB.at_bound]
for lab, sub in (("all 24 fits", ROB), ("fits not at a parameter bound", ok_), ("linear or quadratic drift only", ROB[ROB.drift_order >= 1])):
    P(f"{lab} (n = {len(sub)}): rate {sub.rate_nm_min.min():.1f} to {sub.rate_nm_min.max():.1f} (median {sub.rate_nm_min.median():.1f}) nm/min; "
      f"t_clear {sub.t_clear_s.min():.0f} to {sub.t_clear_s.max():.0f} (median {sub.t_clear_s.median():.0f}) s; "
      f"d(0) {sub.d_at_icp_on_nm.min():.0f} to {sub.d_at_icp_on_nm.max():.0f} (median {sub.d_at_icp_on_nm.median():.0f}) nm; "
      f"g {sub.g.min():.2f} to {sub.g.max():.2f}")
# profile over the clear time: fix t_c, refit everything else (40-185 s, linear drift)
mm = (ts >= 40) & (ts <= 185)
tt_, yy_ = ts[mm], np.log(X["Ar420"].values[mm] / X["Ar750"].values[mm])
prof = []
for tc_fix in list(range(160, 261, 10)) + [280, 300, 350, 400, 500, 600]:
    for drift in (1, 2):
        b_ = fit_gen(tt_, yy_, drift, tc_fixed=float(tc_fix))
        prof.append({"t_clear_fixed_s": tc_fix, "drift_order": drift, "rms_pct": 100 * b_.fun.std(),
                     "rate_nm_min": 60 * b_.x[2], "g": b_.x[1], "d_at_icp_on_nm": b_.x[2] * tc_fix})
PROF = pd.DataFrame(prof)
PROF.to_csv(TAB / "ar_ratio_early_fit_tc_profile.csv", index=False, float_format="%.4g")
P("profile over a FIXED clear time (fit window 40-185 s; everything else refitted):")
P(PROF.pivot(index="t_clear_fixed_s", columns="drift_order", values=["rms_pct", "rate_nm_min", "d_at_icp_on_nm", "g"]).round(2).to_string())
P("  point-to-point noise of this log ratio is about 0.33 %, so an rms much above ~0.4 % is a visibly worse fit.")

# ----------------------------------------------------------------- LATE window
P("\n=== LATE window (240 s .. RF off): amplitude of a late-clear fringe ratio in Ar420/Ar750 ===")
ml = (ts >= 240) & (ts <= T_END - 5)
tL = ts[ml]
yL = np.log(X["Ar420"].values[ml] / X["Ar750"].values[ml])
tn = (tL - tL.mean()) / np.ptp(tL) * 2


def late_alpha(Tc, y, deg):
    d = np.clip(D0_MEAN * (1 - tL / Tc), 0, None)
    f = np.log1p(R_of("Ar420", d)) - np.log1p(R_of("Ar750", d))      # g = 1 template
    A = np.vstack([tn ** j for j in range(deg + 1)] + [f]).T
    co, *_ = np.linalg.lstsq(A, y, rcond=None)
    r = y - A @ co
    return co[-1], r


rowsL = []
for deg in (1, 2):
    for Tc_min in (7.1, 8.0, 9.9, 11.7, 13.0, 13.83):
        a, r = late_alpha(Tc_min * 60, yL, deg)
        fitv = yL - r
        bs = []
        for _ in range(300):
            st = rng.integers(0, len(r), size=int(np.ceil(len(r) / 120)))
            idx = np.concatenate([(s + np.arange(120)) % len(r) for s in st])[:len(r)]
            bs.append(late_alpha(Tc_min * 60, fitv + r[idx], deg)[0])
        lo, hi = np.percentile(bs, [2.5, 97.5])
        rowsL.append({"nuisance_poly_deg": deg, "T_clear_min": Tc_min, "rate_nm_min": D0_MEAN / Tc_min,
                      "alpha": a, "alpha_lo": lo, "alpha_hi": hi, "resid_sd_pct": 100 * r.std()})
        P(f"drift poly deg {deg}, T_clear {Tc_min:5.2f} min ({D0_MEAN/Tc_min:4.1f} nm/min): alpha = {a:+.3f} [{lo:+.3f}, {hi:+.3f}] "
          f"(alpha ~ g; g = 0.3-0.8 suggested by the early window), residual sd {100*r.std():.2f} %")
LF = pd.DataFrame(rowsL)
LF.to_csv(TAB / "ar_ratio_late_fit.csv", index=False, float_format="%.4g")
# what a g=0.5 late clear would have looked like in this ratio
for Tc_min in (9.9, 13.83):
    d = np.clip(D0_MEAN * (1 - tL / (Tc_min * 60)), 0, None)
    f = np.log1p(0.5 * R_of("Ar420", d)) - np.log1p(0.5 * R_of("Ar750", d))
    P(f"for reference, a g = 0.5 late clear at {Tc_min} min would move this ratio by {100*(np.exp(f.max()-f.min())-1):.1f} % peak-to-peak "
      f"non-monotonically; the measured ratio falls monotonically by {100*(1-np.exp(yL[-60:].mean()-yL[:60].mean())):.1f} %.")

# ----------------------------------------------------------------- figure
b, t, y = keep
fig, axs = plt.subplots(1, 2, figsize=(13.5, 5.6))
ax = axs[0]
mm = (ts >= 20) & (ts <= 300)
q = X["Ar420"].values[mm] / X["Ar750"].values[mm]
ax.plot(ts[mm], q, color="0.7", lw=0.6, label="measured 420.0 / 750.6 (0.5 s)")
tt = np.arange(20, 300, 0.5)
ax.plot(tt, np.exp(model_ratio(b.x, tt)), color="#d62728", lw=2,
        label=f"thin-film fit to 40-185 s only:\n{60*b.x[3]:.0f} nm/min, clear at {b.x[4]:.0f} s, g = {b.x[2]:.2f}")
ax.axvspan(40, 185, color="#1f77b4", alpha=0.08, lw=0, label="fit window")
ax.axvspan(188, 226, color="gold", alpha=0.4, lw=0, label="chemistry event (not used in fit)")
ax.axvline(b.x[4], color="#d62728", ls="--", lw=1.2)
ax.set_xlabel("time since ICP on (s)"); ax.set_ylabel("Ar 420.0 / Ar 750.6"); ax.set_ylim(1.05, 1.75); ax.grid(alpha=0.3)
ax.legend(fontsize=8.5); ax.set_title("(a) Early window: same-gas blue/red ratio vs thin-film model", fontsize=10.5)
ax = axs[1]
ax.plot(tL / 60, np.exp(yL), color="k", lw=1.0, label="measured 420.0 / 750.6")
p1 = np.polyfit(tn, yL, 1)
for Tc_min, c in ((9.9, "#1f77b4"), (13.83, "#2ca02c")):
    d = np.clip(D0_MEAN * (1 - tL / (Tc_min * 60)), 0, None)
    for g, lw in ((0.5, 1.6), (0.2, 0.9)):
        f = np.log1p(g * R_of("Ar420", d)) - np.log1p(g * R_of("Ar750", d))
        # best linear drift + this fixed fringe
        A = np.vstack([np.ones_like(tn), tn]).T
        co = np.linalg.lstsq(A, yL - f, rcond=None)[0]
        ax.plot(tL / 60, np.exp(A @ co + f), color=c, lw=lw, ls="--",
                label=f"linear drift + late-clear fringe, clear at {Tc_min} min, g = {g}")
ax.set_xlabel("time since ICP on (min)"); ax.set_ylabel("Ar 420.0 / Ar 750.6"); ax.grid(alpha=0.3); ax.legend(fontsize=8)
ax.set_title("(b) Late window: a late clear would bend this ratio; it does not bend", fontsize=10.5)
fig.suptitle("Species-matched optics check with the two argon channels (Session 1, 2026-12-02)", fontsize=12)
fig.tight_layout()
fig.savefig(FIG / "B11_ar_ratio_fringe_fits.png", dpi=130)
plt.close(fig)

(TAB / "b05b_log.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
