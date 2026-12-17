"""b04: normalised signals and ratios (task 2).

For each ratio, in the post-event window (240 s .. RF off) quantify
  - slow drift (linear fit, % change over the window) vs the numerator alone,
  - mid-band variance (cubic-detrended, 10 s smoothed: steps / PID wiggles),
  - fast-band variance (scan-to-scan noise; a ratio always adds noise),
  - correlation of the mid-band residual with pressure and CF4-flow residuals,
  - size of the 3.4 min event relative to the mid-band wiggle ("contrast").
Also: two-component unmixing checks (703.4 window = F + Ar 706.9 wing?,
420.0 window = Ar + nitrogen band?) and the PID flow / pressure record.
"""
import numpy as np
import pandas as pd
from b00_common import *

RATIOS = [
    # name, numerator, denominator, class
    ("F685/Ar750", "F685", "Ar750", "chemistry, classic F/Ar (65 nm apart)"),
    ("F703/Ar750", "F703", "Ar750", "chemistry, classic F/Ar (47 nm apart)"),
    ("F703/Ar707", "F703", "Ar707", "chemistry, wavelength-matched (optics cancel)"),
    ("F685/Ar707", "F685", "Ar707", "chemistry, near wavelength-matched"),
    ("X439/Ar750", "X439", "Ar750", "SiF candidate / Ar"),
    ("X439/Ar420", "X439", "Ar420", "SiF candidate / Ar, wavelength-matched"),
    ("X298/Ar750", "X298", "Ar750", "CO candidate / Ar"),
    ("CN387/Ar750", "CN387", "Ar750", "CN / Ar"),
    ("CN387/N337", "CN387", "N337", "CN / N2 (nitrogen-normalised, 50 nm apart)"),
    ("N337/Ar750", "N337", "Ar750", "chamber state: nitrogen / Ar"),
    ("H656/Ar750", "H656", "Ar750", "chamber state: H / Ar"),
    ("Ar420/Ar750", "Ar420", "Ar750", "optics: blue / red, same species"),
    ("Ar707/Ar750", "Ar707", "Ar750", "control: same species, similar colour"),
    ("F685/F703", "F685", "F703", "control: same species, similar colour"),
]


