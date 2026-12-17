"""C_03: red-team test of the 'interference minima in wavelength order' claim.
Own extrema finder, analysis-choice multiverse, emitter-family confound, lever-arm, look-elsewhere nulls."""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d
from scipy.stats import spearmanr
from C_00_common import *

raw, out = paths(); T = os.path.join(out, "tables_C"); F = os.path.join(out, "figures_C")
tr = load_trend(raw)
T0 = pd.Timestamp("2026-12-02 11:32:01.5"); tr["t"] = (tr.time - T0).dt.total_seconds()
dark = dark_levels(tr)
for w in USED: tr[col(w)] = tr[col(w)] - dark[col(w)]
rng = np.random.default_rng(20261202); res = {}
D0, EV = 148.6, (188.0, 226.0)

# ---------- thin-film optics (normal incidence); Si n,k typed from memory of standard tables (few-% accuracy) ----------
SI = {297.7: (5.02, 4.17), 336.9: (5.20, 3.03), 387.2: (6.10, 0.62), 420.0: (5.09, 0.24), 439.4: (4.79, 0.17),
      656.5: (3.84, 0.014), 685.3: (3.79, 0.012), 703.4: (3.77, 0.011), 706.9: (3.76, 0.011), 750.6: (3.72, 0.008)}
def n_sio2(lam_nm):
    L = lam_nm / 1000.0
    return np.sqrt(1 + 0.6961663 * L**2 / (L**2 - 0.0684043**2) + 0.4079426 * L**2 / (L**2 - 0.1162414**2) + 0.8974794 * L**2 / (L**2 - 9.896161**2))
def refl(lam, d, theta_deg=0.0, kscale=1.0):
    """Unpolarised reflectance of air / SiO2(d) / Si. Convention: N = n + ik with phase exp(+2i*beta)."""
    n1 = n_sio2(lam); ns = complex(SI[lam][0], SI[lam][1] * kscale); th0 = np.deg2rad(theta_deg)
    s0 = np.sin(th0); c0 = np.cos(th0); c1 = np.sqrt(1 - (s0 / n1) ** 2); c2 = np.sqrt(1 - (s0 / ns) ** 2)
    beta = 2 * np.pi * n1 * c1 * np.asarray(d, float) / lam; ph = np.exp(2j * beta); R = 0
    for pol in ("s", "p"):
        if pol == "s":
            r01 = (c0 - n1 * c1) / (c0 + n1 * c1); r12 = (n1 * c1 - ns * c2) / (n1 * c1 + ns * c2)
        else:
            r01 = (n1 * c0 - c1) / (n1 * c0 + c1); r12 = (ns * c1 - n1 * c2) / (ns * c1 + n1 * c2)
        r = (r01 + r12 * ph) / (1 + r01 * r12 * ph); R = R + 0.5 * np.abs(r) ** 2
    return R
def dmin_table(theta_deg=0.0, kscale=1.0):
    o = {}
    for w in USED:
        R = refl(w, dgrid, theta_deg, kscale); o[w] = float(dgrid[np.argmin(R[dgrid < 149])])
    return o
dgrid = np.linspace(0, 150, 3001)
dmin = {}
for w in USED:
    R = refl(w, dgrid); i = np.argmin(R[dgrid < 149]); dmin[w] = float(dgrid[i])
    print(f"{w}: n_ox {n_sio2(w):.4f}  R(bare) {R[0]:.3f}  R(min) {R.min():.3f} at d = {dmin[w]:.1f} nm  R(148.6) {refl(w,148.6):.3f}  max swing (1+R) {100*((1+R.max())/(1+R.min())-1):.1f} %")
res["dmin_nm"] = dmin

# ---------- own extrema finder ----------
def sm(y, s_sec):  # gaussian smoothing, FWHM = s_sec, 0.5 s sampling
    return gaussian_filter1d(y, (s_sec / 2.355) / 0.5, mode="nearest")
