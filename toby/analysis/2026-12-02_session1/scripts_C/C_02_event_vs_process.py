"""C_02: the 188-226 s event, recomputed from the raw trend export, and tested against every
logged process variable. Detection limits are reported, not just 'no change'."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from C_00_common import *

raw, out = paths(); T = os.path.join(out, "tables_C"); F = os.path.join(out, "figures_C")
tr = load_trend(raw); dl = load_datalog(raw)
T0 = pd.Timestamp("2026-12-02 11:32:01.5")      # first sample showing ICP light
tr["t"] = (tr.time - T0).dt.total_seconds(); dl["t"] = (dl.time - T0).dt.total_seconds()
dark = dark_levels(tr)
for w in USED: tr[col(w)] = tr[col(w)] - dark[col(w)]
res = {}

# ---------- 1. ramp fit per channel / ratio (line + ramp + slope change), 120-300 s ----------
def ramp_fit(t, y, t1grid, t2grid):
    best = None
    for t1 in t1grid:
        for t2 in t2grid:
            if t2 - t1 < 4: continue
            r = np.clip((t - t1) / (t2 - t1), 0, 1)
            X = np.c_[np.ones_like(t), t - 200, r, np.clip(t - t2, 0, None)]
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            sse = np.sum((y - X @ beta) ** 2)
            if best is None or sse < best[0]: best = (sse, t1, t2, beta)
    sse, t1, t2, beta = best
    lvl1 = beta[0] + beta[1] * (t1 - 200)
    return dict(t1=t1, t2=t2, step_pct=100 * beta[2] / lvl1, resid_sd_pct=100 * np.sqrt(sse / len(t)) / lvl1,
                slope_before_pct_min=6000 * beta[1] / lvl1, slope_after_pct_min=6000 * (beta[1] + beta[3]) / lvl1)
m = (tr.t >= 120) & (tr.t <= 300); t = tr.t[m].to_numpy()
series = {f"{w}": tr[col(w)][m].to_numpy() for w in USED}
for a, b in [(703.4, 706.9), (685.3, 750.6), (685.3, 706.9), (703.4, 750.6), (387.2, 336.9), (439.4, 420.0), (420.0, 750.6), (706.9, 750.6), (685.3, 703.4), (297.7, 336.9), (656.5, 750.6)]:
    series[f"{a}/{b}"] = (tr[col(a)][m] / tr[col(b)][m]).to_numpy()
rows = []
g1 = np.arange(170, 216, 2.0); g2 = np.arange(190, 250, 2.0)
for k, y in series.items():
    d = ramp_fit(t, y, g1, g2); d["series"] = k; rows.append(d)
rf = pd.DataFrame(rows)[["series", "t1", "t2", "step_pct", "resid_sd_pct", "slope_before_pct_min", "slope_after_pct_min"]]
rf["step_over_resid"] = (rf.step_pct / rf.resid_sd_pct).abs()
rf.to_csv(os.path.join(T, "C_event_ramp_fits.csv"), index=False)
print(rf.round(2).to_string())
big = rf[rf.step_over_resid > 8]
res["event_t1_median_big"] = float(big.t1.median()); res["event_t2_median_big"] = float(big.t2.median())
res["event_t1_range_big"] = [float(big.t1.min()), float(big.t1.max())]; res["event_t2_range_big"] = [float(big.t2.min()), float(big.t2.max())]

# ---------- 2. process variables: offset-episode mask, detection limits ----------
d = dl[(dl.t >= -200) & (dl.t <= 860)].copy()
d["p_mT"] = d.pres2 * 1000; d["p1"] = d.pres1 * 1e11
base_p1 = d.loc[(d.t > 60) & (d.t < 830), "p1"].quantile(0.75)
d["offset_ep"] = d.p1 < (base_p1 - 0.004)          # isolated-gauge channel dips with the common electrical offset
print("PRES1 baseline (isolated)", round(base_p1, 4), " offset episodes fraction during ICP:", d.loc[(d.t > 0) & (d.t < 830), "offset_ep"].mean().round(3))
ep = d[(d.t > 0) & (d.t < 830)]
print("mean P in/out of offset episodes (ICP 60-390 s):", ep[(ep.t > 60) & (ep.t < 390) & ep.offset_ep].p_mT.mean().round(2), ep[(ep.t > 60) & (ep.t < 390) & ~ep.offset_ep].p_mT.mean().round(2))
d["p_corr"] = d.p_mT + np.where(d.offset_ep, 0.59, 0.0)
def win(a, b, c="p_corr", clean=True):
    s = d[(d.t >= a) & (d.t < b)]
    if clean: s = s[~s.offset_ep]
    return s[c]
pre, post = win(128, 188), win(226, 286)
se = np.sqrt(pre.var() / len(pre) + post.var() / len(post))
res["pressure_pre_event_mT_128_188_clean"] = float(pre.mean()); res["pressure_post_event_mT_226_286_clean"] = float(post.mean())
res["pressure_step_mT"] = float(post.mean() - pre.mean()); res["pressure_step_se_mT_white"] = float(se)
print("pressure (offset-masked) pre %.3f post %.3f step %.3f +/- %.3f mTorr (white-noise SE; n=%d,%d)" % (pre.mean(), post.mean(), post.mean() - pre.mean(), se, len(pre), len(post)))
# episodes list near event
e = d[(d.t > 100) & (d.t < 300)]
chg = e.offset_ep.astype(int).diff().fillna(0)
print("offset episodes 100-300 s (start,end):", [(round(a, 0)) for a in e.t[chg != 0]])
# table of offset episodes with nearest logged match / RF change
evt = []
for c in ("m1load", "m1tune", "m2load", "m2tune", "rf1fwd", "rf2fwd"):
    ch = d[d[c] != d[c].shift()].iloc[1:]
    evt += [(float(r.t), c) for _, r in ch.iterrows()]
eps = []; on = None
for tt_, e_ in zip(d.t, d.offset_ep):
    if e_ and on is None: on = tt_
    if (not e_) and on is not None:
        near = min(evt, key=lambda x: abs(x[0] - on)); eps.append(dict(start_s=on, end_s=tt_, dur_s=tt_ - on, nearest_logged_change=near[1], change_minus_start_s=near[0] - on)); on = None
epdf = pd.DataFrame(eps); epdf.to_csv(os.path.join(T, "C_gauge_offset_episodes.csv"), index=False)
print(epdf.round(1).to_string())
icp_eps = epdf[(epdf.start_s > 12) & (epdf.start_s < 828)]
res["offset_episodes_icp_step_n"] = int(len(icp_eps)); res["offset_episodes_icp_step_total_s"] = float(icp_eps.dur_s.sum())
res["offset_episodes_141_252_n"] = int(((icp_eps.start_s >= 141) & (icp_eps.start_s <= 252)).sum()); res["offset_episodes_141_252_total_s"] = float(icp_eps[(icp_eps.start_s >= 141) & (icp_eps.start_s <= 252)].dur_s.sum())
# flows: residual from a smooth trend 60-320 s
for c in ("mfc1", "mfc4"):
    s = d[(d.t >= 60) & (d.t <= 320)]
    p = np.polyfit(s.t, s[c], 2); r = s[c] - np.polyval(p, s.t)
    ev = r[(s.t >= 180) & (s.t <= 235)]
    res[c + "_resid_sd_sccm"] = float(r.std()); res[c + "_max_abs_resid_in_event_sccm"] = float(ev.abs().max())
    res[c + "_at_188"] = float(np.interp(188, s.t, s[c])); res[c + "_at_226"] = float(np.interp(226, s.t, s[c]))
    print(c, "smooth-trend residual sd %.4f sccm; max |resid| in 180-235 s %.4f; value at 188 s %.3f, 226 s %.3f" % (r.std(), ev.abs().max(), res[c + "_at_188"], res[c + "_at_226"]))
# PID action: d(flow)/dt in 20 s blocks
blk = d[(d.t >= 60) & (d.t <= 330)].copy(); blk["b"] = (blk.t // 30) * 30
rate = blk.groupby("b").apply(lambda s: pd.Series(dict(dCF4_sccm_min=np.polyfit(s.t, s.mfc4, 1)[0] * 60, P=s.p_corr.mean(), Praw=s.p_mT.mean())), include_groups=False)
print(rate.round(3).T.to_string())
rate.to_csv(os.path.join(T, "C_pid_rate_30s_blocks.csv"))

# gas volume delivered since each valve opened, at event start/end (line-slug hypothesis)
gas = dl[(dl.t >= -200) & (dl.t <= 300)]
dt = np.gradient(gas.t.to_numpy())
cum1 = np.cumsum(gas.mfc1.to_numpy() * dt) / 60; cum4 = np.cumsum(gas.mfc4.to_numpy() * dt) / 60
for name, cum in (("MFC01('Ar')", cum1), ("MFC04(CF4)", cum4)):
    a = np.interp(188, gas.t, cum); b = np.interp(226, gas.t, cum); z = np.interp(0, gas.t, cum)
    res["scc_delivered_" + name + "_at_ICPon_188_226"] = [float(z), float(a), float(b)]
    print(name, "standard cc delivered since valve open: at ICP on %.1f, at 188 s %.1f, at 226 s %.1f" % (z, a, b))
t_gas_on = float(gas.t[gas.mfc4 > 1].iloc[0]); res["gas_on_t_rel_icp_s"] = t_gas_on
print("gas on at t =", t_gas_on, "-> event starts", 188 - t_gas_on, "s after gas-on")

# Ar-line bound on any coupling / brightness change across the event
for w in (750.6, 706.9, 420.0):
    r = rf[rf.series == str(w)].iloc[0]
    print("Ar-type channel", w, "fitted step %.2f %% (resid %.2f %%), slope before/after %.1f / %.1f %%/min" % (r.step_pct, r.resid_sd_pct, r.slope_before_pct_min, r.slope_after_pct_min))

# ---------- 3. Figure C1: event vs process variables ----------
plt.rcParams.update({"font.size": 13, "axes.titlesize": 14, "axes.labelsize": 13})
fig, ax = plt.subplots(7, 1, figsize=(10, 19.5), sharex=True)
z = tr[(tr.t >= -190) & (tr.t <= 420)]
def norm(k, a=150, b=185):
    ref = tr.loc[(tr.t >= a) & (tr.t < b), k].mean(); return smooth(z[k].to_numpy(), 5) / ref
cols = {703.4: "tab:green", 685.3: "tab:olive", 387.2: "tab:purple", 336.9: "tab:blue", 439.4: "tab:cyan", 750.6: "tab:red", 706.9: "tab:orange", 420.0: "k", 297.7: "tab:brown", 656.5: "tab:pink"}
for w in USED:
    ax[0].plot(z.t, norm(col(w)), color=cols[w], lw=1.6, label=f"{w:.1f}")
ax[0].set_ylim(0.6, 1.8); ax[0].set_ylabel("channel / its mean\nat 150-185 s"); ax[0].legend(ncol=5, fontsize=10, loc="upper center", title="raw channels (nm), dark-subtracted")
ax[0].set_title("C1. The 188-226 s event against every logged process variable (t = 0 at ICP light, 11:32:01.5 PC)")
for a_, b_, c_ in [(703.4, 706.9, "tab:green"), (685.3, 750.6, "tab:olive"), (387.2, 336.9, "tab:purple"), (706.9, 750.6, "tab:orange")]:
    r = z[col(a_)] / z[col(b_)]; ref = (tr[col(a_)] / tr[col(b_)])[(tr.t >= 150) & (tr.t < 185)].mean()
    ax[1].plot(z.t, smooth(r.to_numpy(), 5) / ref, color=c_, lw=1.8, label=f"{a_}/{b_}")
ax[1].set_ylim(0.6, 1.8); ax[1].set_ylabel("ratio / its mean\nat 150-185 s"); ax[1].legend(ncol=2, fontsize=11, loc="upper left")
dd = d[(d.t >= -190) & (d.t <= 420)]
ax[2].plot(dd.t, dd.p_mT, color="0.6", lw=1, label="PRES2 as logged")
ax[2].plot(dd.t, dd.p_corr, color="tab:blue", lw=1.5, label="with the -0.59 mTorr read-out offset episodes put back")
ax[2].axhline(10, color="r", ls=":", lw=1); ax[2].text(-185, 10.15, "10 mTorr setpoint", color="r", fontsize=10)
ax[2].set_ylabel("pressure (mTorr)"); ax[2].set_ylim(0, 11.5); ax[2].legend(fontsize=10, loc="lower right")
ax[3].plot(dd.t, dd.mfc4, color="tab:green", label="MFC04 CF4 (sccm)"); ax[3].set_ylabel("CF4 (sccm)"); ax[3].set_ylim(24.5, 27.5)
a2 = ax[3].twinx(); a2.plot(dd.t, dd.mfc1, color="tab:orange", label='MFC01 "Ar" (sccm)'); a2.set_ylabel('"Ar" (sccm)'); a2.set_ylim(5.3, 6.1)
ax[3].legend(loc="upper left", fontsize=10); a2.legend(loc="lower right", fontsize=10)
ax[4].step(dd.t, dd.m1load, where="post", color="tab:red", label="ICP match load %"); ax[4].step(dd.t, dd.m1tune, where="post", color="tab:red", ls="--", label="ICP match tune %")
ax[4].step(dd.t, dd.m2load, where="post", color="tab:blue", label="bias match load %"); ax[4].step(dd.t, dd.m2tune, where="post", color="tab:blue", ls="--", label="bias match tune %")
ax[4].set_ylabel("match position (%)"); ax[4].legend(ncol=2, fontsize=10, loc="center right")
ax[5].plot(dd.t, dd.rf1fwd, color="tab:red", label="ICP forward W"); ax[5].plot(dd.t, dd.rf2fwd, color="tab:blue", label="bias forward W")
ax[5].plot(dd.t, 10 * dd.rf1ref, color="tab:red", ls=":", label="ICP reflected x10"); ax[5].plot(dd.t, 10 * dd.rf2ref, color="tab:blue", ls=":", label="bias reflected x10")
ax[5].set_ylabel("RF power (W)"); ax[5].legend(ncol=2, fontsize=10, loc="center right")
ax[6].plot(dd.t, dd.p1, color="tab:gray", lw=1.2); ax[6].fill_between(dd.t, 5.930, 5.950, where=dd.offset_ep, color="tab:red", alpha=0.25, step="mid")
ax[6].set_ylim(5.930, 5.950); ax[6].set_ylabel("isolated gauge input" + chr(10) + "(PRES1, x1e-11)"); ax[6].set_xlabel("seconds after ICP on")
ax[6].text(-185, 5.9312, "red = read-out offset episodes; several start at a logged match move or RF on/off" + chr(10) + "(table C_gauge_offset_episodes.csv). They cluster at 141-252 s.", fontsize=10)
for a in ax:
    a.axvspan(188, 226, color="gold", alpha=0.35, zorder=0); a.axvline(0, color="k", lw=0.8); a.axvline(-165.8, color="k", lw=0.8, ls="--")
    a.axvline(147.2, color="tab:red", lw=0.8, ls=":"); a.axvline(178.2, color="tab:red", lw=0.8, ls=":"); a.grid(alpha=0.3)
ax[0].text(228, 0.63, "event", fontsize=11); ax[0].text(-160, 0.75, "bias only (20 W)", fontsize=11); ax[0].text(100, 0.63, "match steps", color="tab:red", fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(F, "C1_event_vs_process.png"), dpi=140); plt.close(fig)
json.dump(res, open(os.path.join(T, "C_event_process.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