def main():
    X = load_trend()
    D = load_datalog()
    tl = timeline(X, D)
    t_on = tl["t_on"]
    ts = secs(X.index, t_on)
    T_END = tl["icp_seconds"]
    out = []
    P = out.append

    # process variables on the 0.5 s grid
    Dw = D.loc[(D.index >= t_on - pd.Timedelta(seconds=5)) & (D.index <= t_on + pd.Timedelta(seconds=T_END + 5))]
    tp = secs(Dw.index, t_on)
    pres = np.interp(ts, tp, Dw["P2_Torr"].values * 1e3)
    cf4 = np.interp(ts, tp, Dw["MFC4_sccm"].values)
    ar = np.interp(ts, tp, Dw["MFC1_sccm"].values)

    ml = (ts >= 240) & (ts <= T_END - 5)
    tL = ts[ml]
    tc = tL - tL.mean()


    def bands(v):
        """v = log series in the late window -> (linear % change, mid-band sd %, fast sd %, mid residual)."""
        p1 = np.polyfit(tc, v, 1)
        lin_change = 100 * (np.exp(p1[0] * (tc[-1] - tc[0])) - 1)
        r = v - np.polyval(np.polyfit(tc, v, 3), tc)
        mid = pd.Series(r).rolling(21, center=True, min_periods=5).mean().values
        fast = r - mid
        return lin_change, 100 * mid.std(), 100 * fast.std(), mid


    def resid_mid(v):
        r = v - np.polyval(np.polyfit(tc, v, 3), tc)
        return pd.Series(r).rolling(21, center=True, min_periods=5).mean().values


    p_mid, f_mid = resid_mid(np.log(pres[ml])), resid_mid(np.log(cf4[ml]))


    def event_change(y):
        a = y[(ts >= 150) & (ts <= 180)].mean()
        b = y[(ts >= 228) & (ts <= 258)].mean()
        return 100 * (b / a - 1)


    rows = []
    single = {}
    for k in USED:
        v = np.log(X[k].values[ml])
        lc, ms, fs, mid = bands(v)
        single[k] = (lc, ms, fs)
        rows.append({"signal": k, "class": "single channel " + LABEL[k], "late_linear_change_pct": lc, "mid_sd_pct": ms,
                     "fast_sd_pct": fs, "r_mid_vs_pressure": np.corrcoef(mid, p_mid)[0, 1],
                     "r_mid_vs_CF4flow": np.corrcoef(mid, f_mid)[0, 1],
                     "event_change_pct": event_change(X[k].values),
                     "event_contrast_vs_mid_sd": abs(event_change(X[k].values)) / ms})
    for name, a, b, cls in RATIOS:
        with np.errstate(divide="ignore", invalid="ignore"):
            q = X[a].values / X[b].values        # only plasma-on samples are used below
        v = np.log(q[ml])
        lc, ms, fs, mid = bands(v)
        rows.append({"signal": name, "class": cls, "late_linear_change_pct": lc, "mid_sd_pct": ms, "fast_sd_pct": fs,
                     "r_mid_vs_pressure": np.corrcoef(mid, p_mid)[0, 1], "r_mid_vs_CF4flow": np.corrcoef(mid, f_mid)[0, 1],
                     "event_change_pct": event_change(q), "event_contrast_vs_mid_sd": abs(event_change(q)) / ms,
                     "drift_vs_numerator": abs(lc) / max(abs(single[a][0]), 1e-9),
                     "mid_var_vs_numerator": (ms / single[a][1]) ** 2,
                     "fast_var_vs_numerator": (fs / single[a][2]) ** 2})
    R = pd.DataFrame(rows)
    R.to_csv(TAB / "ratio_metrics.csv", index=False, float_format="%.4g")
    pd.set_option("display.width", 260, "display.max_columns", 30)
    P("=== ratio metrics, late window 240 s .. RF off (log scale; % values) ===")
    P(R.round(3).to_string())

    # ---- process drift in the same window
    P("\n=== process record (PID flows / pressure) ===")
    for lab, a_, b_ in (("ICP on +30..60 s", 30, 60), ("event 188..226 s", EV_ON, EV_END), ("240..270 s", 240, 270), ("last 30 s", T_END - 35, T_END - 5)):
        m = (ts >= a_) & (ts <= b_)
        P(f"{lab:18s} P = {pres[m].mean():.2f} mTorr (sd {pres[m].std():.2f}); CF4 = {cf4[m].mean():.2f} sccm; MFC01 = {ar[m].mean():.2f} sccm; "
          f"CF4/MFC01 = {(cf4[m]/ar[m]).mean():.3f}; total = {(cf4[m]+ar[m]).mean():.2f}")
    m = (ts >= 30) & (ts <= T_END - 5)
    P(f"pressure never reached the 10 mTorr set point during ICP: max {pres[m].max():.2f}, mean {pres[m].mean():.2f}, min {pres[m].min():.2f} mTorr; "
      f"PID raised CF4 {cf4[m][0]:.1f} -> {cf4[m][-1]:.1f} sccm (+{100*(cf4[m][-1]/cf4[m][0]-1):.0f} %) and MFC01 {ar[m][0]:.2f} -> {ar[m][-1]:.2f} sccm "
      f"(+{100*(ar[m][-1]/ar[m][0]-1):.0f} %), flow ratio changed only {100*((cf4[m][-1]/ar[m][-1])/(cf4[m][0]/ar[m][0])-1):+.1f} %")

    # ---- unmixing checks ---------------------------------------------------------
    def nnls_fit(y, cols, mask):
        A = np.vstack([X[c].values[mask] for c in cols]).T
        co, *_ = np.linalg.lstsq(A, y[mask], rcond=None)
        res = y[mask] - A @ co
        return co, 100 * res.std() / y[mask].mean()


    P("\n=== unmixing checks (least squares, no intercept) ===")
    for win, (a_, b_) in {"pre-event 40..180 s": (40, 180), "late 240 s..end": (240, T_END - 5), "whole 40 s..end": (40, T_END - 5)}.items():
        m = (ts >= a_) & (ts <= b_)
        co, rs = nnls_fit(X["F703"].values, ["F685", "Ar707"], m)
        P(f"F703 = {co[0]:+.3f}*F685 {co[1]:+.3f}*Ar707  [{win}]  residual sd {rs:.2f} % ; implied Ar-wing share of the 703.4 window "
          f"= {100*co[1]*X['Ar707'].values[m].mean()/X['F703'].values[m].mean():.0f} %")
    for win, (a_, b_) in {"pre-event 40..180 s": (40, 180), "late 240 s..end": (240, T_END - 5), "whole 40 s..end": (40, T_END - 5)}.items():
        m = (ts >= a_) & (ts <= b_)
        co, rs = nnls_fit(X["Ar420"].values, ["Ar750", "N337"], m)
        P(f"Ar420 = {co[0]:+.3f}*Ar750 {co[1]:+.3f}*N337  [{win}]  residual sd {rs:.2f} % ; implied nitrogen-band share of the 420.0 window "
          f"= {100*co[1]*X['N337'].values[m].mean()/X['Ar420'].values[m].mean():.0f} %")
    P("  (coefficients that change sign or size between windows mean the two-component picture is NOT adequate;"
      " thin-film optics and unlisted bands also move these channels. Line shares cannot be settled without full spectra.)")

    # archive cross-check: 420/750 with little nitrogen (2026-09-14) was ~0.92; with heavy nitrogen (Lab 3) 1.7-2.7
    m1 = (ts >= 240) & (ts <= 270)
    m2 = (ts >= T_END - 35) & (ts <= T_END - 5)
    P(f"420/750 today: {X['Ar420'].values[m1].mean()/X['Ar750'].values[m1].mean():.3f} at 4 min -> "
      f"{X['Ar420'].values[m2].mean()/X['Ar750'].values[m2].mean():.3f} at the end; N337/Ar750 "
      f"{X['N337'].values[m1].mean()/X['Ar750'].values[m1].mean():.3f} -> {X['N337'].values[m2].mean()/X['Ar750'].values[m2].mean():.3f} "
      "(archive: 0.92 with N337/Ar750 = 0.14 on 2026-09-14; 2.7 -> 1.7 with N337/Ar750 = 5.2 -> 0.9 in Lab 3)")

    (TAB / "b04_log.txt").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