def minima(w, s_sec, a, b):
    """all interior local minima of the smoothed trace in [a,b]; returns list of (t, depth_prominence_pct)"""
    y = sm(tr[col(w)].to_numpy(), s_sec); t = tr.t.to_numpy(); m = (t >= a) & (t <= b); yy, tt = y[m], t[m]
    out_ = []
    for i in range(1, len(yy) - 1):
        if yy[i] < yy[i - 1] and yy[i] <= yy[i + 1]:
            left = yy[:i].max(); right = yy[i:].max(); prom = 100 * (min(left, right) - yy[i]) / yy[i]
            out_.append((tt[i], prom))
    return out_
def pick(w, s_sec, a, b, rule):
    ms = minima(w, s_sec, a, b)
    if not ms: return np.nan
    if rule == "deepest":  # most prominent
        return max(ms, key=lambda x: x[1])[0]
    if rule == "last":
        return ms[-1][0]
    if rule == "first":
        return ms[0][0]
BLUE = [439.4, 420.0, 387.2, 336.9, 297.7]; RED = [750.6, 706.9, 703.4, 685.3, 656.5]
base = {w: pick(w, 15, 20, 186, "deepest") for w in USED}
prom = {w: (max(minima(w, 15, 20, 186), key=lambda x: x[1])[1] if minima(w, 15, 20, 186) else np.nan) for w in USED}
print("\nmy minima (15 s smoothing, 20-186 s, most prominent):")
for w in USED: print(f"  {w}: t_min = {base[w]} s, prominence {prom[w]:.2f} %,  predicted oxide at min {dmin[w]:.1f} nm; all minima:", [(round(a, 1), round(b, 2)) for a, b in minima(w, 15, 20, 186)])
res["my_minima_s"] = base

def linefit(ws, tmin):
    x = np.array([tmin[w] for w in ws], float); y = np.array([dmin[w] for w in ws], float)
    ok = np.isfinite(x)
    if ok.sum() < 3: return None
    p = np.polyfit(x[ok], y[ok], 1); rate = -p[0] * 60
    tclear = -p[1] / p[0] if p[0] != 0 else np.nan
    rms = np.sqrt(np.mean((y[ok] - np.polyval(p, x[ok])) ** 2))
    # scatter in time about the line
    rms_t = rms / abs(p[0]) if p[0] != 0 else np.nan
    return dict(rate=rate, tclear=tclear, d0=p[1], rms_t=rms_t, n=int(ok.sum()))
f5 = linefit(BLUE, base); print("\n5 blue/UV line:", f5); res["fit5_my_minima"] = f5
f10 = linefit(USED, base); print("all-10 line:", f10); res["fit10_my_minima"] = f10
# sensitivity of the 5-point line to the optics (view angle, Si extinction coefficient)
orow = []
dmin_keep = dict(dmin)
for th in (0, 20, 30, 45, 60):
    for ks in (0.85, 1.0, 1.15):
        dmin.update(dmin_table(th, ks)); f = linefit(BLUE, base); f8 = linefit(BLUE + [750.6, 706.9, 656.5], base)
        orow.append(dict(view_angle_deg=th, si_k_scale=ks, rate5=f["rate"], tclear5=f["tclear"], d0_5=f["d0"], rate8=f8["rate"], tclear8=f8["tclear"], d0_8=f8["d0"],
                         **{f"dmin_{w}": dmin[w] for w in BLUE}))
dmin.clear(); dmin.update(dmin_keep)
osens = pd.DataFrame(orow); osens.to_csv(os.path.join(T, "C_minima_optics_sensitivity.csv"), index=False)
print("OPTICS SENSITIVITY of the 5-point line (my minima times):"); print(osens[["view_angle_deg", "si_k_scale", "rate5", "tclear5", "d0_5", "rate8", "tclear8", "d0_8"]].round(1).to_string())
res["optics_sensitivity"] = orow

