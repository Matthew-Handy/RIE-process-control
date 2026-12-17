"""C_00_common.py - independent loaders for the Session 1 red-team audit (agent C).

Reads ONLY the three raw files (read-only). Does not use tables/ or tables_B/.
Run scripts with:  python -P scripts_C/C_xx.py "<raw folder>" "<analysis folder>"
The DATALOG user header line (line 2) is skipped and never echoed.
"""
import sys, os, hashlib
import numpy as np
import pandas as pd

RAW_DEFAULT = r"C:/Users/lingtg/Desktop/NE490 RIE/Session 1 12-2-26"
OUT_DEFAULT = r"C:/Users/lingtg/Desktop/NE490 RIE/2026_Winter_Directed_Study/analysis/2026-12-02_session1"

# stale label -> real wavelength (nm), from the OES CSV header itself
STALE2WL = {
    "Ar 1 reference": 750.6, "F-2": 685.3, "OH-related": 336.9, "F 1 emission": 703.4,
    "H-alpha": 656.5, "H-beta": 179.8, "CO-related1": 297.7, "SiF candidate": 439.4,
    "CO-related2": 179.81, "CH-related": 387.2, "Ar": 706.9, "Ar/Siox": 420.0,
}
USED = [297.7, 336.9, 387.2, 420.0, 439.4, 656.5, 685.3, 703.4, 706.9, 750.6]
DAY = pd.Timestamp("2026-12-02")


def paths(argv=None):
    argv = sys.argv if argv is None else argv
    raw = argv[1] if len(argv) > 1 else RAW_DEFAULT
    out = argv[2] if len(argv) > 2 else OUT_DEFAULT
    for sub in ("tables_C", "figures_C"):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
    return raw, out


def sha12(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:12]


def col(wl):
    return f"w{wl:.1f}".replace(".", "p")


def load_trend(raw):
    """OES Trend export, 0.5 s. Returns DataFrame with time (Timestamp) + wXXXpX columns."""
    p = os.path.join(raw, "S1_OES-trend.txt")
    df = pd.read_csv(p, sep="\t")
    df = df.loc[:, [c for c in df.columns if not c.startswith("Unnamed")]]
    tcols = [c for c in df.columns if c.startswith("Time - ")]
    t0 = df[tcols[0]]
    for c in tcols[1:]:
        assert (df[c] == t0).all(), "trend time columns differ"
    out = pd.DataFrame({"time": pd.to_datetime("2026-12-02 " + t0)})
    for c in df.columns:
        if c.startswith("Intensity (Counts) - "):
            name = c.replace("Intensity (Counts) - ", "")
            wl = STALE2WL[name]
            out[col(wl) if wl != 179.81 else "w179p8b"] = df[c].astype(float)
    return out


def load_oescsv(raw):
    p = os.path.join(raw, "OES_2026-12-02_S1_RUN1.csv")
    df = pd.read_csv(p)
    days = df.iloc[:, 0].astype(float)
    # LabVIEW / Excel serial day: 46358 = 2026-12-02
    t = pd.to_datetime("1899-12-30") + pd.to_timedelta(days, unit="D")
    out = pd.DataFrame({"time": t})
    seen179 = 0
    for c in df.columns[1:]:
        name = c.split(" [")[0]
        wl = float(c.split("[")[1].split(" nm")[0])
        key = col(wl)
        if wl == 179.8:
            key = "w179p8" if seen179 == 0 else "w179p8b"
            seen179 += 1
        out[key] = df[c].astype(float)
    return out


def load_datalog(raw, start="09:00:00"):
    p = os.path.join(raw, "DATALOG_2026-12-02.csv")
    df = pd.read_csv(p, skiprows=[0, 1], encoding="latin-1")
    df["time"] = pd.to_datetime(df["Timestamp"])
    ren = {}
    for c in df.columns:
        if c.startswith("OES Channel "):
            name = c.replace("OES Channel ", "").replace(" [Counts]", "")
            wl = STALE2WL[name]
            ren[c] = "d_" + (col(wl) if wl != 179.81 else "w179p8b")
    ren.update({
        "PRES1 Pressure [Torr]": "pres1", "PRES2 Pressure [Torr]": "pres2",
        "Water Flow [L/min]": "wflow",
        "MATCH1 load capacitor position in % [%]": "m1load",
        "MATCH1 tune capacitor position in % [%]": "m1tune",
        "MATCH2 load capacitor position in % [%]": "m2load",
        "MATCH2 tune capacitor position in % [%]": "m2tune",
        "MFC01 flow measurement [sccm]": "mfc1", "MFC02 flow measurement [sccm]": "mfc2",
        "MFC03 flow measurement [sccm]": "mfc3", "MFC04 flow measurement [sccm]": "mfc4",
        "RF1 output enable flag": "rf1en", "RF1 power setpoint in Watts [W]": "rf1sp",
        "RF1 forward power in Watts [W]": "rf1fwd", "RF1 reflected power in Watts [W]": "rf1ref",
        "RF2 output enable flag": "rf2en", "RF2 power setpoint in Watts [W]": "rf2sp",
        "RF2 forward power in Watts [W]": "rf2fwd", "RF2 reflected power in Watts [W]": "rf2ref",
        "Throttle Valve Reported Position": "tvpos", "Throttle Valve Current Velocity": "tvvel",
        "Pump Contactor": "pump",
    })
    for c in df.columns:
        if "Water Temperature" in c:
            ren[c] = "wtemp"
        if c.startswith("VE0"):
            ren[c] = c[:4].lower()
    df = df.rename(columns=ren).drop(columns=["Timestamp"])
    df = df[df["time"] >= pd.Timestamp("2026-12-02 " + start)].reset_index(drop=True)
    return df


def dark_levels(tr, t_gas_on=pd.Timestamp("2026-12-02 11:28:55")):
    m = tr["time"] < t_gas_on
    return {c: tr.loc[m, c].mean() for c in tr.columns if c.startswith("w")}


def smooth(y, n):
    """centered moving average, n points (odd), edge-shrunk"""
    y = np.asarray(y, float)
    if n <= 1:
        return y.copy()
    return pd.Series(y).rolling(n, center=True, min_periods=max(1, n // 2)).mean().to_numpy()
