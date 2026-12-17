"""Figures for S3_ANALYSIS.md (simple, slide-ready)."""
from s3load import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
t1 = trend(S1 / "S1_OES-trend.txt", "2026-12-02"); r1 = rel(t1, t1[t1["750.6"] > 5000].index[0])
k2 = oes_disk(S2 / "OES_2026-12-09_S2_RUN1.csv"); r2 = rel(k2, k2[k2["750.6"] > 500].index[0])
t3 = trend(D3 / "OEStrendviewexporttoclipboard.txt", "2026-12-17"); r3 = rel(t3, t3[t3["750.6"] > 500].index[0])
def lit(r, end): return r[(r.index >= 0) & (r.index <= end)]
r1 = lit(r1, 420); r2 = lit(r2, 118.5); r3 = lit(r3, 299)
sm = lambda s, n: s.rolling(n, min_periods=1).mean()
C1, C2, C3 = "#7f7f7f", "#1f77b4", "#d62728"

# Fig 1: the event in S3
fig, ax = plt.subplots(figsize=(10, 5.2))
ref = lambda s: s[(s.index >= 70) & (s.index < 90)].mean()
for ch, lab, col in [("387.2", "387.2 nm (rises)", "#d62728"), ("703.4", "703.4 nm, fluorine (falls)", "#1f77b4"), ("685.3", "685.3 nm, fluorine (falls)", "#17becf"), ("451.0", "451.0 nm, CO-type (falls)", "#2ca02c"), ("750.6", "750.6 nm, argon (reference)", "#7f7f7f")]:
    s = sm(r3[ch], 4); ax.plot(s.index, s / ref(r3[ch]), color=col, lw=1.8, label=lab)
ax.axvspan(91, 119, color="#ffdd88", alpha=0.45, lw=0); ax.text(105, 1.83, "predicted clear\n91-119 s", ha="center", fontsize=9.5)
ax.axvspan(189, 226, color="#cccccc", alpha=0.5, lw=0); ax.text(207.5, 1.83, "where the Session 1\nevent was (189-226 s)", ha="center", fontsize=9.5)
for x in (101, 133): ax.axvline(x, color="k", lw=0.9, ls="--")
ax.text(117, 0.52, "measured change\n101-133 s", ha="center", fontsize=9.5)
ax.set_xlim(0, 300); ax.set_ylim(0.45, 2.0); ax.set_xlabel("Seconds after plasma on"); ax.set_ylabel("Signal relative to its 70-90 s level")
ax.set_title("Session 3 (17 Dec): the plasma changed once, at about 100-135 s, and nothing happened later")
ax.legend(loc="center right", fontsize=9.5, frameon=False); ax.grid(alpha=0.25); fig.tight_layout(); fig.savefig(HERE / "fig1_S3_event.png", dpi=150); plt.close(fig)

# Fig 2: same wafer, same recipe: S2 (thick oxide left) vs S3 (cleared)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6), sharex=True)
for ax, ch, ttl in [(axs[0], "387.2", "387.2 nm"), (axs[1], "703.4", "703.4 nm (fluorine)")]:
    ax.plot(r2.index, sm(r2[ch], 2), color=C2, lw=2, label="Session 2, 9 Dec: 168 nm oxide, stopped at 120 s, not cleared")
    ax.plot(r3.index, sm(r3[ch], 4), color=C3, lw=2, label="Session 3, 17 Dec: same wafer, about 77 nm left, cleared")
    ax.axvspan(101, 133, color="#ffdd88", alpha=0.45, lw=0); ax.set_title(ttl); ax.set_xlabel("Seconds after plasma on"); ax.set_ylabel("Counts"); ax.grid(alpha=0.25); ax.set_xlim(0, 300)
axs[0].set_ylim(4000, 11000); axs[1].set_ylim(1400, 4000)
axs[0].legend(fontsize=8.5, frameon=False, loc="upper right")
fig.suptitle("Same wafer and recipe: with thick oxide the signals keep drifting; when the oxide runs out they switch (shaded)", fontsize=11.5)
fig.tight_layout(); fig.savefig(HERE / "fig2_S2_vs_S3_same_wafer.png", dpi=150); plt.close(fig)

# Fig 3: endpoint ratio on all three runs with the rule
def ratio(r, n): return sm(r["387.2"] / r["703.4"], n)
fig, ax = plt.subplots(figsize=(10, 5))
for r, n, col, lab, start, done in [(r1, 10, C1, "Session 1 (148.6 nm oxide)", 207.5, 244.5), (r2, 3, C2, "Session 2 (168 nm, stopped at 120 s, no clear)", None, None), (r3, 10, C3, "Session 3 (about 77 nm left)", 115.5, 154.5)]:
    s = ratio(r, n); a = s[s.index >= 45]; base = a.cummin()
    ax.plot(s.index, s / a.min(), color=col, lw=2, label=lab)
    if start: ax.plot([start], [(s / a.min())[s.index >= start].iloc[0]], "v", color=col, ms=11, mec="k"); ax.plot([done], [(s / a.min())[s.index >= done].iloc[0]], "s", color=col, ms=9, mec="k")
