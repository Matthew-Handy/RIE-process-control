"""Shared loaders, channel map, timeline and thin-film optics for the Session 1
(2026-12-02) OES endpoint-signal analysis (agent B).

Raw files are read-only inputs. Nothing here writes into the raw folder.
Run any b0x script from anywhere:  python b0x_....py
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(r"C:/Users/lingtg/Desktop/NE490 RIE")
RAW = ROOT / "Session 1 12-2-26"
OUT = ROOT / "2026_Winter_Directed_Study/analysis/2026-12-02_session1"
TAB = OUT / "tables_B"
FIG = OUT / "figures_B"
for _p in (TAB, FIG):
    _p.mkdir(parents=True, exist_ok=True)

F_TREND = RAW / "S1_OES-trend.txt"            # 0.5 s per point (primary OES record)
F_OESLOG = RAW / "OES_2026-12-02_S1_RUN1.csv"  # 1.5 s per row (every 3rd scan)
F_DATALOG = RAW / "DATALOG_2026-12-02.csv"     # 1 s per row, process + sample-held OES
DAY = "2026-12-02"

# Stale channel NAME -> (short key, real wavelength nm, working label).
# Labels are ASSIGNMENTS BY POSITION, not confirmed identities.
CHMAP = {
    "Ar 1 reference": ("Ar750", 750.6, "Ar I 750.4 (reference)"),
    "Ar":             ("Ar707", 706.9, "Ar I 706.7"),
    "Ar/Siox":        ("Ar420", 420.0, "Ar I 420.1 (blue)"),
    "F 1 emission":   ("F703", 703.4, "F I 703.7 (on Ar 706.7 wing)"),
    "F-2":            ("F685", 685.3, "F I 685.6"),
    "H-alpha":        ("H656", 656.5, "H-alpha 656.3 (or band/continuum)"),
    "SiF candidate":  ("X439", 439.4, "SiF 440 / Ar II / N2 band (undecided)"),
    "CH-related":     ("CN387", 387.2, "CN 388 band (N + C) candidate"),
    "OH-related":     ("N337", 336.9, "N2 337.1 band candidate"),
    "CO-related1":    ("X298", 297.7, "CO 297.7 or N2 297.7 band (undecided)"),
    "H-beta":         ("unused_a", 179.8, "unused (179.8 nm, no light)"),
    "CO-related2":    ("unused_b", 179.8, "unused (179.8 nm, no light)"),
}
USED = ["Ar750", "Ar707", "Ar420", "F703", "F685", "H656", "X439", "CN387", "N337", "X298"]
WL = {v[0]: v[1] for v in CHMAP.values()}
LABEL = {v[0]: v[2] for v in CHMAP.values()}
SAT = 65535.0

# Multi-channel event window, s after ICP on: onset of the F-window drop .. end of the F / 387 nm ramps
# (median ramp-fit values from b06_transitions.py, tables_B/event_ramp_fits.csv). One definition for all scripts.
EV_ON, EV_END = 188.0, 226.0

# F20 pre-etch thickness (nm): centre, right, left, top, bottom (student record)
F20_PRE = dict(center=147.0, right=152.0, left=145.0, top=152.0, bottom=147.0)
D0_MEAN = float(np.mean(list(F20_PRE.values())))  # 148.6


def load_trend():
    """Trend View export: 0.5 s points, 12 channels. Returns DataFrame indexed by
    PC-clock datetime with short keys as columns."""
    tr = pd.read_csv(F_TREND, sep="\t")
    t = pd.to_datetime(DAY + " " + tr.iloc[:, 0])
    names = [c.replace("Intensity (Counts) - ", "") for c in tr.columns[1::2] if "Intensity" in c]
    X = pd.DataFrame(tr[[c for c in tr.columns if c.startswith("Intensity")]].values.astype(float),
                     index=t, columns=[CHMAP[n][0] for n in names])
    X.index.name = "time"
    return X


def load_oeslog():
    o = pd.read_csv(F_OESLOG)
    days = o.iloc[:, 0].values
    t = pd.to_datetime(DAY) + pd.to_timedelta((days - np.floor(days[0])) * 86400.0, unit="s")
    names = [c.split(" [")[0] for c in o.columns[1:]]
    X = pd.DataFrame(o.iloc[:, 1:].values.astype(float), index=t, columns=[CHMAP[n][0] for n in names])
    X.index.name = "time"
    return X


def load_datalog():
    d = pd.read_csv(F_DATALOG, skiprows=2, encoding="latin-1")
    d["Timestamp"] = pd.to_datetime(d["Timestamp"])
    d = d.set_index("Timestamp")
    ren = {}
    for c in d.columns:
        if c.startswith("OES Channel "):
            n = c.replace("OES Channel ", "").replace(" [Counts]", "")
            ren[c] = "oes_" + CHMAP[n][0]
    ren.update({
        "PRES1 Pressure [Torr]": "P1_Torr", "PRES2 Pressure [Torr]": "P2_Torr",
        "Water Flow [L/min]": "water_Lmin",
        "MFC01 flow measurement [sccm]": "MFC1_sccm", "MFC02 flow measurement [sccm]": "MFC2_sccm",
        "MFC03 flow measurement [sccm]": "MFC3_sccm", "MFC04 flow measurement [sccm]": "MFC4_sccm",
        "RF1 output enable flag": "RF1_en", "RF1 power setpoint in Watts [W]": "RF1_set",
        "RF1 forward power in Watts [W]": "RF1_fwd", "RF1 reflected power in Watts [W]": "RF1_refl",
        "RF2 output enable flag": "RF2_en", "RF2 power setpoint in Watts [W]": "RF2_set",
        "RF2 forward power in Watts [W]": "RF2_fwd", "RF2 reflected power in Watts [W]": "RF2_refl",
        "MATCH1 load capacitor position in % [%]": "M1_load", "MATCH1 tune capacitor position in % [%]": "M1_tune",
        "MATCH2 load capacitor position in % [%]": "M2_load", "MATCH2 tune capacitor position in % [%]": "M2_tune",
        "Throttle Valve Reported Position": "throttle_pos", "Throttle Valve Current Velocity": "throttle_vel",
        "Pump Contactor": "pump",
    })
    for c in d.columns:
        if "Water Temperature" in c:
            ren[c] = "water_C"
        if "Valve (T=Open" in c:
            ren[c] = c.split(" ")[0]
    return d.rename(columns=ren)


def timeline(X=None, d=None):
    """Plasma on/off times derived independently from (a) the OES 750.6 nm trace
    and (b) the DATALOG RF enable flags. Returns dict of pandas Timestamps."""
    if X is None:
        X = load_trend()
    if d is None:
        d = load_datalog()
    w = d[DAY + " 11:20:00": DAY + " 11:55:00"]
    tl = {}
    rf2 = w.index[w["RF2_fwd"] > 1]
    rf1 = w.index[w["RF1_fwd"] > 1]
    tl["bias_on_datalog"] = rf2[0]
    tl["icp_on_datalog"] = rf1[0]
    tl["rf_off_datalog"] = rf1[-1]          # last row with forward power
    a = X["Ar750"]
    hi = a.index[a > 5000]
    tl["icp_on_oes"] = hi[0]                # first 0.5 s point above 5000 counts
    tl["rf_off_oes"] = hi[-1]               # last bright point
    # working definitions (OES clock = PC clock; same PC as PLASMICON)
    tl["t_on"] = tl["icp_on_oes"]
    tl["t_off"] = tl["rf_off_oes"] + pd.Timedelta(seconds=0.25)
    tl["icp_seconds"] = (tl["t_off"] - tl["t_on"]).total_seconds()
    return tl


def secs(index, t_on):
    return (index - t_on).total_seconds().values


# ----------------------------------------------------------------------------
# Thin-film optics (normal incidence unless theta given). Optical constants are
# TABULATED VALUES TYPED FROM MEMORY of standard sources (Si: Green 2008 /
# Aspnes & Studna 1983; SiO2: Malitson 1965 Sellmeier). Good to a few percent;
# adequate for fringe positions (which depend mainly on n_SiO2), not for
# absolute reflectance to better than about +-0.02.
# ----------------------------------------------------------------------------
_SI_TAB = np.array([
    # wl nm,  n,     k
    [290, 4.95, 4.40], [300, 5.00, 4.20], [310, 5.02, 3.60], [320, 5.05, 3.30],
    [330, 5.13, 3.10], [340, 5.25, 3.00], [350, 5.48, 2.95], [360, 6.00, 2.95],
    [370, 6.85, 2.05], [380, 6.55, 0.89], [390, 5.98, 0.47], [400, 5.59, 0.30],
    [420, 5.09, 0.16], [440, 4.79, 0.11], [460, 4.58, 0.08], [500, 4.29, 0.045],
    [550, 4.08, 0.028], [600, 3.94, 0.020], [650, 3.84, 0.015], [700, 3.77, 0.011],
    [750, 3.72, 0.008], [800, 3.68, 0.006], [850, 3.65, 0.004],
])


def n_si(wl_nm):
    wl = np.atleast_1d(wl_nm).astype(float)
    n = np.interp(wl, _SI_TAB[:, 0], _SI_TAB[:, 1])
    k = np.interp(wl, _SI_TAB[:, 0], _SI_TAB[:, 2])
    return n - 1j * k


def n_sio2(wl_nm):
    """Malitson fused-silica Sellmeier (thermal oxide is ~0.2-0.5 % higher)."""
    x = (np.atleast_1d(wl_nm).astype(float) / 1000.0) ** 2
    n2 = 1 + 0.6961663 * x / (x - 0.0684043 ** 2) + 0.4079426 * x / (x - 0.1162414 ** 2) \
        + 0.8974794 * x / (x - 9.896161 ** 2)
    return np.sqrt(n2)


def refl(wl_nm, d_nm, theta_deg=0.0, pol="u"):
    """Reflectance of vacuum / SiO2(d) / Si at wavelength wl and incidence angle
    theta (in vacuum). pol: 's', 'p' or 'u' (unpolarised mean)."""
    d = np.asarray(d_nm, dtype=float)
    n0 = 1.0
    n1 = complex(n_sio2(wl_nm)[0])
    n2 = complex(n_si(wl_nm)[0])
    s0 = np.sin(np.deg2rad(theta_deg))
    c0 = np.sqrt(1 - s0 ** 2)
    c1 = np.sqrt(1 - (n0 * s0 / n1) ** 2)
    c2 = np.sqrt(1 - (n0 * s0 / n2) ** 2)
    beta = 2 * np.pi * n1 * c1 * d / wl_nm

    def R(p):
        if p == "s":
            r01 = (n0 * c0 - n1 * c1) / (n0 * c0 + n1 * c1)
            r12 = (n1 * c1 - n2 * c2) / (n1 * c1 + n2 * c2)
        else:
            r01 = (n1 * c0 - n0 * c1) / (n1 * c0 + n0 * c1)
            r12 = (n2 * c1 - n1 * c2) / (n2 * c1 + n1 * c2)
        ph = np.exp(-2j * beta)
        r = (r01 + r12 * ph) / (1 + r01 * r12 * ph)
        return np.abs(r) ** 2

    if pol in ("s", "p"):
        return R(pol)
    return 0.5 * (R("s") + R("p"))


def fringe_period(wl_nm, theta_deg=0.0):
    """Oxide thickness removed per full fringe: lambda / (2 n cos(theta_film))."""
    n1 = float(n_sio2(wl_nm)[0])
    s0 = np.sin(np.deg2rad(theta_deg))
    c1 = np.sqrt(1 - (s0 / n1) ** 2)
    return wl_nm / (2 * n1 * c1)


def r_extrema(wl_nm, dmax=200.0, theta_deg=0.0):
    """Thicknesses (nm) in (0, dmax] where R(d) has a local min / max.
    Returns list of (d, 'min'|'max', R)."""
    d = np.arange(0.0, dmax + 0.05, 0.05)
    R = refl(wl_nm, d, theta_deg)
    out = []
    for i in range(1, len(d) - 1):
        if R[i] < R[i - 1] and R[i] <= R[i + 1]:
            out.append((float(d[i]), "min", float(R[i])))
        elif R[i] > R[i - 1] and R[i] >= R[i + 1]:
            out.append((float(d[i]), "max", float(R[i])))
    return out


# ----------------------------------------------------------------------------
# small statistics helpers
# ----------------------------------------------------------------------------
def acf(x, nlag):
    x = np.asarray(x, float) - np.mean(x)
    v = np.dot(x, x)
    return np.array([1.0] + [np.dot(x[:-k], x[k:]) / v for k in range(1, nlag + 1)])


def n_eff(x, maxlag=None):
    """Effective sample size from the initial-positive-sequence sum of the ACF."""
    n = len(x)
    if maxlag is None:
        maxlag = min(n // 4, 600)
    r = acf(x, maxlag)
    s = 0.0
    for k in range(1, maxlag + 1):
        if r[k] <= 0:
            break
        s += r[k]
    tau = 1 + 2 * s
    return n / tau, tau


def boxcar(y, n):
    """Centered moving average with edge shrink (odd n)."""
    return pd.Series(y).rolling(n, center=True, min_periods=max(1, n // 3)).mean().values
