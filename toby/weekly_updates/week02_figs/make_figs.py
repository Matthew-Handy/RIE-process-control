# Figures for Week 2 deck (RHIT palette). Inputs: repo-root "Session 2" exports, Session 1 aligned table, F20 map csv.
import os, csv, datetime as dt, statistics as st
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..", "..")
D = os.path.join(ROOT, "Session 2"); S1T = os.path.join(HERE, "..", "..", "analysis", "2026-12-02_session1", "tables")
R, K, G, B, L = "#B50938", "#171717", "#666666", "#315578", "#D8D8D8"
plt.rcParams.update({"font.family": "Arial", "font.size": 15, "axes.edgecolor": G, "axes.labelcolor": K,
    "xtick.color": K, "ytick.color": K, "axes.spines.top": False, "axes.spines.right": False})
sec = lambda s: (lambda p: int(p[0])*3600+int(p[1])*60+int(p[2]))(s.split(":")); ON = sec("11:41:47")
def cols(fn):
    Ls = open(os.path.join(D, fn)).read().splitlines(); n = len(Ls[0].split("\t"))//2; c = [[] for _ in range(n)]
    for l in Ls[1:]:
        p = l.split("\t")
        for k in range(n):
            if 2*k+1 < len(p) and p[2*k].strip(): c[k].append((sec(p[2*k])-ON, float(p[2*k+1].split()[0])))
    return c
P = cols("pressureplasmicongraphexport.txt"); Gs = cols("gasplasmicongraphexport.txt")
base = dt.datetime(1899, 12, 30); T = []; V = []
for r in list(csv.reader(open(os.path.join(D, "OES_2026-12-09_S2_RUN1.csv"))))[1:]:
    x = base+dt.timedelta(days=float(r[0])); s = x.hour*3600+x.minute*60+x.second+x.microsecond/1e6-ON
    if -10 <= s <= 125: T.append(s); V.append([float(v) for v in r[1:]])
T = np.array(T); V = np.array(V); K_ = {"Ar750.6":0,"F685.3":1,"F703.4":3,"SiF439.4":7,"CH387.2":9,"Ar420.0":11,"CO451.0":8}
def sm(y, w=4): return np.array([np.mean(y[max(0, i-w):i+w+1]) for i in range(len(y))])
before = [167.10,169.14,167.09,166.44,161.66,172.63,169.39,169.39,160.45]; after = [75.79,76.06,77.61,74.75,76.49,82.28,84.51,73.01,69.08]
rem = [b-a for b, a in zip(before, after)]; pos = [(0,0),(-1,0),(-2,0),(2,0),(1,0),(0,-1),(0,-2),(0,1),(0,2)]

# G1: wafer maps
fig, axs = plt.subplots(1, 3, figsize=(9.2, 3.9), dpi=200)
for ax, vals, ttl, col, big in ((axs[0], before, "Before", B, "167 nm"), (axs[1], after, "After 2:00", B, "76 nm"), (axs[2], rem, "Removed", R, "91 nm")):
    ax.add_patch(Circle((0, 0), 2.75, fc="white", ec=K, lw=1.5)); ax.plot([-0.9, 0.9], [-2.6]*2, c=K, lw=3)
    for (x, y), v in zip(pos, vals):
        ax.add_patch(Circle((x, y), 0.46, fc=col, ec="none", alpha=0.9)); ax.text(x, y, f"{v:.0f}", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3.9); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(ttl, fontsize=16, color=col, fontweight="bold", pad=2)
    ax.text(0, 3.25, f"mean {big}", ha="center", fontsize=13, color=K)
fig.text(0.5, 0.03, "nm, nine-point map, flat at bottom. Same order before and after.", ha="center", fontsize=11, color=G)
fig.subplots_adjust(left=0.01, right=0.99, top=0.92, bottom=0.08, wspace=0.02); fig.savefig(os.path.join(HERE, "G1_result.png")); plt.close(fig)