# ---------- 1. multiverse of analysis choices ----------
rows = []
for s_sec, a, b, rule, subset in itertools.product([6, 10, 15, 20, 30, 40], [20, 30, 40, 60], [180, 186, 188], ["deepest", "last", "first"],
                                                   ["blue5", "blue4_no439", "blue4_no298", "all10", "argon+blue8"]):
    ws = {"blue5": BLUE, "blue4_no439": [420.0, 387.2, 336.9, 297.7], "blue4_no298": [439.4, 420.0, 387.2, 336.9], "all10": USED,
          "argon+blue8": BLUE + [750.6, 706.9, 656.5]}[subset]
    tm = {w: pick(w, s_sec, a, b, rule) for w in ws}
    f = linefit(ws, tm)
    if f is None: continue
    f.update(smooth_s=s_sec, win_start=a, win_end=b, rule=rule, subset=subset)
    f["pass_event"] = bool(f["rate"] > 0 and EV[0] <= f["tclear"] <= EV[1])
    f["pass_d0"] = bool(f["rate"] > 0 and abs(f["d0"] / D0 - 1) <= 0.20)
    f["pass_both"] = f["pass_event"] and f["pass_d0"]
    rows.append(f)
mv = pd.DataFrame(rows); mv.to_csv(os.path.join(T, "C_minima_multiverse.csv"), index=False)
print("\nMULTIVERSE: %d analysis variants" % len(mv))
print("  pass event-window: %.0f %%   pass d0+-20%%: %.0f %%   pass both: %.0f %%" % (100 * mv.pass_event.mean(), 100 * mv.pass_d0.mean(), 100 * mv.pass_both.mean()))
print(mv.groupby("subset")[["pass_event", "pass_d0", "pass_both"]].mean().round(2))
print(mv.groupby("rule")[["pass_event", "pass_d0", "pass_both"]].mean().round(2))
print(mv.groupby("smooth_s")[["pass_event", "pass_d0", "pass_both"]].mean().round(2))
q = mv[np.isfinite(mv.rate)]
print("  rate percentiles 5/25/50/75/95:", np.round(np.percentile(q.rate, [5, 25, 50, 75, 95]), 1), " tclear:", np.round(np.percentile(q.tclear, [5, 25, 50, 75, 95]), 0))
res["multiverse"] = dict(n=int(len(mv)), pass_event=float(mv.pass_event.mean()), pass_d0=float(mv.pass_d0.mean()), pass_both=float(mv.pass_both.mean()),
                         by_subset=mv.groupby("subset").pass_both.mean().round(3).to_dict(), by_rule=mv.groupby("rule").pass_both.mean().round(3).to_dict(),
                         rate_pct_5_25_50_75_95=[float(x) for x in np.percentile(q.rate, [5, 25, 50, 75, 95])],
                         tclear_pct_5_25_50_75_95=[float(x) for x in np.percentile(q.tclear, [5, 25, 50, 75, 95])])

# ---------- 2. label-permutation nulls: all, and restricted to emitter families ----------
def rss_for(labels, times):  # labels: wavelengths assigned to the time list
    x = np.array(times); y = np.array([dmin[w] for w in labels]); p = np.polyfit(x, y, 1)
    return np.sum((y - np.polyval(p, x)) ** 2), -p[0]
times5 = [base[w] for w in BLUE]
true_rss, true_slope = rss_for(BLUE, times5)
perm = [rss_for(pm, times5) for pm in itertools.permutations(BLUE)]
p_all = np.mean([(r <= true_rss + 1e-12) for r, s in perm])
rho, _ = spearmanr([dmin[w] for w in BLUE], times5)
print("\nPERMUTATION (5 blue/UV, 120 labelings): true labelling RSS rank p = %.3f ; Spearman(d_min, t_min) = %.2f" % (p_all, rho))
# emitter families from POST-event behaviour (240-830 s): fraction of log-variance explained by the 336.9 (N2-like) decay vs 750.6 (Ar-like) rise
post = tr[(tr.t >= 240) & (tr.t <= 828)]
drift = {w: 100 * (post[col(w)].iloc[-120:].mean() / post[col(w)].iloc[:120].mean() - 1) for w in USED}
A = np.c_[post[col(750.6)] / post[col(750.6)].mean(), post[col(336.9)] / post[col(336.9)].mean()]
fracN2 = {}
for w in USED:
    y = (post[col(w)] / post[col(w)].mean()).to_numpy(); c, *_ = np.linalg.lstsq(A, y, rcond=None)
    fracN2[w] = float(c[1] / (c[0] + c[1]));
