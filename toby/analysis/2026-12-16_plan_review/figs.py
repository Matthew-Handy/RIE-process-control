"""Three print figures for the Session 3 plan review (white background, 200 dpi)."""
import io, contextlib, numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
with contextlib.redirect_stdout(io.StringIO()):
    from predict import *
BLUE, ORANGE, GREY, INK, SUB = '#257de0', '#f47230', '#8a8a8a', '#191919', '#555555'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#999999', 'axes.labelcolor': INK, 'text.color': INK,
                     'xtick.color': SUB, 'ytick.color': SUB, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.facecolor': 'white',
                     'axes.grid': True, 'grid.color': '#e6e6e6', 'grid.linewidth': 0.6})
m = pd.read_csv(MAP)

# ---------- Fig 1: per-site clear time vs windows and run lengths ----------
fig, ax = plt.subplots(figsize=(7.4, 4.3))
order = np.argsort(local); y = np.arange(9)
for a, b, lab, col in [(189, 232, 'S1 event\nICP clock\n189-232 s', '#dddddd'), (234, 277, 'S1 event\ngas-on clock\n234-277 s', '#eeeeee')]:
    ax.axvspan(a, b, color=col, zorder=0); ax.text((a+b)/2, 10.75, lab, ha='center', va='bottom', fontsize=7.5, color=SUB, clip_on=False)
for i, k in enumerate(order):
    ax.plot([local[k]/1.2, local[k]/0.8], [i, i], color=BLUE, lw=2, alpha=.35, solid_capstyle='round', zorder=2)
    ax.plot([local[k]/1.0], [i], 'o', color=BLUE, ms=7, mec='white', mew=1.2, zorder=3)
    ax.plot([pooled[k]], [i], 'D', color=ORANGE, ms=5, mec='white', mew=1, zorder=3)
ax.set_yticks(y); ax.set_yticklabels([f"#{m.order[k]} {m.position[k]}  ({m.after_nm[k]:.0f} nm left)" for k in order])
for t, lab in [(240, '4:00'), (270, '4:30 (plan)'), (300, '5:00 (recommended)')]:
    ax.axvline(t, color=INK, lw=1.2 if t != 300 else 2, ls='--' if t != 300 else '-', zorder=1)
    ax.text(t-2, -0.9, lab, rotation=90, va='bottom', ha='right', fontsize=7.5)
ax.plot([], [], 'o', color=BLUE, ms=7, label='clear time, each site at its own Dec 9 rate')
ax.plot([], [], '-', color=BLUE, lw=2, alpha=.35, label='same, if the whole wafer etches 20 % faster or slower')
ax.plot([], [], 'D', color=ORANGE, ms=5, label='clear time at the wafer-mean rate (45.2 nm/min)')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.16), ncol=1, frameon=False, fontsize=8)
ax.set_xlim(50, 320); ax.set_ylim(-1, 10.6); ax.set_xlabel('seconds after ICP on (Session 3 clock)')
ax.set_title('W2 predicted oxide clear time per site, against the Session 1 event windows', fontsize=10, loc='left', pad=42)
fig.savefig(OUT/'fig1_W2_clear_times_vs_windows.png', dpi=200, bbox_inches='tight', facecolor='white'); plt.close(fig)