ax.axhline(1.3, color="k", lw=0.9, ls="--"); ax.text(302, 1.32, "+30 % line", fontsize=9.5)
ax.plot([], [], "v", color="w", mec="k", ms=11, label="rule: 'clearing has started'"); ax.plot([], [], "s", color="w", mec="k", ms=9, label="rule: 'signal flat again (change finished)'")
ax.set_xlim(0, 420); ax.set_ylim(0.8, 2.6); ax.set_xlabel("Seconds after ICP on"); ax.set_ylabel("(387.2 / 703.4), divided by its lowest value after 45 s")
ax.set_title("One ratio, three runs: it jumps by more than 2x when the oxide clears, and only then"); ax.legend(fontsize=9.5, frameon=False, loc="upper left"); ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig(HERE / "fig3_endpoint_ratio_three_runs.png", dpi=150); plt.close(fig)

# Fig 4: clear time vs oxide thickness
fig, ax = plt.subplots(figsize=(7.5, 5))
th = np.linspace(0, 190, 10)
ax.fill_between(th, th / 47 * 60, th / 38 * 60, color="#ffdd88", alpha=0.5, lw=0, label="38-47 nm/min band")
ax.plot(th, th / 45.2 * 60, color=C2, lw=1.5, ls="--", label="Session 2 rate, 45.2 nm/min (thickness removed in 120 s)")
ax.errorbar([148.6], [207.5], xerr=[[3.6], [3.4]], yerr=[[18.5], [18.5]], fmt="o", color=C1, ms=8, capsize=4, label="Session 1: event 189-226 s, 148.6 nm")
ax.errorbar([76.6], [117], xerr=[[7.5], [7.9]], yerr=[[16], [16]], fmt="o", color=C3, ms=8, capsize=4, label="Session 3: event 101-133 s, 69-85 nm")
ax.annotate("Session 2: 168 nm,\nno event by 120 s", xy=(168, 120), xytext=(120, 60), arrowprops=dict(arrowstyle="->", color=C2), color=C2, fontsize=9.5)
ax.plot([168], [120], marker="^", color=C2, ms=9)
ax.set_xlim(0, 190); ax.set_ylim(0, 280); ax.set_xlabel("Oxide thickness at the start of the run (nm, F20)"); ax.set_ylabel("Time of the optical change (s after ICP on)")
ax.set_title("The change arrives later for thicker oxide:\nit follows the film, not the clock"); ax.legend(fontsize=8.5, frameon=False, loc="upper left"); ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig(HERE / "fig4_clear_time_vs_thickness.png", dpi=150); plt.close(fig)

# Fig 6: the one full spectrum with the channel windows (two zoomed panels)
s = snapshot(D3 / "OES_2026-12-17_S3_Snapshotfewsecondsafterignition.csv")
fig, axs = plt.subplots(2, 1, figsize=(12, 7.5))
panels = [(axs[0], 285, 465, 34000, {"297.7": "N2 / CO band", "336.9": "N2 337.1", "387.2": "no peak here\nbefore the clear", "420.0": "Ar 420.1", "439.4": "no peak", "451.0": "Ar 451.1 and/or\nCO 451.1"}),
          (axs[1], 640, 770, 11000, {"656.5": "no H line", "685.3": "shoulder of\nF 685.6-690.2", "700.6": "valley\n(background)", "703.4": "F 703.7", "706.9": "Ar 706.7", "750.6": "Ar 750.4\n(peak 25,800,\noff scale)"})]
for ax, lo, hi, top, lab in panels:
    m = (s.wl > lo) & (s.wl < hi); ax.plot(s.wl[m], s.I[m], color="k", lw=1.1)
    for k, (w, t) in enumerate(lab.items()):
        x = float(w); ax.axvspan(x - 1, x + 1, color="#d62728", alpha=0.35, lw=0)
        frac = {"700.6": 0.62, "703.4": 0.80, "706.9": 0.98}.get(w, 0.98 if k % 2 == 0 else 0.80)
        ax.text(x + (-3 if w == "700.6" else 3 if w == "706.9" else 0), top * frac, f"{w} nm\n{t}", ha="center", va="top", fontsize=9, color="#a00000", clip_on=True)
    ax.set_xlim(lo, hi); ax.set_ylim(0, top); ax.set_ylabel("Counts (500 ms)"); ax.grid(alpha=0.2)
axs[1].set_xlabel("Wavelength (nm)")
axs[0].set_title("Full spectrum 54 s after plasma on (before the clear). Red bands = logged windows, with what each one sits on")
fig.tight_layout(); fig.savefig(HERE / "fig6_spectrum_and_channel_windows.png", dpi=150); plt.close(fig)
print("figures written")