print("post-event drift %:", {k: round(v, 1) for k, v in drift.items()})
print("post-event 'N2-like share' (2-component fit on 750.6 and 336.9):", {k: round(v, 2) for k, v in fracN2.items()})
rho_fam, _ = spearmanr([fracN2[w] for w in BLUE], times5); rho_drift, _ = spearmanr([drift[w] for w in BLUE], times5)
rho_wl_fam, _ = spearmanr([fracN2[w] for w in BLUE], BLUE)
print("Spearman(t_min, N2-like share) = %.2f ; Spearman(t_min, post-event drift) = %.2f ; Spearman(wavelength, N2-like share) = %.2f" % (rho_fam, rho_drift, rho_wl_fam))
res.update(perm_p_all5=float(p_all), spearman_dmin_tmin=float(rho), spearman_tmin_N2share=float(rho_fam), spearman_tmin_postdrift=float(rho_drift),
           spearman_wavelength_N2share=float(rho_wl_fam), post_event_drift_pct=drift, N2_like_share=fracN2)
# family-restricted permutation: {420, 439} Ar-like/mixed, {387, 337, 297.7} band-like (decay > 20 % and N2 share > 0.5)
# families by post-event drift: argon-like (rises or flat), mixed (falls 10-30 %), band-like (falls > 30 %)
fam3 = {"argon-like": [w for w in BLUE if drift[w] > -10], "mixed": [w for w in BLUE if -30 < drift[w] <= -10], "band-like": [w for w in BLUE if drift[w] <= -30]}
print("three families by post-event drift:", fam3)
groups = [g for g in fam3.values() if g]
cnt = tot = 0
for combo in itertools.product(*[list(itertools.permutations(g)) for g in groups]):
    mp = {}
    for g, pm in zip(groups, combo): mp.update(dict(zip(g, pm)))
    r, s_ = rss_for([mp[w] for w in BLUE], times5); tot += 1; cnt += (r <= true_rss + 1e-12)
print("family-restricted permutation (3 families): %d of %d labelings fit as well or better -> p = %.3f (floor %.3f)" % (cnt, tot, cnt / tot, 1 / tot))
# first grouping tried (two groups by N2-like share >= 0.5); kept for the record. The 3-group version was chosen after seeing it.
g2 = [[w for w in BLUE if fracN2[w] < 0.5], [w for w in BLUE if fracN2[w] >= 0.5]]
cnt2 = tot2 = 0
for combo in itertools.product(*[list(itertools.permutations(g)) for g in g2 if g]):
    mp = {}
    for g, pm in zip([g for g in g2 if g], combo): mp.update(dict(zip(g, pm)))
    r, s_ = rss_for([mp[w] for w in BLUE], times5); tot2 += 1; cnt2 += (r <= true_rss + 1e-12)
print("family-restricted permutation (2 groups by N2-like share):", g2, "%d of %d -> p = %.3f (floor %.3f)" % (cnt2, tot2, cnt2 / tot2, 1 / tot2))
res.update(perm_two_group_p=cnt2 / tot2, perm_two_group_n=tot2, two_groups=g2)
famA = fam3["argon-like"] + fam3["mixed"]; famB = fam3["band-like"]
res.update(perm_family_restricted_p=cnt / tot, perm_family_restricted_n=tot, families=fam3)