# ---------- Fig 2: what to watch ----------
onset = 85.0
fig, axs = plt.subplots(3, 1, figsize=(7.4, 8.2), sharex=True)
for ax, c, nm in zip(axs, ['703.4', '685.3', '387.2'], ['"F 1 emission" 703.4 nm', '"F-2" 685.3 nm', '"CH-related" 387.2 nm']):
    ax.axvspan(0, 60, color='#f3f3f3', zorder=0); ax.axvspan(85, 135, color='#fde3d3', zorder=0); ax.axvspan(189, 232, color='#dddddd', zorder=0); ax.axvspan(234, 277, color='#eeeeee', zorder=0)
    s1 = win(o1[c], 2, 300); ax.plot(s1.index, s1.values, color=GREY, lw=1.2, ls=':', label='Session 1 actual (148.6 nm wafer, its own clock)')
    a = win(s2[c], 2, 121); ax.plot(a.index, a.values, color=BLUE, lw=2, label='Session 2 actual (W2, thick oxide, no clear)')
    base = extend(s2[c], mode='flat'); pr = inject(base, c, onset); pr = pr[pr.index >= 60]
    ax.plot(pr.index, pr.values, color=ORANGE, lw=2, ls='--', label='Session 3 expected IF the S1 event was the clear (S1 step moved to 85-125 s; level after 120 s assumed flat)')
    lv0, lv1 = base[base.index > 121].iloc[0], base[base.index > 121].iloc[0]*(1+amp[c])
    ax.annotate(f'{lv0:,.0f} -> {lv1:,.0f} counts\n({100*amp[c]:+.0f} % in ~40 s)', xy=(128, lv1), xytext=(140, lv1 + (0.10 if amp[c] < 0 else -0.22)*abs(lv1-lv0)*3), fontsize=8, color=INK,
                arrowprops=dict(arrowstyle='-', color=SUB, lw=.8))
    ax.set_ylabel(f'{nm}\ncounts'); ax.set_xlim(0, 300)
    lo = min(pr.min(), a[a.index > 20].min(), s1.min()); hi = max(pr.max(), a[a.index > 8].max(), s1.max()); ax.set_ylim(lo-0.08*(hi-lo), hi+0.16*(hi-lo))
yl = axs[0].get_ylim()[1]
for x, lab in [(30, 'start-up\n(ignore)'), (110, 'predicted clear\n85-135 s'), (210.5, 'S1 event\nICP clock'), (255.5, 'S1 event\ngas clock')]:
    axs[0].text(x, yl, lab, ha='center', va='bottom', fontsize=7.5, color=SUB)
axs[-1].set_xlabel('seconds after ICP on'); axs[-1].legend(loc='upper center', bbox_to_anchor=(0.5, -0.2), ncol=1, frameon=False, fontsize=8)
fig.suptitle('Channels to watch in Session 3: fluorine windows fall, 387.2 nm turns upward', fontsize=10, x=0.02, ha='left', y=0.955)
fig.savefig(OUT/'fig2_what_to_watch.png', dpi=200, bbox_inches='tight', facecolor='white'); plt.close(fig)

# ---------- Fig 3: why a fixed cutoff / rule A struggle ----------
fig, ax = plt.subplots(figsize=(7.4, 3.9))
x1 = win(o1['703.4']/o1['706.9'], 2, 300); x2 = win(s2['703.4']/s2['706.9'], 2, 121)
ax.plot(x1.index, x1.values, color=GREY, lw=1.5, ls=':', label='Session 1')
ax.plot(x2.index, x2.values, color=BLUE, lw=2, label='Session 2')
c1 = 0.9*win(x1, 30, 60).median(); c2 = 0.9*win(x2, 30, 60).median()
ax.axhline(c1, color=GREY, lw=1, ls='--'); ax.text(298, c1+0.004, f'S1 cutoff {c1:.3f}: S2 is already below it when the rule arms\n(the "66.5 s call" = arm 60.5 s + 6 s hold, not an event)', ha='right', va='bottom', fontsize=7.5)
ax.axhline(c2, color=BLUE, lw=1, ls='--'); ax.text(298, c2-0.004, f'S2 rule-A cutoff {c2:.3f}: needs a 16.5 % fall from the 100-120 s level', ha='right', va='top', fontsize=7.5)
ax.axvline(60, color=INK, lw=.8); ax.text(61, 0.835, 'armed at 60 s', fontsize=7.5, va='top')
ax.set_xlim(0, 300); ax.set_ylim(0.54, 0.84); ax.set_xlabel('seconds after ICP on'); ax.set_ylabel('703.4 / 706.9 count ratio')
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.18), ncol=2, frameon=False, fontsize=8)
ax.set_title('The F/Ar ratio sits at a different level each day and drifts upward in Session 2', fontsize=10, loc='left')
fig.savefig(OUT/'fig3_ratio_level_and_cutoffs.png', dpi=200, bbox_inches='tight', facecolor='white'); plt.close(fig)
print('ok')
