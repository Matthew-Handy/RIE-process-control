"""C_04: quantify the alternative explanations.
(1) post-event drift vs PID flow; (2) could a slow, smeared late clear hide in the F/Ar drift?
(3) rate arithmetic with the bias-only phase counted or not; (4) F balance and ion-flux arithmetic;
(5) gas-line slug timing; (6) Session 2 predictions."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from C_00_common import *

raw, out = paths(); T = os.path.join(out, "tables_C"); F = os.path.join(out, "figures_C")
tr = load_trend(raw); dl = load_datalog(raw)
T0 = pd.Timestamp("2026-12-02 11:32:01.5"); tr["t"] = (tr.time - T0).dt.total_seconds(); dl["t"] = (dl.time - T0).dt.total_seconds()
dark = dark_levels(tr)
for w in USED: tr[col(w)] = tr[col(w)] - dark[col(w)]
rng = np.random.default_rng(7); res = {}
D0 = 148.6; NL = chr(10)

# ---------- 1. post-event drift vs flow ----------
post = tr[(tr.t >= 240) & (tr.t <= 828)].copy()
d = dl[(dl.t >= 240) & (dl.t <= 828)]
post["cf4"] = np.interp(post.t, d.t, d.mfc4); post["ar"] = np.interp(post.t, d.t, d.mfc1); post["p"] = np.interp(post.t, d.t, d.pres2 * 1000)
rows = []
for a, b in [(240, 390), (390, 600), (600, 828)]:
    s = post[(post.t >= a) & (post.t < b)]
    def sl(y): return 6000 * np.polyfit(s.t, np.log(y), 1)[0]
    rows.append(dict(window=f"{a}-{b} s", ar750_pct_min=sl(s[col(750.6)]), ar707_pct_min=sl(s[col(706.9)]), ar420_pct_min=sl(s[col(420.0)]), flow_pct_min=sl(s.cf4), gauge_pct_min=sl(s.p),
                     F703_707_pct_min=sl(s[col(703.4)] / s[col(706.9)]), F685_750_pct_min=sl(s[col(685.3)] / s[col(750.6)]), F685_707_pct_min=sl(s[col(685.3)] / s[col(706.9)]),
                     n337_pct_min=sl(s[col(336.9)]), r387_337_pct_min=sl(s[col(387.2)] / s[col(336.9)])))
dr = pd.DataFrame(rows); dr.to_csv(os.path.join(T, "C_post_event_slopes.csv"), index=False); print(dr.round(2).T.to_string())
# 60 s block slopes: does Ar 750 follow flow or the gauge?
post["b"] = (post.t // 60) * 60
blk = post.groupby("b").apply(lambda s: pd.Series(dict(ar=6000 * np.polyfit(s.t, np.log(s[col(750.6)]), 1)[0], flow=6000 * np.polyfit(s.t, np.log(s.cf4), 1)[0], gauge=6000 * np.polyfit(s.t, np.log(s.p), 1)[0])) if len(s) > 60 else None, include_groups=False).dropna()
r_flow = np.corrcoef(blk.ar, blk.flow)[0, 1]; r_gauge = np.corrcoef(blk.ar, blk.gauge)[0, 1]
print("60 s blocks: corr(slope Ar750, slope flow) = %.2f ; corr(slope Ar750, slope gauge pressure) = %.2f (n=%d)" % (r_flow, r_gauge, len(blk)))
tot = lambda y: 100 * (y.iloc[-60:].mean() / y.iloc[:60].mean() - 1)
res["post_event_total_change_pct"] = dict(ar750=tot(post[col(750.6)]), ar707=tot(post[col(706.9)]), cf4_flow=tot(post.cf4), gauge=tot(post.p), F703_707=tot(post[col(703.4)] / post[col(706.9)]), F685_750=tot(post[col(685.3)] / post[col(750.6)]))
res["corr_block_slopes_ar750_flow"] = float(r_flow); res["corr_block_slopes_ar750_gauge"] = float(r_gauge)
print(res["post_event_total_change_pct"])

# ---------- 2. could a slow late clear hide in the F/Ar drift? ----------
def detect_limits(y, t, widths=(40, 110, 180), centers=np.arange(300, 770, 10), nboot=400, block=120):
    """Template = smooth downward step (logistic, 10-90 % width W) made orthogonal to a cubic drift.
    Returns fitted amplitude at each centre and the family-wise 95 % detection limit (block-bootstrap null of the cubic residuals)."""
    x = (t - t.mean()) / t.std(); B = np.c_[np.ones_like(x), x, x**2, x**3]
    P = np.eye(len(x)) - B @ np.linalg.pinv(B); r = P @ np.log(y)
    out_ = []
    nb = int(block / 0.5); nblk = int(np.ceil(len(r) / nb))
    for W in widths:
        tau = W / 4.394
        S = np.array([P @ (1 / (1 + np.exp(-(t - c) / tau))) for c in centers])   # rising logistic; amplitude negative = fall
        nrm = (S**2).sum(axis=1)
        amp = (S @ r) / nrm
        mx = []
        for _ in range(nboot):
            starts = rng.integers(0, len(r) - nb, nblk); rb = np.concatenate([r[s:s + nb] for s in starts])[:len(r)] * rng.choice([-1, 1])
            rb = P @ rb; mx.append(np.abs((S @ rb) / nrm))
        mx = np.array(mx); lim_fw = np.percentile(mx.max(axis=1), 95); lim_pt = np.percentile(mx, 95, axis=0)
        absorbed = 1 - nrm / np.array([((1 / (1 + np.exp(-(t - c) / tau)) - 0.5) ** 2).sum() for c in centers])
        for c, a_, lp, ab in zip(centers, amp, lim_pt, absorbed):
            out_.append(dict(width_s=W, center_s=c, fitted_step_pct=100 * a_, limit95_pointwise_pct=100 * lp, limit95_familywise_pct=100 * lim_fw, frac_template_absorbed_by_cubic=ab))
    return pd.DataFrame(out_)
t = post.t.to_numpy()
lims = {}
for name, y in {"703.4/706.9": post[col(703.4)] / post[col(706.9)], "685.3/750.6": post[col(685.3)] / post[col(750.6)], "685.3/706.9": post[col(685.3)] / post[col(706.9)], "387.2/336.9": post[col(387.2)] / post[col(336.9)]}.items():
    L = detect_limits(y.to_numpy(), t); L["series"] = name; lims[name] = L
LL = pd.concat(lims.values()); LL.to_csv(os.path.join(T, "C_late_clear_slow_step_limits.csv"), index=False)
summ = LL.groupby(["series", "width_s"]).agg(limit_fw=("limit95_familywise_pct", "first"), max_abs_fitted=("fitted_step_pct", lambda v: np.abs(v).max()), most_negative=("fitted_step_pct", "min"),
                                             absorbed_med=("frac_template_absorbed_by_cubic", "median")).round(2)
print(NL + "SLOW-STEP SEARCH after the event (240-828 s), cubic drift removed:"); print(summ.to_string())
res["late_slow_step"] = summ.reset_index().to_dict(orient="records")

# ---------- 3. rate arithmetic with the bias-only phase ----------
t_bias = 166.0; ev = (188.0, 226.0)
rr = []
for beta in (0, 0.25, 0.5, 0.75, 1.0):   # bias-only etch rate as a fraction of the ICP-phase rate
    for tc in ev:
        rate_icp = D0 / (tc + beta * t_bias) * 60
        rr.append(dict(beta=beta, clear_s=tc, icp_phase_rate_nm_min=rate_icp, removed_in_bias_only_nm=beta * rate_icp / 60 * t_bias))
rt = pd.DataFrame(rr); rt.to_csv(os.path.join(T, "C_rate_vs_bias_phase.csv"), index=False); print(NL + "RATE if the event is the clear, vs how much the 166 s bias-only phase etched:"); print(rt.round(1).to_string())
res["rate_floor_if_cleared_by_rf_off_icp_only"] = D0 / 830 * 60; res["rate_floor_if_cleared_total_plasma"] = D0 / 994.5 * 60

# ---------- 4. F balance and ion-flux arithmetic (100 mm wafer; manual: holder 100 mm, chamber 9.75 in x 10 in, quartz window 9.73 in) ----------
A_w = np.pi * 5.0**2; SCCM = 4.48e17   # particles/s per sccm
n_sio2 = 2.2e22; n_si = 5.0e22
ar = []
for rate in (7, 12.7, 15, 20.9, 25, 39, 44, 47):
    v = rate * 1e-7 / 60                       # cm/s
    ox = v * n_sio2 * A_w / SCCM; si = v * n_si * A_w / SCCM
    ar.append(dict(rate_nm_min=rate, SiO2_removed_sccm=ox, O_atoms_released_sccm=2 * ox, F_atoms_used_by_oxide_sccm=4 * ox, F_atoms_used_by_Si_at_same_rate_sccm=4 * si,
                   extra_F_sink_at_clear_sccm=4 * (si - ox), ion_flux_x_yield_needed_mA_cm2=v * n_sio2 * 1.602e-19 * 1e3))
fb = pd.DataFrame(ar); fb.to_csv(os.path.join(T, "C_F_balance_ion_flux.csv"), index=False); print(NL + "F BALANCE (100 mm wafer) and ion flux x yield needed:"); print(fb.round(3).to_string())
# F production bound: 100 W at 50-200 eV per free F atom
for ev_per_F in (50, 100, 200):
    print("  if every %d eV of the 100 W ICP power frees one F atom: %.1f sccm of F atoms" % (ev_per_F, 100 / 1.602e-19 / ev_per_F / SCCM))
print("  feed: 26 sccm CF4 = %.0f sccm of F atoms bound in CF4" % (4 * 26))
print("  bias power density on the 100 mm holder: %.2f W/cm2" % (20 / A_w))
# Si depth implied by 10 min over-etch at CF4 selectivity ~1
for sel in (1.0, 2.0, 5.0):
    print("  Si removed in the %.0f s after the event at 44 nm/min oxide rate and SiO2:Si = %.0f:1 -> %.0f nm" % (830 - 207, sel, 44 / sel * (830 - 207) / 60))

# ---------- 5. gas-line slug: front width from molecular diffusion ----------
t_tr = 371.0
for Dm, L in [(0.1, 150), (0.1, 300), (0.07, 150), (0.07, 300), (0.2, 300)]:
    sig_t = t_tr * np.sqrt(2 * Dm * t_tr) / L
    print("  diffusion-broadened front: D = %.2f cm2/s, line %d cm, transit %d s -> 10-90 %% width %.0f s" % (Dm, L, t_tr, 2.563 * sig_t))

# ---------- 6. Session 2 predictions: oxide left after an interrupted run ----------
def left(T_icp, t_b, rate_icp, beta): return max(0.0, D0 - rate_icp / 60 * (T_icp + beta * t_b))
pr = []
for T_icp in (90, 120, 150):
    for t_b in (20, 60, 166):
        H1 = [left(T_icp, t_b, r, 0) for r in (39, 47)]
        H1b = [left(T_icp, t_b, D0 / (tc + t_bias) * 60, 1.0) for tc in ev]
        H2 = [left(T_icp, t_b, r, b) for r in (10.75, 20.9) for b in (0, 1)]
        pr.append(dict(icp_stop_s=T_icp, bias_only_s=t_b, H1_event_is_clear_bias_etches_nothing=f"{min(H1):.0f}-{max(H1):.0f}", H1b_event_is_clear_bias_etches_like_icp=f"{min(H1b):.0f}-{max(H1b):.0f}",
                       H2_late_clear_10p75_to_20p9=f"{min(H2):.0f}-{max(H2):.0f}", H1_lo=min(H1), H1_hi=max(H1), H1b_lo=min(H1b), H1b_hi=max(H1b), H2_lo=min(H2), H2_hi=max(H2)))
ps = pd.DataFrame(pr); ps.to_csv(os.path.join(T, "C_session2_predictions.csv"), index=False); print(NL + "SESSION 2 PREDICTIONS (nm of oxide left, start 148.6 nm):"); print(ps.iloc[:, :6].to_string())

# ---------- figure C3 ----------
plt.rcParams.update({"font.size": 14})
fig, ax = plt.subplots(4, 1, figsize=(9, 28)); ax = ax.reshape(2, 2)
a = ax[0, 0]
full = tr[(tr.t >= 30) & (tr.t <= 828)]
for (x_, y_, c_) in [(703.4, 706.9, "tab:green"), (685.3, 750.6, "tab:olive"), (685.3, 706.9, "tab:cyan")]:
    r = (full[col(x_)] / full[col(y_)]).to_numpy(); a.plot(full.t / 60, smooth(r, 21) / r[(full.t > 150) & (full.t < 185)].mean(), color=c_, lw=1.8, label=f"{x_}/{y_}")
r = (full[col(750.6)]).to_numpy(); a.plot(full.t / 60, smooth(r, 21) / r[(full.t > 150) & (full.t < 185)].mean(), color="tab:red", lw=1.5, label="750.6 alone")
dd = dl[(dl.t >= 30) & (dl.t <= 828)]; a.plot(dd.t / 60, dd.mfc4 / dd.mfc4[(dd.t > 150) & (dd.t < 185)].mean(), color="k", ls="--", lw=1.5, label="CF4 flow (PID)")
a.plot(dd.t / 60, smooth((dd.pres2 * 1000).to_numpy(), 31) / (dd.pres2 * 1000)[(dd.t > 150) & (dd.t < 185)].mean(), color="0.6", lw=1.2, label="gauge pressure (31 s mean)")
a.axvspan(188 / 60, 226 / 60, color="gold", alpha=0.35)
for r_, lab in [(12.7, "12.7"), (15, "15"), (20.9, "20.9")]:
    a.axvline(D0 / r_, color="tab:purple", ls=":", lw=1.2); a.text(D0 / r_ + 0.05, 0.52, lab, color="tab:purple", fontsize=10, rotation=90)
a.text(7.2, 0.47, "clear time if nm/min =", color="tab:purple", fontsize=10)
a.set_ylim(0.45, 1.35); a.set_xlabel("minutes after ICP on"); a.set_ylabel("value / its mean at 150-185 s"); a.legend(fontsize=10, ncol=2, loc="upper left"); a.grid(alpha=0.3)
a.set_title("(a) After the event: F-window/Ar ratios keep falling," + NL + "Ar 750 rises steadily and ignores the gauge sag")
a = ax[0, 1]
for name, c_ in [("703.4/706.9", "tab:green"), ("685.3/750.6", "tab:olive")]:
    L = lims[name]
    for W, ls in [(40, "-"), (110, "--"), (180, ":")]:
        s = L[L.width_s == W]; a.plot(s.center_s / 60, s.fitted_step_pct, color=c_, ls=ls, lw=1.8, label=f"{name}, fitted step, width {W} s")
        a.plot(s.center_s / 60, -s.limit95_familywise_pct, color=c_, ls=ls, lw=0.8, alpha=0.6)
a.axhspan(-10, -3.5, color="tab:purple", alpha=0.12); a.text(5.1, -9.6, "rough size of the F drop a clear at" + NL + "15 nm/min would give (loading arithmetic)", fontsize=10, color="tab:purple")
a.axhline(0, color="k", lw=0.8); a.set_ylim(-12, 6); a.set_xlabel("centre of a hypothetical slow late clear (min after ICP on)"); a.set_ylabel("extra step in the ratio (%)" + NL + "after removing a cubic drift")
a.legend(fontsize=10, ncol=2, loc="upper center"); a.grid(alpha=0.3)
a.set_title("(b) Could a slow late clear hide in the drift?" + NL + "thick = best-fit extra step; thin = 95 % family-wise limit")
a = ax[1, 0]
bb = np.linspace(0, 1, 50)
a.fill_between(bb, D0 / (226 + bb * t_bias) * 60, D0 / (188 + bb * t_bias) * 60, color="gold", alpha=0.6, label="ICP-phase rate if the event is the clear")
for r_, lab in [(7, "7 (last qtr, other recipe)"), (12.7, "12.7 (old SOP)"), (15, "~15 (recalled)"), (20.9, "20.9 (old SOP, blank oxide)")]:
    a.axhline(r_, color="tab:purple", ls=":", lw=1.2); a.text(0.01, r_ + 0.5, lab, color="tab:purple", fontsize=10)
a.axhline(D0 / 830 * 60, color="k", ls="--", lw=1); a.text(0.45, D0 / 830 * 60 + 0.5, "floor: cleared by RF off (10.7)", fontsize=10)
a.set_xlabel("bias-only (20 W, 166 s) etch rate as a fraction of the ICP-phase rate"); a.set_ylabel("oxide etch rate (nm/min)"); a.set_ylim(0, 52); a.legend(fontsize=11, loc="upper right"); a.grid(alpha=0.3)
a.set_title("(c) The '39-47 nm/min' assumes the bias-only" + NL + "phase etched nothing. If it etched, the rate is lower")
a = ax[1, 1]
s = ps[ps.bias_only_s != 60]
ypos = 0; labels = []
for _, r in s.iterrows():
    for (lo, hi, c_, nm) in [(r.H1_lo, r.H1_hi, "gold", "H1"), (r.H1b_lo, r.H1b_hi, "tab:orange", "H1b"), (r.H2_lo, r.H2_hi, "tab:blue", "H2")]:
        a.barh(ypos, hi - lo, left=lo, color=c_, edgecolor="k", height=0.8); ypos += 1
    labels.append((ypos - 2, f"stop {int(r.icp_stop_s)} s ICP," + NL + f"bias-only {int(r.bias_only_s)} s")); ypos += 0.8
a.set_yticks([p for p, _ in labels]); a.set_yticklabels([l for _, l in labels], fontsize=10)
a.axvline(15, color="r", ls=":"); a.text(16, ypos - 0.9, "F20 floor ~15 nm", color="r", fontsize=10)
from matplotlib.patches import Patch
a.legend(handles=[Patch(color="gold", label="H1: event = clear, bias-only etches nothing"), Patch(color="tab:orange", label="H1b: event = clear, bias-only etches like ICP"), Patch(color="tab:blue", label="H2: clear was late (10.75-20.9 nm/min)")], fontsize=11, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=1)
a.set_xlim(0, 150); a.set_xlabel("oxide left at centre after an interrupted run (nm), start 148.6 nm"); a.grid(alpha=0.3, axis="x")
a.set_title("(d) Session 2 predictions: a short bias-only phase" + NL + "separates the hypotheses; a long one blurs them")
fig.suptitle("C3. Alternative explanations, quantified (Session 1 audit)", fontsize=15, y=0.995)
fig.tight_layout(); fig.savefig(os.path.join(F, "C3_alternatives_quantified.png"), dpi=130); plt.close(fig)
json.dump(res, open(os.path.join(T, "C_alternatives.json"), "w"), indent=1, default=float)