# ---------- 3. two-emitter mixture test: are the blue/UV traces just mixtures of an Ar-like and an N2-like time course? ----------
pre = tr[(tr.t >= 40) & (tr.t <= 185)]
rowsm = []
X = np.c_[pre[col(750.6)], pre[col(336.9)], np.ones(len(pre))]
for w in [420.0, 439.4, 387.2, 297.7, 706.9, 685.3, 703.4, 656.5]:
    y = pre[col(w)].to_numpy(); c, *_ = np.linalg.lstsq(X, y, rcond=None); fit = X @ c
    hf = np.diff(y, 2).std() / np.sqrt(6)
    tfit = pre.t.to_numpy()[np.argmin(sm(fit, 15))]; tobs = pre.t.to_numpy()[np.argmin(sm(y, 15))]
    rowsm.append(dict(wl=w, coef_750=c[0], coef_337=c[1], const=c[2], resid_sd_pct=100 * (y - fit).std() / y.mean(), noise_sd_pct=100 * hf / y.mean(),
                      resid_over_noise=(y - fit).std() / hf, tmin_obs=tobs, tmin_from_mixture=tfit))
mx = pd.DataFrame(rowsm); mx.to_csv(os.path.join(T, "C_mixture_fit_40_185s.csv"), index=False)
print("\nMIXTURE TEST (40-185 s): channel = a*[750.6] + b*[336.9] + c"); print(mx.round(3).to_string())

# ---------- 4. lever arm ----------
tc = np.mean(times5); dc = np.mean([dmin[w] for w in BLUE])
r_lo, r_hi = dc / (EV[1] - tc) * 60, dc / (EV[0] - tc) * 60
r_d_lo, r_d_hi = (0.8 * D0 - dc) / tc * 60, (1.2 * D0 - dc) / tc * 60
print("\nLEVER ARM: centroid of the five minima t = %.1f s, d = %.1f nm (%.0f %% of 148.6 nm removed)." % (tc, dc, 100 * (1 - dc / D0)))
print("  any line through the centroid hits the event window for rates %.0f-%.0f nm/min and hits d0 +-20 %% for rates %.0f-%.0f nm/min" % (r_lo, r_hi, r_d_lo, r_d_hi))
print("  constant-rate clear time implied by the centroid alone, using F20 d0: %.0f s" % (tc / (1 - dc / D0)))
res["lever_arm"] = dict(centroid_t=float(tc), centroid_d=float(dc), rate_window_event=[r_lo, r_hi], rate_window_d0=[r_d_lo, r_d_hi], tclear_centroid_only=float(tc / (1 - dc / D0)))

# ---------- 5. random-minima nulls, with the selection step inside ----------
N = 200000
dm = np.array([dmin[w] for w in BLUE])
def crit(tm):
    x = tm; xm = x.mean(axis=1, keepdims=True); ym = dm.mean()
    slope = ((x - xm) * (dm - ym)).sum(axis=1) / ((x - xm) ** 2).sum(axis=1); icpt = ym - slope * xm[:, 0]
    rate = -slope * 60; tcl = -icpt / slope
    resid = dm - (icpt[:, None] + slope[:, None] * x); rms_t = np.sqrt((resid ** 2).mean(axis=1)) / np.abs(slope)
    ev = (rate > 0) & (tcl >= EV[0]) & (tcl <= EV[1]); d0 = (rate > 0) & (np.abs(icpt / D0 - 1) <= 0.2)
    return rate, tcl, icpt, rms_t, ev, d0