# G2: conditions vs session 1
al = pd.read_csv(os.path.join(S1T, "aligned_1s.csv")); a1 = al[(al.t_since_icp_on_s >= -20) & (al.t_since_icp_on_s <= 140)]
fig, (a, b) = plt.subplots(2, 1, figsize=(8.6, 4.9), dpi=200, sharex=True)
p2 = [(t, x*1e3) for t, x in P[1] if -20 <= t <= 140]; g4 = [(t, x) for t, x in Gs[3] if -20 <= t <= 140]
a.plot(a1.t_since_icp_on_s, a1.pres2_torr*1e3, c=G, lw=1.6, label="Session 1"); a.plot(*zip(*p2), c=R, lw=2.2, label="Session 2")
a.set_ylabel("Pressure (mTorr)"); a.set_ylim(0, 11); a.legend(frameon=False, loc="lower right", ncol=2, fontsize=13)
b.plot(a1.t_since_icp_on_s, a1.mfc04_cf4_sccm, c=G, lw=1.6); b.plot(*zip(*g4), c=R, lw=2.2); b.set_ylabel("CF4 flow (sccm)"); b.set_ylim(0, 34)
for ax in (a, b): ax.axvspan(0, 120, color=R, alpha=0.08, lw=0)
b.set_xlabel("seconds after ICP on (shaded = Session 2 plasma, 120 s)"); b.set_xlim(-20, 140)
fig.subplots_adjust(left=0.11, right=0.98, top=0.98, bottom=0.14, hspace=0.1); fig.savefig(os.path.join(HERE, "G2_conditions.png")); plt.close(fig)

# G3: OES ratios
fig, ax = plt.subplots(figsize=(9.2, 4.3), dpi=200); i30 = int(np.argmin(abs(T-30)))
for k, c, l in (("F703.4", R, "F / Ar  (703.4 / 750.6)"), ("CH387.2", B, "CH 387.2 / Ar"), ("SiF439.4", G, "SiF 439.4 / Ar"), ("CO451.0", K, "CO 451.0 / Ar")):
    r = sm(V[:, K_[k]]/np.where(V[:, 0] > 500, V[:, 0], np.nan)); r = r/r[i30]; m = (T >= 20) & (T <= 118)
    ax.plot(T[m], r[m], c=c, lw=2.4); ax.text(121, r[m][np.isfinite(r[m])][-1], l, color=c, va="center", fontsize=13, fontweight="bold")
ax.axhline(1, c=L, lw=1, zorder=0); ax.set_xlim(20, 121); ax.set_ylim(0.6, 1.4)
ax.set_xlabel("seconds after ICP on"); ax.set_ylabel("ratio, normalised to +30 s")
ax.annotate("Session 1 event was a step of -20 % (F) and +60 % (CH).\nHere: slow drift only, no step.", xy=(24, 1.36), va="top", fontsize=13, color=K)
fig.subplots_adjust(right=0.74, left=0.1, bottom=0.15, top=0.97); fig.savefig(os.path.join(HERE, "G3_oes.png")); plt.close(fig)

# G4: S1 consistency
rate = 45.6/60; fig, ax = plt.subplots(figsize=(9.2, 3.5), dpi=200)
ax.axvspan(188, 226, color=R, alpha=0.15, lw=0); ax.text(207, 1.55, "Session 1 event\n188-226 s", ha="center", color=R, fontsize=13, fontweight="bold")
ax.barh([0, 1], [196, 221], height=0.5, color=[B, L], edgecolor="none")
ax.plot([196], [0], marker="v", ms=0); ax.text(199, 0, "predicted clear 196 s\n(148.6 nm / 45.6 nm/min)", va="center", fontsize=13, color="white" if False else K)
ax.barh([1], [120], height=0.5, color=G); ax.text(123, 1, "Session 2 run stopped at 120 s,\nclear would be at 221 s", va="center", fontsize=13)
ax.set_yticks([0, 1]); ax.set_yticklabels(["Session 1 wafer\n148.6 nm", "Session 2 wafer\n168 nm"]); ax.set_xlim(0, 330); ax.set_ylim(-0.5, 2.0)
ax.set_xlabel("seconds after ICP on"); fig.subplots_adjust(left=0.2, right=0.98, top=0.98, bottom=0.2); fig.savefig(os.path.join(HERE, "G4_consistency.png")); plt.close(fig)

# G5: next-run prediction
tc = [af/(r/120) for af, r in zip(after, rem)]; fig, ax = plt.subplots(figsize=(9.2, 3.6), dpi=200)
ax.axvspan(91, 119, color=R, alpha=0.18, lw=0); ax.axvspan(188, 226, color=G, alpha=0.18, lw=0)
for t in tc: ax.plot([t], [0.5], "o", c=R, ms=10)
ax.text(105, 0.95, "clear: ~101 s\n(91-119 s)", ha="center", color=R, fontsize=14, fontweight="bold")
ax.text(207, 0.95, "if the event is here\n= time effect, not the clear", ha="center", color=G, fontsize=13, fontweight="bold")
ax.set_xlim(0, 260); ax.set_ylim(0, 1.4); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xlabel("seconds after ICP on, in a second run on the same wafer")
ax.text(105, 0.18, "9 map points", ha="center", color=K, fontsize=11)
fig.subplots_adjust(left=0.04, right=0.98, top=0.98, bottom=0.2); fig.savefig(os.path.join(HERE, "G5_next.png")); plt.close(fig)
print("figs ok")