nulls = {}
# (a) five independent uniform times 40-180 s
tm = rng.uniform(40, 180, (N, 5)); nulls["independent uniform 40-180 s"] = tm
# (b) one common start-up dip (centre uniform 60-160 s) + channel scatter with the observed spread, random order
sd_obs = np.std(times5, ddof=1)
tm = rng.uniform(60, 160, (N, 1)) + rng.normal(0, sd_obs, (N, 5)); nulls["common dip 60-160 s + %.0f s scatter, random order" % sd_obs] = tm
# (c) common dip, order forced to follow emitter family (band-like later than Ar-like) but otherwise random
c0 = rng.uniform(60, 160, (N, 1)); off = np.abs(rng.normal(0, sd_obs, (N, 5)))
sign = np.array([-1 if w in famA else 1 for w in BLUE]); tm = c0 + sign * off; nulls["common dip, band-like channels later than Ar-like"] = tm
obs_rms = f5["rms_t"]
nrows = []
for name, tm in nulls.items():
    rate, tcl, icpt, rms_t, ev, d0 = crit(tm)
    # 'selection inside': the analyst may also drop one channel (5 choose 4) and use whichever passes
    anyp = ev & d0
    for drop in range(5):
        keep = [i for i in range(5) if i != drop]
        x = tm[:, keep]; y = dm[keep]; xm = x.mean(axis=1, keepdims=True); ym = y.mean()
        sl = ((x - xm) * (y - ym)).sum(axis=1) / ((x - xm) ** 2).sum(axis=1); ic = ym - sl * xm[:, 0]
        anyp = anyp | ((-sl > 0) & (-ic / sl >= EV[0]) & (-ic / sl <= EV[1]) & (np.abs(ic / D0 - 1) <= 0.2))
    nrows.append(dict(null=name, p_event=ev.mean(), p_d0=d0.mean(), p_both=(ev & d0).mean(), p_both_and_tight=(ev & d0 & (rms_t <= obs_rms)).mean(),
                      p_both_with_drop_one_freedom=anyp.mean(), p_d0_given_event=(ev & d0).sum() / max(ev.sum(), 1)))
nu = pd.DataFrame(nrows); nu.to_csv(os.path.join(T, "C_minima_null_probabilities.csv"), index=False)
print("\nRANDOM-MINIMA NULLS (N = %d):" % N); print(nu.round(4).to_string())
res["random_minima_nulls"] = nrows; res["obs_rms_t_s"] = float(obs_rms); res["obs_sd_tmin_s"] = float(sd_obs)

# ---------- figures ----------
plt.rcParams.update({"font.size": 14})
fig, ax = plt.subplots(4, 1, figsize=(9, 28)); ax = ax.reshape(2, 2)
a = ax[0, 0]
cmap = {297.7: "tab:brown", 336.9: "tab:blue", 387.2: "tab:purple", 420.0: "k", 439.4: "tab:cyan", 656.5: "tab:pink", 685.3: "tab:olive", 703.4: "tab:green", 706.9: "tab:orange", 750.6: "tab:red"}
z = tr[(tr.t >= 10) & (tr.t <= 300)]
for w in USED:
    y = sm(tr[col(w)].to_numpy(), 10)[(tr.t >= 10) & (tr.t <= 300)]; y = y / y[np.argmin(np.abs(z.t.to_numpy() - 180))]
    a.plot(z.t, y, color=cmap[w], lw=2 if w in BLUE else 1.2, ls="-" if w in BLUE else "--", label=f"{w:.1f}" + (" (band-like)" if w in famB else ""))
    if np.isfinite(base[w]): a.plot(base[w], y[np.argmin(np.abs(z.t.to_numpy() - base[w]))], "v", color=cmap[w], ms=10, mec="k")
a.axvspan(*EV, color="gold", alpha=0.35); a.set_ylim(0.75, 1.75); a.set_xlabel("s after ICP on"); a.set_ylabel("channel / its value at 180 s")
a.set_title("(a) First 5 min: solid = five blue/UV channels,\ndashed = red channels; triangles = my minima"); a.legend(fontsize=11, ncol=2); a.grid(alpha=0.3)
a = ax[0, 1]
tt = np.linspace(0, 260, 50)
for r in np.linspace(r_lo, r_hi, 7): a.plot(tt, dc - r / 60 * (tt - tc), color="0.75", lw=1)
for w in USED:
    if np.isfinite(base[w]): a.plot(base[w], dmin[w], "o" if w in BLUE else "s", color=cmap[w], ms=11, mec="k", label=f"{w:.1f}")
p = np.polyfit(times5, dm, 1); a.plot(tt, np.polyval(p, tt), "k-", lw=2, label="fit to 5 blue/UV: %.0f nm/min" % (-p[0] * 60))
a.axhspan(0.8 * D0, 1.2 * D0, xmin=0, xmax=0.04, color="tab:green", alpha=0.5); a.axvspan(*EV, ymin=0, ymax=0.04, color="gold")
a.plot(tc, dc, "*", color="red", ms=22, mec="k", zorder=5); a.set_xlim(0, 260); a.set_ylim(0, 200)
a.text(4, 182, "F20 148.6 nm +-20 %", color="tab:green", fontsize=11); a.text(170, 12, "event window", fontsize=11)
a.set_xlabel("time of minimum (s after ICP on)"); a.set_ylabel("oxide thickness at that channel's\ninterference minimum (nm), from optics")
a.set_title("(b) Lever arm: every grey line through the centroid (star)\nhits BOTH the event window and the F20 thickness"); a.legend(fontsize=11, ncol=2, loc="upper right"); a.grid(alpha=0.3)
a = ax[1, 0]
names = ["all 120\nlabel shuffles", "shuffles inside\nemitter groups:\n1 of %d = floor,\nno power" % tot]; vals = [p_all, cnt / tot]
a.bar(names, vals, color=["tab:blue", "tab:red"]); a.axhline(0.05, color="k", ls="--"); a.text(-0.4, 0.055, "0.05", fontsize=11)
for i, v in enumerate(vals): a.text(i, v + 0.01, "p = %.3f" % v, ha="center", fontsize=13)
for i, r in enumerate(nrows): a.bar(2 + i, r["p_both_with_drop_one_freedom"], color="tab:gray"); a.text(2 + i, r["p_both_with_drop_one_freedom"] + 0.01, "%.3f" % r["p_both_with_drop_one_freedom"], ha="center", fontsize=12)
a.set_xticks(range(2 + len(nrows))); a.set_xticklabels(names + ["random times\nindependent", "random times\ncommon dip", "common dip,\nfamily order"], fontsize=10)
a.set_ylabel("probability under the null"); a.set_ylim(0, max(0.5, max(vals) + 0.1))
a.set_title("(c) Null probabilities. Blue/red: wavelength order.\nGrey: random minima that still hit event\nwindow AND F20 +-20 % (may drop one channel)", fontsize=13); a.grid(alpha=0.3, axis="y")
a = ax[1, 1]
qq = mv[np.isfinite(mv.tclear) & (mv.tclear > 0) & (mv.tclear < 600)]
for sname, c_ in zip(["blue5", "blue4_no439", "blue4_no298", "argon+blue8", "all10"], ["tab:blue", "tab:cyan", "tab:purple", "tab:orange", "tab:red"]):
    s = qq[qq.subset == sname]; a.scatter(s.tclear, s.d0, s=28, color=c_, alpha=0.55, label=f"{sname} ({100*mv[mv.subset==sname].pass_both.mean():.0f} % pass)")
a.axvspan(*EV, color="gold", alpha=0.35); a.axhspan(0.8 * D0, 1.2 * D0, color="tab:green", alpha=0.15)
a.set_xlim(100, 500); a.set_ylim(0, 300); a.set_xlabel("extrapolated zero-oxide time (s)"); a.set_ylabel("extrapolated thickness at ICP on (nm)")
a.set_title("(d) %d analysis variants (smoothing x window\nx rule x channel set): %.0f %% land in both bands" % (len(mv), 100 * mv.pass_both.mean()), fontsize=13); a.legend(fontsize=10); a.grid(alpha=0.3)
fig.suptitle("C2. Is the interference-minima result robust? (Session 1 audit)", fontsize=15, y=0.995)
fig.tight_layout(); fig.savefig(os.path.join(F, "C2_minima_null_and_multiverse.png"), dpi=130); plt.close(fig)
json.dump(res, open(os.path.join(T, "C_minima_audit.json"), "w"), indent=1, default=float)
